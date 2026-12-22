---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/exercises.md
source_hash: "59d75cd5"
translator: agent
reviewed_by: ""
---

## Ánh xạ và đạo hàm

::: exercise exr:anf-predict-check {level=1 kind=computation}
Quay lại hình vuông nhỏ của @fig:anf-predict, cạnh $0{,}2$ có tâm tại $1 + 0{,}5i$, và dự đoán của bạn. (a) Tìm ảnh của bốn đỉnh của nó qua $w = z^2$. (b) Tìm độ dài của bốn dây cung giữa ảnh của các đỉnh kề nhau, và so sánh trung bình của chúng với $0{,}2\,|f'(z_0)|$. (c) Tìm góc tại ảnh của đỉnh dưới bên phải giữa các dây cung đến từ hai cạnh gặp nhau ở đó. Dự đoán của bạn có đúng không?
:::

::: exercise exr:anf-inverse-circle {level=1 kind=derivation}
(a) Chỉ ra rằng ánh xạ $w = 1/z$ đưa đường tròn $|z - 1| = 1$ tới đường thẳng $\operatorname{Re} w = \tfrac{1}{2}$. Điểm nào của đường tròn không có ảnh? (b) Tìm ảnh của điểm $z = 2$ và kiểm tra rằng nó nằm trên đường thẳng. (c) Ảnh của đường thẳng $y = x$ là gì?
:::

::: exercise exr:anf-log-values {level=1 kind=computation}
Tính, dưới dạng giá trị chính: (a) $e^{0{,}1 + 0{,}2i}$; (b) $\ln(-2)$ và $\ln i$; (c) $i^i$, định nghĩa là $e^{i \ln i}$; (d) $\sqrt{-3 + 4i}$. (e) Tính $\ln(-1 + i) + \ln(-1 + i)$ và $\ln\bigl((-1 + i)^2\bigr)$, và giải thích sự khác nhau.
:::

::: exercise exr:anf-cr-test-more {level=1 kind=derivation}
Thử mỗi hàm bằng các phương trình Cauchy-Riemann, nói nó có đạo hàm ở đâu và giải tích ở đâu, và cho đạo hàm ở nơi nó tồn tại. (a) $f = x^2 + iy^2$. (b) $f = e^x(\cos y - i \sin y)$. (c) $f = 1/z$, với $z \ne 0$, có $u = x/(x^2 + y^2)$ và $v = -y/(x^2 + y^2)$.
:::

::: exercise exr:anf-exp-estimate {level=1 kind=estimation}
Một ô vuông nhỏ của lưới, cạnh $0{,}01$, nằm tại $z_0 = 2 + 0{,}5i$. Ước lượng, với $e \approx 2{,}7$ và không dùng máy tính, cạnh, góc quay và diện tích của ảnh của nó qua $w = e^z$. Sau đó tính chúng.
:::

::: exercise exr:anf-read-map {level=2 kind=data}
@fig:anf-exr-grid cho thấy một hình vuông nhỏ và ảnh của nó qua một ánh xạ giải tích mà hình không gọi tên. (a) Đọc từ các lưới tâm của ảnh, độ dài của ảnh của cạnh $h_1$ và hướng của nó, và từ chúng ước lượng $f(z_0)$ và $f'(z_0)$. (b) Ánh xạ nào trong các ánh xạ $w = iz/2$, $w = 1/z$ và $w = z^2/4$ khớp với cả hai số đọc? (c) Các cạnh của ảnh bị cong. Vì sao điều này loại trừ một ánh xạ có dạng $w = Az + B$?
:::

::: figure fig:anf-exr-grid {fig=f4-01-exr-grid width=0.8}
Ánh xạ của @exr:anf-read-map. (a) Một hình vuông cạnh $0{,}2$ có tâm tại $z_0 = 1 + i$, trên một lưới $0{,}1$, với cạnh dưới $h_1$ của nó (mũi tên). (b) Ảnh của nó qua ánh xạ, trên một lưới $0{,}05$, với ảnh của $h_1$ (mũi tên).
:::

## Các cặp điều hòa và các thế

::: exercise exr:anf-harmonic-partner {level=2 kind=derivation}
(a) Chỉ ra rằng $u = 2x - 2xy$ là điều hòa, và tìm bạn đồng hành $v$ của nó với $v(0) = 0$. (b) Viết $f = u + iv$ như một hàm của $z$. (c) Lấy $u$ làm một thế trong mặt phẳng. Tìm điểm nơi điện trường bằng không. (d) Chỉ ra rằng $u = x^2 + y^2$ không có bạn đồng hành.
:::

::: exercise exr:anf-two-wires {level=2 kind=computation}
Hai dây dài song song mang cùng điện tích $\lambda = \qty{2.0}{nC/m}$, tại $z = -a$ và $z = +a$ với $a = \qty{5.0}{cm}$ (@fig:anf-exr-field). (a) Viết thế phức của chúng. (b) Chỉ ra rằng điện trường bằng không tại gốc tọa độ. (c) Tìm điện trường tại điểm $ia$ từ @eq:anf-field, và kiểm tra nó bằng cách cộng điện trường của hai dây. (d) Hình số tám qua gốc tọa độ là một mặt đẳng thế, và trục thực và trục ảo là các đường sức. Tại gốc tọa độ, mặt đẳng thế gặp các đường sức ở góc $45^\circ$. Vì sao điều này không mâu thuẫn với @eq:anf-orthogonal?
:::

::: figure fig:anf-exr-field {fig=f4-01-exr-field width=0.8}
Hai điện tích dây có cùng điện tích, cho @exr:anf-two-wires, theo đơn vị $a$. Các đường sức rời mỗi điện tích (mũi tên), và các đường cong nét đứt là các mặt đẳng thế: các hình bầu dục nhỏ, hình số tám qua gốc tọa độ, và một hình bầu dục lớn quanh cả hai. Điện trường bằng không tại gốc tọa độ (chấm); chấm rỗng là điểm $ia$.
:::

::: exercise exr:anf-flux-jump {level=3 kind=derivation}
Với cặp điện tích dây của @eq:anf-pair, với $+\lambda$ tại $-a$ và $-\lambda$ tại $+a$: (a) Dùng $\psi$ để tìm thông lượng của $\mathbf{E}$ trên một đơn vị độ dài theo hướng $+x$ qua đoạn của trục ảo từ $0$ tới $ib$. (b) Tìm cùng thông lượng đó bằng cách lấy tích phân $E_x$ dọc theo đoạn. (c) Phần nào của thông lượng $\lambda/\varepsilon_0$ rời đường dây dương đi qua đoạn từ $0$ tới $ia$, và qua đoạn từ $-i\infty$ tới $i\infty$? Cho giá trị thứ nhất với $\lambda = \qty{2.0}{nC/m}$.
:::

::: exercise exr:anf-polar-cr {level=3 kind=derivation}
(a) Viết $z = re^{i\theta}$ và chỉ ra rằng các phương trình Cauchy-Riemann có dạng cực
$$ \frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial \theta} , \qquad \frac{\partial v}{\partial r} = -\frac{1}{r}\frac{\partial u}{\partial \theta} , $$
với $f'(z) = e^{-i\theta}(u_r + iv_r)$. (b) Dùng chúng để chỉ ra rằng $\ln z = \ln r + i\theta$ là giải tích ngoài lát cắt của nó, với $(\ln z)' = 1/z$. (c) Làm tương tự với $\sqrt{z} = \sqrt{r}\,e^{i\theta/2}$, và tìm đạo hàm của nó.
:::

## Dòng chảy, ánh xạ và mép

::: exercise exr:anf-half-body {level=2 kind=computation}
Một dòng chảy đều với $U = \qty{0.20}{m/s}$ dọc theo $x$ gặp một nguồn phát ra $m = \qty{0.020}{m^2/s}$ ở gốc tọa độ. (a) Viết thế phức và tìm điểm dừng. (b) Đường dòng qua điểm dừng ngăn chất lỏng của nguồn với chất lỏng của dòng chảy; nó là thành của một vật dài bao quanh nguồn. Tìm giá trị $\psi$ của nó, với giá trị chính của $\ln z$. (c) Tìm nửa bề rộng của vật tại $x = 0$ và bề rộng của nó ở xa phía hạ lưu.
:::

::: exercise exr:anf-lift {level=3 kind=derivation}
Với dòng chảy của @eq:anf-circulation: (a) Chỉ ra rằng tốc độ trên thành là $q = |2U\sin\theta + \Gamma/(2\pi a)|$. (b) Viết áp suất trên thành bằng định luật Bernoulli. (c) Lực trên một đơn vị chiều dài tác dụng lên hình trụ là $\mathbf{F} = -\int_0^{2\pi} p\,(\cos\theta, \sin\theta)\,a\,\mathrm{d}\theta$. Chỉ ra rằng $F_x = 0$ và $F_y = \rho U\Gamma$. (d) Tìm lực nâng trên một mét của một hình trụ bán kính \qty{5.0}{cm} trong không khí có khối lượng riêng \qty{1.20}{kg/m^3} tại $U = \qty{10}{m/s}$, với $\Gamma = 2\pi Ua$ như trong @fig:anf-circulation.
:::

::: exercise exr:anf-outside-corner {level=2 kind=computation}
Nước chảy vòng qua mặt ngoài của một bậc thềm vuông góc, nên nó lấp đầy miền $0 < \theta < 270^\circ$. (a) Chỉ ra rằng các thành $\theta = 0$ và $\theta = 270^\circ$ là các đường dòng của $\Phi = Az^{2/3}$ với một $A$ thực. (b) Tốc độ ở \qty{1.0}{cm} tới góc là \qty{0.50}{m/s}. Tìm tốc độ ở \qty{1.0}{mm} và ở \qty{0.10}{mm}. (c) Tìm áp suất ở \qty{0.10}{mm} tới góc thấp hơn áp suất ở \qty{1.0}{cm} bao nhiêu, với một dòng chảy lí tưởng có khối lượng riêng \qty{1000}{kg/m^3}. Vì sao một dòng chảy thật rời khỏi thành ở một góc như vậy?
:::

::: exercise exr:anf-joukowski-ellipse {level=1 kind=computation}
Lấy $a = \qty{1.0}{cm}$ trong @eq:anf-joukowski. (a) Tìm ảnh của đường tròn $|z| = \qty{1.25}{cm}$. (b) Dòng chảy $U(z + R^2/z)$ qua hình trụ bán kính $R = \qty{1.25}{cm}$, được ánh xạ mang đi, là dòng chảy qua hình trụ elip của (a), với cùng tốc độ $U$ ở xa. Dùng quy tắc dây chuyền của @sec:anf-conformal để tìm tốc độ ở đỉnh của elip, theo đơn vị $U$.
:::

::: exercise exr:anf-coax-field {level=2 kind=derivation}
Một cáp đồng trục có bán kính ngoài $b$ cố định và một hiệu điện thế $V$ cố định giữa các vật dẫn. (a) Chỉ ra rằng trường tại mặt của lõi là $V/\bigl(a\ln(b/a)\bigr)$. (b) Tìm bán kính $a$ làm cho trường này nhỏ nhất. (c) Với $b = \qty{1.47}{mm}$ và $V = \qty{1.0}{kV}$, tìm trường nhỏ nhất và so sánh nó với trường khi $a = \qty{0.45}{mm}$.
:::

::: exercise exr:anf-graphite-current {level=2 kind=data}
Trong @lab:anf-graphite-potential một đồng hồ mắc nối tiếp với pin đọc dòng điện $I = \qty{0.42}{mA}$. (a) Dùng ảnh của tờ giấy qua $w = \ln z$ để chỉ ra rằng điện trở của tờ giấy giữa các điện cực là $R_\mathrm{s}\ln(b/a)/2\pi$, với $R_\mathrm{s}$ là điện trở của một hình vuông của tờ giấy. (b) Tìm $R_\mathrm{s}$ từ các số đọc $V_a$ và $V_b$ của bài thực hành. (c) Dự đoán dòng điện với một đĩa bán kính \qty{1.0}{cm} và cùng hiệu điện thế giữa các điện cực.
:::

::: exercise exr:anf-strip-charge {level=3 kind=derivation}
Với dải tích điện của @eq:anf-strip: (a) Chỉ ra rằng ngay phía trên dải, tại $z = x + i0$ với $|x| < c$, $\sqrt{z^2 - c^2} = i\sqrt{c^2 - x^2}$, và tìm trường ở đó. (b) Tìm điện tích trên một đơn vị diện tích của dải, tính cả hai mặt. (c) Chỉ ra rằng tổng của nó bằng $\lambda$. (d) Với $\lambda = \qty{1.0}{nC/m}$ và $c = \qty{1.0}{cm}$, tìm nó ở giữa dải và ở \qty{0.10}{mm} tới một mép.
:::
