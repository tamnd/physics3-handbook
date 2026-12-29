---
title: Lời giải
source: content/F5-computational-physics/08-linear-algebra/solutions.md
source_hash: "28a5ec3e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lin-ready
1. Cộng hai phương trình, ta được $2x = 4$, nên $x = 2$ và $y = 1$.
2. $(2 \times 1 + 1 \times 2,\ 1 \times 1 + 3 \times 2) = (4, 7)$.
3. Tổng các dòng điện đi vào nút bằng 0: $(5 - v) + (2 - v) + (0 - v) = 0$, tính theo đơn vị 1 mA. Vậy $v = 7/3$ V, khoảng 2,33 V.
4. Khoảng 16, vì $\epsilon_\mathrm{m} = 2{,}2 \times 10^{-16}$.
:::

::: answer chk:lin-elimination
1. Nó đổi chỗ hai hàng, để 3 trở thành phần tử trụ và hệ số nhân là $10^{-12}/3$.
2. Phép khử tốn $2\sum_{m=1}^{99} m^2 = 656\,700$ phép tính, gần với $2 \times 100^3/3 = 666\,667$. Phép thế ngược tốn khoảng $N^2 = 10\,000$.
3. Cỡ ma trận tăng 4 lần, nên khối lượng tính toán tăng $4^3 = 64$ lần: $0{,}037 \times 64 \approx 2{,}4$ s. Máy chủ mất 2,9 s, vì tốc độ giảm với các ma trận lớn.
:::

::: answer chk:lin-lu
1. Một lần thế xuôi và một lần thế ngược, $2N^2 = 8 \times 10^6$ phép tính.
2. Các đường dây 1-2 và 1-5, hai đường dây duy nhất rời nút 1. Chúng tải lần lượt 0,652 và 0,348 phần megaoát ấy.
3. $3v_1 - v_2 = 1$ và $-v_1 + 2v_2 = 0$. Phương trình thứ hai cho $v_1 = 2v_2$, rồi phương trình thứ nhất cho $5v_2 = 1$. Vậy $v_2 = 0{,}2$, $v_1 = 0{,}4$ và $R_\mathrm{in} = R/0{,}6 = 5R/3$.
:::

::: answer chk:lin-condition
1. $\log_{10}10^9 = 9$, nên với float64 còn ít nhất khoảng $16 - 9 = 7$ chữ số đúng. Với float32, cận trên cho phép mất cả 7 chữ số, nên bạn không thể tin vào chữ số nào.
2. $\lVert\mathsf{A}\rVert_\infty = 1$ và $\lVert\mathsf{A}^{-1}\rVert_\infty = 10^6$, nên $\kappa_\infty = 10^6$. Dù vậy hệ vẫn dễ giải: mỗi ẩn có được từ một phép chia, với một lần làm tròn. Giá trị $\kappa$ lớn chỉ nói rằng một thay đổi nhỏ của vế phải thứ hai, khi đo so với vế phải thứ nhất lớn hơn nhiều, làm $x_2$ thay đổi nhiều. Nhân phương trình thứ hai với $10^6$ thì $\kappa_\infty$ trở thành 1.
3. Số điều kiện, hoặc một ước lượng của nó, và độ chính xác của dữ liệu. Phần dư nhỏ chỉ có nghĩa là đáp số là nghiệm của một hệ ở gần.
:::

## Phép khử

::: answer exr:lin-predict-check
(a) Dự đoán khoảng 2,5 s, đo được 2,9 s. (b) Hilbert: không chữ số nào. Lưới điện: khoảng 15. (c) Có, nếu hai đường cắt nhau dưới góc nhỏ hơn khoảng 0,06 độ.
:::

::: solution exr:lin-predict-check
(a) Khối lượng tính toán tăng theo $N^3$, nên gấp đôi $N$ thì thời gian tăng 8 lần: $8 \times 0{,}32 = 2{,}6$ s, tức lựa chọn thứ ba. Với giá trị chính xác hơn là 0,3157 s, dự đoán là 2,5 s. Máy chủ của @fig:lin-time mất 2,9 s. Một ma trận cỡ 1600 chứa 20 MB số liệu, lớn hơn nhiều so với các bộ nhớ đệm. Hình (b) cho thấy tốc độ giảm từ 1,1 xuống 0,95 tỉ phép tính mỗi giây.

(b) Điều đó tùy vào ma trận, thông qua $\kappa$. Ma trận Hilbert cỡ 12 có $\log_{10}\kappa_\infty = 16{,}6$, và `Example_hilbert` mất 15,6 chữ số: không chữ số nào đúng. Ma trận rút gọn của lưới điện có $\kappa_\infty = 180$ và mất khoảng 1 chữ số, nên còn khoảng 15 chữ số đúng. Trong cả hai trường hợp, phần dư đều ở mức sai số làm tròn.

(c) Dịch một đường thẳng đi một khoảng $s$ mà không xoay nó. Giao điểm trượt dọc theo đường kia một đoạn $s/\sin\varphi$, trong đó $\varphi$ là góc giữa hai đường. Giao điểm dịch đi gấp 1000 lần $s$ khi $\sin\varphi = 0{,}001$, tức ở góc 0,057 độ.
:::

::: answer exr:lin-pivot-float
(c) Khoảng $2 \times 10^{-12}$, $2 \times 10^{-8}$ và $2 \times 10^{-4}$. Chương trình cho $2{,}8 \times 10^{-13}$, $5{,}0 \times 10^{-9}$ và $2{,}2 \times 10^{-5}$. Không chữ số nào đúng khi $\epsilon$ vào cỡ $10^{-16}$ hoặc nhỏ hơn.
:::

::: solution exr:lin-pivot-float
(a) Hệ số nhân là $1/\epsilon$. Hàng 2 trở thành $(1 - 1/\epsilon)\,y = 2 - 1/\epsilon$, và cả hai số đều bị làm tròn. Mỗi lần làm tròn thay đổi một số một lượng tương đối không quá $\epsilon_\mathrm{m}/2$, nên thương $y$ lệch khoảng $\epsilon_\mathrm{m}$. Đó là sai số của một bài toán được giải tốt.

(b) Giá trị thật của $y$ gần 1, nên $1 - y$ nhỏ, cỡ $\epsilon$. Phép trừ làm mất các chữ số đầu, còn sai số tuyệt đối $\epsilon_\mathrm{m}$ của $y$ vẫn ở lại. Chia cho $\epsilon$ biến nó thành sai số $\epsilon_\mathrm{m}/\epsilon$ của $x$, mà $x$ thì cỡ 1.

(c) Ước lượng $\epsilon_\mathrm{m}/\epsilon$ cho $2{,}2 \times 10^{-12}$, $2{,}2 \times 10^{-8}$ và $2{,}2 \times 10^{-4}$. Lần chạy bằng float64 cho sai số chỉ bằng từ 1/10 đến 1/4 con số ấy, vì ước lượng lấy trường hợp làm tròn bất lợi nhất. Với $\epsilon = 10^{-16}$, chương trình trả về $x = 2{,}22$, còn với $\epsilon = 10^{-20}$ thì trả về $x = 0$: không chữ số nào đúng.

(d) Trong `Example_smallPivot`, thay $10^{-20}$ bằng từng giá trị $\epsilon$, gọi `SolveNoPivot`, và in ra $x - 1/(1 - \epsilon)$.
:::

::: answer exr:lin-count
(d) $N \approx 150$.
:::

::: solution exr:lin-count
(a) Dưới phần tử trụ có $N - k$ hàng, và mỗi hàng cần một hệ số nhân, tức một phép chia. Mỗi hàng ấy có $N - k$ phần tử ở bên phải cột $k$. Mỗi phần tử được thay đổi bằng một phép nhân và một phép trừ. Vậy có $(N - k)^2$ phép nhân và cũng chừng ấy phép trừ.

(b) Lấy tổng $2(N - k)^2$ theo $k = 1, \ldots, N - 1$, ta được $2\sum_{m=1}^{N-1} m^2 = (N - 1)N(2N - 1)/3$. Với $N$ lớn, số này là $2N^3/3$. Các phép chia chỉ thêm $N^2/2$. Vế phải thêm khoảng $N^2$ nữa.

(c) Hàng thứ $i$ tính từ dưới lên cần $i - 1$ phép nhân, cũng chừng ấy phép trừ, và một phép chia. Tổng theo các hàng là khoảng $N^2$.

(d) $(2N^3/3)/N^2 = 2N/3 = 100$ cho $N = 150$.
:::

::: answer exr:lin-growth
(b) Cột cuối trở thành $(1, 2, 4, 8)$. (d) Ở gần $N = 53$.
:::

::: hint exr:lin-growth
Ở mỗi bước, cộng hàng chứa phần tử trụ vào mọi hàng bên dưới nó. Chỉ cần theo dõi cột cuối, vì các phần tử khác không thay đổi.
:::

::: solution exr:lin-growth
(a) Các hàng là $(1, 0, 0, 1)$, $(-1, 1, 0, 1)$, $(-1, -1, 1, 1)$ và $(-1, -1, -1, 1)$.

(b) Ở cột 1, phần tử trụ và các phần tử dưới nó đều có độ lớn 1. Khi các phần tử bằng nhau, phép chọn phần tử trội theo cột giữ phần tử đầu tiên, nên không hàng nào đổi chỗ. Cộng hàng 1 vào mỗi hàng bên dưới biến phần tử cuối của chúng thành 2, còn các phần tử khác giữ nguyên. Giờ cột 2 có số 1 trên đường chéo và $-1$ bên dưới. Cộng hàng 2 vào các hàng bên dưới làm phần tử cuối của chúng gấp đôi, thành 4. Bước 3 làm phần tử cuối thành 8. Cột cuối của $\mathsf{U}$ là $(1, 2, 4, 8)$.

(c) Mỗi bước trong $N - 1$ bước làm gấp đôi phần tử cuối của các hàng dưới phần tử trụ. Vậy phần tử cuối bằng $2^{N-1}$. Mọi phần tử khác vẫn là 0 hoặc 1.

(d) Cận trên của sai số tăng theo hệ số tăng trưởng. Nó đạt tới 1 theo độ lớn tương đối khi $2^{N-1}\epsilon_\mathrm{m} = 2^{N-1-52} \approx 1$, tức ở gần $N = 53$. Các ma trận đến từ bài toán thực tế hầu như không bao giờ tăng trưởng như thế [@trefethen1997].
:::

::: answer exr:lin-time-own
Đáp số tùy vào máy tính. Trên máy chủ của @fig:lin-time, hệ số góc là 3,07 khi lấy mọi $N$ và 3,12 khi lấy $N \ge 400$.
:::

::: solution exr:lin-time-own
(a) Trên máy chủ của @fig:lin-time, đường khớp với mọi $N$ có hệ số góc 3,07, còn đường khớp với $N \ge 400$ có hệ số góc 3,12. Giữa các cỡ liền nhau, hệ số góc dao động: 2,8 từ 50 đến 100, 2,9 từ 100 đến 200 và 3,3 từ 200 đến 400. Chi phí cố định và bộ nhớ đệm làm nó thấp đi khi $N$ nhỏ. Bộ nhớ chậm hơn làm nó cao lên khi $N$ lớn. Trong một đường khớp với mọi cỡ, hai hiệu ứng triệt tiêu nhau một phần, nên việc hệ số góc gần 3 một phần là nhờ may mắn. Giá trị của bạn sẽ khác, và chỉ đường khớp với $N$ lớn mới đo được tốc độ tăng của khối lượng tính toán.

(b) Tốc độ là $(2N^3/3)/t$. Trên máy chủ ấy, nó tăng tới 1,44 tỉ phép tính mỗi giây ở $N = 200$ rồi giảm khi $N$ lớn hơn. Ở $N = 200$, ma trận chiếm $200^2 \times 8 = 320$ kB, còn bộ nhớ đệm cạnh mỗi lõi chứa được 512 kB. Hãy tra dung lượng các bộ nhớ đệm của bộ xử lí trong máy bạn và tìm xem tốc độ giảm ở đâu.

(c) Nhân thời gian của cỡ lớn nhất đã đo với $(6400/N)^p$, trong đó $p$ là hệ số góc của đường khớp với $N$ lớn. Trên máy chủ ấy, $24{,}25 \times 2^{3{,}1} \approx 208$ s, nếu tốc độ không giảm thêm.
:::

::: answer exr:lin-arrow
(b) $N(N + 1)/2$ phần tử khác 0: $\mathsf{U}$ đầy. (c) Không chỗ nào bị lấp: $\mathsf{U}$ giữ $2N - 1$ phần tử khác 0.
:::

::: solution exr:lin-arrow
(a) Hàng 1 có phần tử khác 0 ở mọi cột. Trừ một bội của nó khỏi hàng $i$ sẽ đặt phần tử khác 0 vào mọi vị trí của hàng $i$ ở bên phải cột 1. Vậy mọi phần tử nằm dưới hàng 1 và bên phải cột 1 đều trở thành khác 0.

(b) Khi đó $\mathsf{U}$ là một tam giác trên đầy, với $N(N + 1)/2$ phần tử khác 0.

(c) Với thứ tự đảo ngược, mỗi hàng trong $N - 1$ hàng đầu chỉ có phần tử trên đường chéo và một phần tử ở cột cuối. Khử cột của nó chỉ làm thay đổi hàng cuối, ở phần tử cuối, mà phần tử này vốn đã khác 0. Không chỗ nào bị lấp. $\mathsf{U}$ có $N$ phần tử trên đường chéo và $N - 1$ phần tử ở cột cuối.

(d) Khử trước các nút có ít đường dây, như ma trận mũi tên đã dạy: chúng ít làm lấp chỗ 0. Đó là ý tưởng của thứ tự bậc nhỏ nhất ở @fig:lin-elim, giúp giảm số chỗ bị lấp của lưới điện từ 44 xuống 8.
:::

## Phân tích LU và nhiều vế phải

::: answer exr:lin-lu-hand
(b) $\mathbf{x} = (1, 1, 1)$. (c) $(1{,}5;\ -3;\ 1)$, cột đầu tiên của $\mathsf{A}^{-1}$. (d) Số 8.
:::

::: solution exr:lin-lu-hand
(a) Bước 1 dùng các hệ số nhân $l_{21} = 2$ và $l_{31} = 4$. Hàng 2 và hàng 3 trở thành $(0, 1, 1)$ và $(0, 3, 5)$. Bước 2 dùng $l_{32} = 3$, và hàng 3 trở thành $(0, 0, 2)$. Vậy $\mathsf{L}$ có các hàng $(1, 0, 0)$, $(2, 1, 0)$ và $(4, 3, 1)$. $\mathsf{U}$ có các hàng $(2, 1, 1)$, $(0, 1, 1)$ và $(0, 0, 2)$. Hàng 3 của $\mathsf{L}\mathsf{U}$ là $4(2, 1, 1) + 3(0, 1, 1) + (0, 0, 2) = (8, 7, 9)$, đúng như phải thế.

(b) Thế xuôi: $y_1 = 4$, $y_2 = 10 - 2 \times 4 = 2$, $y_3 = 24 - 4 \times 4 - 3 \times 2 = 2$. Thế ngược: $x_3 = 2/2 = 1$, $x_2 = 2 - 1 = 1$, $x_1 = (4 - 1 - 1)/2 = 1$.

(c) Thế xuôi: $\mathbf{y} = (1, -2, 2)$. Thế ngược: $x_3 = 1$, $x_2 = -2 - 1 = -3$, $x_1 = (1 + 3 - 1)/2 = 1{,}5$. Nghiệm của $\mathsf{A}\mathbf{x} = \mathbf{e}_1$ là cột đầu tiên của $\mathsf{A}^{-1}$.

(d) Phần tử lớn nhất của cột 1 là số 8, ở hàng 3. Phép chọn phần tử trội theo cột sẽ đổi chỗ hàng 1 và hàng 3.
:::

::: answer exr:lin-triangle
(c) $\theta_2 = -2x/3$ và $\theta_3 = -x/3$. Đường dây 1-2 tải 2/3, đường dây 1-3 tải 1/3, và đường dây 3-2 tải 1/3. (d) Hai phần ba.
:::

::: solution exr:lin-triangle
(a) Mỗi nút có hai đường dây, nên $\mathsf{B}$ có $2/x$ trên đường chéo và $-1/x$ ở các chỗ khác. Mỗi hàng của $\mathsf{B}$ có tổng bằng 0, nên $\mathsf{B}(1, 1, 1) = \mathbf{0}$. Một ma trận biến một vectơ khác 0 thành vectơ 0 thì suy biến.

(b) Với $\theta_1 = 0$, bỏ hàng 1 và cột 1. Ma trận rút gọn bằng $(1/x)$ nhân với ma trận có các hàng $(2, -1)$ và $(-1, 2)$.

(c) Vế phải là $(P_2, P_3) = (-1, 0)$. Phương trình thứ hai cho $\theta_2 = 2\theta_3$. Khi đó phương trình thứ nhất cho $3\theta_3 = -x$. Vậy $\theta_3 = -x/3$ và $\theta_2 = -2x/3$. Theo @eq:lin-dc-flow, đường dây 1-2 tải $(0 + 2x/3)/x = 2/3$, đường dây 1-3 tải $1/3$, và đường dây 3-2 tải $(-x/3 + 2x/3)/x = 1/3$.

(d) Hai phần ba đi thẳng theo đường dây 1-2. Lối đi kia, 1-3-2, có điện kháng $2x$, gấp đôi. Công suất chia ra như dòng điện qua hai điện trở mắc song song, tỉ lệ nghịch với các điện kháng: $2/3$ và $1/3$.
:::

::: answer exr:lin-det
(b) 3. (c) 3. (d) Độ lớn của định thức không nói gì về việc ma trận gần suy biến đến đâu.
:::

::: hint exr:lin-det
Định thức của một tích bằng tích các định thức. Ở câu (d), hãy xét xem định thức và $\kappa$ thay đổi thế nào khi mọi phần tử được nhân với 0,1.
:::

::: solution exr:lin-det
(a) Định thức của một tích bằng tích các định thức. $\det\mathsf{L} = 1$, vì $\mathsf{L}$ là ma trận tam giác với các số 1 trên đường chéo. $\det\mathsf{U}$ là tích các phần tử trên đường chéo của nó. Một ma trận hoán vị có định thức $+1$ hoặc $-1$, tùy theo nó thực hiện một số chẵn hay một số lẻ lần đổi chỗ. Vậy $\det\mathsf{A} = \det\mathsf{U}/\det\mathsf{P} = \pm u_{11}\cdots u_{NN}$.

(b) $2 \times 2 - (-1)(-1) = 3$.

(c) Tam giác có ba đường dây, và hai đường dây bất kì trong số đó nối cả ba nút mà không tạo vòng kín. Có 3 cặp như thế, nên có 3 cây khung, bằng đúng định thức.

(d) Nhân một ma trận cỡ 1000 với 0,1 thì định thức của nó bị nhân với $10^{-1000}$, một số mà float64 thậm chí không biểu diễn được. Thế nhưng hệ sau khi nhân vẫn dễ giải y như trước, và $\kappa$ của nó không đổi. Độ lớn của định thức phụ thuộc vào đơn vị đo. Số điều kiện thì không.
:::

::: answer exr:lin-ladder-error
(b) Các tỉ số tiến tới $\varphi^{-4} = 0{,}146$. (c) Mỗi bậc thêm 0,84 chữ số, cần khoảng 20 bậc.
:::

::: solution exr:lin-ladder-error
(a) Với $\varphi = 1{,}6180339887$: $e_1 = 0{,}382$, $e_2 = 0{,}0486$, $e_3 = 0{,}00697$, $e_4 = 0{,}00101$, $e_5 = 0{,}000148$. Các tỉ số là 0,127, 0,143, 0,146 và 0,146.

(b) $\varphi^{-4} = 0{,}1459$. Các tỉ số tiến sát giá trị này sau vài bậc.

(c) Mỗi bậc nhân sai số với 0,146, tức thêm $-\log_{10}0{,}146 = 0{,}84$ chữ số. Để đi từ $e_1 = 0{,}38$ xuống $2 \times 10^{-16}$ cần thêm $\log_{10}(0{,}38/(2 \times 10^{-16}))/0{,}84 \approx 18$ bậc, tổng cộng khoảng 20 bậc.

(d) Một lần chạy với $N = 1, \ldots, 24$ cho sai số $4{,}4 \times 10^{-16}$ ở $N = 19$. Từ $N = 20$ trở đi, $R_\mathrm{in}/R$ luôn cách tỉ lệ vàng không quá $2{,}2 \times 10^{-16}$, tức mức làm tròn của một số float64.
:::

::: answer exr:lin-inverse
(a) $2N^3$, gấp ba lần các thừa số. (b) Khoảng $2N^3/3$ so với $8N^3/3$. (c) Ma trận nghịch đảo của một ma trận thưa là ma trận đầy, và nó kém chính xác hơn.
:::

::: solution exr:lin-inverse
(a) Cột $j$ của $\mathsf{A}^{-1}$ là nghiệm của $\mathsf{A}\mathbf{x} = \mathbf{e}_j$, tốn $2N^2$ phép tính khi đã có các thừa số. $N$ cột tốn $2N^3$, gấp ba lần $2N^3/3$ của các thừa số.

(b) Các thừa số cộng 5 lần giải tốn $2N^3/3 + 10N^2$. Ma trận nghịch đảo tốn $2N^3/3 + 2N^3$, và mỗi phép nhân trong 5 phép nhân thêm $2N^2$. Với $N$ lớn, đó là $8N^3/3$, gấp bốn lần.

(c) Ma trận của mạch thang là ma trận ba đường chéo, nhưng ma trận nghịch đảo của nó không có phần tử nào bằng 0. Các thừa số của nó cần $3N$ số, còn ma trận nghịch đảo cần $N^2$ số. Hơn nữa, giải qua ma trận nghịch đảo kém chính xác hơn giải qua các thừa số [@higham2002].
:::

## Còn lại bao nhiêu chữ số đúng

::: answer exr:lin-cond-family
(b) $\kappa_\infty = (2 + d)^2/d$. (c) $d \approx 4\epsilon_\mathrm{m} = 9 \times 10^{-16}$. (d) Hai đường thẳng có hệ số góc khác nhau ở chữ số thứ 16.
:::

::: solution exr:lin-cond-family
(a) Định thức là $(1 + d) - 1 = d$. Vậy $\mathsf{A}^{-1}$ bằng $1/d$ nhân với ma trận có các hàng $(1 + d, -1)$ và $(-1, 1)$.

(b) Tổng độ lớn theo các hàng của $\mathsf{A}$ là 2 và $2 + d$, nên $\lVert\mathsf{A}\rVert_\infty = 2 + d$. Tổng độ lớn theo các hàng của $\mathsf{A}^{-1}$ là $(2 + d)/d$ và $2/d$, nên $\lVert\mathsf{A}^{-1}\rVert_\infty = (2 + d)/d$. Tích của chúng là $(2 + d)^2/d$. Với $d = 0{,}01$, tích ấy bằng $2{,}01^2/0{,}01 = 404{,}01$.

(c) Với $d$ nhỏ, $\kappa_\infty \approx 4/d$. Nó bằng $1/\epsilon_\mathrm{m}$ khi $d = 4\epsilon_\mathrm{m} = 8{,}9 \times 10^{-16}$.

(d) Đường thẳng thứ hai có hệ số góc $-1/(1 + d)$, chỉ khác hệ số góc $-1$ của đường thứ nhất ở chữ số thứ 16. Trên mọi hình vẽ, hai đường ấy là một.
:::

::: answer exr:lin-hilbert-two
(b) $\kappa_\infty = 27$, $\log_{10}27 = 1{,}43$, đúng như chương trình in ra. (c) Ma trận và vế phải không thể lưu chính xác.
:::

::: solution exr:lin-hilbert-two
(a) $\mathsf{H}$ có các hàng $(1, 1/2)$ và $(1/2, 1/3)$. Định thức của nó là $1/3 - 1/4 = 1/12$. Vậy $\mathsf{H}^{-1}$ có các hàng $(4, -6)$ và $(-6, 12)$.

(b) $\lVert\mathsf{H}\rVert_\infty = 3/2$ và $\lVert\mathsf{H}^{-1}\rVert_\infty = 18$, nên $\kappa_\infty = 27$. Logarit của nó là 1,43, mà `Example_hilbert` in ra là 1,4.

(c) Những phần tử như $1/3$ không có biểu diễn float64 chính xác. Vì thế ma trận đã lưu vốn khác $\mathsf{H}$ khoảng $\epsilon_\mathrm{m}$ theo độ lớn tương đối. Với $\kappa_\infty \approx 10^{16{,}6}$, riêng thay đổi đó đã có thể làm đáp số dịch đi nhiều hơn chính độ lớn của nó, dù dùng phương pháp nào.
:::

::: answer exr:lin-scaling
(a) Khoảng $2{,}0 \times 10^6$. (b) 9.
:::

::: solution exr:lin-scaling
(a) $\lVert\mathsf{A}\rVert_\infty = 2 \times 10^6$. Định thức là $2 \times 10^6 - 10^6 = 10^6$. Vậy $\mathsf{A}^{-1}$ bằng $10^{-6}$ nhân với ma trận có các hàng $(2, -10^6)$ và $(-1, 10^6)$. Chuẩn của nó là $1{,}000002$, và $\kappa_\infty = 2{,}000004 \times 10^6$.

(b) Ma trận mới có các hàng $(1, 1)$ và $(1, 2)$. Ma trận nghịch đảo của nó có các hàng $(2, -1)$ và $(-1, 1)$. Cả hai đều có chuẩn 3, nên $\kappa_\infty = 9$.

(c) Chuẩn so sánh độ lớn của các số nằm ở những hàng khác nhau. Một thay đổi nhỏ của vế phải thứ hai là nhỏ so với $10^6$, nhưng lại lớn đối với phương trình thứ hai. Đổi tỉ lệ các hàng làm thay đổi việc thay đổi nào được coi là nhỏ.

(d) Viết các phương trình theo những đơn vị làm cho các hàng có độ lớn tương đương nhau, và các ẩn cũng vậy. Chỉ khi đó, một giá trị $\kappa$ lớn mới cho biết bản thân bài toán là mong manh. Vì lí do này, các hàm thư viện thường đổi tỉ lệ các hàng trước tiên.
:::

::: answer exr:lin-grid-kappa
(a) Khoảng 0,3 MW. (b) Cận trên cho phép khoảng 19 phần trăm của góc pha lớn nhất. (c) Khoảng 1 MW, bằng một phần chín sai số của mô hình.
:::

::: solution exr:lin-grid-kappa
(a) Một lần chạy với 2000 lần rút ngẫu nhiên dịch 11 phụ tải và 4 máy phát nằm ngoài nút 1, mỗi giá trị đi tới 0,05 MW. Nó không làm dòng công suất nào thay đổi quá 0,33 MW. Một hạt giống ngẫu nhiên khác cho độ thay đổi lớn nhất hơi khác. Các thay đổi cộng dồn lại ở nút 1, nơi cân bằng tất cả chúng, nên các thay đổi lớn nhất nằm trên các đường dây 1-2 và 1-5.

(b) Công suất ròng của một nút có thể thay đổi tới 0,1 MW, ở nơi có cả một phụ tải và một máy phát. Công suất ròng lớn nhất trong hệ rút gọn là 94,2 MW, ở nút 3. Vậy $\lVert\delta\mathbf{P}\rVert_\infty/\lVert\mathbf{P}\rVert_\infty \le 0{,}1/94{,}2$. Nhân với $\kappa_\infty = 180$, cận trên cho phép 19 phần trăm của góc pha lớn nhất. Các thay đổi tìm được nhỏ hơn nhiều.

(c) Dịch mọi điện kháng đi tới 1 phần trăm, 2000 lần, không làm dòng công suất nào thay đổi quá 1,0 MW. Con số đó vẫn chỉ bằng một phần chín của 9 MW mà mô hình DC bị lệch trên đường dây 1-2.
:::
