---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/exercises.md
source_hash: "99155269"
translator: agent:f1
reviewed_by: ""
---

## Đọc một đồ thị log-log

::: exercise exr:pwl-exponents {level=1 kind=computation}
(a) $y$ tăng 8 lần mỗi khi $x$ tăng gấp đôi. Tìm số mũ của luật lũy thừa. (b) $y$ giảm 100 lần khi $x$ tăng 1000 lần. Tìm số mũ. (c) Một luật lũy thừa có số mũ $-1/2$. $y$ thay đổi bao nhiêu lần khi $x$ đi từ 4 đến 400? (d) Tìm số mũ của đường thẳng qua $(2, 50)$ và $(200, 5)$ bằng logarit tự nhiên, và so với kết quả tính bằng $\log_{10}$.
:::

::: exercise exr:pwl-close-planets {level=2 kind=data}
Sao Kim quay quanh Mặt Trời ở $\qty{1.082e8}{km}$ trong 224,7 ngày, còn Trái Đất ở $\qty{1.496e8}{km}$ trong 365,2 ngày [@williams2026]. (a) Tìm số mũ của $T \propto a^{\alpha}$ từ hai hành tinh này. (b) Giả sử chu kì của Sao Kim sai 1 %. Số mũ sẽ thay đổi bao nhiêu? (c) Tìm độ thay đổi với cùng sai số ấy ở cặp Trái Đất và Sao Hải Vương của @ex:pwl-two-points. (d) Điều này nói gì về cách chọn hai điểm?
:::

::: exercise exr:pwl-local-slopes {level=2 kind=derivation}
Ba luật của @fig:pwl-three-laws là $y = x^{-1.1}$, $y = e^{-(\ln x)^{2}/18}/x$ và $y = e^{-(x-1)/50}/x$. (a) Chứng tỏ rằng độ dốc cục bộ của đường log-chuẩn là $-1 - (\ln x)/9$. (b) Chứng tỏ rằng độ dốc cục bộ của đường có ngưỡng cắt là $-1 - x/50$. Dùng $\mathrm{d}/\mathrm{d}\ln x = x \, \mathrm{d}/\mathrm{d}x$. (c) Tìm độ thay đổi của mỗi độ dốc cục bộ từ $x = 1$ đến $x = 10$. (d) Ở $x$ nào thì mỗi độ dốc cục bộ bằng $-2$?
:::

## Khớp một đường thẳng trên các thang logarit

::: exercise exr:pwl-fit-by-hand {level=2 kind=data}
Số trận động đất mỗi năm có độ lớn từ $M$ trở lên của `usgs-comcat` là 475,4, 139,4, 40,4 và 13,6 ở $M = 5.5$, 6,0, 6,5 và 7,0. (a) Khớp @eq:pwl-gr với bốn điểm này theo @eq:pwl-lsq, và tìm $b$ và $a$. (b) Tìm $s$ và $u(b)$. (c) So kết quả của bạn với @ex:pwl-b-value. Vì sao ở đây $u(b)$ lớn hơn?
:::

::: exercise exr:pwl-residual-patterns {level=1 kind=data}
@fig:pwl-exr-residuals cho phần dư của ba phép khớp đường thẳng trên các thang logarit, mỗi phép theo $X = \log_{10} x$. Với mỗi đồ thị, hãy nói điều kiện nào của @sec:pwl-least-squares không đạt, hoặc còn điều gì khác sai, và nó gây ra gì cho đường khớp.
:::

::: figure fig:pwl-exr-residuals {fig=f1-09-exr-residuals width=1}
Phần dư của ba phép khớp với dữ liệu giả định, cho @exr:pwl-residual-patterns.
:::

::: exercise exr:pwl-band-width {level=2 kind=computation}
Dùng năm loài thú của @ex:pwl-five-points, với $t = 3.18$, $s = 0.0360$, $\bar X = 0.4585$ và $S_{XX} = 12.432$. (a) Tìm nửa độ rộng của dải 95 % của @eq:pwl-band ở chuột nhắt, $X = -1.7447$, và cho nó dưới dạng một hệ số của $P$. (b) Ở hai khối lượng nào thì nửa độ rộng gấp đôi giá trị của nó ở $\bar X$?
:::

## Định luật Gutenberg-Richter

::: exercise exr:pwl-year-b {level=2 kind=data}
Khớp @eq:pwl-gr riêng với từng năm của `usgs-comcat`, từ độ lớn 5,5 đến 7,0, cho các giá trị $b$ sau với độ bất định của bình phương tối thiểu.

| Năm | 2019 | 2020 | 2021 | 2022 | 2023 |
| --- | --- | --- | --- | --- | --- |
| $b$ | $1.128 \pm 0.019$ | $1.113 \pm 0.011$ | $0.987 \pm 0.033$ | $1.008 \pm 0.017$ | $0.942 \pm 0.016$ |

(a) Tìm giá trị trung bình và độ lệch chuẩn của năm giá trị $b$. (b) Giá trị của 2019 và của 2023 cách nhau bao nhiêu độ bất định chuẩn tổng hợp? (c) Các độ bất định trong bảng có thể đúng không? Nêu lí do từ @sec:pwl-gutenberg-richter.
:::

::: exercise exr:pwl-energy-share {level=2 kind=derivation}
Lấy $b = 1$ và @eq:pwl-energy. (a) Chứng tỏ rằng các trận động đất của mỗi đơn vị độ lớn, gộp lại, giải phóng năng lượng gấp $10^{1/2}$ lần các trận của đơn vị bên dưới. (b) Trong năng lượng của mọi trận động đất từ độ lớn 5 đến 8, phần nào đến từ các trận từ 7 đến 8? (c) Với $b$ nào thì mỗi đơn vị độ lớn giải phóng cùng một năng lượng?
:::

::: exercise exr:pwl-return-times {level=1 kind=computation}
Dùng phép khớp của @ex:pwl-b-value, $a = 8.324$ và $b = 1.030$. (a) Tìm chu kì lặp lại của các trận động đất có độ lớn từ 6 trở lên, từ 7,5 trở lên và từ 9 trở lên. (b) Định luật dự đoán bao nhiêu trận động đất có độ lớn từ 9 trở lên trong 120 năm? (c) Gutenberg và Richter thấy rằng số đếm trên độ lớn 8,5 giảm nhanh hơn định luật. Câu trả lời (b) của bạn quá lớn hay quá nhỏ?
:::

## Số mũ hợp lí cực đại

::: exercise exr:pwl-mle-ten {level=1 kind=computation}
Mười giá trị giả định là 1,2, 1,5, 1,1, 3,4, 1,8, 2,6, 1,05, 7,9, 1,3 và 2,2. (a) Lấy $x_\text{min} = 1$, và tìm $\hat{\alpha}$ và $u(\hat{\alpha})$ theo @eq:pwl-mle. (b) Lấy $x_\text{min} = 1.5$ và chỉ dùng các giá trị từ 1,5 trở lên. Tìm lại $\hat{\alpha}$ và $u(\hat{\alpha})$. (c) Hai kết quả có khớp nhau không? Theo quy tắc của @sec:pwl-likelihood, cả hai thiếu điều gì?
:::

::: exercise exr:pwl-tail-moments {level=2 kind=derivation}
Dùng mật độ của @eq:pwl-tail. (a) Lấy tích phân của nó từ $x$ đến vô cùng, và chứng tỏ @eq:pwl-ccdf. (b) Chứng tỏ rằng trung bình là $x_\text{min} (\alpha - 1)/(\alpha - 2)$ với $\alpha > 2$. (c) Với $\alpha = 2.5$ và $x_\text{min} = 1$, tìm trung bình và trung vị. Vì sao trung vị nhỏ hơn?
:::

::: exercise exr:pwl-b-six {level=2 kind=data}
`usgs-comcat` có 697 trận động đất có độ lớn từ 6,0 trở lên trong năm năm, với độ lớn trung bình 6,362. (a) Tìm $b$ và $u(b)$ theo @eq:pwl-b-mle. (b) So sánh kết quả với @ex:pwl-b-mle. (c) Tìm lại $b$ với $M_\text{c} = 6.0$, như thể các độ lớn là chính xác. Lỗi này gây ra sai số lớn đến đâu?
:::

## Số chiều fractal

::: exercise exr:pwl-ruler {level=1 kind=data}
Các đường đi của @fig:pwl-coastline cho $L = 5410$ km với $G = 10$ km và $L = 2564$ km với $G = 160$ km. (a) Tìm $D_\text{f}$ từ hai đường đi này. (b) Dùng @eq:pwl-richardson để dự đoán $L$ với $G = 1$ km. (c) Vì sao `coastline-gb` không kiểm tra được dự đoán này? Điều đó nói gì về câu hỏi "Bờ biển nước Anh dài bao nhiêu?"
:::

::: exercise exr:pwl-cantor {level=1 kind=computation}
Lấy một đoạn thẳng dài 1 và bỏ đi phần ba ở giữa của nó. Rồi bỏ đi phần ba ở giữa của mỗi mảnh trong hai mảnh còn lại, và cứ tiếp tục như thế (@fig:pwl-exr-cantor). (a) Sau $k$ bước còn lại bao nhiêu mảnh, và mỗi mảnh dài bao nhiêu? (b) Tìm số chiều fractal của tập hợp còn lại. (c) Tổng độ dài sau $k$ bước là bao nhiêu, và khi $k$ tăng không giới hạn thì sao?
:::

::: figure fig:pwl-exr-cantor {fig=f1-09-exr-cantor width=0.8}
Bốn bước đầu của tập hợp trong @exr:pwl-cantor.
:::

::: exercise exr:pwl-sierpinski {level=1 kind=computation}
Lấy một tam giác đều được tô kín. Nối trung điểm các cạnh của nó, và bỏ đi tam giác ở giữa. Làm như vậy với mỗi tam giác trong ba tam giác còn lại, và cứ tiếp tục như thế (@fig:pwl-exr-sierpinski). (a) Sau $k$ bước còn lại bao nhiêu tam giác, và cạnh của mỗi tam giác dài bao nhiêu? (b) Tìm số chiều fractal. (c) Diện tích được tô thay đổi thế nào khi $k$ tăng?
:::

::: figure fig:pwl-exr-sierpinski {fig=f1-09-exr-sierpinski width=1}
Ba bước đầu của tam giác trong @exr:pwl-sierpinski.
:::

::: exercise exr:pwl-boxes {level=1 kind=data}
@fig:pwl-exr-boxes phủ một đường lượn sóng bằng hai lưới. (a) Đếm các ô được tô trong mỗi lưới. (b) Tìm số chiều từ hai số đếm theo @eq:pwl-box-count. (c) Kết quả có đúng như bạn chờ đợi với đường này không? Vì sao một phép đếm với các ô lớn hơn nhiều sẽ không dùng được?
:::

::: figure fig:pwl-exr-boxes {fig=f1-09-exr-boxes width=0.8}
Một đường lượn sóng trơn trong hình vuông và các ô nó chạm tới, trong lưới 8 nhân 8 và 16 nhân 16 (@exr:pwl-boxes).
:::

## Những quả bóng giấy vo tròn

::: exercise exr:pwl-big-ball {level=2 kind=computation}
Một quả bóng vo từ một tờ giấy A4 nặng 4,99 g có đường kính 60 mm. Lấy $D_\text{f} = 2.5$. (a) Tìm đường kính của một quả bóng vo từ bốn tờ giấy cùng lúc. (b) Tìm khối lượng riêng trung bình của quả bóng một tờ. Giấy có khối lượng riêng khoảng $\qty{0.8}{g/cm^3}$. Giấy chiếm bao nhiêu phần của quả bóng? (c) Khối lượng riêng trung bình thay đổi bao nhiêu lần từ một tờ lên bốn tờ?
:::

::: exercise exr:pwl-outlier {level=2 kind=data}
@fig:pwl-exr-outlier cho các số đọc mô phỏng của @sec:pwl-crumpled-lab với một quả bóng bị đọc sai. (a) Điểm nào đáng ngờ, và lỗi nào có thể tạo ra nó? (b) Phép khớp với cả 15 điểm cho $D_\text{f} = 2.50 \pm 0.15$. Sau khi đo lại quả bóng đó, phép khớp cho $2.43 \pm 0.09$. Phép mô phỏng đã dùng 2,5. Bạn nên báo cáo kết quả nào, và vì sao? (c) Phần dư của điểm đáng ngờ là $-0.10$, và các điểm khác nằm trong khoảng $\pm 0.05$. Quả bóng đó lệch khoảng bao nhiêu milimét?
:::

::: figure fig:pwl-exr-outlier {fig=f1-09-exr-outlier width=0.8}
Các số đọc mô phỏng của @sec:pwl-crumpled-lab, với một quả bóng bị đọc sai, cho @exr:pwl-outlier.
:::
