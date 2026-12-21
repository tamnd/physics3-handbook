---
title: Mặt cong và mặt kín
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/05-lsi-curved.md
source_hash: "6d02f702"
translator: agent
reviewed_by: ""
---

Một mặt phẳng có một pháp tuyến. Một mặt cong có một pháp tuyến quay từ điểm này sang điểm khác, và mỗi mảnh cần pháp tuyến riêng của nó. Trên một mặt trụ và trên một mặt cầu, các phần tử diện tích của Chương 4 cho ngay các mảnh và các pháp tuyến của chúng. Ở đây chúng ta dùng chúng để tìm thông lượng của một điện tích điểm qua một mặt cầu, và chúng ta thấy vì sao kết quả không phụ thuộc vào hình dạng của mặt.

## Các mảnh của một mặt trụ và một mặt cầu

Trên mặt bên của một hình trụ bán kính $s$ quanh trục $z$, các tọa độ $\varphi$ và $z$ gọi tên các điểm. Mảnh nằm giữa $\varphi$ và $\varphi + \mathrm{d}\varphi$ và giữa $z$ và $z + \mathrm{d}z$ có các cạnh $s\,\mathrm{d}\varphi$ và $\mathrm{d}z$, như trong @eq:mul-cylindrical-element. Pháp tuyến hướng ra ngoài của nó là $\hat{\mathbf{s}}$, vectơ đơn vị hướng ra xa trục. Vậy
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{s}}\,s\,\mathrm{d}\varphi\,\mathrm{d}z . $$ {#eq:lsi-cylinder-area}
Trên một mặt cầu bán kính $r$, mảnh nằm giữa $\theta$ và $\theta + \mathrm{d}\theta$ và giữa $\varphi$ và $\varphi + \mathrm{d}\varphi$ có các cạnh $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$, như trong @eq:mul-spherical-element, và pháp tuyến hướng ra ngoài $\hat{\mathbf{r}}$:
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{r}}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$ {#eq:lsi-sphere-area}
@fig:lsi-area-elements cho thấy hai mảnh này.

::: figure fig:lsi-area-elements {fig=f3-07-area-elements width=1}
Các phần tử diện tích của mặt cong. (a) Mặt bên của một hình trụ: mảnh có các cạnh $s\,\mathrm{d}\varphi$ và $\mathrm{d}z$ và pháp tuyến hướng ra ngoài $\hat{\mathbf{s}}$. (b) Một mặt cầu: mảnh có các cạnh $r\,\mathrm{d}\theta$ và $r\sin\theta\,\mathrm{d}\varphi$ và pháp tuyến hướng ra ngoài $\hat{\mathbf{r}}$.
:::

Một trường hướng dọc theo pháp tuyến và có cùng độ lớn trên cả mặt cho thông lượng trong một bước: độ lớn nhân với diện tích. Diện tích mặt bên của một hình trụ chiều cao $h$ là $\int_0^h \int_0^{2\pi} s\,\mathrm{d}\varphi\,\mathrm{d}z = 2\pi s h$. Diện tích của một mặt cầu là
$$ \int_0^{2\pi} \int_0^{\pi} r^2 \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = r^2 \times 2 \times 2\pi = 4\pi r^2 . $$

## Thông lượng của một điện tích điểm

Một điện tích điểm $q$ ở gốc tọa độ có điện trường
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0 r^2}\,\hat{\mathbf{r}} , $$ {#eq:lsi-point-field}
với $\varepsilon_0 = \const{epsilon_0}$. Trên một mặt cầu bán kính $r$ quanh điện tích, trường hướng dọc theo $\hat{\mathbf{r}}$, và với @eq:lsi-sphere-area,
$$ \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{q}{4\pi\varepsilon_0 r^2}\,r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = \frac{q}{4\pi\varepsilon_0}\,\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi . $$
Bán kính bị triệt tiêu, và tích phân trên mặt cầu là
$$ \oint_S \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{q}{4\pi\varepsilon_0} \times 4\pi = \frac{q}{\varepsilon_0} . $$ {#eq:lsi-sphere-flux}
Vòng tròn trên dấu tích phân đánh dấu một mặt kín. Trường giảm theo $1/r^2$, và diện tích của mặt cầu tăng theo $r^2$, nên mỗi mặt cầu nhận cùng một thông lượng.

Điều đó cũng đúng cho mọi mặt kín bao quanh điện tích. Mỗi hình nón nhỏ gồm các hướng đi ra từ điện tích cắt ra một mảnh của mặt. Thông lượng qua mảnh đó bằng thông lượng qua mảnh của một mặt cầu trong cùng hình nón, vì độ nghiêng của mảnh và khoảng cách của nó bù trừ nhau, như bán kính ở trên. Một điện tích ở ngoài mặt cho thông lượng bằng không: mỗi hình nón gặp mặt thì đi vào một lần và đi ra một lần, và hai phần bù trừ nhau. @fig:lsi-closed-surfaces cho thấy cả hai trường hợp và thông lượng toàn phần của một điện tích di chuyển qua một hình lập phương. Kết quả là định luật Gauss,
$$ \oint_S \mathbf{E} \cdot \mathrm{d}\mathbf{A} = \frac{Q}{\varepsilon_0} , $$ {#eq:lsi-gauss}
với $Q$ là tổng điện tích bên trong mặt kín $S$. Chương 8 chứng minh nó bằng định lí divergence, và E1 dùng nó để tìm các trường.

::: figure fig:lsi-closed-surfaces {fig=f3-07-closed-surfaces width=1 interactive=closed-surfaces}
Thông lượng của một điện tích điểm qua các mặt kín. (a) Mặt cắt của một mặt cầu với điện tích ở bên trong, lệch khỏi tâm: mỗi đường sức cắt mặt cầu một lần, đi ra. (b) Mặt cắt của một hình lập phương với điện tích ở bên ngoài: các đường gặp hình lập phương đi vào ở một phía và đi ra ở phía kia. (c) Thông lượng toàn phần qua một hình lập phương, chia cho $q/\varepsilon_0$, khi điện tích di chuyển dọc theo một đường thẳng qua nó: bằng 1 ở bên trong và 0 ở bên ngoài. Trên một mặt, nó bằng $1/2$.
:::

::: example ex:lsi-charge-sphere (Một điện tích trong một cái hộp)
Một điện tích \qty{1.0}{nC} nằm ở tâm của một mặt cầu và, trong trường hợp thứ hai, ở tâm của một hình lập phương. Tìm thông lượng qua mặt cầu, qua một nửa mặt cầu, và qua một mặt của hình lập phương.

*Ước lượng.* $1/\varepsilon_0$ vào khoảng $\qty{1.1e11}{N m^2/C^2}$, nên thông lượng toàn phần vào khoảng \qty{110}{N m^2/C}.

*Mặt cầu.* Theo @eq:lsi-sphere-flux, $\Phi = q/\varepsilon_0 = \qty{1.0e-9}{C}/\const{epsilon_0} = \qty{112.9}{N m^2/C}$.

*Nửa mặt cầu và một mặt.* Trường như nhau theo mọi hướng, nên mỗi nửa mặt cầu nhận một nửa thông lượng, \qty{56.5}{N m^2/C}. Sáu mặt của hình lập phương giống nhau khi nhìn từ tâm, và tổng là $q/\varepsilon_0$ theo @eq:lsi-gauss, nên mỗi mặt nhận $\qty{112.9}{N m^2/C}/6 = \qty{18.8}{N m^2/C}$.

*Kiểm tra.* Thông lượng qua một mặt không phụ thuộc vào kích thước của hình lập phương, cũng như thông lượng qua mặt cầu không phụ thuộc vào bán kính của nó.
:::

## Mưa trên một chiếc ô nghiêng

Mưa cho một thông lượng mà bạn cảm thấy được. Mưa rơi với tốc độ $u$ lấp đầy không khí bằng nước có thể tích $c$ trên mỗi mét khối không khí. Nước chuyển động với vận tốc $-u\,\hat{\mathbf{z}}$, và mật độ thông lượng của nó là $c u$, cường độ mưa. Mưa \qty{10}{mm/h} đổ \qty{10}{L} nước lên mỗi mét vuông mặt đất nằm ngang mỗi giờ. Bạn đi bộ với vận tốc $v\,\hat{\mathbf{x}}$. Trong hệ quy chiếu của bạn, mưa chuyển động với vận tốc $-v\,\hat{\mathbf{x}} - u\,\hat{\mathbf{z}}$. Nó tới bạn từ phía trước, hợp với phương thẳng đứng một góc $\arctan(v/u)$. Một chiếc ô diện tích $A$ nghiêng về phía trước một góc $\alpha$ có pháp tuyến $\hat{\mathbf{n}} = \sin\alpha\,\hat{\mathbf{x}} + \cos\alpha\,\hat{\mathbf{z}}$. Lượng nước mà nó hứng mỗi giây là thông lượng của nước qua nó, như @fig:lsi-umbrella cho thấy,
$$ \Phi = c\,(v\sin\alpha + u\cos\alpha)\,A . $$ {#eq:lsi-umbrella}

::: figure fig:lsi-umbrella {fig=f3-07-umbrella width=1}
Mưa qua một chiếc ô nghiêng. (a) Trong hệ quy chiếu của một người đi bộ, mưa tới từ phía trước. Chiếc ô nghiêng về phía trước một góc $\alpha$, với pháp tuyến $\hat{\mathbf{n}}$. (b) Lượng nước mà chiếc ô hứng, tính bằng lít mỗi giờ, theo $\alpha$, với mưa \qty{10}{mm/h} rơi với tốc độ \qty{6.0}{m/s}, đi bộ với tốc độ \qty{2.0}{m/s} và một chiếc ô \qty{0.785}{m^2}. Giá trị lớn nhất, \qty{8.28}{L/h}, ở $\alpha = 18{,}4^\circ$.
:::

::: example ex:lsi-umbrella (Cầm ô thế nào)
Mưa \qty{10}{mm/h} rơi với tốc độ $u = \qty{6.0}{m/s}$. Bạn đi bộ với tốc độ $v = \qty{2.0}{m/s}$ với một chiếc ô bán kính \qty{0.50}{m}. Tìm lượng nước mà chiếc ô hứng khi bạn cầm nó nằm ngang, và độ nghiêng mà tại đó nó hứng nhiều nhất.

*Ước lượng.* Khi nằm ngang, chiếc ô hứng mưa rơi trên diện tích của nó, khoảng \qty{0.8}{m^2} nhân \qty{10}{mm/h}, gần \qty{8}{L/h}. Việc đi bộ thêm vào một chút.

*Nằm ngang.* Với $\alpha = 0$, $\Phi = cuA$. Cường độ $cu$ là $\qty{10}{mm/h}$, và $A = \pi (\qty{0.50}{m})^2 = \qty{0.785}{m^2}$, nên $\Phi = \qty{7.85}{L/h}$.

*Độ nghiêng tốt nhất.* @eq:lsi-umbrella bằng $c A$ nhân với tích vô hướng của $\hat{\mathbf{n}}$ với $v\,\hat{\mathbf{x}} + u\,\hat{\mathbf{z}}$, vectơ ngược với mưa trong hệ quy chiếu của bạn. Nó lớn nhất khi $\hat{\mathbf{n}}$ hướng dọc theo vectơ đó, với $\tan\alpha = v/u = 1/3$, nên $\alpha = 18{,}4^\circ$. Khi đó
$$ \Phi = c\,\sqrt{u^2 + v^2}\,A = \qty{7.854}{L/h} \times \frac{\sqrt{40}}{6} = \qty{8.28}{L/h} . $$

*Kiểm tra.* Ở độ nghiêng tốt nhất, chiếc ô quay mặt về phía mưa như bạn thấy nó, và cả diện tích của nó làm tấm chắn. Nước mà chiếc ô hứng không tới bạn, nên độ nghiêng hứng nhiều nhất giữ bạn khô nhất.
:::

::: check chk:lsi-curved
1. Tìm thông lượng của $\mathbf{E} = (\qty{50}{N/C})\,\hat{\mathbf{s}}$ qua mặt bên của một hình trụ bán kính \qty{0.10}{m} và chiều cao \qty{0.30}{m} quanh trục $z$.
2. Một mặt kín chứa các điện tích \qty{3.0}{nC} và \qty{-1.0}{nC}. Tìm thông lượng của $\mathbf{E}$ qua nó.
3. Một điện tích nằm ngoài một cái hộp kín. Vì sao thông lượng qua một mặt có thể lớn trong khi tổng bằng không?
:::
