---
title: Dòng chảy trong mặt phẳng
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/04-anf-flows.md
source_hash: "850d13db"
translator: agent
reviewed_by: ""
---

Thế phức của @sec:anf-potentials được xây dựng cho điện trường, nhưng nó dùng được cho mọi trường có thế và không có nguồn trong miền đang xét. Dòng nước chảy qua một ống dài hay vòng qua góc của một con kênh là một trường như thế. Mục này viết thế phức của các dòng chảy đơn giản nhất, cộng chúng lại, và đọc tốc độ và áp suất từ đạo hàm.

## Dòng chảy lí tưởng

Một dòng chảy trong mặt phẳng có vận tốc $\mathbf{v} = (v_x, v_y)$ tại mỗi điểm. Xét một dòng chảy dừng của một chất lỏng không nén được và không có xoáy: $\nabla \cdot \mathbf{v} = 0$ và $\nabla \times \mathbf{v} = 0$. Đó là hai điều kiện của một *dòng chảy lí tưởng*. Khi không có rota, vận tốc là một gradient (F3, Chương 6), $\mathbf{v} = \nabla\phi$, và khi không có đive, $\nabla^2\phi = 0$. Vậy $\phi$ là hàm điều hòa và là phần thực của một thế phức $\Phi = \phi + i\psi$. Trong một dòng chảy, dấu ngược với dấu của trường điện, nơi $\mathbf{E} = -\nabla\phi$, nên @eq:anf-field trở thành
$$ v_x - iv_y = \Phi'(z) , \qquad q = |\mathbf{v}| = |\Phi'(z)| , $$ {#eq:anf-velocity}
với tốc độ $q$. Các đường mức của hàm dòng $\psi$ là các đường dòng, và thể tích chất lỏng đi qua giữa hai đường dòng, trên một đơn vị thời gian và một đơn vị bề sâu, là hiệu các giá trị $\psi$ của chúng, như thông lượng của @sec:anf-potentials. Một thành mà chất lỏng trượt dọc theo là một đường dòng.

Ba dòng chảy là những viên gạch cho mọi dòng khác (@fig:anf-elementary). Một *dòng chảy đều* với tốc độ $U$ dọc theo $x$ có $\Phi = Uz$. Một *nguồn* phát ra thể tích $m$ trên một đơn vị thời gian và một đơn vị bề sâu có $\Phi = (m/2\pi)\ln z$: vận tốc hướng ra xa gốc với tốc độ $m/(2\pi s)$, nên thể tích $m$ đi qua mọi đường tròn. Một *xoáy* với lưu số $\Gamma$ có $\Phi = -(i\Gamma/2\pi)\ln z$, với $\phi = \Gamma\theta/2\pi$: chất lỏng quay quanh gốc ngược chiều kim đồng hồ với tốc độ $\Gamma/(2\pi s)$. Nguồn và xoáy đổi vai trò của $\phi$ và $\psi$ cho nhau, và trong mỗi trường hợp, lát cắt của lôgarit có một ý nghĩa. Với nguồn, $\psi$ nhảy một lượng $m$, thể tích đi qua một đường cong kín bao quanh nguồn. Với xoáy, $\phi$ nhảy một lượng $\Gamma$, lưu số $\oint \mathbf{v}\cdot\mathrm{d}\mathbf{r}$ quanh nó.

::: figure fig:anf-elementary {fig=f4-01-elementary width=1 interactive=flow-builder}
Ba viên gạch của dòng chảy phẳng: các đường dòng (màu mực, mũi tên theo chiều dòng chảy) và các đường mức của $\phi$ (nét đứt). (a) Dòng chảy đều $\Phi = Uz$. (b) Nguồn $\Phi = (m/2\pi)\ln z$: các tia và các đường tròn. (c) Xoáy $\Phi = -(i\Gamma/2\pi)\ln z$, ngược chiều kim đồng hồ: các đường tròn và các tia. Trong hình động, các thanh trượt đặt $U$, $m$ và $\Gamma$, và dòng chảy của tổng của chúng cùng các điểm dừng của nó thay đổi theo.
:::

## Dòng chảy qua một hình trụ

Thêm vào một dòng chảy đều thế phức $Ua^2/z$:
$$ \Phi(z) = U\Bigl(z + \frac{a^2}{z}\Bigr) . $$ {#eq:anf-cylinder}
Trên đường tròn $z = ae^{i\theta}$, thế là $\Phi = U(ae^{i\theta} + ae^{-i\theta}) = 2Ua\cos\theta$, một số thực, nên $\psi = 0$ trên đường tròn. Đường tròn là một đường dòng, và nó có thể là thành của một hình trụ dài bán kính $a$ đặt ngang dòng chảy. Ở xa, $\Phi \approx Uz$, dòng chảy đều. Vận tốc suy ra từ @eq:anf-velocity, $v_x - iv_y = U(1 - a^2/z^2)$. Nó bằng không tại $z = \pm a$, các *điểm dừng* ở phía trước và phía sau hình trụ, nơi chất lỏng dừng lại. Trên thành, $1 - e^{-2i\theta} = 2i e^{-i\theta}\sin\theta$, nên tốc độ là
$$ q = 2U|\sin\theta| , $$ {#eq:anf-cylinder-speed}
gấp đôi tốc độ của dòng chảy ở đỉnh và ở đáy (@fig:anf-cylinder).

Áp suất suy ra từ định luật Bernoulli. Trong một dòng chảy lí tưởng dừng không có xoáy, $p + \tfrac{1}{2}\rho q^2$ có cùng một giá trị tại mọi điểm, nên với áp suất $p_\infty$ của dòng chảy ở xa,
$$ p - p_\infty = \tfrac{1}{2}\rho\,(U^2 - q^2) = \tfrac{1}{2}\rho U^2\,(1 - 4\sin^2\theta) \quad\text{on the wall} . $$ {#eq:anf-pressure}
Áp suất cao nhất tại các điểm dừng và thấp nhất ở đỉnh và ở đáy. Nó có cùng giá trị tại $\theta$ và tại $\pi - \theta$, phía trước và phía sau. Vậy áp suất đẩy vào mặt trước của hình trụ mạnh đúng bằng nó đẩy vào mặt sau, và lực tổng hợp dọc theo dòng chảy bằng không. Kết quả này của dòng chảy lí tưởng, do d'Alembert tìm ra [@dalembert1752], mâu thuẫn với mọi dòng chảy thật, nơi một hình trụ chịu một lực cản (@mis:anf-pushes-cylinder). Dòng chảy lí tưởng bỏ qua lớp mỏng sát thành, nơi độ nhớt tác dụng, và sau một hình trụ thật, dòng chảy tách khỏi thành và áp suất ở phía sau vẫn thấp.

::: figure fig:anf-cylinder {fig=f4-01-cylinder width=1}
Dòng chảy qua một hình trụ, @eq:anf-cylinder. (a) Các đường dòng $\psi = Uay$ với $y = \pm 0{,}25a$ tới $\pm 2a$ theo các bước $0{,}25a$, và $\psi = 0$, đường tách ra tại các điểm dừng (các chấm) và chạy vòng quanh hình trụ. (b) Áp suất trên thành, $(p - p_\infty)/\tfrac{1}{2}\rho U^2 = 1 - 4\sin^2\theta$, theo @eq:anf-pressure, theo góc $\theta$ tính từ phía trước hình trụ; đường cong đối xứng qua $\theta = 90^\circ$, phía trước và phía sau, và cắt không tại $30^\circ$ và $150^\circ$.
:::

::: example ex:anf-cylinder-water (Một hình trụ trong dòng nước)
Một dòng nước chảy với $U = \qty{0.50}{m/s}$ qua một hình trụ dài bán kính $a = \qty{2.0}{cm}$ đặt ngang dòng. Coi nước là một chất lỏng lí tưởng có khối lượng riêng $\rho = \qty{1000}{kg/m^3}$. Tìm tốc độ và áp suất ở đỉnh hình trụ, áp suất ở phía trước, các điểm trên thành nơi áp suất bằng $p_\infty$, và tốc độ ở độ cao $2a$ phía trên tâm.

*Ước lượng.* Chất lỏng đi qua phía trên hình trụ phải chen qua một khe hẹp hơn, nên tốc độ ở đỉnh phải lớn hơn \qty{0.5}{m/s}, và áp suất ở đó thấp hơn $p_\infty$ vài lần $\tfrac{1}{2}\rho U^2 = \qty{125}{Pa}$.

*Lời giải.* Theo @eq:anf-cylinder-speed, tốc độ ở đỉnh, $\theta = 90^\circ$, là $2U = \qty{1.00}{m/s}$, và theo @eq:anf-pressure, áp suất ở đó là $p_\infty + \tfrac{1}{2}\rho(U^2 - 4U^2) = p_\infty - \tfrac{3}{2}\rho U^2 = p_\infty - \qty{375.000}{Pa}$. Tại điểm dừng phía trước, $q = 0$ và $p = p_\infty + \tfrac{1}{2}\rho U^2 = p_\infty + \qty{125.000}{Pa}$. Áp suất bằng $p_\infty$ ở nơi $4\sin^2\theta = 1$: tại $\theta = 30^\circ$, $150^\circ$, $210^\circ$ và $330^\circ$. Tại $z = 2ai$, $z^2 = -4a^2$ và $v_x - iv_y = U(1 + \tfrac{1}{4}) = 1{,}25U$, nên chất lỏng chuyển động dọc theo $x$ với \qty{0.625}{m/s}.

*Kiểm tra.* Bán kính $a$ không có mặt trong tốc độ và áp suất trên thành: @eq:anf-cylinder chỉ phụ thuộc vào $z/a$, nên một hình trụ lớn hơn cho cùng các con số tại cùng các góc. Tốc độ tại $2a$ nằm giữa $2U$ trên thành và $U$ ở xa, đúng như phải thế.
:::

## Lưu số và lực nâng

Có thể thêm một xoáy vào hình trụ mà không làm thay đổi thành của nó: $\ln z$ có phần thực $\ln a$ trên đường tròn, nên số hạng xoáy cộng một hằng số vào $\psi$ ở đó. Với một lưu số $\Gamma$ theo chiều kim đồng hồ,
$$ \Phi(z) = U\Bigl(z + \frac{a^2}{z}\Bigr) + \frac{i\Gamma}{2\pi}\ln z . $$ {#eq:anf-circulation}
Xoáy làm chất lỏng chảy nhanh hơn ở phía trên và chậm hơn ở phía dưới. Trên thành, vận tốc dọc theo thành, tính theo chiều ngược kim đồng hồ, là $-2U\sin\theta - \Gamma/(2\pi a)$, và các điểm dừng dời tới $\sin\theta = -\Gamma/(4\pi U a)$, dưới trục khi $\Gamma < 4\pi Ua$ (@fig:anf-circulation). Lúc này áp suất ở trên thấp hơn ở dưới, và hình trụ chịu một lực vuông góc với dòng chảy, một lực nâng. Độ lớn của nó trên một đơn vị chiều dài là $\rho U\Gamma$, hướng lên, và lực cản vẫn bằng không (@exr:anf-lift). Một quả bóng xoáy bay cong trong không khí và cánh của @sec:anf-conformal đều dựa vào lực nâng này.

::: figure fig:anf-circulation {fig=f4-01-circulation width=0.8}
Dòng chảy qua một hình trụ với lưu số theo chiều kim đồng hồ $\Gamma = 2\pi Ua$, @eq:anf-circulation. Các đường dòng dồn sát nhau ở phía trên và giãn ra ở phía dưới, và hai điểm dừng (các chấm) nằm trên thành tại $\theta = 210^\circ$ và $330^\circ$, nơi $\sin\theta = -\tfrac{1}{2}$.
:::

::: check chk:anf-flows
1. Viết thế phức của một giếng hút vào \qty{0.010}{m^2/s} tại điểm $z = 1$, và tìm tốc độ của nó ở khoảng cách \qty{0.10}{m}.
2. Với dòng chảy của @eq:anf-cylinder, tìm tốc độ trên thành tại $\theta = 45^\circ$, theo đơn vị $U$.
3. Một xoáy có $\Gamma = \qty{0.20}{m^2/s}$. Tìm tốc độ của chất lỏng ở \qty{5.0}{cm} cách tâm của nó.
:::
