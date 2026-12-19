---
title: Lời giải
source: content/M1-mechanics/12-orbits/solutions.md
source_hash: "bf06b9d6"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:keplers-laws
1. $a = (r_p + r_a)/2 = 10\,000\ \mathrm{km}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}3$. Khi đó $b = a\sqrt{1 - e^2} = 9539\ \mathrm{km}$ và $p = a(1 - e^2) = 9100\ \mathrm{km}$.
2. $T = a^{3/2}$ tính bằng năm khi $a$ tính bằng đơn vị thiên văn: $17{,}9^{3/2} = 75{,}7$ năm. Chu kì trung bình đo được gần 76 năm.
3. Theo @eq:kepler-third-circular, $T^2/a^3 = 4\pi^2/(GM)$, nên $M$ tỉ lệ nghịch với $T^2/a^3$. Ngôi sao có khối lượng bằng một phần tư khối lượng Mặt Trời.
4. Một đường tròn có Mặt Trời dời khỏi tâm một khoảng thích hợp cho đúng mọi hiệu ứng bậc nhất theo $e$, như các tốc độ khác nhau và các khoảng cách khác nhau. Elip chỉ khác đường tròn đó ở bậc $e^2 \approx 0{,}009$, ở độ dẹt của nó. Khi đổi ra các hướng nhìn từ Trái Đất, các hiệu ứng bậc này đạt khoảng 8 phút góc. Như vậy là quá nhỏ để thấy trong số liệu chính xác đến 10 phút góc, như trước thời Tycho, nhưng gấp bốn lần sai số 2 phút góc của số liệu của Tycho.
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

::: answer chk:orbit-third-law
1. Khối tâm chung nằm chính giữa hai sao. Hai quỹ đạo là hai elip bằng nhau, quay nửa vòng so với nhau quanh khối tâm chung, nên hai sao luôn ở hai phía đối nhau của nó và cách nó những khoảng bằng nhau.
2. Khối tâm chung cách tâm Pluto $19\,600\ \mathrm{km} \times 0{,}12/1{,}12 = 2100\ \mathrm{km}$. Khoảng cách này lớn hơn bán kính $1188\ \mathrm{km}$, nên khối tâm chung ở ngoài Pluto, và Pluto cũng đung đưa quanh một điểm trong không gian.
3. Định luật có $M + m = 1{,}001\,M$, nên $T$ ngắn hơn theo hệ số $1/\sqrt{1{,}001}$: ngắn hơn 0,05 phần trăm, tức 1 phần 2000.
4. Quỹ đạo của một vệ tinh cho trực tiếp $GM$, từ $a$ và $T$, mà ta đo rất tốt. Để có $M$ bạn phải chia cho $G$, vốn chỉ được biết chính xác đến khoảng 2 phần 100 000. Sai số của $G$ đi vào mọi khối lượng tìm theo cách này.
:::

::: answer chk:orbital-energy
1. Chúng có cùng năng lượng, $E = -GMm/(2a)$, và cùng chu kì, vì cả hai chỉ phụ thuộc vào $a$.
2. Tại $r = a$, @eq:vis-viva cho $v^2 = GM(2/a - 1/a) = GM/a$, bình phương của tốc độ trên quỹ đạo tròn tại $r = a$. Tâm sai không xuất hiện.
3. $v_\text{esc} = \sqrt{2GM/R} = \sqrt{2 \times 4{,}905 \times 10^{12}/(1{,}737 \times 10^6)}\ \mathrm{m/s} = 2{,}38\ \mathrm{km/s}$.
4. Cả hai đều về phía sau. Lần đốt thứ nhất tại $r_2$ làm vật chậm lại, để quỹ đạo mới của nó đi vào đến $r_1$. Tại $r_1$ vật ở điểm cận tâm của elip chuyển và chuyển động nhanh hơn tốc độ trên quỹ đạo tròn ở đó, nên lần đốt thứ hai lại làm nó chậm đi.
:::

::: answer chk:satellites
1. Chu kì là $T = 86\,400\ \mathrm{s}/16 = 5400\ \mathrm{s}$. Định luật thứ ba cho $a = (GM_\oplus T^2/4\pi^2)^{1/3} = 6653\ \mathrm{km}$, nên độ cao là $6653\ \mathrm{km} - 6378\ \mathrm{km} = 274\ \mathrm{km}$ so với xích đạo.
2. Mặt phẳng của mọi quỹ đạo đều đi qua tâm Trái Đất. Một vệ tinh trên bầu trời London, ở vĩ độ $51{,}5^\circ$ bắc, sẽ cần một quỹ đạo có mặt phẳng nghiêng, và khi đó nó sẽ đi lên phía bắc và xuống phía nam một lần trong mỗi vòng. Chỉ một quỹ đạo trong mặt phẳng xích đạo mới giữ được một vệ tinh ở yên trên một điểm.
3. Một lần đốt dọc theo chuyển động nằm trong mặt phẳng quỹ đạo, nên $i$ và $\Omega$ giữ nguyên. Lần đốt thay đổi $a$ và $e$, và cùng với chúng là vị trí của điểm cận tâm $\omega$ và dị thường của trạm.
4. Một quỹ đạo với $i = 98^\circ$ đạt đến vĩ độ $180^\circ - 98^\circ = 82^\circ$, bắc và nam. Vệ tinh bay qua mọi vĩ độ từ $82^\circ$ nam đến $82^\circ$ bắc, gần như toàn bộ Trái Đất.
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
Vật đi được cùng một quãng đường $v\,\Delta t$ trong mỗi bước, nên mỗi tam giác có một cạnh đáy dài $v\,\Delta t$ trên đường thẳng. Mọi tam giác đều có đỉnh thứ ba tại $O$, nên chúng có cùng chiều cao $d$. Diện tích mỗi tam giác là $\tfrac12 \times v\,\Delta t \times d$. Động lượng góc đối với $O$ là $\lvert \mathbf{r} \times m\mathbf{v} \rvert = mvd$, vì $d$ là cánh tay đòn của động lượng. Vậy $L/(2m) = \tfrac12 vd$, đúng như @eq:areal-velocity. Lực bằng không là một lực xuyên tâm với $F(r) = 0$, nên định luật diện tích phải đúng. Newton bắt đầu chứng minh định luật này từ chính trường hợp đó (@fig:newton-prop1).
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
(a) $r = 2{,}244 \times 10^{11}\ \mathrm{m}$. Số hạng động năng là $\tfrac12 v^2 = 5{,}780 \times 10^8\ \mathrm{J/kg}$ và số hạng thế năng là $-GM_\odot/r = -5{,}914 \times 10^8\ \mathrm{J/kg}$. Tổng của chúng là $E/m = -1{,}34 \times 10^7\ \mathrm{J/kg}$. Nó âm, nên theo @der:bound-orbit sao chổi không thoát ra được. Tổng này là hiệu nhỏ của hai số hạng lớn: chỉ cần tốc độ lớn hơn 1,2 phần trăm là nó thành dương.

(b) Chỉ thành phần của $\mathbf{v}$ vuông góc với bán kính mới góp vào $L$: $L/m = rv\sin 60° = 6{,}607 \times 10^{15}\ \mathrm{m^2/s}$. Chia @eq:turning-points cho $m$ và giải phương trình bậc hai theo $r$. Hai nghiệm là $1{,}674 \times 10^{11}\ \mathrm{m} = 1{,}12\ \mathrm{au}$ và $9{,}77 \times 10^{12}\ \mathrm{m} = 65{,}3\ \mathrm{au}$. Vì $E$ là hiệu nhỏ của hai số hạng lớn, khoảng cách lớn nhất chỉ có khoảng hai chữ số đáng tin.

(c) $a = (r_p + r_a)/2 = 33{,}2\ \mathrm{au}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}966$. Định luật III với $a$ cho $T = 33{,}2^{3/2} = 191$ năm. Sao chổi đi ra xa hơn quỹ đạo của Sao Hải Vương, như một sao chổi họ Halley (@fig:halley).
:::

::: answer exr:conic-force-law
$F(r) = -L^2/(mpr^2)$: một lực hút về tiêu điểm, giảm theo $1/r^2$, với mọi giá trị của $e$.
:::

::: solution exr:conic-force-law
Trên quỹ đạo, $u = 1/r = (1 + e\cos\theta)/p$, nên $u'' = -e\cos\theta/p$ và $u'' + u = 1/p$. Khi đó phương trình Binet cho $-m f/(L^2u^2) = 1/p$, nên
$$ F = -\frac{L^2u^2}{mp} = -\frac{L^2}{mp\,r^2}. $$
Tâm sai không còn trong kết quả. Mọi đường conic quanh một tiêu điểm, đường tròn, elip, parabol và hypebol, đều cần cùng một định luật nghịch đảo bình phương. Với $p = L^2/(GMm^2)$ từ @eq:orbit, $F = -GMm/r^2$, chính là lực hấp dẫn. Mệnh đề 11 của Newton là kết quả này cho elip [@newton1687].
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
(a) $r = 2R\cos\theta$. (b) $F(r) = -8L^2R^2/(mr^5)$, một lực hút giảm theo $1/r^5$. (c) $v = 2LR/(mr^2)$, tăng không giới hạn khi $r$ tiến về không.
:::

::: hint exr:circle-through-centre
Góc nội tiếp chắn nửa đường tròn là góc vuông (Thales). Với $u = \sec\theta/(2R)$, bạn cần $(\sec\theta)'' = 2\sec^3\theta - \sec\theta$. Để tìm tốc độ, dùng $v^2 = \dot r^2 + r^2\dot\theta^2 = (L/m)^2 (u'^2 + u^2)$.
:::

::: solution exr:circle-through-centre
(a) $OD$ là đường kính dài $2R$, nên góc $OPD$ là góc vuông. Trong tam giác vuông $OPD$, $OP = OD\cos\theta$, nên $r = 2R\cos\theta$.

(b) $u = \sec\theta/(2R)$ và $u'' = (2\sec^3\theta - \sec\theta)/(2R)$. Vậy $u'' + u = \sec^3\theta/R = 8R^2u^3$. Phương trình Binet cho một lực bất kì cho $-mF/(L^2u^2) = 8R^2u^3$, nên $F = -8L^2R^2u^5/m = -8L^2R^2/(mr^5)$.

(c) $u' = \sec\theta\tan\theta/(2R)$, và $u'^2 + u^2 = \sec^4\theta/(4R^2) = 4R^2u^4$. Vậy $v = (L/m) \times 2Ru^2 = 2LR/(mr^2)$. Gần $O$, cả tốc độ lẫn lực đều tăng không giới hạn. Không có lực thật nào như vậy, nên mô hình không còn đúng trước khi vật đến $O$.
:::

::: answer exr:phobos-mars
(a) $GM = 4{,}283 \times 10^{13}\ \mathrm{m^3/s^2}$ và $M = 6{,}418 \times 10^{23}\ \mathrm{kg}$, khoảng 0,107 khối lượng Trái Đất. (b) $r = 20\,430\ \mathrm{km}$, khoảng 6,0 bán kính Sao Hỏa. (c) Phobos ở bên trong, tại 2,8 bán kính Sao Hỏa. Nó mọc ở phía tây và lặn ở phía đông.
:::

::: solution exr:phobos-mars
(a) @eq:kepler-third-circular cho $GM = 4\pi^2a^3/T^2 = 4\pi^2 (9{,}379 \times 10^6\ \mathrm{m})^3/(27\,576\ \mathrm{s})^2 = 4{,}283 \times 10^{13}\ \mathrm{m^3/s^2}$. Chia cho $G = \const[4]{G}$ để được $M = 6{,}418 \times 10^{23}\ \mathrm{kg}$.

(b) Một vệ tinh ở yên trên một điểm đi một vòng trong mỗi vòng tự quay của Sao Hỏa, $T = 88\,643\ \mathrm{s}$. Khi đó $r = (GMT^2/4\pi^2)^{1/3} = 2{,}043 \times 10^7\ \mathrm{m} = 20\,430\ \mathrm{km}$. Bán kính Sao Hỏa là $3396\ \mathrm{km}$, nên đây là 6,0 bán kính Sao Hỏa.

(c) Phobos ở $9379\ \mathrm{km}$, 2,8 bán kính Sao Hỏa, nằm sâu bên trong quỹ đạo đó. Vậy nó quay nhanh hơn Sao Hỏa tự quay, và nó vượt qua mặt đất bên dưới. Nhìn từ Sao Hỏa, nó mọc ở phía tây và lặn ở phía đông, ngược với chuyển động của Mặt Trời và các ngôi sao. Nó đi hết một vòng bầu trời trong $1/(1/27\,576 - 1/88\,643)\ \mathrm{s} = 40\,040\ \mathrm{s}$, khoảng 11 giờ.
:::

::: answer exr:binary-speeds
(a) $a_1 = 4{,}40 \times 10^6\ \mathrm{km}$, $a_2 = 6{,}60 \times 10^6\ \mathrm{km}$ và $a = 1{,}100 \times 10^7\ \mathrm{km} = 0{,}0735\ \mathrm{au}$. (b) $3{,}32$ lần khối lượng Mặt Trời. (c) Sao 1 có 1,99 và sao 2 có 1,33 lần khối lượng Mặt Trời. Sao 1, sao chậm hơn, là sao nặng hơn.
:::

::: solution exr:binary-speeds
(a) Mỗi sao đi hết đường tròn của nó một lần trong $T = 4{,}00\ \mathrm{d} = 345\,600\ \mathrm{s}$, nên $a_1 = v_1T/(2\pi) = 4{,}40 \times 10^9\ \mathrm{m}$ và $a_2 = v_2T/(2\pi) = 6{,}60 \times 10^9\ \mathrm{m}$. Hai sao ở hai phía đối nhau của $C$, nên khoảng cách giữa chúng là $a = a_1 + a_2 = 1{,}100 \times 10^{10}\ \mathrm{m}$.

(b) @eq:kepler-third-law cho $G(m_1 + m_2) = 4\pi^2a^3/T^2 = 4{,}40 \times 10^{20}\ \mathrm{m^3/s^2}$. Chia cho $GM_\odot = \const[4]{GM_sun}$: tổng khối lượng là $3{,}32\,M_\odot$.

(c) Khối tâm cho $m_1a_1 = m_2a_2$, nên $m_1/m_2 = a_2/a_1 = v_2/v_1 = 1{,}5$. Khi đó $m_1 = 3{,}32\,M_\odot \times 1{,}5/2{,}5 = 1{,}99\,M_\odot$ và $m_2 = 1{,}33\,M_\odot$. Sao nặng hơn chuyển động trên đường tròn nhỏ hơn, với tốc độ thấp hơn.
:::

::: answer exr:reboost
(a) $\Delta v_1 = 0{,}563\ \mathrm{m/s}$ và $\Delta v_2 = 0{,}563\ \mathrm{m/s}$, tổng cộng $1{,}13\ \mathrm{m/s}$, cách nhau nửa vòng quỹ đạo (46,5 min). (b) $v\,\delta r/(4r) = 0{,}564\ \mathrm{m/s}$ cho mỗi lần đốt, tổng cộng $1{,}13\ \mathrm{m/s}$: $0{,}56\ \mathrm{m/s}$ cho mỗi kilômét, như quy tắc nói.
:::

::: solution exr:reboost
(a) Với $r_1 = 6795\ \mathrm{km}$, $r_2 = 6797\ \mathrm{km}$ và $GM_\oplus = \const[4]{GM_E}$, tốc độ trên quỹ đạo tròn là $v = 7659\ \mathrm{m/s}$. @eq:hohmann cho $\Delta v_1 = 0{,}563\ \mathrm{m/s}$ và $\Delta v_2 = 0{,}563\ \mathrm{m/s}$, nên tổng là $1{,}13\ \mathrm{m/s}$. Hai lần đốt cách nhau nửa chu kì của elip chuyển, $46{,}5\ \mathrm{min}$. Hai lần đốt chỉ khác nhau ở chữ số thứ năm, vì hai đường tròn gần như bằng nhau.

(b) Đặt $r_2 = r + \delta r$ và $r_1 = r$. Khi đó $2r_2/(r_1 + r_2) = (2r + 2\delta r)/(2r + \delta r) \approx 1 + \delta r/(2r)$, và căn bậc hai của nó xấp xỉ $1 + \delta r/(4r)$. Vậy $\Delta v_1 \approx v\,\delta r/(4r)$. Lần đốt thứ hai cho cùng kết quả đến bậc nhất. Mỗi lần đốt là $7659\ \mathrm{m/s} \times 2\ \mathrm{km}/(4 \times 6795\ \mathrm{km}) = 0{,}564\ \mathrm{m/s}$, và tổng $v\,\delta r/(2r)$ là $1{,}13\ \mathrm{m/s}$. Tức là $0{,}56\ \mathrm{m/s}$ cho mỗi kilômét nâng lên, quy tắc của @sec:iss.
:::

::: answer exr:drag-speeds-up
(a) $\mathrm{d}r/\mathrm{d}t = -2Fr/(mv)$. (b) $\mathrm{d}v/\mathrm{d}t = F/m$. (c) Trọng lực có thành phần $2F$ dọc theo chuyển động trên đường xoắn ốc, gấp đôi lực cản. (d) $F/m = 3{,}9 \times 10^{-7}\ \mathrm{m/s^2}$, khoảng $4{,}0 \times 10^{-8}$ của $g$, và tốc độ tăng $0{,}034\ \mathrm{m/s}$ mỗi ngày.
:::

::: hint exr:drag-speeds-up
(a) Lấy đạo hàm $E = -GMm/(2r)$ theo $t$ và đặt kết quả bằng $-Fv$. Dùng $GM = v^2r$ trên đường tròn. (b) Lấy đạo hàm $v = \sqrt{GM/r}$. (c) Trên đường xoắn ốc, vận tốc hướng vào trong một chút, hợp với đường tròn một góc nhỏ $\lvert\dot r\rvert/v$.
:::

::: solution exr:drag-speeds-up
(a) $\mathrm{d}E/\mathrm{d}t = (GMm/2r^2)\,\dot r = -Fv$. Với $GM = v^2r$, ta được $\dot r = -2Fr/(mv)$. Quỹ đạo co lại.

(b) $v = \sqrt{GM/r}$, nên $\dot v = -(v/2r)\,\dot r = -(v/2r)(-2Fr/(mv)) = F/m$. Tốc độ tăng đúng với tốc độ mà riêng lực cản sẽ làm vật chậm đi. Động năng tăng $Fv$ mỗi giây trong khi thế năng giảm $2Fv$, nên năng lượng tổng giảm $Fv$, bằng công suất của lực cản.

(c) Vận tốc hướng vào trong so với đường tròn một góc nhỏ $\gamma = \lvert\dot r\rvert/v = 2Fr/(mv^2)$. Trọng lực, có độ lớn $mv^2/r$, hướng vào tâm, nên thành phần của nó dọc theo vận tốc là $(mv^2/r)\gamma = 2F$, hướng về phía trước. Hợp lực dọc theo chuyển động là $2F - F = F$, hướng về phía trước. Trọng lực sinh công lên vật khi nó xoắn ốc vào trong, và lực cản chỉ lấy đi một nửa công đó.

(d) Tại $r = 6795\ \mathrm{km}$, tốc độ là $v = 7659\ \mathrm{m/s}$, và $\lvert\dot r\rvert = 60\ \mathrm{m}/86\,400\ \mathrm{s} = 6{,}9 \times 10^{-4}\ \mathrm{m/s}$. Từ (a), $F/m = \lvert\dot r\rvert v/(2r) = 3{,}9 \times 10^{-7}\ \mathrm{m/s^2}$. Trong một ngày, tốc độ tăng $3{,}9 \times 10^{-7}\ \mathrm{m/s^2} \times 86\,400\ \mathrm{s} = 0{,}034\ \mathrm{m/s}$.
:::

::: answer exr:mars-lab-speeds
(a) $r_p = 1{,}381\,38\ \mathrm{au}$ và $r_a = 1{,}666\,00\ \mathrm{au}$. (b) $v_p = 26{,}50\ \mathrm{km/s}$ và $v_a = 21{,}97\ \mathrm{km/s}$. (c) $v_p/v_a = 1{,}2060 = r_a/r_p$. (d) Khoảng $1\ \mathrm{m/s}$.
:::

::: solution exr:mars-lab-speeds
(a) $r_p = a(1 - e) = 1{,}381\,38\ \mathrm{au}$ và $r_a = a(1 + e) = 1{,}666\,00\ \mathrm{au}$.

(b) Với $GM_\odot = \const[6]{GM_sun}$ và $1\ \mathrm{au} = \const[7]{au}$, @eq:vis-viva cho $v_p = 26{,}50\ \mathrm{km/s}$ và $v_a = 21{,}97\ \mathrm{km/s}$.

(c) Tỉ số các tốc độ là $1{,}2060$, và $r_a/r_p = (1 + e)/(1 - e) = 1{,}2060$. Tại cả hai điểm, vận tốc vuông góc với bán kính, nên định luật diện tích cho $r_pv_p = r_av_a$, như @eq:apsides nói.

(d) Tại điểm cận nhật, $v_p^2 = (GM/a)(1 + e)/(1 - e)$, nên $\delta v_p/v_p = \delta e/(1 - e^2)$. Với $\delta e = 0{,}000\,04$, đại lượng này bằng $4 \times 10^{-5}$ của $v_p$, khoảng $1{,}1\ \mathrm{m/s}$. Độ bất định của $a$, 1 phần triệu, chỉ thêm $0{,}02\ \mathrm{m/s}$.
:::

::: answer exr:pendulum-lab-areas
(a) Tốc độ quét là $\tfrac12(x\dot y - y\dot x) = \tfrac12 AB\omega$, và một phần mười chu kì $2\pi/\omega$ quét được $\pi AB/10$. (b) Với các kích thước đã khớp, mô hình cho $12{,}41$, $24{,}84$, $13{,}84$ và $46{,}06\ \mathrm{cm^2}$. Cả bốn diện tích đo được đều khớp trong phạm vi một độ lệch chuẩn và trong phạm vi 1,1 phần trăm. (c) $9{,}1$, $6{,}1$, $14{,}5$ và $11{,}3\ \mathrm{cm}$.
:::

::: solution exr:pendulum-lab-areas
(a) Diện tích quét quanh $O$ trong một thời gian ngắn $\mathrm{d}t$ bằng một nửa tích có hướng của $\mathbf{r}$ và $\mathrm{d}\mathbf{r}$, nên tốc độ quét là $\tfrac12(x\dot y - y\dot x)$. Với $\dot x = -A\omega\sin\omega t$ và $\dot y = B\omega\cos\omega t$, đại lượng này bằng $\tfrac12 AB\omega(\cos^2\omega t + \sin^2\omega t) = \tfrac12 AB\omega$, một hằng số. Một phần mười chu kì, $2\pi/(10\omega)$, quét được $\tfrac12 AB\omega \times 2\pi/(10\omega) = \pi AB/10$.

(b) Với các kích thước đã khớp trong bảng, các diện tích dự đoán là $12{,}41$, $24{,}84$, $13{,}84$ và $46{,}06\ \mathrm{cm^2}$. Bản ghi cho $12{,}38 \pm 0{,}57$, $24{,}81 \pm 0{,}47$, $13{,}99 \pm 0{,}57$ và $46{,}24 \pm 1{,}09\ \mathrm{cm^2}$. Mỗi giá trị khác dự đoán của nó ít hơn một độ lệch chuẩn và nhiều nhất 1,1 phần trăm. Các kích thước dự định cho $12{,}57$, $25{,}13$, $14{,}14$ và $47{,}12\ \mathrm{cm^2}$, nhiều quá 1 đến 2 phần trăm. Thả bằng tay không cho đúng vòng dự định. Vậy hãy luôn dùng $A$ và $B$ của phép khớp ở bước 2.

(c) Một tiêu điểm cách tâm một khoảng $\sqrt{A^2 - B^2}$: $\sqrt{9{,}96^2 - 3{,}97^2}\ \mathrm{cm} = 9{,}1\ \mathrm{cm}$, rồi $6{,}1\ \mathrm{cm}$, $14{,}5\ \mathrm{cm}$ và $11{,}3\ \mathrm{cm}$. Bản ghi cho tâm cách điểm nghỉ không quá 2 mm, nên dữ liệu loại trừ một tiêu điểm với hệ số 30 hoặc hơn.
:::
