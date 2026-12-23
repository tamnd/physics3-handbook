---
title: Các mode của một thanh
source: content/F4-mathematical-methods-for-physics-ii/07-separation/01-sep-modes.md
source_hash: "3b7ebb9d"
translator: agent
reviewed_by: ""
---

Có những phân bố giữ nguyên hình dạng trong khi nguội. Một thanh có nhiệt độ theo một vòm trơn, từ đầu lạnh này tới đầu lạnh kia, sẽ nguội thành một bản sao thấp hơn của chính vòm ấy. Những hình dạng như vậy là các mode của thanh, và phương trình truyền nhiệt tìm chúng giúp ta. Mục này đi tìm chúng trên một thanh có hai đầu nhúng nước đá, và xem mỗi mode tắt nhanh thế nào.

## Phép đoán dạng tích

Xét một thanh mảnh dài $L$, được bọc để nhiệt chỉ truyền dọc thanh, có hai đầu nhúng nước đá ở \qty{0}{°C}. Nhiệt độ $T(x, t)$ của nó, tính bằng độ C, tuân theo phương trình truyền nhiệt @eq:pde-heat,
$$ \frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2} , \qquad T(0, t) = T(L, t) = 0 . $$
Một phân bố giữ nguyên hình dạng là một hình dạng cố định $X(x)$ nhân với một thừa số $G(t)$ chỉ đổi độ cao của nó:
$$ T(x, t) = X(x)\,G(t) . $$ {#eq:sep-product}
Thay vào phương trình truyền nhiệt. Đạo hàm theo thời gian rơi vào $G$, đạo hàm theo không gian rơi vào $X$, nên $X G' = D X'' G$. Chia cho $D X G$:
$$ \frac{G'(t)}{D\,G(t)} = \frac{X''(x)}{X(x)} . $$ {#eq:sep-split}
Vế trái chỉ phụ thuộc $t$, vế phải chỉ phụ thuộc $x$. Đổi $x$ mà giữ $t$, vế trái không đổi, nên vế phải cũng không thể đổi. Vì vậy hai vế bằng cùng một hằng số, gọi là hằng số tách biến. Một phương trình đạo hàm riêng đã tách thành hai phương trình vi phân thường, mỗi phương trình cho một biến. Đó là phương pháp tách biến.

## Dấu của hằng số

Hai đầu thanh quyết định hằng số. Gọi nó là $-k^2$, để $X'' = -k^2 X$. Nếu hằng số dương, $X$ sẽ là tổng của $e^{kx}$ và $e^{-kx}$. Một đường như vậy cắt số không nhiều nhất một lần, nên nó không thể triệt tiêu ở cả hai đầu trừ khi nó triệt tiêu khắp nơi. Hằng số bằng không cho một đường thẳng, và đường thẳng duy nhất qua số không ở hai đầu là $X = 0$ (@fig:sep-sign). Hằng số âm cho $X = A\sin kx + B\cos kx$. Đầu $x = 0$ đòi $B = 0$, còn đầu $x = L$ đòi $\sin kL = 0$, nên
$$ k = \frac{n\pi}{L} , \qquad X_n(x) = \sin\frac{n\pi x}{L} , \qquad n = 1, 2, 3, \dots $$ {#eq:sep-modes}
Mode $n$ có $n$ nửa sóng trên thanh, giống các mode của dây trong M2, Chương 8.

::: figure fig:sep-sign {fig=f4-07-sign width=1}
Hình dạng nào triệt tiêu được ở cả hai đầu thanh? (a) Hằng số tách biến dương cho tổng của $e^{kx}$ và $e^{-kx}$; mỗi đường vẽ ở đây cắt số không nhiều nhất một lần. (b) Hằng số bằng không cho các đường thẳng, và chỉ đường $X = 0$ đi qua cả hai đầu. (c) Hằng số âm cho các hàm sin, và $\sin(n\pi x/L)$ khớp với $n = 1$ (màu nhấn), $2$ và $3$.
:::

## Các mode và tốc độ của chúng

Giờ phương trình theo thời gian là $G' = -D k^2 G$, nên $G = e^{-\lambda t}$ với $\lambda = Dk^2$. Như vậy mỗi mode là một hình dạng nhạt dần theo hàm mũ:
$$ T_n(x, t) = \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} , \qquad \lambda_n = D\left(\frac{n\pi}{L}\right)^2 . $$ {#eq:sep-rates}
Số $\lambda_n$ là **tốc độ tắt dần của mode**. Nghịch đảo của nó, $\tau_n = 1/\lambda_n = L^2/(n^2\pi^2 D)$, là thời gian để mode giảm đi $e$ lần. Lấy đạo hàm, bạn kiểm tra được rằng mỗi $T_n$ là nghiệm của phương trình truyền nhiệt và bằng không ở hai đầu.

Vì sao mode thứ hai tắt nhanh gấp bốn lần mode thứ nhất? Chương 6 đã chỉ ra rằng mỗi điểm nóng lên hay nguội đi với tốc độ tỉ lệ với độ cong tại đó. Với hàm sin, độ cong tại mỗi điểm bằng $-k^2$ nhân độ cao tại đó. Vậy mỗi điểm hạ xuống với tốc độ tỉ lệ với chính độ cao của nó, và hình dạng được giữ nguyên. Bước sóng của mode 2 bằng nửa mode 1, nên với cùng độ cao, độ cong của nó lớn gấp bốn. Các tốc độ tắt dần tăng theo $n^2$, như trong @fig:sep-modes.

::: figure fig:sep-modes {fig=f4-07-modes width=1}
Bốn mode đầu của một thanh dài \qty{30}{cm} có hai đầu ở \qty{0}{°C}. (a) Các hình dạng $\sin(n\pi x/L)$ với $n = 1$ (màu nhấn), $2$, $3$ và $4$. (b) Độ cao $e^{-t/\tau_n}$ của mỗi mode trên thang logarit theo thời gian, cho thanh nhôm. Các đường giảm với độ dốc $1/\tau_n$, theo tỉ lệ $1 : 4 : 9 : 16$, và mode đầu cần \qty{93.1}{s} để giảm đi $e$ lần.
:::

::: example ex:sep-aluminium (Mode chậm nhất của một thanh nhôm)
Một thanh nhôm dài \qty{30}{cm} có hai đầu nhúng nước đá. Nhôm có $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ và $c_p = \qty{897}{J/(kg.K)}$. Mode đầu của thanh cần bao lâu để giảm đi $e$ lần, còn mode thứ hai và thứ ba cần bao lâu?

*Ước lượng.* Theo quy luật tỉ lệ của Chương 6, thời gian vào cỡ $L^2/D$. Hệ số khuếch tán là $D = k/(\rho c_p)$, nên thời gian ấy vào khoảng \qty{1000}{s}.

*Lời giải.* Hệ số khuếch tán là $D = \qty{237}{W/(m.K)}/(\qty{2700}{kg/m^3}\times\qty{897}{J/(kg.K)}) = \qty{9.79e-5}{m^2/s}$. Theo @eq:sep-rates,
$$ \tau_1 = \frac{L^2}{\pi^2 D} = \frac{(\qty{0.30}{m})^2}{\pi^2\times\qty{9.79e-5}{m^2/s}} = \qty{93.145}{s} . $$
Mode thứ hai cần $\tau_1/4 = \qty{23.286}{s}$ và mode thứ ba cần $\tau_1/9 = \qty{10.349}{s}$.

*Kiểm tra.* Đơn vị của $\unit{m^2}/(\unit{m^2/s})$ là giây. Ước lượng $L^2/D = \qty{919}{s}$ dài gấp mười lần, vì mode đầu có bước sóng $2L$ chứ không phải $L$, và độ cong của nó mang thừa số $\pi^2$. Một thanh đồng, với $D = \qty{1.16e-4}{m^2/s}$, sẽ cần \qty{78.6}{s}.
:::

## Tổng các mode

Phương trình truyền nhiệt là tuyến tính, và hai đầu ở số không. Vậy tổng các nghiệm triệt tiêu ở hai đầu lại là một nghiệm như thế, và mọi tổng các mode đều giải được bài toán:
$$ T(x, t) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} . $$ {#eq:sep-general}
Trạng thái lúc đầu quyết định các trọng số $b_n$, vì tại $t = 0$ tổng bằng $\sum b_n \sin(n\pi x/L)$. @sec:sep-series chỉ cách tìm chúng cho mọi phân bố lúc đầu.

Mỗi số hạng nhạt dần với tốc độ riêng, nên hình dạng của tổng thay đổi dù không mode nào đổi hình. @fig:sep-mix cho thanh nhôm bắt đầu với ba mode, có trọng số \qty{20}{K}, \qty{8}{K} và \qty{5}{K} cho các mode 1, 3 và 5. Sau \qty{5}{s} mode thứ năm còn một phần tư, và sau \qty{20}{s} nó đã mất. Sau một phút mode thứ ba giữ chưa tới nửa phần trăm trọng số, trong khi mode đầu vẫn giữ hơn một nửa. Như vậy một tổng các mode, dù bắt đầu thế nào, cũng kết thúc thành mode đầu của nó, trừ khi lúc đầu không có mode ấy.

::: figure fig:sep-mix {fig=f4-07-mix width=1 interactive=sep-modes}
Một phân bố là tổng các mode trên thanh nhôm của @ex:sep-aluminium. (a) Lúc đầu, với các trọng số \qty{20}{K}, \qty{8}{K} và \qty{5}{K} cho các mode 1, 3 và 5 (nét đứt). Phân bố sau \qty{5}{s} (màu nhấn), \qty{20}{s} và \qty{60}{s}. (b) Độ cao của mỗi mode sau \qty{5}{s}: \qty{18.95}{K}, \qty{4.93}{K} và \qty{1.31}{K}. Các mode ngắn tắt trước. Trong hình động, năm thanh trượt đặt trọng số của năm mode đầu, và một thanh trượt khác đặt thời gian từ \qty{0}{s} tới \qty{120}{s}.
:::

::: check chk:sep-modes
1. Chứng tỏ $T = e^{-\lambda t}\sin(2\pi x/L)$ là nghiệm của phương trình truyền nhiệt với $\lambda = 4\pi^2 D/L^2$. Nó luôn bằng không ở đâu?
2. Một thanh có $\tau_1 = \qty{60}{s}$. Mode thứ tư của nó cần bao lâu để giảm đi $e$ lần?
3. Một thanh cùng kim loại nhưng dài gấp đôi có hai đầu nhúng nước đá. Mode chậm nhất của nó chậm hơn bao nhiêu lần?
:::
