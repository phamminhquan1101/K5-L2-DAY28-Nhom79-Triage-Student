# Báo cáo cá nhân · Day 28

- MSSV: 2A202603223
- Họ và tên: Nguyễn Chí Tài
- Mã nhóm và vai trò: NHOM79 · Hỗ trợ hồ sơ và kiểm tra (phụ trách `decision.md`, `present.pdf`, kiểm tra chéo hồ sơ trước khi nộp)

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả trong repo |
| --- | --- | --- |
| T4 | Do bận trong khung giờ phân loại trực tiếp, 8 episode được phân công ban đầu trong mẫu 40 episode đã được Quân phân loại giúp và Huy phản biện chéo 5 episode đầu; tôi rà lại bảng phân bố nguyên nhân gốc cuối cùng (MDL 20, LBL 10, PRC 6, SNS 4) để bảo đảm số liệu nhất quán khi lập quyết định và slide. | `ket-qua/triage.json` (do Quân hợp nhất) |
| T6 · Quyết định | Hoàn thiện bảng quyết định Release / Hold / Rework cho mô hình v2 và từng bộ nhãn/quy trình `sequence_01`–`sequence_05`, kèm số liệu có tử số/mẫu số và điều kiện đo lại cụ thể, nhất quán với `report/team/group_report.md`. | `ket-qua/decision.md` |
| T6 · Trình bày | Biên soạn bộ 6 slide trình bày (5 slide bắt buộc theo mục 10 + 1 slide phần nâng cao về 6 tính năng CVAT và công cụ `label_health.py`), chỉ dùng số tổng hợp và biểu đồ tự dựng, không đưa ảnh chụp BEV hay bản đồ nhiệt dữ liệu VinFast. | `ket-qua/present.pdf` |
| T6 · Kiểm tra trước khi nộp | Rà soát chéo toàn bộ tệp nộp theo danh mục `SUBMISSION.md`, đối chiếu tính nhất quán của số liệu giữa `metrics_repro.md`, `slices.md`, `triage.json`, `fixes.csv`, `group_report.md`, `decision.md` và `present.pdf`; kiểm tra quy tắc bảo mật (`RULES.md`, không commit `student_pack/` hay ảnh dữ liệu). | `report/team/2A202603223_NguyenChiTai.md` |

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: tính nhất quán số liệu giữa toàn bộ hồ sơ T2–T6 trước khi lập quyết định và xuất slide.** Cách kiểm: đối chiếu trực tiếp các số tổng hợp trong `ket-qua/metrics_repro.md`, `ket-qua/slices.md`, `ket-qua/triage.json`, `ket-qua/fixes.csv`, `ket-qua/cvat_features.md` và `report/team/group_report.md` (dùng script đếm trực tiếp trên `triage.json` và `fixes.csv`, không sao chép tay). Kết quả khớp hoàn toàn:
- Recall gộp: v1 83,4% (5683/6816) → v2 79,8% (5438/6816), giảm 3,6 điểm (245 hộp mất ròng).
- Lát class 5: 84,5% (441/522) → 44,3% (231/522), mất 210/245 = 86% hộp mất; recall có trọng số (class 4–5 trọng số 2) giảm 5,4 điểm từ 83,5% (7231/8658) xuống 78,1% (6762/8658); IDSW báo riêng tăng từ 49 lên 94 (liên tiếp 27 → 51).
- Mẫu 40 episode trong `triage.json`: đúng 40 mục gồm MDL 20, LBL 10, PRC 6, SNS 4 (theo loại lỗi: id 16, miss 13, size 7, fp 3, cls 1); `fixes.csv` có đúng 30 thao tác (`set_yaw` 16, `delete_label` 10, `set_class` 2, `set_size` 2).

**Cách dùng công cụ AI và kiểm lại:** tôi dùng trợ lý AI để tổng hợp số liệu từ các tệp markdown/JSON/CSV đã có sẵn trong repo (không đưa dữ liệu `student_pack/` hay ảnh VinFast vào công cụ), soạn cấu trúc `ket-qua/decision.md` và dựng HTML/PDF cho `ket-qua/present.pdf`. Mọi con số trên quyết định và slide đều được kiểm chéo lại trực tiếp với `metrics_repro.md`, `slices.md`, `triage.json`, `fixes.csv` và `group_report.md`, đồng thời rà lại bằng mắt từng trang PDF sau khi xuất để bảo đảm không tràn chữ và không vi phạm quy định bảo mật.

**Điều đã học:** Một quyết định kỹ thuật đáng tin cậy (Release / Hold / Rework) không thể chỉ dừng ở một con số gộp như "recall giảm 3,6 điểm" hay câu kết luận chung "do nhãn". Khi tách từng đối tượng (mô hình v2 riêng, từng sequence nhãn/quy trình riêng), bức tranh rõ ràng hơn nhiều: ta **Hold** mô hình v2 vì 86% phần suy giảm nằm ở vật nhỏ class 5 (nơi v1 vẫn khớp 94,5% hộp đủ điểm) và IDSW tăng gần gấp đôi, đồng thời **Rework** cục bộ bộ nhãn `sequence_01`, `sequence_05` và khâu đồng bộ sau khoảng đứt ở `sequence_03` thay vì đánh đồng tất cả lỗi về một phía. Quan trọng không kém là ghi rõ điều kiện định lượng để tái đánh giá và nêu thẳng giới hạn suy luận (không nhân tỉ lệ mẫu 40 episode lên toàn bộ 1009 episode).
