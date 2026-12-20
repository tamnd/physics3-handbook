---
title: Lời giải
source: content/M2-oscillations-and-waves/05-many-oscillators/solutions.md
source_hash: "3cb4f463"
translator: agent:e1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chn-ready
1. $\omega_1 = \sqrt{k/m}$ và $\omega_2 = \sqrt{3k/m}$, vì lò xo liên kết có $k_\mathrm{c} = k$.
2. Một trị riêng $s$ làm cho $\det\begin{pmatrix} 2 - s & -1 \\ -1 & 2 - s \end{pmatrix} = (2 - s)^2 - 1 = 0$, nên các trị riêng là 1, với vectơ riêng $(1, 1)$, và 3, với $(1, -1)$.
3. $\sin(\alpha + \beta) + \sin(\alpha - \beta) = 2\sin\alpha\cos\beta$.
4. $F_\mathrm{T}\sin\theta \approx F_\mathrm{T}\theta = \qty{6.0}{N} \times 0.050 = \qty{0.30}{N}$.
:::

::: answer chk:chn-forces
Với $y_0 = y_5 = 0$, @eq:chn-chain cho các lực $\kappa(y_{j+1} - 2y_j + y_{j-1})$: \qty{+0.50}{N} lên vật 1, \qty{-1.0}{N} lên vật 2, \qty{-1.0}{N} lên vật 3 và \qty{+0.50}{N} lên vật 4. Các vật 2 và 3 bị kéo về phía vị trí cân bằng. Các vật 1 và 4 bị đẩy ra xa hơn, vì chúng nằm dưới đường thẳng nối hai vật bên cạnh.
:::

::: answer chk:chn-kappa
$\kappa = \qty{20}{N}/\qty{0.10}{m} = \qty{200}{N/m}$, và $\omega_0 = \sqrt{\qty{200}{N/m}/\qty{0.010}{kg}} = \qty{141}{rad/s}$.
:::

::: answer chk:chn-four
(a) $u_{2j} = \sin(2j\pi/5)$: $(0.951, 0.588, -0.588, -0.951)$. Nó đổi dấu một lần, giữa vật 2 và vật 3. (b) $\omega_2/\omega_0 = 2\sin(\pi/5) = 1.176$. Hàng của vật 1 cho $\kappa(u_2 - 2u_1) = -1.314\,\kappa$, và $-m\omega_2^2u_1 = -1.382 \times 0.951\,\kappa = -1.314\,\kappa$, bằng nhau.
:::

::: answer chk:chn-dispersion
(a) $\lambda = \qty{40}{cm}$: $ka = 0.314$, và $\omega = 2\omega_0\sin(0.157) = \qty{31}{rad/s}$. $\lambda = \qty{4.0}{cm} = 2a$: $ka = \pi$, và $\omega = 2\omega_0 = \qty{200}{rad/s}$, tức là tần số cắt. (b) $k = 2\pi/\qty{3.0}{cm}$ lớn hơn $\pi/a$. Sóng có $k' = 2\pi/a - k$ có $1/\lambda' = 1/a - 1/\lambda$, nên $\lambda' = \qty{6.0}{cm}$.
:::

::: answer chk:chn-three-start
(a) $q_n(0) = \frac24\sin(n\pi/4) \times \qty{1.0}{cm}$: \qty{0.35}{cm}, \qty{0.50}{cm} và \qty{0.35}{cm}. (b) Các phần năng lượng tỉ lệ với $\omega_n^2q_n(0)^2$, tức là \qty{7.3}{\%}, \qty{50}{\%} và \qty{42.7}{\%}. Mode 2 có phần lớn nhất.
:::

::: answer chk:chn-symmetry
(a) Cách bắt đầu là phản đối xứng, nên chỉ các mode chẵn 2, 4 và 6 tham gia. (b) $ka = 2\pi p/6$ với $p = -2$ đến 3: $0$, $\pm\pi/3$, $\pm2\pi/3$ và $\pi$. Có bốn tần số khác nhau: $0$, $\omega_0$, $1.732\,\omega_0$ và $2\omega_0$.
:::

## Bài tập

::: answer exr:chn-two-check
(a) và (b) $f_1 = \qty{1.59}{Hz}$ và $f_2 = \qty{2.76}{Hz}$.
:::

::: solution exr:chn-two-check
(a) $\omega_0 = \sqrt{\qty{20}{N/m}/\qty{0.20}{kg}} = \qty{10}{rad/s}$. Với $N = 2$, $\omega_1 = 2\omega_0\sin 30^\circ = \qty{10.0}{rad/s}$ và $\omega_2 = 2\omega_0\sin 60^\circ = \qty{17.3}{rad/s}$, nên $f_1 = \qty{1.59}{Hz}$ và $f_2 = \qty{2.76}{Hz}$. (b) Với $k = k_\mathrm{c} = \qty{20}{N/m}$, $\omega_1 = \sqrt{k/m} = \qty{10.0}{rad/s}$ và $\omega_2 = \sqrt{3k/m} = \qty{17.3}{rad/s}$. Hai phương pháp khớp nhau, vì $2\sin 60^\circ = \sqrt3$.
:::

::: answer exr:chn-tension
(a) \qty{48.7}{N}. (b) Không: $f_{10}/f_1 = 6.96$ với mọi lực căng.
:::

::: solution exr:chn-tension
(a) Mọi $\omega_n$ tỉ lệ với $\omega_0 = \sqrt{F_\mathrm{T}/(am)}$, tức là với $\sqrt{F_\mathrm{T}}$. Khi đó $F_\mathrm{T} = \qty{20}{N} \times (10.0/6.41)^2 = \qty{48.7}{N}$. (b) Tỉ số $f_{10}/f_1 = \sin(10\pi/22)/\sin(\pi/22) = 6.96$ chỉ chứa $N$. Lực căng nâng mọi mode lên theo cùng một thừa số.
:::

::: answer exr:chn-four
(b) $(0.951, 0.588, -0.588, -0.951)$, với trị riêng $1.382\,\kappa/m$. (c) $\omega_n/\omega_0 = 0.618$, 1.176, 1.618 và 1.902. Mode 3 là tỉ lệ vàng, và mode 1 là tỉ lệ vàng trừ 1.
:::

::: solution exr:chn-four
(a) $\mathsf{K} = \kappa$ nhân với ma trận có các hàng $(2, -1, 0, 0)$, $(-1, 2, -1, 0)$, $(0, -1, 2, -1)$ và $(0, 0, -1, 2)$. (b) $u_{2j} = \sin(2j\pi/5)$ cho $(0.951, 0.588, -0.588, -0.951)$. Khi đó $\mathsf{K}\mathbf{u}/\kappa = (1.314, 0.813, -0.813, -1.314)$, bằng $1.382\,\mathbf{u}$ ở mỗi hàng. Trị riêng của $\mathsf{K}/m$ là $1.382\,\kappa/m = 4\sin^2(\pi/5)\,\kappa/m$. (c) $2\sin(n\pi/10)$ cho 0,618; 1,176; 1,618 và 1,902. Với $(1 + \sqrt5)/2 = 1.618$, $2\sin 54^\circ$ là tỉ lệ vàng và $2\sin 18^\circ = 0.618$ là tỉ lệ vàng trừ 1.
:::

::: answer exr:chn-shape-read
(a) Mode 3. (b) $\omega/\omega_0 = 1.11$. (c) \qty{17.7}{Hz}.
:::

::: solution exr:chn-shape-read
(a) Các hạt đổi dấu hai lần dọc theo sợi dây, và chúng theo một đường sin có một sóng rưỡi giữa hai cột, nên $n = 3$. Các giá trị $\sin(3j\pi/8)$, tức 0,92; 0,71; $-0.38$; $-1$; $-0.38$; 0,71; 0,92, khớp với hình. (b) $\omega_3/\omega_0 = 2\sin(3\pi/16) = 1.11$. (c) $\kappa = \qty{5.0}{N}/\qty{0.10}{m} = \qty{50}{N/m}$ và $\omega_0 = \sqrt{\qty{50}{N/m}/\qty{0.0050}{kg}} = \qty{100}{rad/s}$, nên $\omega_3 = \qty{111}{rad/s}$ và $f_3 = \qty{17.7}{Hz}$.
:::

::: answer exr:chn-spectrum
(b) $\omega_0 = \qty{64.6}{rad/s}$. (c) $F_\mathrm{T} = \qty{4.0}{N}$.
:::

::: solution exr:chn-spectrum
(a) $nf_1$ sẽ là 4,6; 9,2; 13,8; 18,4; 23,0 và \qty{27.6}{Hz}. Từ mode 3 trở đi, các giá trị đo được thấp hơn nhiều, nhiều hơn sai số \qty{0.2}{Hz}: $f_6$ thấp hơn \qty{27}{\%}. (b) Theo @eq:chn-omega-n, $f_n = (\omega_0/\pi)\sin(n\pi/14)$ với $N = 6$. Các giá trị $\sin(n\pi/14)$ là 0,223; 0,434; 0,623; 0,782; 0,901 và 0,975. Đường thẳng tốt nhất đi qua gốc có hệ số góc $\sum f_ns_n/\sum s_n^2 = \qty{20.5}{Hz}$, trong đó $s_n$ là giá trị sin, và các điểm nằm cách nó không quá \qty{0.15}{Hz}. Vậy $\omega_0 = \pi \times \qty{20.5}{Hz} = \qty{64.6}{rad/s}$. (c) $\kappa = m\omega_0^2 = \qty{0.0080}{kg} \times (\qty{64.6}{rad/s})^2 = \qty{33.3}{N/m}$, và $F_\mathrm{T} = \kappa a = \qty{4.0}{N}$.
:::

::: answer exr:chn-metal
Khoảng \qty{5e12}{Hz}, cỡ $10^8$ lần tần số cao nhất mà bạn có thể nghe thấy.
:::

::: solution exr:chn-metal
Các sóng dài chuyển động với tốc độ $v = a\omega_0$ (@eq:chn-long-wave), nên $\omega_0 = v/a$ và $\omega_\mathrm{max} = 2v/a = 2 \times \qty{4e3}{m/s}/\qty{0.25e-9}{m} = \qty{3e13}{rad/s}$. Tức là $f_\mathrm{max} \approx \qty{5e12}{Hz}$. Tai nghe được đến khoảng \qty{20}{kHz}, nên tần số cắt cao hơn khoảng $2.5 \times 10^8$ lần. Mọi âm thanh mà ta nghe được đều là sóng dài đối với các nguyên tử.
:::

::: answer exr:chn-alias
(a) \qty{30}{cm}. (b) \qty{50}{rad/s}.
:::

::: solution exr:chn-alias
(a) $k = 2\pi/\qty{6.0}{cm}$ lớn hơn $\pi/a = 2\pi/\qty{10}{cm}$. Sóng có $k' = 2\pi/a - k$ cho cùng các độ dịch chuyển, và $1/\lambda' = 1/a - 1/\lambda = (20.0 - 16.7)\,\mathrm{m^{-1}}$, nên $\lambda' = \qty{30}{cm}$. (b) $k'a = 2\pi \times 5/30 = \pi/3$, nên $\omega = 2\omega_0\sin(\pi/6) = \omega_0 = \qty{50}{rad/s}$.
:::

::: answer exr:chn-evanescent
(a) $r = 0.533$. (b) Khoảng 8 vật: vật 7 vẫn còn \qty{1.2}{\%} biên độ của đầu, và vật 8 còn \qty{0.65}{\%}. (c) $r \to 1$, nên chuyển động lan ra càng lúc càng xa dọc theo chuỗi.
:::

::: hint exr:chn-evanescent
Thay $y_j = A(-r)^j\cos\omega t$ vào @eq:chn-chain như trong @sec:chn-dispersion, và giải $r^2 - (\omega^2/\omega_0^2 - 2)\,r + 1 = 0$. Biên độ của vật $n$ bằng $r^n$ lần biên độ của đầu. Với (c), tích của hai nghiệm bằng 1, và chúng gặp nhau tại $r = 1$ khi $\omega = 2\omega_0$.
:::

::: answer exr:chn-pendulum-row
(c) Từ \qty{0.705}{Hz} đến \qty{1.00}{Hz}. Các mode của mười con lắc nằm giữa \qty{0.712}{Hz} và \qty{0.997}{Hz}. Một cú lắc ở \qty{0.5}{Hz} không truyền đi: mỗi quả nặng dao động với biên độ chỉ bằng khoảng 0,27 lần biên độ của quả nặng trước.
:::

::: solution exr:chn-pendulum-row
(a) Với góc nhỏ, trọng lực kéo một quả nặng về với lực $-(mg/\ell)\,y_j$, như với các con lắc của @sec:cpl-equations, và các lò xo thêm vào $\kappa(y_{j+1} - 2y_j + y_{j-1})$. (b) Đặt $y_j = u_j\cos\omega t$ với $u_j = \sin j\theta$. Theo @der:chn-sine-modes, các lò xo cho $-4\kappa\sin^2(\theta/2)\,u_j$, nên $-m\omega^2 = -mg/\ell - 4\kappa\sin^2(\theta/2)$, và $\omega_n^2 = g/\ell + \omega_n'^2$. Hai đầu cố định $\theta = n\pi/11$ như trước. (c) $\sqrt{g/\ell} = \qty{4.43}{rad/s}$, tức \qty{0.705}{Hz}, và $\sqrt{g/\ell + 4\kappa/m} = \qty{6.29}{rad/s}$, tức \qty{1.00}{Hz}. Máy này cũng có một tần số cắt dưới. Dưới tần số đó, $y_j = Ar^j\cos\omega t$ cho $r + 1/r = 2 + (g/\ell - \omega^2)\,m/\kappa = 3.95$ tại \qty{0.5}{Hz}, nên $r = 0.27$, và chuyển động tắt dần dọc theo hàng với mọi quả nặng ở cùng một phía.
:::

::: answer exr:chn-struck
(a) $\dot q_n(0) = \frac25\sin(n\pi/5)\,v_0$: $0.235\,v_0$, $0.380\,v_0$, $0.380\,v_0$ và $0.235\,v_0$. (b) \qty{13.8}{\%}, \qty{36.2}{\%}, \qty{36.2}{\%} và \qty{13.8}{\%}. Các mode $n$ và $5 - n$ có phần bằng nhau.
:::

::: solution exr:chn-struck
(a) Các vận tốc ban đầu là $(v_0, 0, 0, 0)$, và tổng của @eq:chn-coefficients chỉ có một số hạng: $\dot q_n(0) = \frac25 u_{n1}v_0 = \frac25\sin(n\pi/5)\,v_0$. (b) Lúc bắt đầu mọi $q_n$ bằng không, nên theo @eq:chn-mode-energy $E_n = \frac54 m\dot q_n(0)^2$, tỉ lệ với $\sin^2(n\pi/5)$. Các giá trị này là 0,345; 0,905; 0,905 và 0,345, có tổng $(N + 1)/2 = 2.5$, nên các phần là \qty{13.8}{\%}, \qty{36.2}{\%}, \qty{36.2}{\%} và \qty{13.8}{\%}. Tổng các năng lượng là $\frac12 mv_0^2$. Các mode $n$ và $5 - n$ có phần bằng nhau vì $\sin(n\pi/5) = \sin((5 - n)\pi/5)$.
:::

::: answer exr:chn-energy-read
(a) Vật 2, 4 hoặc 6. (b) Vật 2 hoặc vật 6. Các phần năng lượng không phân biệt được hai vật này.
:::

::: solution exr:chn-energy-read
(a) Cách bắt đầu đặt $q_n(0) \propto u_{nj}$ vào mode $n$, trong đó $j$ là vật bị kéo lệch. Mode 4 có $u_{4j} = \sin(j\pi/2)$, bằng không với $j = 2$, 4 và 6. (b) Vật 4 là vật giữa, nên theo @eq:chn-mirror nó cũng sẽ để trống các mode phản đối xứng 2 và 6. Các mode này có năng lượng, nên vật đó là 2 hoặc 6. Các vật 2 và 6 là ảnh gương của nhau: theo @eq:chn-mirror, các $u_{nj}$ của chúng chỉ khác nhau về dấu, nên các phần năng lượng, tỉ lệ với $u_{nj}^2$, như nhau. Với vật 2, các phần năng lượng tỉ lệ với $\sin^2(n\pi/16)\sin^2(n\pi/4)$ là 1,0; 7,3; 7,7; 0; 17,3; 42,7 và \qty{24.0}{\%}, như trong hình.
:::

::: answer exr:chn-ring-four
(a) $ka = 0$, $\pm\pi/2$ và $\pi$, với $\omega = 0$, $\sqrt2\,\omega_0$ (hai mode) và $2\omega_0$.
:::

::: solution exr:chn-ring-four
(a) Một vòng bốn vật có $ka = 2\pi p/4$ với $p = -1$, 0, 1 và 2. @eq:chn-dispersion cho $\omega = 0$ với $p = 0$, $2\omega_0\sin(\pi/4) = \sqrt2\,\omega_0$ với $p = \pm1$, và $2\omega_0$ với $p = 2$. (b) $p = 0$: bốn mũi tên bằng nhau, nên cả vòng quay. $\sqrt2\,\omega_0$: hai dạng dừng, $(1, 0, -1, 0)$ và $(0, 1, 0, -1)$, hoặc hai sóng chạy quanh vòng. $2\omega_0$: $(1, -1, 1, -1)$, các vật kề nhau ngược chiều. (c) Trong dạng cuối, vật 1 có độ dịch chuyển $y$ và hai vật bên cạnh có $-y$. Mỗi lò xo của nó giãn một đoạn $2y$, nên lực là $-4\kappa y$, và $\omega^2 = 4\kappa/m$.
:::

::: answer exr:chn-building
(b) $\omega_n = 2\omega_0\sin\dfrac{(2n - 1)\pi}{2(2N + 1)}$. (c) $f_1 = \qty{1.06}{Hz}$, gần với quy tắc, \qty{1}{Hz}.
:::

::: hint exr:chn-building
Tầng trên cùng chỉ có một lò xo bên dưới, nên $m\ddot y_N = -\kappa(y_N - y_{N-1})$. So sánh nó với @eq:chn-chain với $j = N$. Với $u_j = \sin j\theta$, điều kiện $u_{N+1} = u_N$ đòi hỏi $\sin(N + 1)\theta = \sin N\theta$, điều này đúng khi $(N + 1)\theta = \pi - N\theta$. Với (c), $\omega_0 = \sqrt{\kappa/m} = \qty{44.7}{rad/s}$ và $N = 10$.
:::
