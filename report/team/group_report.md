# Báo cáo gửi đội mô hình — Nhóm 79 (NHOM79)

Chỉ ghi số tổng hợp, kèm mã track và số thao tác ở mục sửa nhãn làm căn cứ; không có ảnh hay nhãn từng hộp của dữ liệu VinFast. Chỉ số recall, precision và IDSW tính bằng `evalkit` ở BEV IoU ≥ 0,3, class-agnostic, 5 sequence × 60 frame; số điểm LiDAR, IoU giữa hai nhãn và kích thước ở mục sửa nhãn đọc từ nhãn và `support.csv` của gói dữ liệu.

## Kết luận ngắn (2 câu)

v2 thấp hơn v1 3,6 điểm recall (79,8% so với 83,4%) và gần gấp đôi số lần đổi ID (94 so với 49); 86% số hộp mất nằm ở class 5, nên đây là suy giảm tập trung ở vật nhỏ chứ không phải đều trên mọi class. Chúng tôi đề xuất **Hold**: chưa thay v1 bằng v2 cho đến khi recall class 5 và IDSW của v2 đạt các ngưỡng nêu ở mục Quyết định.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = 83,4% (5683/6816), v2 = 79,8% (5438/6816). Chênh lệch = 3,6 điểm phần trăm (245 hộp nhãn v1 khớp mà v2 không khớp; không có hộp nào v2 khớp mà v1 không).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL (mô hình) | 20 | 40 |
| LBL (nhãn) | 10 | 40 |
| SNS (cảm biến) | 4 | 40 |
| PRC (quy trình dữ liệu) | 6 | 40 |

Mẫu gồm 40 trong 1009 episode lỗi của v2, chọn theo công cụ của lab (ưu tiên episode `id`, `cls`, `yaw`, `size`): id 16/124, size 7/36, cls 1/18, yaw 0/13, miss 13/724, fp 3/94. Mẫu không tỉ lệ với quần thể nên không nhân tỉ lệ nguyên nhân lên 1009 episode. Có mã tạm trong mẫu (ví dụ một episode `fp` mã PRC), ghi trong trường `evidence` của từng episode.

**Giới hạn khi quy phần chênh lệch 3,6 điểm cho từng nguyên nhân.** Chúng tôi chưa đủ chứng cứ để chia 245 hộp mất thành phần trăm cho MDL / LBL / SNS / PRC, vì ba lý do:

1. Mẫu chỉ mô tả lỗi của v2. Phần chênh lệch v1 → v2 chỉ đo được bằng cách so cùng hộp nhãn giữa hai bản (phép đo ở `ket-qua/slices.md`), không đo được từ 40 episode.
2. Giả định: nhãn, điểm LiDAR và quy trình dữ liệu như nhau ở v1 và v2. Đã kiểm: cả hai bản được chấm trên cùng bộ hộp nhãn (cùng id và frame trong `labels.csv`) và cùng `support.csv`; chưa kiểm được phần xử lý khoảng đứt/ghép dữ liệu trong từng pipeline suy luận. Nếu giả định đúng, LBL, SNS và PRC làm giảm recall ở cả hai bản và khó giải thích riêng hộp v1 khớp mà v2 không khớp; chúng tôi coi 245 hộp mất chủ yếu là thay đổi của mô hình hoặc bộ theo dõi, kèm khả năng tương tác (v2 nhạy hơn với nhãn kém) mà dữ liệu không tách được. Vì vậy mã LBL/SNS/PRC trong bảng trên mô tả nguyên nhân lỗi của v2 trong từng episode, không phải phần của 245 hộp mất.
3. Các lát chọn sau khi xem số (cung góc mất điểm, đoạn frame) có nguy cơ khớp quá mức; mỗi lát được ghi là post hoc trong `slices.md`.

Phần đo được: 210/245 = 86% hộp mất là class 5 (84,5% → 44,3%; 441/522 → 231/522); bỏ class 5 ra, recall gộp chỉ giảm 0,6 điểm (83,3% → 82,7%; 5242/6294 → 5207/6294). 35 hộp mất còn lại (class 1: 21, class 4: 14) chúng tôi chưa giải thích được. Precision cũng giảm (96,8% → 95,9%; FP 186 → 235). Bốn đoạn frame mất điểm đồng loạt (SNS và PRC) có recall 31,4% (146/465) ở **cả hai bản**, v1 → v2 không đổi, nên chúng kéo recall tuyệt đối của hai bản xuống chứ không giải thích phần chênh lệch.

## Căn cứ sửa nhãn

`fixes.csv` dùng đủ 30/30 thao tác (đánh số theo thứ tự dòng dữ liệu), chỉ dựa trên nhãn và điểm LiDAR, không dựa trên khớp với v2:

| Thao tác | Số hộp / track | Lý do và phép đo LiDAR đã kiểm |
| --- | --- | --- |
| 1–8 `delete_label` | 8 track nhãn class 1, mỗi track 5 frame (40 hộp) | Cả 5 frame đều 0 điểm LiDAR trong hộp, ở cự ly 12–43 m, kích thước cỡ ô tô (dài 4,3–4,6 m). Cùng các frame đó, trong 8 track tổng cộng 65/1038 = 6% hộp nhãn khác có 0 điểm; 6 track có 0–5% (0/122, 0/91, 0/88, 4/211, 4/205, 1/22), nên không phải mất điểm đồng loạt. Hai track yếu hơn: sequence_04 track 1201 (37/116 hộp khác cũng 0 điểm vì frame 10–12 thuộc một đoạn mất điểm đồng loạt; frame 8–9 của track nằm ngoài đoạn đó và vẫn 0 điểm) và sequence_01 track 1414 (19/183). Chưa loại được giả thuyết vật thật bị che hoàn toàn khỏi LiDAR ở cả 8 track. |
| 9–24 `set_yaw` | 16 hộp, mỗi thao tác một hộp | Hướng nhãn lệch 175–179° so với frame kề ở cả hai phía (lật rồi lật lại). Yaw mới bằng yaw trung bình hai frame kề, lệch 0–4° so với chúng. 13/16 hộp có 8–70 điểm LiDAR; 3 hộp (thao tác 10, 13, 23) chỉ có 6–7 điểm nên dựa vào tính liên tục của hướng ở các frame kề. |
| 25–26 `delete_label` | 2 track, 7 hộp | Track nhãn phụ khác ID, khác class, chồng lên một track khác và phủ cùng đám điểm: sequence_01 track 1350 (5 frame) so với 1339, IoU BEV 0,88–0,96 (3/5 frame ≥ 0,9) và số điểm hai hộp bằng nhau hoặc lệch ≤ 2 điểm; sequence_05 track 1490 (2 frame) so với 1471, IoU 0,94 và 0,97, 387–505 điểm mỗi hộp. Hai hộp cùng một vật nên chỉ một hộp là thật; chúng tôi xóa hộp ở track ngắn hơn (tiêu chí theo nhãn), chưa phân định class nào đúng. |
| 27–28 `set_class` | sequence_01 track 1182 và 1101: 2 hộp đổi class (frame 27 và frame 6), trên 27 hộp của hai track | Hai track có kích thước trung vị 12,49×2,87×3,23 m và 12,57×3,14×3,06 m, gần class 3 (trung vị toàn tập 155 hộp: 12,0×2,9×3,23 m) hơn class 2 (5,99×2,36×2,43 m); 19/20 và 6/7 frame đã là class 3, trung vị 610 và 312 điểm LiDAR. |
| 29–30 `set_size` | 2 track, 27 hộp | Kích thước đặt bằng giá trị phổ biến của chính track: sequence_01 track 1182 dài 12,3–12,8 m ở 17/20 frame (3 frame ngắn hơn 0,9–3,2 m); sequence_04 track 1361 dài 6,4–6,6 m ở 5/7 frame (2 frame đầu dài hơn khoảng 2,3 m); chỉ chiều dài có số đối chiếu, chiều rộng và cao lấy gần trung vị của track. Chưa đo lại độ phủ điểm LiDAR của kích thước mới. |

Hạn mức 30 thao tác khiến một số ứng viên chưa sửa: hoán đổi ID giữa hai track sequence_01 (1324 và 1329 ở frame 38) cần 4 thao tác; 10 track class 2 ở sequence_05 có kích thước như class 3 (57 hộp); 10 trong 12 cặp track nhãn chồng nhau. Vì vậy hoán đổi ID, nhãn trùng và nhãn class 2 có kích thước class 3 vẫn còn phần lớn trong bộ nhãn, và IDSW của v1 và v2 đo lại sau sửa nhãn vẫn chịu ảnh hưởng của chúng. Kết quả chấm nhãn của coach chưa có khi viết báo cáo; phần chất lượng nhãn khôi phục sẽ cập nhật khi nhận được.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL: v2 mất vật nhỏ class 5 | Recall class 5: 84,5% (441/522) → 44,3% (231/522), mất 210 hộp (86% của 245); ở 10–30 m, ≥ 8 điểm: 95,1% (194/204) → 20,1% (41/204). Trong mẫu, 4/5 episode `miss` của class 5 mã MDL (v2 trượt cả ở các frame có 60–162 điểm trong khi v1 khớp); episode còn lại mã PRC vì nằm sát khoảng đứt. Class 5 có kích thước trung vị 0,8×0,8×1,7 m. | Kiểm đầu phát hiện, ngưỡng điểm và dữ liệu huấn luyện cho vật nhỏ; đặt kiểm thử riêng cho class 5 trước khi phát hành. | Cao |
| 2 | MDL: v2 thu ngắn vật lớn class 3 | 125/125 hộp class 3 v2 khớp bị cờ lệch kích thước, v1 là 0/125; chiều dài trung vị của chính 125 hộp đó: nhãn 11,67 m, v1 11,59 m, v2 7,18 m (trung vị nhãn của cả 155 hộp class 3 là 12,0 m). 4 trong 7 episode `size` của mẫu mã MDL; 3 episode còn lại có cùng dấu hiệu co chiều dài (pred/nhãn 0,60–0,64) nhưng đang mã LBL/PRC, nên mức chắc chắn của số này thấp hơn số 125/125. | Kiểm hồi quy kích thước cho vật dài; thêm ràng buộc kích thước theo class. | Trung bình |
| 3 | IDSW v2 tăng gần gấp đôi; lỗi nhãn làm IDSW cao ở cả hai bản | IDSW 49 → 94 (đổi ID liên tiếp 27 → 51): phần tăng thuộc v2. Trong 16 episode `id` của mẫu: MDL 9, LBL 5, SNS 2. Phía nhãn: 12 cặp track nhãn khác ID chồng nhau (IoU ≥ 0,9; 25 cặp hộp nhãn theo frame, 19 trong số đó ở sequence_01), cả 25 khác class; một cặp nhãn đổi ID ở sequence_01 mà v1 cũng đổi ID đúng frame đó, nên lỗi nhãn nâng IDSW của cả hai bản chứ không giải thích phần tăng 49 → 94. | Kiểm bộ gán ID của v2 khi hai vật gần nhau; làm sạch nhãn trùng và hoán đổi rồi đo IDSW của **cả v1 và v2** trên cùng bộ nhãn đó. | Cao |
| 4 | SNS/PRC: mất điểm đồng loạt | 4 đoạn có recall 31,4% (146/465), v1 = v2; chứa 305/888 = 34% hộp < 8 điểm của cả tập. Ở sequence_03 frame 22–26 pred lệch nhãn xấp xỉ quãng đường xe đi (12–13 m/frame) sau khoảng đứt dữ liệu: PRC (frame 27–30 của đoạn này chưa giải thích được). Ba đoạn còn lại (sequence_03 frame 39–50, sequence_04 frame 10–12, sequence_05 frame 45–47) mất điểm theo một cung góc quanh xe: SNS (cung chọn sau khi xem số). | Báo đội dữ liệu: kiểm đồng bộ sau khoảng đứt và mất điểm theo cung góc; gắn cờ các đoạn này khi đánh giá. Không dùng chúng để so v1 với v2. | Trung bình |

## Recall có trọng số theo class

Trọng số: 2 cho class 4 và class 5, 1 cho class 1–3, dùng chung cho v1 và v2. Lý do: class 4 và 5 có kích thước trung vị 2,3×0,8×1,4 m và 0,8×0,8×1,7 m, cỡ xe hai bánh và người đi bộ, là nhóm rủi ro cao nếu bị bỏ sót; tên class chưa đối chiếu với hướng dẫn cuboid Ngày 24 nên suy từ kích thước. Mẫu số: 4597 + 222 + 155 hộp (class 1–3, trọng số 1) và 1320 + 522 hộp (class 4–5, trọng số 2) = 4974 + 3684 = 8658.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7231 | 8658 | 83,5% |
| v2 | 6762 | 8658 | 78,1% |

Chênh lệch v1 → v2: 5,4 điểm khi có trọng số, so với 3,6 điểm với recall thường (83,4% → 79,8%). Mức giảm lớn hơn vì trọng số làm class 5 nặng hơn. Nếu đặt trọng số 3 riêng cho class 5, chênh lệch là 8,5 điểm (6565/7860 = 83,5% → 5900/7860 = 75,1%): kết luận không đổi hướng theo cách chọn trọng số, chỉ đổi độ lớn. Lý do: ở mọi class, số hộp v2 khớp không vượt v1 (class 2 và 3 bằng nhau), nên với mọi bộ trọng số dương recall có trọng số của v2 không cao hơn v1. Tử số tách theo nhóm: class 1–3 (trọng số 1) v1 4135, v2 4114; class 4–5 (trọng số 2) v1 1548 hộp, v2 1324 hộp; 4135 + 2 × 1548 = 7231 và 4114 + 2 × 1324 = 6762. IDSW báo riêng: 49 → 94 lần đổi ID (liên tiếp 27 → 51), không gộp vào recall.

## Quyết định: Hold — điều kiện: v2 chỉ được xem xét thay v1 khi recall class 5 của v2 thấp hơn v1 không quá 2 điểm (v1 hiện là 441/522 = 84,5%), IDSW của v2 không cao hơn v1 khi đo cả hai bản trên cùng bộ nhãn đã sửa trùng và hoán đổi ID, và chiều dài trung vị hộp class 3 v2 khớp nằm trong 10% so với nhãn (hiện 7,18 m so với 11,67 m).

Chi tiết trong `ket-qua/decision.md`.
