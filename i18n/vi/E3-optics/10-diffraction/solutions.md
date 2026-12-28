---
title: Lời giải
source: content/E3-optics/10-diffraction/solutions.md
source_hash: "8875baa7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dif-ready
1. Tổng có độ dài $\sqrt{1^2 + 1^2} = \sqrt{2} = 1{,}41$. Bình phương của tổng bằng 2, nên độ rọi năng lượng gấp đôi độ rọi năng lượng của một phasor.
2. Hiệu đường đi là $\qty{0.10}{mm} \times 0{,}0065 = \qty{650}{nm}$, bằng một bước sóng của ánh sáng đỏ.
3. $\lambda/a = 650 \times 10^{-9}/(1{,}0 \times 10^{-4}) = 6{,}5 \times 10^{-3}$ rad. Ở \qty{2.0}{m}, góc này thêm $\qty{2.0}{m} \times 6{,}5 \times 10^{-3} = \qty{13}{mm}$ mỗi bên.
4. Bán kính là $s/\phi$. Dây cung là $2(s/\phi)\sin(\phi/2)$.
5. 0,998 với $x = 0{,}1$; $2/\pi = 0{,}637$ với $x = \pi/2$; và 0 với $x = \pi$.
:::

::: answer chk:dif-huygens-fresnel
1. $K = 1$ tại $\chi = 0$, $1/2$ tại $90^\circ$ và 0 tại $180^\circ$.
2. Với $b = \qty{0.10}{mm}$, $N_\mathrm{F} = (1{,}0 \times 10^{-4})^2/(650 \times 10^{-9} \times 2{,}0) = 7{,}7 \times 10^{-3}$. Trường xa đòi hỏi $L \gg b^2/\lambda = \qty{15}{mm}$.
3. Trên khắp lỗ, $r$ chỉ thay đổi một phần nhỏ so với chính nó, nên $1/r$ hầu như không đổi. Nhưng khi $r$ thay đổi nửa bước sóng, $e^{-ikr}$ quay ngược sang hướng đối diện.
4. Tại $X = f\theta = \qty{0.50}{m} \times 6{,}5 \times 10^{-3} = \qty{3.3}{mm}$ tính từ trục.
:::

::: answer chk:dif-slit
1. $a = \lambda L/y = 650 \times 10^{-9} \times 2{,}0/0{,}010 = \qty{0.13}{mm}$.
2. Khi hai mép chênh nhau nửa bước sóng, chuỗi phasor chỉ quay được nửa vòng. Tổng của chuỗi là đường kính của nửa đường tròn, $0{,}637E_0$, chứ không bằng không. Ở một bước sóng, chuỗi khép lại, và các dải triệt tiêu nhau từng cặp.
3. $I = (2/\pi)^2 I_0 = 0{,}405I_0$. Khi đó $\sin\theta = \lambda/(2a) = 3{,}25 \times 10^{-3}$, tức là cách tâm \qty{6.5}{mm} trên tường.
4. Vân hẹp đi còn một phần ba. Độ rọi năng lượng ở tâm vân tăng 9 lần.
:::

::: answer chk:dif-circle
1. $1{,}22 \times 550 \times 10^{-9}/0{,}100 = 6{,}71 \times 10^{-6}$ rad, tức là $1{,}38''$.
2. Các dải của lỗ gần mép thì ngắn, nên phần giữa của lỗ có trọng số lớn hơn. Lỗ đóng vai trò một khe hẹp hơn $D$ một chút, và khe hẹp hơn làm ánh sáng loe ra nhiều hơn.
3. Góc giảm còn một phần ba. Công suất thu được tăng theo diện tích, gấp 9 lần.
4. $0{,}61 \times \qty{500}{nm}/1{,}40 = \qty{0.22}{\micro m}$.
:::

::: answer chk:dif-babinet
1. Chỉ ở giữa, bên trong vết sáng của chùm sáng đi thẳng. Ngoài vết sáng đó, hai ảnh nhiễu xạ giống nhau.
2. Các khoảng tối cách nhau $\lambda L/a$, nên $a = 650 \times 10^{-9} \times 2{,}0/(6{,}5 \times 10^{-3}) = \qty{0.20}{mm}$.
3. Chùm sáng đi thẳng che mất tâm, nên khó đánh dấu vị trí của tâm. Khoảng cách giữa hai khoảng tối không cần đến tâm. Khoảng cách này cũng dài gấp đôi, nên cùng một sai số khi đánh dấu chỉ ảnh hưởng bằng một nửa.
:::

::: answer chk:dif-fresnel
1. $\rho_1 = \sqrt{500 \times 10^{-9} \times 0{,}50} = \qty{0.50}{mm}$.
2. Điểm đó tối. Các phasor của hai đới tạo thành một đường tròn trọn vẹn, nên tổng của chúng bằng không.
3. Xa bản hơn. Theo @eq:dif-zone-plate, $f = \rho_1^2/\lambda$, và ánh sáng lục có bước sóng ngắn hơn.
4. Một phần tư chùm sáng không bị chắn.
:::

## Huygens và Fresnel

::: answer exr:dif-far-distance
(a) \qty{0.12}{m}, và $N_\mathrm{F} = 0{,}12$. (b) $3{,}1 \times 10^7$ m. (c) \qty{744}{m}.
:::

::: solution exr:dif-far-distance
(a) Ở đây $b = \qty{0.25}{mm}$, nên $b^2/\lambda = (2{,}5 \times 10^{-4})^2/(532 \times 10^{-9}) = \qty{0.117}{m}$. Trên màn ở \qty{1.0}{m}, @eq:dif-fresnel-number cho $N_\mathrm{F} = 0{,}117$. Màn nằm trong trường xa, nhưng không xa hơn bao nhiêu.

(b) Ở đây $b = \qty{4.1}{m}$, nên $b^2/\lambda = 4{,}1^2/(550 \times 10^{-9}) = 3{,}1 \times 10^7$ m, khoảng \qty{30000}{km}. Các ngôi sao ở xa hơn thế rất nhiều. Ảnh nhiễu xạ của một ngôi sao vẫn hình thành ở gần, trên mặt phẳng tiêu của gương.

(c) Ở đây $b = \qty{12.5}{m}$, nên $b^2/\lambda = 12{,}5^2/0{,}21 = \qty{744}{m}$. Để thử chảo ăng ten bằng một máy phát nhỏ, các kĩ sư phải đặt máy phát cách xa hơn một kilômét khá nhiều.
:::

::: answer exr:dif-edge-phase
(c) $N_\mathrm{F} < 0{,}25$. (d) Hơn \qty{15}{mm}.
:::

::: solution exr:dif-edge-phase
(a) Đường đi từ mép là $\sqrt{L^2 + b^2} = L\sqrt{1 + b^2/L^2}$. Với $b \ll L$, $\sqrt{1 + u} \approx 1 + u/2$, nên đường đi vào khoảng $L + b^2/(2L)$. Đường đi từ giữa là $L$.

(b) $b^2/(2L) = (b^2/\lambda L)(\lambda/2) = N_\mathrm{F}\lambda/2$.

(c) Pha thêm bằng $k$ nhân với đường đi thêm, $(2\pi/\lambda)(N_\mathrm{F}\lambda/2) = \pi N_\mathrm{F}$. Pha này nhỏ hơn $\pi/4$ khi $N_\mathrm{F} < 0{,}25$.

(d) $N_\mathrm{F} < 0{,}25$ đòi hỏi $L > 4b^2/\lambda$. Với $b = \qty{0.050}{mm}$, điều này là $4 \times (5{,}0 \times 10^{-5})^2/(650 \times 10^{-9}) = \qty{0.015}{m}$. Vì $4b^2 = a^2$, đây chính là quy tắc $L > a^2/\lambda$ của M2.
:::

::: answer exr:dif-slit-eye
(b) $20'$, khoảng hai phần ba Mặt Trăng. (c) \qty{0.098}{mm}.
:::

::: solution exr:dif-slit-eye
(a) Mắt điều tiết vào một ngọn đèn ở xa. Nên mắt đưa mọi ánh sáng tới theo một hướng về một điểm của màng lưới. Vì vậy ánh sáng rời khe theo hướng $\theta$ gặp nhau tại một điểm. Đó là ảnh nhiễu xạ xa, xếp theo hướng, như thấu kính cho thấy trên mặt phẳng tiêu.

(b) Vân sáng giữa chiếm góc $2\lambda/a = 2 \times 589 \times 10^{-9}/(2{,}0 \times 10^{-4}) = 5{,}89 \times 10^{-3}$ rad, tức là $20'$. Mặt Trăng rộng $31'$, nên vân rộng khoảng hai phần ba Mặt Trăng.

(c) Trên màng lưới, vân rộng $\qty{16.7}{mm} \times 5{,}89 \times 10^{-3} = \qty{0.098}{mm}$.
:::

## Nhiễu xạ qua một khe

::: answer exr:dif-zeros-width
(a) \qty{0.100}{mm}.
:::

::: solution exr:dif-zeros-width
(a) Mỗi điểm không bậc ba cách tâm $\qty{95.8}{mm}/2 = \qty{47.9}{mm}$, ở góc $0{,}0479/3{,}00 = 0{,}01597$ rad. Góc nhỏ, nên $\sin\theta = \theta$. @eq:dif-slit-zeros với $m = 3$ cho $a = 3\lambda/\sin\theta = 3 \times 532 \times 10^{-9}/0{,}01597 = \qty{1.00e-4}{m}$, tức là \qty{0.100}{mm}.

(b) Hai điểm không bậc ba cách nhau xa gấp ba lần hai điểm không bậc một. Khi đó cùng sai số của thước dây chỉ là một phần nhỏ bằng một phần ba so với khoảng cách. Nên độ rộng có sai số tương đối bằng một phần ba.
:::

::: answer exr:dif-side-maxima
(b) $\beta = 1{,}4303\pi$ và $2{,}4590\pi$. (c) 0,0472 và 0,0165. (d) 0,0450 và 0,0162.
:::

::: solution exr:dif-side-maxima
(a) Độ rọi năng lượng có đỉnh ở chỗ $\sin\beta/\beta$ có độ dốc bằng không. Độ dốc này là $(\beta\cos\beta - \sin\beta)/\beta^2$. Độ dốc bằng không ở chỗ $\beta\cos\beta = \sin\beta$, tức là ở chỗ $\tan\beta = \beta$.

(b) Bắt đầu từ $\beta = 4{,}712$. Khi đó $\pi + \arctan 4{,}712 = 4{,}503$, rồi $4{,}494$, rồi $4{,}4934$, và giá trị dừng ở đó. Đó là $1{,}4303\pi$. Với vân thứ hai, bắt đầu từ $7{,}854$. Các bước cho $7{,}727$ rồi $7{,}7253$, tức là $2{,}4590\pi$. Mỗi bước cộng $\pi$ hoặc $2\pi$ vào arctang, vì $\tan$ lặp lại sau mỗi $\pi$.

(c) $(\sin 4{,}4934/4{,}4934)^2 = 0{,}0472$ và $(\sin 7{,}7253/7{,}7253)^2 = 0{,}0165$.

(d) $1/(1{,}5\pi)^2 = 0{,}0450$ và $1/(2{,}5\pi)^2 = 0{,}0162$. Các đỉnh thật nằm gần tâm hơn một chút, nơi $1/\beta^2$ lớn hơn, nên chúng cao hơn một chút.
:::

::: answer exr:dif-rectangle-hole
(a) Rộng \qty{6.3}{mm} và cao \qty{19.0}{mm}. (b) Các đốm tạo thành hàng dài hơn theo chiều lên xuống.
:::

::: solution exr:dif-rectangle-hole
(a) @eq:dif-rectangle cho đốm sáng giữa có độ rộng $2\lambda L/a_x$ theo chiều ngang và $2\lambda L/a_y$ theo chiều lên. Theo chiều ngang, $2 \times 633 \times 10^{-9} \times 1{,}5/(3{,}0 \times 10^{-4}) = \qty{6.3}{mm}$. Theo chiều lên, $2 \times 633 \times 10^{-9} \times 1{,}5/(1{,}0 \times 10^{-4}) = \qty{19.0}{mm}$.

(b) Cạnh thấp của lỗ làm ánh sáng loe lên xuống, gấp ba lần cạnh rộng làm nó loe theo chiều ngang. Nên ảnh nhiễu xạ là một lưới đốm cao gấp ba lần độ rộng. Các đốm sáng nhất tạo thành một hàng lên xuống đi qua tâm. Hình dạng của ảnh xoay một góc vuông so với hình dạng của lỗ.
:::

::: answer exr:dif-double-slit
(a) \qty{10.8}{mm}. (b) \qty{65}{mm}. (d) Năm.
:::

::: solution exr:dif-double-slit
(a) @eq:ifr-spacing cho $\lambda L/d = 650 \times 10^{-9} \times 2{,}0/(1{,}20 \times 10^{-4}) = \qty{10.8}{mm}$.

(b) @eq:dif-band-width cho $2\lambda L/a = 2 \times 650 \times 10^{-9} \times 2{,}0/(4{,}0 \times 10^{-5}) = \qty{65}{mm}$.

(c) Vân sáng bậc $m$ nằm ở chỗ $d\sin\theta = m\lambda$. Điểm không thứ nhất của một khe nằm ở chỗ $a\sin\theta = \lambda$, tức là $d\sin\theta = 3\lambda$ vì $d = 3a$. Nên các vân bậc $\pm 3$ rơi vào các điểm không của ảnh nhiễu xạ khe, và thừa số $(\sin\beta/\beta)^2$ xóa mất chúng.

(d) Bên trong vân sáng giữa, $\lvert d\sin\theta\rvert < 3\lambda$, nên các bậc từ $-2$ tới $2$ là vân sáng. Đó là năm vân, như @fig:dif-exr-double-slit cho thấy.
:::

::: answer exr:dif-oblique
(b) $\theta = \theta_\mathrm{i}$. (c) $30{,}43^\circ$ và $29{,}57^\circ$, độ rộng $0{,}860^\circ$ so với $0{,}745^\circ$.
:::

::: solution exr:dif-oblique
(a) Sóng nghiêng không tới mọi điểm của khe cùng lúc. Tại điểm $x'$, sóng tới với pha $-kx'\sin\theta_\mathrm{i}$, đo từ giữa khe. Đường đi tới một điểm xa theo hướng $\theta$ ngắn hơn $x'\sin\theta$, và điều này thêm pha $kx'\sin\theta$. Nên sóng con từ $x'$ có pha $kx'(\sin\theta - \sin\theta_\mathrm{i})$. Tích phân của @sec:dif-slit vẫn như cũ, với $\sin\theta - \sin\theta_\mathrm{i}$ thay cho $\sin\theta$. Nên $\beta = \pi a(\sin\theta - \sin\theta_\mathrm{i})/\lambda$, và các điểm không nằm ở $\beta = m\pi$, tức là $a(\sin\theta - \sin\theta_\mathrm{i}) = m\lambda$.

(b) Tâm có $\beta = 0$, nên $\theta = \theta_\mathrm{i}$. Ánh sáng đi thẳng tiếp.

(c) Ở đây $\lambda/a = 0{,}0065$, nên $\sin\theta = 0{,}5 \pm 0{,}0065$. Hai điểm không thứ nhất nằm ở $\arcsin 0{,}5065 = 30{,}43^\circ$ và $\arcsin 0{,}4935 = 29{,}57^\circ$. Vân rộng $0{,}860^\circ$. Khi tới vuông góc, vân rộng $2\arcsin 0{,}0065 = 0{,}745^\circ$.

(d) Tỉ số là $0{,}860/0{,}745 = 1{,}15$, tức là $1/\cos 30^\circ$. Nhìn từ hướng của chùm tia, khe chỉ rộng $a\cos\theta_\mathrm{i} = \qty{0.087}{mm}$. Khe hẹp hơn cho vân rộng hơn.
:::

::: hint exr:dif-oblique
Sóng phẳng tới hai mép khe vào những thời điểm khác nhau. Viết pha của sóng tại điểm $x'$ trước khi cộng thêm pha của đường đi tới màn.
:::

## Lỗ tròn

::: answer exr:dif-binary
\qty{17}{cm}.
:::

::: solution exr:dif-binary
Góc là $0{,}80'' = 0{,}80/206\,265 = 3{,}88 \times 10^{-6}$ rad. @eq:dif-rayleigh cho $D = 1{,}22\lambda/\theta_\mathrm{R} = 1{,}22 \times 550 \times 10^{-9}/(3{,}88 \times 10^{-6}) = \qty{0.17}{m}$. Trong thực tế, không khí thường làm nhòe các ngôi sao tới cỡ $1''$. Nên ngay cả kính thiên văn lớn hơn cũng chỉ tách được cặp sao này vào một đêm trời lặng.
:::

::: answer exr:dif-moon-laser
(a) \qty{143}{m}. (b) \qty{1.9}{km}; không khí quan trọng hơn. (c) \qty{13}{km}.
:::

::: solution exr:dif-moon-laser
(a) Vân tối thứ nhất nằm ở $1{,}22\lambda/D = 1{,}22 \times 532 \times 10^{-9}/3{,}5 = 1{,}85 \times 10^{-7}$ rad so với trục. Ở $\qty{3.844e8}{m}$, bán kính của vân là \qty{71}{m}, nên đường kính là \qty{143}{m}.

(b) Một giây cung bằng $4{,}85 \times 10^{-6}$ rad, nên vệt sáng rộng $4{,}85 \times 10^{-6} \times \qty{3.844e8}{m} = \qty{1.9}{km}$. Con số này gấp 13 lần độ loe do nhiễu xạ. Không khí quyết định kích thước của vệt sáng, chứ không phải kính thiên văn.

(c) Giờ gương phản xạ góc là lỗ. Vân tối thứ nhất của gương có đường kính $2 \times 1{,}22 \times 532 \times 10^{-9} \times \qty{3.844e8}{m}/0{,}038 = \qty{13}{km}$. Trên đường đi, vệt sáng rộng \qty{1.9}{km}. Chỉ phần gặp bộ phản xạ, cỡ một mét, được gửi trở lại. Trên đường về, kính thiên văn đường kính \qty{3.5}{m} chỉ hứng được một phần cỡ $(3{,}5/13\,000)^2 = 7 \times 10^{-8}$ của ánh sáng quay về. Cùng với hao hụt trong không khí và trong đầu thu, chỉ vài photon của mỗi xung quay về, hoặc ít hơn.
:::

::: answer exr:dif-microscope
(c) 1,34; 0,52 và \qty{0.24}{\micro m}. (d) Không. Vi khuẩn hiện ra như một vết nhòe.
:::

::: solution exr:dif-microscope
(a) Theo @eq:dif-airy-zero, vân tối thứ nhất nằm ở góc $1{,}22\lambda/D$ nhìn từ thấu kính. Ở khoảng cách $f$, góc này ứng với bán kính $1{,}22\lambda f/D = 0{,}61\lambda/[D/(2f)] = 0{,}61\lambda/\tan\alpha$.

(b) Trong dầu, bước sóng là $\lambda/n$, nên mọi độ dài của ảnh nhiễu xạ co lại $n$ lần. Vật kính tốt tuân theo điều kiện sin Abbe. Khi đó tia rời tiêu điểm dưới góc $\alpha$ cắt thấu kính ở độ cao $f\sin\alpha$, chứ không phải $f\tan\alpha$. Nên $D/(2f) = \sin\alpha$, và bán kính là $0{,}61\lambda/(n\sin\alpha) = 0{,}61\lambda/\mathrm{NA}$.

(c) $0{,}61 \times 0{,}55/0{,}25 = \qty{1.34}{\micro m}$, $0{,}61 \times 0{,}55/0{,}65 = \qty{0.52}{\micro m}$ và $0{,}61 \times 0{,}55/1{,}40 = \qty{0.24}{\micro m}$.

(d) Ngay cả vật kính tốt nhất cũng không tách được các điểm gần nhau hơn \qty{0.24}{\micro m}. Vi khuẩn cỡ \qty{0.2}{\micro m} hiện ra như một vết cỡ đĩa Airy. Kính hiển vi cho thấy vi khuẩn có ở đó, nhưng không cho thấy hình dạng. Kính hiển vi điện tử, với bước sóng ngắn hơn rất nhiều, cho thấy hình dạng đó.
:::

::: hint exr:dif-microscope
Với (a), tìm góc của vân tối từ @eq:dif-airy-zero rồi đổi nó thành khoảng cách trên mặt phẳng tiêu. Với (b), hãy hỏi điều gì xảy ra với bước sóng trong dầu.
:::

::: answer exr:dif-pupil-cones
(a) $1{,}15'$ và \qty{5.6}{\micro m}. (b) \qty{2.3}{mm}.
:::

::: solution exr:dif-pupil-cones
(a) $\theta_\mathrm{R} = 1{,}22 \times 550 \times 10^{-9}/(2{,}0 \times 10^{-3}) = 3{,}36 \times 10^{-4}$ rad, tức là $1{,}15'$. Trên màng lưới, bán kính của đĩa Airy là $\qty{16.7}{mm} \times 3{,}36 \times 10^{-4} = \qty{5.6}{\micro m}$.

(b) Hai tế bào nón tạo thành chu kì $\qty{4.8}{\micro m}$. Bán kính $1{,}22\lambda f/D$ bằng giá trị này khi $D = 1{,}22 \times 550 \times 10^{-9} \times 0{,}0167/(4{,}8 \times 10^{-6}) = \qty{2.3}{mm}$.

(c) Với đồng tử rộng hơn, đĩa Airy nhỏ hơn chu kì của hai tế bào nón. Khi đó các tế bào nón không thể báo về chi tiết mảnh hơn mà quang học mang tới. Đồng tử rộng còn cho các tia gần mép thủy tinh thể và giác mạc đi vào, và các tia này làm nhòe ảnh. Nên mắt nhìn rõ nhất với đồng tử cỡ vài milimét.
:::

## Sợi tóc và lỗ

::: answer exr:dif-wire
\qty{0.160}{mm}, đúng như ghi trên cuộn dây.
:::

::: solution exr:dif-wire
Hai khoảng tối thứ tư nằm ở $\pm y_4$, nên theo @eq:dif-hair-zeros chúng cách nhau $2y_4 = 8\lambda L/a$. Giải ra độ dày: $a = 8 \times 650 \times 10^{-9} \times 3{,}00/0{,}0975 = 1{,}60 \times 10^{-4}$ m, tức \qty{0.160}{mm}. Kết quả khớp với cuộn dây.
:::

::: answer exr:dif-corona
(a) \qty{22.7}{\micro m}. (b) $1{,}39^\circ$.
:::

::: solution exr:dif-corona
(a) Theo @eq:dif-airy-zero, vân tối thứ nhất của lỗ tròn nằm ở $\sin\theta_1 = 1{,}22\lambda/d$. Nên $d = 1{,}22 \times 650 \times 10^{-9}/\sin 2{,}0^\circ = 1{,}22 \times 650 \times 10^{-9}/0{,}0349 = \qty{22.7}{\micro m}$.

(b) $\sin\theta_1 = 1{,}22 \times 450 \times 10^{-9}/(22{,}7 \times 10^{-6}) = 0{,}0242$, nên $\theta_1 = 1{,}39^\circ$.

(c) Góc của vân tối tăng theo bước sóng. Ánh sáng xanh lam tối trước tiên, ở $1{,}39^\circ$, rồi tới ánh sáng lục ở khoảng $1{,}7^\circ$. Từ đó tới $2{,}0^\circ$, ánh sáng đỏ vẫn còn sáng, nên mép đĩa có màu đỏ.

(d) Mỗi cỡ giọt nước đặt các vành ở những góc riêng. Khi có nhiều cỡ, vân tối của cỡ này rơi vào vân sáng của cỡ khác, và tổng là một vầng sáng đều.
:::

## Nhiễu xạ Fresnel

::: answer exr:dif-zone-count
3,64; 1,82 và 0,91 đới. $1{,}17I_A$, $0{,}32I_A$ và $3{,}92I_A$.
:::

::: solution exr:dif-zone-count
Lỗ có bán kính $b = \qty{1.0}{mm}$, nên $N_\mathrm{F} = (1{,}0 \times 10^{-3})^2/(550 \times 10^{-9}L)$. Số này bằng 3,64 ở \qty{0.50}{m}, 1,82 ở \qty{1.0}{m} và 0,91 ở \qty{2.0}{m}. Theo @eq:dif-axis, $I_P = 4I_A\sin^2(\pi N_\mathrm{F}/2)$. Biểu thức này cho $4\sin^2(5{,}71)I_A = 1{,}17I_A$, $4\sin^2(2{,}86)I_A = 0{,}32I_A$ và $4\sin^2(1{,}43)I_A = 3{,}92I_A$. Ở \qty{2.0}{m}, lỗ chứa gần một đới, và trục sáng gần gấp bốn lần chùm sáng không bị chắn.
:::

::: answer exr:dif-pinhole-camera
(a) $2b$. (b) $1{,}22\lambda L/b$. (c) Lỗ đường kính \qty{0.52}{mm}, có bán kính bằng 0,78 lần bán kính của đới thứ nhất.
:::

::: solution exr:dif-pinhole-camera
(a) Các tia từ một điểm ở xa song song với nhau. Chúng đi qua toàn bộ lỗ và tạo một vệt sáng rộng bằng lỗ, tức $2b$.

(b) Theo @eq:dif-airy-zero, vân tối thứ nhất nằm ở góc $1{,}22\lambda/(2b)$. Trên phim, ở khoảng cách $L = \qty{0.20}{m}$, đĩa có đường kính $2L \times 1{,}22\lambda/(2b) = 1{,}22\lambda L/b$.

(c) Hai bề rộng bằng nhau khi $2b = 1{,}22\lambda L/b$, nên $b^2 = 0{,}61\lambda L = 0{,}61 \times 550 \times 10^{-9} \times 0{,}20 = 6{,}7 \times 10^{-8}$ m². Khi đó $b = \qty{0.26}{mm}$, và lỗ có đường kính \qty{0.52}{mm}. Đới thứ nhất có bán kính $\sqrt{\lambda L} = \qty{0.33}{mm}$, nên $b$ bằng 0,78 lần bán kính đó. Lỗ kim tốt nhất chứa hơn một nửa đới thứ nhất một chút.

(d) Lỗ lớn hơn làm vệt sáng của các tia rộng hơn. Lỗ nhỏ hơn làm đĩa Airy rộng hơn. Độ nhòe nhỏ nhất ở gần lỗ của câu (c), nơi hai bề rộng bằng nhau.
:::

::: answer exr:dif-zone-areas
(c) Diện tích chia cho khoảng cách trung bình bằng $\pi\lambda$ với mọi đới.
:::

::: solution exr:dif-zone-areas
(a) Khoảng cách từ vành bán kính $\rho_n$ tới $P$ là $\sqrt{L^2 + \rho_n^2}$. Cho khoảng cách này bằng $L + n\lambda/2$ rồi bình phương: $L^2 + \rho_n^2 = L^2 + n\lambda L + n^2\lambda^2/4$. Nên $\rho_n^2 = n\lambda L + n^2\lambda^2/4$.

(b) Diện tích của đới thứ $n$ là $\pi(\rho_n^2 - \rho_{n-1}^2)$. Các số hạng đầu cho $\pi\lambda L$. Các số hạng thứ hai cho $\pi\lambda^2[n^2 - (n - 1)^2]/4 = \pi\lambda^2(2n - 1)/4$.

(c) Đưa $\pi\lambda$ ra ngoài diện tích: diện tích bằng $\pi\lambda[L + (2n - 1)\lambda/4]$. Ngoặc vuông là khoảng cách trung bình từ đới tới $P$, nên tỉ số bằng $\pi\lambda$.

(d) Mỗi đới góp một phasor có độ lớn bằng diện tích chia cho khoảng cách, nhân với $K$. Các đới ngoài lớn hơn một chút, và ở xa hơn một chút, theo cùng một thừa số. Nên nếu không có $K$, mọi đới sẽ góp các phasor dài bằng nhau, và đường xoắn sẽ là một đường tròn. Hệ số nghiêng $K$ giảm chậm khi các đới nằm xa hơn. Chỉ riêng thừa số này làm đường xoắn cuộn vào trong.
:::

::: hint exr:dif-zone-areas
Với câu (a), hãy bình phương $L + n\lambda/2$. Với câu (c), hãy viết diện tích dưới dạng $\pi\lambda$ nhân với một ngoặc vuông. Rồi so sánh ngoặc vuông với khoảng cách từ giữa đới tới $P$.
:::

::: answer exr:dif-poisson-ball
(a) 7,8 đới. (b) \qty{0.12}{mm}. (c) \qty{0.16}{mm}. Có.
:::

::: solution exr:dif-poisson-ball
(a) Viên bi có bán kính $b = \qty{2.5}{mm}$, nên $N_\mathrm{F} = (2{,}5 \times 10^{-3})^2/(532 \times 10^{-9} \times 1{,}5) = 7{,}8$.

(b) Vòng tối thứ nhất nằm ở $0{,}38\lambda L/b = 0{,}38 \times 532 \times 10^{-9} \times 1{,}5/(2{,}5 \times 10^{-3}) = 1{,}2 \times 10^{-4}$ m, tức \qty{0.12}{mm}.

(c) Đới ở vành có bề rộng $\lambda L/(2b) = 532 \times 10^{-9} \times 1{,}5/(5{,}0 \times 10^{-3}) = 1{,}6 \times 10^{-4}$ m, tức \qty{0.16}{mm}. Viên bi của ổ bi tròn tới khoảng một micrômét, tốt hơn mức này cả trăm lần.
:::

::: answer exr:dif-edge-distance
(a) \qty{0.49}{mm}. (b) \qty{8.3}{m}.
:::

::: solution exr:dif-edge-distance
(a) Vân thứ nhất nằm ở $w_0 = -1{,}22$, tức ở $X = 1{,}22\sqrt{\lambda L/2}$. Ở \qty{0.50}{m}, $\sqrt{650 \times 10^{-9} \times 0{,}25} = \qty{0.403}{mm}$, và $X = \qty{0.49}{mm}$.

(b) Giải $X = 1{,}22\sqrt{\lambda L/2}$ theo $L$: $L = 2(X/1{,}22)^2/\lambda = 2 \times (1{,}64 \times 10^{-3})^2/(650 \times 10^{-9}) = \qty{8.3}{m}$. Khoảng cách gấp bốn thì bề rộng gấp đôi, nên muốn bề rộng lớn thì cần một căn phòng dài.
:::

## Bài thực hành

::: answer exr:dif-lab-slit
(a) \qty{13.0}{mm}. (b) \qty{7.7}{m}.
:::

::: solution exr:dif-lab-slit
(a) Hệ số góc là $s = 2\lambda L/a = 2 \times 650 \times 10^{-9} \times 2{,}00/(0{,}20 \times 10^{-3}) = 1{,}30 \times 10^{-2}$ m, tức \qty{13.0}{mm}. Hệ số góc này bằng một nửa hệ số góc của khe dùng một tờ giấy.

(b) Hai khoảng tối thứ mười cách nhau $D_{10} = 20\lambda L/a$. Giải theo $L$: $L = 0{,}50 \times 0{,}20 \times 10^{-3}/(20 \times 650 \times 10^{-9}) = \qty{7.7}{m}$.
:::

::: answer exr:dif-lab-tan
(b) Bậc 6,5 cho sợi vải và bậc 16 cho sợi tóc.
:::

::: solution exr:dif-lab-tan
(a) Đặt $s = \sin\theta = m\lambda/a$. Khi đó $\tan\theta = s/\sqrt{1 - s^2}$. Với $s$ nhỏ, $1/\sqrt{1 - s^2} \approx 1 + s^2/2$, nên $y_m = L\tan\theta \approx L s(1 + s^2/2)$. Khoảng cách giữa hai bên là $D_m = 2y_m \approx (2\lambda L/a)\,m\,[1 + (m\lambda/a)^2/2]$.

(b) Số hạng hiệu chỉnh đạt 1 phần trăm khi $(m\lambda/a)^2/2 = 0{,}01$, nên $m\lambda/a = 0{,}141$ và $m = 0{,}141a/\lambda$. Với sợi vải, $m = 0{,}141 \times 30 \times 10^{-6}/(650 \times 10^{-9}) = 6{,}5$. Với sợi tóc, $m = 16$.

(c) Các điểm ngoài xa nằm hơi cao hơn đường thẳng của mô hình. Khi đó đường thẳng khớp với cả mười điểm có hệ số góc quá lớn, và @eq:dif-lab-width cho độ rộng quá nhỏ. Với sợi tóc của bài thực hành, sai số vào khoảng 0,4 phần trăm. Với sợi vải mảnh, sai số vào khoảng 2,6 phần trăm. Vậy chỉ nên khớp các bậc bên trong, hoặc dùng $\tan\theta$ trong mô hình.
:::

::: hint exr:dif-lab-tan
Viết $\tan\theta = \sin\theta/\cos\theta$, với $\cos\theta = \sqrt{1 - \sin^2\theta}$, rồi khai triển khi $\sin\theta$ nhỏ, như ở @sec:dif-huygens-fresnel.
:::
