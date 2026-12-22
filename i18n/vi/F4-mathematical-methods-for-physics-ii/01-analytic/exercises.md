---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/exercises.md
source_hash: "336f5f93"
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
