---
title: Định thức Jacobi
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/05-mul-jacobian.md
source_hash: "a840b1e0"
translator: agent
reviewed_by: ""
---

Các thừa số $r$, $s$ và $r^2\sin\theta$ đến từ ba hình vẽ, mỗi hình cho một hệ tọa độ. Một vật có dạng elip, một hộp bị trượt lệch hay một miền giữa hai đường cong cần các tọa độ riêng của nó, và với chúng có thể không có hình vẽ nào có các cạnh dễ đọc. Mục này tìm thừa số cho một phép đổi tọa độ bất kì từ một quy tắc: một hình vuông nhỏ của các tọa độ mới trở thành một hình bình hành nhỏ, và thừa số là diện tích của nó.

## Một hình vuông nhỏ trở thành một hình bình hành

Lấy các tọa độ mới $u$ và $v$, với các tọa độ cũ cho dưới dạng hàm của chúng, $x(u, v)$ và $y(u, v)$. Trong mục này, $u$ và $v$ là các số thuần túy trừ khi văn bản nói khác, còn $x$ và $y$ là các chiều dài. Một hình chữ nhật nhỏ của mặt phẳng $uv$ có các đỉnh $(u, v)$ và $(u + \mathrm{d}u, v + \mathrm{d}v)$ được ánh xạ thành một miền nhỏ của mặt phẳng $xy$ (@fig:mul-jacobian-cell). Các cạnh của nó ngắn, nên trên chúng ánh xạ gần với phần tuyến tính của nó, và miền gần với một hình bình hành. Khi $u$ tăng thêm $\mathrm{d}u$ tại $v$ cố định, điểm dịch chuyển một vectơ
$$ \mathbf{a} = \left( \frac{\partial x}{\partial u},\ \frac{\partial y}{\partial u} \right) \mathrm{d}u , $$
và khi $v$ tăng thêm $\mathrm{d}v$ tại $u$ cố định, nó dịch chuyển một vectơ
$$ \mathbf{b} = \left( \frac{\partial x}{\partial v},\ \frac{\partial y}{\partial v} \right) \mathrm{d}v . $$
Kí hiệu $\partial x/\partial u$ là một đạo hàm riêng: tốc độ thay đổi của $x$ theo $u$ khi giữ $v$ cố định. Hai vectơ là hai cạnh của hình bình hành. Diện tích của nó là độ dài của tích có hướng của chúng, theo @sec:vec-cross-product, và với hai vectơ trong mặt phẳng $xy$, đó là giá trị tuyệt đối của $a_x b_y - a_y b_x$. Vậy phần tử diện tích là
$$ \mathrm{d}A = \lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , \qquad J = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u} . $$ {#eq:mul-jacobian}
Số $J$ là định thức Jacobi của phép đổi biến, đặt theo tên Carl Jacobi, người đã nghiên cứu nó năm 1841 [@jacobi1841]. Nó là định thức của ma trận gồm bốn đạo hàm riêng, và math3:N2, Chương 4, xem xét nó như vậy. Ý nghĩa của nó là ý nghĩa của hình vẽ: $\lvert J \rvert$ là diện tích của hình bình hành nhỏ chia cho diện tích $\mathrm{d}u\,\mathrm{d}v$ của hình chữ nhật mà nó sinh ra từ đó. Nó cho biết ánh xạ kéo giãn diện tích bao nhiêu tại mỗi điểm.

::: figure fig:mul-jacobian-cell {fig=f3-04-jacobian-cell width=1}
(a) Một hình chữ nhật nhỏ có các cạnh $\mathrm{d}u$ và $\mathrm{d}v$ trong mặt phẳng $uv$. (b) Ảnh của nó trong mặt phẳng $xy$: một miền nhỏ gần với hình bình hành (màu nhấn) có các cạnh $\mathbf{a} = (\partial x/\partial u,\ \partial y/\partial u)\,\mathrm{d}u$ và $\mathbf{b} = (\partial x/\partial v,\ \partial y/\partial v)\,\mathrm{d}v$. Diện tích của nó là $\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v$. Các đường lưới cong là các đường $u$ không đổi và $v$ không đổi.
:::

Với phần tử này, mọi tích phân kép đều có thể chuyển sang các tọa độ mới. Với khối lượng của một tấm,
$$ \iint_D \sigma\,\mathrm{d}x\,\mathrm{d}y = \iint_{D'} \sigma\,\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , $$ {#eq:mul-change-of-variables}
trong đó $D'$ là miền của mặt phẳng $uv$ mà ánh xạ biến thành $D$, và $\sigma$ được viết dưới dạng hàm của $u$ và $v$. Chương 11 của math3:N2 chứng minh quy tắc này, với các điều kiện là ánh xạ phải một đối một và trơn. Chứng minh làm chính xác điều mà hình vẽ cho thấy: các ảnh cong của các hình chữ nhật nhỏ lát kín miền $D$, và sai số của mỗi hình bình hành nhỏ so với diện tích của nó.

## Lại là thừa số của tọa độ cực

Hãy thử quy tắc trên tọa độ cực, $x = r\cos\varphi$ và $y = r\sin\varphi$, với $u = r$ và $v = \varphi$. Bốn đạo hàm là $\partial x/\partial r = \cos\varphi$, $\partial y/\partial r = \sin\varphi$, $\partial x/\partial\varphi = -r\sin\varphi$ và $\partial y/\partial\varphi = r\cos\varphi$. Vậy
$$ J = \cos\varphi \cdot r\cos\varphi - (-r\sin\varphi)\sin\varphi = r\left(\cos^2\varphi + \sin^2\varphi\right) = r , $$
thừa số của @eq:mul-polar-element. Ở đây $u = r$ là một chiều dài, nên $J$ là một chiều dài, và $\lvert J \rvert\,\mathrm{d}r\,\mathrm{d}\varphi$ lại là một diện tích. Hai vectơ cạnh là $(\cos\varphi, \sin\varphi)\,\mathrm{d}r$ dọc theo tia và $(-\sin\varphi, \cos\varphi)\,r\,\mathrm{d}\varphi$ dọc theo đường tròn: chúng vuông góc với nhau, và độ dài của chúng là các cạnh $\mathrm{d}r$ và $r\,\mathrm{d}\varphi$ của @fig:mul-polar-element.

Trong ba chiều, cùng quy tắc đó có ba vectơ cạnh, mỗi vectơ cho một tọa độ, và hộp nhỏ mà chúng dựng nên có thể tích bằng tích hỗn tạp của chúng, @eq:vec-triple. Đó là định thức của ma trận 3 nhân 3 gồm chín đạo hàm riêng. Với tọa độ trụ và tọa độ cầu có một lối tắt. Ba vectơ cạnh của chúng vuông góc với nhau từng đôi một, nên hộp là một hình hộp chữ nhật, và thể tích của nó là tích các độ dài cạnh của nó. Với tọa độ cầu, các độ dài này là $1$, $r$ và $r\sin\theta$, nhân với $\mathrm{d}r$, $\mathrm{d}\theta$ và $\mathrm{d}\varphi$, và thừa số là $r^2\sin\theta$, như @eq:mul-spherical-element đã tìm từ hình vẽ. Các tọa độ có các vectơ cạnh vuông góc với nhau được gọi là tọa độ trực giao, và Chương 9 dùng chúng cho gradient và divergence.

## Elip

Một elip có các bán trục $a$ và $b$ là miền $x^2/a^2 + y^2/b^2 \le 1$. Trong tọa độ Descartes, diện tích của nó cần cùng phép thế như nửa hình tròn của @sec:mul-double. Thay vào đó, hãy kéo giãn một đĩa. Đặt
$$ x = a\xi , \qquad y = b\eta , $$ {#eq:mul-stretch}
trong đó $\xi$ và $\eta$ là các số thuần túy. Elip trở thành đĩa đơn vị $\xi^2 + \eta^2 \le 1$, có diện tích $\pi$. Các đạo hàm là $\partial x/\partial\xi = a$, $\partial y/\partial\eta = b$ và bằng không với hai đạo hàm còn lại, nên $J = ab$: mọi hình vuông nhỏ của mặt phẳng $\xi\eta$ bị kéo giãn $a$ lần theo $x$ và $b$ lần theo $y$ (@fig:mul-ellipse-map). Khi đó
$$ A = \iint_\mathrm{disc} ab\,\mathrm{d}\xi\,\mathrm{d}\eta = \pi ab . $$ {#eq:mul-ellipse-area}
Với $a = b$, đây là đĩa, $\pi a^2$. Phép kéo giãn cũng cho ngay khối tâm của một nửa elip. Nửa hình tròn có khối tâm ở $4/(3\pi)$ bán kính của nó, và phép kéo giãn theo $y$ nhân mọi độ cao với $b$, nên nửa elip có khối tâm ở $4b/(3\pi)$.

::: figure fig:mul-ellipse-map {fig=f3-04-ellipse-map width=1}
(a) Đĩa đơn vị trong mặt phẳng $\xi\eta$ với một lưới các hình vuông nhỏ; một hình vuông có diện tích $\mathrm{d}\xi\,\mathrm{d}\eta$ (màu nhấn). (b) Ảnh của nó qua $x = a\xi$, $y = b\eta$, một elip có các bán trục $a$ và $b$; hình vuông trở thành một hình chữ nhật có diện tích $ab\,\mathrm{d}\xi\,\mathrm{d}\eta$ (màu nhấn). Mọi ô đều bị kéo giãn theo cùng thừa số $ab$, nên diện tích của elip là $\pi ab$.
:::

::: example ex:mul-ellipse (Diện tích mà Trái Đất quét được trong một năm)
Trong @ex:vec-earth-orbit, khoảng cách gần nhất từ Trái Đất đến Mặt Trời trong năm 2025 (nói chính xác, từ khối tâm của Trái Đất và Mặt Trăng) là $r_\mathrm{min} = \qty{1.471009e11}{m}$ và khoảng cách lớn nhất là $r_\mathrm{max} = \qty{1.520893e11}{m}$. Quỹ đạo là một elip với Mặt Trời ở một tiêu điểm. Tìm diện tích của nó, và so sánh diện tích quét được trong mỗi giây với một nửa giá trị $\qty{4.4551e15}{m^2/s}$ của $\lvert \mathbf{r} \times \mathbf{v} \rvert$ tìm được ở đó.

*Các bán trục.* Với một elip có Mặt Trời ở một tiêu điểm, trục lớn bằng $r_\mathrm{min} + r_\mathrm{max}$, và bán trục nhỏ là trung bình nhân của hai khoảng cách. Vậy $a = (r_\mathrm{min} + r_\mathrm{max})/2 = \qty{1.495951e11}{m}$ và $b = \sqrt{r_\mathrm{min} r_\mathrm{max}} = \qty{1.495743e11}{m}$.

*Diện tích.* Theo @eq:mul-ellipse-area, $A = \pi a b = \qty{7.0295e22}{m^2}$. Quỹ đạo gần với một đường tròn: $b$ chỉ ngắn hơn $a$ 1,4 phần $10^4$.

*Tốc độ.* Trái Đất đi hết một vòng elip này, từ một điểm gần nhất đến điểm gần nhất tiếp theo, trong $t = \qty{3.155843e7}{s}$, một năm cận điểm dài 365,2596 ngày. Đường nối từ Mặt Trời quét được $A/t = \qty{2.2275e15}{m^2/s}$.

*Kiểm tra.* Theo định luật II Kepler, tốc độ diện tích không đổi và bằng một nửa của $\lvert \mathbf{r} \times \mathbf{v} \rvert$, $\qty{2.2276e15}{m^2/s}$. Hai giá trị phù hợp đến 4 phần $10^5$. Phần chênh lệch còn lại không phải là sai số của tích phân: quỹ đạo không phải là một elip chính xác, vì các hành tinh khác cũng kéo Trái Đất. Diện tích của elip đến từ diện tích của một hình tròn và một thừa số $ab$.
:::

## Phép quay và phép trượt

Hai ánh xạ giữ nguyên mọi diện tích. Một phép quay một góc cố định $\varphi_0$, $x = u\cos\varphi_0 - v\sin\varphi_0$ và $y = u\sin\varphi_0 + v\cos\varphi_0$, có $J = \cos^2\varphi_0 + \sin^2\varphi_0 = 1$. Một phép trượt, $x = u + kv$ và $y = v$ với $k$ là một hằng số, đẩy mỗi đường nằm ngang sang ngang một đoạn tăng theo độ cao của nó, và nó cũng có $J = 1 \cdot 1 - k \cdot 0 = 1$. Một hình vuông trở thành một hình bình hành có cùng đáy và cùng chiều cao, và cùng diện tích (@fig:mul-shear-rotate). Đẩy một cỗ bài sang ngang và nó giữ nguyên thể tích, dù nghiêng thế nào; đây là nguyên lí mà Cavalieri phát biểu năm 1635 [@cavalieri1635]. Một phép kéo giãn $a$ lần và $b$ lần, như với elip, nhân mọi diện tích với $ab$, và mọi ánh xạ tuyến tính nhân mọi diện tích với giá trị tuyệt đối của định thức của nó.

::: figure fig:mul-shear-rotate {fig=f3-04-shear-rotate width=1}
Một hình vuông đơn vị có vẽ một đường tròn bên trong, qua ba ánh xạ tuyến tính. (a) Một phép quay $30^\circ$: $J = 1$, cùng hình vuông đó bị quay đi. (b) Một phép trượt với $k = 0{,}6$: $J = 1$, một hình bình hành có cùng đáy và chiều cao, và đường tròn trở thành một elip có cùng diện tích. (c) Một phép kéo giãn 2 lần theo $x$ và 0,5 lần theo $y$: $J = 1$ nữa. Mỗi hình màu xám có diện tích của hình vuông đơn vị.
:::

## Tại sao không bao giờ quên thừa số

Lỗi phổ biến nhất khi đổi tọa độ là bỏ quên thừa số, và viết $\mathrm{d}r\,\mathrm{d}\varphi$ thay cho $\mathrm{d}A$. Bốn thói quen bắt được lỗi này. Thứ nhất là hình vẽ: vẽ một phần tử và đọc các cạnh của nó, và thừa số nằm trong hình vẽ. Thứ hai là đơn vị: $\mathrm{d}A$ là một diện tích và $\mathrm{d}V$ là một thể tích, và một góc không có đơn vị, nên $\mathrm{d}r\,\mathrm{d}\varphi$ không thể là một diện tích. Thứ ba là một trường hợp đã biết: tính diện tích của một đĩa hoặc thể tích của một quả cầu bằng phần tử trước khi dùng nó cho việc gì khác. Thứ tư là dấu. Khi các tọa độ mới chạy theo chiều ngược lại, như với $x = v$ và $y = u$, định thức âm, và phần tử lấy giá trị tuyệt đối của nó; một khối lượng không bao giờ âm.

Quy tắc này cũng có giới hạn. Ánh xạ phải một đối một trên miền: nếu $\varphi$ chạy từ 0 đến $4\pi$, mỗi điểm của đĩa được đếm hai lần, và diện tích ra $2\pi R^2$. Nơi $J = 0$, như tại $r = 0$ trong tọa độ cực hay trên trục $\theta = 0$ trong tọa độ cầu, ánh xạ ép một đường thành một điểm, và góc không có giá trị ở đó. Một đường không có diện tích, nên tích phân không thay đổi, nhưng một công thức chia cho $J$, hay cho $\sin\theta$, sẽ hỏng trên đường đó. Cùng các thừa số này xuất hiện cả ở những nơi xa cơ học. Phân bố tốc độ của các phân tử khí có thừa số $4\pi$ nhân với bình phương tốc độ. Đó là phần tử vỏ cầu của @eq:mul-shell-element, trong một không gian có các trục là ba thành phần của vận tốc.

::: check chk:mul-jacobian
1. Tìm $J$ với $x = (u + v)\ell$ và $y = (u - v)\ell$, trong đó $\ell$ là một chiều dài cố định. Diện tích của ảnh của hình vuông $0 \le u \le 1$, $0 \le v \le 1$ là bao nhiêu? Hãy vẽ nó.
2. Tìm ba vectơ cạnh của tọa độ trụ, @eq:mul-cylindrical, và chứng tỏ rằng hộp của chúng có thể tích $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$.
3. Một tấm hình elip có các bán trục \qty{0.30}{m} và \qty{0.20}{m} và khối lượng trên một đơn vị diện tích đồng đều \qty{5.0}{kg/m^2}. Tìm khối lượng của nó, và mômen quán tính của nó đối với trục vuông góc với nó đi qua tâm, bằng @eq:mul-stretch.
:::
