---
title: Những hàng bộ lọc
source: content/Q2-quantum-mechanics/09-spin-one-half/04-spn-filters.md
source_hash: "c05b6468"
translator: agent
reviewed_by: ""
---

Chặn một chùm ở phía sau nam châm, và bạn có một bộ lọc. Nó cho qua mọi nguyên tử có một câu trả lời và giữ lại những nguyên tử kia. Với công thức của mục trước, bây giờ bạn tính được mọi hàng bộ lọc. Sau đó ta làm một việc khó làm hơn trong phòng thí nghiệm. Ta bỏ vật chắn đi và đưa hai chùm trở lại với nhau.

## Bộ lọc là một phép chiếu

Bộ lọc theo hướng $\mathbf{n}$ giữ lại phần của trạng thái dọc theo $\lvert{+\mathbf{n}}\rangle$. Ở Chương 5, đó là phép chiếu $\lvert{+\mathbf{n}}\rangle\langle{+\mathbf{n}}\rvert$ (@eq:brk-projection). Với spin, nó có một dạng ngắn. $\hat{\sigma}_{\mathbf{n}}$ cho $+1$ ở chùm bạn muốn và $-1$ ở chùm kia. Cộng thêm 1 rồi lấy một nửa, bạn được 1 và 0:
$$ \hat{P}_{\mathbf{n}} = \tfrac12\bigl(1 + \hat{\sigma}_{\mathbf{n}}\bigr) . $$ {#eq:spn-projection}

Sau bộ lọc, mọi nguyên tử đều ở trạng thái $\lvert{+\mathbf{n}}\rangle$, dù trước đó chúng thế nào. Vậy bộ lọc tiếp theo chỉ quan tâm đến góc giữa hai bộ lọc. Với một hàng bộ lọc, bạn nhân tỉ lệ của mọi bước với nhau. Mỗi bước có tỉ lệ $\cos^2\frac{\vartheta}{2}$, trong đó $\vartheta$ là góc từ bộ lọc này đến bộ lọc kế tiếp. @fig:spn-rows vẽ bốn hàng như thế. Các nguyên tử ra khỏi bộ lọc đầu được tính là 100 phần trăm.

::: figure fig:spn-rows {fig=q2-09-rows width=1 interactive=spn-filters}
Bốn hàng bộ lọc. Mũi tên trong mỗi hộp là hướng được cho qua. Các cột cho biết còn lại bao nhiêu phần số nguyên tử ra khỏi bộ lọc đầu. Trong hình động, bạn xoay tối đa bốn bộ lọc và gửi từng nguyên tử qua chúng.
:::

::: example ex:spn-row (Thêm một bộ lọc, thêm nguyên tử)
Bộ lọc đầu cho qua các nguyên tử dọc theo $z$. Bộ lọc cuối nghiêng $90°$. (a) Bao nhiêu phần số nguyên tử này qua được bộ lọc cuối? (b) Bây giờ có thêm một bộ lọc ở $45°$ đứng giữa. Bao nhiêu phần qua được cả hai?

*(a)* $\cos^2 45° = 0{,}50$.

*(b)* Có hai bước, mỗi bước $45°$. Mỗi bước có tỉ lệ $\cos^2 22{,}5° = 0{,}854$. Cả hai bước cho $0{,}854^2 = 0{,}729$.

*Đọc kết quả.* Bộ lọc ở giữa chặn bớt nguyên tử, thế mà số nguyên tử đến nơi lại nhiều hơn. Được như vậy là vì nó cho nguyên tử một trạng thái mới, gần với bộ lọc cuối hơn.
:::

Hãy đi xa hơn nữa. Bộ lọc cuối đứng ở $180°$, nên nếu không có gì giúp thì không nguyên tử nào đến nơi. Đặt $N - 1$ bộ lọc vào giữa, với các bước bằng nhau. Mỗi bước là $180°/N$, và một nửa của nó là $90°/N$. Vậy tỉ lệ là
$$ P = \Bigl(\cos^2\frac{90°}{N}\Bigr)^N . $$ {#eq:spn-many}
Với một bộ lọc ở giữa, tỉ lệ là $\frac14$. Với 5 bộ lọc, nó là 0,66, và với 17 bộ lọc, nó là 0,87. Với 179 bộ lọc, mỗi độ một chiếc, 98,6 phần trăm số nguyên tử đến nơi, và spin của chúng đã lộn ngược, @fig:spn-many. Không lực nào làm chúng quay. Chúng chỉ phải trả lời nhiều câu hỏi dễ.

::: figure fig:spn-many {fig=q2-09-many width=0.8}
Tỉ lệ nguyên tử đi từ $+z$ đến $-z$ qua một hàng gồm các bước bằng nhau, theo số bước. Với một bước, tỉ lệ bằng không.
:::

## Hai chùm trở lại với nhau

Các nguyên tử ở $\lvert{+z}\rangle$ đi vào một nam châm dọc theo $x$, và nó tách chúng thành hai chùm. Bây giờ một nam châm thứ hai, lắp ngược lại, bẻ hai chùm trở về cho đến khi chúng lại là một. Cuối cùng là một nam châm dọc theo $z$. Ta so sánh ba thí nghiệm, @fig:spn-joined. Trong thí nghiệm thứ nhất, chùm $-x$ bị chặn. Trong thí nghiệm thứ hai, cả hai chùm đều mở. Trong thí nghiệm thứ ba, cả hai đều mở, và một máy đếm đặt cạnh một chùm ghi lại từng nguyên tử mà không giữ nó lại.

::: figure fig:spn-joined {fig=q2-09-joined width=1}
Các nguyên tử ở $\lvert{+z}\rangle$ giữa hai nam châm dọc theo $x$, và nam châm cuối dọc theo $z$. (a) Một chùm bị chặn. (b) Cả hai chùm đều mở, và không ai biết được nguyên tử đã đi theo chùm nào. (c) Cả hai chùm đều mở, và một máy đếm ghi lại đường đi. Các cột cho biết trong 100 nguyên tử, bao nhiêu nguyên tử rời nam châm cuối theo $+z$ và theo $-z$.
:::

*Một chùm bị chặn.* Một nửa số nguyên tử đi qua, và chúng ở trạng thái $\lvert{+x}\rangle$. Nam châm cuối đưa một nửa của chúng lên và một nửa xuống. Vậy trong 100 nguyên tử, 25 nguyên tử đến $+z$ và 25 đến $-z$.

*Cả hai chùm đều mở.* Có thể bạn chờ đợi chùm thứ hai cũng làm như vậy. Khi đó nam châm cuối sẽ nhận 50 nguyên tử ở mỗi chùm. Nhưng các quy tắc của Chương 5 nói khác. Nếu không có gì đánh dấu con đường, hãy cộng các biên độ.

::: derivation der:spn-joined (Hai con đường đến $-z$)
*Qua $+x$.* Biên độ từ $\lvert{+z}\rangle$ đến $\lvert{+x}\rangle$ là $1/\sqrt2$, và biên độ từ $\lvert{+x}\rangle$ đến $\lvert{-z}\rangle$ là $1/\sqrt2$. Tích là $\frac12$.

*Qua $-x$.* Từ $\lvert{+z}\rangle$ đến $\lvert{-x}\rangle$ cũng là $1/\sqrt2$. Từ $\lvert{-x}\rangle$ đến $\lvert{-z}\rangle$ là $-1/\sqrt2$, theo @eq:spn-x. Tích là $-\frac12$.

*Tổng.* Với $-z$, tổng là $\frac12 - \frac12 = 0$. Với $+z$, cả hai tích là $+\frac12$, và tổng là 1.
:::

Vậy cả 100 nguyên tử đến $+z$, và không nguyên tử nào đến $-z$. Trong ngôn ngữ của toán tử, đó chỉ là một dòng. Hai chùm cộng lại là $\hat{P}_{+x} + \hat{P}_{-x} = 1$, và số 1 không làm thay đổi gì. Hai nam châm chưa đo gì cả. Chúng đã tách sóng ra rồi nhập sóng lại, và trạng thái cũ trở về.

*Một máy đếm cạnh chùm.* Bây giờ có một dấu vết của đường đi. Nguyên tử ở trong chùm này hoặc trong chùm kia, nên bạn cộng các xác suất: $\frac14 + \frac14 = \frac12$ cho mỗi đầu ra. Bạn được 50 và 50, và có ai đọc máy đếm hay không cũng vậy.

| Thí nghiệm | $+z$ | $-z$ | Quy tắc |
| --- | --- | --- | --- |
| chùm $-x$ bị chặn | 25 | 25 | chỉ có một con đường |
| cả hai chùm mở, không có dấu vết | 100 | 0 | cộng các biên độ |
| cả hai chùm mở, có dấu vết | 50 | 50 | cộng các xác suất |

: Nam châm cuối cho thấy gì với 100 nguyên tử ở $\lvert{+z}\rangle$. {#tbl:spn-joined}

Hãy nhìn hai dòng đầu. Khi bạn mở chùm thứ hai, nhiều nguyên tử hơn có thể đi qua, thế mà 25 nguyên tử ở $-z$ lại biến mất. Đó là thí nghiệm hai khe, với hai chùm thay cho hai khe (@sec:wfn-two-slits). Và nó trả lời một câu hỏi mà Q1 còn bỏ ngỏ. Có phải nam châm xoá mất câu trả lời cũ dọc theo $z$ không? Không. Nam châm chỉ phân loại. Câu trả lời cũ mất đi khi có thứ gì đó giữ lại dấu vết của đường đi.

Vậy hãy cẩn thận với câu "nam châm dọc theo $x$ đo $S_x$". Nam châm chuẩn bị một phép đo. Phép đo chỉ xong khi một vật chắn, một tấm kính hay một máy đếm đã ghi nhận chùm.

Nhập hai chùm nguyên tử lại nghe thì dễ, mà không dễ. Muốn trạng thái cũ trở về, hai con đường phải bằng nhau đến một phần nhỏ của bước sóng. Hai phần cũng phải đến nơi với cùng vận tốc. Một sai sót nhỏ ở một nam châm là đủ làm hỏng. Một thí nghiệm trọn vẹn kiểu này, với nguyên tử và từ trường không đều, mãi đến năm 2021 mới được công bố. Một nhóm ở Israel đã tách một đám mây nguyên tử rubiđi lạnh rồi nhập nó lại [@margalit2021]. Với neutron, một tinh thể tách và nhập các chùm, và ở đó người ta đã làm được từ năm 1974 [@rauch1974].

::: check chk:spn-filters
1. Một hàng bộ lọc đứng ở $0°$, $60°$ và $120°$. Trong số nguyên tử ra khỏi bộ lọc đầu, bao nhiêu phần qua được hai bộ lọc kia?
2. Các nguyên tử ở $\lvert{+x}\rangle$ đi vào một cặp nam châm dọc theo $x$, cặp này tách rồi nhập các chùm. Một chùm bị chặn. Cái gì có thể đi ra?
3. Trong thí nghiệm (b), có người đặt một máy đếm cạnh một chùm và không bao giờ nhìn vào nó. Nam châm cuối cho thấy gì?
:::
