---
title: Các trường của vật lí
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/04-dvc-physics-fields.md
source_hash: "9f6cbe2b"
translator: agent
reviewed_by: ""
---

Một trường lực không có chất lưu nào chảy, nhưng divergence và rôta của @eq:dvc-div và @eq:dvc-curl được định nghĩa cho mọi trường vectơ, và ý nghĩa của chúng vẫn giữ nguyên. Divergence của một trường tại một điểm là thông lượng của nó ra khỏi một hộp nhỏ, trên một đơn vị thể tích, trong đó thông lượng của một trường qua một mặt là thành phần của trường vuông góc với mặt nhân với diện tích. Rôta là lưu số của trường quanh một vòng kín nhỏ, trên một đơn vị diện tích. Với ba trường của mục này, trường hấp dẫn, từ trường của một dây dẫn và trường của một nam châm, mỗi đạo hàm bằng không ở hầu hết mọi nơi, và những nơi nó khác không là những nơi có nguồn: khối lượng, dòng điện, và không ở đâu cả.

## Hấp dẫn

Bên ngoài một hành tinh khối lượng $M$, trường hấp dẫn là $\mathbf{g} = -GM\,\mathbf{r}/r^3$, trường của @eq:grd-gravity-field. Thành phần $x$ của nó là $-GMx/r^3$, với $r^2 = x^2 + y^2 + z^2$, và
$$ \frac{\partial}{\partial x}\,\frac{x}{r^3} = \frac{1}{r^3} - \frac{3x}{r^4}\,\frac{x}{r} = \frac{r^2 - 3x^2}{r^5} . $$
Các số hạng theo $y$ và $z$ có cùng dạng với $x$ được thay thế, và ba số hạng cộng lại bằng $(3r^2 - 3r^2)/r^5 = 0$. Vậy bên ngoài hành tinh $\nabla \cdot \mathbf{g} = 0$: trường yếu dần theo khoảng cách, nhưng mọi hộp nhỏ trong không gian trống cho đi ra đúng bằng thông lượng nó nhận vào. Các đường sức đi qua một hộp nhỏ đều đến từ hành tinh. Trường hướng về tâm và độ lớn của nó chỉ phụ thuộc vào $r$, nên theo lập luận của @sec:dvc-examples rôta của nó bằng không, cả bên trong lẫn bên ngoài hành tinh.

Bên trong một hành tinh có khối lượng riêng đều $\rho$, chỉ khối lượng bên trong bán kính $r$ kéo một vật tại $r$ về phía tâm, còn khối lượng ở xa hơn kéo đều theo mọi hướng và không đóng góp gì; Chương 8 chỉ ra vì sao. Khối lượng bên trong $r$ là $\tfrac43\pi r^3\rho$, nên trường là
$$ \mathbf{g} = -\frac{G \cdot \tfrac43\pi r^3\rho}{r^3}\,\mathbf{r} = -\tfrac43\pi G\rho\,\mathbf{r} . $$ {#eq:dvc-g-inside}
Đây là giếng $-c\,\mathbf{r}$ trong ba chiều, với $c = \tfrac43\pi G\rho$, và theo @ex:dvc-cloud divergence của nó là $-3c$:
$$ \nabla \cdot \mathbf{g} = -4\pi G\rho . $$ {#eq:dvc-div-g}
Divergence của trường hấp dẫn bằng không ở nơi không có khối lượng và bằng $-4\pi G$ nhân với khối lượng riêng ở nơi có khối lượng. Khối lượng là một giếng của trường, và cường độ của giếng tại một điểm tỉ lệ với khối lượng riêng ở đó. Điều này đúng tại mỗi điểm với mọi phân bố khối lượng, không chỉ với một hành tinh đều; đó là định luật hấp dẫn dưới dạng của Gauss, mà Chương 8 sẽ rút ra.

@fig:dvc-planet cho thấy hai vùng. Bên trong, các mũi tên ngắn dần về phía tâm và các hộp nhận vào nhiều hơn cho ra; bên ngoài, các mũi tên ngắn dần ra phía ngoài và các hộp cân bằng.

::: figure fig:dvc-planet {fig=f3-06-planet width=1}
(a) Trường hấp dẫn của một hành tinh có khối lượng riêng đều, bên trong và bên ngoài. (b) Độ lớn $g$ của trường theo khoảng cách $r$ tới tâm: nó tăng theo $r$ bên trong và giảm theo $1/r^2$ bên ngoài. (c) Divergence $\nabla \cdot \mathbf{g}$ theo $r$: $-4\pi G\rho$ bên trong và bằng không bên ngoài.
:::

::: example ex:dvc-planet (Khối lượng riêng của Trái Đất từ trường của nó)
Coi Trái Đất như một quả cầu có khối lượng riêng đều với bán kính trung bình $R = \const{R_E_mean}$ và trường $g = \const{g}$ tại bề mặt. Tìm divergence của trường bên trong bề mặt, sát bề mặt, và khối lượng riêng mà nó cho. So sánh với khối lượng riêng trung bình tính từ $GM = \const{GM_E}$.

*Ước lượng.* Trường giảm từ $g$ ở bề mặt xuống không ở tâm trên quãng bán kính, nên các đạo hàm của nó vào cỡ $g/R$, khoảng \qty{1.5e-6}{s^{-2}}; ba đạo hàm cộng lại vào cỡ \qty{5e-6}{s^{-2}}. Khối lượng riêng của đá vào khoảng \qty{3000}{kg/m^3}, và bên trong Trái Đất có sắt, nên câu trả lời sẽ là vài nghìn.

*Divergence.* Theo @eq:dvc-g-inside, $g = \tfrac43\pi G\rho\,R$ tại bề mặt, nên $c = g/R$ và
$$ \nabla \cdot \mathbf{g} = -\frac{3g}{R} = -\frac{3\,(\const{g})}{\const{R_E_mean}} = \qty{-4.619e-6}{s^{-2}} . $$
*Khối lượng riêng.* Theo @eq:dvc-div-g, với $G = \const{G}$,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{3g}{4\pi G R} = \qty{5508}{kg/m^3} . $$
*So sánh.* Khối lượng là $M = GM/G$, và khối lượng riêng trung bình là $M/(\tfrac43\pi R^3) = 3\,GM/(4\pi G R^3) = \qty{5513}{kg/m^3}$. Hai giá trị khác nhau 0,1 phần trăm, vì trường tại bề mặt không đúng bằng $\const{g}$: nó là $GM/R^2 = \qty{9.820}{m/s^2}$ với một quả cầu không quay.

*Kiểm tra.* Câu trả lời vào khoảng hai lần khối lượng riêng của đá bề mặt, như lõi sắt đòi hỏi. Trái Đất không đều: khối lượng riêng của nó tăng dần về phía tâm, nên divergence của trường tại một điểm bên trong là $-4\pi G$ nhân với khối lượng riêng ở đó, có độ lớn nhỏ hơn giá trị này trong lớp vỏ và lớn hơn gần tâm. Phép tính cho khối lượng riêng trung bình, không phải khối lượng riêng của đá dưới chân bạn.
:::

## Từ trường của một dây dẫn

Một dây dẫn thẳng dài mang dòng điện $I$. Bên ngoài dây, từ trường đi quanh nó theo các đường tròn, với độ lớn
$$ B = \frac{\mu_0 I}{2\pi r} , $$ {#eq:dvc-wire-outside}
trong đó $r$ là khoảng cách tới trục và $\mu_0 = \const{mu_0}$, trường của vật lí phổ thông (S15). Hướng tuân theo quy tắc bàn tay phải: với ngón cái dọc theo dòng điện, các ngón tay cong theo trường. Đây là dòng xoáy của @eq:dvc-vortex với $\Gamma = \mu_0 I$. Vậy bên ngoài dây rôta của $\mathbf{B}$ bằng không, và lưu số quanh mọi vòng kín bao quanh dây một lần là $\mu_0 I$.

Bên trong một dây dẫn bán kính $a$ với dòng điện phân bố đều trên tiết diện, mật độ dòng điện là $J = I/(\pi a^2)$, và chỉ dòng điện bên trong bán kính $r$ tạo ra trường tại $r$, như Chương 8 chỉ ra. Dòng điện đó là $J\pi r^2$, và trường là
$$ B = \frac{\mu_0 J \pi r^2}{2\pi r} = \frac{\mu_0 J}{2}\,r . $$
Đây là một chuyển động quay như vật rắn với $\Omega = \mu_0 J/2$, và theo @ex:dvc-rigid rôta của nó là $2\Omega$:
$$ \nabla \times \mathbf{B} = \mu_0 \mathbf{J} , $$ {#eq:dvc-curl-b}
dọc theo dây, theo chiều của dòng điện. Trường của một dây dẫn là dòng xoáy Rankine của @fig:dvc-rankine, với dây là lõi của nó. Rôta của từ trường bằng không ở nơi không có dòng điện và bằng $\mu_0$ nhân với mật độ dòng điện ở nơi có dòng điện; đây là định luật Ampère cho các trường không đổi theo thời gian, và Chương 8 nối nó với lưu số quanh một vòng kín có kích thước bất kì.

::: example ex:dvc-wire (Trường bên trong và quanh một dây dẫn)
Một dây đồng bán kính $a = \qty{1.0}{mm}$ mang $I = \qty{10}{A}$, phân bố đều trên tiết diện. Tìm rôta của từ trường bên trong dây, và trường tại bề mặt dây và ở cách trục \qty{1.0}{cm} (@fig:dvc-wire).

*Ước lượng.* \qty{10}{A} qua khoảng \qty{3}{mm^2} là khoảng \qty{3}{A/mm^2}, hay \qty{3e6}{A/m^2}. Rôta bằng $\mu_0$ nhân với giá trị đó, vài tesla trên mét.

*Rôta.* Mật độ dòng điện là
$$ J = \frac{I}{\pi a^2} = \frac{\qty{10}{A}}{\pi(\qty{1.0e-3}{m})^2} = \qty{3.183e6}{A/m^2} , $$
và theo @eq:dvc-curl-b
$$ |\nabla \times \mathbf{B}| = \mu_0 J = \qty{4.00}{T/m} $$
tại mọi điểm bên trong dây, dọc theo dòng điện.

*Trường.* Tại bề mặt, theo @eq:dvc-wire-outside, $B = \mu_0 I/(2\pi a) = \qty{2.0}{mT}$, và ở \qty{1.0}{cm} nó nhỏ hơn mười lần, \qty{0.20}{mT}, với rôta bằng không.

*Kiểm tra.* Bên trong, $B = \tfrac12\mu_0 J r$, tại $r = a$ là $\tfrac12(\qty{4.00}{T/m})(\qty{1.0e-3}{m}) = \qty{2.0}{mT}$: hai công thức gặp nhau tại bề mặt. Trường ở \qty{1.0}{cm} bằng bốn lần trường của Trái Đất, khoảng \qty{50}{\mu T}, đó là lí do một la bàn gần một dây có dòng điện bị quay.
:::

::: figure fig:dvc-wire {fig=f3-06-wire width=1}
Từ trường của một dây dẫn có dòng điện đi ra khỏi trang giấy. (a) Trường bên trong và bên ngoài dây, trong mặt phẳng vuông góc với dây, với một bánh xe cánh gạt bên trong và một bên ngoài. (b) Độ lớn $B$ của trường theo khoảng cách tới trục. (c) Rôta của trường theo khoảng cách: $\mu_0 J$ bên trong dây và bằng không bên ngoài.
:::

## Trường của một nam châm

Một nam châm nhỏ, hay một vòng dòng điện nhỏ, có trường của một lưỡng cực từ. Với mômen từ $\mathbf{m}$ dọc theo $z$, tại gốc tọa độ, trường tại điểm $\mathbf{r}$ là
$$ \mathbf{B} = \frac{\mu_0 m}{4\pi}\,\frac{3xz\,\hat{\mathbf{x}} + 3yz\,\hat{\mathbf{y}} + (3z^2 - r^2)\,\hat{\mathbf{z}}}{r^5} , $$ {#eq:dvc-dipole}
trường mà một vòng dòng điện nhỏ tạo ra ở những khoảng cách lớn hơn nhiều so với vòng. Trên trục, tại $x = y = 0$, nó là $\mu_0 m/(2\pi z^3)$ dọc theo $z$, và nó giảm theo lập phương của khoảng cách. Một nam châm neodymium nhỏ với $m = \qty{0.50}{A.m^2}$ tạo ra \qty{0.80}{mT} ở \qty{5.0}{cm} trên trục của nó, và \qty{0.10}{mT} ở \qty{10}{cm}, gấp đôi trường của Trái Đất.

::: example ex:dvc-dipole (Divergence của trường của một nam châm)
Chứng tỏ rằng trường của @eq:dvc-dipole có divergence bằng không ở mọi nơi ngoài lưỡng cực. Sau đó, với nam châm có $m = \qty{0.50}{A.m^2}$, tìm ba số hạng của divergence tại điểm cách nó \qty{5.0}{cm} trên trục của nó.

*Ước lượng.* Các đường sức của một nam châm rời đầu bắc và trở về đầu nam của nó; bên ngoài, chúng không bắt đầu cũng không kết thúc. Vậy divergence sẽ bằng không, và ba số hạng sẽ triệt tiêu nhau.

*Các số hạng.* Viết $k = \mu_0 m/4\pi$. Với $\partial r/\partial x = x/r$ và quy tắc cho $r^{-5}$,
$$ \frac{\partial B_x}{\partial x} = k\left(\frac{3z}{r^5} - \frac{15x^2 z}{r^7}\right) , \qquad \frac{\partial B_y}{\partial y} = k\left(\frac{3z}{r^5} - \frac{15y^2 z}{r^7}\right) . $$
Với $B_z$, viết $3z^2 - r^2 = 2z^2 - x^2 - y^2$, để
$$ \frac{\partial B_z}{\partial z} = k\left(\frac{4z}{r^5} - \frac{5z(2z^2 - x^2 - y^2)}{r^7}\right) . $$
*Tổng.* Ba số hạng cộng lại bằng
$$ \nabla \cdot \mathbf{B} = k\,\frac{10z\,r^2 - 15x^2 z - 15y^2 z - 10z^3 + 5x^2 z + 5y^2 z}{r^7} = k\,\frac{10z\,(r^2 - x^2 - y^2 - z^2)}{r^7} = 0 . $$
*Trên trục.* Tại $x = y = 0$, $z = \qty{0.050}{m}$, các số hạng là $\partial B_x/\partial x = \partial B_y/\partial y = 3k/z^4$ và $\partial B_z/\partial z = -6k/z^4$. Với $k = \qty{5.000e-8}{T.m^3}$ và $z^4 = \qty{6.25e-6}{m^4}$, điều này cho $\partial B_x/\partial x = \partial B_y/\partial y = \qty{0.0240}{T/m}$ và $\partial B_z/\partial z = \qty{-0.0480}{T/m}$.

*Kiểm tra.* Trên trục $B_z = 2k/z^3$, và đạo hàm của nó dọc theo $z$ là $-6k/z^4$, tức là $-3B_z/z = -3(\qty{0.80}{mT})/(\qty{0.050}{m}) = \qty{-0.048}{T/m}$. Trường yếu dần dọc theo trục, và các đường sức tỏa ra hai bên đúng bằng lượng đó: hai số hạng theo phương ngang bù lại.
:::

Trường của một nam châm không có divergence tại bất kì điểm nào bên ngoài nam châm, và bên trong cũng không. Một nam châm được tạo bởi nhiều vòng dòng điện nhỏ trong các nguyên tử của nó, mỗi vòng có một trường lưỡng cực, và trường của một vòng dòng điện có divergence bằng không ở mọi nơi, kể cả tại dây. Các đường sức của một thanh nam châm không bắt đầu tại cực bắc của nó: chúng chạy xuyên qua nam châm từ đầu nam tới đầu bắc và khép kín (@fig:dvc-dipole). Với mọi từ trường,
$$ \nabla \cdot \mathbf{B} = 0 . $$ {#eq:dvc-div-b}
Chưa ai tìm thấy một điện tích từ, một điểm nơi các đường sức của $\mathbf{B}$ bắt đầu. Trường của một thanh nam châm có rôta, trên mặt bên của nam châm, nơi các dòng điện của các nguyên tử cộng lại thành một dòng điện chạy quanh nó; bên ngoài nam châm rôta bằng không.

::: figure fig:dvc-dipole {fig=f3-06-dipole width=1}
(a) Các đường sức của một thanh nam châm ngắn, bên ngoài và bên trong: chúng khép kín qua nam châm. (b) Một hộp nhỏ ở đầu bắc của nam châm, một nửa nằm bên trong: số đường sức đi vào qua các mặt bên trong nam châm bằng số đường đi ra qua các mặt bên ngoài.
:::

::: check chk:dvc-physics-fields
1. Tìm divergence của trường hấp dẫn bên trong một hành tinh có khối lượng riêng đều \qty{3000}{kg/m^3}.
2. Một dây dẫn bán kính \qty{0.50}{mm} mang \qty{2.0}{A}. Tìm rôta của từ trường bên trong nó.
3. Trên trục của một nam châm, trường giảm từ \qty{0.80}{mT} xuống \qty{0.10}{mT} giữa \qty{5.0}{cm} và \qty{10}{cm}. Điều này có nghĩa là trường có divergence âm ở đó không? Giải thích.
:::
