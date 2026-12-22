---
title: Tóm tắt
source: content/F3-mathematical-methods-for-physics-i/02-series/summary.md
source_hash: "f50e950d"
translator: agent
reviewed_by: ""
---

- Đạo hàm là một tốc độ biến thiên: vận tốc là $\mathrm{d}x/\mathrm{d}t$, và gia tốc là $\mathrm{d}v/\mathrm{d}t$. Trên một đồ thị, nó là hệ số góc của tiếp tuyến. Quy tắc đạo hàm hàm hợp biến một tốc độ biến thiên theo một biến thành một tốc độ biến thiên theo một biến khác, chẳng hạn từ sự thay đổi của áp suất theo độ cao ra sự thay đổi theo thời gian trong thang máy.
- Từ số liệu, sai phân tiến có sai số tỉ lệ với bước $h$, và sai phân trung tâm có sai số tỉ lệ với $h^2$. Sai số đọc $\delta$ gây thêm sai số $\delta/h$ ở đạo hàm bậc nhất và có thể đến $4\delta/h^2$ ở đạo hàm bậc hai, nên bước nhỏ hơn chưa chắc đã tốt hơn.
- Chuỗi Taylor viết một hàm ở gần một điểm thành tổng các lũy thừa, với hệ số tính từ các đạo hàm tại điểm đó. Các chuỗi của $\sin x$, $\cos x$, $e^x$, $(1 + x)^n$ và $\ln(1 + x)$ là những chuỗi vật lí dùng nhiều nhất. Chuỗi hội tụ bên trong bán kính hội tụ, ra ngoài thì không dùng được nữa: chuỗi của $\ln(1 + x)$ khi vượt quá $x = 1$, chuỗi của chu kì con lắc tại $180^\circ$.
- Tham số nhỏ là một số thuần túy, nhỏ hơn 1 rất nhiều, lập từ các đại lượng của bài toán. Ví dụ: $h/R$ với trọng lực theo độ cao, $d/r$ với lưỡng cực ở xa, $v^2/c^2$ với động năng, và biên độ $\theta_0$ với con lắc. Hãy đưa công thức về dạng không thứ nguyên, tìm tham số nhỏ, khai triển, và giữ bậc dẫn đầu cùng hiệu chỉnh đầu tiên.
- Quy tắc nhị thức $(1 + x)^n \approx 1 + nx$ biến các lũy thừa, tích, căn và nghịch đảo thành tổng các thay đổi nhỏ.
- Phần dư của một chuỗi Taylor có dạng của số hạng tiếp theo, với đạo hàm tại một điểm chưa biết. Nhờ đó ta có một cận của sai số: $\lvert \sin\theta - \theta \rvert \le \lvert\theta\rvert^3/6$. Trong thực tế, sai số cỡ bằng số hạng đầu tiên bị bỏ đi, và với chuỗi đan dấu, số hạng đó là một cận. Quy tắc $\sin\theta \approx \theta$ đúng đến 1 phần trăm cho tới $14^\circ$.
- Chu kì của một con lắc là $T = T_0(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots)$, dài hơn $T_0$ 0,19 phần trăm tại $10^\circ$, 1,7 phần trăm tại $30^\circ$, 7,3 phần trăm tại $60^\circ$ và 18 phần trăm tại $90^\circ$. Chu kì chính xác là một tích phân, mà phương pháp trung bình cộng-nhân tính được chính xác tùy ý chỉ sau vài bước.
- Gần một cực tiểu $x_0$, mọi thế năng trơn đều là một parabol: $U \approx U(x_0) + \tfrac12 k(x - x_0)^2$ với $k = U''(x_0)$. Theo gần đúng điều hòa này, dao động nhỏ có $\omega = \sqrt{k/m}$, dù là con lắc, viên bi trong bát, hay hai nguyên tử argon ở \qty{5.0e12}{rad/s}. Phép gần đúng không dùng được khi biên độ lớn hoặc khi đáy phẳng.
- Trong bài thực hành, chu kì của một đai ốc buộc vào sợi chỉ ở năm biên độ theo đúng chuỗi đến $40^\circ$ và cần hiệu chỉnh thứ hai hoặc chu kì chính xác tại $60^\circ$ và $80^\circ$. Một phép khớp theo $\theta_0^2$ cho $g = \qty{9.805(25)}{m/s^2}$ và xác nhận hệ số $1/16$ trong phạm vi độ bất định.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $h$ | bước của một sai phân hữu hạn | @sec:ser-rates |
| $\delta$ | sai số của một số đọc | @sec:ser-rates |
| $\varepsilon$ | một tham số nhỏ của một khai triển | @sec:ser-small-parameter |
| $R_n$ | phần dư của một chuỗi Taylor sau số hạng bậc $n$ | @sec:ser-error |
| $\xi$ | điểm chưa biết của phần dư, nằm giữa 0 và $x$ | @sec:ser-error |
| $L$ | chiều dài của một con lắc | @sec:ser-pendulum |
| $\theta_0$ | biên độ của một con lắc | @sec:ser-pendulum |
| $T_0$ | chu kì của một con lắc ở biên độ nhỏ | @sec:ser-pendulum |
| $\kappa$ | sin của nửa biên độ, $\sin(\theta_0/2)$ | @sec:ser-pendulum |
| $U$ | thế năng | @sec:ser-equilibrium |
| $x_0$ | vị trí của một trạng thái cân bằng bền | @sec:ser-equilibrium |
| $k$ | độ cứng của một cực tiểu, $U''(x_0)$ | @sec:ser-equilibrium |
| $\omega$ | tần số góc | @sec:ser-equilibrium |
| $\mu$ | khối lượng rút gọn | @sec:ser-equilibrium |
| $U_0$ | độ sâu của giếng thế Lennard-Jones | @sec:ser-equilibrium |
| $\sigma$ | khoảng cách tại đó thế Lennard-Jones bằng không | @sec:ser-equilibrium |
