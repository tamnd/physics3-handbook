---
title: Thế năng hấp dẫn
source: content/M1-mechanics/11-gravitation/04-gravitational-potential-energy.md
source_hash: "350aa628"
translator: agent:m1ch11
reviewed_by: ""
---

Ném một hòn đá thẳng lên cao, nó sẽ rơi trở lại. Ném nhanh hơn, nó lên cao hơn rồi cũng rơi trở lại. Theo thế năng $mgy$ của Chương 6 thì mãi mãi như vậy: ném với tốc độ nào, hòn đá cũng quay về. Nhưng $mgy$ chỉ đúng ở gần mặt đất, nơi trường là đều. Ở xa, trường giảm theo $1/r^2$, và mỗi mét lên thêm lại tốn ít năng lượng hơn mét trước đó. Vậy có thể có một tốc độ mà với nó hòn đá không bao giờ trở lại. Để tìm tốc độ ấy, ta cần thế năng ứng với định luật hấp dẫn đầy đủ, và ta tìm nó từ công của lực.

## Công của lực hấp dẫn

Đặt một vật khối lượng $M$ ở gốc tọa độ: một chất điểm, hoặc một quả cầu có khối lượng riêng chỉ phụ thuộc vào khoảng cách đến tâm (@sec:shell-theorem). Một vật nhỏ khối lượng $m$ ở vị trí $\mathbf{r}$, bên ngoài quả cầu, chịu lực của @eq:gravitation,
$$ \mathbf{F} = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} . $$
Vật đi từ một điểm A cách tâm $r_A$ đến một điểm B cách tâm $r_B$, theo một đường đi bất kì. Chia đường đi thành các bước nhỏ $\mathrm{d}\mathbf{r}$. Chỉ phần của bước dọc theo $\hat{\mathbf{r}}$ làm thay đổi $r$, và $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{r} = \mathrm{d}r$. Vậy trên mỗi bước, lực thực hiện [[work]]
$$ \mathbf{F}\cdot\mathrm{d}\mathbf{r} = -\frac{GMm}{r^2}\,\mathrm{d}r . $$
Một bước đi ngang qua bán kính, trên một mặt cầu quanh tâm, không sinh công. @fig:work-integral-steps vẽ một đường đi được chia thành những bước như vậy. Công từ A đến B là
$$ W_{A\to B} = -\int_{r_A}^{r_B} \frac{GMm}{r^2}\,\mathrm{d}r = GMm\left(\frac{1}{r_B} - \frac{1}{r_A}\right) . $$ {#eq:work-gravitation}
Trong kết quả này không còn dấu vết nào của đường đi, chỉ còn khoảng cách của hai điểm đầu và cuối. Vậy lực hấp dẫn là một [[conservative-force|lực thế]], và nó có thế năng.

::: figure fig:work-integral-steps {fig=m1-11-work-integral-steps width=0.6}
Một đường đi từ A đến B ở gần một khối lượng $M$, được thay bằng các bước nhỏ dọc theo bán kính và ngang qua bán kính. Trên một bước ngang qua bán kính, lực vuông góc với bước và không sinh công. Các bước dọc theo bán kính cộng lại thành độ biến thiên của $r$ từ $r_A$ đến $r_B$, dù đường đi thế nào.
:::

::: derivation der:gravitational-potential-energy (Thế năng của lực hấp dẫn)
Theo định nghĩa của Chương 6, độ biến thiên của thế năng bằng số đối của công của lực: $U(r_B) - U(r_A) = -W_{A\to B}$. Với @eq:work-gravitation,
$$ U(r_B) - U(r_A) = -\frac{GMm}{r_B} + \frac{GMm}{r_A} . $$
Chỉ độ biến thiên của $U$ mới có ý nghĩa, nên ta có thể chọn chỗ $U$ bằng không. Lực tiến về không ở rất xa, nên ta lấy $U = 0$ khi $r_B \to \infty$. Khi đó $-GMm/r_B \to 0$, và với $r_A = r$,
$$ U(r) = -\frac{GMm}{r} . $$ {#eq:gravitational-potential-energy}
Kiểm tra: $F_r = -\mathrm{d}U/\mathrm{d}r = -GMm/r^2$, đúng là thành phần xuyên tâm của lực.
:::

::: lean der:gravitational-potential-energy
Lean kiểm tra @der:gravitational-potential-energy với mọi $G$, $M$ và $m$, với $U(r) = -GMm/r$ và lực xuyên tâm $F_r(s) = -GMm/s^2$. Với $r_A > 0$ và $r_B > 0$, Lean chứng minh rằng $U(r_B) - U(r_A) = -\int_{r_A}^{r_B} F_r\,\mathrm{d}s$, số đối của công của lực, và rằng $U(r) \to 0$ khi $r \to \infty$. Lean cũng chứng minh phép kiểm tra: với $r > 0$, $-\mathrm{d}U/\mathrm{d}r = -GMm/r^2$.
:::

Đây là **thế năng hấp dẫn** của cặp vật. Nó thuộc về cả hai vật, không riêng của vật nhỏ. Nó âm ở mọi khoảng cách hữu hạn, vì gốc thế năng ở vô cùng và lực hướng vào trong: một vật ở rất xa mất thế năng khi nó rơi vào. Cuốn sách này đặt gốc của $U$ ở vô cùng khi dùng định luật hấp dẫn, và ở một độ cao được nêu rõ khi dùng $mgy$ gần mặt đất.

Trên @fig:u-of-r, đường cong $U(r)$ đi lên về phía không, dốc ở gần hành tinh và thoai thoải ở xa. Hệ số góc của nó tại mỗi $r$ bằng độ lớn của lực, $GMm/r^2$.

::: figure fig:u-of-r {fig=m1-11-u-of-r width=0.85}
Thế năng $U = -GMm/r$ của một vật khối lượng $m$ và Trái Đất, theo khoảng cách $r$ đến tâm, với $r \ge R_\oplus$. Đường thẳng là tiếp tuyến tại bề mặt. Hệ số góc của nó là $mg_\text{s}$, nên dọc theo nó $U$ tăng như $mg_\text{s}h$ theo độ cao $h$. Gần mặt đất, đường thẳng và đường cong trùng nhau; tại $h = R_\oplus$, đường thẳng cho độ biến thiên gấp đôi giá trị thật.
:::

## Gần mặt đất: mgh

Nâng vật từ bề mặt, $r = R$, lên độ cao $h$, tức là $r = R + h$. Theo @eq:gravitational-potential-energy, thế năng tăng thêm
$$ \Delta U = \frac{GMm}{R} - \frac{GMm}{R + h} = \frac{GMm}{R^2}\,\frac{h}{1 + h/R} . $$
Trường tại bề mặt là $g_\text{s} = GM/R^2$. Với $h \ll R$, khai triển $1/(1 + h/R)$ thành chuỗi cấp số nhân:
$$ \Delta U = m g_\text{s} h \left(1 - \frac{h}{R} + \frac{h^2}{R^2} - \cdots\right) . $$ {#eq:mgh-series}
Bạn đã biết số hạng đầu: $mg_\text{s}h$ là thế năng của Chương 6. Số hạng tiếp theo cho biết công thức đó đúng đến mức nào: sai số tỉ đối của $mgh$ vào khoảng $h/R$. Với một ngọn đồi cao \qty{1}{km}, sai số này là 0,016 phần trăm. Ở độ cao của Trạm Vũ trụ Quốc tế, nó lên đến vài phần trăm.

::: example ex:lift-to-iss (Năng lượng để nâng một vật lên ISS)
Tìm độ biến thiên của thế năng khi một vật $m = \qty{1.00}{kg}$ đi từ mặt đất lên độ cao $h = \qty{4.20e5}{m}$ của Trạm Vũ trụ Quốc tế (ISS). Dùng $M = \qty{5.972e24}{kg}$ và $R = \const{R_E_mean}$, rồi so sánh với $mg_\text{s}h$.

*Lời giải.* Từ @eq:gravitational-potential-energy,
$$ \Delta U = \frac{GMm\,h}{R\,(R + h)} = \qty{3.87e6}{J} . $$
Trường tại bề mặt là $g_\text{s} = GM/R^2 = \qty{9.82}{m/s^2}$, và công thức của Chương 6 cho $m g_\text{s} h = \qty{4.12e6}{J}$.

*Kiểm tra.* Tỉ số của hai kết quả là $m g_\text{s} h/\Delta U = (R + h)/R = 1 + h/R = 1{,}066$, nên sai số của $mgh$ vào khoảng $h/R$, như @eq:mgh-series cho biết. Các kết quả đã làm tròn cho $4{,}12/3{,}87 = 1{,}06$. Ở đây công thức $mgh$ cho kết quả quá lớn, vì trường ở trên cao yếu hơn $g_\text{s}$. Để đưa vật lên một quỹ đạo ở độ cao này còn cần thêm năng lượng cho tốc độ của nó; Chương 12 tính phần năng lượng đó.
:::

## Thế hấp dẫn

Giống như lực, thế năng của @eq:gravitational-potential-energy tỉ lệ với khối lượng $m$ của vật nhỏ. Chia cho $m$, phần còn lại chỉ phụ thuộc vào vị trí.

::: definition def:gravitational-potential (Thế hấp dẫn)
**Thế hấp dẫn** tại một điểm là thế năng của một vật thử nhỏ đặt tại điểm đó, chia cho khối lượng của vật thử:
$$ \Phi(\mathbf{r}) = \frac{U}{m} , $$
với $\Phi = 0$ ở xa mọi khối lượng. Đơn vị của nó là $\mathrm{J/kg}$, cũng chính là $\mathrm{m^2/s^2}$.
:::

Với một chất điểm hoặc một vật hình cầu khối lượng $M$, ở bên ngoài vật,
$$ \Phi(r) = -\frac{GM}{r} . $$ {#eq:potential-point-mass}
Tại bề mặt Trái Đất, $\Phi = -GM_\oplus/R_\oplus = \qty{-6.26e7}{J/kg}$. Thế của nhiều khối lượng bằng tổng các thế của chúng. Tổng này dễ tính hơn tổng các trường của @eq:gravitation-sum, vì các thế là những con số, không phải vectơ.

Biết thế thì cũng biết trường. Dọc theo một đường thẳng, trường bằng số đối của hệ số góc của $\Phi$: với @eq:potential-point-mass, $g_r = -\mathrm{d}\Phi/\mathrm{d}r = -GM/r^2$. Trong không gian ba chiều, trường bằng số đối của gradient,
$$ \mathbf{g} = -\nabla\Phi = -\left(\frac{\partial\Phi}{\partial x}, \frac{\partial\Phi}{\partial y}, \frac{\partial\Phi}{\partial z}\right) . $$ {#eq:field-from-potential}
Đây là quy tắc của một trường thế trong math3:N2, Chương 12. Các mặt có $\Phi$ không đổi là các mặt đẳng thế. Trường vuông góc với chúng và hướng về phía $\Phi$ thấp hơn. Với một quả cầu, chúng là các mặt cầu đồng tâm với quả cầu. Mặt biển lặng là một mặt đẳng thế của lực hấp dẫn và chuyển động quay của Trái Đất gộp lại, như @sec:g-on-the-earth giải thích.

Bên trong một quả cầu, thế không bằng $-GM/r$. Với một quả cầu đồng nhất bán kính $R$, lấy tích phân trường $g = GMr/R^3$ của @eq:field-uniform-ball từ $r$ ra đến bề mặt, và khớp với giá trị $-GM/R$ tại đó:
$$ \Phi(r) = -\frac{GM}{2R^3}\left(3R^2 - r^2\right), \qquad r \le R . $$ {#eq:potential-uniform-ball}
Tại tâm, $\Phi = -\tfrac32\,GM/R$. Một quả bóng thả vào đường hầm của @fig:tunnel-through-earth mất thế năng $m\,GM/(2R)$ trên đường đến tâm. Vậy nó đến tâm với $\tfrac12 v^2 = GM/(2R)$, tức là $v = \sqrt{GM/R} = \sqrt{g_\text{s}R}$, khoảng \qty{7.9}{km/s}. Đây chính là tốc độ lớn nhất của dao động ở @sec:shell-theorem, giờ được tìm lại từ năng lượng.

## Tốc độ vũ trụ cấp II

Bây giờ ta trở lại với hòn đá được ném lên. Nó chuyển động gần một hành tinh khối lượng $M$, mà ta coi là đứng yên, và không chịu lực nào ngoài lực hút của hành tinh. Cơ năng của nó không đổi:
$$ E = \tfrac12 m v^2 - \frac{GMm}{r} . $$ {#eq:energy-gravity}
@fig:potential-well-earth vẽ thế năng dưới dạng một giếng thế, với ba giá trị của $E$. Động năng không bao giờ âm, nên vật chỉ có thể ở những chỗ có $U(r) \le E$. Nếu $E < 0$, đường $E$ cắt đường cong $U$ tại $r = GMm/(-E)$, và vật không bao giờ đi xa hơn khoảng cách này. Nó liên kết với hành tinh. Nếu $E \ge 0$, đường $E$ nằm trên đường cong ở mọi $r$, và không gì ngăn vật đi ra xa mãi mãi.

::: figure fig:potential-well-earth {fig=m1-11-potential-well-earth width=0.85}
Giếng thế của Trái Đất: $U(r) = -GMm/r$ ở bên ngoài bề mặt. Một vật có năng lượng $E_1 < 0$ chỉ đi ra được đến khoảng cách mà đường năng lượng của nó cắt đường cong; nó ở trạng thái liên kết. Một vật có $E = 0$ đến vô cùng với tốc độ bằng không. Một vật có $E_2 > 0$ đến vô cùng với động năng $E_2$. Tại mỗi $r$, động năng bằng khoảng cách giữa đường $E$ và đường cong.
:::

::: derivation der:escape-speed (Tốc độ vũ trụ cấp II)
Một vật ở cách tâm một khoảng $r$ có tốc độ $v$. Năng lượng @eq:energy-gravity của nó không âm khi và chỉ khi
$$ \tfrac12 m v^2 \ge \frac{GMm}{r}, \qquad \text{that is} \qquad v^2 \ge \frac{2GM}{r} . $$
Vậy vật thoát ra được khi tốc độ của nó ít nhất bằng
$$ v_\text{esc} = \sqrt{\frac{2GM}{r}} . $$ {#eq:escape-speed}
:::

Tốc độ nhỏ nhất này là **tốc độ vũ trụ cấp II** ứng với khoảng cách $r$, còn gọi là tốc độ thoát. Nó không phụ thuộc vào khối lượng của vật, cũng không phụ thuộc vào hướng của vận tốc, vì điều kiện về năng lượng không chứa hai yếu tố đó. Một vật ném thẳng lên với tốc độ $v_\text{esc}$ và một vật ném ngang với tốc độ $v_\text{esc}$ đều thoát ra, nếu đường đi theo phương ngang không chạm mặt đất. Đường đi của chúng khác nhau, như @fig:escape-directions cho thấy với ba hướng. Vật ném thẳng lên đi ra xa trên một đường thẳng. Chương 12 chứng tỏ rằng vật ném ngang chuyển động trên một parabol, và một vật có năng lượng nhỏ hơn thì chuyển động trên một đường elip. Tốc độ thoát bằng $\sqrt2$ lần tốc độ của quỹ đạo tròn ở cùng $r$. Ở sát mặt đất, tốc độ quỹ đạo tròn đó là $\sqrt{g_\text{s}R_\oplus}$, như ở @sec:law-of-gravitation.

::: figure fig:escape-directions {fig=m1-11-escape-directions width=1.0 alt="(a) Một hành tinh vẽ như một đĩa bán kính R, và ba đường đi bắt đầu từ đỉnh của nó với tốc độ vũ trụ cấp II: một đường thẳng lên, một đường nghiêng 45 độ so với phương thẳng đứng và một đường sang ngang. Đường thẳng lên là một đường thẳng; hai đường kia cong sang phải và ra xa hành tinh. Không vật nào quay lại. (b) Đồ thị tốc độ, theo đơn vị tốc độ vũ trụ cấp II ở mặt đất, theo khoảng cách đến tâm, từ R đến 3 R. Tốc độ trên ba đường đi nằm trên một đường cong, căn bậc hai của R chia cho r, giảm xuống 0,577 tại 3 R."}
Ba vật rời đỉnh một hành tinh với tốc độ vũ trụ cấp II: thẳng lên, nghiêng $45^\circ$ so với phương thẳng đứng, và sang ngang. (a) Đường đi của chúng khác nhau, nhưng không vật nào quay lại. (b) Năng lượng không phụ thuộc vào hướng, nên ở mỗi khoảng cách $r$ ba vật có cùng tốc độ, $v_\text{esc}\sqrt{R/r}$. Ở mỗi khoảng cách, ba kí hiệu nằm chồng lên nhau.
:::

::: example ex:escape-earth-moon (Tốc độ thoát khỏi Trái Đất và khỏi Mặt Trăng)
Tìm tốc độ thoát từ bề mặt Trái Đất, với $M = \qty{5.972e24}{kg}$ và $R = \const{R_E_mean}$, và từ bề mặt Mặt Trăng, với $M_\text{M} = \qty{7.35e22}{kg}$ và $R_\text{M} = \qty{1.737e6}{m}$.

*Lời giải.* Với Trái Đất, @eq:escape-speed cho
$$ v_\text{esc} = \sqrt{\frac{2GM}{R}} = \qty{11.2}{km/s} . $$
Với Mặt Trăng,
$$ v_\text{M} = \sqrt{\frac{2GM_\text{M}}{R_\text{M}}} = \qty{2.38}{km/s} . $$

*Kiểm tra.* Tốc độ quỹ đạo tròn tại bề mặt Trái Đất là \qty{7.9}{km/s}, và $\sqrt2 \times 7{,}9 = 11{,}2$. Tốc độ thoát khỏi Mặt Trăng chưa bằng một phần tư tốc độ thoát khỏi Trái Đất. Đó là một lí do khiến một tàu đổ bộ có thể rời Mặt Trăng chỉ với một tên lửa nhỏ. Một tên lửa thật cần nhiều hơn $v_\text{esc}$, vì nó phải bay lên qua không khí và động cơ của nó cháy trong nhiều phút, chứ không phải trong một khoảnh khắc.
:::

@fig:escape-speed-bodies cho tốc độ thoát của các hành tinh và của Mặt Trăng. Chúng trải từ khoảng \qty{1}{km/s} với Sao Diêm Vương đến khoảng \qty{60}{km/s} với Sao Mộc.

::: figure fig:escape-speed-bodies {fig=m1-11-escape-speed-bodies width=0.85}
Tốc độ thoát từ bề mặt các hành tinh, Mặt Trăng và Sao Diêm Vương, trên thang lôgarit, lấy từ bảng số liệu các hành tinh của NASA [@williams2026]. Mỗi giá trị là $\sqrt{2GM/R}$, với khối lượng của thiên thể và bán kính của nó ở xích đạo. Trái Đất cần \qty{11.2}{km/s}, Mặt Trăng \qty{2.4}{km/s} và Sao Mộc \qty{59.5}{km/s}.
:::

::: check chk:gravitational-potential-energy
1. Một vật bắt đầu từ trạng thái nghỉ ở rất xa Trái Đất và rơi xuống bề mặt Trái Đất. Nó đến nơi với tốc độ bao nhiêu, nếu không có không khí?
2. Thế năng của một vệ tinh là âm. Điều đó có nghĩa là động năng của nó cũng âm không?
3. Chứng tỏ rằng $\Phi$ của @eq:potential-uniform-ball cho trường $g = GMr/R^3$ bên trong quả cầu.
4. Hành tinh X có cùng khối lượng riêng với Trái Đất và bán kính gấp đôi. Tốc độ thoát của nó so với tốc độ vũ trụ cấp II của Trái Đất thế nào?
:::
