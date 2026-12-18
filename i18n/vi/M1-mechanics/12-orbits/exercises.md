---
title: Bài tập
source: content/M1-mechanics/12-orbits/exercises.md
source_hash: "f913f3df"
translator: agent:m1ch12
reviewed_by: ""
---

Lấy $G = 6{,}674 \times 10^{-11}\ \mathrm{N\,m^2/kg^2}$, $GM_\odot = 1{,}327 \times 10^{20}\ \mathrm{m^3/s^2}$, $GM_\oplus = 3{,}986 \times 10^{14}\ \mathrm{m^3/s^2}$, $R_\oplus = 6371\ \mathrm{km}$ và $1\ \mathrm{au} = 1{,}496 \times 10^{11}\ \mathrm{m}$, trừ khi bài cho khác. Coi vật trung tâm là đứng yên, như trong @mod:kepler-problem.

## Các định luật Kepler

::: exercise exr:venus-period {level=1 kind=computation}
Sao Kim chuyển động trên một quỹ đạo gần tròn với bán trục lớn $a = 0{,}7233\ \mathrm{au}$. Dùng định luật III ở dạng tỉ số như trong @ex:mars-period, lấy quỹ đạo của Trái Đất làm mốc, để tìm chu kì của Sao Kim tính bằng ngày. So sánh với chu kì đo được là 224,70 ngày.
:::

::: exercise exr:ganymede-jupiter {level=1 kind=data source=horizons2026}
Ganymede, vệ tinh lớn nhất của Sao Mộc, chuyển động trên một quỹ đạo gần tròn bán kính $1{,}070 \times 10^6\ \mathrm{km}$ với chu kì 7,155 ngày [@horizons2026]. (a) Tìm $GM$ của Sao Mộc từ @eq:kepler-third-circular. (b) Tìm khối lượng của Sao Mộc. (c) Khối lượng đó gấp bao nhiêu lần khối lượng Trái Đất, $5{,}972 \times 10^{24}\ \mathrm{kg}$?
:::

::: exercise exr:mercury-apsides {level=1 kind=computation}
Sao Thủy đến gần Mặt Trời nhất ở $0{,}3075\ \mathrm{au}$ tại điểm cận nhật và ra xa nhất ở $0{,}4667\ \mathrm{au}$ tại điểm viễn nhật, như trên @fig:exr-mercury-apsides. Tìm (a) $a$ và $e$, (b) $b$ và $p$, (c) tỉ số $v_p/v_a$ của tốc độ tại hai điểm đó, và (d) chu kì của nó tính bằng ngày. Ở câu (d), dùng định luật III với $a$ thay cho $r$.
:::

::: figure fig:exr-mercury-apsides {fig=m1-12-exr-mercury-apsides width=0.5 alt="An ellipse that is visibly not a circle. The Sun sits on the long axis, to the right of the centre. Dashed lines along the axis mark the short distance r_p from the Sun to the right end and the long distance r_a from the Sun to the left end."}
Quỹ đạo của Sao Thủy trong @exr:mercury-apsides, vẽ đúng tỉ lệ. Mặt Trời $S$ ở một tiêu điểm, và $C$ là tâm của elip.
:::

## Lực xuyên tâm

::: exercise exr:free-body-areas {level=1 kind=derivation}
Một vật chuyển động không chịu lực nào, với vận tốc không đổi $\mathbf{v}$, trên một đường thẳng cách điểm $O$ một khoảng $d$ (@fig:exr-free-body-areas). Các chấm $P_0$ đến $P_4$ là vị trí của nó sau những khoảng thời gian bằng nhau $\Delta t$. Chứng tỏ rằng các tam giác $OP_0P_1$, $OP_1P_2$, v.v. có diện tích bằng nhau, và tìm diện tích quét được trong mỗi giây. Chứng tỏ rằng kết quả của bạn khớp với @eq:areal-velocity.
:::

::: figure fig:exr-free-body-areas {fig=m1-12-exr-free-body-areas width=0.8 alt="A point O below a horizontal straight line. Five dots on the line, equally spaced, mark the body at equal steps of time, and an arrow v along the line shows its velocity. Lines join O to each dot; the four thin triangles between them are shaded in turn. A dashed line from O meets the line at a right angle and has the length d."}
Một vật tự do và một điểm $O$ nằm ngoài đường đi của nó, cho @exr:free-body-areas. Các chấm cách nhau những khoảng thời gian bằng nhau.
:::

::: exercise exr:earth-areal-rate {level=1 kind=estimation}
Coi quỹ đạo của Trái Đất là một đường tròn bán kính $1{,}496 \times 10^{11}\ \mathrm{m}$ mà Trái Đất đi hết một vòng trong 365,26 ngày. (a) Ước lượng diện tích mà đoạn thẳng nối Mặt Trời với Trái Đất quét được mỗi giây. (b) Kiểm tra giá trị đó bằng $\tfrac12 rv$ với tốc độ quỹ đạo $29{,}78\ \mathrm{km/s}$. (c) Tìm động lượng góc của Trái Đất đối với Mặt Trời, với $m = 5{,}97 \times 10^{24}\ \mathrm{kg}$.
:::

## Thế năng hiệu dụng

::: exercise exr:comet-bound {level=2 kind=computation}
Một sao chổi ở cách Mặt Trời $1{,}50\ \mathrm{au}$ và chuyển động với tốc độ $34{,}0\ \mathrm{km/s}$, theo hướng hợp với đường nối Mặt Trời và sao chổi góc 60°. (a) Tìm năng lượng của nó trên một đơn vị khối lượng. Sao chổi có bị giữ lại không? (b) Dùng @eq:turning-points để tìm khoảng cách nhỏ nhất và lớn nhất của nó đến Mặt Trời. (c) Tìm $a$, $e$ và chu kì của quỹ đạo.
:::

::: exercise exr:spring-orbit {level=3 kind=derivation}
Một vật khối lượng $m$ trượt trên một mặt bàn nằm ngang nhẵn. Một lò xo có chiều dài tự nhiên bằng không nối nó với một điểm cố định $O$ trên mặt bàn, nên $\mathbf{F} = -k\mathbf{r}$. (a) Viết thế năng hiệu dụng, như vẽ trên @fig:exr-spring-orbit, và chứng tỏ rằng mọi quỹ đạo đều là quỹ đạo liên kết. (b) Tìm bán kính $r_c$ của quỹ đạo tròn ứng với một giá trị $L$ cho trước. (c) Tìm tần số góc $\omega_r$ của các dao động nhỏ theo phương bán kính quanh $r_c$, và so sánh nó với tốc độ góc $\dot\theta$ trên đường tròn. Tỉ số đó cho bạn biết gì về hình dạng của quỹ đạo?
:::

::: figure fig:exr-spring-orbit {fig=m1-12-exr-spring-orbit width=0.5 alt="A graph of energy against r. A dashed curve falls from the top near r = 0, a dashed parabola rises from zero, and their sum is a solid U-shaped well with its lowest point at r_c. A horizontal line E cuts the well at two points, r_1 and r_2."}
Thế năng hiệu dụng của một vật gắn với lò xo, cho @exr:spring-orbit. Các đường nét đứt là hàng rào $L^2/(2mr^2)$ và thế năng lò xo $\tfrac12 kr^2$. Một mức $E$ cắt giếng thế tại hai điểm quay lui.
:::

## Hình dạng của quỹ đạo

::: exercise exr:conic-force-law {level=2 kind=derivation}
Đây là bài toán ngược mà Newton đã giải. Một vật chuyển động trên đường conic $r = p/(1 + e\cos\theta)$ dưới tác dụng của một lực xuyên tâm hướng từ tiêu điểm, với động lượng góc $L$. Dùng phương trình Binet cho một lực bất kì trong @sec:binet, $u'' + u = -m f(1/u)/(L^2u^2)$, để tìm $f(r)$. Kết quả của bạn có phụ thuộc vào $e$ không?
:::

::: exercise exr:eccentricity-vector-satellite {level=2 kind=context}
Một trạm theo dõi cho biết vệ tinh ở vị trí $\mathbf{r} = (7000, 0)\ \mathrm{km}$ tính từ tâm Trái Đất và có vận tốc $\mathbf{v} = (1{,}00; 7{,}80)\ \mathrm{km/s}$, cả hai trong mặt phẳng quỹ đạo. (a) Tìm vectơ tâm sai bằng @eq:eccentricity-vector, và hướng của điểm cận tâm. (b) Tìm $p$, $r_p$ và $r_a$. (c) Không khí ở độ cao 200 km đủ dày để kéo một vệ tinh rơi xuống trong vài ngày. Quỹ đạo này có luôn ở trên độ cao đó không?
:::

::: exercise exr:hyperbola-turn {level=2 kind=computation}
Một tàu vũ trụ bay qua một hành tinh trên một hypebol với $e = 1{,}5$, như trên @fig:exr-hyperbola-turn. (a) Ở xa hành tinh, $r$ tiến ra vô cùng. Dùng @eq:orbit để tìm góc $\theta_\infty$ của các tiệm cận, đo từ điểm cận tâm. (b) Chứng tỏ rằng hành tinh làm hướng chuyển động quay một góc $\delta = 2\arcsin(1/e)$, và tìm $\delta$. (c) Tâm sai nào cho góc quay 90°?
:::

::: figure fig:exr-hyperbola-turn {fig=m1-12-exr-hyperbola-turn width=0.5 alt="One branch of a hyperbola that bends around a focus F on its right. Two dashed straight lines, the asymptotes, cross at a point to the right of F. The body comes in from the lower left along one asymptote and leaves toward the upper left along the other. An angle mark delta at the crossing shows how far the direction of motion turns."}
Một lần bay qua trên hypebol với $e = 1{,}5$, cho @exr:hyperbola-turn. Hành tinh ở tiêu điểm $F$. Hướng chuyển động quay một góc $\delta$ bằng góc giữa hai tiệm cận.
:::

::: exercise exr:circle-through-centre {level=3 kind=derivation}
Một vật chuyển động trên một đường tròn bán kính $R$ đi qua tâm lực $O$, như trên @fig:exr-circle-through-centre. Đây là Mệnh đề 7 của Quyển 1 của *Principia*. (a) Dùng góc vuông tại $P$ để chứng tỏ rằng $r = 2R\cos\theta$, với $\theta$ đo từ đường kính $OD$. (b) Tìm lực xuyên tâm $f(r)$ bằng phương trình Binet cho một lực bất kì. (c) Tìm tốc độ theo $r$. Điều gì xảy ra khi vật đến gần $O$?
:::

::: figure fig:exr-circle-through-centre {fig=m1-12-exr-circle-through-centre width=0.5 alt="A circle that passes through the point O on its left. Its centre C and the far point D lie on the diameter through O. A body P on the upper part of the circle is joined to O by a line of length r, at the angle theta to the diameter; the line from P to D meets OP at a right angle."}
Một quỹ đạo tròn đi qua tâm lực, cho @exr:circle-through-centre. Góc tại $P$ trong tam giác $OPD$ là góc vuông, vì $OD$ là một đường kính.
:::
