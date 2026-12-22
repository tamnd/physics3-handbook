---
title: Định thức Jacobi
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/05-mul-jacobian.md
source_hash: "b0b8ae76"
translator: agent
reviewed_by: ""
---

Hãy kéo một bức ảnh trên màn hình cho rộng gấp đôi. Mỗi hình vuông nhỏ trong ảnh thành một hình chữ nhật có diện tích gấp đôi, và một khuôn mặt tròn thành hình elip. Nếu kéo xiên bức ảnh thì mỗi hình vuông thành một hình bình hành. Tọa độ mới cũng làm như vậy với một lưới ô vuông. Ta đã tìm các thừa số $r$, $s$ và $r^2\sin\theta$ từ ba hình vẽ riêng, nhưng với hình elip hay chiếc hộp xiên thì không có sẵn hình vẽ như thế. Một quy tắc cho thừa số trong mọi trường hợp: một hình vuông nhỏ của tọa độ mới trở thành một hình bình hành nhỏ, và thừa số chính là diện tích hình bình hành ấy.

## Một hình vuông nhỏ trở thành một hình bình hành

Lấy các tọa độ mới $u$ và $v$, còn các tọa độ cũ là hàm của chúng, $x(u, v)$ và $y(u, v)$. Trong mục này, $u$ và $v$ là các số thuần túy trừ khi có ghi chú khác, còn $x$ và $y$ là các chiều dài. Đánh dấu một hình chữ nhật nhỏ trong mặt phẳng $uv$, có các đỉnh $(u, v)$ và $(u + \mathrm{d}u, v + \mathrm{d}v)$. Ánh xạ biến nó thành một miền nhỏ của mặt phẳng $xy$ (@fig:mul-jacobian-cell). Trên các cạnh ngắn như vậy, ánh xạ gần như tuyến tính, nên miền ấy gần như một hình bình hành. Khi $u$ tăng thêm $\mathrm{d}u$ mà $v$ giữ cố định, điểm dịch chuyển một vectơ
$$ \mathbf{a} = \left( \frac{\partial x}{\partial u},\ \frac{\partial y}{\partial u} \right) \mathrm{d}u , $$
và khi $v$ tăng thêm $\mathrm{d}v$ mà $u$ giữ cố định, nó dịch chuyển một vectơ
$$ \mathbf{b} = \left( \frac{\partial x}{\partial v},\ \frac{\partial y}{\partial v} \right) \mathrm{d}v . $$
Kí hiệu $\partial x/\partial u$ là một đạo hàm riêng: tốc độ thay đổi của $x$ theo $u$ khi giữ $v$ cố định. Hai vectơ này là hai cạnh của hình bình hành. Theo @sec:vec-cross-product, diện tích hình bình hành là độ dài tích có hướng của hai vectơ. Với hai vectơ trong mặt phẳng $xy$, đó là giá trị tuyệt đối của $a_x b_y - a_y b_x$. Vậy phần tử diện tích là
$$ \mathrm{d}A = \lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , \qquad J = \frac{\partial x}{\partial u}\frac{\partial y}{\partial v} - \frac{\partial x}{\partial v}\frac{\partial y}{\partial u} . $$ {#eq:mul-jacobian}
Số $J$ là định thức Jacobi của phép đổi biến, đặt theo tên Carl Jacobi, người đã nghiên cứu nó năm 1841 [@jacobi1841]. Nó là định thức của ma trận gồm bốn đạo hàm riêng, và math3:N2, Chương 4, xét nó theo cách đó. Hình vẽ cho thấy ý nghĩa của $J$. Lấy diện tích hình bình hành nhỏ chia cho diện tích $\mathrm{d}u\,\mathrm{d}v$ của hình chữ nhật ban đầu, ta được $\lvert J \rvert$. Con số ấy cho biết tại mỗi điểm, ánh xạ làm diện tích giãn ra bao nhiêu lần.

::: figure fig:mul-jacobian-cell {fig=f3-04-jacobian-cell width=1}
(a) Một hình chữ nhật nhỏ có các cạnh $\mathrm{d}u$ và $\mathrm{d}v$ trong mặt phẳng $uv$. (b) Ảnh của nó trong mặt phẳng $xy$: một miền nhỏ gần với hình bình hành (màu nhấn) có các cạnh $\mathbf{a} = (\partial x/\partial u,\ \partial y/\partial u)\,\mathrm{d}u$ và $\mathbf{b} = (\partial x/\partial v,\ \partial y/\partial v)\,\mathrm{d}v$. Diện tích của nó là $\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v$. Các đường lưới cong là các đường $u$ không đổi và $v$ không đổi.
:::

Với phần tử này, ta chuyển được mọi tích phân kép sang tọa độ mới. Với khối lượng của một tấm phẳng, tính bằng kilôgam,
$$ \iint_D \sigma\,\mathrm{d}x\,\mathrm{d}y = \iint_{D'} \sigma\,\lvert J \rvert\,\mathrm{d}u\,\mathrm{d}v , $$ {#eq:mul-change-of-variables}
trong đó $D'$ là miền của mặt phẳng $uv$ mà ánh xạ biến thành $D$, và $\sigma$ được viết dưới dạng hàm của $u$ và $v$. Chương 11 của math3:N2 chứng minh quy tắc này cho một ánh xạ một đối một và trơn. Phép chứng minh diễn đạt chính xác điều ta thấy trên hình. Ảnh cong của các hình chữ nhật nhỏ lát kín miền $D$, và sai số của mỗi hình bình hành là nhỏ so với diện tích của nó.

## Lại là thừa số của tọa độ cực

Hãy thử quy tắc trên tọa độ cực, $x = r\cos\varphi$ và $y = r\sin\varphi$, với $u = r$ và $v = \varphi$. Bốn đạo hàm là $\partial x/\partial r = \cos\varphi$, $\partial y/\partial r = \sin\varphi$, $\partial x/\partial\varphi = -r\sin\varphi$ và $\partial y/\partial\varphi = r\cos\varphi$. Vậy
$$ J = \cos\varphi \cdot r\cos\varphi - (-r\sin\varphi)\sin\varphi = r\left(\cos^2\varphi + \sin^2\varphi\right) = r , $$
đúng là thừa số của @eq:mul-polar-element. Ở đây $u = r$ là một chiều dài, nên $J$ là một chiều dài, và $\lvert J \rvert\,\mathrm{d}r\,\mathrm{d}\varphi$ lại là một diện tích. Hai vectơ cạnh là $(\cos\varphi, \sin\varphi)\,\mathrm{d}r$ dọc theo tia và $(-\sin\varphi, \cos\varphi)\,r\,\mathrm{d}\varphi$ dọc theo đường tròn: chúng vuông góc với nhau, và độ dài của chúng là các cạnh $\mathrm{d}r$ và $r\,\mathrm{d}\varphi$ của @fig:mul-polar-element.

Trong ba chiều có ba vectơ cạnh, mỗi vectơ ứng với một tọa độ. Chiếc hộp nhỏ do chúng dựng nên có thể tích bằng tích hỗn tạp của ba vectơ, @eq:vec-triple, tức là định thức của ma trận 3 nhân 3 gồm chín đạo hàm riêng. Với tọa độ trụ và tọa độ cầu có một lối tắt. Các vectơ cạnh vuông góc với nhau từng đôi một, nên thể tích chiếc hộp bằng tích độ dài các cạnh. Với tọa độ cầu, các độ dài này là $1$, $r$ và $r\sin\theta$, nhân với $\mathrm{d}r$, $\mathrm{d}\theta$ và $\mathrm{d}\varphi$. Thừa số là $r^2\sin\theta$, như ta đã tìm từ hình vẽ ở @eq:mul-spherical-element. Tọa độ có các vectơ cạnh vuông góc với nhau gọi là tọa độ trực giao, và Chương 9 dùng chúng cho gradient và divergence.

## Elip

Một elip có các bán trục $a$ và $b$ là miền $x^2/a^2 + y^2/b^2 \le 1$. Trong tọa độ Descartes, muốn tính diện tích của nó, ta phải dùng cùng phép đổi biến như với nửa hình tròn ở @sec:mul-double. Kéo giãn một đĩa tròn thì dễ hơn. Đặt
$$ x = a\xi , \qquad y = b\eta , $$ {#eq:mul-stretch}
trong đó $\xi$ và $\eta$ là các số thuần túy. Elip trở thành đĩa đơn vị $\xi^2 + \eta^2 \le 1$, có diện tích $\pi$. Các đạo hàm là $\partial x/\partial\xi = a$, $\partial y/\partial\eta = b$ và hai đạo hàm còn lại bằng không, nên $J = ab$: mọi hình vuông nhỏ của mặt phẳng $\xi\eta$ bị kéo giãn $a$ lần theo $x$ và $b$ lần theo $y$ (@fig:mul-ellipse-map). Khi đó
$$ A = \iint_\text{đĩa} ab\,\mathrm{d}\xi\,\mathrm{d}\eta = \pi ab . $$ {#eq:mul-ellipse-area}
Với $a = b$, đây là diện tích hình tròn, $\pi a^2$. Phép kéo giãn còn cho ta khối tâm của nửa elip mà không cần tích phân mới. Ở nửa hình tròn, khối tâm nằm ở $4/(3\pi)$ bán kính. Phép kéo giãn theo $y$ nhân mọi độ cao với $b$, nên ở nửa elip nó nằm ở $4b/(3\pi)$.

::: figure fig:mul-ellipse-map {fig=f3-04-ellipse-map width=1}
(a) Đĩa đơn vị trong mặt phẳng $\xi\eta$ với một lưới các hình vuông nhỏ; một hình vuông có diện tích $\mathrm{d}\xi\,\mathrm{d}\eta$ (màu nhấn). (b) Ảnh của nó qua $x = a\xi$, $y = b\eta$, một elip có các bán trục $a$ và $b$; hình vuông trở thành một hình chữ nhật có diện tích $ab\,\mathrm{d}\xi\,\mathrm{d}\eta$ (màu nhấn). Mọi ô đều bị kéo giãn theo cùng thừa số $ab$, nên diện tích của elip là $\pi ab$.
:::

::: example ex:mul-ellipse (Diện tích mà Trái Đất quét được trong một năm)
Trong @ex:vec-earth-orbit, khoảng cách gần nhất từ Trái Đất đến Mặt Trời trong năm 2025 (nói chính xác, từ khối tâm của Trái Đất và Mặt Trăng) là $r_\mathrm{min} = \qty{1.471009e11}{m}$ và khoảng cách lớn nhất là $r_\mathrm{max} = \qty{1.520893e11}{m}$. Quỹ đạo là một elip với Mặt Trời ở một tiêu điểm. Tìm diện tích của quỹ đạo, rồi so sánh diện tích quét được trong mỗi giây với một nửa giá trị $\qty{4.4551e15}{m^2/s}$ của $\lvert \mathbf{r} \times \mathbf{v} \rvert$ đã tìm được ở ví dụ đó.

*Các bán trục.* Với một elip có Mặt Trời ở một tiêu điểm, trục lớn bằng $r_\mathrm{min} + r_\mathrm{max}$, và bán trục nhỏ là trung bình nhân của hai khoảng cách. Vậy $a = (r_\mathrm{min} + r_\mathrm{max})/2 = \qty{1.495951e11}{m}$ và $b = \sqrt{r_\mathrm{min} r_\mathrm{max}} = \qty{1.495743e11}{m}$.

*Diện tích.* Theo @eq:mul-ellipse-area, $A = \pi a b = \qty{7.0295e22}{m^2}$. Quỹ đạo gần với một đường tròn: $b$ chỉ ngắn hơn $a$ 1,4 phần $10^4$.

*Tốc độ.* Trái Đất đi hết một vòng elip này, từ một điểm gần nhất đến điểm gần nhất tiếp theo, trong $t = \qty{3.155843e7}{s}$, một năm cận điểm dài 365,2596 ngày. Đường nối từ Mặt Trời quét được $A/t = \qty{2.2275e15}{m^2/s}$.

*Kiểm tra.* Theo định luật II Kepler, tốc độ diện tích không đổi và bằng một nửa của $\lvert \mathbf{r} \times \mathbf{v} \rvert$, $\qty{2.2276e15}{m^2/s}$. Hai giá trị chỉ lệch nhau 4 phần $10^5$. Phần chênh lệch đó không phải là sai số của tích phân: quỹ đạo không phải là một elip chính xác, vì các hành tinh khác cũng hút Trái Đất.
:::

## Phép quay và phép trượt

Hai ánh xạ giữ nguyên mọi diện tích. Một phép quay một góc cố định $\varphi_0$, $x = u\cos\varphi_0 - v\sin\varphi_0$ và $y = u\sin\varphi_0 + v\cos\varphi_0$, có $J = \cos^2\varphi_0 + \sin^2\varphi_0 = 1$. Một phép trượt, $x = u + kv$ và $y = v$ với $k$ là một hằng số, đẩy mỗi đường nằm ngang sang bên, càng lên cao đẩy càng xa. Nó cũng có $J = 1 \cdot 1 - k \cdot 0 = 1$. Hình vuông trở thành hình bình hành có cùng đáy và cùng chiều cao, nên cùng diện tích (@fig:mul-shear-rotate). Hãy đẩy nghiêng một cỗ bài: dù nghiêng thế nào, thể tích của cỗ bài vẫn không đổi. Đây là nguyên lí mà Cavalieri phát biểu năm 1635 [@cavalieri1635]. Phép kéo giãn $a$ lần và $b$ lần, như với elip, nhân mọi diện tích với $ab$. Một ánh xạ tuyến tính bất kì nhân mọi diện tích với giá trị tuyệt đối của định thức của nó.

::: figure fig:mul-shear-rotate {fig=f3-04-shear-rotate width=1}
Một hình vuông đơn vị có vẽ một đường tròn bên trong, qua ba ánh xạ tuyến tính. (a) Một phép quay $30^\circ$: $J = 1$, cùng hình vuông đó bị quay đi. (b) Một phép trượt với $k = 0{,}6$: $J = 1$, một hình bình hành có cùng đáy và chiều cao, và đường tròn trở thành một elip có cùng diện tích. (c) Một phép kéo giãn 2 lần theo $x$ và 0,5 lần theo $y$: cũng có $J = 1$. Mỗi hình màu xám có diện tích bằng hình vuông đơn vị.
:::

## Tại sao không bao giờ quên thừa số

Lỗi phổ biến nhất khi đổi tọa độ là bỏ quên thừa số, và viết $\mathrm{d}r\,\mathrm{d}\varphi$ thay cho $\mathrm{d}A$. Bốn thói quen sau giúp ta phát hiện lỗi này. Một là vẽ một phần tử rồi đọc các cạnh của nó: thừa số nằm ngay trên hình vẽ. Hai là kiểm tra đơn vị. Góc không có đơn vị, nên $\mathrm{d}r\,\mathrm{d}\varphi$ là một chiều dài và không thể là diện tích $\mathrm{d}A$. Ba là thử phần tử với một trường hợp đã biết, diện tích hình tròn hay thể tích quả cầu, trước khi dùng nó vào việc khác. Bốn là để ý dấu. Khi các tọa độ mới xếp theo chiều ngược lại, như với $x = v$ và $y = u$, định thức âm. Phần tử lấy giá trị tuyệt đối của định thức, vì diện tích hay khối lượng không bao giờ âm.

Quy tắc này cũng có giới hạn. Ánh xạ phải là một đối một trên miền lấy tích phân. Nếu $\varphi$ chạy từ 0 đến $4\pi$, mỗi điểm của đĩa được đếm hai lần, và diện tích tính ra là $2\pi R^2$. Cũng cần cẩn thận ở những chỗ $J = 0$, như tại $r = 0$ trong tọa độ cực hay trên trục $\theta = 0$ trong tọa độ cầu. Ở đó ánh xạ ép cả một đường thành một điểm, và góc không có giá trị xác định. Một đường không có diện tích, nên tích phân không đổi. Nhưng một công thức có phép chia cho $J$, hay cho $\sin\theta$, thì không dùng được trên đường đó.

Ta còn gặp lại các thừa số này ở những lĩnh vực khác hẳn cơ học. Phân bố tốc độ của các phân tử khí có thừa số $4\pi$ nhân với bình phương tốc độ. Đó là phần tử vỏ cầu của @eq:mul-shell-element, trong một không gian mà ba trục là ba thành phần của vận tốc.

::: check chk:mul-jacobian
1. Tìm $J$ với $x = (u + v)\ell$ và $y = (u - v)\ell$, trong đó $\ell$ là một chiều dài cố định. Hình vuông $0 \le u \le 1$, $0 \le v \le 1$ có ảnh với diện tích bao nhiêu? Hãy vẽ ảnh đó.
2. Tìm ba vectơ cạnh của tọa độ trụ, @eq:mul-cylindrical, và chứng tỏ rằng hộp của chúng có thể tích $s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$.
3. Một tấm hình elip có các bán trục \qty{0.30}{m} và \qty{0.20}{m} và khối lượng trên một đơn vị diện tích ở mọi chỗ là \qty{5.0}{kg/m^2}. Dùng @eq:mul-stretch, tìm khối lượng của tấm, và mômen quán tính đối với trục đi qua tâm và vuông góc với tấm.
:::
