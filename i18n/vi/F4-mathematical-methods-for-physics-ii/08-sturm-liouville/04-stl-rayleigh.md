---
title: Thương Rayleigh
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/04-stl-rayleigh.md
source_hash: "6a32ddbc"
translator: agent
reviewed_by: ""
---

Nhiều khi ta chỉ cần tần số thấp nhất, và muốn có nó mà không phải dùng chuỗi. Lord Rayleigh tìm ra cách lấy tần số ấy từ một dạng đoán trước, và phép đoán không cần tốt. Phần này cho thấy vì sao đáp số chỉ có thể ra quá cao, và một phép đoán thô đến gần tới mức nào.

## Thương

Nhân @eq:stl-form với $X$ rồi lấy tích phân trên khoảng. Lấy tích phân từng phần số hạng đầu:
$$ \int_a^b \bigl(pX'\bigr)'X\,\mathrm{d}x = \Bigl[p\,X X'\Bigr]_a^b - \int_a^b p\,X'^2\,\mathrm{d}x . $$
Biểu thức trong ngoặc triệt tiêu ở đầu bị giữ, ở đầu tự do và nơi $p = 0$, như trong @sec:stl-eigen. Phần còn lại giải được theo $\lambda$:
$$ \lambda = \frac{\int_a^b \bigl(p\,X'^2 + q\,X^2\bigr)\,\mathrm{d}x}{\int_a^b w\,X^2\,\mathrm{d}x} . $$
Với sợi dây, tử số là $F_\mathrm{T}\int X'^2\,\mathrm{d}x$, bằng hai lần thế năng giãn lớn nhất của mode, còn mẫu số là $\int\mu X^2\,\mathrm{d}x$, bằng hai lần động năng lớn nhất của nó chia cho $\omega^2$. Thương nói rằng hai năng lượng ấy bằng nhau. Nó cũng cho thấy $\lambda > 0$ mỗi khi $q \ge 0$, trừ khi $X$ là hằng số, nên mọi sợi dây và sợi xích đều lắc với tần số thực.

Giờ thay $X$ bằng một dạng $Y$ bất kì:
$$ R[Y] = \frac{\int_a^b \bigl(p\,Y'^2 + q\,Y^2\bigr)\,\mathrm{d}x}{\int_a^b w\,Y^2\,\mathrm{d}x} \;\ge\; \lambda_1 . $$ {#eq:stl-rayleigh}
Dạng $Y$ phải triệt tiêu ở mọi đầu bị giữ, nhưng không cần thoả điều kiện của đầu tự do. Số $R[Y]$ là thương Rayleigh, và nó không bao giờ nhỏ hơn giá trị riêng thấp nhất $\lambda_1$. Để thấy vì sao, khai triển $Y = \sum b_n X_n$ như trong @sec:stl-expansion. Lấy tích phân từng phần một lần nữa, các số hạng chéo mất đi theo @eq:stl-orthogonality, và
$$ R[Y] = \frac{\sum_n \lambda_n\,b_n^2 N_n}{\sum_n b_n^2 N_n} . $$
Đây là trung bình của các giá trị riêng, mỗi giá trị được tính với trọng số dương $b_n^2 N_n$, nên nó không thể nằm dưới giá trị nhỏ nhất. Nó bằng $\lambda_1$ chỉ khi $Y$ chính là mode thứ nhất. Dùng một dạng thử theo cách này là **ước lượng bằng thương Rayleigh**: tần số thấp nhất mà nó cho là một cận trên.

Ước lượng tốt hơn dạng thử. Đặt $Y = X_1 + \varepsilon\,\eta$, trong đó $\eta$ gồm các mode cao. Khi đó trọng số của các mode cao trong phép lấy trung bình có bậc $\varepsilon^2$, và sai số của $R$ cũng vậy. Giảm một nửa độ sai lệch của dạng thử thì thương đến gần hơn bốn lần.

::: example ex:stl-rayleigh-chain (Một cận cho sợi xích treo)
Dùng dạng thử thẳng $Y = 1 - x/L$ trong @eq:stl-rayleigh cho một sợi xích dài \qty{80}{cm}, rồi so với @ex:stl-chain.

*Ước lượng.* Đường thẳng có giá trị đúng ở cả hai đầu nhưng bỏ qua độ cong của mode thứ nhất. Cận tìm được sẽ cao hơn vài phần trăm.

*Lời giải.* Với sợi xích $p = x$, $q = 0$ và $w = 1$. Với $u = x/L$,
$$ R = \frac{\int_0^L x\,(1/L)^2\,\mathrm{d}x}{\int_0^L (1 - x/L)^2\,\mathrm{d}x} = \frac{1}{L}\,\frac{\int_0^1 u\,\mathrm{d}u}{\int_0^1 (1 - u)^2\,\mathrm{d}u} = \frac{1}{L}\,\frac{1/2}{1/3} = \frac{1.5}{L} . $$
Vậy $\lambda_1 L \le 1{,}5$, so với giá trị đúng $1{,}4458$, thấp hơn \qty{3.7}{\percent}. Tần số tỉ lệ với căn bậc hai, $f = \sqrt{g R}/(2\pi) = \qty{0.6826}{Hz}$, cao hơn \qty{1.9}{\percent} so với giá trị đúng \qty{0.6701}{Hz}.

*Kiểm tra.* Một sợi xích thẳng lắc như một khối là một thanh cứng treo ở một đầu. Định luật con lắc của nó, $\omega^2 = mg(L/2)/(mL^2/3) = 3g/(2L)$, cho cùng $1{,}5/L$, và chu kì \qty{1.4650}{s} so với \qty{1.4922}{s} của sợi xích. Thanh cứng lắc nhanh hơn vì nó bị buộc theo một dạng không phải dạng tự do.
:::

## Dạng thử tốt hơn

Một dạng thử có chứa một số tự do thì có thể chỉnh được. Lấy $Y = (1 - u)(1 + a u)$, vẫn bằng không ở móc với mọi $a$. Khi $a = 0$ đó là đường thẳng, khi $a = -1$ đó là $(1 - u)^2$, và khi $a = 1$ đó là $1 - u^2$. Thương là tỉ số của hai đa thức bậc hai theo $a$. Giá trị nhỏ nhất là $1{,}44603$ tại $a = -0{,}39$, chỉ cao hơn $1{,}44580$ có \qty{0.016}{\percent} (@fig:stl-rayleigh). Dạng ấy lệch khỏi mode thứ nhất nhiều nhất $0{,}007$ độ lệch ở đầu dưới, so với $0{,}10$ của đường thẳng.

::: figure fig:stl-rayleigh {fig=f4-08-rayleigh width=1 interactive=stl-rayleigh}
Thương Rayleigh của sợi xích treo với các dạng thử $Y = (1 - u)(1 + a u)$, trong đó $u = x/L$. (a) Mode thứ nhất (màu nhấn) và các dạng thử với $a = 0$ (nét đứt) và $a = 1$ (nét chấm), độ cao hướng lên trên trang. (b) Thương $RL$ theo $a$, không bao giờ xuống dưới $\lambda_1 L = 1{,}4458$ (đường nét đứt) và đến gần nhất, $1{,}44603$, tại $a = -0{,}39$. Trong hình động, thanh trượt đặt $a$ từ $-1$ tới $2$, và ô số liệu cho $RL$ cùng tần số của một sợi xích dài \qty{80}{cm}.
:::

Dạng thử $1 - u^2$ là một lời cảnh báo. Nó cong sai chiều: phẳng ở đầu dưới và dốc ở móc, trong khi mode thứ nhất dốc ở đầu dưới và phẳng gần móc. Thương của dạng này là $1{,}875$, cao hơn \qty{30}{\percent}. Một dạng thử tốt đi theo vật lí: sợi xích cong nhiều nhất nơi lực căng nhỏ nhất, gần đầu dưới.

Cùng ý tưởng ấy cho tần số của một con lắc. @fig:stl-pendulum so sánh ba vật dài \qty{80}{cm}: một quả nặng trên sợi chỉ nhẹ, một thanh cứng và sợi xích. Quả nặng, với toàn bộ khối lượng ở đầu xa, có chu kì \qty{1.794}{s}. Thanh và sợi xích mang khối lượng gần móc hơn, nên chúng lắc nhanh hơn, và thanh là cận Rayleigh của sợi xích.

::: figure fig:stl-pendulum {fig=f4-08-pendulum width=1}
Ba vật dài \qty{80}{cm} lắc từ một cái móc. (a) Dạng của chúng ở cuối một lần lắc: quả nặng trên sợi chỉ nhẹ và thanh cứng (nét đứt), cả hai đều thẳng, và sợi xích theo mode thứ nhất (màu nhấn), cong nhiều nhất gần đầu dưới. (b) Chu kì của chúng: \qty{1.794}{s} với quả nặng, \qty{1.465}{s} với thanh và \qty{1.492}{s} với sợi xích. Thanh là dạng thử thẳng của @ex:stl-rayleigh-chain, nên chu kì của nó là cận dưới của chu kì sợi xích.
:::

::: check chk:stl-rayleigh
1. Một dạng thử cho sợi xích dài \qty{80}{cm} cho \qty{0.66}{Hz}. Điều gì đã sai?
2. Dạng thử cho sợi xích có buộc phải có độ dốc bằng không ở đầu dưới không? Có buộc phải bằng không ở móc không?
3. Dạng thử nào cho thương thấp hơn với sợi xích, $(1 - u)^2$ hay $1 - u^2$, và vì sao?
:::
