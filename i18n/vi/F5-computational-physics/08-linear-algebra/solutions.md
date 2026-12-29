---
title: Lời giải
source: content/F5-computational-physics/08-linear-algebra/solutions.md
source_hash: "7ab9b4e4"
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

::: answer chk:lin-lsq
1. Hệ phương trình chuẩn mang $\kappa^2 = 10^{12}$, nên có thể mất khoảng 12 chữ số và chỉ giữ lại khoảng 4. QR mất khoảng 6 và giữ lại khoảng 10.
2. Phép khớp bậc cao hơn có thể cho hệ số mới bằng không và lặp lại phép khớp cũ. Vì vậy chi bình phương nhỏ nhất của nó chỉ có thể bằng hoặc nhỏ hơn.
3. Dịch và co giãn biến năm, chẳng hạn $x = (t - 1960)/60$ với $t$ là năm, để $x$ chạy từ -1 đến 1. Với các lũy thừa của chính biến năm, các cột $1$, $t$, $t^2$ và $t^3$ gần như cùng hướng, và $\kappa$ rất lớn.
:::

::: answer chk:lin-eigen
1. Sau mỗi bước, sai số của ước lượng được nhân với $(9/10)^2 = 0{,}81$. Một chữ số cần $0{,}81^k = 0{,}1$, nên $k = \ln 0{,}1/\ln 0{,}81 \approx 11$ bước.
2. Theo @eq:lin-local-shape, mode cần $z = \mu/(2 - \mu) < 1$. Với $\mu > 1$, $z$ lớn hơn 1 hoặc âm, và các độ dịch chuyển không tắt dần khi đi xa nguyên tử. Một nguyên tử nặng hơn chỉ dao động chậm hơn, bên trong dải.
3. Độ dịch 4,5 cách đỉnh dải, 3,99621, một khoảng 0,504, và cách mode định xứ 1,453. Vậy nó tìm ra đỉnh dải. Giá trị riêng kế tiếp, 3,99607, gần như cũng gần ngang thế. Sau mỗi bước sai số được nhân với 0,9997, và mỗi chữ số cần khoảng 4000 bước.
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

## Bình phương tối thiểu

::: answer exr:lin-reflect
(a) 5. (b) $\mathsf{H}$ có các hàng $(-0{,}6, -0{,}8)$ và $(-0{,}8, 0{,}6)$. (c) $\mathsf{H}(1, 2) = (-2{,}2, 0{,}4)$, có bình phương độ dài bằng 5. (d) Để tránh phép trừ hai số gần bằng nhau ở phần tử đầu tiên của $\mathbf{v}$.
:::

::: solution exr:lin-reflect
(a) $\lVert\mathbf{a}_1\rVert = \sqrt{9 + 16} = 5$.

(b) $\mathbf{v} = (3, 4) - (-5, 0) = (8, 4)$, và $\mathbf{v}^\mathsf{T}\mathbf{v} = 80$. Ma trận $\mathbf{v}\mathbf{v}^\mathsf{T}$ có các hàng $(64, 32)$ và $(32, 16)$. Nhân với $2/80$, nó có các hàng $(1{,}6, 0{,}8)$ và $(0{,}8, 0{,}4)$. Vậy $\mathsf{H}$ có các hàng $(-0{,}6, -0{,}8)$ và $(-0{,}8, 0{,}6)$. Khi đó $\mathsf{H}\mathbf{a}_1 = (-1{,}8 - 3{,}2, -2{,}4 + 2{,}4) = (-5, 0)$.

(c) $\mathsf{H}(1, 2) = (-0{,}6 - 1{,}6, -0{,}8 + 1{,}2) = (-2{,}2, 0{,}4)$. Bình phương độ dài của nó là $4{,}84 + 0{,}16 = 5$, bằng $1 + 4$.

(d) Lấy $\mathbf{a}_1 = (1, 10^{-9})$. Độ dài của nó là $1 + 5 \times 10^{-19}$, được làm tròn thành 1 trong float64. Với $\alpha = +1$, phần tử đầu tiên của $\mathbf{v}$ là $1 - 1 = 0$, và mọi thông tin của nó bị mất. Phép phản xạ với $\mathbf{v} = (0, 10^{-9})$ chỉ đổi dấu phần tử thứ hai, và số 0 dưới đường chéo không bao giờ xuất hiện. Với $\alpha = -1$, phần tử đầu tiên là $1 + 1 = 2$, tổng của hai số cùng dấu, không có sự triệt tiêu nào.
:::

::: answer exr:lin-lauchli-digits
(a) Khoảng 2. (b) Khoảng 14 trong 16 chữ số, còn lại khoảng 2, như ở câu (a). (c) Khoảng 7. (d) Với $\delta$ dưới khoảng $10^{-8}$.
:::

::: solution exr:lin-lauchli-digits
(a) $\delta^2 = 10^{-14}$ bằng khoảng 45 khoảng cách $2{,}2 \times 10^{-16}$. Tổng được lưu có thể lệch tới nửa khoảng cách, $1{,}1 \times 10^{-16}$. Đó là 1 phần trăm của $\delta^2$, nên còn lại khoảng 2 chữ số của $\delta^2$.

(b) $\kappa(\mathsf{A}) \approx 1{,}4 \times 10^{7}$, nên theo @eq:lin-kappa-square, $\kappa(\mathsf{A}^\mathsf{T}\mathsf{A}) \approx 2 \times 10^{14}$. Lôgarit của nó là 14,3, và còn lại khoảng 2 trong 16 chữ số. Hai cách đếm khớp nhau. Hệ phương trình chuẩn chỉ biết $\delta$ qua $\delta^2$, và câu (a) cho thấy $\delta^2$ chỉ được lưu đến 2 chữ số.

(c) QR làm việc trên chính $\mathsf{A}$, nên nó mất khoảng $\log_{10}\kappa(\mathsf{A}) = 7{,}2$ chữ số và giữ lại khoảng 9.

(d) Hệ phương trình chuẩn không giữ lại gì khi $\delta^2$ nhỏ hơn nửa khoảng cách, $1{,}1 \times 10^{-16}$, tức là khi $\delta$ dưới khoảng $10^{-8}$. Ở $\delta = 10^{-8}$, $\kappa(\mathsf{A}) = 1{,}4 \times 10^{8}$, và QR giữ lại khoảng 8 chữ số.
:::

::: answer exr:lin-firas-columns
(a) Từ $3{,}3 \times 10^{4}$ ở bậc 6 đến $3{,}5 \times 10^{12}$ ở bậc 16, nhỏ hơn từ 4 đến 12 bậc độ lớn. (b) Cả hai đều không thay đổi quá khoảng một chữ số. (c) Cả hai phương pháp vốn đã hoạt động như với ma trận đã co giãn.
:::

::: solution exr:lin-firas-columns
(a) Chia cột $j$ của $\mathsf{A}$ cho độ dài $s_j$ của nó, rồi khớp. Hệ số của cột đã co giãn là $s_jc_j$, nên cuối cùng chia nó cho $s_j$. Chương trình cho $\kappa(\mathsf{R}) = 3{,}3 \times 10^{4}$, $1{,}2 \times 10^{6}$, $4{,}3 \times 10^{7}$, $1{,}8 \times 10^{9}$, $8{,}0 \times 10^{10}$ và $3{,}5 \times 10^{12}$ với các bậc từ 6 đến 16. Bảng thứ nhất có từ $8{,}3 \times 10^{8}$ đến $9{,}7 \times 10^{24}$.

(b) QR mất 3,2, 5,1, 6,0, 8,4, 9,5 và 12,1 chữ số, so với từ 1,9 đến 12,5 trước đó. Hệ phương trình chuẩn mất 7,3, 11,3, 13,5, 15,6, 15,7 và 15,7, so với từ 7,8 đến 15,8. Không hàng nào thay đổi nhiều hơn khoảng một chữ số.

(c) Giá trị $\kappa$ lớn khi chưa co giãn chủ yếu đến từ độ dài của các cột, trải trên một khoảng $10^{20}$ ở bậc 16. Đổi độ dài không làm thay đổi các chữ số mà một cột mang, và cả hai phương pháp xử lí mỗi cột gần như nhau, dù độ dài của nó là bao nhiêu. Vì vậy, trong cả hai trường hợp, số chữ số bị mất đi theo $\kappa$ đã co giãn, như @sec:lin-least-squares đã nói [@higham2002]. Việc chuyển sang $x$ từ -1 đến 1 thay đổi hướng của các cột, chứ không chỉ độ dài của chúng. Các lũy thừa của $x$ còn xa mới song song, và $\kappa(\mathsf{R})$ giảm xuống $1{,}5 \times 10^{6}$ ở bậc 16, mà không cần co giãn gì.
:::

::: answer exr:lin-chi2-down
(a) Số hạng thứ nhất của @eq:lin-qr-split có thể bằng không. (b) Phép khớp cũ vẫn được phép. (c) Bình phương của phần tử cuối của $\mathbf{y}_1$ mới. (d) Lượng giảm 2,88 cho hai số hạng thấp hơn 5,99, điểm 95 phần trăm của phân bố chi bình phương với 2 bậc tự do. Giữ bậc 12.
:::

::: hint exr:lin-chi2-down
Với câu (b), một phép khớp có thêm một cột có thể cho hệ số mới bằng không. Với câu (c), hãy theo dõi phép phản xạ kế tiếp làm gì với $\mathbf{y}_2$.
:::

::: solution exr:lin-chi2-down
(a) $\mathsf{R}$ vuông và khả nghịch, nên $\mathbf{c} = \mathsf{R}^{-1}\mathbf{y}_1$ làm số hạng thứ nhất bằng không. Số hạng thứ hai không phụ thuộc vào $\mathbf{c}$. Vậy chi bình phương nhỏ nhất là $\lVert\mathbf{y}_2\rVert^2$.

(b) Khi có thêm một cột, mọi $\mathbf{c}$ cũ vẫn là một phép khớp được phép, với hệ số mới bằng 0. Giá trị nhỏ nhất của chi bình phương trên một tập lớn hơn không thể lớn hơn.

(c) $p + 1$ phép phản xạ đầu tiên giống như trước, vì mỗi phép phản xạ chỉ được chọn từ cột của chính nó. Cột mới khi đó cần thêm một phép phản xạ, chỉ tác động lên các hàng từ $p + 2$ trở xuống. Nó biến $\mathbf{y}_2$ thành một vectơ có cùng độ dài. Phần tử đầu tiên của vectơ ấy nhập vào $\mathbf{y}_1$, và các phần tử còn lại tạo thành $\mathbf{y}_2$ mới. Chi bình phương giảm đúng bằng bình phương của phần tử đầu tiên ấy, một con số mà QR vốn đã tính.

(d) Hai số hạng thêm vào đem lại lượng giảm $39{,}87 - 36{,}99 = 2{,}88$. Nếu các số hạng ấy không cần thiết, lượng giảm sẽ tuân theo phân bố chi bình phương với 2 bậc tự do, có điểm 95 phần trăm là 5,99 (@sec:gof-model-choice). Lượng giảm 2,88 là bình thường với những số hạng không cần thiết, nên bậc 12 là đủ.
:::

## Giá trị riêng

::: answer exr:lin-power-hand
(a) 2,8, 2,9756, 2,9973. (b) Các sai số 0,2, 0,0244, 0,0027 lần lượt được nhân với 0,122 rồi 0,112, tiến dần tới $1/9$. (c) Phương pháp đứng yên ở giá trị riêng 1.
:::

::: solution exr:lin-power-hand
(a) $\mathsf{A}(1, 0) = (2, 1)$. Tiếp theo $\mathsf{A}(2, 1) = (5, 4)$, và $\mathsf{A}(5, 4) = (14, 13)$. Thương Rayleigh của ba vectơ mới là $(2 \cdot 5 + 1 \cdot 4)/5 = 2{,}8$, $(5 \cdot 14 + 4 \cdot 13)/41 = 2{,}9756$ và $(14 \cdot 41 + 13 \cdot 40)/365 = 2{,}9973$.

(b) Các sai số là $3 - 2{,}8 = 0{,}2$, rồi 0,0244 và 0,0027. Các tỉ số là 0,122 và 0,112, gần $(1/3)^2 = 0{,}111$. Theo @eq:lin-rayleigh, sai số của ước lượng tỉ lệ với $\varepsilon^2$. Phần $\varepsilon$ dọc theo vectơ thứ hai được nhân với $1/3$ sau mỗi bước.

(c) $(1, -1)$ là vectơ riêng của giá trị riêng 1, vì $\mathsf{A}(1, -1) = (1, -1)$. Nó không có phần nào dọc theo $(1, 1)$, và phương pháp không bao giờ rời khỏi nó. Một vectơ ban đầu chọn ngẫu nhiên luôn có phần ấy, trừ khi xui xẻo đến tận chữ số cuối. Với một ma trận lớn, sai số làm tròn còn thêm vào một phần rất nhỏ dọc theo vectơ trên cùng ở mỗi bước, và phần ấy sau đó lớn dần.
:::

::: answer exr:lin-boron
(a) Bo-11: $\lambda_\mathrm{L} = 6{,}350$, 655 sóng trên mỗi cm. Bo-10: $\lambda_\mathrm{L} = 6{,}834$, 680 sóng trên mỗi cm. (b) $z = 0{,}2435$ và $0{,}2166$. Ba nguyên tử lân cận ở mỗi bên, với cả hai đồng vị. (c) 1,037.
:::

::: solution exr:lin-boron
(a) Với bo-11, $\mu = 0{,}3917$ và $\lambda_\mathrm{L} = 4/(0{,}3917 \times 1{,}6083) = 6{,}350$. Số sóng là $520{,}2\sqrt{6{,}350/4} = 655{,}4$ sóng trên mỗi cm. Với bo-10, $\mu = 0{,}3561$, $\lambda_\mathrm{L} = 6{,}834$ và số sóng là 679,9 sóng trên mỗi cm.

(b) $z = \mu/(2 - \mu)$ bằng 0,2435 với bo-11 và 0,2166 với bo-10. Độ dịch chuyển của nguyên tử lân cận thứ $n$ bằng $z^{\lvert n\rvert}$ lần $u_0$. Với bo-11, $z^3 = 0{,}0144$ và $z^4 = 0{,}0035$. Với bo-10, $z^3 = 0{,}0102$. Vậy với cả hai, ba nguyên tử lân cận ở mỗi bên dịch chuyển hơn 1 phần trăm.

(c) $679{,}9/655{,}4 = 1{,}037$. Mô hình giữ nguyên các lò xo của silic, dù các liên kết của bo không giống thế. Một lò xo sai làm cả hai đồng vị dịch đi gần như như nhau, và sai số ấy phần lớn triệt tiêu trong tỉ số. Còn khối lượng, đại lượng khác nhau giữa hai đồng vị, thì được biết chính xác.
:::

::: answer exr:lin-stop-cost
(b) $2{,}9 \times 10^{-11}$. (c) Khoảng 4700 bước. (d) Cỡ chính $\tau$.
:::

::: solution exr:lin-stop-cost
(a) Độ thay đổi ở bước $k$ là $e_k - e_{k+1} = (1 - r)e_k$. Phép kiểm tra dừng khi nó xuống dưới $\tau$, tức là khi $e_k$ xuống dưới $\tau/(1 - r)$.

(b) $1/(1 - r) = 1/0{,}0014 = 714$. Sai số còn lại là $714 \times 4 \times 10^{-14} = 2{,}9 \times 10^{-11}$, gần với $3{,}0 \times 10^{-11}$ tìm được ở @sec:lin-eigen.

(c) Sai số phải giảm thêm còn 1/714. Điều đó cần $\ln 714/(-\ln 0{,}9986) = 6{,}57/0{,}0014 \approx 4700$ bước, nhiều thêm một phần ba so với 13 839 bước đã chạy.

(d) $r = 5{,}8 \times 10^{-4}$, nên $1/(1 - r) = 1{,}0006$. Sai số còn lại chính là $\tau$. Phép kiểm tra độ thay đổi sau mỗi bước là an toàn khi phương pháp hội tụ nhanh.
:::

::: answer exr:lin-jacobi-two
(b) $t = 1$, $45^\circ$, các giá trị riêng 1 và 3. (c) $t = 1 \pm \sqrt 2$. Nghiệm có độ lớn nhỏ hơn, $1 - \sqrt 2 = -0{,}414$, ứng với góc $-22{,}5^\circ$. (d) Để góc quay không vượt quá $45^\circ$.
:::

::: hint exr:lin-jacobi-two
Quay bằng $\mathsf{J}$ có các hàng $(c, s)$ và $(-s, c)$, với $c = \cos\phi$ và $s = \sin\phi$. Viết phần tử ngoài đường chéo của $\mathsf{J}^\mathsf{T}\mathsf{B}\mathsf{J}$, rồi chia nó cho $c^2$.
:::

::: solution exr:lin-jacobi-two
(a) Phần tử ngoài đường chéo của $\mathsf{J}^\mathsf{T}\mathsf{B}\mathsf{J}$ là $b(c^2 - s^2) + cs(a - d)$. Chia cho $c^2$ và cho nó bằng không: $b(1 - t^2) + t(a - d) = 0$. Chia cho $-b$: $t^2 + t(d - a)/b - 1 = 0$. Đó là phương trình bậc hai đã nêu, với $\theta = (d - a)/(2b)$. Khi phần tử ấy bằng không, các phần tử đường chéo mới là $a - tb$ và $d + tb$.

(b) $\theta = 0$, nên $t^2 = 1$, và $t = 1$ ứng với góc $45^\circ$. Các phần tử đường chéo mới là $2 - 1 = 1$ và $2 + 1 = 3$, hai giá trị riêng.

(c) $\theta = (1 - 3)/2 = -1$, nên $t^2 - 2t - 1 = 0$ và $t = 1 \pm \sqrt 2$. Hai nghiệm là 2,414 và -0,414. Nghiệm có độ lớn nhỏ hơn ứng với góc $\arctan(-0{,}414) = -22{,}5^\circ$. Các phần tử đường chéo mới là $3 + 0{,}414 = 2 + \sqrt 2$ và $1 - 0{,}414 = 2 - \sqrt 2$.

(d) Tích hai nghiệm bằng -1, nên một trong hai có $\lvert t\rvert \le 1$, ứng với một góc không vượt quá $45^\circ$. Cả hai nghiệm đều đưa phần tử ấy về không. Góc nhỏ hơn làm ma trận thay đổi ít nhất, nên nó ít làm hỏng nhất các phần tử mà những phép quay trước đã làm cho nhỏ [@golub2013].
:::

## Bài thực hành

::: answer exr:lin-lab-scale
(c) Khoảng 18 mV khi $s = 100$, và hơi dưới 180 mV khi $s = 1000$. Chương trình cho 18,3 và 172 mV.
:::

::: solution exr:lin-lab-scale
(a) Mọi độ dẫn điện trở thành $G/s$. Mọi phần tử của ma trận và của vế phải trong @eq:lin-network là một tổng các độ dẫn điện, hoặc một độ dẫn điện nhân với $V_a$. Vậy cả hai vế đều được chia cho $s$, và nghiệm giữ nguyên.

(b) Đồng hồ cộng thêm $10^{-7}$ S, trong khi các phần tử khác của hàng giảm theo $1/s$. Phần đóng góp của nó trong hàng tăng theo $s$. Ở bậc nhất, điện thế giảm một lượng $V R_\mathrm{Th}/R_\mathrm{m}$, trong đó $R_\mathrm{Th}$ là điện trở nhìn từ nút (@sec:ckt-multimeter). $R_\mathrm{Th}$ tăng theo $s$.

(c) $100 \times 0{,}18 = 18$ mV, và $1000 \times 0{,}18 = 180$ mV. Công thức đầy đủ là $V R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{m})$. Khi $s = 1000$, $R_\mathrm{Th}$ bằng vài phần trăm của $R_\mathrm{m}$, và sai số thật nhỏ hơn sai số tính ở bậc nhất. Sửa `Example_labDesign` để co giãn các điện trở, ta được 18,3 mV và 172 mV.
:::

::: answer exr:lin-lab-bridge
(c) $R_{ac} = 455$ Ω. Khi đó $V_b = V_c = 2{,}687$ V với $V_a = 3{,}1$ V. (d) Các điện thế nút không chứa thông tin nào về $R_{bc}$.
:::

::: hint exr:lin-lab-bridge
Tháo điện trở b-c ra. Khi đó mỗi lối đi là một mạch chia áp giữa $V_a$ và $V_d$.
:::

::: solution exr:lin-lab-bridge
(a) Dòng điện trong b-c là $(V_b - V_c)/R_{bc}$.

(b) Khi không có điện trở b-c, lối đi qua b là một mạch chia áp giữa $V_a$ và $V_d$, và $V_b = V_d + (V_a - V_d)R_{bd}/(R_{ab} + R_{bd})$. Tương tự, $V_c = V_d + (V_a - V_d)R_{cd}/(R_{ac} + R_{cd})$. Hai giá trị bằng nhau khi $R_{bd}/(R_{ab} + R_{bd}) = R_{cd}/(R_{ac} + R_{cd})$. Lật ngược cả hai phân số và trừ đi 1: $R_{ab}/R_{bd} = R_{ac}/R_{cd}$. Lắp lại điện trở b-c. Nó nối hai điểm có cùng điện thế, nên không có dòng chạy qua và không làm thay đổi gì, dù giá trị của nó là bao nhiêu.

(c) $R_{ac} = R_{ab}R_{cd}/R_{bd} = 1000 \times 1500/3300 = 455$ Ω. Với $V_a = 3{,}1$ V, chương trình cho $V_b = V_c = 2{,}687$ V và $V_d = 1{,}323$ V.

(d) Thay đổi $R_{bc}$ không làm điện thế nút nào dịch đi, nên các điện thế không thể cho biết giá trị của nó. Bài toán tìm $R_{bc}$ từ các điện thế là suy biến, giống như lưới điện trước khi cố định một nút. Gần điểm cân bằng, bài toán có điều kiện xấu: một sai số rất nhỏ của điện thế kéo theo một sai số rất lớn của $R_{bc}$. Mạch cầu được dùng theo chiều ngược lại. Điểm cân bằng của nó cho một số không, và đồng hồ đọc số không tốt hơn nhiều so với đọc một điện áp lớn.
:::
