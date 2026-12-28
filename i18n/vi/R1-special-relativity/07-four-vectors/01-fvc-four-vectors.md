---
title: Sự kiện, độ dịch chuyển và ma trận Lorentz
source: content/R1-special-relativity/07-four-vectors/01-fvc-four-vectors.md
source_hash: "09ac3dcb"
translator: agent
reviewed_by: ""
---

Chương 4 đã viết một phép chuyển hệ thành một ma trận $2 \times 2$ tác dụng lên cột $(ct, x)$ (@eq:lrt-matrix). Một sự kiện có bốn tọa độ, và ma trận tác dụng lên cả bốn tọa độ cũng chẳng khó viết hơn bao nhiêu. Mục này xếp bốn tọa độ vào một cột và viết phép chuyển hệ thành một ma trận $4 \times 4$. Sau đó mục này định nghĩa vectơ bốn chiều là một bộ bốn số đổi từ hệ quy chiếu này sang hệ quy chiếu khác theo đúng ma trận ấy.

## Bốn tọa độ trong một cột

Hãy đo thời gian bằng quãng đường ánh sáng đi được trong khoảng thời gian ấy, như ở @sec:lrt-matrix, để cả bốn tọa độ của một sự kiện đều tính bằng mét. Đánh số chúng từ 0 tới 3:

$$
x^\mu = (x^0, x^1, x^2, x^3) = (ct, x, y, z) .
$$ {#eq:fvc-event}

Chỉ số $\mu$ được viết ở trên, và nó là một nhãn chứ không phải số mũ: $x^2$ là tọa độ $y$, không phải $x$ bình phương. Một chỉ số Hi Lạp như $\mu$ hay $\nu$ chạy qua 0, 1, 2 và 3. Một chỉ số Latinh như $i$ hay $j$ chạy qua các tọa độ không gian 1, 2 và 3, nên $x^i$ là vị trí $(x, y, z)$.

Cho một hệ quy chiếu $S'$ chuyển động với tốc độ $\beta c$ dọc theo trục $x$ của $S$. Dòng thời gian và dòng không gian của phép chuyển hệ tác dụng lên $x^0$ và $x^1$ qua ma trận $\Lambda(\beta)$, còn $y$ và $z$ không đổi. Dưới dạng một ma trận $4 \times 4$,

$$
\begin{pmatrix} x'^0 \\ x'^1 \\ x'^2 \\ x'^3 \end{pmatrix} = \begin{pmatrix} \gamma & -\beta\gamma & 0 & 0 \\ -\beta\gamma & \gamma & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} x^0 \\ x^1 \\ x^2 \\ x^3 \end{pmatrix} .
$$ {#eq:fvc-boost}

Gọi phần tử ở hàng $\mu$ và cột $\nu$ của ma trận là $\Lambda^\mu{}_\nu$, với chỉ số hàng ở trên và chỉ số cột ở dưới. Một hàng nhân với cột cho một tọa độ trong $S'$:

$$
x'^\mu = \sum_{\nu = 0}^{3} \Lambda^\mu{}_\nu\,x^\nu .
$$

Những tổng như thế xuất hiện khắp phần còn lại của thuyết tương đối, nên các nhà vật lí bỏ luôn dấu tổng. Một chỉ số xuất hiện hai lần trong một số hạng, một lần ở trên và một lần ở dưới, thì được lấy tổng từ 0 tới 3. Quy tắc này là quy ước lấy tổng, và với nó phép biến đổi được viết là

$$
x'^\mu = \Lambda^\mu{}_\nu\,x^\nu .
$$ {#eq:fvc-transform}

Chỉ số $\nu$ được lấy tổng, còn $\mu$ là chỉ số tự do. Một chỉ số tự do xuất hiện một lần ở mỗi vế, nên @eq:fvc-transform là bốn phương trình, mỗi phương trình ứng với một giá trị của $\mu$. Với $\mu = 0$, nó là $x'^0 = \Lambda^0{}_0 x^0 + \Lambda^0{}_1 x^1 = \gamma x^0 - \beta\gamma x^1$, vì hai số hạng còn lại bằng không. Đó là $ct' = \gamma(ct - \beta x)$, dòng thời gian của @eq:lrt-boost.

Phép chuyển hệ không phải là cách đổi hệ quy chiếu duy nhất. Hãy quay các trục không gian của $S$ quanh trục $z$ một góc, khi đó $x^1$ và $x^2$ trộn vào nhau như trên tấm bản đồ, còn $x^0$ và $x^3$ giữ nguyên. Ma trận của phép quay có số 1 ở vị trí của $x^0$ và $x^3$ trên đường chéo, và một khối $2 \times 2$ gồm các sin và cosin trộn $x^1$ với $x^2$. Các cách đổi giữa những hệ quy chiếu quán tính có chung gốc là các phép chuyển hệ, các phép quay trục và tích của hai loại ấy. Chúng là các phép biến đổi Lorentz, và mỗi phép có một ma trận $4 \times 4$ là $\Lambda^\mu{}_\nu$. Khi tính bằng số, chương này dùng phép chuyển hệ dọc theo $x$ của @eq:fvc-boost.

## Độ dịch chuyển

Tọa độ của một sự kiện phụ thuộc vào chỗ đặt gốc. Hai sự kiện có một độ dịch chuyển, đó là bốn hiệu $\Delta x^\mu$ của các tọa độ của chúng. Dời gốc đi thì cả hai sự kiện cùng được cộng thêm những số như nhau, nên $\Delta x^\mu$ không đổi. Ma trận là tuyến tính, nên các hiệu biến đổi giống như các tọa độ, như ở @eq:lrt-differences:

$$
\Delta x'^\mu = \Lambda^\mu{}_\nu\,\Delta x^\nu .
$$

Trên giản đồ, độ dịch chuyển là mũi tên đi từ sự kiện thứ nhất tới sự kiện thứ hai. Mũi tên chỉ vẽ một lần, và mỗi hệ quy chiếu đọc các thành phần của riêng mình trên nó. Trong $S$, các thành phần là các bước dọc theo các trục của $S$. Trong $S'$, chúng là các bước dọc theo các trục của $S'$, mà @sec:std-moving-axes đã vẽ thành những đường nghiêng với các vạch chia giãn ra (@fig:fvc-components).

::: figure fig:fvc-components {fig=r1-07-components width=1}
Độ dịch chuyển $A$ của con tàu ở @fig:fvc-opening, từ lúc khởi hành tới lúc tới nơi, trên giản đồ của Trái Đất tính bằng năm và năm ánh sáng. (a) $A$ là tổng của 4 năm ánh sáng dọc theo trục $x$ và 5 năm dọc theo trục $ct$, là các bước nét đứt. (b) Các trục của một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$, với vạch chia ở mỗi đơn vị của $S'$. Cùng mũi tên ấy là tổng của 3,25 đơn vị dọc theo trục $ct'$, lên tới dấu chấm, và 1,25 đơn vị dọc theo trục $x'$, là bước nét đứt.
:::

## Vectơ bốn chiều

Độ dịch chuyển là hình mẫu cho cả một lớp đại lượng.

::: definition def:fvc-four-vector (Vectơ bốn chiều)
Một **vectơ bốn chiều** $A$ có bốn thành phần $A^\mu$ trong mỗi hệ quy chiếu quán tính, các thành phần này đổi từ hệ quy chiếu này sang hệ quy chiếu khác theo cùng ma trận như độ dịch chuyển giữa hai sự kiện:

$$
A'^\mu = \Lambda^\mu{}_\nu\,A^\nu .
$$ {#eq:fvc-four-vector}
:::

$A^0$ là thành phần thời gian của $A$, còn $A^1$, $A^2$ và $A^3$ là các thành phần không gian của nó. Vectơ bốn chiều là một đối tượng duy nhất, giống như con đường trên tấm bản đồ. Chỉ các thành phần của nó mới thuộc về một hệ quy chiếu.

Ma trận là tuyến tính. Vậy tổng của hai vectơ bốn chiều là một vectơ bốn chiều, và tích của một vectơ bốn chiều với một số mà mọi hệ quy chiếu đều đồng ý cũng vậy. Nói chung, tích của một vectơ bốn chiều với một số thay đổi từ hệ quy chiếu này sang hệ quy chiếu khác không phải là một vectơ bốn chiều. Khoảng thời gian $\Delta t$ giữa hai sự kiện là một số như thế, và điều này quan trọng đối với vận tốc.

::: example ex:fvc-ship (Con tàu trong ba hệ quy chiếu)
*Bài toán.* Độ dịch chuyển của con tàu ở @fig:fvc-opening là $\Delta x^\mu = (5, 4, 0, 0)$ trong $S$, với $c\,\Delta t$ tính bằng năm và $\Delta x$ tính bằng năm ánh sáng. Tìm các thành phần của nó trong một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$, và trong hệ quy chiếu của con tàu, chuyển động với tốc độ $0{,}8c$. So sánh $c^2\Delta t^2 - \Delta x^2$ trong ba hệ quy chiếu.

*Lời giải.* Ở $0{,}6c$, $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$. Theo @eq:fvc-boost, thành phần thời gian là $\Delta x'^0 = 1{,}25 \times 5 - 0{,}75 \times 4 = 3{,}25$ năm. Thành phần không gian là $\Delta x'^1 = -0{,}75 \times 5 + 1{,}25 \times 4 = 1{,}25$ năm ánh sáng. Hai thành phần còn lại vẫn bằng không. Ở $0{,}8c$, $\gamma = 5/3$ và $\beta\gamma = 4/3$. Thành phần thời gian là $\tfrac{5}{3} \times 5 - \tfrac{4}{3} \times 4 = 3$ năm, còn thành phần không gian là $-\tfrac{4}{3} \times 5 + \tfrac{5}{3} \times 4 = 0$. Trong hệ quy chiếu của chính nó, con tàu ở yên một chỗ, và đồng hồ của nó chỉ 3 năm lúc tới nơi.

*Kiểm tra.* Trong $S$, $5^2 - 4^2 = 9$. Trong $S'$, $3{,}25^2 - 1{,}25^2 = 10{,}5625 - 1{,}5625 = 9$. Trong hệ quy chiếu của con tàu, $3^2 - 0^2 = 9$. Ba hệ quy chiếu đồng ý với nhau, đúng như @der:std-interval đòi hỏi.
:::

## Bốn số không làm thành một vectơ bốn chiều

Bốn số không trở thành một vectơ bốn chiều chỉ vì có người viết chúng thành một cột. Hãy thử các số trong phần dự đoán. Một vật chuyển động với tốc độ $0{,}8c$ dọc theo $x$, và bốn số là $(c, u_x, u_y, u_z) = (c, 0{,}8c, 0, 0)$. Áp dụng cho chúng phép chuyển hệ với tốc độ $0{,}6c$ của @eq:fvc-boost. Hai số cuối vẫn bằng không, còn hai số đầu trở thành

$$
\begin{pmatrix} 1.25 \times (1 - 0.6 \times 0.8) \\ 1.25 \times (0.8 - 0.6) \end{pmatrix} c = \begin{pmatrix} 0.65 \\ 0.25 \end{pmatrix} c .
$$

Trong $S'$, vật chuyển động với tốc độ $(0{,}8 - 0{,}6)/(1 - 0{,}48)\,c = 0{,}385c$, theo @eq:lrt-add-inverse. Nếu các số này làm thành một vectơ bốn chiều, phép chuyển hệ đã phải cho $(c, 0{,}385c)$. Nó lại cho $(0{,}65c, 0{,}25c)$, nên bốn số $(c, u_x, u_y, u_z)$ không phải là một vectơ bốn chiều. Thế nhưng $0{,}25/0{,}65 = 0{,}385$, nên tỉ số của hai thành phần là đúng, chỉ có một thừa số chung là sai. Vận tốc là độ dịch chuyển chia cho $\Delta t$, mà $\Delta t$ thay đổi từ hệ quy chiếu này sang hệ quy chiếu khác. @sec:fvc-four-velocity sẽ chia cho một khoảng thời gian mà mọi hệ quy chiếu đều đồng ý.

::: check chk:fvc-four-vectors
1. Viết ma trận $4 \times 4$ của phép chuyển hệ với tốc độ $0{,}8c$ dọc theo $x$, bằng các con số cụ thể.
2. Một sự kiện có $(ct, x, y, z) = (5, 3, 2, 0)$ mét trong $S$. Tìm tọa độ của nó trong một hệ quy chiếu chuyển động với tốc độ $0{,}6c$ dọc theo $x$.
3. Viết $x'^1 = \Lambda^1{}_\nu x^\nu$ thành tổng của bốn số hạng, cho phép chuyển hệ của @eq:fvc-boost.
4. Độ dịch chuyển giữa hai sự kiện, nhân với khoảng thời gian $\Delta t$ giữa chúng trong $S$, có phải là một vectơ bốn chiều không? Vì sao?
:::
