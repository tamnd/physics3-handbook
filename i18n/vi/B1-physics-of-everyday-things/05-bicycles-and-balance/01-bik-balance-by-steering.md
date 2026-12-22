---
title: Giữ thăng bằng bằng cách lái
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/01-bik-balance-by-steering.md
source_hash: "7de73325"
translator: agent
reviewed_by: ""
---

Hãy giữ một chiếc xe đạp đứng thẳng rồi buông tay ra, và nó đổ sang một bên. Hãy ngồi trên nó ở đèn đỏ mà không đặt chân xuống đất, và bạn cũng đổ. Thế nhưng cũng chiếc xe đạp đó đứng được khi bạn đạp nó đi. Trong mục này chúng ta tìm xem một chiếc xe đạp đứng yên đổ nhanh thế nào, và người đi xe ngăn cú đổ bằng cách lái ra sao. Đáp án cho câu hỏi thứ nhất của ô Dự đoán đi ra từ mô hình.

## Xe đạp như một con lắc ngược

Hãy nhìn một chiếc xe đạp và người đi xe từ phía sau (@fig:bik-pendulum). Hai bánh chạm đất tại hai điểm, điểm này sau điểm kia. Đường thẳng qua hai điểm này là đường tiếp xúc. Xe đạp có thể nghiêng quanh đường này, sang trái hoặc sang phải, như một con lắc đứng ngược đầu. Chúng ta gọi góc giữa xe đạp và phương thẳng đứng là góc nghiêng $\phi$.

::: figure fig:bik-pendulum {fig=b1-05-pendulum width=0.55}
Một chiếc xe đạp và người đi xe nhìn từ phía sau, như một con lắc ngược. Đường tiếp xúc chạy vào trong trang giấy ở phía dưới. Khối tâm ở khoảng cách $h$ tính từ đường này, và xe đạp nghiêng một góc $\phi$. Trọng lượng $m\const{g}$ có cánh tay đòn $h\sin\phi$ đối với đường tiếp xúc, nên nó kéo xe đạp nghiêng thêm.
:::

Chúng ta dùng một mô hình đơn giản. Xe đạp và người đi xe là một vật rắn khối lượng $m$, với toàn bộ khối lượng ở khối tâm, tại khoảng cách $h$ tính từ đường tiếp xúc. Xe đạp đứng yên, tay lái được giữ thẳng, và các lốp không trượt sang bên. Khi đó xe đạp chỉ có thể quay quanh đường tiếp xúc. Khi nó nghiêng một góc $\phi$, trọng lượng $m\const{g}$ tác dụng tại khoảng cách nằm ngang $h\sin\phi$ tính từ đường tiếp xúc. Mômen lực của nó làm xe đạp nghiêng thêm, và không có gì làm nó quay trở lại.

::: derivation der:bik-fall (Cú đổ của một chiếc xe đạp đứng yên)
Mômen lực của trọng lượng đối với đường tiếp xúc là $m\const{g}h\sin\phi$ (@eq:torque). Với toàn bộ khối lượng ở khoảng cách $h$, mômen quán tính đối với đường này là $I = mh^2$ (@eq:moment-of-inertia). Xe đạp quay quanh một đường cố định, nên $\tau = I\alpha$ (@eq:tau-i-alpha) cho
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi . $$
Với góc nghiêng nhỏ, $\sin\phi \approx \phi$ với $\phi$ tính bằng radian, và
$$ \ddot\phi = \frac{\phi}{T_\mathrm{f}^2} , \qquad T_\mathrm{f} = \sqrt{\frac{h}{\const{g}}} . $$ {#eq:bik-fall}
Thời gian $T_\mathrm{f}$ là hằng số thời gian của cú đổ. Một chiếc xe đạp bắt đầu từ trạng thái nghỉ ở góc nghiêng $\phi_0$ đi theo
$$ \phi = \phi_0 \cosh\frac{t}{T_\mathrm{f}} , $$
vì đạo hàm bậc hai của $\cosh(t/T_\mathrm{f})$ là $\cosh(t/T_\mathrm{f})/T_\mathrm{f}^2$, và tại $t = 0$ góc nghiêng là $\phi_0$ và tốc độ thay đổi của góc nghiêng bằng không. Góc nghiêng đạt tới góc $\phi_1$ tại thời điểm
$$ t_1 = T_\mathrm{f}\,\operatorname{arcosh}\frac{\phi_1}{\phi_0} \approx T_\mathrm{f} \ln\frac{2\phi_1}{\phi_0} , $$ {#eq:bik-fall-time}
trong đó dạng thứ hai đúng khi $\phi_1$ lớn gấp nhiều lần $\phi_0$, vì khi đó $\cosh x \approx \mathrm{e}^x/2$.
:::

Mô hình có bốn điều kiện: góc nghiêng nhỏ, khối lượng tập trung tại một điểm, xe đạp đứng yên với tay lái được giữ thẳng, và các lốp không trượt. Góc nghiêng không cần phải rất nhỏ. Ở $30°$, $\sin\phi$ là 0,500 và $\phi$ là 0,524 rad, chênh lệch nhỏ hơn 5 phần trăm.

@eq:bik-fall-time chứa một điều bất ngờ. Thời gian đổ chỉ phụ thuộc vào góc ban đầu qua một hàm lôgarit. Một chiếc xe đạp bắt đầu gần phương thẳng đứng hơn mười lần chỉ mất thêm $T_\mathrm{f}\ln 10 = 2{,}3\,T_\mathrm{f}$ để đổ. Khi góc nghiêng đã lớn gấp vài lần $\phi_0$, nó tăng lên $\mathrm{e}$ lần sau mỗi khoảng thời gian $T_\mathrm{f}$, nên một góc nghiêng nhỏ sớm trở thành một góc nghiêng lớn. Không bao giờ có thể giữ một chiếc xe đạp đứng yên thẳng đứng nhờ may mắn.

::: example ex:bik-fall (Cú đổ từ góc nghiêng 5°)
Một người đi xe ngồi yên trên xe đạp ở đèn đỏ, chân đặt trên bàn đạp. Khối tâm của người và xe đạp ở độ cao $h = \qty{1.1}{m}$ so với mặt đất, một giá trị mô hình. Xe đạp nghiêng $5°$. Xe mất bao lâu để đạt góc nghiêng $30°$, nơi người đi xe không còn cứu được nó? Xe mất bao lâu nếu bắt đầu từ góc nghiêng $1°$?

*Ước lượng.* $T_\mathrm{f} = \sqrt{1{,}1/10}\ \unit{s} \approx \qty{0.33}{s}$. Tỉ số của hai góc là 6, và $\ln 12 \approx 2{,}5$, nên cú đổ mất khoảng $2{,}5 \times \qty{0.33}{s} \approx \qty{0.8}{s}$.

*Lời giải.* Theo @eq:bik-fall,
$$ T_\mathrm{f} = \sqrt{\frac{\qty{1.1}{m}}{\const{g}}} = \qty{0.335}{s} . $$
Theo @eq:bik-fall-time, từ $5°$ đến $30°$,
$$ t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 6 = \qty{0.335}{s} \times 2.478 = \qty{0.830}{s} . $$
Từ $1°$ đến $30°$ tỉ số là 30, và $t_1 = \qty{0.335}{s} \times \operatorname{arcosh} 30 = \qty{0.335}{s} \times 4{,}094 = \qty{1.37}{s}$.

*Kiểm tra.* Bắt đầu gần phương thẳng đứng hơn năm lần chỉ cho thêm $\qty{0.54}{s}$, và $T_\mathrm{f}\ln 5 = \qty{0.335}{s} \times 1{,}609 = \qty{0.539}{s}$. Một lời giải từng bước trên máy tính cho phương trình đầy đủ $\ddot\phi = (\const{g}/h)\sin\phi$ cho $\qty{0.832}{s}$ từ $5°$ đến $30°$, nên phép gần đúng góc nhỏ ở đây sai lệch chưa tới một phần trăm. Cũng lời giải đó cho $\qty{1.22}{s}$ từ $5°$ cho đến khi xe đạp nằm hẳn xuống đất. Vậy đáp án cho ô Dự đoán là khoảng một giây.
:::

Mô hình bỏ qua việc người đi xe và xe đạp không phải là một điểm. Một vật có khối lượng phân bố rộng có mômen quán tính lớn hơn đối với đường tiếp xúc, nên nó đổ chậm hơn một chút. Một bài toán ở cuối chương tìm xem chậm hơn bao nhiêu.

::: figure fig:bik-fall-time {fig=b1-05-fall-time width=0.75}
Góc nghiêng theo thời gian của một chiếc xe đạp đứng yên với $h = \qty{1.1}{m}$, từ mô hình góc nhỏ của @eq:bik-fall-time, với các góc ban đầu $1°$, $2°$ và $5°$. Đường nét đứt đánh dấu $30°$. Ba đường cong có hình dạng gần như nhau, chỉ dịch dọc theo trục thời gian: mỗi lần góc ban đầu giảm một nửa thì thời gian thêm $T_\mathrm{f}\ln 2 = \qty{0.23}{s}$.
:::

## Lái các bánh xuống dưới khối tâm

Người đi xe không thể đẩy vào không khí. Các lực theo phương ngang duy nhất lên xe đạp và người đi xe đến từ mặt đất, tại hai điểm tiếp xúc. Vậy người đi xe giữ thăng bằng bằng cách di chuyển các điểm tiếp xúc. Khi xe đạp nghiêng sang trái, người đi xe lái sang trái. Khi đó xe đạp chạy trên một đường cong sang trái, và các điểm tiếp xúc dịch sang trái, trở lại dưới khối tâm (@fig:bik-contact-line). Đây là lí do một người đi xe bắt đầu đổ sang một bên thì lái về phía bên đó.

::: figure fig:bik-contact-line {fig=b1-05-contact-line width=0.85}
Giữ thăng bằng bằng cách lái, nhìn từ trên xuống (trên) và từ phía sau (dưới). (a) Xe đạp nghiêng sang trái: khối tâm ở bên trái đường tiếp xúc. (b) Người đi xe lái sang trái, xe đạp chạy trên một đường cong sang trái, và đường tiếp xúc dịch sang trái tới dưới khối tâm. (c) Xe đạp lại đứng thẳng.
:::

Người đi xe phải lái bao nhiêu? Khi bánh trước được xoay một góc lái nhỏ $\delta$ so với hướng thẳng phía trước, xe đạp chạy trên một đường tròn. Hãy coi trục lái là thẳng đứng, và cho các lốp lăn mà không trượt sang bên. Khi đó mỗi bánh chuyển động theo mặt phẳng của chính nó, và tâm của đường tròn nằm ở chỗ hai trục bánh xe, kéo dài sang bên, gặp nhau. Với $\delta$ nhỏ tính bằng radian, bán kính là
$$ R = \frac{w}{\delta} , $$ {#eq:bik-turn-radius}
trong đó $w$ là chiều dài cơ sở, khoảng cách giữa hai điểm tiếp xúc. Khi đó các điểm tiếp xúc chuyển động trên đường tròn với tốc độ $v$, nên chúng có gia tốc theo phương ngang $v^2/R = v^2\delta/w$ (@eq:centripetal-acceleration).

::: derivation der:bik-steer-lean (Góc nghiêng của một chiếc xe đạp đang chạy)
Hãy lấy hệ quy chiếu chuyển động cùng đường tiếp xúc. Trong hệ này đường tiếp xúc đứng yên, và mỗi vật, ngoài các lực thật của nó, còn có lực quán tính $-m\mathbf{A}$ (@eq:linear-inertial-force), trong đó $\mathbf{A}$ là gia tốc theo phương ngang $v^2\delta/w$ của các điểm tiếp xúc. Lực này tác dụng tại khối tâm, hướng ra xa tâm của đường rẽ. Hãy đo $\phi$ và $\delta$ dương về cùng một phía. Khi đó trọng lượng có mômen lực $m\const{g}h\sin\phi$ đối với đường tiếp xúc, về phía đó, và lực quán tính có mômen lực $mAh\cos\phi$, về phía kia. Như trong @der:bik-fall,
$$ mh^2\,\ddot\phi = m\const{g}h\sin\phi - m\frac{v^2\delta}{w}h\cos\phi . $$
Với góc nhỏ, $\sin\phi \approx \phi$ và $\cos\phi \approx 1$, và
$$ h\,\ddot\phi = \const{g}\phi - \frac{v^2}{w}\,\delta . $$ {#eq:bik-steer-lean}
:::

@eq:bik-steer-lean đúng với góc nhỏ, với khối lượng tập trung tại một điểm, trục lái được coi là thẳng đứng và không có trượt sang bên. Nó cũng cần một góc lái thay đổi chậm. Một lần xoay tay lái nhanh làm khung sau quay quanh bánh sau, và điều đó thêm một số hạng chứa tốc độ thay đổi của $\delta$, số hạng mà chúng ta bỏ qua.

Số hạng thứ nhất của @eq:bik-steer-lean là cú đổ của một chiếc xe đạp đứng yên. Số hạng thứ hai là công cụ của người đi xe. Lái về phía nghiêng, $\delta > 0$ khi $\phi > 0$, làm chậm cú đổ hoặc đảo ngược nó. Góc lái giữ cho góc nghiêng $\phi$ không đổi, với $\ddot\phi = 0$, là
$$ \delta = \frac{\const{g}w\phi}{v^2} . $$
Hãy lấy chiều dài cơ sở $w = \qty{1.0}{m}$, một giá trị mô hình, và góc nghiêng $5° = \qty{0.0873}{rad}$. Ở $\qty{2.0}{m/s}$, tốc độ đi bộ chậm bên cạnh xe đạp, góc lái là $\const{g} \times \qty{1.0}{m} \times 0{,}0873/(\qty{2.0}{m/s})^2 = \qty{0.214}{rad}$, tức $12{,}3°$. Ở $\qty{20}{km/h}$, tức $\qty{5.56}{m/s}$, góc lái là $\qty{0.0278}{rad}$, tức $1{,}59°$. Một chiếc xe đạp chạy nhanh chỉ cần những lần xoay tay lái nhỏ để đứng được, còn một chiếc chạy chậm cần những lần xoay lớn. Ở $v = 0$ không có góc lái nào giúp được. Đây là lí do một chiếc xe đạp đứng yên thì đổ còn một chiếc đang chạy thì không nhất thiết đổ.

Để đưa xe đạp trở lại thẳng đứng, người đi xe lái nhiều hơn mức này một chút, để số hạng thứ hai thắng. Khi đó xe đạp rẽ một chút về phía nghiêng trong lúc nó dựng lên. Người đi xe thực hiện những lần chỉnh nhỏ như vậy liên tục, phần lớn mà không biết.

## Hai vết bánh

Các lần chỉnh để lại dấu vết trên nền đất ướt. Bánh sau gắn cố định vào khung, nên nó luôn lăn theo hướng mà khung chỉ tới. Bánh trước ở phía trước bánh sau khoảng một chiều dài cơ sở $w$, và đó là bánh mà người đi xe xoay. Mỗi lần chỉnh làm điểm tiếp xúc trước dịch sang bên trước, và bánh sau đi theo sau đó, trên một đường cong trơn hơn. Vì vậy vết bánh trước lượn sang cả hai bên của vết bánh sau và cắt nó (@fig:bik-tracks).

::: figure fig:bik-tracks {fig=b1-05-tracks width=0.85}
Hai vết bánh của một chiếc xe đạp nhìn từ trên xuống, từ một mô hình của chuyển động. Vết bánh sau (nét liền) trơn; vết bánh trước (nét đứt) lượn ra xa hơn về mỗi bên. Tại ba điểm của vết bánh sau, tiếp tuyến vẽ về phía trước một đoạn bằng chiều dài cơ sở $w$ kết thúc trên vết bánh trước.
:::

Hai vết bánh tuân theo một quy tắc. Hãy vẽ tiếp tuyến của vết bánh sau tại một điểm bất kì, hướng về phía đầu xe, và đi dọc theo nó một khoảng $w$. Bạn tới vết bánh trước, tại chỗ bánh trước đã ở cùng thời điểm đó. Quy tắc đúng vì khung xe chỉ dọc theo vết bánh sau và điểm tiếp xúc trước ở phía trước khoảng $w$ dọc theo khung. Với góc lái nhỏ, điểm tiếp xúc trước gần như nằm trên đường thẳng của khung, nên quy tắc sai lệch chỉ một phần nhỏ của $w$. Quy tắc chỉ đúng theo chiều tiến. Một tiếp tuyến vẽ theo chiều ngược lại gặp vết bánh trước ở một khoảng cách thay đổi từ điểm này sang điểm khác, hoặc không gặp nó. Vì vậy từ hai vết bánh trên một con đường, bạn có thể biết xe đạp đã đi theo chiều nào.

::: check chk:bik-balance-by-steering
1. Một đứa trẻ trên một chiếc xe đạp nhỏ có khối tâm ở độ cao $\qty{0.60}{m}$ so với mặt đất. Hằng số thời gian của cú đổ là bao nhiêu? Một đứa trẻ đổ nhanh hơn hay chậm hơn một người lớn?
2. Hãy dùng @eq:bik-steer-lean để nói một người đi xe đang đứng yên có thể làm gì để ngăn cú đổ bằng cách lái.
3. Ở tốc độ nào một người đi xe cần góc lái gấp đôi góc lái ở $\qty{5.0}{m/s}$ để giữ cùng một góc nghiêng?
:::
