---
title: Lời giải
source: content/B1-physics-of-everyday-things/10-colour-and-light/solutions.md
source_hash: "3948e492"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:col-ready
1. Theo @eq:mus-wave-speed, $f = c/\lambda = \const{c}/\qty{500e-9}{m} = \qty{6.00e14}{Hz}$.
2. $\sin 30^\circ = 0{,}5$. Góc có sin bằng 0,75 là $48{,}6^\circ$.
3. $e^{-1} = 0{,}37$. Mỗi lần $x$ tăng thêm 1, $e^{-x}$ được nhân với $e^{-1}$, nên nó giảm đi $e = 2{,}72$ lần.
4. Hệ số góc là $f'(x) = 2x - 4$, bằng không tại $x = 2$. Ở đó $f(2) = 4 - 8 = -4$, giá trị nhỏ nhất.
:::

::: answer chk:col-light
1. Theo @eq:col-frequency, $f = \const{c}/\qty{530e-9}{m} = \qty{5.66e14}{Hz}$.
2. Tế bào nón S đáp ứng mạnh nhất gần $\qty{445}{nm}$, nơi tế bào nón L và M đáp ứng yếu. Ánh sáng ở gần $\qty{445}{nm}$ và trông màu lam hoặc tím.
3. Không. Ở mỗi bước sóng riêng lẻ, ba loại tế bào nón đáp ứng không đều nhau, như @fig:col-cones cho thấy. Chỗ đường S lớn thì đường L và M nhỏ, còn chỗ L và M lớn thì S gần bằng không. Màu trắng cần cả ba loại bị kích thích mạnh cùng lúc, như ánh sáng Mặt Trời làm được, và chỉ một hỗn hợp nhiều bước sóng mới làm được điều đó.
:::

::: answer chk:col-scattering
1. Theo @eq:col-rayleigh, $(700/400)^4 = 1{,}75^4 = 9{,}38$.
2. Ở $z = \qty{60}{°}$, khối khí quyển là $m = 1/\cos 60^\circ = 2$. Theo @eq:col-tau, $\tau = 0{,}1$ ở $\qty{550}{nm}$, nên phần đi qua là $e^{-0{,}2} = 0{,}82$.
3. Một đám mây dày tán xạ phần lớn ánh sáng Mặt Trời ngược lên trên. Từ trên nhìn xuống, ta thấy ánh sáng tán xạ chói đó gồm mọi màu, nên đám mây trắng. Từ dưới nhìn lên, ta chỉ thấy phần nhỏ lọt qua được, nên đáy mây trông xám.
:::

::: answer chk:col-refraction
1. Theo @eq:rfr-snell, $\sin\theta_2 = \sin 30^\circ/1{,}50 = 0{,}333$, nên $\theta_2 = 19{,}5^\circ$.
2. Theo @eq:rfr-apparent-depth, độ sâu thật bằng $n$ lần độ sâu trông thấy, $1{,}333 \times \qty{0.9}{m} = \qty{1.2}{m}$.
3. Theo @eq:col-critical, $\sin\theta_\mathrm{c} = 1/1{,}50 = 0{,}667$, nên $\theta_\mathrm{c} = 41{,}8^\circ$. Góc này nhỏ hơn góc $48{,}6^\circ$ của nước, vì thủy tinh có chiết suất lớn hơn.
:::

## Bài tập

::: answer exr:col-octave
(a) $\qty{7.49e14}{Hz}$ và $\qty{4.28e14}{Hz}$. (b) 1,75. (c) Ít hơn một quãng tám một chút.
:::

::: solution exr:col-octave
(a) Theo @eq:col-frequency,
$$ f_{400} = \frac{\const{c}}{\qty{400e-9}{m}} = \qty{7.49e14}{Hz} , \qquad f_{700} = \frac{\const{c}}{\qty{700e-9}{m}} = \qty{4.28e14}{Hz} . $$

(b) Tỉ số các tần số là nghịch đảo của tỉ số các bước sóng, $700/400 = 1{,}75$.

(c) Cả dải cho $750/380 = 1{,}97$. Một quãng tám là hệ số 2, nên mắt thấy ít hơn một quãng tám một chút. Tai nghe được một hệ số 1000, tức khoảng mười quãng tám, vì $2^{10} = 1024$.
:::

::: answer exr:col-sun-data
(a) 2,069 và 1,422 $\mathrm{W/(m^2\,nm)}$. (b) 1,5595 và 1,2823; tỉ lệ 0,754 và 0,902. (c) Màu lam, do tán xạ. (d) 0,123; ôxi hấp thụ ở đó.
:::

::: solution exr:col-sun-data
(a) Các hàng ở $\qty{450}{nm}$ và $\qty{700}{nm}$ cho 2,069 và 1,422 $\mathrm{W/(m^2\,nm)}$ phía trên lớp không khí.

(b) Cột `global_W_m2_nm` cho 1,5595 và 1,2823. Tỉ lệ là $1{,}5595/2{,}069 = 0{,}754$ ở $\qty{450}{nm}$ và $1{,}2823/1{,}422 = 0{,}902$ ở $\qty{700}{nm}$.

(c) Màu lam mất nhiều hơn: một phần tư, so với một phần mười của màu đỏ. Không khí tán xạ sóng ngắn mạnh hơn, theo $1/\lambda^4$ (@eq:col-rayleigh), nên màu lam bị hắt ra khỏi chùm nhiều hơn. Một phần của nó lại đi xuống thành ánh sáng của bầu trời, và cột global có tính phần này. Vì vậy phần mất nhỏ hơn so với riêng chùm tia trực tiếp.

(d) $0{,}154/1{,}249 = 0{,}123$, nên chỉ một phần tám lọt qua. Tán xạ không thể gây ra điều này, vì nó chỉ thay đổi chậm theo bước sóng. Oxy hấp thụ ánh sáng trong một dải hẹp gần $\qty{761}{nm}$, và điều đó tạo ra chỗ trũng sắc nét của @fig:col-sun.
:::

::: answer exr:col-cone-mix
(a) 2,50 ở $\qty{600}{nm}$ và 0,770 ở $\qty{520}{nm}$. (b) $\qty{600}{nm}$ trông màu cam, $\qty{520}{nm}$ màu lục. (c) Không: đáp ứng S của nó bằng 3 phần trăm đáp ứng ở $\qty{450}{nm}$.
:::

::: solution exr:col-cone-mix
(a) Ở $\qty{600}{nm}$ tỉ số là $0{,}834/0{,}334 = 2{,}50$. Ở $\qty{520}{nm}$ tỉ số là $0{,}629/0{,}817 = 0{,}770$.

(b) Não so sánh các tế bào nón. Ở $\qty{600}{nm}$ tế bào nón L đáp ứng mạnh gấp hai lần rưỡi tế bào nón M, còn tế bào nón S không đáp ứng. Đó là tín hiệu của một sóng dài, và ánh sáng trông màu cam. Ở $\qty{520}{nm}$ tế bào nón M dẫn đầu, đó là tín hiệu của giữa dải, màu lục.

(c) $0{,}029/0{,}955 = 0{,}030$. Đáp ứng S của ánh sáng lục chỉ bằng 3 phần trăm đáp ứng của ánh sáng lam. Nó gần như không thêm gì, và ánh sáng trông màu lục.
:::

::: answer exr:col-violet
(a) 1,60. (b) 1,20. (c) Mặt Trời gửi ít ánh sáng tím hơn, và mắt kém nhạy với nó hơn nhiều.
:::

::: solution exr:col-violet
(a) Theo @eq:col-rayleigh, $(450/400)^4 = 1{,}125^4 = 1{,}60$.

(b) Ánh sáng tán xạ bằng ánh sáng Mặt Trời nhân với độ tán xạ, nên tỉ số là
$$ \frac{1.54}{2.06} \times 1.60 = 1.20 . $$
Không khí gửi xuống ánh sáng tím chỉ nhiều hơn ánh sáng lam 20 phần trăm, cho mỗi nanômét.

(c) Thứ nhất, Mặt Trời gửi ánh sáng tím ít hơn ánh sáng lam một phần tư, và điều đó lấy đi gần hết phần lợi từ tán xạ. Thứ hai, mắt kém nhạy hơn nhiều ở $\qty{400}{nm}$. Tế bào nón S đáp ứng ở đó bằng 0,057 đỉnh của nó, so với 0,955 ở $\qty{450}{nm}$, theo bộ dữ liệu `cone-fundamentals`. Dải tím cũng hẹp, và ánh sáng tán xạ kích thích cả ba loại tế bào nón. Vì vậy bầu trời trông màu lam nhạt.
:::

::: hint exr:col-air-mass
Trong tam giác $OAB$, góc tại $A$ là $180^\circ - z$. Dùng định lí cos, với $\cos(180^\circ - z) = -\cos z$. Rồi giải phương trình bậc hai theo $s$, và giữ nghiệm dương. Với (c), viết nghiệm dưới dạng $\sqrt{a^2 + b}$ và dùng $\sqrt{a^2 + b} \approx a + b/(2a)$ khi $b \ll a^2$.
:::

::: answer exr:col-air-mass
(b) $m = \sqrt{(R\cos z/H)^2 + 2R/H + 1} - R\cos z/H$. (c) $m \approx 1/\cos z$ khi $\cos^2 z \gg 2H/R$. (d) 10,66 so với 11,47.
:::

::: solution exr:col-air-mass
(a) Cạnh $OA$ có độ dài $R$, cạnh $OB$ độ dài $R + H$, và cạnh $AB$ độ dài $s$. Tia sáng hợp góc $z$ với $OA$ kéo dài lên trên, nên góc giữa $AO$ và $AB$ là $180^\circ - z$. Định lí cos cho
$$ (R + H)^2 = R^2 + s^2 - 2Rs\cos(180^\circ - z) = R^2 + s^2 + 2Rs\cos z . $$

(b) Khai triển $(R + H)^2 = R^2 + 2RH + H^2$ và chuyển mọi số hạng về một vế:
$$ s^2 + 2R\cos z\,s - (2RH + H^2) = 0 . $$
Hai nghiệm là $s = -R\cos z \pm \sqrt{R^2\cos^2 z + 2RH + H^2}$. Quãng đường là số dương, nên lấy dấu cộng. Chia cho $H$:
$$ m = \frac{s}{H} = \sqrt{\left(\frac{R}{H}\cos z\right)^2 + \frac{2R}{H} + 1} - \frac{R}{H}\cos z . $$
Đây là @eq:col-air-mass. Với $z = 0$, căn bằng $\sqrt{(R/H + 1)^2} = R/H + 1$, và $m = 1$, đúng như phải thế.

(c) Đặt $a = (R/H)\cos z$ và $b = 2R/H + 1$. Khi $b \ll a^2$,
$$ m = \sqrt{a^2 + b} - a \approx \frac{b}{2a} = \frac{2R/H + 1}{2(R/H)\cos z} \approx \frac{1}{\cos z} , $$
vì $R/H \gg 1$. Điều kiện $b \ll a^2$ là $2R/H \ll (R/H)^2\cos^2 z$, hay $\cos^2 z \gg 2H/R$. Với $2H/R = 0{,}0025$, điều kiện này đúng cho tới khi Mặt Trời chỉ còn cao vài độ trên đường chân trời.

(d) Ở $z = \qty{85}{°}$, $a = 796{,}4 \times 0{,}08716 = 69{,}41$ và $b = 1593{,}8$. Vậy $m = \sqrt{4817{,}6 + 1593{,}8} - 69{,}41 = 80{,}07 - 69{,}41 = 10{,}66$. Quy tắc phẳng cho $1/\cos 85^\circ = 11{,}47$, cao hơn 8 phần trăm. Ở đây $\cos^2 z = 0{,}0076$, chỉ gấp ba lần $2H/R$, nên quy tắc phẳng bắt đầu sai.
:::

::: answer exr:col-low-sun
(a) 0,093 và 0,67. (b) 7,2. (c) Màu cam.
:::

::: solution exr:col-low-sun
(a) Theo @eq:col-tau, $\tau = 0{,}223$ ở $\qty{450}{nm}$ và 0,0381 ở $\qty{700}{nm}$. Theo @eq:col-extinction,
$$ e^{-0.223 \times 10.66} = e^{-2.38} = 0.093 , \qquad e^{-0.0381 \times 10.66} = e^{-0.406} = 0.67 . $$

(b) Giờ màu đỏ mạnh gấp $0{,}67/0{,}093 = 7{,}2$ lần màu lam, so với ánh sáng lúc rời Mặt Trời.

(c) Màu lục ở $\qty{550}{nm}$ lọt qua được $e^{-1{,}07} = 0{,}34$. Màu lam bị cắt nhiều nhất và màu lục mất khoảng hai phần ba, nên Mặt Trời trông màu cam. Nó chưa đỏ bằng lúc ở đường chân trời, khi @ex:col-sunset cho hệ số 1600.
:::

::: answer exr:col-airliner
(a) Khoảng 0,06. (b) Ít hơn khoảng bốn lần. (c) Tối hơn.
:::

::: solution exr:col-airliner
(a) Độ sâu quang học đếm lượng không khí trên đường đi, nên một phần tư lượng không khí cho một phần tư độ sâu: $0{,}223/4 = 0{,}056$, khoảng 0,06.

(b) Khi độ sâu quang học nhỏ, ánh sáng tán xạ tăng tỉ lệ với nó. Vì vậy bầu trời phía trên máy bay tán xạ khoảng một phần tư lượng ánh sáng, ít hơn bốn lần so với nhìn từ mặt đất.

(c) Lam tối hơn. Mặt Trời không mờ đi mà bầu trời mờ đi bốn lần, nên bầu trời phía trên trông màu lam sẫm. Ở rìa không gian, nó chuyển sang màu đen.
:::

::: answer exr:col-sunglasses
(a) 0,14; 0,60 và 1. (b) Trong dải cách Mặt Trời $\qty{90}{°}$. (c) Ánh sáng bị tán xạ nhiều hơn một lần.
:::

::: solution exr:col-sunglasses
(a) Ở $\gamma = \qty{30}{°}$, $\sin^2\gamma = 0{,}25$ và $\cos^2\gamma = 0{,}75$, nên $P = 0{,}25/1{,}75 = 0{,}14$. Ở $\qty{60}{°}$, $P = 0{,}75/1{,}25 = 0{,}60$. Ở $\qty{90}{°}$, $P = 1/1 = 1$.

(b) Ánh sáng bị phân cực mạnh nhất ở chỗ cách Mặt Trời $\qty{90}{°}$. Khi nghiêng đúng góc, kính chặn được nhiều nhất ánh sáng ở đó.

(c) Một phần ánh sáng bị tán xạ hai lần hoặc hơn, bởi không khí, bụi và mặt đất. Mỗi lần tán xạ mới lại trộn các hướng dao động. Vì vậy bầu trời thật luôn ở dưới mô hình, cao nhất khoảng 0,66.
:::

::: answer exr:col-pool
(a) $\qty{1.6}{m}$. (b) Không.
:::

::: solution exr:col-pool
(a) Theo @eq:rfr-apparent-depth, độ sâu trông như bị chia cho $n$, nên độ sâu thật là $1{,}333 \times \qty{1.2}{m} = \qty{1.6}{m}$.

(b) Nước sâu $\qty{1.6}{m}$ còn đứa trẻ cao $\qty{1.4}{m}$. Đầu em sẽ ở dưới mặt nước $\qty{0.2}{m}$. Bể trông đủ cạn để đứng, nhưng thật ra không phải.
:::

::: answer exr:col-fish
(a) $\qty{40.5}{°}$. (b) $\qty{49.5}{°}$ trên đường chân trời. (c) $\qty{1.13}{m}$.
:::

::: solution exr:col-fish
(a) Theo @eq:rfr-snell, $\sin\theta_2 = \sin 60^\circ/1{,}333 = 0{,}866/1{,}333 = 0{,}650$, nên $\theta_2 = 40{,}5^\circ$.

(b) Con cá thấy con chim theo tia sáng trong nước, lệch $\qty{40.5}{°}$ so với phương thẳng đứng. Tức là $90^\circ - 40{,}5^\circ = 49{,}5^\circ$ trên đường chân trời. Trong không khí, con chim chỉ cao $90^\circ - 60^\circ = 30^\circ$ trên đường đó, nên cá thấy chim cao hơn thực tế.

(c) Mép của ô cửa là chỗ các tia từ đường chân trời đi xuống dưới góc giới hạn, $\qty{48.6}{°}$. Bán kính của nó là $\qty{1.0}{m} \times \tan 48{,}6^\circ = \qty{1.13}{m}$.
:::

::: answer exr:col-prism-data
(a) 1,52238 và 1,51432. (b) $\qty{39.14}{°}$ và $\qty{38.43}{°}$. (c) $\qty{0.71}{°}$.
:::

::: solution exr:col-prism-data
(a) Bảng cho $n = 1{,}52238$ ở $\qty{486.1}{nm}$ và $n = 1{,}51432$ ở $\qty{656.3}{nm}$.

(b) Với $A = 60^\circ$, @eq:rfr-min-deviation cho $\sin\big((60^\circ + \delta_\mathrm{m})/2\big) = n \sin 30^\circ = n/2$. Vậy $\delta_\mathrm{m} = 2\arcsin(n/2) - 60^\circ$. Với màu lam, $\arcsin 0{,}76119 = 49{,}57^\circ$ và $\delta_\mathrm{m} = 39{,}14^\circ$. Với màu đỏ, $\arcsin 0{,}75716 = 49{,}21^\circ$ và $\delta_\mathrm{m} = 38{,}43^\circ$.

(c) Hai vạch ló ra lệch nhau $39{,}14^\circ - 38{,}43^\circ = 0{,}71^\circ$, lớn hơn bề rộng của Mặt Trăng tròn một chút.
:::

::: answer exr:col-fibre
(a) $\qty{80.6}{°}$. (b) Có. (c) Thành sợi luôn sạch và kín, và chỉ các tia gần trục được giữ lại.
:::

::: solution exr:col-fibre
(a) Theo @eq:rfr-critical với $n_1 = 1{,}48$ và $n_2 = 1{,}46$, $\sin\theta_\mathrm{c} = 1{,}46/1{,}48 = 0{,}9865$, nên $\theta_\mathrm{c} = 80{,}6^\circ$.

(b) Tia sáng gặp thành sợi dưới góc $\qty{85}{°}$, lớn hơn góc giới hạn, nên nó bị phản xạ toàn phần và ở lại trong lõi.

(c) Một thành thủy tinh trần trong không khí sẽ để thoát ánh sáng ở bất cứ chỗ nào bụi, nước hay ngón tay chạm vào. Có lớp vỏ bọc, thành phản xạ nằm bên trong thủy tinh, kín khỏi tất cả những thứ đó. Bước nhảy nhỏ của chiết suất cũng chỉ giữ lại các tia chạy gần như dọc theo sợi. Các tia này đi những quãng đường gần như bằng nhau, nên một chớp sáng ngắn vẫn ngắn sau một sợi dài.
:::

::: answer exr:col-diamond
(a) $\qty{24.4}{°}$. (b) Bằng một nửa góc của nước. (c) Phần lớn ánh sáng bên trong gặp các mặt dưới góc lớn hơn góc giới hạn.
:::

::: solution exr:col-diamond
(a) Theo @eq:col-critical, $\sin\theta_\mathrm{c} = 1/2{,}42 = 0{,}413$, nên $\theta_\mathrm{c} = 24{,}4^\circ$.

(b) Nước có $\qty{48.6}{°}$, nên góc giới hạn của kim cương chỉ bằng một nửa.

(c) Ánh sáng bên trong viên kim cương chỉ thoát ra được nếu nó gặp một mặt trong phạm vi $\qty{24.4}{°}$ quanh pháp tuyến. Phần lớn các tia gặp các mặt sau dưới góc lớn hơn và bị phản xạ. Các mặt của viên kim cương đã mài được đặt sao cho những tia này dội ngược lên đỉnh và ló ra ở đó, gần pháp tuyến. Vì vậy viên kim cương gửi phần lớn ánh sáng đi vào nó ngược về phía người xem, và nó lấp lánh.
:::
