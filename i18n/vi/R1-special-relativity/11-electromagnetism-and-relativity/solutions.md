---
title: Lời giải
source: content/R1-special-relativity/11-electromagnetism-and-relativity/solutions.md
source_hash: "c9bfb08b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:emr-ready
1. Theo @eq:gau-line, $E = 2k\lambda/r = 2 \times 8{,}988 \times 10^9 \times 2{,}0 \times 10^{-9}/0{,}050 = \qty{719}{V/m}$.
2. Theo @eq:bsv-wire, $B = \mu_0 I/(2\pi r) = 2 \times 10^{-7} \times 5{,}0/0{,}020 = \qty{5.0e-5}{T}$. Lực bằng $evB = 1{,}602 \times 10^{-19} \times 2{,}0 \times 10^5 \times 5{,}0 \times 10^{-5} = \qty{1.60e-18}{N}$.
3. Ở tốc độ $0{,}6c$ thì $\gamma = 1{,}25$, nên các hạt cườm cách nhau $1{,}0/1{,}25 = \qty{0.80}{mm}$, và mỗi mét chứa 1250 hạt thay vì 1000 hạt.
4. Theo @eq:lrt-add-inverse, $(0{,}8 - 0{,}6)/(1 - 0{,}8 \times 0{,}6) = 0{,}2/0{,}52 = 0{,}385$, tức là $0{,}385c$ dọc theo $x$.
:::

::: answer chk:emr-wire
1. Với $-u$ thay cho $u$, @eq:emr-wire-charge cho $\lambda' = +uI/c^2 = \qty{+1.11e-11}{C/m}$. Dây mang điện dương, và lực \qty{3.20e-18}{N} đẩy proton ra xa dây. Trong hệ của dây, lực từ tác dụng lên một điện tích chuyển động ngược chiều dòng điện cũng hướng ra xa dây.
2. Đi cùng các electron nghĩa là $u = -v$, nên $\lambda' = \gamma_v (v^2/c^2)\lambda = \gamma_v\beta_v^2\lambda$, một giá trị dương. Đếm trực tiếp: trong hệ của bạn, các ion chuyển động với tốc độ $v$ và mang $\gamma_v\lambda$; các electron đứng yên và mang $-\lambda/\gamma_v$. Tổng là $\lambda(\gamma_v - 1/\gamma_v) = \gamma_v\lambda(1 - 1/\gamma_v^2) = \gamma_v\beta_v^2\lambda$. Dây mang điện dương, nên điện tích trong tay bạn bị đẩy ra xa dây.
3. Khác $5{,}6 \times 10^{-8}$. Một lực \qty{3.2e-18}{N} không thể đo chính xác tới một phần $10^7$, nên ở đây không phép đo nào phân biệt được $F$ với $F'$.
:::

::: answer chk:emr-moving-charge
1. Ở tốc độ $0{,}6c$ thì $\gamma = 1{,}25$. Thẳng phía trước, điện trường bằng $1/\gamma^2 = 0{,}64$ lần điện trường khi đứng yên; ở bên cạnh, nó bằng $\gamma = 1{,}25$ lần.
2. Với $\gamma = 2$ thì $\beta = \sqrt{3}/2$, tức là tốc độ $0{,}866c$. Khi đó điện trường theo phương dọc bằng $1/\gamma^2 = 1/4$ điện trường khi đứng yên.
3. Lớn hơn: mỗi điện tích ở bên cạnh điện tích kia, nơi điện trường bằng $\gamma$ lần điện trường khi đứng yên. Mỗi điện tích còn chuyển động qua từ trường của điện tích kia (@sec:emr-transform), và lực từ ấy kéo chúng lại gần nhau. @exr:emr-beam-pair cho thấy lực đẩy tổng nhỏ hơn trong hệ của chúng.
:::

::: answer chk:emr-transform
1. Ở tốc độ $0{,}6c$ thì $\gamma = 1{,}25$. Theo @eq:emr-transform-e, $E'_y = -\gamma vB_z = -1{,}25 \times 0{,}6 \times 2{,}998 \times 10^8 \times 1{,}0 = \qty{-2.25e8}{V/m}$, theo chiều $-y$. Theo @eq:emr-transform-b, $B'_z = \gamma B_z = \qty{1.25}{T}$. Các thành phần khác bằng không.
2. Theo @eq:emr-transform-b, $B'_z = -\gamma vE_y/c^2 = -100 \times 1{,}0 \times 10^6/8{,}988 \times 10^{16} = \qty{-1.1e-9}{T}$, theo chiều $-z$; ở đây $\gamma = 1$.
3. Không. Theo @eq:emr-transform-e, $E'_y = \gamma E_y$, lớn hơn $E_y$ ở mọi tốc độ. @sec:emr-invariants cho thấy không hệ nào loại bỏ được điện trường ấy.
:::

::: answer chk:emr-invariants
1. Ở đây $E/c = 3{,}0 \times 10^8/2{,}998 \times 10^8 = \qty{1.0}{T}$, nhỏ hơn $B$, nên có một hệ như vậy. Theo @eq:emr-drift-frame, hệ ấy chuyển động với tốc độ $E/B = \qty{1.5e8}{m/s}$, tức là $0{,}50c$, dọc theo $\mathbf{E} \times \mathbf{B}$, tức là theo chiều $+x$. Từ trường của nó bằng $B/\gamma = 2{,}0 \times \sqrt{1 - 0{,}50^2} = \qty{1.73}{T}$.
2. Không. Tích $\mathbf{E}\cdot\mathbf{B} = EB\cos 30°$ khác không, và nó như nhau trong mọi hệ. Hai trường vuông góc với nhau sẽ cho tích bằng không.
3. Hệ số là $D = \sqrt{0{,}4/1{,}6} = 1/2$: điện trường chỉ còn một nửa.
:::

::: answer chk:emr-coil-lab
1. Theo @eq:far-pulse, diện tích của một thùy bằng $N$ lần độ biến thiên của từ thông qua một vòng dây. Từ thông ấy đi từ giá trị khi nam châm ở xa tới giá trị khi nam châm ở giữa cuộn dây. Nó phụ thuộc vào chỗ nam châm bắt đầu và dừng lại, chứ không phụ thuộc vào thời gian nam châm đi hết quãng ấy.
2. Ở \qty{2}{m/s}, đỉnh sẽ vào khoảng \qty{2.8}{V}, lớn hơn \qty{2.5}{V} giữa mức nghỉ và mỗi đầu của thang đo, nên các số đọc sẽ dừng lại ở 0 và ở 1023. Hai đỉnh cũng chỉ còn cách nhau khoảng \qty{6}{ms}, nên rất ít số đọc rơi vào gần mỗi đỉnh.
3. Trong hệ của nam châm, đó là lực từ $q\mathbf{v} \times \mathbf{B}$ lên các điện tích, vốn chuyển động cùng cuộn dây. Trong hệ của cuộn dây, đó là điện trường của nam châm chuyển động, $\mathbf{E}' = \mathbf{v} \times \mathbf{B}$ theo @eq:emr-transform-slow, với $\mathbf{v}$ là vận tốc của cuộn dây so với nam châm.
:::

## Bài tập

::: answer exr:emr-electron-wire
(a) \qty{2.56e-17}{N}, hướng ra xa dây. (b) \qty{-4.45e-11}{C/m}; điện trường \qty{160}{V/m} hướng về phía dây; lực vẫn như cũ. (c) Khác nhau $2{,}2 \times 10^{-5}$ lần độ lớn của lực.
:::

::: solution exr:emr-electron-wire
(a) Theo @eq:bsv-wire, $B = 2 \times 10^{-7} \times 2{,}0/0{,}0050 = \qty{8.0e-5}{T}$. Lực có độ lớn $euB = 1{,}602 \times 10^{-19} \times 2{,}0 \times 10^6 \times 8{,}0 \times 10^{-5} = \qty{2.56e-17}{N}$. Một điện tích dương chuyển động cùng chiều dòng điện bị kéo về phía dây, nên electron bị đẩy ra xa. (b) Theo @eq:emr-wire-charge, với $\gamma_u = 1$ tới số chữ số cần thiết, $\lambda' = -uI/c^2 = -2{,}0 \times 10^6 \times 2{,}0/8{,}988 \times 10^{16} = \qty{-4.45e-11}{C/m}$. Theo @eq:emr-wire-field, điện trường hướng về phía dây, với độ lớn $uB = 2{,}0 \times 10^6 \times 8{,}0 \times 10^{-5} = \qty{160}{V/m}$. Lực $-eE'$ tác dụng lên electron hướng ra xa dây, với độ lớn $1{,}602 \times 10^{-19} \times 160 = \qty{2.56e-17}{N}$. (c) Theo @eq:emr-force-transverse, hai lực khác nhau một hệ số $\gamma_u$, với $\gamma_u - 1 = \beta_u^2/2 = (2{,}0 \times 10^6/2{,}998 \times 10^8)^2/2 = 2{,}2 \times 10^{-5}$.
:::

::: answer exr:emr-rest-charge
(a) $\lambda' = -\gamma_u uI/c^2$, và lực $\gamma_u quB$ hướng về phía dây. (b) $B' = \gamma_u B$, và lực $\gamma_u quB$ hướng ra xa dây. (c) Tổng bằng không.
:::

::: solution exr:emr-rest-charge
Đặt dây dọc theo $x$ với dòng điện theo chiều $+x$, và đặt $q$ ở phía $+y$, nơi $B_z = B = \mu_0 I/(2\pi r)$ hướng theo $+z$. (a) Hệ $S'$ chuyển động với tốc độ $u$ theo chiều $+x$, như ở @sec:emr-wire, nên @eq:emr-wire-charge cho $\lambda' = -\gamma_u uI/c^2$. Dây mang điện âm, và @eq:emr-wire-field cho điện trường $\gamma_u uB$ hướng về phía dây. Lực điện bằng $\gamma_u quB$, hướng về phía dây. (b) Trong $S$ không có điện trường, nên @eq:emr-transform-b cho $B'_z = \gamma_u B$. Trong $S'$ điện tích chuyển động với tốc độ $u$ theo chiều $-x$. Lực từ tác dụng lên nó là $q(-u\hat{\mathbf{x}}) \times (\gamma_u B\hat{\mathbf{z}}) = \gamma_u quB\,\hat{\mathbf{y}}$, hướng ra xa dây. (c) Hai lực có cùng độ lớn và ngược chiều nhau, nên lực tổng trong $S'$ cũng bằng không. Một lực vuông góc với phép chuyển hệ bằng không trong một hệ chỉ khi nó bằng không trong cả hai hệ (@eq:emr-force-transverse).
:::

::: answer exr:emr-electron-field
Khi đứng yên, \qty{1.44e-3}{V/m}. Phía trước, \qty{2.87e-5}{V/m}, bằng $1/\gamma^2 = 1/50{,}3$ giá trị ấy. Bên cạnh, \qty{1.02e-2}{V/m}, bằng $\gamma = 7{,}09$ lần giá trị ấy.
:::

::: solution exr:emr-electron-field
Ở tốc độ $0{,}99c$ thì $\gamma = 1/\sqrt{1 - 0{,}9801} = 7{,}09$. Khi đứng yên, điện trường ở khoảng cách \qty{1.0}{mm} là $ke/r^2 = 8{,}988 \times 10^9 \times 1{,}602 \times 10^{-19}/(1{,}0 \times 10^{-3})^2 = \qty{1.44e-3}{V/m}$. Theo @eq:emr-moving-charge, thẳng phía trước ($\theta = 0$) điện trường bằng $1/\gamma^2$ giá trị này, $1{,}44 \times 10^{-3}/50{,}3 = \qty{2.87e-5}{V/m}$. Ở bên cạnh ($\theta = 90°$) nó lớn gấp $\gamma$ lần, $7{,}09 \times 1{,}44 \times 10^{-3} = \qty{1.02e-2}{V/m}$.
:::

::: answer exr:emr-pancake-angle
(a) Xem lời giải. (b) $21{,}8°$, so với $0{,}334$ rad, tức là $19{,}1°$. (c) $1{,}06 \times 10^{-4}$ rad.
:::

::: solution exr:emr-pancake-angle
(a) Ở $\psi = 0$, góc với vận tốc là $\theta = 90°$, và $\sin\theta = \cos\psi$. Theo @eq:emr-moving-charge, tỉ số giữa điện trường và giá trị của nó ở $\psi = 0$ là $\left((1 - \beta^2)/(1 - \beta^2\cos^2\psi)\right)^{3/2}$. Tỉ số bằng $1/2$ khi $1 - \beta^2\cos^2\psi = 2^{2/3}(1 - \beta^2)$. Với $\cos^2\psi = 1 - \sin^2\psi$, vế trái bằng $1 - \beta^2 + \beta^2\sin^2\psi$, nên $\beta^2\sin^2\psi = (2^{2/3} - 1)(1 - \beta^2)$. Chia cho $\beta^2$ và dùng $1 - \beta^2 = 1/\gamma^2$: $\sin\psi = \sqrt{2^{2/3} - 1}/(\gamma\beta) = 0{,}766/(\gamma\beta)$. (b) Ở tốc độ $0{,}9c$ thì $\gamma = 2{,}294$ và $\gamma\beta = 2{,}065$, nên $\sin\psi = 0{,}371$ và $\psi = 21{,}8°$. Quy tắc $0{,}766/\gamma$ cho $0{,}334$ rad, tức là $19{,}1°$; quy tắc ấy chỉ đúng khi $\beta$ gần bằng 1 và góc nhỏ. (c) Với $\gamma = 7247$ và $\beta = 1$ tới rất nhiều chữ số, $\psi = 0{,}766/7247 = 1{,}06 \times 10^{-4}$ rad.
:::

::: answer exr:emr-gauss
$q/\varepsilon_0$, với mọi $\beta$.
:::

::: hint exr:emr-gauss
Đặt $x = \cos\theta$, để $1 - \beta^2\sin^2\theta = a^2 + \beta^2x^2$ với $a^2 = 1 - \beta^2$. Hàm $x/(a^2\sqrt{a^2 + \beta^2x^2})$ có đạo hàm $1/(a^2 + \beta^2x^2)^{3/2}$.
:::

::: solution exr:emr-gauss
(a) Điện trường hướng ra xa tâm, nên nó vuông góc với mặt cầu, và thông lượng của nó qua một vành là $E \times 2\pi r^2\sin\theta\,\mathrm{d}\theta$. Với @eq:emr-moving-charge, các thừa số $r^2$ triệt tiêu nhau:

$$
\Phi = 2\pi kq\,(1 - \beta^2) \int_0^\pi \frac{\sin\theta\,\mathrm{d}\theta}{\left( 1 - \beta^2\sin^2\theta \right)^{3/2}} .
$$

(b) Đặt $x = \cos\theta$, để $\mathrm{d}x = -\sin\theta\,\mathrm{d}\theta$ và $x$ chạy từ $-1$ tới 1. Với $\sin^2\theta = 1 - x^2$ và $a^2 = 1 - \beta^2$, mẫu số bằng $(a^2 + \beta^2x^2)^{3/2}$. Hàm trong gợi ý cho

$$
\int_{-1}^{1} \frac{\mathrm{d}x}{\left( a^2 + \beta^2x^2 \right)^{3/2}} = \frac{2}{a^2\sqrt{a^2 + \beta^2}} = \frac{2}{1 - \beta^2} ,
$$

vì $a^2 + \beta^2 = 1$. Vậy $\Phi = 2\pi kq\,(1 - \beta^2) \times 2/(1 - \beta^2) = 4\pi kq = q/\varepsilon_0$. (c) Theo nguyên lí tương đối, định luật Gauss đúng trong mọi hệ (@sec:pst-postulates), và điện tích của một hạt như nhau trong mọi hệ. Vì thế thông lượng của điện trường của điện tích chuyển động phải bằng $q/\varepsilon_0$. Điện trường yếu gần đường chuyển động và điện trường mạnh gần mặt phẳng vuông góc bù trừ nhau một cách chính xác.
:::

::: answer exr:emr-beam-pair
(a) \qty{2.31e-22}{N}, một lực đẩy. (b) Lực đẩy điện \qty{2.88e-22}{N}; lực hút từ \qty{1.04e-22}{N}. (c) Lực đẩy tổng bằng \qty{1.85e-22}{N}, tức là $F'/\gamma$.
:::

::: solution exr:emr-beam-pair
(a) Trong hệ của chính chúng, các electron đứng yên, và định luật Coulomb cho $F' = ke^2/r^2 = 8{,}988 \times 10^9 \times (1{,}602 \times 10^{-19})^2/(1{,}0 \times 10^{-3})^2 = \qty{2.31e-22}{N}$. (b) Ở tốc độ $0{,}6c$ thì $\gamma = 1{,}25$. Mỗi electron ở bên cạnh electron kia, nơi @eq:emr-moving-charge cho điện trường $\gamma ke/r^2$. Lực đẩy điện bằng $\gamma F' = \qty{2.88e-22}{N}$. Theo @eq:emr-moving-b, từ trường ở đó có độ lớn $vE/c^2$ và vuông góc với vận tốc. Lực từ tác dụng lên electron kia bằng $evB = \beta^2 eE = 0{,}36 \times 2{,}88 \times 10^{-22} = \qty{1.04e-22}{N}$, và nó kéo hai electron lại gần nhau, như với hai dòng điện song song. (c) Lực đẩy tổng bằng $\gamma F'(1 - \beta^2) = F'/\gamma = 2{,}31 \times 10^{-22}/1{,}25 = \qty{1.85e-22}{N}$, đúng như @eq:emr-force-transverse đòi hỏi. Trong hệ của chùm, các electron đẩy nhau theo định luật Coulomb. Trong phòng thí nghiệm, lực bị chia cho $\gamma$, và sự loe ra diễn ra theo đồng hồ của chùm, vốn chạy chậm theo hệ số $\gamma$. Vì thế một chùm nhanh loe ra chậm hơn.
:::

::: answer exr:emr-plane-wing
(a) \qty{1.0e-2}{V/m}. (b) \qty{0.40}{V}. (c) Các dây đo chịu cùng điện trường ấy, và vòng mạch đi qua vôn kế không có suất điện động tổng.
:::

::: solution exr:emr-plane-wing
(a) Trong hệ của Trái Đất không có điện trường. Theo @eq:emr-transform-slow, hệ của máy bay có $\mathbf{E}' = \mathbf{v} \times \mathbf{B}$, vuông góc với vận tốc và với từ trường, tức là dọc theo cánh, với độ lớn $vB = 250 \times 4{,}0 \times 10^{-5} = \qty{1.0e-2}{V/m}$. (b) Trên chiều dài \qty{40}{m}, điện trường cho $1{,}0 \times 10^{-2} \times 40 = \qty{0.40}{V}$. (c) Các dây đo chạy dọc theo cánh, trong cùng điện trường ấy. Trong hệ của máy bay, điện trường đều và không đổi, nên tích phân đường của nó quanh vòng kín gồm cánh, dây đo và vôn kế bằng không. Mỗi dây đo lấy lại đúng hiệu điện thế mà cánh tạo ra. Trong hệ của Trái Đất, cả vòng mạch chuyển động qua một từ trường đều, từ thông qua nó không đổi, và định luật Faraday không cho suất điện động nào.
:::

::: answer exr:emr-inverse
Kết quả là $E_y$ và $B_z$.
:::

::: solution exr:emr-inverse
Trong $S'$ các trường là $E'_y = \gamma(E_y - vB_z)$ và $B'_z = \gamma(B_z - vE_y/c^2)$. Trở về $S$, với $-v$ thay cho $v$,

$$
E''_y = \gamma \left( E'_y + vB'_z \right) = \gamma^2 \left( E_y - vB_z + vB_z - \frac{v^2}{c^2}\,E_y \right) = \gamma^2 \left( 1 - \frac{v^2}{c^2} \right) E_y = E_y .
$$

Các số hạng $vB_z$ triệt tiêu nhau, và $\gamma^2(1 - v^2/c^2) = 1$. Tương tự,

$$
B''_z = \gamma \left( B'_z + \frac{v}{c^2}\,E'_y \right) = \gamma^2 \left( B_z - \frac{v}{c^2}\,E_y + \frac{v}{c^2}\,E_y - \frac{v^2}{c^2}\,B_z \right) = B_z .
$$
:::

::: answer exr:emr-no-b-frame
(a) $c^2B/E = \qty{1.50e8}{m/s}$, tức là $0{,}500c$, theo chiều $+x$. (b) \qty{5.20e8}{V/m}.
:::

::: solution exr:emr-no-b-frame
(a) Ở đây $cB = \qty{3.0e8}{V/m}$, nhỏ hơn $E$, nên $E^2 - c^2B^2 > 0$ và có thể có một hệ không có từ trường. Theo @eq:emr-transform-b, một hệ chuyển động theo chiều $+x$ có $B'_z = \gamma(B - vE/c^2)$, bằng không khi $v = c^2B/E = 8{,}988 \times 10^{16} \times 1{,}0/6{,}0 \times 10^8 = \qty{1.50e8}{m/s}$, tức là $0{,}500c$. (b) Theo @eq:emr-transform-e, $E'_y = \gamma(E - vB) = \gamma E(1 - v^2/c^2) = E/\gamma = 6{,}0 \times 10^8 \times \sqrt{1 - 0{,}500^2} = \qty{5.20e8}{V/m}$. Bất biến cho $E'^2 = E^2 - c^2B^2 = 3{,}6 \times 10^{17} - 0{,}90 \times 10^{17} = 2{,}70 \times 10^{17}$, nên cũng có $E' = \qty{5.20e8}{V/m}$.
:::

::: answer exr:emr-parallel-frame
(a) Xem lời giải. (b) $v = E/B$. (c) $v = c/\sqrt{3} = 0{,}577c$; $\mathbf{E}'/c$ và $\mathbf{B}'$ bằng nhau, với thành phần \qty{0.612}{T} dọc theo $y$ và thành phần \qty{0.354}{T} dọc theo $z$.
:::

::: hint exr:emr-parallel-frame
Hai vectơ trong mặt phẳng $yz$ song song với nhau khi $E'_yB'_z - E'_zB'_y = 0$. Hãy thay quy tắc vào, rồi gom các số hạng chứa $v$ bậc một và các số hạng không chứa $v$.
:::

::: solution exr:emr-parallel-frame
(a) Các thành phần dọc theo $x$ bằng không, và quy tắc giữ chúng bằng không. Các trường trong $S'$ song song với nhau khi $E'_yB'_z - E'_zB'_y = 0$. Theo @eq:emr-transform-e và @eq:emr-transform-b,

$$
E'_yB'_z - E'_zB'_y = \gamma^2 \left[ \left( E_y - vB_z \right) \left( B_z - \frac{v}{c^2}\,E_y \right) - \left( E_z + vB_y \right) \left( B_y + \frac{v}{c^2}\,E_z \right) \right] .
$$

Khai triển. Các số hạng không chứa $v$ và các số hạng chứa $v^2$ cho $(1 + v^2/c^2)(E_yB_z - E_zB_y)$. Các số hạng chứa $v$ cho $-v(E_y^2/c^2 + B_z^2 + E_z^2/c^2 + B_y^2) = -v(E^2/c^2 + B^2)$. Ở đây $E_yB_z - E_zB_y$ là thành phần $x$ của $\mathbf{E} \times \mathbf{B}$, tức là $|\mathbf{E} \times \mathbf{B}|$. Cho biểu thức trong ngoặc bằng không:

$$
\frac{v}{1 + v^2/c^2} = \frac{|\mathbf{E} \times \mathbf{B}|}{B^2 + E^2/c^2} .
$$

(b) Khi $\mathbf{E}$ vuông góc với $\mathbf{B}$ thì $|\mathbf{E} \times \mathbf{B}| = EB$. Thử $v = E/B$: vế trái bằng $(E/B)/(1 + E^2/(c^2B^2)) = EB/(B^2 + E^2/c^2)$, đúng bằng vế phải. Đây là hệ của @eq:emr-drift-frame, trong đó $\mathbf{E}' = 0$, song song với mọi vectơ. (c) Hãy tính $E/c$ theo tesla: $E_y/c = \qty{1.0}{T}$. Khi đó $|\mathbf{E} \times \mathbf{B}|/c = (E_y/c)B_z = \qty{0.866}{T^2}$ và $B^2 + E^2/c^2 = 1{,}0 + 1{,}0 = \qty{2.0}{T^2}$. Với $\beta = v/c$, điều kiện là $\beta/(1 + \beta^2) = 0{,}433$, tức là $\beta^2 - 2{,}309\beta + 1 = 0$. Nghiệm nhỏ hơn 1 là $\beta = (2{,}309 - \sqrt{2{,}309^2 - 4})/2 = 0{,}577$, nên $v = c/\sqrt{3}$ và $\gamma = 1{,}225$. Khi đó $E'_y/c = \gamma(1{,}0 - 0{,}577 \times 0{,}866) = \qty{0.612}{T}$, $E'_z/c = \gamma \times 0{,}577 \times 0{,}50 = \qty{0.354}{T}$, $B'_y = \gamma \times 0{,}50 = \qty{0.612}{T}$ và $B'_z = \gamma(0{,}866 - 0{,}577 \times 1{,}0) = \qty{0.354}{T}$. Hai trường song song với nhau, và ở đây còn bằng nhau, vì trong $S$ bất biến $E^2 - c^2B^2$ bằng không.
:::

::: answer exr:emr-lab-run
(a) \qty{0.697}{V}. (b) \qty{0.50}{m/s}. (c) \qty{15.4}{mV s}, như mô hình. (d) \qty{16.0}{mV s}, gần với độ dốc \qty{16.2}{mV s}.
:::

::: solution exr:emr-lab-run
(a) Một bậc bằng $\qty{5.00}{V}/1023 = \qty{4.888}{mV}$. Một nửa hiệu của hai số đọc cực trị là $(654 - 369)/2 = 142{,}5$ bậc, nên $V_\mathrm{p} = 142{,}5 \times \qty{4.888}{mV} = \qty{0.697}{V}$. (b) Giữa hai đỉnh, nam châm đi được $2 \times \qty{5.7}{mm} = \qty{11.4}{mm}$, nên $v = \qty{11.4}{mm}/\qty{23}{ms} = \qty{0.50}{m/s}$. (c) Mỗi số đọc kéo dài \qty{1}{ms}, nên diện tích là $3160 \times \qty{4.888}{mV} \times \qty{1}{ms} = \qty{15.4}{mV s}$. Mô hình cho \qty{15.5}{mV s} với mỗi thùy, và các lần đo mô phỏng của nó cho \qty{15.44}{mV s} và \qty{15.45}{mV s}. (d) $V_\mathrm{p}\,\Delta t_\mathrm{pp} = 0{,}697 \times 0{,}023 = \qty{16.0}{mV s}$. Điểm của lần đo này nằm cách đường thẳng chưa tới khoảng 1 phần trăm, ở $1/\Delta t_\mathrm{pp} = \qty{43.5}{1/s}$.
:::

::: answer exr:emr-lab-frames
(a) $2\pi auB_\rho$. (b) Xem lời giải. (c) Vẫn như vậy, $2\pi auB_\rho$.
:::

::: solution exr:emr-lab-frames
(a) Cho vòng dây chuyển động theo chiều $+z$, với vận tốc $u\hat{\mathbf{z}}$, và lấy chiều quanh vòng dây là $\hat{\boldsymbol{\varphi}}$, theo quy tắc bàn tay phải quanh $+z$. Một điện tích $q$ của dây chuyển động cùng vòng dây và chịu lực $qu\hat{\mathbf{z}} \times \mathbf{B}$. Thành phần $B_z$ không cho gì, và $\hat{\mathbf{z}} \times \hat{\boldsymbol{\rho}} = \hat{\boldsymbol{\varphi}}$, nên lực lên mỗi điện tích bằng $quB_\rho$ dọc theo dây. Tính đối xứng của từ trường quanh trục làm lực ấy như nhau ở mọi điểm của vòng dây. Công làm trên một đơn vị điện tích quanh vòng dây là

$$
\mathcal{E} = 2\pi auB_\rho .
$$

(b) Gọi $\Phi$ là từ thông qua vòng dây theo chiều $+z$. Trong thời gian $\mathrm{d}t$, vòng dây đi được $u\,\mathrm{d}t$. Đĩa của vòng dây lúc $t$, đĩa lúc $t + \mathrm{d}t$, và dải mặt trụ giữa chúng tạo thành một mặt kín. Từ thông đi ra qua đĩa mới là $\Phi(t + \mathrm{d}t)$, và đi ra qua đĩa cũ là $-\Phi(t)$. Từ thông đi ra qua dải là $B_\rho \times 2\pi a \times u\,\mathrm{d}t$. Tổng của chúng bằng không:

$$
\Phi(t + \mathrm{d}t) - \Phi(t) + 2\pi auB_\rho\,\mathrm{d}t = 0 , \qquad \frac{\mathrm{d}\Phi}{\mathrm{d}t} = -2\pi auB_\rho .
$$

Vậy $\mathcal{E} = -\mathrm{d}\Phi/\mathrm{d}t$, đó là @eq:far-faraday cho vòng dây chuyển động. (c) Hệ của vòng dây chuyển động với vận tốc $u\hat{\mathbf{z}}$ so với nam châm. Theo @eq:emr-transform-slow, hệ ấy có $\mathbf{E}' = u\hat{\mathbf{z}} \times \mathbf{B}$, tức điện trường $uB_\rho$ theo $\hat{\boldsymbol{\varphi}}$. Quanh vòng dây, nó lại cho $2\pi auB_\rho$. Một hệ gọi nguyên nhân là lực từ, còn hệ kia gọi nó là điện trường.
:::
