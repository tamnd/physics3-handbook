---
title: Lời giải
source: content/Q1-modern-physics/05-compton-effect/solutions.md
source_hash: "9f54ddc1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:xry-xrays
1. Theo @eq:xry-lmin-pm, $\lambda_\mathrm{min} = \qty{1239.84}{pm}/50 = \qty{24.80}{pm}$. Mô hình Kramers đặt đỉnh tại $\frac{3}{2}\lambda_\mathrm{min} = \qty{37.20}{pm}$; một ống thật có đỉnh ngắn hơn một chút, vì bia và cửa sổ hấp thụ các bước sóng dài.
2. Ống đồng có các vạch K của đồng: các electron mang tới $\qty{20}{keV}$, lớn hơn $\qty{8.98}{keV}$ của mép hấp thụ K. Ống molypđen không có vạch K nào, vì mép hấp thụ K của nó ở $\qty{20.0}{keV}$, và một electron cần nhiều hơn năng lượng đó.
3. Electron lấp lỗ trống đến từ lớp L, nơi nó cũng bị liên kết. Photon lấy hiệu $E_\mathrm{L} - E_\mathrm{K}$, hiệu này nhỏ hơn năng lượng $0 - E_\mathrm{K}$ để lấy một electron K ra khỏi nguyên tử.
:::

::: answer chk:xry-bragg
1. $\sin\theta = 0{,}154/(2 \times 0{,}200) = 0{,}385$, nên $\theta = \qty{22.64}{°}$, và chùm tia quay một góc $2\theta = \qty{45.29}{°}$.
2. Cô ấy đặt $90° - \theta$ thay cho $\theta$. Với một phản xạ có $\theta < 45°$, trường hợp thường gặp, $\sin(90° - \theta) = \cos\theta$ lớn hơn $\sin\theta$, nên bước sóng của cô ấy dài quá. Với $\theta > 45°$ nó ngắn quá.
3. Định luật Bragg cần $n\lambda \leq 2d$, khoảng $\qty{0.56}{nm}$ với muối mỏ. Ánh sáng đỏ, gần $\qty{650}{nm}$, dài hơn quá một nghìn lần, nên không góc nào tuân theo định luật.
:::

::: answer chk:xry-moseley
1. $E = \qty{10.2043}{eV} \times 27^2 = \qty{7439}{eV}$, tức là $\qty{7.44}{keV}$. Giá trị trung bình NIST là $\qty{7.47}{keV}$.
2. $(Z - 1)^2 = 17440/10{,}2043 = 1709{,}1$, nên $Z - 1 = 41{,}34$ và $Z = 42{,}3$. Số nguyên gần nhất là 42, molypđen. Phần lẻ 0,3 lớn hơn so với crom trong @ex:xry-identify, vì định luật kém chính xác hơn ở $Z$ lớn.
3. Với thứ tự của khối lượng, $\sqrt{\nu}$ sẽ giảm từ một nguyên tố sang nguyên tố tiếp theo, trong khi mọi bước khác tăng cùng một lượng. Theo thứ tự của hoá học, mọi bước đều đều đặn. Phổ tuân theo một số nguyên mà khối lượng không cho: điện tích của hạt nhân.
:::

## Bài tập

::: answer exr:xry-dental
$\lambda_\mathrm{min} = \qty{17.71}{pm}$, $E_\mathrm{max} = \qty{70}{keV}$, và $v = 0{,}476c = \qty{1.43e8}{m/s}$.
:::

::: solution exr:xry-dental
Theo @eq:xry-lmin-pm, $\lambda_\mathrm{min} = \qty{1239.84}{pm}/70 = \qty{17.71}{pm}$. Photon lớn nhất lấy toàn bộ động năng của một electron, $eV = \qty{70}{keV}$. Với @eq:fst-kinetic, $\gamma = 1 + 70/510{,}999 = 1{,}1370$, và $\beta = \sqrt{1 - 1/\gamma^2} = 0{,}4759$, nên $v = \qty{1.43e8}{m/s}$.
:::

::: answer exr:xry-kramers-change
(a) @eq:xry-kramers với hằng số $Kc$. (b) Đạo hàm bằng không tại $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. (c) Công suất là $KZ\nu_\mathrm{max}^2/2$ với $\nu_\mathrm{max} = eV/h$, nên nó tăng như $ZV^2$; hiệu suất tăng như $ZV$.
:::

::: solution exr:xry-kramers-change
(a) Với $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, nên $I_\lambda = I_\nu\,c/\lambda^2 = KZ(c/\lambda_\mathrm{min} - c/\lambda)c/\lambda^2 = Kc^2Z(1/\lambda_\mathrm{min} - 1/\lambda)/\lambda^2$, đây là @eq:xry-kramers. (b) Viết $I_\lambda \propto \lambda^{-2}/\lambda_\mathrm{min} - \lambda^{-3}$. Đạo hàm là $-2\lambda^{-3}/\lambda_\mathrm{min} + 3\lambda^{-4}$, bằng không tại $\lambda = \frac{3}{2}\lambda_\mathrm{min}$; nó dương dưới giá trị này và âm ở trên, nên đây là giá trị lớn nhất. (c) $\int_0^{\nu_\mathrm{max}} KZ(\nu_\mathrm{max} - \nu)\,\mathrm{d}\nu = KZ\nu_\mathrm{max}^2/2 = KZe^2V^2/(2h^2)$. Với một dòng điện cố định, công suất của chùm tia tăng như $V$, nên tỉ lệ rời đi dưới dạng tia X tăng như $ZV$. Vì vậy các ống có bia với $Z$ lớn ở hiệu điện thế cao cho nhiều tia X nhất so với công suất, mặc dù tỉ lệ này vẫn ở mức một phần trăm hoặc ít hơn.
:::

::: answer exr:xry-duane-hunt-fit
(b) Các góc được in: $h = (6{,}452 \pm 0{,}018) \times 10^{-34}\ \mathrm{J\,s}$; các góc đã hiệu chỉnh: $h = (6{,}526 \pm 0{,}016) \times 10^{-34}\ \mathrm{J\,s}$. (c) $h = (6{,}61 \pm 0{,}10) \times 10^{-34}\ \mathrm{J\,s}$ và tung độ gốc $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) Chỉ phép khớp có tung độ gốc tự do phù hợp với $h$ chính xác.
:::

::: hint exr:xry-duane-hunt-fit
Với một đường thẳng đi qua gốc $y = bx$, hệ số góc bình phương tối thiểu là $b = \sum x_iy_i/\sum x_i^2$, và sai số chuẩn của nó là $s/\sqrt{\sum x_i^2}$, với $s^2 = \sum(y_i - bx_i)^2/(n - 1)$. Với $\lambda_0$ tính bằng pm và $V_0$ tính bằng kV, hệ số góc tính bằng $\mathrm{kV\,pm}$, và $h = e \times \text{hệ số góc}/c$.
:::

::: solution exr:xry-duane-hunt-fit
(a) Với các góc được in, $\lambda_0 = 30{,}76$; 31,82; 34,47; 37,12; 42,41 và $\qty{48.76}{pm}$. Với hiệu chỉnh, 31,20; 32,26; 34,91; 37,56; 42,85 và $\qty{49.20}{pm}$: mỗi giá trị tăng khoảng $\qty{0.44}{pm}$, vì $2d$ nhân với 2,5 phút cung tính bằng radian là $608 \times 0{,}000727 = \qty{0.442}{pm}$. (b) Qua gốc, bộ được in cho hệ số góc $\qty{1207.3}{kV.pm} \pm \qty{3.4}{kV.pm}$, và $h = e \times \qty{1207.3e-21}{V.m}/c = (6{,}452 \pm 0{,}018) \times 10^{-34}\ \mathrm{J\,s}$. Bộ đã hiệu chỉnh cho $\qty{1221.1}{kV.pm} \pm \qty{2.9}{kV.pm}$ và $h = (6{,}526 \pm 0{,}016) \times 10^{-34}\ \mathrm{J\,s}$, gần với giá trị trung bình của sáu giá trị trong @sec:xry-xrays. (c) Một đường thẳng tự do cho hệ số góc $\qty{1236}{kV.pm} \pm \qty{19}{kV.pm}$, nên $h = (6{,}61 \pm 0{,}10) \times 10^{-34}\ \mathrm{J\,s}$, và tung độ gốc $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) Các phép khớp qua gốc thấp hơn giá trị chính xác $\qty{6.626e-34}{J.s}$ 10 và 6 sai số chuẩn. Phép khớp tự do cách nó 0,2 sai số chuẩn, và tung độ gốc của nó cách không 0,8 sai số chuẩn. Một sai số của điểm không của thang góc cộng thêm gần như cùng một lượng vào mọi $\lambda_0$, và đó là điều mà một tung độ gốc tự do hấp thụ. Một độ lệch $\qty{-0.5}{pm}$, tức là thêm $\qty{0.05}{°}$ ở các góc, sẽ giải thích toàn bộ 1,6 phần trăm. Sáu điểm trải trên một khoảng $1/V_0$ quá ngắn để phân biệt độ lệch này với một sai số của thang đo, nên sai số 1,6 phần trăm là hệ thống, và số liệu này không thể nói đó là loại nào.
:::

::: answer exr:xry-kcl
$a = \qty{0.6296}{nm}$, $d = \qty{0.3148}{nm}$, và $\theta = \qty{14.18}{°}$.
:::

::: solution exr:xry-kcl
Ô chứa bốn đơn vị công thức, nên $a^3 = 4M/(\rho N_\mathrm{A}) = 4 \times 74{,}55/(1{,}984 \times 6{,}02214 \times 10^{23})\ \mathrm{cm^3} = \qty{2.4958e-22}{cm^3}$, và $a = \qty{6.296e-8}{cm} = \qty{0.6296}{nm}$. Khoảng cách giữa các mặt phẳng là $d = a/2 = \qty{0.3148}{nm}$. Khi đó $\sin\theta = 0{,}1542/(2 \times 0{,}3148) = 0{,}2449$ và $\theta = \qty{14.18}{°}$.
:::

::: answer exr:xry-separate
Các bậc 5, 6 và 7, tại đó các góc khác nhau $\qty{0.28}{°}$, $\qty{0.40}{°}$ và $\qty{0.65}{°}$. Cả hai vạch có bậc cao nhất là 7.
:::

::: solution exr:xry-separate
Với mỗi bậc, $\theta_n = \arcsin(n\lambda/(2d))$ với $2d = \qty{563.88}{pm}$. Các hiệu của hai vạch là $\qty{0.044}{°}$; 0,090; 0,141; 0,202; 0,281; 0,400 và $\qty{0.651}{°}$ với $n = 1$ đến 7. Bậc năm là bậc đầu tiên có $\qty{0.25}{°}$ hoặc hơn. Bậc cao nhất có $n\lambda \leq 2d$: $563{,}88/70{,}93 = 7{,}95$ và $563{,}88/71{,}36 = 7{,}90$, nên bằng 7 với cả hai. Hiệu tăng nhanh hơn $n$, vì $\mathrm{d}\theta/\mathrm{d}\lambda = n/(2d\cos\theta)$ và $\cos\theta$ giảm khi $\theta$ tăng.
:::

::: answer exr:xry-three-rays
(a) $\qty{133.07}{pm}$, $\qty{112.90}{pm}$ và $\qty{97.43}{pm}$, với $\qty{9.317}{keV}$, $\qty{10.982}{keV}$ và $\qty{12.725}{keV}$. (b) Các bước là $\qty{1.664}{keV}$ và $\qty{1.744}{keV}$, khác nhau 5 phần trăm. (c) Đỉnh A; vạch cho $2\theta = \qty{26.93}{°}$, nhỏ hơn giá trị đo được $\qty{27.3}{°}$ một lượng $\qty{0.37}{°}$.
:::

::: solution exr:xry-three-rays
(a) $\lambda = 2d\sin(\theta)$ với $\theta$ bằng một nửa vị trí đặt của buồng: $563{,}88 \times \sin(\qty{13.65}{°}) = \qty{133.07}{pm}$, $563{,}88 \times \sin(\qty{11.55}{°}) = \qty{112.90}{pm}$ và $563{,}88 \times \sin(\qty{9.95}{°}) = \qty{97.43}{pm}$. Với $E = hc/\lambda$, các năng lượng là $\qty{9.317}{keV}$, $\qty{10.982}{keV}$ và $\qty{12.725}{keV}$. (b) Nghịch đảo của các sin là 4,237; 4,994 và 5,787, với các bước 0,757 và 0,793. Các năng lượng tỉ lệ với các nghịch đảo này, với các bước $\qty{1.664}{keV}$ và $\qty{1.744}{keV}$. Dãy gần với một cấp số cộng nhưng không chính xác, và không có lí do gì để nó phải như vậy: ba vạch đến từ các mức khác nhau của bạch kim. (c) $\qty{9442.39}{eV}$ là $\qty{131.31}{pm}$, nằm giữa A và B và gần A nhất. Nó cho $\sin\theta = 131{,}31/563{,}88 = 0{,}23286$, $\theta = \qty{13.466}{°}$ và $2\theta = \qty{26.93}{°}$.
:::

::: answer exr:xry-hafnium
$\qty{51.44}{keV}$ và $\qty{24.10}{pm}$; định luật thấp 7,1 phần trăm.
:::

::: solution exr:xry-hafnium
$E = \qty{10.2043}{eV} \times 71^2 = \qty{51440}{eV}$ và $\lambda = \qty{1239.84}{eV.nm}/\qty{51440}{eV} = \qty{24.10}{pm}$. Giá trị trung bình NIST là $\qty{55.40}{keV}$, tại $\qty{22.38}{pm}$, nên định luật cho $51{,}44/55{,}40 - 1 = -7{,}1$ phần trăm. Sai số tăng theo $Z$, như các phần dư của @fig:xry-moseley-residuals bắt đầu cho thấy ở bạc. Coster và Hevesy không cần định luật phải chính xác: các vạch của nguyên tố 72 phải nằm giữa các vạch của các nguyên tố kề nó 71 và 73, các vạch này có thể đo được.
:::

::: answer exr:xry-screening
$b = 0{,}957$ với sắt, 0,928 với đồng và 0,654 với molypđen. Một điện tích là một ước lượng chấp nhận được với sắt và đồng nhưng không với molypđen.
:::

::: solution exr:xry-screening
$Z - b = \sqrt{E/\qty{10.2043}{eV}}$. Với sắt, $\sqrt{6399{,}7/10{,}2043} = 25{,}043$, nên $b = 0{,}957$. Với đồng, $\sqrt{8041{,}2/10{,}2043} = 28{,}072$ và $b = 0{,}928$. Với molypđen, $\sqrt{17444{,}3/10{,}2043} = 41{,}346$ và $b = 0{,}654$. Giá trị của $b$ giảm theo $Z$, điều này cũng giống như nói rằng năng lượng tăng nhanh hơn $(Z - 1)^2$. Mô hình bỏ qua hai điều tăng theo $Z$: các electron K chuyển động nhanh hơn trong các nguyên tử nặng hơn, và các năng lượng của thuyết tương đối (Chương 2) làm cho liên kết của lớp K mạnh hơn mức @eq:xry-bohr-levels cho; và sự chắn không đúng bằng một điện tích, vì các electron khác của nguyên tử cũng thay đổi năng lượng của hai mức.
:::

::: answer exr:xry-moseley-l
(b) $b = 0{,}21240 \pm 0{,}00027$ và $Z_0 = 7{,}08 \pm 0{,}07$ khi có hiệp phương sai, $\pm 0{,}08$ khi không có. (c) $b$ thấp hơn $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0{,}21376$ 0,64 phần trăm; $Z_0$ thấp hơn giá trị 7,4 của Moseley 0,3. (d) Không: các phần dư tạo thành một quy luật.
:::

::: hint exr:xry-moseley-l
Dùng @eq:xry-z0-var cho độ bất định của $Z_0$, với $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$. Với các phần dư, hãy xem dấu của chúng theo thứ tự của $Z$, không chỉ độ lớn của chúng.
:::

::: solution exr:xry-moseley-l
(a) Với $\sqrt{\nu}$ theo đơn vị $\qty{e8}{Hz^{1/2}}$, phép khớp cho $a = -1{,}504 \pm 0{,}016$, $b = 0{,}21240 \pm 0{,}00027$ và độ lệch chuẩn của các phần dư $s = 0{,}017$. (b) $Z_0 = -a/b = 7{,}08$. Theo @eq:xry-z0-var, khi có hiệp phương sai, $\sigma_{Z_0} = 0{,}067$; khi không có, 0,077. (c) $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0{,}21376$, nên $b$ thấp hơn 0,64 phần trăm, tức là năm sai số chuẩn. Giá trị 7,4 của Moseley đến từ các tỉ số $Q_\mathrm{L}$ của từng nguyên tố, với hệ số góc cố định ở giá trị của Bohr; một hệ số góc tự do làm dịch điểm cắt. (d) Các phần dư là $+0{,}023$ ở zirconi, âm từ thiếc đến gađolini, xuống tới $-0{,}022$, và lại dương từ tantan, lên tới $+0{,}030$ ở bạch kim. Một quy luật như thế này, như trong dãy K, nghĩa là đường thẳng chỉ là một phép gần đúng, và các sai số chuẩn của phép khớp đánh giá thấp độ bất định của $b$ và $Z_0$.
:::
