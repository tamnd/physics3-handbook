---
title: Hệ quy chiếu chuyển động có gia tốc theo một đường thẳng
source: content/M1-mechanics/13-accelerated-frames/01-linear-acceleration.md
source_hash: "eced1a55"
translator: agent:m1ch13
reviewed_by: ""
---

Đặt một quả bóng lên sàn một xe buýt đang chạy đều trên đường bằng, và nó nằm yên ở chỗ bạn đặt. Người lái hãm phanh, và quả bóng lăn về phía trước dù không ai chạm vào nó. Nhìn từ trong xe, định luật 1 Newton không còn đúng. Các định luật Newton đúng trong hệ quy chiếu quán tính, nơi một vật không chịu lực nào chuyển động với vận tốc không đổi (Chương 3). Với các chuyển động của mục này, mặt đất là một hệ như vậy với độ chính xác tốt. Xe buýt đang hãm, thang máy đang khởi động và ô tô đang vào cua thì không. Thế nhưng ta thường muốn mô tả chuyển động từ bên trong chúng, vì các dụng cụ đo đi cùng với chúng. Mục này tìm quy tắc cho một hệ quy chiếu chuyển động có gia tốc theo một đường thẳng và không quay.

## Hai cách nhìn xe buýt đang hãm {#sec:bus-two-views}

Coi quai treo của @fig:opening-bus-pendulum là một quả nặng nhỏ khối lượng $m$ treo trên một sợi dây nhẹ. Chờ đến khi quả nặng treo yên trong xe ở góc $\theta$ so với phương thẳng đứng, trong khi xe hãm với gia tốc không đổi $\mathbf{A}$. Hai lực tác dụng lên quả nặng: trọng lượng $m\mathbf{g}$ của nó, hướng xuống, và lực căng $\mathbf{F}_T$ của dây, dọc theo dây.

Nhìn từ mặt đường, quả nặng chuyển động cùng với xe, nên gia tốc của nó là $\mathbf{A}$, nằm ngang và hướng về phía sau. Theo định luật 2 Newton, tổng hai lực bằng $m\mathbf{A}$. Các thành phần thẳng đứng triệt tiêu nhau, và thành phần nằm ngang của lực căng bằng $mA$:
$$ F_T\cos\theta = mg, \qquad F_T\sin\theta = mA. $$
Chia phương trình thứ hai cho phương trình thứ nhất:
$$ \tan\theta = \frac{A}{g}. $$ {#eq:bus-tilt}
Dây nghiêng sao cho lực căng của nó hướng lên trên và về phía sau. Vậy quả nặng treo lệch về phía trước so với điểm treo.

Nhìn từ trong xe, quả nặng đứng yên. Gia tốc của nó bằng không, nhưng hai lực ấy vẫn có tổng $m\mathbf{A}$, khác không. Định luật 2 Newton không đúng trong xe. Nó lại đúng nếu ta thêm một lực nữa, $-m\mathbf{A}$, hướng về phía trước. Khi đó ba lực có tổng bằng không, và quả nặng đứng yên. @fig:bus-two-frames vẽ hai giản đồ lực.

::: figure fig:bus-two-frames {fig=m1-13-bus-two-frames width=0.85 interactive=bus-two-frames}
Quả nặng của @fig:opening-bus-pendulum khi xe buýt hãm, trong hai hệ quy chiếu. (a) Trong hệ quy chiếu gắn với mặt đất, lực căng $\mathbf{F}_T$ và trọng lượng $m\mathbf{g}$ có tổng bằng $m\mathbf{A}$, hướng về phía sau: quả nặng chậm lại cùng với xe. (b) Trong hệ quy chiếu gắn với xe, quả nặng đứng yên. Lực quán tính $-m\mathbf{A}$ hướng về phía trước, và ba lực khép kín thành một tam giác. Trên trang web, bạn đặt mức hãm của xe, và hai giản đồ thay đổi cùng nhau.
:::

## Lực quán tính {#sec:inertial-force}

::: definition def:non-inertial-frame (Hệ quy chiếu phi quán tính)
Một **hệ quy chiếu phi quán tính** là một hệ quy chiếu chuyển động có gia tốc hay quay so với một hệ quy chiếu quán tính. Trong một hệ quy chiếu phi quán tính, một vật không chịu lực nào không giữ được vận tốc không đổi.
:::

Xe buýt đang hãm là một hệ quy chiếu phi quán tính. Phép suy ra tiếp theo cho quy tắc với mọi hệ quy chiếu chuyển động có gia tốc và không quay. @fig:inertial-force-vector vẽ hai hệ quy chiếu.

::: figure fig:inertial-force-vector {fig=m1-13-inertial-force-vector width=0.6}
Hệ quy chiếu quán tính $S$, với gốc $O$, và hệ quy chiếu $S'$, với gốc $O'$ và các trục song song với các trục của $S$. Vectơ $\mathbf{R}$ đi từ $O$ đến $O'$, và $\mathbf{A} = \ddot{\mathbf{R}}$ là gia tốc của $S'$. Một vật tại $P$ có vị trí $\mathbf{r}$ trong $S$ và $\mathbf{r}'$ trong $S'$, với $\mathbf{r} = \mathbf{R} + \mathbf{r}'$.
:::

::: derivation der:linear-inertial-force (Phương trình chuyển động trong một hệ quy chiếu có gia tốc và không quay)
Cho $S$ là một hệ quy chiếu quán tính và $S'$ là một hệ quy chiếu có các trục luôn song song với các trục của $S$. Gốc $O'$ của $S'$ ở vị trí $\mathbf{R}(t)$ trong $S$, với gia tốc $\mathbf{A} = \ddot{\mathbf{R}}$. Cả hai hệ quy chiếu dùng cùng một đồng hồ và cùng các độ dài, như trong toàn bộ cơ học Newton. Một vật ở vị trí $\mathbf{r}$ trong $S$ có vị trí
$$ \mathbf{r}' = \mathbf{r} - \mathbf{R} $$
trong $S'$. Các trục không quay, nên các thành phần của một vectơ là như nhau trong hai hệ quy chiếu, và ta có thể lấy đạo hàm từng thành phần. Lấy đạo hàm hai lần, ta được các vận tốc và các gia tốc:
$$ \mathbf{v}' = \mathbf{v} - \dot{\mathbf{R}}, \qquad \mathbf{a}' = \mathbf{a} - \mathbf{A}. $$
Trong $S$, định luật 2 Newton đúng: $m\mathbf{a} = \mathbf{F}$, trong đó $\mathbf{F}$ là tổng các lực mà các vật khác tác dụng lên vật. Thay $\mathbf{a} = \mathbf{a}' + \mathbf{A}$ vào:
$$ m\mathbf{a}' = \mathbf{F} - m\mathbf{A}. $$ {#eq:linear-inertial-force}
:::

::: lean der:linear-inertial-force
Lean kiểm tra phép suy ra này cho một vật và một gốc $O'$ chuyển động trong một không gian định chuẩn thực bất kì. Mỗi chuyển động có một vị trí, một vận tốc và một gia tốc, mỗi đại lượng là đạo hàm của đại lượng trước nó. Chuyển động so với $O'$ có vị trí $\mathbf{r} - \mathbf{R}$, vận tốc $\mathbf{v} - \dot{\mathbf{R}}$ và gia tốc $\mathbf{a} - \mathbf{A}$. Nếu $m\mathbf{a} = \mathbf{F}$ tại mọi thời điểm, thì Lean chỉ ra @eq:linear-inertial-force tại mọi thời điểm. Gia tốc $\mathbf{A}$ có thể thay đổi theo thời gian. Việc các trục không quay là một giả thiết trong Lean: nó trừ các vectơ trong cùng một không gian.
:::

Vậy trong $S'$, định luật 2 Newton giữ nguyên dạng nếu ta thêm lực $-m\mathbf{A}$ vào các lực của các vật khác.

::: definition def:inertial-force (Lực quán tính)
Trong một hệ quy chiếu phi quán tính, một **lực quán tính** là một số hạng mà phương trình chuyển động cần có, thêm vào các lực của các vật khác. Trong một hệ quy chiếu có gia tốc $\mathbf{A}$ và không quay, lực quán tính tác dụng lên một vật khối lượng $m$ là $-m\mathbf{A}$.
:::

Lực quán tính khác các lực của Chương 3 và 4 ở ba điểm. Không vật nào tác dụng nó, nên không có lực cùng cặp với nó theo định luật 3 Newton. Nó tỉ lệ với khối lượng của vật. Và nó mất đi khi bạn chuyển sang một hệ quy chiếu quán tính. Một số sách gọi nó là lực ảo hay lực giả. Chữ "ảo" không có nghĩa là các tác dụng của nó không có thật: quai treo nghiêng, và một hành khách không thắt dây an toàn trượt về phía trước. Nó có nghĩa là lực sinh ra từ việc chọn hệ quy chiếu, chứ không từ một vật khác.

Khi $\mathbf{A}$ không đổi, lực quán tính $-m\mathbf{A}$ tác dụng như một trọng lực đều bổ sung. Trong xe buýt đang hãm, quả nặng chịu [trọng lực hiệu dụng]{.idx} $\mathbf{g} - \mathbf{A}$, có độ lớn $\sqrt{g^2 + A^2}$, nghiêng góc $\theta$ của @eq:bus-tilt so với phương thẳng đứng. Quả nặng treo dọc theo nó, và dao động quanh nó như một con lắc dao động quanh phương thẳng đứng.

::: example ex:bus-pendulum (Quai treo trong một xe buýt đang hãm)
Một xe buýt hãm với gia tốc $A = \qty{3.0}{m/s^2}$. Một quả nặng khối lượng $m = \qty{0.20}{kg}$ treo trên một sợi dây dài $L = \qty{0.30}{m}$ từ trần xe. Với $g = \const{g}$, tìm góc nghiêng của dây, lực căng của nó, và chu kì của các dao động nhỏ quanh góc nghiêng đó.

*Ước lượng.* $A$ vào khoảng $g/3$, nên góc nghiêng nhỏ hơn $\arctan(1/3)$ một chút, khoảng 18 độ, và lực căng lớn hơn trọng lượng vài phần trăm, $mg \approx \qty{2}{N}$.

*Lời giải.* Theo @eq:bus-tilt,
$$ \theta = \arctan\frac{A}{g} = \qty{17.0}{\degree}. $$
Lực căng cân bằng với trọng lượng và lực quán tính gộp lại, mà tổng của chúng bằng $m$ nhân với trọng lực hiệu dụng trên một đơn vị khối lượng:
$$ F_T = m\sqrt{g^2 + A^2} = \qty{2.05}{N}. $$
Một con lắc trong trọng trường đều $g$ có chu kì $2\pi\sqrt{L/g}$ (Chương 6). Trong xe buýt, thay $g$ bằng $\sqrt{g^2 + A^2}$:
$$ T = 2\pi\sqrt{\frac{L}{\sqrt{g^2 + A^2}}} = \qty{1.07}{s}. $$

*Kiểm tra.* Với $A = 0$, góc nghiêng bằng không, lực căng là $mg = \qty{1.96}{N}$ và chu kì là $T = 2\pi\sqrt{L/g} = \qty{1.10}{s}$. Trong @fig:opening-bus-pendulum, quai treo bắt đầu đứng yên ở $0^\circ$ khi xe bắt đầu hãm, nên nó dao động quanh góc nghiêng 17 độ. Lần lắc đầu tiên của nó đạt $30{,}4^\circ$: gần gấp đôi góc nghiêng. Nó chưa tới gấp đôi góc nghiêng vì sự tắt dần và vì xe bắt đầu hãm trong một khoảng thời gian ngắn, chứ không phải ngay lập tức.
:::

Mô hình cần $\mathbf{A}$ không đổi. Một xe buýt thật hãm mạnh hơn hay nhẹ hơn từ giây này sang giây khác, và khi đó quai treo không bao giờ đứng yên. Nó dao động quanh một góc nghiêng thay đổi theo mức hãm, và nó theo kịp các thay đổi với độ trễ cỡ một phần chu kì của nó. Dù vậy, góc nghiêng trung bình qua vài lần lắc cho mức hãm trung bình, nên một quai treo là một gia tốc kế thô sơ.

## Lại nói về thang máy

Ở Chương 1, một điện thoại đã đo độ cao của một chuyến đi thang máy. Thang máy cũng là một hệ quy chiếu có gia tốc, hướng lên hay hướng xuống. Nhìn từ bên trong, một người khối lượng $m$ đứng trên cân thì đứng yên. Ba lực tác dụng: trọng lượng $m\mathbf{g}$, lực đẩy $\mathbf{F}_N$ của cân, và lực quán tính $-m\mathbf{A}$. Với trục $y$ hướng lên, tổng của chúng bằng không:
$$ F_N - mg - mA_y = 0, \qquad F_N = m(g + A_y). $$ {#eq:lift-scale}
Cân chỉ $F_N$, hoặc, nếu nó được chia độ theo kilôgam, chỉ $F_N/g$. Khi thang máy đi lên nhanh dần, hay đi xuống chậm dần, thì $A_y > 0$ và cân chỉ nhiều hơn khối lượng của bạn. @fig:lift-frames vẽ các lực và số chỉ của cân trong một chuyến đi.

::: figure fig:lift-frames {fig=m1-13-lift-frames width=1.0}
(a) Một người đứng trên cân trong một thang máy đi lên nhanh dần với gia tốc $\mathbf{A}$. Lực đẩy $\mathbf{F}_N$ của cân lớn hơn trọng lượng $m\mathbf{g}$. (b) Số chỉ $F_N/g$ của cân với một người \qty{70}{kg} trong một chuyến đi lên. Thang máy tăng tốc với gia tốc \qty{1.2}{m/s^2} trong \qty{2}{s}, chuyển động với tốc độ \qty{2.4}{m/s} trong \qty{6}{s}, và giảm tốc với gia tốc \qty{1.2}{m/s^2} trong \qty{2}{s}. Cân chỉ \qty{78.6}{kg}, \qty{70}{kg} và \qty{61.4}{kg}. Đồ thị này là một mô hình, với các đoạn chuyển tiếp \qty{0.25}{s} ở mỗi lần thay đổi.
:::

::: example ex:lift-frame-scale (Một cái cân trong thang máy)
Một người khối lượng $m = \qty{70}{kg}$ đứng trên một cái cân trong thang máy. Thang máy đi lên nhanh dần với gia tốc $A = \qty{1.5}{m/s^2}$. Với $g = \const{g}$, cân chỉ bao nhiêu? Cân chỉ bao nhiêu khi thang máy đi lên chậm dần với cùng độ lớn gia tốc?

*Lời giải.* Khi đi lên nhanh dần, $A_y = +A$, và theo @eq:lift-scale
$$ F_N = m(g + A) = \qty{792}{N}. $$
Một cái cân chia độ theo kilôgam chia cho $g$ và chỉ $m(g + A)/g = \qty{80.7}{kg}$. Khi đi lên chậm dần, $A_y = -A$, và
$$ F_N = m(g - A) = \qty{582}{N}, $$
mà cân chỉ là $m(g - A)/g = \qty{59.3}{kg}$.

*Kiểm tra.* Khi tốc độ không đổi, $A = 0$, và cân chỉ \qty{70}{kg}. Nếu dây cáp đứt, thang máy rơi với $A_y = -g$, và cân chỉ số không.
:::

## Gia tốc kế đo gì {#sec:accelerometer}

Bên trong điện thoại của bạn, [gia tốc kế]{.idx} là một khối thử nhỏ gắn trên các lò xo, trong một vỏ gắn chặt với điện thoại. Điện thoại đo các lò xo giãn ra bao nhiêu. @fig:accelerometer-model vẽ một mô hình với một lò xo theo phương thẳng đứng. Trong hệ quy chiếu gắn với vỏ, có gia tốc $\mathbf{a}$, khối thử $m$ đứng yên khi số chỉ ổn định. Ba lực tác dụng lên nó: lực $\mathbf{F}_s$ của lò xo, trọng lượng $m\mathbf{g}$ của nó, và lực quán tính $-m\mathbf{a}$. Tổng của chúng bằng không, nên
$$ \frac{\mathbf{F}_s}{m} = \mathbf{a} - \mathbf{g}. $$ {#eq:accelerometer}
Điện thoại hiển thị $\mathbf{F}_s/m$, lực của lò xo trên một đơn vị khối lượng. Đó không phải là gia tốc $\mathbf{a}$ của điện thoại, mà là $\mathbf{a} - \mathbf{g}$.

::: definition def:proper-acceleration (Gia tốc riêng)
**Gia tốc riêng** của một vật là $\mathbf{a} - \mathbf{g}$: gia tốc $\mathbf{a}$ của nó trong một hệ quy chiếu quán tính trừ đi gia tốc rơi tự do $\mathbf{g}$ tại chỗ của nó. Nó là tổng các lực tác dụng lên vật, trừ trọng lực, trên một đơn vị khối lượng. Một gia tốc kế đo gia tốc riêng của nó.
:::

::: figure fig:accelerometer-model {fig=m1-13-accelerometer-model width=1.0}
Một mô hình của gia tốc kế: một khối thử trên một lò xo trong một cái vỏ. (a) Nằm yên trên bàn, $\mathbf{a} = \mathbf{0}$: lò xo đỡ khối thử và đồng hồ chỉ $g$, hướng lên. (b) Khi rơi tự do, $\mathbf{a} = \mathbf{g}$: lò xo có độ dài tự nhiên và đồng hồ chỉ số không. (c) Khi đi lên nhanh dần với gia tốc $g/2$: lò xo giãn nhiều hơn và đồng hồ chỉ $1{,}5g$.
:::

Đặt điện thoại nằm yên trên bàn, nó chỉ $\qty{9.8}{m/s^2}$, hướng lên, dù nó không tăng tốc. Cái mà nó đo là lực đẩy của mặt bàn, trên một đơn vị khối lượng. Một điện thoại rơi tự do chỉ số không, dù nó tăng tốc với gia tốc $\qty{9.8}{m/s^2}$. @fig:phone-free-fall-record vẽ một mô hình của một lần thả như vậy: điện thoại được giữ yên, rơi \qty{1.00}{m} trong $\sqrt{2h/g} = \qty{0.452}{s}$, và rơi xuống một tấm đệm. Trong khi rơi, số chỉ bằng không, trừ nhiễu của cảm biến. Tấm đệm dừng điện thoại trong một thời gian ngắn, nên số chỉ nhảy lên khoảng $\qty{77}{m/s^2}$, khoảng $8g$.

::: figure fig:phone-free-fall-record {fig=m1-13-phone-free-fall-record width=0.9}
Độ lớn số chỉ của gia tốc kế điện thoại trong một mô hình của một lần thả. Điện thoại được giữ yên trong \qty{0.5}{s}, rơi \qty{1.00}{m} trong \qty{0.452}{s}, và rơi xuống một tấm đệm hoạt động như một lò xo có giảm chấn. Số chỉ bằng $g$ khi điện thoại được giữ, bằng không khi rơi, và đạt cực đại khoảng $\qty{77}{m/s^2}$ trong tấm đệm. Sau đó điện thoại nảy lên: nó rời tấm đệm trong khoảng \qty{0.3}{s}, số chỉ lại bằng không, và nó rơi xuống lần nữa với một cực đại nhỏ hơn, khoảng \qty{30}{m/s^2}. Mô hình thêm một nhiễu $\qty{0.05}{m/s^2}$, như ở một cảm biến điện thoại lấy mẫu 200 lần mỗi giây.
:::

Vậy một gia tốc kế không phân biệt được trọng lực với gia tốc. Nó không phân biệt được một điện thoại nằm yên trên Trái Đất với một điện thoại trong một tên lửa tăng tốc với gia tốc $g$ ở xa mọi ngôi sao. Mục 13.2 nêu điều này thành một nguyên lí. Một điện thoại dùng để dẫn đường phải biết $\mathbf{g}$ tại chỗ của nó và trừ nó đi. Để tìm phía nào là phía dưới, một điện thoại nằm yên dùng chính sự kiện ấy theo chiều ngược lại: số chỉ của nó là $-\mathbf{g}$.

Các nhà du hành của Trạm Vũ trụ Quốc tế (ISS) không cảm thấy trọng lượng. Ở độ cao \qty{420}{km} của trạm, trọng lực không nhỏ. Trong @ex:iss-gravity, nó bằng 88 phần trăm giá trị ở mặt đất. Trạm và phi hành đoàn cùng rơi quanh Trái Đất, và không có gì tác dụng lực lên một vật ở bên trong trạm. Gia tốc riêng của họ bằng không, như của một điện thoại đang rơi tự do. Chữ "[không trọng lượng]{.idx key="không trọng lượng"}" có nghĩa như vậy: không có lực đẩy của sàn, chứ không phải không có trọng lực.

::: example ex:iss-gravity (Trọng lực ở độ cao của ISS)
ISS bay trên quỹ đạo ở độ cao $h = \qty{420}{km}$ so với mặt đất. Lấy bán kính Trái Đất $R = \const{R_E}$ và khối lượng Trái Đất $M = \qty{5.972e24}{kg}$ (Chương 11), với $G = \const[4]{G}$. Tìm gia tốc rơi tự do $g_\mathrm{ISS}$ ở độ cao đó, và so sánh nó với $g = \const{g}$ ở mặt đất.

*Lời giải.* Theo định luật vạn vật hấp dẫn,
$$ g_\mathrm{ISS} = \frac{GM}{(R + h)^2} = \qty{8.62}{m/s^2}, $$
và tỉ số là $g_\mathrm{ISS}/g = 0{,}879$.

*Kiểm tra.* Khoảng cách từ tâm bằng $1{,}066$ lần bán kính Trái Đất, và $1/1{,}066^2 = 0{,}88$. Một gia tốc kế trong trạm chỉ số không, trừ lực cản của lớp không khí loãng, cỡ một phần triệu của $g$.
:::

::: check chk:linear-acceleration
1. Một ô tô tăng tốc từ 0 đến \qty{100}{km/h} trong \qty{8.0}{s} với gia tốc không đổi. Một cặp xúc xắc bông treo ở gương chiếu hậu. Sợi dây treo nghiêng một góc bao nhiêu, và về phía nào?
2. Trong một số hệ quy chiếu sau đây, định luật 2 Newton đúng mà không cần lực quán tính. Đó là những hệ nào? (a) một đoàn tàu chạy đều \qty{300}{km/h} trên một đường ray thẳng và nằm ngang; (b) một thang máy đang tăng tốc; (c) một ô tô vào cua với tốc độ không đổi?
3. Một điện thoại nằm phẳng trên ghế của một ô tô đang hãm với gia tốc \qty{4.0}{m/s^2}. Số chỉ của nó có độ lớn và hướng như thế nào?
4. Bạn nhảy từ một cái ghế xuống, tay cầm một điện thoại. Điện thoại chỉ bao nhiêu khi bạn ở trên không?
:::
