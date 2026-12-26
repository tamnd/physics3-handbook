---
title: Quả cầu
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/05-bsl-spherical.md
source_hash: "a80d699e"
translator: agent
reviewed_by: ""
---

Cầm một quả bóng rổ trên tay và gõ nhẹ vào nó bằng một thanh kim loại. Thay cho tiếng thịch trầm đục khi bóng nảy, nó kêu "keng", và tiếng ngân kéo dài một giây hoặc hơn. Tiếng ngân ấy là không khí bên trong quả bóng. Nó nghe như không khí trong một cái chai. Các nốt của nó do không điểm của một họ hàm mới định ra, họ hàng gần của $J_n$.

## Phương trình theo bán kính trong quả cầu

Âm thanh trong không khí lặng tuân theo phương trình sóng cho áp suất, $p_{tt} = c^2\nabla^2p$. Một mode có tần số $\omega$ thỏa phương trình Helmholtz $\nabla^2p + k^2p = 0$, với $k = \omega/c$. Trong quả cầu, dùng toán tử Laplace của @eq:lgd-laplacian. Thử một tích $p = R(r)\,Y_\ell^m(\theta, \varphi)$ gồm một phần theo bán kính và một hàm điều hòa cầu của @eq:lgd-ylm. Phần theo góc diễn ra như với thế ở Chương 9, và nó cho $\ell(\ell + 1)$. Phần còn lại là phương trình theo bán kính
$$ R'' + \frac{2}{r}R' + \left(k^2 - \frac{\ell(\ell + 1)}{r^2}\right)R = 0 . $$ {#eq:bsl-spherical-radial}
Nó khác @eq:bsl-radial ở đúng một chỗ: số hạng $2/r$ đứng trước $R'$. Thừa số ấy đến từ diện tích mặt cầu, vốn tăng theo $r^2$, trong khi chu vi đường tròn tăng theo $r$.

Bắt đầu với $\ell = 0$, các mode trông như nhau theo mọi hướng. Đặt $R = u/r$. Khi đó $R'' + (2/r)R' = u''/r$, và phương trình trở thành $u'' + k^2u = 0$. Vậy $u = \sin kr$ hoặc $\cos kr$. Chỉ nghiệm sin giữ $R$ hữu hạn ở tâm, và
$$ R = \frac{\sin kr}{kr} . $$
Cùng mẹo ấy dùng được với mọi $\ell$, chỉ đổi thừa số. Đặt $R = v/\sqrt{kr}$ và $x = kr$. Một phép tính ngắn đưa @eq:bsl-spherical-radial về phương trình Bessel cấp $\ell + \tfrac{1}{2}$, vì $\ell(\ell + 1) + \tfrac{1}{4} = (\ell + \tfrac{1}{2})^2$. Nghiệm hữu hạn ở tâm là hàm Bessel cầu
$$ j_\ell(x) = \sqrt{\frac{\pi}{2x}}\,J_{\ell + 1/2}(x) , \qquad j_0(x) = \frac{\sin x}{x} , \qquad j_1(x) = \frac{\sin x}{x^2} - \frac{\cos x}{x} . $$ {#eq:bsl-spherical}
Giá trị của $j_0$ khớp với $J_{1/2}$ của @sec:bsl-functions. Mỗi hàm tiếp theo suy ra từ hàm trước nhờ $j_{\ell+1} = (\ell/x)\,j_\ell - j_\ell'$. Vậy tất cả đều là sin và cosin chia cho lũy thừa của $x$, không cần cộng một chuỗi mới nào (@fig:bsl-spherical).

::: figure fig:bsl-spherical {fig=f4-10-spherical width=1}
Các hàm Bessel cầu $j_0$ (màu nhấn), $j_1$ và $j_2$ (nét mảnh hơn), từ $x = 0$ tới $15$, cùng các đường $\pm 1/x$ (nét đứt), độ cao mà mọi hàm đều tiến dần tới khi ra xa. Hàm $j_0$ bắt đầu từ $1$ và có các không điểm tại $\pi$, $2\pi$, $3\pi$ và $4\pi$ (chấm). Các hàm kia bắt đầu từ $0$, và hàm sau giữ giá trị nhỏ gần tâm lâu hơn hàm trước.
:::

Xa tâm, số hạng có lũy thừa của $x$ thấp nhất ở mẫu số là số hạng lớn nhất, và
$$ j_\ell(x) \approx \frac{1}{x}\,\sin\left(x - \frac{\ell\pi}{2}\right) , \qquad x \gg 1 . $$
Độ cao giảm theo $1/x$, nhanh hơn $1/\sqrt{x}$ của @eq:bsl-large. Lí do giống như trên mặt ao. Một sóng lan ra từ tâm trải năng lượng của nó trên một mặt cầu diện tích $4\pi r^2$, nên bình phương độ cao giảm theo $1/r^2$.

## Không khí trong quả bóng

Vỏ bóng đủ cứng nên không khí sát vỏ không thể đi ra hay đi vào. Nó chỉ có thể trượt dọc theo vỏ. Định luật Newton cho một khối khí nhỏ là $\rho\,\partial v/\partial t = -\partial p/\partial r$, với $v$ là tốc độ hướng ra ngoài của khối khí. Vậy $v = 0$ ở vỏ nghĩa là $\partial p/\partial r = 0$ tại đó. Với quả bóng có bán kính trong $a$, các mode là
$$ p = j_\ell\!\left(\frac{z_{\ell,k}\,r}{a}\right)Y_\ell^m(\theta, \varphi) , \qquad j_\ell'(z_{\ell,k}) = 0 , \qquad f_{\ell,k} = \frac{z_{\ell,k}\,c}{2\pi a} . $$ {#eq:bsl-ball}
Tần số không phụ thuộc $m$. Có $2\ell + 1$ mode cùng $\ell$ và $k$, và chúng chỉ khác nhau ở hướng xoay. Hình áp suất của chúng là các hàm điều hòa cầu của Chương 9, kéo dài ra tới vỏ.

Với $\ell = 0$, điều kiện là $j_0' = (x\cos x - \sin x)/x^2 = 0$, tức $\tan x = x$. Nghiệm đầu tiên sau $0$ là $4{,}4934$. Bản thân nghiệm $0$ là một áp suất không đổi, như nhau ở mọi nơi, chứ không phải một mode. Các không điểm đầu tiên của $j_\ell'$, xếp theo độ lớn, là
$$ z_{1,1} = 2.0816 , \qquad z_{2,1} = 3.3421 , \qquad z_{0,1} = 4.4934 , \qquad z_{3,1} = 4.5141 , \qquad z_{4,1} = 5.6467 . $$
Mode thấp nhất không phải mode trông như nhau theo mọi hướng. Nó có $\ell = 1$: không khí dồn qua dồn lại giữa hai bên quả bóng. Áp suất tăng ở bên này khi giảm ở bên kia, và một mặt phẳng qua tâm luôn ở áp suất trung bình (@fig:bsl-ball-modes). Mode có $\ell = 0$ thì thở: không khí dồn vào tâm rồi tỏa ra. Tần số của nó gấp $4{,}4934/2{,}0816 = 2{,}16$ lần, hơn một quãng tám.

::: figure fig:bsl-ball-modes {fig=f4-10-ball-modes width=1}
Áp suất trên một lát cắt qua quả cầu không khí, cho ba mode của @eq:bsl-ball tại một thời điểm. Vùng trên áp suất trung bình tô màu nhấn, vùng dưới tô xám, và các mặt có áp suất trung bình vẽ nét mảnh. (a) $\ell = 1$, $z = 2{,}0816$: không khí dồn từ trên xuống dưới, và mặt phẳng qua tâm giữ áp suất trung bình. (b) $\ell = 2$, $z = 3{,}3421$: hai mặt nón chia quả cầu thành ba phần. (c) $\ell = 0$, $z = 4{,}4934$: quả cầu thở, với một mặt cầu áp suất trung bình tại $0{,}699\,a$.
:::

Mặt cầu áp suất trung bình của mode thở nằm ở nơi $j_0$ bằng không, tại $z_{0,1}r/a = \pi$. Tức là $r = (\pi/4{,}4934)\,a = 0{,}699\,a$.

::: example ex:bsl-basketball (Tiếng ngân của quả bóng rổ)
Bóng rổ được làm với chu vi từ 29,5 tới 30 inch, nên bán kính ngoài của nó là \qty{12.0}{cm}. Vỏ bóng dày khoảng \qty{0.4}{cm}. Lấy tốc độ âm bên trong là \qty{343}{m/s}. Tìm ba tần số thấp nhất của không khí trong quả bóng, và so sánh chúng với các giá trị đo \qty{963}{Hz}, \qty{1565}{Hz} và \qty{2111}{Hz} [@russell2010].

*Ước lượng.* Không khí dồn qua một đường kính dài khoảng \qty{23}{cm}. Nếu đường kính chứa nửa bước sóng, như trong một ống kín hai đầu, bước sóng sẽ là \qty{46}{cm} và tần số là $343/0{,}46 \approx \qty{750}{Hz}$. Quả bóng không phải cái ống, nên phép tính này chỉ cho cỡ: từ vài trăm héc tới khoảng một kilôhéc.

*Lời giải.* Bán kính trong là $a = 12{,}0 - 0{,}4 = \qty{11.6}{cm}$. Theo @eq:bsl-ball, $c/(2\pi a) = 343/(2\pi\times 0{,}116) = \qty{470.6}{Hz}$. Nhân với các không điểm, ba tần số thấp nhất là
$$ f_{1,1} = \qty{980}{Hz} , \qquad f_{2,1} = \qty{1573}{Hz} , \qquad f_{0,1} = \qty{2115}{Hz} . $$
Chúng cao hơn các giá trị đo lần lượt \qty{1.8}{\%}, \qty{0.5}{\%} và \qty{0.2}{\%}.

*Kiểm tra.* Không khí trong bóng được bơm tới khoảng một lần rưỡi áp suất bên ngoài. Điều đó không làm $c$ thay đổi. Với khí lí tưởng, $c = \sqrt{\gamma RT/M}$ phụ thuộc nhiệt độ, không phụ thuộc áp suất. Một nhà thi đấu ở \qty{10}{°C} thay vì \qty{20}{°C} sẽ hạ mọi tần số đi \qty{1.7}{\%}.
:::

Tiếng ngân đo được có hơn năm mươi đỉnh dưới \qty{12}{kHz}. Hai mươi bốn đỉnh thấp nhất, được liệt kê trong bài báo, đều khớp @eq:bsl-ball trong khoảng \qty{2}{\%} (@fig:bsl-basketball). Nhiều đỉnh cao hơn đi thành từng nhóm sát nhau, mỗi nhóm hai tới bốn đỉnh. Một quả cầu hoàn hảo sẽ cho $2\ell + 1$ mode của cùng một $\ell$ chung một tần số. Quả bóng thật hơi méo, nên các mode tách xa nhau tới vài chục héc [@russell2010]. Các đỉnh rộng trong khoảng từ \qty{400}{Hz} tới \qty{600}{Hz} là của chính vỏ cao su. Ở mode thấp nhất của vỏ, quả bóng dài ra và thon lại, rồi lùn xuống và bè ra.

::: figure fig:bsl-basketball {fig=f4-10-basketball width=1}
Tiếng ngân của một quả bóng rổ có bán kính trong \qty{11.6}{cm}. Mười tần số thấp nhất của @eq:bsl-ball (vòng tròn rỗng) so với các đỉnh đo được (chấm màu nhấn), mỗi cái ghi kèm $(\ell, k)$ của nó. Nơi đỉnh đo được là một nhóm sát nhau, chấm được vẽ ở giữa nhóm. Hai hàng khớp nhau trong khoảng \qty{2}{\%} ở mọi chỗ; các mode thở $(0, 1)$ và $(0, 2)$ là những đỉnh đơn [@russell2010].
:::

## Sóng loại khác trong quả cầu

Cùng phương trình ấy đúng cho mọi loại sóng trong quả cầu, chỉ khác điều kiện ở vỏ. Có sóng phải triệt tiêu ở vỏ, như sóng của một hạt bị nhốt trong quả cầu rỗng trong cơ học lượng tử. Khi đó điều kiện là $j_\ell(ka) = 0$. Mode thấp nhất có $\ell = 0$ và $ka = \pi$, còn mode kế tiếp có $\ell = 1$ và $ka = 4{,}4934$. Năng lượng tỉ lệ với $k^2$, nên năng lượng của mode kế tiếp gấp $(4{,}4934/\pi)^2 = 2{,}05$ lần. Q2 gặp lại các hàm này trong nguyên tử và trong hạt nhân.

::: check chk:bsl-spherical
1. Chứng tỏ rằng $R = \sin kr/(kr)$ thỏa @eq:bsl-spherical-radial với $\ell = 0$. Vì sao $\cos kr/(kr)$ không được phép trong quả cầu?
2. Tìm $j_1$ từ $j_0$ bằng quy tắc $j_{\ell+1} = (\ell/x)\,j_\ell - j_\ell'$.
3. Một quả cầu không khí có bán kính \qty{5.0}{cm}. Tìm tần số thấp nhất của nó với tốc độ âm \qty{343}{m/s}. Trong mode ấy, không khí chuyển động theo hướng nào?
:::
