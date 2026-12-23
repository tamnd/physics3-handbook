---
title: Khớp trạng thái lúc đầu
source: content/F4-mathematical-methods-for-physics-ii/07-separation/02-sep-series.md
source_hash: "3978140e"
translator: agent
reviewed_by: ""
---

Một thanh thật không bao giờ bắt đầu như một tổng gọn gàng của ba mode. Nó bắt đầu với bất cứ thứ gì giờ trước để lại: một đỉnh nhọn nơi ngọn lửa chạm vào, hay một bước nhảy nơi nó gặp nước đá. Muốn dùng @eq:sep-general, ta cần các trọng số $b_n$ của trạng thái lúc đầu như thế. Chúng đến từ một tính chất của các hàm sin, cho phép đọc riêng từng trọng số.

## Chuỗi sin

Tại $t = 0$ nghiệm tổng quát @eq:sep-general phải bằng phân bố lúc đầu $f(x)$:
$$ f(x) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L} , \qquad 0 < x < L . $$ {#eq:sep-sine-series}
Đây là một chuỗi Fourier kiểu F3, Chương 14, chỉ gồm các hàm sin. Mọi số hạng có chu kì $2L$ và lẻ quanh $x = 0$. Vì vậy chuỗi khớp phân bố trên thanh và lặp lại nó, lộn ngược, trên $-L < x < 0$. Năm 1807 Fourier khẳng định rằng mọi phân bố một thanh có thể có đều là một tổng như vậy [@fourier1822]. Với phân bố trơn, chỉ trừ vài bước nhảy, chuỗi hội tụ về nó tại mọi điểm mà nó liên tục.

## Tính trực giao

Làm sao tìm được một trọng số khi mọi trọng số khác còn chưa biết? Nhân hai mode với nhau rồi lấy tích phân trên thanh. Công thức $2\sin a\sin b = \cos(a - b) - \cos(a + b)$ biến tích thành hai hàm côsin. Khi $m \ne n$, mỗi côsin chạy qua trọn các chu kì và có diện tích bằng không. Khi $m = n$, côsin thứ nhất bằng $1$, và
$$ \int_0^L \sin\frac{m\pi x}{L}\,\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{L}{2}\,\delta_{mn} , $$ {#eq:sep-orthogonality}
với $\delta_{mn} = 1$ khi $m = n$ và bằng $0$ trong các trường hợp khác. Các mode trực giao trên thanh, như các vectơ vuông góc trong không gian (@fig:sep-orthogonality).

::: figure fig:sep-orthogonality {fig=f4-07-orthogonality width=1}
Tính trực giao nhìn qua diện tích, trên một thanh dài $L$. (a) Tích $\sin(\pi x/L)\sin(2\pi x/L)$ (màu nhấn) có diện tích phía trên và phía dưới trục bằng nhau, nên tích phân của nó bằng không. (b) Tích $\sin(2\pi x/L)\sin(3\pi x/L)$ cũng có diện tích bằng không. (c) Bình phương $\sin^2(2\pi x/L)$ không bao giờ âm, và diện tích của nó là $L/2$, bằng nửa khung nét đứt.
:::

Nhân @eq:sep-sine-series với $\sin(m\pi x/L)$ rồi lấy tích phân trên thanh. Theo @eq:sep-orthogonality mọi số hạng đều mất, trừ số hạng thứ $m$, và số hạng ấy cho $b_m L/2$. Vậy
$$ b_n = \frac{2}{L}\int_0^L f(x)\,\sin\frac{n\pi x}{L}\,\mathrm{d}x . $$ {#eq:sep-coefficients}
Mỗi trọng số là phần chồng lên nhau giữa trạng thái lúc đầu và một mode. Nó không đổi khi thêm mode, nên có thể cắt tổng sau vài số hạng mà không phải khớp lại các số hạng còn lại.

## Thanh nóng ở giữa

Một mỏ hàn giữ ở giữa thanh, với hai đầu nhúng nước đá, để lại một phân bố dừng. Thanh chỉ nhận nhiệt ở giữa và chỉ mất nhiệt ở hai đầu. Vậy mỗi nửa mang một thông lượng không đổi, và phân bố trên đó là một đường thẳng. Trạng thái lúc đầu là một hình mái nhà, cao nhất ở giữa.

::: example ex:sep-tent (Một thanh nóng ở giữa)
Thanh nhôm của @ex:sep-aluminium có hai đầu nhúng nước đá. Một mỏ hàn đã giữ điểm giữa của nó ở \qty{60}{°C} cho tới khi phân bố thành hình mái nhà. Tại $t = 0$ mỏ hàn được nhấc ra. Tìm trọng số của các mode, và nhiệt độ của điểm giữa một phút sau.

*Ước lượng.* Hình mái nhà gần với mode đầu, cùng đỉnh và cùng hai đầu. Mode đầu giảm đi $e$ lần sau $\tau_1 = \qty{93.1}{s}$, nên sau một phút điểm giữa ở gần $\qty{60}{°C}\times e^{-60/93{,}1} \approx \qty{32}{°C}$.

*Lời giải.* Trạng thái lúc đầu là $f(x) = 2u_0 x/L$ khi $x < L/2$ và $2u_0(L - x)/L$ ở phần còn lại, với $u_0 = \qty{60}{K}$. Phân bố đối xứng quanh điểm giữa, nên hai nửa cho hai phần bằng nhau của @eq:sep-coefficients. Tích phân từng phần một lần cho
$$ b_n = \frac{8u_0}{n^2\pi^2}\,\sin\frac{n\pi}{2} . $$ {#eq:sep-tent}
Các mode chẵn bằng không, vì chúng lẻ quanh điểm giữa. Các mode lẻ là $b_1 = \qty{48.634}{K}$, $b_3 = \qty{-5.4038}{K}$ và $b_5 = \qty{1.9454}{K}$. Tại điểm giữa $\sin(n\pi x/L)$ bằng $1$, $-1$ và $1$ với $n = 1$, $3$ và $5$. Với $\tau_n = \tau_1/n^2$ và $t = \qty{60}{s}$,
$$ T(L/2, t) = \qty{48.634}{K}\,e^{-t/\tau_1} + \qty{5.4038}{K}\,e^{-9t/\tau_1} + \dots = \qty{25.538}{K} + \qty{0.016}{K} = \qty{25.554}{K} . $$
Điểm giữa ở \qty{25.554}{°C}.

*Kiểm tra.* Tại $t = 0$ tổng $(8u_0/\pi^2)(1 + 1/9 + 1/25 + \dots)$ phải cho $u_0$, và quả thật tổng các $1/n^2$ với $n$ lẻ bằng $\pi^2/8$. Ước lượng đã quá cao, vì hình mái nhà chứa ít nhiệt hơn một mode cùng đỉnh, và $b_1$ chỉ bằng $0{,}81$ lần $u_0$.
:::

@fig:sep-tent-sum dựng hình mái nhà từ các mode của nó. Riêng mode đầu cho \qty{48.6}{°C} ở điểm giữa, thấp hơn \qty{11.4}{K}. Ba số hạng lẻ cho \qty{56.0}{°C}, và ngay cả mười một số hạng, tới $n = 21$, vẫn để góc nhọn thiếu \qty{1.1}{K}. Các trọng số giảm theo $1/n^2$, chậm, vì khó dựng một góc nhọn từ các hàm sin trơn.

::: figure fig:sep-tent-sum {fig=f4-07-tent-sum width=1}
Hình mái nhà của @ex:sep-tent là tổng các mode. (a) Các mode 1, 3 và 5 với trọng số \qty{48.6}{K}, \qty{-5.40}{K} và \qty{1.95}{K}. (b) Hình mái nhà (nét đứt) và tổng của một, hai và ba mode lẻ đầu (tổng cuối màu nhấn). Các tổng gặp hình mái nhà gần hai đầu và thiếu ở góc nhọn.
:::

## Cần bao nhiêu số hạng

Một chuỗi kém lúc đầu sẽ trở nên tốt chỉ sau vài giây. Mỗi trọng số được nhân với $e^{-n^2 t/\tau_1}$, nên các mode cao bị cắt trước, mà một góc nhọn là tổng của các mode cao. @fig:sep-tent theo dõi hình mái nhà. Sau \qty{10}{s} riêng mode đầu cho \qty{43.68}{°C} ở điểm giữa so với giá trị đầy đủ \qty{45.88}{°C}, còn ba số hạng lẻ đã sai chưa tới \qty{0.01}{K}. Sau một phút riêng mode đầu sai chưa tới \qty{0.02}{K}. Lúc ấy góc nhọn đã tròn, và phân bố là một vòm sin đang hạ dần.

::: figure fig:sep-tent {fig=f4-07-tent width=1}
Thanh nhôm nóng ở giữa, sau khi nhấc mỏ hàn ra. (a) Phân bố tại $t = 0$ (nét đứt), \qty{10}{s}, \qty{30}{s} (màu nhấn) và \qty{120}{s}, tính từ năm mươi số hạng của chuỗi. (b) Điểm giữa theo thời gian, theo chuỗi đầy đủ (màu nhấn) và theo mode đầu (nét đứt). Chúng lệch nhau \qty{11.4}{K} lúc đầu và chưa tới \qty{0.02}{K} sau một phút.
:::

Một trạng thái lúc đầu có bước nhảy còn tệ hơn. Một thanh ở \qty{20}{°C} được nhúng hai đầu vào nước đá có $b_n = 4\times\qty{20}{K}/(n\pi)$ với $n$ lẻ. Các trọng số này chỉ giảm theo $1/n$, và tổng vọt lố gần mỗi đầu, như trong F3, Chương 14. Tuy vậy thừa số $e^{-n^2 t/\tau_1}$ thắng mọi kiểu giảm như thế. Muốn phần còn lại của chuỗi dưới \qty{0.1}{K}, sau \qty{1}{s} bạn cần các mode tới $n = 17$. Sau \qty{10}{s} chỉ cần các mode tới $n = 5$, và sau \qty{30}{s} chỉ cần tới $n = 3$. Chuỗi chỉ cần nhiều số hạng lúc đầu.

::: check chk:sep-series
1. Dùng @eq:sep-orthogonality để tìm $\int_0^L \sin^2(3\pi x/L)\,\mathrm{d}x$ và $\int_0^L \sin(\pi x/L)\sin(3\pi x/L)\,\mathrm{d}x$.
2. Một thanh bắt đầu với $f(x) = \qty{10}{K}\,\sin(\pi x/L) + \qty{2}{K}\,\sin(4\pi x/L)$. Không tính tích phân, hãy cho mọi trọng số $b_n$ của nó.
3. Vì sao các trọng số chẵn của hình mái nhà bằng không? Những trọng số nào triệt tiêu với một trạng thái lúc đầu đối xứng quanh điểm giữa?
:::
