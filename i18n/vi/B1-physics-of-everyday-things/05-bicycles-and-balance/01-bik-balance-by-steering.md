---
title: Giữ thăng bằng bằng cách lái
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/01-bik-balance-by-steering.md
source_hash: "c1f0c66a"
translator: agent
reviewed_by: ""
---

Dựng xe đạp thẳng đứng rồi buông tay, xe sẽ đổ sang một bên. Ngồi trên xe ở đèn đỏ mà không chống chân, bạn cũng đổ theo. Vậy mà khi bạn đạp đi, cũng chiếc xe ấy lại đứng vững. Bánh xe quay thì thay đổi điều gì? Trước hết ta tìm xem xe đứng yên đổ nhanh đến đâu. Sau đó ta xem người đi xe chặn cú đổ bằng cách lái ra sao. Dọc đường, mô hình sẽ trả lời câu hỏi thứ nhất của ô Dự đoán.

## Xe đạp như con lắc ngược

Hãy nhìn xe đạp và người đi xe từ phía sau (@fig:bik-pendulum). Hai bánh chạm đất tại hai điểm, điểm này nằm sau điểm kia. Đường thẳng qua hai điểm ấy là đường tiếp xúc. Xe có thể nghiêng quanh đường này, sang trái hay sang phải, giống con lắc dựng ngược đầu. Góc giữa xe và phương thẳng đứng được gọi là góc nghiêng $\phi$.

::: figure fig:bik-pendulum {fig=b1-05-pendulum width=0.55}
Xe đạp và người đi xe nhìn từ phía sau, như con lắc ngược. Đường tiếp xúc chạy vào trong trang giấy ở phía dưới. Khối tâm cách đường này một khoảng $h$, và xe nghiêng góc $\phi$. Trọng lượng $m\const{g}$ có cánh tay đòn $h\sin\phi$ đối với đường tiếp xúc, nên nó kéo xe nghiêng thêm.
:::

Xe đổ nhanh đến đâu? Để biết, ta dùng mô hình đơn giản nhất. Xe và người là một vật rắn khối lượng $m$. Toàn bộ khối lượng nằm ở khối tâm, cách đường tiếp xúc một khoảng $h$. Xe đứng yên, tay lái giữ thẳng, và lốp không trượt ngang. Khi đó xe chỉ có thể quay quanh đường tiếp xúc. Khi xe nghiêng góc $\phi$, trọng lượng $m\const{g}$ đặt tại điểm cách đường tiếp xúc $h\sin\phi$ theo phương ngang. Mômen lực của trọng lượng làm xe nghiêng thêm, và không có gì kéo xe trở lại.

::: derivation der:bik-fall (Cú đổ của xe đạp đứng yên)
Mômen lực của trọng lượng đối với đường tiếp xúc là $m\const{g}h\sin\phi$ (@eq:torque). Toàn bộ khối lượng ở khoảng cách $h$, nên mômen quán tính đối với đường này là $I = mh^2$ (@eq:moment-of-inertia). Xe quay quanh một đường cố định, nên $\tau = I\alpha$ (@eq:tau-i-alpha) cho
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi . $$
Với góc nghiêng nhỏ, $\sin\phi \approx \phi$ khi $\phi$ tính bằng radian, và
$$ \ddot\phi = \frac{\phi}{T_\mathrm{f}^2} , \qquad T_\mathrm{f} = \sqrt{\frac{h}{\const{g}}} . $$ {#eq:bik-fall}
Thời gian $T_\mathrm{f}$ là hằng số thời gian của cú đổ. Xe bắt đầu từ trạng thái nghỉ ở góc nghiêng $\phi_0$ sẽ đi theo
$$ \phi = \phi_0 \cosh\frac{t}{T_\mathrm{f}} , $$
vì đạo hàm bậc hai của $\cosh(t/T_\mathrm{f})$ là $\cosh(t/T_\mathrm{f})/T_\mathrm{f}^2$, còn tại $t = 0$ góc nghiêng bằng $\phi_0$ và tốc độ nghiêng bằng không. Góc nghiêng đạt tới $\phi_1$ tại thời điểm
$$ t_1 = T_\mathrm{f}\,\operatorname{arcosh}\frac{\phi_1}{\phi_0} \approx T_\mathrm{f} \ln\frac{2\phi_1}{\phi_0} , $$ {#eq:bik-fall-time}
trong đó dạng thứ hai đúng khi $\phi_1$ lớn gấp nhiều lần $\phi_0$, vì lúc ấy $\cosh x \approx \mathrm{e}^x/2$.
:::

Mô hình có bốn điều kiện. Góc nghiêng nhỏ, khối lượng tập trung tại một điểm, xe đứng yên với tay lái thẳng, và lốp không trượt. Điều kiện đầu tiên lỏng hơn ta tưởng, vì góc nghiêng không cần thật nhỏ. Ở $30°$, $\sin\phi$ bằng 0,500 còn $\phi$ bằng 0,524 rad, chênh nhau chưa tới 5 phần trăm.

@eq:bik-fall-time có một điều bất ngờ. Thời gian đổ chỉ phụ thuộc vào góc ban đầu qua hàm lôgarit. Xe bắt đầu gần phương thẳng đứng hơn mười lần chỉ đổ chậm hơn $T_\mathrm{f}\ln 10 = 2{,}3\,T_\mathrm{f}$. Khi góc nghiêng đã gấp vài lần $\phi_0$, cứ sau mỗi khoảng $T_\mathrm{f}$ nó lại tăng $\mathrm{e}$ lần. Góc nghiêng nhỏ chẳng mấy chốc thành góc nghiêng lớn (@fig:bik-fall-time). Không thể nhờ may mắn mà giữ xe đứng yên thẳng đứng được.

::: example ex:bik-fall (Cú đổ từ góc nghiêng 5°)
Một người ngồi yên trên xe ở đèn đỏ, chân đặt trên bàn đạp. Khối tâm của người và xe cao $h = \qty{1.1}{m}$ so với mặt đất, đây là giá trị mô hình. Xe nghiêng $5°$. Mất bao lâu thì xe nghiêng tới $30°$, lúc người đi xe không còn cứu được nữa? Nếu bắt đầu từ $1°$ thì mất bao lâu?

*Ước lượng.* $T_\mathrm{f} = \sqrt{1{,}1/10}\ \unit{s} \approx \qty{0.33}{s}$. Tỉ số hai góc là 6, và $\ln 12 \approx 2{,}5$, nên cú đổ mất khoảng $2{,}5 \times \qty{0.33}{s} \approx \qty{0.8}{s}$.

*Lời giải.* Theo @eq:bik-fall,
$$ T_\mathrm{f} = \sqrt{\frac{\qty{1.1}{m}}{\const{g}}} = \qty{0.335}{s} . $$
Theo @eq:bik-fall-time, từ $5°$ đến $30°$,
$$ t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 6 = \qty{0.335}{s} \times 2.478 = \qty{0.830}{s} . $$
Từ $1°$ đến $30°$ tỉ số là 30, và $t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 30 = \qty{0.335}{s} \times 4{,}094 = \qty{1.37}{s}$.

*Kiểm tra.* Bắt đầu gần phương thẳng đứng hơn năm lần chỉ thêm được $\qty{0.54}{s}$, và đúng là $T_\mathrm{f}\ln 5 = \qty{0.335}{s} \times 1{,}609 = \qty{0.539}{s}$. Giải từng bước trên máy tính phương trình đầy đủ $\ddot\phi = (\const{g}/h)\sin\phi$ cho $\qty{0.832}{s}$ từ $5°$ đến $30°$. Vậy ở đây mô hình góc nhỏ sai chưa tới một phần trăm. Cũng cách giải đó cho $\qty{1.22}{s}$ từ $5°$ cho tới khi xe nằm hẳn xuống đất. Đáp án cho ô Dự đoán là khoảng một giây.
:::

Có một điều kiện không bao giờ đúng: người và xe không phải là một điểm. Vật có khối lượng trải rộng thì có mômen quán tính lớn hơn đối với đường tiếp xúc, nên đổ chậm hơn chút ít. Một bài toán cuối chương sẽ tìm xem chậm hơn bao nhiêu.

::: figure fig:bik-fall-time {fig=b1-05-fall-time width=0.75}
Góc nghiêng theo thời gian của xe đạp đứng yên với $h = \qty{1.1}{m}$, khi góc ban đầu là $1°$, $2°$ và $5°$. Các đường cong lấy từ mô hình góc nhỏ của @eq:bik-fall-time, còn đường nét đứt đánh dấu $30°$. Ba đường cong gần như cùng hình dạng, chỉ dịch dọc trục thời gian: mỗi lần góc ban đầu giảm một nửa thì thời gian thêm $T_\mathrm{f}\ln 2 = \qty{0.23}{s}$.
:::

## Lái bánh xe về dưới khối tâm

Vậy người đi xe chặn cú đổ bằng cách nào? Người đi xe không thể đẩy vào không khí. Lực ngang duy nhất lên xe và người đến từ mặt đất, tại hai điểm tiếp xúc. Nên người đi xe giữ thăng bằng bằng cách dời các điểm tiếp xúc. Khi xe nghiêng sang trái, người đi xe lái sang trái. Xe chạy theo đường cong sang trái, và các điểm tiếp xúc dịch sang trái, trở về dưới khối tâm (@fig:bik-contact-line). Vì thế ai sắp đổ về bên nào thì lái về bên ấy.

::: figure fig:bik-contact-line {fig=b1-05-contact-line width=0.85}
Giữ thăng bằng bằng cách lái, nhìn từ trên xuống (hàng trên) và từ phía sau (hàng dưới). (a) Xe nghiêng sang trái: khối tâm nằm bên trái đường tiếp xúc. (b) Người đi xe lái sang trái, và xe chạy theo đường cong sang trái. Đường tiếp xúc dịch sang trái, về dưới khối tâm. (c) Xe lại đứng thẳng.
:::

Muốn biết phải lái bao nhiêu, trước hết ta cần quỹ đạo của xe. Khi bánh trước xoay khỏi hướng thẳng một góc lái nhỏ $\delta$, xe chạy trên đường tròn. Coi trục lái là thẳng đứng, và lốp lăn không trượt ngang. Khi đó mỗi bánh chuyển động trong mặt phẳng của chính nó. Tâm đường tròn nằm ở chỗ hai trục bánh, kéo dài sang bên, cắt nhau. Với $\delta$ nhỏ tính bằng radian, bán kính là
$$ R = \frac{w}{\delta} , $$ {#eq:bik-turn-radius}
trong đó $w$ là chiều dài cơ sở, tức khoảng cách giữa hai điểm tiếp xúc. Các điểm tiếp xúc chạy trên đường tròn với tốc độ $v$, nên có gia tốc ngang $v^2/R = v^2\delta/w$ (@eq:centripetal-acceleration).

::: derivation der:bik-steer-lean (Góc nghiêng của xe đạp đang chạy)
Chọn hệ quy chiếu chuyển động cùng đường tiếp xúc. Trong hệ này đường tiếp xúc đứng yên. Ngoài các lực thật, mỗi vật còn chịu lực quán tính $-m\mathbf{A}$ (@eq:linear-inertial-force), với $\mathbf{A}$ là gia tốc ngang $v^2\delta/w$ của các điểm tiếp xúc. Lực này đặt tại khối tâm và hướng ra xa tâm vòng rẽ. Quy ước $\phi$ và $\delta$ dương về cùng một phía. Khi đó trọng lượng có mômen lực $m\const{g}h\sin\phi$ đối với đường tiếp xúc, hướng về phía ấy. Lực quán tính có mômen lực $mAh\cos\phi$ hướng về phía kia. Giống như trong @der:bik-fall,
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi - m\frac{v^2\delta}{w}h\cos\phi . $$
Với góc nhỏ, $\sin\phi \approx \phi$ và $\cos\phi \approx 1$, nên
$$ h\,\ddot\phi = \const{g}\phi - \frac{v^2}{w}\,\delta . $$ {#eq:bik-steer-lean}
:::

@eq:bik-steer-lean cho thấy người đi xe có thể chọn gì. Số hạng thứ nhất là cú đổ của xe đứng yên. Số hạng thứ hai là công cụ của người đi xe. Lái về phía xe đang nghiêng, tức $\delta > 0$ khi $\phi > 0$, sẽ làm cú đổ chậm lại hoặc đảo chiều. Góc lái giữ góc nghiêng $\phi$ không đổi, ứng với $\ddot\phi = 0$, là
$$ \delta = \frac{\const{g}w\phi}{v^2} . $$
Lấy chiều dài cơ sở $w = \qty{1.0}{m}$, là giá trị mô hình, và góc nghiêng $5° = \qty{0.0873}{rad}$. Ở $\qty{2.0}{m/s}$, bằng tốc độ dắt xe đi bộ chậm, góc lái là $\const{g} \times \qty{1.0}{m} \times 0{,}0873/(\qty{2.0}{m/s})^2 = \qty{0.214}{rad}$, tức $12{,}3°$. Ở $\qty{20}{km/h}$, tức $\qty{5.56}{m/s}$, góc lái chỉ còn $\qty{0.0277}{rad}$, tức $1{,}59°$. Xe chạy nhanh chỉ cần xoay tay lái chút ít để đứng vững, còn xe chạy chậm phải xoay nhiều. Ở $v = 0$ thì lái kiểu gì cũng vô ích. Vì thế xe đứng yên thì đổ, còn xe đang chạy thì không nhất thiết đổ.

Muốn đưa xe về thẳng đứng, người đi xe lái nhiều hơn mức này một chút để số hạng thứ hai thắng. Khi đó xe vừa dựng lên vừa rẽ nhẹ về phía nghiêng. Người đi xe chỉnh nhỏ như vậy liên tục, phần lớn mà không hề biết.

Cũng như cú đổ, @eq:bik-steer-lean đúng với góc nhỏ, khối lượng tập trung tại một điểm và không trượt ngang. Nó còn coi trục lái là thẳng đứng và cần góc lái thay đổi chậm. Xoay tay lái nhanh sẽ làm khung sau quay quanh bánh sau. Điều đó thêm một số hạng chứa tốc độ thay đổi của $\delta$, và ta bỏ qua số hạng này.

## Hai vết bánh

Các lần chỉnh để lại dấu trên nền đất ướt. Bánh sau gắn cố định vào khung, nên luôn lăn theo hướng khung chỉ tới. Bánh trước nằm phía trước, cách bánh sau khoảng một chiều dài cơ sở $w$, và đó là bánh người đi xe xoay. Mỗi lần chỉnh, điểm tiếp xúc trước dịch sang bên trước, rồi bánh sau mới theo, trên đường cong mềm hơn. Nên vết bánh trước lượn sang cả hai bên vết bánh sau và cắt qua nó (@fig:bik-tracks).

::: figure fig:bik-tracks {fig=b1-05-tracks width=0.85}
Hai vết bánh của xe đạp nhìn từ trên xuống, theo mô hình chuyển động. Vết bánh sau (nét liền) mềm mại; vết bánh trước (nét đứt) lượn rộng hơn về mỗi bên. Tại ba điểm trên vết bánh sau, tiếp tuyến kéo về phía trước một đoạn bằng chiều dài cơ sở $w$ thì dừng đúng trên vết bánh trước.
:::

Hai vết bánh tuân theo một quy tắc. Tại điểm bất kì trên vết bánh sau, vẽ tiếp tuyến hướng về phía đầu xe và đi dọc theo nó một đoạn $w$. Bạn sẽ tới vết bánh trước, đúng chỗ bánh trước có mặt cùng lúc ấy. Quy tắc đúng vì khung xe chỉ dọc vết bánh sau, còn điểm tiếp xúc trước nằm phía trước khoảng $w$ dọc theo khung. Với góc lái nhỏ, điểm tiếp xúc trước gần như nằm trên đường thẳng của khung. Nên quy tắc chỉ sai một phần nhỏ của $w$. Quy tắc chỉ đúng theo chiều tiến. Tiếp tuyến vẽ theo chiều ngược lại gặp vết bánh trước ở khoảng cách thay đổi từ điểm này sang điểm khác, hoặc không gặp. Vì thế nhìn hai vết bánh trên đường, bạn biết được xe đã đi theo chiều nào.

::: check chk:bik-balance-by-steering
1. Một em bé trên chiếc xe đạp nhỏ có khối tâm cao $\qty{0.60}{m}$ so với mặt đất. Hằng số thời gian của cú đổ là bao nhiêu? Trẻ em đổ nhanh hơn hay chậm hơn người lớn?
2. Hãy dùng @eq:bik-steer-lean để nói người đi xe đang đứng yên có thể làm gì để chặn cú đổ bằng cách lái.
3. Ở tốc độ nào người đi xe cần góc lái gấp đôi góc lái ở $\qty{5.0}{m/s}$ để giữ cùng góc nghiêng?
:::
