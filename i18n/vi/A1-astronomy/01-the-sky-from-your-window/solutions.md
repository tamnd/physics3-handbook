---
title: Lời giải
source: content/A1-astronomy/01-the-sky-from-your-window/solutions.md
source_hash: "da2b4832"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sky-ready
1. $\qty{1}{°} = \pi/180\ \mathrm{rad} = \qty{0.01745}{rad}$, và $\qty{1}{rad} = 180°/\pi = \qty{57.30}{°}$.
2. Cạnh đối là $\sin\qty{30}{°} = 0{,}5$, và cạnh kề góc đó là $\cos\qty{30}{°} = \sqrt3/2 = 0{,}866$.
3. $\cos\qty{60}{°} = 0{,}5$. Tích vô hướng của $(1, 0, 0)$ và $(\cos\theta, \sin\theta, 0)$ là $\cos\theta$: tích vô hướng của hai vectơ đơn vị là cosin của góc giữa chúng.
4. $\qty{360}{°}/\qty{24}{h} = \qty{15}{°/h}$, và $2\pi/\qty{86400}{s} = \qty{7.27e-5}{rad/s}$.
5. $R\theta$, với $\theta$ tính bằng radian.
:::

::: answer chk:sky-sphere
1. Ở độ cao $\qty{45}{°}$, bằng vĩ độ. Ở xích đạo, nó nằm trên đường chân trời, ở độ cao $\qty{0}{°}$.
2. Các ngôi sao có $\delta > \qty{45}{°}$ không bao giờ lặn, và các ngôi sao có $\delta < -\qty{45}{°}$ không bao giờ mọc.
3. Trên xích đạo trời, $\delta = 0$. Ở mọi vĩ độ, chỉ các điểm của xích đạo trời mới mọc đúng hướng đông.
:::

::: answer chk:sky-coordinates
1. $h = \qty{45}{°}$ và $A = \qty{270}{°}$.
2. Ở Hà Nội, $h = \qty{90}{°} - \qty{21.03}{°} = \qty{68.97}{°}$ ở phía nam. Ở Sydney, nó đi qua ở phía bắc, tại $\qty{90}{°} - \qty{33.87}{°} = \qty{56.13}{°}$.
3. $\qty{90}{°} - \qty{21.03}{°} + \qty{38.8}{°} = \qty{107.8}{°}$ lớn hơn $\qty{90}{°}$, nên Vega đi qua ở phía bắc thiên đỉnh, tại độ cao $\qty{180}{°} - \qty{107.8}{°} = \qty{72.2}{°}$ phía trên điểm bắc.
:::

::: answer chk:sky-time
1. Mỗi ngày nó mọc sớm hơn 3 phút 56 giây, nên sau 30 ngày nó mọc sớm hơn khoảng 118 phút: vào khoảng 19:02.
2. Sirius, có $\alpha$ = 6 giờ 45 phút.
3. Đồng hồ mặt trời chạy nhanh nhất khi phương trình thời gian lớn nhất: vào ngày 3 tháng 11, nhanh 16,4 phút.
:::

::: answer chk:sky-sun-year
1. Bằng không vào các ngày phân, và bằng $+\qty{23.44}{°}$ vào ngày hạ chí.
2. Ở thiên đỉnh, $\qty{90}{°}$. Ở Bắc Cực, độ cao của Mặt Trời bằng xích vĩ của nó, $\qty{23.44}{°}$, suốt cả ngày.
3. Vào ngày đông chí, khoảng 22 tháng 12, khi Mặt Trời ở độ cao $\qty{79.57}{°}$. Ánh nắng của một ngày phụ thuộc nhiều nhất vào độ cao của Mặt Trời và độ dài của ban ngày, và cả hai đều đạt cực đại vào ngày chí. Khoảng cách chỉ làm ánh nắng thay đổi 7 phần trăm trong nửa năm, và thay đổi ít hơn nhiều trong 12 ngày từ ngày chí đến điểm cận nhật đầu tháng 1. Nó chỉ dời cực đại của Sydney một chút về phía tháng 1.
:::

::: answer chk:sky-moving-axis
1. Polaris. Thiên cực vẫn đang tiến về phía nó, và đi qua gần nó nhất, $\qty{0.46}{°}$, vào khoảng năm 2100.
2. Điểm xuân phân dịch chuyển $\qty{50.29}{″}$ mỗi năm dọc theo hoàng đạo, tức $\qty{50.29}{″} \times \cos\varepsilon = \qty{46.1}{″}$ mỗi năm dọc theo xích đạo trời. Xích kinh của ngôi sao tăng $\qty{1.28}{°}$ trong một thế kỉ, tức 5,1 phút giờ.
3. Trong 13 000 năm, các điểm chí dịch chuyển $\qty{360}{°} \times 13000/25772 = \qty{182}{°}$, khoảng nửa vòng. Khi đó Mặt Trời ngày hạ chí sẽ ở gần phía đối diện của hoàng đạo, trong chòm Nhân Mã.
:::

## Bài tập

::: answer exr:sky-pole-cities
Đà Nẵng: (a) $\qty{16.05}{°}$; (b) $\delta > \qty{73.95}{°}$; (c) $\delta < -\qty{73.95}{°}$. Singapore: $\qty{1.35}{°}$; $\delta > \qty{88.65}{°}$; $\delta < -\qty{88.65}{°}$. Tokyo: $\qty{35.68}{°}$; $\delta > \qty{54.32}{°}$; $\delta < -\qty{54.32}{°}$.
:::

::: solution exr:sky-pole-cities
(a) Theo @eq:sky-pole-altitude, thiên cực ở độ cao bằng vĩ độ. (b) Một ngôi sao không bao giờ lặn nếu điểm thấp nhất của nó, ở dưới điểm đi qua thiên cực $\qty{90}{°}$, vẫn ở trên đường chân trời: $\delta > \qty{90}{°} - \phi$ (@eq:sky-circumpolar). Với Đà Nẵng, giá trị này là $\qty{90}{°} - \qty{16.05}{°} = \qty{73.95}{°}$. (c) Theo @eq:sky-never-rises, một ngôi sao không bao giờ mọc nếu $\delta < \phi - \qty{90}{°}$, ở đây là $-\qty{73.95}{°}$. Hai thành phố kia được tính theo cùng cách. Ở Singapore, gần như cả bầu trời đều mọc và lặn; ở Tokyo, các chỏm rộng $\qty{35.68}{°}$.
:::

::: answer exr:sky-canopus
(a) $\qty{26.48}{°}$ ở Thành phố Hồ Chí Minh và $\qty{16.27}{°}$ ở Hà Nội. (b) $\qty{37.30}{°}$ B. (c) Khoảng $\qty{37.87}{°}$ B.
:::

::: solution exr:sky-canopus
(a) Canopus ở phía nam thiên đỉnh, nên @eq:sky-meridian-altitude cho $h = \qty{90}{°} - \phi + \delta$. Ở Thành phố Hồ Chí Minh, $h = \qty{90}{°} - \qty{10.82}{°} - \qty{52.70}{°} = \qty{26.48}{°}$. Ở Hà Nội, $h = \qty{90}{°} - \qty{21.03}{°} - \qty{52.70}{°} = \qty{16.27}{°}$. (b) Ngôi sao còn mọc được nếu điểm cao nhất của nó ở trên đường chân trời, $\qty{90}{°} - \phi + \delta > 0$, nên $\phi < \qty{90}{°} + \delta = \qty{37.30}{°}$. (c) Nhờ khúc xạ, bạn thấy được nó khi độ cao thật của nó ở trên $-\qty{0.57}{°}$, nên $\phi < \qty{37.87}{°}$. Có thể thấy Canopus thấp trên đường chân trời phía nam từ miền nam Hy Lạp và miền nam Nhật Bản.
:::

::: answer exr:sky-rotation-check
(a) Các cột là những vectơ đơn vị vuông góc với nhau, và $\det\mathsf{R} = \sin^2\phi + \cos^2\phi = 1$. (b) Thiên cực ở $(-\cos\phi, 0, \sin\phi)$ trong hệ $(\hat{\mathbf{s}}, \hat{\mathbf{e}}, \hat{\mathbf{z}})$: $h = \phi$ và $A = \qty{0}{°}$. (c) Điểm đó là $-\hat{\mathbf{e}}$, điểm tây của đường chân trời.
:::

::: solution exr:sky-rotation-check
(a) Các cột của $\mathsf{R}$ là $(\sin\phi, 0, \cos\phi)$, $(0, 1, 0)$ và $(-\cos\phi, 0, \sin\phi)$. Mỗi cột có độ dài 1, vì $\sin^2\phi + \cos^2\phi = 1$. Tích vô hướng của cột thứ nhất và cột thứ ba là $-\sin\phi\cos\phi + \cos\phi\sin\phi = 0$, và cột thứ hai vuông góc với cả hai cột kia. Các phần tử của $\mathsf{R}^\mathsf{T}\mathsf{R}$ là các tích vô hướng của các cột, nên nó là ma trận đơn vị. Khai triển định thức theo hàng giữa: $\det\mathsf{R} = 1 \times (\sin\phi\sin\phi + \cos\phi\cos\phi) = 1$. (b) Thiên cực là $\hat{\mathbf{p}}$, với các thành phần $(0, 0, 1)$ trong hệ xích đạo. Ảnh của nó là cột thứ ba, $-\cos\phi\,\hat{\mathbf{s}} + \sin\phi\,\hat{\mathbf{z}}$. Thành phần theo $\hat{\mathbf{z}}$ là $\sin h = \sin\phi$, nên $h = \phi$. Phần nằm ngang hướng theo $-\hat{\mathbf{s}}$, về phía bắc, nên $A = \qty{0}{°}$. (c) Với $\delta = 0$ và $H = \qty{90}{°}$, @eq:sky-two-frames cho $\hat{\mathbf{u}} = -\hat{\mathbf{e}}$. Đây là điểm tây của đường chân trời, $h = 0$ và $A = \qty{270}{°}$, ở mọi vĩ độ.
:::

::: answer exr:sky-arcturus
(a) $h = \qty{61.81}{°}$. (b) $A = \qty{271.6}{°}$, lệch về phía bắc của hướng tây một chút. (c) $h = \qty{61.81}{°}$ và $A = \qty{88.4}{°}$, lệch về phía bắc của hướng đông một chút.
:::

::: solution exr:sky-arcturus
(a) Với $\sin\phi = 0{,}35884$, $\cos\phi = 0{,}93339$, $\sin\delta = 0{,}32855$, $\cos\delta = 0{,}94449$ và $\cos H = 0{,}86603$,
$$ \sin h = 0.35884 \times 0.32855 + 0.93339 \times 0.94449 \times 0.86603 = 0.11790 + 0.76348 = 0.88138 , $$
nên $h = \qty{61.81}{°}$. (b) @eq:sky-azimuth cho $\cos h\sin A = -\cos\delta\sin H = -0{,}94449 \times 0{,}5 = -0{,}47224$ và $\cos h\cos A = \cos\phi\sin\delta - \sin\phi\cos\delta\cos H = 0{,}30667 - 0{,}29352 = 0{,}01315$. Sin âm còn cosin nhỏ và dương, nên $A$ lớn hơn $\qty{270}{°}$ một chút: $A = \qty{271.6}{°}$. Arcturus ở cao trên bầu trời phía tây, lệch về phía bắc của hướng tây một chút. (c) Đổi dấu $H$ chỉ làm đổi dấu $\sin A$. Vậy $h$ vẫn là $\qty{61.81}{°}$ và $A = \qty{360}{°} - \qty{271.6}{°} = \qty{88.4}{°}$.
:::

::: answer exr:sky-rise-azimuth
(b) $\qty{64.8}{°}$ ở Hà Nội, $\qty{66.1}{°}$ ở Thành phố Hồ Chí Minh và $\qty{37.3}{°}$ ở $\qty{60}{°}$ B. (c) Ở $\qty{55.8}{°}$ B.
:::

::: solution exr:sky-rise-azimuth
(a) Tại $h = 0$, $\cos h = 1$ và $\cos A = \cos\phi\sin\delta - \sin\phi\cos\delta\cos H_0$. Thay $\cos H_0 = -\tan\phi\tan\delta$ vào:
$$ \cos A = \cos\phi\sin\delta + \frac{\sin^2\phi\sin\delta}{\cos\phi} = \frac{\sin\delta(\cos^2\phi + \sin^2\phi)}{\cos\phi} = \frac{\sin\delta}{\cos\phi} . $$
(b) $\sin\qty{23.44}{°} = 0{,}39778$. Ở Hà Nội, $\cos A = 0{,}39778/0{,}93339 = 0{,}42617$ và $A = \qty{64.8}{°}$. Ở Thành phố Hồ Chí Minh, $\cos A = 0{,}39778/0{,}98222 = 0{,}40498$ và $A = \qty{66.1}{°}$. Ở $\qty{60}{°}$ B, $\cos A = 0{,}79556$ và $A = \qty{37.3}{°}$. (c) $\cos\phi = 0{,}39778/\cos\qty{45}{°} = 0{,}56255$, nên $\phi = \qty{55.8}{°}$ B, khoảng vĩ độ của Moskva.
:::

::: answer exr:sky-star-earlier
(a) 3 phút 56 giây. (b) Khoảng 31 ngày. (c) 366,0.
:::

::: solution exr:sky-star-earlier
(a) Một ngôi sao mọc lại sau một ngày sao, $\qty{86164.09}{s}$, ngắn hơn một ngày mặt trời $\qty{235.91}{s}$ = 3 phút 56 giây. (b) Hai giờ là $\qty{7200}{s}$, và $7200/235{,}91 = 30{,}5$, nên sau khoảng 31 ngày. (c) $365 \times \qty{86400}{s}/\qty{86164.09}{s} = 366{,}0$. Trong 365 ngày mặt trời, Trái Đất quay 366 vòng so với các ngôi sao.
:::

::: answer exr:sky-mars-sol
(a) 24 giờ 39 phút 35 giây. (b) $\qty{116.75}{d}$. Mặt Trời mọc ở phía tây.
:::

::: solution exr:sky-mars-sol
(a) Với $T_\mathrm{sid} = \qty{24.6229}{h} = \qty{1.025954}{d}$, ta có $1/T_\mathrm{syn} = 1/\qty{1.025954}{d} - 1/\qty{686.98}{d} = \qty{0.974702}{d^{-1}} - \qty{0.001456}{d^{-1}} = \qty{0.973246}{d^{-1}}$. Vậy $T_\mathrm{syn} = \qty{1.027489}{d} = \qty{24.6597}{h}$, tức 24 giờ 39 phút 35 giây. Sol dài hơn ngày sao của Sao Hỏa 2,2 phút. Mức chênh này nhỏ hơn 3,9 phút của Trái Đất, vì Sao Hỏa đi quanh Mặt Trời chậm hơn. (b) $1/T_\mathrm{syn} = -1/\qty{243.025}{d} - 1/\qty{224.701}{d} = -\qty{0.0041148}{d^{-1}} - \qty{0.0044504}{d^{-1}} = -\qty{0.0085652}{d^{-1}}$, nên $|T_\mathrm{syn}| = \qty{116.75}{d}$. Dấu âm: Mặt Trời đi quanh bầu trời của Sao Kim theo chiều ngược với chiều trên bầu trời của Trái Đất. Nó mọc ở phía tây và lặn ở phía đông.
:::

::: answer exr:sky-sirius-hcmc
(a) 2,8437 giờ, tức 2 giờ 50 phút 37 giây. (b) Lúc 23:55:06. (c) Ở độ cao $\qty{62.43}{°}$, phía nam.
:::

::: solution exr:sky-sirius-hcmc
(a) $\Lambda = \qty{106.70}{°}/(\qty{15}{°/h}) = \qty{7.1133}{h}$, và $\theta_\mathrm{L} = \qty{19.7304}{h} + \qty{7.1133}{h} = \qty{26.8437}{h}$, tức $\qty{2.8437}{h}$ sau khi trừ đi 24 giờ. (b) Sirius đi qua kinh tuyến trời khi $\theta_\mathrm{L} = \alpha = \qty{6.7727}{h}$. Giờ sao phải tăng thêm $\qty{6.7727}{h} - \qty{2.8437}{h} = \qty{3.9290}{h}$, tức mất $\qty{3.9290}{h}/1{,}002738 = \qty{3.9183}{h}$ giờ mặt trời, hay 3 giờ 55 phút 06 giây. Sirius đi qua lúc 23:55:06, sớm hơn 3 phút 22 giây so với ở Hà Nội, nơi nằm xa hơn về phía tây $\qty{0.85}{°}$. (c) $h = \qty{90}{°} - \qty{10.82}{°} - \qty{16.75}{°} = \qty{62.43}{°}$, cao hơn ở Hà Nội mười độ.
:::

::: answer exr:sky-sundial
(a) Lúc 12:07,4 ngày 11 tháng 2 và lúc 11:36,8 ngày 3 tháng 11. (b) Khoảng ngày 9 tháng 1 và ngày 23 tháng 3.
:::

::: solution exr:sky-sundial
(a) Phương trình thời gian là giờ mặt trời thật trừ đi giờ mặt trời trung bình, nên Mặt Trời thật đi qua kinh tuyến trời lúc giữa trưa trung bình trừ đi $E_t$. Ngày 11 tháng 2, thời điểm này là $\text{11:53,2} + \qty{14.2}{min} = \text{12:07,4}$. Ngày 3 tháng 11, nó là $\text{11:53,2} - \qty{16.4}{min} = \text{11:36,8}$. Trong năm, hai thời điểm giữa trưa này của đồng hồ mặt trời cách nhau nửa giờ. (b) Đồng hồ mặt trời chỉ giữa trưa lúc 12:00 khi $\text{11:53,2} - E_t = \text{12:00}$, tức là khi $E_t = -\qty{6.8}{min}$. Đường cong của @fig:sky-eqtime cắt giá trị này vào khoảng ngày 9 tháng 1 và ngày 23 tháng 3. Chỗ trũng của nó vào cuối tháng 7 chỉ xuống tới $-\qty{6.6}{min}$, nên không có ngày thứ ba.
:::

::: answer exr:sky-noon-shadow
Ngày 22 tháng 12, $\qty{0.98}{m}$ về phía bắc. Ngày 21 tháng 6, $\qty{0.04}{m}$ về phía nam.
:::

::: solution exr:sky-noon-shadow
Bóng của một cây gậy cao $\ell$ dài $\ell/\tan h$ và hướng ra xa Mặt Trời. Ngày 22 tháng 12, $\qty{1.00}{m}/\tan\qty{45.54}{°} = \qty{0.98}{m}$, về phía bắc. Ngày 21 tháng 6, $\qty{1.00}{m}/\tan\qty{87.59}{°} = \qty{0.042}{m}$, về phía nam, vì Mặt Trời ở phía bắc thiên đỉnh.
:::

::: answer exr:sky-day-hcmc
(a) 12,76 giờ vào tháng 6 và 11,49 giờ vào tháng 12. (b) 12,63 giờ và 11,37 giờ; hai hiệu ứng thêm 7,4 phút. (c) Ở $\qty{49.1}{°}$ B.
:::

::: solution exr:sky-day-hcmc
(a) Vào ngày hạ chí, @eq:sky-sin-h với $h = -\qty{0.833}{°}$ cho $\cos H_0 = (\sin(-\qty{0.833}{°}) - \sin\phi\sin\delta)/(\cos\phi\cos\delta) = (-0{,}01454 - 0{,}07466)/0{,}90118 = -0{,}09898$, nên $H_0 = \qty{95.68}{°}$ và ban ngày kéo dài $2H_0/(\qty{15}{°/h}) = \qty{12.76}{h}$. Vào ngày đông chí, số hạng thứ hai đổi dấu: $\cos H_0 = 0{,}06671$, $H_0 = \qty{86.17}{°}$ và ban ngày kéo dài $\qty{11.49}{h}$. (b) Với $h = 0$, $\cos H_0 = \mp\tan\phi\tan\delta = \mp 0{,}08284$, nên $H_0 = \qty{94.75}{°}$ hoặc $\qty{85.25}{°}$, và ban ngày kéo dài $\qty{12.63}{h}$ và $\qty{11.37}{h}$. Khúc xạ và kích thước của Mặt Trời thêm $\qty{0.124}{h}$ = 7,4 phút vào mỗi ngày. (c) Ban ngày kéo dài 8 giờ khi $H_0 = \qty{60}{°}$, nên $\cos H_0 = 0{,}5 = \tan\phi\tan\qty{23.44}{°}$, và $\tan\phi = 0{,}5/0{,}43356 = 1{,}1533$, $\phi = \qty{49.1}{°}$ B.
:::

::: answer exr:sky-sunlight-60
7,03, gấp năm lần tỉ số của Hà Nội.
:::

::: solution exr:sky-sunlight-60
Ở $\qty{60}{°}$ B, Mặt Trời giữa trưa ở độ cao $\qty{90}{°} - \qty{60}{°} + \qty{23.44}{°} = \qty{53.44}{°}$ vào tháng 6 và $\qty{6.56}{°}$ vào tháng 12. Tỉ số là $\sin\qty{53.44}{°}/\sin\qty{6.56}{°} = 0{,}8032/0{,}1142 = 7{,}03$. Có thêm hai hiệu ứng làm mùa đông tối hơn. Ban ngày kéo dài 18,5 giờ vào tháng 6 và chỉ 5,5 giờ vào tháng 12. Và ở độ cao $\qty{6.56}{°}$, ánh sáng đi qua lớp không khí dày khoảng tám lần so với khi đến từ thiên đỉnh, và lớp không khí này tán xạ và hấp thụ một phần lớn ánh sáng.
:::

::: answer exr:sky-midnight-sun
(b) Ở $\qty{65.73}{°}$ B, cách vòng cực Bắc $\qty{0.83}{°}$ về phía nam.
:::

::: solution exr:sky-midnight-sun
(a) Ở phía dưới thiên cực, góc giờ là $H = \qty{180}{°}$, và @eq:sky-sin-h cho $\sin h = \sin\phi\sin\delta - \cos\phi\cos\delta = -\cos(\phi + \delta) = \sin(\phi + \delta - \qty{90}{°})$. Vậy $h = \phi + \delta - \qty{90}{°}$. (b) Mặt Trời vẫn ở trên đường chân trời lúc nửa đêm nếu $\phi + \qty{23.44}{°} - \qty{90}{°} > -\qty{0.833}{°}$, nên $\phi > \qty{65.73}{°}$. Vĩ độ này cách vòng cực Bắc ở $\qty{66.56}{°}$ một khoảng $\qty{0.83}{°}$, khoảng 92 km, về phía nam: khúc xạ và kích thước của Mặt Trời đẩy vùng Mặt Trời nửa đêm về phía nam.
:::

::: answer exr:sky-sirius-date
$-\qty{16.754}{°}$, làm tròn thành giá trị $-\qty{16.75}{°}$ của `skychart`.
:::

::: solution exr:sky-sirius-date
Tuế sai cho $\qty{20.04}{″} \times \cos\qty{101.287}{°} = -\qty{3.92}{″}$ mỗi năm, và $-\qty{106}{″} = -\qty{0.0294}{°}$ trong 27 năm. Chuyển động riêng cho $27 \times (-\qty{1.205}{″}) = -\qty{32.5}{″} = -\qty{0.0090}{°}$. Vậy $\delta = -\qty{16.716}{°} - \qty{0.029}{°} - \qty{0.009}{°} = -\qty{16.754}{°}$. Sirius là một trong những ngôi sao gần nhất, và chuyển động riêng của nó chiếm khoảng một phần tư độ thay đổi.
:::

::: answer exr:sky-thuban
(a) Cách Thuban $\qty{0.20}{°}$ và cách Vega $\qty{4.83}{°}$. (b) Cách Thuban $\qty{0.36}{°}$. Cực của hoàng đạo cũng dịch chuyển, khoảng $\qty{0.6}{°}$ trong 5000 năm, nên mô hình chỉ cho các khoảng cách này chính xác tới vài phần mười độ.
:::

::: hint exr:sky-thuban
Thiên cực gần một ngôi sao nhất khi ngôi sao, cực của hoàng đạo và thiên cực nằm trên cùng một đường tròn lớn, ở cùng một phía. Khi đó khoảng cách bằng hiệu của hai khoảng cách đến cực của hoàng đạo. Với (b), độ nghiêng làm thay đổi bán kính của đường tròn. Hãy nghĩ thêm xem mặt phẳng quỹ đạo, và do đó cực của hoàng đạo, có cố định trong 5000 năm hay không.
:::

::: answer exr:sky-lab-hcmc
(a) Giá trị trung bình là $\qty{11.61}{°}$, $s = \qty{0.28}{°}$ và độ bất định của giá trị trung bình là $\qty{0.09}{°}$. (b) $\phi = \qty{10.99(9)}{°}$. (c) Độ chênh $\qty{0.17}{°}$ nhỏ hơn một chút so với hai lần độ bất định.
:::

::: solution exr:sky-lab-hcmc
(a) Tổng các số đọc là $\qty{116.1}{°}$, nên giá trị trung bình là $\qty{11.61}{°}$. Độ lệch chuẩn là $s = \qty{0.28}{°}$, và độ bất định của giá trị trung bình là $\qty{0.28}{°}/\sqrt{10} = \qty{0.09}{°}$. (b) Góc giờ của Polaris là $H = (\qty{6.15}{h} - \qty{3.146}{h}) \times \qty{15}{°/h} = \qty{45.1}{°}$, nên phần hiệu chỉnh của @eq:sky-polaris-correction là $\qty{0.62}{°} \times \cos\qty{45.1}{°} = \qty{0.44}{°}$. Khi đó $\phi = \qty{11.61}{°} - \qty{0.10}{°} - \qty{0.08}{°} - \qty{0.44}{°} = \qty{10.99}{°}$, với độ bất định $\qty{0.09}{°}$ của giá trị trung bình. (c) Độ chênh so với $\qty{10.82}{°}$ là $\qty{0.17}{°}$, khoảng hai lần độ bất định. Một sai số nhỏ của độ lệch hoặc của đường ngắm của ống có thể giải thích nó; bạn đọc nên lật ngược điện thoại đầu thành đuôi trên ống và đo lại.
:::

::: answer exr:sky-crux-pole
(a) $\qty{6.02}{°}$. (b) Khoảng $\qty{2.7}{°}$. (c) Khoảng $\qty{3}{°}$.
:::

::: hint exr:sky-crux-pole
Viết mỗi ngôi sao dưới dạng vectơ đơn vị $(\cos\delta\cos\alpha, \cos\delta\sin\alpha, \sin\delta)$. Đường tròn lớn từ $\mathbf{G}$ qua $\mathbf{A}$ là $\mathbf{G}\cos s + \mathbf{t}\sin s$, trong đó $\mathbf{t}$ là vectơ đơn vị vuông góc với $\mathbf{G}$ trong mặt phẳng chứa $\mathbf{G}$ và $\mathbf{A}$. Lấy $s$ bằng 5,5 lần độ dài đó, và tìm góc đến $(0, 0, -1)$. Sai số của độ cao phụ thuộc vào hướng của độ lệch, nên hãy lấy độ lệch làm độ lớn của độ bất định.
:::

::: answer exr:sky-sun-program
`skychart` cho giờ Mặt Trời mọc là 05:15,9 và giờ lặn là 18:40,7, với giữa trưa lúc 11:58,3. Một chương trình với $h = 0$ và không có phương trình thời gian cho khoảng 05:18 và 18:35, với giữa trưa lúc 11:56,6.
:::

::: hint exr:sky-sun-program
Cho giờ đồng hồ tăng từng bước một phút. Góc giờ của Mặt Trời là $\qty{15}{°}$ cho mỗi giờ sau giữa trưa trung bình ở kinh độ của bạn. Giữa trưa của bạn sớm 1,7 phút vì phương trình thời gian ngày 21 tháng 6 là $-\qty{1.77}{min}$. Ban ngày của bạn ngắn hơn 8 phút vì bạn cho Mặt Trời lặn khi tâm của nó chạm đường chân trời, không tính khúc xạ và bán kính của Mặt Trời.
:::
