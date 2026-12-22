---
title: Công thức tích phân Cauchy
source: content/F4-mathematical-methods-for-physics-ii/02-contour/02-ctr-cauchy-formula.md
source_hash: "40e4a00b"
translator: agent
reviewed_by: ""
---

Thế trong một miền không có điện tích được xác định bởi các giá trị của nó trên biên của miền. Với một hàm giải tích sự kiện này có một công thức: giá trị tại một điểm bất kì bên trong một đường đi kín là một tích phân của các giá trị trên đường đi. Mục này suy ra công thức, đọc nó trên một đường tròn như một giá trị trung bình, và rút ra hai hệ quả, các đạo hàm mọi cấp và định lí Liouville.

## Giá trị bên trong từ các giá trị trên biên

Cho $f$ giải tích trên và bên trong một đường đi kín $C$, và cho $z_0$ là một điểm bên trong. Hàm $f(z)/(z - z_0)$ giải tích ở đó trừ tại $z_0$, nên theo @sec:ctr-paths đường đi có thể co lại thành một đường tròn nhỏ bán kính $r$ quanh $z_0$ mà tích phân không đổi. Trên đường tròn nhỏ viết $f(z) = f(z_0) + \bigl(f(z) - f(z_0)\bigr)$. Phần thứ nhất cho $f(z_0)\oint\mathrm{d}z/(z - z_0) = 2\pi i\,f(z_0)$ theo @eq:ctr-one-over-z. Trong phần thứ hai, $|f(z) - f(z_0)|$ không vượt quá một số $\varepsilon(r)$ tiến tới không khi $r$ co lại, vì $f$ liên tục; hàm dưới dấu tích phân có độ lớn không quá $\varepsilon/r$ và đường tròn có độ dài $2\pi r$, nên phần này không quá $2\pi\varepsilon$ và tiến tới không. Tích phân không phụ thuộc vào $r$, nên phần thứ hai bằng không, và
$$ f(z_0) = \frac{1}{2\pi i}\oint_C \frac{f(z)}{z - z_0}\,\mathrm{d}z . $$ {#eq:ctr-cauchy-formula}
Đây là *công thức tích phân Cauchy* (math3:N5). Đọc theo chiều ngược lại, nó tính các tích phân. Hàm $e^z$ giải tích ở mọi nơi, nên một vòng quanh đường tròn $|z| = 2$, đường tròn bao quanh $1$,
$$ \oint\frac{e^z}{z - 1}\,\mathrm{d}z = 2\pi i\,e^1 = 17.0795i . $$

## Giá trị trung bình trên một đường tròn

Trên một đường tròn bán kính $r$ quanh $z_0$, $z = z_0 + re^{it}$, $\mathrm{d}z = ire^{it}\,\mathrm{d}t$ và $z - z_0 = re^{it}$, nên các thừa số $re^{it}$ triệt tiêu nhau và @eq:ctr-cauchy-formula trở thành
$$ f(z_0) = \frac{1}{2\pi}\int_0^{2\pi} f\bigl(z_0 + re^{it}\bigr)\,\mathrm{d}t . $$ {#eq:ctr-mean-value}
Giá trị tại tâm là trung bình của các giá trị trên đường tròn. Phần thực của một hàm giải tích là một hàm điều hòa, một nghiệm của phương trình Laplace (@sec:anf-potentials), và phần thực của @eq:ctr-mean-value nói cùng điều đó về nó: *giá trị của một hàm điều hòa tại một điểm bằng trung bình của nó trên mọi đường tròn quanh điểm đó* nằm trong miền mà hàm điều hòa. Một thế trong mặt phẳng, trong một miền không có điện tích, có tính chất này, và nhiệt độ dừng của một tấm mỏng không có nguồn nhiệt bên trong cũng vậy, vì nó tuân theo cùng phương trình Laplace (Chương 6 suy ra điều này).

Quy tắc này có một hệ quả mà bạn có thể cảm nhận. Một hàm điều hòa không thể có cực đại hay cực tiểu bên trong miền của nó: tại một cực đại, các giá trị trên một đường tròn nhỏ quanh nó đều thấp hơn giá trị tại tâm, và trung bình của chúng không thể bằng giá trị đó. Các điểm nóng nhất và lạnh nhất của tấm nằm trên biên của nó. Một điện tích trong một trường loại này không có điểm cân bằng bền, vì thế năng của nó không có cực tiểu.

::: example ex:ctr-disc-centre (Nhiệt độ tại tâm một đĩa)
Một đĩa đồng mỏng bán kính \qty{10}{cm} được giữ ở \qty{20}{°C} dọc theo mép, trừ một cung $90^\circ$ của mép, nơi một bộ đốt nóng giữ nó ở \qty{80}{°C}. Không có nhiệt sinh ra bên trong đĩa, và các mặt của nó không mất nhiệt. Tìm nhiệt độ tại tâm ở trạng thái dừng, và nói điểm nóng nhất bên trong đĩa ở đâu.

*Ước lượng.* Một phần tư mép là nóng. Tâm sẽ ấm hơn \qty{20}{°C}, nhưng gần giá trị đó hơn là gần \qty{80}{°C}: khoảng \qty{35}{°C}.

*Lời giải.* Nhiệt độ dừng là hàm điều hòa trong đĩa, nên theo @eq:ctr-mean-value giá trị của nó tại tâm bằng trung bình của nó trên mép, đường tròn bán kính \qty{10}{cm}:
$$ T_\text{centre} = \frac{90^\circ \times \qty{80}{°C} + 270^\circ \times \qty{20}{°C}}{360^\circ} = \qty{35}{°C} . $$
Bán kính và kim loại không đóng vai trò gì. Nhiệt độ không có cực đại bên trong đĩa, nên các điểm nóng nhất là các điểm của chính cung được đốt nóng; bên trong, nhiệt độ tăng dần về phía cung (@fig:ctr-mean-value).

*Kiểm tra.* Tám cảm biến đặt cách đều quanh mép, tại $22{,}5^\circ$, $67{,}5^\circ$ và cứ thế, với cung từ $0$ tới $90^\circ$, đọc \qty{80}{°C} hai lần và \qty{20}{°C} sáu lần: trung bình là $(2 \times 80 + 6 \times 20)/8 = 35$, tính bằng \unit{°C}. Trung bình trên một đường tròn nhỏ hơn, bán kính \qty{5}{cm}, tính ở hình (b) của @fig:ctr-mean-value từ nhiệt độ bên trong, cũng là \qty{35}{°C}, đúng như @eq:ctr-mean-value đòi hỏi với mọi đường tròn quanh tâm.
:::

::: figure fig:ctr-mean-value {fig=f4-02-mean-value width=1 interactive=mean-value}
Đĩa của @ex:ctr-disc-centre. (a) Cung được đốt nóng từ $0$ tới $90^\circ$ (màu nhấn) và các đường đẳng nhiệt của nhiệt độ dừng tại 25, 30, 35, 40, 50 và \qty{60}{°C}, tính từ các giá trị trên mép (đường đẳng nhiệt \qty{35}{°C} đi qua tâm); đường tròn bán kính \qty{5}{cm} vẽ nét đứt. (b) Nhiệt độ theo góc trên mép (màu nhấn) và trên đường tròn bán kính \qty{5}{cm} (màu mực). Cả hai có trung bình \qty{35}{°C} (nét đứt), nhiệt độ tại tâm. Trong hình động, các thanh trượt đặt điểm đầu và độ dài của cung được đốt nóng, và nhiệt độ ở tâm luôn bằng trung bình trên mép.
:::

## Các đạo hàm và định lí Liouville

Biến $z_0$ chỉ xuất hiện trong @eq:ctr-cauchy-formula ở thừa số $1/(z - z_0)$, mà bạn có thể lấy đạo hàm dưới dấu tích phân bao nhiêu lần cũng được. Mỗi lần lấy đạo hàm mang thêm một lũy thừa và một thừa số:
$$ f^{(n)}(z_0) = \frac{n!}{2\pi i}\oint_C \frac{f(z)}{(z - z_0)^{n + 1}}\,\mathrm{d}z . $$ {#eq:ctr-derivatives}
Vậy một hàm có một đạo hàm phức trong một miền thì có đạo hàm mọi cấp ở đó, một tính chất mà các hàm thực không có (math3:N5). Công thức cũng chặn các đạo hàm đó. Trên một đường tròn bán kính $r$ quanh $z_0$ nơi $|f| \le M$, hàm dưới dấu tích phân của @eq:ctr-derivatives không vượt quá $M/r^{n + 1}$ và đường tròn có độ dài $2\pi r$, nên
$$ \bigl|f^{(n)}(z_0)\bigr| \le \frac{n!\,M}{r^n} . $$ {#eq:ctr-cauchy-estimate}

Bây giờ cho $f$ giải tích trên toàn mặt phẳng và bị chặn, $|f| \le M$ ở mọi nơi. Khi đó @eq:ctr-cauchy-estimate với $n = 1$ đúng với mọi bán kính $r$, và $|f'(z_0)| \le M/r$ tiến tới không khi $r$ tăng. Vậy $f' = 0$ tại mọi điểm, và $f$ là một hằng số. Đây là *định lí Liouville* (math3:N5): một hàm giải tích trên toàn mặt phẳng mà không phải hằng số thì không bị chặn. Hàm sin bị chặn bởi $1$ trên trục thực, nhưng không bị chặn trong mặt phẳng: $\sin(iy) = i\sinh y$, và $|\sin 3i| = \sinh 3 = 10{,}0179$ (@fig:ctr-sin-growth). Điều tương tự đúng với một hàm điều hòa bị chặn trên toàn mặt phẳng (math3:N5): một thế xác định trên toàn mặt phẳng, không có điện tích ở đâu cả, và luôn bị chặn thì là một hằng số, không có trường.

::: figure fig:ctr-sin-growth {fig=f4-02-sin-growth width=0.8}
Hàm sin trong mặt phẳng. (a) $|\sin z|$ dọc theo trục thực (màu mực), bị chặn bởi $1$, và dọc theo trục ảo, $|\sin iy| = \sinh|y|$ (màu nhấn), theo $x$ và theo $y$ trên cùng một trục; nó vượt $10$ tại $|y| = 3$ (chấm). (b) Các đường mức $|\sin z| = 0{,}5$, $1$, $2$ và $4$ trong dải $-\pi \le x \le \pi$, từ $|\sin z|^2 = \sin^2 x + \sinh^2 y$. Mức $0{,}5$ khép kín quanh mỗi không điểm, tại $0$ và $\pm\pi$ (chấm); mức $1$ (màu nhấn) cắt trục thực tại $\pm\pi/2$; các mức $2$ và $4$ chạy ngang qua dải ở phía trên và phía dưới trục, gợn sóng, và không quay lại.
:::

::: check chk:ctr-cauchy-formula
1. Tính $\oint\cos z/z^3\,\mathrm{d}z$ một vòng quanh đường tròn đơn vị bằng @eq:ctr-derivatives.
2. Trong một miền không có điện tích, thế trên một đường tròn bán kính \qty{5}{cm} quanh một điểm là $\phi = \qty{3.0}{V} + (\qty{0.5}{V})\cos\theta$. Thế tại tâm bằng bao nhiêu?
3. Một hàm điều hòa trên đĩa đơn vị bằng $x^2 - y^2$ trên mép của nó. Giá trị của nó tại tâm bằng bao nhiêu, và cực đại của nó trên đĩa đóng nằm ở đâu?
4. Chỉ ra rằng $e^z$ không bị chặn trong mặt phẳng, như định lí Liouville đòi hỏi, và tìm $|e^z|$ trên đường thẳng $x = 2$.
:::
