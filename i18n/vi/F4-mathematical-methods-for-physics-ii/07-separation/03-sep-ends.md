---
title: Đầu nóng và đầu cách nhiệt
source: content/F4-mathematical-methods-for-physics-ii/07-separation/03-sep-ends.md
source_hash: "d45d99af"
translator: agent
reviewed_by: ""
---

Thanh ở đầu chương không có đầu nào nhúng nước đá. Đầu dưới của nó ngâm trong nước ở \qty{70}{°C}, còn đầu trên được bọc xốp. Tổng các hàm sin bằng không ở hai đầu, nên tự nó không thể thoả mãn điều kiện nào trong hai điều kiện ấy. Có hai thay đổi giải quyết việc này. Một phần dừng lo cho các đầu ở nhiệt độ khác, và những mode khác lo cho các đầu không cho nhiệt đi qua.

## Hai đầu ở hai nhiệt độ

Nhúng đầu trái của thanh nhôm trong @ex:sep-aluminium vào nước đá và đầu phải vào nước sôi. Lúc đầu thanh ở nhiệt độ phòng, \qty{20}{°C}. Sau một thời gian dài nó đạt tới trạng thái dừng, với $\partial T/\partial t = 0$. Khi ấy phương trình truyền nhiệt cho $T'' = 0$, nên phân bố dừng là đường thẳng của Chương 6:
$$ T_\mathrm{s}(x) = T_0 + (T_L - T_0)\,\frac{x}{L} , $$
ở đây $T_\mathrm{s} = \qty{100}{°C}\times x/L$. Giờ viết nhiệt độ thành đường thẳng này cộng một phần còn lại, $T = T_\mathrm{s} + w$. Đường thẳng là nghiệm của phương trình truyền nhiệt và có đúng giá trị ở hai đầu. Vậy phần còn lại $w$ là nghiệm của phương trình truyền nhiệt với $w = 0$ ở hai đầu, và nó là tổng các mode sin của @sec:sep-modes:
$$ T(x, t) = T_\mathrm{s}(x) + \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\;e^{-\lambda_n t} . $$ {#eq:sep-steady-transient}
Cách tách thành **trạng thái dừng cộng phần quá độ** này dùng được mỗi khi hai đầu được giữ ở giá trị cố định. Các trọng số tính từ phần còn lại lúc đầu, $w(x, 0) = T(x, 0) - T_\mathrm{s}(x)$, bằng @eq:sep-coefficients.

Với thanh của ta, phần còn lại lúc đầu là $\qty{20}{°C} - \qty{100}{°C}\times x/L$. Các trọng số của nó là
$$ b_n = \frac{\qty{40}{K}}{n\pi}\bigl(1 - (-1)^n\bigr) + \frac{\qty{200}{K}}{n\pi}\,(-1)^n , $$
nên $b_1 = \qty{-38.197}{K}$, $b_2 = \qty{31.831}{K}$ và $b_3 = \qty{-12.732}{K}$. Điểm giữa chỉ \qty{20.0}{°C} sau \qty{10}{s}, \qty{30.0}{°C} sau một phút và \qty{48.5}{°C} sau năm phút (@fig:sep-steady). Cuối cùng chỉ còn mode đầu, nên điểm giữa cách \qty{50}{°C} chưa tới \qty{1}{K} khi $\qty{38.197}{K}\times e^{-t/\tau_1} = \qty{1}{K}$, tức là tại $t = \tau_1 \ln 38{,}197 = \qty{339}{s}$.

::: figure fig:sep-steady {fig=f4-07-steady width=1}
Thanh nhôm có một đầu ở \qty{0}{°C} và đầu kia ở \qty{100}{°C}, lúc đầu ở \qty{20}{°C}. (a) Nhiệt độ tại $t = 0$ (nét chấm), \qty{10}{s}, \qty{60}{s} (màu nhấn) và \qty{300}{s}, tiến dần tới đường thẳng dừng (nét đứt). (b) Phần quá độ $w = T - T_\mathrm{s}$ tại cùng các thời điểm. Nó bằng không ở hai đầu, và co lại thành mode đầu của nó.
:::

## Các đầu cách nhiệt

Điều gì thay đổi khi một đầu được bọc xốp? Xốp không cho nhiệt đi qua, và theo định luật Fourier, không có thông lượng nghĩa là không có độ dốc, nên $\partial T/\partial x = 0$ ở đó, như trong @sec:pde-conditions. Khi cả hai đầu cách nhiệt, hình dạng của một mode cần $X'(0) = X'(L) = 0$. Hàm sin không thoả điều kiện thứ nhất, nhưng hàm cosin thoả cả hai:
$$ X_n(x) = \cos\frac{n\pi x}{L} , \qquad \lambda_n = D\left(\frac{n\pi}{L}\right)^2 , \qquad n = 0, 1, 2, \dots $$ {#eq:sep-cosine}
Các tốc độ giống của các mode sin, nhưng giờ được phép có $n = 0$, và mode ấy là một hằng số với tốc độ bằng không (@fig:sep-cosine). Nó không bao giờ tắt, vì không có nhiệt nào rời thanh: nhiệt độ trung bình được giữ nguyên. Nghiệm là
$$ T(x, t) = a_0 + \sum_{n=1}^{\infty} a_n \cos\frac{n\pi x}{L}\;e^{-\lambda_n t} , $$
với $a_0$ là trung bình của trạng thái lúc đầu và $a_n = (2/L)\int_0^L f(x)\cos(n\pi x/L)\,\mathrm{d}x$, tìm được nhờ tính trực giao của các hàm cosin.

::: figure fig:sep-cosine {fig=f4-07-cosine width=1}
Các mode của một thanh có hai đầu cách nhiệt. (a) Các hình dạng $\cos(n\pi x/L)$ với $n = 0$, $1$ (màu nhấn), $2$ và $3$, hình nào cũng nằm ngang ở hai đầu, nơi không có nhiệt đi qua. (b) Lúc đầu nửa trái ở \qty{60}{°C} và nửa phải ở \qty{20}{°C} (nét đứt), cùng phân bố sau \qty{5}{s}, \qty{30}{s} (màu nhấn) và \qty{120}{s}. Nhiệt độ san bằng về giá trị trung bình, \qty{40}{°C}.
:::

::: example ex:sep-even (Một thanh cách nhiệt san bằng nhiệt độ)
Thanh nhôm của @ex:sep-aluminium có nửa trái ở \qty{60}{°C} và nửa phải ở \qty{20}{°C}. Sau đó nó được bọc xốp, kể cả hai đầu. Phải bao lâu thì cả hai đầu cách nhiệt độ cuối cùng chưa tới \qty{1}{K}?

*Ước lượng.* Lúc đầu hai đầu cách giá trị trung bình \qty{20}{K} và phải về gần chưa tới \qty{1}{K}. Đó là thừa số $20$, tức ba lần giảm đi $e$ lần, của một mode giảm đi $e$ lần sau khoảng \qty{90}{s}. Vậy cần chừng bốn hay năm phút.

*Lời giải.* Nhiệt độ cuối cùng là giá trị trung bình, $a_0 = \qty{40}{°C}$. Lúc đầu nửa trái ở $a_0 + \qty{20}{K}$ và nửa phải ở $a_0 - \qty{20}{K}$, nên
$$ a_n = \frac{2}{L}\left(\int_0^{L/2} - \int_{L/2}^{L}\right) \qty{20}{K}\,\cos\frac{n\pi x}{L}\,\mathrm{d}x = \frac{\qty{80}{K}}{n\pi}\,\sin\frac{n\pi}{2} . $$
Vậy $a_1 = \qty{25.465}{K}$, $a_2 = 0$ và $a_3 = \qty{-8.4883}{K}$. Mode thứ ba tắt nhanh gấp chín lần mode đầu, nên về cuối chỉ còn mode đầu. Tại $x = 0$ cosin bằng $1$, và điều kiện $\qty{25.465}{K}\times e^{-t/\tau_1} = \qty{1}{K}$ cho
$$ t = \tau_1 \ln 25.465 = \qty{93.145}{s}\times 3.2372 = \qty{301.5}{s} , $$
khoảng năm phút. Cùng lúc ấy đầu phải tăng lên tới \qty{39}{°C}.

*Kiểm tra.* Tại \qty{301.5}{s} mode thứ ba có thừa số $e^{-9 \times 3{,}2372} = 2\times10^{-13}$, nên bỏ nó đi là an toàn. Cosin đầu tắt với cùng tốc độ như sin đầu. Vậy một thanh cách nhiệt san bằng nhiệt độ nhanh đúng bằng một thanh nhúng nước đá nguội đi.
:::

## Mode chậm nhất

Giờ tới thanh ở đầu chương. Đầu dưới của nó, tại $x = 0$, giữ ở \qty{70}{°C}, còn đầu trên, tại $x = L$, cách nhiệt. Trạng thái dừng là cả thanh ở \qty{70}{°C}, một đường thẳng không dốc, thoả cả hai điều kiện. Phần còn lại $w = T - \qty{70}{°C}$ lúc đầu bằng \qty{-50}{K} trên khắp thanh, và nó cần các mode có $X(0) = 0$ và $X'(L) = 0$. Hàm $\sin\kappa x$ thoả điều kiện thứ nhất, còn điều kiện thứ hai đòi $\cos\kappa L = 0$, nên
$$ \kappa_n = \frac{(2n - 1)\pi}{2L} , \qquad b_n = -\frac{4 \times \qty{50}{K}}{(2n - 1)\pi} , \qquad \tau_n = \frac{1}{D\kappa_n^2} . $$ {#eq:sep-quarter}
Mode đầu là một phần tư sóng trên thanh, nên nó dài nhất trong mọi mode đã gặp. Thời gian của nó là
$$ \tau_1 = \frac{4L^2}{\pi^2 D} = \qty{372.58}{s} , $$
gấp bốn lần của một thanh có hai đầu nhúng nước đá. Đỉnh cách nhiệt đóng vai một tấm gương, nên thanh giống một nửa của thanh dài gấp đôi có hai đầu ở \qty{70}{°C}.

Mode thứ hai nhanh gấp chín lần, với \qty{41.4}{s}, và sau ba phút nó còn giữ \qty{1.3}{\%} trọng số. Từ đó trở đi, các khoảng cách $\qty{70}{°C} - T$ ở bốn cảm biến giữ đúng tỉ lệ của mode đầu, $\sin(\kappa_1 x) = 0{,}383$, $0{,}707$, $0{,}924$ và $1$. Mỗi khoảng cách giảm đi $e$ lần sau mỗi \qty{6.2}{min}, đúng như ở đầu chương. Trên thang logarit, bốn khoảng cách thành bốn đường thẳng song song (@fig:sep-quarter). Độ dốc của chúng cho $1/\tau_1$, và từ đó cho hệ số khuếch tán của kim loại. Bài thực hành của chương này đo nó theo cách ấy.

Đỉnh thanh cách nước chưa tới \qty{1}{K} khi $(\qty{200}{K}/\pi)\,e^{-t/\tau_1} = \qty{1}{K}$, tức là
$$ t = \tau_1 \ln 63.662 = \qty{1547.5}{s} = \qty{25.8}{min} . $$
Đó là câu trả lời cho câu hỏi ở đầu chương. Thanh quên lúc đầu của nó vì mọi mode trừ mode đầu đều mất sau vài phút, và mode đầu quyết định thời gian. Một thanh thật cũng mất nhiệt qua lớp xốp, nên đỉnh của nó dừng lại dưới \qty{70}{°C}, thấp hơn chừng \qty{15}{K} trong bài thực hành ở @sec:sep-rod-lab. Bài thực hành cũng khớp cả phần mất mát này.

::: figure fig:sep-quarter {fig=f4-07-quarter width=1}
Thanh của @fig:sep-opening, với đầu dưới ở \qty{70}{°C} và đỉnh cách nhiệt. (a) Nhiệt độ dọc thanh tại $t = 0$ (nét đứt), \qty{1}{min}, \qty{3}{min}, \qty{6}{min} (màu nhấn), \qty{12}{min} và \qty{24}{min}. Phân bố nào cũng nằm ngang ở đỉnh. (b) Khoảng cách $\qty{70}{°C} - T$ ở bốn cảm biến trên thang logarit. Sau vài phút bốn đường song song, với độ dốc $-1/\tau_1$ và $\tau_1 = \qty{372.58}{s}$.
:::

::: check chk:sep-ends
1. Một thanh có một đầu ở \qty{10}{°C} và đầu kia ở \qty{30}{°C}. Phân bố dừng của nó là gì, và phần quá độ thoả điều kiện nào ở hai đầu?
2. Một thanh có hai đầu cách nhiệt, lúc đầu ở \qty{30}{°C} trên một phần tư thứ nhất và \qty{10}{°C} ở phần còn lại. Nó đạt tới nhiệt độ nào?
3. Thanh nào ổn định nhanh hơn: thanh có hai đầu giữ ở giá trị cố định, hay cùng thanh ấy với một đầu cách nhiệt? Nhanh hơn bao nhiêu lần?
:::
