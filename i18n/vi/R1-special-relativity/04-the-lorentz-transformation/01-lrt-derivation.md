---
title: Những ánh xạ tuyến tính giữ nguyên ánh sáng
source: content/R1-special-relativity/04-the-lorentz-transformation/01-lrt-derivation.md
source_hash: "d0447e64"
translator: agent
reviewed_by: ""
---

Chương 2 và Chương 3 đã cho ba quy tắc, vậy tìm thêm một phép biến đổi để làm gì? Mỗi quy tắc chỉ trả lời một câu hỏi về đồng hồ hay về thước. Một phép biến đổi trả lời mọi câu hỏi như thế cùng một lúc. Nó nhận vị trí và thời điểm của một sự kiện bất kì trong một hệ quy chiếu, rồi cho vị trí và thời điểm của sự kiện ấy trong một hệ quy chiếu khác. Phép biến đổi Galilei của Chương 1 làm đúng việc này, nhưng dòng cuối của nó, $t' = t$, mâu thuẫn với độ trễ của các đồng hồ chuyển động. Mục này tìm phép biến đổi thay thế cho nó.

## Hai hệ quy chiếu và một sự kiện

Hãy lấy hai hệ quy chiếu của @fig:gal-frames. Hệ quy chiếu $S$ là mặt đất. Hệ quy chiếu $S'$ là một đoàn tàu hay một tên lửa chuyển động dọc theo trục $x$ của $S$ với tốc độ không đổi $v$. Các trục song song với nhau, và hai gốc tọa độ đi ngang qua nhau đúng lúc các đồng hồ ở cả hai gốc cùng chỉ số không. Mỗi hệ quy chiếu có mạng thước và đồng hồ của riêng nó, được chỉnh theo quy tắc Einstein của @sec:pst-synchronising. Một sự kiện, chẳng hạn một ngọn đèn lóe sáng, có tọa độ $(x, y, z, t)$ trong $S$ và $(x', y', z', t')$ trong $S'$ (@fig:lrt-two-frames). Ta muốn tìm quy tắc cho bộ số thứ hai từ bộ số thứ nhất.

::: figure fig:lrt-two-frames {fig=r1-04-two-frames width=1 interactive=lrt-boost}
Một sự kiện trong hai hệ quy chiếu. Hệ quy chiếu $S'$ chuyển động dọc theo trục $x$ của $S$ với vận tốc $v = 0{,}6c$, và hai gốc tọa độ gặp nhau ở thời điểm không. Một ngọn đèn lóe sáng ở vị trí $x$ và thời điểm $t$ theo thước và đồng hồ của $S$. Thước và đồng hồ của $S'$ gán cho nó vị trí $x'$ và thời điểm $t'$. Hai bộ số được nối với nhau bởi phép biến đổi Lorentz.
:::

## Vì sao ánh xạ là tuyến tính

Đòi hỏi thứ nhất đến từ định luật quán tính. Một vật không chịu lực chuyển động thẳng đều trong $S$. Theo tiên đề thứ nhất, $S'$ cũng là một hệ quy chiếu quán tính, nên cũng vật ấy chuyển động thẳng đều trong $S'$. Vậy quy tắc phải biến các chuyển động thẳng đều thành các chuyển động thẳng đều.

Đòi hỏi thứ hai là không có vị trí nào và thời điểm nào đặc biệt. Hai sự kiện cách nhau một mét và một micrô giây trong $S$ phải có cùng một khoảng cách trong $S'$, dù chúng xảy ra ở đâu và lúc nào. Vậy hiệu các tọa độ trong $S'$ chỉ phụ thuộc vào hiệu các tọa độ trong $S$. Một ánh xạ có cả hai tính chất này là ánh xạ tuyến tính, như math3:A1 đã chứng minh. Vì hai gốc gặp nhau ở thời điểm không, sự kiện $x = t = 0$ có $x' = t' = 0$, nên ánh xạ không có số hạng tự do. Theo phương chuyển động, nó có dạng

$$
x' = Ax + Bt, \qquad t' = Cx + Dt ,
$$

với bốn số $A$, $B$, $C$ và $D$ có thể phụ thuộc vào $v$.

Các phương vuông góc với chuyển động thì đã được giải quyết. Lập luận về chiếc chổi quét sơn ở @sec:pst-light-clock cho thấy một thanh đặt vuông góc với chuyển động có cùng độ dài trong hai hệ quy chiếu, và @sec:tdl-length-contraction đã dùng lại lập luận ấy. Vậy $y' = y$ và $z' = z$. Chỉ có $x$ và $t$ là trộn vào nhau.

## Ba điều kiện xác định bốn số

Ba điều kiện xác định bốn số (@fig:lrt-steps). Một điều kiện liên quan đến chuyển động của gốc tọa độ, một điều kiện đến từ nguyên lí tương đối, và một điều kiện đến từ ánh sáng.

::: figure fig:lrt-steps {fig=r1-04-steps width=1}
Ba điều kiện của phép suy dẫn. (a) Gốc của $S'$, nơi $x' = 0$, chuyển động trong $S$ theo $x = vt$. (b) Gốc của $S$, nơi $x = 0$, chuyển động trong $S'$ theo $x' = -vt'$. Theo nguyên lí tương đối, quy tắc đi ngược từ $S'$ về $S$ có cùng dạng với quy tắc đi từ $S$ sang $S'$. (c) Một chớp sáng tại gốc chung ở thời điểm không phát ánh sáng dọc theo trục $x$. Theo tiên đề thứ hai, đầu sóng của nó ở $x = ct$ trong $S$ và ở $x' = ct'$ trong $S'$.
:::

::: derivation der:lrt-boost (Phép biến đổi Lorentz từ ba điều kiện)
*Gốc của $S'$.* Điểm $x' = 0$ chuyển động trong $S$ theo $x = vt$. Thay $x = vt$ vào $x' = Ax + Bt$, kết quả phải bằng không với mọi $t$: $Avt + Bt = 0$, nên $B = -Av$. Dòng thứ nhất trở thành

$$
x' = A(x - vt) .
$$

*Nguyên lí tương đối.* Đối với $S'$, hệ quy chiếu $S$ chuyển động với vận tốc $-v$. Quy tắc đi từ $S'$ về $S$ là một định luật cùng loại. Vậy theo tiên đề thứ nhất, nó có cùng dạng, chỉ thay $v$ bằng $-v$:

$$
x = A(x' + vt') .
$$

Hệ số vẫn là $A$ ấy. Nó có thể phụ thuộc vào tốc độ, nhưng không phụ thuộc vào chiều chuyển động. Hãy quay cả hai hệ quy chiếu nửa vòng, để cả hai trục $x$ cùng chỉ theo chiều ngược lại. Khi đó $S'$ chuyển động với vận tốc $-v$ dọc theo trục mới của $S$, và cùng một vật lí phải cho cùng một hệ số. Vậy $A(-v) = A(v)$.

*Giải ra $t'$.* Phương trình thứ hai cho $vt' = x/A - x'$. Thay $x' = A(x - vt)$ vào:

$$
vt' = \frac{x}{A} - Ax + Avt , \qquad t' = A\left[t - \left(1 - \frac{1}{A^2}\right)\frac{x}{v}\right] .
$$

*Ánh sáng.* Cho một chớp sáng rời gốc chung ở thời điểm không và chạy theo chiều $+x$. Trong $S$, đầu sóng của nó ở $x = ct$. Theo tiên đề thứ hai, đầu sóng của nó ở $x' = ct'$ trong $S'$. Thay các biểu thức này vào hai phương trình cho $x'$ và $x$:

$$
ct' = A(c - v)\,t , \qquad ct = A(c + v)\,t' .
$$

Nhân hai phương trình với nhau rồi chia cho $tt'$, tích này khác không sau chớp sáng. Khi đó $c^2 = A^2(c^2 - v^2)$, nên

$$
A^2 = \frac{1}{1 - v^2/c^2} .
$$

Khi $v = 0$ hai hệ quy chiếu trùng nhau và $A = 1$, nên ta lấy căn dương và $A = \gamma$, hệ số Lorentz của @eq:pst-gamma. Cuối cùng, $1 - 1/\gamma^2 = v^2/c^2$, nên biểu thức trong ngoặc của $t'$ trở thành $t - vx/c^2$.
:::

Bốn dòng của kết quả đi liền với nhau.

::: definition def:lrt-boost (Phép biến đổi Lorentz)
Cho hệ quy chiếu $S'$ chuyển động dọc theo trục $x$ của $S$ với tốc độ $v$. Cho các trục song song với nhau, và cho hai gốc tọa độ gặp nhau ở thời điểm không. Một sự kiện có tọa độ $(x, y, z, t)$ trong $S$ thì có tọa độ

$$
x' = \gamma\,(x - vt), \qquad y' = y, \qquad z' = z, \qquad t' = \gamma\left(t - \frac{vx}{c^2}\right)
$$ {#eq:lrt-boost}

trong $S'$, với $\gamma = 1/\sqrt{1 - v^2/c^2}$. Đây là **phép biến đổi Lorentz** từ $S$ sang $S'$.
:::

Một phép biến đổi giữa hai hệ quy chiếu có các trục song song, hệ này chuyển động dọc theo một trục của hệ kia, được gọi là một phép chuyển hệ. Phép quay các trục và phép dời gốc tọa độ cho những phép biến đổi Lorentz tổng quát hơn, và Chương 7 sẽ gặp chúng.

Thời điểm $t'$ phụ thuộc vào cả $x$ lẫn $t$. Hai sự kiện xảy ra cùng một thời điểm $t$ trong $S$ nhưng ở hai nơi khác nhau thì có hai thời điểm khác nhau trong $S'$. Đó là tính tương đối của sự đồng thời ở @sec:pst-simultaneity, nay được viết vào phép biến đổi. Hệ số $\gamma$ ở dòng thứ nhất chứa sự co của thước và sự giãn của đồng hồ, như @sec:lrt-consequences sẽ chỉ ra.

## Phép biến đổi ngược và giới hạn tốc độ nhỏ

Quy tắc đi ngược từ $S'$ về $S$ cũng suy ra được từ phép suy dẫn. Điều kiện thứ hai đã cho $x = \gamma(x' + vt')$. Đổi vai trò của hai hệ quy chiếu, cũng phép tính ấy cho ra thời điểm:

$$
x = \gamma\,(x' + vt'), \qquad y = y', \qquad z = z', \qquad t = \gamma\left(t' + \frac{vx'}{c^2}\right) .
$$ {#eq:lrt-inverse}

Đó chính là @eq:lrt-boost với $v$ được thay bằng $-v$, đúng như nguyên lí tương đối đòi hỏi. @sec:lrt-matrix kiểm tra điều này bằng ma trận.

Ở các tốc độ thường ngày, phép biến đổi phải trở lại phép biến đổi Galilei, vì quy tắc ấy đã đúng suốt ba thế kỉ. Khi $v$ nhỏ so với $c$, $\gamma$ bằng 1 với sai khác cỡ $v^2/2c^2$ (@eq:pst-gamma-small), và dòng thứ nhất là $x' = x - vt$. Dòng thời gian là $t' = t - vx/c^2$. Với một ô tô chạy \qty{30}{m/s} và một sự kiện ở cách \qty{1000}{km}, số hạng cuối bằng $30 \times 10^6/(2.998 \times 10^8)^2 = \qty{3.3e-10}{s}$. Không đồng hồ nào thời Galilei hay Newton có thể nhận ra một phần ba nano giây, nên $t' = t$ trông như đúng tuyệt đối.

## Tọa độ của một chớp sáng

Một ví dụ có lời giải cho thấy phép biến đổi vận hành ra sao, và cho một cách kiểm tra nó.

::: example ex:lrt-flash (Một chớp sáng nhìn từ một tên lửa bay ngang qua)
*Bài toán.* Một tên lửa bay qua Trái Đất với tốc độ $0{,}6c$, và các đồng hồ của Trái Đất và của tên lửa cùng chỉ số không khi nó bay qua. Một ngọn đèn trên mặt đất, ở phía trước \qty{1.20}{km} trên đường bay của tên lửa, lóe sáng lúc \qty{10.0}{\micro s} theo các đồng hồ của Trái Đất. Đối với tên lửa, chớp sáng xảy ra ở đâu và lúc nào?

*Lời giải.* Chọn $S$ là Trái Đất và $S'$ là tên lửa, với $x = \qty{1200}{m}$ và $t = \qty{10.0}{\micro s}$. Ở tốc độ $0{,}6c$, $\gamma = 1{,}25$. Trong một micrô giây ánh sáng đi được \qty{299.79}{m}, nên $vt = 0{,}6 \times 299{,}79 \times 10{,}0 = \qty{1798.7}{m}$ và $vx/c^2 = 0{,}6 \times 1200/299{,}79 = \qty{2.40}{\micro s}$. Khi đó @eq:lrt-boost cho

$$
x' = 1.25\,(1200 - 1798.7) = \qty{-748}{m} , \qquad t' = 1.25\,(10.0 - 2.40) = \qty{9.50}{\micro s} .
$$

Đối với tên lửa, chớp sáng xảy ra ở phía sau nó \qty{748}{m}, lúc \qty{9.50}{\micro s} theo các đồng hồ của nó (@fig:lrt-flash).

*Kiểm tra.* Đến lúc chớp sáng, tên lửa đã đi được \qty{1799}{m} trong $S$, vượt qua ngọn đèn ở \qty{1200}{m}. Vậy trong cả hai hệ quy chiếu, chớp sáng đều ở phía sau tên lửa. Trong hệ quy chiếu của tên lửa, đến lúc chớp sáng Trái Đất đã lùi lại $0{,}6 \times 299{,}79 \times 9{,}498 = \qty{1708}{m}$. Ngọn đèn cách Trái Đất \qty{1200}{m} khi đứng yên, nên trong hệ quy chiếu này nó chỉ cách Trái Đất $1200/1{,}25 = \qty{960}{m}$, do sự co độ dài. Và $-1708 + 960 = \qty{-748}{m}$, đúng như đã tìm.
:::

::: figure fig:lrt-flash {fig=r1-04-flash width=1}
Chớp sáng của @ex:lrt-flash trong hai hệ quy chiếu, mỗi hình vẽ ở lúc chớp sáng. (a) Hệ quy chiếu của Trái Đất lúc \qty{10.0}{\micro s}. Ngọn đèn cách Trái Đất \qty{1200}{m}, còn tên lửa đã đi tới \qty{1799}{m}. (b) Hệ quy chiếu của tên lửa lúc \qty{9.50}{\micro s}. Tên lửa ở gốc tọa độ của nó, còn Trái Đất đã lùi về \qty{-1708}{m}. Ngọn đèn, cách Trái Đất \qty{960}{m} trong hệ quy chiếu này, lóe sáng ở \qty{-748}{m}.
:::

## Một đại lượng mà hai hệ quy chiếu cùng công nhận

Hai hệ quy chiếu cho những vị trí khác nhau và những thời điểm khác nhau. Nhưng có một tổ hợp của chúng cho cùng một kết quả. Hãy lấy chớp sáng: trong $S$, $ct = \qty{2998}{m}$ và $x = \qty{1200}{m}$, còn trong $S'$, $ct' = \qty{2847}{m}$ và $x' = \qty{-748}{m}$. Khi đó

$$
c^2t^2 - x^2 = 2998^2 - 1200^2 = \qty{7.55e6}{m^2} , \qquad c^2t'^2 - x'^2 = 2847^2 - 748^2 = \qty{7.55e6}{m^2} .
$$

Điều này đúng với mọi sự kiện, như một phép tính ngắn cho thấy.

::: derivation der:lrt-invariant (Đại lượng $c^2t^2 - x^2$ như nhau trong hai hệ quy chiếu)
Đặt $\beta = v/c$. Nhân dòng thời gian của @eq:lrt-boost với $c$: $ct' = \gamma(ct - \beta x)$. Dòng không gian là $x' = \gamma(x - \beta ct)$. Bình phương cả hai rồi trừ cho nhau:

$$
c^2t'^2 - x'^2 = \gamma^2\left[(ct - \beta x)^2 - (x - \beta ct)^2\right] .
$$

Các số hạng chéo $-2\beta ctx$ có mặt trong cả hai bình phương và triệt tiêu nhau. Phần còn lại là $\gamma^2\left[c^2t^2(1 - \beta^2) - x^2(1 - \beta^2)\right]$. Vì $\gamma^2(1 - \beta^2) = 1$,

$$
c^2t'^2 - x'^2 = c^2t^2 - x^2 .
$$ {#eq:lrt-invariant}
:::

Tổng $c^2t^2 + x^2$ thì không được giữ nguyên; với chớp sáng, tổng ấy bằng $\qty{1.04e7}{m^2}$ trong $S$ và $\qty{8.67e6}{m^2}$ trong $S'$. Dấu trừ là điều cốt yếu. Bây giờ hãy lấy một sự kiện nằm trên đầu sóng của một chớp sáng phát ra từ gốc. Sự kiện ấy có $x = ct$, nên $c^2t^2 - x^2 = 0$ trong $S$. Khi đó @eq:lrt-invariant cũng cho số không trong $S'$, nên $x' = \pm ct'$: ánh sáng cũng chuyển động với tốc độ $c$ trong $S'$. Đó là ý nghĩa của tên mục. Phép biến đổi Lorentz là ánh xạ tuyến tính giữ nguyên tốc độ của ánh sáng. Chương 5 đặt tên cho đại lượng của @eq:lrt-invariant là khoảng không thời gian, và vẽ nó ra.

::: check chk:lrt-derivation
1. Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$ dọc theo trục $x$. Tìm $\gamma$, rồi tìm $x'$ và $t'$ của sự kiện $x = 0$, $t = \qty{1.00}{\micro s}$.
2. Từ @eq:lrt-boost, hãy chứng tỏ rằng sự kiện $x = ct$ có $x' = ct'$.
3. Vì sao không ánh xạ nào với $t' = t$ và $x' = x - vt$ có thể cho ánh sáng cùng một tốc độ trong hai hệ quy chiếu?
4. Với sự kiện của câu 1, hãy kiểm tra rằng $c^2t^2 - x^2$ có cùng giá trị trong hai hệ quy chiếu.
:::
