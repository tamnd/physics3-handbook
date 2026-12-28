---
title: Mêtric Minkowski và tích vô hướng
source: content/R1-special-relativity/07-four-vectors/02-fvc-scalar-product.md
source_hash: "7701930c"
translator: agent
reviewed_by: ""
---

Các thành phần của một vectơ bốn chiều đổi từ hệ quy chiếu này sang hệ quy chiếu khác. Có những tổ hợp của chúng thì không đổi. Chương 5 đã tìm ra một tổ hợp như thế cho độ dịch chuyển giữa hai sự kiện, đó là khoảng không thời gian. Mục này viết khoảng không thời gian bằng một ma trận, mêtric Minkowski, và dùng nó để dựng một tích của hai vectơ bốn chiều mà mọi hệ quy chiếu đều đồng ý.

## Khoảng không thời gian là một tổng có dấu

Với kí hiệu của @eq:fvc-event, khoảng không thời gian của @eq:std-interval được viết là

$$
s^2 = (\Delta x^0)^2 - (\Delta x^1)^2 - (\Delta x^2)^2 - (\Delta x^3)^2 .
$$

Mỗi bình phương đi kèm dấu $+1$ hoặc $-1$. Hãy gom các dấu ấy lên đường chéo của một ma trận.

::: definition def:fvc-metric (Mêtric Minkowski)
**Mêtric Minkowski** là ma trận

$$
\eta_{\mu\nu} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & -1 & 0 & 0 \\ 0 & 0 & -1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix} .
$$ {#eq:fvc-metric}
:::

Cả hai chỉ số của $\eta_{\mu\nu}$ đều ở dưới. Với quy ước lấy tổng, khoảng không thời gian là

$$
s^2 = \eta_{\mu\nu}\,\Delta x^\mu\,\Delta x^\nu .
$$ {#eq:fvc-interval}

Ở đây cả $\mu$ và $\nu$ đều được lấy tổng, nên vế phải có 16 số hạng. 12 số hạng có $\mu \neq \nu$ bằng không, vì $\eta_{\mu\nu}$ bằng không ở ngoài đường chéo. Bốn số hạng còn lại là bốn bình phương, kèm theo dấu của chúng. Bộ dấu $(+, -, -, -)$ được gọi là chữ kí của mêtric. Một số sách dùng các dấu ngược lại, $(-, +, +, +)$, như @sec:std-interval đã lưu ý đối với khoảng không thời gian. Cuốn sách này chỉ dùng kí hiệu $\eta$ cho ma trận này, và luôn viết nó với hai chỉ số.

## Tích vô hướng

Cùng ma trận ấy kết hợp hai vectơ bốn chiều khác nhau. Với hai vectơ bốn chiều $A$ và $B$, tích vô hướng là

$$
A \cdot B = \eta_{\mu\nu}\,A^\mu B^\nu = A^0 B^0 - A^1 B^1 - A^2 B^2 - A^3 B^3 .
$$ {#eq:fvc-scalar}

Tích vô hướng của một vectơ bốn chiều với chính nó, $A \cdot A$, là chuẩn của nó. Với một độ dịch chuyển, chuẩn là khoảng không thời gian. Tích vô hướng có tính đối xứng, $A \cdot B = B \cdot A$, và tuyến tính theo từng thừa số, giống như tích vô hướng của hai mũi tên trong không gian. Nó khác ở các dấu. Các phần không gian đi vào với dấu trừ, nên chuẩn của một vectơ bốn chiều có thể dương, bằng không hoặc âm.

::: derivation der:fvc-invariant (Tích vô hướng như nhau trong mọi hệ quy chiếu)
Cho $S'$ chuyển động với tốc độ $\beta c$ dọc theo $x$. Theo @eq:fvc-boost, thành phần thời gian và thành phần $x$ của $A$ đổi thành

$$
A'^0 = \gamma\,(A^0 - \beta A^1) , \qquad A'^1 = \gamma\,(A^1 - \beta A^0) ,
$$

và các thành phần ấy của $B$ cũng đổi theo cùng cách. Nhân hai thành phần thời gian với nhau:

$$
A'^0 B'^0 = \gamma^2 \left( A^0 B^0 - \beta A^0 B^1 - \beta A^1 B^0 + \beta^2 A^1 B^1 \right) .
$$

Nhân hai thành phần $x$ với nhau:

$$
A'^1 B'^1 = \gamma^2 \left( A^1 B^1 - \beta A^1 B^0 - \beta A^0 B^1 + \beta^2 A^0 B^0 \right) .
$$

Lấy dòng thứ nhất trừ dòng thứ hai. Các số hạng có một thừa số $\beta$ giống nhau ở cả hai dòng, nên chúng triệt tiêu nhau. Phần còn lại có thừa số $\gamma^2 (1 - \beta^2) = 1$:

$$
A'^0 B'^0 - A'^1 B'^1 = \gamma^2 (1 - \beta^2) \left( A^0 B^0 - A^1 B^1 \right) = A^0 B^0 - A^1 B^1 .
$$

Các thành phần 2 và 3 không đổi trong phép chuyển hệ này, nên hai số hạng cuối của @eq:fvc-scalar cũng không đổi. Do đó $A' \cdot B' = A \cdot B$. Một phép quay các trục không gian giữ nguyên $A^0$ và $B^0$, và giữ nguyên tích vô hướng của các phần không gian, như với hai mũi tên bất kì trong không gian. Mọi phép biến đổi Lorentz đều tạo thành từ các phép chuyển hệ và các phép quay, nên không phép nào trong số đó làm thay đổi tích vô hướng.
:::

Với $A = B$, phép suy luận này lại cho ta tính bất biến của khoảng không thời gian, @der:std-interval. Kết quả này cũng đúng theo chiều ngược lại. Các ma trận giữ nguyên tích vô hướng của mọi cặp vectơ bốn chiều chính là các phép biến đổi Lorentz, khi đã bỏ ra những ma trận lật gương không gian hoặc đảo chiều thời gian. Nhiều sách lấy điều này làm định nghĩa.

Những đại lượng mà mọi hệ quy chiếu đều đồng ý có một cái tên.

::: definition def:fvc-invariant (Bất biến Lorentz)
Một **bất biến Lorentz** là một đại lượng có cùng một giá trị trong mọi hệ quy chiếu quán tính.
:::

Tốc độ ánh sáng là một bất biến Lorentz, và khoảng không thời gian giữa hai sự kiện, thời gian riêng dọc theo một đường vũ trụ và tích vô hướng của hai vectơ bốn chiều cũng vậy. Khoảng thời gian giữa hai sự kiện, chiều dài của một thanh và thành phần $A^0$ của một vectơ bốn chiều thì không phải. Đừng nhầm một bất biến với một đại lượng được bảo toàn. Một đại lượng được bảo toàn giữ nguyên giá trị từ trước tới sau một quá trình, trong một hệ quy chiếu. Một bất biến có cùng một giá trị trong mọi hệ quy chiếu cùng một lúc. Động năng của hai quả bóng được bảo toàn trong một va chạm đàn hồi, nhưng giá trị của nó phụ thuộc vào hệ quy chiếu mà từ đó ta quan sát hai quả bóng.

## Ba loại vectơ bốn chiều

Dấu của chuẩn như nhau trong mọi hệ quy chiếu, nên nó phân loại các vectơ bốn chiều giống như @sec:std-interval đã phân loại các cặp sự kiện. Một vectơ bốn chiều có $A \cdot A > 0$ thì thuộc kiểu thời gian, và mũi tên của nó nằm trong nón ánh sáng. Với $A \cdot A = 0$, nó thuộc kiểu ánh sáng, và mũi tên của nó nằm trên nón. Với $A \cdot A < 0$, nó thuộc kiểu không gian, và mũi tên của nó nằm ngoài nón. Một mũi tên thuộc kiểu thời gian hay kiểu ánh sáng chỉ vào nửa trên hay nửa dưới của nón là do dấu của $A^0$ quyết định. Theo @sec:std-causality, không phép chuyển hệ nào làm đổi dấu ấy. Với một vectơ bốn chiều thuộc kiểu không gian, dấu của $A^0$ phụ thuộc vào hệ quy chiếu, như với đèn hiệu của @fig:fvc-opening.

Một vectơ bốn chiều thuộc kiểu ánh sáng cho thấy tích vô hướng khác xa tích vô hướng của các mũi tên trong không gian đến mức nào. Độ dịch chuyển $L = (4, 4, 0, 0)$ của chớp sáng ở @fig:fvc-opening có chuẩn $16 - 16 = 0$, nhưng nó không phải là vectơ không. Trong không gian, chỉ có mũi tên không mới có chiều dài bằng không. Trong không thời gian, cả một nón vectơ bốn chiều có chuẩn bằng không.

::: example ex:fvc-three-arrows (Ba mũi tên của phần mở đầu)
*Bài toán.* Trong $S$, các mũi tên của @fig:fvc-opening là $A = (5, 4, 0, 0)$, $L = (4, 4, 0, 0)$ và $B = (2, 4, 0, 0)$, tính bằng năm và năm ánh sáng. Trong hệ quy chiếu $S'$ ở $0{,}6c$, chúng là $A = (3{,}25, 1{,}25, 0, 0)$, $L = (2, 2, 0, 0)$ và $B = (-0{,}5, 3{,}5, 0, 0)$. Tìm chuẩn của ba mũi tên, cùng $A \cdot B$ và $A \cdot L$, trong cả hai hệ quy chiếu.

*Lời giải.* Bỏ qua các thành phần bằng không. Trong $S$, $A \cdot A = 25 - 16 = 9$, $L \cdot L = 16 - 16 = 0$ và $B \cdot B = 4 - 16 = -12$ năm bình phương. Các tích là $A \cdot B = 5 \times 2 - 4 \times 4 = -6$ và $A \cdot L = 5 \times 4 - 4 \times 4 = 4$. Trong $S'$, $A \cdot A = 10{,}5625 - 1{,}5625 = 9$, $L \cdot L = 4 - 4 = 0$ và $B \cdot B = 0{,}25 - 12{,}25 = -12$. Các tích là $A \cdot B = 3{,}25 \times (-0{,}5) - 1{,}25 \times 3{,}5 = -1{,}625 - 4{,}375 = -6$ và $A \cdot L = 3{,}25 \times 2 - 1{,}25 \times 2 = 4$. Trong cả hai hệ quy chiếu, $A$ thuộc kiểu thời gian, $L$ thuộc kiểu ánh sáng và $B$ thuộc kiểu không gian.

*Kiểm tra.* Tổng các bình phương không kèm dấu thì không bất biến. Với $A$, tổng ấy là $25 + 16 = 41$ trong $S$ và $10{,}5625 + 1{,}5625 = 12{,}125$ trong $S'$.
:::

## Các vectơ bốn chiều trực giao

Hai vectơ bốn chiều có $A \cdot B = 0$ được gọi là trực giao. Lấy hệ quy chiếu $S'$ ở $\beta c$, và các mũi tên đi từ gốc tới các vạch đầu tiên trên các trục của nó. Theo @sec:std-moving-axes, đơn vị của trục $ct'$ là sự kiện $(x, ct) = (\beta\gamma, \gamma)$, còn đơn vị của trục $x'$ là $(\gamma, \beta\gamma)$. Dưới dạng vectơ bốn chiều, với thành phần thời gian viết trước,

$$
e'_0 = (\gamma, \beta\gamma, 0, 0) , \qquad e'_1 = (\beta\gamma, \gamma, 0, 0) .
$$

Tích vô hướng của chúng là $\gamma \times \beta\gamma - \beta\gamma \times \gamma = 0$. Trên giấy, hai mũi tên không vuông góc với nhau. Chúng nằm ở hai phía của tia sáng, mũi tên này là ảnh của mũi tên kia qua tia sáng như qua một tấm gương (@fig:fvc-orthogonal). Các vectơ bốn chiều trực giao trông như thế trên mọi giản đồ, và các trục của $S$ là trường hợp $\beta = 0$. Tia sáng là ảnh của chính nó qua tấm gương ấy, nên một vectơ bốn chiều thuộc kiểu ánh sáng trực giao với chính nó. Các chuẩn là $e'_0 \cdot e'_0 = \gamma^2 - \beta^2\gamma^2 = 1$ và $e'_1 \cdot e'_1 = -1$.

::: figure fig:fvc-orthogonal {fig=r1-07-orthogonal width=0.7}
Hai cặp vectơ bốn chiều trực giao trên giản đồ của $S$, tính bằng mét. Các trục của $S$ cho $e_0$ và $e_1$. Các trục của một hệ quy chiếu ở $0{,}6c$ cho $e'_0$ và $e'_1$, kết thúc tại $(x, ct) = (0{,}75, 1{,}25)$ và $(1{,}25, 0{,}75)$, là ảnh của nhau qua tia sáng nét đứt. Hypebol phía trên chứa đầu mút của các mũi tên có chuẩn 1, còn hypebol bên cạnh chứa đầu mút của các mũi tên có chuẩn $-1$. Đường chấm chấm tiếp xúc với hypebol phía trên tại đầu mút của $e'_0$, và song song với $e'_1$.
:::

Tích vô hướng đọc ra các thành phần của một vectơ bốn chiều trong $S'$. Tính $A \cdot e'_0$ với các thành phần của $A$ trong $S'$, nơi $e'_0 = (1, 0, 0, 0)$. Kết quả là $A'^0$. Tương tự, $A \cdot e'_1 = -A'^1$. Tích vô hướng như nhau trong mọi hệ quy chiếu, nên có thể tính nó trong $S$. Với con tàu, $A \cdot e'_0 = 5 \times 1{,}25 - 4 \times 0{,}75 = 3{,}25$ và $A \cdot e'_1 = 5 \times 0{,}75 - 4 \times 1{,}25 = -1{,}25$. Đó chính là các thành phần của @ex:fvc-ship.

## Chỉ số trên và chỉ số dưới

Có thể gộp mêtric vào một trong hai thừa số. Định nghĩa các thành phần có chỉ số dưới bằng

$$
A_\mu = \eta_{\mu\nu}\,A^\nu = (A^0, -A^1, -A^2, -A^3) .
$$ {#eq:fvc-lower}

Khi đó $A \cdot B = A_\mu B^\mu$, một tổng có một chỉ số trên và một chỉ số dưới, đúng như quy ước lấy tổng đòi hỏi. Hạ chỉ số chỉ đổi dấu các thành phần không gian, ngoài ra không đổi gì. Thế nhưng $A_\mu$ và $A^\mu$ biến đổi theo những ma trận khác nhau, và một phương trình chỉ đúng trong mọi hệ quy chiếu khi mỗi số hạng có cùng các chỉ số tự do, ở cùng các vị trí. Một tổng như $A^\mu B^\mu$, với cả hai chỉ số ở trên, vi phạm quy tắc này, và nó không như nhau trong mọi hệ quy chiếu.

::: check chk:fvc-scalar-product
1. Tìm $A \cdot B$ với $A = (2, 1, 0, 0)$ và $B = (3, 0, 1, 1)$.
2. Tìm chuẩn của $(5, 3, 4, 0)$. Nó là loại vectơ bốn chiều nào?
3. Tìm một vectơ bốn chiều trực giao với $(2, 1, 0, 0)$ có hai thành phần cuối bằng không.
4. Động năng của hai quả bóng được bảo toàn trong một va chạm đàn hồi. Nó có phải là một bất biến Lorentz không?
:::
