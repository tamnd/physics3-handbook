---
title: Lời giải
source: content/M2-oscillations-and-waves/06-wave-equation/solutions.md
source_hash: "58c42e58"
translator: agent:m1ch10
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:weq-ready
1. $\partial f/\partial x = \cos(x - 3t)$, $\partial f/\partial t = -3\cos(x - 3t)$, $\partial^2 f/\partial x^2 = -\sin(x - 3t)$ và $\partial^2 f/\partial t^2 = -9\sin(x - 3t)$.
2. $\qty{6.0}{mm} - 2 \times \qty{5.0}{mm} + \qty{2.0}{mm} = \qty{-2.0}{mm}$. Dây cung ở độ cao \qty{4.0}{mm} tại điểm giữa, nên hạt giữa ở phía trên nó, cao hơn \qty{1.0}{mm}.
3. Sợi dây giữ trọng lượng của túi: $F_\mathrm{T} = (\qty{2.0}{kg})\,\const{g} = \qty{19.6}{N}$.
4. $y(x + a) = y(x) + a\,y'(x) + \tfrac12 a^2 y''(x) + \tfrac16 a^3 y'''(x) + \dots$
5. $\sin 0{,}10 = 0{,}0998$ và $\tan 0{,}10 = 0{,}1003$. Cả hai khác $0{,}10$ không quá 0,4 phần trăm.
:::

::: answer chk:weq-continuum
1. Tốc độ sai khác không quá 1,6 phần trăm khi $\lambda \ge 10a = \qty{0.20}{m}$. Sóng trên chuỗi hạt chậm hơn, theo @eq:weq-chain-speed.
2. $(1 + a)^3 - 2 + (1 - a)^3 = 6a^2$, và $a^2 y''(1) = 6a^2$. Hai giá trị bằng nhau chính xác, vì $y'''' = 0$ với một hàm bậc ba.
3. $v^2 = \kappa a^2/m = (\kappa a)/(m/a)$, và cả $\kappa a$ lẫn $m/a$ đều giữ cố định trong giới hạn.
:::

::: answer chk:weq-string
1. Tốc độ tăng $\sqrt{2}$ lần. Để lấy lại tốc độ cũ, $\mu$ phải tăng gấp đôi.
2. $\mu = (\qty{1.0}{kg})/(\qty{5.0}{m}) = \qty{0.20}{kg/m}$, $v = \sqrt{(\qty{80}{N})/(\qty{0.20}{kg/m})} = \qty{20}{m/s}$, và thời gian là $(\qty{5.0}{m})/(\qty{20}{m/s}) = \qty{0.25}{s}$.
3. Lực căng như nhau ở hai đầu, và các độ dốc nhỏ, nên $\cos\theta_1 \approx \cos\theta_2 \approx 1$.
4. $v = \sqrt{(\qty{70e9}{Pa})/(\qty{2.70e3}{kg/m^3})} = \qty{5090}{m/s}$, nhanh hơn một chút so với \qty{5050}{m/s} của thép.
:::

::: answer chk:weq-dalembert
1. Hình dạng là một hàm của $x + 3t$, nên nó chuyển động theo chiều $-x$ với tốc độ \qty{3}{m/s}.
2. $\partial^2 y/\partial x^2 = 6(x - vt)$ và $\partial^2 y/\partial t^2 = 6v^2(x - vt)$, nên $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$.
3. Tại $t = (\qty{3.0}{m})/(\qty{20}{m/s}) = \qty{0.15}{s}$.
4. Đỉnh phẳng đứng yên. Hai đoạn dốc, mỗi đoạn rộng $2\ell$, đi lên với tốc độ $u/2$. Động lượng của chúng là $2 \times \mu(2\ell) \times u/2 = 2\mu\ell u$, bằng động lượng mà búa đã truyền.
:::

::: answer chk:weq-harmonic
1. $\lambda = 2\pi/k = \qty{1.26}{m}$, $T = 2\pi/\omega = \qty{0.314}{s}$, $v = \omega/k = \qty{4.0}{m/s}$, theo chiều $+x$.
2. Các đoạn dây ở các đỉnh và các hõm, vì gia tốc của chúng là $\partial^2 y/\partial t^2 = -\omega^2 y$.
3. Một phần ba bước sóng, và cùng tốc độ.
4. $y = \operatorname{Re}\left(\tilde{y}\,e^{i(\omega t + kx)}\right)$ với $\tilde{y} = A$. Nó là một hình dạng $g(x + vt)$, nên nó chuyển động theo chiều $-x$.
:::

::: answer chk:weq-linearity
1. Toàn bộ là động năng. Sợi dây thẳng, nên nó không bị kéo giãn, nhưng các đoạn của nó chuyển động nhanh ở đó.
2. Sai số là $1 - \cos\theta$ với $\tan\theta = 0{,}2$: $1 - 1/\sqrt{1{,}04} = 0{,}019$, tức 1,9 phần trăm.
3. $\sqrt{1{,}096} = 1{,}047$, nên tốc độ tăng 4,7 phần trăm.
:::

::: answer chk:weq-pulse-speed
1. Theo @eq:weq-lab-line, $v^2$ tỉ lệ với $F_\mathrm{T}$. Đồ thị của nó là một đường thẳng qua gốc, dễ kiểm tra và dễ khớp. Đồ thị của $v$ theo $F_\mathrm{T}$ là một đường cong.
2. Mỗi lực căng lớn quá 2 phần trăm, nên mỗi điểm dịch sang phải 2 phần trăm. Hệ số góc giảm theo hệ số $1/1{,}02$, và $\mu = 1/\text{hệ số góc}$ lớn quá 2 phần trăm.
3. $v = \sqrt{(\qty{40}{N})/(\qty{0.080}{kg/m})} = \qty{22.4}{m/s}$. Thời gian là $(\qty{2.00}{m})/(\qty{22.4}{m/s}) = \qty{0.0893}{s}$, tức là $0{,}0893 \times 240 = 21{,}4$ khung hình.
:::

## Bài tập

::: answer exr:weq-necklace
(a) $\mu = \qty{0.050}{kg/m}$, $v = \qty{9.90}{m/s}$. (b) $\kappa = \qty{245}{N/m}$, $2\sqrt{\kappa/m} = \qty{990}{rad/s}$. (c) \qty{9.74}{m/s} và \qty{48.7}{Hz}, so với \qty{9.90}{m/s} và \qty{49.5}{Hz} trên sợi dây trơn.
:::

::: solution exr:weq-necklace
(a) $\mu = m/a = (\qty{1.0e-3}{kg})/(\qty{0.020}{m}) = \qty{0.050}{kg/m}$, và $v = \sqrt{(\qty{4.9}{N})/(\qty{0.050}{kg/m})} = \qty{9.90}{m/s}$. (b) Mỗi đoạn chỉ đóng vai một liên kết với $\kappa = F_\mathrm{T}/a = (\qty{4.9}{N})/(\qty{0.020}{m}) = \qty{245}{N/m}$. Khi đó $2\sqrt{\kappa/m} = 2\sqrt{(\qty{245}{N/m})/(\qty{1.0e-3}{kg})} = \qty{990}{rad/s}$, tức là \qty{158}{Hz}. (c) $ka = 2\pi a/\lambda = 2\pi \times 0{,}020/0{,}20 = 0{,}628$, nên $ka/2 = 0{,}314$ và $\sin(ka/2)/(ka/2) = 0{,}309/0{,}314 = 0{,}984$. Tốc độ là $0{,}984 \times \qty{9.90}{m/s} = \qty{9.74}{m/s}$, và tần số là $(\qty{9.74}{m/s})/(\qty{0.20}{m}) = \qty{48.7}{Hz}$. Trên sợi dây trơn tần số là $(\qty{9.90}{m/s})/(\qty{0.20}{m}) = \qty{49.5}{Hz}$. Sóng trải trên mười hạt, và chuỗi vòng cổ chậm hơn 1,6 phần trăm, như @sec:weq-continuum đã tìm ra.
:::

::: answer exr:weq-dimensions
(a) $p = \tfrac12$, $q = -\tfrac12$, $r = 0$. (b) $A/L$ không có đơn vị, nên $v = C\sqrt{F_\mathrm{T}/\mu}\;\phi(A/L)$ với một hàm $\phi$ bất kì. Tính tuyến tính của @eq:weq-string loại trừ sự phụ thuộc này: $2y$ chuyển động như $y$.
:::

::: solution exr:weq-dimensions
(a) Các đơn vị là $\mathrm{m\,s^{-1}} = (\mathrm{kg\,m\,s^{-2}})^{p}\,(\mathrm{kg\,m^{-1}})^{q}\,\mathrm{m}^{r}$. Số mũ của giây cho $-2p = -1$, nên $p = \tfrac12$. Số mũ của kilôgam cho $p + q = 0$, nên $q = -\tfrac12$. Số mũ của mét cho $p - q + r = 1$, nên $r = 0$. Bản thân các đơn vị đã cho thấy $v = C\sqrt{F_\mathrm{T}/\mu}$, và phép dẫn ra cho $C = 1$. (b) Khi có $L$ thì có một số thuần tuý $A/L$, và mọi hàm của nó đều không có đơn vị. Vậy các đơn vị cho phép $v = C\sqrt{F_\mathrm{T}/\mu}\;\phi(A/L)$. @sec:weq-string loại trừ sự phụ thuộc vào $A$: nếu $y(x, t)$ là nghiệm của @eq:weq-string thì $2y(x, t)$ cũng vậy, nên một xung cao gấp đôi chuyển động với cùng tốc độ. Lập luận đó chỉ đúng khi các độ dốc còn nhỏ.
:::

::: answer exr:weq-guitar-strings
(a) 16. (b) 4. (c) Tỉ số là 4,7. Sợi dây quấn để lại các khe hở, nên dây thấp kém đặc hơn thép đặc, và dây thấp có lực căng lớn hơn một chút.
:::

::: solution exr:weq-guitar-strings
(a) Với cùng $L$, tần số tỉ lệ với $v = \sqrt{F_\mathrm{T}/\mu}$. Tỉ số các tần số là $329{,}6/82{,}4 = 4{,}0$, nên với cùng lực căng, tỉ số của $\mu$ là $4{,}0^2 = 16$. (b) Với một vật liệu $\mu = \rho\pi d^2/4$, nên $d$ tỉ lệ với $\sqrt{\mu}$, và tỉ số các đường kính là $\sqrt{16} = 4$. (c) $1{,}17/0{,}25 = 4{,}7$. Sợi dây quấn có tiết diện tròn và không lấp đầy lớp của nó, nên khối lượng riêng trung bình của dây thấp nhỏ hơn khối lượng riêng của thép đặc. Một dây có khối lượng riêng nhỏ hơn cần đường kính lớn hơn để có cùng $\mu$. Ngoài ra, các lực căng chỉ gần bằng nhau. Trong các bộ dây thông dụng, dây thấp có lực căng lớn hơn dây cao một chút, và lực căng lớn hơn cần $\mu$ lớn hơn để có cùng tần số.
:::

::: answer exr:weq-rail
(a) \qty{2.38}{ms} qua thanh ray, \qty{35.0}{ms} qua không khí, cách nhau \qty{32.6}{ms}. (b) Ít nhất \qty{36.8}{m}.
:::

::: solution exr:weq-rail
(a) Thép truyền âm với tốc độ \qty{5050}{m/s} theo @eq:weq-rod-speed, nên âm qua thanh ray mất $(\qty{12}{m})/(\qty{5050}{m/s}) = \qty{2.38}{ms}$. Âm qua không khí mất $(\qty{12}{m})/(\qty{343}{m/s}) = \qty{35.0}{ms}$. Khoảng cách thời gian là $\qty{35.0}{ms} - \qty{2.38}{ms} = \qty{32.6}{ms}$. (b) Ở khoảng cách $D$, khoảng thời gian là $D(1/v_\mathrm{air} - 1/v_\mathrm{rail}) = D \times (\qty{2.915e-3}{s/m} - \qty{0.198e-3}{s/m}) = D \times \qty{2.717e-3}{s/m}$. Với khoảng \qty{0.10}{s}, $D = (\qty{0.10}{s})/(\qty{2.717e-3}{s/m}) = \qty{36.8}{m}$.
:::

::: answer exr:weq-read-wave
(a) $A = \qty{1.5}{cm}$, $\lambda = \qty{0.80}{m}$, $T = \qty{0.20}{s}$, $k = \qty{7.85}{rad/m}$, $\omega = \qty{31.4}{rad/s}$, $v = \qty{4.0}{m/s}$. (b) Theo chiều $-x$. (c) $y = (\qty{1.5}{cm})\sin(kx + \omega t)$. (d) \qty{0.471}{m/s}.
:::

::: solution exr:weq-read-wave
(a) Các đỉnh ở \qty{1.5}{cm}, nên $A = \qty{1.5}{cm}$. Ảnh chụp lặp lại sau mỗi \qty{0.80}{m} và đồ thị diễn biến lặp lại sau mỗi \qty{0.20}{s}. Vậy $k = 2\pi/\lambda = \qty{7.85}{rad/m}$, $\omega = 2\pi/T = \qty{31.4}{rad/s}$ và $v = \lambda/T = \qty{4.0}{m/s}$. (b) Tại $x = 0$ và $t = 0$ ảnh chụp đi lên, nên $\partial y/\partial x > 0$, và đồ thị diễn biến đi lên, nên $\partial y/\partial t > 0$. Một sóng truyền theo chiều $+x$ có $\partial y/\partial t = -v\,\partial y/\partial x$, với hai dấu ngược nhau. Ở đây hai dấu như nhau, nên $\partial y/\partial t = +v\,\partial y/\partial x$, và sóng truyền theo chiều $-x$. (c) Ảnh chụp là $(\qty{1.5}{cm})\sin kx$, và một hình dạng chuyển động theo chiều $-x$ là một hàm của $x + vt$. Vậy $y = (\qty{1.5}{cm})\sin(k(x + vt)) = (\qty{1.5}{cm})\sin(kx + \omega t)$. Tại $x = 0$ biểu thức này cho $(\qty{1.5}{cm})\sin\omega t$, đúng là đồ thị diễn biến trong hình. (d) $A\omega = \qty{0.015}{m} \times \qty{31.4}{rad/s} = \qty{0.471}{m/s}$.
:::

::: answer exr:weq-which-solve
(a) Có. (b) Có. (c) Có. (d) Không. (e) Có.
:::

::: solution exr:weq-which-solve
Với $v = 2$, một nghiệm phải có $\partial^2 y/\partial t^2 = 4\,\partial^2 y/\partial x^2$. (a) Nó là $f(x - 2t)$ với $f(\xi) = \xi^2$. (b) $\sin x\cos 2t = \tfrac12\sin(x - 2t) + \tfrac12\sin(x + 2t)$. (c) $x^2 + 4t^2 = \tfrac12(x - 2t)^2 + \tfrac12(x + 2t)^2$. Kiểm tra trực tiếp: $\partial^2 y/\partial t^2 = 8$ và $4\,\partial^2 y/\partial x^2 = 4 \times 2 = 8$. (d) Ở đây $\partial^2 y/\partial x^2 = (4x^2 - 2)\,y$ và $\partial^2 y/\partial t^2 = (8 + 64t^2)\,y$. Tại $x = t = 0$, $4\,\partial^2 y/\partial x^2 = -8y$ nhưng $\partial^2 y/\partial t^2 = +8y$. Vậy nó không là nghiệm. (e) Nó là $g(x + 2t)$ với $g(\eta) = \ln\eta$.
:::

::: answer exr:weq-one-way
(b) $u_0 = -vh/w$ trên sườn đi lên, $-w < x < 0$, và $u_0 = +vh/w$ trên sườn đi xuống, $0 < x < w$. Phía trước của xung, bên phải, chuyển động lên. (c) Xung chỉ truyền theo chiều $-x$.
:::

::: solution exr:weq-one-way
(a) Một xung chỉ truyền theo chiều $+x$ có $g$ không đổi trong @eq:weq-general, nên $g'(x) = 0$. Từ @der:weq-initial, $g(x) = \tfrac12 y_0(x) + \frac{1}{2v}\int_0^x u_0(x')\,\mathrm{d}x' + C/2$, nên $g'(x) = \tfrac12 y_0'(x) + u_0(x)/(2v)$. Biểu thức này bằng không khi $u_0 = -v\,y_0'$. (b) Tam giác có độ dốc $h/w$ với $-w < x < 0$ và $-h/w$ với $0 < x < w$. Vậy $u_0 = -vh/w$ trên sườn trái, đi xuống, và $u_0 = +vh/w$ trên sườn phải, đi lên. Sợi dây nâng lên phía trước xung và hạ xuống phía sau nó, như @fig:weq-piece-motion cho thấy với một sóng điều hoà. (c) Với $u_0 = +v\,y_0'$, $f'(x) = \tfrac12 y_0' - u_0/(2v) = 0$. Khi đó $f$ không đổi, và cả xung truyền theo chiều $-x$.
:::

::: answer exr:weq-meet
(a) Tại \qty{0.75}{s} sợi dây gồm các đoạn thẳng qua các điểm $(-0{,}75; 0)$, $(-0{,}25; 2{,}0)$, $(0{,}25; -1{,}0)$ và $(0{,}75; 0)$, với $x$ tính bằng mét và $y$ tính bằng xentimét. Tại \qty{1.0}{s} nó là một tam giác hướng lên, cao \qty{1.0}{cm}, từ $x = \qty{-0.50}{m}$ đến \qty{0.50}{m}. Tại \qty{2.0}{s} hai xung có lại hình dạng ban đầu, xung hướng lên có tâm tại \qty{1.0}{m} và xung hướng xuống có tâm tại \qty{-1.0}{m}. (b) Nửa trái chuyển động xuống với tốc độ \qty{6.0}{cm/s} và nửa phải chuyển động lên với tốc độ \qty{6.0}{cm/s}.
:::

::: solution exr:weq-meet
(a) Tại \qty{0.75}{s} xung hướng lên có tâm tại \qty{-0.25}{m} và trải từ $-0{,}75$ đến $0{,}25$, còn xung hướng xuống có tâm tại \qty{0.25}{m} và trải từ $-0{,}25$ đến $0{,}75$. Mỗi xung thẳng giữa các góc của nó, nên tổng thẳng giữa các góc của cả hai. Tổng bằng 0 tại $x = -0{,}75$, bằng \qty{2.0}{cm} tại $-0{,}25$, nơi xung hướng xuống bắt đầu, bằng $0 - \qty{1.0}{cm} = \qty{-1.0}{cm}$ tại $0{,}25$, và bằng 0 tại $0{,}75$. Tại \qty{1.0}{s} cả hai có tâm tại $x = 0$, và tổng là một tam giác cao $\qty{2.0}{cm} - \qty{1.0}{cm} = \qty{1.0}{cm}$. Tại \qty{2.0}{s} chúng không còn chồng lên nhau. (b) Với một xung truyền theo chiều $+x$, $\partial y/\partial t = -v\,\partial y/\partial x$, và với một xung truyền theo chiều $-x$, $\partial y/\partial t = +v\,\partial y/\partial x$. Trên nửa trái, xung hướng lên có độ dốc $+\qty{4.0}{cm/m}$, nên nó cho $-\qty{4.0}{cm/s}$. Xung hướng xuống có độ dốc $-\qty{2.0}{cm/m}$ ở đó, nên nó cho $-\qty{2.0}{cm/s}$. Tổng là $-\qty{6.0}{cm/s}$. Trên nửa phải cả hai độ dốc đổi dấu, và tổng là $+\qty{6.0}{cm/s}$.
:::

::: answer exr:weq-sharp
(b) $h = \qty{4.6}{mm}$. (c) 0,13 phần trăm. Dây nylon giữ cao độ tốt hơn.
:::

::: solution exr:weq-sharp
(a) Tần số tỉ lệ với $v$, tức là với $F_\mathrm{T}^{1/2}$. Với một thay đổi nhỏ, $\Delta f/f = \tfrac12\,\Delta F_\mathrm{T}/F_\mathrm{T}$. (b) Một nốt cao hơn 1 phần trăm cần $\Delta F_\mathrm{T} = 0{,}02 \times \qty{70}{N} = \qty{1.4}{N}$. Với $YA_\mathrm{c} = \qty{1.414e4}{N}$ từ @sec:weq-linearity, @eq:weq-tension-rise cho
$$ h = L\sqrt{\frac{\Delta F_\mathrm{T}}{2YA_\mathrm{c}}} = \qty{0.65}{m} \times \sqrt{\frac{\qty{1.4}{N}}{2 \times \qty{1.414e4}{N}}} = \qty{4.6e-3}{m} . $$
(c) Với dây nylon $A_\mathrm{c} = \pi(\qty{0.70e-3}{m})^2/4 = \qty{3.85e-7}{m^2}$ và $YA_\mathrm{c} = \qty{4.0e9}{Pa} \times \qty{3.85e-7}{m^2} = \qty{1540}{N}$. Độ kéo lệch \qty{4.6}{mm} cho $\Delta F_\mathrm{T} = \qty{1540}{N} \times 2 \times (\qty{4.6e-3}{m})^2/(\qty{0.65}{m})^2 = \qty{0.154}{N}$, tức 0,26 phần trăm của \qty{60}{N}. Cao độ tăng một nửa số đó, 0,13 phần trăm. Độ tăng do $YA_\mathrm{c}/F_\mathrm{T}$ quyết định, bằng 202 với dây thép và 26 với dây nylon. Một dây mềm giữ cao độ tốt hơn.
:::

::: answer exr:weq-lab-weight
(a) $\mu = \qty{0.0823}{kg/m}$, cao hơn cân nhà bếp 2,9 phần trăm. (b) Khoảng 0,96 ở mỗi hàng. (c) Một ròng rọc quay tự do thay cho cán chổi.
:::

::: solution exr:weq-lab-weight
(a) $\mu = 1/(\qty{12.15}{m/kg}) = \qty{0.0823}{kg/m}$, với sai số chuẩn $\qty{0.0823}{kg/m} \times 0{,}16/12{,}15 = \qty{0.0011}{kg/m}$. Cân nhà bếp cho \qty{0.0800}{kg/m}, thấp hơn 2,9 phần trăm và cách khoảng hai sai số chuẩn. Mỗi lực căng quá lớn, nên mỗi điểm lệch quá xa về bên phải, và hệ số góc quá nhỏ. (b) Các tỉ số là $0{,}96/1{,}00 = 0{,}96$, $1{,}91/2{,}00 = 0{,}955$, $2{,}88/3{,}00 = 0{,}96$, $3{,}86/4{,}00 = 0{,}965$ và $4{,}80/5{,}00 = 0{,}96$. Lực căng trong đoạn dây nằm ngang nhỏ hơn trọng lượng khoảng 4 phần trăm ở mọi tải. Lực ma sát ở chỗ dây đổi hướng qua cán chổi giữ phần trọng lượng này. Một lực ma sát tăng tỉ lệ với tải làm thay đổi mọi lực căng theo cùng một tỉ lệ, nên các điểm vẫn nằm trên một đường thẳng qua gốc, và chỉ có hệ số góc là sai. Một đường thẳng không cho thấy sai số này, và chỉ một phép đo thứ hai của $\mu$ tìm ra nó. (c) Vắt dây qua một ròng rọc quay tự do trên trục của nó, chẳng hạn bánh xe của một dây phơi. Khi đó lực căng ở hai bên ròng rọc như nhau, và bằng trọng lượng của tải khi đứng yên.
:::

::: answer exr:weq-grid-exact
(c) $\Delta t \le \qty{5.0e-5}{s}$.
:::

::: solution exr:weq-grid-exact
(a) Với $v\,\Delta t/\Delta x = 1$, quy tắc là $y_j^{n+1} = 2y_j^n - y_j^{n-1} + y_{j+1}^n - 2y_j^n + y_{j-1}^n$. Các số hạng $2y_j^n$ triệt tiêu nhau, và $y_j^{n+1} + y_j^{n-1} = y_{j+1}^n + y_{j-1}^n$. (b) Với $v\,\Delta t = \Delta x$, $f(j\,\Delta x - nv\,\Delta t) = f((j - n)\,\Delta x)$, chỉ phụ thuộc vào $j - n$. Viết nó là $F_{j-n}$. Vế trái của (a) là $F_{j-n-1} + F_{j-n+1}$, và vế phải là $F_{j+1-n} + F_{j-1-n}$, cùng hai số hạng đó. Với $g$, giá trị chỉ phụ thuộc vào $j + n$. Viết nó là $G_{j+n}$. Vế trái là $G_{j+n+1} + G_{j+n-1}$, và vế phải là $G_{j+1+n} + G_{j-1+n}$, lại như nhau. Quy tắc là tuyến tính, nên tổng $f + g$ cũng thỏa mãn nó. Vậy lưới cho nghiệm d'Alembert tại các điểm của nó hoàn toàn không có sai số, là kết quả của @sim:weq-string. (c) $\Delta x = (\qty{1.0}{m})/200 = \qty{5.0e-3}{m}$, và $\Delta t \le \Delta x/v = (\qty{5.0e-3}{m})/(\qty{100}{m/s}) = \qty{5.0e-5}{s}$.
:::

::: answer exr:weq-hammer-energy
(a) $\mu\ell u^2$, toàn bộ là động năng. (b) Động năng là $\tfrac12\mu\ell u^2$ và thế năng là $\tfrac12\mu\ell u^2$. (c) Tổng không đổi; tại một thời điểm muộn nó được chia đều.
:::

::: hint exr:weq-hammer-energy
Ở (a), chỉ đoạn dài $2\ell$ bị gõ chuyển động, và nó chưa có độ dốc. Ở (b), mỗi sườn đi lên với tốc độ $u/2$ và cao thêm $u\ell/v$ trên chiều dài $2\ell$ của nó. Dùng $F_\mathrm{T} = \mu v^2$.
:::

::: solution exr:weq-hammer-energy
(a) Lúc đầu sợi dây thẳng, và đoạn dài $2\ell$ chuyển động với tốc độ $u$. Năng lượng là $\tfrac12\mu u^2 \times 2\ell = \mu\ell u^2$. (b) Tại một thời điểm muộn đỉnh phẳng đứng yên và không có độ dốc, nên nó không có năng lượng. Mỗi đoạn dốc dài $2\ell$ và đi lên với tốc độ $u/2$, nên hai đoạn dốc có động năng $2 \times \tfrac12\mu(u/2)^2 \times 2\ell = \tfrac12\mu\ell u^2$. Mỗi đoạn dốc nâng lên $u\ell/v$ trên chiều dài $2\ell$, nên độ dốc của nó là $u/(2v)$. Hai đoạn dốc có thế năng $2 \times \tfrac12 F_\mathrm{T}\,(u/2v)^2 \times 2\ell = F_\mathrm{T}\ell u^2/(2v^2)$. Với $F_\mathrm{T} = \mu v^2$ giá trị này bằng $\tfrac12\mu\ell u^2$. (c) Tổng là $\mu\ell u^2$, bằng năng lượng mà búa đã truyền. Năng lượng được bảo toàn, và trong một xung truyền theo một chiều, động năng và thế năng bằng nhau, vì $\partial y/\partial t = \pm v\,\partial y/\partial x$.
:::

::: answer exr:weq-spring-mass
(d) $\beta = 0{,}8603$, $\omega^2 = 0{,}7401\,k_\mathrm{s}/m$, và khối lượng hiệu dụng là $0{,}351M$, lớn hơn $M/3$ 5 phần trăm.
:::

::: hint exr:weq-spring-mass
Ở (b), $\partial^2 s/\partial t^2 = -\omega^2 s$ tại $x = L$, và $\partial s/\partial x = kB\cos(kL)\cos(\omega t)$. Chia hai vế cho $B\cos(\omega t)$. Ở (d), $\beta\tan\beta$ tăng theo $\beta$, nên thử các giá trị giữa 0,8 và 0,9.
:::

::: solution exr:weq-spring-mass
(a) Lò xo tuân theo phương trình sóng với $v = L\sqrt{k_\mathrm{s}/M}$ (@eq:weq-spring-speed). Với $s = B\sin(kx)\cos(\omega t)$, $\partial^2 s/\partial t^2 = -\omega^2 s$ và $\partial^2 s/\partial x^2 = -k^2 s$, nên phương trình được thoả mãn khi $\omega^2 = v^2k^2$. Tại $x = 0$, $\sin 0 = 0$. (b) Định luật hai Newton cho vật tại $x = L$ là $m\,\partial^2 s/\partial t^2 = -k_\mathrm{s}L\,\partial s/\partial x$. Điều này cho $-m\omega^2 B\sin(kL) = -k_\mathrm{s}LkB\cos(kL)$, nên $\tan\beta = k_\mathrm{s}\beta/(m\omega^2)$ với $\beta = kL$. Ngoài ra $\beta = \omega L/v = \omega\sqrt{M/k_\mathrm{s}}$, nên $\omega^2 = \beta^2 k_\mathrm{s}/M$. Thay vào: $\tan\beta = M/(m\beta)$, hay $\beta\tan\beta = M/m$. (c) Với $\tan\beta \approx \beta + \beta^3/3$, $\beta^2(1 + \beta^2/3) = M/m$. Khi đó $\omega^2 = \beta^2 k_\mathrm{s}/M = k_\mathrm{s}/(m(1 + \beta^2/3))$, và $m\beta^2 \approx M$ ở bậc thứ nhất, nên $\omega^2 \approx k_\mathrm{s}/(m + M/3)$. (d) $\beta = 0{,}86$ cho $\beta\tan\beta = 0{,}999$, và $\beta = 0{,}861$ cho $1{,}002$, nên $\beta = 0{,}8603$. Khi đó $\omega^2 = \beta^2 k_\mathrm{s}/M = 0{,}7401\,k_\mathrm{s}/m$. Viết $\omega^2 = k_\mathrm{s}/(m + m_\mathrm{eff})$: $m_\mathrm{eff} = m/0{,}7401 - m = 0{,}351m = 0{,}351M$. Quy tắc $M/3$ thấp hơn 5 phần trăm với một lò xo nặng bằng tải của nó.
:::
