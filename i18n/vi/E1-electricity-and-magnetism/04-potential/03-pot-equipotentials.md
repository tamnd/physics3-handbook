---
title: Mặt đẳng thế và gradient
source: content/E1-electricity-and-magnetism/04-potential/03-pot-equipotentials.md
source_hash: "8ef133ab"
translator: agent
reviewed_by: ""
---

Bản đồ địa hình của một ngọn núi có các [đường đồng mức]{.idx}, mỗi đường ứng với một độ cao. Chỗ nào các đường nằm sát nhau thì sườn dốc, và nước chảy xuống dốc, cắt các đường ấy theo góc vuông. Bản đồ của điện thế cũng như vậy. Trong mục này ta vẽ những bản đồ như thế và đọc điện trường từ chúng.

## Mặt đẳng thế

Một mặt mà trên đó điện thế có cùng một giá trị là một **mặt đẳng thế**. Trên một hình vẽ phẳng, ta thấy các đường mà mặt đẳng thế cắt mặt phẳng hình vẽ, và ta cũng gọi các đường này là đường đẳng thế. Thường ta vẽ chúng cách nhau những bước bằng nhau của $V$, giống như bản đồ vẽ các đường đồng mức cách nhau những bước bằng nhau của độ cao.

Dịch một điện tích $q$ một đoạn nhỏ $\mathrm{d}\mathbf{l}$ dọc theo một mặt đẳng thế. Điện thế của nó không đổi, nên điện trường không sinh công trên nó: $q\mathbf{E}\cdot\mathrm{d}\mathbf{l} = 0$. Nếu $\mathbf{E} \neq \mathbf{0}$ thì đoạn dịch vuông góc với $\mathbf{E}$. Vậy:

- Tại mọi điểm, điện trường vuông góc với mặt đẳng thế.
- Theo @eq:pot-difference, điện trường hướng từ nơi điện thế cao về nơi điện thế thấp.
- Chỗ nào các mặt đẳng thế cách đều nhau theo $V$ nằm sát nhau thì điện trường mạnh.

Vì thế các đường sức điện của Chương 2 và các đường đẳng thế tạo thành một lưới những đường cong cắt nhau theo góc vuông. Với một điện tích điểm, @eq:pot-point cho thấy $V$ không đổi khi $r$ không đổi: các mặt đẳng thế là những mặt cầu bao quanh điện tích, còn đường sức là các đường thẳng hướng tâm, @fig:pot-eq-point. Những bước bằng nhau của $V$ cho các đường tròn dồn sát lại gần điện tích, nơi điện trường mạnh.

::: figure fig:pot-eq-point {fig=e1-04-eq-point width=0.8}
Các đường đẳng thế (nét đứt) và các đường sức (nét liền) của một điện tích điểm dương. Các đường đẳng thế được vẽ tại $V = 1, 2, 3, 4, 5$ và 6 theo đơn vị $kq/r_0$, ở các bán kính $r_0, r_0/2, r_0/3, \dots$. Chúng dồn sát lại gần điện tích.
:::

Với hai điện tích trở lên, các mặt đẳng thế suy ra từ @eq:pot-superposition: máy tính tính biểu thức này trên một lưới điểm dày, rồi nối các điểm có cùng $V$. @fig:pot-eq-dipole vẽ một lưỡng cực, còn @fig:pot-eq-pair vẽ hai điện tích dương bằng nhau và một cặp $+2q$, $-q$.

::: figure fig:pot-eq-dipole {fig=e1-04-eq-dipole width=1}
Các đường đẳng thế (nét đứt) và các đường sức (nét liền) của một lưỡng cực, tính từ @eq:pot-superposition và từ định luật Coulomb. Gần mỗi điện tích, các đường đẳng thế gần như là đường tròn. Mặt phẳng trung trực giữa hai điện tích là mặt đẳng thế $V = 0$, và điện trường cắt nó theo góc vuông.
:::

::: figure fig:pot-eq-pair {fig=e1-04-eq-pair width=1 interactive=equipotential-pair}
(a) Hai điện tích dương bằng nhau. Tại trung điểm giữa chúng điện trường bằng không, và đường đẳng thế đi qua điểm đó tự cắt chính nó thành hình chữ X. (b) Hai điện tích $+2q$ và $-q$. Một đường đẳng thế khép kín, $V = 0$, bao quanh $-q$. Ở xa, các đường đẳng thế trở thành những đường tròn bao quanh cả cặp, như của một điện tích $+q$ duy nhất.
:::

Hai [bản phẳng song song]{.idx} mang điện tích $+Q$ và $-Q$ tạo ra một điện trường đơn giản và hữu ích, @fig:pot-eq-plates. Giữa hai bản, các mặt đẳng thế là những mặt phẳng song song với hai bản, cách đều nhau với những bước bằng nhau của $V$, nên điện trường ở đó là đều. Gần mép, các mặt đẳng thế phình ra, và bên ngoài hai bản điện trường yếu.

::: figure fig:pot-eq-plates {fig=e1-04-eq-plates width=1}
Mặt cắt qua hai bản phẳng dài song song mang điện tích bằng nhau và trái dấu, tính từ điện thế của nhiều dải điện tích mảnh. Giữa hai bản, các đường đẳng thế (nét đứt) thẳng và cách đều nhau, các đường sức (nét liền) cũng thẳng: điện trường là đều. Ở mép, các đường cong ra ngoài, và một phần nhỏ của điện trường lọt ra phía ngoài.
:::

## Điện trường từ điện thế

Điện thế và điện trường mang cùng một thông tin. @eq:pot-difference cho $V$ từ $\mathbf{E}$. Để đi theo chiều ngược lại, ta xét một đoạn dịch nhỏ $\mathrm{d}\mathbf{l}$. Theo @eq:pot-difference, điện thế thay đổi một lượng
$$ \mathrm{d}V = -\mathbf{E}\cdot\mathrm{d}\mathbf{l} = -(E_x\,\mathrm{d}x + E_y\,\mathrm{d}y + E_z\,\mathrm{d}z) . $$
Một đoạn dịch chỉ theo $x$ cho $E_x = -\partial V/\partial x$, và tương tự với $y$ và $z$. Dùng gradient của math3:N2, Chương 4,
$$ \mathbf{E} = -\nabla V = -\left(\frac{\partial V}{\partial x}, \frac{\partial V}{\partial y}, \frac{\partial V}{\partial z}\right) . $$ {#eq:pot-gradient}
Vectơ $\nabla V$ là **gradient điện thế**. Nó chỉ theo hướng mà $V$ tăng nhanh nhất, và độ lớn của nó là tốc độ tăng đó. Vậy trên bản đồ của $V$, điện trường chỉ thẳng xuống dốc, và độ lớn của nó là độ dốc của sườn dốc đó. Trong một chiều, $E_x = -\mathrm{d}V/\mathrm{d}x$: điện trường bằng trừ hệ số góc của đồ thị $V$.

@fig:pot-hill cho thấy điều này trên một bản đồ. Các đường đẳng thế là các đường đồng mức của "ngọn đồi" $V(x, y)$. @fig:pot-gradient đọc điện trường tại một điểm $P$ trên bản đồ của một lưỡng cực, từ bước $\Delta V$ giữa hai đường và khoảng cách $\Delta s$ giữa chúng.

::: figure fig:pot-hill {fig=e1-04-hill width=1}
(a) Một ngọn đồi vẽ thành bản đồ đường đồng mức, với các mũi tên $-\nabla h$, hướng mà nước chảy. (b) Điện thế của hai điện tích $+q$ và $-q$ vẽ thành bản đồ đường đồng mức theo cùng cách, với các mũi tên $\mathbf{E} = -\nabla V$ trên một lưới. Các mũi tên cắt các đường đồng mức theo góc vuông và dài ở chỗ các đường dồn sát nhau.
:::

::: figure fig:pot-gradient {fig=e1-04-gradient width=0.8 interactive=gradient-drag}
Điện thế của một lưỡng cực vẽ thành bản đồ đường đồng mức. Tại điểm $P$, mũi tên $-\nabla V$ là điện trường. Nó vuông góc với đường đồng mức đi qua $P$, và độ dài của nó là $\Delta V/\Delta s$: bước của $V$ giữa hai đường đồng mức chia cho khoảng cách $\Delta s$ giữa chúng.
:::

::: derivation der:pot-point-field (Điện trường của điện tích điểm suy từ điện thế)
Lấy $V = kq/r$ với $r = \sqrt{x^2 + y^2 + z^2}$. Theo quy tắc đạo hàm hàm hợp,
$$ \frac{\partial}{\partial x}\frac{1}{r} = -\frac{1}{r^2}\frac{\partial r}{\partial x} = -\frac{1}{r^2}\frac{x}{r} = -\frac{x}{r^3} , $$
và tương tự với $y$ và $z$. Vậy $\nabla(1/r) = -\mathbf{r}/r^3$, và
$$ \mathbf{E} = -\nabla\frac{kq}{r} = \frac{kq\,\mathbf{r}}{r^3} = \frac{kq}{r^2}\,\hat{\mathbf{r}} , $$
chính là điện trường của điện tích điểm ở @eq:efl-point.
:::

::: lean der:pot-point-field
Lean kiểm tra phép suy ra này tại mọi điểm có $x^2 + y^2 + z^2 > 0$. Với $r = \sqrt{x^2 + y^2 + z^2}$, nó chỉ ra rằng $kq/r$ có các đạo hàm riêng $-kqx/r^3$, $-kqy/r^3$ và $-kqz/r^3$, nên $-\nabla(kq/r) = kq\mathbf{r}/r^3$. Nó cũng chỉ ra rằng $kqx/r^3 = (kq/r^2)(x/r)$, tức là thành phần $x$ của $(kq/r^2)\hat{\mathbf{r}}$.
:::

Ba điều sau về $\mathbf{E} = -\nabla V$ rất có ích:

- Chỗ $V$ bằng không, $\mathbf{E}$ không nhất thiết bằng không. Tại trung điểm giữa $+q$ và $-q$, $V = 0$, nhưng ở đó $V$ giảm rất nhanh từ phía $+q$ sang phía $-q$, nên điện trường mạnh. Đây là lời đáp cho câu hỏi thứ hai trong phần Dự đoán.
- Chỗ $\mathbf{E}$ bằng không, $V$ không nhất thiết bằng không. Tại trung điểm giữa hai điện tích bằng nhau $+q$ cách nhau $d$, $\mathbf{E} = \mathbf{0}$, nhưng $V = 2kq/(d/2) = 4kq/d$.
- Trong một miền mà $V$ không đổi thì $\mathbf{E} = \mathbf{0}$.

## Điện trường đều

Giữa hai bản phẳng song song rộng, đặt cách nhau $d$, với hiệu điện thế $\Delta V$ giữa chúng, điện trường là đều (@def:efl-uniform-field). Chọn trục $x$ hướng từ bản dương sang bản âm. Khi đó $V$ giảm theo một đường thẳng, $\mathrm{d}V/\mathrm{d}x = -\Delta V/d$, và
$$ E = \frac{\Delta V}{d} . $$ {#eq:pot-uniform}
Điện trường hướng từ bản dương sang bản âm, @fig:pot-uniform-field.

::: example ex:pot-uniform (Điện trường giữa hai bản)
Hai bản kim loại cách nhau $\qty{1.0}{cm}$ được nối với hai cực của một pin $\qty{9.0}{V}$. Điện trường giữa chúng bằng bao nhiêu? Điện trường sinh công bao nhiêu trên một electron đi từ bản âm sang bản dương?

Theo @eq:pot-uniform, $E = \qty{9.0}{V}/\qty{0.010}{m} = \qty{900}{V/m}$, hướng từ bản dương sang bản âm. Lực tác dụng lên electron, $-e\mathbf{E}$, hướng về bản dương, cùng chiều chuyển động của nó. Điện trường sinh công dương $W = -\Delta U = -(-e)(\qty{9.0}{V}) = \qty{9.0}{eV} = \qty{1.44e-18}{J}$ trên electron. Kết quả không phụ thuộc khoảng cách giữa hai bản.
:::

::: figure fig:pot-uniform-field {fig=e1-04-uniform-field width=1}
(a) Hai bản cách nhau \qty{1.0}{cm} nối với một pin \qty{9.0}{V}. Các mặt đẳng thế (nét đứt) là những mặt phẳng cách nhau từng bước \qty{1.5}{V}, và điện trường (các mũi tên) hướng từ bản dương sang bản âm. (b) Điện thế giảm theo một đường thẳng từ \qty{9.0}{V} xuống 0, với hệ số góc $-\qty{900}{V/m}$. (c) Điện trường $E_x = -\mathrm{d}V/\mathrm{d}x = \qty{900}{V/m}$ như nhau tại mọi điểm giữa hai bản.
:::

::: example ex:pot-saddle (Điện trường suy từ một điện thế cho trước)
Xét hai điện tích dương trên trục $x$ và hai điện tích âm trên trục $y$, tất cả cùng cách tâm một khoảng. Gần tâm, điện thế gần đúng bằng $V = a(x^2 - y^2)$ với $a = \qty{200}{V/m^2}$. Tìm điện trường tại điểm $(\qty{0.10}{m}, \qty{0.20}{m})$.

Theo @eq:pot-gradient,
$$ E_x = -\frac{\partial V}{\partial x} = -2ax , \qquad E_y = -\frac{\partial V}{\partial y} = 2ay . $$
Tại điểm đó, $E_x = -2 \times \qty{200}{V/m^2} \times \qty{0.10}{m} = \qty{-40}{V/m}$ và $E_y = \qty{80}{V/m}$, và độ lớn của điện trường là $\sqrt{40^2 + 80^2}\ \mathrm{V/m} = \qty{89}{V/m}$. Điện trường hướng ra xa các điện tích dương trên trục $x$ và hướng về các điện tích âm trên trục $y$, đúng như ta chờ đợi. Các đường đẳng thế là các hypebol $x^2 - y^2 = \text{hằng số}$, @fig:pot-saddle. Mặt $V$ có dạng yên ngựa: tâm là điểm cực tiểu theo $x$ và cực đại theo $y$, nên một điện tích đặt ở tâm không nằm cân bằng bền. Ở phần sau của chương này ta sẽ chứng tỏ rằng điều đó đúng với mọi điện thế trong một miền không có điện tích.
:::

::: figure fig:pot-saddle {fig=e1-04-saddle width=0.8}
Các đường đẳng thế của $V = a(x^2 - y^2)$ (các hypebol nét đứt) và điện trường $\mathbf{E} = -\nabla V$ (các mũi tên) gần tâm của bốn điện tích, dương trên trục $x$ và âm trên trục $y$. Điểm được đánh dấu là $(0{,}10;\ 0{,}20)$ m của @ex:pot-saddle.
:::

::: check chk:pot-equipotentials
1. Hai mặt đẳng thế $\qty{20}{V}$ và $\qty{22}{V}$ cách nhau $\qty{4.0}{mm}$ ở gần một điểm. Ước lượng độ lớn của điện trường ở đó, và cho biết nó hướng về phía nào.
2. Hai mặt đẳng thế có giá trị khác nhau có thể cắt nhau không? Vì sao?
3. Điện thế dọc theo một đường thẳng là $V(x) = \qty{5.0}{V/m^2} \times x^2$. Tìm $E_x$ tại $x = \qty{2.0}{m}$.
:::
