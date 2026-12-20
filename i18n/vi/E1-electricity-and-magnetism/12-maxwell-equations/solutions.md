---
title: Lời giải
source: content/E1-electricity-and-magnetism/12-maxwell-equations/solutions.md
source_hash: "fcb04487"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mxw-ready
1. $\Phi_E = Q/\varepsilon_0 = \qty{2.0e-9}{C}/\const[3]{epsilon_0} = \qty{2.3e2}{V m}$.
2. $E = Q/(\varepsilon_0 A) = \qty{1.0e-9}{C}/(\const[3]{epsilon_0} \times \qty{0.010}{m^2}) = \qty{1.1e4}{V/m}$, hướng từ bản dương sang bản âm.
3. $B = \mu_0 I/(2\pi r) = \const[3]{mu_0} \times \qty{2.0}{A}/(2\pi \times \qty{0.050}{m}) = \qty{8.0}{\mu T}$.
4. Suất điện động bằng tốc độ biến thiên của thông lượng: $\qty{3.0e-3}{Wb}/\qty{0.10}{s} = \qty{0.030}{V}$.
5. $\nabla\cdot\mathbf{F} = 1 + 1 = 2$ và $\nabla\times\mathbf{G} = (0, 0, 1 - (-1)) = (0, 0, 2)$.
:::

::: answer chk:mxw-displacement-sum
1. $I_d = C\,\mathrm{d}V/\mathrm{d}t = \qty{10e-6}{F} \times \qty{200}{V/s} = \qty{2.0}{mA}$.
2. Dòng điện tích là $I(1 - 1/4) = \qty{3.0}{mA}$ và dòng điện dịch là $I/4 = \qty{1.0}{mA}$. Tổng là \qty{4.0}{mA}.
3. Vành nằm bên ngoài tụ điện, nơi điện trường của các bản gần như bằng không. Không có thông lượng nào đi qua nó, và thông lượng không thay đổi.
:::

::: answer chk:mxw-field-between
1. Tại \qty{2.5}{cm}, ở bên trong: $B = \mu_0 I r/(2\pi R^2) = \qty{1.0}{\mu T}$. Tại \qty{10}{cm}, ở bên ngoài: $B = \mu_0 I/(2\pi r) = \qty{1.0}{\mu T}$.
2. Ở mép $B = \mu_0 I/(2\pi R)$, nên nó giảm còn một nửa.
3. Không. Điện trường giữa hai bản là $E = Q/(\varepsilon_0 A)$, không phụ thuộc vào $d$, nên tốc độ biến thiên của thông lượng là $I/\varepsilon_0$ với mọi khe.
:::

::: answer chk:mxw-integral
1. Bằng không. Các đường của $\mathbf{B}$ rời thanh nam châm qua cực bắc trở lại qua cực nam, và số đường đi vào mặt bằng số đường đi ra.
2. Độ lớn của nó là \qty{0.20}{V}. Với pháp tuyến theo quy tắc bàn tay phải dọc theo từ trường đang tăng, lưu số là \qty{-0.20}{V}.
3. Không có phương trình nào. Cả bốn đều đúng với các điện tích chuyển động, với các trường và các điện tích ở cùng một thời điểm. Định luật Coulomb chỉ đúng với các điện tích đứng yên, nhưng định luật Gauss đúng với mọi điện tích.
:::

::: answer chk:mxw-differential
1. $\nabla\times\mathbf{F} = (0, 0, \partial F_y/\partial x) = (0, 0, 2x)$.
2. $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t = (\qty{-0.30}{T/s})\,\hat{\mathbf{z}}$.
3. Có, nếu dòng điện dịch triệt tiêu dòng điện ở đó: $\varepsilon_0\,\partial\mathbf{E}/\partial t = -\mathbf{J}$, như trong chất lỏng của @ex:mxw-leaking-sphere.
:::

::: answer chk:mxw-continuity
1. $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t = \qty{-2.0}{A/m^3}$.
2. $\partial\rho/\partial t = 0$: điện tích trong mỗi đoạn dây giữ nguyên. Dòng điện ra khỏi mỗi đoạn bằng dòng điện đi vào nó.
3. Bằng không. Dòng điện tích $I$ đi ra và dòng điện dịch $I$ đi vào.
:::

## Bài tập

::: answer exr:mxw-mains-capacitor
(a) \qty{0.22}{A}. (b) \qty{0.16}{A}. (c) Cùng dòng điện đó, \qty{0.16}{A} hiệu dụng.
:::

::: solution exr:mxw-mains-capacitor
(a) Theo @eq:mxw-displacement-cv, $I_d = C\,\mathrm{d}V/\mathrm{d}t = C\omega V_0\cos\omega t$. Giá trị lớn nhất của nó là $C\omega V_0 = \qty{2.2e-6}{F} \times \qty{314}{s^-1} \times \qty{325}{V} = \qty{0.22}{A}$. (b) Với một sóng sin, giá trị hiệu dụng bằng giá trị lớn nhất chia cho $\sqrt2$: \qty{0.16}{A}. (c) Dòng điện tích dừng lại ở mỗi bản, và dòng điện dịch đi tiếp qua khe với cùng độ lớn. Vì vậy các dây mang cùng dòng điện đó, \qty{0.16}{A} hiệu dụng. Đây là lí do một tụ điện có vẻ cho dòng điện xoay chiều đi qua.
:::

::: answer exr:mxw-profile
(a) \qty{1.5}{\mu T}, \qty{6.0}{\mu T} và \qty{4.0}{\mu T}. (b) Một đường thẳng từ không đến \qty{6.0}{\mu T} ở mép, rồi giảm theo $1/r$ đến \qty{3.0}{\mu T} tại \qty{8}{cm}.
:::

::: solution exr:mxw-profile
(a) Ở bên trong, theo @eq:mxw-b-inside, $B = \mu_0 I r/(2\pi R^2)$. Tại $r = \qty{1.0}{cm}$: $\const[3]{mu_0} \times \qty{1.2}{A} \times \qty{0.010}{m}/(2\pi \times (\qty{0.040}{m})^2) = \qty{1.5e-6}{T}$. Ở mép, $r = R$: \qty{6.0}{\mu T}. Ở bên ngoài, theo @eq:mxw-b-outside, $B = \mu_0 I/(2\pi r)$: tại \qty{6.0}{cm} nó là \qty{4.0}{\mu T}. (b) Đồ thị có dạng như @fig:mxw-b-profile, với đỉnh \qty{6.0}{\mu T} tại \qty{4.0}{cm} và $B = \qty{3.0}{\mu T}$ tại \qty{8.0}{cm}, bằng nửa đỉnh ở hai lần bán kính.
:::

::: answer exr:mxw-closed-plate
(a) $-I$. (b) $\mathrm{d}\Phi_E/\mathrm{d}t = I/\varepsilon_0$ ra khỏi $S$, nên dòng điện dịch ra khỏi $S$ là $I$. (c) $-I + I = 0$. (d) Định luật Gauss và sự bảo toàn điện tích đúng với mọi mặt kín.
:::

::: solution exr:mxw-closed-plate
(a) Dây mang $I$ vào trong $S$, và không có điện tích nào khác đi qua $S$. Dòng điện ra khỏi $S$ là $-I$. (b) Theo định luật Gauss, thông lượng của $\mathbf{E}$ ra khỏi $S$ là $Q/\varepsilon_0$, với $Q$ là điện tích của bản ở bên trong. Vậy $\mathrm{d}\Phi_E/\mathrm{d}t = (\mathrm{d}Q/\mathrm{d}t)/\varepsilon_0 = I/\varepsilon_0$, và dòng điện dịch ra khỏi $S$ là $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = I$. Nó đi qua $S$ ở trong khe, nơi có điện trường. (c) Tổng dòng điện ra khỏi $S$ là $-I + I = 0$. (d) Với mọi mặt kín, định luật Gauss cho $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = \mathrm{d}Q_\text{enc}/\mathrm{d}t$, và sự bảo toàn điện tích cho $\mathrm{d}Q_\text{enc}/\mathrm{d}t = -I_\text{out}$. Vậy $I_\text{out} + \varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = 0$ với mọi mặt kín. Tổng dòng điện, kể cả dòng điện dịch, không bao giờ dồn lại ở đâu cả. Đây là @eq:mxw-continuity ở dạng tích phân.
:::

::: answer exr:mxw-crossover
(a) \qty{1.1e18}{Hz}; không. (b) Khoảng \qty{12}{MHz}. (c) Ở \qty{1}{MHz} là dòng điện tích, ở \qty{100}{MHz} là dòng điện dịch.
:::

::: solution exr:mxw-crossover
(a) $f = \qty{5.95e7}{S/m}/(2\pi \times \const[3]{epsilon_0}) = \qty{1.1e18}{Hz}$. Đây là tần số của tia X. Ở đó trường đổi chiều nhiều lần giữa hai va chạm của một electron, và độ dẫn điện khác xa giá trị của nó ở tần số thấp. Con số này chỉ cho biết rằng dòng điện dịch trong đồng là không đáng kể ở mọi tần số mà một dây dẫn mang. (b) $f = \qty{0.01}{S/m}/(2\pi \times 15 \times \const[3]{epsilon_0}) = \qty{1.2e7}{Hz}$, tức là \qty{12}{MHz}. (c) Tỉ số giữa dòng điện dịch và dòng điện tích là $f/\qty{12}{MHz}$. Ở \qty{1}{MHz} nó là 0,08, và dòng điện tích chiếm ưu thế. Ở \qty{100}{MHz} nó là 8, và dòng điện dịch chiếm ưu thế: ở đó đất giống một chất cách điện kém hơn là một chất dẫn điện kém.
:::

::: answer exr:mxw-fields
(a) $\mathbf{F}_1$: divergence 0, rôta 0. $\mathbf{F}_2$: divergence 0, rôta $(0, 0, 2)$. $\mathbf{F}_3$: divergence 2, rôta 0. (b) $\mathbf{F}_1$. (c) $\mathbf{F}_1$ với $\mathbf{J} = \mathbf{0}$, và $\mathbf{F}_2$ với $\mathbf{J} = \qty{1.6e6}{A/m^2}$ dọc theo $+z$.
:::

::: solution exr:mxw-fields
(a) Theo @eq:mxw-curl-cartesian, với một trường $(F_x, F_y, 0)$ chỉ phụ thuộc vào $x$ và $y$, rôta là $(0, 0, \partial F_y/\partial x - \partial F_x/\partial y)$. $\mathbf{F}_1$: divergence $1 - 1 = 0$, rôta $0 - 0 = 0$. $\mathbf{F}_2$: divergence $0 + 0 = 0$, rôta $1 - (-1) = 2$. $\mathbf{F}_3$: divergence $1 + 1 = 2$, rôta $0$. (b) Một điện trường tĩnh có rôta bằng không, và khi không có điện tích thì divergence cũng bằng không. Chỉ $\mathbf{F}_1$ có cả hai. $\mathbf{F}_3$ là một điện trường tĩnh trong một miền có điện tích phân bố đều $\rho = 2\varepsilon_0 \times \qty{1}{V/m^2}$, còn $\mathbf{F}_2$ không thể là điện trường tĩnh. (c) Một từ trường có divergence bằng không, nên loại $\mathbf{F}_3$. Một từ trường không đổi có $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$. $\mathbf{F}_1$ không cần dòng điện nào. $\mathbf{F}_2$ cần $\mathbf{J} = (\qty{2}{T/m})/\mu_0\,\hat{\mathbf{z}} = \qty{1.6e6}{A/m^2}\,\hat{\mathbf{z}}$, như bên trong một dây dày dọc theo $z$.
:::

::: answer exr:mxw-growing-b
(b) Theo chiều kim đồng hồ. (c) $E = \qty{0.010}{V/m}$ và suất điện động có độ lớn \qty{3.1}{mV}.
:::

::: solution exr:mxw-growing-b
(a) $\nabla\cdot\mathbf{E} = \partial(\beta y/2)/\partial x + \partial(-\beta x/2)/\partial y = 0$, và $\nabla\cdot\mathbf{B} = 0$ vì $\mathbf{B}$ như nhau ở mọi nơi. Thành phần $z$ của $\nabla\times\mathbf{E}$ là $\partial E_y/\partial x - \partial E_x/\partial y = -\beta/2 - \beta/2 = -\beta$, và các thành phần khác bằng không. Đây là $-\partial\mathbf{B}/\partial t$. Cuối cùng, $\nabla\times\mathbf{B} = \mathbf{0}$, và $\mathbf{E}$ không đổi theo thời gian, nên định luật Ampère-Maxwell đúng với $\mathbf{J} = \mathbf{0}$. (b) Tại $(r, 0, 0)$ trường là $(0, -\beta r/2, 0)$, và tại $(0, r, 0)$ nó là $(\beta r/2, 0, 0)$. Độ lớn của nó là $\beta r/2$ và nó vuông góc với bán kính. Nhìn từ trên xuống, nó quay từ $+x$ về phía $-y$: theo chiều kim đồng hồ, như định luật Lenz cho biết. (c) $E = \beta r/2 = \qty{0.40}{T/s} \times \qty{0.050}{m}/2 = \qty{0.010}{V/m}$. Suất điện động là $E \cdot 2\pi r = \qty{3.1e-3}{V}$. Theo định luật Faraday, độ lớn của nó là $\mathrm{d}\Phi_B/\mathrm{d}t = \beta\pi r^2 = \qty{0.40}{T/s} \times \pi \times (\qty{0.050}{m})^2 = \qty{3.1e-3}{V}$, như nhau.
:::

::: answer exr:mxw-continuity-wire
(a) Nó giảm với tốc độ \qty{0.10}{C/s}. (b) $\nabla\cdot\mathbf{J} = \qty{1.0e7}{A/m^3}$ và $\partial\rho/\partial t = \qty{-1.0e7}{C/(m^3 s)}$. (c) Không.
:::

::: solution exr:mxw-continuity-wire
(a) \qty{2.0}{A} đi vào đoạn dây và \qty{2.1}{A} đi ra khỏi nó. Điện tích bên trong giảm với tốc độ $\qty{2.1}{A} - \qty{2.0}{A} = \qty{0.10}{C/s}$. (b) Mật độ dòng điện tăng thêm $\qty{0.10}{A}/\qty{1.0e-6}{m^2} = \qty{1.0e5}{A/m^2}$ trên \qty{0.010}{m}, nên $\nabla\cdot\mathbf{J} = \qty{1.0e7}{A/m^3}$. Theo @eq:mxw-continuity, $\partial\rho/\partial t = -\nabla\cdot\mathbf{J} = \qty{-1.0e7}{C/(m^3 s)}$. (c) Đoạn dây trở nên mang điện âm, và điện trường của điện tích đó làm chậm dòng điện đi ra và làm nhanh dòng điện đi vào. Trong một kim loại, điều này làm đều dòng điện trong một khoảng thời gian cỡ $\varepsilon_0/\sigma$, khoảng $10^{-19}$ s đối với đồng theo ước lượng đơn giản này. Vì vậy trong một dây thật, dòng điện như nhau dọc theo cả dây, trừ những thay đổi nhanh hơn khoảng thời gian này.
:::

::: answer exr:mxw-history
Số hạng dịch rất nhỏ trong các dây kim loại, và ở bên ngoài một tụ điện nó cho cùng từ trường như dây. Tác dụng rõ ràng đầu tiên là sóng điện từ, do Hertz tạo ra năm 1888.
:::

::: solution exr:mxw-history
Các thí nghiệm thời đó dùng các dòng điện không đổi hoặc thay đổi chậm trong dây kim loại. Trong một dây, dòng điện dịch bằng khoảng $10^{-17}$ lần dòng điện tích ở \qty{50}{Hz} (@est:mxw-copper), và với những thay đổi chậm hơn thời đó, nó còn nhỏ hơn nữa. Trong một tụ điện, dòng điện dịch lớn bằng dòng điện, nhưng @eq:mxw-b-outside cho thấy rằng bên ngoài các bản, từ trường của nó là từ trường của một dây liền. Từ trường mới duy nhất nằm trong khe hẹp, nơi nó chỉ vài nanôtesla với các dòng điện thông thường (@ex:mxw-one-nanofarad). Số hạng này lộ ra ở nơi các trường thay đổi nhanh trong không gian trống: trong các sóng điện từ mà Hertz tạo ra và thu được năm 1888 (Chương 13).
:::

::: answer exr:mxw-wire-end
(b) $\mu_0 I/(2\pi s)$, từ trường của một dây dài, và không. (c) \qty{6.8}{\mu T}, \qty{4.0}{\mu T} và \qty{1.2}{\mu T}.
:::

::: hint exr:mxw-wire-end
Dùng đường tròn bán kính $s$ ở độ cao $z$ và đĩa phẳng bên trong nó, với pháp tuyến dọc theo $+z$. Theo tính đối xứng, $B$ như nhau trên cả đường tròn. Điện trường của quả cầu là $Q/(4\pi\varepsilon_0 r^2)$, hướng ra ngoài. Qua đĩa, nó cho thông lượng $(Q/2\varepsilon_0)(1 - \cos\alpha)$ nhân với một dấu, trong đó $\alpha$ là nửa góc của hình nón từ quả cầu đến đường tròn, $\cos\alpha = |z|/\sqrt{z^2 + s^2}$. Với $z > 0$ không có dây nào đi qua đĩa và chỉ dòng điện dịch được tính. Với $z < 0$ dây đi qua đĩa, và thông lượng qua đĩa hướng xuống dưới.
:::
