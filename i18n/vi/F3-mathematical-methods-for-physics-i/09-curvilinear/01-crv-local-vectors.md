---
title: Các vectơ đơn vị quay
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/01-crv-local-vectors.md
source_hash: "6e7d3753"
translator: agent
reviewed_by: ""
---

Trên một bản đồ phẳng, hướng đông ở đâu cũng như nhau. Quanh một tâm thì không. Hãy đứng trên một vòng đu quay và chỉ tay ra xa trục của nó: khi vòng quay, cánh tay bạn chỉ về một hướng mới của căn phòng ở mỗi thời điểm. Tọa độ cực mô tả một điểm của mặt phẳng bằng khoảng cách $r$ tới gốc tọa độ và góc $\varphi$ tính từ trục $x$, như trong @eq:mul-polar. Mục này cho mỗi điểm một cặp hướng riêng, tìm xem chúng quay thế nào, và dùng chúng để viết vận tốc và gia tốc của một vật chuyển động trên một đường cong.

## Hai hướng tại mỗi điểm

Tại một điểm có tọa độ cực $r$ và $\varphi$, có hai hướng tự nhiên. Hướng thứ nhất chỉ ra xa gốc, theo cách điểm di chuyển khi $r$ tăng và $\varphi$ giữ nguyên. Hướng thứ hai chỉ theo cách điểm di chuyển khi $\varphi$ tăng và $r$ giữ nguyên: dọc theo đường tròn qua điểm, ngược chiều kim đồng hồ. Các vectơ đơn vị của chúng là
$$ \hat{\mathbf{r}} = \cos\varphi\,\hat{\mathbf{x}} + \sin\varphi\,\hat{\mathbf{y}} , \qquad \hat{\boldsymbol{\varphi}} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} . $$ {#eq:crv-polar-unit}
Mỗi vectơ có độ dài $\sqrt{\cos^2\varphi + \sin^2\varphi} = 1$, và tích vô hướng của chúng là $-\cos\varphi\sin\varphi + \sin\varphi\cos\varphi = 0$, nên chúng vuông góc với nhau. Chúng là các **vectơ đơn vị địa phương**: các vectơ đơn vị thuộc về một điểm và thay đổi theo điểm đó. Tại $\varphi = 0$ chúng là $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$; tại $\varphi = 90^\circ$ chúng là $\hat{\mathbf{y}}$ và $-\hat{\mathbf{x}}$ (@fig:crv-polar-vectors).

::: figure fig:crv-polar-vectors {fig=f3-09-polar-vectors width=0.8}
Cặp $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ tại bốn điểm của mặt phẳng. Mỗi cặp vuông góc, và các cặp tại những điểm có cùng $\varphi$ là như nhau, dù $r$ bằng bao nhiêu.
:::

Cặp này chỉ phụ thuộc vào $\varphi$. Hai điểm trên cùng một tia từ gốc có cùng $\hat{\mathbf{r}}$ và cùng $\hat{\boldsymbol{\varphi}}$, còn tại chính gốc thì không vectơ nào được xác định. Một vectơ tại điểm đó có thể viết theo cặp này là $\mathbf{F} = F_r\,\hat{\mathbf{r}} + F_\varphi\,\hat{\boldsymbol{\varphi}}$, với $F_r = \mathbf{F} \cdot \hat{\mathbf{r}}$ và $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}}$, vì cặp này vuông góc. Vị trí của chính điểm đó là $\mathbf{r} = r\,\hat{\mathbf{r}}$: nó không có phần nào dọc theo $\hat{\boldsymbol{\varphi}}$.

## Cặp vectơ quay thế nào

Lấy đạo hàm @eq:crv-polar-unit theo $\varphi$. Đạo hàm của $\cos\varphi$ là $-\sin\varphi$ và của $\sin\varphi$ là $\cos\varphi$, nên
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}\varphi} = -\sin\varphi\,\hat{\mathbf{x}} + \cos\varphi\,\hat{\mathbf{y}} = \hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}\varphi} = -\cos\varphi\,\hat{\mathbf{x}} - \sin\varphi\,\hat{\mathbf{y}} = -\hat{\mathbf{r}} . $$ {#eq:crv-unit-derivatives}
@fig:crv-turning cho thấy vì sao. Khi điểm đi vòng một góc nhỏ $\mathrm{d}\varphi$, vectơ đơn vị $\hat{\mathbf{r}}$ quay cùng góc đó. Đầu mút của nó di chuyển dọc theo một đường tròn bán kính 1, một khoảng nhỏ $\mathrm{d}\varphi$, theo hướng của $\hat{\boldsymbol{\varphi}}$. Đầu mút của $\hat{\boldsymbol{\varphi}}$ cũng di chuyển $\mathrm{d}\varphi$, về phía gốc, theo hướng của $-\hat{\mathbf{r}}$. Một vectơ đơn vị không thể dài ra, nên mỗi thay đổi đều vuông góc với chính vectơ đó.

::: figure fig:crv-turning {fig=f3-09-turning width=1 interactive=turning-vectors}
(a) Một điểm đi vòng quanh gốc một góc $\mathrm{d}\varphi$, và $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ của nó quay theo. (b) Hai vectơ $\hat{\mathbf{r}}$ vẽ từ một điểm: hiệu $\mathrm{d}\hat{\mathbf{r}}$ của chúng có độ dài $\mathrm{d}\varphi$ và hướng theo $\hat{\boldsymbol{\varphi}}$. Trên trang web bạn kéo điểm đi quanh mặt phẳng, và cặp vectơ đi theo nó.
:::

Bây giờ cho điểm chuyển động theo thời gian, để $r(t)$ và $\varphi(t)$ thay đổi. Viết một dấu chấm cho đạo hàm theo $t$: $\dot r = \mathrm{d}r/\mathrm{d}t$ và $\dot\varphi = \mathrm{d}\varphi/\mathrm{d}t$, tốc độ quay. Các vectơ đơn vị chỉ phụ thuộc vào $t$ qua $\varphi$, nên quy tắc dây chuyền và @eq:crv-unit-derivatives cho
$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot\varphi\,\hat{\boldsymbol{\varphi}} , \qquad \frac{\mathrm{d}\hat{\boldsymbol{\varphi}}}{\mathrm{d}t} = -\dot\varphi\,\hat{\mathbf{r}} . $$ {#eq:crv-unit-rates}

## Vận tốc và gia tốc

Vị trí là $\mathbf{r} = r\,\hat{\mathbf{r}}$, một tích của hai đại lượng thay đổi. Quy tắc đạo hàm của một tích và @eq:crv-unit-rates cho vận tốc:
$$ \mathbf{v} = \dot r\,\hat{\mathbf{r}} + r\,\frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot r\,\hat{\mathbf{r}} + r\dot\varphi\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-velocity}
Phần thứ nhất là tốc độ ra xa gốc. Phần thứ hai là tốc độ đi vòng quanh gốc: một điểm ở khoảng cách $r$ quay với tốc độ $\dot\varphi$ thì đi dọc theo đường tròn của nó với tốc độ $r\dot\varphi$, như một điểm trên một bánh xe đang quay.

Lấy đạo hàm thêm một lần, lại như các tích. Phần thứ nhất cho $\ddot r\,\hat{\mathbf{r}} + \dot r\dot\varphi\,\hat{\boldsymbol{\varphi}}$. Phần thứ hai, $r\dot\varphi\,\hat{\boldsymbol{\varphi}}$, có ba thừa số thay đổi, và cho $\dot r\dot\varphi\,\hat{\boldsymbol{\varphi}} + r\ddot\varphi\,\hat{\boldsymbol{\varphi}} - r\dot\varphi^2\,\hat{\mathbf{r}}$, trong đó số hạng cuối đến từ $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. Gom các số hạng dọc theo mỗi vectơ đơn vị:
$$ \mathbf{a} = \bigl(\ddot r - r\dot\varphi^2\bigr)\,\hat{\mathbf{r}} + \bigl(r\ddot\varphi + 2\dot r\dot\varphi\bigr)\,\hat{\boldsymbol{\varphi}} . $$ {#eq:crv-polar-acceleration}
Mỗi số hạng trong bốn số hạng có một ý nghĩa. $\ddot r$ là tốc độ tăng của tốc độ ra xa gốc. $-r\dot\varphi^2$ là số hạng *hướng tâm*: một vật trên đường tròn, với $r$ cố định, vẫn có gia tốc về phía tâm, độ lớn $v^2/r$ với $v = r\dot\varphi$. $r\ddot\varphi$ là tốc độ tăng của tốc độ đi vòng khi $\dot\varphi$ tăng. $2\dot r\dot\varphi$ là *số hạng Coriolis*. Nó có hai nửa bằng nhau: một $\dot r\dot\varphi$ đến từ sự quay của $\hat{\mathbf{r}}$, làm vận tốc hướng ra $\dot r\,\hat{\mathbf{r}}$ xoay đi, và nửa kia đến từ sự tăng của $r$, làm tốc độ $r\dot\varphi$ đi vòng lớn hơn khi tốc độ quay cố định.

::: example ex:crv-car (Một ô tô tăng tốc trên khúc cua)
Một ô tô chạy quanh một khúc cua là một cung tròn bán kính $R = \qty{50}{m}$. Tại một thời điểm tốc độ của nó là $v = \qty{12.0}{m/s}$, và nó tăng tốc với \qty{1.5}{m/s^2} (@fig:crv-car-curve). Tìm gia tốc của nó tại thời điểm đó.

*Ước lượng.* Riêng việc ôm cua đã cần $v^2/R$, khoảng $144/50 \approx 3$ theo \unit{m/s^2}, về phía tâm; việc tăng tốc thêm khoảng 1,5 dọc theo đường. Tổng lớn hơn 3 một chút, hướng vào trong và hơi về phía trước.

*Các tốc độ.* Đặt gốc ở tâm của cung. Khi đó $r = R$ không đổi, nên $\dot r = \ddot r = 0$. Tốc độ là $v = R\dot\varphi$, nên $\dot\varphi = v/R = \qty{0.240}{rad/s}$, và tốc độ tăng của tốc độ là $R\ddot\varphi$, nên $\ddot\varphi = (\qty{1.5}{m/s^2})/R = \qty{0.0300}{rad/s^2}$.

*Gia tốc.* Theo @eq:crv-polar-acceleration,
$$ a_r = -R\dot\varphi^2 = -(\qty{50}{m})(\qty{0.240}{rad/s})^2 = \qty{-2.88}{m/s^2} , \qquad a_\varphi = R\ddot\varphi = \qty{1.50}{m/s^2} . $$
Số hạng Coriolis bằng không, vì $\dot r = 0$. Độ lớn là $\sqrt{2{,}88^2 + 1{,}50^2} = \qty{3.25}{m/s^2}$, hợp với hướng về tâm góc $\arctan(1{,}50/2{,}88) = 27{,}5^\circ$, về phía đầu xe.

*Kiểm tra.* Phần hướng tâm là $v^2/R = 144/50 = 2{,}88$ theo \unit{m/s^2}, gia tốc hướng tâm của vật lí phổ thông. Lốp xe phải cho toàn bộ lực $m\,(\qty{3.25}{m/s^2})$ bằng ma sát, nên trên một mặt đường phẳng hệ số ma sát nghỉ phải ít nhất là $a/g = 0{,}33$, với $g = \const{g}$. Hai giây sau, ở \qty{15.0}{m/s}, riêng phần hướng tâm đã là \qty{4.50}{m/s^2}.
:::

::: figure fig:crv-car-curve {fig=f3-09-car-curve width=1 interactive=car-curve}
(a) Một ô tô trên khúc cua bán kính \qty{50}{m}, với vận tốc dọc theo đường và gia tốc tách thành phần hướng về tâm và phần dọc theo đường. (b) Hai phần và tổng của chúng khi ô tô tăng tốc, theo tốc độ. Trên trang web một thanh trượt đặt tốc độ, và hai phần cùng góc của tổng thay đổi theo.
:::

Ô tô trong ví dụ chuyển động trên một đường tròn, và hai trong bốn số hạng triệt tiêu. Một vật đi ra dọc theo một cánh tay đang quay, như một hạt cườm trên một thanh quay, có $\dot r \ne 0$ và $\dot\varphi \ne 0$ cùng lúc, và cần số hạng Coriolis: thanh phải đẩy hạt cườm sang bên, với $2\dot r\dot\varphi$ trên một đơn vị khối lượng, để giữ nó trên thanh. @exr:crv-turntable-walk hỏi lực đẩy này lên một người đi ra trên một bệ quay.

::: check chk:crv-local-vectors
1. Viết $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ tại $\varphi = 180^\circ$ theo $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$.
2. Viết vectơ $\mathbf{F} = 3\,\hat{\mathbf{x}}$ theo cặp $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\varphi}}$ tại điểm có $\varphi = 30^\circ$.
3. Một vật chuyển động trên tia $\varphi = 45^\circ$ ra xa gốc với \qty{2.0}{m/s}. Những số hạng nào của @eq:crv-polar-acceleration khác không?
4. Một điểm chuyển động đều trên một đường tròn bán kính \qty{0.30}{m} với \qty{2.0}{rad/s}. Tìm gia tốc của nó từ @eq:crv-polar-acceleration.
:::
