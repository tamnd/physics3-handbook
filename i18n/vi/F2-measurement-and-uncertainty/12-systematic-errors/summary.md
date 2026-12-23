---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/12-systematic-errors/summary.md
source_hash: "75dfbad7"
translator: agent
reviewed_by: ""
---

- Một sai số hệ thống $b$ là phần của sai số giữ nguyên qua các số đọc lặp lại hoặc thay đổi theo cách đoán trước được. Trong mô hình $x_k = \mu + b + e_k$, giá trị trung bình tiến tới $\mu + b$. Trung bình bình phương sai số của nó là $b^2 + \sigma^2/n$, nên thêm số đọc không bao giờ loại bỏ được $b$. Độ tản cho thấy $\sigma$ và không cho thấy gì về $b$. Một hiệu ứng đã biết nhận một hiệu chính, đi vào mô hình như một đầu vào có độ bất định riêng. Thước dây ngoài nắng ở 35 °C cần $c = \qty{4.908}{mm}$ với $u(c) = \qty{0.538}{mm}$, và kết quả $\qty{28.4549}{m}$ có $u_\mathrm{c} = \qty{0.717}{mm}$. Những hiệu ứng chưa ai nghĩ tới thì không có hiệu chính và không có dòng nào trong bảng ngân sách.
- Bốn phép thử tìm sai số hệ thống từ bên ngoài các số đọc: thay đổi một điều kiện, dùng một phương pháp thứ hai, đo một giá trị đã biết, và vẽ theo thời gian. Biên độ của con lắc làm $g$ thấp đi khoảng $\theta_0^2/8$, tức 0,38 phần trăm ở 10 độ. Các đồng xu cân trong nước cho 8,91 g/cm³ với $u = 0{,}046$ g/cm³, trong khi mô hình hình trụ cho 7,26 g/cm³; chồng xu chứa 18,6 phần trăm không khí. Mỗi phép thử chỉ tìm ra những hiệu ứng mà sự thay đổi của nó có thể làm lộ ra.
- 100 giá trị năm 1879 của Michelson có trung bình 299 852,4 km/s trong không khí với $u = \qty{7.9}{km/s}$. Kết quả đã hiệu chính của ông, 299 944 km/s, nằm trên $c$ 151,5 km/s, gấp ba sai số giới hạn 51 km/s của ông. Các trung bình ngày tản nhiều hơn mức mà các giá trị trong một ngày cho phép, nên 100 giá trị không độc lập; 18 trung bình ngày cho $u = \qty{13.8}{km/s}$. Bản sửa năm 1891 của ông, $299\,910 \pm 50$ km/s, vẫn lệch khỏi $c$ 2,35 lần cận của nó.
- Các giá trị khuyến nghị của các hằng số đã dịch chuyển nhiều hơn độ bất định của chúng. Điện tích năm 1917 của Millikan thấp 0,61 phần trăm, 5,84 lần độ bất định của ông, do độ nhớt của không khí. Theo đơn vị độ bất định cũ, $z = (x_2 - x_1)/u_1$, 60 dịch chuyển CODATA từ 1973 đến 2022 cho 33, 9 và 5 dịch chuyển vượt quá 1, 2 và 3. Một phân bố chuẩn dự đoán 19,0, 2,73 và 0,16. Dịch chuyển của $\alpha^{-1}$ từ 2006 đến 2010 là $-6{,}44$, do một số hạng của lí thuyết. Tốc độ ánh sáng năm 1941 của Birge thấp hơn giá trị hiện đại 16,5 km/s, tức 2,8 độ bất định chuẩn. Các kết quả từ 1947 trở đi nằm gần giá trị hiện đại. Henrion và Fischhoff thấy các giá trị khuyến nghị nằm xa bên ngoài khoảng của chúng. Bailey thấy các đuôi nặng: 14 phần trăm số cặp kết quả về các hằng số chênh nhau hơn 3, so với 0,27 phần trăm của một phân bố chuẩn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu$ | giá trị của đại lượng đo | @sec:sys-what |
| $b$ | sai số hệ thống, như nhau trong mọi số đọc | @sec:sys-what |
| $e_k$ | sai số ngẫu nhiên của số đọc $k$ | @sec:sys-what |
| $c$ | một hiệu chính, giá trị cộng vào để bù cho một hiệu ứng hệ thống | @sec:sys-what |
| $\theta_0$ | biên độ của con lắc, tính bằng radian | @sec:sys-finding |
| $T_0$ | chu kì của con lắc ở biên độ nhỏ | @sec:sys-finding |
| $V$ | tốc độ ánh sáng trong không khí của Michelson | @sec:sys-michelson |
| $n$ | tốc độ quay của gương Michelson, tính bằng vòng mỗi giây | @sec:sys-michelson |
| $\ell$ | khoảng cách giữa gương quay và gương cố định | @sec:sys-michelson |
| $\varphi$ | góc mà ánh sáng quay về bị lệch đi | @sec:sys-michelson |
| $d$, $r$ | độ lệch của ảnh và bán kính từ gương tới khe | @sec:sys-michelson |
| $x_1$ | một giá trị khuyến nghị cũ hơn | @sec:sys-history |
| $u_1$ | độ bất định chuẩn của $x_1$ | @sec:sys-history |
| $x_2$ | giá trị thay thế $x_1$ | @sec:sys-history |
| $u_2$ | độ bất định chuẩn của $x_2$ | @sec:sys-history |
| $z$ | dịch chuyển của một giá trị khuyến nghị theo đơn vị độ bất định cũ | @sec:sys-history |
| $K_\mathrm{J}$, $R_\mathrm{K}$ | hằng số Josephson $2e/h$ và hằng số von Klitzing $h/e^2$ | @sec:sys-history |
