---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/02-contour/exercises.md
source_hash: "3a845951"
translator: agent
reviewed_by: ""
---

## Đường đi và công thức Cauchy

::: exercise exr:ctr-predict-check {level=1 kind=computation}
Quay lại @fig:ctr-predict và dự đoán của bạn cho hình vuông có các đỉnh $2 \pm i$ và $4 \pm i$, hình vuông để $0$ ở bên ngoài. (a) Với mỗi cạnh, tìm phần ảo của $\int\mathrm{d}z/z$ dọc theo nó, góc mà $z$ quay được, đi ngược chiều kim đồng hồ từ đỉnh dưới bên phải. (b) Tìm phần thực của mỗi cạnh, độ biến thiên của $\ln|z|$. (c) Cộng chúng lại. Dự đoán của bạn có đúng không?
:::

::: exercise exr:ctr-path-parabola {level=1 kind=computation}
(a) Tính $\int z^2\,\mathrm{d}z$ và $\int\bar{z}\,\mathrm{d}z$ từ $0$ tới $1 + i$ dọc parabol $y = x^2$, với $z(t) = t + it^2$. (b) So sánh chúng với các giá trị của đường đi thẳng và đường đi gấp khúc của @fig:ctr-paths. (c) Chứng tỏ bằng @eq:ctr-two-line-integrals và định lí Green rằng $\oint\bar{z}\,\mathrm{d}z = 2iA$ quanh một đường đi khép kín ngược chiều kim đồng hồ bao một diện tích $A$, và kiểm tra điều đó trên vòng đi ra theo parabol và quay về theo đường đi thẳng.
:::

::: exercise exr:ctr-cauchy-integrals {level=1 kind=computation}
Tính mỗi tích phân, một vòng ngược chiều kim đồng hồ, bằng công thức Cauchy @eq:ctr-cauchy-formula hoặc @eq:ctr-derivatives. (a) $\oint z^2/(z - i)\,\mathrm{d}z$ quanh $|z| = 2$. (b) $\oint\sin z/z^2\,\mathrm{d}z$ quanh $|z| = 1$. (c) $\oint\mathrm{d}z/(z^2 - 1)$ quanh $|z - 1| = 1$. (d) Tích phân như ở (c) quanh $|z| = 3$.
:::

::: exercise exr:ctr-flow-loops {level=2 kind=derivation}
Một dòng chảy phẳng có thế phức $\Phi = Uz + (m/2\pi)\ln(z - 1) - (i\Gamma/2\pi)\ln(z + 1)$, một dòng đều với một nguồn tại $1$ và một xoáy tại $-1$. (a) Tính $\oint\Phi'\,\mathrm{d}z$ một vòng ngược chiều kim đồng hồ quanh mỗi đường tròn $|z - 1| = \tfrac{1}{2}$, $|z + 1| = \tfrac{1}{2}$ và $|z| = 2$, và đọc lưu số và thông lượng đi ra của mỗi vòng theo @sec:ctr-paths. (b) Chứng tỏ rằng quanh $|z| = \tfrac{1}{2}$ cả hai đều bằng không, và cho biết định lí nào cho điều này mà không cần tính.
:::

::: exercise exr:ctr-mean-potential {level=2 kind=data}
Tám đầu dò trên một đường tròn bán kính \qty{2.00}{cm}, tại các góc $\theta = 0$, $45^\circ$, $\ldots$, $315^\circ$ tính từ trục $x$, đọc thế của một trường phẳng trong một miền không có điện tích: 6,35, 5,28, 4,05, 3,59, 3,95, 4,72, 5,65 và 6,41, tính bằng \unit{V}. (a) Tìm thế tại tâm. (b) Một hàm điều hòa quanh tâm có dạng $\phi = \phi_0 + \sum_{n \ge 1} r^n(A_n\cos n\theta + B_n\sin n\theta)$, với $A_1 = \partial\phi/\partial x$ và $B_1 = \partial\phi/\partial y$ tại tâm. Dùng các tổng $(2/8)\sum\phi\cos\theta$ và $(2/8)\sum\phi\sin\theta$ trên các đầu dò để tìm điện trường $\mathbf{E} = -\nabla\phi$ tại tâm, độ lớn và hướng của nó.
:::

::: exercise exr:ctr-liouville {level=3 kind=derivation}
(a) Cho $f$ giải tích trên toàn mặt phẳng với $|f(z)| \le A|z| + B$ với các hằng số $A$ và $B$ nào đó. Chứng tỏ rằng $f(z) = c_0 + c_1 z$. (b) Chứng tỏ rằng $|\cos(iy)| = \cosh y$, và tìm hai điểm trên trục ảo nơi $|\cos z| = 10$. Vì sao định lí Liouville đòi hỏi phải có những điểm như vậy?
:::

## Thặng dư và tích phân thực

::: exercise exr:ctr-residue-practice {level=1 kind=computation}
Tìm các thặng dư. (a) $z/\bigl((z - 1)(z - 2)\bigr)$ tại $1$ và tại $2$. (b) $e^z/z^3$ tại $0$. (c) $1/(z^4 + 1)$ tại $e^{i\pi/4}$. (d) $\cot z = \cos z/\sin z$ tại $0$.
:::

::: exercise exr:ctr-arc-estimate {level=1 kind=estimation}
Với $\int\mathrm{d}x/(1 + x^2)^2$ của @ex:ctr-lorentz-square, hãy ước lượng không dùng máy tính độ lớn lớn nhất mà phần của nửa đường tròn bán kính $R = 10$ có thể có. Sau đó tính nó từ $\int\mathrm{d}x/(1 + x^2)^2 = \tfrac{1}{2}\bigl(\arctan x + x/(1 + x^2)\bigr)$, và so sánh.
:::

::: exercise exr:ctr-quartic {level=2 kind=computation}
(a) Tìm bốn cực điểm của $1/(1 + z^4)$, và hai cực điểm trong nửa mặt phẳng trên. (b) Tính $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^4)$ bằng thặng dư. (c) Chặn phần của nửa đường tròn bán kính $R = 3$.
:::

::: exercise exr:ctr-read-poles {level=2 kind=data}
@fig:ctr-exr-poles cho thấy một hàm $f$ giải tích trên mặt phẳng trừ tại hai cực điểm. (a) Đọc từ hình (a) vị trí của các cực điểm. (b) Đọc từ hình (b) cấp của mỗi cực điểm, và độ lớn $|a_{-p}|$ của hệ số thấp nhất trong chuỗi Laurent của nó, từ $|f| \approx |a_{-p}|/s^p$ tại $s$ nhỏ. (c) Chứng tỏ rằng $f = 1/\bigl((z - 1)(z + 1)^2\bigr)$ khớp với (a) và (b), và tìm các thặng dư của nó. (d) Tính $\oint f\,\mathrm{d}z$ một vòng ngược chiều kim đồng hồ quanh đường tròn nét đứt $|z - 1| = 1$ và quanh $|z| = 3$.
:::

::: figure fig:ctr-exr-poles {fig=f4-02-exr-poles width=1}
Hàm của @exr:ctr-read-poles. (a) Các đường mức $|f| = 0{,}5$, $1$, $2$, $4$ và $8$ trong mặt phẳng, và đường tròn $|z - 1| = 1$ (nét đứt). (b) $|f|$ theo khoảng cách $s$ từ mỗi cực điểm dọc trục thực, về phía xa cực điểm kia, trên các thang lôgarit: từ cực điểm bên phải (màu mực) và từ cực điểm bên trái (màu nhấn), với một lưới tại các lũy thừa của 10.
:::

::: exercise exr:ctr-shifted-lorentz {level=3 kind=derivation}
Một vạch có nửa bề rộng $a$ nằm tại $x = b$. (a) Với $k > 0$, chứng tỏ rằng
$$ \int_{-\infty}^{\infty}\frac{\cos kx}{(x - b)^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-ka}\cos kb , \qquad \int_{-\infty}^{\infty}\frac{\sin kx}{(x - b)^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-ka}\sin kb . $$
(b) Tính cả hai với $a = 0{,}5$, $b = 2$ và $k = 1$. (c) Giải thích vì sao tích phân thứ nhất âm mặc dù vạch dương ở mọi nơi.
:::
