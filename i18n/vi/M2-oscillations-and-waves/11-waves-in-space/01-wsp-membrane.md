---
title: Màng
source: content/M2-oscillations-and-waves/11-waves-in-space/01-wsp-membrane.md
source_hash: "9eea43d9"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy ấn đầu ngón tay vào giữa một mặt trống. Mặt trống lõm xuống một chút, rồi bật phẳng trở lại khi bạn buông tay. [Mặt trống]{.idx key="trống!mặt"}, vỏ của một [bong bóng xà phòng]{.idx key="màng xà phòng"} và tấm bạt nhún đều như vậy. Mỗi thứ là một tấm mỏng được kéo căng. Một **màng** là một tấm như thế: nó mỏng đến mức độ cứng không đáng kể, và khi bị đẩy ra khỏi mặt phẳng của mình, nó trở lại chỉ nhờ lực căng. Có thể coi màng là sợi dây của Chương 6 có thêm một chiều. Mục này viết phương trình sóng của màng, giải nó cho một hình chữ nhật, và tìm hình dạng các mode của nó.

## Các lực tác dụng lên một mảnh màng {#sec:wsp-membrane-forces}

Đặt màng đứng yên trong mặt phẳng $xy$. Khi màng chuyển động, điểm vốn ở $(x, y)$ dịch lên một khoảng nhỏ $z(x, y, t)$, vuông góc với mặt phẳng. Ta gọi độ dịch chuyển là $z$ chứ không phải $y$, vì bây giờ $y$ là một tọa độ. Hai đại lượng mô tả màng. Khối lượng trên một đơn vị diện tích $\sigma$, tính bằng kg/m², cho biết màng nặng hay nhẹ. Lực căng trên một đơn vị chiều dài $S$, tính bằng N/m, cho biết màng bị kéo mạnh hay yếu. Ở đây $S$ là một lực căng trên một đơn vị chiều dài, không phải hệ quy chiếu $S$ của Tập M1. Để thấy $S$ nghĩa là gì, hãy cắt màng dọc theo một đoạn thẳng ngắn có độ dài $\ell$. Hai bên vết cắt kéo nhau bằng lực $S\ell$, dọc theo màng và vuông góc với vết cắt. Ta coi $S$ như nhau tại mọi điểm và theo mọi hướng, như với một mặt trống được kéo đều khắp xung quanh. Ta cũng coi các độ dốc $\partial z/\partial x$ và $\partial z/\partial y$ là nhỏ, để chuyển động không làm thay đổi $S$.

@fig:wsp-membrane-patch (a) cho thấy một mảnh nhỏ của màng với các cạnh $\mathrm{d}x$ và $\mathrm{d}y$. Phần màng xung quanh kéo bốn mép của nó: mỗi mép dài $\mathrm{d}y$ chịu lực $S\,\mathrm{d}y$, và mỗi mép dài $\mathrm{d}x$ chịu lực $S\,\mathrm{d}x$. Mỗi lực nằm dọc theo màng. Khi màng phẳng, bốn lực nằm trong mặt phẳng và triệt tiêu nhau. Khi màng cong, chúng nghiêng đi, và các thành phần thẳng đứng của chúng không còn triệt tiêu nhau.

::: figure fig:wsp-membrane-patch {fig=m2-11-membrane-patch width=1}
Các lực tác dụng lên một mảnh nhỏ của một màng. (a) Mỗi mép bị kéo ra ngoài dọc theo màng, với một lực bằng $S$ nhân độ dài của mép. Mảnh màng cong như một vòm, nên cả bốn lực kéo đều nghiêng xuống. (b) Một lát cắt qua mảnh màng tại một $y$ cố định. Hãy nhìn hai thành phần thẳng đứng vẽ nét đứt: chúng khác nhau vì độ dốc tại $x + \mathrm{d}x$ khác độ dốc tại $x$.
:::

::: derivation der:wsp-membrane-equation (Phương trình sóng của một màng)
Xét mảnh màng từ $x$ tới $x + \mathrm{d}x$ và từ $y$ tới $y + \mathrm{d}y$. Khối lượng của nó là $\sigma\,\mathrm{d}x\,\mathrm{d}y$. Trước hết hãy nhìn mép tại $x + \mathrm{d}x$, như trên @fig:wsp-membrane-patch (b). Lực kéo $S\,\mathrm{d}y$ lên nó hướng dọc theo màng, với độ dốc $\partial z/\partial x$. Với một độ dốc nhỏ, sin và tang của góc bằng nhau, nên thành phần thẳng đứng của lực kéo là $S\,\mathrm{d}y\,\partial z/\partial x$, lấy tại $x + \mathrm{d}x$. Trên mép tại $x$ lực kéo hướng theo chiều ngược lại, nên thành phần thẳng đứng của nó là $-S\,\mathrm{d}y\,\partial z/\partial x$, lấy tại $x$. Tổng của chúng là
$$ S\,\mathrm{d}y\left[\frac{\partial z}{\partial x}(x + \mathrm{d}x) - \frac{\partial z}{\partial x}(x)\right] = S\,\frac{\partial^2 z}{\partial x^2}\,\mathrm{d}x\,\mathrm{d}y. $$
Biểu thức trong ngoặc là độ biến thiên của độ dốc qua mảnh màng, bằng đạo hàm của độ dốc nhân $\mathrm{d}x$. Theo cách tương tự, các mép tại $y$ và $y + \mathrm{d}y$ cho $S\,(\partial^2 z/\partial y^2)\,\mathrm{d}x\,\mathrm{d}y$. Các thành phần nằm ngang của các lực kéo triệt tiêu nhau, vì côsin của một góc nhỏ bằng 1 tới bậc nhất. Do đó màng không chuyển động sang ngang. Định luật 2 Newton cho chuyển động thẳng đứng của mảnh màng là
$$ \sigma\,\mathrm{d}x\,\mathrm{d}y\,\frac{\partial^2 z}{\partial t^2} = S\left(\frac{\partial^2 z}{\partial x^2} + \frac{\partial^2 z}{\partial y^2}\right)\mathrm{d}x\,\mathrm{d}y. $$
Chia cho $\mathrm{d}x\,\mathrm{d}y$:
$$ \sigma\,\frac{\partial^2 z}{\partial t^2} = S\,\nabla^2 z, \qquad \nabla^2 z = \frac{\partial^2 z}{\partial x^2} + \frac{\partial^2 z}{\partial y^2}. $$ {#eq:wsp-membrane}
:::

Kí hiệu $\nabla^2$, đọc là "nabla bình phương", là [toán tử Laplace]{.idx}: tổng các đạo hàm bậc hai theo mọi hướng của không gian. @eq:wsp-membrane có cùng dạng với phương trình sóng của một sợi dây, $\mu\,\partial^2 y/\partial t^2 = F_\mathrm{T}\,\partial^2 y/\partial x^2$. Khối lượng trên một đơn vị diện tích thay cho khối lượng trên một đơn vị chiều dài, lực căng trên một đơn vị chiều dài thay cho lực căng, và toán tử Laplace thay cho đạo hàm bậc hai. Vì vậy ta dự đoán có các sóng với tốc độ
$$ v = \sqrt{\frac{S}{\sigma}}. $$ {#eq:wsp-membrane-speed}
Hãy kiểm tra điều đó với một sóng truyền theo một hướng bất kì trong mặt phẳng, $z = A\cos(k_x x + k_y y - \omega t)$. Mỗi lần lấy đạo hàm theo $x$ lại đưa ra một thừa số $k_x$, nên $\partial^2 z/\partial x^2 = -k_x^2 z$, và tương tự $\partial^2 z/\partial y^2 = -k_y^2 z$ và $\partial^2 z/\partial t^2 = -\omega^2 z$. Khi đó @eq:wsp-membrane cho $\sigma\omega^2 = S(k_x^2 + k_y^2)$, hay $\omega = v\sqrt{k_x^2 + k_y^2}$. Số sóng là $k = \sqrt{k_x^2 + k_y^2}$, nên $\omega = vk$, như trên một sợi dây. Một sóng trên màng có tốc độ $v$ theo mọi hướng.

Một mặt trống bằng chất dẻo [Mylar]{.idx} dày $\qty{0.25}{mm}$ có $\sigma \approx \qty{0.35}{kg/m^2}$. Khi được kéo với $S = \qty{2000}{N/m}$, nó truyền sóng với tốc độ khoảng $\qty{76}{m/s}$. Mô hình bỏ qua ba điều. Một tấm thật có độ cứng nhất định, và điều này quan trọng với một tấm kim loại: một tấm kim loại không phải là một màng, và các [tấm Chladni]{.idx} của @fig:wsp-opening tuân theo một phương trình khác. Không khí ở hai bên chuyển động cùng màng và làm tăng khối lượng của nó. Và một độ dịch chuyển lớn làm màng giãn ra và làm thay đổi $S$.

## Màng hình chữ nhật {#sec:wsp-rect}

Căng một màng trên một khung hình chữ nhật có các cạnh $L_x$ và $L_y$, và dán các mép của nó vào khung. Các mép không thể chuyển động, nên $z = 0$ trên các đường $x = 0$, $x = L_x$, $y = 0$ và $y = L_y$. Ta tìm các mode: những chuyển động trong đó mọi điểm dao động theo $\cos\omega t$ với cùng một $\omega$, như sóng dừng trên một sợi dây ở Chương 8.

::: derivation der:wsp-rect-modes (Các mode của một màng hình chữ nhật)
Thử một hình dạng là tích của một hàm của $x$ và một hàm của $y$:
$$ z = X(x)\,Y(y)\cos\omega t. $$
Thay nó vào @eq:wsp-membrane. Đạo hàm theo thời gian cho $-\omega^2$, nên
$$ -\sigma\omega^2 XY = S\,(X''Y + XY''), $$
trong đó $X''$ là $\mathrm{d}^2X/\mathrm{d}x^2$ và $Y''$ là $\mathrm{d}^2Y/\mathrm{d}y^2$. Chia cho $S\,XY$ và dùng $v^2 = S/\sigma$:
$$ \frac{X''}{X} + \frac{Y''}{Y} = -\frac{\omega^2}{v^2}. $$
Số hạng thứ nhất chỉ phụ thuộc vào $x$ và số hạng thứ hai chỉ phụ thuộc vào $y$. Thay đổi $x$ và giữ $y$ cố định: số hạng thứ hai và vế phải không đổi, nên số hạng thứ nhất cũng không thể thay đổi. Vậy $X''/X$ là một hằng số, và $Y''/Y$ cũng vậy. Gọi chúng là $-k_x^2$ và $-k_y^2$:
$$ X'' = -k_x^2 X, \qquad Y'' = -k_y^2 Y, \qquad k_x^2 + k_y^2 = \frac{\omega^2}{v^2}. $$
Phương trình thứ nhất là phương trình của một sợi dây. Với $X(0) = 0$, nghiệm của nó là $X = \sin k_x x$. (Một hằng số dương thay cho $-k_x^2$ cho một hàm tăng, không thể bằng không ở cả hai đầu.) Điều kiện $X(L_x) = 0$ đòi hỏi $k_x L_x = m\pi$ với $m = 1, 2, 3, \dots$, và tương tự $k_y L_y = n\pi$ với $n = 1, 2, 3, \dots$. Các mode là
$$ z_{mn} = A\sin\frac{m\pi x}{L_x}\,\sin\frac{n\pi y}{L_y}\,\cos\omega_{mn} t, \qquad \omega_{mn} = v\pi\sqrt{\left(\frac{m}{L_x}\right)^2 + \left(\frac{n}{L_y}\right)^2}. $$ {#eq:wsp-rect-modes}
:::

::: lean der:wsp-rect-modes
Lean kiểm tra rằng mỗi mode của @eq:wsp-rect-modes là nghiệm của @eq:wsp-membrane, và nó bằng không trên bốn cạnh $x = 0$, $x = L_x$, $y = 0$ và $y = L_y$. Nó giả thiết $\sigma \ne 0$, $v^2 = S/\sigma$, $L_x \ne 0$ và $L_y \ne 0$, và kết quả đúng với mọi số tự nhiên $m$ và $n$ và mọi $A$ thực. Lean không kiểm tra phép tách biến, nên nó không chỉ ra rằng không có mode nào khác.
:::

Bước này được gọi là [phương pháp tách biến]{.idx key="tách biến"}. Nó biến một phương trình hai biến thành hai phương trình, mỗi phương trình một biến, và mỗi phương trình là phương trình của một sợi dây mà ta đã biết. Math 3.0 trình bày phương pháp này một cách tổng quát (math3:N9). Tần số của các mode là $f_{mn} = \omega_{mn}/(2\pi)$:
$$ f_{mn} = \frac{v}{2}\sqrt{\left(\frac{m}{L_x}\right)^2 + \left(\frac{n}{L_y}\right)^2}. $$ {#eq:wsp-rect-frequencies}
Mode thấp nhất là (1, 1): cả màng chuyển động lên xuống cùng nhau. Tần số của nó tăng khi một trong hai cạnh ngắn đi, như cao độ của một sợi dây tăng khi dây ngắn đi.

Mỗi mode có những đường trên màng hoàn toàn không chuyển động. Một **đường nút** là một đường trên màng đang dao động mà vẫn đứng yên. Trong mode $(m, n)$, $\sin(m\pi x/L_x)$ bằng không trên $m - 1$ đường $x = L_x/m, 2L_x/m, \dots$ bên trong khung, và $\sin(n\pi y/L_y)$ bằng không trên $n - 1$ đường song song với trục $x$. Vậy mode $(m, n)$ có $m - 1$ đường nút song song với trục $y$ và $n - 1$ đường nút song song với trục $x$. Chúng chia màng thành $mn$ ô. Các ô cạnh nhau chuyển động theo chiều ngược nhau, như các bụng cạnh nhau của một sợi dây. @fig:wsp-rect-modes cho thấy bốn mode thấp nhất của một hình chữ nhật, và @fig:wsp-membrane-modes cho thấy hai mode trong không gian.

::: figure fig:wsp-rect-modes {fig=m2-11-rect-modes width=1}
Bốn mode thấp nhất của một màng $\qty{0.40}{m}$ nhân $\qty{0.30}{m}$ có mép cố định, nhìn từ trên xuống, với các giá trị của @ex:wsp-rect-frequencies. Phần màu đỏ đi lên trong khi phần màu xám đi xuống; nửa chu kì sau chúng đổi chỗ. Các đường màu đỏ là các đường nút. Hãy nhìn các con số: chỉ có (2, 2) là bội nguyên của (1, 1).
:::

::: figure fig:wsp-membrane-modes {fig=m2-11-membrane-modes width=1 interactive=wsp-membrane-modes}
Hai mode trong không gian tại lúc độ dịch chuyển lớn nhất, vẽ lớn hơn nhiều so với một cái trống thật. (a) Mode (2, 1) của hình chữ nhật trên @fig:wsp-rect-modes. (b) Mode (1, 1) của một màng tròn, mà Mục 11.2 sẽ tìm. Trên trang web, bạn chọn $m$ và $n$ cho một hình chữ nhật hoặc một hình tròn, và một thanh trượt thời gian đưa màng qua một chu kì của mode đó.
:::

::: example ex:wsp-rect-frequencies (Các mode của một trống hình chữ nhật)
Một màng có $\sigma = \qty{0.35}{kg/m^2}$ được căng với $S = \qty{2000}{N/m}$ trên một khung $L_x = \qty{0.40}{m}$ nhân $L_y = \qty{0.30}{m}$. Tìm tần số của các mode (1, 1), (2, 1), (1, 2) và (2, 2), và so sánh chúng với tần số thấp nhất.

*Lời giải.* Tốc độ sóng là
$$ v = \sqrt{S/\sigma} = \qty{75.6}{m/s}. $$
Theo @eq:wsp-rect-frequencies,
$$ f_{11} = \frac{v}{2}\sqrt{(1/L_x)^2 + (1/L_y)^2} = \qty{157}{Hz}, \qquad f_{21} = \frac{v}{2}\sqrt{(2/L_x)^2 + (1/L_y)^2} = \qty{227}{Hz}, $$
$$ f_{12} = \frac{v}{2}\sqrt{(1/L_x)^2 + (2/L_y)^2} = \qty{269}{Hz}, \qquad f_{22} = \frac{v}{2}\sqrt{(2/L_x)^2 + (2/L_y)^2} = \qty{315}{Hz}. $$
Tỉ số so với mode thấp nhất là $f_{21}/f_{11} = 1{,}442$, $f_{12}/f_{11} = 1{,}709$ và $f_{22}/f_{11} = 2{,}000$.

*Kiểm tra.* Nhân đôi cả $m$ lẫn $n$ thì căn bậc hai tăng gấp đôi, nên $f_{22} = 2f_{11}$ đúng tuyệt đối, với mọi hình chữ nhật. Các mode (2, 1) và (1, 2) rơi vào giữa $f_{11}$ và $2f_{11}$ ở những tỉ số không phải số nguyên, và mode tiếp theo, (3, 1) ở $\qty{310}{Hz}$, nằm ngay dưới $f_{22}$. Các mode $(km, kn)$ luôn là họa âm của $(m, n)$, nhưng chúng lẫn giữa nhiều mode không phải họa âm.
:::

## Hình vuông và các mode suy biến của nó {#sec:wsp-square}

Cho khung là một hình vuông, $L_x = L_y = L$. Khi đó @eq:wsp-rect-frequencies trở thành $f_{mn} = (v/2L)\sqrt{m^2 + n^2}$, và các mode (2, 1) và (1, 2) có cùng tần số, $(v/2L)\sqrt{5}$. Hai hay nhiều mode có cùng một tần số được gọi là [suy biến]{.idx key="mode!suy biến"}. Điều này xảy ra với mọi cặp $(m, n)$ và $(n, m)$ với $m \ne n$.

Các mode suy biến cho ta một điều mới. @eq:wsp-membrane là tuyến tính, nên tổng của hai nghiệm là một nghiệm. Nếu hai nghiệm là hai mode có cùng $\omega$, cả hai dao động theo $\cos\omega t$, và tổng của chúng cũng dao động theo $\cos\omega t$. Vậy mọi tổ hợp $a\,z_{21} + b\,z_{12}$ cũng là một mode của hình vuông, có cùng tần số, và nó có các đường nút riêng. Lấy $a = b$ và dùng $\sin 2u = 2\sin u\cos u$ (với hình vuông là $0 < x, y < 1$, theo đơn vị $L$):
$$ \sin 2\pi x\,\sin\pi y + \sin\pi x\,\sin 2\pi y = 2\sin\pi x\,\sin\pi y\,(\cos\pi x + \cos\pi y). $$
Bên trong hình vuông các sin khác không, nên tổng chỉ bằng không tại nơi $\cos\pi x = -\cos\pi y$, tức là trên đường chéo $x + y = 1$. Với $a = -b$ thừa số là $\cos\pi x - \cos\pi y$, và đường nút là đường chéo kia, $x = y$. @fig:wsp-square-degenerate cho thấy bốn hình. Mỗi hình là một mode ở cùng tần số đó.

::: figure fig:wsp-square-degenerate {fig=m2-11-square-degenerate width=1}
Một màng hình vuông ở tần số $(v/2L)\sqrt{5}$. (a) và (b) Các mode (2, 1) và (1, 2). (c) và (d) Tổng và hiệu của chúng, cũng là các mode ở cùng tần số. Hãy nhìn cách đường nút xoay từ một đường đi qua giữa thành một đường chéo.
:::

Vậy các đường nút của một hình vuông ở một tần số suy biến không do tần số quyết định. Cách đánh vào màng, và mọi sai lệch nhỏ của khung hay của lực căng, quyết định tổ hợp, và do đó quyết định hình nút. Đây là lí do các hình Chladni của một tấm vuông trên @fig:wsp-opening có những đường chéo và những đường cong, chứ không chỉ có những đường song song với các cạnh. Một hình vuông thậm chí có thể có ba mode ở cùng một tần số: $1^2 + 7^2 = 5^2 + 5^2 = 50$, nên (1, 7), (7, 1) và (5, 5) đều có tần số $(v/2L)\sqrt{50}$.

::: check chk:wsp-membrane
1. Chứng tỏ rằng $\sqrt{S/\sigma}$ có đơn vị của một tốc độ.
2. Một người làm trống tăng gấp đôi lực căng trên một đơn vị chiều dài của một màng. Mọi tần số của nó thay đổi bao nhiêu lần?
3. Một màng có $L_x = 2L_y$. Mode nào có cùng tần số với mode (2, 2)?
4. Mode (3, 2) của một hình chữ nhật có bao nhiêu đường nút bên trong khung, và theo những hướng nào?
:::
