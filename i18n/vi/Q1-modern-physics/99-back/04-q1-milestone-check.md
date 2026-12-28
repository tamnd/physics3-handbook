---
title: Kiểm tra cột mốc
source: content/Q1-modern-physics/99-back/04-q1-milestone-check.md
source_hash: "6d78fa81"
translator: agent
reviewed_by: ""
---

Cột mốc của cuốn sách có hai nửa. Ở nửa thứ nhất bạn lấy hằng số Planck từ dữ liệu năm 1916 của Millikan và từ các LED của bạn. Sau đó bạn so sánh cả hai với giá trị chính xác (Chương 4). Ở nửa thứ hai bạn tính bốn vạch nhìn thấy của hiđrô từ mẫu Bohr và so sánh chúng với các vạch đo được (Chương 8). Trang này đặt các kết quả cạnh nhau, rồi đưa ra bốn bài toán nối các chương với nhau. Trước khi đọc một hàng, hãy tìm kết quả trong lần đo của chính bạn, hoặc làm lại phép phân tích trên giấy. Nếu một hàng làm bạn băn khoăn, hãy đọc lại mục trong ngoặc.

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

## Các bài toán nối các chương

Mỗi bài cần công cụ của hai chương trở lên. Hãy giải trên giấy trước khi đọc đáp số ở sau bốn bài.

1. Ánh sáng mang động lượng $E/c$ (@eq:fst-light-momentum), nên nguyên tử phát ra vạch H-alpha bị giật lùi. Tìm phần năng lượng của photon mà nguyên tử nhận. Lấy $\lambda = \qty{656.4696}{nm}$ trong chân không và $Mc^2 = \qty{938.783}{MeV}$ cho nguyên tử hiđrô. So sánh phần đó với các độ lệch trong bảng trên. (Chương 2 và 8)
2. Ánh sáng của một đèn hiđrô chiếu vào xesi, có công thoát $\qty{2.14}{eV}$ (@fig:pho-work-functions). Tìm xem vạch nào trong bốn vạch Balmer làm bật được electron, và hiệu điện thế hãm của chúng. Trước hết hãy quyết định bước sóng trong không khí hay trong chân không mới dùng được trong $E = hc/\lambda$. (Chương 4 và 8)
3. Coi hạt nhân đứng yên. Trên quỹ đạo thứ nhất của Bohr, động năng của electron bằng năng lượng ion hoá, $\qty{13.606}{eV}$ (@eq:bhr-energy). Tìm bước sóng de Broglie của nó (@eq:dbw-de-broglie). Tìm chiều dài của hộp có mức thấp nhất mang cùng động năng đó (@eq:sch-box-energy). So sánh động lượng với ước lượng $p \approx \hbar/a_0$ của @sec:wpk-estimates. (Chương 8, 11, 12 và 13)
4. Một hạt alpha $\qty{7.7}{MeV}$ lao thẳng vào một hạt nhân vàng và quay lại ở khoảng cách $\qty{29.5}{fm}$ (@sec:rth-large-angles). Tìm động lượng của nó theo thuyết tương đối (@eq:dbw-relativistic) và không theo thuyết tương đối, với $m_\alpha c^2 = \qty{3727.379}{MeV}$. Tìm bước sóng de Broglie $\lambda$ và bước sóng rút gọn $\lambda/2\pi$, rồi so sánh chúng với khoảng cách gần nhất. (Chương 2, 6 và 11)

### Đáp số

1. Photon có $E = hc/\lambda = \qty{1.888651}{eV}$. Nguyên tử nhận động năng $E^2/(2Mc^2) = \qty{1.90e-9}{eV}$, tức là phần $E/(2Mc^2) = 1{,}01 \times 10^{-9}$ của năng lượng photon. Vậy sự giật lùi chỉ làm vạch dài thêm 0,0010 phần triệu. Các độ lệch từ 6 đến 14 phần triệu lớn hơn khoảng mười nghìn lần, nên sự giật lùi không giải thích được chúng.
2. Năng lượng của photon do tần số của nó quyết định, và $c/\lambda$ chỉ cho tần số khi dùng bước sóng trong chân không. Với các bước sóng của @sec:bhr-milestone, H-alpha có $\qty{1.889}{eV}$, nhỏ hơn công thoát, nên không làm bật electron nào. H-beta, H-gamma và H-delta có $\qty{2.550}{eV}$, $\qty{2.856}{eV}$ và $\qty{3.022}{eV}$, nên hiệu điện thế hãm của chúng là $\qty{0.41}{V}$, $\qty{0.72}{V}$ và $\qty{0.88}{V}$. Ba điểm nằm trên một đường thẳng có hệ số góc $h/e$, như trong thí nghiệm của Millikan (@sec:pho-millikan).
3. Bước sóng là $\lambda = h/\sqrt{2m_\mathrm{e}K} = \qty{0.33249}{nm}$, tức là $2\pi a_0$, như ở @sec:dbw-standing-waves. Mức thấp nhất của hộp có $\lambda = 2L$, nên $L = \qty{0.16625}{nm} = \pi a_0$, khoảng 1,6 lần đường kính quỹ đạo. Động lượng $h/\lambda$ bằng $\hbar/a_0$, đúng ước lượng của Chương 12 với $r = a_0$.
4. Theo thuyết tương đối, $pc = \sqrt{K^2 + 2Km_\alpha c^2} = \qty{239.710}{MeV}$. Không theo thuyết tương đối, $pc = \sqrt{2Km_\alpha c^2} = \qty{239.586}{MeV}$, chỉ nhỏ hơn 0,05 phần trăm. Khi đó $\lambda = hc/(pc) = \qty{5.17}{fm}$ và $\lambda/2\pi = \qty{0.823}{fm}$, bằng một phần 36 của $\qty{29.5}{fm}$. Một hạt đi theo quỹ đạo cổ điển khi bước sóng rút gọn của nó nhỏ so với những khoảng cách mà trên đó lực thay đổi. Vì thế Rutherford có thể coi hạt alpha như một chất điểm chạy trên quỹ đạo (Chương 6).
