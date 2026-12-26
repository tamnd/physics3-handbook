---
title: Bình phương tối thiểu
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/02-lsq-least-squares.md
source_hash: "d07cbdc9"
translator: agent
reviewed_by: ""
---

Có nhiều đường thẳng đi gần các điểm của đồ thị, mỗi đường một hệ số góc. Ta cần một quy tắc chọn ra một đường duy nhất, ai dùng cũng ra như nhau, và dùng đến mọi điểm. Quy tắc ấy có thật, và có lí do chính đáng để chọn nó.

## Tổng bình phương các phần dư

Lấy $n$ điểm $(x_i, y_i)$ và một đường thử $y = A + Bx$. Phần dư của điểm $i$ là khoảng cách theo phương đứng từ điểm đến đường thẳng,
$$ d_i = y_i - A - B x_i . $$ {#eq:lsq-residual}
Một đường tốt có các phần dư nhỏ. Chúng có cả hai dấu, nên tổng thông thường của chúng có thể bằng không ngay cả với một đường tồi. Bình phương của chúng thì không triệt tiêu nhau, và ta chọn đường làm tổng các bình phương nhỏ nhất:
$$ S(A, B) = \sum_{i=1}^{n} (y_i - A - B x_i)^2 . $$ {#eq:lsq-sum}
Đó là phương pháp bình phương tối thiểu. @fig:lsq-residuals vẽ các phần dư thành những đoạn thẳng đứng, và trong hình động bạn đặt một đường thử bằng các thanh trượt rồi xem $S$ thay đổi.

::: figure fig:lsq-residuals {fig=f2-09-residuals width=0.8 interactive=lsq-drag-line}
Năm chiều dài mô phỏng của lò xo và đường bình phương tối thiểu. Trục đứng cho chiều dài trừ đi đường tham chiếu $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, tính bằng milimét. Một đoạn thẳng đứng nối mỗi điểm với đường thẳng; độ dài của đoạn là phần dư. Dấu chữ thập đánh dấu trọng tâm của các điểm, tại 0,300 kg và 0,3972 m, và đường thẳng đi qua nó. Tổng bình phương các phần dư là $5{,}9 \times 10^{-6}$ m². Trong hình động, hai thanh trượt đặt độ cao và hệ số góc của một đường thử, các đoạn thẳng và tổng bình phương của chúng thay đổi theo. Thanh trượt thứ ba đưa đường thử về đúng đường bình phương tối thiểu.
:::

Vì sao lại là bình phương, mà không phải giá trị tuyệt đối? Thứ nhất, bình phương cho những phương trình giải được trên giấy. Thứ hai, với một đại lượng đơn lẻ, quy tắc này cho giá trị trung bình, như @sec:rep-mean đã chỉ ra, và Chương 8 đã dùng nó cho trung bình có trọng số. Thứ ba, đường bình phương tối thiểu làm các số đọc có xác suất lớn nhất khi sai số của các $y_i$ độc lập và theo phân bố Gauss với cùng một độ lệch chuẩn. Quy tắc vẫn dùng được khi không có phân bố Gauss, nhưng đó là lúc nó tốt nhất.

Quy tắc này đối xử với $x$ và $y$ khác nhau. Phần dư đo theo phương đứng, tức là đặt toàn bộ sai số lên $y$, nên phương pháp giả thiết rằng $x$ được biết tốt hơn $y$ nhiều. @sec:lsq-residuals nói phải làm gì khi điều đó không đúng.

## Hệ phương trình chuẩn

Đường tốt nhất nằm ở đáy của $S$. Là một tổng bình phương, $S$ là một hàm hình lòng chảo của $A$ và $B$ (@fig:lsq-surface), và tại điểm thấp nhất cả hai đạo hàm riêng đều bằng không:
$$ \frac{\partial S}{\partial A} = -2 \sum_i (y_i - A - B x_i) = 0 , \qquad \frac{\partial S}{\partial B} = -2 \sum_i x_i (y_i - A - B x_i) = 0 . $$ {#eq:lsq-derivatives}
Chia cho $-2$ và gom các số hạng, ta được hai phương trình tuyến tính theo $A$ và $B$, gọi là hệ phương trình chuẩn:
$$ n A + B \sum_i x_i = \sum_i y_i , \qquad A \sum_i x_i + B \sum_i x_i^2 = \sum_i x_i y_i . $$ {#eq:lsq-normal}
Với $\Delta = n \sum x_i^2 - \left(\sum x_i\right)^2$, nghiệm của hệ là
$$ A = \frac{\sum x_i^2 \sum y_i - \sum x_i \sum x_i y_i}{\Delta} , \qquad B = \frac{n \sum x_i y_i - \sum x_i \sum y_i}{\Delta} . $$ {#eq:lsq-ab}
$\Delta$ chỉ bằng không khi mọi $x_i$ bằng nhau, và khi đó không có đường thẳng nào được xác định, vì các điểm đứng trên cùng một cột.

::: figure fig:lsq-surface {fig=f2-09-surface width=0.8}
Tổng bình phương $S$ của dữ liệu lò xo như một hàm của tung độ gốc $A$ (trục ngang) và hệ số góc $B$ (trục đứng), vẽ bằng các đường mức. Các đường mức là những elip đồng tâm, nghiêng sao cho hệ số góc lớn hơn đi với tung độ gốc nhỏ hơn. Chấm ở tâm là đường bình phương tối thiểu, $A = 0{,}2511$ m và $B = 0{,}487$ m/kg. Dấu chữ thập đánh dấu đường qua điểm đầu và điểm cuối, nằm trên một đường mức cao hơn.
:::

Chia cho $n$, phương trình chuẩn thứ nhất nói rằng $\bar{y} = A + B\bar{x}$: đường bình phương tối thiểu đi qua trọng tâm $(\bar{x}, \bar{y})$ của các điểm. Vậy có thể viết đường thẳng là $y = \bar{y} + B(x - \bar{x})$, với
$$ B = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2} . $$ {#eq:lsq-b-centred}
Dạng này cho cùng hệ số góc như @eq:lsq-ab. Nó tốt hơn cho máy tính, vì không phải trừ hai tổng lớn và gần bằng nhau.

::: example ex:lsq-spring (Lò xo giải bằng hệ phương trình chuẩn)
Một lò xo treo trên móc, và bạn treo vào nó các khối lượng từ 0,100 kg đến 0,500 kg. Bạn đọc chiều dài $L$ của nó bằng thước, chính xác tới milimét. Các số đọc là mô phỏng: 0,300, 0,349, 0,397, 0,444 và 0,496 m. Tìm đường thẳng $L = A + B m$ và độ cứng $k = g/B$, với $g = \qty{9.81}{m/s^2}$.

*Ước lượng.* Từ số đọc đầu đến số đọc cuối, chiều dài tăng 0,196 m trên 0,4 kg, nên $B \approx 0{,}49$ m/kg và $k \approx 20$ N/m.

*Giải.* Các tổng là chính xác: $n = 5$, $\sum m_i = \qty{1.5}{kg}$, $\sum L_i = \qty{1.986}{m}$, $\sum m_i^2 = \qty{0.55}{kg^2}$ và $\sum m_i L_i = \qty{0.6445}{kg m}$. Khi đó $\Delta = 5 \times 0{,}55 - 1{,}5^2 = \qty{0.5}{kg^2}$. Theo @eq:lsq-ab,
$$ B = \frac{5 \times 0.6445 - 1.5 \times 1.986}{0.5} = \qty{0.487}{m/kg} , \qquad A = \frac{0.55 \times 1.986 - 1.5 \times 0.6445}{0.5} = \qty{0.2511}{m} . $$
Vậy $k = g/B = 9{,}81/0{,}487 = \qty{20.14}{N/m}$, ở đây $g = \qty{9.81}{m/s^2}$ được coi là chính xác.

*Kiểm tra.* Trọng tâm là $\bar{m} = \qty{0.300}{kg}$ và $\bar{L} = \qty{0.3972}{m}$, và $0{,}2511 + 0{,}487 \times 0{,}300 = 0{,}3972$. Các phần dư là $+0{,}2$, $+0{,}5$, $-0{,}2$, $-1{,}9$ và $+1{,}4$ mm, và tổng của chúng bằng không.

*Ý nghĩa.* Đường qua hai điểm mút có hệ số góc 0,490 m/kg và tổng bình phương $10{,}0 \times 10^{-6}$ m², so với $5{,}9 \times 10^{-6}$ m² của phép khớp. Tung độ gốc 0,251 m của nó gần với phép khớp, nhưng hệ số góc chênh 0,003 m/kg. @sec:lsq-parameter-uncertainty xét xem chênh lệch ấy có đáng kể không.
:::

## Phép khớp như một phép chiếu

Hệ phương trình chuẩn có một hình ảnh, trong đó phép khớp trở thành một góc vuông. Viết $n$ số đọc thành một vectơ $\mathbf{y}$ trong không gian $n$ chiều. Mỗi đường thẳng $A + Bx$ cho một vectơ các giá trị dự đoán, $A\mathbf{1} + B\mathbf{x}$, trong đó $\mathbf{1}$ có mọi thành phần bằng 1. Các vectơ này lấp đầy một mặt phẳng, mặt phẳng của mô hình. Vectơ phần dư $\mathbf{d} = \mathbf{y} - A\mathbf{1} - B\mathbf{x}$ nối mặt phẳng với dữ liệu.

$S$ là bình phương độ dài của $\mathbf{d}$, và $\mathbf{d}$ ngắn nhất khi nó vuông góc với mặt phẳng. Vậy phép khớp là phép chiếu vuông góc của $\mathbf{y}$ xuống mặt phẳng (@fig:lsq-projection). Vuông góc với mặt phẳng nghĩa là tích vô hướng với cả $\mathbf{1}$ và $\mathbf{x}$ đều bằng không: $\sum d_i = 0$ và $\sum x_i d_i = 0$. Đó lại chính là hệ phương trình chuẩn của @eq:lsq-normal. Bình phương tối thiểu và phép chiếu vuông góc được dạy trong math3:A1, Chương 10 và 11.

::: figure fig:lsq-projection {fig=f2-09-projection width=0.7}
Hình phác, không theo tỉ lệ, của phép khớp như một phép chiếu. Một hình bình hành màu xám là mặt phẳng của mô hình, căng bởi hai mũi tên $\mathbf{1}$ và $\mathbf{x}$. Mũi tên $\mathbf{y}$ của dữ liệu vươn ra khỏi mặt phẳng. Một mũi tên nét đứt $\mathbf{d}$ đi lên từ điểm $A\mathbf{1} + B\mathbf{x}$ của phép khớp trên mặt phẳng tới đầu mũi tên $\mathbf{y}$. Một hình vuông nhỏ đánh dấu góc vuông.
:::

Hình ảnh này cũng cho thấy điều bình phương tối thiểu không làm được: nó tìm đường tốt nhất có dạng mà bạn đã chọn. Nếu định luật là một đường cong, phép chiếu vẫn trả về một đường thẳng, và chỉ các phần dư mới để lộ sai lầm (@sec:lsq-residuals).

::: check chk:lsq-least-squares
1. Ba điểm là $(0; 1)$, $(1; 3)$ và $(2; 4)$. Tìm $A$ và $B$ theo @eq:lsq-ab.
2. Kiểm tra rằng đường thẳng của câu 1 đi qua trọng tâm, và tổng các phần dư của nó bằng không.
3. Vì sao phương pháp bình phương tối thiểu thất bại khi mọi $x_i$ bằng nhau?
:::
