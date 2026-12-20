---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/solutions.md
source_hash: "905da10f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vec-ready
1. Cạnh thứ ba là $\sqrt{6^2 + 8^2} = 10$. Góc nhỏ hơn đối diện với cạnh 6: $\arctan(6/8) = 36{,}9^\circ$.
2. $\sin 30^\circ = \tfrac12$, $\cos 60^\circ = \tfrac12$, $\cos 90^\circ = 0$ và $\cos 180^\circ = -1$.
3. $W = Fd = (\qty{20}{N})(\qty{3.0}{m}) = \qty{60}{J}$.
4. $\tau = rF = (\qty{0.80}{m})(\qty{15}{N}) = \qty{12}{N m}$.
5. Không có số nào trên trục số có bình phương âm, nên không số nào như vậy có thể là $x$. @sec:vec-complex thêm số $i$ với $i^2 = -1$, và khi đó $x = 2i$ và $x = -2i$.
:::

::: answer chk:vec-adding
1. Các chặng là $(3{,}0,\ 0)$ và $(4{,}0\cos 60^\circ,\ 4{,}0\sin 60^\circ) = (2{,}0,\ 3{,}46)$ tính bằng kilômét. Tổng là $(5{,}0,\ 3{,}46)\ \mathrm{km}$, có độ dài $\sqrt{25 + 12} = \qty{6.08}{km}$, theo hướng đông lệch bắc $\arctan(3{,}46/5{,}0) = 34{,}7^\circ$.
2. Tổng của hai lực bằng nhau hợp với nhau góc $\theta$ có độ lớn $2F\cos(\theta/2)$ (@exr:vec-predict-check). Với \qty{5.0}{N}, $\cos(\theta/2) = \tfrac12$ và $\theta = 120^\circ$. Với \qty{7.07}{N}, $\cos(\theta/2) = 0{,}707$ và $\theta = 90^\circ$.
3. Cả hai thành phần đều âm, nên vectơ nằm trong góc phần tư thứ ba của mặt phẳng. Góc là $53{,}1^\circ + 180^\circ = 233{,}1^\circ$ tính từ trục $+x$, hay $-126{,}9^\circ$. Hàm $\operatorname{atan2}(-4, -3)$ cho $-126{,}9^\circ$.
:::

::: answer chk:vec-dot-product
1. $\mathbf{a} \cdot \mathbf{b} = 2 + 2 - 4 = 0$, nên góc là $90^\circ$. Cả hai vectơ đều có độ dài 3.
2. Trọng lực hướng xuống, và độ dịch chuyển hướng xuống dọc theo mặt dốc, hợp với phương thẳng đứng góc $70^\circ$. Vậy $W = (\qty{200}{N})(\qty{4.0}{m})\cos 70^\circ = \qty{274}{J}$. Cùng con số đó nhận được từ trọng lượng nhân với độ giảm độ cao, $(\qty{4.0}{m})\sin 20^\circ = \qty{1.37}{m}$.
3. Độ dài là $\sqrt{6{,}94^2 + 6{,}94^2}\ \mathrm{m/s^2}$, tức là $g$, như phải thế với một điện thoại đứng yên. Số đọc là $(0,\ g\cos\theta,\ g\sin\theta)$ với $\cos\theta = \sin\theta$, nên màn hình hợp với phương thẳng đứng góc $45^\circ$.
:::

::: answer chk:vec-cross-product
1. Theo @eq:vec-cross-components, $\mathbf{a} \times \mathbf{b} = (0,\ 0,\ 1 \cdot 1 - 2 \cdot 3) = (0,\ 0,\ -5)$. Nó hướng theo $-z$, nên phép quay ngắn từ $\mathbf{a}$ đến $\mathbf{b}$ là theo chiều kim đồng hồ, khi nhìn từ $+z$. Các góc xác nhận điều đó: $\mathbf{a}$ ở $63{,}4^\circ$ và $\mathbf{b}$ ở $18{,}4^\circ$.
2. Với $\mathbf{a} = (2,\ 0,\ 0)$ và $\mathbf{b} = (0,\ 3,\ 1)$, $\mathbf{a} \times \mathbf{b} = (0,\ -2,\ 6)$, có độ dài $\sqrt{40} = 6{,}32$. Tam giác là một nửa hình bình hành: diện tích của nó là \qty{3.16}{m^2}.
3. $\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F} = (0,\ 0 \cdot 0 - 0{,}50 \cdot (-20),\ 0) = (0,\ 10,\ 0)\ \mathrm{N\,m}$. Mômen lực \qty{10}{N m} hướng theo $+y$: nó làm vật quay quanh trục $y$, từ $+z$ về phía $+x$.
:::

::: answer chk:vec-three-dimensions
1. $a = \sqrt{4 + 1 + 4} = 3$, nên các côsin chỉ phương là $\tfrac23$, $-\tfrac13$ và $\tfrac23$. Tổng các bình phương của chúng là $\tfrac49 + \tfrac19 + \tfrac49 = 1$.
2. Có. Tích hỗn tạp là $(7,\ 8,\ 9) \cdot \bigl((1,\ 2,\ 3) \times (4,\ 5,\ 6)\bigr) = (7,\ 8,\ 9) \cdot (-3,\ 6,\ -3) = -21 + 48 - 27 = 0$, nên hình hộp không có thể tích. Vectơ thứ ba là $2(4,\ 5,\ 6) - (1,\ 2,\ 3)$.
3. $v = \omega R\cos\lambda = (\qty{464.6}{m/s})\cos 60^\circ = \qty{232}{m/s}$, về phía đông, dọc theo vòng vĩ tuyến.
:::

::: answer chk:vec-complex
1. $(2 - i)(1 + 3i) = 2 + 6i - i - 3i^2 = 5 + 5i$. Với thương, nhân cả tử và mẫu với $1 - 3i$: $(2 - i)(1 - 3i)/10 = (-1 - 7i)/10 = -0{,}1 - 0{,}7i$.
2. $\lvert -1 - i \rvert = \sqrt{2}$, và điểm này nằm trong góc phần tư thứ ba, ở $225^\circ$. Vậy $-1 - i = \sqrt{2}\,e^{5\pi i/4} = \sqrt{2}\,e^{-3\pi i/4}$.
3. $e^{2\pi i/3} = -\tfrac12 + i\tfrac{\sqrt{3}}{2}$. Lập phương của nó là $e^{2\pi i} = 1$: ba phép quay $120^\circ$ tạo thành một vòng đầy đủ.
:::

::: answer chk:vec-oscillations
1. $2\cos\omega t$ có $\tilde{x} = 2$. Vì $\operatorname{Re}(ie^{i\omega t}) = -\sin\omega t$, nên $-3\sin\omega t$ có $\tilde{x} = 3i$. $\cos(\omega t + \pi/4)$ có $\tilde{x} = e^{i\pi/4}$.
2. Các biên độ phức là $1$ và $i$, và tổng của chúng là $1 + i = \sqrt{2}\,e^{i\pi/4}$. Vậy $\cos\omega t - \sin\omega t = \sqrt{2}\cos(\omega t + \pi/4)$.
3. Một đạo hàm theo thời gian nhân biên độ phức với $i\omega$, nên vận tốc có $i\omega\tilde{x} = i(\qty{10}{rad/s})(\qty{2.0}{cm}) = (\qty{0.20}{m/s})\,i$. Tốc độ lớn nhất là độ dài của nó, \qty{0.20}{m/s}, và vận tốc đi trước vị trí một phần tư chu kì.
:::

## Bài tập

::: answer exr:vec-predict-check
(b) \qty{60}{N}, \qty{42.4}{N}, \qty{30}{N} và không.
:::

::: solution exr:vec-predict-check
(a) Đặt lực kéo thứ nhất theo $x$ và lực kéo thứ hai ở góc $\theta$. Tổng là $F(1 + \cos\theta,\ \sin\theta)$, và bình phương độ dài của nó là $F^2(1 + 2\cos\theta + \cos^2\theta + \sin^2\theta) = 2F^2(1 + \cos\theta)$. Với $1 + \cos\theta = 2\cos^2(\theta/2)$, độ dài là $2F\cos(\theta/2)$ với $\theta$ từ $0^\circ$ đến $180^\circ$. (b) Với $F = \qty{30}{N}$: \qty{60}{N} ở $0^\circ$, $60\cos 45^\circ = \qty{42.4}{N}$ ở $90^\circ$, $60\cos 60^\circ = \qty{30}{N}$ ở $120^\circ$ và bằng không ở $180^\circ$. Ở $120^\circ$ tổng có độ lớn bằng mỗi lực kéo, điều mà phần lớn các dự đoán bỏ sót.
:::

::: answer exr:vec-hiker
\qty{1.21}{km} theo hướng đông lệch bắc $24{,}5^\circ$.
:::

::: solution exr:vec-hiker
Chọn $x$ hướng về phía đông và $y$ hướng về phía bắc, tính bằng kilômét. Các chặng là $(0,\ 2{,}0)$, $(3{,}0\cos 30^\circ,\ -3{,}0\sin 30^\circ) = (2{,}60,\ -1{,}50)$ và $(-1{,}5,\ 0)$. Tổng là $(1{,}10,\ 0{,}50)\ \mathrm{km}$, có độ dài $\sqrt{1{,}10^2 + 0{,}50^2} = \qty{1.21}{km}$, theo hướng đông lệch bắc $\arctan(0{,}50/1{,}10) = 24{,}5^\circ$. Trên một hình vẽ với tỉ lệ \qty{1}{cm} cho \qty{0.5}{km}, đoạn thẳng từ điểm xuất phát đến điểm cuối dài khoảng \qty{2.4}{cm}.
:::

::: answer exr:vec-sign
$T_1 = \qty{87.8}{N}$ trong sợi cáp ở $30^\circ$ và $T_2 = \qty{107.6}{N}$ trong sợi cáp ở $45^\circ$. Sợi cáp dốc hơn chịu lực lớn hơn.
:::

::: solution exr:vec-sign
Chọn $x$ hướng sang phải và $y$ hướng lên. Sợi cáp ở $30^\circ$ kéo với $T_1(-\cos 30^\circ,\ \sin 30^\circ)$, sợi cáp ở $45^\circ$ với $T_2(\cos 45^\circ,\ \sin 45^\circ)$, và trọng lực là $(0,\ -120)\ \mathrm{N}$. Theo @eq:vec-equilibrium, các thành phần $x$ cho $T_1\cos 30^\circ = T_2\cos 45^\circ$, nên $T_2 = 1{,}225\,T_1$. Các thành phần $y$ cho $T_1\sin 30^\circ + T_2\sin 45^\circ = \qty{120}{N}$, nên $T_1(0{,}500 + 0{,}866) = \qty{120}{N}$ và $T_1 = \qty{87.8}{N}$, $T_2 = \qty{107.6}{N}$. Hai phần nằm ngang phải triệt tiêu nhau. Sợi cáp dốc hơn có côsin nhỏ hơn, nên nó cần lực căng lớn hơn cho cùng một phần nằm ngang. Cả hai lực căng đều nhỏ hơn trọng lượng, vì cả hai sợi cáp đều dốc. Khi các sợi cáp trở nên nằm ngang, các lực căng tăng lên không giới hạn.
:::

::: answer exr:vec-plane-wind
(a) Hướng bắc lệch tây $13{,}9^\circ$. (b) \qty{242.7}{km/h} và \qty{2.06}{h}.
:::

::: solution exr:vec-plane-wind
Gió từ phía tây thổi về phía đông, $\mathbf{u} = (60,\ 0)\ \mathrm{km/h}$, với $x$ hướng về phía đông và $y$ hướng về phía bắc. Máy bay hướng mũi lệch về phía tây so với hướng bắc một góc $\beta$, nên vận tốc của nó so với không khí là $250(-\sin\beta,\ \cos\beta)$. Theo @eq:vec-relative-velocity, thành phần $x$ so với mặt đất là $60 - 250\sin\beta$, và nó phải bằng không: $\sin\beta = 0{,}24$ và $\beta = 13{,}9^\circ$. Tốc độ so với mặt đất là $250\cos\beta = \qty{242.7}{km/h}$, và \qty{500}{km} mất $500/242{,}7 = \qty{2.06}{h}$. Gió làm chuyến bay này lâu thêm khoảng 4 phút.
:::

::: answer exr:vec-slope-push
$P = \qty{71.4}{N}$ và $N = \qty{208.8}{N}$.
:::

::: solution exr:vec-slope-push
Chọn $x$ hướng xuống dọc theo mặt dốc và $y$ hướng ra khỏi mặt dốc, như trong @eq:vec-slope, với $\alpha = 20^\circ$ và $mg = \qty{196.2}{N}$. (a) Trọng lực là $(mg\sin\alpha,\ -mg\cos\alpha) = (67{,}1,\ -184{,}4)\ \mathrm{N}$. Lực đẩy nằm ngang hướng vào sườn dốc, nên nó có các thành phần $(-P\cos\alpha,\ -P\sin\alpha)$. Phản lực pháp tuyến là $(0,\ N)$. (b) Các thành phần $x$ cho $P\cos\alpha = mg\sin\alpha$, nên $P = mg\tan\alpha = \qty{71.4}{N}$. Các thành phần $y$ cho $N = mg\cos\alpha + P\sin\alpha = 184{,}4 + 24{,}4 = \qty{208.8}{N}$. Lực đẩy ép cái hộp vào mặt dốc, nên phản lực pháp tuyến lớn hơn $mg\cos\alpha$.
:::

::: answer exr:vec-work-components
$W = \qty{12}{J}$, ở góc $45{,}6^\circ$.
:::

::: solution exr:vec-work-components
Theo @eq:vec-dot-components, $W = \mathbf{F} \cdot \mathbf{d} = 4 \cdot 3 + (-2) \cdot 1 + 1 \cdot 2 = \qty{12}{J}$. Các độ dài là $F = \sqrt{21} = \qty{4.58}{N}$ và $d = \sqrt{14} = \qty{3.74}{m}$, nên $\cos\theta = 12/(4{,}58 \times 3{,}74) = 0{,}700$ và $\theta = 45{,}6^\circ$.
:::

::: answer exr:vec-cube-angles
(a) $54{,}7^\circ$. (b) $70{,}5^\circ$, hay góc bù của nó $109{,}5^\circ$. (c) $35{,}3^\circ$.
:::

::: solution exr:vec-cube-angles
Chọn một hình lập phương có cạnh 1 với một đỉnh ở gốc tọa độ. (a) Đường chéo $(1,\ 1,\ 1)$ và cạnh $(1,\ 0,\ 0)$ cho $\cos\theta = 1/\sqrt{3}$, nên $\theta = 54{,}7^\circ$. (b) Một đường chéo thứ hai đi từ $(1,\ 0,\ 0)$ đến $(0,\ 1,\ 1)$, theo $(-1,\ 1,\ 1)$. Tích vô hướng với $(1,\ 1,\ 1)$ bằng 1, nên $\cos\theta = 1/3$ và $\theta = 70{,}5^\circ$. Hai đường thẳng cũng tạo thành góc bù, $109{,}5^\circ$: góc giữa các liên kết của metan trong @ex:vec-methane. (c) Đường chéo mặt $(1,\ 1,\ 0)$ cho $\cos\theta = 2/(\sqrt{3}\sqrt{2}) = 0{,}816$ và $\theta = 35{,}3^\circ$.
:::

::: answer exr:vec-door
(a) \qty{27.0}{N m} và \qty{13.5}{N m}. (b) \qty{23.4}{N m}. (c) \qty{0.667}{m}. Mỗi mômen lực hướng dọc theo đường bản lề, hướng lên ra khỏi trang giấy.
:::

::: solution exr:vec-door
Chọn $x$ dọc theo cánh cửa tính từ bản lề và $y$ theo hướng của các lực đẩy, để $z$ hướng lên ra khỏi trang giấy. (a) Tại mép tự do, $\tau = rF = (\qty{0.90}{m})(\qty{30}{N}) = \qty{27.0}{N m}$; tại giữa cửa, $(\qty{0.45}{m})(\qty{30}{N}) = \qty{13.5}{N m}$. (b) Ở góc $60^\circ$ so với cánh cửa, chỉ phần $F\sin 60^\circ$ làm nó quay: $\tau = (\qty{27.0}{N m})(0{,}866) = \qty{23.4}{N m}$. (c) Mômen lực lớn nhất với một lực đẩy vuông góc, nên khoảng cách ngắn nhất là $r = \tau/F = \qty{0.667}{m}$ tính từ bản lề. Trong mỗi trường hợp $\mathbf{r} \times \mathbf{F}$ hướng theo $+z$, và cánh cửa quay ngược chiều kim đồng hồ, khi nhìn từ trên xuống.
:::

::: answer exr:vec-cross-check
(a) $(2,\ -7,\ -3)$. (b) $\sqrt{62}/2 = 3{,}94$. (c) $(-2,\ 7,\ 3)$.
:::

::: solution exr:vec-cross-check
(a) Theo @eq:vec-cross-components, $\mathbf{a} \times \mathbf{b} = (1 \cdot 3 - (-1)(-1),\ (-1) \cdot 1 - 2 \cdot 3,\ 2 \cdot (-1) - 1 \cdot 1) = (2,\ -7,\ -3)$. Các tích vô hướng là $(2,\ -7,\ -3) \cdot (2,\ 1,\ -1) = 4 - 7 + 3 = 0$ và $(2,\ -7,\ -3) \cdot (1,\ -1,\ 3) = 2 + 7 - 9 = 0$. (b) $\lvert \mathbf{a} \times \mathbf{b} \rvert = \sqrt{4 + 49 + 9} = \sqrt{62} = 7{,}87$ là diện tích của hình bình hành, nên tam giác có diện tích $3{,}94$. (c) $\mathbf{b} \times \mathbf{a} = -\mathbf{a} \times \mathbf{b} = (-2,\ 7,\ 3)$.
:::

::: answer exr:vec-lagrange
(c) $\lvert \mathbf{a} \times \mathbf{b} \rvert = \sqrt{108} = 10{,}4$, và góc là $60^\circ$.
:::

::: solution exr:vec-lagrange
(a) $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 + (\mathbf{a} \cdot \mathbf{b})^2 = a^2b^2\sin^2\theta + a^2b^2\cos^2\theta = a^2b^2$. (b) Trong @exr:vec-cross-check, $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 = 62$, $\mathbf{a} \cdot \mathbf{b} = 2 - 1 - 3 = -2$, $a^2 = 6$ và $b^2 = 11$. Khi đó $62 + 4 = 66 = 6 \times 11$. (c) $\lvert \mathbf{a} \times \mathbf{b} \rvert^2 = 144 - 36 = 108$, nên $\lvert \mathbf{a} \times \mathbf{b} \rvert = 10{,}4$. Góc có $\cos\theta = 6/12 = \tfrac12$, nên $\theta = 60^\circ$, và $12\sin 60^\circ = 10{,}4$ khớp.
:::

::: answer exr:vec-copper-cell
(a) $V = a^3/4 = \qty{1.1810e-29}{m^3}$. (b) $\rho = \qty{8934}{kg/m^3}$, nhỏ hơn giá trị đo được 0,3 phần trăm.
:::

::: solution exr:vec-copper-cell
(a) $\mathbf{e}_2 \times \mathbf{e}_3 = \tfrac{a^2}{4}(0 \cdot 0 - 1 \cdot 1,\ 1 \cdot 1 - 1 \cdot 0,\ 1 \cdot 1 - 0 \cdot 1) = \tfrac{a^2}{4}(-1,\ 1,\ 1)$. Khi đó $\mathbf{e}_1 \cdot (\mathbf{e}_2 \times \mathbf{e}_3) = \tfrac{a^3}{8}(0 + 1 + 1) = a^3/4$. Với $a = \qty{0.3615e-9}{m}$, $V = \qty{1.1810e-29}{m^3}$. Một hình lập phương chứa bốn nguyên tử, một từ tám đỉnh của nó và ba từ sáu mặt của nó, nên một phần tư hình lập phương cho một nguyên tử là khớp. (b) $\rho = m/V = (\qty{1.0552e-25}{kg})/(\qty{1.1810e-29}{m^3}) = \qty{8934}{kg/m^3}$. Khối lượng riêng đo được lớn hơn 0,3 phần trăm. Cạnh mạng được đo ở nhiệt độ phòng bằng tia X, và một tinh thể thật có một số vị trí trống và tạp chất, nên sự phù hợp đến vài phần nghìn là điều ta có thể chờ đợi.
:::

::: answer exr:vec-complex-sums
(a) $4 + 2i$, $11 - 2i$ và $-1 + 2i$. (b) $5$ ở $53{,}1^\circ$, $\sqrt{5}$ ở $-63{,}4^\circ$, $\sqrt{125}$ ở $-10{,}3^\circ$. (c) $2e^{i\pi/3}$, và lũy thừa bậc sáu là 64.
:::

::: solution exr:vec-complex-sums
(a) $z_1 + z_2 = 4 + 2i$. $z_1 z_2 = 3 - 6i + 4i - 8i^2 = 11 - 2i$. $z_1/z_2 = (3 + 4i)(1 + 2i)/5 = (3 + 6i + 4i - 8)/5 = -1 + 2i$. (b) $\lvert z_1 \rvert = 5$ và $\arg z_1 = \arctan(4/3) = 53{,}1^\circ$. $\lvert z_2 \rvert = \sqrt{5} = 2{,}24$ và $\arg z_2 = \arctan(-2) = -63{,}4^\circ$. $\lvert z_1 z_2 \rvert = \sqrt{121 + 4} = 11{,}18 = 5 \times 2{,}24$, và $\arg(z_1 z_2) = \arctan(-2/11) = -10{,}3^\circ = 53{,}1^\circ - 63{,}4^\circ$. (c) $\lvert 1 + i\sqrt{3} \rvert = 2$ và acgumen là $\arctan\sqrt{3} = 60^\circ$, nên $1 + i\sqrt{3} = 2e^{i\pi/3}$. Theo @eq:vec-product, lũy thừa bậc sáu là $2^6 e^{2\pi i} = 64$. Sáu phép nhân bằng tay cho cùng kết quả, nhưng tốn công hơn.
:::

::: answer exr:vec-speakers
\qty{0.346}{Pa}, \qty{0.200}{Pa} và không. Biên độ bằng biên độ của một loa khi $\delta = 120^\circ$.
:::

::: solution exr:vec-speakers
Các biên độ phức là $p_0$ và $p_0 e^{-i\delta}$, với $p_0 = \qty{0.20}{Pa}$. Hai mũi tên có độ dài bằng nhau hợp với nhau góc $\delta$ cộng lại thành một mũi tên có độ dài $2p_0\cos(\delta/2)$, như trong @exr:vec-predict-check. Điều này cho $(\qty{0.40}{Pa})\cos 30^\circ = \qty{0.346}{Pa}$ với $60^\circ$, $(\qty{0.40}{Pa})\cos 60^\circ = \qty{0.200}{Pa}$ với $120^\circ$ và bằng không với $180^\circ$. Hai mũi tên và tổng của chúng tạo thành một tam giác đều khi $\delta = 120^\circ$, và lại như vậy với $240^\circ$.
:::

::: answer exr:vec-lab-calibrate
(a) $s_z = 1{,}0041$ và $b_z = \qty{0.08}{m/s^2}$. (b) $b_y = \qty{-0.05}{m/s^2}$ và $s_y = 0{,}998$. (c) $29{,}86^\circ$ trước và $30{,}50^\circ$ sau khi hiệu chỉnh.
:::

::: solution exr:vec-lab-calibrate
(a) Khi màn hình hướng lên, $a_z$ thật là $+g$; khi màn hình úp xuống, nó là $-g$. Vậy $9{,}93 = s_z g + b_z$ và $-9{,}77 = -s_z g + b_z$, tính bằng mét trên giây bình phương. Một nửa tổng cho $b_z = 0{,}08$, và một nửa hiệu cho $s_z g = 9{,}85$, nên $s_z = 9{,}85/g = 1{,}0041$. (b) Ở P1 và P2, $a_y$ thật bằng không, và cả hai đều đọc $-0{,}05$, nên $b_y = -0{,}05$. Ở P3, $a_y$ thật là $g$, nên $s_y = (9{,}74 + 0{,}05)/g = 0{,}998$. Theo cùng cách, P1 và P3 cho $b_x = 0{,}03$. (c) Số đọc thô của P4 cho $\tan\alpha = 4{,}92/8{,}57$ và $\alpha = 29{,}86^\circ$. Các thành phần đã hiệu chỉnh là $a_y = (4{,}92 + 0{,}05)/0{,}998 = 4{,}98$ và $a_z = (8{,}57 - 0{,}08)/1{,}0041 = 8{,}46$, và chúng cho $\alpha = 30{,}50^\circ$. Phép hiệu chỉnh dời góc đi $0{,}6^\circ$, đến đúng số đọc của thước đo góc. Hai độ lệch đóng góp khoảng $0{,}25^\circ$ mỗi cái, và hai hệ số tỉ lệ đóng góp phần còn lại.
:::

::: answer exr:vec-de-moivre
$\cos 3\theta = 4\cos^3\theta - 3\cos\theta$ và $\sin 3\theta = 3\sin\theta - 4\sin^3\theta$.
:::

::: solution exr:vec-de-moivre
(a) Viết $c = \cos\theta$ và $s = \sin\theta$. Khi đó $(c + is)^3 = c^3 + 3ic^2 s - 3cs^2 - is^3$, và $e^{3i\theta} = \cos 3\theta + i\sin 3\theta$. Các phần thực cho $\cos 3\theta = c^3 - 3cs^2 = c^3 - 3c(1 - c^2) = 4c^3 - 3c$. Các phần ảo cho $\sin 3\theta = 3c^2 s - s^3 = 3(1 - s^2)s - s^3 = 3s - 4s^3$. (b) Tại $60^\circ$, $c = \tfrac12$ và $s = \tfrac{\sqrt{3}}{2}$. Khi đó $4c^3 - 3c = \tfrac12 - \tfrac32 = -1 = \cos 180^\circ$, và $3s - 4s^3 = \tfrac{3\sqrt{3}}{2} - \tfrac{3\sqrt{3}}{2} = 0 = \sin 180^\circ$.
:::

::: answer exr:vec-go-forces
(a) \qty{36.1}{N} ở $226{,}1^\circ$. (b) Bằng không, đến khoảng $10^{-16}$ của \qty{1}{N}. (c) \qty{11.17}{N} ở $16{,}9^\circ$.
:::

::: solution exr:vec-go-forces
Gói `examples/F3/holdforce` làm cả ba phần, và các phép kiểm thử của nó kiểm tra các đáp số dưới đây. Hàm `Hold(f, deg)` của nó nhận độ lớn và góc của các lực kéo và trả về độ lớn và góc của lực giữ. Thân hàm là đoạn mã dưới đây; `Star(n)` tạo ra $n$ lực kéo của (b).

```go file=examples/F3/holdforce/holdforce.go region=hold
var x, y float64
for k := range f {
    t := deg[k] * math.Pi / 180
    x += f[k] * math.Cos(t)
    y += f[k] * math.Sin(t)
}
a := math.Atan2(-y, -x) * 180 / math.Pi
if a < 0 {
    a += 360
}
return math.Hypot(x, y), a
```

(a) `Hold` cho \qty{36.06}{N} ở $226{,}1^\circ$, như trong @ex:vec-third-rope. (b) $N$ mũi tên có độ dài bằng nhau ở các góc cách đều khép lại thành một đa giác $N$ cạnh, nên tổng bằng không, và không cần lực giữ nào. Hàm cho các độ lớn cỡ $10^{-16}$, sai số làm tròn của các số có 16 chữ số. Góc mà nó cho không có ý nghĩa. (c) Tổng các lực kéo là $(-10{,}69,\ -3{,}25)\ \mathrm{N}$, nên lực giữ là $(10{,}69,\ 3{,}25)\ \mathrm{N}$: \qty{11.17}{N} ở $16{,}9^\circ$. Một hình vẽ với tỉ lệ \qty{1}{cm} cho \qty{5}{N} khép bốn mũi tên bằng một mũi tên dài khoảng \qty{2.2}{cm}.
:::

::: answer exr:vec-three-phase
(a) $V_0$, $V_0 e^{-2\pi i/3}$ và $V_0 e^{-4\pi i/3}$. (c) $\sqrt{3}\,V_0 = \qty{563}{V}$, và \qty{398}{V} sau khi chia cho $\sqrt{2}$.
:::

::: solution exr:vec-three-phase
(a) Mỗi pha trễ một phần ba chu kì, $2\pi/3$, so với pha trước nó, nên các biên độ phức là $V_0$, $V_0 e^{-2\pi i/3}$ và $V_0 e^{-4\pi i/3}$. (b) Ba mũi tên có độ dài bằng nhau và hợp với nhau các góc $120^\circ$. Nối đuôi nhau, chúng tạo thành một tam giác đều, khép kín, nên tổng của chúng bằng không. Khi đó theo @eq:vec-add-oscillations, tổng của ba điện áp bằng không tại mọi thời điểm. (c) $1 - e^{-2\pi i/3} = 1 + \tfrac12 + i\tfrac{\sqrt{3}}{2}$, có độ dài $\sqrt{9/4 + 3/4} = \sqrt{3}$. Vậy điện áp giữa hai dây pha có biên độ $\sqrt{3} \times \qty{325}{V} = \qty{563}{V}$, và $563/\sqrt{2} = \qty{398}{V}$. Một pha riêng lẻ cho $325/\sqrt{2} = \qty{230}{V}$. Nhãn của hai loại ổ cắm ghi \qty{230}{V} và \qty{400}{V}.
:::

::: answer exr:vec-earth-area
(a) \qty{1.9246e20}{m^2}. (b) \qty{7.0297e22}{m^2}. (c) $\pi ab = \qty{7.0298e22}{m^2}$; hai giá trị khớp nhau đến 1 phần $10^5$.
:::

::: solution exr:vec-earth-area
Trong một khoảng thời gian ngắn $\mathrm{d}t$, đường nối từ Mặt Trời quét một tam giác mỏng có các cạnh $\mathbf{r}$ và $\mathbf{v}\,\mathrm{d}t$. Diện tích của nó bằng một nửa độ dài của $\mathbf{r} \times \mathbf{v}\,\mathrm{d}t$, nên tốc độ quét là $h/2$. (a) Trong một ngày, $\tfrac12(\qty{4.4551e15}{m^2/s})(\qty{86400}{s}) = \qty{1.9246e20}{m^2}$. (b) Trong một năm, gấp $365{,}256$ lần: \qty{7.0297e22}{m^2}. (c) $b = a\sqrt{1 - 0{,}0167^2} = \qty{1.49577e11}{m}$, và $\pi ab = \qty{7.0298e22}{m^2}$. Hiệu số nhỏ hơn sai số làm tròn của $h$. Hằng số $h$ là định luật thứ hai của Kepler, và diện tích của một quỹ đạo xác định độ dài của năm.
:::

::: answer exr:vec-slow-boat
(c) Độ trôi nhỏ nhất là \qty{139}{m}, và việc sang sông mất \qty{92}{s}. Khi hướng mũi thẳng sang bờ bên kia, thuyền trôi \qty{160}{m} trong \qty{80}{s}.
:::

::: hint exr:vec-slow-boat
Ngọn của $\mathbf{u} + \mathbf{v}$ chạy trên một đường tròn khi $\mathbf{v}$ quay. Đường đi có độ trôi nhỏ nhất là đường thẳng dốc nhất từ điểm xuất phát đến một điểm của đường tròn này. Đường thẳng đó tiếp xúc với đường tròn.
:::

::: solution exr:vec-slow-boat
(a) Theo @eq:vec-relative-velocity, vận tốc so với lòng sông là $\mathbf{u} + \mathbf{v}$. Vẽ $\mathbf{u}$ từ điểm xuất phát. Thuyền có thể hướng mũi theo bất kì hướng nào, nên $\mathbf{v}$ có thể là bất kì mũi tên độ dài $v$ nào xuất phát từ ngọn của $\mathbf{u}$, và ngọn của nó nằm trên đường tròn bán kính $v$ quanh ngọn của $\mathbf{u}$. (b) Thuyền chuyển động theo $\mathbf{u} + \mathbf{v}$, và nó trôi ít nhất khi mũi tên này dốc nhất, hợp với bờ góc $\phi$ lớn nhất. Đường tròn nằm trong góc giữa hai đường thẳng từ điểm xuất phát tiếp xúc với nó. Một đường thẳng tiếp xúc với một đường tròn thì vuông góc với bán kính tại điểm đó, nên tam giác có các cạnh $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{u} + \mathbf{v}$ có góc vuông giữa $\mathbf{v}$ và $\mathbf{u} + \mathbf{v}$. Khi đó $\sin\phi = v/u$, và thuyền hướng mũi vuông góc với đường đi của nó. (c) $\sin\phi = \tfrac12$, nên $\phi = 30^\circ$. Tốc độ dọc theo đường đi là $\sqrt{u^2 - v^2} = \qty{1.732}{m/s}$, và đường đi dài $w/\sin\phi = \qty{160}{m}$. Việc sang sông mất $160/1{,}732 = \qty{92.4}{s}$, và độ trôi là $w/\tan\phi = \qty{138.6}{m}$. Khi hướng mũi thẳng sang bờ bên kia, thuyền sang sông trong $w/v = \qty{80}{s}$ và trôi $u \times \qty{80}{s} = \qty{160}{m}$. Đường đi tốt nhất tốn thêm \qty{12}{s} và giảm được \qty{21}{m} độ trôi.
:::

::: answer exr:vec-hanoi-latitude
Ở vĩ độ từ $20^\circ$ đến $50^\circ$, mặt đất dịch chuyển khoảng 300 đến \qty{440}{m} trong một giây. Quỹ đạo đưa Trái Đất đi khoảng \qty{30}{km} trong một giây, xa hơn khoảng 70 lần.
:::

::: solution exr:vec-hanoi-latitude
<!-- phb:allow U008 the radius of the orbit of the Earth, not the constant au -->
Theo @eq:vec-omega-cross-r, mặt đất chuyển động với tốc độ $\omega R\cos\lambda = (\qty{465}{m/s})\cos\lambda$: \qty{434}{m/s} ở Hà Nội, $\lambda = 21^\circ$, và \qty{300}{m/s} ở $50^\circ$. Quỹ đạo có bán kính $r = \qty{1.50e11}{m}$ và chu kì một năm, \qty{3.16e7}{s}, nên Trái Đất chuyển động với tốc độ $2\pi r/(\qty{3.16e7}{s}) \approx \qty{30}{km/s}$. Ở Hà Nội tỉ số là $29{,}8/0{,}434 \approx 69$. Một vật cảm thấy sự thay đổi của vận tốc, chứ không cảm thấy chính vận tốc. Cả hai vận tốc đều đổi hướng chậm: các gia tốc là $\omega^2 R\cos\lambda \approx \qty{0.03}{m/s^2}$ với sự quay và $v^2/r \approx \qty{0.006}{m/s^2}$ với quỹ đạo. Mặt Trời cũng hút bạn như hút Trái Đất, nên bạn rơi quanh Mặt Trời cùng với mặt đất.
:::

::: answer exr:vec-rotation-two-ways
(a) $(a_x\cos\varphi - a_y\sin\varphi,\ a_x\sin\varphi + a_y\cos\varphi)$. (c) Một phép quay giữ nguyên độ dài và tích vô hướng, nên nó giữ nguyên các góc.
:::

::: hint exr:vec-rotation-two-ways
Với (c), hãy viết tích vô hướng của $\mathbf{a}$ và $\mathbf{b}$ thành phần thực của $(a_x + ia_y)(b_x - ib_y)$.
:::

::: solution exr:vec-rotation-two-ways
(a) $(a_x + ia_y)(\cos\varphi + i\sin\varphi) = (a_x\cos\varphi - a_y\sin\varphi) + i(a_x\sin\varphi + a_y\cos\varphi)$. Phần thực là thành phần $x$ mới, và phần ảo là thành phần $y$ mới. (b) Với số phức, $(ze^{i\alpha})e^{i\beta} = ze^{i(\alpha + \beta)}$ theo @eq:vec-product. Với quy tắc của (a), phép quay thứ nhất cho $a_x' = a_x\cos\alpha - a_y\sin\alpha$ và $a_y' = a_x\sin\alpha + a_y\cos\alpha$. Phép quay thứ hai cho
$$ a_x'' = a_x(\cos\alpha\cos\beta - \sin\alpha\sin\beta) - a_y(\sin\alpha\cos\beta + \cos\alpha\sin\beta) , $$
và $a_y''$ theo cùng cách. Theo @eq:vec-addition-formulas, hai biểu thức trong ngoặc là $\cos(\alpha + \beta)$ và $\sin(\alpha + \beta)$, tức là phép quay góc $\alpha + \beta$. Số phức làm trong một dòng điều mà các thành phần làm trong bốn dòng. (c) $\lvert ze^{i\varphi} \rvert = \lvert z \rvert\,\lvert e^{i\varphi} \rvert = \lvert z \rvert$, nên độ dài được giữ nguyên. Viết $z_a = a_x + ia_y$, $z_b = b_x + ib_y$ và $\bar{z}_b = b_x - ib_y$. Phần thực của $z_a\bar{z}_b$ là $a_x b_x + a_y b_y = \mathbf{a} \cdot \mathbf{b}$. Sau phép quay, $z_a e^{i\varphi}\,\overline{z_b e^{i\varphi}} = z_a\bar{z}_b\,e^{i\varphi}e^{-i\varphi} = z_a\bar{z}_b$, nên tích vô hướng được giữ nguyên. Theo @eq:vec-angle, góc giữa hai vectơ chỉ phụ thuộc vào độ dài của chúng và tích vô hướng của chúng, nên một phép quay giữ nguyên mọi góc. Một hình vẽ đã quay có cùng hình dạng.
:::
