---
title: Lời giải
source: content/T1-thermal-physics/11-maxwell-relations/solutions.md
source_hash: "d26ccadb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mxr-ready
1. Theo $x$ ở $y$ không đổi, độ dốc là $2xy^3$. Theo $y$ ở $x$ không đổi, nó là $3x^2y^2$.
2. $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$, theo @eq:ent-fundamental.
3. $\Delta S = nR\ln 2 = 8{,}314 \times 0{,}693 = \qty{5.76}{J/K}$.
4. $C_p - C_V = 2R = \qty{16.6}{J/K}$.
5. $\mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V$, với $T$ và $V$. $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$, với $T$ và $p$.
:::

::: answer chk:mxr-derivatives
1. Năng lượng của khí lí tưởng chỉ phụ thuộc vào $T$, nên $(\partial U/\partial V)_T = 0$. Dọc theo đường đoạn nhiệt $\mathrm{d}U = -p\,\mathrm{d}V$, nên $(\partial U/\partial V)_S = -p = -8{,}314 \times 400/0{,}020 = \qty{-1.66e5}{Pa}$, tức \qty{-166}{J} cho mỗi lít.
2. $(\partial V/\partial p)_T = -nRT/p^2 = -V/p$, và $(\partial p/\partial V)_T = -nRT/V^2 = -p/V$. Hai độ dốc là nghịch đảo của nhau.
3. $\alpha_V = 1/T = \qty{2.86e-3}{K^{-1}}$ và $\kappa_T = 1/p = \qty{5.0e-6}{Pa^{-1}}$.
4. Áp suất giảm, vì $(\partial p/\partial T)_V = \alpha_V/\kappa_T$ âm. Nước muốn co lại nếu có thể, nên thành bình đẩy lên nó yếu hơn.
:::

::: answer chk:mxr-relations
1. $\partial z/\partial x = \sin y$, có độ dốc theo $y$ là $\cos y$. $\partial z/\partial y = x\cos y$, có độ dốc theo $x$ là $\cos y$. Hai kết quả bằng nhau.
2. Từ $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$, ta có $T = (\partial H/\partial S)_p$ và $V = (\partial H/\partial p)_S$. Các đạo hàm hỗn hợp cấp hai của $H$ bằng nhau, nên $(\partial T/\partial p)_S = (\partial V/\partial S)_p$.
3. Các góc $V$, $T$, $p$ liền nhau, và góc thứ tư là $S$. Độ dốc đi cặp là $(\partial S/\partial p)_T$. $V$ và $S$ chung một cạnh bên, nên dấu là trừ: $(\partial V/\partial T)_p = -(\partial S/\partial p)_T$.
4. $(\partial V/\partial T)_p = nR/p = 2 \times 8{,}314/(1{,}0 \times 10^5) = \qty{1.66e-4}{m^3/K}$. Từ entropy của khí lí tưởng, $(\partial S/\partial p)_T = -nR/p = \qty{-1.66e-4}{J/(K.Pa)}$. Hai giá trị khớp nhau, kèm dấu trừ.
:::

::: answer chk:mxr-uses
1. $(\partial S/\partial p)_T = -V\alpha_V = -1{,}0 \times 10^{-4} \times 3{,}6 \times 10^{-5} = \qty{-3.6e-9}{J/(K.Pa)}$.
2. $\alpha_V$ của nó âm, nên theo @eq:mxr-ds-dp entropy của nó tăng khi bị nén. Để giữ nhiệt độ, nước nhận nhiệt lượng $T\,\mathrm{d}S$ từ bể.
3. Với $\alpha_V = 1/T$ và $\kappa_T = 1/p$, $TV\alpha_V^2/\kappa_T = TVp/T^2 = pV/T = nR$.
4. $(\partial p/\partial T)_V = g(V)$, nên $T(\partial p/\partial T)_V - p = Tg - Tg = 0$.
:::

::: answer chk:mxr-rubber
1. $2{,}00 \times 320/290 = \qty{2.21}{N}$.
2. Theo @eq:mxr-band-maxwell, $(\partial S/\partial L)_T = -(\partial f/\partial T)_L = -f/T = -2{,}00/290 = \qty{-6.90e-3}{J/(K.m)}$.
3. $1{,}5^2/2 + 1/1{,}5 - 1{,}5 = 0{,}292$, nên $W/V_0 = 0{,}40 \times 10^6 \times 0{,}292 = \qty{1.17e5}{J/m^3}$.
4. Entropy của dây giảm khi dây giãn, vì $(\partial S/\partial L)_T < 0$. Ở nhiệt độ không đổi, dây chỉ có thể mất phần entropy ấy dưới dạng nhiệt. Năng lượng của dây không đổi, nên nhiệt lượng bằng công của tay.
:::

::: answer chk:mxr-rubber-lab
1. Đầu dò cần khoảng \qty{8}{s} để bám theo dây, và trong lúc ấy dây đã bắt đầu mất hơi ấm vào không khí. Đầu dò và các vòng chun cũng lấy đi một ít nhiệt.
2. $\lambda = 17{,}3/9{,}0 = 1{,}922$, nên $\lambda - \lambda^{-2} = 1{,}652$ và $\mu = 4{,}90/(7{,}0 \times 10^{-6} \times 1{,}652) = \qty{0.424}{MPa}$.
3. Chiều dài tự nhiên tăng khi cao su ấm lên. Dùng chiều dài lúc lạnh thì độ giãn ở các số đọc lúc ấm bị tính quá lớn, nên $\mu$ ở đó bị tính quá nhỏ. Đường thẳng khi ấy thoải hơn và cắt trục không ở dưới \qty{0}{K}.
4. Ma sát sinh nhiệt dù dây chuyển động theo chiều nào. Nó sẽ làm dây ấm lên cả khi thả.
:::

## Bài tập

::: answer exr:mxr-cyclic-gas
(a) $nR/(V - nb)$, $-nRT/(V - nb)^2$ và $(V - nb)/T$. (b) Tích bằng $-1$. (c) $\alpha_V = (V - nb)/(VT)$ và $\kappa_T = (V - nb)/(pV)$.
:::

::: solution exr:mxr-cyclic-gas
(a) Ở $V$ không đổi, $p$ tỉ lệ với $T$, nên $(\partial p/\partial T)_V = nR/(V - nb)$. Ở $T$ không đổi, $(\partial p/\partial V)_T = -nRT/(V - nb)^2$. Ở $p$ không đổi, $V = nb + nRT/p$, nên $(\partial V/\partial T)_p = nR/p = (V - nb)/T$.

(b) Với $x = p$, $y = V$ và $z = T$, @eq:mxr-cyclic cần $(\partial p/\partial V)_T(\partial V/\partial T)_p(\partial T/\partial p)_V$. Theo @eq:mxr-reciprocal, thừa số cuối là $(V - nb)/(nR)$. Tích bằng
$$ -\frac{nRT}{(V - nb)^2} \cdot \frac{V - nb}{T} \cdot \frac{V - nb}{nR} = -1 . $$

(c) $\alpha_V = (V - nb)/(VT)$. Với $(\partial V/\partial p)_T = -(V - nb)^2/(nRT) = -(V - nb)/p$, ta có $\kappa_T = (V - nb)/(pV)$. Khi $b$ dần tới không, $(V - nb)/V$ dần tới 1, và chúng dần tới $1/T$ và $1/p$.
:::

::: answer exr:mxr-gas-water
(a) $\alpha_V = \qty{3.35e-3}{K^{-1}}$, $\kappa_T = \qty{1.0e-5}{Pa^{-1}}$. (b) Khoảng 13 lần và 22000 lần. (c) Tỉ số của hai hệ số nén.
:::

::: solution exr:mxr-gas-water
(a) Với khí lí tưởng, $\alpha_V = 1/T = 1/298{,}15 = \qty{3.35e-3}{K^{-1}}$ và $\kappa_T = 1/p = \qty{1.0e-5}{Pa^{-1}}$.

(b) So với nước, $3{,}35 \times 10^{-3}/(2{,}57 \times 10^{-4}) = 13{,}0$ và $1{,}0 \times 10^{-5}/(4{,}52 \times 10^{-10}) = 22000$.

(c) Độ tăng áp suất trong bình kín là $\alpha_V/\kappa_T$, như trong @ex:mxr-vessel. Không khí nở nhiều gấp 13 lần, nhưng dễ nén gấp 22000 lần. Vì thế áp suất của nó chỉ tăng 335 pascal cho mỗi kelvin, còn của nước tăng \qty{5.69e5}{Pa}.
:::

::: answer exr:mxr-mercury
(a) \qty{4.5e6}{Pa/K}, khoảng \qty{45}{bar/K}. (b) \qty{3.9e6}{Pa/K}. (c) Khoảng \qty{390}{bar}.
:::

::: solution exr:mxr-mercury
(a) Như trong @ex:mxr-vessel, $(\partial p/\partial T)_V = \alpha_V/\kappa_T = 1{,}81 \times 10^{-4}/(4{,}0 \times 10^{-11}) = \qty{4.5e6}{Pa/K}$.

(b) Giờ thủy ngân phải lấp đầy một khoảng trống lớn thêm $\alpha_\mathrm{g}\,\mathrm{d}T$ lần chính nó. Thay đổi của chính thủy ngân, $\alpha_V\,\mathrm{d}T - \kappa_T\,\mathrm{d}p$, phải bằng lượng ấy, nên
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\alpha_V - \alpha_\mathrm{g}}{\kappa_T} = \frac{1.81 \times 10^{-4} - 2.6 \times 10^{-5}}{4.0 \times 10^{-11}} = \qty{3.9e6}{Pa/K} . $$

(c) Sau \qty{10}{K}, áp suất là $3{,}9 \times 10^7$ pascal, tức khoảng \qty{390}{bar}. Thủy tinh mỏng đã nứt từ lâu trước đó. Khoảng trống phía trên thủy ngân, chân không hoặc chứa khí, cho thủy ngân dâng lên mà không gây áp suất lớn.
:::

::: answer exr:mxr-enthalpy
(a) $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. (b) $TV\alpha_V/C_p$. (c) \qty{8.57e-4}{K/Pa}.
:::

::: solution exr:mxr-enthalpy
(a) $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$ cho $T = (\partial H/\partial S)_p$ và $V = (\partial H/\partial p)_S$. Độ dốc của $T$ theo $p$ và độ dốc của $V$ theo $S$ là hai đạo hàm hỗn hợp cấp hai của $H$. Chúng bằng nhau theo @eq:mxr-mixed.

(b) Ở áp suất không đổi, $(\partial V/\partial T)_p = V\alpha_V$ và $(\partial S/\partial T)_p = C_p/T$. Tỉ số của chúng là $TV\alpha_V/C_p$, chính là @eq:mxr-dt-dp.

(c) Với khí lí tưởng $V\alpha_V = V/T$, nên $(\partial T/\partial p)_S = V/C_p = RT/(pC_p) = 2T/(7p) = 2 \times 300/(7 \times 1{,}0 \times 10^5) = \qty{8.57e-4}{K/Pa}$. Tăng áp suất \qty{1}{kPa} ở entropy không đổi làm khí ấm thêm \qty{0.86}{K}. Kết quả ấy cũng suy ra từ $T \propto p^{2/7}$ dọc theo đường đoạn nhiệt.
:::

::: answer exr:mxr-square-read
(a) $(\partial S/\partial V)_T = (\partial p/\partial T)_V$. (b) $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$. (c) Vế phải của chúng là thay đổi theo nhiệt độ ở thể tích hoặc áp suất không đổi, đo được trên bàn thí nghiệm.
:::

::: solution exr:mxr-square-read
(a) Các góc $S$, $V$, $T$ liền nhau, và góc thứ tư là $p$. Độ dốc đi cặp với $(\partial S/\partial V)_T$ là $(\partial p/\partial T)_V$. $S$ và $p$ chung cạnh dưới, nên dấu là cộng. Cạnh chung từ $V$ tới $T$ mang $F$.

(b) Các góc $S$, $p$, $T$ liền nhau, và góc thứ tư là $V$. Độ dốc đi cặp với $(\partial S/\partial p)_T$ là $(\partial V/\partial T)_p$. $S$ và $V$ chung một cạnh bên, nên dấu là trừ. Cạnh chung từ $p$ tới $T$ mang $G$.

(c) Cả hai vế trái đều là độ dốc của entropy ở nhiệt độ không đổi, không dụng cụ nào chỉ ra được. Cả hai vế phải là thay đổi theo nhiệt độ ở thể tích không đổi hoặc áp suất không đổi. Nhiệt kế, áp kế và thang đo thể tích đo được chúng trên bàn thí nghiệm.
:::

::: answer exr:mxr-wrong-sign
(a) $-nR/p$. (b) $+nR/p$, ngược dấu. (c) Khí nhả nhiệt.
:::

::: solution exr:mxr-wrong-sign
(a) Ở $T$ không đổi, chỉ có $-nR\ln p$ thay đổi, nên $(\partial S/\partial p)_T = -nR/p$.

(b) Từ $V = nRT/p$, $(\partial V/\partial T)_p = nR/p$. Giá trị này bằng $-(\partial S/\partial p)_T$, như @eq:mxr-maxwell-ft cho biết, chứ không bằng $+(\partial S/\partial p)_T$.

(c) Chất khí bị nén ở nhiệt độ không đổi nhận công, còn năng lượng của nó không đổi. Vậy nó nhả ra lượng nhiệt bằng công nhận vào, và entropy của nó giảm. Độ dốc của $S$ theo $p$ phải âm, trong khi $V$ tăng theo $T$.
:::

::: answer exr:mxr-cold-water
(a) $\Delta S = \qty{+0.327}{J/K}$, và nước nhận vào \qty{90}{J}. (b) Nước lạnh đi \qty{0.021}{K}. (c) Cả hai dấu đều ngược với ở \qty{25}{°C}.
:::

::: solution exr:mxr-cold-water
(a) $V = 1/999{,}943 = \qty{1.0001e-3}{m^3}$, nên $V\alpha_V = \qty{-3.27e-8}{m^3/K}$. Theo @eq:mxr-ds-dp, $\Delta S = -V\alpha_V\,\Delta p = 3{,}27 \times 10^{-8} \times 1{,}00 \times 10^7 = \qty{0.327}{J/K}$. Nước nhận từ bể nhiệt lượng $275{,}15 \times 0{,}327 = \qty{90}{J}$.

(b) Theo @eq:mxr-dt-dp, $\Delta T = TV\alpha_V\,\Delta p/c_p = 275{,}15 \times (-3{,}27 \times 10^{-8}) \times 10^7/4213 = \qty{-0.021}{K}$.

(c) Ở \qty{25}{°C}, nước mất \qty{2.58}{J/K} và ấm thêm \qty{0.18}{K}. Ở \qty{2}{°C}, nước nhận thêm entropy và lạnh đi, vì $\alpha_V$ của nó trái dấu. Cả hai hiệu ứng đều nhỏ hơn, vì $|\alpha_V|$ nhỏ hơn tám lần.
:::

::: answer exr:mxr-deep-squeeze
(a) Khoảng \qty{0.7}{K}. (b) Để loại bỏ độ ấm lên do sự nén ở độ sâu gây ra.
:::

::: solution exr:mxr-deep-squeeze
(a) Với $(\partial T/\partial p)_S = \qty{1.84e-8}{K/Pa}$ và độ tăng áp suất khoảng \qty{3.99e7}{Pa}, độ ấm lên là $1{,}84 \times 10^{-8} \times 3{,}99 \times 10^7 = \qty{0.73}{K}$. Hệ số nở thay đổi theo áp suất và độ mặn của nước biển, nên lấy khoảng \qty{0.7}{K}.

(b) Nước chìm xuống mà không trao đổi nhiệt thì ấm lên chỉ vì bị nén. Hai khối nước sâu là cùng một loại nước chỉ khi chúng đạt cùng nhiệt độ lúc được đưa trở lên mặt mà không trao đổi nhiệt. Các nhà hải dương học gọi giá trị đã hiệu chỉnh ấy là nhiệt độ thế.
:::

::: answer exr:mxr-aluminium
(a) \qty{40.2}{J/(kg.K)}. (b) \qty{4.5}{\%}, lớn hơn \qty{2.9}{\%} của đồng.
:::

::: solution exr:mxr-aluminium
(a) $\alpha_V = 3\alpha_L = \qty{6.93e-5}{K^{-1}}$. Theo @eq:mxr-cp-cv cho một kilôgam,
$$ c_p - c_V = \frac{298.15 \times (6.93 \times 10^{-5})^2}{2700 \times 1.32 \times 10^{-11}} = \qty{40.2}{J/(kg.K)} . $$
(b) $40{,}2/897 = 0{,}045$, tức \qty{4.5}{\%}. Nhôm nở nhiều hơn đồng và dễ nén hơn. Hệ số nở có mặt dưới dạng bình phương, nên hiệu số tăng nhanh hơn tỉ lệ của nó so với $c_p$.
:::

::: answer exr:mxr-vdw-energy
(a) $an^2/V^2$. (b) $U = C_V T - an^2/V$ cộng một hằng số. (c) \qty{182}{J}.
:::

::: hint exr:mxr-vdw-energy
Tìm $(\partial p/\partial T)_V$ trước; số hạng chứa $a$ không chứa $T$. Với (b), viết $\mathrm{d}U = C_V\,\mathrm{d}T + (\partial U/\partial V)_T\,\mathrm{d}V$ rồi cộng từng phần. Với (c), độ biến thiên là $an^2(1/V_1 - 1/V_2)$, với thể tích tính bằng mét khối.
:::

::: answer exr:mxr-hot-water
(a) \qty{1.39e6}{Pa/K} và \qty{4.91e8}{Pa}. (b) Lớn hơn khoảng 2,9 lần. (c) \qty{324.0}{J/(kg.K)}, so với \qty{323.91}{J/(kg.K)}.
:::

::: solution exr:mxr-hot-water
(a) $(\partial p/\partial T)_V = \alpha_V/\kappa_T = 6{,}414 \times 10^{-4}/(4{,}614 \times 10^{-10}) = \qty{1.39e6}{Pa/K}$. Theo @eq:mxr-energy, $(\partial U/\partial V)_T = 353{,}15 \times 1{,}390 \times 10^6 - 1{,}01 \times 10^5 = \qty{4.91e8}{Pa}$.

(b) $4{,}91 \times 10^8/(1{,}70 \times 10^8) = 2{,}9$. Nước ấm hơn nở nhiều hơn cho mỗi kelvin, còn hệ số nén của nó gần như không đổi.

(c) $c_p - c_V = 353{,}15 \times (6{,}414 \times 10^{-4})^2/(971{,}79 \times 4{,}614 \times 10^{-10}) = \qty{324.0}{J/(kg.K)}$. WebBook cho $4196{,}75 - 3872{,}84 = \qty{323.91}{J/(kg.K)}$, lệch trong vòng \qty{0.04}{\%}. Ở \qty{80}{°C}, hiệu số bằng \qty{8}{\%} của $c_p$, so với \qty{1}{\%} ở \qty{25}{°C}.
:::

::: answer exr:mxr-band-heat
(a) \qty{4.90}{N}. (b) \qty{0.252}{J}. (c) \qty{0.252}{J}, và $\Delta S = \qty{-8.5e-4}{J/K}$.
:::

::: solution exr:mxr-band-heat
(a) Theo @eq:mxr-band-law, $f = 0{,}40 \times 10^6 \times 7{,}0 \times 10^{-6} \times (2 - 0{,}25) = \qty{4.90}{N}$.

(b) $V_0 = 7{,}0 \times 10^{-6} \times 0{,}090 = \qty{6.3e-7}{m^3}$. Theo @eq:mxr-band-work, biểu thức trong ngoặc bằng 1,0, nên $W = 0{,}40 \times 10^6 \times 6{,}3 \times 10^{-7} = \qty{0.252}{J}$.

(c) Với $\Delta U = 0$, nguyên lí thứ nhất cho $Q = -W$: dây nhả \qty{0.252}{J} ra không khí. Entropy của dây biến thiên $-0{,}252/295 = \qty{-8.5e-4}{J/K}$.
:::

::: answer exr:mxr-steel-wire
(a) $\mathrm{d}T = -T\alpha_L\,\mathrm{d}\sigma/(\rho c)$. (b) Dây lạnh đi \qty{0.20}{K}. (c) Ngược dấu với cao su, độ lớn tương đương, nhưng với ứng suất lớn hơn gần 300 lần.
:::

::: hint exr:mxr-steel-wire
Dùng $(\partial T/\partial L)_S = (T/C_L)(\partial f/\partial T)_L$ của @sec:mxr-rubber, với $C_L = \rho c A L$. Kéo dài thêm $\mathrm{d}L$ làm ứng suất tăng $\mathrm{d}\sigma = E\,\mathrm{d}L/L$. Ứng suất của dây cao su trong @ex:mxr-band-twice là $\mu(\lambda - \lambda^{-2})$.
:::

::: answer exr:mxr-chain-four
(a) $\Omega = 1, 4, 6, 4, 1$ ứng với $L = -4b, -2b, 0, 2b, 4b$. (b) $-0{,}405$ và $-1{,}79$. (c) Phép gần đúng cho $-0{,}5$.
:::

::: solution exr:mxr-chain-four
(a) Với $n$ mắt xích sang phải, $L = (2n - 4)b$ và $\Omega = 4!/(n!\,(4 - n)!)$. Với $n$ từ 0 tới 4, ta được 1, 4, 6, 4 và 1 hình dạng, tổng cộng 16.

(b) $\Delta S/k_\mathrm{B} = \ln(4/6) = -0{,}405$ khi tới $L = 2b$, và $\ln(1/6) = -1{,}79$ khi tới $L = 4b$.

(c) @der:mxr-chain cho $-L^2/(2Nb^2) = -4/8 = -0{,}5$ với $L = 2b$. Phép gần đúng cần $m$ nhỏ hơn nhiều so với $N$, mà chuỗi bốn mắt xích thì quá ngắn.
:::

::: answer exr:mxr-lab-ratio
(a) \qty{0.435}{MPa}. (b) \qty{9.06}{cm} và \qty{0.440}{MPa}. (c) 1,088 và 1,100, so với 1,102.
:::

::: solution exr:mxr-lab-ratio
(a) $\lambda = 17{,}0/9{,}0 = 1{,}889$, nên $\lambda - \lambda^{-2} = 1{,}609$ và $\mu = 4{,}90/(7{,}0 \times 10^{-6} \times 1{,}609) = \qty{0.435}{MPa}$.

(b) Chiều dài tự nhiên là $9{,}0 \times (1 + 2{,}2 \times 10^{-4} \times 30) = \qty{9.06}{cm}$. Khi đó $\lambda = 1{,}877$, $\lambda - \lambda^{-2} = 1{,}593$ và $\mu = \qty{0.440}{MPa}$.

(c) So với \qty{0.400}{MPa} ở \qty{22}{°C}, các tỉ số là $0{,}435/0{,}400 = 1{,}088$ và $0{,}440/0{,}400 = 1{,}100$. Các nhiệt độ tuyệt đối cho $325{,}15/295{,}15 = 1{,}102$. Với chiều dài tự nhiên lúc ấm, độ cứng theo sát $T$.
:::
