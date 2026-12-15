"""Kiểm tra sức khỏe nhãn: liệt kê track nhãn nghi sai CHỈ dựa trên nhãn, ego và điểm LiDAR.

Không dùng dự đoán v1/v2, nên kết quả dùng được làm căn cứ sửa nhãn.

Bốn loại ứng viên:
  dup     hai track nhãn khác ID chồng nhau (IoU BEV >= 0,9) trong cùng frame
  swap    hai track hoán đổi danh tính: ngoại suy vận tốc đều rơi vào track kia (< 1 m),
          không rơi vào chính nó (> 2 m)
  yawflip hướng nhãn lật > 135 độ ở một frame rồi lật lại ở frame kế (frame cô lập)
  cls     một track đổi class giữa các frame

Chạy (từ thư mục gốc kho; cần numpy):
  python src/tinh-nang/label_health.py --pack student_pack
  python src/tinh-nang/label_health.py --pack student_pack --out ung-vien.csv --kinds dup,swap

Giới hạn: swap chỉ xét track có mặt ở 3 frame liên tiếp và không ngoại suy qua khoảng đứt
dữ liệu (ego null), nên không phát hiện hoán đổi ngay sau khoảng đứt. Tệp --out chứa số liệu
từng hộp: đừng commit.
"""
import argparse
import csv
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evalkit import SEQS, iou_bev, load_seq  # noqa: E402
from evalkit.core import wrap  # noqa: E402

KINDS = ("dup", "swap", "yawflip", "cls")


def tracks_of(L):
    tr = {}
    for i in np.lexsort((L["frame"], L["id"])):
        tr.setdefault(int(L["id"][i]), []).append(int(i))
    return tr


def find_dup(L, tr):
    by_frame = {}
    for i in range(len(L["id"])):
        by_frame.setdefault(int(L["frame"][i]), []).append(i)
    pairs = {}
    for f, idx in by_frame.items():
        for a in range(len(idx)):
            for b in range(a + 1, len(idx)):
                A, B = L["box"][idx[a]], L["box"][idx[b]]
                if math.hypot(A[0] - B[0], A[1] - B[1]) < 2 and iou_bev(A, B) >= 0.9:
                    ka, kb = int(L["id"][idx[a]]), int(L["id"][idx[b]])
                    pairs.setdefault((min(ka, kb), max(ka, kb)), []).append(f)
    out = []
    for (ka, kb), frames in pairs.items():
        ca = {int(L["cls"][i]) for i in tr[ka]}
        cb = {int(L["cls"][i]) for i in tr[kb]}
        # Track chỉ có mặt trong các frame trùng thì xóa cả track là đủ.
        whole = [k for k in (ka, kb) if {int(L["frame"][i]) for i in tr[k]} <= set(frames)]
        note = f"class {sorted(ca)} vs {sorted(cb)}; dài {len(tr[ka])} vs {len(tr[kb])} frame"
        if whole:
            note += f"; toàn bộ track {whole[0]} nằm trong phần trùng"
        out.append(("dup", f"{ka}|{kb}", frames, note))
    return out


def find_swap(L, tr, T, n_frames):
    def pos(tid, f):
        i = [r for r in tr[tid] if int(L["frame"][r]) == f]
        return None if not i else np.array([L["box"][i[0]][0], L["box"][i[0]][1], 1.0])

    def to_frame(v, fa, fb):
        for k in range(fa + 1, fb + 1):
            if T[k] is None:
                return None
            v = T[k] @ v
        return v

    out = []
    for f in range(2, n_frames):
        ids = [t for t in tr if all(pos(t, g) is not None for g in (f - 2, f - 1, f))]
        pred = {}
        for t in ids:
            a = to_frame(pos(t, f - 2), f - 2, f - 1)
            b = pos(t, f - 1)
            if a is None:
                continue
            e = to_frame(b + (b - a), f - 1, f)
            if e is not None:
                pred[t] = e
        for ia, t1 in enumerate(ids):
            for t2 in ids[ia + 1:]:
                if t1 not in pred or t2 not in pred:
                    continue
                own1 = math.hypot(*(pred[t1][:2] - pos(t1, f)[:2]))
                own2 = math.hypot(*(pred[t2][:2] - pos(t2, f)[:2]))
                x12 = math.hypot(*(pred[t1][:2] - pos(t2, f)[:2]))
                x21 = math.hypot(*(pred[t2][:2] - pos(t1, f)[:2]))
                if min(own1, own2) > 2.0 and x12 < 1.0 and x21 < 1.0:
                    out.append(("swap", f"{t1}|{t2}", [f],
                                f"sai lệch tự thân {own1:.1f}/{own2:.1f} m, chéo {x12:.1f}/{x21:.1f} m"))
    return out


def find_yawflip(L, tr, sup):
    out = []
    for t, rows in tr.items():
        ys = [float(L["box"][i][6]) for i in rows]
        fs = [int(L["frame"][i]) for i in rows]
        for k in range(1, len(rows) - 1):
            if fs[k] - fs[k - 1] == 1 and fs[k + 1] - fs[k] == 1:
                d_in = abs(math.degrees(float(wrap(ys[k] - ys[k - 1]))))
                d_out = abs(math.degrees(float(wrap(ys[k + 1] - ys[k]))))
                if d_in > 135 and d_out > 135:
                    pts = sup[("label", fs[k], t)][0]
                    neighbor = float(np.angle(np.exp(1j * ys[k - 1]) + np.exp(1j * ys[k + 1])))
                    out.append(("yawflip", str(t), [fs[k]],
                                f"lật {d_in:.0f}/{d_out:.0f} độ; {pts} điểm; yaw đề xuất {neighbor:.2f} rad (trung bình hai frame kề)"))
    return out


def find_cls(L, tr):
    out = []
    for t, rows in tr.items():
        cl = [int(L["cls"][i]) for i in rows]
        if len(set(cl)) > 1:
            counts = Counter(cl).most_common()
            tie = len(counts) > 1 and counts[0][1] == counts[1][1]
            major = counts[0][0]
            frames = [int(L["frame"][rows[k]]) for k in range(len(rows)) if cl[k] != major]
            note = f"class {sorted(set(cl))}; " + ("hòa số frame giữa các class, cần chọn tay" if tie else f"class đa số {major}")
            out.append(("cls", str(t), frames, note))
    return out


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", help="thư mục student_pack (hoặc đặt biến D28_PACK)")
    ap.add_argument("--kinds", default=",".join(KINDS), help="các loại cần quét, ngăn cách bằng dấu phẩy")
    ap.add_argument("--out", help="ghi CSV ứng viên ra tệp này (không in từng dòng)")
    args = ap.parse_args()
    kinds = [k for k in args.kinds.split(",") if k]
    if not set(kinds) <= set(KINDS):
        sys.exit(f"Loại không hợp lệ; chọn trong {KINDS}")

    rows = []
    for s in SEQS:
        q = load_seq(s, args.pack)
        L, tr = q["labels"], tracks_of(q["labels"])
        found = []
        if "dup" in kinds:
            found += find_dup(L, tr)
        if "swap" in kinds:
            found += find_swap(L, tr, q["ego"], q["n_frames"])
        if "yawflip" in kinds:
            found += find_yawflip(L, tr, q["support"])
        if "cls" in kinds:
            found += find_cls(L, tr)
        rows += [(s,) + r for r in found]

    cnt = Counter((r[1]) for r in rows)
    print("Ứng viên theo loại:", ", ".join(f"{k} = {cnt.get(k, 0)}" for k in kinds))
    per_seq = Counter(r[0] for r in rows)
    print("Theo sequence:", ", ".join(f"{s[-2:]} = {per_seq.get(s, 0)}" for s in SEQS))
    if args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["seq", "kind", "track", "frames", "note"])
            for r in rows:
                w.writerow([r[0], r[1], r[2], " ".join(map(str, r[3])), r[4]])
        print(f"Đã ghi {len(rows)} dòng vào {args.out} (tệp có số liệu từng hộp: không commit)")
    else:
        for r in rows[:15]:
            print(f"  {r[0][-2:]} {r[1]:7s} {r[2]:11s} f{','.join(map(str, r[3][:6]))}: {r[4]}")
        if len(rows) > 15:
            print(f"  ... còn {len(rows) - 15} dòng; dùng --out để xuất đủ")


if __name__ == "__main__":
    main()
