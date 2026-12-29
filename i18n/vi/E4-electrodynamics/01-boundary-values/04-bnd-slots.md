---
title: Trường trong hộp, khe và ống
source: content/E4-electrodynamics/01-boundary-values/04-bnd-slots.md
source_hash: "f486d3c2"
translator: agent
reviewed_by: ""
---

Một hộp kim loại che chắn hoàn toàn phần bên trong nó, theo @sec:bnd-uniqueness. Hộp thật có đường ghép, khe thông gió và lỗ luồn dây. Điện trường lọt vào qua những chỗ đó được bao xa? Câu trả lời đến từ phương pháp tách biến, mà F4 đã dùng cho một tấm nóng (@sec:sep-plate). Cũng các tổng của hàm sin và hàm mũ tắt dần ấy cho biết hộp chứa bao nhiêu điện trường khi một thành được đặt ở một điện áp, và điện trường tắt nhanh thế nào trong một khe hay một ống.

## Hộp có một mặt nóng

Một hộp kín có các cạnh $a$, $b$ và $c$, các thành cách điện với nhau dọc theo các cạnh. Mặt $z = c$ được giữ ở thế $V_0$, năm mặt còn lại nối đất. Thử $V = X(x)Y(y)Z(z)$ trong phương trình Laplace. Mỗi thừa số phải thoả mãn phương trình riêng của nó, $X'' = -\alpha^2X$, $Y'' = -\beta^2Y$ và $Z'' = (\alpha^2 + \beta^2)Z$, như ở F4 (@eq:sep-plate) với thêm một chiều. Các thành tại $x = 0, a$ và $y = 0, b$ buộc $X = \sin(n\pi x/a)$ và $Y = \sin(m\pi y/b)$, còn thành $z = 0$ buộc $Z = \sinh(\gamma_{nm}z)$, với $\gamma_{nm} = \pi\sqrt{n^2/a^2 + m^2/b^2}$. Tổng bằng $V_0$ trên mặt nóng là
$$ V = \sum_{n,m\ \text{lẻ}} \frac{16V_0}{\pi^2nm}\,\sin\frac{n\pi x}{a}\,\sin\frac{m\pi y}{b}\,\frac{\sinh\gamma_{nm}z}{\sinh\gamma_{nm}c} , $$ {#eq:bnd-box}
trong đó các hệ số là hệ số của chuỗi Fourier kép của một hằng số trên hình chữ nhật, @exr:bnd-box-coefficients. Theo @thm:bnd-first, đó là thế trong hộp.

Mỗi số hạng có tốc độ tắt riêng. Xa mặt nóng, $\sinh\gamma z/\sinh\gamma c$ giảm như $e^{-\gamma(c - z)}$, và các số hạng bậc cao giảm nhanh hơn. Vì vậy ở sâu trong hộp chỉ còn lại số hạng đầu. Với hình lập phương cạnh $a$, sau một cạnh số hạng đầu chỉ còn $e^{-\sqrt{2}\pi} = 0{,}012$ giá trị ban đầu. Tại tâm hình lập phương, số hạng đầu cho $0{,}1738\,V_0$, còn tổng đầy đủ cho $V_0/6$, đúng như @ex:bnd-cube đã tìm ra mà không cần chuỗi nào (@fig:bnd-box). Gần mặt nóng thì cần nhiều số hạng, vì thế nhảy từ $V_0$ xuống không ở các mép của mặt đó.

::: figure fig:bnd-box {fig=e4-01-box width=1}
Hình lập phương cạnh $a$ với mặt $z = a$ ở thế $V_0$ và các mặt khác nối đất. (a) Các đường đẳng thế từ $0{,}1$ đến $0{,}9\,V_0$ trong lát cắt $y = a/2$, tính từ @eq:bnd-box. (b) Thế trên trục của hình lập phương theo $z/a$, tính từ tổng đầy đủ (màu mực) và từ số hạng đầu của nó (nét đứt). Tại tâm, tổng cho $V_0/6$ và số hạng đầu cho $0{,}1738\,V_0$ (chấm); gần mặt nóng, số hạng đầu sai lệch nhiều.
:::

## Một khe

Giờ xét một khe dài rộng $w$ khoét vào một tấm dày nối đất, hai thành khe tại $x = 0$ và $x = w$, độ sâu theo trục $z$. Một điện trường bên ngoài chạm tới miệng khe, $z = 0$. Bên trong, phương trình Laplace với $V = 0$ trên cả hai thành cho các số hạng $\sin(n\pi x/w)\,e^{\pm n\pi z/w}$. Một điện trường lớn dần theo độ sâu thì không có nguồn, nên chỉ các số hạng tắt dần được phép:
$$ V = \sum_{n=1}^{\infty} A_n\,\sin\frac{n\pi x}{w}\,e^{-n\pi z/w} . $$ {#eq:bnd-slot}
Các hệ số phụ thuộc vào điện trường ở miệng khe, nhưng tốc độ tắt thì không. Vào sâu một chút, chỉ còn lại số hạng đầu, và điện trường tắt như $e^{-\pi z/w}$, cứ vào sâu thêm một bề rộng thì nhân với $e^{-\pi} = 0{,}043$. Để điện trường còn một phần nghìn cần độ sâu $\ln 1000/\pi = 2{,}2$ bề rộng. Khe hẹp che chắn tốt hơn khe rộng, vì hai thành ở gần nhau hơn và tốc độ tắt tăng như $1/w$.

Nếu miệng khe được giữ ở cùng một thế $V_0$, như khi khe hướng về một điện cực lớn, thì tổng có dạng đóng
$$ V = \frac{2V_0}{\pi}\arctan\frac{\sin(\pi x/w)}{\sinh(\pi z/w)} , $$
mà @exr:bnd-slot-closed kiểm tra. @fig:bnd-leak (a) vẽ nó.

## Ống và lỗ trên màn chắn

Một lỗ tròn trên thành dày là một ống ngắn. Trong một ống nối đất bán kính $a$ dọc theo trục $z$, phép tách biến trong toạ độ trụ cho các số hạng $J_m(js/a)\,e^{-jz/a}\cos m\phi$, trong đó $J_m$ là hàm Bessel của F4 (@sec:bsl-functions) và $j$ là một nghiệm của nó, để $V = 0$ trên thành $s = a$ (@tbl:bsl-zeros). Số hạng tắt chậm nhất ứng với nghiệm thứ nhất của $J_0$, $j_{01} = 2{,}405$. Điện trường ngang qua ống đi vào qua số hạng $m = 1$, có $j_{11} = 3{,}832$ và tắt nhanh hơn. Vậy trong ống, điện trường giảm ít nhất như
$$ E \propto e^{-2.405\,z/a} . $$ {#eq:bnd-pipe}
Một ống đường kính $2a$ dập tắt điện trường nhanh hơn một khe rộng $2a$, vì $2{,}405/a$ lớn hơn $\pi/(2a)$: thành ống bao quanh điện trường từ mọi phía (@fig:bnd-leak (b)).

::: figure fig:bnd-leak {fig=e4-01-leak width=1 interactive=bnd-leak}
Điện trường tắt dần trong một lỗ mở. (a) Một khe rộng $w$ trên một tấm nối đất, miệng khe ở thế $V_0$: các đường đẳng thế từ $0{,}1$ đến $0{,}9\,V_0$, tính từ dạng đóng của tổng @eq:bnd-slot. (b) Điện trường trên đường trục giữa theo độ sâu $z$ tính bằng milimét, trên thang lôgarit, cho một khe rộng \qty{10}{mm} (nét đứt) và một ống đường kính \qty{10}{mm} (màu mực, độ dốc $2{,}405/a$; đường mảnh, số hạng $m = 1$ với độ dốc $3{,}832/a$). Mức $10^{-3}$ đạt được ở \qty{22}{mm} trong khe và ở \qty{14}{mm} trong ống (chấm). Trong hình động, thanh trượt đặt bề rộng; các đường đẳng thế và hai độ sâu thay đổi theo.
:::

::: example ex:bnd-vent (Lỗ thông gió trên hộp kim loại)
Một hộp kim loại có một lỗ tròn đường kính \qty{1.0}{cm} để thông gió. Nếu thành hộp là một tấm dày \qty{1}{mm}, ở độ sâu \qty{1}{mm} trong lỗ còn lại bao nhiêu phần điện trường tĩnh ở miệng lỗ? Lỗ phải dài bao nhiêu, dưới dạng một ống, để điện trường giảm còn một phần nghìn?

*Ước lượng.* Điện trường tắt trên một độ dài cỡ bán kính, \qty{5}{mm}. Một milimét chỉ là một phần nhỏ của độ dài đó, nên phần lớn điện trường lọt qua.

*Lời giải.* Với $a = \qty{5.0}{mm}$, @eq:bnd-pipe cho $e^{-2.405 \times 1/5} = 0{,}62$ ở \qty{1}{mm}. Để điện trường chỉ còn $10^{-3}$, ống cần $z = a\ln 1000/2{,}405 = \qty{14.4}{mm}$.

*Kiểm tra.* Một khe rộng \qty{1.0}{cm} còn giữ $e^{-\pi \times 1/10} = 0{,}73$ ở \qty{1}{mm} và cần \qty{22}{mm}, dài hơn ống, đúng như phải thế. Điện trường ngang qua lỗ dùng số hạng $m = 1$ và chỉ cần \qty{9.0}{mm}.
:::

Vậy một lỗ trên tấm mỏng không che chắn được ở gần lỗ. Điện trường của nó lan vào hộp giống điện trường của một lưỡng cực nhỏ cỡ cái lỗ, và tắt đi trong vài lần đường kính lỗ. Một lỗ thông gió cần che chắn được làm thành một bó ống, mỗi ống dài gấp vài lần bề rộng. Một tấm tổ ong gồm các ô rộng \qty{3}{mm} và dài \qty{10}{mm} chỉ để lại khoảng $e^{-2.405 \times 10/1.5} = e^{-16} \approx 10^{-7}$ điện trường tĩnh.

Điều này cũng đúng cho điện trường biến thiên theo thời gian, miễn là bước sóng dài hơn lỗ nhiều. Trong ống, phương trình sóng thêm vào một số hạng $k^2 = (2\pi/\lambda)^2$, và tốc độ tắt trở thành $\sqrt{(j/a)^2 - k^2}$, vẫn là số thực khi bước sóng dài. Cửa lò vi sóng có các lỗ vài milimét trên một tấm kim loại, còn sóng bên trong có $\lambda = \qty{12}{cm}$. Với các sóng đó, các lỗ gần như là những lỗ mở tĩnh, và điện trường tắt trong một bề rộng lỗ. Khi bước sóng đủ ngắn, tốc độ tắt trở thành số ảo và sóng chạy dọc theo ống. Đó là ngưỡng cắt của ống dẫn sóng. Với sóng, các nghiệm của $J_m'$ cũng tham gia cùng các nghiệm của $J_m$, và Chương 7 bắt đầu từ đó.

::: check chk:bnd-slots
1. Trong @eq:bnd-box, số hạng nào mang thế ở sâu trong một hộp dài, xa mặt nóng?
2. Một khe được làm hẹp đi một nửa. Độ sâu cần cho một mức che chắn đã cho thay đổi bao nhiêu lần?
3. Một ống và một khe có cùng độ mở, rộng \qty{4}{mm}. Ở độ sâu \qty{4}{mm}, cái nào che chắn tốt hơn, và tốt hơn bao nhiêu lần?
:::
