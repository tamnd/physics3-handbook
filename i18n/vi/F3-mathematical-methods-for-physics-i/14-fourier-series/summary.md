---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/summary.md
source_hash: "139c4bea"
translator: agent
reviewed_by: ""
---

- Một tín hiệu tuần hoàn với chu kì $T$ nếu $s(t + T) = s(t)$. Các hoạ âm của nó là các hàm sin và cosin của các tần số $nf$, với $f = 1/T$ và $n = 1, 2, 3, \dots$ Hoạ âm 1 là hoạ âm cơ bản.
- Một chuỗi Fourier viết một tín hiệu tuần hoàn thành một hằng số cộng một tổng các hoạ âm, $a_0/2 + \sum (a_n\cos n\omega t + b_n\sin n\omega t)$. Biên độ hoạ âm $A_n = \sqrt{a_n^2 + b_n^2}$ cho biết tín hiệu có bao nhiêu của mỗi hoạ âm, và phổ vạch vẽ $A_n$ theo $n$. Một nốt nhạc \qty{220}{Hz} có các hoạ âm cách nhau \qty{220}{Hz}, và biên độ của chúng quyết định âm sắc.
- Trong một chu kì, giá trị trung bình của tích hai hoạ âm khác nhau bằng không. Vậy $a_n$ và $b_n$ bằng hai lần giá trị trung bình của $s(t)\cos n\omega t$ và của $s(t)\sin n\omega t$. Một tín hiệu chẵn chỉ có các hàm cosin, một tín hiệu lẻ chỉ có các hàm sin, và một tín hiệu có đối xứng nửa sóng chỉ có các hoạ âm lẻ.
- Sóng vuông biên độ $A$ có $b_n = 4A/(n\pi)$ với $n$ lẻ: $b_1 = 1{,}27\,A$, $b_3 = 0{,}42\,A$, $b_5 = 0{,}25\,A$. Sóng tam giác có $a_n = 8A/(n\pi)^2$ với $n$ lẻ, và sóng răng cưa có $b_n = (-1)^{n+1}\,2A/(n\pi)$. Dạng phức dùng $c_n e^{in\omega t}$, với $\lvert c_n \rvert = A_n/2$.
- Một bước nhảy trong tín hiệu cho các hệ số giảm như $1/n$, và một góc cho $1/n^2$. Sai số hiệu dụng của $S_N$ giảm như $N^{-1/2}$ với sóng vuông và như $N^{-3/2}$ với sóng tam giác. Tại một bước nhảy, chuỗi cho giá trị trung bình của hai phía.
- Gần một bước nhảy, một tổng riêng vọt lố 0,0895 của bước nhảy, đó là độ vọt lố Gibbs. Thêm hoạ âm dời độ vọt lố về phía bước nhảy nhưng không làm nó thấp đi. Một sóng vuông từ 0 tới \qty{1}{V} qua một bộ khuếch đại cho qua tới \qty{20}{kHz} có đỉnh \qty{1.09}{V}. Một bộ lọc trơn giảm độ vọt lố của $S_{19}$ từ 0,090 xuống 0,012 của bước nhảy, và sườn lên chậm hơn.
- Theo đẳng thức Parseval, giá trị trung bình của $s^2$ bằng $(a_0/2)^2$ cộng tổng các công suất hoạ âm $A_n^2/2$, và các pha không có mặt. Hoạ âm cơ bản của một sóng vuông mang $8/\pi^2 = 81{,}1$ phần trăm công suất, và tổng cho $1 + 1/9 + 1/25 + \dots = \pi^2/8$. Hai tín hiệu có cùng các biên độ và khác các pha có cùng công suất, nhưng khác các đỉnh, và chúng nghe gần như giống nhau.
- Một mức tính bằng đêxiben là $L_n = 20\log_{10}(A_n/A_1)$. Hoạ âm 3 của một sóng vuông ở $-9{,}5$ dB, và của một sóng tam giác ở $-19{,}1$ dB.
- Khí cacbon điôxit hằng tháng ở Mauna Loa từ 2015 tới 2024 tăng \qty{2.46}{µmol/mol} mỗi năm. Sau khi bỏ đường thẳng, hoạ âm 1 của chu kì hằng năm có biên độ \qty{2.93}{µmol/mol} và 85 phần trăm công suất, và hoạ âm 2 có \qty{0.96}{µmol/mol}. Chu kì có đỉnh vào tháng Năm và thấp nhất vào cuối tháng Chín. Các phần dư, \qty{0.53}{µmol/mol} hiệu dụng, lớn hơn hai lần độ không đảm bảo và cho thấy mức tăng thay đổi từ năm này sang năm khác như thế nào.
- Trong bài thực hành một điện thoại phát một sóng vuông \qty{200}{Hz}, và một điện thoại thứ hai hiện phổ của nó. Các vạch thô cho $P_3/P_1 = 3{,}2$, vì loa cho \qty{200}{Hz} đi qua thấp hơn \qty{1000}{Hz} 21 dB. Các sóng sin cùng cài đặt đo chuỗi đo, và khi chia bỏ chuỗi, các số đọc mô phỏng cho 0,327(7), 0,202(3) và 0,141(3), phù hợp với $1/n$. Một phổ là nguồn nhân với đáp ứng của chuỗi đo.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T$ | chu kì của một tín hiệu | @sec:fsr-periodic |
| $f$, $\omega$ | tần số $1/T$ và tần số góc $2\pi/T$ của hoạ âm cơ bản | @sec:fsr-periodic |
| $a_n$, $b_n$ | các hệ số Fourier của $\cos n\omega t$ và $\sin n\omega t$ | @sec:fsr-periodic |
| $A_n$ | biên độ hoạ âm, $\sqrt{a_n^2 + b_n^2}$ | @sec:fsr-periodic |
| $\varphi_n$ | pha của hoạ âm $n$ | @sec:fsr-periodic |
| $S_N(t)$ | tổng riêng của một chuỗi Fourier tới hoạ âm $N$ | @sec:fsr-periodic |
| $c_n$ | hệ số Fourier phức của $e^{in\omega t}$ | @sec:fsr-coefficients |
| $\sigma_n$ | hệ số của hoạ âm $n$ trong một bộ lọc trơn | @sec:fsr-gibbs |
| $\overline{s^2}$ | giá trị trung bình của $s^2$ trong một chu kì | @sec:fsr-power |
| $L_n$ | mức của hoạ âm $n$ tính bằng đêxiben | @sec:fsr-power |
| $r(t)$ | chuỗi số liệu trừ xu hướng của nó | @sec:fsr-seasons |
