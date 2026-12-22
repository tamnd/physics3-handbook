---
title: Mặt Trăng và Mặt Trời ở xa bao nhiêu?
source: content/A1-astronomy/02-earth-moon-and-sun/04-ems-moon-and-sun-distance.md
source_hash: "a0fe3440"
translator: agent:m1ch12
reviewed_by: ""
---

Khi đã biết kích thước của Trái Đất, người Hy Lạp hỏi tiếp Mặt Trăng và Mặt Trời ở xa bao nhiêu. Aristarchus ở Samos, vào khoảng năm 280 TCN, dùng trăng bán nguyệt và bóng của Trái Đất. Hipparchus, vào khoảng năm 130 TCN, dùng các lần thực. Khoảng cách tới Mặt Trăng mà họ tìm được khá sát, nhưng khoảng cách tới Mặt Trời thì quá nhỏ. Chúng ta đi theo cả hai lập luận và tìm chỗ mỗi lập luận thất bại. Mục này kết thúc với thị sai và tia laser.

## Góc nhỏ

Mọi góc trong mục này đều nhỏ, và góc nhỏ tuân theo một quy tắc đơn giản. Với góc $\theta$ tính bằng radian, cung của đường tròn bán kính $d$ dài $d\theta$. Với góc nhỏ, dây cung thẳng và cung gần như bằng nhau. Vì thế một vật có đường kính $D$ ở khoảng cách $d$ chắn một góc
$$ \theta = \frac{D}{d} , $$ {#eq:ems-small-angle}
tính bằng radian, @fig:ems-small-angle. Góc chính xác là $2\arctan(D/2d)$, và @eq:ems-small-angle lớn hơn nó một phần bằng $\theta^2/12$. Với Mặt Trời hoặc Mặt Trăng, $\theta = \qty{0.009}{rad}$, sai số là 7 phần triệu. Với một góc $\qty{10}{°}$, sai số vẫn dưới 1 phần trăm.

::: figure fig:ems-small-angle {fig=a1-02-small-angle width=0.8}
Quy tắc góc nhỏ. Một vật có đường kính $D$ ở khoảng cách $d$ chắn góc $\theta$. Với góc nhỏ, dây cung $D$ và cung $d\theta$ của đường tròn bán kính $d$ gần như bằng nhau, nên $\theta = D/d$ tính bằng radian. Không theo tỉ lệ.
:::

Mặt Trăng và Mặt Trời đều chắn khoảng nửa độ, $\qty{0.0093}{rad}$. Vì thế đường kính của mỗi thiên thể bằng khoảng $1/107$ khoảng cách tới nó. Bài thực hành lỗ kim ở @sec:ems-shadow-lab đo tỉ số này cho Mặt Trời. Nhưng điều này chỉ cho tỉ số, chứ không cho khoảng cách. Để tìm kích thước của Mặt Trời, chúng ta cần khoảng cách tới nó từ một lập luận khác.

## Aristarchus và trăng bán nguyệt

Aristarchus tìm thấy một góc vuông ở trăng bán nguyệt. Vào lúc trăng bán nguyệt, đường phân chia sáng tối là một đường thẳng. Khi đó đường nối Mặt Trăng với Mặt Trời vuông góc với đường nối Mặt Trăng với Trái Đất, @fig:ems-aristarchus. Vậy Trái Đất, Mặt Trăng và Mặt Trời tạo thành tam giác vuông, với góc vuông ở Mặt Trăng. Nếu bạn đo góc ly giác $E$ giữa Mặt Trời và trăng bán nguyệt, thì
$$ \frac{d_M}{d_\odot} = \cos E , $$ {#eq:ems-aristarchus}
trong đó $d_M$ và $d_\odot$ là khoảng cách từ Trái Đất tới Mặt Trăng và tới Mặt Trời. Aristarchus viết lập luận này trong *On the Sizes and Distances of the Sun and the Moon* (Về kích thước và khoảng cách của Mặt Trời và Mặt Trăng). Ông lấy góc lúc trăng bán nguyệt bằng một phần tư vòng tròn trừ đi một phần ba mươi của một phần tư, $E = \qty{87}{°}$ [@heath1913]. Khi đó $1/\cos\qty{87}{°} = 19{,}1$, và ông kết luận rằng Mặt Trời ở xa gấp 18 đến 20 lần Mặt Trăng. Mặt Trời và Mặt Trăng trông lớn bằng nhau trên bầu trời. Vì thế Mặt Trời cũng lớn gấp 18 đến 20 lần Mặt Trăng.

::: figure fig:ems-aristarchus {fig=a1-02-aristarchus width=1}
Lập luận của Aristarchus. Lúc trăng bán nguyệt, góc tại Mặt Trăng giữa Trái Đất và Mặt Trời là góc vuông, nên góc ly giác $E$ tại Trái Đất xác định tỉ số $d_M/d_\odot = \cos E$. (a) Với $E = \qty{87}{°}$, giá trị của Aristarchus, Mặt Trời ở xa gấp 19 lần Mặt Trăng. (b) Góc thật là $\qty{89.853}{°}$, và Mặt Trời ở xa gấp khoảng 390 lần. Không theo tỉ lệ.
:::

Phương pháp thì đúng, nhưng phép đo thì không thể làm được. Góc ly giác thật lúc trăng bán nguyệt là $\qty{89.853}{°}$, và $1/\cos\qty{89.853}{°}$ bằng khoảng 390. @fig:ems-aristarchus-ratio cho thấy tỉ số tăng nhanh thế nào khi $E$ tiến gần tới $\qty{90}{°}$: 19 ở $\qty{87}{°}$, 29 ở $\qty{88}{°}$, 57 ở $\qty{89}{°}$. Hiệu giữa $\qty{87}{°}$ và $\qty{89.853}{°}$ ứng với 5,6 giờ chuyển động của Mặt Trăng so với Mặt Trời. Vì thế Aristarchus cần biết thời điểm trăng bán nguyệt đúng đến vài phút. Không ai có thể thấy điều đó bằng mắt, vì đường phân chia sáng tối trông thẳng trong nhiều giờ. Ông cũng cần hướng của Mặt Trời, mà khi trăng bán nguyệt nhìn thấy được thì Mặt Trời ở dưới đường chân trời hoặc ở trong bầu trời sáng.

::: figure fig:ems-aristarchus-ratio {fig=a1-02-aristarchus-ratio width=0.9 interactive=ems-aristarchus}
Tỉ số $d_\odot/d_M = 1/\cos E$ theo góc ly giác lúc trăng bán nguyệt, từ $\qty{80}{°}$ đến $\qty{89.9}{°}$, trên thang logarit. Giá trị của Aristarchus, $\qty{87}{°}$, cho 19,1; giá trị thật, $\qty{89.853}{°}$, cho 390. Thang phía trên cho thời gian chuyển động của Mặt Trăng so với Mặt Trời tính từ lúc trăng bán nguyệt thật, với tốc độ $\qty{12.19}{°}$ mỗi ngày.
:::

Có một phép thử tinh tế cho thấy trăng bán nguyệt không ở $E = \qty{90}{°}$. Nếu nó ở đó, Mặt Trăng sẽ mất cùng một thời gian để đi từ trăng thượng huyền đến trăng hạ huyền như từ trăng hạ huyền đến trăng thượng huyền. Với góc thật $\qty{89.853}{°}$, nửa tháng đi qua trăng tròn dài hơn một lượng chuyển động bằng $4 \times \qty{0.147}{°}$, tức khoảng 70 phút. Nhưng tốc độ của Mặt Trăng thay đổi khoảng 10 phần trăm dọc theo quỹ đạo elip, và điều đó làm hai nửa tháng chênh nhau nhiều giờ. Vì thế khoảng 70 phút đó bị lấp mất trong độ tản mát.

## Hipparchus và bóng của Trái Đất

Phương pháp thứ hai dùng nguyệt thực. Độ rộng của bóng Trái Đất ở chỗ Mặt Trăng phụ thuộc vào khoảng cách tới Mặt Trăng. @fig:ems-hipparchus vẽ Mặt Trời, Trái Đất và bóng tối ở khoảng cách của Mặt Trăng. Aristarchus đã dùng hình vẽ này, nhưng Hipparchus làm cho nó dùng được với các góc đo được. Nó liên hệ bốn góc nhìn từ tâm Trái Đất.

::: figure fig:ems-hipparchus {fig=a1-02-hipparchus width=1}
Hình vẽ nguyệt thực của Hipparchus. Đường thẳng tiếp xúc với Mặt Trời và Trái Đất ở cùng một phía giới hạn bóng tối. Nhìn từ tâm Trái Đất, $s_\odot$ là bán kính góc của Mặt Trời và $s_u$ là bán kính góc của bóng tối ở khoảng cách của Mặt Trăng. $\pi_M$ là góc mà bán kính Trái Đất chắn khi nhìn từ Mặt Trăng (thị sai của Mặt Trăng), và $\pi_\odot$ là góc đó khi nhìn từ Mặt Trời. Tổng $\pi_M + \pi_\odot$ bằng $s_\odot + s_u$. Không theo tỉ lệ.
:::

::: derivation der:ems-hipparchus (Hệ thức nguyệt thực của Hipparchus)
Lấy đường thẳng tiếp xúc với mép trên của Mặt Trời và mép trên của Trái Đất. Nó cắt mặt phẳng của Mặt Trăng tại mép trên của bóng tối, ở độ cao $r_u$ phía trên trục. Nó cắt đĩa Mặt Trời ở độ cao $R_\odot$. Gọi $\alpha$ là góc nhỏ giữa nó và trục, để khi đi tới, nó hạ xuống một lượng bằng $\alpha$ nhân với quãng đường đi được. Từ Trái Đất, ở độ cao $R_E$, tới Mặt Trăng, nó hạ xuống còn $r_u = R_E - \alpha d_M$. Từ Mặt Trời tới Trái Đất, nó hạ từ $R_\odot$ xuống $R_E$, nên $R_\odot - R_E = \alpha d_\odot$. Khử $\alpha$:
$$ \frac{R_E - r_u}{d_M} = \frac{R_\odot - R_E}{d_\odot} , \qquad \frac{R_E}{d_M} + \frac{R_E}{d_\odot} = \frac{R_\odot}{d_\odot} + \frac{r_u}{d_M} . $$
Theo @eq:ems-small-angle, mỗi số hạng là một góc nhìn từ tâm Trái Đất hoặc từ tâm một thiên thể khác:
$$ \pi_M + \pi_\odot = s_\odot + s_u . $$ {#eq:ems-hipparchus}
Ở đây $\pi_M = R_E/d_M$ và $\pi_\odot = R_E/d_\odot$ là các thị sai. Nhìn từ Trái Đất, $s_\odot = R_\odot/d_\odot$ là bán kính góc của Mặt Trời, và $s_u = r_u/d_M$ là bán kính góc của bóng tối.
:::

Ta đo được gì ở đây? Bán kính góc của Mặt Trời đo được trực tiếp, còn bán kính góc của bóng tối đo từ thời gian kéo dài của các lần nguyệt thực. Thị sai của Mặt Trời rất nhỏ. Vì thế @eq:ems-hipparchus cho thị sai của Mặt Trăng, và từ đó cho khoảng cách $d_M = R_E/\pi_M$. Với lần nguyệt thực ngày 7 tháng 9 năm 2025, Horizons cho $s_\odot = \qty{0.2645}{°}$ và $\pi_\odot = \qty{0.0024}{°}$, và bóng tối hình học của @eq:ems-shadow-radii có $s_u = \qty{0.7266}{°}$. Khi đó $\pi_M = \qty{0.7266}{°} + \qty{0.2645}{°} - \qty{0.0024}{°} = \qty{0.9887}{°}$, và $d_M = R_E/\sin\pi_M = 58{,}0\, R_E = \qty{369600}{km}$, so với $\qty{369664}{km}$ trong Horizons. Đây là phép kiểm tra hình học, không phải một phép đo: bóng tối được tính từ các khoảng cách của Horizons, và $R_E$ ở đây là bán kính xích đạo.

Hipparchus không biết thị sai của Mặt Trời, và không thể thấy rằng nó nhỏ. Cuốn sách của ông về các khoảng cách đã thất lạc, nhưng các nhà thiên văn Ptolemy và Pappus đã thuật lại kết quả của nó, và G. J. Toomer đã dựng lại các kết quả này [@toomer1974]. Trong quyển thứ nhất, Hipparchus coi Mặt Trời là ở xa vô hạn. Ông dùng một lần nhật thực được thấy là toàn phần gần Hellespont và một phần ở Alexandria. Ông tìm được Mặt Trăng ở cách ít nhất 71 và nhiều nhất 83 bán kính Trái Đất. Trong quyển thứ hai, ông dùng hình vẽ nguyệt thực. Ông đặt Mặt Trời ở 490 bán kính Trái Đất, khoảng cách gần nhất mà ông cho là có thể. Khi đó Mặt Trăng ở cách ít nhất 62, và trung bình $67\tfrac{1}{3}$, bán kính Trái Đất. Ptolemy, vào khoảng năm 150, đặt Mặt Trăng ở 59 bán kính và Mặt Trời ở 1210 [@ptolemy1998]. @fig:ems-moon-distances so sánh các giá trị này với giá trị trung bình hiện đại, 60,27 bán kính.

::: figure fig:ems-moon-distances {fig=a1-02-moon-distances width=0.9}
Khoảng cách tới Mặt Trăng tính bằng bán kính Trái Đất. Các thanh là các khoảng giá trị của Hipparchus trong quyển thứ nhất (71 đến 83) và trong quyển thứ hai (62 đến $72\tfrac{2}{3}$, với giá trị trung bình $67\tfrac{1}{3}$), theo bản dựng lại của Toomer. Chấm là Ptolemy (59). Dải là khoảng biến thiên của khoảng cách thật trong năm 2026 và 2027 theo Horizons, từ 55,9 đến 63,8 bán kính, với giá trị trung bình 60,27 (đứt nét).
:::

Mặt Trời mới là phần khó. Từ Ptolemy đến Copernicus và Tycho, các nhà thiên văn đặt Mặt Trời ở khoảng 1100 đến 1200 bán kính Trái Đất [@vanhelden1985]. Giá trị thật là khoảng 23 500 bán kính, lớn gấp 19 lần. Vì sao lại sai xa đến thế? Thị sai của Mặt Trời, $\qty{9}{″}$, nhỏ hơn rất nhiều so với mức mà mắt có thể đo. Những giá trị tốt đầu tiên có được vào thế kỉ mười bảy và mười tám, từ thị sai của Sao Hỏa và các lần Sao Kim đi qua đĩa Mặt Trời. Chương 3 sẽ kể tiếp câu chuyện đó.

::: example ex:ems-moon-size (Kích thước của Mặt Trăng từ một lần nguyệt thực)
Lần nguyệt thực ngày 27 tháng 7 năm 2018 gần như là nguyệt thực trung tâm: Mặt Trăng đi qua gần chính giữa bóng tối. NASA cho pha một phần dài 3 giờ 55 phút và pha toàn phần dài 1 giờ 43 phút [@espenak2026]. Tìm đường kính của Mặt Trăng, dùng $D_E = \qty{12742}{km}$ cho đường kính của Trái Đất.

Với một lần nguyệt thực trung tâm, từ lần tiếp xúc đầu tiên đến lần tiếp xúc cuối cùng với bóng tối, tâm Mặt Trăng đi được quãng đường $2(r + R_M)$. Trong lúc Mặt Trăng nằm trọn trong bóng, tâm đi được $2(r - R_M)$. Ở đây $r$ là bán kính của bóng tối ở chỗ Mặt Trăng và $R_M$ là bán kính của Mặt Trăng. Với tốc độ không đổi, tỉ số thời gian bằng tỉ số quãng đường, nên
$$ n = \frac{r}{R_M} = \frac{T_p + T_t}{T_p - T_t} = \frac{\qty{235}{min} + \qty{103}{min}}{\qty{235}{min} - \qty{103}{min}} = 2.5606 . $$
Bóng tối hẹp dần phía sau Trái Đất theo tỉ lệ do kích thước góc của Mặt Trời quyết định, bằng kích thước góc của Mặt Trăng. Qua khoảng cách tới Mặt Trăng, nó hẹp đi khoảng một đường kính Mặt Trăng, nên $2r = D_E - D_M$. Với $2r = nD_M$,
$$ D_M = \frac{D_E}{1 + n} = \frac{\qty{12742}{km}}{3.5606} = \qty{3579}{km} . $$
Đường kính thật là $\qty{3474.8}{km}$ [@williams2024]. Kết quả cao hơn 3 phần trăm, vì đường đi hơi lệch khỏi tâm. Khí quyển của Trái Đất làm bóng rộng ra, và điều đó kéo kết quả theo chiều ngược lại.
:::

## Thị sai của Mặt Trăng

Thị sai $\pi_M$ trong @eq:ems-hipparchus có một ý nghĩa trực tiếp. Hai người quan sát ở cách xa nhau trên Trái Đất thấy Mặt Trăng ở những chỗ hơi khác nhau trên nền các ngôi sao, @fig:ems-moon-parallax. Lấy một người quan sát thấy Mặt Trăng ở đường chân trời. Với người này, đường nhìn tới Mặt Trăng và đường từ tâm Trái Đất lệch nhau một góc bằng *thị sai chân trời*. Đây là góc mà bán kính Trái Đất chắn khi nhìn từ Mặt Trăng. Ở khoảng cách trung bình, nó bằng
$$ \pi_M = \arcsin\frac{R_E}{d_M} = \arcsin\frac{\const[4]{R_E}}{\qty{3.844e8}{m}} = \qty{0.9507}{°} = \qty{57.04}{′} , $$
gần bằng hai lần đường kính Mặt Trăng. Ptolemy đo nó bằng một dụng cụ gồm các thanh thước [@ptolemy1998]. Chương trình skychart của Chương 1 cũng dùng nó. Chương trình dịch Mặt Trăng đúng một lượng như vậy khi đổi vị trí nhìn từ tâm Trái Đất thành vị trí nhìn từ Hà Nội.

::: figure fig:ems-moon-parallax {fig=a1-02-moon-parallax width=0.9}
Thị sai của Mặt Trăng. Một người quan sát thấy Mặt Trăng ở đường chân trời sẽ thấy nó lệch một góc $\pi_M$ so với hướng nhìn từ tâm Trái Đất. $\pi_M$ là góc mà bán kính Trái Đất chắn khi nhìn từ Mặt Trăng, $\qty{57}{′}$ ở khoảng cách trung bình. Không theo tỉ lệ.
:::

## Laser trên Mặt Trăng

Ngày nay ta đo khoảng cách tới Mặt Trăng bằng cách đo thời gian đi của ánh sáng. Các nhà du hành của Apollo 11, 14 và 15 đã để lại trên Mặt Trăng những dãy gương phản xạ góc, và hai xe tự hành Lunokhod của Liên Xô mang thêm những dãy gương khác. Một gương phản xạ góc gửi ánh sáng trở lại đúng theo đường nó tới. Các trạm trên Trái Đất bắn những xung ánh sáng laser ngắn vào các gương đó và đo thời gian ánh sáng quay về, @fig:ems-llr. Đây là phép *đo khoảng cách Mặt Trăng bằng laser*. Ánh sáng mất
$$ \frac{2d_M}{c} = \frac{2 \times \qty{384400}{km}}{\const{c}} = \qty{2.564}{s} $$
cho chuyến đi và về ở khoảng cách trung bình. Khoảng cách thay đổi 1 mm thì thời gian đi và về thay đổi $\qty{6.7}{ps}$. Hàng chục năm đo như vậy cho quỹ đạo của Mặt Trăng rất chi tiết. Chúng cho thấy Mặt Trăng lùi ra xa Trái Đất $\qty{38.30}{mm}$ mỗi năm [@williams2016]. @sec:ems-tides-and-day giải thích vì sao.

::: figure fig:ems-llr {fig=a1-02-llr width=0.9}
Đo khoảng cách Mặt Trăng bằng laser. Một kính thiên văn trên Trái Đất gửi một xung tới một gương phản xạ góc trên Mặt Trăng và đo thời gian xung quay về, 2,564 s ở khoảng cách trung bình. Một gương phản xạ góc, gồm ba gương vuông góc với nhau, gửi ánh sáng trở lại về phía nguồn của nó dù ánh sáng tới từ hướng nào. Không theo tỉ lệ.
:::

::: check chk:ems-distances
1. Một đồng xu đường kính $\qty{2.0}{cm}$ che vừa khít trăng tròn. Nó ở cách mắt bạn bao xa?
2. Vì sao phương pháp của Aristarchus cho khoảng cách tới Mặt Trời nhỏ hơn thực tế 20 lần, dù hình học là đúng?
3. Trong @eq:ems-hipparchus, số hạng nào khó đo nhất, và vì sao Hipparchus vẫn tìm được khoảng cách tới Mặt Trăng?
:::
