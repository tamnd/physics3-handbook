---
title: Lời giải
source: content/M1-mechanics/12-orbits/solutions.md
source_hash: "f16ecbe2"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:keplers-laws
1. $a = (r_p + r_a)/2 = 10\,000\ \mathrm{km}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}3$. Khi đó $b = a\sqrt{1 - e^2} = 9539\ \mathrm{km}$ và $p = a(1 - e^2) = 9100\ \mathrm{km}$.
2. $T = a^{3/2}$ tính bằng năm khi $a$ tính bằng đơn vị thiên văn: $17{,}9^{3/2} = 75{,}7$ năm. Chu kì trung bình đo được gần 76 năm.
3. Theo @eq:kepler-third-circular, $T^2/a^3 = 4\pi^2/(GM)$, nên $M$ tỉ lệ nghịch với $T^2/a^3$. Ngôi sao có khối lượng bằng một phần tư khối lượng Mặt Trời.
4. Một đường tròn có Mặt Trời dời khỏi tâm một khoảng thích hợp cho đúng mọi hiệu ứng bậc nhất theo $e$, như các tốc độ khác nhau và các khoảng cách khác nhau. Elip chỉ khác đường tròn đó ở bậc $e^2 \approx 0{,}009$, ở độ dẹt của nó. Khi đổi ra các hướng nhìn từ Trái Đất, các hiệu ứng bậc này cỡ vài phút góc: quá nhỏ với số liệu chính xác đến 10 phút góc, nhưng lớn hơn sai số của số liệu của Tycho.
:::

::: answer chk:central-forces
1. (a) Xuyên tâm. (b) Xuyên tâm: sợi dây kéo đĩa trượt về phía cái chốt. (c) Không xuyên tâm: trọng lực hướng xuống ở mọi điểm, không hướng về điểm ném, và nó có mômen đối với điểm đó.
2. Tại cả hai đầu của trục lớn, vận tốc vuông góc với bán kính, nên @eq:apsides cho $v_a = v_p r_p/r_a = 55{,}1\ \mathrm{km/s} \times 0{,}575/35{,}3 = 0{,}898\ \mathrm{km/s}$.
3. Trong những khoảng thời gian bằng nhau, vật đi được những đoạn dài bằng nhau trên đường thẳng của nó. Các tam giác được quét có đáy là các đoạn này, và chúng có cùng chiều cao: khoảng cách từ điểm cố định đến đường thẳng. Vậy chúng có diện tích bằng nhau. Đây là định luật diện tích với lực bằng không, một lực xuyên tâm đối với mọi điểm.
4. $v_p/v_a = r_a/r_p = 7100/6700 = 1{,}060$, nên ở điểm cận tâm nó nhanh hơn 6,0 phần trăm.
:::

::: answer chk:effective-potential
1. Nó có hai điểm quay lui, nên nó bị giữ lại, với $r_p = 2R$ và $r_a = 6R$. Bán trục lớn là $a = (r_p + r_a)/2 = 4R$.
2. Tại $r = 6378{,}1\ \mathrm{km} + 1000\ \mathrm{km} = 7378{,}1\ \mathrm{km}$, $v_c = \sqrt{GM_\oplus/r} = 7{,}350\ \mathrm{km/s}$, và $T = 2\pi r/v_c = 6307\ \mathrm{s} = 105{,}1\ \mathrm{min}$.
3. Trên một đường tròn, $mv^2/r = GMm/r^2$, nên động năng là $\tfrac12 mv^2 = GMm/(2r)$. Thế năng là $U = -GMm/r$, nên động năng bằng $-\tfrac12 U$ và năng lượng toàn phần bằng $U - \tfrac12 U = \tfrac12 U$.
4. Với $L = 0$ không có hàng rào, và vật chuyển động trên một đường thẳng qua tâm. Nó đi lên đến khoảng cách $GMm/(-E)$, dừng lại ở đó trong một khoảnh khắc rồi rơi trở lại về phía tâm. @eq:bound-orbit trở thành đẳng thức tại điểm cao nhất đó, nơi $\dot r = 0$ và động năng bằng không.
:::

::: answer chk:orbit-shape
1. Với $u = (1 + e\cos\theta)/p$, $u'' = -e\cos\theta/p$, nên $u'' + u = 1/p$. Đây là @eq:binet với $1/p = GMm^2/L^2$.
2. $r_p = p/(1 + e) = 7000\ \mathrm{km}$, $r_a = p/(1 - e) = 13\,000\ \mathrm{km}$ và $a = p/(1 - e^2) = 10\,000\ \mathrm{km}$. Đây là các số của @chk:keplers-laws, câu 1.
3. $e = \lvert 0{,}81 - 1 \rvert = 0{,}19$. Điểm phóng là điểm viễn tâm, và khoảng cách nhỏ nhất là $r_p = a(1 - e) = r_0(1 - e)/(2 - k^2) = 0{,}81\,r_0/1{,}19 = 0{,}681\,r_0$. Với $r_0 = 6678\ \mathrm{km}$, khoảng cách này là 4546 km, nhỏ hơn bán kính Trái Đất: vật chạm đất.
4. Với tốc độ đó, $E = \tfrac12 mv^2 - GMm/r = 0$, nên @eq:eccentricity-energy cho $e = 1$: một parabol. Năng lượng phụ thuộc vào tốc độ và vào $r$, không phụ thuộc vào hướng của vận tốc, nên mọi hướng đều cho một parabol. Ngoại lệ duy nhất là phóng thẳng lên hoặc thẳng xuống, với $L = 0$, khi đó vật chuyển động trên một đường thẳng.
:::

## Bài tập

::: answer exr:venus-period
$T = 224{,}69\ \mathrm{d}$, khớp với giá trị đo được 224,70 ngày đến 0,01 ngày.
:::

::: solution exr:venus-period
Như trong @ex:mars-period, $T = T_\oplus (a/a_\oplus)^{3/2}$. Ở đây $0{,}7233^{3/2} = 0{,}615\,15$, nên $T = 365{,}256\ \mathrm{d} \times 0{,}615\,15 = 224{,}69\ \mathrm{d}$.
:::

::: answer exr:ganymede-jupiter
(a) $GM = 1{,}266 \times 10^{17}\ \mathrm{m^3/s^2}$. (b) $M = 1{,}896 \times 10^{27}\ \mathrm{kg}$. (c) Khoảng 318 lần khối lượng Trái Đất.
:::

::: solution exr:ganymede-jupiter
(a) Trong hệ SI, $r = 1{,}070 \times 10^9\ \mathrm{m}$ và $T = 7{,}155 \times 86\,400\ \mathrm{s} = 6{,}182 \times 10^5\ \mathrm{s}$. Khi đó $GM = \frac{4\pi^2 r^3}{T^2} = \frac{39{,}48 \times 1{,}225 \times 10^{27}}{3{,}822 \times 10^{11}} = 1{,}266 \times 10^{17}\ \mathrm{m^3/s^2}$. (b) $M = GM/G = 1{,}896 \times 10^{27}\ \mathrm{kg}$. Giá trị từ việc theo dõi các tàu vũ trụ là $1{,}898 \times 10^{27}\ \mathrm{kg}$ [@horizons2026]. Khoảng chênh 0,1 phần trăm nằm trong sai số làm tròn $r$ đến bốn chữ số, vì $r$ có mặt dưới dạng $r^3$. (c) $1{,}896 \times 10^{27}/5{,}972 \times 10^{24} = 317{,}5$.
:::

::: answer exr:mercury-apsides
(a) $a = 0{,}3871\ \mathrm{au}$ và $e = 0{,}2056$. (b) $b = 0{,}3788\ \mathrm{au}$ và $p = 0{,}3707\ \mathrm{au}$. (c) $v_p/v_a = 1{,}518$. (d) $T = 87{,}97\ \mathrm{d}$.
:::

::: solution exr:mercury-apsides
(a) $a = (r_p + r_a)/2 = 0{,}7742/2 = 0{,}3871\ \mathrm{au}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}1592/0{,}7742 = 0{,}2056$. (b) @eq:semi-minor-axis cho $b = 0{,}3871\sqrt{1 - 0{,}04228} = 0{,}3788\ \mathrm{au}$, và @eq:ellipse-polar cho $p = a(1 - e^2) = 0{,}3707\ \mathrm{au}$. Trục nhỏ chỉ ngắn hơn trục lớn 2 phần trăm, dù Mặt Trời cách tâm $ae = 0{,}080\ \mathrm{au}$. (c) Theo @eq:apsides, $v_p/v_a = r_a/r_p = 0{,}4667/0{,}3075 = 1{,}518$. (d) $T = 365{,}256\ \mathrm{d} \times 0{,}3871^{3/2} = 87{,}97\ \mathrm{d}$. Chu kì đo được là 87,97 ngày.
:::

::: answer exr:free-body-areas
Mỗi tam giác có diện tích $\tfrac12 d\,v\,\Delta t$, nên đoạn thẳng từ $O$ quét được $\tfrac12 dv$ mỗi giây. Đó chính là $L/(2m)$, vì $L = mvd$.
:::

::: solution exr:free-body-areas
Vật đi được cùng một quãng đường $v\,\Delta t$ trong mỗi bước, nên mỗi tam giác có một cạnh đáy dài $v\,\Delta t$ trên đường thẳng. Mọi tam giác đều có đỉnh thứ ba tại $O$, nên chúng có cùng chiều cao $d$. Diện tích mỗi tam giác là $\tfrac12 \times v\,\Delta t \times d$. Động lượng góc đối với $O$ là $\lvert \mathbf{r} \times m\mathbf{v} \rvert = mvd$, vì $d$ là cánh tay đòn của động lượng. Vậy $L/(2m) = \tfrac12 vd$, đúng như @eq:areal-velocity. Lực bằng không là một lực xuyên tâm với $f(r) = 0$, nên định luật diện tích phải đúng. Newton bắt đầu chứng minh định luật này từ chính trường hợp đó (@fig:newton-prop1).
:::

::: answer exr:earth-areal-rate
(a) $2{,}23 \times 10^{15}\ \mathrm{m^2/s}$. (b) $\tfrac12 rv = 2{,}23 \times 10^{15}\ \mathrm{m^2/s}$, trùng đến 0,02 phần trăm. (c) $L = 2{,}66 \times 10^{40}\ \mathrm{kg\,m^2/s}$.
:::

::: solution exr:earth-areal-rate
(a) Trong một năm, đoạn thẳng quét hết cả hình tròn, có diện tích $\pi r^2 = 7{,}031 \times 10^{22}\ \mathrm{m^2}$. Một năm có $365{,}26 \times 86\,400 = 3{,}156 \times 10^7\ \mathrm{s}$, nên tốc độ quét là $2{,}228 \times 10^{15}\ \mathrm{m^2/s}$. (b) $\tfrac12 \times 1{,}496 \times 10^{11} \times 2{,}978 \times 10^4 = 2{,}228 \times 10^{15}\ \mathrm{m^2/s}$. (c) Theo @eq:areal-velocity, $L = 2m\,\mathrm{d}A/\mathrm{d}t = 2 \times 5{,}97 \times 10^{24} \times 2{,}228 \times 10^{15} = 2{,}66 \times 10^{40}\ \mathrm{kg\,m^2/s}$.
:::

::: answer exr:comet-bound
(a) $E/m = -1{,}34 \times 10^7\ \mathrm{J/kg}$, nên sao chổi bị giữ lại. (b) $1{,}12\ \mathrm{au}$ và $65\ \mathrm{au}$. (c) $a = 33{,}2\ \mathrm{au}$, $e = 0{,}966$ và $T = 191$ năm.
:::

::: solution exr:comet-bound
(a) $r = 2{,}244 \times 10^{11}\ \mathrm{m}$. Số hạng động năng là $\tfrac12 v^2 = 5{,}780 \times 10^8\ \mathrm{J/kg}$ và số hạng thế năng là $-GM_\odot/r = -5{,}914 \times 10^8\ \mathrm{J/kg}$. Tổng của chúng là $E/m = -1{,}34 \times 10^7\ \mathrm{J/kg}$. Nó âm, nên theo @der:bound-orbit sao chổi không thoát ra được. Tổng này là hiệu nhỏ của hai số hạng lớn: chỉ cần tốc độ lớn hơn 1,1 phần trăm là nó thành dương.

(b) Chỉ thành phần của $\mathbf{v}$ vuông góc với bán kính mới góp vào $L$: $L/m = rv\sin 60° = 6{,}607 \times 10^{15}\ \mathrm{m^2/s}$. Chia @eq:turning-points cho $m$ và giải phương trình bậc hai theo $r$. Hai nghiệm là $1{,}674 \times 10^{11}\ \mathrm{m} = 1{,}12\ \mathrm{au}$ và $9{,}77 \times 10^{12}\ \mathrm{m} = 65{,}3\ \mathrm{au}$. Vì $E$ là hiệu nhỏ của hai số hạng lớn, khoảng cách lớn nhất chỉ có khoảng hai chữ số đáng tin.

(c) $a = (r_p + r_a)/2 = 33{,}2\ \mathrm{au}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}966$. Định luật III với $a$ cho $T = 33{,}2^{3/2} = 191$ năm. Sao chổi đi ra xa hơn quỹ đạo của Sao Hải Vương, như một sao chổi họ Halley (@fig:halley).
:::

::: answer exr:conic-force-law
$f(r) = -L^2/(mpr^2)$: một lực hút về tiêu điểm, giảm theo $1/r^2$, với mọi giá trị của $e$.
:::

::: solution exr:conic-force-law
Trên quỹ đạo, $u = 1/r = (1 + e\cos\theta)/p$, nên $u'' = -e\cos\theta/p$ và $u'' + u = 1/p$. Khi đó phương trình Binet cho $-m f/(L^2u^2) = 1/p$, nên
$$ f = -\frac{L^2u^2}{mp} = -\frac{L^2}{mp\,r^2}. $$
Tâm sai không còn trong kết quả. Mọi đường conic quanh một tiêu điểm, đường tròn, elip, parabol và hypebol, đều cần cùng một định luật nghịch đảo bình phương. Với $p = L^2/(GMm^2)$ từ @eq:orbit, $f = -GMm/r^2$, chính là lực hấp dẫn. Mệnh đề 11 của Newton là kết quả này cho elip [@newton1687].
:::

::: answer exr:eccentricity-vector-satellite
(a) $\mathbf{e} = (0{,}0684; -0{,}1370)$, nên $e = 0{,}153$, và điểm cận tâm ở góc $-63{,}5°$ so với trục $x$. (b) $p = 7479\ \mathrm{km}$, $r_p = 6486\ \mathrm{km}$ và $r_a = 8831\ \mathrm{km}$. (c) Không: điểm cận tâm chỉ cao 115 km so với mặt đất.
:::

::: solution exr:eccentricity-vector-satellite
(a) Quỹ đạo nằm trong mặt phẳng $xy$, nên $\mathbf{L} = m\,h\,\hat{\mathbf{z}}$ với $h = xv_y - yv_x = 7{,}0 \times 10^6 \times 7800 = 5{,}46 \times 10^{10}\ \mathrm{m^2/s}$. Khi đó $\mathbf{v} \times \mathbf{L}/m = h\,(v_y; -v_x; 0)$, và $\mathbf{e} = \frac{h}{GM_\oplus}(v_y; -v_x) - (1; 0) = (1{,}0684 - 1; -0{,}1370) = (0{,}0684; -0{,}1370)$. Độ lớn của nó là $e = 0{,}153$, và nó chỉ hướng $\arctan(-0{,}1370/0{,}0684) = -63{,}5°$. Vectơ tâm sai chỉ về điểm cận tâm, nên vệ tinh đã đi qua điểm cận tâm được 63,5°. Tốc độ theo phương bán kính $v_x = +1{,}00\ \mathrm{km/s}$ hướng ra ngoài, điều này khớp: sau điểm cận tâm, $r$ tăng.

(b) $p = h^2/GM_\oplus = 7479\ \mathrm{km}$. Khi đó $r_p = p/(1 + e) = 6486\ \mathrm{km}$ và $r_a = p/(1 - e) = 8831\ \mathrm{km}$.

(c) $r_p - R_\oplus = 115\ \mathrm{km}$. Mỗi vòng, vệ tinh đi vào lớp không khí dày một lần và mất năng lượng ở đó. Quỹ đạo của nó suy giảm nhanh, và nó sớm rơi xuống.
:::

::: answer exr:hyperbola-turn
(a) $\theta_\infty = \pm 131{,}8°$. (b) $\delta = 83{,}6°$. (c) $e = \sqrt2$.
:::

::: solution exr:hyperbola-turn
(a) $r$ tiến ra vô cùng khi $1 + e\cos\theta = 0$, nên $\cos\theta_\infty = -1/e = -0{,}667$ và $\theta_\infty = \pm 131{,}8°$. Vật đi vào theo một tiệm cận và đi ra theo tiệm cận kia.

(b) Ở rất xa, lúc đi vào vật ở góc $-\theta_\infty$ và chuyển động về phía hành tinh, theo $-\hat{\mathbf{r}}$ tại đó. Lúc đi ra vật ở góc $+\theta_\infty$ và chuyển động ra xa, theo $+\hat{\mathbf{r}}$. Hai hướng bán kính lệch nhau $360° - 2\theta_\infty$, nên vận tốc quay một góc $\delta = 180° - (360° - 2\theta_\infty) = 2\theta_\infty - 180°$. Bây giờ viết $\theta_\infty = 90° + \beta$. Khi đó $\cos\theta_\infty = -\sin\beta = -1/e$, nên $\beta = \arcsin(1/e)$ và $\delta = 2\beta = 2\arcsin(1/e)$. Với $e = 1{,}5$, $\delta = 2 \times 41{,}8° = 83{,}6°$.

(c) $\delta = 90°$ đòi hỏi $\arcsin(1/e) = 45°$, nên $e = \sqrt2 = 1{,}414$. Tâm sai nhỏ hơn, tức là bay qua chậm hơn hoặc gần hơn, làm đường đi bị bẻ cong nhiều hơn.
:::

::: answer exr:spring-orbit
(a) $U_\text{eff} = L^2/(2mr^2) + \tfrac12 kr^2$, tăng không giới hạn ở cả hai đầu, nên mỗi quỹ đạo nằm giữa hai điểm quay lui. (b) $r_c^4 = L^2/(mk)$. (c) $\omega_r = 2\sqrt{k/m}$, gấp đôi tốc độ góc $\sqrt{k/m}$ trên đường tròn. Quỹ đạo là một elip khép kín có tâm tại $O$.
:::

::: hint exr:spring-orbit
Lực $-kr$ có thế năng $\tfrac12 kr^2$. Cộng thêm hàng rào $L^2/(2mr^2)$ của @eq:effective-potential. Với câu (c), gần một cực tiểu, chuyển động theo bán kính giống chuyển động của một vật gắn với lò xo có độ cứng $U_\text{eff}''(r_c)$, nên $\omega_r^2 = U_\text{eff}''(r_c)/m$. Để tìm hình dạng, viết phương trình chuyển động theo $x$ và $y$.
:::

::: solution exr:spring-orbit
(a) Với mọi giá trị của $E$, đường $E$ cắt giếng thế tại hai điểm, như trên @fig:exr-spring-orbit, và không có năng lượng nào cho phép vật đi ra vô cùng.

(b) $U_\text{eff}'(r) = -L^2/(mr^3) + kr = 0$ cho $r_c^4 = L^2/(mk)$.

(c) $U_\text{eff}'' = 3L^2/(mr^4) + k$, bằng $3k + k = 4k$ tại $r_c$. Vậy $\omega_r = \sqrt{4k/m} = 2\sqrt{k/m}$. Trên đường tròn, $\dot\theta = L/(mr_c^2) = \sqrt{k/m}$. Bán kính dao động hai chu kì trọn vẹn trong mỗi vòng, nên $r$ nhỏ nhất hai lần và lớn nhất hai lần trong mỗi vòng. Hai vị trí nhỏ nhất cách nhau nửa vòng, như trên một elip có tâm tại $O$, không phải tiêu điểm tại $O$. Các phương trình $m\ddot x = -kx$ và $m\ddot y = -ky$ xác nhận điều đó: $x$ và $y$ dao động với cùng tần số, và đường mà chúng cùng vạch ra là một elip có tâm tại $O$. Lực $-k\mathbf{r}$ và định luật nghịch đảo bình phương là hai lực xuyên tâm duy nhất mà mọi quỹ đạo liên kết đều khép kín (định lí Bertrand, 1873).
:::

::: answer exr:circle-through-centre
(a) $r = 2R\cos\theta$. (b) $f(r) = -8L^2R^2/(mr^5)$, một lực hút giảm theo $1/r^5$. (c) $v = 2LR/(mr^2)$, tăng không giới hạn khi $r$ tiến về không.
:::

::: hint exr:circle-through-centre
Góc nội tiếp chắn nửa đường tròn là góc vuông (Thales). Với $u = \sec\theta/(2R)$, bạn cần $(\sec\theta)'' = 2\sec^3\theta - \sec\theta$. Để tìm tốc độ, dùng $v^2 = \dot r^2 + r^2\dot\theta^2 = (L/m)^2 (u'^2 + u^2)$.
:::

::: solution exr:circle-through-centre
(a) $OD$ là đường kính dài $2R$, nên góc $OPD$ là góc vuông. Trong tam giác vuông $OPD$, $OP = OD\cos\theta$, nên $r = 2R\cos\theta$.

(b) $u = \sec\theta/(2R)$ và $u'' = (2\sec^3\theta - \sec\theta)/(2R)$. Vậy $u'' + u = \sec^3\theta/R = 8R^2u^3$. Phương trình Binet cho một lực bất kì cho $-mf/(L^2u^2) = 8R^2u^3$, nên $f = -8L^2R^2u^5/m = -8L^2R^2/(mr^5)$.

(c) $u' = \sec\theta\tan\theta/(2R)$, và $u'^2 + u^2 = \sec^4\theta/(4R^2) = 4R^2u^4$. Vậy $v = (L/m) \times 2Ru^2 = 2LR/(mr^2)$. Gần $O$, cả tốc độ lẫn lực đều tăng không giới hạn. Không có lực thật nào như vậy, nên mô hình không còn đúng trước khi vật đến $O$.
:::
