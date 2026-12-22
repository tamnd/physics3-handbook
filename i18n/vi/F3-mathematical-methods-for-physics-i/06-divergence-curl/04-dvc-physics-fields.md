---
title: Các trường của vật lí
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/04-dvc-physics-fields.md
source_hash: "e4450465"
translator: agent
reviewed_by: ""
---

Một hòn đá treo trên sợi dây chỉ về phía Trái Đất, và kim la bàn quay đi khi ở gần một dây có dòng điện. Không có gì chảy từ Trái Đất đến hòn đá hay chảy quanh sợi dây dẫn. Nhưng cả hai trường đều có một mũi tên tại mỗi điểm, và @eq:dvc-div và @eq:dvc-curl chỉ cần có vậy. Với một trường như thế, "lượng chảy" qua một mặt là thành phần của trường vuông góc với mặt nhân với diện tích, gọi là thông lượng. Divergence là thông lượng ra khỏi một hộp nhỏ, tính trên một đơn vị thể tích. Rôta là lưu số của trường quanh một vòng kín nhỏ, tính trên một đơn vị diện tích.

Biết hai đạo hàm này thì được gì? Chúng chỉ cho bạn nguồn của trường nằm ở đâu. Mục này tính chúng cho trường hấp dẫn, cho từ trường của một dây dẫn và cho trường của một nam châm. Ở hầu hết mọi nơi, chúng bằng không. Divergence của trường hấp dẫn khác không ở nơi có khối lượng, rôta của từ trường khác không ở nơi có dòng điện, còn divergence của từ trường bằng không ở mọi nơi.

## Hấp dẫn

Giả sử bạn đo được trường hấp dẫn tại mọi điểm nhưng không nhìn thấy khối lượng nào. Divergence cho bạn biết khối lượng nằm ở đâu. Hãy bắt đầu từ bên ngoài một hành tinh khối lượng $M$, nơi trường là $\mathbf{g} = -GM\,\mathbf{r}/r^3$ (@eq:grd-gravity-field). Thành phần $x$ của trường là $-GMx/r^3$, với $r^2 = x^2 + y^2 + z^2$, và
$$ \frac{\partial}{\partial x}\,\frac{x}{r^3} = \frac{1}{r^3} - \frac{3x}{r^4}\,\frac{x}{r} = \frac{r^2 - 3x^2}{r^5} . $$
Các số hạng theo $y$ và $z$ có cùng dạng, thay $x$ bằng $y$ và $z$, và tổng của ba số hạng là $(3r^2 - 3r^2)/r^5 = 0$. Vậy bên ngoài hành tinh $\nabla \cdot \mathbf{g} = 0$. Càng ra xa trường càng yếu, nhưng với mọi hộp nhỏ trong không gian trống, thông lượng đi ra bằng thông lượng đi vào. Trường hướng về tâm và có độ lớn chỉ phụ thuộc vào $r$. Theo lập luận của @sec:dvc-examples, rôta của nó bằng không, cả bên trong lẫn bên ngoài hành tinh.

Bây giờ hãy đi vào bên trong một hành tinh có khối lượng riêng đều $\rho$. Chỉ phần khối lượng bên trong bán kính $r$ kéo một vật tại $r$ về phía tâm. Lực hút của các phần ở xa tâm hơn triệt tiêu nhau, và Chương 8 chỉ ra vì sao. Khối lượng bên trong $r$ là $\tfrac43\pi r^3\rho$, nên trường là
$$ \mathbf{g} = -\frac{G \cdot \tfrac43\pi r^3\rho}{r^3}\,\mathbf{r} = -\tfrac43\pi G\rho\,\mathbf{r} . $$ {#eq:dvc-g-inside}
Đây là giếng $-c\,\mathbf{r}$ trong ba chiều, với $c = \tfrac43\pi G\rho$, và theo @ex:dvc-cloud divergence của nó là $-3c$:
$$ \nabla \cdot \mathbf{g} = -4\pi G\rho . $$ {#eq:dvc-div-g}
Divergence của trường hấp dẫn bằng không ở nơi không có khối lượng và bằng $-4\pi G$ nhân với khối lượng riêng ở nơi có khối lượng. Khối lượng là một giếng của trường, và cường độ của giếng tại một điểm tỉ lệ với khối lượng riêng ở đó. Điều này đúng tại mỗi điểm với mọi phân bố khối lượng, không chỉ với một hành tinh có khối lượng riêng đều. Đó là định luật hấp dẫn viết dưới dạng của Gauss, mà Chương 8 sẽ rút ra.

@fig:dvc-planet cho thấy hai vùng. Bên trong, càng gần tâm mũi tên càng ngắn, và thông lượng vào một hộp lớn hơn thông lượng ra. Bên ngoài, càng ra xa mũi tên càng ngắn, và ở mỗi hộp hai thông lượng bằng nhau.

::: figure fig:dvc-planet {fig=f3-06-planet width=1}
(a) Trường hấp dẫn của một hành tinh có khối lượng riêng đều, bên trong và bên ngoài. (b) Độ lớn $g$ của trường theo khoảng cách $r$ tới tâm: nó tăng theo $r$ bên trong và giảm theo $1/r^2$ bên ngoài. (c) Divergence $\nabla \cdot \mathbf{g}$ theo $r$: $-4\pi G\rho$ bên trong và bằng không bên ngoài.
:::

::: example ex:dvc-planet (Tính khối lượng riêng của Trái Đất từ trường hấp dẫn)
Coi Trái Đất là một quả cầu có khối lượng riêng đều với bán kính trung bình $R = \const{R_E_mean}$ và trường $g = \const{g}$ tại bề mặt. Tìm divergence của trường ở ngay dưới bề mặt, và khối lượng riêng suy ra từ đó. So sánh với khối lượng riêng trung bình tính từ $GM = \const{GM_E}$.

*Ước lượng.* Từ bề mặt vào đến tâm, trường giảm từ $g$ xuống không, nên các đạo hàm của nó vào cỡ $g/R$, khoảng \qty{1.5e-6}{s^{-2}}. Ba đạo hàm cộng lại vào cỡ \qty{5e-6}{s^{-2}}. Khối lượng riêng của đá vào khoảng \qty{3000}{kg/m^3}, và bên trong Trái Đất có sắt, nên kết quả phải là vài nghìn.

*Divergence.* Theo @eq:dvc-g-inside, $g = \tfrac43\pi G\rho\,R$ tại bề mặt, nên $c = g/R$ và
$$ \nabla \cdot \mathbf{g} = -\frac{3g}{R} = -\frac{3\,(\const{g})}{\const{R_E_mean}} = \qty{-4.619e-6}{s^{-2}} . $$
*Khối lượng riêng.* Theo @eq:dvc-div-g, với $G = \const{G}$,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{3g}{4\pi G R} = \qty{5508}{kg/m^3} . $$
*So sánh.* Khối lượng là $M = GM/G$, và khối lượng riêng trung bình là $M/(\tfrac43\pi R^3) = 3\,GM/(4\pi G R^3) = \qty{5513}{kg/m^3}$. Hai giá trị khác nhau 0,1 phần trăm, vì trường tại bề mặt không đúng bằng $\const{g}$: với một quả cầu không quay, nó là $GM/R^2 = \qty{9.820}{m/s^2}$.

*Kiểm tra.* Kết quả vào khoảng hai lần khối lượng riêng của đá bề mặt, hợp lí với một quả cầu có lõi sắt. Trái Đất thật không đều, khối lượng riêng tăng dần về phía tâm. Divergence của trường tại mỗi điểm là $-4\pi G$ nhân với khối lượng riêng ở đó, nên độ lớn của nó trong lớp vỏ nhỏ hơn giá trị trên, còn ở gần tâm thì lớn hơn. Phép tính cho khối lượng riêng trung bình, không phải khối lượng riêng của đá dưới chân bạn.
:::

## Từ trường của một dây dẫn

Hãy đưa một chiếc la bàn đi quanh một dây dẫn thẳng dài có dòng điện $I$. Nếu dòng điện đủ mạnh, kim la bàn quay theo bạn và luôn chỉ dọc theo đường tròn bạn đang đi. Bên ngoài dây, từ trường đi quanh dây theo các đường tròn, với độ lớn
$$ B = \frac{\mu_0 I}{2\pi r} , $$ {#eq:dvc-wire-outside}
trong đó $r$ là khoảng cách tới trục và $\mu_0 = \const{mu_0}$. Đây là công thức bạn đã gặp trong vật lí phổ thông (S15). Hướng tuân theo quy tắc bàn tay phải: khi ngón cái chỉ theo dòng điện, các ngón còn lại cong theo chiều của trường. Đây là dòng xoáy của @eq:dvc-vortex với $\Gamma = \mu_0 I$. Vậy bên ngoài dây rôta của $\mathbf{B}$ bằng không, và lưu số quanh mọi vòng kín bao quanh dây một lần là $\mu_0 I$.

Bên trong một dây dẫn bán kính $a$, giả sử dòng điện phân bố đều trên tiết diện, với mật độ dòng điện $J = I/(\pi a^2)$. Chỉ phần dòng điện bên trong bán kính $r$ tạo ra trường tại $r$, như Chương 8 chỉ ra. Dòng điện đó là $J\pi r^2$, và trường là
$$ B = \frac{\mu_0 J \pi r^2}{2\pi r} = \frac{\mu_0 J}{2}\,r . $$
Đây là một chuyển động quay như vật rắn với $\Omega = \mu_0 J/2$, và theo @ex:dvc-rigid rôta của nó là $2\Omega$:
$$ \nabla \times \mathbf{B} = \mu_0 \mathbf{J} , $$ {#eq:dvc-curl-b}
dọc theo dây, theo chiều của dòng điện. Trường của một dây dẫn là dòng xoáy Rankine của @fig:dvc-rankine, với dây là lõi của nó. Rôta của từ trường bằng không ở nơi không có dòng điện và bằng $\mu_0$ nhân với mật độ dòng điện ở nơi có dòng điện. Đây là định luật Ampère cho các trường không đổi theo thời gian. Chương 8 nối nó với lưu số quanh một vòng kín lớn nhỏ tùy ý.

::: example ex:dvc-wire (Trường bên trong và quanh một dây dẫn)
Một dây đồng bán kính $a = \qty{1.0}{mm}$ mang $I = \qty{10}{A}$, phân bố đều trên tiết diện. Tìm rôta của từ trường bên trong dây, và trường tại bề mặt dây và ở cách trục \qty{1.0}{cm} (@fig:dvc-wire).

*Ước lượng.* \qty{10}{A} qua khoảng \qty{3}{mm^2} là khoảng \qty{3}{A/mm^2}, hay \qty{3e6}{A/m^2}. Rôta bằng $\mu_0$ nhân với giá trị đó, vài tesla trên mét.

*Rôta.* Mật độ dòng điện là
$$ J = \frac{I}{\pi a^2} = \frac{\qty{10}{A}}{\pi(\qty{1.0e-3}{m})^2} = \qty{3.183e6}{A/m^2} , $$
và theo @eq:dvc-curl-b
$$ |\nabla \times \mathbf{B}| = \mu_0 J = \qty{4.00}{T/m} $$
tại mọi điểm bên trong dây, dọc theo dòng điện.

*Trường.* Tại bề mặt, theo @eq:dvc-wire-outside, $B = \mu_0 I/(2\pi a) = \qty{2.0}{mT}$, và ở cách trục \qty{1.0}{cm} nó nhỏ hơn mười lần, \qty{0.20}{mT}, với rôta bằng không.

*Kiểm tra.* Bên trong, $B = \tfrac12\mu_0 J r$, tại $r = a$ là $\tfrac12(\qty{4.00}{T/m})(\qty{1.0e-3}{m}) = \qty{2.0}{mT}$: hai công thức khớp nhau tại bề mặt. Từ trường của Trái Đất vào khoảng \qty{50}{\mu T}, và trường ở cách trục \qty{1.0}{cm} lớn gấp bốn lần. Một la bàn đặt ở đó sẽ lệch khỏi hướng bắc.
:::

::: figure fig:dvc-wire {fig=f3-06-wire width=1}
Từ trường của một dây dẫn có dòng điện đi ra khỏi trang giấy. (a) Trường bên trong và bên ngoài dây, trong mặt phẳng vuông góc với dây, với một bánh xe cánh gạt bên trong và một bên ngoài. (b) Độ lớn $B$ của trường theo khoảng cách tới trục. (c) Rôta của trường theo khoảng cách: $\mu_0 J$ bên trong dây và bằng không bên ngoài.
:::

## Trường của một nam châm

Rắc mạt sắt quanh một nam châm nhỏ, mạt sắt xếp thành những đường cong từ đầu này sang đầu kia. Có phải các đường đó bắt đầu ở đầu nam châm, giống như dòng chảy bắt đầu ở tia nước? Divergence cho câu trả lời. Một nam châm nhỏ, hay một vòng dòng điện nhỏ, có trường của một lưỡng cực từ. Đặt nó ở gốc tọa độ, với mômen từ $\mathbf{m}$ dọc theo $z$, thì trường tại điểm $\mathbf{r}$ là
$$ \mathbf{B} = \frac{\mu_0 m}{4\pi}\,\frac{3xz\,\hat{\mathbf{x}} + 3yz\,\hat{\mathbf{y}} + (3z^2 - r^2)\,\hat{\mathbf{z}}}{r^5} , $$ {#eq:dvc-dipole}
công thức này đúng ở những khoảng cách lớn hơn nhiều so với kích thước của nam châm hay của vòng dòng điện. Trên trục, tại $x = y = 0$, trường là $\mu_0 m/(2\pi z^3)$ dọc theo $z$, và nó giảm theo lập phương của khoảng cách. Một nam châm neodymium nhỏ với $m = \qty{0.50}{A.m^2}$ tạo ra \qty{0.80}{mT} ở \qty{5.0}{cm} trên trục của nó, và \qty{0.10}{mT} ở \qty{10}{cm}, gấp đôi trường của Trái Đất.

::: example ex:dvc-dipole (Divergence của trường của một nam châm)
Chứng tỏ rằng trường của @eq:dvc-dipole có divergence bằng không ở mọi nơi ngoài lưỡng cực. Sau đó, với nam châm có $m = \qty{0.50}{A.m^2}$, tìm ba số hạng của divergence tại điểm trên trục, cách nam châm \qty{5.0}{cm}.

*Ước lượng.* Các đường sức của một nam châm đi ra từ đầu bắc và trở về đầu nam. Ở bên ngoài, chúng không bắt đầu cũng không kết thúc. Vậy divergence phải bằng không, và ba số hạng phải triệt tiêu nhau.

*Các số hạng.* Viết $k = \mu_0 m/4\pi$. Với $\partial r/\partial x = x/r$ và quy tắc cho $r^{-5}$,
$$ \frac{\partial B_x}{\partial x} = k\left(\frac{3z}{r^5} - \frac{15x^2 z}{r^7}\right) , \qquad \frac{\partial B_y}{\partial y} = k\left(\frac{3z}{r^5} - \frac{15y^2 z}{r^7}\right) . $$
Với $B_z$, viết $3z^2 - r^2 = 2z^2 - x^2 - y^2$, ta được
$$ \frac{\partial B_z}{\partial z} = k\left(\frac{4z}{r^5} - \frac{5z(2z^2 - x^2 - y^2)}{r^7}\right) . $$
*Tổng.* Ba số hạng cộng lại bằng
$$ \nabla \cdot \mathbf{B} = k\,\frac{10z\,r^2 - 15x^2 z - 15y^2 z - 10z^3 + 5x^2 z + 5y^2 z}{r^7} = k\,\frac{10z\,(r^2 - x^2 - y^2 - z^2)}{r^7} = 0 . $$
*Trên trục.* Tại $x = y = 0$, $z = \qty{0.050}{m}$, các số hạng là $\partial B_x/\partial x = \partial B_y/\partial y = 3k/z^4$ và $\partial B_z/\partial z = -6k/z^4$. Với $k = \qty{5.000e-8}{T.m^3}$ và $z^4 = \qty{6.25e-6}{m^4}$, ta được $\partial B_x/\partial x = \partial B_y/\partial y = \qty{0.0240}{T/m}$ và $\partial B_z/\partial z = \qty{-0.0480}{T/m}$.

*Kiểm tra.* Trên trục $B_z = 2k/z^3$, và đạo hàm của nó dọc theo $z$ là $-6k/z^4$, tức là $-3B_z/z = -3(\qty{0.80}{mT})/(\qty{0.050}{m}) = \qty{-0.048}{T/m}$. Dọc theo trục trường yếu dần, và hai số hạng theo phương ngang bù lại, vì các đường sức tỏa ra hai bên.
:::

Trường của một nam châm không có divergence tại bất kì điểm nào bên ngoài nam châm, và bên trong cũng không. Một nam châm tác dụng như rất nhiều vòng dòng điện nhỏ trong các nguyên tử của nó, và trường của một vòng dòng điện có divergence bằng không ở mọi nơi, kể cả tại dây. Vậy các đường sức của một thanh nam châm không bắt đầu ở cực bắc. Chúng chạy xuyên qua nam châm từ đầu nam tới đầu bắc và khép kín (@fig:dvc-dipole). Với mọi từ trường,
$$ \nabla \cdot \mathbf{B} = 0 . $$ {#eq:dvc-div-b}
Chưa ai tìm thấy một từ tích, tức là một điểm mà từ đó các đường sức của $\mathbf{B}$ bắt đầu. Trường của một thanh nam châm thì có rôta, ở mặt bên của nam châm, nơi dòng điện của các nguyên tử cộng lại thành một dòng điện chạy quanh nó. Bên ngoài nam châm rôta bằng không.

::: figure fig:dvc-dipole {fig=f3-06-dipole width=1}
(a) Các đường sức của một thanh nam châm ngắn, bên ngoài và bên trong: chúng khép kín xuyên qua nam châm. (b) Một hộp nhỏ ở đầu bắc của nam châm, một nửa nằm bên trong: số đường sức đi vào qua các mặt bên trong nam châm bằng số đường đi ra qua các mặt bên ngoài.
:::

::: check chk:dvc-physics-fields
1. Tìm divergence của trường hấp dẫn bên trong một hành tinh có khối lượng riêng đều \qty{3000}{kg/m^3}.
2. Một dây dẫn bán kính \qty{0.50}{mm} có dòng điện \qty{2.0}{A}. Tìm rôta của từ trường bên trong dây.
3. Trên trục của một nam châm, trường giảm từ \qty{0.80}{mT} xuống \qty{0.10}{mT} khi đi từ \qty{5.0}{cm} đến \qty{10}{cm}. Có phải vì vậy mà trường có divergence âm ở đó không? Giải thích.
:::
