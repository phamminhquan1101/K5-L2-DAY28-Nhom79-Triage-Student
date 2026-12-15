# Tái lập số liệu — Nhóm 79

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
python -m evalkit --metrics all --v1 --iou 0.1
python -m evalkit --metrics all --iou 0.1
python -m evalkit --metrics all --v1 --iou 0.2
python -m evalkit --metrics all --iou 0.2
python -m evalkit --metrics all --v1 --iou 0.4
python -m evalkit --metrics all --iou 0.4
python -m evalkit --metrics all --v1 --iou 0.7
python -m evalkit --metrics all --iou 0.7
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm | 5683 / 6816 (TP / số hộp nhãn) | Khớp. Cùng giao thức: BEV IoU ≥ 0,3, tham lam theo IoU, không xét class, cộng tử/mẫu rồi mới chia. |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm | 5438 / 6816 | Khớp (79,78%). |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm | 5683 / 5869 (TP / số hộp dự đoán) | Khớp (96,83%). |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm | 5438 / 5673 | Khớp (95,86%). |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi ID | Đếm trên mỗi track nhãn: pred ID của lần khớp hiện tại khác pred ID của lần khớp gần nhất trước đó (kể cả khi cách nhau nhiều frame). |
| IDSW | v2 | 94 | 94 | 0 | 94 lần đổi ID | Khớp, cùng cách đếm. |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn nối − 1 trên các track nhãn | Đếm (số đoạn dòng nhãn liên tiếp được khớp) − 1 cho mỗi track nhãn, rồi cộng. |
| Frag | v2 | 225 | 225 | 0 | 225 | Khớp. |

Chênh lệch recall v1 → v2 = 83,4% − 79,8% = **3,6 điểm phần trăm** (hộp TP giảm 5683 → 5438, tức 245 hộp nhãn không còn được khớp trên cùng 6816 hộp nhãn). Precision giảm 0,97 điểm (96,83% → 95,86%; làm tròn theo công bố là 1,0 điểm). Số hộp dự đoán giảm 5869 → 5673 (−196) trong khi số hộp dự đoán không khớp nhãn (FP) tăng 186 → 235 (+49): v2 xuất ít hộp hơn và trong số đó tỉ lệ hộp không khớp cao hơn.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |
| **Gộp** | 6816 | 5869 | 5683 | 83,4% (5683/6816) | 96,8% (5683/5869) | 49 | 207 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |
| **Gộp** | 6816 | 5673 | 5438 | 79,8% (5438/6816) | 95,9% (5438/5673) | 94 | 225 |

Recall giảm ở cả 5 sequence (−4,9; −5,2; −3,8; −2,7; −1,7 điểm theo thứ tự 01 → 05, tính từ tỉ lệ chính xác). IDSW không giảm ở sequence nào (tăng +7, +11, +10, +10, +7), đáng chú ý nhất là sequence_02: 0 → 11. Chênh lệch gộp không chỉ đến từ một sequence.

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 (mặc định `evalkit`, trùng `model_report.json`).
- Cách khớp: tham lam theo IoU giảm dần trong từng frame (cặp IoU cao nhất nhận trước, hòa thì theo chỉ số nhãn rồi dự đoán), mỗi hộp nhãn và mỗi hộp dự đoán khớp tối đa một lần.
- Có xét class không: không (class-agnostic), giống đội mô hình.
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia (không lấy trung bình 5 tỉ lệ).
- Số có khớp công bố không: **khớp ở cả 8 chỉ số gộp**, nên không cần đổi yếu tố nào để giải thích chênh lệch. Chênh lệch không giải thích được: không có.

### Độ nhạy với giao thức (đổi đúng một yếu tố mỗi lần, gộp 5 sequence)

| Ngưỡng IoU | Cách đếm IDSW | Bản | Recall (TP / số hộp nhãn) | Precision (TP / số hộp dự đoán) | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- |
| 0,1 | mọi lần khớp trước | v1 | 83,7% (5704/6816) | 97,2% (5704/5869) | 51 | 204 |
| 0,1 | mọi lần khớp trước | v2 | 80,1% (5459/6816) | 96,2% (5459/5673) | 96 | 222 |
| 0,2 | mọi lần khớp trước | v1 | 83,6% (5695/6816) | 97,0% (5695/5869) | 50 | 207 |
| 0,2 | mọi lần khớp trước | v2 | 80,0% (5450/6816) | 96,1% (5450/5673) | 95 | 225 |
| **0,3** | mọi lần khớp trước | v1 | 83,4% (5683/6816) | 96,8% (5683/5869) | 49 | 207 |
| **0,3** | mọi lần khớp trước | v2 | 79,8% (5438/6816) | 95,9% (5438/5673) | 94 | 225 |
| 0,3 | chỉ lần khớp trước ở frame liền kề | v1 | 83,4% (5683/6816) | 96,8% (5683/5869) | 27 | 207 |
| 0,3 | chỉ lần khớp trước ở frame liền kề | v2 | 79,8% (5438/6816) | 95,9% (5438/5673) | 51 | 225 |
| 0,4 | mọi lần khớp trước | v1 | 83,1% (5664/6816) | 96,5% (5664/5869) | 49 | 214 |
| 0,4 | mọi lần khớp trước | v2 | 79,5% (5422/6816) | 95,6% (5422/5673) | 94 | 229 |
| 0,5 | mọi lần khớp trước | v1 | 82,1% (5598/6816) | 95,4% (5598/5869) | 48 | 221 |
| 0,5 | mọi lần khớp trước | v2 | 78,6% (5359/6816) | 94,5% (5359/5673) | 92 | 233 |
| 0,7 | mọi lần khớp trước | v1 | 70,3% (4792/6816) | 81,6% (4792/5869) | 47 | 345 |
| 0,7 | mọi lần khớp trước | v2 | 66,2% (4509/6816) | 79,5% (4509/5673) | 87 | 329 |

Nhận xét về độ nhạy:

- **Ngưỡng IoU:** chênh lệch recall v1 − v2 là 245/6816 = 3,6 điểm ở IoU 0,1, 0,2 và 0,3; 242/6816 = 3,6 điểm ở 0,4; 239/6816 = 3,5 điểm ở 0,5; 283/6816 = 4,2 điểm ở 0,7. Kết luận "v2 thấp hơn v1 khoảng 3,5–4,2 điểm recall" **không đổi chiều** trong khoảng IoU 0,1–0,7, và gần như không đổi khi ngưỡng ≤ 0,5. Chênh lệch TP gộp vẫn là 245 hộp khi hạ ngưỡng xuống 0,1, nên chênh lệch recall không do hộp lệch vị trí nhỏ quanh ngưỡng 0,3. (Đây là nhận xét trên số gộp, chưa kiểm từng hộp; phần đó làm ở `slices.md`.)
- **Cách đếm IDSW:** nếu chỉ tính khi lần khớp trước ở frame liền kề, IDSW là 27 (v1) và 51 (v2) thay vì 49 / 94. Tức là khoảng 45% số IDSW của v1 và 46% của v2 (22/49 và 43/94) xảy ra sau một khoảng trống khớp ≥ 1 frame, nên một phần IDSW gắn với việc track bị mất rồi tìm lại chứ không phải đổi ID trực tiếp. Tỉ lệ v2/v1 gần như không đổi theo cách đếm (1,92 lần so với 1,89 lần), nên kết luận "IDSW của v2 gần gấp đôi v1" cũng không phụ thuộc cách đếm.
- Frag tăng khi IoU tăng (v1: 207 → 345 từ ngưỡng 0,3 đến 0,7) vì ngưỡng chặt hơn làm các cặp có IoU sát ngưỡng rớt khỏi danh sách khớp và chuỗi khớp bị đứt. Ở IoU 0,7 chiều so sánh Frag **đảo ngược** (v1 345 > v2 329, trong khi ở 0,3 v1 207 < v2 225), nên nhận xét "Frag v2 cao hơn v1" chỉ đúng ở ngưỡng ≤ 0,5 và không nên dùng làm kết luận độc lập.
