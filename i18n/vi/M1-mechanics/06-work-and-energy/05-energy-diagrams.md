---
title: Giản đồ năng lượng
source: content/M1-mechanics/06-work-and-energy/05-energy-diagrams.md
source_hash: "44d2de3e"
translator: agent:m1ch06
reviewed_by: ""
---

Hãy thả một viên bi trên thành trong của một cái bát tròn. Viên bi lăn xuống, leo lên phía bên kia, dừng lại trong khoảnh khắc rồi quay về. Chỉ cần nhìn hình dạng của cái bát, bạn đã biết viên bi sẽ quay lui ở đâu và nằm yên được ở đâu. Với mọi chuyển động dọc theo một đường thẳng dưới tác dụng của lực thế, có một đồ thị đóng vai trò của cái bát: thế năng theo vị trí. Trong mục này, bạn học cách đọc đồ thị đó để biết vật có thể đi đến đâu, quay lui ở đâu, nằm yên được ở đâu và dao động nhanh thế nào.

## Giản đồ và các điểm quay lui

Một vật chuyển động dọc theo trục $x$, và chỉ có một lực thế với thế năng $U(x)$ thực hiện công lên vật. Cơ năng $E$ của vật không đổi, nên
$$ \tfrac12 mv^2 = E - U(x) . $$ {#eq:kinetic-from-diagram}
Vế trái không thể âm. Vậy vật chỉ có thể ở những nơi có $U(x) \le E$.

::: definition def:energy-diagram (Giản đồ năng lượng)
**Giản đồ năng lượng** của một vật chuyển động trên một đường thẳng là đồ thị thế năng $U(x)$ của vật, kèm một đường nằm ngang ở độ cao bằng cơ năng $E$ của vật.
:::

@fig:energy-diagram-general cho thấy một giản đồ năng lượng có một [hố thế]{.idx} và một đồi thế. Tại mỗi $x$, khoảng cách từ đường cong lên đến đường nằm ngang chính là động năng trong @eq:kinetic-from-diagram. Ở nơi đường cong vượt lên trên đường nằm ngang, động năng sẽ phải âm, nên vật không thể đến đó.

::: definition def:turning-point (Điểm quay lui)
**Điểm quay lui** là một vị trí tại đó $U(x) = E$. Tại đó động năng bằng không và vật dừng lại trong một khoảnh khắc.
:::

Tại một điểm quay lui, lực $F_x = -\mathrm{d}U/\mathrm{d}x$ trong @eq:force-from-u hướng trở lại miền mà vật được phép chuyển động, vì $U$ tăng khi đi ra khỏi miền đó. Vậy vật quay lui. Giữa hai điểm quay lui, vật chuyển động qua lại mãi mãi, và ta gọi chuyển động đó là [chuyển động bị giới hạn]{.idx}. Khi chỉ có một điểm quay lui, hoặc không có điểm nào, vật có thể đi ra xa vô cùng.

::: figure fig:energy-diagram-general {fig=m1-06-energy-diagram-general width=1 interactive=energy-diagram-general}
Một giản đồ năng lượng có một bức tường ở bên trái, một hố thế và một đồi thế. Với năng lượng $E_1$, vật chuyển động qua lại trong hố thế giữa hai điểm quay lui $x_1$ và $x_2$. Với $E_2$ có hai miền được phép: một vật ở trong hố thế thì ở lại trong đó, còn một vật đi đến từ bên phải thì quay lui tại $x_4$. Với $E_3$, cao hơn đỉnh đồi thế, vật vượt qua đồi và chỉ quay lui tại bức tường. Các dải tô màu là các miền được phép. Trên trang web, bạn kéo đường $E$. Các điểm quay lui di chuyển theo, và một quả bóng chuyển động trong hố thế.
:::

Chỉ biết năng lượng thì chưa biết được vật ở trong [miền được phép]{.idx} nào. Với $E_2$ trên @fig:energy-diagram-general, cùng một năng lượng cho hai kiểu chuyển động. Trạng thái ban đầu quyết định kiểu nào xảy ra, vì vật không thể vượt qua đồi thế nằm giữa hai miền.

## Cân bằng và tính bền

Lực bằng số đối của hệ số góc của đường cong. Ở nơi đường cong đi xuống về bên phải, lực hướng sang phải. Vậy trên giản đồ, lực luôn hướng xuống dốc. Ở nơi hệ số góc bằng không, không có lực, và một vật đứng yên tại đó sẽ đứng yên mãi. Một điểm $x_0$ như vậy là một vị trí cân bằng. Điều gì xảy ra sau một cú đẩy nhẹ phụ thuộc vào hình dạng của đường cong gần $x_0$, như @fig:u-second-derivative cho thấy.

::: definition def:stable-equilibrium (Cân bằng bền)
Một vị trí cân bằng $x_0$, tại đó $U'(x_0) = 0$, là **cân bằng bền** nếu sau một cú đẩy nhẹ, vật luôn ở gần $x_0$. Cân bằng là [không bền]{.idx key="cân bằng!không bền"} nếu một cú đẩy nhẹ có thể đưa vật đi xa.
:::

Hãy xét dấu của đạo hàm cấp hai. Nếu $U''(x_0) > 0$ thì $U$ có cực tiểu tại $x_0$. Ở mỗi phía, sườn dốc đi lên khi ra xa $x_0$, nên lực hướng về $x_0$. Một cú đẩy nhẹ cho vật một động năng nhỏ, nên đường năng lượng của vật nằm cao hơn đáy hố thế một chút. Các điểm quay lui ở gần $x_0$, và vật không thể thóat ra. Cân bằng là cân bằng bền. Nếu $U''(x_0) < 0$ thì $U$ có cực đại, lực ở mỗi phía hướng ra xa, và cân bằng là không bền. Nếu $U''(x_0) = 0$, phép thử này không cho kết luận gì, và bạn phải xét hình dạng của $U$ ở xa hơn. Một đoạn phẳng của $U$ cho cân bằng phiếm định: một vật bị đẩy tại đó tiếp tục chuyển động với tốc độ không đổi.

::: figure fig:u-second-derivative {fig=m1-06-u-second-derivative width=1}
Ba vị trí cân bằng, tại đó hệ số góc của $U$ bằng không. (a) Tại một cực tiểu, $U'' > 0$: lực hướng về vị trí cân bằng, và cân bằng là bền. (b) Tại một cực đại, $U'' < 0$: lực hướng ra xa, và cân bằng là không bền. (c) Trên một đoạn phẳng, $U'' = 0$: không có lực ở gần điểm đó, và cân bằng là phiếm định. Các mũi tên chỉ lực tác dụng lên một vật ở lệch một chút về mỗi phía.
:::

::: example ex:cubic-equilibria (Các vị trí cân bằng của một thế năng bậc ba)
Một vật khối lượng $m = \qty{0.50}{kg}$ chuyển động dọc theo một đường thẳng với thế năng $U(x) = U_0\,(s^3 - 3s)$, trong đó $s = x/b$, $U_0 = \qty{1.0}{J}$ và $b = \qty{1.0}{m}$. Tìm các vị trí cân bằng và cho biết chúng bền hay không bền. Những năng lượng nào cho chuyển động bị giới hạn?

*Lời giải.* Hệ số góc là $U'(x) = (3U_0/b)(s^2 - 1)$. Nó bằng không tại $s = \pm 1$, tức là tại $x = -\qty{1.0}{m}$ và tại $x = +\qty{1.0}{m}$. Đạo hàm cấp hai là $U''(x) = 6U_0 s/b^2$. Tại $x = +\qty{1.0}{m}$, nó bằng $+\qty{6.0}{J/m^2}$, nên điểm đó là một vị trí cân bằng bền, với $U = -\qty{2.0}{J}$. Tại $x = -\qty{1.0}{m}$, nó bằng $-\qty{6.0}{J/m^2}$, nên điểm đó là cân bằng không bền, với $U = +\qty{2.0}{J}$. Một vật trong hố thế có chuyển động bị giới hạn nếu năng lượng của nó nằm giữa $-\qty{2.0}{J}$ và $+\qty{2.0}{J}$, thấp hơn đỉnh đồi thế ở bên trái. Với $E = 0$, các điểm quay lui là nghiệm của $s^3 - 3s = 0$ trong hố thế: $x = 0$ và $x = \sqrt3\,b = \qty{1.7}{m}$.

*Kiểm tra.* Khi $x$ dương và lớn, số hạng $s^3$ trội hơn, và $U$ tăng không giới hạn. Khi $x$ âm và có độ lớn lớn, $U$ giảm không giới hạn. Vậy một vật có $E > \qty{2.0}{J}$ vượt qua đồi thế và đi mãi về bên trái, đúng như giản đồ dự đoán.
:::

## Dao động nhỏ

Gần đáy của một hố thế trơn bất kì, đường cong trông giống một parabol. [Định lí Taylor]{.idx key="định lí Taylor"} (math3:N1, Chương 9) làm cho điều này chính xác đến bậc hai, và parabol đó là thế năng của một lò xo.

::: derivation der:small-oscillations (Dao động nhỏ quanh một cực tiểu)
Cho $x_0$ là một cực tiểu của $U$, với $U'(x_0) = 0$ và $U''(x_0) > 0$. Định lí Taylor cho
$$ U(x) = U(x_0) + \tfrac12 U''(x_0)\,(x - x_0)^2 + \dots , $$
không có số hạng bậc nhất, vì hệ số góc bằng không. Gần $x_0$, lực là $F_x = -U''(x_0)(x - x_0)$, tức là lực của một lò xo có độ cứng $k = U''(x_0)$. Một vật khối lượng $m$ gắn vào lò xo dao động với tần số góc $\sqrt{k/m}$ (M2). Vậy vật dao động quanh $x_0$ với
$$ \omega = \sqrt{\frac{U''(x_0)}{m}} $$ {#eq:small-oscillation}
khi biên độ đủ nhỏ để các số hạng bậc cao không đáng kể.
:::

@fig:small-oscillation-parabola cho thấy một hố thế và parabol khớp với đáy của nó. Với năng lượng nhỏ, các điểm quay lui của hai đường cong gần như trùng nhau, và chuyển động gần giống chuyển động của vật gắn vào lò xo. Với năng lượng lớn hơn, chúng khác nhau, và tần số thay đổi. Vật trong @ex:cubic-equilibria dao động quanh $x = \qty{1.0}{m}$ với $\omega = \sqrt{(\qty{6.0}{J/m^2})/(\qty{0.50}{kg})} = \qty{3.5}{rad/s}$, khi biên độ nhỏ.

::: figure fig:small-oscillation-parabola {fig=m1-06-small-oscillation-parabola width=1 interactive=small-oscillation-parabola}
Hố thế $U(x)$ của @ex:cubic-equilibria (màu đen) và parabol $U(x_0) + \tfrac12 U''(x_0)(x - x_0)^2$ khớp với đáy của nó (có màu). Với năng lượng thấp $E_a$, các điểm quay lui của hố thế và của parabol gần như trùng nhau. Với năng lượng cao hơn $E_b$, hố thế rộng hơn ở bên trái và hẹp hơn ở bên phải, nên chuyển động không còn là chuyển động của lò xo. Trên trang web, bạn đặt biên độ và xem một vật chuyển động trong hố thế và trong parabol, cạnh nhau.
:::

::: model mod:lennard-jones (Thế Lennard-Jones)
Hai nguyên tử của một khí hiếm ở khoảng cách $r$ có thế năng
$$ U(r) = 4\varepsilon \left[ \left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6} \right] . $$ {#eq:lennard-jones}
Số hạng chứa $r^{-12}$ là một bức tường dốc đứng: các nguyên tử đẩy nhau khi các đám mây electron của chúng chồng lên nhau. Số hạng chứa $r^{-6}$ là một lực hút yếu ở khoảng cách lớn hơn. Độ sâu $\varepsilon$ và kích thước $\sigma$ lấy từ các phép đo trên chất khí. Với [argon]{.idx}, $\varepsilon = \qty{1.66e-21}{J}$, tức là $k_B \times \qty{120}{K}$, và $\sigma = \qty{0.34}{nm}$ [@rahman1964].
:::

@fig:lennard-jones cho thấy thế năng này và lực tương ứng. Cực tiểu nằm ở nơi $U'(r) = 0$. Điều kiện này cho $r_0 = 2^{1/6}\sigma$, [độ dài liên kết]{.idx}, với $U(r_0) = -\varepsilon$. Khi $r < r_0$, lực đẩy hai nguyên tử ra xa nhau. Khi $r > r_0$, lực kéo chúng lại gần nhau.

::: figure fig:lennard-jones {fig=m1-06-lennard-jones width=1}
(a) Thế Lennard-Jones của hai nguyên tử argon, tính theo đơn vị $\varepsilon$, theo khoảng cách giữa chúng tính theo đơn vị $\sigma$. Cực tiểu tại $r_0 = 2^{1/6}\sigma$ là độ dài liên kết, và độ sâu của nó là $\varepsilon$. Parabol nét đứt khớp với đáy hố thế. (b) Lực $F_r = -\mathrm{d}U/\mathrm{d}r$ tác dụng lên một nguyên tử, tính theo đơn vị $\varepsilon/\sigma$: dương, tức là lực đẩy, ở phía trong $r_0$, và âm, tức là lực kéo, ở phía ngoài.
:::

::: example ex:lennard-jones-frequency (Dao động của một phân tử argon)
Hai nguyên tử argon, mỗi nguyên tử có khối lượng $m = \qty{6.63e-26}{kg}$, tạo thành một phân tử liên kết yếu trong thế năng của @mod:lennard-jones. Tìm độ dài liên kết, độ cứng $U''(r_0)$ của liên kết và tần số góc của các dao động nhỏ.

*Lời giải.* Độ dài liên kết là $r_0 = 2^{1/6} \times \qty{0.34}{nm} = \qty{0.38}{nm}$. Lấy đạo hàm @eq:lennard-jones hai lần: $U''(r) = 4\varepsilon\left(156\,\sigma^{12}/r^{14} - 42\,\sigma^6/r^8\right)$. Tại $r_0$, $(\sigma/r_0)^6 = \tfrac12$ và $(\sigma/r_0)^{12} = \tfrac14$, nên $U''(r_0) = (4\varepsilon/r_0^2)(39 - 21) = 72\,\varepsilon/r_0^2$. Với $r_0^2 = 2^{1/3}\sigma^2$,
$$ U''(r_0) = \frac{72\,\varepsilon}{2^{1/3}\sigma^2} = 57.1\,\frac{\varepsilon}{\sigma^2} = \qty{0.82}{N/m} . $$
Cả hai nguyên tử đều chuyển động. Chương 7 chỉ ra rằng khi đó khoảng cách giữa chúng thay đổi như với một vật duy nhất có khối lượng bằng một nửa khối lượng nguyên tử, $m/2 = \qty{3.32e-26}{kg}$. @eq:small-oscillation cho
$$ \omega = \sqrt{\frac{\qty{0.82}{N/m}}{\qty{3.32e-26}{kg}}} = \qty{5.0e12}{rad/s} , $$
ứng với chu kì 1,3 ps.

*Kiểm tra.* Liên kết này mềm hơn một lò xo trong phòng thí nghiệm, nhưng khối lượng rất nhỏ, nên tần số cao. Hố thế nông: ở nhiệt độ phòng, năng lượng của chuyển động hỗn loạn của một phân tử, $k_B T$, vào khoảng $2{,}4\,\varepsilon$. Vậy hai nguyên tử argon gặp nhau ở nhiệt độ phòng lại bay ra xa nhau, và argon là một chất khí.
:::

## Tìm thời gian từ năng lượng

Năng lượng cho biết tốc độ tại mỗi điểm, nên nó cũng cho biết thời gian. Từ @eq:kinetic-from-diagram, $\mathrm{d}x/\mathrm{d}t = \pm\sqrt{2(E - U)/m}$. Tách biến:

::: derivation der:time-from-energy (Tìm thời gian từ năng lượng)
Trên một đoạn đường đi mà vật chuyển động sang phải,
$$ t_2 - t_1 = \int_{x_1}^{x_2} \frac{\mathrm{d}x}{\sqrt{2\,(E - U(x))/m}} . $$ {#eq:time-integral}
Trong một hố thế, vật đi từ điểm quay lui này đến điểm quay lui kia rồi quay về, nên chu kì bằng hai lần tích phân giữa hai điểm quay lui:
$$ T = 2\int_{x_1}^{x_2} \frac{\mathrm{d}x}{\sqrt{2\,(E - U(x))/m}} . $$ {#eq:period-integral}
:::

Tại các điểm quay lui, mẫu số bằng không, nhưng tích phân vẫn hữu hạn. Gần một điểm quay lui, $E - U$ tăng tỉ lệ với khoảng cách đến điểm đó, và $\int \mathrm{d}u/\sqrt{u}$ hội tụ. Tuy vậy, một chương trình tính tích phân này vẫn phải xử lí cẩn thận hai đầu mút, chẳng hạn bằng một phép đổi biến để khử căn bậc hai. Với một lò xo, $U = \tfrac12 kx^2$ và $E = \tfrac12 kA^2$, và @eq:period-integral cho
$$ T = 2\sqrt{\frac{m}{k}}\int_{-A}^{A}\frac{\mathrm{d}x}{\sqrt{A^2 - x^2}} = 2\pi\sqrt{\frac{m}{k}} , $$
như nhau với mọi biên độ $A$. Trong phần lớn các hố thế khác, chu kì phụ thuộc vào biên độ. [Con lắc]{.idx key="con lắc!chu kì ở biên độ lớn"} có chiều dài $L$ là một trường hợp như vậy. Động năng của nó là $\tfrac12 mL^2\dot\theta^2$, nên góc $\theta$ thay cho $x$, $mL^2$ thay cho $m$, và $U = mgL(1 - \cos\theta)$. Các bước tương tự cho
$$ T = 4\sqrt{\frac{L}{2g}}\int_0^{\theta_0}\frac{\mathrm{d}\theta}{\sqrt{\cos\theta - \cos\theta_0}} , $$
trong đó $\theta_0$ là biên độ. @fig:quadrature-period vẽ đồ thị của tích phân này. Ở $30^\circ$, chu kì dài hơn $2\pi\sqrt{L/g}$ 1,7 phần trăm, và ở $90^\circ$, chu kì dài hơn 18 phần trăm.

::: figure fig:quadrature-period {fig=m1-06-quadrature-period width=0.8}
Chu kì của một con lắc, tính theo đơn vị chu kì dao động nhỏ $2\pi\sqrt{L/g}$, theo biên độ của nó, tính từ tích phân trong @eq:period-integral. Đường nằm ngang ứng với lò xo, có chu kì không phụ thuộc vào biên độ. Hố thế của con lắc rộng hơn parabol của nó, nên một dao động có biên độ lớn hơn mất nhiều thời gian hơn.
:::

Cũng tích phân đó, lấy dọc theo chiều dài của một máng, trả lời câu hỏi thứ nhất của mục “Dự đoán”. Ở độ cao $y$, cả hai vật đều có tốc độ $v = \sqrt{v_A^2 + 2g(y_A - y)}$, và thời gian là $\int \mathrm{d}s/v$ dọc theo mỗi máng. Máng cong dài hơn, nhưng vật trên máng đó đạt tốc độ lớn ngay từ sớm. Với chỗ võng của @fig:predict-two-tracks, tích phân này nhỏ hơn, nên vật trên máng cong đến trước. Một chỗ võng sâu hơn nhiều làm đường đi dài đến mức tích phân lại tăng.

::: check chk:energy-diagrams
1. Trên @fig:energy-diagram-general, một vật có năng lượng $E_1$. Tốc độ của vật lớn nhất ở đâu? Lực tác dụng lên vật lớn nhất ở đâu?
2. Một vật chuyển động trong thế năng $U(x) = \tfrac12 kx^2 - \tfrac14 cx^4$ với $k, c > 0$. Tìm các vị trí cân bằng của vật và cho biết vị trí nào là cân bằng bền.
3. Tần số của dao động nhỏ thay đổi thế nào nếu khối lượng tăng gấp đôi? Nếu độ cong của hố thế ở đáy tăng gấp đôi?
4. Vì sao tích phân trong @eq:period-integral hữu hạn, dù tốc độ bằng không ở cả hai đầu mút?
:::
