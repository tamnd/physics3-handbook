---
title: Lời giải
source: content/R1-special-relativity/10-light-and-doppler/solutions.md
source_hash: "594f9643"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dop-ready
1. Ở $\beta = 0{,}6$ thì $\kappa = \sqrt{1{,}6/0{,}4} = 2$. Ở $\beta = 0{,}8$ thì $\kappa = \sqrt{1{,}8/0{,}2} = 3$.
2. Photon có $E = pc$, nên $pc = \qty{2}{eV}$. Tần số của nó là $f = E/h = 2/(4{,}1357 \times 10^{-15}) = \qty{4.836e14}{Hz}$.
3. $\gamma = 1{,}25$, nên $E' = 1{,}25\,(10 - 0{,}6 \times 6) = \qty{8}{GeV}$ và $p'_x c = 1{,}25\,(6 - 0{,}6 \times 10) = 0$, còn $p'_y c = \qty{8}{GeV}$ không đổi. Ở đây $E^2 - (pc)^2 = 100 - 36 - 64 = 0$: hạt là một photon, và trong $S'$ nó chuyển động dọc theo $y'$.
4. Nguồn chuyển động trong không khí về phía bạn, nên tần số là $440 \times 343/(343 - 30) = \qty{482.2}{Hz}$.
:::

::: answer chk:dop-doppler
1. $D = \sqrt{0{,}2/1{,}8} = 1/3$, nên bước sóng là $3 \times 500 = \qty{1500}{nm}$, trong vùng hồng ngoại.
2. Bước sóng dài hơn, nên ngôi sao đang lùi xa. Theo @eq:dop-wavelength, $\lambda/\lambda_0 = 1{,}002$, nên $D = 1/1{,}002$. Giải $D^2 = (1 + \beta)/(1 - \beta)$ theo $\beta$: $\beta = (D^2 - 1)/(D^2 + 1) = -0{,}001998$. Ngôi sao lùi xa với tốc độ $0{,}001998c$, tức \qty{599}{km/s}.
3. Với ánh sáng, không có không khí nào để phân biệt hai trường hợp. Theo tiên đề thứ nhất, chỉ tốc độ mà hai bên tiến lại gần nhau mới có thể có mặt trong công thức, và cả hai trường hợp đều có $D = \sqrt{1{,}5/0{,}5} = 1{,}732$.
:::

::: answer chk:dop-any-angle
1. Ở $0{,}8c$ thì $\gamma = 5/3$. Ở $90°$ trong hệ quy chiếu của máy thu, $f/f_0 = 1/\gamma = 0{,}6$. Ở $90°$ trong hệ quy chiếu của nguồn, $f/f_0 = \gamma = 1{,}667$.
2. $\cos\theta_0 = (1 - 0{,}6)/0{,}8 = 0{,}5$, nên $\theta_0 = 60°$.
3. $\beta = 1{,}0007 \times 10^{-4}$, và $1 - 1/\gamma \approx \beta^2/2 = 5{,}0 \times 10^{-9}$, tức năm phần tỉ.
:::

::: answer chk:dop-aberration
1. Theo @eq:dop-aberration, $\cos\theta = (0{,}5 + 0{,}6)/(1 + 0{,}6 \times 0{,}5) = 1{,}1/1{,}3 = 0{,}8462$, nên $\theta = 32{,}2°$.
2. $\sin\theta_\mathrm{h} = 0{,}01$, nên $\theta_\mathrm{h} = 0{,}01$ rad, tức $0{,}573°$.
3. Độ nghiêng suy ra từ phép biến đổi Lorentz cho hướng của ánh sáng, @eq:dop-starlight. Nó phụ thuộc vào vận tốc của kính thiên văn đối với hệ quy chiếu trong đó ánh sáng rơi thẳng xuống, và nó không cần ête. Hình elip hằng năm đến từ sự thay đổi vận tốc của Trái Đất trong một năm.
:::

## Bài tập

::: answer exr:dop-radar
(a) $D^2 f$. (b) \qty{4833}{Hz}. (c) Khoảng $\qty{5e-4}{Hz}$.
:::

::: solution exr:dop-radar
(a) Ô tô tiến về phía súng, nên nó nhận được tần số $Df$. Nó gửi tần số đó trở lại như một nguồn tiến về phía súng, và súng nhận được $D \times Df = D^2 f$. (b) Ở đây $\beta = 30/299\,792\,458 = 1{,}0007 \times 10^{-7}$. Theo @eq:dop-factor, $D^2 = (1 + \beta)/(1 - \beta)$, nên $D^2 - 1 = 2\beta/(1 - \beta) = 2{,}0014 \times 10^{-7}$. Độ dịch là $2{,}0014 \times 10^{-7} \times 24{,}15 \times 10^9 = \qty{4833}{Hz}$. (c) Khai triển $D^2 = (1 + \beta)(1 + \beta + \beta^2 + \dots) = 1 + 2\beta + 2\beta^2 + \dots$. Phần bậc hai là $2\beta^2 f = 2 \times (1{,}0007 \times 10^{-7})^2 \times 24{,}15 \times 10^9 = \qty{4.8e-4}{Hz}$, nhỏ hơn rất xa mức mà súng phân giải được.
:::

::: answer exr:dop-relay
(a) Mỗi hệ số bằng $\sqrt{0{,}5/1{,}5} = 0{,}5774$, và tích của chúng là $1/3$. (b) $0{,}8c$, và $D = 1/3$. (c) Lôgarit của $D$ là độ nhanh, và các độ nhanh cộng được với nhau.
:::

::: solution exr:dop-relay
(a) Tàu chuyển tiếp lùi xa nguồn với tốc độ $0{,}5c$, nên $\beta = -0{,}5$ và $D_1 = \sqrt{0{,}5/1{,}5} = 0{,}5774$. Máy thu lùi xa tàu chuyển tiếp với tốc độ $0{,}5c$, nên cũng có $D_2 = 0{,}5774$. Máy thu nhận được tần số $D_2 D_1 f_0$, và $D_1 D_2 = 0{,}5/1{,}5 = 1/3$. (b) Theo @eq:lrt-add, máy thu chuyển động đối với nguồn với tốc độ $(0{,}5 + 0{,}5)/(1 + 0{,}25) = 0{,}8$ lần $c$. Ở $\beta = -0{,}8$, @eq:dop-factor cho $D = \sqrt{0{,}2/1{,}8} = 1/3$, giống như ở (a). (c) Theo @sec:dop-doppler, $D = e^\phi$ với $\phi$ là độ nhanh tiến lại gần, ở đây mang dấu âm. Hai phép chuyển hệ nối tiếp nhau thì cộng các độ nhanh của chúng (@eq:lrt-rapidity-sum), nên các hệ số của chúng nhân với nhau: $e^{\phi_1}e^{\phi_2} = e^{\phi_1 + \phi_2}$.
:::

::: answer exr:dop-second-order
Ánh sáng: 1,01005038. Nguồn chuyển động: 1,01010101. Người nghe chuyển động: 1,01000000. Mỗi hiệu đều gần bằng $\beta^2/2 = 5 \times 10^{-5}$.
:::

::: solution exr:dop-second-order
Ở $\beta = 0{,}01$, hệ số của ánh sáng là $\sqrt{1{,}01/0{,}99} = 1{,}01005038$. Hệ số của một nguồn chuyển động là $1/0{,}99 = 1{,}01010101$, và hệ số của một người nghe chuyển động là $1{,}01000000$. Theo @eq:dop-series, ánh sáng có số hạng $\beta^2/2 = 5{,}0 \times 10^{-5}$ ngoài $1 + \beta$, còn nguồn chuyển động có $\beta^2 = 1{,}0 \times 10^{-4}$. Các hiệu là $1{,}01005038 - 1{,}01000000 = 5{,}04 \times 10^{-5}$ và $1{,}01010101 - 1{,}01005038 = 5{,}06 \times 10^{-5}$. Cả hai đều bằng $5{,}0 \times 10^{-5}$ với hai chữ số; phần dư nhỏ đến từ các số hạng bậc ba.
:::

::: answer exr:dop-five-angles
\qty{288.7}{nm}, \qty{433.0}{nm}, \qty{577.4}{nm}, \qty{721.7}{nm} và \qty{866.0}{nm}. Ba bước sóng ở $60°$, $90°$ và $120°$ nhìn thấy được.
:::

::: solution exr:dop-five-angles
Ở $0{,}5c$ thì $\gamma = 1/\sqrt{0{,}75} = 1{,}1547$. Theo @eq:dop-angle, bước sóng là $\lambda = \gamma(1 - \beta\cos\theta)\lambda_0 = 577{,}35\,(1 - 0{,}5\cos\theta)$ nm. Ở $\theta = 0$, ngoặc bằng 0,5, và $\lambda = \qty{288.7}{nm}$, trong vùng tử ngoại. Ở $60°$, ngoặc bằng 0,75 và $\lambda = \qty{433.0}{nm}$. Ở $90°$, ngoặc bằng 1 và $\lambda = \qty{577.4}{nm}$. Ở $120°$, ngoặc bằng 1,25 và $\lambda = \qty{721.7}{nm}$. Ở $180°$, ngoặc bằng 1,5 và $\lambda = \qty{866.0}{nm}$, trong vùng hồng ngoại. Chỉ ba giá trị ở giữa nằm trong khoảng từ \qty{380}{nm} tới \qty{750}{nm}.
:::

::: answer exr:dop-no-shift-limits
(a) $\cos\theta_0 \approx \beta/2 \to 0$ khi $\beta \to 0$, và $\cos\theta_0 \to 1$ khi $\beta \to 1$. (b) $\beta = 2\sqrt{2}/3 = 0{,}9428$, khi đó $\gamma = 3$. (c) $29{,}8°$ và $17{,}0°$.
:::

::: solution exr:dop-no-shift-limits
(a) Ở tốc độ thấp, $1/\gamma = 1 - \beta^2/2 + \dots$, nên $1 - 1/\gamma \approx \beta^2/2$ và $\cos\theta_0 \approx \beta/2$. Giá trị này tiến tới 0, và $\theta_0$ tiến tới $90°$. Khi $\beta \to 1$ thì $1/\gamma \to 0$, và $\cos\theta_0 \to 1/1 = 1$, nên $\theta_0 \to 0$. (b) Thử $\gamma = 3$, khi đó $\beta = \sqrt{1 - 1/9} = 2\sqrt{2}/3 = 0{,}9428$. Lúc này $\cos\theta_0 = (2/3)/(2\sqrt{2}/3) = 1/\sqrt{2}$, và $\theta_0 = 45°$. Giá trị của $\cos\theta_0$ tăng theo $\beta$, nên đây là tốc độ duy nhất. (c) Ở $0{,}99c$ thì $\gamma = 7{,}0888$ và $\cos\theta_0 = 0{,}85893/0{,}99 = 0{,}86761$, nên $\theta_0 = 29{,}8°$. Ở $0{,}999c$ thì $\gamma = 22{,}366$ và $\cos\theta_0 = 0{,}95529/0{,}999 = 0{,}95625$, nên $\theta_0 = 17{,}0°$.
:::

::: answer exr:dop-two-formulas
(a) và (b) $1/(\gamma(1 - \beta\cos\theta)) = \gamma(1 + \beta\cos\theta')$. (c) Cả hai đều cho $1/\gamma$.
:::

::: hint exr:dop-two-formulas
Đưa phân số của @eq:dop-aberration về mẫu số chung $1 + \beta\cos\theta'$. Các số hạng chứa $\beta\cos\theta'$ triệt tiêu, và $1 - \beta^2 = 1/\gamma^2$.
:::

::: solution exr:dop-two-formulas
(a) Với @eq:dop-aberration,

$$
1 - \beta\cos\theta = \frac{(1 + \beta\cos\theta') - \beta(\cos\theta' + \beta)}{1 + \beta\cos\theta'} = \frac{1 - \beta^2}{1 + \beta\cos\theta'} = \frac{1}{\gamma^2(1 + \beta\cos\theta')} .
$$

Các số hạng $\beta\cos\theta'$ và $-\beta\cos\theta'$ triệt tiêu nhau ở tử số, và $1 - \beta^2 = 1/\gamma^2$. (b) Thay (a) vào @eq:dop-angle:

$$
\frac{f}{f_0} = \frac{1}{\gamma(1 - \beta\cos\theta)} = \frac{\gamma^2(1 + \beta\cos\theta')}{\gamma} = \gamma(1 + \beta\cos\theta') ,
$$

đó chính là @eq:dop-angle-source. (c) Ở $\theta = 90°$, công thức ngược của @eq:dop-aberration cho $\cos\theta' = (0 - \beta)/(1 - 0) = -\beta$. Khi đó @eq:dop-angle-source cho $\gamma(1 - \beta^2) = 1/\gamma$, còn @eq:dop-angle cho trực tiếp $1/\gamma$.
:::

::: answer exr:dop-headlight-electron
$\gamma = 1957$, và nửa góc là \qty{0.511}{mrad}, tức $0{,}0293°$.
:::

::: solution exr:dop-headlight-electron
$\gamma = 1000/0{,}511 = 1957$. Theo @eq:dop-headlight, $\sin\theta_\mathrm{h} = 1/1957 = 5{,}11 \times 10^{-4}$. Với một góc nhỏ như vậy, sin bằng góc tính bằng radian, nên $\theta_\mathrm{h} = \qty{0.511}{mrad}$. Tính bằng độ, góc này là $5{,}11 \times 10^{-4} \times 180/\pi = 0{,}0293°$.
:::

::: answer exr:dop-ship-star
(a) $60°$. (b) Xanh hơn, theo hệ số $\gamma = 1{,}155$. (c) Cách hướng chuyển động hơn $60°$.
:::

::: solution exr:dop-ship-star
(a) Trong hệ quy chiếu của các ngôi sao, ánh sáng của ngôi sao đi vuông góc với chuyển động, với $\cos\theta = 0$. Trong hệ quy chiếu của con tàu, nó có $\cos\theta' = (0 - 0{,}5)/(1 - 0) = -0{,}5$. Vậy nó đến từ hướng có côsin $+0{,}5$ về phía trước, ở $60°$ so với hướng chuyển động. (b) Phép chuyển hệ áp lên động lượng bốn chiều sang hệ quy chiếu của con tàu cho $E' = \gamma(E - \beta p_x c)$ với $p_x = 0$, nên $E' = \gamma E$. Ở $0{,}5c$ thì $\gamma = 1/\sqrt{0{,}75} = 1{,}155$, và ánh sáng bị dịch về phía xanh theo hệ số đó. (c) Các ngôi sao ở $90°$ trong hệ quy chiếu của các ngôi sao hiện ra ở $60°$, và nửa bầu trời phía trước con tàu dồn vào trong hình nón đó. Các ngôi sao phía sau con tàu lấp phần còn lại của bầu trời của phi hành đoàn, cách hướng chuyển động hơn $60°$.
:::

::: answer exr:dop-cone-energy
(a) $\beta = 0{,}99499$ và $\theta_\mathrm{h} = 5{,}74°$. (b) 19,95; 10 và 0,0501. (c) $\theta' = 154{,}8°$ và $\theta = 25{,}2°$, chính là góc không có dịch chuyển.
:::

::: hint exr:dop-cone-energy
Với (c), đặt $\gamma(1 + \beta\cos\theta') = 1$ trong @eq:dop-angle-source, rồi thay kết quả vào @eq:dop-aberration.
:::

::: solution exr:dop-cone-energy
(a) $\beta = \sqrt{1 - 1/\gamma^2} = \sqrt{0{,}99} = 0{,}99499$. Theo @eq:dop-headlight, $\sin\theta_\mathrm{h} = 0{,}1$, nên $\theta_\mathrm{h} = 5{,}74°$. (b) Theo @eq:dop-angle-source, năng lượng được nhân với $\gamma(1 + \beta\cos\theta')$. Ở $\theta' = 0$, thừa số này là $10 \times 1{,}99499 = 19{,}95$. Ở $90°$, nó là $\gamma = 10$. Ở $180°$, nó là $10 \times 0{,}00501 = 0{,}0501$. (c) Năng lượng giữ nguyên giá trị khi $\gamma(1 + \beta\cos\theta') = 1$, nên $\cos\theta' = -(1 - 1/\gamma)/\beta = -0{,}9/0{,}99499 = -0{,}90453$ và $\theta' = 154{,}8°$. Theo @eq:dop-aberration,

$$
\cos\theta = \frac{-0.90453 + 0.99499}{1 - 0.99499 \times 0.90453} = \frac{0.090453}{0.100000} = 0.90453 ,
$$

nên $\theta = 25{,}2°$. Đây là góc không có dịch chuyển của @eq:dop-no-shift, vì $(1 - 1/\gamma)/\beta = 0{,}9/0{,}99499 = 0{,}90453$. Tia giữ nguyên năng lượng rời nguồn về phía sau, và phép chuyển hệ quay nó về phía trước, tới $25{,}2°$.
:::
