# Các trường hợp người dùng tự vẽ (đợt 1, 24/11/2026) – CHỜ người dùng tổng hợp đủ rồi mới phân tích

1. `truong-hop-1.png`: Đáy 1 → Đỉnh 1 → Đáy 2 (hồi không đủ → thanh khoản) → Đỉnh 2 → hồi đủ → Đỉnh 3 xác nhận xu hướng tăng tiếp diễn. PnD vẽ trên từng pha đẩy.
2. `truong-hop-2.png`: hồi đủ về vùng thanh khoản (đáy 2 hồi không đủ) → vào lệnh theo khai thác thanh khoản.
3. `truong-hop-3.png`: hồi đủ, quét qua thanh khoản xuống POI trong discount → vào lệnh theo khai thác POI.
4. `truong-hop-4.png`: hồi xuyên qua thanh khoản, POI, phá Đáy 1 → có thể đảo chiều xu hướng.
5. `truong-hop-5.png`: phá Đáy 1 (có thể đảo chiều) → Đáy 3 → Đỉnh 3 (hồi đủ) → Đáy 4 xác nhận xu hướng giảm.
6. `truong-hop-6.png`: phá Đáy 1 (có thể đảo chiều) → Đáy 3 → Đỉnh 3; giá không phá Đỉnh 2 và Đáy 3 → đi sideway (hộp tím: vùng từ Đỉnh 2 đến Đáy 3, có đường 50%).
7. `truong-hop-7.png`: Đỉnh 3 hồi không đủ (dưới 50% của Đỉnh 2→Đáy 3) → thanh khoản; Đáy 4 xác nhận xu hướng giảm; khai thác theo kiểu thanh khoản tại Đỉnh 3.
8. `truong-hop-8.png`: Đỉnh 3 hồi đủ; Đáy 4 xác nhận giảm; sau đó Đỉnh 3 bị phá → có thể thay đổi xu hướng.
9. `truong-hop-9.png`: Đỉnh 3 hồi không đủ; Đáy 4 xác nhận giảm; sau đó Đỉnh 2 bị phá → có thể thay đổi xu hướng.

## Phân tích của Claude (chờ người dùng xác nhận)
- Quy tắc mới rút ra: đỉnh/đáy của **pha hồi KHÔNG đủ** chỉ là **thanh khoản**, KHÔNG phải mốc cấu trúc. Mốc xét
  "dấu hiệu đảo chiều" là đỉnh/đáy của **pha hồi ĐỦ gần nhất** (TH4: phá Đáy 1 mới có thể đảo chiều, không phải Đáy 2;
  TH8: Đỉnh 3 hồi đủ → phá Đỉnh 3; TH9: Đỉnh 3 hồi không đủ → phải phá Đỉnh 2).
  → Bộ máy hiện tại đang coi đáy nông là mốc đảo chiều (khác với hình).
- Xác nhận xu hướng không cần pha hồi đủ (TH7: Đỉnh 3 hồi không đủ, Đáy 4 vẫn xác nhận giảm) – khớp quy tắc hiện có.
- Vào lệnh: hồi đủ chạm thanh khoản → khai thác thanh khoản (TH2); đi qua thanh khoản xuống POI → khai thác POI (TH3).
- Câu hỏi: POI ở TH3 phải nằm trong discount của sóng nào; khi nào chọn TH2 hay chờ TH3; hộp TH6 có phải PnD để xét Đỉnh 3 hồi đủ.

## song-2026-026-poi-fvg.png (29/11/2026) – sóng đẩy 2026 #26 (24/04/2026, M15, BUY)
Người dùng đánh dấu: **POI** ở khoảng nến 2 (khoanh tròn), **FVG** ở nến 3, giá **về discount** ở nến 10 rồi đi lên phá đỉnh (nến 15).
Số liệu: nến 1 (18:30) O4682.09 H4682.26 L4674.46 C4678.86 – bộ máy nhận là POI (râu dưới dài hơn thân, nến 2 đóng trong high–low).
Nến 2 (18:45) H4680.54 L4676.44 C4677.63 – KHÔNG đạt định nghĩa POI (nến 3 đóng cửa 4696.97 ngoài high–low).
FVG = high nến 2 → low nến 4 = **4680.54–4692.27** (nằm trọn trong discount, 50% = 4695.82). Nến 10 râu xuống 4690.16 → chạm FVG.
**Đã xác nhận 29/11:** POI là **nến 1**; **có mua ở FVG** (nến 10); quy tắc khoá sóng sửa theo **cách (a)**: đáy nông chỉ là thanh khoản, giá về POI/FVG trong discount vẫn mua.

## song-2026-026-vung-vao-lenh.png (29/11/2026)
Người dùng khoanh "vùng vào lệnh" ở **chân râu nến 11** (nến tạo/xác nhận đáy, low 4695.95): "chỉnh vùng vào lệnh là chân dâu nến của cây nến tạo đáy".

## song-2026-046-poi-fvg.png (29/11/2026) – sóng đẩy 2026 #46 (30/06/2026, M15, SELL)
Người dùng đánh dấu: **POI = nến 4** (08:00, H4014.95 L4003.05 – râu dưới dài hơn thân, nến 5 đóng trong high–low; bộ máy cũng nhận là POI),
**FVG ở nến 6** (= low nến 5 → high nến 7: **3993.63–4003.62**), **vào lệnh ở nến 23** (mũi tên chỉ râu trên nến 23, high 3991.10).
Số liệu: nến 22 (12:30) lên 3997.83 chạm FVG, chưa chạm POI. Nến 23 đóng 3985.29 – KHÔNG đóng dưới low nến 22 (3982.22) → theo cách 1
chưa tạo đỉnh; đỉnh chỉ xác nhận ở nến 26 (13:30, giờ cấm quanh mở phiên London). Sau đó 14:15–14:30 giá tăng mạnh lên 4033.8 (qua mốc cấu trúc).
**Người dùng xác nhận 29/11:** điểm vào ở nến 23 là **đánh dấu nhầm** → giữ quy tắc cách 1 (đỉnh xác nhận ở nến 26). POI nến 4 và FVG 3993.63–4003.62 giữ nguyên.

## nen-truoc-nen-dong-cua.png (29/11/2026) – ý tưởng xác định xu hướng đầu ngày
Người dùng vẽ đường giá (xanh) bên trong 2 nến cuối hôm qua (nến liền trước + nến đóng cửa) và viết: "dùng các điểm dâu nến để xác định
xu hướng trong khung nhỏ". Cách Claude hiểu (CHỜ XÁC NHẬN): 4 điểm râu (cao/thấp của 2 nến) xếp theo thứ tự thời gian xem ở khung nhỏ (M1)
→ thành 2 đỉnh + 2 đáy. A: đáy nến trước → đỉnh nến trước → đáy nến đóng cửa (cao hơn) → đỉnh nến đóng cửa (cao hơn) = TĂNG.
B: đỉnh nến trước → đáy nến trước → đỉnh nến đóng cửa (thấp hơn) → đáy nến đóng cửa (thấp hơn) = GIẢM.

## ngay-2026-06-16-xu-huong.png (06/12/2026)
Người dùng tự vẽ xu hướng ngày 16/06/2026 (XAUUSD M15) trên biểu đồ trống (`tools/ve_ngay_trong.py`).
Đường zigzag của người dùng: đáy ~2 → đỉnh ~8 → đáy ~11 → đỉnh 13 → đáy ~18 → đỉnh ~25 → đáy ~34 → đỉnh 45 → đáy 46
→ đỉnh 53 → đáy 55 → đỉnh 61 → hồi xuống đáy ~67 rồi móc lên.
So với bộ máy: đỉnh/đáy KHỚP gần như hoàn toàn (B2, T7, B10, T13, B17, T24, B33, T45, B46, T53, B55, T60; lệch 1 nến do vẽ tay).
Bộ máy xác nhận TĂNG ở nến 20, giữ TĂNG cả ngày; sóng cuối 33→60 (50% = 4334), hồi về 4313.0 ở nến 67 (râu quét đáy 33 = 4313.1, thân không đóng dưới).
Bộ máy không có lệnh: đáy xác nhận ở nến 72, điểm vào = chân râu nến 72 (4321.8), giá không quay lại khớp.

## ngay-2026-06-16-xu-huong-2.png (06/12/2026) – người dùng vẽ lại nhanh để xác nhận xu hướng
- Xu hướng TĂNG cả ngày, zigzag như hình 1.
- Ghi chú "Liquidity" chỉ vào đáy 46 và đáy 55: hai đáy nông (pha hồi chưa tới 50%) = thanh khoản, không phải đáy cấu trúc.
- Ghi chú "Hồi về lại thì lại order flow còn thiếu" ở nhịp giảm 61→67: giá hồi về vùng discount của order flow thiếu để hoàn thành nó.
→ Khớp với bộ máy (mốc cấu trúc giữ ở đáy 33, đáy 46/55 là thanh khoản, 50% = 4334, giá hồi về 4313).

## ngay-2026-09-10-xu-huong.png (06/12/2026) – ngày đổi chiều
Người dùng vẽ: đáy ~10 → đỉnh ~20 → đáy 27 → đỉnh 33 (tăng) → "PHÁ XU HƯỚNG" khi thân nến 43 đóng dưới đáy 27 (vùng đáy 27/39/42 khoanh lại)
→ đáy 47 → đỉnh 50 ghi "Liquidity" → đáy 52 → đỉnh 55 → đáy 59 (râu 4323.9) → hồi lên 64 → giảm tiếp.
Đường ngang ~4377 (khoảng nến 57) ghi "POI quan trọng"; giá hồi lên 63–66 (cao 4373–4375.7) rồi giảm tiếp về 4315.
So với bộ máy: đỉnh/đáy khớp (B9, T13/T21, B27, T33, B47, T50, B53, T55, B59).
KHÁC: bộ máy coi nến 43 chỉ là "dấu hiệu đảo chiều → chưa rõ xu hướng", tới nến 54 mới xác nhận GIẢM. Đang hỏi người dùng.
Lọc nến ngày = SIDEWAY → bộ máy không giao dịch ngày này.
