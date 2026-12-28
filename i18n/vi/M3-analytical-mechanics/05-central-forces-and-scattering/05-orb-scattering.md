---
title: Góc lệch
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/05-orb-scattering.md
source_hash: "88e02b8d"
translator: agent:m1ch12
reviewed_by: ""
---

Cho tới giờ vật vẫn ở gần tâm. Bây giờ nó đi vào từ xa, đi qua tâm một lần rồi lại đi ra xa. Năng lượng của nó dương và quỹ đạo của nó hở. Câu hỏi không còn là hình dạng của một quỹ đạo khép kín, mà là góc mà vật bị lệch đi. Mục này tìm góc đó cho mọi lực xuyên tâm, và tính nó cụ thể cho một quả cầu cứng và cho lực đẩy giữa hai điện tích.

## Tham số va chạm và góc tán xạ

Ở xa tâm, lực nhỏ không đáng kể, và vật chuyển động trên một đường thẳng với tốc độ $v_\infty$. Hai số xác định đường đi của nó. Khoảng cách từ tâm tới đường thẳng mà vật đi vào là [[impact-parameter]] $b$. Góc giữa hướng vật đi vào và hướng vật đi ra là [[scattering-angle]] $\Theta$ (@fig:orb-deflection a). M1 đã dùng cả hai cho hai đĩa cứng (@sec:collisions-in-2d). Ở đây chúng mô tả chuyển động tương đối của hai vật, nên $\Theta$ là góc trong [[centre-of-mass-frame]], góc mà M1 viết là $\theta'$.

Hai số này xác định hai hằng số của chuyển động. Ở xa $U = 0$, nên

$$ E = \tfrac12\mu v_\infty^2 , \qquad \ell = \mu v_\infty b . $$ {#eq:orb-far-constants}

Mômen động lượng bằng động lượng $\mu v_\infty$ nhân với khoảng cách từ tâm tới đường thẳng của nó. Một vật đi vào dọc theo một đường thẳng qua tâm có $\ell = 0$ và chuyển động trên chính đường thẳng đó.

::: figure fig:orb-deflection {fig=m3-05-deflection width=1}
(a) Một vật đi vào với tham số va chạm $b$, quay đầu ở khoảng cách nhỏ nhất $r_\mathrm{min}$ và đi ra với góc tán xạ $\Theta$. Đường đi đối xứng qua đường thẳng nối tâm với điểm gần. Từ xa tới điểm gần, bán kính quay một góc $\phi_0$, và $\Theta = 180^\circ - 2\phi_0$. (b) Các đường đi nảy ra khỏi một quả cầu cứng bán kính $a$. Góc tới bằng góc phản xạ, nên $b = a\cos(\Theta/2)$.
:::

## Tích phân cho góc

Góc mà bán kính quay được là phép cầu phương @eq:orb-quadrature. Thế các hằng số @eq:orb-far-constants vào đó. Biểu thức dưới căn trở thành $(2/\mu)(E - U_\mathrm{eff}) = v_\infty^2\,(1 - b^2/r^2 - U/E)$, và $\ell/\mu = v_\infty b$, nên tốc độ $v_\infty$ triệt tiêu. Từ xa tới điểm gần, bán kính quay một góc

$$ \phi_0 = \int_{r_\mathrm{min}}^\infty\frac{b\,\mathrm{d}r}{r^2\sqrt{1 - b^2/r^2 - U(r)/E}} , \qquad \Theta = \pi - 2\phi_0 . $$ {#eq:orb-deflection}

Khoảng cách nhỏ nhất $r_\mathrm{min}$ là điểm quay lui, nơi căn thức bằng không:

$$ 1 - \frac{b^2}{r_\mathrm{min}^2} - \frac{U(r_\mathrm{min})}{E} = 0 . $$ {#eq:orb-rmin}

Nửa sau của đường đi là nửa đầu chạy ngược thời gian rồi lấy đối xứng qua đường thẳng đi qua điểm gần. Vậy trên đường ra, bán kính lại quay thêm $\phi_0$, tổng cộng $2\phi_0$, và vật đi ra lệch $\pi - 2\phi_0$ so với hướng nó đi vào.

Ba điều suy ra từ @eq:orb-deflection trước khi tính bất kì tích phân nào. Góc phụ thuộc vào $b$ và $E$, không bao giờ phụ thuộc vào khối lượng: khối lượng chỉ có mặt qua $E$. Góc chỉ phụ thuộc vào lực qua tỉ số $U/E$. Vậy một lực mạnh gấp đôi làm một vật có năng lượng gấp đôi lệch đi cùng một góc. Và một vật hoàn toàn không chịu lực có $U = 0$ và $\phi_0 = \arcsin 1 = \pi/2$, nên $\Theta = 0$, đúng như phải thế.

Với một lực hút, $U < 0$, bán kính có thể quay hơn $\pi/2$, và $\Theta$ ra âm. Khi đó vật đi ra ở phía bên kia của tâm. Máy đếm chỉ thấy độ lớn của góc, nên nó ghi $|\Theta|$.

## Quả cầu cứng

Bia đơn giản nhất là một quả cầu cứng bán kính $a$: $U = 0$ khi $r > a$, và không vật nào vào được bên trong. Một vật có $b > a$ đi trượt qua và tiếp tục đi thẳng. Một vật có $b < a$ nảy lại ở $r_\mathrm{min} = a$. Bên ngoài quả cầu $U = 0$, và với $x = b/r$, tích phân @eq:orb-deflection là

$$ \phi_0 = \int_0^{b/a}\frac{\mathrm{d}x}{\sqrt{1 - x^2}} = \arcsin\frac{b}{a} , \qquad b = a\cos\frac{\Theta}{2} . $$ {#eq:orb-hard-sphere}

Đây là định luật của các đĩa cứng ở M1 (@eq:hard-disc-angle), giờ cho mọi $b$ trong ba chiều. Một vật va trực diện, $b = 0$, bật thẳng trở lại. Một vật sượt qua quả cầu, $b \to a$, hầu như không bị lệch. Ở giữa hai trường hợp đó, góc tới bằng góc phản xạ tại điểm tiếp xúc (@fig:orb-deflection b).

## Lực đẩy giữa hai điện tích

Hai điện tích cùng dấu $q_1$ và $q_2$ đẩy nhau với thế năng $U = k/r$, trong đó $k = q_1q_2/(4\pi\varepsilon_0) > 0$. Tỉ số $U/E$ trong @eq:orb-deflection bằng $d/r$, với

$$ d = \frac{k}{E} , $$ {#eq:orb-d}

là khoảng cách mà tại đó một vật bắn thẳng vào tâm dừng lại và quay trở lại. Đặt $u = 1/r$. Căn thức là $\sqrt{1 - du - b^2u^2}$, và phép đưa về bình phương đủ biến tích phân thành một hàm arcsin (@exr:orb-coulomb-integral). Kết quả là

$$ \tan\frac{\Theta}{2} = \frac{d}{2b} , \qquad b = \frac{k}{2E}\cot\frac{\Theta}{2} . $$ {#eq:orb-coulomb-angle}

Một vật bắn tới với tham số va chạm $b = d/2$ bị lệch $90^\circ$. Một vật có $b \gg d$ bị lệch một góc nhỏ $d/b$. Với một lực hút, $k < 0$, công thức vẫn đúng với $|k|$, và vật vòng qua tâm sang phía bên kia.

Khoảng cách nhỏ nhất suy ra từ @eq:orb-rmin, một phương trình bậc hai theo $r_\mathrm{min}$: $r_\mathrm{min}^2 - d\,r_\mathrm{min} - b^2 = 0$. Cùng với @eq:orb-coulomb-angle, nghiệm của nó là

$$ r_\mathrm{min} = \frac{d}{2}\left(1 + \frac{1}{\sin(\Theta/2)}\right) . $$ {#eq:orb-rmin-coulomb}

Một vật bị bật thẳng trở lại, $\Theta = 180^\circ$, tới gần tâm đến khoảng cách $d$. Một vật bị lệch $90^\circ$ tới gần đến $(1 + \sqrt2)\,d/2 = 1{,}21\,d$. Đường đi là một hypebol, một [[conic-orbit]] có tâm lực ở tiêu điểm phía ngoài (@exr:orb-hyperbola).

::: example ex:orb-closest (Hạt alpha tới gần vàng đến mức nào?)
*Bài toán.* Một hạt alpha có động năng \qty{7.7}{MeV} bay tới một hạt nhân vàng đứng yên. Các khối lượng là \qty{4.0026}{u} và \qty{196.97}{u}, các điện tích là $2e$ và $79e$, và $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$. Tìm $d$, tham số va chạm ứng với góc $90^\circ$, và khi đó hạt alpha tới gần đến đâu.

*Lời giải.* Năng lượng trong @eq:orb-deflection là năng lượng của chuyển động tương đối, $E = \tfrac12\mu v_\infty^2$. Hạt alpha có $\tfrac12 m_1v_\infty^2 = \qty{7.7}{MeV}$, nên $E = (\mu/m_1)(\qty{7.7}{MeV}) = (m_2/M)(\qty{7.7}{MeV}) = 0{,}98008 \times \qty{7.7}{MeV} = \qty{7.547}{MeV}$. Khi đó

$$ d = \frac{2\times79\times\qty{1.440}{MeV.fm}}{\qty{7.547}{MeV}} = \qty{30.15}{fm} . $$

Hạt alpha bị lệch $90^\circ$ khi $b = d/2 = \qty{15.07}{fm}$, và nó tới cách tâm hạt nhân $r_\mathrm{min} = 1{,}207\,d = \qty{36.4}{fm}$.

*Kiểm tra.* Một hạt nhân bị giữ cố định sẽ cho $d = \qty{29.55}{fm}$, nhỏ hơn hai phần trăm, vì khi đó toàn bộ \qty{7.7}{MeV} nằm trong chuyển động tương đối. Các phép đo kích thước hạt nhân cho bán kính của vàng vào khoảng \qty{7}{fm}. Ngay cả hạt alpha bị bật thẳng trở lại cũng còn cách xa bằng bốn lần bán kính đó. Vậy với mọi $b$, lực tác dụng lên nó là lực đẩy giữa hai điện tích điểm.
:::

::: figure fig:orb-coulomb {fig=m3-05-coulomb interactive=orb-rutherford width=0.8}
Đường đi của các hạt alpha \qty{7.7}{MeV} khi qua một hạt nhân vàng, trong hệ quy chiếu khối tâm, theo @eq:orb-coulomb-angle. Các tham số va chạm là 5, 10, 15, 25, 40 và 70 fm. Đường đi ở \qty{15}{fm} bị lệch khoảng $90^\circ$; đường tròn nét đứt có bán kính $d = \qty{30.15}{fm}$.
:::

Trong phiên bản chuyển động của @fig:orb-coulomb, bạn đặt tham số va chạm và năng lượng của hạt alpha. Đường đi, góc $\Theta$ và khoảng cách nhỏ nhất hiện ra theo đó. Một máy đếm bên cạnh thu góc lệch của một chùm 2000 hạt alpha rải ngẫu nhiên trên một đĩa bán kính \qty{100}{fm}. Phần lớn chúng đi qua ở xa và bị lệch chưa tới $30^\circ$. Giảm năng lượng đi một nửa thì mọi góc đều tăng, vì $d$ tăng gấp đôi.

::: check chk:orb-scattering
1. Vì sao tốc độ $v_\infty$ biến mất khỏi @eq:orb-deflection, còn năng lượng $E$ thì vẫn ở lại?
2. Những viên bi nhỏ nảy ra khỏi một quả cầu thép cố định bán kính \qty{2.0}{cm}. Với tham số va chạm nào thì một viên bi bị lệch $60^\circ$?
3. Một hạt alpha \qty{7.7}{MeV} đi qua vàng với $b = \qty{60}{fm}$. Dùng @ex:orb-closest để tìm $\Theta$ và $r_\mathrm{min}$.
4. Một proton và một hạt alpha có cùng động năng và cùng tham số va chạm đối với vàng. Hạt nào bị lệch nhiều hơn, và $d$ của nó lớn hơn bao nhiêu lần?
:::
