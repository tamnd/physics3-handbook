---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/solutions.md
source_hash: "e5190bc3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stl-ready
1. Quy tắc tích cho $(u'v - uv')' = u''v + u'v' - u'v' - uv'' = u''v - uv''$. Lấy tích phân hai vế từ $0$ đến $L$.
2. Các giá trị riêng là $3$ và $1$, với các vectơ riêng $(1, 1)$ và $(1, -1)$. Tích vô hướng của hai vectơ bằng $1 - 1 = 0$.
3. $\omega^2 = mg(L/2)/(mL^2/3) = 3g/(2L)$, nên $T = 2\pi\sqrt{2L/(3g)} = \qty{1.4650}{s}$.
4. Hình dạng tuân theo $X'' = -k^2 X$, và hai đầu chỉ cho phép $X = \sin(n\pi x/L)$.
5. $c = \sqrt{\qty{4.0}{N}/\qty{1.0e-3}{kg/m}} = \qty{63.25}{m/s}$, và $f_1 = c/(2L) = \qty{31.62}{Hz}$.
:::

::: answer chk:stl-form
1. $p = F_\mathrm{T}$, $q = 0$, $w = \mu(x)$ và $\lambda = \omega^2$.
2. Tần số tỉ lệ với $1/\sqrt{L}$, nên sợi xích dài bằng một phần tư có tần số gấp đôi: $2\times\qty{0.6701}{Hz} = \qty{1.340}{Hz}$.
3. Chỗ nối không có khối lượng, nên các lực kéo ngang lên nó, $F_\mathrm{T}X'$ từ mỗi phía, phải triệt tiêu nhau. Lực căng hai phía như nhau, nên hai độ dốc bằng nhau.
:::

::: answer chk:stl-eigen
1. Chúng ở cao hơn đầu dưới \qty{6.18}{cm} và \qty{32.55}{cm}, tức thấp hơn móc \qty{73.82}{cm} và \qty{47.45}{cm}.
2. Bốn.
3. Bằng không. Dây đồng chất có các mode hình sin, và hai hàm sin khác nhau có tích phân chồng bằng không ngay cả khi không có hàm trọng, vì lúc đó hàm trọng là hằng số.
:::

::: answer chk:stl-expansion
1. Mỗi hệ số là tích phân chồng của hình dạng với mode tương ứng, chia cho chuẩn của mode đó. Các mode khác bị loại theo @eq:stl-orthogonality.
2. $c_2 = 1$ và mọi $c_n$ khác bằng $0$. Khi đó $E_1 = \int w f^2\,\mathrm{d}x - c_1^2 N_1 = N_2$, vì mode 1 không nắm được phần nào.
3. Năng lượng của mode $n$ mang thừa số $\omega_n^2$, tăng theo $z_n$. Mode 2 giữ \qty{0.68}{\%} bình phương trung bình, và trong năng lượng nó có trọng số lớn gấp $z_2/z_1 = 5{,}27$ lần, nên nó giữ \qty{3.45}{\%} năng lượng.
:::

::: answer chk:stl-rayleigh
1. Giá trị này thấp hơn $f_1 = \qty{0.6701}{Hz}$ thật, điều mà không dạng thử nào cho được. Phép tính có chỗ sai, hoặc dạng thử không bằng không tại móc.
2. Không, độ dốc ở đầu dưới để tự do. Có, dạng thử phải bằng không tại đầu được giữ.
3. $(1 - u)^2$, với $RL = 1{,}667$ so với $1{,}875$. Nó dốc nhất ở đầu dưới và thoải dần về phía móc, giống mode thứ nhất.
:::

::: answer chk:stl-polynomials
1. $\lambda = 3 \times 4 = 12$, và có ba không điểm, tại $0$ và $\pm 0{,}7746$.
2. $H_1 H_3 = 16x^4 - 24x^2$, và $16 \times 3\sqrt{\pi}/4 - 24 \times \sqrt{\pi}/2 = 12\sqrt{\pi} - 12\sqrt{\pi} = 0$.
3. Ở đó $p = 1 - x^2 = 0$, nên ngoặc vuông của @eq:stl-green bằng không với hai nghiệm hữu hạn bất kì. Điều kiện chỉ còn là nghiệm phải hữu hạn.
:::

::: answer chk:stl-shooting
1. Hai không điểm đặt nó trên $\lambda_2 L = 7{,}6178$ và dưới $\lambda_3 L = 18{,}7218$.
2. Hai mươi lần, vì $2^{-20} = 9{,}5 \times 10^{-7}$.
3. $Z = pX'$ là lực kéo ngang lên đầu xích. Đầu tự do không có gì kéo ngang nó, nên $Z = 0$.
:::

::: answer chk:stl-chain-lab
1. $T = 708/600 = \qty{1.1800}{s}$, nên $C = 1{,}1800/\sqrt{0{,}50} = \qty{1.6688}{s/m^{1/2}}$ và $g = 4\pi^2/(1{,}4458\,C^2) = \qty{9.805}{m/s^2}$.
2. Lực căng và quán tính cùng tăng theo khối lượng trên mỗi mét, nên đại lượng này triệt tiêu khỏi @eq:stl-chain.
3. Cao hơn đầu dưới $0{,}1898 \times \qty{1.2}{m} = \qty{22.8}{cm}$.
:::

## Bài tập

::: answer exr:stl-predict-check
(a) Gần với sợi dây nặng hơn, \qty{15.81}{Hz}. (b) Tại $x = \qty{0.589}{m}$, trong nửa nặng: hình C. (c) Nó gấp $C_1/\sin\theta_1 = 1{,}061$ lần độ lệch tại chỗ nối. (d) Nửa nặng có sóng ngắn hơn ở cùng tần số.
:::

::: solution exr:stl-predict-check
(a) Dây toàn bằng sợi nhẹ sẽ dao động ở \qty{31.62}{Hz}, còn dây toàn bằng sợi nặng ở \qty{15.81}{Hz}. Giá trị \qty{19.232}{Hz} cách tần số của sợi nặng \qty{3.42}{Hz} và cách tần số của sợi nhẹ \qty{12.39}{Hz}.

(b) Hàm sin trên nửa nặng lớn nhất khi $2\theta_1(L - x)/a = \pi/2$, tức tại $L - x = \pi a/(4\theta_1) = \qty{0.411}{m}$. Vậy đỉnh ở $x = \qty{0.589}{m}$, bên trong nửa nặng, và đáp án là C.

(c) Độ lệch lớn nhất là $C_1 = \sqrt{3}/2 = 0{,}86603$, còn tại chỗ nối độ lệch là $\sin\theta_1 = 0{,}81650$. Tỉ số bằng $1{,}061$.

(d) Trên nửa nhẹ $\theta_1 = 0{,}955$ nhỏ hơn $\pi/2$, nên tới chỗ nối hàm sin ở đó chưa lên tới đỉnh. Trên nửa nặng cùng tần số cho sóng ngắn bằng một nửa, và một phần tư bước sóng dài \qty{0.411}{m} nằm gọn trong nửa dây. Khối lượng cũng góp phần: nửa nặng giữ bốn phần năm khối lượng, nên nó quyết định phần lớn độ lệch.
:::

::: answer exr:stl-chain-series
(a) $0{,}02045$ và $-0{,}02246$. (b) $1{,}4477$, cao hơn \qty{0.13}{\%}. (c) $1{,}4467$, cao hơn \qty{0.06}{\%}. (d) \qty{0.5472}{Hz}.
:::

::: solution exr:stl-chain-series
(a) Tại $z = 1{,}4$ các số hạng là $1$, $-1{,}4$, $0{,}49$, $-0{,}07622$ và $0{,}00667$, có tổng $0{,}02045$. Tại $z = 1{,}5$ chúng là $1$, $-1{,}5$, $0{,}5625$, $-0{,}09375$ và $0{,}00879$, có tổng $-0{,}02246$.

(b) Đường thẳng cắt không tại $z = 1{,}4 + 0{,}1\times0{,}02045/(0{,}02045 + 0{,}02246) = 1{,}4477$, cao hơn $1{,}4458$ \qty{0.13}{\%}.

(c) Với các tổng đầy đủ, $z = 1{,}4 + 0{,}1\times0{,}02009/0{,}04306 = 1{,}4467$, cao hơn \qty{0.06}{\%}. Phần sai lệch còn lại đến từ độ cong của $S$ giữa hai điểm, thứ mà đường thẳng bỏ qua.

(d) $f_1 = \sqrt{g z_1/L}/(2\pi) = \sqrt{\qty{9.81}{m/s^2}\times1{,}4458/\qty{1.20}{m}}/(2\pi) = \qty{0.5472}{Hz}$.
:::

::: answer exr:stl-cone
(a) $(x^2X')' + (\lambda/D)\,x^2X = 0$ trở thành $x\,Y'' + (\lambda/D)\,x\,Y = 0$. (b) $\lambda_n = D(n\pi/\ell)^2$, nên $\tau_1 = \qty{34.938}{s}$ và $\tau_2 = \qty{8.7346}{s}$. (c) Tại $x = \qty{0.178}{m}$, cách đầu nhỏ \qty{7.8}{cm}. (d) Tích phân chồng có trọng số là $\int \sin\sin\,\mathrm{d}x = 0$; tích phân không trọng số bằng \qty{1.0604}{m^{-1}}.
:::

::: solution exr:stl-cone
(a) Với $p = w = A \propto x^2$, phương trình mode của @sec:stl-form là $(x^2X')' + (\lambda/D)\,x^2X = 0$. Đặt $X = Y/x$. Khi đó $X' = Y'/x - Y/x^2$, nên $x^2X' = xY' - Y$, và đạo hàm của biểu thức này là $Y' + xY'' - Y' = xY''$. Phương trình trở thành $x\,Y'' + (\lambda/D)\,x\,Y = 0$, và chia cho $x$ được $Y'' + (\lambda/D)\,Y = 0$.

(b) Hai đầu nhúng nước đá cần $X = 0$, nên $Y(x_0) = Y(x_1) = 0$. Giống thanh đồng chất, $Y = \sin\bigl(n\pi(x - x_0)/\ell\bigr)$ với $\lambda_n = D(n\pi/\ell)^2$. Với $\ell = \qty{0.20}{m}$, $\tau_1 = \ell^2/(\pi^2 D) = \qty{34.938}{s}$ và $\tau_2 = \tau_1/4 = \qty{8.7346}{s}$, bằng đúng các giá trị của thanh đồng chất bằng đồng dài \qty{20}{cm}.

(c) $X' = 0$ khi $\tan\bigl(k(x - x_0)\bigr) = kx$, với $k = \pi/\ell = \qty{15.708}{m^{-1}}$. Nghiệm là $x = \qty{0.178}{m}$, cách đầu nhỏ \qty{7.8}{cm} và chưa tới điểm giữa \qty{2.2}{cm}. Thừa số $1/x$ làm phần nhỏ ấm hơn tương đối.

(d) $\int x^2 X_1X_2\,\mathrm{d}x = \int_{x_0}^{x_1} \sin\bigl(\pi(x - x_0)/\ell\bigr)\sin\bigl(2\pi(x - x_0)/\ell\bigr)\,\mathrm{d}x = 0$, tích phân chồng của hai hàm sin ở Chương 7. Không có hàm trọng, $\int X_1X_2\,\mathrm{d}x = \qty{1.0604}{m^{-1}}$, khác không.
:::

::: hint exr:stl-horn
Khai triển $(AP')'$ bằng quy tắc tích rồi chia cho $A$. Các nghiệm của $s^2 + s/\ell + (\omega/c)^2 = 0$ chỉ phức khi $\omega/c > 1/(2\ell)$. Nghiệm phức cho sóng; hai nghiệm thực cho áp suất chỉ tắt dần.
:::

::: answer exr:stl-horn
(a) $p = A$, $q = 0$, $w = A$ và $\lambda = (\omega/c)^2$, giống thanh có tiết diện thay đổi. (b) $s = -1/(2\ell) \pm \sqrt{1/(4\ell^2) - (\omega/c)^2}$. (c) Có sóng khi $\omega/c > 1/(2\ell)$. (d) $\ell = \qty{0.14427}{m}$ và $f_\mathrm{c} = \qty{189.2}{Hz}$.
:::

::: solution exr:stl-horn
(a) Phương trình loa có dạng @eq:stl-form với $p = A$, $q = 0$, $w = A$ và $\lambda = (\omega/c)^2$. Đó là phương trình của thanh có tiết diện thay đổi, với âm thanh thay cho nhiệt.

(b) $(AP')' = AP'' + A'P'$, và $A' = A/\ell$. Chia cho $A$ được $P'' + P'/\ell + (\omega/c)^2 P = 0$. Với $P = e^{sx}$, $s^2 + s/\ell + (\omega/c)^2 = 0$, nên $s = -1/(2\ell) \pm \sqrt{1/(4\ell^2) - (\omega/c)^2}$.

(c) Khi $\omega/c > 1/(2\ell)$ nghiệm là $s = -1/(2\ell) \pm \mathrm{i}\beta$, với $\beta = \sqrt{(\omega/c)^2 - 1/(4\ell^2)}$. Khi đó $P = e^{-x/(2\ell)}\cos(\beta x - \omega t)$ là sóng chạy dọc loa. Áp suất giảm theo $e^{-x/(2\ell)}$ trong khi diện tích tăng theo $e^{x/\ell}$, nên công suất, tỉ lệ với $AP^2$, giữ nguyên. Khi $\omega/c < 1/(2\ell)$ cả hai nghiệm đều thực và âm, và áp suất chỉ tắt dần dọc loa mà không chạy. Ranh giới là $\omega/c = 1/(2\ell)$, tức $f_\mathrm{c} = c/(4\pi\ell)$.

(d) Diện tích tăng gấp đôi sau \qty{10}{cm}, nên $e^{\qty{0.10}{m}/\ell} = 2$ và $\ell = \qty{0.10}{m}/\ln 2 = \qty{0.14427}{m}$. Khi đó $f_\mathrm{c} = \qty{343}{m/s}/(4\pi\times\qty{0.14427}{m}) = \qty{189.2}{Hz}$. Loa cho các nốt trầm hơn phải loe chậm hơn, nên phải dài hơn để đạt cùng độ rộng miệng.
:::

::: answer exr:stl-orth-1-3
(a) \qty{0.14319}{g} trên nửa nhẹ và \qty{-0.14319}{g} trên nửa nặng. (b) \qty{0.10739}{m}. (c) Chỗ nối là nút của mode 3, và độ dốc hai phía phải khớp tại đó.
:::

::: solution exr:stl-orth-1-3
(a) Trên nửa nhẹ, với $\theta_1 + \pi$ và $\pi - \theta_1$ trong công thức tích,
$$ \mu_1\int_0^a \sin\frac{\theta_1 x}{a}\sin\frac{\pi x}{a}\,\mathrm{d}x = \mu_1\,\frac{a}{2}\,\frac{2\pi\sin\theta_1}{\pi^2 - \theta_1^2} = \qty{1.0}{g/m}\times\qty{0.143190}{m} = \qty{0.14319}{g} . $$
Trên nửa nặng, với $C_1C_3 = 0{,}43301$,
$$ \mu_2\,C_1C_3\int_0^a \sin\frac{2\theta_1 s}{a}\sin\frac{2\pi s}{a}\,\mathrm{d}s = -\mu_2\,C_1C_3\,\frac{a}{2}\,\frac{\pi\sin 2\theta_1}{\pi^2 - \theta_1^2} = \qty{4.0}{g/m}\times0.43301\times\bigl(\qty{-0.082671}{m}\bigr) = \qty{-0.14319}{g} . $$
Hai phần triệt tiêu nhau.

(b) Không có hàm trọng, $\qty{0.143190}{m} - 0{,}43301\times\qty{0.082671}{m} = \qty{0.10739}{m}$.

(c) Vì $\sin\pi = 0$, cả hai đoạn đều bằng không tại chỗ nối, và giá trị khớp nhau với mọi $C_3$. Độ dốc cũng phải khớp: $k_1\cos\pi = -k_1$ ở phía nhẹ, và $-C_3k_2\cos 2\pi = -2C_3k_1$ ở phía nặng. Vậy $C_3 = \tfrac{1}{2}$. Nửa nặng có số sóng gấp đôi, nên chỉ cần độ lệch bằng một nửa để có cùng độ dốc.
:::

::: answer exr:stl-nodes
(a) Cao hơn đầu dưới \qty{3.33}{cm}, \qty{17.53}{cm} và \qty{43.09}{cm}. (b) $3{,}33 < 6{,}18 < 17{,}53 < 32{,}55 < 43{,}09$. (c) \qty{3.286}{Hz}.
:::

::: solution exr:stl-nodes
(a) Mode 4 có $\lambda_4 L = 34{,}7601$, và nó bằng không khi $\lambda_4 x$ là một không điểm nhỏ hơn của $S$. Vậy $x = L\times1{,}4458/34{,}7601 = \qty{3.33}{cm}$, $L\times7{,}6178/34{,}7601 = \qty{17.53}{cm}$ và $L\times18{,}7218/34{,}7601 = \qty{43.09}{cm}$.

(b) Các điểm đứng yên của mode 3 tại \qty{6.18}{cm} và \qty{32.55}{cm} nằm trong các khoảng giữa các điểm đứng yên của mode 4, mỗi khoảng một điểm, như @fig:stl-zeros cho thấy.

(c) $f_4 = \sqrt{34{,}7601}\times\qty{3.5018}{s^{-1}}/(2\pi) = \qty{3.286}{Hz}$.
:::

::: answer exr:stl-springs
(a) $-F_\mathrm{T}(n\pi/L)^2 - s + \omega^2\mu = 0$. (b) \qty{44.869}{Hz}, \qty{70.804}{Hz} và \qty{100.066}{Hz}, theo tỉ lệ $1 : 1{,}578 : 2{,}230$. (c) Cả hai số hạng ở tử số của thương đều dương. (d) Lò xo đẩy ra ngoài; độ lệch sẽ lớn dần thay vì dao động.
:::

::: solution exr:stl-springs
(a) Phương trình mode là $F_\mathrm{T}X'' - sX + \omega^2\mu X = 0$. Hàm sin với $X'' = -(n\pi/L)^2X$ khớp cả hai đầu, và nó là nghiệm khi $\omega^2\mu = F_\mathrm{T}(n\pi/L)^2 + s$.

(b) $F_\mathrm{T}(\pi/L)^2 = \qty{39.478}{N/m^2}$, nên $\omega_1^2 = (39{,}478 + 40)/\qty{1.0e-3}{kg/m} = \qty{79478}{s^{-2}}$ và $f_1 = \qty{44.869}{Hz}$. Tương tự $f_2 = \qty{70.804}{Hz}$ và $f_3 = \qty{100.066}{Hz}$. Không có lò xo thì chúng là \qty{31.623}{Hz}, \qty{63.246}{Hz} và \qty{94.868}{Hz}. Lò xo cộng cùng một lượng $s/\mu$ vào mọi $\omega^2$, nên nâng các mode thấp nhiều nhất, và các tỉ lệ $1 : 1{,}578 : 2{,}230$ không còn là số nguyên.

(c) Thương là $\bigl(F_\mathrm{T}\int Y'^2\,\mathrm{d}x + s\int Y^2\,\mathrm{d}x\bigr)/\int \mu Y^2\,\mathrm{d}x$. Với $s \ge 0$ cả hai số hạng ở tử số đều dương với mọi mode, nên $\omega^2 > 0$.

(d) $s$ âm nghĩa là một nền đẩy mỗi đoạn dây ra xa hơn khi nó càng lệch. Nếu $s < -F_\mathrm{T}(\pi/L)^2 = \qty{-39.5}{N/m^2}$ thì $\omega_1^2 < 0$. Thừa số thời gian trở thành $e^{\pm\gamma t}$ thay cho $\cos\omega t$, và một cú đẩy nhỏ lớn dần: dây thẳng không bền.
:::

::: answer exr:stl-tilt-energy
(a) $\int_0^1 (1 - u)\,u^k\,\mathrm{d}u = 1/\bigl((k + 1)(k + 2)\bigr)$. (b) $0{,}29863$, nên $c_1 = 1{,}1080$. (c) \qty{99.27}{\%} bình phương trung bình và \qty{95.68}{\%} năng lượng.
:::

::: solution exr:stl-tilt-energy
(a) Số hạng thứ $k$ của $S(zu)$ là $(-z)^k u^k/(k!)^2$, và $\int_0^1 (1 - u)\,u^k\,\mathrm{d}u = 1/(k + 1) - 1/(k + 2) = 1/\bigl((k + 1)(k + 2)\bigr)$. Cộng lại được chuỗi.

(b) Tại $z = 1{,}4458$ các số hạng là $0{,}5$, $-0{,}24097$, $0{,}04355$, $-0{,}00420$, $0{,}00025$ và $-0{,}00001$, có tổng $0{,}29863$. Khi đó $c_1 = 0{,}29863/0{,}26951 = 1{,}1080$.

(c) $c_1^2 N_1/L = 1{,}10802^2\times0{,}26951 = 0{,}33088$, và $\int_0^1 f^2\,\mathrm{d}u = 1/3$, nên phần chiếm là \qty{99.27}{\%}. Phần năng lượng là $1{,}4458\times0{,}33088/0{,}5 = 0{,}9568$, tức \qty{95.68}{\%}. Năng lượng của độ nghiêng, $\int_0^1 u\,f'^2\,\mathrm{d}u = 1/2$, là tử số của thương ở @sec:stl-rayleigh.
:::

::: answer exr:stl-knot-pluck
(a) Hai lần tích phân từng phần chỉ để lại bước nhảy của $f'$ tại chỗ nối. (b) $c_1 = \qty{4.473}{mm}$. (c) Chỗ nối là nút của mode 3. (d) \qty{73.0}{\%}.
:::

::: solution exr:stl-knot-pluck
(a) $\int_0^L \mu f X_n\,\mathrm{d}x = -(F_\mathrm{T}/\omega_n^2)\int_0^L f X_n''\,\mathrm{d}x$. Trên mỗi nửa $f'' = 0$, nên tích phân từng phần hai lần để lại các số hạng biên $[fX_n' - f'X_n]$. Tại $x = 0$ và $x = L$ cả $f$ lẫn $X_n$ đều bằng không. Tại chỗ nối $f$, $X_n$ và $X_n'$ liên tục, chỉ có $f'$ nhảy, từ $h/a$ xuống $-h/(L - a)$. Các số hạng cho $-\Delta\,X_n(a)$, nên $\int_0^L \mu f X_n\,\mathrm{d}x = F_\mathrm{T}\,\Delta\,X_n(a)/\omega_n^2$.

(b) $\Delta = \qty{5}{mm}/\qty{0.5}{m} \times 2 = 0{,}02$, nên $F_\mathrm{T}\Delta = \qty{0.08}{N}$. Với $\omega_1 = 2\pi\times\qty{19.232}{Hz} = \qty{120.84}{s^{-1}}$ và $X_1(a) = \sin\theta_1 = 0{,}81650$, tích phân chồng là $\qty{0.08}{N}\times0{,}81650/\qty{14602}{s^{-2}} = \qty{4.4734e-6}{kg.m}$. Chia cho $N_1 = \qty{1.0e-3}{kg}$ được $c_1 = \qty{4.473}{mm}$.

(c) $X_3(a) = \sin\pi = 0$. Kéo tại một nút thì mode đó không nhận được gì, giống dây đàn guitar ở Chương 7.

(d) Độ dốc của $f$ là $\pm 0{,}01$ trên cả hai nửa, nên công là $\tfrac{1}{2}\times\qty{4.0}{N}\times10^{-4}\times\qty{1.0}{m} = \qty{2.0e-4}{J}$. Mode 1 giữ $\tfrac{1}{2}\omega_1^2c_1^2N_1 = \tfrac{1}{2}\times\qty{14602}{s^{-2}}\times(\qty{4.4733e-3}{m})^2\times\qty{1.0e-3}{kg} = \qty{1.461e-4}{J}$, tức \qty{73.0}{\%}.
:::

::: answer exr:stl-rayleigh-knot
(a) $R = \qty{15791}{s^{-2}}$, nên $f = \qty{20.00}{Hz}$. (b) Mật độ trung bình là \qty{2.5}{g/m}, và $f_1 = \sqrt{F_\mathrm{T}/\bar\mu}/(2L) = \qty{20.00}{Hz}$. (c) \qty{3.99}{\%}.
:::

::: solution exr:stl-rayleigh-knot
(a) Tử số là $F_\mathrm{T}(\pi/L)^2\int_0^L\cos^2(\pi x/L)\,\mathrm{d}x = \qty{4.0}{N}\times\pi^2/(2\times\qty{1.0}{m}) = \qty{19.739}{N/m}$. Mỗi nửa chứa một nửa của $\int\sin^2$, tức $L/4$, nên mẫu số là $(\mu_1 + \mu_2)\,L/4 = \qty{1.25e-3}{kg}$. Khi đó $R = \qty{15791}{s^{-2}}$, $\omega = \qty{125.66}{s^{-1}}$ và $f = \qty{20.00}{Hz}$.

(b) Mẫu số bằng $\bar\mu L/2$ với $\bar\mu = \qty{2.5}{g/m}$, nên thương chính là thương của dây đồng chất có mật độ trung bình, với $f_1$ đúng bằng $\sqrt{\qty{4.0}{N}/\qty{2.5e-3}{kg/m}}/(2\times\qty{1.0}{m}) = \qty{20.00}{Hz}$.

(c) $\qty{20.00}{Hz}/\qty{19.232}{Hz} = 1{,}0399$, nên cao hơn \qty{3.99}{\%}. Hàm sin giữ bướu ở giữa, trong khi mode thật nghiêng về nửa nặng.
:::

::: answer exr:stl-trials
(a) $RL = 5/3$. (b) $15/8$. (c) $3/2$. (d) \qty{0.7195}{Hz}, \qty{0.7632}{Hz} và \qty{0.6826}{Hz}. (e) Các tích phân hữu hạn, và dạng thử bằng không tại móc.
:::

::: solution exr:stl-trials
(a) $Y' = -2(1 - u)$, nên $\int_0^1 u\,Y'^2\,\mathrm{d}u = 4\int_0^1 u(1 - u)^2\,\mathrm{d}u = 4/12 = 1/3$, và $\int_0^1 (1 - u)^4\,\mathrm{d}u = 1/5$. Vậy $RL = 5/3 = 1{,}667$.

(b) $Y' = -2u$, nên tử số là $4\int_0^1 u^3\,\mathrm{d}u = 1$, và mẫu số là $\int_0^1 (1 - u^2)^2\,\mathrm{d}u = 1 - 2/3 + 1/5 = 8/15$. Vậy $RL = 15/8 = 1{,}875$.

(c) $Y' = -1/(2\sqrt{u})$, nên $u\,Y'^2 = 1/4$ và tử số bằng $1/4$. Mẫu số là $\int_0^1 (1 - \sqrt{u})^2\,\mathrm{d}u = 1 - 4/3 + 1/2 = 1/6$. Vậy $RL = 3/2$.

(d) $f = \sqrt{gR}/(2\pi)$ với $L = \qty{0.80}{m}$ cho \qty{0.7195}{Hz}, \qty{0.7632}{Hz} và \qty{0.6826}{Hz}, đều trên \qty{0.6701}{Hz}.

(e) Thương chỉ cần hai tích phân hữu hạn và $Y$ bằng không tại móc. Gần đầu dưới $p = x$ tiến về không, và nó chế ngự độ dốc lớn: $u\,Y'^2$ giữ ở $1/4$. Thương vẫn chặn trên $\lambda_1$, nhưng cận không tốt hơn cận của đường thẳng.
:::

::: hint exr:stl-bead
Ở (a), hạt có trọng lượng $Mg$ và bị lực căng ở đầu dưới, $F_\mathrm{T}(0) = Mg$, kéo sang ngang. Ở (b), dạng thử thẳng có $Y(0) = 1$ và $Y' = -1/L$.
:::

::: answer exr:stl-bead
(a) $F_\mathrm{T} = \mu g x + Mg$, và $-M\omega^2X(0) = MgX'(0)$. (b) $RL = (1/2 + m)/(1/3 + m)$. (c) $1{,}2$, $1{,}125$, $1{,}07143$ và $1{,}01613$, tức $\lambda$ cao hơn lần lượt \qty{1.62}{\%}, \qty{0.80}{\%}, \qty{0.31}{\%} và \qty{0.02}{\%}. (d) Cả hai tiến về $1$, con lắc đơn.
:::

::: solution exr:stl-bead
(a) Lực căng ở độ cao $x$ đỡ phần xích bên dưới và hạt, $\mu g x + m\mu L g = \mu g(x + mL)$. Hạt chuyển động ngang dưới thành phần ngang của lực căng ở đầu dưới: $M\ddot u = F_\mathrm{T}(0)\,\partial u/\partial x$. Với $u = X\cos\omega t$ và $F_\mathrm{T}(0) = Mg$, phương trình này là $-M\omega^2X(0) = MgX'(0)$, nên $X'(0) = -(\omega^2/g)\,X(0) = -\lambda X(0)$.

(b) Với $Y = 1 - x/L$, tử số là $\int_0^L (x + mL)/L^2\,\mathrm{d}x = 1/2 + m$, và mẫu số là $L/3 + mL$. Vậy $RL = (1/2 + m)/(1/3 + m)$, bằng $1{,}5$ khi $m = 0$, như trong @ex:stl-rayleigh-chain.

(c) Với $m = 0{,}5$, $1{,}2$ so với $1{,}18083$, cao hơn \qty{1.62}{\%}. Với $m = 1$, $1{,}125$ so với $1{,}11603$, cao hơn \qty{0.80}{\%}; trên sợi xích dài \qty{80}{cm} đó là \qty{0.5911}{Hz} so với \qty{0.5888}{Hz}. Với $m = 2$, $1{,}07143$ so với $1{,}06807$, \qty{0.31}{\%}. Với $m = 10$, $1{,}01613$ so với $1{,}01593$, \qty{0.02}{\%}.

(d) Cả hai tiến về $\lambda_1 L = 1$, tức $\omega^2 = g/L$, con lắc đơn. Hạt nặng mang gần hết khối lượng, và trọng lượng của nó giữ lực căng gần như không đổi dọc sợi xích. Khi đó sợi xích treo thẳng trong lúc đung đưa, nên dạng thử thẳng trở thành hình dạng thật.
:::

::: answer exr:stl-legendre-p3
(a) $\lambda = 12 = 3 \times 4$. (b) $0$ và $\pm\sqrt{3/5} = \pm 0{,}7746$; theo thứ tự, $-0{,}8611 < -0{,}7746 < -0{,}3400 < 0 < 0{,}3400 < 0{,}7746 < 0{,}8611$. (c) $\tfrac{1}{2}\bigl(5 \times \tfrac{2}{5} - 3 \times \tfrac{2}{3}\bigr) = 0$.
:::

::: solution exr:stl-legendre-p3
(a) $P_3' = \tfrac{1}{2}(15x^2 - 3)$, nên $(1 - x^2)P_3' = \tfrac{1}{2}(-15x^4 + 18x^2 - 3)$, và đạo hàm của nó là $-30x^3 + 18x$. Khi đó $\lambda P_3 = \tfrac{\lambda}{2}(5x^3 - 3x)$ khử được nó khi $5\lambda/2 = 30$, tức $\lambda = 12$. Các số hạng chứa $x$ cũng khớp: $-3\lambda/2 = -18$. Đây là $n(n + 1)$ với $n = 3$.

(b) $P_3 = \tfrac{1}{2}x(5x^2 - 3)$ bằng không tại $x = 0$ và tại $x^2 = 3/5$. Mỗi không điểm của $P_3$ nằm giữa hai không điểm của $P_4$, đúng như phép đếm không điểm ở @sec:stl-eigen nói về hai mode kề nhau.

(c) $\int_{-1}^{1} x\,P_3\,\mathrm{d}x = \tfrac{1}{2}\int_{-1}^{1} (5x^4 - 3x^2)\,\mathrm{d}x = \tfrac{1}{2}(2 - 2) = 0$.
:::

::: answer exr:stl-laguerre
(a) Các số hạng cộng lại bằng không. (b) $\tfrac{1}{2}(-3! + 5 \times 2! - 6 \times 1! + 2) = 0$. (c) $x = 2 \pm \sqrt{2}$, tức $0{,}5858$ và $3{,}4142$.
:::

::: solution exr:stl-laguerre
(a) $L_2' = x - 2$ và $L_2'' = 1$. Khi đó $x \times 1 + (1 - x)(x - 2) + (x^2 - 4x + 2) = x + (3x - x^2 - 2) + x^2 - 4x + 2 = 0$.

(b) $(1 - x)(x^2 - 4x + 2) = -x^3 + 5x^2 - 6x + 2$. Có hàm trọng, mỗi $x^n$ cho $n!$, nên tích phân chồng là $\tfrac{1}{2}(-6 + 10 - 6 + 2) = 0$.

(c) $x^2 - 4x + 2 = 0$ cho $x = 2 \pm \sqrt{2}$. Mode thứ ba trong dãy có hai không điểm, cả hai nằm trong $0 < x < \infty$.
:::

::: answer exr:stl-gram-legendre
(a) $x^3 - \tfrac{3}{5}x$; các tích phân chồng với $1$ và $x^2$ bằng không nhờ đối xứng. (b) $\tfrac{5}{2}\bigl(x^3 - \tfrac{3}{5}x\bigr) = P_3$. (c) $x^3 - \tfrac{3}{2}x = H_3/8$. (d) Chỉ còn tích phân chồng với $x$, và nó phụ thuộc hàm trọng.
:::

::: solution exr:stl-gram-legendre
(a) Tích phân chồng của $x^3$ với $1$ và với $x^2$ có hàm dưới dấu tích phân lẻ, nên bằng không trên khoảng đối xứng với hàm trọng chẵn. Phần dọc theo $x$ là $x\int x^4\,\mathrm{d}x/\int x^2\,\mathrm{d}x = x \times (2/5)/(2/3) = \tfrac{3}{5}x$. Vậy đa thức mới là $x^3 - \tfrac{3}{5}x$.

(b) Tại $x = 1$ nó bằng $2/5$. Nhân với $5/2$, nó thành $\tfrac{1}{2}(5x^3 - 3x) = P_3$.

(c) Với hàm trọng $e^{-x^2}$, phần dọc theo $x$ là $x \times (3\sqrt{\pi}/4)/(\sqrt{\pi}/2) = \tfrac{3}{2}x$. Vậy đáp số là $x^3 - \tfrac{3}{2}x$, và $H_3 = 8x^3 - 12x$ gấp $8$ lần nó.

(d) Cả hai hàm trọng đều chẵn, nên trong cả hai trường hợp chỉ còn tích phân chồng với $x$. Độ lớn của nó là tỉ số giữa $\int x^4 w$ và $\int x^2 w$. Hàm trọng $e^{-x^2}$ trải rộng hơn nên tính nặng hơn phần $x$ lớn, và tỉ số tăng từ $3/5$ lên $3/2$.
:::

::: answer exr:stl-secant
(a) $\Lambda = 1{,}4674$. (b) Các sai số là $2{,}2 \times 10^{-2}$, $2{,}0 \times 10^{-3}$, $1{,}5 \times 10^{-5}$ và $1{,}1 \times 10^{-8}$; hệ số giảm tăng từ $11$ lên $130$ rồi $1400$. (c) Năm bước cát tuyến, so với $26$ lần chia đôi. (d) Khi độ lệch cong mạnh, hoặc khi một bước nhảy ra ngoài khoảng kẹp.
:::

::: solution exr:stl-secant
(a) Đường thẳng qua $(1{,}2;\ 0{,}11543)$ và $(1{,}7;\ -0{,}10041)$ cắt trục không tại $1{,}7 - (-0{,}10041) \times 0{,}5/(-0{,}21584) = 1{,}7 - 0{,}23260 = 1{,}4674$.

(b) So với $\lambda_1 L = 1{,}44580$, sai số của ba phát bắn mới là $+0{,}0216$, $-0{,}0020$ và $+1{,}5 \times 10^{-5}$, còn phát thứ tư lệch $1{,}1 \times 10^{-8}$. Hệ số giữa hai bước lớn dần sau mỗi lần. Gần nghiệm, sai số của một bước xấp xỉ một hằng số nhân với tích hai sai số trước đó. Vì thế số chữ số đúng tăng khoảng $1{,}6$ lần sau mỗi bước, trong khi phép chia đôi chỉ thêm một chữ số nhị phân cho mỗi phát bắn.

(c) Năm bước cát tuyến đưa sai số xuống dưới $10^{-8}$. Phép chia đôi bắt đầu từ khoảng kẹp rộng $0{,}5$ cần $0{,}5/2^k < 10^{-8}$, nên $k = 26$ lần chia đôi.

(d) Khi độ lệch còn xa dạng thẳng, như gần chỗ đường cong quay đầu, cát tuyến có thể cắt trục không ở ngoài khoảng kẹp. Phát bắn sau khi ấy có thể rơi gần một giá trị riêng khác, hoặc lạc hẳn. Phép chia đôi không bao giờ rời khoảng kẹp. Một chương trình an toàn giữ khoảng kẹp và chỉ nhận bước cát tuyến khi bước ấy rơi vào trong.
:::

::: hint exr:stl-shoot-bead
Với (a), dùng quy tắc ở @sec:stl-shooting: phát bắn có $k$ không điểm nằm giữa $\lambda_k$ và $\lambda_{k + 1}$. Với (c), so quán tính $M\omega^2$ của hạt với lực kéo ngang mà sợi xích tác dụng lên nó. Với (d), coi phần xích phía trên hạt như một sợi dây bị giữ ở hai đầu.
:::

::: answer exr:stl-shoot-bead
(a) $10 < \lambda_2 L < 20$. (b) $f_2 = \qty{2.275}{Hz}$ và $f_2/f_1 = 3{,}864$. (c) Ở tần số $f_2$, hạt cần một lực lớn mới chuyển động được, mà sợi xích chỉ kéo ngang được một chút. (d) Mode 1 tiến về con lắc, còn mode 2 gần với mode của một sợi dây giữ hai đầu, với $\lambda_2 L \approx 1{,}5\pi^2 = 14{,}8$.
:::

::: solution exr:stl-shoot-bead
(a) Một không điểm tại $\Lambda = 10$ đặt $10$ giữa $\lambda_1 L$ và $\lambda_2 L$. Hai không điểm tại $\Lambda = 20$ đặt $20$ giữa $\lambda_2 L$ và $\lambda_3 L$. Vậy $\lambda_2 L$ nằm trong $[10;\ 20]$, một khoảng kẹp cho phép chia đôi.

(b) $f_2 = \sqrt{\qty{9.81}{m/s^2} \times 16{,}660/\qty{0.80}{m}}/(2\pi) = \qty{2.275}{Hz}$. Với $f_1 = \qty{0.5888}{Hz}$ từ @ex:stl-shoot-bead, $f_2/f_1 = \sqrt{16{,}660/1{,}11603} = 3{,}864$.

(c) Điều kiện tại hạt là $X'(0) = -\lambda X(0)$. Ở mode 2, $\lambda_2 L = 16{,}660$, nên sợi xích rời hạt với độ dốc gấp $16{,}66$ lần biên độ của hạt chia cho $L$. Hạt chỉ lệch ít mà xích phía trên đã phải dốc. Nói cách khác, quán tính $M\omega^2$ của hạt ở $\omega_2$ bằng $16{,}7$ lần trọng lượng của nó cho mỗi độ lệch $L$, và lực căng chỉ đẩy được nó một chút. Vì thế hạt nằm sát trục, như một đầu bị giữ, và nút chỉ cách nó \qty{4.85}{cm}.

(d) Ở mode 1, hạt nặng đung đưa như quả nặng con lắc, và $\lambda_1 L$ giảm từ $1{,}4458$ về $1$. Ở mode 2, hạt gần như đứng yên, nên sợi xích dao động giữa hai điểm gần như cố định. Lực căng của nó đi từ $\mu g L$ tại hạt tới $2\mu g L$ tại móc, trung bình khoảng $1{,}5\,\mu g L$. Một sợi dây có lực căng đó, giữ ở hai đầu, có $\omega^2 = \pi^2 \times 1{,}5\,gL/L^2$, tức $\lambda L = 1{,}5\pi^2 = 14{,}8$, gần giá trị thật $16{,}660$. Hạt kéo hai mode xa nhau ra, nên tỉ số tăng từ $2{,}2954$ lên $3{,}864$.
:::

::: answer exr:stl-lab-g
(a) $s = \qty{2.7820}{s^2/m}$, $b = \qty{0.0013}{s^2}$, $g = \qty{9.815}{m/s^2}$. (b) $4\pi^2/s = \qty{14.19}{m/s^2}$. (c) $b$ thay đổi, một lượng $s \times \qty{5}{mm} = \qty{0.0139}{s^2}$; giá trị $g$ lấy từ hệ số góc vẫn đáng tin.
:::

::: solution exr:stl-lab-g
(a) Năm điểm $(L, T^2)$ của bảng cho hệ số góc $s = \qty{2.7820}{s^2/m}$ và tung độ gốc $b = \qty{0.0013}{s^2}$, gần bằng không như @eq:stl-lab-period dự đoán. Vì $T^2 = 4\pi^2 L/(g\,\lambda_1 L)$, hệ số góc cho $g = 4\pi^2/(1{,}4458 \times \qty{2.7820}{s^2/m}) = \qty{9.815}{m/s^2}$. Phép khớp qua gốc toạ độ ở @sec:stl-chain-lab cho \qty{9.808}{m/s^2}; để tung độ gốc tự do thì mất bớt độ chính xác.

(b) Định luật con lắc cho $g = 4\pi^2/s = \qty{14.19}{m/s^2}$, sai $1{,}4458$ lần. Định luật ấy dồn toàn bộ khối lượng về đầu dưới, nơi $\lambda_1 L = 1$. Sợi xích mang khối lượng trải dọc cả chiều dài, nên nó dao động nhanh hơn, và hệ số góc $s$ của nó nhỏ hơn $1{,}4458$ lần.

(c) Chiều dài ngắn đi \qty{5}{mm} dời mọi điểm sang trái cùng một lượng. Hệ số góc giữ nguyên, còn tung độ gốc tăng thêm $s \times \qty{0.005}{m} = \qty{0.0139}{s^2}$, thành \qty{0.0152}{s^2}. Vậy giá trị $g$ lấy từ hệ số góc của phép khớp tự do vẫn đáng tin. Một phép khớp qua gốc toạ độ lúc này sẽ cho \qty{9.742}{m/s^2}, thấp hơn \qty{0.7}{\%}.
:::

::: answer exr:stl-lab-node
(a) $S(\lambda_n x) = 0$ khi $\lambda_n x$ là một không điểm $\lambda_k L$ của $S$, với $k < n$. (b) Cao hơn đầu dưới \qty{6.18}{cm} và \qty{32.55}{cm}. (c) $f_3 = \qty{2.4115}{Hz}$, máy đếm nhịp đặt $145$ nhịp mỗi phút. (d) Nó tắt nhanh hơn, nút dưới nằm gần đầu xích, và mỗi cú đẩy phải nhanh hơn, nhẹ hơn.
:::

::: solution exr:stl-lab-node
(a) Mode $n$ là $S(\lambda_n x)$, và móc đặt một không điểm của $S$ tại $\lambda_n L = z_n$. Cùng hàm $S$ ấy bằng không tại mọi $z_1 < z_2 < \dots$, nên $S(\lambda_n x) = 0$ ở mọi chỗ $\lambda_n x = z_k$. Trên sợi xích $x < L$, nên $z_k < z_n$ và $k = 1, \dots, n - 1$. Các nút nằm tại $x/L = z_k/z_n$.

(b) Mode 3 có $x/L = 1{,}4458/18{,}7218 = 0{,}0772$ và $7{,}6178/18{,}7218 = 0{,}4069$. Trên sợi xích dài \qty{80}{cm}, đó là \qty{6.18}{cm} và \qty{32.55}{cm}.

(c) $f_3 = \sqrt{\qty{9.81}{m/s^2} \times 18{,}7218/\qty{0.80}{m}}/(2\pi) = \qty{2.4115}{Hz}$, tức $144{,}7$ dao động mỗi phút. Muốn đẩy mỗi nhịp một lần thì đặt máy đếm nhịp khoảng $145$ nhịp mỗi phút.

(d) Mode 3 dao động nhanh hơn, nên mỗi lần đẩy phải nhanh hơn và nhỏ hơn để giữ dạng sạch, và dao động tắt sớm hơn khi tay dừng. Nút dưới của nó chỉ cách đầu xích \qty{6}{cm}, nên đầu xích đung đưa đi sát qua nút và làm số đọc bị nhoè. Ở 30 khung hình mỗi giây, một dao động của mode 3 chỉ kéo dài $12$ khung hình, so với $20$ của mode 2.
:::
