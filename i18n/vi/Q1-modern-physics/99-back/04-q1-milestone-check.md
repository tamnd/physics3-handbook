---
title: Kiểm tra cột mốc
source: content/Q1-modern-physics/99-back/04-q1-milestone-check.md
source_hash: "975c9004"
translator: agent
reviewed_by: ""
---

Cột mốc của cuốn sách có hai nửa. Ở nửa thứ nhất bạn lấy hằng số Planck từ dữ liệu năm 1916 của Millikan và từ các LED của bạn. Sau đó bạn so sánh cả hai với giá trị chính xác (Chương 4). Ở nửa thứ hai bạn tính bốn vạch nhìn thấy của hiđrô từ mẫu Bohr và so sánh chúng với các vạch đo được (Chương 8). Trang này đặt các kết quả cạnh nhau. Trước khi đọc một hàng, hãy tìm kết quả trong lần đo của chính bạn, hoặc làm lại phép phân tích trên giấy. Nếu một hàng làm bạn băn khoăn, hãy đọc lại mục trong ngoặc.

## Hằng số Planck

| Nguồn | Phương pháp | $h$ ($10^{-34}\ \mathrm{J\,s}$) | Độ lệch so với giá trị chính xác |
| --- | --- | --- | --- |
| Millikan 1916, khớp ở @sec:pho-millikan | điểm kết thúc của dòng điện theo tần số, với natri và sáu vạch thuỷ ngân | $6{,}683 \pm 0{,}091$ | cao hơn 0,86 phần trăm, 0,63 sai số chuẩn |
| Millikan 1916, giá trị của chính ông | cùng số liệu, với giá trị $e$ năm 1913 của ông | $6{,}569$ | thấp hơn 0,86 phần trăm |
| bản ghi mẫu của @lab:pho-led-planck, mô phỏng | hiệu điện thế bắt đầu sáng của sáu LED | $7{,}47 \pm 0{,}55$ | cao hơn 12,8 phần trăm, 1,5 sai số chuẩn |

Giá trị chính xác là $h = \const[full]{h}$. Đường thẳng của Millikan khớp với giá trị này trong phạm vi sai số chuẩn của nó. Giá trị của chính ông thấp chủ yếu vì giá trị $e$ của ông thấp 0,61 phần trăm (@sec:pho-millikan).

Bản ghi LED là mô phỏng, nên chỉ các LED của chính bạn mới kiểm tra được phương pháp. Trong bản ghi mẫu, kết quả cao vì độ lệch $eV_\mathrm{on} - h\nu$ khác nhau giữa hai loại vật liệu của các LED. Các LED cho thấy năng lượng của photon tăng tỉ lệ với tần số, chính xác tới khoảng 15 phần trăm. Sai số chuẩn của chúng gấp sáu lần sai số chuẩn của đường thẳng Millikan.

## Các vạch của hiđrô

| Vạch | Bohr, trong không khí (nm) | NIST, trong không khí (nm) | Độ lệch (phần triệu) | Độ lệch tính bằng độ bất định chuẩn |
| --- | --- | --- | --- | --- |
| H-alpha | 656,2883 | 656,279(3) | 14,2 | 3,1 |
| H-beta | 486,1380 | 486,135(5) | 6,1 | 0,6 |
| H-gamma | 434,0510 | 434,0472(6) | 8,7 | 6,3 |
| H-delta | 410,1777 | 410,1734(6) | 10,6 | 7,2 |

Mô hình chỉ cần hai hằng số của @sec:q1-table-of-constants, $R_\infty$ và tỉ số $m_\mathrm{e}/m_\mathrm{p}$ cho khối lượng rút gọn, cùng công thức Edlén cho không khí (@sec:bhr-milestone). Độ lệch là giá trị tính trừ giá trị đo, tính bằng phần triệu của bước sóng [@kramida2026]. Mỗi vạch khớp với NIST trong phạm vi một đơn vị của chữ số có nghĩa thứ năm, tốt hơn bốn chữ số mà cột mốc đặt ra.

Nhưng cả bốn vạch tính được đều quá dài, và hai vạch lệch hơn sáu lần độ bất định chuẩn. Ngẫu nhiên không tạo ra điều đó. Mẫu Bohr bỏ qua cấu trúc tinh tế, vốn dịch mỗi mức một tỉ lệ cỡ $\alpha^2$. Tâm của cấu trúc tinh tế, tính từ các mức NIST, khớp với các vạch đo được trong phạm vi 1,5 lần độ bất định chuẩn.

## Điểm chung của hai nửa

Trong mỗi nửa, một mô hình dựng từ vài hằng số gặp một phép đo, và độ lớn của chỗ lệch cho biết mô hình bỏ qua điều gì. Với đường thẳng của Millikan, chỗ lệch nằm trong sai số, nên số liệu không thấy gì ngoài phương trình Einstein. Với các LED, chỗ lệch đến từ vật liệu, điều mà quy tắc $eV_\mathrm{on} \approx h\nu$ bỏ qua. Với hiđrô, đó là cấu trúc tinh tế, mà cuốn Q2 thêm vào phương trình Schrödinger.
