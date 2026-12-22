---
title: Thế năng hiệu dụng
source: content/M1-mechanics/12-orbits/03-effective-potential.md
source_hash: "c85a7ae2"
translator: agent:m1ch12
reviewed_by: ""
---

Suốt mấy chục năm, sao chổi Halley rơi về phía Mặt Trời, mỗi lúc một nhanh. Nó không đâm vào Mặt Trời. Nó vòng qua, bay ra xa, rồi ở rất xa nó quay lui để rơi lần nữa. Ta muốn biết điều gì làm nó quay lui ở cả hai đầu. Trong mặt phẳng quỹ đạo, nó có hai tọa độ, $r$ và $\theta$, và động lượng góc quyết định $\theta$ thay đổi nhanh đến mức nào tại mỗi $r$. Còn lại một tọa độ, $r$, và một phương trình cho nó. Nhờ năng lượng, ta biến phương trình này thành một chuyển động một chiều, trong một thế năng mà bạn có thể vẽ ra. Nhìn hình vẽ, bạn biết được vật quay lui ở đâu, nó bị giữ lại hay thoát ra xa, và những quỹ đạo nào là đường tròn.

## Năng lượng của quỹ đạo {#sec:orbit-energy}

::: derivation der:orbit-energy-conservation (Năng lượng của bài toán Kepler không đổi)
Lấy động năng cộng với thế năng $-GMm/r$ của Chương 11:
$$ E = \frac12 m v^2 - \frac{GMm}{r}. $$ {#eq:orbit-energy}
Lấy đạo hàm theo thời gian. Vì $v^2 = \mathbf{v} \cdot \mathbf{v}$ và $r^2 = \mathbf{r} \cdot \mathbf{r}$, ta có $\mathrm{d}(v^2)/\mathrm{d}t = 2\,\mathbf{v} \cdot \dot{\mathbf{v}}$ và $\dot r = \mathbf{r} \cdot \mathbf{v}/r$. Vậy
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = m\,\mathbf{v} \cdot \dot{\mathbf{v}} + \frac{GMm}{r^2}\,\dot r = m\,\mathbf{v} \cdot \dot{\mathbf{v}} + \frac{GMm}{r^3}\,\mathbf{r} \cdot \mathbf{v}. $$
Theo @eq:kepler-force, $m\dot{\mathbf{v}} = -(GMm/r^3)\,\mathbf{r}$, và hai số hạng triệt tiêu nhau. Vậy $\mathrm{d}E/\mathrm{d}t = 0$ và $E$ không đổi.
:::

Bây giờ hãy tách động năng thành phần xuyên tâm và phần ngang theo @eq:polar-velocity: $v^2 = \dot r^2 + r^2\dot\theta^2$. Phần ngang được xác định bởi động lượng góc, vì $r\dot\theta = L/(mr)$ theo @eq:L-polar.

::: derivation der:effective-potential (Phương trình năng lượng theo phương xuyên tâm)
Thay $v^2 = \dot r^2 + r^2\dot\theta^2$ và $r^2\dot\theta^2 = L^2/(m^2r^2)$ vào @eq:orbit-energy:
$$ E = \frac12 m\dot r^2 + \frac{L^2}{2mr^2} - \frac{GMm}{r}. $$ {#eq:radial-energy}
Góc $\theta$ đã biến mất. Còn lại các hằng số $E$ và $L$, và biến duy nhất là $r$.
:::

@eq:radial-energy có dạng năng lượng của một chất điểm trên một đường thẳng, $\tfrac12 m\dot r^2 + U_\text{eff}(r)$, với thế năng
$$ U_\text{eff}(r) = \frac{L^2}{2mr^2} - \frac{GMm}{r}. $$ {#eq:effective-potential}
Đây là **thế năng hiệu dụng** của quỹ đạo. Số hạng thứ hai của nó là thế năng hấp dẫn, ứng với lực kéo vật vào trong. Số hạng thứ nhất là động năng của chuyển động quanh tâm, viết thành hàm của $r$ khi $L$ cố định. Khi $r \to 0$, nó tăng theo $1/r^2$, nhanh hơn số hạng thứ hai giảm theo $-1/r$. Vì vậy $U_\text{eff}$ vượt lên trên mọi năng lượng $E$, và một vật có $L \ne 0$ không thể đến được tâm. Nhờ vậy sao chổi không rơi vào Mặt Trời. Ta gọi số hạng thứ nhất là hàng rào động lượng góc. @fig:effective-potential vẽ hai số hạng và tổng của chúng.

::: figure fig:effective-potential {fig=m1-12-effective-potential width=0.85 interactive=effective-potential alt="Đồ thị năng lượng theo khoảng cách r. Một đường cong liền, thế năng hiệu dụng, giảm nhanh từ phía trên, đạt cực tiểu tại r0 rồi tăng chậm về không. Hai đường cong nét đứt cho các thành phần của nó: một thành phần dương tăng lớn gần r = 0 và một thành phần âm. Bốn đường nằm ngang cho các mức năng lượng: một mức dương cắt đường cong một lần, đường không cắt nó một lần, một mức âm cắt nó hai lần tại r_p và r_a, và đường đi qua cực tiểu."}
Thế năng hiệu dụng $U_\text{eff}$ (nét liền) là tổng của hàng rào $L^2/(2mr^2)$ và thế năng hút $-GMm/r$ (nét đứt). Bốn mức năng lượng cho bốn loại quỹ đạo. Với $E > 0$ và $E = 0$, vật có một điểm quay lui và đi ra xa vô cùng. Với $E_\text{min} < E < 0$, nó chuyển động giữa hai điểm quay lui $r_p$ và $r_a$. Với $E = E_\text{min}$, nó luôn ở $r_0$, trên một đường tròn. Trên trang web, bạn kéo đường năng lượng và chọn $L$; các điểm quay lui di chuyển, và một hình thứ hai vẽ quỹ đạo.
:::

::: lean der:effective-potential
Lean kiểm tra @eq:radial-energy cho một đơn vị khối lượng: với $h = L/m$ và $\mu = G(M + m)$, năng lượng $E = \tfrac12 v^2 - \mu/r$ của @der:orbit-energy-conservation bằng $\tfrac12\dot r^2 + h^2/(2r^2) - \mu/r$ ở mọi thời điểm của chuyển động. Như mọi chỗ khác trong mô hình của Lean, nó giả thiết rằng chuyển động nằm trong một mặt phẳng và vật không bao giờ ở tại tâm. Các phát biểu @der:bound-orbit và @der:circular-orbit dưới đây được kiểm tra trong cùng mô hình đó, và tốc độ quỹ đạo tròn của @der:circular-speed được chứng tỏ là bằng tốc độ quỹ đạo tròn $\sqrt{GM/R}$ của Physlib (ClassicalMechanics.VisViva).
:::

## Điểm quay lui và các loại quỹ đạo {#sec:turning-points}

Hãy đọc @eq:radial-energy dưới dạng $\tfrac12 m\dot r^2 = E - U_\text{eff}(r)$. Vế trái không bao giờ âm, nên vật chỉ có thể ở những chỗ có $U_\text{eff}(r) \le E$. Tại chỗ $U_\text{eff}(r) = E$, tốc độ xuyên tâm $\dot r$ bằng không, và $r$ thôi tăng hoặc thôi giảm: đó là các điểm quay lui. Vật không dừng lại ở đó. Nó vẫn chuyển động quanh tâm với tốc độ theo phương ngang $L/(mr)$. Nhân $U_\text{eff}(r) = E$ với $r^2$ để được một phương trình bậc hai cho các điểm quay lui:
$$ E r^2 + GMm\,r - \frac{L^2}{2m} = 0. $$ {#eq:turning-points}
Trước khi giải phương trình, hãy nhìn hình vẽ. Nó đã cho bạn biết các loại chuyển động.

- $E > 0$. Đường năng lượng cắt $U_\text{eff}$ một lần. Vật đi vào từ rất xa, quay lui ở khoảng cách nhỏ nhất rồi lại đi ra. Nó không bị giữ lại.
- $E = 0$. Như trên, nhưng vật đến vô cùng với tốc độ bằng không. Đây là ranh giới giữa bị giữ lại và không bị giữ lại.
- $E_\text{min} < E < 0$. Đường năng lượng cắt $U_\text{eff}$ hai lần, tại $r_p$ và $r_a$. Vật dao động giữa hai điểm này mãi mãi. Nó bị giữ lại.
- $E = E_\text{min}$. Đường năng lượng chạm đáy giếng thế. Khi đó $r$ luôn bằng $r_0$, và quỹ đạo là một đường tròn.

::: derivation der:bound-orbit (Quỹ đạo có năng lượng âm là quỹ đạo liên kết)
Trong @eq:radial-energy, hai số hạng đầu không bao giờ âm, nên $E \ge -GMm/r$. Nếu $E < 0$, chia cho $-E > 0$ rồi biến đổi:
$$ r \le \frac{GMm}{-E}. $$ {#eq:bound-orbit}
Một vật có năng lượng âm không bao giờ đi xa tâm hơn khoảng cách này.
:::

Một quỹ đạo có $L \ne 0$ không bao giờ đạt đến giới hạn trong @eq:bound-orbit, vì số hạng hàng rào cộng thêm vào năng lượng. Một vật có $L = 0$ thì đạt được: nếu rơi thẳng xuống từ trạng thái nghỉ tại $r$, nó có $E = -GMm/r$. @fig:radial-motion vẽ một [quỹ đạo liên kết]{.idx key="quỹ đạo!liên kết"} dưới dạng một chuyển động theo $r$: nó dao động giữa $r_p$ và $r_a$ một lần trong mỗi vòng quanh tâm, nhanh ở gần $r_p$ và chậm ở gần $r_a$.

::: figure fig:radial-motion {fig=m1-12-radial-motion width=0.9 alt="Hai hình. Bên trái: đồ thị r theo t, một sóng nằm giữa hai đường nét đứt r_p và r_a; các chỗ trũng của nó nhọn và các đỉnh của nó rộng. Bên phải: một elip nằm giữa hai đường tròn nét đứt có tâm tại vật hút, chạm đường tròn trong tại một điểm và đường tròn ngoài tại điểm đối diện."}
Một quỹ đạo liên kết với $e = 0{,}5$. (a) Khoảng cách $r$ theo thời gian $t$ trong hai chu kì $T$. Nó dao động giữa hai điểm quay lui $r_p$ và $r_a$, với những chỗ trũng nhọn tại $r_p$, nơi vật chuyển động nhanh, và những đỉnh rộng tại $r_a$. (b) Cũng quỹ đạo đó trong mặt phẳng. Nó nằm trong vành khăn giữa hai đường tròn bán kính $r_p$ và $r_a$, và chạm mỗi đường tròn một lần trong mỗi vòng.
:::

::: example ex:turning-points (Các điểm quay lui của một vệ tinh)
Một vệ tinh ở cách tâm Trái Đất $r = 8000\ \mathrm{km}$, có tốc độ $v = 7{,}4\ \mathrm{km/s}$ hướng lên trên phương ngang một góc $10^\circ$. Tìm khoảng cách nhỏ nhất và lớn nhất của quỹ đạo, và độ cao tương ứng của nó so với mặt đất. Dùng $GM_\oplus = \const{GM_E}$ và $R_\oplus = \const[4]{R_E}$.

Tính cho một đơn vị khối lượng. Năng lượng trên một đơn vị khối lượng là
$$ \frac{E}{m} = \frac{v^2}{2} - \frac{GM_\oplus}{r}, $$
tức là $2{,}7380 \times 10^7\ \mathrm{J/kg} - 4{,}9825 \times 10^7\ \mathrm{J/kg} = -2{,}2445 \times 10^7\ \mathrm{J/kg}$. Nó âm, nên quỹ đạo là quỹ đạo liên kết. Chỉ thành phần nằm ngang của vận tốc tạo ra động lượng góc: $L/m = r v\cos 10^\circ = 8{,}0 \times 10^6\ \mathrm{m} \times 7287{,}6\ \mathrm{m/s} = 5{,}8301 \times 10^{10}\ \mathrm{m^2/s}$.

Chia @eq:turning-points cho $m$ và giải phương trình bậc hai:
$$ r = \frac{-GM_\oplus \pm \sqrt{(GM_\oplus)^2 + 2(E/m)(L/m)^2}}{2E/m}. $$
Dưới dấu căn, hai số hạng gần triệt tiêu nhau, nên hãy giữ năm chữ số trong $E/m$ và $L/m$. Căn bậc hai bằng $7{,}938 \times 10^{13}\ \mathrm{m^3/s^2}$, và hai nghiệm là $r_p = 7111\ \mathrm{km}$ và $r_a = 10\,648\ \mathrm{km}$. So với mặt đất, đó là độ cao $733\ \mathrm{km}$ và $4270\ \mathrm{km}$. Vệ tinh không bao giờ xuống thấp hơn 733 km, nơi không khí loãng, nên lực cản lên nó nhỏ.

Để kiểm tra, @eq:bound-orbit cho $r \le GM_\oplus/(-E/m) = 17\,759\ \mathrm{km}$, đúng bằng $r_p + r_a$, như phải thế: tổng hai nghiệm của phương trình bậc hai là $-GMm/E$.
:::

## Quỹ đạo tròn và tính ổn định của nó {#sec:circular-orbits}

Ở đáy giếng thế, $r$ không thay đổi. Đặt $\mathrm{d}U_\text{eff}/\mathrm{d}r = 0$:
$$ -\frac{L^2}{mr^3} + \frac{GMm}{r^2} = 0, \qquad r_0 = \frac{L^2}{GMm^2}. $$ {#eq:circular-radius}
Với mỗi $L$ có một quỹ đạo tròn. Bạn cũng có thể tìm nó từ các lực, như trong @fig:circular. Trên một đường tròn bán kính $R$ với tốc độ góc $\omega = \dot\theta$, @eq:polar-acceleration cho gia tốc $-R\omega^2\,\hat{\mathbf{r}}$, hướng về tâm.

::: figure fig:circular {fig=m1-12-circular width=0.55 alt="Một đường tròn quanh một chấm ở tâm. Một vật trên đường tròn có một mũi tên F chỉ về tâm và một mũi tên v_c dọc theo đường tròn. Bán kính r0 được đánh dấu từ tâm đến vật."}
Giản đồ lực của một vật khối lượng $m$ trên quỹ đạo tròn bán kính $r_0$ quanh tâm có $GM$. Lực duy nhất là lực hấp dẫn, độ lớn $GMm/r_0^2$, hướng về tâm. Vận tốc $v_c$ hướng theo tiếp tuyến.
:::

::: derivation der:circular-orbit (Quỹ đạo tròn)
Trên một đường tròn bán kính $R$, định luật 2 Newton theo $\hat{\mathbf{r}}$, cùng với @eq:kepler-force, có dạng $-mR\omega^2 = -GMm/R^2$. Khối lượng $m$ triệt tiêu:
$$ \omega^2 R^3 = GM. $$ {#eq:circular-omega}
Chu kì là $T = 2\pi/\omega$, nên $\omega^2 = 4\pi^2/T^2$ và
$$ T^2 = \frac{4\pi^2 R^3}{GM}. $$ {#eq:circular-period}
Đây là @eq:kepler-third-circular, giờ được suy ra từ mô hình.
:::

::: derivation der:circular-speed (Tốc độ quỹ đạo tròn)
Tốc độ trên đường tròn là $v_c = \omega R$. Với @eq:circular-omega, $v_c^2 = \omega^2R^2 = GM/R$:
$$ v_c = \sqrt{\frac{GM}{R}}. $$ {#eq:circular-speed}
:::

Ở mặt đất, tốc độ quỹ đạo tròn là $\sqrt{GM_\oplus/R_\oplus} = 7{,}905\ \mathrm{km/s}$, tốc độ vũ trụ cấp I. Ở độ cao 300 km, nó bằng 7,726 km/s, và chu kì là 90,5 phút. Năng lượng của một quỹ đạo tròn là $E_\text{min} = U_\text{eff}(r_0) = \tfrac12 m v_c^2 - GMm/r_0 = -GMm/(2r_0)$: động năng có độ lớn bằng một nửa độ lớn của thế năng.

Đường tròn có ổn định không? Hãy cho vật một cú đẩy nhỏ theo phương xuyên tâm. Khi đó đường năng lượng của nó nằm cao hơn một chút so với đáy giếng thế trong @fig:effective-potential. Vậy $r$ dao động quanh $r_0$, như một viên bi trong cái bát. Đường tròn là ổn định. Độ cong của đáy giếng cho biết $r$ dao động nhanh đến mức nào. Lấy đạo hàm $U_\text{eff}$ hai lần và dùng $L^2 = GMm^2r_0$:
$$ U_\text{eff}''(r_0) = \frac{3L^2}{mr_0^4} - \frac{2GMm}{r_0^3} = \frac{GMm}{r_0^3}. $$
Một vật khối lượng $m$ trong một giếng có độ cong $U''$ dao động với tần số góc $\kappa$, trong đó $\kappa^2 = U''/m$ (Chương 6), nên $\kappa^2 = GM/r_0^3 = \omega^2$. Vậy $r$ giảm rồi tăng trở lại một lần trong đúng thời gian của một vòng. Mỗi vòng, vật ở gần tâm nhất một lần, tại cùng một góc, và quỹ đạo bị nhiễu nhẹ vẫn khép kín. Đó là dấu hiệu đầu tiên của đường elip. Với một lực giảm nhanh hơn hoặc chậm hơn $1/r^2$ một chút, hai chu kì khác nhau một chút, và điểm gần tâm nhất dịch đi một chút sau mỗi vòng. Mục 12.4 vẽ một quỹ đạo như vậy trong @fig:precession.

@fig:ueff-family cho thấy giếng thế phụ thuộc vào $L$ như thế nào. Với động lượng góc lớn hơn, hàng rào đẩy cực tiểu ra một $r_0$ lớn hơn và làm giếng nông hơn. Với $L = 0$ không có hàng rào và không có giếng: vật rơi vào tâm.

::: figure fig:ueff-family {fig=m1-12-ueff-family width=0.75 alt="Đồ thị thế năng hiệu dụng theo r với bốn giá trị của L. Với L = 0, đường cong giảm không giới hạn khi về gần r = 0. Với ba giá trị kia, nó có một cực tiểu rồi tăng nhanh gần r = 0; L càng lớn, cực tiểu càng xa ra ngoài và càng cao."}
Thế năng hiệu dụng với bốn giá trị của $L$, trong hệ đơn vị có $GMm = 1$ và $m = 1$. Với $L = 0$, chỉ có lực hút, và không có gì ngăn vật rơi. Với $L = 0{,}7$, 1 và 1,3, hàng rào tạo ra một giếng, mà cực tiểu của nó dời ra $r_0 = L^2$ và nâng lên $-1/(2L^2)$ khi $L$ tăng.
:::

::: check chk:effective-potential
1. Một vật có $U_\text{eff}(r) = E$ tại $r = 2R$ và tại $r = 6R$. Nó có bị giữ lại không? $r_p$ và $r_a$ bằng bao nhiêu? Bán trục lớn bằng bao nhiêu?
2. Tìm tốc độ quỹ đạo tròn và chu kì của một vệ tinh ở độ cao 1000 km so với mặt đất.
3. Chứng tỏ rằng trên một quỹ đạo tròn, động năng bằng $-\tfrac12$ lần thế năng, và năng lượng toàn phần bằng $\tfrac12$ lần thế năng.
4. Một vật có $E < 0$ và $L = 0$. Mô tả chuyển động của nó. Khi nào @eq:bound-orbit trở thành một đẳng thức?
:::
