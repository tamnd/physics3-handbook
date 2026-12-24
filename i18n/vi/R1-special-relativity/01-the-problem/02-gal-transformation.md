---
title: Phép biến đổi Galilei
source: content/R1-special-relativity/01-the-problem/02-gal-transformation.md
source_hash: "88f0f573"
translator: agent
reviewed_by: ""
---

Nếu mọi hệ quy chiếu quán tính đều tốt như nhau, thì nhà vật lí trong khoang và nhà vật lí trên mặt đất phải đổi được phép đo của người kia thành phép đo của mình. Quy tắc nào làm việc đó? M1 đã cho một quy tắc, phép biến đổi Galilei, và mục này viết nó dưới dạng mà R1 sẽ thay đổi ở Chương 3. Sau đó mục kiểm tra rằng các định luật cơ học có cùng dạng trong cả hai hệ, như nguyên lí tương đối đòi hỏi.

## Hai hệ trên một đường thẳng

Lấy hai hệ quy chiếu: $S$ gắn với mặt đất và $S'$ gắn với đoàn tàu. Tàu chuyển động dọc trục $x$ của $S$ với tốc độ không đổi $v$. Các trục của hai hệ song song, và hai gốc đi qua nhau tại thời điểm không, nên cả hai đồng hồ bắt đầu chạy lúc đó (@fig:gal-frames). Một sự kiện, như một lần đèn lóe hay một tiếng bật công tắc, có vị trí và thời điểm $(x, y, z, t)$ trong $S$ và $(x', y', z', t')$ trong $S'$.

::: figure fig:gal-frames {fig=r1-01-frames width=0.8}
Hai hệ quy chiếu của chương này. Hệ $S'$ chuyển động dọc trục $x$ của $S$ với tốc độ $v$; tại thời điểm không, hai gốc trùng nhau. Sau thời gian $t$, gốc của $S'$ đã đi được quãng $vt$, nên sự kiện ở vị trí $x$ trong $S$ nằm ở $x' = x - vt$ trong $S'$.
:::

Sau thời gian $t$, gốc của $S'$ nằm ở $x = vt$ trong $S$. Sự kiện ở vị trí $x$ khi đó cách gốc ấy một quãng $x - vt$ về phía trước. Hai tọa độ còn lại không đổi, vì chuyển động dọc theo $x$. Và Newton coi là hiển nhiên rằng hai đồng hồ, một khi đã chỉnh khớp nhau, sẽ khớp nhau mãi mãi. Vậy

$$
x' = x - vt, \qquad y' = y, \qquad z' = z, \qquad t' = t .
$$ {#eq:gal-transformation}

Đây là phép biến đổi Galilei của M1 (@eq:galilean-transformation) với vận tốc của hệ dọc theo $x$. Phép biến đổi ngược suy ra ngay: $x = x' + vt'$ và $t = t'$. Nó có cùng dạng, với $v$ thay bằng $-v$, đúng như phải thế, vì trong hệ $S'$ thì $S$ chuyển động với vận tốc $-v$.

## Điều quy tắc coi là hiển nhiên

Phương trình cuối, $t' = t$, có vẻ quá hiển nhiên để viết ra. Nó nói rằng thời gian như nhau với mọi người: khoảng thời gian giữa hai sự kiện, và thứ tự của hai sự kiện, không phụ thuộc vào hệ quy chiếu. Newton viết điều này trong *Principia* bằng những lời mạnh mẽ: thời gian tuyệt đối trôi đều đặn "không liên quan gì tới bất cứ thứ gì bên ngoài" [@newton1999, Chú giải cho các Định nghĩa].

Phương trình đầu che giấu giả thiết thứ hai. Lấy một thanh đứng yên trong $S'$, với hai đầu ở $x'_1$ và $x'_2$. Để đo chiều dài của nó trong $S$, hãy tìm hai đầu thanh tại cùng một thời điểm $t$. Khi đó $x'_2 - x'_1 = (x_2 - vt) - (x_1 - vt) = x_2 - x_1$. Chiều dài như nhau trong cả hai hệ. Cả hai kết quả đều suy ra từ quy tắc, và quy tắc được xây dựng trên kinh nghiệm hằng ngày, nơi mọi tốc độ đều rất nhỏ so với tốc độ ánh sáng. Các chương 2 tới 4 kiểm tra lại hai giả thiết này, và cả hai đều sai.

## Cộng vận tốc

Cho một vật chuyển động dọc $x$ với vận tốc $u$ trong $S$, tức là $x = ut$ cộng một hằng số. Khi đó trong $S'$ vị trí của nó là $x' = ut - vt$ cộng cùng hằng số ấy, với $t' = t$. Vận tốc của nó trong $S'$ là tốc độ biến thiên của $x'$ theo $t'$:

$$
u' = u - v .
$$ {#eq:gal-velocity}

Đây là quy tắc cộng vận tốc của M1 (@eq:velocity-transformation) trên một đường thẳng. Ở đây $u$ là vận tốc của vật, còn $v$ là vận tốc của hệ quy chiếu. Hai chữ cái này được giữ riêng biệt trong cả tập sách.

::: example ex:gal-ball-car (Quả bóng ném từ ô tô)
*Bài toán.* Ô tô chạy trên con đường thẳng với tốc độ \qty{30}{m/s}. Một hành khách ném quả bóng ra ngoài cửa sổ về phía trước với tốc độ \qty{20}{m/s} so với xe. Bóng chuyển động trên mặt đường nhanh bao nhiêu? Người đi xe đạp chạy về phía trước với tốc độ \qty{10}{m/s} thấy bóng chuyển động nhanh bao nhiêu?

*Lời giải.* Gọi $S$ là mặt đường và $S'$ là ô tô, khi đó $v = \qty{30}{m/s}$ và $u' = \qty{20}{m/s}$. Phép biến đổi ngược của @eq:gal-velocity cho $u = u' + v = \qty{50}{m/s}$. Với người đi xe đạp, lấy $S'$ chuyển động với $v = \qty{10}{m/s}$: khi đó $u' = 50 - 10 = \qty{40}{m/s}$.

*Kiểm tra.* Bóng vượt người đi xe đạp với tốc độ $\qty{40}{m/s}$, bằng $\qty{20}{m/s}$ so với xe cộng $\qty{20}{m/s}$ mà xe vượt người đi xe đạp. Ba hệ quy chiếu khớp nhau.
:::

Đây là quy tắc mà @fig:gal-predict đem ra thử, với ngọn đèn thay cho quả bóng. Nếu ánh sáng tuân theo nó, thì ánh sáng của đèn pha chuyển động trên mặt đường với tốc độ $c + \qty{30}{m/s}$.

## Cùng gia tốc, cùng lực

Lấy đạo hàm @eq:gal-velocity theo thời gian. Vận tốc $v$ của hệ không đổi và $t' = t$, nên

$$
a' = a ,
$$ {#eq:gal-acceleration}

như M1 đã chứng minh trong @prop:same-acceleration. Trong cơ học Newton, khối lượng của vật không phụ thuộc vào hệ quy chiếu. Lực phụ thuộc vào khoảng cách giữa các vật, như lực hấp dẫn và lực đàn hồi của lò xo, hoặc vào vận tốc tương đối của các vật, như lực ma sát và lực cản. Khoảng cách và vận tốc tương đối như nhau trong cả hai hệ, nên lực cũng vậy. Khi đó $F = ma$ trong $S$ cho $F = ma'$ trong $S'$. Định luật II có cùng dạng trong mọi hệ quy chiếu quán tính.

## Động lượng trong hai hệ

Định luật bảo toàn động lượng cũng phải đúng trong mọi hệ quy chiếu quán tính. Giá trị của động lượng thay đổi từ hệ này sang hệ khác; sự bảo toàn thì giữ nguyên. Một ví dụ cho thấy điều đó.

::: example ex:gal-carts (Va chạm nhìn từ hai hệ quy chiếu)
*Bài toán.* Trên đường ray nằm ngang, xe khối lượng \qty{1.0}{kg} chạy với tốc độ \qty{2.0}{m/s} đâm vào xe \qty{2.0}{kg} đang đứng yên, và hai xe dính vào nhau (@fig:gal-carts). Hãy tìm vận tốc sau va chạm, và kiểm tra động lượng và động năng trong hệ quy chiếu của đường ray và trong hệ chuyển động với vận tốc \qty{1.0}{m/s} dọc đường ray.

*Lời giải.* Trong hệ của đường ray, động lượng trước va chạm là $1{,}0 \times 2{,}0 = \qty{2.0}{kg.m/s}$. Sau va chạm, cặp xe \qty{3.0}{kg} mang cùng động lượng ấy, nên chuyển động với tốc độ $2{,}0 / 3{,}0 = \qty{0.67}{m/s}$.

Trong hệ chuyển động, @eq:gal-velocity cho các vận tốc $2{,}0 - 1{,}0 = \qty{1.0}{m/s}$ và $0 - 1{,}0 = \qty{-1.0}{m/s}$ trước va chạm, và $0{,}67 - 1{,}0 = \qty{-0.33}{m/s}$ sau va chạm. Động lượng trước là $1{,}0 \times 1{,}0 + 2{,}0 \times (-1{,}0) = \qty{-1.0}{kg.m/s}$, và sau là $3{,}0 \times (-0{,}33) = \qty{-1.0}{kg.m/s}$. Ở đây động lượng cũng được bảo toàn, với một giá trị khác.

Động năng trong hệ của đường ray là \qty{2.0}{J} trước và $\tfrac12 \times 3{,}0 \times 0{,}67^2 = \qty{0.67}{J}$ sau. Trong hệ chuyển động, nó là $0{,}5 + 1{,}0 = \qty{1.5}{J}$ trước và \qty{0.17}{J} sau. Các giá trị khác nhau, nhưng phần hao hụt là \qty{1.33}{J} trong cả hai hệ.

*Kiểm tra.* Phần hao hụt biến thành nhiệt và làm cong chốt móc, và nhiệt kế gắn trên chốt chỉ cùng một số trong mọi hệ. Vậy hai hệ phải khớp nhau về phần hao hụt, và quả thật chúng khớp.
:::

::: figure fig:gal-carts {fig=r1-01-carts width=1}
Một va chạm trong hai hệ quy chiếu. (a) Trong hệ của đường ray: xe \qty{1.0}{kg} chạy với tốc độ \qty{2.0}{m/s} đâm vào xe \qty{2.0}{kg} đang đứng yên, và cặp xe chạy tiếp với tốc độ \qty{0.67}{m/s}. (b) Trong hệ chuyển động với vận tốc \qty{1.0}{m/s}: các vận tốc là \qty{1.0}{m/s} và \qty{-1.0}{m/s} trước va chạm, \qty{-0.33}{m/s} sau va chạm. Các cột cho động lượng trước và sau, \qty{2.0}{kg.m/s} ở (a) và \qty{-1.0}{kg.m/s} ở (b): nó thay đổi từ hệ này sang hệ khác và được bảo toàn trong mỗi hệ.
:::

Ví dụ này không phải trường hợp đặc biệt. Phép suy luận dưới đây cho thấy nó đúng với mọi va chạm.

::: derivation der:gal-momentum (Định luật bảo toàn động lượng đúng trong mọi hệ quy chiếu quán tính)
Cho các vật khối lượng $m_1, m_2, \ldots$ va chạm, với vận tốc $u_i$ trước và $w_i$ sau va chạm trong hệ $S$. Giả sử động lượng được bảo toàn trong $S$:

$$
\sum_i m_i u_i = \sum_i m_i w_i .
$$

Trong hệ $S'$, theo @eq:gal-velocity các vận tốc là $u_i - v$ và $w_i - v$, và khối lượng không đổi. Động lượng trước va chạm là

$$
\sum_i m_i (u_i - v) = \sum_i m_i u_i - v \sum_i m_i ,
$$

và động lượng sau va chạm có cùng dạng với $w_i$ thay cho $u_i$. Hai số hạng đầu bằng nhau nhờ sự bảo toàn trong $S$. Hai số hạng sau bằng nhau nếu tổng khối lượng trước và sau va chạm như nhau. Vậy động lượng cũng được bảo toàn trong $S'$.
:::

Phép suy luận còn dùng thêm một sự thật mà không nói ra: tổng khối lượng không đổi trong va chạm. Cơ học Newton coi điều đó là hiển nhiên. Chương 9 cho thấy điều đó không hoàn toàn đúng, và chính định luật bảo toàn động lượng, được giữ trong mọi hệ, buộc khối lượng phải thay đổi. M1 đã dùng cùng phép tính này cho hệ quy chiếu khối tâm (@sec:centre-of-mass-frame).

Vậy cơ học vượt qua phép thử. Phép biến đổi Galilei biến các định luật cơ học thành chính chúng, và nguyên lí tương đối của @def:gal-relativity được nghiệm đúng. Mục sau hỏi xem các định luật của ánh sáng có vượt qua cùng phép thử ấy không.

::: check chk:gal-transformation
1. Máy bay bay về phía đông với tốc độ \qty{250}{m/s} so với mặt đất, trong gió thổi về phía đông với tốc độ \qty{40}{m/s}. Tốc độ của nó so với không khí là bao nhiêu?
2. Một sự kiện xảy ra tại $x = \qty{600}{m}$, $t = \qty{4.0}{s}$ trong $S$. Hệ $S'$ chuyển động với $v = \qty{50}{m/s}$. Hãy tìm $x'$ và $t'$.
3. Hai sự kiện xảy ra tại cùng một chỗ trong $S'$, cách nhau \qty{3.0}{s}. Chúng có xảy ra tại cùng một chỗ trong $S$ không? Khoảng thời gian giữa chúng trong $S$ là bao nhiêu?
4. Trong @ex:gal-carts, những đại lượng nào như nhau trong hai hệ, và những đại lượng nào khác nhau?
:::
