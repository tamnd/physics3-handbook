---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/exercises.md
source_hash: "0ce5c531"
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
