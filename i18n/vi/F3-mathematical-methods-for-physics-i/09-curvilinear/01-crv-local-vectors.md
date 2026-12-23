---
title: Các vectơ đơn vị quay
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/01-crv-local-vectors.md
source_hash: "982ff9ce"
translator: agent
reviewed_by: ""
---

Hãy đứng trên một vòng đu quay và chỉ tay ra xa trục quay. Bạn giữ yên cánh tay, vậy mà nó vẫn quét một vòng: lúc đầu nó chỉ vào quầy bán vé, rồi vào hàng cây, rồi ra đường phố. "Ra xa trục" là một hướng cố định đối với bạn, nhưng là một hướng luôn thay đổi đối với người bạn đứng dưới đất. Tọa độ cực cũng có đặc điểm ấy. Chúng xác định một điểm của mặt phẳng bằng khoảng cách $r$ tới gốc tọa độ và góc $\varphi$ tính từ trục $x$ (@eq:mul-polar), và ở mỗi góc, "ra xa gốc" là một hướng khác. Vì thế ta gắn cho mỗi điểm một cặp hướng riêng và tìm xem cặp đó quay thế nào. Nhờ nó, bạn viết được vận tốc và gia tốc của một vật đi trên đường cong.

## Hai hướng tại mỗi điểm

Xét một điểm có tọa độ cực $r$ và $\varphi$. Khi $r$ tăng còn $\varphi$ giữ nguyên, điểm đi ra xa gốc. Khi $\varphi$ tăng còn $r$ giữ nguyên, điểm đi dọc theo đường tròn qua nó, ngược chiều kim đồng hồ. Đó là hai hướng tự nhiên tại điểm này, và các vectơ đơn vị của chúng là
$$ \hat{\mathbf{r}} = \cos\varphi\,\hat{\mathbf{x}} + \sin\varphi\,\hat{\mathbf{y}} , \qquad \hat{\boldsymbol{\varphi}} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} . $$ {#eq:crv-polar-unit}
Mỗi vectơ có độ dài $\sqrt{\cos^2\varphi + \sin^2\varphi} = 1$, và tích vô hướng của chúng là $-\cos\varphi\sin\varphi + \sin\varphi\cos\varphi = 0$, nên chúng vuông góc với nhau. Ta gọi chúng là các **vectơ đơn vị địa phương**, vì chúng gắn với một điểm và thay đổi từ điểm này sang điểm khác. Tại $\varphi = 0$ chúng là $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$; tại $\varphi = 90^\circ$ chúng là $\hat{\mathbf{y}}$ và $-\hat{\mathbf{x}}$ (@fig:crv-polar-vectors).

::: figure fig:crv-polar-vectors {fig=f3-09-polar-vectors width=0.8}
Cặp $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ tại bốn điểm của mặt phẳng. Mỗi cặp vuông góc, và các cặp tại những điểm có cùng $\varphi$ là như nhau, dù $r$ bằng bao nhiêu.
:::

Cặp này chỉ phụ thuộc vào $\varphi$, nên mọi điểm trên cùng một tia từ gốc có chung hai vectơ đó. Tại chính gốc thì không vectơ nào được xác định. Mọi vectơ tại điểm đang xét đều viết được theo cặp này là $\mathbf{F} = F_r\,\hat{\mathbf{r}} + F_\varphi\,\hat{\boldsymbol{\varphi}}$, với $F_r = \mathbf{F} \cdot \hat{\mathbf{r}}$ và $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}}$, vì cặp này vuông góc. Vị trí của điểm là $\mathbf{r} = r\,\hat{\mathbf{r}}$, không có phần nào dọc theo $\hat{\boldsymbol{\varphi}}$.

## Cặp vectơ quay thế nào

Lấy đạo hàm @eq:crv-polar-unit theo $\varphi$. Đạo hàm của $\cos\varphi$ là $-\sin\varphi$ và của $\sin\varphi$ là $\cos\varphi$, nên
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}\varphi} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} = \hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}\varphi} = -\cos\varphi\,\hat{\mathbf{x}} - \sin\varphi\,\hat{\mathbf{y}} = -\hat{\mathbf{r}} . $$ {#eq:crv-unit-derivatives}
@fig:crv-turning cho bạn thấy cùng điều đó mà không cần đạo hàm. Khi điểm đi vòng một góc nhỏ $\mathrm{d}\varphi$, vectơ đơn vị $\hat{\mathbf{r}}$ quay đúng góc đó. Đầu mút của $\hat{\mathbf{r}}$ chạy trên đường tròn bán kính 1, nên nó đi một đoạn nhỏ $\mathrm{d}\varphi$ theo hướng của $\hat{\boldsymbol{\varphi}}$. Đầu mút của $\hat{\boldsymbol{\varphi}}$ đi một đoạn cũng dài như vậy, nhưng về phía gốc, theo hướng của $-\hat{\mathbf{r}}$. Vectơ đơn vị quay được nhưng không dài ra được, nên mỗi thay đổi đều vuông góc với chính vectơ đó.

::: figure fig:crv-turning {fig=f3-09-turning width=1 interactive=turning-vectors}
(a) Một điểm đi vòng quanh gốc một góc $\mathrm{d}\varphi$, và $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ quay theo. (b) Hai vectơ $\hat{\mathbf{r}}$ vẽ từ cùng một điểm: hiệu $\mathrm{d}\hat{\mathbf{r}}$ của chúng có độ dài $\mathrm{d}\varphi$ và hướng theo $\hat{\boldsymbol{\varphi}}$.
:::

Bây giờ cho điểm chuyển động, để $r(t)$ và $\varphi(t)$ thay đổi theo thời gian. Dấu chấm chỉ đạo hàm theo $t$: $\dot r = \mathrm{d}r/\mathrm{d}t$, và $\dot\varphi = \mathrm{d}\varphi/\mathrm{d}t$ là tốc độ quay. Các vectơ đơn vị chỉ phụ thuộc vào $t$ qua $\varphi$, nên từ quy tắc dây chuyền và @eq:crv-unit-derivatives ta được
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot\varphi\,\hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}t} = -\dot\varphi\,\hat{\mathbf{r}} . $$ {#eq:crv-unit-rates}

## Vận tốc và gia tốc

Trong $\mathbf{r} = r\,\hat{\mathbf{r}}$ cả hai thừa số đều thay đổi, nên ta tìm vận tốc bằng quy tắc đạo hàm của tích và @eq:crv-unit-rates:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-velocity}
Phần thứ nhất là tốc độ ra xa gốc. Phần thứ hai là tốc độ đi vòng quanh gốc. Một điểm cách gốc $r$ và quay với tốc độ góc $\dot\varphi$ thì chạy trên đường tròn với tốc độ $r\dot\varphi$, như một điểm trên bánh xe đang quay.

Lấy đạo hàm thêm một lần, cũng theo quy tắc đó. Từ phần thứ nhất ta được $\ddot r\,\hat{\mathbf{r}} + \dot r\dot\varphi\,\hat{\boldsymbol{\varphi}}$. Phần thứ hai, $r\dot\varphi\,\hat{\boldsymbol{\varphi}}$, có ba thừa số thay đổi, và ta được $\dot r\dot\varphi\,\hat{\boldsymbol{\varphi}} + r\ddot\varphi\,\hat{\boldsymbol{\varphi}} - r\dot\varphi^2\,\hat{\mathbf{r}}$, trong đó số hạng cuối là do $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. Bây giờ gom các số hạng dọc theo mỗi vectơ đơn vị:
$$ \mathbf{a} = \bigl(\ddot r - r\dot\varphi^2\bigr)\,\hat{\mathbf{r}} + \bigl(r\ddot\varphi + 2\dot r\dot\varphi\bigr)\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-acceleration}
Cả bốn số hạng đều có ý nghĩa. $\ddot r$ cho biết tốc độ ra xa gốc tăng nhanh thế nào. $-r\dot\varphi^2$ là số hạng *hướng tâm*. Một vật đi trên đường tròn, với $r$ cố định, vẫn có gia tốc này về phía tâm, và độ lớn là $v^2/r$ với $v = r\dot\varphi$. $r\ddot\varphi$ cho biết tốc độ đi vòng tăng nhanh thế nào khi vật quay nhanh dần. $2\dot r\dot\varphi$ là *số hạng Coriolis*, gồm hai nửa bằng nhau. Một nửa $\dot r\dot\varphi$ có là vì $\hat{\mathbf{r}}$ quay và làm vận tốc hướng ra $\dot r\,\hat{\mathbf{r}}$ đổi hướng. Nửa kia có là vì $r$ tăng: càng ra xa, cùng một tốc độ quay ứng với tốc độ $r\dot\varphi$ càng lớn.

::: example ex:crv-car (Một ô tô tăng tốc trên khúc cua)
Một ô tô chạy trên khúc cua có dạng cung tròn bán kính $R = \qty{50}{m}$. Tại một thời điểm, tốc độ của xe là $v = \qty{12.0}{m/s}$ và đang tăng \qty{1.5}{m/s^2} (@fig:crv-car-curve). Tìm gia tốc của xe tại thời điểm đó.

*Ước lượng.* Riêng việc ôm cua đã cần $v^2/R$, khoảng $144/50 \approx 3$ theo \unit{m/s^2}, về phía tâm. Việc tăng tốc thêm khoảng 1,5 dọc theo đường. Vậy ta chờ đợi một giá trị lớn hơn 3 một chút, hướng vào trong và hơi chếch về phía trước.

*Các tốc độ.* Đặt gốc tọa độ ở tâm cung tròn. Khi đó $r = R$ không đổi, nên $\dot r = \ddot r = 0$. Tốc độ là $v = R\dot\varphi$, nên $\dot\varphi = v/R = \qty{0.240}{rad/s}$, và tốc độ tăng mỗi giây một lượng $R\ddot\varphi$, nên $\ddot\varphi = (\qty{1.5}{m/s^2})/R = \qty{0.0300}{rad/s^2}$.

*Gia tốc.* Theo @eq:crv-polar-acceleration,
$$ a_r = -R\dot\varphi^2 = -(\qty{50}{m})(\qty{0.240}{rad/s})^2 = \qty{-2.88}{m/s^2} , \qquad a_\varphi = R\ddot\varphi = \qty{1.50}{m/s^2} . $$
Số hạng Coriolis bằng không, vì $\dot r = 0$. Độ lớn là $\sqrt{2{,}88^2 + 1{,}50^2} = \qty{3.25}{m/s^2}$, hợp với hướng về tâm góc $\arctan(1{,}50/2{,}88) = 27{,}5^\circ$, về phía đầu xe.

*Kiểm tra.* Phần hướng tâm là $v^2/R = 144/50 = 2{,}88$ theo \unit{m/s^2}, gia tốc hướng tâm của vật lí phổ thông. Toàn bộ lực $m\,(\qty{3.25}{m/s^2})$ phải do ma sát ở lốp xe tạo ra, nên trên mặt đường nằm ngang hệ số ma sát nghỉ phải ít nhất là $a/g = 0{,}33$, với $g = \const{g}$. Hai giây sau, ở \qty{15.0}{m/s}, riêng phần hướng tâm đã là \qty{4.50}{m/s^2}.
:::

::: figure fig:crv-car-curve {fig=f3-09-car-curve width=1 interactive=car-curve}
(a) Một ô tô trên khúc cua bán kính \qty{50}{m}, với vận tốc dọc theo đường và gia tốc tách thành phần hướng về tâm và phần dọc theo đường. (b) Hai phần và tổng của chúng khi ô tô tăng tốc, theo tốc độ.
:::

Ô tô đi trên một đường tròn, nên hai trong bốn số hạng triệt tiêu. Bây giờ hãy nghĩ tới một hạt cườm trượt ra ngoài dọc theo một thanh đang quay. Khi đó $\dot r \ne 0$ và $\dot\varphi \ne 0$ cùng lúc, và số hạng Coriolis xuất hiện. Nếu thanh quay đều, nó phải đẩy hạt cườm sang bên với lực $2\dot r\dot\varphi$ trên một đơn vị khối lượng. Trong @exr:crv-turntable-walk, bạn tìm lực đẩy này cho một người đi ra phía mép một bệ quay.

::: check chk:crv-local-vectors
1. Viết $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ tại $\varphi = 180^\circ$ theo $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$.
2. Viết vectơ $\mathbf{F} = 3\,\hat{\mathbf{x}}$ theo cặp $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ tại điểm có $\varphi = 30^\circ$.
3. Một vật chuyển động trên tia $\varphi = 45^\circ$ ra xa gốc với tốc độ \qty{2.0}{m/s}. Những số hạng nào của @eq:crv-polar-acceleration khác không?
4. Một điểm chuyển động đều trên đường tròn bán kính \qty{0.30}{m} với tốc độ góc \qty{2.0}{rad/s}. Tìm gia tốc của điểm từ @eq:crv-polar-acceleration.
:::
