---
title: Lời giải
source: content/Q1-modern-physics/02-light-and-fast-particles/solutions.md
source_hash: "4a451a74"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fst-momentum-of-light
1. $p = E/c = \qty{3}{J}/\const{c} = \qty{1.0e-8}{kg.m/s}$.
2. Tấm đen chặn ánh sáng lại, nên động lượng của ánh sáng đổi từ $p$ thành 0. Gương làm nó quay ngược lại, từ $p$ thành $-p$, một thay đổi $2p$. Tấm hoặc gương nhận thay đổi đó.
3. Các mặt đen chuyển động ra xa ánh sáng. Chất khí đẩy các mặt đen ấm mạnh hơn ánh sáng đẩy các mặt sáng. Riêng lực đẩy của ánh sáng sẽ lớn hơn ở các mặt sáng, vốn phản xạ, và sẽ làm đồ chơi quay theo chiều kia.
:::

::: answer chk:fst-speed-limit
1. $\frac{1}{2}m_\mathrm{e}c^2/e$, tức là $\qty{255.5}{kV}$.
2. Theo Newton $\sqrt{30} = 5{,}5$ lần; trong phép đo 1,15 lần.
3. Rằng các electron mang đến đĩa động năng mà máy gia tốc đã cho chúng: năng lượng đến nơi, chỉ có tốc độ là không theo kịp.
:::

::: answer chk:fst-momentum-energy
1. $\gamma = 1/\sqrt{1 - 0{,}36} = 1{,}25$, và $p = \gamma m_\mathrm{p}v = 1{,}25 \times 0{,}6\,m_\mathrm{p}c = 0{,}75\,m_\mathrm{p}c$.
2. $K = (\gamma - 1)m_\mathrm{e}c^2 = 2m_\mathrm{e}c^2$.
3. Không có ngoại lực nào tác dụng, nên khối tâm của hộp và những gì bên trong nó không dịch chuyển. Hộp dịch sang trái, nên phải có khối lượng dịch sang phải. Thứ duy nhất dịch sang phải là năng lượng của chớp sáng.
:::

::: answer chk:fst-energy-momentum
1. $pc = \sqrt{E^2 - (m_\mathrm{p}c^2)^2} = \sqrt{3}\,m_\mathrm{p}c^2 = 1{,}73\,m_\mathrm{p}c^2$, và $v/c = pc/E = \sqrt{3}/2 = 0{,}866$.
2. $mc^2 = \sqrt{E^2 - (pc)^2} = \sqrt{100 - 36}\ \mathrm{MeV} = \qty{8}{MeV}$.
3. Với $m = 0$, @eq:fst-energy-momentum cho $E = pc$, và @eq:fst-velocity cho $v/c = pc/E = 1$ với mọi năng lượng. Một năng lượng thấp hơn là một $p$ nhỏ hơn, không phải một tốc độ nhỏ hơn.
:::

::: answer chk:fst-units
1. $\qty{105.7}{MeV}/c^2 \times \qty{1.783e-30}{kg} = \qty{1.884e-28}{kg}$, và $105{,}7/0{,}511 = 207$ lần khối lượng electron.
2. $pc = \qty{100}{MeV}$, và $p = 100 \times \qty{5.344e-22}{kg.m/s} = \qty{5.34e-20}{kg.m/s}$.
3. Ở $K = 0{,}0067 \times \qty{3727}{MeV} = \qty{25}{MeV}$.
:::

## Bài tập

::: answer exr:fst-pointer
$\qty{1.7e-11}{N}$, trọng lượng của $\qty{1.7e-12}{kg}$, khoảng hai nanôgam.
:::

::: solution exr:fst-pointer
Theo @eq:fst-light-force cho một mặt đen, $F = P/c = \qty{5.0e-3}{W}/\const{c} = \qty{1.67e-11}{N}$. Khối lượng có trọng lượng này là $F/g = \qty{1.67e-11}{N}/\const{g} = \qty{1.7e-12}{kg}$.
:::

::: answer exr:fst-tilted-sail
(a) Xem lời giải. (b) $(2IA/c)\cos^2\theta\sin\theta$. (c) $\tan\theta = 1/\sqrt{2}$, $\theta = \qty{35.3}{°}$; khi đó lực ngang bằng $0{,}385 \times 2IA/c$.
:::

::: hint exr:fst-tilted-sail
(a) Hai thứ thay đổi theo góc nghiêng. Một là công suất chiếu lên cánh buồm; hai là phần động lượng của ánh sáng bị đổi chiều. (c) Cho đạo hàm của $\cos^2\theta\sin\theta$ theo $\theta$ bằng không.
:::

::: solution exr:fst-tilted-sail
(a) Cánh buồm nhận chùm sáng đi qua diện tích của nó nhìn từ Mặt Trời, $A\cos\theta$, nên công suất trên nó là $P = IA\cos\theta$. Gương đảo chiều thành phần động lượng của ánh sáng dọc theo pháp tuyến của nó và giữ nguyên thành phần dọc theo cánh buồm. Vậy mỗi phần ánh sáng có động lượng $p$ cho cánh buồm $2p\cos\theta$, dọc theo pháp tuyến. Lực bằng $(2P/c)\cos\theta = (2IA/c)\cos^2\theta$. (b) Pháp tuyến hợp với ánh sáng Mặt Trời góc $\theta$, nên thành phần vuông góc với ánh sáng Mặt Trời là $F\sin\theta = (2IA/c)\cos^2\theta\sin\theta$. (c) $\frac{\mathrm{d}}{\mathrm{d}\theta}(\cos^2\theta\sin\theta) = \cos^3\theta - 2\cos\theta\sin^2\theta = 0$ cho $\tan^2\theta = \frac{1}{2}$, $\theta = \qty{35.3}{°}$. Khi đó $\cos^2\theta = \frac{2}{3}$, $\sin\theta = 1/\sqrt{3}$, và $\cos^2\theta\sin\theta = 2/(3\sqrt{3}) = 0{,}385$.
:::

::: answer exr:fst-ikaros
(a) $F = \qty{1.78e-3}{N}$, $a = \qty{5.9e-6}{m/s^2}$. (b) $\qty{15}{m/s}$. (c) Xem lời giải.
:::

::: solution exr:fst-ikaros
(a) $A = \qty{196}{m^2}$, và theo @eq:fst-light-force $F = 2IA/c = 2 \times \qty{1361}{W/m^2} \times \qty{196}{m^2}/\const{c} = \qty{1.78e-3}{N}$. Khi đó $a = F/m = \qty{5.93e-6}{m/s^2}$. (b) Trong 30 ngày, $\qty{2.59e6}{s}$, tốc độ thay đổi $\qty{15.4}{m/s}$, hay $\qty{15}{m/s}$ với độ chính xác của khối lượng. (c) Màng đã hấp thụ một phần ánh sáng và không phản xạ như một gương hoàn hảo. Ngoài ra, cánh buồm không luôn hướng về phía Mặt Trời: theo @exr:fst-tilted-sail một góc nghiêng làm giảm lực theo $\cos^2\theta$. Khi con tàu đi về phía Sao Kim, $I$ cũng thay đổi.
:::

::: answer exr:fst-newton-time
$\qty{0.668e-8}{s}$, khoảng một phần tư thời gian đo được và một phần tư thời gian của ánh sáng, $\qty{2.80e-8}{s}$.
:::

::: solution exr:fst-newton-time
Theo @eq:fst-newton-speed, $v/c = \sqrt{2K/(m_\mathrm{e}c^2)} = \sqrt{2 \times 4{,}5/0{,}511} = 4{,}20$. Thời gian là $L/v = \qty{8.4}{m}/(4{,}20 \times \const{c}) = \qty{0.668e-8}{s}$. Thời gian đo được, $\qty{2.84e-8}{s}$, dài hơn 4,3 lần và hơn thời gian của ánh sáng, $L/c = \qty{2.80e-8}{s}$, một lượng $\qty{0.04e-8}{s}$.
:::

::: answer exr:fst-v2-ratio
(a) Các tỉ số là 0,385, 0,211, 0,157, 0,0553 và 0,0171. (b) Chúng giảm nhanh theo $K$. (c) Xem lời giải.
:::

::: solution exr:fst-v2-ratio
(a) Theo đơn vị $\qty{1e16}{m^2/s^2}$, $v = L/t$ cho $v^2 = 6{,}76$, $7{,}44$, $8{,}28$, $8{,}75$ và $9{,}00$. Giá trị $2K/m_\mathrm{e}$ của Newton là $17{,}6$, $35{,}2$, $52{,}8$, $158$ và $528$. Các tỉ số là 0,385, 0,211, 0,157, 0,0553 và 0,0171. (b) Trên $\qty{1}{MeV}$ tỉ số giảm gần như theo $1/K$. (c) $c^2/(2K/m_\mathrm{e})$ bằng 0,170, 0,0568 và 0,0170 ở $\qty{1.5}{MeV}$, $\qty{4.5}{MeV}$ và $\qty{15}{MeV}$, gần với các tỉ số đo được. Vậy ở các năng lượng này $v^2$ gần bằng $c^2$ dù $K$ là bao nhiêu: thêm năng lượng không cho thêm tốc độ.
:::

::: answer exr:fst-gamma-values
Ở $0{,}6c$: $\gamma = 1{,}25$, $p/(mc) = 0{,}75$, $K/(mc^2) = 0{,}25$. Ở $0{,}8c$: $\gamma = 1{,}667$, $p/(mc) = 1{,}333$, $K/(mc^2) = 0{,}667$. Động năng tăng 2,67 lần theo thuyết tương đối và $(0{,}8/0{,}6)^2 = 1{,}78$ lần theo Newton.
:::

::: solution exr:fst-gamma-values
$\gamma = 1/\sqrt{1 - 0{,}36} = 1/0{,}8 = 1{,}25$ và $1/\sqrt{1 - 0{,}64} = 1/0{,}6 = 1{,}667$. Khi đó $p/(mc) = \gamma v/c$ và $K/(mc^2) = \gamma - 1$ theo @eq:fst-momentum và @eq:fst-kinetic. Tỉ số của hai động năng là $0{,}667/0{,}25 = 2{,}67$. Động năng $\frac{1}{2}mv^2$ của Newton tăng theo $v^2$, $1{,}78$ lần.
:::

::: answer exr:fst-proton-gev
$\gamma = 2{,}066$, $v/c = 0{,}875$.
:::

::: solution exr:fst-proton-gev
Theo @eq:fst-speed-from-k, $\gamma = 1 + K/(m_\mathrm{p}c^2) = 1 + 1000/938{,}3 = 2{,}066$, và $v/c = \sqrt{1 - 1/2{,}066^2} = 0{,}875$.
:::

::: answer exr:fst-third-term
(a) $\frac{5}{16}x^3$, và số hạng thứ ba là $\frac{5}{16}mv^6/c^4$. (b) $0{,}125$, $0{,}1484$ và $0{,}1533$, so với giá trị chính xác $0{,}1547$. (c) Ba số hạng: hai số hạng thấp hơn 4,0 phần trăm, ba số hạng thấp hơn 0,9 phần trăm.
:::

::: hint exr:fst-third-term
(a) Chuỗi nhị thức cho hệ số của $x^n$ trong $(1 - x)^{-1/2}$ là $\frac{1}{2}\cdot\frac{3}{2}\cdots\frac{2n-1}{2}/n!$. (b) $\gamma - 1$ ở $v = 0{,}5c$ là $1/\sqrt{0{,}75} - 1$.
:::

::: solution exr:fst-third-term
(a) Hệ số của $x^3$ là $\frac{1}{2}\cdot\frac{3}{2}\cdot\frac{5}{2}/3! = \frac{15}{48} = \frac{5}{16}$. Với $x = v^2/c^2$, số hạng thứ ba của $(\gamma - 1)mc^2$ là $\frac{5}{16}mv^6/c^4$. (b) Với $x = 0{,}25$, $K/(mc^2) = \frac{1}{2}x + \frac{3}{8}x^2 + \frac{5}{16}x^3 = 0{,}125 + 0{,}0234 + 0{,}0049$. Một số hạng cho $0{,}125$, hai số hạng $0{,}1484$, ba số hạng $0{,}1533$. Giá trị chính xác là $1/\sqrt{0{,}75} - 1 = 0{,}1547$. (c) Hai số hạng thấp hơn $1 - 0{,}1484/0{,}1547 = 4{,}0$ phần trăm, ba số hạng thấp hơn $0{,}9$ phần trăm. Cần ba số hạng.
:::

::: answer exr:fst-box-numbers
$\Delta x = \qty{2.2e-16}{m}$, khoảng một phần triệu kích thước của một nguyên tử; chớp sáng mang $\qty{1.1e-15}{kg}$.
:::

::: solution exr:fst-box-numbers
Theo @eq:fst-box-shift, $\Delta x = EL/(Mc^2) = \qty{100}{J} \times \qty{2.0}{m}/(\qty{10}{kg} \times (\const{c})^2) = \qty{2.2e-16}{m}$, bằng $2{,}2 \times 10^{-6}$ lần $\qty{1e-10}{m}$. Khối lượng là $E/c^2 = \qty{100}{J}/(\const{c})^2 = \qty{1.1e-15}{kg}$.
:::

::: answer exr:fst-battery
(a) $\qty{6.0e-13}{kg}$. (b) $1{,}2 \times 10^{-11}$. (c) Không: sự khác biệt nhỏ hơn khoảng mười lần so với mức mà những cái cân tốt nhất thấy được.
:::

::: solution exr:fst-battery
(a) $\Delta m = E/c^2 = \qty{5.4e4}{J}/(\const{c})^2 = \qty{6.0e-13}{kg}$. (b) $\qty{6.0e-13}{kg}/\qty{0.050}{kg} = 1{,}2 \times 10^{-11}$. (c) Một phần $10^{10}$ lớn hơn sự khác biệt này khoảng mười lần. Khối lượng của năng lượng trong hoá học và trong pin là có thật, nhưng chưa có cái cân nào đo được nó.
:::

::: answer exr:fst-proton-pc
$E = \qty{1.371}{GeV}$, $K = \qty{0.433}{GeV}$, $v/c = 0{,}729$.
:::

::: solution exr:fst-proton-pc
Theo @eq:fst-energy-momentum, $E = \sqrt{(pc)^2 + (m_\mathrm{p}c^2)^2} = \sqrt{1{,}000^2 + 0{,}9383^2}\ \mathrm{GeV} = \qty{1.371}{GeV}$. Khi đó $K = E - m_\mathrm{p}c^2 = \qty{0.433}{GeV}$, và theo @eq:fst-velocity $v/c = pc/E = 1{,}000/1{,}371 = 0{,}729$.
:::

::: answer exr:fst-k-from-p
(a) $E = \qty{1.123}{MeV}$, $K = \qty{0.612}{MeV}$, $v/c = 0{,}890$. (b) $\qty{0.978}{MeV}$, gấp 1,60 lần $K$. (c) Quá lớn; xem lời giải.
:::

::: solution exr:fst-k-from-p
(a) $E = \sqrt{1{,}00^2 + 0{,}511^2}\ \mathrm{MeV} = \qty{1.123}{MeV}$, $K = E - m_\mathrm{e}c^2 = \qty{0.612}{MeV}$, và $v/c = pc/E = 0{,}890$. (b) $p^2/(2m_\mathrm{e}) = (pc)^2/(2m_\mathrm{e}c^2) = 1{,}00^2/(2 \times 0{,}511)\ \mathrm{MeV} = \qty{0.978}{MeV}$, và $0{,}978/0{,}612 = 1{,}60$. (c) Quá lớn. Với một động lượng cho trước, tốc độ thật, $p/(\gamma m)$, nhỏ hơn giá trị $p/m$ của Newton. Công cần để đạt đến động lượng đó là $\int v\,\mathrm{d}p$, nhỏ hơn khi $v$ nhỏ hơn.
:::

::: answer exr:fst-lhc-lap
(a) $1 - v/c = 9{,}5 \times 10^{-9}$. (b) $\qty{0.25}{mm}$ mỗi vòng, hay $\qty{8.5e-13}{s}$.
:::

::: solution exr:fst-lhc-lap
(a) $E = K + m_\mathrm{p}c^2 = \qty{6.8009e6}{MeV}$, và $1 - v/c = \frac{1}{2}(938{,}3/6{,}8009 \times 10^6)^2 = 9{,}5 \times 10^{-9}$. (b) Trong thời gian của một vòng proton đi được ít hơn ánh sáng một phần $1 - v/c$ của vòng: $\qty{26.7e3}{m} \times 9{,}5 \times 10^{-9} = \qty{2.5e-4}{m}$. Theo thời gian, $(\qty{26.7e3}{m}/\const{c}) \times 9{,}5 \times 10^{-9} = \qty{8.5e-13}{s}$.
:::

::: answer exr:fst-conversions
(a) $15{,}50\ \mathrm{MeV}/c = \qty{8.29e-21}{kg.m/s}$. (b) $\qty{2.488e-28}{kg}$, $\qty{0.1498}{u}$.
:::

::: solution exr:fst-conversions
(a) $E = \qty{15.511}{MeV}$, và theo @eq:fst-pc-from-k $pc = \sqrt{15{,}511^2 - 0{,}511^2}\ \mathrm{MeV} = \qty{15.50}{MeV}$, nên $p = 15{,}50\ \mathrm{MeV}/c$. Theo @eq:fst-mev-units, $p = 15{,}50 \times \qty{5.344e-22}{kg.m/s} = \qty{8.29e-21}{kg.m/s}$. (b) $139{,}57 \times \qty{1.7827e-30}{kg} = \qty{2.488e-28}{kg}$, và theo @eq:fst-mass-unit $139{,}57/931{,}494 = 0{,}1498$, nên khối lượng là $\qty{0.1498}{u}$.
:::

::: answer exr:fst-which-range
(a) $2{,}0 \times 10^{-4}$: Newton. (b) $2{,}1 \times 10^{-3}$: Newton, chính xác đến 0,3 phần trăm. (c) 0,213: thuyết tương đối. (d) 1960: $E \approx pc$, $v \approx c$.
:::

::: solution exr:fst-which-range
(a) $\qty{1.0e-4}{MeV}/\qty{0.511}{MeV} = 2{,}0 \times 10^{-4}$; theo @eq:fst-newton-error sai số của Newton là 0,03 phần trăm. (b) $2/939{,}6 = 2{,}1 \times 10^{-3}$; sai số là $1{,}5 \times 2{,}1 \times 10^{-3} = 0{,}3$ phần trăm, dưới giới hạn 1 phần trăm. (c) $200/938{,}3 = 0{,}213$, so sánh được với 1; Newton lệch 33 phần trăm, nên dùng thuyết tương đối. (d) $1000/0{,}511 = 1960$; electron nằm trong miền $K \gg mc^2$, với $1 - v/c = 1{,}3 \times 10^{-7}$ theo @eq:fst-near-c.
:::

::: answer exr:fst-lab-one-run
(a) $\qty{0.59(16)}{MeV}$. (b) $\qty{0.88(67)}{MeV}$. (c) $\beta = 1{,}0043$, lớn hơn 1: xem lời giải.
:::

::: solution exr:fst-lab-one-run
(a) Bảng của @lab:fst-bertozzi cho $\gamma - 1 = 2{,}553$ và $\sigma_\gamma = 0{,}707$. Khi đó $mc^2 = \qty{1.5}{MeV}/2{,}553 = \qty{0.588}{MeV}$, và độ bất định tương đối của nó bằng độ bất định tương đối của $\gamma - 1$, $0{,}707/2{,}553 = 0{,}277$, nên $\sigma = \qty{0.163}{MeV}$. (b) $\gamma - 1 = 5{,}129$ và $\sigma_\gamma = 3{,}94$ cho $mc^2 = \qty{0.877}{MeV}$ và $\sigma = 0{,}877 \times 3{,}94/5{,}129 = \qty{0.675}{MeV}$. (c) $t = \qty{2.79e-8}{s}$ cho $ct = \qty{8.364}{m}$ và $\beta = 8{,}4/8{,}364 = 1{,}0043$: không có $\gamma$ nào cả. Một thời gian ngắn hơn một $\sigma_t$ đưa lần chạy vượt quá tốc độ ánh sáng. Vì vậy độ bất định của $\gamma$ không nhỏ so với $\gamma - 1$, và @eq:fst-lab-sigma, một công thức bậc một, không đúng. Độ bất định ở (b) chỉ là một chỉ dẫn thô. Đây là thêm một lí do khiến phép khớp cho lần chạy này ít trọng số.
:::

::: answer exr:fst-lab-newton-mass
(a) Xem lời giải. (b) $\qty{1.34}{MeV}$, $\qty{2.26}{MeV}$, $\qty{3.21}{MeV}$, $\qty{9.09}{MeV}$ và $\qty{30.0}{MeV}$, so với $\qty{1.33}{MeV}$, $\qty{2.42}{MeV}$, $\qty{3.26}{MeV}$, $\qty{9.25}{MeV}$ và $\qty{29.96}{MeV}$ suy từ thời gian.
:::

::: solution exr:fst-lab-newton-mass
(a) Thay $K = (\gamma - 1)mc^2$ vào $2K/\beta^2$. Ở tốc độ thấp, chuỗi của @eq:fst-k-series cho $(\gamma - 1) = \frac{1}{2}\beta^2 + \frac{3}{8}\beta^4 + \cdots$, nên $2(\gamma - 1)/\beta^2 = 1 + \frac{3}{4}\beta^2 + \cdots$. (b) Với mỗi $K$, $\gamma = 1 + K/(\qty{0.511}{MeV})$ và $\beta^2 = 1 - 1/\gamma^2$. Với $\qty{0.5}{MeV}$, $\gamma = 1{,}978$, $\beta^2 = 0{,}7445$ và $2K/\beta^2 = \qty{1.343}{MeV}$. Các năng lượng khác cho $\qty{2.258}{MeV}$, $\qty{3.207}{MeV}$, $\qty{9.09}{MeV}$ và $\qty{30.03}{MeV}$. Các giá trị suy từ thời gian đi theo các tiên đoán này: hiệu lớn nhất, ở $\qty{1.0}{MeV}$, đến từ lần chạy chậm $\qty{0.10e-8}{s}$. "Khối lượng" của Newton tăng theo năng lượng vì quy tắc sai, không phải vì khối lượng thay đổi.
:::

::: answer exr:fst-lab-long-path
(a) Khoảng $\qty{830}{m}$. (b) $\qty{5.1e-12}{s}$.
:::

::: solution exr:fst-lab-long-path
(a) $\gamma = 1 + 15/0{,}511 = 30{,}35$ và $\beta = \sqrt{1 - 1/\gamma^2} = 0{,}999457$. Độ chậm so với ánh sáng trên quãng đường $L$ là $\Delta t = (L/c)(1/\beta - 1)$, với $1/\beta - 1 = 5{,}43 \times 10^{-4}$. Với $L = \qty{8.4}{m}$, đó là $\qty{1.52e-11}{s}$. Để $\Delta t = 3\sigma_t = \qty{1.5e-9}{s}$, quãng đường phải là $L = c\,\Delta t/(1/\beta - 1) = \qty{828}{m}$. (b) $\sigma_t = \qty{1.52e-11}{s}/3 = \qty{5.1e-12}{s}$, tốt hơn đồng hồ của năm 1964 một trăm lần.
:::

::: answer exr:fst-constant-force
(a) Xem lời giải. (b) $\qty{11.96}{ns}$ và $\qty{3.11}{m}$. (c) Newton: $\qty{1.69}{ns}$ và $\qty{0.250}{m}$.
:::

::: solution exr:fst-constant-force
(a) Theo @eq:fst-velocity, $v/c = pc/E$ với $E = \sqrt{(pc)^2 + (mc^2)^2}$. Thay $p = Ft$ và chia cả tử và mẫu cho $c$. (b) Ở $\beta = 0{,}99$, $\gamma = 7{,}089$. Động lượng là $pc = \gamma\beta mc^2 = \qty{3.586}{MeV}$, và $t = p/F = \qty{3.586}{MeV}/(c \times \qty{1}{MeV/m}) = \qty{3.586}{m}/c = \qty{11.96}{ns}$. Lực thực hiện công $Fx$, bằng động năng $(\gamma - 1)mc^2 = \qty{3.111}{MeV}$, nên $x = \qty{3.11}{m}$. (c) Công thức $v = Ft/m$ của Newton cho $t = 0{,}99\,mc/F = 0{,}99 \times \qty{0.511}{m}/c = \qty{1.69}{ns}$, và $x = \frac{1}{2}mv^2/F = \qty{0.250}{m}$. Thời gian thật dài hơn 7,1 lần và quãng đường thật dài hơn 12 lần.
:::
