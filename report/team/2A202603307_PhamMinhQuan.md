# Báo cáo cá nhân · Day 28

- MSSV: 2A202603307
- Họ và tên: Phạm Minh Quân
- Mã nhóm và vai trò: NHOM79 · P2 Trưởng phân loại, P3 Trưởng sửa nhãn, P5 Điều phối

## Việc đã thực hiện

| Chặng       | Việc                                                                                                                                                                                                            | Kết quả trong repo                                                 |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| T1           | Chốt mã nhóm `NHOM79`, cài môi trường, chạy `check_setup.py` ("Sẵn sàng."), điền `TEAM.md`                                                                                                     | `TEAM.md`                                                          |
| T2           | Lấy mẫu 40 episode bằng `python -m evalkit --sample NHOM79` (1009 episode, mẫu gồm id 16, miss 13, size 7, fp 3, cls 1), chia mẫu cho 3 thành viên (Quân 16, Huy 16, Tài 8)                          | `ket-qua/sample40.json`                                            |
| T4           | Phân loại 16 episode của mình và 8 episode của Tài (Tài bận), nhập `triage_Huy.json` để gộp, rà đủ 40/40 có mã và có số trong bằng chứng. Phân bố cuối: MDL 20, LBL 10, PRC 6, SNS 4 | `ket-qua/triage.json`                                              |
| T5           | Chọn 30 thao tác sửa nhãn: `set_yaw` 16, `delete_label` 10, `set_class` 2, `set_size` 2. Căn cứ từng dòng ghi riêng theo số thứ tự thao tác                                                 | `ket-qua/fixes.csv`                                                |
| Điều phối | Giữ thứ tự commit, tag `fixes-d28` và `nop-d28`, quy tắc không commit `student_pack/`                                                                                                                | tag `fixes-d28`, `nop-d28` (chưa đặt tại thời điểm viết) |

## Kiểm chứng và điều đã học

**Kết quả đã kiểm: 16 thao tác `set_yaw` trong `fixes.csv`.** Mỗi dòng sửa hướng nhãn của một track ở đúng một frame. Cách kiểm: tính hướng di chuyển của track từ vị trí hai frame liền kề sau khi bù chuyển động của xe thu (`ego.json`), rồi so với hướng nhãn. Ở cả 16 frame, hướng nhãn lệch 172° đến 180° so với hướng di chuyển, trong khi các frame kề của cùng track lệch 0° đến 4°. Sau khi đặt yaw bằng trung bình hai frame kề, độ lệch xuống 0° đến 4°. Tốc độ track từ 6,2 đến 15,5 m/s, nên đây là xe đang chạy, không phải xe đứng yên với hướng không xác định. Căn cứ này không dùng dự đoán v2.

Trước khi chốt, tôi cũng mô phỏng luật kiểm của `error_triage.html` (thứ tự dòng, track còn tồn tại sau `delete_label`, khoảng frame hợp lệ) và không có dòng nào báo lỗi.

**Điều đã học.** Số công bố của đội mô hình tính đúng (recall v1 5683/6816 = 83,4%, v2 5438/6816 = 79,8%), nên chênh lệch không đến từ phép tính mà từ nơi khác. Cắt lát cho thấy class 5 giảm từ 441/522 xuống 231/522 (210 hộp, khoảng 86% phần mất ròng 245 hộp), còn các class khác gần như không đổi. Vì vậy kết luận "nguyên nhân là nhãn" của đội mô hình chưa được chứng minh, và một chỉ số gộp che một lát chiếm 7,7% số hộp nhãn nhưng gây phần lớn mức giảm.

**Hạn chế đã gặp, để nhóm rà lại:**

- Trong triage, cùng một hiện tượng ở sequence_03 (đoạn f38–f50, 56% đến 76% hộp nhãn cùng mất điểm LiDAR, trải mọi hướng) được gán PRC ở một số episode nhưng LBL hoặc SNS ở các episode khác. Tôi thấy sự không nhất quán này khi gộp ba file, và nhóm quyết định giữ nguyên. Đây là phần kết luận tôi chưa chắc nhất. Phép đo cần thêm: so mốc thời gian nhãn với mốc thời gian dữ liệu quanh khoảng đứt ở frame 21.
- Hai thao tác `set_size` trong `fixes.csv` có căn cứ yếu nhất, vì ít điểm BEV trong hộp nên chưa ước lượng được kích thước từ điểm một cách chắc chắn.
- Tám thao tác `delete_label` cho track không có điểm LiDAR chỉ dựa trên số điểm ở các frame của track và các hộp nhãn kề. Nếu vùng đó thật sự mất điểm (SNS) thì nhãn bị xóa là đúng nhãn.

## Cách dùng công cụ AI và cách kiểm lại

Cách nhóm kiểm lại gợi ý của AI:

- Bản đề xuất đầu tiên cho 8 episode của Tài có lỗi: một số bằng chứng không khớp số đo (ví dụ `04-miss-L1131-1` ban đầu được gán PRC chỉ vì sát khoảng đứt, nhưng tỉ lệ bỏ sót quanh khoảng đứt của sequence_04 là 15,9% so với 25,7% ở phần còn lại và v1 khớp đủ 3 frame, nên đổi sang MDL). Từng con số được kiểm lại bằng `evalkit` và `support.csv` trước khi dùng.
- Mã `MDL`, `LBL`, `PRC`, `SNS` do AI đề xuất từ số đo tổng hợp; người dùng xem và nhập vào `error_triage.html`.
- Mọi bằng chứng trong `triage.json` có số, kiểm bằng cách đếm tự động (40/40).
- Các thao tác sửa nhãn được kiểm độc lập bằng hướng di chuyển đã bù ego (mục trên), không dùng dự đoán v2.
