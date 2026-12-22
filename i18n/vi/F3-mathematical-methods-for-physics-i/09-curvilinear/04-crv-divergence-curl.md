---
title: Divergence và rôta
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/04-crv-divergence-curl.md
source_hash: "46d5d684"
translator: agent
reviewed_by: ""
---

Divergence của Chương 6 là thông lượng tổng đi ra khỏi một hộp nhỏ trên một đơn vị thể tích của nó (@eq:dvc-div), và rôta là lưu số quanh một vòng kín nhỏ trên một đơn vị diện tích của nó. Cả hai định nghĩa đúng cho một hộp hay một vòng có hình dạng bất kì. Trong các tọa độ tròn, cái hộp tự nhiên có các mặt cong, và hai mặt ở hai phía của nó không có cùng kích thước.

## Thông lượng ra khỏi một hộp cong

Lấy hộp nhỏ có các cạnh là ba bước $h_1\,\mathrm{d}u_1$, $h_2\,\mathrm{d}u_2$ và $h_3\,\mathrm{d}u_3$ (@fig:crv-curved-box). Hai mặt vuông góc với $u_1$ của nó có diện tích $h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$, và chỉ phần $F_1$ của một trường $\mathbf{F}$ đi qua chúng. Thông lượng đi ra qua mặt tại $u_1 + \mathrm{d}u_1$ là $F_1h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$ tại đó, và thông lượng đi vào qua mặt tại $u_1$ là cùng tích đó tại $u_1$. Hiệu là độ thay đổi của tích $F_1h_2h_3$, không phải của riêng $F_1$:
$$ \frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr)\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3 . $$
Hai cặp mặt còn lại cho cùng dạng. Cộng ba số hạng và chia cho thể tích $h_1h_2h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$:
$$ \nabla \cdot \mathbf{F} = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr) + \frac{\partial}{\partial u_2}\bigl(h_3h_1F_2\bigr) + \frac{\partial}{\partial u_3}\bigl(h_1h_2F_3\bigr)\right] . $$ {#eq:crv-div-general}
Với các hệ số tỉ lệ $1$, $r$, $r\sin\theta$, trong tọa độ cầu công thức này là
$$ \nabla \cdot \mathbf{F} = \frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2F_r\bigr) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\theta\bigr) + \frac{1}{r\sin\theta}\frac{\partial F_\varphi}{\partial\varphi} , $$ {#eq:crv-div-sph}
và với $1$, $s$, $1$, trong tọa độ trụ,
$$ \nabla \cdot \mathbf{F} = \frac{1}{s}\frac{\partial}{\partial s}\bigl(sF_s\bigr) + \frac{1}{s}\frac{\partial F_\varphi}{\partial\varphi} + \frac{\partial F_z}{\partial z} . $$ {#eq:crv-div-cyl}

::: figure fig:crv-curved-box {fig=f3-09-curved-box width=1 interactive=curved-box}
Một hộp nhỏ trong tọa độ cầu với các cạnh $\mathrm{d}r$, $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$. (a) Cái hộp trong không gian. (b) Hai mặt vuông góc với $r$ nhìn từ bên cạnh: mặt ngoài tại $r + \mathrm{d}r$ lớn hơn mặt trong tại $r$ theo thừa số $(r + \mathrm{d}r)^2/r^2$. Trong bản chuyển động, các thanh trượt đặt $r$, $\theta$ và các bước, và các cạnh cùng thể tích $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$ thay đổi theo.
:::

## Các trường xuyên tâm

Một trường hướng theo $\hat{\mathbf{r}}$ với độ lớn chỉ phụ thuộc vào $r$, $\mathbf{F} = F(r)\,\hat{\mathbf{r}}$, chỉ giữ số hạng đầu của @eq:crv-div-sph:
$$ \nabla \cdot \bigl(F(r)\,\hat{\mathbf{r}}\bigr) = \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\bigl(r^2F\bigr) . $$ {#eq:crv-div-radial}
Điều này trả lời câu hỏi của @fig:crv-predict. Với trường $E_0\hat{\mathbf{r}}$ có độ dài không đổi, $r^2F = E_0r^2$ và divergence là $2E_0/r$. Nó dương, và lớn hơn ở gần tâm. Các mũi tên không dài ra dọc theo đường của chúng, nhưng các mặt của hộp thì lớn lên: mặt ngoài lớn hơn mặt trong, nên thông lượng đi ra nhiều hơn đi vào. Một điện trường có dạng này cần mật độ điện tích $\rho = \varepsilon_0\nabla\cdot\mathbf{E} = 2\varepsilon_0E_0/r$. Với trường $1/r^2$ của một chất điểm hay một điện tích điểm, $r^2F$ không đổi và divergence bằng không tại mọi điểm trừ tâm: trường giảm nhanh đúng bằng tốc độ các mặt lớn lên. Đây là kết quả của @eq:dvc-div-g bên ngoài một hành tinh, trong một dòng.

::: example ex:crv-mantle-gravity (Lực hấp dẫn không đổi theo độ sâu)
Trong mô hình PREM của Trái Đất [@dziewonski1981], trường hấp dẫn trong manti dưới giữ trong khoảng từ \qty{9.94}{m/s^2} tới \qty{10.02}{m/s^2} từ $r = \qty{4500}{km}$ tới \qty{6000}{km} (@fig:crv-mantle-gravity). Mô hình hóa nó là $\mathbf{g} = -g_0\hat{\mathbf{r}}$ với $g_0 = \qty{9.94}{m/s^2}$, và tìm khối lượng riêng của đá tại $r = \qty{5000}{km}$ từ @eq:dvc-div-g, với $G = \const{G}$.

*Ước lượng.* Divergence có độ lớn cỡ $2g_0/r = 2(\qty{10}{m/s^2})/(\qty{5e6}{m}) = \qty{4e-6}{s^{-2}}$, và chia cho $4\pi G \approx \qty{8e-10}{m^3/(kg s^2)}$ cho khoảng \qty{5000}{kg/m^3}.

*Divergence.* Theo @eq:crv-div-radial với $F = -g_0$,
$$ \nabla \cdot \mathbf{g} = -\frac{2g_0}{r} = -\frac{2\,(\qty{9.94}{m/s^2})}{\qty{5.000e6}{m}} = \qty{-3.976e-6}{s^{-2}} . $$
*Khối lượng riêng.* Theo @eq:dvc-div-g,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{g_0}{2\pi G r} = \qty{4741}{kg/m^3} . $$
*Kiểm tra.* PREM cho \qty{4790}{kg/m^3} tại \qty{5000}{km}, nhiều hơn 1,0 phần trăm. Mô hình bỏ qua độ dốc của trường: trong PREM, $g$ tăng ra phía ngoài \qty{4.09e-8}{s^{-2}} tại bán kính đó, và @eq:crv-div-radial với $F = -g(r)$ cho $-(2g/r + \mathrm{d}g/\mathrm{d}r)$. Khi có độ dốc, $\rho = (2g/r + \mathrm{d}g/\mathrm{d}r)/(4\pi G) = \qty{4789}{kg/m^3}$. Một trường không đổi theo độ sâu cần đá có khối lượng riêng giảm như $1/r$, và manti dưới gần với điều đó.
:::

::: figure fig:crv-mantle-gravity {fig=f3-09-mantle-gravity width=1}
Mô hình PREM của Trái Đất, tính từ khối lượng riêng của nó [@dziewonski1981]. (a) Trường hấp dẫn theo khoảng cách tới tâm: nó tăng qua lõi tới giá trị lớn nhất ở mép lõi, và thay đổi ít hơn một phần mười từ đó tới bề mặt. (b) Khối lượng riêng của PREM từ mép lõi tới bề mặt, với đường cong $g_0/(2\pi G r)$ cho $g_0 = \qty{9.94}{m/s^2}$.
:::

## Rôta quanh một trục

Phần $z$ của rôta là lưu số trên một đơn vị diện tích quanh một vòng nhỏ trong một mặt phẳng $z$ không đổi. Trong tọa độ trụ, vòng tự nhiên có hai cung và hai cạnh thẳng (@fig:crv-wire-loop). Cung tại $s + \mathrm{d}s$ có độ dài $(s + \mathrm{d}s)\,\mathrm{d}\varphi$, dài hơn cung tại $s$, nên hai cung cho độ thay đổi của $sF_\varphi$, như các mặt đã cho độ thay đổi của $h_2h_3F_1$. Hai cạnh thẳng, độ dài $\mathrm{d}s$, cho độ thay đổi của $F_s$ theo $\varphi$ với dấu trừ. Chia cho diện tích $s\,\mathrm{d}s\,\mathrm{d}\varphi$. Hai phần còn lại đến từ các vòng trong hai mặt phẳng kia, và
$$ \nabla \times \mathbf{F} = \left(\frac{1}{s}\frac{\partial F_z}{\partial\varphi} - \frac{\partial F_\varphi}{\partial z}\right)\hat{\mathbf{s}} + \left(\frac{\partial F_s}{\partial z} - \frac{\partial F_z}{\partial s}\right)\hat{\boldsymbol{\varphi}} + \frac{1}{s}\left(\frac{\partial}{\partial s}\bigl(sF_\varphi\bigr) - \frac{\partial F_s}{\partial\varphi}\right)\hat{\mathbf{z}} . $$ {#eq:crv-curl-cyl}
Cũng các vòng đó trong mọi hệ trực giao cho một dạng vừa với một định thức, được khai triển như tích có hướng của @eq:dvc-curl:
$$ \nabla \times \mathbf{F} = \frac{1}{h_1h_2h_3}\begin{vmatrix} h_1\hat{\mathbf{e}}_1 & h_2\hat{\mathbf{e}}_2 & h_3\hat{\mathbf{e}}_3 \\ \partial/\partial u_1 & \partial/\partial u_2 & \partial/\partial u_3 \\ h_1F_1 & h_2F_2 & h_3F_3 \end{vmatrix} . $$ {#eq:crv-curl-general}
Trong tọa độ cầu nó cho
$$ \nabla \times \mathbf{F} = \frac{1}{r\sin\theta}\left(\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\varphi\bigr) - \frac{\partial F_\theta}{\partial\varphi}\right)\hat{\mathbf{r}} + \frac{1}{r}\left(\frac{1}{\sin\theta}\frac{\partial F_r}{\partial\varphi} - \frac{\partial}{\partial r}\bigl(rF_\varphi\bigr)\right)\hat{\boldsymbol{\theta}} + \frac{1}{r}\left(\frac{\partial}{\partial r}\bigl(rF_\theta\bigr) - \frac{\partial F_r}{\partial\theta}\right)\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-curl-sph}
Với một trường quanh một trục, $\mathbf{F} = F(s)\,\hat{\boldsymbol{\varphi}}$, chỉ còn số hạng cuối của @eq:crv-curl-cyl: rôta là $(1/s)\,\mathrm{d}(sF)/\mathrm{d}s$ dọc theo $\hat{\mathbf{z}}$. Trường $1/s$ quanh một dây dẫn, @eq:dvc-wire-outside, có $sF$ không đổi nên không có rôta bên ngoài dây, dù các đường sức của nó là những đường tròn.

::: example ex:crv-wire-current (Dòng điện bên trong một dây dẫn từ trường của nó)
Bên trong một dây dẫn thẳng dài bán kính $a = \qty{2.0}{mm}$ từ trường là $\mathbf{B} = B_0(s/a)^2\,\hat{\boldsymbol{\varphi}}$, và bên ngoài là $\mathbf{B} = B_0(a/s)\,\hat{\boldsymbol{\varphi}}$, với $B_0 = \qty{1.0}{mT}$ (@fig:crv-wire-loop). Tìm mật độ dòng điện bên trong từ @eq:dvc-curl-b, mật độ dòng điện ở bề mặt, và dòng điện toàn phần, với $\mu_0 = \const{mu_0}$.

*Ước lượng.* Ở bề mặt trường là \qty{1}{mT}; theo @eq:dvc-wire-outside một dây có \qty{10}{A} cho \qty{1}{mT} ở \qty{2}{mm}, nên dòng điện cỡ \qty{10}{A}.

*Rôta.* Theo @eq:crv-curl-cyl với $F = B_0s^2/a^2$, rôta là $(1/s)\,\mathrm{d}(B_0s^3/a^2)/\mathrm{d}s = 3B_0s/a^2$ dọc theo $\hat{\mathbf{z}}$, nên
$$ \mathbf{J} = \frac{3B_0\,s}{\mu_0a^2}\,\hat{\mathbf{z}} . $$
Mật độ dòng điện bằng không trên trục và tăng tỉ lệ với $s$. Ở bề mặt nó là $J(a) = 3B_0/(\mu_0a) = \qty{1.194e6}{A/m^2}$.

*Dòng điện.* Một vành bán kính $s$ và bề rộng $\mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$, nên
$$ I = \int_0^a \frac{3B_0s}{\mu_0a^2}\,2\pi s\,\mathrm{d}s = \frac{2\pi aB_0}{\mu_0} = \qty{10.0}{A} . $$
*Kiểm tra.* Bên ngoài, $sF = B_0a$ không đổi, nên rôta bằng không và không có dòng điện chạy ở đó. Trường ở đó là $B_0a/s = \mu_0I/(2\pi s)$ với $I$ này, như @eq:dvc-wire-outside đòi hỏi. Mật độ dòng điện trung bình là $I/(\pi a^2) = \qty{7.96e5}{A/m^2}$, bằng hai phần ba giá trị ở bề mặt, đúng như phải thế với một mật độ tăng như $s$.
:::

::: figure fig:crv-wire-loop {fig=f3-09-wire-loop width=1}
(a) Mặt cắt của dây dẫn trong @ex:crv-wire-current với trường $B_\varphi$ tại các điểm trên một tia: nó tăng như $s^2$ bên trong và giảm như $1/s$ bên ngoài. Một vòng nhỏ với các cạnh $\mathrm{d}s$ và $s\,\mathrm{d}\varphi$ nằm bên trong. (b) $B_\varphi$ và mật độ dòng điện $J_z$ theo $s$.
:::

::: check chk:crv-divergence-curl
1. Tìm divergence của $\mathbf{F} = r\,\hat{\mathbf{r}}$ từ @eq:crv-div-radial, và so nó với $\nabla \cdot (x, y, z)$.
2. Tìm divergence của $\mathbf{F} = \hat{\mathbf{s}}/s$ ở ngoài trục $z$.
3. Tìm rôta của $\mathbf{v} = \omega s\,\hat{\boldsymbol{\varphi}}$, vận tốc trong một vật đang quay, và so sánh với @ex:dvc-rigid.
4. Vì sao riêng số hạng $\partial F_r/\partial r$ không cho divergence trong tọa độ cầu?
:::
