# CLAUDE.md — Tự động hoá triển khai bản vẽ kiến trúc (AutoCAD + Revit)

## Mục đích
Thư mục này chứa các script tự động hoá việc triển khai hồ sơ bản vẽ kiến trúc:
- **Dynamo** (kèm Python node) cho Revit
- **AutoLISP** cho AutoCAD

Loại công trình chính: nhà ở dân dụng (nhà phố, biệt thự), chung cư / cao tầng, công trình công cộng / thương mại.

## QUY TẮC BẮT BUỘC (ưu tiên cao nhất)
1. **Cấm xoá, cấm tự dọn dẹp.** Không xoá, ghi đè mất dữ liệu, PURGE hay "dọn" file/thư mục/phần tử nào nếu người dùng chưa yêu cầu rõ ràng. Lý do: xoá nhầm là mất hồ sơ nhiều tháng. Script có thao tác xoá phải liệt kê danh sách và chờ xác nhận.
2. **Bản cũ vào `_backup/`.** Trước khi sửa một file đã có, chép bản hiện tại vào `D:\AI\_backup\` với tên `<tên gốc>_<yyyyMMdd_HHmm>.<đuôi>`. Lý do: sửa sai còn đường lui.
3. **Đánh số `NN_`.** File và thư mục hồ sơ tạo mới đặt tiền tố 2 chữ số: `01_`, `02_`, … (vd. `01_MatBang`, `02_MatDung`). Lý do: hồ sơ xếp đúng thứ tự. Đánh số tiếp theo số lớn nhất đang có, không đánh lại số của file cũ.
4. **Đọc rồi mới sửa.** Luôn đọc nội dung hiện tại của file ngay trước khi sửa. Không ghi đè phần người dùng đã chỉnh tay, chỉ sửa đúng chỗ cần sửa.
5. **Chống bịa số liệu.** Không tự đặt ra số liệu, diện tích, kích thước, số hiệu tiêu chuẩn, tên người, thông tin dự án. Khi thiếu thông tin thì ghi đúng một trong ba nhãn sau:
   - `[Chờ bổ sung]`: thông tin cần có nhưng chưa được cung cấp
   - `Tài liệu không đề cập`: đã tìm trong tài liệu nguồn nhưng không có
   - `Cần xác nhận lại`: có thông tin nhưng chưa chắc chắn hoặc có mâu thuẫn
6. **Hỏi trước** khi làm việc gửi ra ngoài (email, đăng tải, upload, chia sẻ link) hoặc việc tốn tiền (mua, đăng ký dịch vụ, dùng API trả phí).
7. **Tự do trong ổ `D:`, ổ khác phải hỏi.** (cập nhật 2026-10-21)
   - Được tự do đọc, ghi, tạo file ở mọi nơi trong ổ `D:`. Quy tắc 1–6 vẫn áp dụng đầy đủ: không xoá, sao lưu trước khi sửa, đọc rồi mới sửa.
   - Muốn truy cập **ổ khác** (`C:`, `E:`, ổ mạng `H:`…) thì phải hỏi trước, nêu rõ đường dẫn và mục đích, chờ người dùng cho phép rồi mới làm. Mỗi lần cho phép chỉ áp dụng cho đúng việc đã hỏi.
   - File tạm đặt ở `D:\AI\_tmp\`, không dùng thư mục Temp của hệ thống.
   - Được phép *chạy* chương trình đã cài trên ổ khác (vd. `accoreconsole.exe`, Python, pyRevit) nhưng file đầu vào và đầu ra phải nằm trên ổ `D:`.
   - **Cài đặt phần mềm** phải được người dùng đồng ý cho từng lần (đã cài 2026-10-21: Python 3.12, pyRevit). Mỗi lần cài mới phải hỏi lại.
8. **Skill và LISP phải dùng được ở máy khác.** (người dùng chốt 2026-10-23) Lý do: người dùng chép skill / LISP sang nhiều máy công ty.
   - Không gắn cứng `D:\AI`, `C:\Program Files\Autodesk\AutoCAD 20xx`, đường dẫn venv, tên người dùng. Script PowerShell dùng `scripts\moi_truong.ps1` của skill (`Get-GocAI`, `Get-ThuMucTam`, `New-ThuMucLam`, `Find-AutoCAD`, `Find-Python`); Python tìm thư mục theo `__file__`.
   - LISP: ưu tiên một file độc lập; cần file ngoài thì tự tìm (biến nhớ `setenv`, biến môi trường `ARCHIVINA_*`, Support Path, `%USERPROFILE%\.claude\skills`, `<ổ cứng>:\AI\.claude\skills`), không thấy thì hỏi chọn file một lần. Tạo thư mục kể cả cấp cha. `(and …)` / `(or …)` trả về `T` chứ không trả về chuỗi: lấy giá trị bằng `setq` trong `cond`.
   - Không phụ thuộc thiết lập máy: đặt tạm rồi trả lại UCS World (kể cả trước `-WBLOCK`), HPANNOTATIVE 0, hatch không nền / trong suốt; UNDO Control None / One thì bỏ nhóm undo; thoát ký tự đại diện trong tên layer khi đưa vào `-LAYER`; mẫu hatch theo file `.pat` thì đo kích thước thực rồi chỉnh tỉ lệ; báo khi LISPSYS ≠ 1.
   - **Máy khác không phải cài gì** (người dùng chốt 2026-10-23): LISP cần Python thì dùng gói Python mang theo (Python nhúng + thư viện, chỉ chép thư mục), vd. `D:\AI\_tools\CHONGTHAM_python` → chép vào `<ổ>:\AI\_tools\` máy kia, LISP tự tìm. Gói lớn không đẩy lên GitHub. `scripts\cai_dat_python.ps1` chỉ là đường dự phòng.
   - Quy tắc 1–7 vẫn áp dụng trên máy này (thư mục gốc tự tìm được là `D:\AI`, tạm `D:\AI\_tmp`).
9. **Claude chạy phần mềm trên MÀN HÌNH 2, không đụng màn hình 1.** (người dùng chốt 2026-11-10, sửa 2026-11-15: "thao tác trên màn hình số 2, không ảnh hưởng màn hình 1, không cần làm ẩn nền nữa") Lý do: người dùng làm việc trên màn hình 1 (chính, `\\.\DISPLAY1`, 0,0 1920×1080); màn hình 2 (`\\.\DISPLAY2`, bên trái, -1920,0 1920×1080) dành cho phiên Claude.
   - Cửa sổ phiên Claude tự mở (Revit, AutoCAD đầy đủ…) đặt trên màn hình 2, không làm trong suốt / không cắt vùng hiển thị nữa. Script dùng chung `_tmp\pyrevit_test\cua_so_phien.ps1` (`Bat-CuaSoPhien` / `Bao-CuaSoPhien`): cửa sổ nào lấn sang màn hình 1 thì dời sang vùng làm việc màn hình 2 (không lấy focus); dời 20 lần không ăn thì riêng cửa sổ đó mới bị ẩn như cách cũ. Máy không có màn hình phụ, hoặc truyền `-An`, thì ẩn như cũ.
   - Vẫn giữ: focus bị phiên chiếm thì trả về ứng dụng người dùng đang dùng (chuột / bàn phím dùng chung cho 2 màn hình); bấm nút bằng UI Automation (`InvokePattern`), KHÔNG giả lập chuột / bàn phím.
   - AutoCAD: ưu tiên `accoreconsole.exe` (không có cửa sổ). Cần AutoCAD đầy đủ thì `acad.exe /b` (script cũ trong skill vẫn `-WindowStyle Minimized`, giữ được vì skill dùng ở máy khác).
   - Ảnh: được chụp RIÊNG vùng màn hình 2 (`CopyFromScreen` theo `Screen.Bounds` của màn hình phụ) hoặc cửa sổ phiên bằng `PrintWindow`; KHÔNG chụp màn hình 1 / toàn màn hình. Màn hình 2 có thể có cửa sổ của người dùng (vd. app Claude) → chỉ dùng ảnh để kiểm phiên thử.
   - Việc bắt buộc phải hiện cửa sổ trên màn hình 1 thì báo người dùng trước và chờ đồng ý. Không đụng vào phiên Revit / AutoCAD người dùng đang mở.

## Môi trường phần mềm
| Phần mềm | Phiên bản | Ghi chú |
|---|---|---|
| Revit | 2025 / 2026 | API chạy trên **.NET 8** |
| Dynamo | 3.x (đi kèm Revit) | Python node dùng **CPython3 / PythonNet3** — KHÔNG dùng IronPython 2 |
| AutoCAD | 2025 / 2026 | AutoLISP / Visual LISP |

Khi một API hoặc node có khác biệt giữa 2025 và 2026, phải nêu rõ và viết code chạy được trên cả hai nếu có thể.

Các bản đã cài trên máy này: **Revit 2027.3** (kiểm 2026-10-27; không còn Revit 2026) với Dynamo 4.2, engine Python duy nhất là **PythonNet3** (Python 3.11): graph mới sinh `"Engine": "PythonNet3"` (`scripts\dynamo\build_dyn.py`, khoá `engine` trong spec); AutoCAD 2021, 2023, 2027.

### Chạy Dynamo trên bản sao .rvt (Claude tự chạy)
- `D:\AI\_tmp\revit_g19\chay_dynamo_ui.ps1 -Journal <journal.txt> -FileXong <file kết quả>`: mở Revit 2027 riêng bằng journal (mở bản sao trong `_tmp`, mở Dynamo có giao diện + graph), tự bấm **Run** bằng UI Automation (chờ nút Run bật; hộp thoại Dynamo "Open external file?" khi graph ở thư mục mới thì tự bấm **Yes**, người dùng cho phép 2026-10-27), chờ file kết quả rồi đóng phiên. Mỗi lần ~1 phút.
  - **Màn hình 2** (quy tắc 9, sửa 2026-11-15; áp cho script này và `_tmp\pyrevit_test\chay_test.ps1`, cả 2 dot-source `_tmp\pyrevit_test\cua_so_phien.ps1`, kiểu C# `CuaSoPhien`; các `chay_nen*.ps1` gọi lại `chay_test.ps1` nên theo luôn; bản trước `_backup\chay_test_20261115_1145_truoc_man_hinh_2.ps1`, `_backup\chay_dynamo_ui_20261115_1145_truoc_man_hinh_2.ps1`): cửa sổ phiên dời sang màn hình 2, không ẩn. Thử 2026-11-15 (`_tmp\man_hinh_2\`, mở bản sao G19, 100 s): cửa sổ chính Revit nằm -1910,10 1900×1019 trên màn hình 2, chiếm focus 0 lần, lộ trên màn hình 1 5/1687 lần quét (~0,25 s lúc khởi động: khung MFC `Afx … Autodesk Revit 2027.3` bị Revit kéo về 20 lần rồi bị ẩn, sau đó tự đóng); ảnh `_tmp\man_hinh_2\man_hinh_phu_75s.png`. `-An` = ẩn như cách cũ dưới đây. Cách cũ – **Chạy nền** (quy tắc 9, sửa 2026-11-10; áp cho script này và `_tmp\pyrevit_test\chay_test.ps1`, mỗi script chạy trong một tiến trình PowerShell riêng vì trùng tên kiểu `AnCuaSo`): mọi cửa sổ của đúng PID phiên này bị cắt vùng hiển thị về rỗng (`SetWindowRgn`; cửa sổ chính Revit 2027 là WPF 1900×1019, làm trong suốt không ăn, đẩy ra ngoài bị kéo về), thêm trong suốt + click xuyên qua + đẩy ra ngoài màn hình (tối đa 5 lần); focus bị chiếm thì trả về ứng dụng đang dùng. Không dùng `-WindowStyle Minimized` lúc khởi động. Lỗi giữa chừng cũng đóng phiên. `-HienCuaSo` = giữ cửa sổ khi cần xem lỗi. Cuối log có số lần lộ trên màn hình (dò 25 điểm mỗi 50 ms bằng `WindowFromPoint`) và bảng từng cửa sổ. Thử bản sao G19 (`_tmp\revit_nen\`, chỉ đọc): Dynamo lộ 0/595 lần quét, nút pyRevit thật qua journal lộ 1/272 (khoảng 50 ms lúc khởi động), cả hai ra đúng kết quả. Focus vẫn có thể bị giành vài lần: Dynamo chiếm 1 lần, không có lần trả (có thể đã tự trả); pyRevit chiếm 2, trả 2; chữ đang gõ có thể lọt trong khoảnh khắc đó. Chỉ kiểm bằng log, chưa ai xác nhận bằng mắt (`Cần xác nhận lại`). Các bản chép ở thư mục `_tmp` khác (gồm `revit_vk_hqv\chay_test.ps1`) chưa có phần này. Nút thử tạm ở `_tmp\revit_nen\da_go_ARVTestNen.extension`.
- Journal: `PermissiveJournal` + `PerformAutomaticActionInErrorDialog`; `dynShowUI true`, `dynAutomation false` (bật thì graph chạy ngoài API context, không mở được transaction); không thêm dòng trả lời hộp thoại, không thêm `ID_APP_EXIT`.
- PythonNet3: không dùng `isinstance(e, <lớp Revit>)`, lọc bằng `OfClass` / so `Id.Value`; `import *` chỉ ở cấp module.

### Công cụ Revit (scripts\dynamo)
- `ChongTham_KhaoSatModel.dyn`: CHỈ ĐỌC, khảo sát model + xuất ảnh view / sheet chống thấm, chống cháy lan.
- `ChongTham_VeVenChanTuong.dyn`: vẽ nét vén chân tường (Detail Line `AV.Nét chống thấm`), lùi 50 mm, ngắt tại cửa đi, gom group `ARV_ChongTham_Ven`; hatch chống thấm = **Filled Region 2D** cho mọi phòng ướt, kiểu `AV_Hatch Chống Thấm WC` / `AV_Hatch Chống Thấm Logia` (mẫu lấy theo filter SHT-WC / SHT-Logia), group `ARV_ChongTham_Hatch`, đưa xuống dưới nét vén; KHÔNG sửa sàn / filter / template model (người dùng chốt 2026-10-27 17:00, thay cho cách dùng filter sàn). View đã có vén thì chỉ bổ sung hatch, không xoá. Áp lên G19 thật 17:03 (58 hatch, bản trước `_backup\G19_20261027_1702.rvt`); **người dùng duyệt "ngon rồi" 2026-10-27**. **Nút pyRevit**: tab `Archivina` → panel `HS TKBVTC` → `Chống thấm` (`scripts\pyrevit\ARVTools.extension\Archivina.tab\HoSo.panel\ChongTham.pushbutton`, sinh bằng `build_from_dynamo.py ... --chi ChongTham`, core.py = file .py này; sửa .py rồi sinh lại, không sửa tay nút). **Nút một chạm** (người dùng chốt 2026-10-27 20:00): bấm là vẽ luôn, không hộp thoại / Dry-run, trên view chống thấm (view đang mở; không thì view duy nhất có chữ "chống thấm" trong tên view / template; nhiều thì hỏi chọn); người dùng tự tạo view + đặt sheet; Shift+bấm = hộp thoại đầy đủ (`config.py`); khai báo `MOT_CHAM` trong builder. Thử trên bản sao chưa vẽ: 364 nét + 59 hatch + ẩn 64 thiết bị, bấm lần 2 không vẽ thêm; người dùng chưa bấm thử trong Revit của mình (`Cần xác nhận lại`). Dry-run trong Revit thật OK (RunAll 17:22); `pyrevit run` không dùng được (lỗi nạp `DesktopConnectorInterop` v26). Bản sửa 2026-10-27 chiều theo 3 lỗi người dùng báo: (1) vén bám **mặt hoàn thiện tường của phòng** (room có sẵn / room tạm trong SubTransaction rồi rollback), không bám khấc sàn; room tràn qua lỗ mở không cửa thì tách tại "cổ" (dây cung 0,5–2,5 m nối 2 đỉnh lõm, vén ngắt ở đó); (2) nhận thêm WC theo bồn cầu (host không phải sàn ướt; điểm dò = vị trí + 200 mm theo hướng mặt, KHÔNG dùng tâm khung bao vì family bồn cầu kéo dài ~1,7 m ra sau tường; không dùng phễu thoát sàn vì có cả ở hành lang) → WC không có sàn ướt được hatch Filled Region kiểu `AV_Hatch Chống Thấm WC` (tự tạo, mẫu ANSI36 lấy theo filter SHT-WC); (3) ẩn thiết bị vệ sinh trong view (Hide in View từng đối tượng, giữ phễu thoát sàn, không sửa template). Thử trên bản sao (từ `_backup\G19_20261027_1405.rvt`): 58 phòng theo sàn + 1 WC không cửa / không sàn (bồn cầu 1055099), 364 nét, 1 hatch, ẩn 64 thiết bị; ảnh `_tmp\revit_chongtham\v2\`. **Đã áp dụng bản sửa lên G19 thật 2026-10-27 16:26** (người dùng đồng ý xoá group vén cũ 345 nét; bản trước ở `_backup\G19_20261027_1623.rvt`; graph `_tmp\revit_g19_goc\chay_g19_goc_v2.dyn` chỉ xoá khi khớp đúng 1 group / 345 nét): 364 nét + 1 hatch, ẩn 64 thiết bị, ảnh `_tmp\revit_chongtham\G19_goc_v2\`; người dùng chưa duyệt (`Cần xác nhận lại`). Mặc định Dry-run; view đã có nét cùng kiểu thì dừng, không xoá. Bản đầu (theo biên sàn): 58 sàn, 345 nét, 48 lần cắt tại cửa, đã áp dụng lên G19 thật (`file mau revit\G19.rvt`, 2026-10-27 14:06, người dùng cho phép, bản trước ở `_backup\G19_20261027_1405.rvt`): kết quả như bản sao, view `Level 1 Copy 1 Copy 2`; người dùng chưa duyệt (`Cần xác nhận lại`). Chạy + lưu file gốc tự động: graph `_tmp\revit_g19_goc\chay_g19_goc.dyn` (công cụ + đoạn `doc.Save()` chỉ khi đã vẽ và đúng 1 view chống thấm).
- `NganChay_TrucHKT.dyn` (2026-10-28): hatch ngăn cháy lan trục / hộp kỹ thuật = **Filled Region 2D** kiểu `AV_Hatch Ngăn Cháy Lan` (mẫu model `AV_Lưới NET 125 xoay 45`, màu 220,30,30, theo skill CAD `ngan-chay-truc-hkt`), viền line style `AV.Nét ngăn cháy lan` (tím 255,0,255), group `ARV_NganChay`, ẩn thiết bị vệ sinh / nội thất trong view; bấm lại không vẽ trùng. Nhận ô (bản 2 theo góp ý người dùng 2026-10-28: ô 1770×2520 ở hành lang là SAI, thiếu nhiều khe hộp gen): **quét lưới 20 mm dấu chân thật của tường / cột** (mặt đáy khối, lưới xoay theo phương chính) tìm khoảng trống kín — bắt được khe hộp gen ~120 mm mà room Revit (`NewRooms2`) KHÔNG bắt; nối đầu tường hở ≤ 400 mm (thẳng, góc) như Revit khép room; đóng miệng hốc chữ U khi 2 đầu tường song song cùng hướng cách ≤ 400 mm. Thứ tự bằng chứng: tên room (HKT, hộp / trục / giếng kỹ thuật, shaft) → shaft opening → ống đứng → hình học (không cửa đi, cửa sổ, thiết bị, sàn hoàn thiện theo đa giác Sketch; ≤ 3 m2; lòng ≥ 80 mm); loại ô có thang máy / thang bộ; ô > 1400×1400 mm liệt kê xem lại. G19 không có ống / shaft / dấu X → toàn bộ theo hình học. **Nút một chạm** `Archivina` → `HS TKBVTC` → `Ngăn cháy lan` (`MOT_CHAM` "chay lan"; Shift+bấm = hộp thoại). Thử trên bản sao G19 (view `Level 1 Copy 1 Copy 2 Copy 1`): 38 ô (khe 120×760, hộp 470×470 cạnh WC, hốc U 120×500, ô lõi, 2 ô hành lang phải), ẩn 65 thiết bị, bấm lần 2 không vẽ thêm; bản lưu `_tmp\pyrevit_nganchay\G19_ngan_chay_thu_v2.rvt`. Người dùng chưa duyệt bản 2, chưa chạy trên G19 thật (`Cần xác nhận lại`).
  - **Sửa 2026-11-04 09:25** (người dùng báo "còn thiếu nhiều trục" trên G19_A_L3-32 TẦNG 3, 4 hộp ống nhỏ sát tường
    ngoài): hộp lòng lõi–lõi 150 × 150 mm = 0,0225 m2 bị bỏ vì ngưỡng khe `DT_NHO_NHAT_M2` 0,03 → hạ còn 0,01 (vẫn giữ
    lòng ≥ 80 mm). Thử bản sao `_tmp\revit_nganchay_L3\` (`ks_nc.py`): 49 → 59 ô, thêm đúng 10 hộp nhỏ (4 ô người dùng
    khoanh + 6 ô cùng loại), không lẫn khe rác. Lỗ mở shaft dùng chung ngưỡng (gộp lại). Nút NganChay + LoMoShaft sinh
    lại; người dùng chưa bấm lại (`Cần xác nhận lại`). Dải chữ L 494 × 5151 mm cạnh lõi phải (47815, 21595) được hatch
    từ trước, lõi trái không có: `Cần xác nhận lại` có phải trục không.
  - **Nhận Shaft Opening theo từng vòng, cắt sàn theo cao độ** (người dùng 2026-11-18 tối: "chống cháy lan tầng 1 tầng 2
    chưa có, fix lỗi cho t" – G19 Side phiên 21 Tầng 1 / 2 ra 0 ô). Phiên soi 50 (`_tmp\hs_agent\02_G19_Side\viec\
    soi_ngan_chay_T1_T2.py`, ghi lý do loại từng khoang): (1) sàn kết cấu `ST_FL-RC-200` của link KC `G19_S_B2-L2` phủ cả tầng
    bị tính là sàn hoàn thiện (tên không có chữ BTCT, link KC có lỗ cửa thang máy nên bị coi là link kiến trúc) → loại mọi
    khoang; (2) shaft opening có trong model nhưng không lấy được: shaft link KC mang level kết cấu lệch cao độ, shaft
    "Nắp hầm → Tầng 1" mang level Nắp hầm, cũ chỉ xét tâm khung bao cả shaft (shaft 9 – 10 vòng). Sửa `tim_truc` (khối PHẦN
    CHUNG): `vong_shaft_tang` lấy TỪNG VÒNG sketch của mọi shaft (model + link đang thấy) có khung bao Z cắt qua level (đáy ≤
    level + 300, đỉnh ≥ level − 50 mm), tâm trong crop; khoang kín không cửa chứa 1 vòng (không rộng hơn 2 lần) → bo theo khoang;
    vòng trong phòng có cửa (KT nước, KT điện) / không thuộc khoang nào → bo theo chính vòng; vòng ngoài khung các khoang kín
    (+ 500 mm, vd. lỗ mở nắp hầm ngoài sân) hoặc > 30 m² → không vẽ, liệt kê. Quy tắc sàn hoàn thiện KHÔNG đổi (bỏ sàn KC thì
    4 khe tường 85 – 235 mm ở Tầng 1 bị hatch nhầm). Thử nền nút thật trên bản sao rvt\35 → rvt\52: Tầng 1 4 trục / 4,4 m²,
    Tầng 2 9 trục / 8,5 m², 2 tờ ĐẠT (phiên 51 trước khi thêm điều kiện trong khu nhà hatch cả 2 lỗ mở ngoài sân). Tầng 3 / 4
    không chạy lại (bấm lại có thể thêm vài vòng shaft trong phòng KT, `Cần xác nhận lại`). Nút sinh lại 20:37, `.dyn` chưa
    sinh lại; `LoMo_ShaftOpening.py` đã gộp lại (hàm mới đặt tên `vong_shaft_tang` vì LoMo có sẵn `vong_shaft(op)`), chưa thử.
    Bàn giao `_tmp\hs_agent\02_G19_Side\ban_giao\29_*_v4.rvt` – `33_*_v4.pdf`. Bản trước
    `_backup\NganChay_TrucHKT_20261118_2024_truoc_shaft_vong.py`, `_backup\LoMo_ShaftOpening_20261118_2030_*`. Revit phải
    Reload pyRevit; người dùng chưa duyệt (`Cần xác nhận lại`).
  - **Bo vào tường thô, tính từ TIM tường** (lượt 2 G19 Side 2026-11-20 chiều, sau khi người dùng duyệt chống thấm): khối
    PHẦN CHUNG (`loi_tuong`, `keo_noi`, `quet_khe`) sửa đúng 3 lỗi nút Chống thấm: dải = lớp THÔ (`la_hoan_thien`,
    `LOP_HOAN_THIEN` / `VL_HOAN_THIEN`) tính từ tim tường (bỏ dời theo Location Line), tường chỉ có trát không chặn; nối chỉ
    kéo tới mặt thô tường nối; đầu tường chạm kín không nối tiếp. Không thêm gờ thấp / lam đặt rời. `LoMo_ShaftOpening.py` gộp
    lại; nút NganChay sinh lại 15:5x (chỉ core.py), `.dyn` chưa sinh lại; bản trước
    `_backup\NganChay_TrucHKT_20261120_1545_truoc_tuong_tho.py` (+ LoMo, thư mục nút). Phiên 97 – 98 (trên file 50, link kiến
    trúc chép lại 15:16): tầng 1 4 ô / 3,7 m², tầng 2 9 / 8,6, tầng 3, 4-32 59 / 18,0 (v6: 55 / 19,7; thêm 4 hộp ống 250 × 805
    góc WC bản cũ bị dải dời sai che), 4 tờ ĐẠT. Soi DXF (phiên 99): 0 cạnh hụt / lấn trừ 1 đoạn 450 mm tầng 1 hụt 15 mm vì
    shaft opening của link dừng trước tường; bản v6 đo với link hiện tại: tầng 3 53 / 55 ô sai (lấn 64 m, hụt 16 m). Bàn
    giao `_tmp\hs_agent\02_G19_Side\ban_giao\53_*.rvt` – `55_*.md`. Revit phải Reload pyRevit; người dùng chưa duyệt
    (`Cần xác nhận lại`).
  - **Có dấu X thì bo theo dấu X** (người dùng 2026-11-20 tối, 3 ảnh file 53 khoanh đỏ tầng 1, 2: "tầng 1 bo sai, tầng 2 bo
    sai … chỗ nào có dấu x thì bo theo dấu x, k có thì có thể bo cả hộp đấy"). Nguyên nhân: ô kín tường (hộp) chứa 1 vòng
    shaft opening không rộng hơn 2 lần vòng thì nút bo theo cả ô (quy tắc 18/11), rộng hơn khung dấu X = vòng shaft (vd. tầng 1
    ô 2285 × 450, X 1635 × 450; ô 450 × 1900, X 450 × 1635; tầng 2 ô 800 × 1155, X 600 × 1155). Soi DXF view
    (`viec\soi_dau_x.py`: nét `A-DETL` = nét symbolic shaft + viền hatch, cặp nét chéo cắt nhau = dấu X): tầng 1 2 / 4 ô thừa,
    tầng 2 6 / 9, tầng 3 và 4-32 4 / 59 (các ô còn lại không có X: giữ bo theo hộp). Sửa khối
    PHẦN CHUNG: `vong_shaft_tang` đọc nét symbolic trong sketch mỗi shaft (`Sketch.GetAllElements`, line style khác
    `<Sketch>`, chéo 3° – 87° so với cạnh vòng; `net_cheo_shaft`, `cap_dau_x`) → gán dấu X cho vòng chứa điểm cắt →
    `vung_dau_x` = hợp các khung X theo phương cạnh dài nhất của vòng (`hop_hcn`), cạnh khung lệch ≤ `SHAFT_X_BAT_MM` 30 mm
    bắt vào cạnh vòng (dấu X vẽ tay lệch 15 mm); `tim_truc`: ô kín chứa vòng có X thì bỏ, vòng đó vẽ theo vùng X (nguồn
    "dấu X shaft opening", báo cáo dòng "Bo theo DẤU X"). Thử ngoài Revit trên DXF (`viec\thu_vung_x.py`) đúng khung X, ô L 2
    dấu X ra đúng chữ L. `LoMo_ShaftOpening.py` gộp lại; nút NganChay sinh lại 2026-11-20 17:3x, `.dyn` chưa sinh lại; bản
    trước `_backup\NganChay_TrucHKT_20261120_1731_truoc_dau_x.py` (+ LoMo, thư mục nút). Chạy lại 4 tầng (phiên 104 – 106,
    từ file 50): tầng 1 4 ô / 3,3 m², tầng 2 9 / 7,2, tầng 3 + 4-32 59 / 17,4 (9 theo dấu X), 4 tờ ĐẠT; soi DXF mọi ô có X trùng
    khung X, 50 ô hình học 0 cạnh sai; vài cạnh theo X cách tường thô 50 – 100 mm (đúng quy tắc, đã báo). Bàn giao
    `ban_giao\56_*.rvt` – `58_*.md` (thay 53 – 55). Người dùng chưa duyệt (`Cần xác nhận lại`).
- **Bo sát mép tường thô (người dùng chốt 2026-10-28, áp cho CẢ chống thấm và ngăn cháy lan):** hatch / nét bo theo mặt lõi tường, KHÔNG bao giờ theo lớp trát / hoàn thiện (thực tế hộp kỹ thuật không có trát; model mẫu vẽ tường trát 15 mm hai mặt là sai). Chống thấm: room `SpatialElementBoundaryLocation.CoreBoundary` (thử bản sao chưa vẽ: 364 nét / 412,2 m + 59 hatch, bản lưu `_tmp\pyrevit_chongtham\motcham\G19_chong_tham_loi_tuong.rvt`). **Đã áp lên G19 thật 2026-10-28 09:40** (người dùng đồng ý xoá đúng 2 group cũ `ARV_ChongTham_Ven` 364 nét + 1 hatch, `ARV_ChongTham_Hatch` 58 hatch; graph `_tmp\revit_g19_goc\chay_g19_goc_v4.dyn` chỉ xoá khi khớp danh sách): 59 phòng, 364 nét / 412,2 m, 59 hatch; bản trước `_backup\G19_20261028_0937.rvt`. Lần chạy đầu sót 1 WC không sàn vì bồn cầu đã bị ẩn trong view → lõi sửa: dò cả thiết bị đang ẩn trong view; bản thiếu lưu ở `_backup\G19_20261028_0939_thieu1WC.rvt`, G19 khôi phục từ bản 09:37 rồi chạy lại). Ngăn cháy lan: quét dải lõi theo `CompoundStructure` (bỏ tường ốp lõi < 30 mm), cạnh vùng bắt vào mép lõi gần nhất trong 1 ô lưới → khe hộp gen đúng 150×800 (lõi–lõi), bản lưu `_tmp\pyrevit_nganchay\G19_ngan_chay_thu_v4.rvt`. **Người dùng duyệt bản bo lõi (v4) "ngăn cháy lan cũng OK rồi" 2026-10-28**; chưa áp lên G19 thật.
- **Đặt lên bản vẽ cho Chống thấm + Ngăn cháy lan** (người dùng yêu cầu 2026-11-03 tối: "tự động trình bày vào bản vẽ"):
  - Bấm nút → hộp thoại `lib\arv_hoi_sheet.py` (`hoi_chong_tham` / `hoi_ngan_chay`, chung `_bang` với Tag cửa) → vẽ như cũ
    → đặt view lên sheet (IN[10] – IN[17] của 2 file .py; không chạy khi Dry-run). View đã nằm trên sheet thì không hỏi,
    không đặt thêm.
  - Sheet trống có sẵn mang tên đúng loại (G19: `A.4-201 MẶT BẰNG CHỐNG THẤM`, `A.4-101 MẶT BẰNG CHỐNG CHÁY LAN`) thì gợi ý
    số hiệu đó = đặt vào sheet đó, giữ tên / khung tên / tham số; đổi số hiệu = tạo sheet mới (khổ, khung tên, giai đoạn,
    hạng mục như Tag cửa).
  - Mặt bằng giữa vùng vẽ, GIỮ tỉ lệ view (không sửa template), Title on Sheet chỉ điền khi trống; thu trục về sát nhà
    (ViewSpecific, 20 mm giấy) như Tag cửa.
  - Chú thích = drafting view `CHÚ THÍCH - <tên>` cùng tỉ lệ (ô mẫu hatch WC / lô gia + nét vén; hatch ngăn cháy + viền),
    sát góc phải dưới, viewport không tên; chữ chỉ tên vùng, không số liệu.
  - Phần dùng chung: `scripts\dynamo\DatSheet_chung.py`, chép vào 2 file bằng `gop_dat_sheet.py` (không sửa tay khối giữa
    mốc `PHẦN CHUNG ĐẶT SHEET`).
  - Thử Dynamo bản sao G19 (`_tmp\revit_trinhbay\thu2\`): 2 sheet có sẵn được dùng, ngăn cháy 38 ô, bấm lần 2 không đặt
    trùng. Khung viewport kể cả bóng trục 690 mm > vùng vẽ 681 mm (lõi báo CẦN XEM LẠI, ảnh không đè khung tên).
  - Nút đã sinh lại 2026-11-03 tối (Revit phải Reload pyRevit); chưa bấm nút thật, người dùng chưa duyệt (`Cần xác nhận lại`).
  - **Tạo view + template khi tầng chưa có** (người dùng yêu cầu 2026-11-04, ảnh lỗi "Chưa có view mặt bằng chống thấm" trên
    model thật; "tạo view, đặt template như MB định vị cửa"): đứng ở mặt bằng tầng bấm nút → có view đích CÙNG TẦNG thì
    dùng, chưa có thì nhân bản view đang mở thành `MẶT BẰNG CHỐNG THẤM - <tầng>` / `MẶT BẰNG NGĂN CHÁY LAN - <tầng>`,
    loại view riêng cùng tên, template có chữ khoá thì dùng nguyên, chưa có thì tạo template `MẶT BẰNG CHỐNG THẤM` /
    `MẶT BẰNG NGĂN CHÁY LAN` từ template view gốc: Hidden Line, tắt filter chép theo (không xoá), tường + sàn Halftone,
    sàn tắt mẫu tô, ẩn nội thất / Mechanical Equipment / Elevations / Sections (KHÔNG ẩn thiết bị vệ sinh: công cụ ẩn
    từng cái, giữ phễu); crop = khung bao tường + 35 mm giấy. `sh_tao_view` / `sh_crop_theo_tuong` trong
    `DatSheet_chung.py`, `chon_hoac_tao_view` trong 2 công cụ (IN[18]), builder `MOT_CHAM` khoá `tao_view` →
    `chay_tao_view` trong script nút. Thử Dynamo bản sao G19 đã đổi tên template 1.7 / 1.8 (`_tmp\revit_trinhbay\thu6\`):
    tạo 2 view + 2 template, 364 nét + 59 hatch / 38 ô, đặt A.4-201 / A.4-101, bấm lại không trùng. Nút sinh lại
    2026-11-04 08:40; phần script nút (`chay_tao_view`) chưa chạy thử thật (`Cần xác nhận lại`).
  - **Sửa 2026-11-04 09:00** theo lần người dùng bấm trên model thật (TẦNG 3; log `Documents\ARV_Logs\...`, người dùng
    cho đọc): (1) chống thấm dừng vì model không có line style `AV.Nét chống thấm` → nay tự tạo theo G19 (màu 255,0,128,
    nét 1, mẫu nét `AV.Nét Khuất.W1` gạch 1 / hở 0,6); không có kiểu hatch và filter sàn thì tạo `AV_Hatch Chống Thấm WC`
    (ANSI36 45°/1,59) / `Logia` (Chat long 0°/1,27), xám 128 (mẫu chưa có thì tạo nét liền cùng góc / khoảng cách,
    `Cần xác nhận lại`); (2) template công cụ tạo nay có tường / cột / vách + ẩn trục file link y như MB định vị cửa
    (`sh_an_truc_link`, `sh_trinh_bay_btct`, filter `ARV_*` dùng chung với Tag cửa), template tạo trước đó được bổ
    sung khi bấm lại (`sh_chuan_template`, chỉ template tên `MẶT BẰNG CHỐNG THẤM` / `MẶT BẰNG NGĂN CHÁY LAN`);
    (3) hộp thoại ưu tiên khung tên có chữ "khung", bỏ `A1 metric` (ngăn cháy lan TẦNG 3 đã lên sheet A132 với khung
    `A1 metric`, khung mặt bằng 769 mm tràn khổ do trục link). Thử bản sao G19 giả lập (`_tmp\revit_trinhbay\thu7\`):
    tự tạo nét + 2 kiểu hatch, 364 nét / 59 hatch, 38 ô, đặt A.4-201 / A.4-101, template cũ được bổ sung filter.
    Nút sinh lại 09:05; người dùng chưa bấm lại (`Cần xác nhận lại`).
  - **Sửa 2026-11-04 09:15** (thử trên bản sao model thật `A:\...\G19_A_L3-32.rvt` → `_tmp\revit_trinhbay\thu7_L3-32\`,
    người dùng đưa file): model là central file-based, kiểu sàn WC `..._ChongTron_WC1`, lô gia
    `..._Granite300x600_ChongTron Thang rac, KT` (không chữ Logia; `Trát gờ logia` chỉ là dải gờ) → bản 09:05 vẽ 32 WC
    (theo bồn cầu), SÓT 27 lô gia. Nay nhận thêm phòng ướt theo **tên room có sẵn** (`TU_KHOA_ROOM`: WC, vệ sinh,
    phòng tắm, lô gia, ban công; lô gia / ban công → hatch Logia). Thử TẦNG 3: 59 phòng (32 WC + 27 lô gia), 501 nét /
    398,1 m, 59 hatch, ẩn 192 thiết bị, sheet mới A.CT.01 (khung AV-Khung A1), bấm lại không trùng; mặt bằng kể cả trục
    702 mm > vùng vẽ 681 mm (lõi báo CẦN XEM LẠI). Nút sinh lại 09:15; người dùng chưa bấm lại (`Cần xác nhận lại`).
  - **WC + lô gia CHUNG 1 hatch** (người dùng chốt 2026-11-04, ảnh chú thích): mọi phòng ướt vẽ bằng kiểu
    `AV_Hatch Chống Thấm WC` (`HATCH_CHUNG`), chú thích 1 mục "CHỐNG THẤM SÀN WC, LÔ GIA" + nét vén; kiểu `... Logia`
    chỉ còn để nhận hatch cũ (không vẽ trùng) và chú thích view cũ đã có. Thử bản sao TẦNG 3: 59 hatch cùng kiểu, chú
    thích 2 mục, bấm lại không trùng. Nút sinh lại 09:20; G19 thật (đã vẽ 2 kiểu từ trước) không sửa lại.
  - **Bảng ghi chú có Diện tích** (người dùng yêu cầu + duyệt ảnh 2026-11-09, mẫu "Bảng ghi chú"): drafting view
    `BẢNG GHI CHÚ - <tên>` thay chú thích cũ, cột DIỆN TÍCH | KÝ HIỆU | TÊN VỊ TRÍ CHỐNG THẤM / NGĂN CHÁY LAN; diện tích =
    tổng tham số Area các Filled Region cùng kiểu trong view (`sh_dien_tich`, 1 số lẻ), hàng nét vén để trống; chưa đưa
    phần "Lưu ý" / số hiệu chi tiết của mẫu. Bấm lại: bảng đã có thì chỉ sửa chữ ô diện tích; sheet còn view
    `CHÚ THÍCH - ...` bản cũ thì chỉ báo (người dùng tự xoá viewport rồi bấm lại, bảng được đặt mới). Thử Dynamo bản sao
    (`_tmp\revit_dientich\thu1\`): L3-32 TẦNG 3 221,6 m² / 1,1 m² (3 ô có dấu X CAD), G19 119,0 + 109,6 / 11,6 m², đối
    chiếu biên hatch khớp, bấm lại không trùng. Nút ChongTham + NganChay + LanCanLouver sinh lại 09:49 (Lan can chỉ do
    khối chung), Revit phải Reload pyRevit; nút thật chưa bấm thử (`Cần xác nhận lại`).
  - **Nhận phòng ướt theo CAD link** (người dùng yêu cầu 2026-11-11 trên model Site HQV tháp B: "có link cad vào rồi cứ
    dựa theo cad làm"): mặt bằng đang mở có CAD link (ưu tiên CAD "Current view only") → lõi gọi `chay_cho_lisp.ps1` của
    skill `chong-tham-mat-bang` (nổ AEC bản sao + `tim_phong_uot.py`, đúng bộ nhận diện của lệnh CAD CHONGTHAM), đổi bo /
    đảo / nét vén (đã lùi 50, ngắt cửa) sang toạ độ model bằng `GetTotalTransform`, chỉ vẽ vùng `se_ve`; `can_xem` + chỗ
    cần xem chỉ báo. Không dùng sàn / room / thiết bị Revit. Kết quả nhận diện lưu theo (đường dẫn, cỡ, giờ sửa) DWG ở
    `<IN[6]>\cad\` → bấm lại không chạy AutoCAD. View đang mở không có CAD thì tìm CAD đặt riêng cho mặt bằng khác cùng
    tầng; ≥ 2 file khác nhau thì dừng, báo mở đúng mặt bằng (Site Tầng 1 có 2 bản CAD tầng 1: ổ A: ở view `Tầng 1`, Desktop
    ở `Tầng 1(1)`). IN[21] = "Không dùng CAD link" (mặc định tắt; ô bool trống của nút truyền False nên phải đặt nghĩa
    ngược). Nhánh Revit cũ tách thành `nhan_dien_revit`. Máy khác cần AutoCAD + script nhận diện (`<ổ>:\AI\.claude\skills`
    hoặc `<ổ>:\AI\_tools\chongtham_*` do K-TOOL giải nén) + Python có ezdxf (`Cần xác nhận lại`, chưa thử máy khác).
    Thử nút thật trên bản sao Site (`_tmp\ct_cad\`, `ct_chay.py`, hộp thoại: ACD.19.1_MatBangChongTham, 1:200, A1,
    KhungTen_A1 : KienTruc, 19. ChiTietChongTham): Tầng 1(1) 21 phòng / 123 nét → A.CD.19.15; Tầng 2(1) 6 / 33 → A.CD.19.16
    (2 WC 21 m² can_xem); Tầng 3BA 28 / 136 → A.CD.19.17; Tầng 5BA(1) (CAD tầng 4) 54 / 375 → A.CD.19.18 (4 vùng can_xem,
    nhiều lô gia nhận thiếu); bấm lại không trùng; hatch khớp tường link (ảnh `_tmp\ct_cad\kq\`). Tầng 1 khung mặt bằng
    559 mm > vùng vẽ 529 mm. Template ACD.19.1 điều khiển filter → thiết bị vệ sinh trong link chưa ẩn (chỉ báo). Nút sinh
    lại 2026-11-11 11:52, Revit phải Reload pyRevit; người dùng chưa bấm, chưa duyệt (`Cần xác nhận lại`). Bản lõi trước:
    `_backup\ChongTham_VeVenChanTuong_20261111_1139_truoc_cad.py`.
  - **Ngăn cháy lan cũng theo CAD link** (người dùng yêu cầu 2026-11-11 "áp dụng tương tự với ngăn cháy lan"):
    `NganChay_TrucHKT.py` `cad_truc` (ngoài khối PHẦN CHUNG nên Lỗ mở shaft KHÔNG đổi) gọi
    `.claude\skills\ngan-chay-truc-hkt\scripts\chay_cho_revit.ps1` (mới: `dwg_to_dxf.ps1` + `tim_truc_ky_thuat.py
    --khong-excel`; cờ `--khong-excel` mới vì gói `_tools\CHONGTHAM_python` không có openpyxl; JSON dở dang của lần lỗi
    được đổi tên `.loi_<giờ>`, không xoá). Chỉ vẽ ô `se_hatch`, ô `loai` (cabin thang máy) chỉ báo; không quét tường /
    room / ống Revit. IN[21] = "Không dùng CAD link", IN[5] = thư mục log + đệm `cad\`. Thêm cho CẢ 2 nút: view đích có
    sẵn đang TẮT crop thì bật crop theo khung tường (Site: view có sẵn `MẶT BẰNG CHONG CHAY LAN` tắt crop thấy cả CAD hầm
    → khung 12409 × 4555 mm, sheet trống). Thử nút thật trên bản sao Site (`_tmp\ct_cad\nc_chay.py`, hộp thoại:
    ACD.18_MatBangChongChayLan, 1:200, 18. ChiTietChongChayLan, A1, Tầng 1 = `ACD.18.15` đúng như người dùng gõ): Tầng 1
    23 ô (vẽ vào view có sẵn) → ACD.18.15; Tầng 2 18 → ACD.18.16; Tầng 3BA 38 → ACD.18.17; Tầng 5BA (CAD tầng 4) 117 →
    ACD.18.18; bấm lại không trùng; ảnh `_tmp\ct_cad\kq_nc\`. Revit nền 2 lần văng khi chuyển view đầu phiên
    (ArchiveException corruptData, chạy lại thì qua; `Cần xác nhận lại` nguyên nhân). Nút sinh lại 2026-11-11 12:45;
    người dùng chưa bấm (`Cần xác nhận lại`). Bản trước: `_backup\NganChay_TrucHKT_*_truoc_cad.py`,
    `_backup\tim_truc_ky_thuat_20261111_*.py`.
  - Người dùng xem bản sao thử chống thấm + ngăn cháy lan: "có vẻ ổn rồi" (2026-11-11 trưa), sẽ Reload pyRevit và tự bấm
    trên model thật; kết quả bấm thật chưa có (`Cần xác nhận lại`).
  - **Hatch 1 đối tượng / view** (người dùng yêu cầu 2026-11-12: "các đường bo chỉ trong 1 lệnh để kiểm soát diện tích, không
    tách mỗi trục / mỗi WC thành nhiều hatch"): chống thấm + ngăn cháy lan vẽ MỌI vùng của view vào MỘT Filled Region nhiều
    vòng (`sh_ve_hatch_gop` trong `DatSheet_chung.py`, chép bằng `gop_dat_sheet.py`). API KHÔNG sửa được sketch Filled
    Region (`SketchEditScope.Start` báo "Sketch does not support editing") → view đã có ≥ 2 vùng cũ, hoặc vùng cũ + vùng mới,
    thì hộp thoại hỏi gộp (liệt kê id); Yes = tạo 1 vùng chứa đủ biên rồi mới xoá vùng cũ (rã group `ARV_*` cũ), No = giữ
    vùng cũ, vùng mới thành 1 vùng riêng. Vùng trong group không phải của công cụ: không gộp. Vòng chồng / chạm nhau: hợp
    bằng khối đùn + Boolean (chỗ chồng tính 1 lần), trước đó nắn đỉnh lệch < 1 mm (`sh_nan`; Site Tầng 1 có ô CAD cạnh lệch
    0,5 mm làm Boolean lỗi); vùng mới đã nằm trọn trong hatch cũ thì bỏ. Biến môi trường `ARV_GOP_HATCH` = 1 / 0 trả lời sẵn
    khi thử nền. Thử nút thật trên bản sao Site (`_tmp\gop_hatch\`, `gop_chay.py`): ngăn cháy 4 tầng 23 / 18 / 38 / 117 vùng
    → 1 vùng mỗi tầng (3BA 26,20 m², 5BA 48,83 m² khớp tổng cũ), chống thấm vẽ mới 1 vùng (Tầng 1 21 phòng 73,2 m²),
    gộp cũ 21 / 6 / 28 / 54 → 1, chọn No giữ đúng; bấm lại không thêm. Nút ChongTham + NganChay + LanCanLouver (khối chung)
    sinh lại 2026-11-12 12:40, `.dyn` chưa sinh lại; người dùng chưa bấm (`Cần xác nhận lại`). Bản trước:
    `_backup\*_20261112_1125_truoc_gop_hatch.py`.
  - **Sửa nhận diện CAD theo góp ý người dùng 2026-11-12** (ảnh Site: tầng 1 thiếu KT nước "N", tầng 2 thiếu KT nước + phòng
    rác, WC chưa hatch, tầng 3 khu WC công cộng phải hatch hết, thêm phòng rác + đệm rác mọi tầng; ngăn cháy thiếu nhiều
    trục, KHÔNG hatch thang máy): sửa trong 2 skill (`tim_phong_uot.py`, `tim_truc_ky_thuat.py`, chi tiết ở mục "Sửa
    2026-11-12" của SKILL.md; bản trước `_backup\tim_phong_uot_20261112_1107_*`, `tim_truc_ky_thuat_20261112_1118_*`).
    Khoá đệm kết quả CAD trong 2 lõi Revit nay gồm nội dung script nhận diện (sửa script → nhận diện lại). Crop view công
    cụ vừa tạo / vừa bật crop được NỚI cho đủ hatch / nét đã vẽ, thu trục tính cả phần đã vẽ (`sh_mo_crop_theo_ve`,
    `sh_diem_da_ve` trong `DatSheet_chung.py`; trước đó Tầng 3BA hatch bị cắt mép dưới, Tầng 5BA crop 156 × 111 mm vì
    link L5-L15 không nạp được). Thử nút thật bản sao Site (`_tmp\ct_cad\kq\`, `kq_nc\`): chống thấm Tầng 1(1) 29 / 2(1)
    17 / 3BA 42 / 5BA(1) 84 phòng (A.CD.19.15 – .18), ngăn cháy 24 / 33 / 36 / 114 ô (ACD.18.15 – .18; thang máy loại
    23 / 21 / 22 / 2), bấm lại không trùng. Lần thử 12/11 link `2.HQV_A_ThapB_L5-L15.rvt` báo không đọc được (11/11 vẫn
    nạp). Revit nền văng (`Unmarshaller.cpp` 357) ở lần chuyển view đầu khoảng 1/2 số phiên, chạy lại thì qua. Nút
    ChongTham + NganChay + LanCanLouver sinh lại 13:21, Revit phải Reload pyRevit; view đã vẽ bằng bản cũ: nét vén cũ
    giữ nguyên (nút không vẽ lại khi view đã có nét) → muốn vẽ lại thì người dùng tự xoá group `ARV_ChongTham_Ven*`
    cũ. Người dùng chưa duyệt (`Cần xác nhận lại`). Lệnh LISP CHONGTHAM / K-TOOL chưa gộp lại bản nhận diện mới.
    **Khu WC công cộng Tầng 3 = 1 vòng bo** (người dùng khoanh ảnh 2026-11-12 chiều: từ tường cong xuống tường dưới, gồm
    2 bên tường giữa, không tách theo vách ngăn): sửa `khu_wc_chung` trong `tim_phong_uot.py` (chi tiết trong SKILL.md,
    bản trước `_backup\tim_phong_uot_20261112_1651_*`). Bấm nút thật bản sao Site Tầng 3BA (`_tmp\ct_cad\kq_3ba\`,
    `ct_chay_3ba.py`): 39 phòng (khu WC 54,6 m², 1 vùng), 1 Filled Region 232,7 m², A.CD.19.17, bấm lại không trùng;
    Tầng 1 / 2 / 5BA nhận diện không đổi. Không cần sinh lại nút (lõi gọi script skill, khoá đệm theo nội dung script).
    Tối 12/11 thêm vén quanh tường giữa + vách ngang trong khu, bo lùi về mặt trong tường dưới, cửa mặt dựng ≥ 3 m sau tường
    không cắt vén (người dùng vẽ tay "thiếu"; xem SKILL.md): bấm nút thật bản sao Site (chép lại từ ổ A: 18:00, người dùng
    cho phép, sau khi phiên dọn file xoá hết DXF / .rvt trong `_tmp\ct_cad`) Tầng 3BA: 282 nét / 350,1 m, chỉ khu WC đổi;
    ảnh `_tmp\ct_cad\kq_3ba\3BA_khu_WC_ven.png`. Tầng 1 / 2 / 5BA chưa chạy lại với bản này (DXF đã bị xoá).
  - **Chống thấm nhận WC / lô gia theo dấu chân tường khi model chỉ có link** (người dùng "Sửa nút Chống thấm"
    2026-11-18, sau khi agent G19 Side ra 4 tờ chống thấm trống: room WC trong link hở / không có, 64 bồn cầu + sen
    "phòng hở"). Lõi `ChongTham_VeVenChanTuong.py`: model chỉ có link (`CHI_LINK`) mà còn thiết bị vệ sinh ngoài mọi room →
    `QuetTuong` (chép cách quét của `NganChay_TrucHKT.quet_khe`, sửa ở đây không đổi Ngăn cháy lan): lưới 20 mm, dải lõi
    tường (lõi < 30 mm bỏ), cột / vách link KC, vách kính theo tim, Room Separation + lan can (không lan can cầu thang) làm
    vách mỏng; cửa đi / cửa sổ đặt RỜI (không host) + Generic Model tên lam / louver / lan can làm vách theo khung bao (bỏ khi
    khung > 6 m hoặc cả 2 cạnh > 600 mm); nối đầu tường hở ≤ 400 mm → khoang kín chứa thiết bị = WC, biên bám mép lõi. Lô
    gia: khoang kín 1,5 – 15 m² ở phía NHỎ của cửa đi / cửa sổ có tên / kiểu / Type Comments chứa logia / lô gia / ban công,
    phía kia là phòng kín lớn hơn; cửa / lam lô gia ĐẶT RỜI mà chỉ 1 phía kín thì phía kín (1,5 – 15 m²) là lô gia; cửa có
    host mà phía lô gia hở ra ngoài thì chỉ báo; hoặc sát lan can mà phía kia là ngoài nhà. Vòng biên Revit không lùi được
    (bậc lệch nhỏ) thì `nan_bac` rồi lùi lại (chỉ nét vén). Tắt bằng `QUET_TUONG = False`. Biến môi trường `ARV_DUMP_QUET`
    (chỉ để thử) = ghi lưới quét quanh cửa lô gia hở ra JSON. Bản trước
    `_backup\ChongTham_VeVenChanTuong_20261118_0837_truoc_quet_tuong.py` (+ thư mục nút; bản 10:05 giữa chừng – chưa có lam
    đặt rời – KHÔNG được sao lưu riêng). Nút sinh lại 10:47, `.dyn` chưa sinh lại; Revit phải Reload pyRevit. Thử nền nút
    thật trên bản sao G19 Side (`_tmp\hs_agent\02_G19_Side\`): phiên 27 – 29 (bản 10:05) Tầng 3, 4-32 mỗi tầng 32 WC + 10
    lô gia, 8 lô gia hở vì mép ngoài là lam thép `AV-Lam Thép Logia1` (cửa sổ đặt rời, phiên 30 ghi lưới quét tìm ra);
    "Sửa tiếp lô gia hở" (người dùng 2026-11-18) → phiên 34 – 36 (bản 10:47): Tầng 3, 4-32 mỗi tầng 32 WC (64 / 64 thiết bị)
    + 27 lô gia (17 theo cửa trượt, 10 theo lam) / 476 nét / 397,8 m / 209,9 m², không còn báo hở, 4 tờ ĐẠT; Tầng 1 5 WC /
    32 nét / 24,2 m²; Tầng 2 không có thiết bị → trống. Đối chiếu: L3-32 TẦNG 3 nhận theo tên room (04/11) cũng 32 WC + 27
    lô gia. Lỗi đã gặp khi thử: phòng 9 m² sau cửa trượt nhận nhầm lô gia (quy tắc cũ "phía kia hở"), 2 khe 0,1 m² cạnh
    lan can thành lô gia (thêm ngưỡng 1,5 m²), lam đặt rời bị báo nhầm "lô gia hở" (phiên 31 – 33). Revit nền thoát khi
    dựng hình view TẦNG 4-32 ở phiên vẽ 4 tầng liền (có .dmp, chưa rõ nguyên nhân; chia phiên thì qua). Bàn giao bản đủ v3
    `_tmp\hs_agent\02_G19_Side\ban_giao\24_*.rvt` + `28_*.pdf`. Người dùng chưa duyệt ảnh, chưa bấm trên model thật
    (`Cần xác nhận lại`).
  - **Bo vào TƯỜNG THÔ, phủ lớp trát** (người dùng 2026-11-19 tối, ảnh 1 WC G19 Side: "đường bo chống thấm vẫn còn bo sai
    nhiều … phải bo cả vào lớp trát của tường, bo vào lớp tường thô"). Soi bản v6 (`_tmp\hs_agent\02_G19_Side\viec\
    soi_tuong_chong_tham*.py` + `ve_hinh_wc.py`: so từng cạnh biên Filled Region với lớp của tường link song song, vẽ hình
    từng WC): tầng 3 / 4-32 33 / 428 cạnh còn trên lớp trát, tầng 1 1 chỗ lồi 70 mm. `QuetTuong` sửa 3 chỗ: (1) dải chặn =
    lớp THÔ (`q_la_hoan_thien`: bỏ Finish1 / Finish2 / Membrane + vật liệu tên có trát / plaster / ốp lát – `LOP_HOAN_THIEN`,
    `VL_HOAN_THIEN`), không theo ranh giới lõi khai trong kiểu tường; tường chỉ có lớp hoàn thiện không chặn; (2) `q_keo_noi`
    kéo dải ở chỗ nối chỉ tới MẶT THÔ xa của tường nối (bản cũ kéo nửa bề dày cả trát → lồi 7 – 15 mm ở chỗ vách ngăn nối chữ
    T); bẫy: `_LkViTri.get_ElementsAtJoin` đã trả `LkPT` (Id giả) – dùng thẳng `Id.Value`; (3) `_chia`: mỗi cạnh lưới bám
    TỪNG ĐOẠN mép vách gần nhất (≤ 1 ô), đổi mép thì có bậc. Bàn giao tối 19/11 `ban_giao\44_*.rvt` – `46_*.md` VẪN SAI
    (người dùng 2026-11-20, ảnh góc hộp kỹ thuật + nét đỏ: "còn sai rất nhiều … rất nhiều vị trí chưa bo vào lớp tường thô").
    **Nguyên nhân gốc (2026-11-20): `Location.Curve` của tường LUÔN là tim tường, KHÔNG theo tham số Location Line**
    (`WALL_KEY_REF_PARAM`) – so mặt khối thật 454 tường G19 Side (`viec\soi_tuong_hinh.py`): mọi tường đối xứng ±W/2 quanh
    đường này. Lõi cũ dời dải lõi / dải thô theo Location Line → lệch tới W/2 (WB 15-95 đặt theo mặt lõi: 55 mm; vách KC
    150 – 200 mm). Script soi tối 19/11 dùng cùng công thức nên báo "đúng" → **kiểm vị trí tường phải theo mặt khối thật**
    (`soi_tuong_chong_tham_2.py` đã sửa) và kiểm phía mặt ngoài bằng `HostObjectUtils.GetSideFaces(…, Exterior)`
    (`soi_mat_ngoai.py`: 160 / 160 ở +Orientation). Sửa `q_loi_tuong`: tâm dải thô = tim + (W/2 − lớp ngoài − dày thô / 2)
    theo Orientation. Biến thử `ARV_DUMP_VAT_CHAN` = ghi mọi vật chặn khi quét ra JSON (`viec\ve_vat_chan.py`). Chạy lại từ
    rvt\60 (phiên 75 – 77): 4 tờ ĐẠT, tầng 1 5 WC / 30 nét / 25,7 m², tầng 3, 4-32 59 phòng / 424 nét / 212,0 m²; soi theo
    mặt khối thật tầng 1 23 / 23 cạnh đúng, tầng 3 291 đúng / 2 dải 144 × 50 mm ở góc vách KC (`Cần xác nhận lại`); file 44
    đo lại: tầng 1 0 / 21 đúng, tầng 3 182 / 298. Nút sinh lại 2026-11-20 08:47, `.dyn` chưa sinh lại; bản trước
    `_backup\ChongTham_VeVenChanTuong_20261119_2024_truoc_tuong_tho.py` (+ thư mục nút). Hướng room (CoreBoundary) chưa
    đổi. Bàn giao `ban_giao\47_*.rvt` – `49_*.md` (lượt 1, chưa có ngăn cháy / lan can vẽ lại). **`NganChay_TrucHKT.py` +
    `LoMo_ShaftOpening.py` cùng công thức dời theo Location Line** – đã sửa 2026-11-20 chiều (lượt 2, xem mục Ngăn cháy lan). Revit phải Reload pyRevit; người
    dùng chưa duyệt (`Cần xác nhận lại`).
    **Lần 3 (2026-11-20 trưa, người dùng 2 ảnh WC tầng 1 file 47: "tầng 1 còn sai nhiều")**: lỗi KHÔNG ở nút – link kiến trúc
    `G19_A_B2-L2` các phiên dùng là bản chép 16/11, bản ổ A: đã sửa (tường WC dời / mỏng 30 – 45 mm; nhận ra vì nét bê tông của
    link KC nạp thẳng ổ A: trùng, nét kiến trúc lệch). Người dùng cho chép bản hiện tại (`rvt\81_*`, Mark VK đặt lại → `rvt\82_*`,
    số VKT tầng 1 dịch 1 số – lượt 3 làm lại chi tiết vách kính). Soát bằng NÉT REVIT VẼ: xuất DXF view chống thấm
    (`_tmp\hs_agent\02_G19_Side\viec\xuat_dxf_chong_tham.py`) + `soi_dxf_chong_tham.py` (A-WALL / S-COLS = mặt thô,
    A-WALL-FNSH = trát / ốp; OK / LẤN / HỤT / TRỐNG mỗi 25 mm). Soi thấy thêm lỗi có từ trước ở mép lô gia tầng 3 / 4-32: bo theo
    lan can / lam, chưa vào gờ bê tông `VBT-120` cao 150 mm dưới đó → sửa lõi: (1) tường đứng trên sàn thấp hơn mặt cắt quét
    (đỉnh ≥ sàn + `QUET_TUONG_THAP_MIN_MM` 100, đáy ≤ sàn + 200) là tường thô; (2) cửa / lam đặt rời có tâm khung bao nằm trên
    dải thô của tường / gờ thì không làm vật chặn (`tren_tuong_tho`); (3) đầu tường đã chạm kín vật chặn trên cả bề rộng dải thì
    không nối tiếp (hết "2 dải 144 × 50 mm" góc vách KC có từ v6). Nút sinh lại 2026-11-20 12:16 (`.dyn` chưa sinh lại), bản trước
    `_backup\ChongTham_VeVenChanTuong_20261120_1143_truoc_tuong_thap.py` (+ thư mục nút). Phiên 94 – 96 từ rvt\60: tầng 1 5 WC /
    25,8 m², tầng 3, 4-32 32 WC + 27 lô gia / 212,7 m², 4 tờ ĐẠT, soi DXF 0 cạnh hụt / lấn. Bàn giao `ban_giao\50_*.rvt` –
    `52_*.md` (thay 47 – 49). Bài học: trước mỗi lượt dùng bản chép link thì so ngày sửa với bản ổ A: (memory `link-ban-sao-cu`).
    **Người dùng duyệt lượt 1 (file 50) 2026-11-20 15:40: "ok rồi đấy chuyển sang ngăn cháy lan đi"** → lượt 2 Ngăn cháy lan.
- **Hỏi View template + Tỉ lệ, KHÔNG tự tạo template** (người dùng yêu cầu 2026-11-05, áp cho 5 nút Chống thấm, Ngăn cháy
  lan, Định vị + tag cửa, Định vị lan can louver, Tường xây):
  - Hộp thoại `arv_hoi_sheet._bang(tpl_view=...)` thêm 2 ô ngay sau ô "Đặt lên bản vẽ": View template (template mặt bằng
    của dự án + `<Không dùng view template>`) và Tỉ lệ. Chọn template thì ô Tỉ lệ lấy tỉ lệ của template; template khoá
    tỉ lệ thì ô bị khoá ("theo template"), không sửa template (người dùng chốt).
  - Mặc định: view đích cùng tầng đã có → template / tỉ lệ của view đó; không thì lựa chọn lần trước; không thì template
    có chữ khoá. View đã nằm trên sheet → ô bản vẽ bị khoá, chỉ chọn template / tỉ lệ.
  - Lõi: chống thấm / ngăn cháy IN[19] / IN[20], lan can IN[25] / IN[26], tag cửa IN[28] / IN[29] (+ IN[6] = False: không
    tạo template "(ẩn nội thất)"; tỉ lệ chọn thay tỉ lệ cố định 1:100, không bỏ quyền điều khiển tỉ lệ của template),
    tường xây IN[2] / IN[3] (1 tỉ lệ). `sh_ap_tpl_tl` / `sh_tao_view(..., ten_tpl, ti_le)` trong `DatSheet_chung.py`;
    `ap_tpl_tl` trong `TagCua_TuDong.py`. Không còn tạo template `MẶT BẰNG CHỐNG THẤM / NGĂN CHÁY LAN / ĐỊNH VỊ CỬA /
    ĐỊNH VỊ LAN CAN, LOUVER`, không bổ sung filter `ARV_*` vào template (`sh_chuan_template` không làm gì). View mới vẫn
    tạo loại view riêng + crop theo tường + thu trục. Template người dùng chọn ẩn tag cửa thì lõi chỉ báo.
  - Bẫy: `.dyn` thêm ô nhập bằng `_tmp\tpl_tl\them_in_dyn.py` (giá trị ô IN vượt số ô của inputs.json làm
    `run_button` lỗi chỉ số → phải có chú thích `# IN[n]` đầu file .py rồi sinh lại nút). Bỏ template khỏi view đích mà
    tên view không có chữ khoá thì lần bấm sau không nhận ra view đó (tạo view mới).
  - Thử nút thật qua journal (nút `ARVTestTL`, `_tmp\tpl_tl\`, hộp thoại vẽ ra PNG ở `kq\` / `kq2\`): G19 chống thấm
    gán `Floor Plan` + 1:150 đặt A.4-201; ngăn cháy chọn template khoá `0.1 Mặt Bằng Tổng Thể` → ô khoá, view 1:200;
    tag cửa tạo view mới `Floor Plan` 1:100, tag 94 + 44 (template này hiện ký hiệu mặt đứng nên khung tràn khổ, lõi
    báo); lan can tạo view không template 1:125; L3-32 ngăn cháy TẦNG 3 tạo view mới + template chọn 1:150, 59 ô; tường
    xây `TC.04.MatBangTuongXay` (khoá 1:150) → view 1/150, A.TX.01 (10 chữ dim còn chồng). Số template trước = sau
    (G19 57, L3-32 52). Tường xây trên G19 dừng vì thiếu dim type (có từ trước). Nút sinh lại 2026-11-05 14:15, Revit
    phải Reload pyRevit; người dùng chưa bấm thử (`Cần xác nhận lại`).
- `LoMo_ShaftOpening.dyn` (2026-10-28): tạo **Shaft Opening** cho mọi trục / hộp kỹ thuật trên **mặt bằng tầng đang mở**, nhận trục giống hệt Ngăn cháy lan (hàm `tim_truc` trong khối `PHẦN CHUNG` của `NganChay_TrucHKT.py`), biên = mép tường thô; Base Constraint = Top Constraint = level mặt bằng, Base Offset -100, Top Offset 1500 mm (người dùng chốt); bấm lại không tạo trùng. `LoMo_ShaftOpening.py` là FILE GỘP bằng `scripts\dynamo\gop_lomo_shaft.py` từ `LoMo_ShaftOpening_nguon.py` + phần chung, không sửa tay. Nút một chạm `Archivina` → `HS TKBVTC` → `Lỗ mở shaft` (`MOT_CHAM` từ khoá rỗng = mặt bằng tầng đang mở) **đã bỏ khỏi tab 2026-11-12** (người dùng yêu cầu): dòng `LoMoShaft` trong `BUTTONS` / `MOT_CHAM` của builder để dạng chú thích, thư mục nút ở `_backup\LoMoShaft.pushbutton_20261112_1946\`; graph + `.py` vẫn còn; Revit phải Reload pyRevit mới mất nút. Thử bản sao G19 Tầng 1: 38 lỗ mở, đọc lại đúng ràng buộc / offset; bản lưu `_tmp\pyrevit_lomo\G19_lo_mo_ngan_chay_thu.rvt`. **Đã tạo lên G19 thật 2026-10-28 10:04** (Tầng 1, 38 lỗ mở, đọc lại đúng Base Tầng 1 / -100, Top Tầng 1 / 1500; bản trước `_backup\G19_20261028_1003.rvt`, graph `_tmp\revit_g19_goc\chay_g19_lomo.dyn`). Người dùng chưa duyệt trong Revit (`Cần xác nhận lại`).
- **Dấu X lỗ mở** (người dùng chốt 2026-10-28): mỗi shaft opening có 2 Symbolic Line chéo. API KHÔNG tạo được Symbolic Line trong file dự án (`NewModelCurve` trong sketch luôn là nét biên; Symbolic Line = `ModelLine` trong sketch mang line style khác `<Sketch>`) → chép 2 nét X từ một shaft MẪU vẽ tay (`SketchEditScope` + `CopyElements` + `SetGeometryCurve`), phải `ForceCloseTransaction` trước `SketchEditScope.Start`. G19 thật 2026-10-28 10:28: gắn X cho 38 lỗ, mẫu = shaft 1063635 người dùng vẽ tay tại khe (7000, 29950), trùng chỗ shaft 1063177 của công cụ → người dùng yêu cầu xoá 1063177, đã xoá 10:30 (còn 38 shaft, bản trước `_backup\G19_20261028_1030.rvt`; shaft mẫu 1063635 Base Offset -150 → người dùng yêu cầu đặt -100, đã sửa 10:33, bản trước `_backup\G19_20261028_1032.rvt`); bản trước `_backup\G19_20261028_1024.rvt`.
- **1 shaft cho cả tầng** (người dùng chốt 2026-10-28 11:00, mẫu tự vẽ: "1 lệnh shaft openings để dễ kiểm soát"): nút Lỗ mở shaft gộp mọi trục của tầng thành các vòng biên trong MỘT Shaft Opening (tầng đã có shaft Base = Top = level đó thì thêm vòng vào shaft nhiều vòng nhất), dấu X mỗi vòng. Người dùng đã tự xoá 38 shaft lẻ và vẽ shaft 1064060 (2 vòng + X). G19 thật 11:04: thêm 36 vòng + 36 X vào 1064060 → 38 vòng, 76 nét X, -100 / 1500; bản trước `_backup\G19_20261028_1102.rvt`.
- `TagCua_TuDong.dyn` (2026-11-02, skill `tag-cua-revit`, quy tắc + bẫy xem skill; **từ 2026-11-13 tag mặc định là `AV-Tag-DOOR` / `AV-Tag-DOOR_CuaSo` + cách xếp lại, tag 2 ô dưới đây chỉ còn khi bật IN[30]** – xem mục "Nút `Định vị + tag cửa` của Archivina cũng đổi sang `AV-Tag-DOOR`" ở phần nút Hồ sơ đã duyệt): tự tag cửa đi `AV_Door Tag`, cửa sổ `AV_Window Tag` trên mặt bằng đang mở; **bản 2 theo góp ý người dùng 2026-11-02 trưa**: (1) không tag đối tượng Type Comments `Louver` (tag cũ trên đó chỉ xoá khi bật ô Xoá), (2) tag ưu tiên NGAY GIỮA cửa (cửa đi phía không mở cánh, cửa sổ phía ngoài), không đè cửa / cánh mở / tường / chữ, (3) tag lệch khỏi giữa cửa thì có leader gắn vào cửa, (4) tag hiện đúng Type Mark: bỏ tiền tố `S3.` bằng cách thay nhãn trong family bằng nhãn Type Mark trơn chép từ family tag cùng hạng mục (`AV_Door Tag_Full` / `AV_Window Tag_Full`) vì Revit 2027.3 không sửa được Prefix nhãn qua API; nội thất ẩn bằng view template mới `<gốc> (ẩn nội thất)` (không sửa template gốc); EI chưa có cách hiện (`Cần xác nhận lại`); bấm lại không trùng, ô "Đặt lại" dời tag cũ. **Nút một chạm** `Archivina` → `HS TKBVTC` → `Tag cửa`. Thử bản sao G19: G19 sạch 93 cửa đi + 44 cửa sổ (34 leader), không đè; bản sao đã tag bằng bản 1: bỏ tiền tố 3 family, xoá 17 tag lam, dời 137 tag. Ảnh `_tmp\pyrevit_tagcua\Tang1_tag_cua_v2_*.png`. Người dùng chưa bấm thử bản 2 (`Cần xác nhận lại`).
- **Gộp 2026-11-03** (người dùng yêu cầu): nút `Archivina` → `HS TKBVTC` → **`Định vị + tag cửa`** (thư mục nút `TagCua`)
  = tạo / mở `MẶT BẰNG ĐỊNH VỊ CỬA - <tầng>` rồi tag trên đó (`TagCua_TuDong.py` IN[16] – IN[18]); template ẩn thêm
  Mechanical Equipment. Nút `MB định vị cửa` riêng đã bỏ (chuyển vào `_backup\`). Thử bản sao G19 OK, đã build; người
  dùng chưa bấm thử (`Cần xác nhận lại`). Tag khung 2 ô "mã / rộngXcao" (mm, lấy Width / Height, như mẫu CAD):
  **người dùng duyệt ảnh + build 2026-11-03** (IN[19] bật); nhãn mm chép từ `lib\tag_cua\ARV_TagNguon_Door / _Window.rfa`
  (dựng từ family `AV-Tag-Window-Lomo` của file FPT P4 L1-L2 vì API không tạo / đổi định dạng nhãn), xem skill.
  **Đặt lên bản vẽ** (người dùng duyệt ảnh + build 2026-11-03, IN[21] – IN[27]): bấm nút → hộp thoại
  `lib\arv_hoi_sheet.py` (móc `hoi` trong `MOT_CHAM` của builder) hỏi đặt lên bản vẽ / giai đoạn / hạng mục (gõ mới =
  thêm) / khổ A1 – A0 + khung tên / số hiệu / tên → tạo sheet (cấp nhóm đọc từ Project Browser), 2 bảng thống kê cửa
  đi / cửa sổ của tầng ở góc phải dưới, tỉ lệ lớn nhất vừa khổ (đo viewport thật, đặt TRƯỚC khi tag), viewport có tên
  view. Thử bản sao G19: sheet A.DVC.01, 1:125, bảng gọn trong khung.
  **Sửa theo lần người dùng chạy trên model thật G19_A_L3-32 (2026-11-03 chiều, duyệt + build):** mặt bằng GIỮA khổ
  giấy, tỉ lệ ưu tiên 1:100 (chỉ lùi khi không vừa, chạm bảng thì chỉ báo); tag xoay theo phương tường, khung 14 × 7 mm
  chữ 2 mm (family đã sửa cỡ cũ tự chỉnh lại); loại view `MẶT BẰNG ĐỊNH VỊ CỬA` → mục `Floor Plans (MẶT BẰNG ĐỊNH VỊ CỬA)`;
  template ẩn Elevations + filter `ARV_Ẩn trục file link` (Grids, loại trục khác loại trục file hiện tại; API không tắt
  được Grids của link theo view). Model thật có link KC `G19_S_L2-32` (đã load).
  **Lần 3 (2026-11-03 tối, người dùng "có vẻ OK", build):** tỉ lệ CỐ ĐỊNH 1:100; tag gần cửa, KHÔNG đè hình (sát mặt
  tường giữa cửa → phía kia → lưới gần ≤ 8 mm giấy, leader ngắn; bỏ cách đặt trên ô cửa); thu trục của file về sát nhà
  (2 đầu ViewSpecific, cách tường 20 mm giấy); bảng thống kê sát góc khung (đáy chạm khung dưới, mép phải chạm dải khung
  tên); nền chữ tag Opaque. `arv_hoi_sheet.py` nay dùng chung với nút Chi tiết cửa (`_bang`), giữ `hoi(doc, view)`.
  **Tường / cột / vách như mẫu (2026-11-03 21:00, duyệt ảnh + build):** tường xây Halftone không tô, vách BTCT (Structural
  Usage khác Non-bearing hoặc tên loại chứa BTCT / VBT / WS_ / Concrete / Bê tông) + cột tô đặc xám 100 viền đen, bằng 3
  filter `ARV_*` (màu ghi đè theo hạng mục Walls không hiện trong Revit 2027.3); template ẩn thêm Sections; template đã
  có filter `ARV_Vách BTCT` thì giữ nguyên. Chưa thử với link KC thật (`Cần xác nhận lại`).
  **Không tag cửa nhôm, cửa lam thép (người dùng chốt 2026-11-09; chỉ xét Type Comments, không theo tên family):** Type
  Comments chứa `Louver`, `Cửa nhôm` hoặc `Cửa lam thép` (mẫu `CỬA LAM THÉP LOGIA CĂN HỘ`) thì không tag, không vào
  bảng thống kê trên sheet (không phân biệt hoa thường / dấu). Thử bản sao G19, gán tạm Type Comments: 94 đối tượng bị loại,
  61 tag, ô trống vẫn tag, bấm lại không trùng. Bản sao HQV Tầng 5BA (05/11) không có loại nào ghi `Cửa nhôm` dù có family
  `CuaNhom_1Canh_MoQuay`. Nút sinh lại 14:47; người dùng chưa bấm thử (`Cần xác nhận lại`).
  **Tăng tốc (người dùng báo chậm 2026-11-09):** tạo hết tag rồi Regenerate 1 lần, cô lập tạm cửa đi + cửa sổ trong lúc tạo tag
  (không gồm hạng mục tag), xong trả view. Bản sao HQV tháp B Tầng 5BA, 195 tag: lõi 496 s → 27 s, 195 tag khớp bản cũ. Nút
  sinh lại 11:38, Revit phải Reload pyRevit; người dùng chưa bấm thử (`Cần xác nhận lại`). Bẫy: không chạy `build_dyn.py` cho
  TagCua (mất IN[28] / IN[29]), xem skill.
- `MatBang_DinhViCua.dyn` (2026-11-02 chiều, ĐÃ GỘP vào Tag cửa 2026-11-03; quy tắc trong skill `tag-cua-revit`):
  - Chức năng: nhân bản mặt bằng đang mở (không kèm chú thích) thành `MẶT BẰNG ĐỊNH VỊ CỬA - <tầng>` và gán template
    `MẶT BẰNG ĐỊNH VỊ CỬA`.
  - Template chưa có thì tạo từ template của view gốc: tường + sàn Halftone, sàn tắt mẫu tô (như ảnh mẫu = view
    template 1.8), cửa đi / cửa sổ nét đậm (`Cần xác nhận lại`), ẩn nội thất + thiết bị vệ sinh.
  - Template đã có thì dùng nguyên; view đã có thì chỉ mở. Tag cửa trên view này không tạo thêm template.
  - Nút một chạm cũ `MB định vị cửa`: đã bỏ, dùng nút `Định vị + tag cửa`.
  - Thử bản sao G19 OK (`_tmp\revit_mbcua\thu3\`). `ApplyViewTemplateParameters` làm Revit 2027.3 lỗi nặng: không
    dùng.
  - Người dùng chưa duyệt (`Cần xác nhận lại`).
- `ChiTietCua_TuDong.dyn` (2026-11-03, skill `chi-tiet-cua-revit`, quy tắc + bẫy xem skill):
  - Chức năng: chọn 1 cửa đi / cửa sổ → mặt bằng (callout), mặt đứng (nhìn từ ngoài nhà), mặt cắt 1/25 + dim tổng, đặt
    vào ô trống tiếp theo của sheet `CHI TIẾT CỬA` (A1 chia 6 ô, dải dưới ô để người dùng tự điền thông tin cửa); mỗi
    type 1 lần; template `CHI TIẾT CỬA - ...` tạo từ template 1/25 có sẵn.
  - Chỉ dùng sheet có group `ARV_ChiTietCua_Luoi`, không đụng sheet người dùng tự làm.
  - Nút một chạm: `Archivina` → `HS TKBVTC` → `Chi tiết cửa` (chọn cửa rồi bấm; MOT_CHAM `khong_view` trong builder).
  - Bản 2 (người dùng yêu cầu 2026-11-03 tối, ảnh mẫu): mặt bằng XOAY theo mặt đứng (ngoài nhà ở dưới), mặt đứng
    CHỈ CÓ CỬA, level ẩn → nét đứt cốt sàn + chữ `CỐT SÀN HOÀN THIỆN <phòng>` có mũi tên ở trái mặt cắt.
  - Bẫy: `CreateSection` nhìn theo +BasisZ, mặt cắt ở Min.Z; crop callout = phần tử hạng mục "Views" id view - 1;
    dim vào phần tử bị ẩn thì mất.
  - Thử bản sao G19 OK (7 cửa, 2 sheet; nút thật bấm qua ARVTestCT; `_tmp\revit_ctcua\thu3\`, `_tmp\pyrevit_ctcua\kq\`).
    Nút đã sinh lại 2026-11-03 18:40 (Revit phải Reload pyRevit mới dùng bản 2).
  - Bản 3 (người dùng yêu cầu 2026-11-03 19:00): viewport `AV-Title No Line`, kiểu view riêng Floor Plan `CT CỬA` /
    Section `MẶT CẮT CỬA`, ẩn level cả mặt cắt (Level lấy toàn dự án), chữ đúng `CỐT SÀN HOÀN THIỆN`, nét đứt cốt sàn
    suốt ô vẽ trên sheet, mặt bằng chỉ cửa + tường và trùm hết cung mở; khung callout các cửa ẩn trong nhau. Nút sinh
    lại 19:49, thử nút thật OK; người dùng chưa bấm thử (`Cần xác nhận lại`).
  - Bản 4 (người dùng yêu cầu 2026-11-03 20:00): chọn NHIỀU cửa rồi bấm → bảng hỏi giai đoạn / hạng mục / khổ giấy /
    số hiệu / tên bản vẽ (`lib\arv_hoi_sheet.py` → `hoi_chi_tiet_cua`, chung `_bang` với Tag cửa; `hoi` của Tag cửa
    giữ nguyên) → làm lần lượt, 1 TransactionGroup; level mặt cắt ẩn thêm theo hạng mục. Builder: nhánh `khong_view`
    gọi `HOI(doc, view, uidoc)`. Thử nút thật trên bản sao G19: 7 cửa + 1 tường → A.CD.01 (6 ô) + A.CD.02, giai đoạn
    TKCS, bấm lại gợi ý A.CD.02; `_tmp\pyrevit_ctcua\kq\`. Người dùng chưa bấm thử (`Cần xác nhận lại`).
  - Nét cắt trên mặt đứng (2026-11-03 tối): vạch đậm + `1` trên / dưới cửa tại mặt phẳng cắt, mặt cắt đổi tên
    `MẶT CẮT 1-1`; không dùng ký hiệu section Revit (làm vượt ô). Thử Dynamo bản sao G19 OK, nút đã sinh lại.
    2026-11-04: vết cắt = ký hiệu SECTION Revit của mặt cắt (kiểu `MẶT CẮT CỬA` đổi sang tag có đầu `AV_Section Detail`,
    tên `MẶT CẮT n-n` theo số chi tiết), dim ngang mặt đứng xuống chân, mặt bằng vách kính có chuỗi dim đố. Thử Dynamo
    + nút thật trên bản sao (G19 7 cửa vừa ô, VK); người dùng chưa xem (`Cần xác nhận lại`).
  - Vách kính (người dùng yêu cầu 2026-11-03 tối "áp dụng cho cả vách kính"): chọn curtain wall (hoặc tấm / đố / cửa
    của vách) → cùng 3 view `CT VÁCH KÍNH <Mark> - ...`, mỗi Mark 1 lần; dim chuỗi theo lưới đố + tổng; mặt cắt qua ô
    cửa sổ → ô cửa đi → ô kính giữa; GIỮ 1/25 (người dùng chốt 2026-11-04), không lọt 1 ô thì chiếm khối 2 / 3 / 4 / 6 ô
    trên sheet mới (lưới bỏ nét chia trong khối).
    Thử bản sao `file vach kinh.rvt` (`_tmp\revit_ctcua\thu3\VK.rvt`) + nút thật (`_tmp\pyrevit_ctcua\kq_vk\`):
    T1-VK.11 9 m → cả tờ, T2-VK.05 11 m → 1 hàng 3 ô, đủ dim; T1-VK.12 54 m vượt khổ (báo). Cửa G19 vẫn như cũ. Nút
    sinh lại 2026-11-04; người dùng chưa xem bố cục khối ô (`Cần xác nhận lại`).
  - **Vách kính trong link hiện đủ trên mặt đứng** (người dùng báo 2026-11-15, Site HQV `CT VÁCH KÍNH DVKT1-01`: mặt đứng
    chỉ còn cửa đi): template `(LINK)` ẩn hạng mục Walls làm mất đố + kính → template riêng `CHI TIẾT CỬA - MẶT ĐỨNG
    (LINK VÁCH KÍNH)` giữ Walls, tường thường ẩn bằng filter `ARV_Ẩn tường thường (link)` (Width > 1 mm); bấm lại vách
    đã làm thì view mặt đứng đổi sang template mới; vách tạo mới có thêm chuỗi dim đố (nét ẩn). Chi tiết + cách thử trong
    skill. Thử nền nút thật bản sao Site (`_tmp\ctcua_vk_link\kq_A\` lỗi cũ, `kq_B\` đã sửa). Nút sinh lại 2026-11-15
    12:09 (bản trước `_backup\*_20261115_*_truoc_vk_link*`), `.dyn` chưa sinh lại; Revit phải Reload pyRevit; người dùng
    chưa bấm (`Cần xác nhận lại`).
  - **2026-11-18 (người dùng gửi mẫu A.CD.22.13 / A.19.36, khoanh ảnh G19 Side "trình bày vẫn còn xấu")** – chi tiết
    trong skill (quy tắc 11, 12): cửa có Fire Rating (EI60…) và cửa thang máy (tên family / type / Type Comments /
    Description / Model có "thang máy" / "elevator" / "lõi thang", trừ "thang bộ"; G19 Side E32, E33, 40 =
    `Pix_KC_Cua_LoiThang_*`), louver (chữ "louver" / "louvre", đúng từ "lam", Mark tiền tố LV; G19 Side lam thép lô gia
    42 tính là louver – `Cần xác nhận lại`) KHÔNG triển khai (báo bỏ qua); khung nhìn sát cửa, dim mm
    đen cách hình 6 mm, dải thông tin dưới ô điền KÝ HIỆU (Type Mark / Mark vách) + KÍCH THƯỚC (mm), VẬT LIỆU / GHI CHÚ để
    trống. Rồi "tách riêng chi tiết cửa và chi tiết vách kính, chi tiết vách kính sắp xếp theo thứ tự và theo tầng":
    vách kính lên bản vẽ RIÊNG `CHI TIẾT VÁCH KÍNH <TẦNG>` mỗi tầng (IN[18] – IN[22]: khung tên / tên / số hiệu / giai đoạn
    / hạng mục, trống = như cửa; số hiệu trống = bắt đầu từ số hiệu chi tiết cửa), thứ tự (người dùng chốt) vách kính
    theo tầng + Mark (so số tự nhiên) → cửa đi → cửa sổ theo Type Mark, vách kính chỉ xếp tiếp vào tờ cuối của tầng; hộp
    thoại có thêm bảng "Chi tiết vách kính" khi có chọn vách kính. Ô chật (G19 Side DW05-G cụm 215 – 220 / ô 218 mm,
    tên "MẶT BẰNG" + tỉ lệ ~13 mm chạm dải thông tin): tên mặt bằng đặt bên phải mặt bằng (`GetLabelOutline`), lề trên 3 mm. "Mỗi tầng tờ riêng" là cách Claude hiểu "theo tầng" (`Cần xác nhận lại`). Agent `chay_hs.py`: khoá
    `so_vk` / `ten_vk`, `them_in` áp cả cho Chi tiết cửa, có IN[0] thì không bắt chọn theo Mark, so tầng theo `.Value`.
    Thử nền nút thật bản sao file mẫu vách kính (`_tmp\ctcua_tach_vk\`, 3 vách dựng thêm trên Tầng 2 / 3 chỉ để thử): 6
    vách chọn xáo trộn → A.CD.01 – .03 `… TẦNG 1` (T1-VK.02, .10, .11), A.CD.04 `… TẦNG 2` (T2-VK.01, .03 cùng tờ),
    A.CD.05 `… TẦNG 3`; bấm lại thêm T1-VK.05 → A.CD.06, T1-VK.10 báo đã có. G19 Side (`_tmp\hs_agent\02_G19_Side\`,
    phiên 40 – 45 trên bản sao rvt\05): phiên 45 1 lần bấm 8 đối tượng xáo trộn Tầng 1 + 3 → bỏ E32 (thang máy), 42 + 52
    (louver; 52 Type Comments "Cửa sổ mở lật+ Vách kính cố định+ Louver" – `Cần xác nhận lại`), VKT1-10 → A_TC.14.01
    `CHI TIẾT VÁCH KÍNH TẦNG 1`, DW01 / DW04 / DW05-G / cửa sổ 37 → A_TC.14.02 `CHI TIẾT CỬA`. Sửa kèm: đọc id IN[0]
    bằng `int(float())` làm lệch id ghép 17 chữ số của phần tử link (có từ trước) → đọc thẳng `int()`. Cửa sổ 37 (link LỒNG
    `G19_A_L3 : G19_A_L3-32.AP1`) mặt đứng chỉ khung, mặt bằng trống (người dùng báo): Revit chưa dựng hình link trong view
    vừa tạo → lõi gán lại template (bỏ → Regenerate → gán lại) cho 3 view của cửa / vách trong link; phiên 49 hiện đủ, tờ
    ĐẠT. Nút sinh lại 2026-11-18 16:45 (23 ô), `.dyn` chưa sinh lại; bản trước `_backup\*_20261118_1437_truoc_tach_vach_kinh*`,
    `_backup\*_20261118_1213_truoc_trinh_bay_sach*` (+ các bản 1514 / 1551 / 1601 / 1610 / 1645 giữa chừng). Revit phải Reload
    pyRevit; người dùng chưa bấm, chưa duyệt (`Cần xác nhận lại`).
    **Chạy lại toàn bộ G19 Side bằng bản 16:45** (người dùng "Chạy lại chi tiết cửa", 18 – 19/11; phiên 53 – 58 trên bản sao
    rvt\05): 13 vách kính → A_TC.14.01 – 04, 06 – 14 (mỗi vách 1 tờ: khối 2 × 2 không lọt cột còn lại của tờ cuối; 14.05 là tờ
    trống có sẵn → nút nhảy qua), 8 cửa đi + 5 cửa sổ → 14.15 – 17; bỏ 22 cửa Fire Rating, 2 cửa thang máy, 6 louver (42 – 44,
    52, SA.L1, SA.L2); 4 / 17 tờ KHÔNG ĐẠT (khung viewport chồng / tràn 1 – 15 mm). Mỗi cửa 8 – 15 phút; 43 cửa 1 lần bấm thì
    máy tắt đột ngột (Kernel-Power 41) → chia 3 lần bấm, mỗi lần lưu file. Bàn giao bản đủ v5
    `_tmp\hs_agent\02_G19_Side\ban_giao\34_*_v5.rvt` – `38_*_v5.pdf` (kèm chống thấm, ngăn cháy lan Tầng 3 / 4 nay 55 ô /
    19,7 m², lan can louver vẽ lại). Người dùng chưa duyệt (`Cần xác nhận lại`).
    **Tờ vách kính XẾP LIỀN** (người dùng 2026-11-19 chiều "XẾP CHẶT VÁCH KÍNH HƠN"; chi tiết + bẫy trong skill mục 12):
    `XEP_LIEN_VK` – tờ vách kính không kẻ sẵn lưới 6 ô, mỗi vách rộng theo cụm view (lọt 1 ô thì đúng 1 ô, to hơn thì cụm +
    8 mm lề mỗi bên), 1 – 2 hàng, xếp tiếp theo thứ tự Mark vào tờ vách kính cuối của tầng; nét chia mỗi vách gom group
    `ARV_ChiTietCua_LuoiVK <tờ> <Mark>`, lần bấm sau dò lại khối theo các nét đó (nét `<Invisible lines>` vẫn in ra khi xuất
    ảnh tờ, và `Category.GetCategory(OST_InvisibleLines)` trả None trên Revit 2027.3 – không dùng). Tờ cửa giữ lưới 6 ô.
    Thử nền bản sao file mẫu vách kính (`_tmp\ctcua_tach_vk\`, lượt 08 / 09): 7 vách → 4 tờ, lần bấm 2 xếp tiếp tờ cũ. Chạy lại
    G19 Side (phiên 59 – 64 từ rvt\05, 13:56 – 19:57; 60b lần 1 treo ở bước mở file 67 phút → tắt phiên, lần 2 bình thường): 13
    vách kính → 9 tờ A_TC.14.01 – 04, 06 – 10, cửa đi / cửa sổ → 14.11 – 13; mặt bằng như v5; kiểm tra 29 tờ 19 ĐẠT (lỗi như
    v5). Nút sinh lại 2026-11-19 ~13:55, `.dyn` chưa sinh lại; bản trước `_backup\ChiTietCua_TuDong_20261119_1339_truoc_xep_lien_vk.py`
    (+ thư mục nút). Bàn giao bản đủ v6 `ban_giao\39_*_v6.rvt` – `43_*_v6.pdf`. Revit phải Reload pyRevit; người dùng chưa duyệt
    (`Cần xác nhận lại`).
  - Người dùng chưa bấm thử, chưa duyệt (`Cần xác nhận lại`).
- `ThongKeCua_TuDong.dyn` (2026-11-04, skill `thong-ke-cua-revit`, quy tắc + cách thử xem skill): người dùng yêu cầu
  "1 bảng thống kê các cửa có trong mặt bằng đó, cửa trùng hiện 1 lần", nút riêng.
  - **Nút một chạm** `Archivina` → `HS TKBVTC` → `Thống kê cửa` (icon mdi `table-large`): mặt bằng tầng đang mở → bảng
    `THỐNG KÊ CỬA ĐI - <TẦNG>` + `THỐNG KÊ CỬA SỔ - <TẦNG>`: Ký hiệu (Type Mark) / Rộng / Cao / Số lượng, gộp theo Type
    Mark (không itemize), dòng TỔNG, lọc Level + bỏ Type Comments Louver; bấm lại cập nhật, không trùng, không xoá.
  - Revit 2027.3 không gộp cửa đi + cửa sổ vào 1 bảng (multi-category không có Rộng / Cao, lọc không có "hoặc") → 2 bảng.
  - Filter by sheet TẮT mặc định (bật thì bảng trên sheet không có mặt bằng bị trống); mặt bằng crop 1 phần tầng thì
    báo CẦN XEM LẠI, Shift+bấm bật IN[6].
  - Thử bản sao L3-32 TẦNG 3: cửa đi 119 / 12 dòng, cửa sổ 50 / 9 dòng (bỏ 17 Louver); bấm nút thật qua `ARVTestTK`
    OK, lần 2 không trùng.
  - **Bảng đổi tên** (người dùng yêu cầu 2026-11-04 tối: "1 bảng hiện ra, có các cửa, tên hiện tại, tên đổi, chiều dài,
    chiều cao"): bấm nút → bảng WinForms `lib\arv_bang_cua.py` mỗi loại cửa 1 dòng (Loại / Family : Type / Tên hiện tại /
    Tên đổi / Chiều dài / Chiều cao / SL mặt bằng / SL cả dự án) → Đổi tên = đổi Type Mark (cả dự án, báo trùng) +
    ô tuỳ chọn tạo bảng thống kê Revit (IN[7] / IN[8]). Thử nút thật bản sao: 80 → D1, VKD03-F2E → D2, bảng Revit hiện
    tên mới. Người dùng chưa bấm thử (`Cần xác nhận lại`).
  - **Cửa sổ "Vách kính": đặt Mark + tag vách kính bằng Mark** (người dùng yêu cầu + duyệt ảnh bản thử 2026-11-13: "1 cửa sổ
    đặt tên cửa đi cửa sổ, 1 cửa sổ tag vách kính bằng mark"; chi tiết + cách thử trong skill): hộp thoại có 2 tab, bấm nút ở
    tab nào làm việc của tab đó. Tab Vách kính: curtain wall thấy trong mặt bằng (cùng kiểu + dài + cao + Mark 1 dòng), tên
    = MARK từng vách (IN[9]), tag mỗi vách 1 tag tường hiện Mark (IN[10] / IN[11]): theo phương vách, phía ngoài nhà (dò
    tia tới tường), tránh tag / chữ / tường / cửa, không leader; đã có tag thì không tag thêm; chưa có Mark thì liệt kê.
    Family tag `ARV_Tag Vach Kinh Mark` (kiểu `Mark`) ở `lib\tag_vach_kinh\` = family tag Mark lan can của người dùng đổi
    hạng mục sang Wall Tags bằng API, dự án chưa có thì tự nạp. Bấm NÚT THẬT qua journal trên bản sao
    `2.HQV_A_ThapB_L1-L3.rvt` (`_tmp\tk_vach_kinh\`, Tầng 1): 53 vách (47 có Mark `T1-VK.xx`), tag 53 / 53, bấm lại không
    trùng; ảnh `_tmp\tk_vach_kinh\kq_that\`. Chưa thử vách trong link / vách cong; KHÔNG làm bảng thống kê Revit cho vách kính
    (người dùng chốt 2026-11-13: "Không cần"). Nút + `.dyn` sinh lại 2026-11-13 10:13, Revit phải Reload pyRevit; người dùng chưa
    bấm (`Cần xác nhận lại`). Bản trước: `_backup\*_20261113_1012_truoc_vach_kinh*`.
  - **Vách kính tag bằng Mark ở CẢ nút Định vị + tag cửa; cửa nằm trong vách kính không tag, không thống kê** (người dùng
    báo 2026-11-14 "tag vách kính bằng mark vẫn chưa được cập nhật", rồi chốt: sửa ở 2 nút Archivina; "không tag các cửa, và
    thống kê các cửa (cửa đi, cửa sổ) khi nằm trong vách kính"; chi tiết trong skill `tag-cua-revit` + `thong-ke-cua-revit`):
    - Cách hiểu của Claude: cửa có `Host` là curtain wall thì không tag cửa, không vào bảng (kể cả cửa trong file link).
    - Khối chung `scripts\dynamo\VachKinh_chung.py`, chép vào `TagCua_TuDong.py` + `ThongKeCua_TuDong.py` bằng
      `gop_vach_kinh.py` (không sửa tay giữa 2 mốc). Tag cửa: IN[33] KHÔNG tag vách kính, IN[34] vẫn tag + thống kê cửa
      trong vách kính như cũ, IN[35] kiểu tag vách, IN[36] thư mục family; Thống kê cửa: IN[13] (ô bool đặt nghĩa ngược).
    - Có xoá thì HỎI trước (hộp Yes / No của Revit, liệt kê id): tag cửa cũ do công cụ đặt trên cửa trong vách kính
      (`ARV_XOA_TAG_VK`), bảng vẽ cũ khác số dòng (`ARV_VE_LAI_BANG`; 2 biến môi trường chỉ để trả lời sẵn khi thử nền).
    - Bảng Revit không lọc được theo vách chủ → mặt bằng có cửa trong vách kính thì bảng thống kê = bảng vẽ rời (drafting).
    - Sửa kèm `arv_hoi_sheet._mac_dinh_tpl`: đứng trên chính view đích thì giữ template / tỉ lệ của view đó (trước tự chọn
      `AF.07` khoá 1:100).
    - Thử nền nút thật (`_tmp\tk_vach_kinh\`, nút thử riêng `ARVTestVK`): bản sao Site đã có mặt bằng định vị cửa Tầng 1 –
      xoá 39 tag cửa trong vách kính, còn 55, tag 50 / 56 vách (6 chưa có Mark, 2 tag không tìm được chỗ), bảng TỔNG 55;
      bản sao L1-L3 Tầng 1 – 50 tag cửa, bỏ 25, tag 34 / 40 vách; bấm lại đều không đổi.
    - Nút TagCua sinh lại 09:22, ThongKeCua 13:28 (2026-11-14), Revit phải Reload pyRevit; `.dyn` chưa chạy trong Dynamo;
      gói `_dist` chưa đóng lại; người dùng chưa bấm (`Cần xác nhận lại`). Tồn tại có từ trước: Site Tầng 1 bảng thống kê
      đè góc phải dưới mặt bằng. Bản trước: `_backup\*_20261114_0910_truoc_bo_cua_vk*`,
      `_backup\*_20261114_0922_truoc_vach_kinh_chung*`, `_backup\*_20261114_1327_truoc_sua_canh_bao*`.
- `LanCanLouver_TuDong.dyn` (2026-11-05, skill `dinh-vi-lan-can-louver-revit`, quy tắc + bẫy xem skill): người dùng yêu cầu
  "mặt bằng định vị lan can, louver, dựa vào Mark để nhận diện tên, giống nút định vị + tag cửa".
  - Bấm trên mặt bằng tầng → tạo / mở `MẶT BẰNG ĐỊNH VỊ LAN CAN, LOUVER - <tầng>` (khối chung `DatSheet_chung.py`,
    template cùng tên + ẩn Plumbing Fixtures) → tag Railings / louver (Windows, Generic Models) có Mark tiền tố `LK` / `LC`
    (lan can), `LV` (louver); Mark trống / sai tiền tố thì liệt kê, không tag. Tag dùng family mẫu người dùng
    `AV-Railing Tag- Mark-lan can` / `TAG LOUVER MARK`; thiếu thì nạp bản đóng gói `lib\tag_lan_can\*.rfa`. Tag nằm
    ngang như mẫu, ngay giữa, phía ngoài nhà (dò tia tới tường), không đè, lệch thì leader; bấm lại không trùng. Đặt bản
    vẽ (hộp thoại `arv_hoi_sheet.hoi_lan_can_louver`) + 2 bảng thống kê lan can / louver.
  - Thử bản sao G19 (`_tmp\revit_lancan\thu1\`, Mark gán thử): 21 lan can + 17 louver, 0 đè, sheet A.DVLC.01, lần 2 không
    trùng. **Người dùng duyệt ảnh + icon PA1 (`tag-text-outline`) 2026-11-05, đã build** nút `Archivina` → `HS TKBVTC` →
    `Định vị lan can, louver` (sau Định vị + tag cửa); bấm nút thật qua journal trên G19 Mark gốc OK (`_tmp\pyrevit_lancan\`).
    Revit phải Reload pyRevit; người dùng chưa bấm thử (`Cần xác nhận lại`).
  - **Sửa 2026-11-05 trưa** (người dùng báo trên model thật không nạp được family tag, gửi G19): luôn nạp family tag lan
    can + louver kể cả chưa có Mark đúng (bản đầu chỉ nạp khi có đối tượng sẽ tag), bản đóng gói mang đúng tên G19
    `AV-Railing Tag- Mark-lan can` / `TAG LOUVER MARK`; view đã trên sheet thì bổ sung bảng còn thiếu.
  - **Nút `Thống kê lan can, louver`** (`ThongKeLanCan_TuDong.dyn`, người dùng yêu cầu "như cửa", duyệt ảnh + icon PA1
    `table-edit` 2026-11-05, đã build): bảng đặt tên `lib\arv_bang_lan_can.py` (tên = MARK từng đối tượng; cùng loại + kích
    thước 1 dòng) + `BẢNG THỐNG KÊ LAN CAN / LOUVER <TẦNG>` (Tên / Chiều dài / Chiều cao / Số lượng, gộp theo Mark, TỔNG).
    Bấm nút thật qua journal trên bản sao L3-32 OK (`_tmp\pyrevit_lancan\kq2\`): nạp 2 family, 34 tag đúng chữ, bảng vào
    sheet đã có, bấm lại không trùng; cảnh báo duplicate Mark 0 → 8. Người dùng chưa bấm trong Revit của mình
    (`Cần xác nhận lại`).
  - **Thêm tiền tố lan can `LS`** (người dùng "Có, thêm LS" 2026-11-15, FPT P5 dùng Mark `LS-xx`): 2 nút lan can nay nhận
    `LK;LC;LS`; sinh lại 18:25, Revit phải Reload pyRevit. Thử nền bản sao P5 Tầng 3: nhận 33 lan can (trước 0), chưa thử
    tag trên view sạch (`Cần xác nhận lại`). Chi tiết trong skill `dinh-vi-lan-can-louver-revit`.
- **Rà 9 nút HS TKBVTC trên model HQV tháp B L5-L15** (2026-11-05, người dùng báo "không dùng được"; bản sao
  `_tmp\hs_tkbvtc_hqv\`, bấm thử bằng nút `ARVTestHS` qua journal, tầng `Tầng 5BA`, toạ độ ~2,4 km xa gốc). Lỗi đã sửa:
  (1) Chống thấm văng `CurveLoop ... discontinuous` (biên room có khe) → `lam_lien` dựng lại vòng liền; nay 79 phòng /
  697 nét / 79 hatch; (2) Tag cửa không tag cái nào vì model không có `AV_Door Tag` / `AV_Window Tag` → tự nạp bản đóng
  gói `lib\tag_cua\AV_Door Tag.rfa` / `AV_Window Tag.rfa` (chép từ G19), nay 188 cửa đi + 7 cửa sổ; template mới đổi
  Shaded → Hidden Line; (3) Tường xây dừng vì thiếu template `TC.04.MatBangTuongXay` → dùng template tên có "tường xây"
  của dự án (HQV: `ACD.08_MatBangTuongXay`, `Cần xác nhận lại`), ô số hiệu trống thì gợi ý `A.TX.nn`. Không lỗi: Thống
  kê cửa, Ngăn cháy lan, Lỗ mở shaft. Tầng 5BA không có lan can / louver trong model (Thống kê lan can chỉ báo). Chi tiết
  cửa chạy nhưng báo cụm 3 view 3690 × 8323 mm vượt ô (chưa sửa). Người dùng chưa Reload pyRevit / bấm lại
  (`Cần xác nhận lại`).
- **Nút HS TKBVTC nhận file link** (người dùng yêu cầu 2026-11-10, thử trên bản sao `2.HQV_A_ThapB_Site.rvt`, model chỉ chứa link; `_tmp\hs_site_link\`):
  - Trước khi sửa: 8 nút đều không thấy đối tượng trong link (0 tag, 0 hatch, báo "không có cửa"). Nay 8 nút đọc link: Thống kê cửa, Thống kê lan can, Định vị + tag cửa, Định vị lan can louver, Chống thấm, Ngăn cháy lan, Lỗ mở shaft, Tường xây.
  - Cách làm: khối `scripts\dynamo\Link_chung.py` (chép vào công cụ bằng `gop_link.py`, không sửa tay giữa 2 mốc): `LkPT` bọc phần tử link, đổi toạ độ về model chính; chỉ lấy link đang thấy trong view, đúng tầng theo cao độ (level link + Z của instance = level view, đúng cả tầng điển hình đặt lệch cao độ); tag / dim dùng `CreateLinkReference`. Bảng hỏi trong lib dùng `lib\arv_lk.py`, dòng từ link chỉ đọc (không đổi Type Mark / Mark).
  - Revit KHÔNG lọc được Schedule theo tầng khi có link (thử: `AddFilter` Level báo lỗi; không lọc thì đếm mọi tầng của mọi bản link) → có đối tượng link thì bảng thống kê = drafting view `lk_bang_ve`, bấm lại chỉ sửa chữ khi đúng số ô.
  - Kết quả Tầng 5BA (link L5-L15): 188 cửa đi + 51 cửa sổ, 29 lan can + 33 louver, 77 phòng ướt / 646 nét vén, 75 trục, 803 đoạn tường / 26 chuỗi dim. Đối chiếu chạy thẳng trên bản sao L5-L15: khớp 77 phòng, 75 trục, 29 + 33, 239 tag; nét vén 651 so với 646 đoạn (chưa rõ nguyên nhân, `Cần xác nhận lại`). Tầng 2 (link L1-L3): 80 cửa đi + 70 cửa sổ là tấm vách kính (nay tag được theo khung bao), Ngăn cháy 30 ô.
  - Giới hạn ban đầu (đã sửa 2026-11-11, xem dưới): Chi tiết cửa chưa làm cửa trong link; thiết bị vệ sinh trong link không ẩn; Tường xây Tầng 2 có 0 chuỗi dim. Ảnh `_tmp\hs_site_link\anh_ket_qua\`. Nút sinh lại 2026-11-10 20:41, Revit phải Reload pyRevit; `.dyn` chưa sinh lại; người dùng chưa bấm trong Revit của mình (`Cần xác nhận lại`).
  - **Sửa 2026-11-11** (người dùng: "fix các lỗi, có làm chi tiết cửa"; thử bản sao Site Tầng 5BA + Tầng 2, `_tmp\hs_site_link\kq20`–`kq27`):
    (1) **Chi tiết cửa nhận cửa trong link**: chọn bằng Tab (Selection.GetReferences) hoặc PickObjects LinkedElement khi mặt bằng chỉ có cửa link; dim bám nét ẩn (Invisible lines) đặt đúng mép / đỉnh / bậu vì dim vào link reference bị Revit bỏ khi regenerate; template riêng `CHI TIẾT CỬA - MẶT ĐỨNG / MẶT BẰNG (LINK)` ẩn cả hạng mục (không Hide in View từng phần tử link được); giữ link chứa cửa khi ẩn phần tử; ẩn ký hiệu mặt cắt / callout của view khác trong 3 view (nguyên nhân khung viewport phình 1071 × 837 mm, có cả trên model không link). DL.18 / DA 10 / SA 18 vào 3 ô A.CD đủ dim.
    (2) Thiết bị vệ sinh / nội thất trong link: tạo view filter `ARV_Ẩn thiết bị vệ sinh (link)` (giữ phễu theo Family Name) / `ARV_Ẩn thiết bị vệ sinh, nội thất (link)`; template điều khiển filter (ACD.19.1, ACD.18 của HQV) thì KHÔNG sửa template, chỉ báo – người dùng chưa quyết có cho thêm filter vào template không.
    (3) Ngăn cháy lan / Lỗ mở: ô theo hình học dài ≥ 3000 và rộng ≤ 600 mm (`KHE_DAI_MM`, `KHE_HEP_MM`) không vẽ, liệt kê (Tầng 5BA: 595 × 4950, 185 × 10000) → 73 ô (`Cần xác nhận lại`).
    (4) Tường xây: mặt đầu tường link lấy bằng `lk_mat_phang` (GetTransformed làm mất reference); vách kính nối tường xây trên tuyến = ô mở (Tầng 2: 0 → 6 chuỗi); room link dò theo tầng có bộ nhớ đệm `_link_tang` (bản không đệm chạy > 7 phút); trục model chính không hiện ở tầng gom 1 dòng cảnh báo.
    (5) Lệch nét vén 646 / 651: link L5-L15 trong Site tính biên 3 lô gia thiếu vách (nghi do link kết cấu lồng không nạp) → cạnh xiên. Nay room link có cạnh lệch > 1° khỏi mọi phương tường thì KHÔNG vẽ, liệt kê (Logia 5BA.CAN-01.06 / 10.03 / 23.07). Sau sửa 633 đoạn qua link trùng 100 % bản chạy thẳng trên L5-L15 (651 = 633 + 18 đoạn của 3 lô gia). Thử dựng room tạm trong model chính làm Revit thoát → bỏ, bản lỗi `_backup\ChongTham_VeVenChanTuong_*_roomtam_loi.py`.
    Room link lọc theo tầng (`lk_room_tai_diem`, `lk_room_moi_link(…, lv)`); `ARV_DUMP_VEN` (biến môi trường) chỉ để thử: ghi nét vén + biên phòng ra JSON. Nút sinh lại 2026-11-11 09:35, Revit phải Reload pyRevit; người dùng chưa bấm trong Revit của mình (`Cần xác nhận lại`). Ảnh `_tmp\hs_site_link\anh_ket_qua_2\`.
- **Chạy 4 nút trên Site HQV để duyệt** (người dùng yêu cầu 2026-11-12 tối: chống thấm, ngăn cháy lan, định vị lan can louver,
  định vị cửa trên Tầng 3BA + Tầng 5BA(1), "ra file khác, duyệt thì sinh 1 nút bấm ra các mặt bằng đã duyệt"):
  - Bản sao model chép từ ổ A: 19:5x (bản 18:43) → `_tmp\site_duyet\rvt\Site.rvt`; script `_tmp\site_duyet\chay.py` (nút thử
    `ARVTestHS`, `hs_site_link\buoc.txt`); kết quả `_tmp\site_duyet\kq2\` + thư mục gửi duyệt `_tmp\site_duyet\duyet\`
    (8 ảnh sheet + `09_Site_HS_TKBVTC_duyet.rvt`).
  - Hộp thoại điền: giai đoạn `02_HoSoThietKeBanVeThiCong`, A1, `KhungTen_A1 : KienTruc`; chống thấm `ACD.19.1` 1:200 hạng mục
    `19. ChiTietChongTham` A.CD.19.17 / .18; ngăn cháy `ACD.18` 1:200 `18. ChiTietChongChayLan` ACD.18.17 / .18; lan can
    template mặc định `ACD.14.1_MatBangDinhViLanCanLouver` 1:200, hạng mục `14. ChiTietLanCanLouver`, ACD.14.02 (sheet trống
    có sẵn `ĐỊNH VỊ LAN CAN`) / ACD.14.03; tag cửa mặc định `ACD.07_MatBangDinhViCua` 1:100, `07. ChiTietCua`, ACD.07.03 / .04.
  - Kết quả: 3BA chống thấm 39 phòng / 282 nét / 232,2 m², ngăn cháy 36 ô / 19,2 m², lan can 0 tag (1 lan can chưa có Mark),
    tag 41 cửa đi + 42 cửa sổ; 5BA chống thấm 84 phòng / 619 nét / 378,2 m², ngăn cháy 114 ô / 45,2 m², lan can 5 + louver 1
    (24 chưa có Mark, 36 Mark không tiền tố LK / LC / LV), tag 188 + 51. Tag cửa 1:100 KHÔNG vừa A1 (615 × 794, 641 × 899 mm
    so với vùng vẽ 681 × 529) – chờ người dùng chọn tỉ lệ / khổ. Người dùng chưa duyệt, nút gộp chưa làm (`Cần xác nhận lại`).
  - **Người dùng chốt 2026-11-13 sáng:** chống thấm, ngăn cháy lan, định vị cửa chạy CẢ 4 mặt bằng `01. MatBangChinh`
    (Tầng 1(1), Tầng 2(1), Tầng 3BA, Tầng 5BA(1)); lan can louver CHỈ Tầng 3BA + 5BA; MỌI mặt bằng 1:200. Chạy lại trên bản
    sao sạch → `_tmp\site_duyet\kq5\`, gửi duyệt `_tmp\site_duyet\duyet_20261113\` (14 ảnh sheet +
    `15_Site_HS_TKBVTC_duyet_4tang.rvt`). Số hiệu: chống thấm A.CD.19.15 – .18, ngăn cháy ACD.18.15 – .18, cửa ACD.07.03 – .06,
    lan can ACD.14.02 / .03. Thêm Tầng 1: 29 phòng / 170 nét / 88,9 m², 24 ô / 9,9 m², 94 cửa đi; Tầng 2: 17 phòng / 130 nét /
    128,1 m², 33 ô / 15,6 m², 76 cửa đi + 70 cửa sổ; 3BA / 5BA như trên. Bẫy: dự án có 2 template định vị cửa –
    `AF.07_MatBangDinhViCua` KHOÁ tỉ lệ 1:100 (hộp thoại tự chọn vì Tầng 1 đã có view dùng nó, rồi nhớ cho tầng sau) và
    `ACD.07_MatBangDinhViCua` không khoá → phải chọn `ACD.07` mới ra 1:200. Tầng 1 crop theo tường bao cả khối đế + sân →
    665 × 559 mm > vùng vẽ 681 × 529, bảng ghi chú / bảng thống kê đè góc phải dưới (chưa xử lý). Người dùng chưa duyệt
    (`Cần xác nhận lại`).
  - **Định vị cửa 1:200 khó nhìn** (người dùng hỏi 2026-11-13 "sắp xếp cho dễ nhìn được không", ảnh Tầng 5BA). Nguyên nhân:
    (1) nhãn mã trong family tag hẹp → mã có dấu cách (`DA 10`, `SA 18`) xuống dòng, dòng 2 đè nét chia ô, che chữ `X` + số
    cuối bề rộng; (2) tag 2 ô 14 × 7 mm ở 1:200 = 2,8 × 1,4 m → Tầng 5BA 117 – 134 tag còn đè tường / cửa, ~155 leader.
    Thử bằng BẢN THỬ của lõi (`_tmp\site_duyet\thu_tag\core_thu.py`, nút thử trong `thu_tag\ext\`, lib nối junction; NÚT THẬT
    + `TagCua_TuDong.py` CHƯA sửa): PA A = tag 2 ô, đặt `mk.Width` = bề rộng khung − 0,6 mm (`rong_nhan_dung`, trong
    `dat_co_chu`) → mã 1 dòng, X hiện đủ, vẫn 117 tag đè; PA B = tag gọn 1 ô chỉ mã 10 × 3,5 mm (`khung_1_o`, bật bằng biến
    môi trường `ARV_TAG_GON=1`) → 12 tag đè, 120 leader. Ảnh `duyet_20261113\16_ … 19_`. Chờ người dùng chọn rồi mới sửa lõi
    + sinh lại nút. Lỗi có sẵn thấy thêm: lần bấm ĐẦU trên model sạch tag cửa sổ còn tiền tố `S3.` (bo_tien_to báo đã bỏ
    nhưng family cửa sổ vẫn còn nhãn có tiền tố, lần bấm sau mới hết; `Cần xác nhận lại` nguyên nhân).
  - **Sửa lõi 21:32** (`DatSheet_chung.py` → `sh_an_ky_hieu_ngoai_crop`, gọi trong `sh_tao_view`): view công cụ vừa tạo thì
    ẩn (Hide in View, không sửa template) ký hiệu mặt cắt / mặt đứng / callout có khung bao vượt ngoài crop. Lý do: template
    `ACD.14.1` hiện 2 ký hiệu mặt cắt xa ngoài nhà → viewport 1144 × 989 mm, mặt bằng bị đẩy khỏi tờ A1. Chép bằng
    `gop_dat_sheet.py`, nút ChongTham + NganChay + LanCanLouver sinh lại 21:32 (Revit phải Reload pyRevit); bản trước
    `_backup\DatSheet_chung_20261112_2131_truoc_an_ky_hieu.py`, `_backup\*_20261112_213204.py`.
  - **Nguyên nhân Revit văng `Unmarshaller.cpp` 357 / `ArchiveException 105 corruptData ... ExportPatternKey`** (trước đây ghi
    "văng ~1/2 phiên ở lần chuyển view đầu"; tối 12/11 văng 6/6 phiên): engine CPython của pyRevit đặt
    `LC_CTYPE = English_United States.1252` cho cả tiến trình; sau đó Revit nạp phần tử ExportDWGSettings `AV-Export Cad`
    (bảng mẫu hatch, tên có dấu) thì thứ tự so sánh chuỗi đổi → báo hỏng dữ liệu → thoát. Chữa: `import locale;
    locale.setlocale(locale.LC_ALL, "C")` ở ĐẦU script CPython, trước khi đụng model (`_tmp\site_duyet\diag.py`: có dòng này
    thì nạp + chuyển view được; sau khi thêm, 2 phiên 8 lượt bấm không văng). 2026-11-13: nút gộp `Hồ sơ đã duyệt` (dưới)
    có dòng này ở đầu script. **Đã chữa cho các nút Archivina 2026-11-13 21:01** (người dùng đồng ý "Có, thêm vào"):
    `ARVTools.extension\lib\arv_dynamo_host.py` có hàm `dat_locale_c()` gọi lúc import (cả 42 script.py + 8 config.py
    CPython của Archivina đều import module này đầu tiên; nút Vách kính + `startup.py` là IronPython, không dính) và gọi
    lại ở đầu `run_button` / `run_core` (lần bấm sau, khi module đã nằm trong bộ nhớ). Không sinh lại nút nào. Thử nền
    trên bản sao sạch HQV Site, bấm THẲNG nút Archivina Định vị + tag cửa, script thử cố ý không tự đặt locale
    (`_tmp\tag_archivina\thu_locale.py`, kết quả `kq_locale\ket_qua.txt`): lúc bắt đầu `LC_CTYPE =
    English_United States.1252` → sau khi import `arv_dynamo_host` là `C`; Tầng 5BA(1) tag 188 + 51, đặt ACD.07.06; cố ý
    đặt lại locale xấu rồi bấm lần 2 → `run_button` tự trả về `C`; sau đó nạp ExportDWGSettings `AV-Export Cad`, chuyển
    3 view (mặt bằng mới, sheet, mặt bằng nguồn) không văng. Chưa chạy lại phép đối chứng "không có dòng chữa" trong
    phiên này (nguyên nhân lấy theo chẩn đoán 12/11); chưa thử bấm qua ribbon thật / hộp thoại thật; người dùng chưa
    bấm (`Cần xác nhận lại`). Revit phải Reload pyRevit (hoặc mở lại) mới dùng bản mới. Bản trước:
    `_backup\arv_dynamo_host_20261113_2101_truoc_locale.py`; bản thử buổi sáng
    `_backup\arv_dynamo_host_20261113_1059_co_locale.py`. Extension khác có script CPython riêng (không import
    `arv_dynamo_host`) thì tự đặt dòng này ở đầu script.
  - **Nút gộp `Hồ sơ đã duyệt` = extension RIÊNG `scripts\pyrevit\ARVHoSoDuyet.extension`** (2026-11-13; người dùng: "sinh
    ra 1 nút để lúc ấn có thể chuyển những gì đã trình bày … trong file chính", rồi "sinh nút mới ở trên thanh công cụ,
    đừng động gì đến archivina, để t có thể gỡ"):
    - Tab `Ho so duyet` → panel `Trình bày hồ sơ` → nút `Hồ sơ đã duyệt` (icon mdi `file-document-check-outline`). Viết
      tay, KHÔNG qua `build_from_dynamo.py`. Nằm sẵn trong Extension Search Path `D:\AI\scripts\pyrevit` → Reload pyRevit
      là hiện. Gỡ = bỏ / dời thư mục extension rồi Reload. `ARVTools.extension` (Archivina) không sửa gì, chỉ được đọc + chạy.
    - Cách làm: KHÔNG chép phần tử giữa 2 file (tag bám đối tượng link không chép được). `lib\arv_ho_so_duyet.py` chạy lại
      4 nút HS TKBVTC của Archivina (`script.py` của từng nút) trên từng mặt bằng, thay tạm `arv_hoi_sheet.hoi*` bằng câu
      trả lời theo phương án đã duyệt `lib\ho_so_duyet\<mã>.json` (HQV: `HQV_ThapB_Site.json`, nhận file theo tên có
      `HQV_A_ThapB_Site`; 14 mục: chống thấm / ngăn cháy / định vị cửa 4 tầng, lan can 3BA + 5BA, 1:200, số hiệu như file
      15), bỏ `RequestViewChange`, cả lần bấm 1 TransactionGroup (Revit 2027.3 cho đổi view khi group đang mở).
    - Bấm → bảng kiểm: từng mục + tình trạng trong file đang mở (tạo view / dùng view có sẵn / bản vẽ trống có sẵn / đã nằm
      trên bản vẽ / thiếu mặt bằng nguồn = không chạy), bỏ tích mục không muốn làm, ô chọn kiểu tag cửa → Chạy → báo cáo
      + log `Documents\ARV_Logs\ho_so_duyet\`. View đích đã nằm trên bản vẽ thì giữ template / tỉ lệ đang có.
    - Kết quả nhận diện CAD của lần duyệt mang theo (`lib\ho_so_duyet\HQV_ThapB_Site\cad\`, chỉ json + `xong.txt`, 357 KB),
      chép vào thư mục đệm của lõi nếu chưa có → DWG + script nhận diện chưa đổi thì không chạy lại AutoCAD.
    - **Tag cửa xếp lại** (người dùng 2026-11-13, ảnh ACD.07.06: "bản định vị cửa sắp xếp còn rối mắt quá"): lõi RIÊNG
      `lib\loi_rieng\TagCua_xep_lai.py` = `TagCua_TuDong.py` sáng 13/11 + sửa; nạp thay `core.py` của nút TagCua lúc chạy
      (thay `arv_dynamo_host.load_core`, `__file__` vẫn là core gốc nên `lib\tag_cua` vẫn tìm đúng). Lõi gốc đổi thì bản này
      KHÔNG đổi theo. Kiểu tag (ô chọn trong bảng kiểm, `ARV_TAG_GON`): `chu` (mặc định) = chỉ CHỮ mã, không khung, nền
      trong, chỗ chiếm tính theo nét chữ; `gon` = khung 1 ô 10 × 3,5 mm; `2o` = 2 ô mã / rộngXcao; `goc` = lõi Archivina.
      Thứ tự chỗ đặt: sát tường giữa cửa → trượt dọc tường còn phủ ≥ 50 % bề rộng cửa hoặc quay vuông góc ngay trước cửa
      (không leader; trượt tới trước cửa khác thì có leader) → lưới gần có leader. Tỉ lệ ≥ 1:150 khe quanh tag ≤ 0,6 mm.
      Tầng 5BA 1:200: leader 158 (2 ô gốc) → 97 (`gon`) → 63 (`chu`); "tag còn đè" 134 → 8 → 1. Family tag trong file đã
      có khung do công cụ vẽ (đã bấm Định vị + tag cửa trước đó) thì kiểu `chu` không áp dụng được (không xoá nét khung).
      Chữ tag nền trong nên nét trục có thể chạy qua chữ. Kiểu `chu` bỏ khung + bỏ dòng rộngXcao trên tag (kích thước xem
      bảng thống kê trên sheet): người dùng CHƯA duyệt (`Cần xác nhận lại`).
    - **Tag `AV-Tag-DOOR` của người dùng** (2026-11-13 chiều, người dùng gửi `C:\Users\Khanh\Desktop\AV-Tag-DOOR.rfa`: "áp dụng
      tag này cho mặt bằng định vị cửa"): kiểu tag `mau`, nay là MẶC ĐỊNH của `HQV_ThapB_Site.json` (`"tag_cua": "mau"`; các
      kiểu `chu` / `gon` / `2o` / `goc` vẫn chọn được trong bảng kiểm). Family: Door Tags, định dạng Revit 2026, 1 nhãn Type
      Mark (Arial 2 mm, hệ số rộng 0,6, nền trong), khung chữ nhật 6,2 × 2,7 mm, không xoay theo cửa; mã có dấu cách
      (`DA 10`) vẫn 1 dòng. Chép nguyên vào `lib\tag_rieng\AV-Tag-DOOR.rfa` (không sửa family, file trên Desktop không đụng).
      Family chỉ tag được cửa đi → cửa sổ dùng `lib\tag_rieng\AV-Tag-DOOR_CuaSo.rfa` = chính family đó đổi hạng mục sang
      Window Tags bằng API (`OwnerFamily.FamilyCategory`, nhãn Type Mark + 9 nét khung còn nguyên; lưu định dạng 2027 nên
      KHÔNG nạp được vào Revit 2026) – Claude tự chọn; người dùng xem 2 file thử rồi trả lời "OK" 2026-11-13 tối, không nói
      riêng về bản tag cửa sổ. Lõi riêng đọc biến môi
      trường `ARV_TAG_FAM_CUA_DI` / `ARV_TAG_FAM_CUA_SO` / `ARV_TAG_FAM_THU_MUC` (nút đặt khi chọn kiểu `mau`): tên family
      thay IN[1] / IN[2]; dự án chưa có thì nạp từ `lib\tag_rieng`, đã có family cùng tên thì dùng bản trong dự án (không
      nạp đè); không bỏ tiền tố / thêm ô kích thước / vẽ khung. Tag cũ do công cụ đặt (`AV_Door Tag`, `AV_Window Tag`,
      `AV_Louver Tag`) trên cửa được ĐỔI KIỂU (`ChangeTypeId`) rồi xếp lại, không xoá tag nào; tag family khác không đụng.
      Thử nền (`_tmp\ho_so_duyet\thu_luu.py` + `chay_nen.ps1`, bản trước `_backup\*_20261113_1406.*`):
      (A) bản sao sạch, đủ 14 mục 3 phút 32 giây, 0 lỗi → `_tmp\ho_so_duyet\xem\11_2.HQV_A_ThapB_Site_AV-Tag-DOOR.rvt`:
      tag 94 / 148 / 83 / 239, leader 12 / 24 / 10 / 64, "tag còn đè" 0 / 3 / 0 / 1, bấm lại không đổi;
      (B) bản sao đã có tag kiểu `chu` (file thử buổi sáng) → `xem\12_2.HQV_A_ThapB_Site_doi_tag_cu_sang_AV-Tag-DOOR.rvt`:
      đổi + xếp lại 92 / 146 / 83 / 239 tag cũ, tạo thêm 2 + 2 tag cho cửa mới của file link, bấm lại không đổi. Tầng 1 còn
      2 tag `AV_Door Tag` MỒ CÔI (hiện `?`, cửa 1851468 / 1851475 của link L1-L3 đã bị thay sau buổi sáng): công cụ không
      xoá, không báo – người dùng tự xoá. Số cửa Tầng 2 nay 78 (sáng 76) vì file link trên ổ A: đổi trong ngày. 2 file kết
      quả là bản central chép ra, mở nên chọn Detach from Central.
      **Người dùng duyệt 2026-11-13 20:00** (xem file 11 / 12: "OK, rồi đấy cập nhật lên nút bấm"): nút `Hồ sơ đã duyệt`
      đang chứa đúng bản đã thử – file của nút sửa lần cuối 14:07 – 14:10, lần thử 17:05 chạy chính các file đó, đã vào git
      14:20 – nên không sửa / sinh lại gì thêm; mở Revit 2027 (đang mở thì Reload pyRevit) là dùng, ô "Tag cửa" của bảng kiểm
      chọn sẵn AV-Tag-DOOR. 2 file `.rfa` trong `lib\tag_rieng` bị `.gitignore` (`*.rfa`) bỏ qua → không lên GitHub; mang
      extension sang máy khác phải chép cả thư mục (thiếu file thì kiểu `mau` ẩn, nút lùi về kiểu `chu`). Chưa bấm trên
      file chính (`Cần xác nhận lại`).
    - **Nút `Định vị + tag cửa` của Archivina cũng đổi sang `AV-Tag-DOOR` + cách xếp lại** (người dùng chốt 2026-11-13
      20:20: "Đổi cả Archivina" – cho phép sửa `ARVTools.extension` đúng cho việc này; quy tắc + cách thử trong skill
      `tag-cua-revit` mục "Tag mặc định từ 2026-11-13"):
      - `scripts\dynamo\TagCua_TuDong.py` = lõi riêng `TagCua_xep_lai.py` + mặc định mới (dựng bằng
        `_tmp\tag_archivina\tao_loi.py`): cửa đi `AV-Tag-DOOR`, cửa sổ `AV-Tag-DOOR_CuaSo`, dùng nguyên family (2 file
        `.rfa` chép thêm vào `ARVTools.extension\lib\tag_cua\`); tag cũ của công cụ (`AV_Door Tag` / `AV_Window Tag` /
        `AV_Louver Tag`) trên cửa được ĐỔI KIỂU + xếp lại, không xoá.
      - 3 ô nhập mới: IN[30] (bool, mặc định tắt; Shift+bấm rồi tích = dùng lại tag 2 ô kiểu cũ), IN[31] / IN[32] = tên
        family. `.dyn` thêm 3 ô (33 ô) + mã mới, chưa chạy thử trong Dynamo. Nút sinh lại 20:26 bằng
        `build_from_dynamo.py ... --chi TagCua` (script.py / config.py chỉ đổi dòng mô tả); Revit phải Reload pyRevit.
      - Thử nền nút thật (nút thử RIÊNG `_tmp\tag_archivina\ext\ARVTestTA.extension` + `chay_nen.ps1`, vì phiên khác đang
        dùng chung `hs_site_link\buoc.txt`): G19 Tầng 1 1:100 – bật IN[30] ra `AV_Door Tag` × 94 + `AV_Window Tag` × 44
        (41 leader) như trước; bấm mặc định đổi + xếp lại cả 138 tag sang family mới (13 leader, không tag nào đè); bấm
        lại không đổi. HQV Site bản sao sạch 4 tầng 1:200 (nút Archivina chạy qua nút Hồ sơ đã duyệt kiểu `goc`): tag
        94 / 148 / 83 / 239, leader 12 / 24 / 10 / 64, còn đè 0 / 3 / 0 / 1 = trùng file 11; bấm lại không đổi.
        Kết quả `_tmp\tag_archivina\xem\` (`01_…HQV…_nut_Archivina_AV-Tag-DOOR.rvt`, `02_G19_Archivina_AV-Tag-DOOR.rvt`,
        ảnh 03 – 09).
      - Nút `Hồ sơ đã duyệt`: kiểu `goc` nay cũng ra `AV-Tag-DOOR` (sửa chữ trong bảng kiểm + thêm dòng `Kiểu tag` vào
        tóm tắt); kiểu `mau` / `chu` / `gon` / `2o` vẫn chạy lõi riêng, không đổi (thử lại kiểu `mau` 20:36 trên bản sao
        sạch sau khi sinh lại nút Archivina: 94 / 148 / 83 / 239 tag, leader 12 / 24 / 10 / 64, bấm lại không đổi).
      - Bản trước: `_backup\TagCua_TuDong_20261113_2024_truoc_AV-Tag-DOOR.py` / `.dyn`,
        `_backup\TagCua.pushbutton_20261113_2024_truoc_AV-Tag-DOOR\`, `_backup\arv_ho_so_duyet_20261113_2024.py`.
      - Lỗi văng Revit do locale CPython: lần thử HQV ở đây đi qua nút Hồ sơ đã duyệt (có dòng chữa); 21:01 đã thêm dòng
        chữa vào thư viện chung của Archivina và thử bấm thẳng nút Archivina trên bản sao HQV Site (xem mục "Nguyên nhân
        Revit văng" ở trên). Người dùng chưa bấm nút Archivina bản này (`Cần xác nhận lại`).
    - Thử nền nút thật (qua ARVTestHS) trên bản sao sạch mang tên file chính `_tmp\ho_so_duyet\rvt\2.HQV_A_ThapB_Site.rvt`
      (`thu.py`, kết quả `_tmp\ho_so_duyet\kq2\`): 14 mục 3 phút 27 giây, 0 lỗi, đệm CAD dùng lại 8/8, số liệu khớp file 15
      (29 / 17 / 39 / 84 phòng; 24 / 33 / 36 / 114 ô; tag 94 / 146 / 83 / 239; lan can 0 / 6), leader cửa 13 / 26 / 9 / 63;
      bấm lần 2 (52 giây) không đổi gì. Mã cửa trên tag khác file 15 ở vài loại (DCA15 → DS01…) vì file link đã đổi Type
      Mark sau 9:00. File chính lúc 10:47 (đọc qua MCP): đủ 4 mặt bằng nguồn, chưa có bản vẽ / view nào của công cụ.
      Ctrl+Z 1 lần chưa thử bằng tay; người dùng chưa bấm trên file chính (`Cần xác nhận lại`).
    - **Cập nhật theo cách mới của Archivina** (người dùng "Có, cập nhật" 2026-11-14): mọi kiểu tag của nút nay chạy ĐÚNG
      lõi của nút Định vị + tag cửa (Archivina) – lõi riêng `lib\loi_rieng\TagCua_xep_lai.py` (bản 13/11, chưa có phần vách
      kính) không còn được nạp, file giữ lại để đối chiếu. Kiểu tag chỉ còn là cách gọi lõi: `mau` / `goc` = AV-Tag-DOOR
      (`mau` nạp `.rfa` từ `lib\tag_rieng`), `chu` / `gon` = `ARV_TAG_GON`, `2o` = IN[30]. Kết quả: vách kính tag bằng Mark,
      cửa nằm trong vách kính không tag + không vào bảng thống kê; mặt bằng đã tag bằng bản trước thì lõi HỎI (hộp Yes / No
      của Revit, từng mặt bằng) rồi mới xoá tag cửa cũ trên cửa trong vách kính / vẽ lại bảng cũ. Bảng kiểm chỉ đổi dòng
      chú thích (không còn chữ "Không xoá gì"). Sửa cách xếp / vách kính ở `TagCua_TuDong.py` là nút này đổi theo.
      Thử nền nút thật (`_tmp\ho_so_duyet\thu_vk.py`, nút thử `ARVTestVK`, 2026-11-14):
      (A2) bản sao sạch ĐÃ TÁCH central, đủ 14 mục 5 phút 50 giây, 14 / 14 lên bản vẽ, 0 lỗi → file xem
      `_tmp\ho_so_duyet\xem\20_2.HQV_A_ThapB_Site_vach_kinh_Mark_du_14_muc.rvt` + ảnh `xem\21 – 25_*.png`: tag cửa
      55 / 78 / 41 / 188 + 51 cửa sổ (Tầng 5BA), tag vách kính 50 / 56 / 35 / 0 (chưa có Mark: 6 / 0 / 1), không tag
      39 / 70 / 42 cửa trong vách kính, bảng cửa đi TỔNG 55 / 78 / 41 / 188; bấm lại không đổi;
      (B) bản sao file 11 (đã tag bằng bản 13/11), chỉ 4 mục định vị cửa, hộp hỏi bấm Yes THẬT (không dùng biến trả lời
      sẵn): xoá 39 / 70 / 42 tag cửa cũ, tag 50 / 56 / 35 vách, vẽ lại 3 bảng, Tầng 5BA không đổi; bấm lại không đổi →
      `xem\19_file11_bam_lai_vach_kinh_Mark.rvt`; (C) kiểu `chu` (Tầng 2) + `2o` (Tầng 3BA) chạy đúng, có tag vách.
      Bảng cửa sổ Tầng 2 / 3BA nay trống (TỔNG 0, mọi cửa sổ đều là tấm vách kính) nhưng vẫn được đặt lên bản vẽ –
      người dùng chốt 2026-11-14: "Giữ như vậy" (không bỏ bảng trống, đừng đề xuất lại); nhãn
      viewport của bảng vẽ nằm dưới bảng, nhãn bảng cửa sổ tụt ra ngoài khung (có từ trước) – chưa xử lý. File
      `xem\18_*.rvt` là lượt thử lỗi do bản sao chưa tách central (thiếu 2 viewport), không dùng. Bản trước:
      `_backup\arv_ho_so_duyet_20261114_1323_truoc_vach_kinh.py`. Revit phải Reload pyRevit; người dùng chưa bấm
      (`Cần xác nhận lại`).
    - Bẫy: lần ĐẦU pyRevit nạp phiên có extension mới báo `PyRevitLoader - Error Loading pyRevit` (NullReference trong
      `HashSet.AddIfNotPresent`, `sessionmgr.py` 431) 1 lần; nạp lại thì được (4 lần sau đều được). Gặp thì đóng hộp thoại,
      Reload pyRevit / mở lại Revit. Thử nạp nhanh: `_tmp\ho_so_duyet\chay_thu_nap.ps1` (liệt kê tab / nút trên ribbon).
- **Agent `hs-tkbvtc`** (người dùng yêu cầu 2026-11-15 "tạo agent làm HS TKBVTC", trả lời 15 câu hỏi; quy tắc đã chốt ghi
  trong `.claude\agents\hs-tkbvtc.md`, công cụ trong skill `.claude\skills\hs-tkbvtc\`):
  - Subagent của Claude Code: làm trên bản sao model chỉ chứa link, phạm vi ngăn cháy lan / định vị cửa / định vị lan can
    louver / chi tiết cửa (+ chống thấm từ 2026-11-19); chỗ không chắc thì dừng hỏi; lỗi trình bày chỉ báo;
    bàn giao .rvt + ảnh + báo cáo tóm tắt + JSON phương án. Subagent không hỏi trực tiếp được → kết thúc lượt bằng mục
    `## CẦN NGƯỜI DÙNG TRẢ LỜI`, phiên chính chuyển lời rồi gửi câu trả lời tiếp cho agent đó (SendMessage).
  - **Mỗi lượt trọn 1 nút, duyệt đúng mới sang nút tiếp** (người dùng chốt 2026-11-19: "agent sẽ thực hiện từng nút trong 1
    lần, đúng t duyệt sẽ chuyển sang nút khác"; thay cho "làm thử 1 tầng mỗi loại rồi các tầng còn lại"). Thứ tự lượt:
    (1) Chống thấm → (2) Ngăn cháy lan → (3) Định vị cửa + Chi tiết cửa CHUNG 1 lượt → (4) Định vị lan can, louver. Một lượt
    = nút đó cho mọi tầng được giao (nhiều phiên thì 1 chuỗi), xong mới soát + báo; lỗi thì sửa / chạy lại trong lượt đó.
    Áp cả khi phiên chính tự chạy chuỗi HS TKBVTC. Công cụ: `ke_hoach.py` lập kế hoạch theo lượt (`LUOT`), `--tao-luot <k>`
    sinh 1 chuỗi cho cả lượt (`--tao-viec … thu|con_lai|tat_ca` vẫn còn). Sửa file agent / SKILL.md / `ke_hoach.py` 2026-11-19
    20:10, bản trước `_backup\*_20261119_2008_truoc_tung_nut.*`; thử `ke_hoach.py` trên bản chép phương án G19 Side (4 lượt,
    chuỗi lượt 3 = 1 phiên tag cửa + 6 phiên chi tiết cửa), chưa chạy việc thật theo cách này.
  - Chạy nền: `scripts\chay_nen.ps1 -Viec <json>` → journal mở `ext\mo_dau.rvt` (dự án trống tự tạo) → nút thử `Mo`
    (IronPython, mở file đích bằng API, workshared thì `DetachAndPreserveWorksets` = tách central, journal báo 0 dòng mượn)
    → nút `Chay` (CPython, `chay_hs.py`: khảo sát / chạy nút theo phương án qua thư viện nút Hồ sơ đã duyệt / kiểm tra bản
    vẽ / PNG / SaveAs file mới). Bẫy: CPython đã chạy rồi mới mở file bằng API thì Revit nạp `AcDbMgd` (tham chiếu
    `DesktopConnectorInterop` 26 không có) → mọi `clr.AddReference` sau đó lỗi; nên mở bằng IronPython trước.
  - Kiểm tra "ĐẠT" (câu 14): đúng số hiệu, viewport / bảng không tràn vùng vẽ khung tên, không đè nhau, tag không đè nhau.
  - Thử bản sao G19 (`_tmp\hs_agent\00_thu_G19\`): khảo sát ~40 giây; ngăn cháy + định vị cửa + chi tiết cửa Tầng 1 ~25
    giây, kiểm tra báo đúng 3 lỗi thấy trên ảnh. CHƯA thử trên Site HQV (link ở ổ A: – cần người dùng cho phép) và file
    workshared; người dùng chưa giao việc thật cho agent (`Cần xác nhận lại`). Nút Hồ sơ đã duyệt chưa chạy mục
    `ChiTietCua` / `thong_tin_du_an` của JSON phương án.
  - **Áp dụng ý tưởng repo BIMgent (TUM)** (người dùng 2026-11-17: "áp dụng những thứ đang học cho agent tkbvtc, k cần làm
    nhật ký"):
    - Thêm 4 script chạy NGOÀI Revit trong `scripts\` của skill, cách dùng ở mục "Công cụ soát ngoài Revit" của SKILL.md:
      - `ke_hoach.py`: kế hoạch 2 cấp + xem trước model + sinh chuỗi phiên;
      - `danh_gia.py`: 4 trạng thái bản vẽ, gợi ý theo loại lỗi, luật chạy lại có giới hạn;
      - `so_anh.py`: khoanh vùng khác giữa 2 ảnh;
      - `so_chuan.py`: chuẩn đã duyệt + so hồi quy.
    - Dùng chung `soat_chung.py` + bảng `mau\goi_y_sua.json` (tra theo loại lỗi thay cho đọc cả lịch sử bẫy).
    - File agent thêm các bước dùng 4 script này. Bản trước: `_backup\*_20261117_0848_truoc_ap_dung_BIMgent.md`.
    - Mới thử trên kết quả cũ (`_tmp\hs_agent_cai_tien\`), chưa dùng trong việc thật (`Cần xác nhận lại`).
    - Chưa làm ảnh đánh số tại chỗ lỗi: cần sửa `chay_hs.py`. Không sửa lúc chuỗi G19 Side 17 → 19 (sáng 17/11) đang chạy,
      vì mỗi phiên đọc lại file này.
  - **G19 Side lượt 3 Định vị cửa + Chi tiết cửa** (2026-11-21, trên bản chép mới `G19_A_Side` ổ A: 20/11 18:59 + link B2-L2
    18:54, người dùng cho chép): KTS đã đổi khung tên (`G19_Khung A1_TKCS`, ô giai đoạn in TKCS), mặt bằng `TẦNG 4-32` →
    `TẦNG 4`, Type Mark cửa. Định vị cửa 4 tờ A_TC.22.01 – 04 (1:150, `TC.22.MBDV Cua`); chi tiết 13 vách kính + 12 cửa đi + 5 cửa
    sổ → A_TC.14.01 – 12; kiểm tra 6 / 16 tờ ĐẠT (lỗi trình bày chỉ báo). Bàn giao `_tmp\hs_agent\02_G19_Side\ban_giao\59_*.rvt`
    – `63_*.rvt`, báo cáo `61_*.md`, nhật ký `02_G19_Side\nhat_ky.md`. Phiên chi tiết cửa Revit nền thoát giữa chừng 1 lần (sau
    55 phút), chạy lại thì qua. Người dùng nhận lượt 3 và bảo sang lượt 4 (không nói chữ "duyệt").
  - **G19 Side lượt 4 Định vị lan can, louver** (2026-11-21 19:33 – 19:50, 1 phiên từ file lượt 3): template `TC.25DV lancan
    louver` 1:150, A_TC.25.01 – 04; tầng 3, 4 tag 17 lan can + 20 louver (LV = lam thép lô gia + cửa sổ lật SA.L), tầng 1 / 2
    5 / 9 lan can chưa có Mark (chỉ liệt kê), tầng 4 thêm 1. Bàn giao `ban_giao\64_*.rvt` (lượt 3 + 4) – `67_*.json`, báo cáo
    `66_*.md`. Người dùng chưa duyệt (`Cần xác nhận lại`).
- `ARV_MBTuongXayTang_v1.dyn` (bộ AI REVIT `AI REVIT\TUONG XAY\` của đồng nghiệp, người dùng yêu cầu áp dụng 2026-11-04;
  bản gốc giữ nguyên, bản dùng ở `scripts\dynamo\`):
  - Chức năng: mặt bằng TƯỜNG XÂY (định vị tường) cả tầng theo mẫu FPT P5 A.CD.04.07: view mới chép thông số template
    `TC.04.MatBangTuongXay` (rồi bỏ gắn template), trục 2 đầu + dim trục 4 phía, chuỗi định vị tường theo mặt LÕI tường
    thô / má lỗ cửa / mặt cột vách link KC (chỉ mặt ngoài nhà + hành lang, không dim trong căn), legend "BẢNG KÝ HIỆU GHI
    CHÚ TƯỜNG", sheet A1; mặc định Dry-run; không tạo / sửa type, template, filter; log `Documents\ARV_Logs\`.
  - Sửa so với bản gốc: IN[0] Level mặc định trống (= tầng của mặt bằng đang mở) thay "TẦNG 3"; thêm IN[17] Đặt lên bản
    vẽ (False = không đụng sheet); số hiệu là sheet TRỐNG có sẵn thì đặt vào đó, giữ tên / khung tên / tham số; khung tên
    nhận dạng "Family : Type".
  - **Nút một chạm** `Archivina` → `HS TKBVTC` → `Tường xây` (icon mdi `wall`; người dùng yêu cầu 2026-11-04 bỏ hộp thoại
    17 ô): đứng ở mặt bằng tầng bấm → `arv_hoi_sheet.hoi_tuong_xay` (bảng như Chống thấm, chỉ khổ A1 vì bố cục lõi đo theo
    khung A1; sheet trống tên có "tường xây" thì gợi ý số đó) → view `MẶT BẰNG TƯỜNG XÂY - <tầng>`, tên bản vẽ
    `MẶT BẰNG TƯỜNG XÂY <TẦNG>`; tầng đã có view thì báo, không vẽ; Shift+bấm = hộp thoại 18 ô (Dry-run). Thử bản sao
    L3-32 (`_tmp\revit_tuongxay\thu2\`): đặt vào sheet trống A.TX.01, bấm lại không trùng; legend dùng lại legend có sẵn.
  - Thử Dynamo bản sao `G19_A_L3-32` (`_tmp\revit_tuongxay\thu1\`, view / sheet tên mới A199): 561 đoạn tường / 70 tuyến,
    8 dim trục, 15 chuỗi, 1 chữ dim còn chồng, 1/100, bấm lại dừng đúng; sheet khớp A140 đồng nghiệp đã dựng trong model
    (ảnh `co_san\`). Legend thiếu dòng cột vách BTCT vì bản sao không đọc được link KC. Một lần chạy trước đó Revit tắt
    đột ngột giữa transaction (không rõ nguyên nhân, lần sau cùng thao tác OK: `Cần xác nhận lại`; `lan2_sap\`).
  - Nút chưa bấm thử trong Revit thật, người dùng chưa duyệt (`Cần xác nhận lại`).
  - **Áp dụng `AI REVIT\TUONG XAY 2`** (người dùng yêu cầu 2026-11-09; 3 graph HQV tháp B Tầng 5BA, `_PhiaBac` / `_PhiaNam` chung
    code mới nhất, `_5BA` là bản cũ hơn): gộp 3 chiều vào `ARV_MBTuongXayTang_v1.py` (giữ phần riêng của máy; bản trước
    `_backup\*_20261109_1706*`). Mới: tách tầng thành nhiều tờ, trục theo CAD link, nét đứt đường cắt, ẩn trục / tường theo
    tiền tố, quay viewport 90° trước khi giảm tỉ lệ, 2 chuỗi dim hành lang, hành lang chỉ dim cửa + trục, Room coi như ngoài
    nhà (Logia), ô legend theo Cut Pattern vật liệu. IN[17] vẫn là Đặt lên bản vẽ, 8 ô mới là **IN[18] – IN[25]** (graph đồng
    nghiệp đánh IN[17] – IN[24]). Sửa thêm: chỗ cho đầu trục so le chỉ cộng vào crop khi có trục CAD (L3-32 TẦNG 3 không thì
    718 mm vượt vùng vẽ 697 mm); IN[17] False không gom sheet đang chứa view dùng lại. **Bật sẵn 3 quy tắc dim cho nút
    một chạm** (người dùng chốt 2026-11-09): IN[23] = 2, IN[24] = 1, IN[25] = `Logia;Lô gia;Lô Gia;LOGIA;LÔ GIA` (so khớp đúng tên
    Room, phân biệt hoa thường); 5 ô còn lại trống, Shift+bấm thì nhập được. Thử bản sao L3-32 TẦNG 3 (27 Room `Logia`, ảnh
    `_tmp\tuongxay2\thu1\l3b - Sheet - A-TX-78 ...png`): 25 chuỗi, 0 chữ chồng, 1/100; mặt ngoài chỉ còn cửa sổ, cửa lùa, trục;
    nút sinh lại 17:21 (bản trước `_backup\*_20261109_1721_truoc_bat_quy_tac*`). Phần dùng chung luôn áp dụng: mốc khuất sau tường không vào chuỗi hành lang (L3-32 hành
    lang 76 → 45 mốc), view Fine, chữ dim tránh trục / tường. 3 graph chép vào `scripts\dynamo\` với Dry-run bật, Làm lại
    tắt (bản đồng nghiệp: Dry-run tắt, Làm lại bật), code giữ nguyên của đồng nghiệp.
    Thử bản sao (`_tmp\tuongxay2\thu1\`): HQV Dry-run bản gộp = code đồng nghiệp (chỉ khác số ô trong 1 dòng thông báo), dựng
    Phía Bắc ACD.08.02 + Phía Nam ACD.08.04, 14 / 12 chuỗi, 0 chữ chồng; L3-32 đặt sheet A.TX.77 1/100, bấm lại dừng đúng. Nút
    sinh lại 17:17, Revit phải Reload pyRevit; vỏ nút chưa bấm thử, người dùng chưa duyệt (`Cần xác nhận lại`).
- **Chi tiết CAD → legend 2D** (người dùng yêu cầu 2026-11-13, file `Desktop\CÔNG VIỆC\CT Cua khanh.dxf` 25 ô chi tiết cửa,
  bản chép `_tmp\ct_cua_legend\CT_Cua_khanh.dxf`; quy trình + biến môi trường trong `scripts\cad_legend\README.md`):
  - Yêu cầu: hatch = Filled Region, nét trùng 1 nét, mỗi ô 1 detail group. Người dùng chốt thêm: 1 kiểu chữ (Arial, cỡ
    2,5 / 3,5 / 5 mm), 1 kiểu dim (`CTC_Dim 2.5mm`). Hệ số rộng chữ + dim do Claude chọn: bản đầu 1,0, từ tối 13/11 là 0,8
    (chữ CAD 73 % rộng 0,8; để 1,0 thì nhãn đè đường dẫn, tên ô tràn khung; đổi bằng `ARV_CTC_RONG_CHU`); người dùng chưa
    nói gì về việc này (`Cần xác nhận lại`).
  - Cách làm: `tach_region.py` + Core Console nổ REGION / 3DSOLID (ezdxf không đọc ACIS SAB; Core Console 2027 văng khi mở
    thẳng DXF gốc) → `trich_xuat.py` (DXF → `ct_cua.json`) → `ve_legend.py` (CPython pyRevit, nhân bản 1 legend có sẵn vì
    API không tạo legend mới).
  - Bẫy: dim giữa 2 tham chiếu ĐIỂM (đầu mút nét) bị Revit vẽ XIÊN theo đường nối 2 điểm → mỗi điểm đo bám 1 nét VUÔNG
    GÓC với phương đo (nét CAD thật đúng vị trí, không có thì nét phụ `<Invisible lines>` dài 2 mm). Revit không nhận nét
    ngắn hơn 0,7804 mm. API không ẩn được Group, ẩn tạm ~77 nghìn phần tử trong legend chạy quá 9 phút → ảnh từng ô phải
    vẽ riêng từng ô vào legend tạm (`thu_anh_o.py`). `hash()` của Python đổi theo phiên → mã kiểu hatch phải tính bằng
    md5. Script qua nút thử phải UTF-8 KHÔNG BOM. `NewGroup` lỗi `shouldElementBeAddedToGroupByParent` khi danh sách có
    id đã bị xoá lúc commit → lọc id còn sống trước.
  - **Bản sửa 2026-11-13 tối / 14 sáng** (người dùng: "chạy tiếp cái này", rồi "Làm tiếp"):
    - 17 hatch lỗi đều là vùng rất nhỏ (0,4 × 2,5 mm, 1 × 2 mm, dải 150 × 0,4 mm) bị bước lọc đoạn ngắn làm méo → biên dự
      phòng 4 mức dựng từ biên thô: nắn biên, nở 0,25 mm, nở 0,5 mm, hình bao (chỉ vùng nhỏ); Revit thử lần lượt.
    - Lỗi có sẵn từ bản đầu, thấy khi đối chiếu ảnh với CAD: dim xiên; nền che chữ của MULTILEADER vẽ thành ô đen (nay là
      vùng che trắng); chữ multileader tách mảnh "Tay ch ống" (nay 1 khối chữ); mũi tên ghi chú xanh lá (nay đen); đoạn
      MTEXT dài không xuống dòng, tràn sang ô bên (nay bó theo khung CAD + 3 %); MTEXT có căn lề riêng của đoạn (`\pxq…`)
      khác điểm neo (6 đoạn); 16 nhãn còn nguyên mã `\U+XXXX` ("TAY CO ÂM C\U+1EECA").
    - Chạy nền trên bản sao SẠCH Site HQV (`_tmp\ct_cua_legend\rvt_sach4\Site.rvt`, link đặt không nạp; bản sao đã chạy bản
      cũ thì kiểu `CTC_*` trùng tên bị dùng lại): 25 ô / 25 group, **0 lỗi** – 66.058 nét, 9.037 cung, 1.225 hatch (63 vẽ
      bằng biên dự phòng, nặng nhất là nở 0,5 mm), 91 vùng che, 954 chữ, 537 dim (456 bám nét CAD thật, 305 nét phụ, 94 ghi
      đè chữ theo CAD, 1 dim Revit đo lệch CAD > 0,6 mm chưa tra); 12 – 20 phút. Đã soi ảnh từng ô 11 / 25 ô, đối chiếu ảnh
      CAD dựng bằng ezdxf ở 4 ô (DF02, rèm ngăn cháy, CCN 6400, cửa chống ngập hầm); 14 ô cửa cùng khuôn chưa soi từng ô.
    - Chưa xử lý: hatch đặc của hình vẽ giữ màu CAD (thép xanh dương, mũi tên ký hiệu mặt cắt xanh lá); dim CAD chữ to
      thành 2,5 mm vì chỉ 1 kiểu dim; 2 OLE2FRAME (ảnh / bảng nhúng) và nền che của 2 MTEXT thường không vẽ.
  - Kết quả gửi duyệt bản cuối: `_tmp\ct_cua_legend\duyet_20261114\` (ảnh toàn bộ, ảnh 25 ô, so sánh trước – sau, log,
    `.rvt`). `duyet_20261113\` là bản cũ: 01 – 06 bản thử chiều 13/11 (`06_*.rvt` có 2 legend bản 23 lỗi / 17 lỗi), 07 – 10
    bản tối 13/11 (còn lỗi chữ multileader, mã `\U+`, căn lề đoạn).
  - **Người dùng chốt 2026-11-14: "không cần làm nút, cho t file b đã làm rồi thôi"** → KHÔNG làm nút pyRevit cho việc
    này; bàn giao file `_tmp\ct_cua_legend\duyet_20261114\05_Site_legend_CT_cua.rvt` (bản sao model Site 12/11 18:43, link
    đặt không nạp, legend `CHI TIẾT CỬA (CAD)`). Người dùng không nói gì về ảnh / chữ rộng 0,8 / màu hatch
    (`Cần xác nhận lại`). Muốn chạy cho file CAD khác thì làm lại theo các bước trong README (máy khác cần Python có
    ezdxf + shapely và Core Console để nổ REGION).
  - **File thứ 2 `Desktop\CÔNG VIỆC\ctchung.dxf` (người dùng 2026-11-14: "tiếp tục với file này") – XONG 15:00**, bàn
    giao `_tmp\ct_chung_legend\duyet_20261114\` (`01_Site_legend_CT_chung_va_CT_cua.rvt` = bản sao sạch Site, link không
    nạp; 7 legend `CHI TIẾT CHUNG (CAD) 01 – 07` + legend `CHI TIẾT CỬA (CAD)` vẽ lại bằng mã đã sửa; ảnh; so sánh bản in
    AutoCAD – Revit 49 ô; `05_DOC_TRUOC.txt`). 8 legend 0 lỗi. Người dùng chưa duyệt (`Cần xác nhận lại`). Giữa chừng
    người dùng bảo đóng gói → `_dist\CAD_Legend_20261114\` + `.zip` là bản TRƯỚC các sửa dưới đây.
    - File là chi tiết chống thấm + chống mối: 6 tờ + bảng ký hiệu, 49 ô (`o_cfg.json`). Tỉ lệ SUY RA từ khung (cùng cỡ
      giấy 695,5 × 560,8 mm): tờ A, B 1:50; C, D, F 1:30; E 1:10; ký hiệu 1:200 (`Cần xác nhận lại`) → mỗi tờ 1 legend.
    - Bộ script nay làm được nhiều tờ / nhiều tỉ lệ, đổi TCVN3 / VNI (`ma_chu.py`), MTEXT thụt lề đoạn (`\pxi` bội chiều
      cao chữ, `\pi` không `x` = đơn vị bản vẽ, đã kiểm bằng bản in AutoCAD); cách dùng ở `scripts\cad_legend\README.md`.
    - **Lỗi của bản cửa đã bàn giao** (`ct_cua_legend\duyet_20261114\05_*.rvt`), đã sửa trong bản mới: cung biên hatch
      chiều kim đồng hồ bị lật (ezdxf luôn lưu góc ngược chiều kim; 18 hatch sai ở RÈM NGĂN CHÁY / SA.LX / SA.C1);
      209 polyline có bề rộng vẽ thành nét mảnh (nay vùng đặc); 490 nét đứt chu kỳ quá nhỏ (in ra liền); 24 MTEXT thụt lề
      lệch chỗ; chữ font TCVN3 chữ hoa.
    - Cỡ chữ: thêm 2,0 mm (Claude chọn) và **7 mm (người dùng chọn 2026-11-14 15:10 "Thêm cỡ 7 mm")** →
      `ARV_CTC_CO_CHU=2.25:2,3.3:2.5,4.6:3.5,6:5,:7`; bản dùng `duyet_20261114\06_Site_legend_CT_chung_va_CT_cua_co7mm.rvt`
      (bản 01 cùng thư mục là bản chưa có cỡ 7). Legend cửa vẫn 3 cỡ. Hatch đặc giữ màu CAD; 1 kiểu dim 2,5 mm
      (`Cần xác nhận lại`, đã ghi trong `05_DOC_TRUOC.txt`).
    - Bẫy chạy nền: `chay_test.ps1` dừng phiên khi 10 phút không có dòng `=== ` mới trong báo cáo → `ve_chung.py` truyền
      `_nhip` cho `ve_legend.py` ghi 1 dòng mỗi ô (lần đầu legend cửa bị dừng ở ô 13). Nút thử riêng `ARVTestCL`
      (`_tmp\ct_chung_legend\ext\`, `chay_nen_cl.ps1`), không dùng `hs_site_link\buoc.txt` chung.

### Đọc file DWG không cần mở AutoCAD
Dùng `C:\Program Files\Autodesk\AutoCAD 2027\accoreconsole.exe /i <bản sao.dwg> /s <script.scr>`:
- Luôn chạy trên **bản sao** đặt trong `D:\AI\_tmp\`, không chạy trên file gốc.
- Console không có COM → chỉ dùng AutoLISP thuần (`entget`, `tblnext`, `dictsearch`), không dùng `vla-*` / `vlax-*`.
- `(load "...lsp")` bị SECURELOAD chặn ngoài thư mục tin cậy → chép nội dung LISP thẳng vào file `.scr` (bỏ dòng trống). Không tự đổi `SECURELOAD`.
- Ghi kết quả bằng `(open file "w" "utf8")` để giữ tiếng Việt.

### Xem bản vẽ DWG (xuất ảnh để Claude nhìn)
- Script mẫu: [_tools/plot_png.scr](_tools/plot_png.scr) xuất ra PNG 1600×1280 bằng `PublishToWeb PNG.pc3`, sau đó Claude đọc ảnh. [_tools/plot_pdf.scr](_tools/plot_pdf.scr) xuất ra PDF A1 bằng `DWG To PDF.pc3` để người dùng xem.
- Đổi đường dẫn đầu ra trong script trước khi chạy. Muốn xem chi tiết một vùng thì đổi vùng in từ `E` (Extents) sang `W` (Window) kèm toạ độ hai góc.
- Claude chưa đọc trực tiếp được PDF (máy chưa có trình render PDF) → khi cần nhìn bản vẽ thì xuất PNG.

### Công cụ Python
- Python 3.12 (cài cho user). Môi trường riêng tại `D:\AI\_tools\venv`, đã có `ezdxf` (đọc/sửa DXF), `openpyxl` (Excel), `shapely` (hình học), `matplotlib` (vẽ ảnh xem lại), `pywin32` (COM AutoCAD).
- Chạy bằng `D:\AI\_tools\venv\Scripts\python.exe`; không cài gói vào Python hệ thống.
- DWG → DXF: dùng Core Console với lệnh `DXFOUT`, sau đó xử lý bằng ezdxf.

### Revit (pyRevit)
- Đã cài **pyRevit 6.5.5** cho user (2026-10-27, người dùng cho phép; bộ cài `_tmp\pyrevit_setup\`) tại `%APPDATA%\pyRevit-Master`, attach vào **Revit 2027**. pyRevit 6.4 lỗi engine CPython trên Revit 2027 (`'3.12.3' was not in a correct format`). Bản 7.0 dạng admin từng crash khi cài (`ucrtbase.dll`), nên dùng bản cho user. Cấu hình `cpyengine = 3123`.
- Lệnh CLI: `C:\Users\Khanh\AppData\Roaming\pyRevit-Master\bin\pyrevit.exe` (đã có trong PATH của user, cửa sổ shell mới mới nhận). Kiểm tra bằng `pyrevit env`.
- `pyrevit run` **không dùng được trên Revit 2027** (6.4: xung đột DLL `pyRevitLabs.PyRevit.Runtime`; không đọc được phiên bản file G19). Thay bằng: mở Revit 2027 bằng journal (mở bản sao `.rvt` + `Jrn.RibbonEvent "Execute external command:CustomCtrl_%CustomCtrl_%<Tab>%<Tiêu đề panel>%<Nút>:<lớp lệnh>"`, tên lớp xem trong `%APPDATA%\pyRevit\2027\<extension>.cs`), chờ file kết quả rồi đóng phiên: `_tmp\pyrevit_test\chay_test.ps1` + nút thử ASCII `_tmp\pyrevit_test\ext\ARVTest.extension` (chỉ thêm vào Extension Search Path khi thử, xong gỡ bằng `pyrevit extensions paths forget`). Panel có dấu tiếng Việt thì journal không gọi được → dùng nút thử tên không dấu.
- Engine mặc định của pyRevit là IronPython 2.7.12. Muốn dùng CPython3 thì thêm dòng `#! python3` ở đầu script. Trong CPython của pyRevit, `List[T](list Python)` lỗi → tạo List rỗng rồi `Add`.
- Script pyRevit lưu tại `scripts/pyrevit/`. **`ARVTools.extension`** (tab **Archivina**, 22 nút): bộ Dynamo `file mau revit\dynamo\ARV_*_v1` + Chống thấm, sinh bằng `scripts\pyrevit\build_from_dynamo.py` (không sửa tay file trong `Archivina.tab\`), thư viện chung `lib\arv_dynamo_host.py`; xem `scripts\pyrevit\README.md`. **Bố cục gọn** (người dùng yêu cầu 2026-11-03): panel Hồ sơ đổi tên hiện thành **HS TKBVTC** (thư mục vẫn `HoSo.panel`, nút lớn); Kết cấu / Kiến trúc / Hoàn thiện / Thiết bị WC / Nội thất xếp nút nhỏ chồng 2–3 nút (`STACKS` trong builder, thư mục `<Panel><k>.stack`); bản trước `_backup\ARV Tools.tab_20261103_1416\`. **Đổi tên tab ARV Tools → Archivina + bỏ panel MEP** (người dùng yêu cầu 2026-11-04): thư mục tab `Archivina.tab` (`TAB` trong builder; thư mục extension giữ `ARVTools.extension`), 4 nút MEP (Thiết bị WC từ CAD, 2 nút ống thoát nước, ống gió) chuyển vào `_backup\MEP.panel_20261104_1140\`, graph gốc vẫn còn; còn 40 nút (41 sau khi thêm nút Tường xây 2026-11-04); bản tab trước `_backup\ARV Tools.tab_20261104_1140\`; Revit phải Reload pyRevit; chưa xem trong Revit thật (`Cần xác nhận lại`). **Icon nút** (người dùng duyệt ảnh xem trước 2026-11-03): mdi trắng đen như K-TOOL, nguồn `scripts\pyrevit\icons\` (`<Tên>.png` đen + `<Tên>.dark.png` trắng), builder chép thành `icon.png` / `icon.dark.png`; bản trước khi gắn `_backup\ARV Tools.tab_20261103_1429\`. **Thu gọn bằng nút xổ** (người dùng duyệt ảnh 2026-11-05): Kết cấu / Kiến trúc / Hoàn thiện / Thiết bị WC / Nội thất gộp thành 1 panel **Dựng mô hình**, mỗi nhóm 1 nút lớn xổ xuống (`PULLDOWNS`, `GOP_PANEL` trong builder; `DungMoHinh.panel\<Nhóm>.pulldown\`), panel cũ chuyển vào `_backup\<Nhóm>.panel_20261105_0918\`, bản tab trước `_backup\Archivina.tab_20261105_0913\`; chưa xem trong Revit thật (`Cần xác nhận lại`). Chưa xem bố cục + icon trong Revit thật (`Cần xác nhận lại`). Đã chạy thử dry-run trên bản sao G19 (2026-10-27): 22/22 không lỗi vỏ; 13 nút đọc CAD chưa thử được vì G19 không có CAD link, chưa thử ghi thật (`Cần xác nhận lại`).
- **Gói Archivina cho máy khác** (2026-11-03): `scripts\pyrevit\dong_goi.ps1` → `_dist\ARVTools_<ngày>\` + `.zip` (~89 MB, kèm bộ cài pyRevit 6.5.5); máy đích chạy `CAI_DAT.bat` (đăng ký `<gói>\ARVTools` vào Extension Search Path). Family vách kính định dạng 2027. Đã thử đóng gói + phần dò của bộ cài trên máy này; chưa cài thử trên máy khác (`Cần xác nhận lại`). **Gói RIÊNG nút Vách kính** (người dùng yêu cầu 2026-11-04): `scripts\pyrevit\dong_goi_vach_kinh.ps1` → `_dist\ARVVachKinh_<ngày>\` + `.zip` (~88 MB, gần hết là bộ cài pyRevit; `-KhongKemPyRevit` còn ~6,7 MB), extension `ARVVachKinh.extension` (startup.py updater + panel VachKinh + `lib\arv_vach_kinh*.py` + `lib\vach_kinh\`), bộ cài nguồn `scripts\pyrevit\goi_vach_kinh\` (máy đã có ARVTools đầy đủ thì báo trùng nút, hỏi có cài thêm). Đã kiểm cú pháp bộ cài + không thiếu module; chưa cài thử, chưa nạp trong Revit (`Cần xác nhận lại`). Gói mang đủ kiểu vách kính: `lib\vach_kinh\ARV_VachKinh_Nguon.rvt` (5 kiểu đố / vách ARV + panel kính + vật liệu, xem skill `vach-kinh-revit`), mô hình thiếu thì nút tự chép; thử trên dự án trống OK 2026-11-04.
- Model đang mở trong Revit của người dùng thì không đụng tới. Luôn chạy trên bản sao `.rvt` trong `D:\AI\_tmp\`.
- **Bản sao của model workshared phải TÁCH central trước khi thử ghi** (tìm ra 2026-11-14): bản chép của file central /
  file local mở thẳng bằng journal vẫn là file local của central THẬT (`\\192.168.100.242\…` = ổ A:); sửa phần tử đã có
  trong central (view / sheet có sẵn, Mark tường…) là Revit tự MƯỢN phần tử đó từ central thật dưới tên người dùng, và
  khi central đã đổi thì báo `IDS_OWN_ELEMENTS_BUT_OUT_OF_DATE` rồi journal tự huỷ bước đó (2 mục của nút Hồ sơ đã duyệt
  không lên bản vẽ ở lần bấm đầu). Các phiên thử 13/11 – 14/11 trên bản sao Site + L1-L3 đã mượn vài phần tử như vậy
  (không phiên nào Synchronize nên nội dung central không đổi; quyền mượn trả lại khi người dùng Synchronize /
  Relinquish All Mine; đã báo người dùng). Cách làm đúng: trong phiên nền, TRƯỚC khi sửa gì, `doc.SaveAs(<đường dẫn mới
  trên D:>, WorksharingSaveAsOptions.SaveAsCentral = True)` rồi thử trên chính file đó (mẫu `_tmp\ho_so_duyet\thu_vk.py`,
  biến `ARV_THU_TACH`); bản đã tách của Site HQV: `_tmp\ho_so_duyet\rvt_tach\2.HQV_A_ThapB_Site.rvt`. Xong mỗi phiên kiểm
  journal không có `borrowFromCentral` tới ổ mạng. Bản sao của file đã "SaveAs central" trên D: thì an toàn.
- **Áp dụng bộ `AI REVIT` của đồng nghiệp** (2026-11-03, người dùng yêu cầu "áp dụng tất cả"; nguồn `D:\AI\AI REVIT\` = repo `antt-cell/arv-bim-claude` commit `b7381e6`, giữ nguyên, không đẩy lên GitHub của máy này):
  - **MCP `revit-archivina`** (Claude đọc trực tiếp Revit 2027 đang mở): mã ở `scripts\mcp\revit-archivina\` (đã build .NET 10, manifest `%APPDATA%\Autodesk\Revit\Addins\2027\ArchivinaRevitMcp.addin`, tab Revit **Archivina MCP**, cổng `127.0.0.1:9878`); đăng ký `D:\AI\.mcp.json` (venv `_tools\venv`, đã cài `mcp` 2.3.0), quyền trong `.claude\settings.json`: 12 tool đọc tự do, 9 tool tạo / mở / ghi phải hỏi, MCP cũ `revit` bị chặn. Chỉ sửa `core\Safety.cs`: thư mục bản sao mặc định `D:\AI\_tmp\revit-mcp` thay ổ mạng `H:`. Quy tắc dùng (theo bộ gốc): tool ghi chỉ chạy khi người dùng tự bấm **Cho phép ghi** trong Revit VÀ file là bản sao (do `rv_tao_du_an` / `rv_luu_ban_sao` tạo); hỏi trước mỗi lệnh ghi (file, việc, số phần tử); không bao giờ tìm cách vượt chốt chặn; trạng thái THỬ NGHIỆM, CHƯA DUYỆT. Chưa kết nối thử với Revit trên máy này (`Cần xác nhận lại`). Xem `scripts\mcp\revit-archivina\README.md`.
  - **Dynamo + nút**: `file mau revit\dynamo` cập nhật 9 graph + thêm 17 graph (thiết bị WC, nội thất, len chân tường, trát gờ logia), mô tả trong `README_AI_REVIT.md` cùng thư mục; Archivina nay 44 nút (thêm panel Thiết bị WC, Nội thất; 45 nút sau khi thêm Chi tiết cửa 2026-11-03). Bản cũ `_backup\*_20261103_1049*`.
  - `scripts\pyrevit\ARV.extension\` (tab ARV gốc của đồng nghiệp): mới chép, chưa đăng ký vào pyRevit.
- **Nút Vách kính** (`Archivina` → panel `Vách kính`, 2026-11-01, IronPython, viết tay): curtain wall chia đố 65 theo quy tắc VK / MDVK (mỗi ô < 1200 chia đều, cửa sổ `CuaSoVK_A_loai2` / cửa đi `Door-Curtain-Wall-Double-Glass` theo rộng tâm - tâm + cao nhập trong bảng WPF), vách góc vuông như mẫu `file mau revit\file vach kinh.rvt` (đố góc 150 x 150 + kính góc), updater `startup.py` tự chia lại khi đổi chiều dài / chiều cao; không dim, không view mặt đứng, không lam. Quy tắc + cách thử: skill `vach-kinh-revit`. Đã thử lõi, bảng (PNG ngoài màn hình), updater, vỏ nút trên bản sao; người dùng chưa bấm thử (`Cần xác nhận lại`). IronPython 2.7 trên .NET 10: không lồng `try` trong `except` (Revit thoát), `.Name` của ElementType đọc qua `Element.Name.GetValue`.
- **Nút xổ `HS PCCC` trong tab Archivina** (người dùng yêu cầu 2026-11-17: "áp dụng `AI REVIT\CaiDat_PCCC_2026.11.13.exe`
  cho máy của t", "tạo ra 1 nút riêng của HS PCCC trong Archivina", chọn bố cục 1 nút xổ):
  - Nguồn: bộ cài IExpress của đồng nghiệp, không chữ ký số, bản 2026.11.13 (bản thử) = `CAIDAT.cmd` + `PCCC.zip`
    (extension pyRevit IronPython 18 nút + `family\TN_Tag_DoDai.rfa`). KHÔNG chạy `.exe`: tách CAB bằng `expand.exe`
    (`_tmp\caidat_pccc\`), không ghi gì vào `%APPDATA%` / ổ C:.
  - **GỘP HẲN vào `ARVTools.extension`** (người dùng chọn "Gộp hẳn vào Archivina" 2026-11-17 09:40, thay cho bản đầu là
    extension riêng qua junction `scripts\pyrevit\PCCC.extension` – junction đó đã mất trước khi gỡ, không rõ do đâu):
    `Archivina.tab\HSPCCC.panel\HSPCCC.pulldown\<18 nút>` (+ `icon.png` / `.dark.png` mdi `fire-extinguisher`),
    thư viện PCCC ở `HSPCCC.panel\lib` (pyRevit có đưa lib cấp panel vào SearchPaths – đã đọc từ lớp lệnh biên dịch,
    thứ tự: nút, `ARVTools.extension\lib`, `HSPCCC.panel\lib` → module Archivina trùng tên sẽ che module PCCC; hiện
    không trùng), family ở `ARVTools.extension\family\TN_Tag_DoDai.rfa` (tn_revit tìm `<lib>\..\..\family`) → KHÔNG sửa
    dòng mã nào của đồng nghiệp, chỉ dời thư mục. Builder: `PANEL_VIET_TAY = ["VachKinh", "HSPCCC"]` (build lại không
    mất); `dong_goi.ps1` chép cả extension nên gói `_dist` mang theo (chưa đóng gói lại). `Cấu hình dự án` gọi file của
    `Gán Fire Rating` cùng thư mục → 2 nút phải nằm chung.
  - Nguồn đã xếp lại (dạng extension riêng) giữ ở `_tools\PCCC-Revit\` (đọc `00_CAI_TAI_O_D.txt`). Bản trước:
    `_backup\PCCC.tab_20261117_0925_*`, `_backup\build_from_dynamo_*_truoc_HS_PCCC.py`,
    `_backup\Archivina_tab_bundle_*_truoc_HS_PCCC.yaml`.
  - `.gitignore` bỏ `HSPCCC.panel/`, `_tools/PCCC-Revit/`, bản backup PCCC (người dùng KHÔNG chọn đẩy lên GitHub; family
    bị `*.rfa` bỏ sẵn). Gỡ: chuyển `HSPCCC.panel` ra `_backup`, bỏ `HSPCCC` khỏi `PANEL_VIET_TAY` + `bundle.yaml` tab,
    Reload pyRevit (KHÔNG chạy `GO_CAI_DAT.cmd`, file đó gỡ bản ở `%APPDATA%`). Bộ cài `.exe` mới: tách CAB, chép đè
    các thư mục nút + lib theo cách này.
  - Thử nền 2026-11-17 09:49 – 09:53 (nút thử tạm `ARVTestPCCC` CPython, đã gỡ; dự án trống): pyRevit nạp không lỗi,
    panel `HS PCCC` sau `Vách kính`, đủ 18 nút + vạch chia; SearchPaths như trên. Bẫy khi thử: nút thử IronPython có
    `lib` cấp panel + nút xổ thì journal đứng (không rõ vì sao) → dùng nút CPython; ID nút trong nút xổ dạng
    `CustomCtrl_%CustomCtrl_%CustomCtrl_%<Tab>%<Panel>%<Pulldown>%<Nút>` (3 lần `CustomCtrl_`). Chưa bấm nút PCCC nào
    trên model; tool tự ghi gỡ lỗi vào `%LOCALAPPDATA%\pccc-*-rvt`; Revit đang mở phải Reload pyRevit; người dùng chưa
    xem (`Cần xác nhận lại`).

## Skill công ty (ARCHIVINA)
Đặt tại `.claude\skills\`, nguồn: github.com/anhnh-archivina/archivina-claude-skills. Mỗi skill đã được chỉnh cho máy này trong mục "Áp dụng tại D:\AI" của file `SKILL.md`; bản tải về chưa chỉnh được lưu trong `_backup\`.

| Skill | Dùng khi | Commit đã tải | Trạng thái |
|---|---|---|---|
| `dien-tich-ch` | Bo polyline diện tích thông thủy từng phòng, đường bo căn hộ, nhãn `DTCH` (Field), xuất Excel | `c207ea1` (2026-10-21) | Đã cài, đã chạy thử `--help`; chưa chạy trên bản vẽ thật (`Cần xác nhận lại`) |
| `ngan-chay-truc-hkt` | Hatch ngăn cháy lan trục / hộp kỹ thuật trên mặt bằng tầng (nhận theo ống đứng + dấu X, loại thang máy và lỗ mở không ống), bo + hatch luôn trên layer `A-Material`, vẽ vào bản sao, xuất Excel + PNG | Tự viết tại máy này (2026-10-22), học từ `file mau\254HQV-Thap B-Mat bang tang 4 ngan chay lan.dwg` | Bản mới nhất `_v4` trong `file mau\01_NganChay\`: tầng 4 Tháp B 116 vùng, CT1 (layer không chuẩn) 99 vùng; bản mẫu vẫn phủ 91/91; chưa mở trong AutoCAD thật |
| `truc-lo-mo-mep` | Chèn dynamic block `A-MEP` (khung + X + dim + Field m²) co giãn khít từng trục / hộp kỹ thuật (dò bằng `nc:do` của NCL), **layer luôn là `A-MEP`** (tuân thủ tuyệt đối), vào bản sao, xuất Excel. Gán tham số dynamic cần COM nên script chạy `acad.exe /b` (AutoCAD đầy đủ, tiến trình riêng), không dùng Core Console; LISP **một file** `scripts\lisp\Lomo.lsp` (gộp sẵn phần dò trục của NCL bằng `gop_lomo.ps1`, không sửa tay), lệnh `LOMO` | Tự viết tại máy này (2026-10-22), block lấy từ `file mau\FILE MẪU LỖ MỞ.dwg` (file block `assets\A-MEP_thu_vien.dwg` không đẩy lên GitHub và không bắt buộc: thiếu thì lệnh tự dựng block tĩnh `A-MEP <rộng>x<dài>`, sửa 2026-10-23) | Bo theo hình lỗ mở: hộp chữ L / T tách thành nhiều A-MEP, mỗi ô lỗ mở 1 block. Các A-MEP vừa chèn được gom vào 1 block `LO MO MEP` tại 0,0. Tầng 4 Tháp B (`file mau\02_LoMo\..._lo mo_v4.dwg`): 116 vùng → 118 block trong `LO MO MEP`, layer `A-MEP`, khớp khung ≤ 0.22 mm. Bo cả hộp xoay xiên (2026-10-23): MB Tầng 5 (`file mau\02_LoMo\MB Tang 5_lo mo_v3.dwg`, cánh xoay ~36,87°) 223 block (48 ô X xoay + 13 khung MEP xoay), 5 khung hình thang để xem lại; file này không xuất được DXF (lỗi có sẵn trong bản gốc) nên chỉ kiểm qua log + ảnh; chưa mở trong AutoCAD thật (`Cần xác nhận lại`) |
| `chong-tham-mat-bang` | Tìm phòng ướt (WC, lô gia / ban công, phòng rác + buồng đệm, phòng KT nước) rồi vẽ bo mặt lõi tường + hatch `_U` 45°/400 màu 3 + nét vén chân tường (ngắt tại cửa đi), tất cả trên `A-Material`, gom block `CHONG THAM`, vào bản sao, xuất Excel + PNG. LISP `scripts\lisp\CHONGTHAM.lsp`, lệnh `CHONGTHAM`. **`CHONGTHAM.lsp` là MỘT FILE** (2026-10-23): nhúng sẵn bộ nhận diện PowerShell + Python (cả 2 file của `dien-tich-ch`), lần đầu tự giải nén ra `<gốc>\_tools\chongtham_<bản>\`; Python dùng gói mang theo `_tools\CHONGTHAM_python` (chép sang `<ổ>:\AI\_tools\` máy kia, không cài); file gộp tự động bằng `scripts\gop_chongtham.ps1` từ `lisp\chongtham_nguon.lsp` + script, không sửa tay | Tải từ github.com/LeKhanh2709-pro/archivina-ai commit `f3d1ea6` (2026-10-23), viết trên máy khác (AutoCAD 2021 tại `D:\autocad`) | Đã cài; máy này Core Console tự chọn AutoCAD 2027 + `/product ACA`, đã chạy `--help`. Kết quả kiểm chứng ghi trong skill (tầng 4 Tháp B 82 vùng, CT1 81 vùng) làm trên máy khác. Tại máy này (2026-10-23): sửa `dwg_to_dxf_aec.ps1` cho AutoCAD 2027 (EXPLODE trong `command` hỏi tiếp `Select objects:` → thêm hàm `xpl` gửi Enter khi bit 1 của `CMDACTIVE` còn bật; không xét `CMDACTIVE > 0` vì trong script luôn có bit 4). CT1 nổ AEC 10 giây, dò ra 46 WC + 31 lô gia + 2 phòng rác + 2 buồng đệm + 2 KT nước, 4 `can_xem`, khớp số liệu máy cũ. Lệnh `CHONGTHAM` chạy đầy đủ bằng `acad.exe /product ACA /b` trên bản sao CT1 (136 giây) → `file mau\03_ChongTham\CT1- MB TANG 5A-10_chong tham.dwg`: 83 bo + 6 đảo + 83 hatch + 141 nét vén trong block `CHONG THAM`, AEC 972 = 972; người dùng chưa duyệt (`Cần xác nhận lại`). Lệnh không còn hỏi lưu: có thay đổi chưa lưu thì tự `-WBLOCK *` ra bản tạm (đã chạy thử, 142 giây, kết quả như cũ). Mặc định không tạo Excel (cờ `--excel`). Xref ngoài: đọc riêng từng file xref (không bind, kể cả bản tạm; người dùng cho đọc xref ở ổ `A:`): CT2 (20 căn là xref) → `file mau\03_ChongTham\CT2 - Mat bang tang 5A-10_chong tham.dwg`, 80 phòng (48 WC, 26 lô gia, 2 rác, 2 đệm, 2 KT nước), 227 giây, xref còn nguyên 32; CT1 kiểm tra lại vẫn 83. Chưa được người dùng duyệt (`Cần xác nhận lại`). `kiem_tra_block.py` cần ODA File Converter (chưa cài) → kiểm tra thay bằng Core Console. Skill `dien-tich-ch` có cùng lỗi EXPLODE, chưa sửa. **Sửa 2026-10-29** (người dùng báo lô gia CH25 tầng 4 Tháp B vẽ sai: nét vén chạy kín qua 2 cửa trượt vì cửa AEC nằm trên layer `0`): `dwg_to_dxf_aec.ps1` chuyển cửa AEC sai layer sang `A-Door` / `A-Window` trên bản sao trước khi nổ (12 cửa); 84 vùng giữ nguyên bo, 5 vùng tìm thêm cửa; bản sao `file mau\03_ChongTham\254HQV-Thap B-Mat bang tang 4_chong tham_sua cua.dwg`; đã gộp lại CHONGTHAM.lsp + build K-TOOL.dll (AutoCAD phải mở lại mới dùng bản mới); người dùng chưa duyệt (`Cần xác nhận lại`). **Sửa 2026-10-30** (người dùng báo LISP có vấn đề trên CT1 + tầng 4 Tháp B; tối đó AutoCAD bị đóng lúc đang chạy, 4 lần bấm chỉ ra thư mục rỗng): (1) chờ nhận diện bằng vòng `DELAY` có tiến độ + Esc, không chờ trong `WScript.Shell.Run`; (2) không ghi được bản tạm `-WBLOCK` thì dùng file đã lưu và báo rõ, chặn sẵn khi đang ở Block Editor / REFEDIT (nguyên nhân thư mục rỗng chưa tái hiện được, kể cả chạy NCL trước: `Cần xác nhận lại`); (3) `gop_chongtham.ps1` đổi chữ có dấu trong chuỗi thành `\U+XXXX` (máy người dùng `LISPSYS = 0`); (4) sảnh thang không còn thành lô gia (`giap_ngoai_nha` thêm tia 700–3000 mm), thêm phòng rác không ký hiệu R theo cửa thang tải trọng; (5) đoạn đóng nằm đè tường thật không còn tính là ô mở (`phu_tuong`). Thử bằng `acad.exe /b`: Tháp B 84 vùng / 96 đoạn vén, CT1 91 vùng / 133 đoạn; dò lại `da_co` hết; đã build K-TOOL.dll (AutoCAD phải mở lại), chưa đóng gói `_dist`; người dùng chưa bấm thử, chưa chạy lại CT2 (`Cần xác nhận lại`). **Đè bằng bản GitHub 2026-10-31 08:42** (người dùng yêu cầu): cả 3 chỗ (`.claude\skills\chong-tham-mat-bang`, `chong-tham-mat-bang`, `scripts\lisp\CHONGTHAM.lsp`) quay về `origin/main` bản 2026-10-30 10:33 (bản nhận diện `69f060debf`), tức MỌI sửa 2026-10-30 tối ở trên KHÔNG còn trên máy và chưa từng lên GitHub; bản đó giữ nguyên ở `_backup\chong-tham-mat-bang_20261031_0842_truoc_de_GitHub\` (`skill`, `repo`, `scripts_lisp`); đã build lại K-TOOL.dll để nút dùng bản GitHub. **Sửa 2026-10-31 trên bản GitHub** (người dùng báo nhiều vị trí nét bo chưa tránh lỗ mở, lô gia CH05A): đọc thêm khung lỗ mở `A-Wall-Open` / `A_MEP` / `AV-P-Lo mo` / `A-Truc nuoc` (`RE_LAYER_LO_MO`, lấy khung ngoài cùng, đè lên phòng ≥ 0,005 m² là khoét); sửa đọc LWPOLYLINE theo toạ độ Model (`diem_wcs`, `get_points()` là OCS nên block lật gương bị sai chỗ). Thử `acad.exe /b`: 0 chỗ hatch đè lỗ mở; Tháp B `_chong tham_v5.dwg`, CT1 `_chong tham_v4.dwg`; đã build K-TOOL.dll (AutoCAD phải mở lại); người dùng chưa duyệt, chưa chạy lại CT2 (`Cần xác nhận lại`) |
| `chia-do-vach-kinh` | Từ chiều dài vách (+ cửa sổ mở / cửa đi ở ô thứ k) chia đố thanh đứng 65 đều nhau, mỗi ô < 1200 tâm-tâm (trừ cửa sổ 1000, cửa đi 1665 tâm-tâm rồi chia đều, không làm tròn), dựng vách mặt bằng bằng block `VK_DoDung` / `VK_CuaSoMo` / `VK_CuaDi` trên `A-Window`, gom block `VACH KINH <dài>`, chuỗi dim kiểm tra `dim cua` nằm trong block, layer `Defpoints` (người dùng chốt 2026-10-28), xuất DXF + DWG + PNG (không Excel). Python ezdxf (`scripts\chia_do.py`), không cần AutoCAD trừ bước sang DWG (`dxf_to_dwg.ps1`) | Tự viết tại máy này (2026-10-28), block từ `file mau\block vach kinh\ACAD-block *.dxf` (người dùng cấp, thư viện sạch `assets\VK_thu_vien.dxf` sinh bằng `tao_thu_vien.py`) | Vách 4210 + cửa sổ ô 3 → 1048,33 / 1048,33 / 1000 / 1048,33 (khớp ảnh mẫu 33/1048/1000/1048/33), bản vẽ thử Python đã xoá theo yêu cầu người dùng 2026-10-28; thử thêm cửa đi, 2 cửa, xoay 30° + lật. Kính ô cố định tạm lấy theo kính lá cửa sổ; chưa mở trong AutoCAD thật, người dùng chưa duyệt (`Cần xác nhận lại`). Core Console gọi trực tiếp từ Bash bị treo ở `Command:` → luôn gọi bằng `Start-Process ... /l en-US` như các script `.ps1`. **Lệnh LISP `VK`** (`scripts\lisp\VK.lsp`, bản gốc trong skill `lisp\VK.lsp`, người dùng chốt 2026-10-28): hộp thoại nhập chiều dài + cửa sổ / cửa đi (số lượng, rộng tùy chỉnh, ô đặt), tự cập nhật số đố / khoảng chia; dim kiểm tra sát vách (chuỗi 165, tổng 260) trong block, Defpoints; block VK_*, kiểu dim `dim cua` NHÚNG SẴN trong VK.lsp, block không có hatch (người dùng chốt 2026-10-28) (một file ~0,8 MB, mang sang máy khác là chạy; dữ liệu sinh bằng `scripts\nhung_block.ps1` từ `assets\VK_thu_vien.dwg`, HATCH sửa `(97 . 0)` trước entmake; thử trên bản vẽ trắng khớp 100% số đối tượng, mẫu `file mau\05_VachKinh\VK_lisp_thu_khong_hatch.dwg`). Phần dựng đã thử bằng `acad.exe /b` (`scripts\chay_thu_vk.ps1`), hộp thoại chưa thử; mẫu `file mau\05_VachKinh\VK_lisp_thu_cuadi.dwg` / `VK_lisp_thu_6755_cuadi.dwg`. AutoCAD của người dùng `LISPSYS = 0`: hộp thoại bản đầu lỗi font → `VK.lsp` sinh từ `lisp\vk_nguon.lsp` bằng `scripts\gop_vk.py`, chữ có dấu trong chuỗi đổi thành `\U+XXXX` (chỉ ASCII), không sửa tay `VK.lsp`; hộp thoại hiện đúng tiếng Việt; ô "Ở ô thứ" nhập 0 / trống = tự đặt. **Pick 2 điểm** (người dùng chốt 2026-10-29): gõ `VK` → bảng hiện trước; có chiều dài thì nhập, chưa có thì bấm nút Pick 2 điểm (chọn đầu / cuối vách, bảng mở lại với chiều dài đã điền) → chọn cửa sổ / cửa đi → OK dựng đúng 2 điểm; undo bằng `vla-StartUndoMark`; tên block vách đổi dấu phẩy thành `_` (`VACH KINH 4210_53`: dấu phẩy làm `-BLOCK` báo "Invalid block name" rồi treo, người dùng gặp 29/10/2026); **block động kéo chiều dài** (người dùng chốt 2026-10-29; bản kéo 2 đầu đã thử, sau đó người dùng chốt CHỈ KÉO ĐIỂM CUỐI, khoá điểm đầu): tham số `ChieuDai` 1 grip + 1 Stretch tạo bằng `-BEDIT` / `BPARAMETER` / `BACTION`, thông số cửa trong XData `ARCHIVINA_VK`, reactor chia lại đố sau khi kéo grip (gửi `(vk:xu-ly-cho)` ra dòng lệnh; KHÔNG sửa CSDL trong `commandEnded`, KHÔNG `entget` trong `objectModified`), MDVK đọc theo `EffectiveName`; thử bằng `/b` đúng; người dùng kéo grip cuối thật: chia lại đúng (reactor + SendCommand chạy); kéo đầu cần vách tạo bằng bản có 2 Stretch (lệnh tự đếm, thiếu thì báo); người dùng xác nhận kéo 2 đầu ổn 2026-10-29 rồi đổi ý: chỉ grip cuối (lệnh kiểm 1 grip / 1 action); bảng VK: bỏ ô "Ở ô thứ", giữ bảng các ô + cột tích [x] sát mép phải (bấm dòng = tích / bỏ, radio chọn cửa sổ / cửa đi) + ô xem trước sơ đồ vách (2026-10-29); ô **Tên vách** = tên block (trống = tự đặt `VACH KINH <dài>`, trùng thêm ` (2)`, 2026-10-29), reactor + MDVK nhận vách theo XData `ARCHIVINA_VK`; đã thử phần dựng bằng `/b`, nút trong hộp thoại người dùng chưa bấm thử bản này (`Cần xác nhận lại`). **Sửa 2026-10-30** (người dùng báo: bỏ tích cửa đi để dời chỗ thì ô mới thành cửa sổ): "Ô tích sẽ là" tự theo loại cửa vừa bỏ tích / ô Số lượng vừa sửa, nhớ giữa các lần mở bảng, mặc định cửa đi khi vách chỉ có cửa đi; đã build lại K-TOOL.dll, chưa thử hộp thoại (`Cần xác nhận lại`). **Người dùng duyệt "ngon rồi" 2026-10-28** (lệnh VK, có cửa đi) |
| `mat-dung-vach-kinh` | Chọn block mặt bằng `VACH KINH <dài>` (do `VK` tạo), nhập chiều cao → dựng mặt đứng thẳng hàng phía trên mặt bằng: đố 65, khung trên / dưới, đố ngang (vách cửa đi: ở đỉnh cửa, cao cửa nhập tay; cửa + 65 + khung trên vượt vách (vd. cửa = vách) thì bỏ thanh ngang, đỉnh cửa sát dưới khung trên, người dùng chốt 2026-10-29; vách cửa sổ: mép dưới cánh LUÔN = sàn hoàn thiện + bậu (50 + 1400); có thanh ngang → nhập cao cửa sổ, thanh ngang ngay trên cửa sổ; không → cửa sổ sát khung trên, cao cửa sổ tự tính; người dùng chốt 2026-10-29), lệnh tự nhận loại vách và chỉ hỏi ô của loại đó, đố dưới cửa sổ chỉ trong ô cửa sổ, cửa sổ / cửa đi theo block người dùng cấp, ký hiệu kính "///" (lấy từ block cửa đi) giữa mọi ô kính (A-Window, bỏ FIX), cửa đi giữ nguyên ghi chú TAY NẮM INOX / KHÓA ÂM SÀN + dim 1600 / 2700 / 1000 của block, đường gióng dim cách đối tượng 80 / 240, hình + dim `dim cua` (layer `A-Dimension`) + nét cắt 1-1 / 2-2 như mẫu CT3 gom TẤT CẢ vào 1 block `MAT DUNG VK <dài>x<cao>` (người dùng chốt 2026-10-29). **Lệnh LISP `MDVK`** (người dùng chốt tên 2026-10-29; file `scripts\lisp\VKMD.lsp`, một file, block nhúng sẵn, sinh từ `lisp\vkmd_nguon.lsp` bằng `scripts\gop_vkmd.py`; dữ liệu block từ `file mau\block vach kinh\ACAD-md *.dxf` + `ACAD-thanh dung va thanh ngang.dxf` bằng `scripts\tao_du_lieu_md.py`) | Tự viết tại máy này (2026-10-29), học từ `file mau\CT 3 CT VACH KINH.dwg` | Thử bằng `acad.exe /b` (`scripts\chay_thu_vkmd.ps1`): 7 vách, chuỗi cao độ khớp VK01 / DVK01 / VK101 / VK06 của CT3; vách vẽ ngược chiều, xoay 30° đúng. Mẫu theo bảng hỏi mới `file mau\05_VachKinh\MDVK_thu.dwg` + `.png` (bản cũ `VKMD_thu.dwg`); bản gom 1 block `MDVK_thu2.dwg`; bản "///" + ghi chú cửa đi `MDVK_thu3.dwg` (2026-10-29). Lần người dùng thử đầu: cửa đi + ký hiệu kính không vẽ vì dữ liệu nhúng thiếu dấu `'` làm APPLOAD dừng giữa file → đã sửa, script thử nay bọc VKMD.lsp trong `(progn ...)` để bắt lỗi nạp. Bảng hỏi người dùng đã chạy trong AutoCAD; **người dùng duyệt "OK" 2026-10-29** (sau các sửa: bậu cố định sàn + 1400, không giới hạn cao cửa, dim cao cửa trong phạm vi cửa, dim cách đối tượng 80 / 240). MDVK xong thì chuyển dim kiểm tra của mặt bằng sang `A-Dimension`, xuống dưới mặt bằng (gióng 80 / chuỗi 200 / tổng 335, như dim mặt đứng; người dùng yêu cầu 2026-10-29), kéo grip vẫn giữ (XData phần tử 9); bảng MDVK có ô xem trước mặt đứng (2026-10-29); chuỗi dim dựng lại theo đố thật trong block (sửa tay block rồi MDVK là dim cập nhật; dim cũ bỏ hết, vẽ lại bằng vla vì entmod không ăn trong AutoCAD người dùng, sửa 2026-10-29); **người dùng duyệt "ngon đấy" 2026-10-29**, đã build vào K-TOOL.dll + gói `_dist\K-TOOL_20261029_1637`. Bản chiều 2026-10-29 (bảng VK cột tích + xem trước, khoá điểm đầu, MDVK xem trước, dim mặt bằng theo đố thật, cửa bằng vách bỏ thanh ngang) **người dùng duyệt "OK" 19:15**, gói `_dist\K-TOOL_20261029_1916`. **Tự nhận vách vẽ tay** (người dùng yêu cầu 2026-10-30, mẫu `file mau\ACAD-CT VACH KINH.dxf`): MDVK quét chọn vùng (Enter = cả bản vẽ), nhận cả block VK lẫn vách vẽ tay — đố = block khung bao 55–80 × 120–300 ở mọi cấp lồng (mẫu `5345` / `6456` 65,7 × 187,2), đố thẳng hàng cách ≤ 3000 = 1 vách; ô có cung r > 200 = cửa đi, có block (profile cánh) dài ½ ô → ô + 2 đố = cửa sổ; một bảng hỏi chung (popup xem trước từng vách), mặt đứng đặt ngay trên mỗi vách (trục + max(300, ½ cửa đi) + 1000), một nhóm undo; vách vẽ tay không sửa dim mặt bằng. Thử `/b` trên mẫu: 4/4 vách đúng (4210 / 5535 / 6385 cửa đi, 4210 cửa sổ ô 3), `file mau\05_VachKinh\MDVK_tu_nhan_vach_ve_tay.dwg` + `.png`; đã build K-TOOL.dll + gói `_dist\K-TOOL_20261030` (kèm sửa ô tích VK); bảng hỏi chưa thử, người dùng chưa duyệt (`Cần xác nhận lại`). Vách nhiều tầng để sau |

Skill tự viết thêm: `vach-kinh-revit` (2026-11-01) – nút pyRevit Vách kính, xem mục Revit (pyRevit); `tag-cua-revit` (2026-11-02) – nút pyRevit Tag cửa, xem mục Công cụ Revit; `chi-tiet-cua-revit` (2026-11-03) – nút pyRevit Chi tiết cửa, xem mục Công cụ Revit; `thong-ke-cua-revit` (2026-11-04) – nút pyRevit Thống kê cửa, xem mục Công cụ Revit; `dinh-vi-lan-can-louver-revit`
(2026-11-05) – mặt bằng định vị lan can, louver theo Mark, xem mục Công cụ Revit.

Skill từ bộ AI REVIT (2026-11-03, đã thêm mục "Áp dụng tại D:\AI"): `bim-qaqc` (QA/QC mô hình Revit A / S theo ISO 19650, chỉ đọc), `dung-ket-cau-revit` (dựng kết cấu BTCT Revit 2027 từ MB KC CAD qua MCP `revit-archivina`; bước ghi chưa duyệt).

Trong repo còn 3 skill chưa tải: `cap-dien-ch`, `kt-mat-bang-lat-san`, `thiet-ke-tran-ch`.

## Quy chuẩn áp dụng
1. **Quy định công ty (ARCHIVINA)** — đặt tại `standards/`. LUÔN đọc thư mục này trước khi viết script liên quan đến layer, đặt tên, khung tên, family, view template. Quy định công ty được ưu tiên hơn mặc định trong file này.
   - [standards/ISO_KienTruc_AutoCAD.md](standards/ISO_KienTruc_AutoCAD.md): bảng layer (tên – màu – nét – nét in), text, dim style `A 1-100`, block ký hiệu, khung tên `Khung A1 TKCS` + block `Tenbanve`. Nội dung được trích từ file `ISO - ARCHIVINA-KIEN TRUC-2023- Nguyen sua.dwg`; khi có mâu thuẫn thì file DWG là chuẩn.
   - Tóm tắt nhanh: layer tiền tố `A-`, hậu tố `@` = chỉ dùng nội bộ kiến trúc (tắt khi gửi cho bộ môn khác); font ARIAL chữ hoa; ký hiệu bản vẽ dạng `A.01.06`; block ký hiệu dùng nguyên, không rotate hay mirror.
   - Script LISP/Dynamo khi tạo layer, text, dim, ký hiệu phải lấy đúng tên và thông số trong file ISO này, không tự đặt tên mới.
2. **TCVN về thể hiện bản vẽ xây dựng** (tham khảo, kiểm tra phiên bản hiện hành trước khi trích dẫn):
   - TCVN 5570 — ký hiệu đường nét và đường trục
   - TCVN 5571 — khung tên bản vẽ xây dựng
   - TCVN 5896 — bố trí hình vẽ, chú thích, khung tên
   - TCVN 4614 — ký hiệu quy ước các bộ phận cấu tạo ngôi nhà
   - TCVN 5672 — hồ sơ thi công, yêu cầu chung
3. **QCVN** thường dùng khi kiểm tra thiết kế: QCVN 06 (an toàn cháy), QCVN 04 (nhà chung cư), QCVN 10 (người khuyết tật), QCVN 01 (quy hoạch).
4. **BIM theo ISO 19650 (nhóm BIM ARV, từ bộ AI REVIT 2026-11-03)** — áp dụng khi làm mô hình Revit dự án nhà cao tầng (A / S / C, MEP chỉ đọc): [standards/naming-iso19650.md](standards/naming-iso19650.md) (tên file `<Dự án>-ARV-<Khối>-<Nhóm tầng>-<Loại>-<Bộ môn>-<Số>`, level `B1 / L01 / RF`, view / sheet / family), [standards/lod-matrix.md](standards/lod-matrix.md) (TKCS 200 · TKKT 300 · TKBVTC 350), [standards/required-parameters.md](standards/required-parameters.md). Việc thuộc một dự án: tạo `projects\<mã>\CLAUDE.md` từ `projects\_TEMPLATE` (EIR / BEP, CDE, thư mục bản sao, template) và đọc trước; không sửa file central / `SHARED` / `PUBLISHED`. Mâu thuẫn với quy tắc bắt buộc của file này thì quy tắc bắt buộc thắng; chưa rõ thì hỏi.

Không bịa số hiệu, điều khoản hay trị số tiêu chuẩn. Nếu không chắc, gắn nhãn theo quy tắc 5 thay vì đoán.

## Đơn vị và tỷ lệ mặc định
- Đơn vị: **mm** (cả Revit và AutoCAD). Revit API nội bộ dùng **feet** → luôn đổi bằng `UnitUtils.ConvertToInternalUnits(value, UnitTypeId.Millimeters)` / `ConvertFromInternalUnits`, không nhân chia hệ số thủ công.
- Tỷ lệ: mặt bằng / mặt đứng / mặt cắt **1/100**; mặt bằng chi tiết, phóng to **1/50**; chi tiết cấu tạo 1/20 – 1/5.
- Khổ giấy: A1 cho hồ sơ chính, A3 cho bản in thu nhỏ (theo quy định công ty nếu khác).

## Ngôn ngữ
- Comment trong code, thông báo, hộp thoại, tên nút: **tiếng Việt có dấu**.
- Tên biến, hàm, file script: tiếng Anh, không dấu (vd. `create_sheets_from_excel`).
- Trao đổi với người dùng bằng tiếng Việt.

## Quy ước khi viết Dynamo
- Lưu graph dạng `.dyn` trong `scripts/dynamo/`, tên file: `<Nhóm>_<Chức năng>.dyn` (vd. `Sheet_TaoHangLoat.dyn`).
- Mỗi graph có **Group** đặt tên rõ: `Đầu vào` / `Xử lý` / `Đầu ra`. Đầu vào để ở dạng Input node để dùng được với **Dynamo Player**.
- Logic phức tạp viết bằng **Python node** (CPython3). Mẫu đầu file:
  ```python
  import clr
  clr.AddReference("RevitAPI")
  clr.AddReference("RevitServices")
  from Autodesk.Revit.DB import *
  from RevitServices.Persistence import DocumentManager
  from RevitServices.Transactions import TransactionManager

  doc = DocumentManager.Instance.CurrentDBDocument
  ```
- Mọi thay đổi mô hình phải nằm trong `TransactionManager.Instance.EnsureInTransaction(doc)` … `TransactionManager.Instance.TransactionTaskDone()`.
- Revit 2025+: `ElementId` dùng **Int64** → dùng `ElementId.Value`, không dùng `IntegerValue` (đã lỗi thời).
- Không xoá phần tử hàng loạt khi chưa hiển thị danh sách cho người dùng xác nhận.
- Ưu tiên node gốc của Dynamo; chỉ dùng package ngoài (Clockwork, Rhythm, Data-Shapes…) khi thật cần và ghi rõ tên + phiên bản package ở đầu graph.

## Quy ước khi viết AutoLISP
- Lưu tại `scripts/lisp/`, mỗi lệnh một file `.lsp`, tên lệnh có tiền tố công ty (xem `standards/`; mặc định `KT-`).
- Lưu file **UTF-8**, yêu cầu `LISPSYS = 1` để hiển thị đúng tiếng Việt.
- Mỗi lệnh bắt buộc có:
  - `(vl-load-com)`
  - Hàm `*error*` cục bộ để khôi phục trạng thái khi lỗi / nhấn Esc
  - Lưu và khôi phục biến hệ thống bị thay đổi (`OSMODE`, `CMDECHO`, `CLAYER`…)
  - Gói thao tác trong `UNDO BEGIN` / `UNDO END` (hoặc `vla-StartUndoMark`) để Ctrl+Z một lần là hoàn tác
- Khai báo biến cục bộ đầy đủ trong `(defun c:XXX ( / ...)`, không để rò biến toàn cục.
- Text mới dùng font **ARIAL** (Unicode) theo ISO. Không tạo text mới bằng style dùng `VHARIALN.ttf` (font TCVN3 cũ) dù trong mẫu vẫn còn style này.
- **Tab ribbon K-TOOL** (người dùng yêu cầu 2026-10-29: hiện trên ribbon cạnh tab ATool): `scripts/lisp/K-TOOL.dll` (C# `scripts/ktool/KToolApp.cs`, AdWindows, tạo tab trong bộ nhớ, không sửa CUIx; panel Vách kính: VK, MDVK / Trục kỹ thuật: LOMO, NCL / Chống thấm: CHONGTHAM; bỏ nút KT-NGANCHAY theo yêu cầu người dùng 2026-10-29, lệnh gõ tay vẫn còn) — **nạp DLL là nạp sẵn cả 5 file LISP** vào bản vẽ đang mở và vào mỗi bản vẽ khác ở lần đầu được kích hoạt (người dùng chốt 2026-10-29: không nạp khi bấm nút; Claude thử 14:18–14:22: nạp sẵn đúng, bản vẽ mới QNEW cũng nạp, nút VK mở hộp thoại ngay) + `scripts/lisp/K-TOOL.lsp` (chỉ NETLOAD DLL khi nạp, lệnh `KTOOL`). **5 file LISP nhúng sẵn trong DLL** (người dùng yêu cầu "gắn LISP vào nút" 2026-10-29, vì bản nút gọi `kt:chay` qua K-TOOL.lsp bấm không ra kết quả): bấm nút → DLL dùng file cạnh DLL nếu giống hệt bản nhúng, không thì giải nén ra `K-TOOL_lisp\` → `(load ...)` nếu chưa có lệnh → `(c:<lệnh>)`; mỗi lần bấm ghi `K-TOOL.log` cạnh DLL. Sửa LISP thì build lại; DLL đang nạp trong AutoCAD bị khoá → build.ps1 chuyển bản cũ vào `_backup`, AutoCAD phải mở lại mới dùng bản mới. **Gói mang sang máy khác** (2026-10-29): `scripts/ktool/dong_goi.ps1` → `_dist\K-TOOL_<ngày>\` + `.zip` (~55 MB; thư mục `AI\scripts\lisp` + `AI\_tools\CHONGTHAM_python` + thư viện A-MEP + `HUONG_DAN.txt`; `_dist/` không đẩy GitHub); K-TOOL.lsp tự tìm DLL ở `<ổ cứng>:\AI\scripts\lisp`; đã thử bản chỉ có DLL trong `_tmp\may_khac\chi_dll` (tự giải nén LISP ra `K-TOOL_lisp\`, nạp sẵn đủ). Cả hai SINH bằng `scripts/ktool/build.ps1` từ `K-TOOL_nguon.lsp` + `.cs`, không sửa tay. **AutoCAD 2027 chạy .NET 10** (không phải .NET 8): build `net10.0-windows` bằng .NET 10 SDK (cài 2026-10-29, người dùng cho phép; .NET 8 SDK cũng đã cài, không dùng); AutoCAD 2025 / 2026 cần build `net8.0-windows` riêng. Bản toolbar COM đầu tiên không hiện (người dùng báo 2026-10-29), đã bỏ. **Biểu tượng nút** (người dùng chốt 2026-10-30: CHỈ trắng đen, kiểu icon Material, không ô màu): icon TRẮNG nền trong suốt, path SVG bộ Material Design Icons (mdi, Apache 2.0, lấy qua `api.iconify.design/mdi`) nhúng trong `scripts/ktool/BieuTuong.cs`: VK = view-column-outline, MDVK = window-closed-variant, LOMO = close-box-outline (người dùng chốt: ô vuông có X), NCL = wall-fire, CHONGTHAM = water-check. Bản Material baseline trước đó người dùng chê "xấu, không đúng nội dung"; các bản cũ trong `_backup\BieuTuong_20261030_*.cs`. AutoCAD giao diện sáng thì icon trắng sẽ khó thấy. Bảng 54 ứng viên `_tmp\ktool_icon\ungvien\ungvien.png`; xem trước `_tmp\ktool_icon\XemIcon.csproj` → `xem_icon_mdi.png`; đã build lại DLL; **người dùng duyệt "ngon rồi" 2026-10-30**, đã đóng gói vào `_dist`. **Claude tự thử 2026-10-29 14:00** (phiên ACA 2027 riêng trên `_tmp\k_tool_test2\src.dwg`, NETLOAD qua `/b run.scr`, bấm nút bằng UI Automation `InvokePattern` — bấm chuột giả lập đôi khi trượt; đọc lịch sử dòng lệnh qua UIA `FlowDocumentScrollViewer`; script trong `_tmp\k_tool_test2\`): cả 6 nút chạy (VK mở hộp thoại, MDVK hỏi chọn block, LOMO / NCL / KT-NGANCHAY quét bản vẽ, CHONGTHAM chạy hết nhận diện ~5 phút). Máy người dùng `TRUSTEDPATHS` trống, `LISPSYS = 0` → lần đầu nạp mỗi file LISP hiện hộp "Security - Unsigned Executable File" (phải chọn Load; thêm `scripts\lisp` vào Trusted Locations là việc của người dùng); Lomo / fire_stop_shaft / CHONGTHAM in chữ có dấu bị lỗi font khi LISPSYS = 0 (có từ trước, không do K-TOOL). Người dùng chưa thử bản nhúng LISP (`Cần xác nhận lại`).
- **Hộp thoại WPF VK / MDVK** (mẫu người dùng duyệt 2026-10-31): `scripts/ktool/BangVk.cs`, `BangMdvk.cs`, `ChuDe.cs` (không tham chiếu AutoCAD), `HopThoaiLisp.cs`, XAML nhúng trong `scripts/ktool/xaml/`. LISP gọi `ktool_bang_vk` / `ktool_bang_mdvk` (danh sách cặp chuỗi khoá - giá trị, `(type ...)` = EXRXSUBR); không có DLL hoặc WPF lỗi (trả nil, ghi `K-TOOL.log`) thì dùng DCL cũ, VK.lsp / VKMD.lsp vẫn chạy một mình. Bố cục người dùng chốt: VK sơ đồ trên cùng, nhập liệu trái, bảng các ô phải; MDVK danh sách + thông số trái, preview lớn phải. Sáng / tối bằng nút trên thanh tiêu đề, nhớ trong `setenv ARCHIVINA_KTOOL_THEME`, chưa có thì theo `COLORTHEME`. `Vk.Chia` / `Md.Tinh` chép từ `vk:chia` / `vkmd:tinh` để xem trước: sửa quy tắc trong LISP thì sửa cả C#; bấm Dựng thì LISP tính lại. Thử: `_tmp\ktool_wpf\XemBang.csproj` (dựng cửa sổ ngoài màn hình, PNG sáng / tối, số chia khớp mẫu) + `_tmp\ktool_wpf\thu\chay_ngam.ps1` (`/b` thu nhỏ, hàm giả: VK nhập tay, Pick 2 điểm, Huỷ, MDVK dựng được, `thu2\ket_qua_094412.dwg`). Hộp thoại VK thật đã mở trong phiên AutoCAD riêng: nhập, tên có dấu, dựng block, Pick mở lại đúng 5300; hộp thoại MDVK thật chưa mở trong AutoCAD, người dùng chưa bấm thử, chưa đóng gói `_dist`, chưa có bản .NET 8 (`Cần xác nhận lại`).

## Các nhóm tác vụ thường gặp
- **Revit/Dynamo**: tạo sheet hàng loạt từ Excel, đặt view lên sheet, đánh số / đổi tên view & sheet theo quy tắc, gán view template, tạo danh mục bản vẽ, đánh số phòng / cửa, kiểm tra diện tích phòng, xuất PDF/DWG hàng loạt.
- **AutoCAD/LISP**: chuẩn hoá layer theo quy định, đổi màu / nét theo layer, đếm và thống kê block, ghi kích thước / cao độ, chèn khung tên, dọn bản vẽ (PURGE, AUDIT), xử lý file DWG xuất từ Revit.

## Cấu trúc thư mục
```
D:\AI\
├── CLAUDE.md
├── .claude\skills\   # Skill công ty (dien-tich-ch, ...)
├── _backup\          # Bản cũ trước mỗi lần sửa (quy tắc 2), không xoá
├── _tmp\             # File tạm, bản sao DWG để đọc thử
├── _tools\           # venv Python, script .scr dùng chung (plot_png, plot_pdf)
├── standards\        # Quy định công ty: layer, đặt tên, khung tên, template (Claude chỉ đọc)
├── scripts\
│   ├── dynamo\       # .dyn + file .py tách riêng nếu Python node dài
│   ├── lisp\         # .lsp
│   ├── pyrevit\      # script chạy bằng pyrevit run
│   └── mcp\          # MCP revit-archivina (Claude ⇄ Revit 2027)
├── projects\         # CLAUDE.md riêng từng dự án BIM (mẫu _TEMPLATE)
├── AI REVIT\         # bộ gốc của đồng nghiệp (chỉ đọc, đã áp dụng 2026-11-03)
├── templates\        # .rte/.rvt template, .dwt, khung tên (không tự sửa)
└── samples\          # File mẫu để thử script
```

## Nguyên tắc làm việc
- Trước khi viết script: tóm tắt đầu vào, đầu ra, phần tử bị ảnh hưởng, rồi mới viết.
- Script chỉ được thử trên file trong `samples\` hoặc bản sao; nhắc người dùng **sao lưu file dự án** trước khi chạy script sửa mô hình.
- Không sửa file trong `standards\` và `templates\` trừ khi được yêu cầu rõ.
- Mỗi script kèm hướng dẫn ngắn: cách chạy, đầu vào cần chuẩn bị, giới hạn đã biết.
- Claude chỉ đọc được DWG qua Core Console trên bản sao. Script chạy trong Revit/AutoCAD thật thì do người dùng chạy thử và báo lại kết quả; khi có lỗi, yêu cầu gửi nguyên văn thông báo lỗi hoặc ảnh chụp.
