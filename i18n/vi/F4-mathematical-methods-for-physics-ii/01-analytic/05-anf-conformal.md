---
title: Ánh xạ bảo giác
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/05-anf-conformal.md
source_hash: "4a20c5d8"
translator: agent
reviewed_by: ""
---

@sec:anf-flows đã giải dòng chảy qua một đường tròn. Một góc, một tấm phẳng hay một cánh thì khó giải trực tiếp hơn. Mục này dùng các ánh xạ của @sec:anf-maps để chuyển một dòng chảy đã giải, hay một trường đã giải, từ một hình dạng sang một hình dạng khác.

## Chuyển phương trình Laplace sang mặt phẳng khác

Một ánh xạ giải tích với $f' \ne 0$ giữ nguyên góc giữa các đường cong (@sec:anf-derivative); một ánh xạ như thế là một *ánh xạ bảo giác*. Nó cũng chuyển hàm điều hòa thành hàm điều hòa. Cho $w = g(z)$ giải tích trong một miền của mặt phẳng $z$, và cho $\Phi(w)$ là một thế phức trong miền của mặt phẳng $w$ mà $g$ biến miền kia lên. Khi đó $\Phi(g(z))$ là một hàm của $z$ với đạo hàm $\Phi'(g(z))\,g'(z)$ theo quy tắc dây chuyền (math3:N2, math3:N5), nên nó giải tích, và phần thực của nó thỏa mãn phương trình Laplace trong mặt phẳng $z$ (@eq:anf-laplace). Một đường cong trên đó $\psi$ không đổi trong mặt phẳng $w$ đến từ một đường cong trên đó $\psi$ không đổi trong mặt phẳng $z$. Vậy thành biến thành thành, và vật dẫn biến thành vật dẫn.

Phương pháp khi đó là: tìm một ánh xạ $g$ đưa hình dạng bạn cần về một hình dạng mà bạn đã biết thế phức, chẳng hạn một nửa mặt phẳng, một dải hay phần ngoài một đường tròn. Thế của hình dạng của bạn là thế đã biết, lấy tại $g(z)$. Trường hay vận tốc của nó suy ra từ quy tắc dây chuyền, $\mathrm{d}\Phi/\mathrm{d}z = \Phi'(w)\,g'(z)$: tốc độ trong mặt phẳng $z$ là tốc độ trong mặt phẳng $w$ nhân với hệ số giãn $|g'(z)|$ của ánh xạ.

## Dòng chảy vào một góc

Ánh xạ $w = z^2$ nhân đôi các góc, nên nó mở góc phần tư $x > 0$, $y > 0$ thành nửa trên của mặt phẳng $w$: thành $x = 0$ đi tới nửa âm của trục $u$ và đáy $y = 0$ tới nửa dương. Trong nửa mặt phẳng, một dòng chảy đều dọc theo thành $v = 0$ có $\Phi = Aw$ với một hằng số thực $A$. Chuyển ngược lại,
$$ \Phi(z) = Az^2 , \qquad \psi = 2Axy , \qquad v_x - iv_y = 2Az . $$ {#eq:anf-corner}
Các đường dòng là các hypebol $xy = \text{const}$ của @fig:anf-opening, ảnh của các đường dòng thẳng của nửa mặt phẳng (@fig:anf-corner-map). Vận tốc là $v_x = 2Ax$, $v_y = -2Ay$: với $A > 0$, chất lỏng đi xuống dọc theo thành, rẽ và đi ra dọc theo đáy. Tốc độ $2A|z|$ giảm về không ở góc, nơi $g' = 0$ và ánh xạ không giữ góc: góc vuông của góc tường mở thành một góc bẹt. Một góc với số đo $\alpha$ bất kì được mở bằng $w = z^{\pi/\alpha}$, và dòng chảy $\Phi = Az^{\pi/\alpha}$ của nó có tốc độ $(\pi/\alpha)A\,s^{\pi/\alpha - 1}$ ở khoảng cách $s$ tới góc. Tốc độ tiến về không trong một góc với $\alpha < \pi$ và tăng không giới hạn tại một góc với $\alpha > \pi$, phía ngoài của một bậc (@exr:anf-outside-corner).

::: figure fig:anf-corner-map {fig=f4-01-corner-map width=1}
Dòng chảy vào góc như ảnh của một dòng chảy đều. (a) Nửa trên của mặt phẳng $w$ với các đường dòng thẳng $v = 1$ tới $6$ (màu mực) và các đường $u = -6$ tới $6$ (nét đứt), theo các bước $1$ và tính bằng $\mathrm{cm^2}$. (b) Ảnh của chúng trong góc phần tư qua ánh xạ ngược của $w = z^2$: các hypebol $2xy = v$ và $x^2 - y^2 = u$, tính bằng \unit{cm}. Chúng cắt nhau theo góc vuông ở mọi nơi trừ ở góc (chấm), như các đường của (a).
:::

::: example ex:anf-corner (Một dòng chảy vào góc)
Nước chảy vào một góc vuông như trong @eq:anf-corner. Trên thành, ở độ cao \qty{10}{cm}, nó đi xuống với \qty{2.0}{cm/s}. Tìm $A$, vận tốc tại $(3{,}0; 4{,}0)\,\unit{cm}$, và thời gian để một giọt trên đường dòng qua $(1{,}0; 10)\,\unit{cm}$ đi xuống từ độ cao \qty{10}{cm} tới \qty{1.0}{cm}.

*Ước lượng.* Tốc độ tỉ lệ với khoảng cách tới góc. Điểm $(3; 4)\,\unit{cm}$ cách góc \qty{5}{cm}, xa bằng một nửa điểm trên thành, nên tốc độ ở đó phải vào khoảng \qty{1}{cm/s}.

*Lời giải.* Trên thành $v_y = -2Ay$, nên $2A \times \qty{0.10}{m} = \qty{0.020}{m/s}$ và $A = \qty{0.10}{s^{-1}}$. Tại $z = 0{,}03 + 0{,}04i$ tính bằng mét, $v_x - iv_y = 2Az = 0{,}006 + 0{,}008i$ tính bằng \unit{m/s}: $\mathbf{v} = (0{,}60; -0{,}80)\,\unit{cm/s}$, với tốc độ \qty{1.00}{cm/s}. Dọc theo một đường dòng $\mathrm{d}y/\mathrm{d}t = -2Ay$, nên $y = y_0 e^{-2At}$, và giọt đi từ \qty{10}{cm} xuống \qty{1.0}{cm} trong $t = \ln 10/(2A) = \qty{11.5129}{s}$. Trong lúc đó $x = x_0 e^{2At}$ tăng từ \qty{1.0}{cm} lên \qty{10}{cm}.

*Kiểm tra.* Tích $xy$ giữ ở \qty{10}{cm^2}, nên giọt ở lại trên đường dòng $\psi = 2Axy$ của nó. Tốc độ tại $(3; 4)\,\unit{cm}$ khớp với ước lượng. Giọt không bao giờ tới được góc: mỗi lần hạ thêm một thừa số 10 lại mất thêm \qty{11.5}{s}.
:::

## Ánh xạ Joukowski

Thế phức của hình trụ, @eq:anf-cylinder, là $U$ nhân với ánh xạ
$$ w = z + \frac{a^2}{z} . $$ {#eq:anf-joukowski}
Nikolai Joukowski công bố ánh xạ này năm 1910 như một cách vẽ biên dạng của cánh [@joukowsky1910]. Trên đường tròn $z = ae^{i\theta}$ nó cho $w = 2a\cos\theta$: đường tròn đi lên đoạn $[-2a, 2a]$ của trục thực, chạy dọc theo đoạn một lần ở mặt trên và một lần ở mặt dưới. Một đường tròn $|z| = R$ với $R > a$ đi tới một elip với các bán trục $R + a^2/R$ và $R - a^2/R$. Phần ngoài của đường tròn $|z| = a$ phủ toàn bộ mặt phẳng $w$ trừ đoạn thẳng đó, mỗi điểm một lần. Vậy dòng chảy qua hình trụ là dòng chảy đều $Uw$ qua một tấm phẳng nằm dọc theo dòng, một dòng chảy mà tấm không làm xáo trộn.

Ánh xạ có $w' = 1 - a^2/z^2$, bằng không tại $z = \pm a$. Ở đó nó nhân đôi các góc, và một đường tròn đi qua $z = a$ tại một điểm trơn biến thành một đường cong có một mũi nhọn tại $w = 2a$. Một đường tròn có tâm hơi lệch sang trái và lên trên so với gốc, đi qua $z = a$ và bao quanh $z = -a$, biến thành một cánh: tròn ở phía trước, cong, nhọn ở phía sau (@fig:anf-joukowski). Lấy dòng chảy của @eq:anf-circulation, dời nó tới tâm của đường tròn đó, cho nó bán kính của đường tròn, và quay dòng chảy đi một góc; khi được chuyển bằng @eq:anf-joukowski, nó là dòng chảy qua cánh. Trong mọi lưu số, có một lưu số đặt điểm dừng phía sau đúng tại mũi nhọn, để chất lỏng rời mũi nhọn một cách trơn tru, như nó làm trong một dòng chảy thật. Lưu số đó xác định lực nâng $\rho U\Gamma$ của cánh.

::: figure fig:anf-joukowski {fig=f4-01-joukowski width=1 interactive=joukowski}
Ánh xạ $w = z + a^2/z$. (a) Ba đường tròn trong mặt phẳng $z$: $|z| = a$ (màu nhấn), $|z| = 1{,}25a$ (nét đứt), và đường tròn qua $a$ có tâm tại $(-0{,}1 + 0{,}1i)a$ (màu mực); các chấm là $\pm a$, nơi $w' = 0$. (b) Ảnh của chúng: đoạn thẳng từ $-2a$ tới $2a$ (màu nhấn), elip với các bán trục $2{,}05a$ và $0{,}45a$ (nét đứt), và một cánh với mép sau nhọn tại $2a$ (màu mực); các chấm là $\pm 2a$, ảnh của $\pm a$. Trong hình động, các thanh trượt đặt tâm của đường tròn, và ảnh chuyển từ một tấm phẳng thành một cung và một cánh.
:::

::: check chk:anf-conformal
1. Ánh xạ nào mở một góc $60^\circ$ thành một nửa mặt phẳng? Viết thế phức của dòng chảy vào góc đó.
2. Tìm ảnh của điểm $z = 2a$ qua @eq:anf-joukowski, và ảnh của $z = ia$.
3. Trong @ex:anf-corner, tìm tốc độ tại điểm $(0; 5{,}0)\,\unit{cm}$ của thành.
:::
