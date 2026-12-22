---
title: Divergence và rôta
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/04-crv-divergence-curl.md
source_hash: "8e701127"
translator: agent
reviewed_by: ""
---

Hãy cắt một miếng từ chiếc bánh ga tô tròn, rồi cắt bỏ phần đầu nhọn. Miếng còn lại có một cạnh cong dài ở vành bánh và một cạnh cong ngắn hơn ở phía trong. Mọi hộp nhỏ trong các tọa độ tròn đều có dạng này: mặt ngoài lớn hơn mặt trong. Vì thế một trường hướng ra ngoài có thể mạnh như nhau trên cả hai mặt, mà thông lượng đi ra qua mặt ngoài vẫn nhiều hơn. Khác với Chương 6 chỉ ở điểm ấy. Ở đó, divergence là thông lượng tổng đi ra khỏi một hộp nhỏ, chia cho thể tích hộp (@eq:dvc-div), còn rôta là lưu số quanh một vòng kín nhỏ, chia cho diện tích của vòng. Cả hai định nghĩa đúng với mọi hình dạng, nên ta dùng được chúng cho miếng bánh.

## Thông lượng ra khỏi một hộp cong

Lấy hộp nhỏ có các cạnh là ba bước $h_1\,\mathrm{d}u_1$, $h_2\,\mathrm{d}u_2$ và $h_3\,\mathrm{d}u_3$ (@fig:crv-curved-box). Hai mặt vuông góc với hướng $u_1$ có diện tích $h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$, và chỉ phần $F_1$ của một trường $\mathbf{F}$ đi qua chúng. Thông lượng đi ra là tích $F_1h_2h_3\,\mathrm{d}u_2\,\mathrm{d}u_3$ lấy tại $u_1 + \mathrm{d}u_1$, và thông lượng đi vào là chính tích đó lấy tại $u_1$. Từ mặt này sang mặt kia, cả trường lẫn diện tích đều có thể thay đổi. Vì vậy hiệu là độ thay đổi của cả tích $F_1h_2h_3$, không phải của riêng $F_1$:
$$ \frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr)\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3 . $$
Hai cặp mặt còn lại cho những số hạng có cùng dạng. Cộng ba số hạng rồi chia cho thể tích $h_1h_2h_3\,\mathrm{d}u_1\,\mathrm{d}u_2\,\mathrm{d}u_3$:
$$ \nabla \cdot \mathbf{F} = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\bigl(h_2h_3F_1\bigr) + \frac{\partial}{\partial u_2}\bigl(h_3h_1F_2\bigr) + \frac{\partial}{\partial u_3}\bigl(h_1h_2F_3\bigr)\right] . $$ {#eq:crv-div-general}
Với các hệ số tỉ lệ $1$, $r$, $r\sin\theta$, trong tọa độ cầu công thức này là
$$ \nabla \cdot \mathbf{F} = \frac{1}{r^2}\frac{\partial}{\partial r}\bigl(r^2F_r\bigr) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\theta\bigr) + \frac{1}{r\sin\theta}\frac{\partial F_\varphi}{\partial\varphi} , $$ {#eq:crv-div-sph}
và với $1$, $s$, $1$, trong tọa độ trụ,
$$ \nabla \cdot \mathbf{F} = \frac{1}{s}\frac{\partial}{\partial s}\bigl(sF_s\bigr) + \frac{1}{s}\frac{\partial F_\varphi}{\partial\varphi} + \frac{\partial F_z}{\partial z} . $$ {#eq:crv-div-cyl}

::: figure fig:crv-curved-box {fig=f3-09-curved-box width=1 interactive=curved-box}
Một hộp nhỏ trong tọa độ cầu với các cạnh $\mathrm{d}r$, $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$. (a) Cái hộp trong không gian. (b) Hai mặt vuông góc với $r$ nhìn từ bên cạnh: mặt ngoài tại $r + \mathrm{d}r$ lớn gấp $(r + \mathrm{d}r)^2/r^2$ lần mặt trong tại $r$.
:::

## Các trường xuyên tâm

Nhiều trường chỉ thẳng ra ngoài hoặc thẳng vào trong, với độ lớn chỉ phụ thuộc vào $r$. Với một trường như vậy, $\mathbf{F} = F(r)\,\hat{\mathbf{r}}$, trong @eq:crv-div-sph chỉ còn số hạng đầu:
$$ \nabla \cdot \bigl(F(r)\,\hat{\mathbf{r}}\bigr) = \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\bigl(r^2F\bigr) . $$ {#eq:crv-div-radial}
Bây giờ hãy xem lại câu trả lời của bạn cho @fig:crv-predict. Với trường $E_0\hat{\mathbf{r}}$ có độ dài không đổi, $r^2F = E_0r^2$ và divergence là $2E_0/r$. Vậy trong hộp có nguồn, và nguồn mạnh hơn ở gần tâm. Dọc theo đường sức, các mũi tên không dài ra, nhưng các mặt của hộp thì lớn dần, nên thông lượng đi ra nhiều hơn đi vào. Muốn có một điện trường như vậy phải có mật độ điện tích $\rho = \varepsilon_0\nabla\cdot\mathbf{E} = 2\varepsilon_0E_0/r$.

Trường $1/r^2$ của một chất điểm hay một điện tích điểm là trường hợp đặc biệt. Ở đây $r^2F$ không đổi, và divergence bằng không tại mọi điểm trừ tâm. Trường giảm bao nhiêu thì các mặt lớn lên bấy nhiêu, nên có bao nhiêu thông lượng vào hộp thì bấy nhiêu đi ra. Đây là kết quả của @eq:dvc-div-g bên ngoài một hành tinh, chỉ trong một dòng.

::: example ex:crv-mantle-gravity (Trường hấp dẫn không đổi theo độ sâu)
Trong mô hình PREM của Trái Đất [@dziewonski1981], trường hấp dẫn trong lớp manti dưới, từ $r = \qty{4500}{km}$ tới \qty{6000}{km}, chỉ nằm giữa \qty{9.94}{m/s^2} và \qty{10.02}{m/s^2} (@fig:crv-mantle-gravity). Coi trường là $\mathbf{g} = -g_0\hat{\mathbf{r}}$ với $g_0 = \qty{9.94}{m/s^2}$. Tìm khối lượng riêng của đá tại $r = \qty{5000}{km}$ từ @eq:dvc-div-g, với $G = \const{G}$.

*Ước lượng.* Divergence có độ lớn cỡ $2g_0/r = 2(\qty{10}{m/s^2})/(\qty{5e6}{m}) = \qty{4e-6}{s^{-2}}$, và chia cho $4\pi G \approx \qty{8e-10}{m^3/(kg s^2)}$ cho khoảng \qty{5000}{kg/m^3}.

*Divergence.* Theo @eq:crv-div-radial với $F = -g_0$,
$$ \nabla \cdot \mathbf{g} = -\frac{2g_0}{r} = -\frac{2\,(\qty{9.94}{m/s^2})}{\qty{5.000e6}{m}} = \qty{-3.976e-6}{s^{-2}} . $$
*Khối lượng riêng.* Theo @eq:dvc-div-g,
$$ \rho = -\frac{\nabla \cdot \mathbf{g}}{4\pi G} = \frac{g_0}{2\pi G r} = \qty{4741}{kg/m^3} . $$
*Kiểm tra.* PREM cho \qty{4790}{kg/m^3} tại \qty{5000}{km}, lớn hơn 1,0 phần trăm. Mô hình của ta đã bỏ qua độ dốc của trường. Trong PREM, tại bán kính đó $g$ tăng dần ra phía ngoài với độ dốc \qty{4.09e-8}{s^{-2}}, và @eq:crv-div-radial với $F = -g(r)$ cho $-(2g/r + \mathrm{d}g/\mathrm{d}r)$. Khi tính cả độ dốc, $\rho = (2g/r + \mathrm{d}g/\mathrm{d}r)/(4\pi G) = \qty{4789}{kg/m^3}$. Vậy muốn trường không đổi theo độ sâu, đá phải có khối lượng riêng giảm như $1/r$, và lớp manti dưới gần đúng như thế.
:::

::: figure fig:crv-mantle-gravity {fig=f3-09-mantle-gravity width=1}
Mô hình PREM của Trái Đất, tính từ khối lượng riêng trong mô hình [@dziewonski1981]. (a) Trường hấp dẫn theo khoảng cách tới tâm. Trong lõi, trường tăng dần và đạt giá trị lớn nhất ở mép lõi. Từ đó tới bề mặt, trường thay đổi chưa tới một phần mười. (b) Khối lượng riêng của PREM từ mép lõi tới bề mặt, với đường cong $g_0/(2\pi G r)$ cho $g_0 = \qty{9.94}{m/s^2}$.
:::

## Rôta quanh một trục

Để tính rôta, ta cần một vòng kín, và đường viền của miếng bánh chính là vòng ta cần. Nó nằm trong một mặt phẳng $z$ không đổi, gồm hai cung và hai cạnh thẳng (@fig:crv-wire-loop). Lưu số quanh vòng này, chia cho diện tích, là phần $z$ của rôta. Cung tại $s + \mathrm{d}s$ dài $(s + \mathrm{d}s)\,\mathrm{d}\varphi$, dài hơn cung tại $s$. Vì thế hai cung cho độ thay đổi của $sF_\varphi$, giống như hai mặt đã cho độ thay đổi của $h_2h_3F_1$. Hai cạnh thẳng, dài $\mathrm{d}s$, cho độ thay đổi của $F_s$ theo $\varphi$, với dấu trừ. Chia cho diện tích $s\,\mathrm{d}s\,\mathrm{d}\varphi$. Hai phần còn lại tìm được từ các vòng trong hai mặt phẳng kia, và
$$ \nabla \times \mathbf{F} = \left(\frac{1}{s}\frac{\partial F_z}{\partial\varphi} - \frac{\partial F_\varphi}{\partial z}\right)\hat{\mathbf{s}} + \left(\frac{\partial F_s}{\partial z} - \frac{\partial F_z}{\partial s}\right)\hat{\boldsymbol{\varphi}} + \frac{1}{s}\left(\frac{\partial}{\partial s}\bigl(sF_\varphi\bigr) - \frac{\partial F_s}{\partial\varphi}\right)\hat{\mathbf{z}} . $$ {#eq:crv-curl-cyl}
Cũng dùng được những vòng như thế trong mọi hệ trực giao. Kết quả viết gọn thành một định thức, khai triển giống như tích có hướng của @eq:dvc-curl:
$$ \nabla \times \mathbf{F} = \frac{1}{h_1h_2h_3}\begin{vmatrix} h_1\hat{\mathbf{e}}_1 & h_2\hat{\mathbf{e}}_2 & h_3\hat{\mathbf{e}}_3 \\ \partial/\partial u_1 & \partial/\partial u_2 & \partial/\partial u_3 \\ h_1F_1 & h_2F_2 & h_3F_3 \end{vmatrix} . $$ {#eq:crv-curl-general}
Trong tọa độ cầu ta được
$$ \nabla \times \mathbf{F} = \frac{1}{r\sin\theta}\left(\frac{\partial}{\partial\theta}\bigl(\sin\theta\,F_\varphi\bigr) - \frac{\partial F_\theta}{\partial\varphi}\right)\hat{\mathbf{r}} + \frac{1}{r}\left(\frac{1}{\sin\theta}\frac{\partial F_r}{\partial\varphi} - \frac{\partial}{\partial r}\bigl(rF_\varphi\bigr)\right)\hat{\boldsymbol{\theta}} + \frac{1}{r}\left(\frac{\partial}{\partial r}\bigl(rF_\theta\bigr) - \frac{\partial F_r}{\partial\theta}\right)\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-curl-sph}
Hiếm khi bạn cần tới toàn bộ công thức này. Với một trường vòng quanh trục, $\mathbf{F} = F(s)\,\hat{\boldsymbol{\varphi}}$, trong @eq:crv-curl-cyl chỉ còn một số hạng: rôta là $(1/s)\,\mathrm{d}(sF)/\mathrm{d}s$ dọc theo $\hat{\mathbf{z}}$. Trường $1/s$ quanh một dây dẫn, @eq:dvc-wire-outside, có $sF$ không đổi. Vậy bên ngoài dây rôta bằng không, dù các đường sức là những đường tròn.

::: example ex:crv-wire-current (Tìm dòng điện trong dây dẫn khi biết từ trường)
Bên trong một dây dẫn thẳng dài bán kính $a = \qty{2.0}{mm}$ từ trường là $\mathbf{B} = B_0(s/a)^2\,\hat{\boldsymbol{\varphi}}$, và bên ngoài là $\mathbf{B} = B_0(a/s)\,\hat{\boldsymbol{\varphi}}$, với $B_0 = \qty{1.0}{mT}$ (@fig:crv-wire-loop). Tìm mật độ dòng điện bên trong từ @eq:dvc-curl-b, giá trị của nó ở bề mặt, và cường độ dòng điện toàn phần, với $\mu_0 = \const{mu_0}$.

*Ước lượng.* Ở bề mặt, trường là \qty{1}{mT}. Theo @eq:dvc-wire-outside, dây có dòng \qty{10}{A} tạo ra trường đúng bằng thế ở khoảng cách \qty{2}{mm}, nên dòng điện cỡ \qty{10}{A}.

*Rôta.* Theo @eq:crv-curl-cyl với $F = B_0s^2/a^2$, rôta là $(1/s)\,\mathrm{d}(B_0s^3/a^2)/\mathrm{d}s = 3B_0s/a^2$ dọc theo $\hat{\mathbf{z}}$, nên
$$ \mathbf{J} = \frac{3B_0\,s}{\mu_0a^2}\,\hat{\mathbf{z}} . $$
Mật độ dòng điện bằng không trên trục và tăng tỉ lệ với $s$. Ở bề mặt nó là $J(a) = 3B_0/(\mu_0a) = \qty{1.194e6}{A/m^2}$.

*Dòng điện.* Một vành khăn bán kính $s$, bề rộng $\mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$, nên
$$ I = \int_0^a \frac{3B_0s}{\mu_0a^2}\,2\pi s\,\mathrm{d}s = \frac{2\pi aB_0}{\mu_0} = \qty{10.0}{A} . $$
*Kiểm tra.* Bên ngoài, $sF = B_0a$ không đổi, nên rôta bằng không, đúng như phải thế ở nơi không có dòng điện. Trường ở đó là $B_0a/s = \mu_0I/(2\pi s)$ với $I$ vừa tìm, phù hợp với @eq:dvc-wire-outside. Mật độ dòng điện trung bình là $I/(\pi a^2) = \qty{7.96e5}{A/m^2}$, bằng hai phần ba giá trị ở bề mặt, đúng với một mật độ tăng tỉ lệ với $s$.
:::

::: figure fig:crv-wire-loop {fig=f3-09-wire-loop width=1}
(a) Mặt cắt ngang của dây dẫn trong @ex:crv-wire-current, với trường $B_\varphi$ tại các điểm trên một tia. Trường tăng như $s^2$ bên trong và giảm như $1/s$ bên ngoài. Một vòng nhỏ với các cạnh $\mathrm{d}s$ và $s\,\mathrm{d}\varphi$ nằm bên trong. (b) $B_\varphi$ và mật độ dòng điện $J_z$ theo $s$.
:::

::: check chk:crv-divergence-curl
1. Tìm divergence của $\mathbf{F} = r\,\hat{\mathbf{r}}$ từ @eq:crv-div-radial, và so nó với $\nabla \cdot (x, y, z)$.
2. Tìm divergence của $\mathbf{F} = \hat{\mathbf{s}}/s$ ở ngoài trục $z$.
3. Tìm rôta của $\mathbf{v} = \omega s\,\hat{\boldsymbol{\varphi}}$, vận tốc trong một vật đang quay, và so sánh với @ex:dvc-rigid.
4. Vì sao riêng số hạng $\partial F_r/\partial r$ không cho divergence trong tọa độ cầu?
:::
