---
title: Độ trễ và xung
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/05-lpl-shifts.md
source_hash: "cad60466"
translator: agent
reviewed_by: ""
---

Khóa đóng tại $t = 0$ thì biến đổi dễ. Nếu khóa đóng muộn hơn một mili giây, hoặc mở lại ngay sau đó thì sao? Nhiều đầu vào thực là xung, những cú đẩy bắt đầu muộn rồi dừng. Mục này tìm biến đổi của độ trễ, và nhờ đó tìm biến đổi của mọi xung. Sau đó mục này suy ra quy tắc tích chập mà @sec:lpl-transfer đã dùng.

## Độ dịch theo thời gian

Làm trễ tín hiệu $f(t)$ một khoảng thời gian $d > 0$. Tín hiệu trễ là $f(t - d)\,\Theta(t - d)$: nó bằng không cho tới $t = d$, rồi lặp lại $f$ từ đầu. Đặt $u = t - d$ vào @eq:lpl-definition. Tích phân giờ bắt đầu tại $u = 0$, và trọng số $e^{-st}$ thành $e^{-sd}\,e^{-su}$. Vậy
$$ \mathcal{L}\{f(t - d)\,\Theta(t - d)\} = e^{-sd}\,F(s) , \qquad d \ge 0 . $$ {#eq:lpl-t-shift}
Độ trễ theo thời gian là một thừa số theo $s$. Trong @eq:lpl-s-shift thì ngược lại: thừa số $e^{-at}$ theo thời gian là độ dịch theo $s$. Thừa số $e^{-sd}$ không có cực, nên độ trễ giữ nguyên các cực và các mode của tín hiệu. Nó chỉ dời thời điểm tín hiệu bắt đầu.

Tín hiệu trễ đơn giản nhất là bậc thang bật lên tại $t = d$, với biến đổi $e^{-sd}/s$. Xung chữ nhật cao $V_0$ từ $t = d$ tới $t = d + T$ là hiệu của hai bậc thang. Bậc thang thứ nhất bật tại $d$, còn bậc thang thứ hai bật tại $d + T$ và triệt tiêu bậc thang thứ nhất (@fig:lpl-delay). Vậy
$$ \mathcal{L}\bigl\{V_0\bigl[\Theta(t - d) - \Theta(t - d - T)\bigr]\bigr\} = V_0\,\frac{e^{-sd} - e^{-s(d + T)}}{s} . $$ {#eq:lpl-pulse}
Cho xung hẹp dần trong khi giữ diện tích $V_0 T$ cố định. Khi đó $(1 - e^{-sT})/s \to T$, và biến đổi tiến về $V_0 T\,e^{-sd}$. Đó là biến đổi của cú hích $V_0 T\,\delta(t - d)$ ở Chương 4.

::: figure fig:lpl-delay {fig=f4-05-delay width=1}
Độ trễ theo thời gian. (a) Tín hiệu $f(t)$ (màu mực) và cùng tín hiệu ấy trễ $d = 2$ (màu nhấn). Biến đổi của tín hiệu trễ có thêm thừa số $e^{-sd}$. (b) Xung chữ nhật cao $1$ từ $t = 1$ tới $t = 3$ (màu nhấn). Xung bằng bậc thang bật tại $t = 1$ (nét liền) trừ bậc thang bật tại $t = 3$ (nét đứt).
:::

## Tích chập thành tích

@sec:lpl-transfer dùng $Y = HX$ cho hệ đứng yên, còn Chương 4 viết cùng đầu ra ấy thành tích chập theo thời gian. Vì sao hai cách khớp nhau? Với các tín hiệu bắt đầu tại $t = 0$, tích chập của @eq:dlt-convolution có dạng
$$ (h * x)(t) = \int_0^t h(t - u)\,x(u)\,\mathrm{d}u . $$
Hãy đọc nó như tổng các cú hích trễ. Đầu vào trong khoảng $\mathrm{d}u$ quanh thời điểm $u$ là cú hích cỡ $x(u)\,\mathrm{d}u$ tại $t = u$. Hệ đáp lại bằng $h(t - u)\,\Theta(t - u)$ nhân với cỡ ấy. Theo @eq:lpl-t-shift, biến đổi của đáp ứng này là $e^{-su}\,H(s)\,x(u)\,\mathrm{d}u$. Cộng đáp ứng với mọi cú hích:
$$ \mathcal{L}\{h * x\} = H(s)\int_0^\infty x(u)\,e^{-su}\,\mathrm{d}u = H(s)\,X(s) . $$ {#eq:lpl-convolution}
Đây là quy tắc tích chập, hàng dưới của @fig:lpl-block. Viết đầy đủ, bước này đổi thứ tự hai tích phân theo $t$ và $u$. Phép đổi ấy hợp lệ ở nơi cả hai biến đổi hội tụ, tức bên phải các cực của $H$ và của $X$. @fig:lpl-convolution dựng đáp ứng của mạch RC với một xung từ năm cú hích.

Với mạch RC, $h = e^{-t/\tau}/\tau$ và $H = 1/(1 + \tau s)$. Bậc thang đơn vị có $X = 1/s$, nên $Y = 1/\bigl(s(1 + \tau s)\bigr) = 1/s - 1/(s + 1/\tau)$, và $y = 1 - e^{-t/\tau}$. Tích phân $\int_0^t e^{-(t - u)/\tau}\,\mathrm{d}u/\tau$ cho cùng kết quả nhưng tốn công hơn. Phép nhân đơn giản hơn, và đó là lí do kĩ sư làm việc theo $s$.

::: figure fig:lpl-convolution {fig=f4-05-convolution width=1}
Tích chập như tổng các cú hích trễ, cho mạch RC với $\tau = \qty{1.0}{ms}$. (a) Xung \qty{5.0}{V} từ \qty{1}{ms} tới \qty{2}{ms}, cắt thành năm lát dày \qty{0.2}{ms}. (b) Mỗi lát tác động như cú hích tại tâm lát, và mạch đáp lại bằng đường tắt dần trễ (nét mảnh). Tổng năm đường tắt dần (nét đứt) bám theo đáp ứng chính xác (màu nhấn).
:::

Mạch thực đáp lại xung thế nào? Quy tắc dịch và phép nhân cho câu trả lời trong vài dòng.

::: example ex:lpl-rc-pulse (Xung đặt vào mạch RC)
Tụ \qty{1.0}{\mu F} mắc sau điện trở \qty{1.0}{k\Omega}, nên $\tau = RC = \qty{1.0}{ms}$. Lúc đầu tụ rỗng. Nguồn phát xung \qty{5.0}{V} bắt đầu tại $d = \qty{1.0}{ms}$ và kéo dài $T = \qty{1.0}{ms}$. Tìm điện áp trên tụ, giá trị đỉnh, và giá trị sau khi xung kết thúc \qty{1.0}{ms}.

*Ước lượng.* Trong một hằng số thời gian, tụ nạp tới khoảng hai phần ba điện áp nguồn, gần \qty{3}{V}. Sau xung, tụ phóng điện qua điện trở. Thêm một hằng số thời gian nữa, tụ lại mất khoảng hai phần ba, nên ta chờ đợi khoảng \qty{1}{V} tại $t = \qty{3}{ms}$.

*Lời giải.* Mạch đứng yên có $H = 1/(1 + \tau s)$, và đầu vào là @eq:lpl-pulse với $V_0 = \qty{5.0}{V}$. Vậy
$$ V_C(s) = V_0\,\frac{e^{-sd} - e^{-s(d + T)}}{s\,(1 + \tau s)} . $$
Bỏ các thừa số $e^{-sd}$ và $e^{-s(d + T)}$ đi, phân thức $V_0/\bigl(s(1 + \tau s)\bigr)$ là quá trình nạp tụ rỗng, $V_0(1 - e^{-t/\tau})$, theo @eq:lpl-rc với $v_0 = 0$. Theo @eq:lpl-t-shift, mỗi thừa số làm trễ quá trình ấy:
$$ v_C = V_0\bigl(1 - e^{-(t - d)/\tau}\bigr)\Theta(t - d) - V_0\bigl(1 - e^{-(t - d - T)/\tau}\bigr)\Theta(t - d - T) . $$ {#eq:lpl-rc-pulse}
Điện áp tăng trong lúc có xung và giảm sau xung, nên đạt đỉnh khi xung kết thúc, tại $t = \qty{2.0}{ms}$. Ở đó $v_C = 5(1 - e^{-1}) = \qty{3.1606}{V}$. Sau xung, hai số hạng gộp thành $V_0(e^{T/\tau} - 1)\,e^{-(t - d)/\tau}$, một đường tắt dần thuần túy. Vậy tại $t = \qty{3.0}{ms}$, $v_C = 3{,}1606\,e^{-1} = \qty{1.1627}{V}$.

*Kiểm tra.* Ước lượng \qty{1}{V} khá sát. Trước $t = d$ cả hai số hạng bằng không, nên tụ vẫn rỗng cho tới khi xung đến. Đường tắt dần tại $t = d + T$ cho $5(e - 1)e^{-1} = 5(1 - e^{-1})$, đúng giá trị đỉnh, nên $v_C$ không nhảy. Tại $s = 0$, @eq:lpl-definition cho diện tích dưới tín hiệu. Vậy diện tích dưới $v_C$ là $V_C(0) = H(0)\,V_0 T$, bằng diện tích xung, vì $H(0) = 1$.
:::

@fig:lpl-pulse vẽ hai đáp ứng bậc thang đã dịch và hiệu của chúng. Hai đường ấy dùng được cho mọi xung. Xung dài hơn nhiều so với $\tau$ để tụ nạp đầy tới \qty{5}{V} rồi mới phóng. Xung ngắn hơn nhiều so với $\tau$ tác động như cú hích, và đáp ứng bằng $V_0 T$ nhân đáp ứng xung trễ.

::: figure fig:lpl-pulse {fig=f4-05-pulse width=1 interactive=pulse}
Xung \qty{5.0}{V} từ \qty{1}{ms} tới \qty{2}{ms} đặt vào mạch RC của @ex:lpl-rc-pulse, với $\tau = \qty{1.0}{ms}$. (a) Xung đầu vào. (b) Đáp ứng bậc thang bật tại $d$ (nét đứt, trên), cùng đáp ứng ấy đổi dấu bật tại $d + T$ (nét đứt, dưới), và tổng $v_C$ (màu nhấn). Tổng đạt đỉnh \qty{3.16}{V} khi xung kết thúc và giảm còn \qty{1.16}{V} sau một mili giây. Trong hình động, thanh trượt đặt độ trễ $d$ và độ dài $T$ của xung, và đáp ứng là hiệu hai bậc thang đã dịch.
:::

::: check chk:lpl-shifts
1. Tìm biến đổi của $e^{-2(t - 3)}\,\Theta(t - 3)$, và tín hiệu có biến đổi $e^{-2s}/s^2$.
2. Xung \qty{2}{V} kéo dài từ $t = 0$ tới $t = \qty{4}{s}$. Viết biến đổi của xung.
3. Dùng @eq:lpl-convolution để tìm $\Theta * \Theta$, tích chập của bậc thang đơn vị với chính nó.
:::
