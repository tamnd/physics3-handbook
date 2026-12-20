---
title: Năng lượng quỹ đạo
source: content/M1-mechanics/12-orbits/06-orbital-energy.md
source_hash: "d5d2ad08"
translator: agent:m1ch12
reviewed_by: ""
---

Các kĩ sư hiếm khi giải phương trình quỹ đạo. Họ làm việc với năng lượng. Một con số, bán trục lớn, xác định năng lượng của một quỹ đạo, và năng lượng cho tốc độ ở mỗi điểm. Từ một kết quả đó suy ra tốc độ cần để thoát, cách rẻ nhất để chuyển giữa hai quỹ đạo, và quy tắc lạ trong tiêu đề của phần cuối: muốn đuổi kịp, hãy chạy chậm lại.

## Năng lượng và kích thước của quỹ đạo {#sec:energy-size}

Ở Mục 12.3, các điểm quay lui của một quỹ đạo liên kết là hai nghiệm của phương trình bậc hai @eq:turning-points. Tổng hai nghiệm của $Er^2 + GMm\,r - L^2/(2m) = 0$ là $-GMm/E$. Hai nghiệm là $r_p$ và $r_a$, và $r_p + r_a = 2a$.

::: derivation der:orbit-energy-axis (Năng lượng xác định bán trục lớn)
Từ tổng hai nghiệm, $2a = r_p + r_a = -GMm/E$, nên
$$ E = -\frac{GMm}{2a}. $$ {#eq:orbit-energy-axis}
:::

Năng lượng chỉ phụ thuộc vào $a$. Tâm sai và động lượng góc không xuất hiện. Mọi elip có cùng $a$ đều có cùng năng lượng, cũng như chúng có cùng chu kì theo @eq:kepler-third-law. Với một đường tròn, $a = r_0$, và @eq:orbit-energy-axis cho năng lượng $-GMm/(2r_0)$ của Mục 12.3. Trong một hệ hai vật, $GMm$ là $Gm_1m_2$ và năng lượng là năng lượng của chuyển động quanh khối tâm chung.

Bây giờ thay @eq:orbit-energy-axis vào năng lượng $\tfrac12 mv^2 - GMm/r$ của @eq:orbit-energy và giải ra tốc độ.

::: derivation der:vis-viva (Phương trình vis-viva)
Đặt $\tfrac12 mv^2 - GMm/r = -GMm/(2a)$. Chia cho $\tfrac12 m$:
$$ v^2 = GM\left( \frac{2}{r} - \frac{1}{a} \right). $$ {#eq:vis-viva}
:::

Đây là **phương trình vis-viva**. Tên này là tiếng Latin, nghĩa là "lực sống", tên cũ của $mv^2$. Nó cho tốc độ ở mỗi khoảng cách $r$ của một quỹ đạo chỉ từ $a$. @fig:same-a-orbits cho thấy ba quỹ đạo có cùng $a$ và một đường cong tốc độ duy nhất mà chúng dùng chung. Trên một đường tròn, $r = a$ và nó cho $v^2 = GM/a$, tốc độ quỹ đạo tròn. Ở điểm cận tâm và điểm viễn tâm, nó cho hai tốc độ cực trị. Sao chổi Halley có $q = 0{,}575\ \mathrm{au}$ và $a = 17{,}93\ \mathrm{au}$. @eq:vis-viva cho $55{,}1\ \mathrm{km/s}$ ở điểm cận nhật và $0{,}90\ \mathrm{km/s}$ ở điểm viễn nhật. Tỉ số hai tốc độ là $61$, bằng tỉ số các khoảng cách, đúng như định luật diện tích đòi hỏi.

::: figure fig:same-a-orbits {fig=m1-12-same-a-orbits width=1.0 alt="Two panels. Left: a circle and two ellipses, e = 0.5 and e = 0.8, all with the same semi-major axis and one focus F; the more eccentric ellipse reaches closer to F and farther from it. Right: one falling curve of speed against distance, v over v_c against r over a. Dots on it mark where each orbit is nearest and farthest: the circle at the single point 1, 1, the ellipse e = 0.5 between 0.5 and 1.5, and e = 0.8 between 0.2 and 1.8."}
Ba quỹ đạo có cùng bán trục lớn $a$ quanh một tiêu điểm $F$. (a) Đường tròn $e = 0$ và hai elip $e = 0{,}5$ và $e = 0{,}8$ có cùng năng lượng $-GMm/(2a)$ và cùng chu kì. (b) @eq:vis-viva cho một đường cong duy nhất của tốc độ $v$ theo khoảng cách $r$ cho cả ba quỹ đạo, với $v_c = \sqrt{GM/a}$. Mỗi quỹ đạo dùng phần đường cong giữa $r_p$ và $r_a$ của nó (các chấm). Quỹ đạo có tâm sai lớn hơn đi nhanh hơn ở điểm cận tâm và chậm hơn ở điểm viễn tâm.
:::

Trước khi dùng các công thức này, hãy kiểm tra đơn vị của chúng. Một công thức vật lí có đơn vị sai thì sai, dù các con số của nó thế nào.

::: derivation der:orbit-units (Đơn vị của các công thức quỹ đạo)
Từ $F = Gm_1m_2/r^2$, hằng số $G$ có đơn vị $\mathrm{N\,m^2/kg^2} = \mathrm{m^3\,kg^{-1}\,s^{-2}}$. Vậy $GM$ có đơn vị $\mathrm{m^3/s^2}$. Khi đó $a^3/(GM)$ có đơn vị $\mathrm{s^2}$, bình phương của một thời gian, như trong @eq:kepler-third-law. Và $GM/r$ có đơn vị $\mathrm{m^2/s^2}$, bình phương của một tốc độ, như trong @eq:circular-speed và @eq:vis-viva.
:::

::: lean der:orbit-units
Lean kiểm tra phép suy ra này với các thứ nguyên độ dài L, khối lượng M và thời gian T của Physlib. Một lực nhân với một diện tích rồi chia cho bình phương của một khối lượng, $(\mathrm{M\,L\,T^{-2}})\,\mathrm{L^2}/\mathrm{M^2}$, có thứ nguyên $\mathrm{L^3\,M^{-1}\,T^{-2}}$ của $G$. Nhân với một khối lượng, ta được $\mathrm{L^3\,T^{-2}}$, thứ nguyên của $GM$. Lập phương của một độ dài chia cho thứ nguyên đó là $\mathrm{T^2}$, và $\mathrm{L^3\,T^{-2}}$ chia cho một độ dài là $(\mathrm{L/T})^2$. Lean làm việc với thứ nguyên, không làm việc với đơn vị SI, nên các tên $\mathrm{N}$, $\mathrm{m}$, $\mathrm{kg}$ và $\mathrm{s}$ không có trong phát biểu của nó.
:::

## Thoát {#sec:escape}

Ở Mục 12.3, một quỹ đạo với $E < 0$ là quỹ đạo liên kết, và một quỹ đạo với $E \ge 0$ đi ra xa vô cùng. Với $E = \tfrac12 mv^2 - GMm/r$, điều kiện $E \ge 0$ là $v^2 \ge 2GM/r$. Đây là tốc độ thoát $v_\text{esc} = \sqrt{2GM/r}$ của @der:escape-speed ở Chương 11. Thế năng hiệu dụng cho thấy vì sao điều kiện này đúng với mọi hướng phóng, miễn là đường đi không đâm vào vật ở tâm.

::: derivation der:orbit-escape-energy (Một quỹ đạo có năng lượng bằng không hoặc dương thì thoát)
Xét $E \ge 0$ và $L \ne 0$. Theo @eq:effective-potential, $U_\text{eff}(r) < 0$ với mọi $r > L^2/(2GMm^2)$. Ở đó $\tfrac12 m\dot r^2 = E - U_\text{eff}(r) > 0$, nên $\dot r$ không bao giờ bằng không. Một vật đi ra ngoài quá khoảng cách này thì không bao giờ quay lại, và $r$ tăng không giới hạn. Theo @eq:eccentricity-energy, $E \ge 0$ cho $e \ge 1$: quỹ đạo là một parabol hoặc một hypebol. Trên một đường tròn bán kính $r$, @eq:circular-speed cho $v_c^2 = GM/r$, nên
$$ v_\text{esc} = \sqrt2\,v_c. $$ {#eq:escape-circular}
:::

Thoát là một điều kiện về năng lượng, không phải về hướng ngắm. Ở bề mặt Trái Đất, tốc độ thoát là $11{,}18\ \mathrm{km/s}$. Trạm Vũ trụ Quốc tế chuyển động với tốc độ $7{,}66\ \mathrm{km/s}$ ở $r = 6795\ \mathrm{km}$, nơi tốc độ thoát là $10{,}83\ \mathrm{km/s}$. Một tàu rời trạm chỉ cần thêm $3{,}17\ \mathrm{km/s}$ theo chiều chuyển động. Xét về tốc độ, bước lên quỹ đạo đã là phần lớn quãng đường đến lúc thoát.

Quy tắc này cũng đúng quanh Mặt Trời. Ở $1\ \mathrm{au}$, tốc độ thoát khỏi Mặt Trời là $42{,}1\ \mathrm{km/s}$. Trái Đất đã chuyển động với tốc độ $29{,}8\ \mathrm{km/s}$. Một tàu thăm dò rời Trái Đất theo chiều chuyển động của Trái Đất chỉ cần thêm $12{,}3\ \mathrm{km/s}$, so với Trái Đất và ở xa nó, để rời Hệ Mặt Trời. @fig:escape-speeds vẽ cả hai trường hợp.

::: figure fig:escape-speeds {fig=m1-12-escape-speeds width=1.0 alt="Two graphs of speed against distance from the centre, each with two falling curves: the circular speed v_c and, higher by a factor root 2, the escape speed. Left, around the Earth: a shaded band for the Earth, and at the space station, close outside it, dots at 7.66 and 10.83 km/s with an arrow of 3.17 km/s between them. Right, around the Sun: at the Earth, 1 au, dots at 29.8 and 42.1 km/s with an arrow of 12.3 km/s between them."}
Tốc độ quỹ đạo tròn $v_c$ và tốc độ thoát $v_\text{esc} = \sqrt2\,v_c$ (tô màu) theo khoảng cách $r$ đến tâm. (a) Quanh Trái Đất (tô xám). Trạm vũ trụ chuyển động với tốc độ $7{,}66\ \mathrm{km/s}$ và chỉ cần thêm $3{,}17\ \mathrm{km/s}$ để thoát. (b) Quanh Mặt Trời. Trái Đất chuyển động với tốc độ $29{,}8\ \mathrm{km/s}$, và một tàu thăm dò rời đi theo chiều chuyển động này cần thêm $12{,}3\ \mathrm{km/s}$.
:::

## Quỹ đạo chuyển Hohmann {#sec:hohmann}

Một vệ tinh trên một đường tròn bán kính $r_1$ phải chuyển sang một đường tròn bán kính $r_2 > r_1$ quanh cùng một vật. Động cơ của nó có thể thay đổi tốc độ bằng những lần đốt ngắn. Cách nào rẻ nhất, với tổng độ thay đổi tốc độ nhỏ nhất? Năm 1925, Walter Hohmann đề xuất câu trả lời cho phần lớn các trường hợp [@hohmann1960]. Dùng một elip tiếp xúc với đường tròn trong tại điểm cận tâm của nó và với đường tròn ngoài tại điểm viễn tâm, như trên @fig:hohmann-transfer. Đây là **quỹ đạo chuyển Hohmann**.

::: figure fig:hohmann-transfer {fig=m1-12-hohmann-transfer width=0.6 interactive=hohmann-transfer alt="A dot at the centre with two circles around it, a small one and one two and a half times as large. A coloured half ellipse goes from the point P on the right of the small circle, over the top, to the point A on the left of the large circle; the other half of the ellipse is dashed. A short arrow at P points up, along the motion, and a shorter arrow at A points down, also along the motion."}
Một quỹ đạo chuyển Hohmann từ một đường tròn bán kính $r_1$ sang một đường tròn bán kính $r_2 = 2{,}5\,r_1$. Một lần đốt $\Delta v_1$ theo chiều chuyển động tại $P$ đưa tàu lên elip chuyển (tô màu), có điểm cận tâm $P$ và điểm viễn tâm $A$. Nửa vòng sau, lần đốt thứ hai $\Delta v_2$ tại $A$ lại biến quỹ đạo thành đường tròn. Trên trang web, bạn đặt $r_2/r_1$; elip, hai lần đốt và thời gian bay thay đổi theo.
:::

Elip chuyển có $r_p = r_1$ và $r_a = r_2$, nên bán trục lớn của nó là $a_t = (r_1 + r_2)/2$. Phương trình vis-viva cho tốc độ của nó tại $P$ và $A$. Các tốc độ quỹ đạo tròn là $\sqrt{GM/r_1}$ và $\sqrt{GM/r_2}$. Hai lần đốt bù các hiệu số:
$$ \Delta v_1 = \sqrt{\frac{GM}{r_1}}\left( \sqrt{\frac{2r_2}{r_1 + r_2}} - 1 \right), \qquad \Delta v_2 = \sqrt{\frac{GM}{r_2}}\left( 1 - \sqrt{\frac{2r_1}{r_1 + r_2}} \right). $$ {#eq:hohmann}
Cả hai lần đốt đều theo chiều chuyển động. Chuyến bay kéo dài nửa chu kì của elip, $t = \pi\sqrt{a_t^3/(GM)}$.

::: example ex:hohmann-geo (Từ một quỹ đạo thấp lên quỹ đạo địa tĩnh)
Một vệ tinh ở trên một đường tròn cao 300 km so với mặt đất, tại $r_1 = 6678\ \mathrm{km}$. Nó phải lên quỹ đạo địa tĩnh của Mục 12.7, tại $r_2 = 42\,164\ \mathrm{km}$. Tìm hai lần đốt và thời gian bay. Dùng $GM_\oplus = \const[4]{GM_E}$.

Các tốc độ quỹ đạo tròn là $7{,}726\ \mathrm{km/s}$ và $3{,}075\ \mathrm{km/s}$. Elip chuyển có $a_t = 24\,421\ \mathrm{km}$. @eq:vis-viva cho các tốc độ của nó:
$$ v_P = \sqrt{GM_\oplus\left( \frac{2}{r_1} - \frac{1}{a_t} \right)}, \qquad v_A = \sqrt{GM_\oplus\left( \frac{2}{r_2} - \frac{1}{a_t} \right)}, $$
bằng $10{,}152\ \mathrm{km/s}$ và $1{,}608\ \mathrm{km/s}$. Vậy $\Delta v_1 = 2{,}426\ \mathrm{km/s}$, $\Delta v_2 = 1{,}467\ \mathrm{km/s}$, và tổng là $3{,}893\ \mathrm{km/s}$. Chuyến bay kéo dài $\pi\sqrt{a_t^3/(GM_\oplus)} = 18\,990\ \mathrm{s}$, tức 5,3 giờ. @fig:hohmann-geo vẽ chuyến bay theo đúng tỉ lệ.

Lần đốt thứ hai nhỏ hơn, dù tàu chậm nhất tại $A$. Ở đó tốc độ quỹ đạo tròn cũng nhỏ. Một lần phóng thật lên quỹ đạo địa tĩnh còn phải xoay mặt phẳng quỹ đạo về mặt phẳng xích đạo, và việc này tốn thêm.
:::

::: figure fig:hohmann-geo {fig=m1-12-hohmann-geo width=0.5 alt="The Earth to scale at the centre, with a circle close outside it for the low orbit 300 km up and a large circle, more than six times as wide, for the geostationary orbit. A half ellipse in colour goes from the right side of the low orbit, over the top, to the left side of the large circle. An arrow along the orbit at the start of the half ellipse is the first burn, Delta v_1, and a shorter arrow at its end is the second burn, Delta v_2."}
Quỹ đạo chuyển của @ex:hohmann-geo theo đúng tỉ lệ, từ một lần chạy của chương trình sims/M1/hohmann. Tàu đi một vòng trên quỹ đạo thấp và thực hiện lần đốt thứ nhất $2{,}426\ \mathrm{km/s}$. Nó bay tự do $18\,990\ \mathrm{s}$ trên nửa elip, và thực hiện lần đốt thứ hai $1{,}467\ \mathrm{km/s}$ tại $42\,164\ \mathrm{km}$. Độ dài của các mũi tên tỉ lệ với các lần đốt.
:::

Cũng hai lần đốt ấy đưa một tàu thăm dò từ Trái Đất đến Sao Hỏa, với Mặt Trời là tâm và các đường tròn bán kính $1\ \mathrm{au}$ và $1{,}524\ \mathrm{au}$. @eq:hohmann cho $\Delta v_1 = 2{,}95\ \mathrm{km/s}$ và $\Delta v_2 = 2{,}65\ \mathrm{km/s}$, so với các tốc độ quỹ đạo tròn quanh Mặt Trời. Chuyến bay kéo dài 259 ngày. Sao Hỏa phải ở đầu kia của elip khi tàu đến đó. Trong 259 ngày, Sao Hỏa đi được $136^\circ$ trên quỹ đạo của nó, nên lúc phóng nó phải ở trước Trái Đất $44^\circ$. Điều đó xảy ra một lần trong mỗi chu kì giao hội 780 ngày. Đó là lí do các sứ mệnh đến Sao Hỏa khởi hành trong những cửa sổ cách nhau khoảng 26 tháng.

## Muốn đuổi kịp, hãy chạy chậm lại {#sec:catch-up}

Bây giờ hãy trả lời câu hỏi của ô Dự đoán ở phần mở đầu. Một vệ tinh trên một đường tròn bán kính $r$ đốt động cơ về phía trước và tăng thêm một tốc độ nhỏ $\delta v$. Theo @eq:vis-viva, quỹ đạo mới của nó có $a$ lớn hơn. Điểm đốt là điểm cận tâm của elip mới. Nửa vòng sau, vệ tinh ở điểm viễn tâm, cao hơn trước khoảng $4r\,\delta v/v$, và chậm hơn trước khoảng $3\,\delta v$. Chu kì của nó cũng dài hơn. Vậy một vệ tinh tăng tốc để đuổi một tàu ở phía trước trên cùng đường tròn sẽ lên cao hơn, chậm hơn và tụt lại xa hơn.

Muốn đuổi kịp, hãy đốt về phía sau. Quỹ đạo mới nhỏ hơn, với chu kì ngắn hơn. Sau một số nguyên vòng, vệ tinh trở lại điểm đốt, ở phía trước chỗ mà lẽ ra nó đã ở. Ở đó nó đốt về phía trước một lượng như cũ và trở lại đường tròn. @fig:catch-up vẽ một vòng của một quỹ đạo chỉnh pha như vậy.

::: figure fig:catch-up {fig=m1-12-catch-up width=0.55 alt="A circle, the common orbit, with a dot A on its right side and a dot B a little farther along it, counterclockwise. A coloured ellipse touches the circle at A from inside and dips below it on the left. A short arrow at A points backward, against the motion. A small mark on the left shows the dip of the ellipse below the circle."}
Đuổi kịp trên một quỹ đạo tròn. Mục tiêu $B$ ở phía trước tàu đuổi $A$ trên cùng đường tròn. $A$ đốt về phía sau và rơi xuống elip nhỏ hơn (tô màu), có điểm viễn tâm tại điểm đốt. Chu kì của nó ngắn hơn, nên sau một vòng nó gặp $B$ ở đó. Độ sâu của elip được vẽ lớn gấp 100 lần.
:::

::: example ex:catch-up (Thu hẹp khoảng cách 50 km)
Một tàu chở hàng ở trên quỹ đạo tròn $r = 6778\ \mathrm{km}$, ở sau một trạm vũ trụ $50\ \mathrm{km}$ trên cùng quỹ đạo. Nó phải gặp trạm sau một vòng. Tìm lần đốt.

Tốc độ quỹ đạo tròn là $v = \sqrt{GM_\oplus/r} = 7{,}669\ \mathrm{km/s}$, và chu kì là $T = 5553{,}5\ \mathrm{s}$. Trạm đi 50 km trong $6{,}52\ \mathrm{s}$, nên quỹ đạo chỉnh pha phải có chu kì $T' = T - 6{,}52\ \mathrm{s}$. Theo @eq:kepler-third-law, $a \propto T^{2/3}$, nên
$$ a' = r\left( \frac{T'}{T} \right)^{2/3}, $$
nhỏ hơn $r$ một lượng $5{,}31\ \mathrm{km}$. Với @eq:vis-viva tại điểm đốt, tốc độ ở đó là $v' = \sqrt{GM_\oplus(2/r - 1/a')}$, nhỏ hơn $v$ một lượng $3{,}0\ \mathrm{m/s}$. Vậy tàu đốt về phía sau $3{,}0\ \mathrm{m/s}$, nửa vòng sau thì xuống thấp hơn đường tròn $10{,}6\ \mathrm{km}$, và gặp trạm sau một vòng. Ở đó nó đốt về phía trước $3{,}0\ \mathrm{m/s}$.
:::

::: check chk:orbital-energy
1. Hai vệ tinh có cùng $a$. Một vệ tinh ở trên một đường tròn, vệ tinh kia trên một elip với $e = 0{,}5$. Vệ tinh nào có năng lượng lớn hơn? Vệ tinh nào có chu kì dài hơn?
2. Một vật ở $r = a$ trên một elip. Chứng tỏ rằng tốc độ của nó ở đó bằng tốc độ quỹ đạo tròn tại $r = a$, dù $e$ bằng bao nhiêu.
3. Tìm tốc độ thoát từ bề mặt Mặt Trăng, với $GM = 4{,}905 \times 10^{12}\ \mathrm{m^3/s^2}$ và $R = 1737\ \mathrm{km}$.
4. Một quỹ đạo chuyển Hohmann đi vào trong, từ $r_2$ đến $r_1 < r_2$. Hai lần đốt là về phía trước hay về phía sau?
:::
