---
title: Lời giải
source: content/M2-oscillations-and-waves/10-dispersion/solutions.md
source_hash: "472dcf58"
translator: agent:m1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsp-phase-group
1. $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k = \qty{2.0}{m/s}$ với mọi $k$. Vận tốc pha là $v_\mathrm{p} = \omega/k = (\qty{50}{rad/s})/k + \qty{2.0}{m/s}$: $\qty{7.0}{m/s}$ tại $k = \qty{10}{rad/m}$ và $\qty{2.5}{m/s}$ tại $k = \qty{100}{rad/m}$. Có: vận tốc pha phụ thuộc vào $k$, nên môi trường có tán sắc, dù đồ thị của nó là một đường thẳng. Đường thẳng đó không đi qua gốc tọa độ.
2. Các đỉnh sóng chạy với tốc độ khoảng $\bar{\omega}/\bar{k} = (\qty{20.3}{rad/s})/(\qty{10.25}{rad/m}) = \qty{1.98}{m/s}$. Đường bao chạy với tốc độ $\Delta\omega/\Delta k = (\qty{0.6}{rad/s})/(\qty{0.5}{rad/m}) = \qty{1.20}{m/s}$.
3. Bằng không. $\qty{45.0}{Hz}$ là tần số cao nhất của sợi dây, tại $k = \pi/a$, nơi $v_\mathrm{g} = a\sqrt{\kappa/m}\cos(\pi/2) = 0$. Các hạt dao động như một sóng dừng, và không có năng lượng nào truyền dọc theo sợi dây.
:::

::: answer chk:dsp-packets
1. Bó sóng rộng \qty{2}{km}. Thời gian loe rộng $t_\mathrm{s} = w_0^2/(2|\omega''|)$ tăng theo $w_0^2$, nên nó dài gấp 4 lần.
2. Không thay đổi. Trên một sợi dây đồng chất $\omega = vk$, nên $\omega'' = 0$, và theo @der:dsp-no-dispersion bó sóng chuyển động với tốc độ $v$ và giữ nguyên hình dạng.
3. Đỉnh đứng yên tại chỗ, vì $v_\mathrm{g} = a\sqrt{\kappa/m}\cos(\pi/2) = 0$. Bó sóng loe rộng, vì $\omega'' = -(a^2/2)\sqrt{\kappa/m}\sin(ka/2) = -(a^2/2)\sqrt{\kappa/m}$ tại $k_0 = \pi/a$, khác không.
:::

::: answer chk:dsp-stiff-string
1. Sóng ngắn. Theo @eq:dsp-stiff-string, $v_\mathrm{p} = \sqrt{v^2 + \beta k^2}$ tăng theo $k$. Lực uốn tăng theo $k^4$ còn lực căng chỉ tăng theo $k^2$, nên sự uốn thêm nhiều lực hồi phục nhất cho sóng ngắn.
2. Gấp 4 lần. Khi giữ nguyên $L$ và $f_1$, $F_\mathrm{T} = \mu(2Lf_1)^2$ và $\mu \propto d^2$, nên $F_\mathrm{T} \propto d^2$. Khi đó $B \propto d^4/F_\mathrm{T} \propto d^2$.
3. Họa âm $n$ có $k_n = n\pi/L$. Tỉ số của số hạng uốn với số hạng lực căng là $\beta k_n^2/v^2 = Bn^2$, nên với $n = 10$ nó lớn gấp 100 lần so với $n = 1$. Theo @eq:dsp-overtone-ratio, họa âm thứ 10 cao hơn khoảng $B(n^2 - 1)/2 = 49{,}5\,B$ tần số của nó.
:::

::: answer chk:dsp-water
1. Ở giữa. Nước là nông đối với sóng này khi sâu dưới $\lambda/21 = \qty{0.48}{m}$ và là sâu khi sâu trên $\lambda/2 = \qty{5}{m}$. Ở đây $kh = 1{,}26$ và $\tanh(kh) = 0{,}85$. Vận tốc pha là $\qty{3.64}{m/s}$, nằm giữa giá trị nước sâu $\qty{3.95}{m/s}$ và giá trị nước nông $\qty{4.43}{m/s}$.
2. Sóng thần dài đến mức đại dương là nước nông đối với nó. Khi đó $v = \sqrt{gh}$ theo @eq:dsp-shallow, không phụ thuộc vào $k$ hay chu kì. Sóng lừng ở nước sâu, nơi $v_\mathrm{p} = g/\omega$ phụ thuộc vào chu kì.
3. Lùi về sau. Bước sóng $\qty{5}{mm}$ ngắn hơn $\qty{1.71}{cm}$, nên đây chủ yếu là sóng mao dẫn, với $v_\mathrm{g} > v_\mathrm{p}$ ($v_\mathrm{g} = 1{,}42\,v_\mathrm{p}$ ở $\qty{5}{mm}$). Nhóm chạy nhanh hơn các đỉnh sóng của nó, nên các đỉnh sóng xuất hiện ở phía trước nhóm và lùi dần về sau xuyên qua nhóm.
:::

::: answer chk:dsp-swell-wake
1. Sóng chu kì $\qty{18}{s}$. Ở nước sâu, $v_\mathrm{g} = gT/(4\pi)$ tăng theo chu kì: $\qty{14.05}{m/s}$ với $\qty{18}{s}$ và $\qty{9.37}{m/s}$ với $\qty{12}{s}$. Sóng chu kì $\qty{12}{s}$ cần thời gian lâu gấp 1,5 lần.
2. Phao Y, gần hơn 2 lần. Theo @eq:dsp-swell-ridge, độ dốc là $g/(4\pi D)$, nên khoảng cách tỉ lệ với $1/m$.
3. Góc không đổi: nửa góc vẫn là $19{,}47^\circ$ và góc toàn phần vẫn khoảng $39^\circ$. Các đỉnh sóng ngang đường đi có $\lambda = 2\pi U^2/g$, nên khoảng cách giữa chúng tăng 4 lần.
4. Đó là góc giữa đường đi và một mép của vệt sóng. Góc toàn phần, từ mép này sang mép kia, là $2 \times 19{,}47^\circ = 38{,}9^\circ$, khoảng $39^\circ$.
:::

## Bài tập

::: answer exr:dsp-crystal-chain
(a) $\qty{3950}{m/s}$. (b) $\qty{5.03e12}{Hz}$. (c) $v_\mathrm{p} = \qty{3560}{m/s}$ và $v_\mathrm{g} = \qty{2.80e3}{m/s}$. (d) $\lambda = 3a = \qty{0.75}{nm}$.
:::

::: solution exr:dsp-crystal-chain
(a) $\sqrt{\kappa/m} = \qty{1.581e13}{rad/s}$, nên sóng dài chạy với tốc độ $v = a\sqrt{\kappa/m} = \qty{3950}{m/s}$. Con số này gần với tốc độ âm trong nhiều chất rắn. (b) Tần số góc cao nhất là $2\sqrt{\kappa/m}$, nên tần số cao nhất là $f = 2\sqrt{\kappa/m}/(2\pi) = \qty{5.03e12}{Hz}$. (c) Với $\lambda = 4a$, $ka = \pi/2$. Theo @eq:dsp-chain-velocities, $v_\mathrm{p} = v\sin(\pi/4)/(\pi/4) = 0{,}900\,v = \qty{3560}{m/s}$ và $v_\mathrm{g} = v\cos(\pi/4) = 0{,}707\,v = \qty{2.80e3}{m/s}$. (d) $\cos(ka/2) = 1/2$ cho $ka/2 = \pi/3$, nên $k = 2\pi/(3a)$ và $\lambda = 3a = \qty{0.75}{nm}$.
:::

::: answer exr:dsp-power-law
(a) Xem lời giải. (b) Cả bốn có cùng vận tốc pha $\omega_1/k_1$. Vận tốc nhóm lớn nhất với $n = 2$, rồi đến $n = 3/2$, $n = 1$ và $n = 1/2$. (c) Chỉ $n = 1$. Nước sâu có $n = 1/2$, và một sợi dây có $n = 1$.
:::

::: solution exr:dsp-power-law
(a) $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k = nCk^{n - 1} = n\,(Ck^n)/k = n\,\omega/k = n\,v_\mathrm{p}$. (b) Cả bốn đường cong đi qua $(k_1, \omega_1)$, nên dây cung từ gốc tọa độ là cùng một đường thẳng với cả bốn, và $v_\mathrm{p} = \omega_1/k_1$. Theo (a), $v_\mathrm{g} = n\,\omega_1/k_1$, nên tiếp tuyến dốc nhất tại điểm đó thuộc về $n = 2$ và ít dốc nhất thuộc về $n = 1/2$. (c) Bó sóng loe rộng do $\omega'' = n(n - 1)Ck^{n - 2}$, bằng không khi $n = 1$. ($n = 0$ cho cùng một $\omega$ với mọi $k$ và không có sóng chạy.) Nước sâu, $\omega = \sqrt{g}\,k^{1/2}$, có $n = 1/2$ và $v_\mathrm{g} = v_\mathrm{p}/2$. Một sợi dây, $\omega = vk$, có $n = 1$. Các ví dụ khác là gợn sóng ngắn trên mặt nước, $\omega^2 \propto k^3$ với $n = 3/2$, và một thanh cứng không có lực căng, $\omega \propto k^2$ với $n = 2$.
:::

::: answer exr:dsp-pond-ripples
Thời gian loe rộng khoảng $\qty{13}{s}$. Vòng sóng tăng gấp đôi độ rộng sau khoảng $\qty{22}{s}$, khi nó đã đi được khoảng $\qty{4}{m}$. Có: khi đó bán kính của vòng sóng gấp khoảng 10 lần độ rộng của nó.
:::

::: solution exr:dsp-pond-ripples
Với $\lambda = \qty{10}{cm}$, $k_0 = 2\pi/\lambda = \qty{62.8}{rad/m}$ và $\omega = \sqrt{gk_0} = \qty{24.8}{rad/s}$. Làm như ở @ex:dsp-swell-spread: $v_\mathrm{g} = \omega/(2k_0) = \qty{0.198}{m/s}$ và $|\omega''| = \tfrac{1}{4}\sqrt{g}\,k_0^{-3/2} = \qty{1.57e-3}{m^2/s}$, nên $t_\mathrm{s} = w_0^2/(2|\omega''|) = \qty{12.7}{s}$. Độ rộng tăng gấp đôi tại $\sqrt{3}\,t_\mathrm{s} = \qty{22.0}{s}$, và trong thời gian đó vòng sóng đi được $v_\mathrm{g} \times \qty{22.0}{s} = \qty{4.35}{m}$. Dải số sóng là $k_0 \pm 2/w_0 = k_0 \pm \qty{10}{rad/m}$, đủ hẹp để dùng chuỗi Taylor ở @eq:dsp-taylor. Ở bước sóng này, sức căng mặt ngoài chỉ làm $\omega^2$ thay đổi khoảng 3 phần trăm.
:::

::: answer exr:dsp-snapshots
(a) $\lambda = \qty{8}{cm}$ và $\qty{40}{cm}$ giữa hai nút; $\bar{k} = \qty{78.5}{rad/m}$ và $\Delta k = \qty{15.7}{rad/m}$. (b) $v_\mathrm{p} = \qty{0.20}{m/s}$ và $v_\mathrm{g} = \qty{0.30}{m/s}$; $\bar{\omega} = \qty{15.7}{rad/s}$ và $\Delta\omega = \qty{4.7}{rad/s}$. (c) Uốn cong lên; $n = 3/2$.
:::

::: solution exr:dsp-snapshots
(a) Từ một nút đến nút tiếp theo có 5 đỉnh sóng, và các nút cách nhau $\qty{40}{cm}$, nên sóng mang có bước sóng $\qty{8}{cm}$ và $\bar{k} = 2\pi/\qty{0.08}{m} = \qty{78.5}{rad/m}$. Trong @eq:dsp-two-wave-sum, đường bao $\cos(\Delta k\,x/2)$ có các nút cách nhau $2\pi/\Delta k$, nên $\Delta k = 2\pi/\qty{0.40}{m} = \qty{15.7}{rad/m}$. (b) Đỉnh sóng dịch từ $\qty{40}{cm}$ đến $\qty{42}{cm}$. Nó không thể đã lùi lại $\qty{6}{cm}$, vì như thế là hơn nửa bước sóng. Vậy $v_\mathrm{p} = \qty{0.020}{m}/\qty{0.10}{s} = \qty{0.20}{m/s}$. Các nút dịch từ $\qty{20}{cm}$ đến $\qty{23}{cm}$, nên $v_\mathrm{g} = \qty{0.030}{m}/\qty{0.10}{s} = \qty{0.30}{m/s}$. Khi đó $\bar{\omega} = v_\mathrm{p}\bar{k} = \qty{15.7}{rad/s}$ và $\Delta\omega = v_\mathrm{g}\Delta k = \qty{4.71}{rad/s}$. (c) $v_\mathrm{g} > v_\mathrm{p}$: tiếp tuyến dốc hơn dây cung, nên đồ thị uốn cong lên. Theo @exr:dsp-power-law, $n = v_\mathrm{g}/v_\mathrm{p} = 1{,}5$.
:::

::: answer exr:dsp-late-packet
(a) và (b) Xem gợi ý. (c) $\qty{13.3}{s}$ lúc $\qty{80}{h}$ và $\qty{10.7}{s}$ lúc $\qty{100}{h}$, nằm trên đường cong ứng với $\qty{3000}{km}$ ở @fig:dsp-opening (b).
:::

::: hint exr:dsp-late-packet
(a) Gần một số sóng $k_\ast$, $\phi(k) \approx \phi(k_\ast) + \phi'(k_\ast)(k - k_\ast)$ với $\phi'(k) = x - v_\mathrm{g}(k)\,t$. Ở chỗ $\phi'$ khác không, khi $x$ và $t$ lớn, pha quay qua nhiều chu kì trên cả dải, và các sóng triệt tiêu nhau. Chỉ các sóng gần $\phi'(k) = 0$, tức là $v_\mathrm{g}(k) = x/t$, mới cộng cùng pha. Nói cách khác: mỗi số sóng đã đi với vận tốc nhóm riêng của nó kể từ lúc xuất phát. (b) Trên nước sâu $v_\mathrm{g} = g/(2\omega) = gT/(4\pi)$. Đặt $v_\mathrm{g} = D/t$. (c) Lúc $\qty{53.4}{h}$, công thức cho $\qty{20.0}{s}$, điều đó kiểm tra lại nó.
:::

::: answer exr:dsp-guitar-string
(a) $\mu = \qty{3.86e-4}{kg/m}$, $v = \qty{427}{m/s}$, $F_\mathrm{T} = \qty{70.4}{N}$. (b) $B = 1{,}3 \times 10^{-5}$. (c) 1,1 cent. Dây guitar có độ bất điều hoà nhỏ hơn dây A4 của đàn piano khoảng 56 lần.
:::

::: solution exr:dsp-guitar-string
(a) $\mu = \rho\pi d^2/4 = \qty{7860}{kg/m^3} \times \pi \times (\qty{0.25e-3}{m})^2/4 = \qty{3.86e-4}{kg/m}$. Âm cơ bản có nửa bước sóng trên dây, nên $v = 2Lf_1 = 2 \times \qty{0.648}{m} \times \qty{329.6}{Hz} = \qty{427}{m/s}$, và $F_\mathrm{T} = \mu v^2 = \qty{70.4}{N}$. (b) Theo @eq:dsp-inharmonicity,
$$ B = \frac{\pi^3 Y d^4}{64\,F_\mathrm{T}L^2} = \frac{\pi^3 \times \qty{2.0e11}{Pa} \times (\qty{0.25e-3}{m})^4}{64 \times \qty{70.4}{N} \times (\qty{0.648}{m})^2} = 1.28 \times 10^{-5}. $$
(c) Theo @eq:dsp-overtone-ratio, họa âm thứ 10 cao hơn một phần $B(n^2 - 1)/2 = 6{,}3 \times 10^{-4}$, tức $865{,}6 \times B \times 99 = 1{,}1$ cent. Mức này quá nhỏ để tai nghe được. Dây A4 của đàn piano có $B = 7{,}2 \times 10^{-4}$, lớn hơn khoảng 56 lần: dây của nó dày gần gấp bốn, và $B$ tăng theo $d^4$.
:::

::: answer exr:dsp-partials-data
(a) Hệ số góc là $B$. (b) $B = 1{,}5 \times 10^{-4}$, đúng bằng giá trị của các tác giả. (c) Sai số làm tròn $\qty{0.5}{Hz}$ là một phần lớn hơn của tần số thấp.
:::

::: solution exr:dsp-partials-data
(a) Bình phương @eq:dsp-overtone-ratio: $(f_n/(nf_1))^2 = (1 + Bn^2)/(1 + B)$. Đây là đường thẳng theo $n^2$ với hệ số góc $B/(1 + B) \approx B$, và nó đi qua 1 tại $n = 1$. (b) Điểm cuối có $f_{20}/(20f_1) = 2019/1960 = 1{,}0301$, nên $(f_{20}/(20f_1))^2 = 1{,}0611$ tại $n^2 = 400$. Hệ số góc tính từ điểm đầu là $(1{,}0611 - 1)/(400 - 1) = 1{,}53 \times 10^{-4}$. Đường bình phương tối thiểu đi qua điểm $(1, 1)$ cho cùng giá trị đến hai chữ số, $B = 1{,}5 \times 10^{-4}$, khớp với $0{,}00015$ của các tác giả. (c) Mỗi tần số có thể sai tới $\qty{0.5}{Hz}$. Với họa âm thứ 5, gần $\qty{490}{Hz}$, đó là một phần $1{,}0 \times 10^{-3}$ của tần số và $2 \times 10^{-3}$ trong bình phương của nó, trong khi hiệu ứng của $B$ ở đó chỉ là $24B = 3{,}7 \times 10^{-3}$. Ở họa âm thứ 20, sai số làm tròn chỉ cho $5 \times 10^{-4}$ trong bình phương, so với hiệu ứng $0{,}061$.
:::

::: answer exr:dsp-finite-depth-group
(a) Xem lời giải. (b) $\sinh(2kh)$ tăng nhanh hơn $2kh$ rất nhiều khi $kh$ lớn, và bằng $2kh$ khi $kh$ nhỏ. (c) $v_\mathrm{g}/v_\mathrm{p} = 0{,}78$.
:::

::: solution exr:dsp-finite-depth-group
(a) Lấy đạo hàm của $\omega^2 = gk\tanh(kh)$ theo $k$:
$$ 2\omega\,\frac{\mathrm{d}\omega}{\mathrm{d}k} = g\tanh(kh) + \frac{gkh}{\cosh^2(kh)}. $$
Chia cho $2\omega$ và đưa thừa số $g\tanh(kh)/\omega = \omega/k = v_\mathrm{p}$ ra ngoài:
$$ v_\mathrm{g} = \frac{v_\mathrm{p}}{2}\left(1 + \frac{kh}{\sinh(kh)\cosh(kh)}\right) = \frac{v_\mathrm{p}}{2}\left(1 + \frac{2kh}{\sinh(2kh)}\right), $$
với $2\sinh x\cosh x = \sinh 2x$. (b) Khi $kh \gg 1$, $\sinh(2kh) \approx e^{2kh}/2$, lớn hơn $2kh$ rất nhiều, nên ngoặc bằng 1 và $v_\mathrm{g} = v_\mathrm{p}/2$, như ở @eq:dsp-gravity-group. Khi $kh \ll 1$, $\sinh(2kh) \approx 2kh$, nên ngoặc bằng 2 và $v_\mathrm{g} = v_\mathrm{p}$, như ở @eq:dsp-shallow. (c) Tại $kh = 1$, $\sinh 2 = 3{,}627$, nên $v_\mathrm{g}/v_\mathrm{p} = (1 + 2/3{,}627)/2 = 0{,}78$.
:::

::: answer exr:dsp-tsunami-shelf
(a) $\qty{4.21}{h} + \qty{1.77}{h} = \qty{5.98}{h}$, khoảng 6 giờ. (b) $\qty{238}{km}$ ngoài đại dương và $\qty{37.6}{km}$ trên thềm lục địa; vẫn là nước nông, $kh = 0{,}017$. (c) Bước sóng co lại $\sqrt{40} = 6{,}3$ lần.
:::

::: solution exr:dsp-tsunami-shelf
(a) Ngoài đại dương $v = \sqrt{gh} = \qty{198}{m/s}$, nên thời gian là $\qty{3.0e6}{m}/\qty{198}{m/s} = \qty{1.51e4}{s} = \qty{4.21}{h}$. Trên thềm lục địa $v = \sqrt{\qty{9.81}{m/s^2} \times \qty{100}{m}} = \qty{31.3}{m/s}$, nên thời gian là $\qty{2.0e5}{m}/\qty{31.3}{m/s} = \qty{6.39e3}{s} = \qty{1.77}{h}$. Tổng cộng là $\qty{5.98}{h}$. $\qty{200}{km}$ cuối cùng chiếm 30 phần trăm thời gian. (b) Với $T = \qty{1200}{s}$, $\lambda = vT = \qty{238}{km}$ ngoài đại dương và $\qty{37.6}{km}$ trên thềm lục địa. Trên thềm lục địa $kh = 2\pi \times \qty{100}{m}/\qty{37.6}{km} = 0{,}017$, nên nó vẫn là sóng trên nước nông. (c) Nước ở mép thềm lục địa dao động lên xuống với một nhịp duy nhất, nên các đỉnh sóng tới mép và rời mép với cùng một nhịp: tần số không thể thay đổi. Khi đó $\lambda = vT$ co lại tỉ lệ với $v$, tức $\sqrt{4000/100} = 6{,}3$ lần.
:::

::: answer exr:dsp-octave-stretch
Khoảng 11 cent (10,6 cent).
:::

::: hint exr:dsp-octave-stretch
Mỗi quãng tám rộng hơn 2 một lượng bằng độ cao lên của họa âm thứ hai của nốt thấp, $865{,}6 \times 3B$ cent khi $B$ nhỏ. Tìm $B$ cho C4, C5 và C6 (cao hơn C4 lần lượt 0, 12 và 24 nửa cung) theo quy tắc của Young, rồi cộng ba độ giãn lại. Bạn sẽ được khoảng 0,9; 2,5 và 7,2 cent.
:::

::: answer exr:dsp-swell-sixteen
(a) $v_\mathrm{p} = \qty{25.0}{m/s}$, $v_\mathrm{g} = \qty{12.49}{m/s}$, $\lambda = \qty{400}{m}$. (b) $\qty{111}{h}$, tức 4,63 ngày.
:::

::: solution exr:dsp-swell-sixteen
(a) Theo @eq:dsp-swell-vg, $v_\mathrm{p} = gT/(2\pi) = \const{g} \times \qty{16}{s}/(2\pi) = \qty{24.98}{m/s}$ và $v_\mathrm{g} = v_\mathrm{p}/2 = \qty{12.49}{m/s}$. Bước sóng là $\lambda = v_\mathrm{p}T = gT^2/(2\pi) = \qty{400}{m}$. (b) Năng lượng truyền với $v_\mathrm{g}$, nên theo @eq:dsp-swell-arrival $t = D/v_\mathrm{g} = \qty{5.0e6}{m}/(\qty{12.49}{m/s}) = \qty{4.00e5}{s} = \qty{111}{h}$, tức 4,63 ngày. Đỉnh sóng chạy nhanh gấp đôi, nhưng cả đợt sóng lừng tới cùng với năng lượng của nó.
:::

::: answer exr:dsp-two-buoys
(a) A: $\qty{0.016}{Hz}$ mỗi ngày, $D_\mathrm{A} = \qty{4.2e3}{km}$. B: $\qty{0.008}{Hz}$ mỗi ngày, $D_\mathrm{B} = \qty{8.4e3}{km}$. (b) Ngày 0,5, tức 12:00 UTC ngày 1 tháng 3, cho cả hai: cùng một cơn bão. (c) Ngày 6,75.
:::

::: solution exr:dsp-two-buoys
(a) Với A, $\dot{f}_\mathrm{A} = (\qty{0.080}{Hz} - \qty{0.040}{Hz})/(2{,}5\ \text{ngày}) = \qty{0.016}{Hz}$ mỗi ngày $= \qty{1.85e-7}{Hz/s}$. Theo @eq:dsp-swell-ridge, $D_\mathrm{A} = g/(4\pi \dot{f}_\mathrm{A}) = \qty{4.22e6}{m}$. Với B, $\dot{f}_\mathrm{B} = \qty{0.040}{Hz}/(5{,}0\ \text{ngày}) = \qty{0.008}{Hz}$ mỗi ngày, bằng một nửa độ dốc của A, nên $D_\mathrm{B} = 2D_\mathrm{A} = \qty{8.43e6}{m}$. (b) Đường A tới $f = 0$ tại $3{,}0 - 0{,}040/0{,}016 = 0{,}5$ ngày. Đường B tới đó tại $5{,}5 - 0{,}040/0{,}008 = 0{,}5$ ngày. Cả hai đường bắt đầu từ cùng một thời điểm, 12:00 UTC ngày 1 tháng 3, nên rất có thể hai phao đã nhận sóng từ cùng một cơn bão. (c) Theo @eq:dsp-swell-arrival, thời gian truyền tỉ lệ với $D$. Tại A, sóng lừng $\qty{20}{s}$ ($f = \qty{0.05}{Hz}$) mất $3{,}625 - 0{,}5 = 3{,}125$ ngày. B xa gấp đôi, nên tới đó mất $6{,}25$ ngày và tới vào ngày 6,75. Kiểm tra trên đường B: $0{,}5 + 0{,}05/0{,}008 = 6{,}75$.
:::

::: answer exr:dsp-buoy-data
(a) $D = \qty{9.99e3}{km}$, khoảng $\qty{10000}{km}$. (b) Khoảng 18:45 UTC ngày 19 tháng 11 năm 2024. (c) $D = \qty{10630}{km}$, lớn hơn 6 phần trăm: cách chọn cửa sổ là nguồn bất định chính.
:::

::: solution exr:dsp-buoy-data
(a) Độ dốc là $\dot{f} = (\qty{0.0656}{Hz} - \qty{0.0521}{Hz})/(2\ \text{ngày}) = \qty{0.00675}{Hz}$ mỗi ngày $= \qty{7.81e-8}{Hz/s}$. Theo @eq:dsp-swell-ridge, $D = g/(4\pi \dot{f}) = \const{g}/(4\pi \times \qty{7.81e-8}{Hz/s}) = \qty{9.99e6}{m}$. (b) Đường thẳng tới $f = 0$ tại $0{,}0521/0{,}00675 = 7{,}72$ ngày trước 12:00 UTC ngày 27 tháng 11, tức khoảng 18:45 UTC ngày 19 tháng 11. (c) Với đường gờ của @sec:dsp-swell-buoy và cửa sổ từ $\qty{30}{h}$ đến $\qty{108}{h}$, phép khớp cho $D = \qty{10630}{km}$, lớn hơn 6 phần trăm so với phép khớp của @ex:dsp-swell-buoy. Các điểm sớm, gần $t = \qty{30}{h}$, nằm ở lúc sóng lừng chưa nổi rõ trên nền, còn các điểm muộn nằm ở lúc nó đã yếu đi. Mỗi cách chọn cửa sổ cho một độ dốc hơi khác, và độ phân tán của các phép khớp này, khoảng $\qty{700}{km}$, là độ bất định công bằng hơn so với $\qty{200}{km}$ của một phép khớp.
:::

::: answer exr:dsp-wake-photo
(a) $\qty{3.53}{m/s}$, khoảng $\qty{12.7}{km/h}$. (b) Ở nước sâu, góc như nhau với mọi tốc độ. (c) $\qty{64}{m}$; các đỉnh sóng sáng nhất nằm trong một hình nêm hẹp hơn $39^\circ$.
:::

::: hint exr:dsp-wake-photo
(a) Các đỉnh sóng ngang đường đi theo kịp thuyền, nên $v_\mathrm{p} = U$ và $\lambda = 2\pi U^2/g$ (@eq:dsp-kelvin-pace với $\theta = 0$). Giải ra $U$. (b) Tìm $U$ trong @eq:dsp-kelvin-angle. (c) Khoảng cách tăng theo $U^2$. So sánh $U$ với $\sqrt{gL}$ cho $L = \qty{5}{m}$, trước và sau khi tăng tốc: Rabaud và Moisy thấy vệt sóng hẹp khi $U/\sqrt{gL}$ lớn hơn khoảng $0{,}5$.
:::

::: answer exr:dsp-tray-depth
(a) $0{,}9955$. (b) $\lambda = \qty{5.15}{cm}$. (c) $\qty{5.7}{Hz}$; dưới khoảng $\qty{6}{Hz}$.
:::

::: solution exr:dsp-tray-depth
(a) $kh = 2\pi h/\lambda = 2\pi \times 1{,}5/3{,}09 = 3{,}05$, và $\tanh 3{,}05 = 0{,}9955$. Theo @eq:dsp-water, $\omega$ thay đổi theo hệ số $\sqrt{0{,}9955} = 0{,}9978$, khoảng 0,2 phần trăm. (b) $\tanh(kh) = 0{,}95$ tại $kh = 1{,}832$, nên $k = 1{,}832/\qty{0.015}{m} = \qty{122.1}{rad/m}$ và $\lambda = 2\pi/k = \qty{5.15}{cm}$. (c) $gk = \qty{1198}{s^{-2}}$ và $\gamma_\mathrm{s}k^3/\rho = \qty{0.0728}{N/m} \times (\qty{122.1}{rad/m})^3/\qty{998}{kg/m^3} = \qty{133}{s^{-2}}$. Vậy $\omega^2 = 0{,}95 \times \qty{1331}{s^{-2}} = \qty{1264}{s^{-2}}$, $\omega = \qty{35.6}{rad/s}$ và $f = \omega/(2\pi) = \qty{5.7}{Hz}$. Dưới khoảng $\qty{6}{Hz}$, nước của bài thực hành không còn sâu đối với gợn sóng, và bài thực hành phải dùng hệ thức đầy đủ có $\tanh(kh)$.
:::

::: answer exr:dsp-ripple-strobe
(a) Trong một khung hình, mỗi đỉnh sóng đi được một bước sóng. (b) $\qty{0.84}{cm/s}$, ra xa đầu ống. (c) $\qty{0.88}{cm/s}$, về phía đầu ống.
:::

::: solution exr:dsp-ripple-strobe
(a) Thời gian giữa hai khung hình là một phần ba mươi giây, bằng một chu kì của âm. Trong một chu kì, mỗi đỉnh sóng đi được một bước sóng, đến chỗ của đỉnh sóng kế tiếp. Vậy mỗi khung hình cho thấy cùng một hình sóng, và gợn sóng trông như đứng yên. (b) Giữa hai khung hình, âm đi qua $31/30$ chu kì, nên mỗi đỉnh sóng đi được $\lambda + \lambda/30$. Mắt theo dõi đỉnh sóng gần nhất, đỉnh này trông như chỉ đi được $\lambda/30$ trong mỗi khung hình, ra xa đầu ống. Trong một giây, tức 30 khung hình, nó trông như đi được $\lambda = \qty{0.84}{cm}$: các đỉnh sóng trông như chạy ra ngoài với $\qty{0.84}{cm/s}$. Tốc độ thật là $f\lambda = \qty{0.26}{m/s}$, lớn hơn 31 lần. (c) Lúc này mỗi đỉnh sóng đi được $\lambda - \lambda/30$ giữa hai khung hình, nên đỉnh sóng gần nhất trông như lùi lại $\lambda/30$ trong mỗi khung hình. Các đỉnh sóng trông như chạy về phía đầu ống với $\qty{0.88}{cm/s}$.
:::

::: answer exr:dsp-ripple-soap
(a) $\gamma_\mathrm{s} = \qty{0.0303}{N/m}$, bằng 42 phần trăm giá trị của nước sạch. (b) $\lambda_\mathrm{c} = \qty{1.11}{cm}$ và $v_\mathrm{min} = \qty{0.186}{m/s}$, so với $\qty{1.76}{cm}$ và $\qty{0.227}{m/s}$. (c) Sai số của $\gamma_\mathrm{s}$ là khoảng 7 phần trăm ở $\qty{30}{Hz}$ và khoảng 13 phần trăm ở $\qty{8}{Hz}$.
:::

::: solution exr:dsp-ripple-soap
(a) $k = 2\pi/\qty{0.0066}{m} = \qty{952}{rad/m}$ và $\omega = 2\pi \times \qty{30}{Hz} = \qty{188.5}{rad/s}$, nên $\omega^2/k = \qty{37.32}{m/s^2}$. Theo @eq:dsp-lab-line, $\gamma_\mathrm{s}/\rho = (\omega^2/k - g)/k^2 = (\qty{37.32}{m/s^2} - \qty{9.81}{m/s^2})/(\qty{952}{rad/m})^2 = \qty{3.04e-5}{m^3/s^2}$, và $\gamma_\mathrm{s} = \qty{998}{kg/m^3} \times \qty{3.04e-5}{m^3/s^2} = \qty{0.0303}{N/m}$. Giá trị này bằng 42 phần trăm của $\qty{0.0722}{N/m}$ trong bài thực hành. (b) Theo @eq:dsp-crossover, $\lambda_\mathrm{c} = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)} = \qty{1.11}{cm}$, và theo @eq:dsp-min-speed, $v_\mathrm{min} = (4g\gamma_\mathrm{s}/\rho)^{1/4} = \qty{0.186}{m/s}$. Các gợn sóng chậm nhất ngắn hơn và chậm hơn so với $\qty{1.76}{cm}$ và $\qty{0.227}{m/s}$ của bài thực hành. (c) Đặt $y = \omega^2/k$, đại lượng này tỉ lệ với $\lambda$ ở một $f$ cố định. Khi đó $\gamma_\mathrm{s} = \rho(y - g)/k^2$, và một sai số $\delta$ của $\lambda$ cho sai số $\left(y/(y - g) + 2\right)\delta$ của $\gamma_\mathrm{s}$. Ở $\qty{30}{Hz}$, $y/(y - g) = 37{,}3/27{,}5 = 1{,}36$, nên sai số là $3{,}4 \times 2 = 7$ phần trăm. Ở $\qty{8}{Hz}$ trong nước sạch, $y = \qty{12.43}{m/s^2}$ và $y/(y - g) = 12{,}43/2{,}62 = 4{,}7$, nên sai số là $6{,}7 \times 2 = 13$ phần trăm. Ở tần số thấp, trọng lực quyết định phần lớn tốc độ, và phần nhỏ đến từ sức căng mặt ngoài thì khó đo.
:::
