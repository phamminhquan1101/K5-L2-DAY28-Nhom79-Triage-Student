# Cắt lát — Nhóm 79

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số, ví dụ `71,2% (412/579)`. Lát có mẫu số dưới 30 thì ghi rõ là ít mẫu. Dùng cùng điều kiện lọc hộp nhãn cho v1 và v2 (cùng tập hộp nhãn, đã kiểm `labels.csv` của hai bản trùng id và frame). Một hộp được tính vào tử số khi `lab_match >= 0`, khớp ở BEV IoU ≥ 0,3. Tổng cả 5 sequence: v1 5683/6816, v2 5438/6816.

Cột "mất ròng" là số hộp nhãn v1 khớp nhưng v2 không khớp, trừ số hộp v1 không khớp mà v2 khớp. Cột này cho biết lát nào đóng góp vào chênh lệch tổng 245 hộp (3,6 điểm). Không có lát nào v2 khớp thêm hộp mà v1 không khớp (số "được" luôn bằng 0), nên mất ròng bằng số hộp mất.

## Bảng các lát bắt buộc

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego, `hypot(x, y) < 10` | 92,3% (492/533) | 91,2% (486/533) | Giảm 1,1 điểm, mất 6 hộp. Gần xe gần như không đổi. |
| Class 5 | `cls = 5` của hộp nhãn | 84,5% (441/522) | 44,3% (231/522) | **Giảm 40,2 điểm, mất 210 hộp, bằng 210/245 = 86% phần mất ròng** trong khi chỉ chiếm 522/6816 = 7,7% hộp nhãn. |
| < 8 điểm LiDAR trong hộp | `n_points < 8`, dòng `src=label` của `support.csv` | 8,2% (73/888) | 8,0% (71/888) | Recall thấp ở cả hai bản; mất 2 hộp. Phần lớn hộp này không có hộp dự đoán nào khớp ở cả v1 lẫn v2. |
| Gần khoảng đứt dữ liệu | frame f thỏa k − 2 ≤ f ≤ k + 1 với một khoảng đứt tại k (ego null), chỉ sequence_02–05 | 89,9% (968/1077) | 85,7% (923/1077) | Cao hơn đoạn xa khoảng đứt (xem hàng dưới). Mất 45 hộp. |
| Xa khoảng đứt (đối chứng) | sequence_02–05, ngoài cửa sổ trên | 80,5% (3284/4077) | 77,6% (3165/4077) | Thấp hơn gần khoảng đứt 9,3 điểm ở v1 và 8,1 điểm ở v2. Khoảng đứt không kéo recall tổng xuống. |
| Hộp đủ điểm, class 5 | `cls = 5` và `n_points ≥ 8` | 94,5% (433/458) | 49,1% (225/458) | Có đủ điểm LiDAR mà v2 vẫn mất 208 hộp (v1 còn bắt được). |
| Hộp đủ điểm, các class còn lại | `cls ≠ 5` và `n_points ≥ 8` | 94,6% (5177/5470) | 94,0% (5142/5470) | Gần như không đổi: giảm 0,6 điểm, mất 35 hộp. |

Chú thích hai hàng cuối: 5177 = 5610 − 433 và 5142 = 5367 − 225, với 5470 = 5928 − 458, từ lát "đủ điểm" chung (v1 94,6% (5610/5928), v2 90,5% (5367/5928)).

Độ nhạy của lát gần khoảng đứt: dùng cửa sổ hẹp hơn (±1 frame) cho v1 93,2% (544/584) và v2 88,2% (515/584), xa khoảng đứt 81,1% (3708/4570) và 78,2% (3573/4570). Dùng cửa sổ rộng hơn (±3 frame) cho v1 89,2% (1333/1495) và v2 85,2% (1274/1495), xa khoảng đứt 79,8% (2919/3659) và 76,9% (2814/3659). Chiều kết luận (recall gần khoảng đứt không thấp hơn) không đổi.

**Mức giảm v1 → v2 (không chỉ mức recall):** gần khoảng đứt v2 mất 45/1077 hộp (4,2 điểm), xa khoảng đứt mất 119/4077 (2,9 điểm); cửa sổ ±1 là 29/584 (5,0 điểm) so với 135/4570 (3,0 điểm); cửa sổ ±3 là 59/1495 (3,9 điểm) so với 105/3659 (2,9 điểm). Mức giảm gần khoảng đứt luôn lớn hơn, nhưng toàn bộ chênh lệch này đến từ class 5: loại class 5 ra thì gần khoảng đứt v2 mất 0/974 hộp (0,0 điểm) và xa khoảng đứt mất 27/3809 (0,7 điểm) ở cửa sổ ±2 (±1: 0/524 so với 27/4259; ±3: 1/1354 so với 26/3429). Riêng class 5, gần khoảng đứt v1 → v2 là 84/103 → 39/103 (45 hộp mất, 43,7 điểm) và xa khoảng đứt 225/268 → 133/268 (92 hộp mất, 34,3 điểm). Class 5 chiếm 103/1077 = 9,6% hộp gần khoảng đứt so với 268/4077 = 6,6% xa khoảng đứt, và tỉ lệ mất của nó cũng cao hơn ở gần khoảng đứt, nên mức giảm tổng lớn hơn gần khoảng đứt. Kết luận: ngoài class 5, khoảng đứt không tạo thêm suy giảm v1 → v2; còn việc class 5 mất nhiều hơn một chút gần khoảng đứt (43,7 so với 34,3 điểm) chỉ là chỉ dấu, chưa đủ để quy cho khoảng đứt (chưa kiểm xem class 5 gần khoảng đứt có nằm ở dải 10–30 m nhiều hơn không).

## Các lát bổ sung

### Theo khoảng cách

| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Mất ròng | Nhận xét |
| --- | --- | --- | --- | --- |
| 0–10 m | 92,3% (492/533) | 91,2% (486/533) | 6 | |
| 10–20 m | 89,2% (1044/1171) | 80,8% (946/1171) | 98 | Giảm 8,4 điểm. |
| 20–30 m | 84,8% (1077/1270) | 79,1% (1004/1270) | 73 | Giảm 5,7 điểm. |
| 30–50 m | 83,2% (1985/2386) | 80,4% (1919/2386) | 66 | Giảm 2,8 điểm. |
| ≥ 50 m | 74,5% (1085/1456) | 74,4% (1083/1456) | 2 | Thấp ở cả hai bản, không đổi giữa v1 và v2. |

Dải 10–30 m chiếm 98 + 73 = 171 trong 245 hộp mất (70%).

### Theo class

| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Mất ròng |
| --- | --- | --- | --- |
| Class 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | 21 |
| Class 2 | 91,0% (202/222) | 91,0% (202/222) | 0 |
| Class 3 | 80,6% (125/155) | 80,6% (125/155) | 0 |
| Class 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | 14 |
| Class 5 | 84,5% (441/522) | 44,3% (231/522) | 210 |

Class 5 theo sequence (v1 → v2): sequence_01 87,4% (132/151) → 39,1% (59/151); sequence_02 88,9% (96/108) → 41,7% (45/108); sequence_03 74,5% (70/94) → 36,2% (34/94); sequence_04 80,8% (59/73) → 38,4% (28/73); sequence_05 87,5% (84/96) → 67,7% (65/96). Sụt giảm xảy ra ở cả 5 sequence, không chỉ một sequence.

Class 5 theo khoảng cách (v1 → v2): 0–10 m 92,9% (13/14) → 92,9% (13/14) (**ít mẫu, < 30**); 10–20 m 91,5% (108/118) → 18,6% (22/118); 20–30 m 90,7% (88/97) → 19,6% (19/97); 30–50 m 87,6% (191/218) → 62,4% (136/218); ≥ 50 m 54,7% (41/75) → 54,7% (41/75). Mất tập trung ở 10–30 m.

### Lát tự chọn 1 · Class 5, 10–30 m, ≥ 8 điểm LiDAR (vùng v2 yếu nhất)

Lát này được chọn **sau khi** đã thấy kết quả theo class và khoảng cách, nên các con số dưới đây mô tả vùng tập trung lỗi, không phải kiểm định độc lập.

| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- |
| Class 5, 10 ≤ dist < 30, `n_points ≥ 8` | 95,1% (194/204) | 20,1% (41/204) | Có điểm LiDAR, ở khoảng cách trung bình, v1 bắt được nhưng v2 chỉ bắt được 1 trong 5. |
| Đối chứng: class ≠ 5, cùng khoảng cách và số điểm | 96,5% (1908/1978) | 95,7% (1892/1978) | Cùng điều kiện nhưng khác class thì gần như không đổi: sụt giảm gắn với class 5 chứ không gắn với riêng khoảng cách hay số điểm. Có tương tác class × khoảng cách: class 5 chỉ sụt ở 10–30 m (mục "Theo class" ở trên), không sụt ở 0–10 m và ≥ 50 m. |

Với 210 hộp class 5 bị mất: số điểm LiDAR trung vị là 48,5 và chỉ 2/210 hộp có dưới 8 điểm; khoảng cách trung vị 22,6 m. Với 198/210 hộp, không có hộp dự đoán v2 nào cùng frame chồng lên hộp nhãn (IoU = 0), 10/210 hộp có IoU tối đa trong (0; 0,3), 2/210 hộp có IoU ≥ 0,3 nhưng bị chiếm bởi cặp khác theo thứ tự tham lam. Nghĩa là phần lớn là v2 không xuất hộp ở đó, không phải xuất hộp lệch.

### Lát tự chọn 2 · Các đoạn recall thấp ở cả hai bản (không đổi giữa v1 và v2)

Tìm các frame có ≥ 10 hộp nhãn và recall ≤ 50% ở **cả** v1 lẫn v2, rồi gộp frame liền kề. Có 4 đoạn:

| Đoạn | Số hộp nhãn | Recall v1 = v2 | Hộp có < 8 điểm | Trung vị `n_points` của cùng track: trong đoạn / ngoài đoạn |
| --- | --- | --- | --- | --- |
| sequence_03, frame 22–30 | 118 | 7,6% (9/118) | 75,4% (89/118) | 0 / 62 (35 track có mặt cả hai phía; 33/35 giảm ≥ 5 lần) |
| sequence_03, frame 39–50 | 196 | 37,2% (73/196) | 64,8% (127/196) | 0 / 46 (19 track, **ít mẫu**; 11/19 giảm ≥ 5 lần) |
| sequence_04, frame 10–12 | 74 | 44,6% (33/74) | 54,1% (40/74) | 0 / 57 (25 track, **ít mẫu**; 11/25 giảm ≥ 5 lần) |
| sequence_05, frame 45–47 | 77 | 40,3% (31/77) | 63,6% (49/77) | 12 / 56 (36 track; 14/36 giảm ≥ 5 lần) |
| **Cộng 4 đoạn** | 465 | 31,4% (146/465) | 65,6% (305/465) | |

Cộng 4 đoạn: v1 và v2 cùng có 146 hộp trúng và v1 → v2 không mất hay được hộp nào (0/0). Các đoạn này chứa 305/888 = 34% số hộp nhãn có < 8 điểm của cả tập. Ngoài 4 đoạn, recall v1 87,2% (5537/6351) và v2 83,3% (5292/6351), nên toàn bộ 245 hộp mất của v2 nằm ngoài các đoạn này. Chỉ đoạn sequence_03 frame 22–30 nằm gần khoảng đứt (35 hộp trong cửa sổ ±2 quanh khoảng đứt tại frame 21); ba đoạn còn lại (0 hộp trong cửa sổ ±2) không dính khoảng đứt. Lưu ý các đoạn này được chọn sau khi nhìn số liệu (chọn theo kết quả), nên con số 4 đoạn là mô tả, không phải kiểm định.

## Phân tích theo vị trí trong sequence

| Vị trí | Recall v1 (a/b) | Recall v2 (a/b) | Mất ròng | Nhận xét |
| --- | --- | --- | --- | --- |
| Đầu (frame 0–19) | 88,0% (2427/2758) | 83,8% (2310/2758) | 117 | Giảm 4,2 điểm, mất nhiều nhất (117/245 = 48%). |
| Giữa (frame 20–39) | 83,2% (1808/2174) | 79,2% (1722/2174) | 86 | Giảm 4,0 điểm. |
| Cuối (frame 40–59) | 76,9% (1448/1884) | 74,6% (1406/1884) | 42 | Recall thấp nhất ở cả hai bản; một phần do các đoạn mất điểm ở sequence_03 (frame 39–50) và sequence_05 (frame 45–47), không phải do v2. Sequence_01 cuối cũng thấp (77,9% (546/701) so với 91,8% (458/499) ở đầu) mà không có đoạn mất điểm hay khoảng đứt, nên còn nguyên nhân khác chưa giải thích. |

Theo sequence × vị trí (v1 → v2): sequence_01 đầu 91,8% (458/499) → 87,2% (435/499), giữa 92,4% (427/462) → 85,7% (396/462), cuối 77,9% (546/701) → 74,0% (519/701); sequence_02 đầu 90,8% (505/556) → 84,9% (472/556), giữa 92,6% (299/323) → 88,2% (285/323), cuối 91,5% (183/200) → 87,0% (174/200); sequence_03 đầu 93,5% (458/490) → 88,0% (431/490), giữa 59,3% (181/305) → 54,4% (166/305), cuối 63,9% (230/360) → 63,3% (228/360); sequence_04 đầu 74,1% (401/541) → 70,1% (379/541), giữa 74,7% (426/570) → 72,3% (412/570), cuối 91,0% (283/311) → 90,0% (280/311); sequence_05 đầu 90,0% (605/672) → 88,2% (593/672), giữa 92,4% (475/514) → 90,1% (463/514), cuối 66,0% (206/312) → 65,7% (205/312). Theo số điểm, ô giảm nhiều nhất là sequence_01 giữa (−6,7 điểm, mất 31 hộp); theo số hộp mất, ô lớn nhất là sequence_02 đầu (mất 33 hộp, −5,9 điểm).

Sequence_01 không có khoảng đứt (v1 86,1% (1431/1662), v2 81,2% (1350/1662), giảm 4,9 điểm, mất 81 hộp); sequence_02–05 gộp v1 82,5% (4252/5154), v2 79,3% (4088/5154), giảm 3,2 điểm, mất 164 hộp. Mức giảm của sequence_01 lớn hơn nhưng bị class 5 chi phối: sequence_01 mất 73 hộp class 5 (132 → 59) trong 81 hộp mất. Bỏ class 5 ra thì sequence_01 mất 8/1511 hộp (0,5 điểm) và sequence_02–05 mất 27/4783 hộp (0,6 điểm), ngang nhau. Vì chỉ có một sequence không có khoảng đứt nên so sánh này chỉ là chỉ dấu, không đủ để kết luận riêng.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**: recall giảm từ 84,5% (441/522) xuống 44,3% (231/522), tức 210 hộp, 86% phần mất ròng của cả tập (245 hộp), tập trung ở 10–30 m (class 5, ≥ 8 điểm: 95,1% (194/204) → 20,1% (41/204)). Bỏ class 5 ra, recall gộp chỉ giảm từ 83,3% (5242/6294) xuống 82,7% (5207/6294), tức 0,6 điểm thay vì 3,6 điểm. Mức giảm 3,6 điểm của recall gộp vì vậy che đi một sự sụt giảm rất lớn ở một class, và hai tuyên bố của đội mô hình đều cần xem lại: thẻ báo cáo ghi "v2 giảm nhẹ recall nhưng ổn định hơn ở xe lớn" (không có bằng chứng ủng hộ: theo kích thước trung vị của nhãn, class 5 là vật nhỏ 0,8 × 0,8 × 1,7 m, giống người đi bộ, còn class 3 dài 12,0 m giống xe buýt hoặc xe tải; suy từ kích thước, chưa đối chiếu hướng dẫn cuboid Ngày 24. Với class 3 (155 hộp nhãn, chiều dài trung vị 12,0 m), v2 cũng rút ngắn chiều dài dự đoán: trên 125 hộp class 3 đã khớp, chiều dài trung vị của nhãn là 11,67 m, của v1 là 11,59 m và của v2 là 7,18 m (khoảng 61%); cả 125/125 hộp đã khớp của v2 có tỉ số l, w hoặc h so với nhãn vượt 1,3 lần, còn v1 là 0/125), và kết luận "nguyên nhân là nhãn dữ liệu" khó đứng với class 5 vì cùng một tập hộp nhãn mà v1 khớp 94,5% (433/458) hộp đủ điểm còn v2 chỉ khớp 49,1% (225/458). Dải 10–30 m mất 171/245 hộp (70%), trong đó 155 hộp (86 + 69) là class 5. Đây là bằng chứng nghiêng về lỗi mô hình (MDL): hộp đủ điểm (trung vị 48,5 điểm), nằm gần, v1 bắt được còn v2 không xuất hộp nào chồng lên. Giả thuyết còn lại là nhãn class 5 có vấn đề (kích thước, hướng, hoặc nhãn đã nội suy qua đoạn vật không còn thấy); giao thức khớp không xét class nên nhãn class sai không làm mất khớp, vì vậy phép đo phân biệt là so các hộp class 5 đã mất với các hộp class 5 còn khớp theo kích thước, hướng, vận tốc của track nhãn và số điểm ở frame lân cận. Việc v1 khớp đúng các hộp đó (194/204 ở 10–30 m, ≥ 8 điểm) cho thấy nhãn của chúng không sai nặng. Phần nguyên nhân gốc sẽ được kết luận ở bước phân loại episode, không kết luận ở đây.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

1. **Hộp có < 8 điểm LiDAR:** recall 8,2% (73/888) ở v1 và 8,0% (71/888) ở v2; chênh nhau 2 hộp. Hộp có ít điểm nằm ngoài khả năng của cả hai mô hình, nên gợi ý nguyên nhân cảm biến (SNS) hoặc nhãn không có điểm đỡ (LBL), không phải sự khác biệt giữa v1 và v2.
2. **4 đoạn frame mất điểm đồng loạt** (sequence_03 frame 22–30 và 39–50, sequence_04 frame 10–12, sequence_05 frame 45–47): 146/465 = 31,4% ở cả hai bản, không đổi giữa v1 và v2, trong khi cùng các track có trung vị 46–62 điểm ngoài đoạn. Số điểm của nhiều track giảm về 0 cùng lúc, nên có hai cơ chế khác nhau tùy đoạn (đã đo thêm, chỉ trên số tổng hợp):

   - **sequence_03, frame 22–26 (ngay sau khoảng đứt ở frame 21): nghiêng về lệch frame giữa nhãn và dữ liệu (PRC).** Số nhãn giảm từ 53 (frame 21) xuống 10 (frame 25) và số dự đoán v2 từ 48 xuống 16, nhưng mỗi frame chỉ khớp 1–2 cặp. Dịch cả cụm dự đoán đi (0; −12 m) làm 17/35 nhãn khớp trong 1 m ở frame 22 (không dịch: 1/35). Ở cả 5/5 frame 22–26, độ lệch tốt nhất dọc trục y nằm trong 12,0–14,0 m và chênh với quãng đường ego đi mỗi frame (12,0–13,0 m, từ `ego.json`) không quá 1,5 m, tức nhãn lệch khoảng một frame so với dữ liệu. Hiện tượng giống nhau ở v1 và v2. Độ lệch biến mất từ frame 31 (11/11 nhãn khớp không cần dịch). **Frame 27–30 chưa giải thích được:** chỉ còn 5–11 nhãn mỗi frame và độ lệch tốt nhất không nhất quán (khớp 1–2 nhãn), nên đoạn 22–30 chỉ được ủng hộ cho frame 22–26. Lưu ý: dịch nhãn ±1 frame chỉ bằng ma trận ego không bù chuyển động riêng của vật nên chỉ khôi phục rõ ở frame 22 (57 → 298 điểm trong hộp), không dùng riêng phép này làm bằng chứng.
   - **sequence_03 frame 39–50, sequence_04 frame 10–12, sequence_05 frame 45–47: mất điểm theo cung góc (SNS).** Nhãn và dự đoán thẳng hàng (đã đo sequence_03 frame 40, 44, 47: dịch tốt nhất ≤ 0,5 m) nên không phải lệch tịnh tiến, nhưng số điểm chỉ mất ở một cung góc quanh xe (góc 0° là phía trước, dương là bên trái, tính từ tọa độ tâm hộp nhãn). Ở sequence_03 frame 39–50, trong cung [−120°; 60°) có 127/139 hộp < 8 điểm, ngoài cung là 0/57 (toàn bộ 127 hộp < 8 điểm của đoạn nằm trong cung); riêng cung [−20°; 20°) là 102/102. Ở sequence_04 frame 10–12, cung phía sau [120°; 180°) và [−180°; −120°) có 37/39 hộp < 8 điểm, còn ngoài cung là 3/35. Ở sequence_05 frame 45–47, cung bên phải–phía sau [−180°; −60°) có 37/40 hộp < 8 điểm, cung bên trái–phía sau [120°; 180°) chỉ 11/22 (yếu hơn), còn phía trước [−60°; 120°) là 1/15. Ranh giới các cung được chọn sau khi nhìn số liệu, nên đây là mô tả chứ không phải kiểm định. Khoảng cách không giải thích được: ở sequence_03 frame 39–50, trung vị khoảng cách của hộp < 8 điểm là 30,1 m so với 31,9 m của hộp ≥ 8 điểm. Mất điểm theo cung góc, không theo khoảng cách, đúng với mô tả "cả một cung góc mất điểm" của SNS. Chưa phân biệt được mất điểm do cảm biến với che khuất bởi một vật lớn trong cung đó; cả hai đều thuộc SNS. Giả thuyết còn lại, nhãn nội suy qua đoạn không thấy vật (LBL), khó giải thích vì nhiều track khác nhau cùng mất điểm đúng trong một cung góc và đúng khoảng frame đó, rồi cùng có điểm trở lại sau đoạn đó. Hộp dự đoán khớp ở các frame này cũng không có điểm và có score thấp (ví dụ 0 điểm, score 0,38 và 0,48 ở hai episode đã đo, giống hệt ở v1 và v2), nghĩa là tracker giữ chỗ hộp chứ detector không thấy vật.
   - Phép đo chưa chạy: kiểm xem có hộp nhãn nào trong các cung đó được gán nhãn thủ công (keyframe) hay chỉ được nội suy.
3. **Khoảng cách ≥ 50 m:** 74,5% (1085/1456) ở v1 và 74,4% (1083/1456) ở v2, chênh nhau 2 hộp.

Hai điểm cần giữ trong lòng khi dùng các lát này: (a) cắt lát theo vị trí hay khoảng cách có nhiều lát chồng nhau (hộp class 5 ở 10–30 m nằm đồng thời trong lát class, lát khoảng cách và lát số điểm), nên không cộng các "mất ròng" của các lát khác chiều với nhau; (b) hộp < 8 điểm chiếm 815 trong 1133 hộp nhãn mà v1 bỏ sót (72%), nên phần lớn recall thiếu ở v1 đã có từ trước và không thể quy cho v2.
