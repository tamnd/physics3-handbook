---
title: Phép biến đổi dưới dạng ma trận
source: content/R1-special-relativity/04-the-lorentz-transformation/03-lrt-matrix.md
source_hash: "6cc1f9ff"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính là một ma trận, và đại số ma trận làm được phần lớn công việc mà hai mục trước đã làm bằng tay. Phép biến đổi ngược của một phép chuyển hệ, tích của hai phép chuyển hệ và ánh sáng mà một phép chuyển hệ giữ nguyên đều trở thành những phép tính ngắn. Ma trận còn cho thấy một sự đối xứng giữa thời gian và không gian mà bốn dòng của @eq:lrt-boost che khuất.

## Thời gian tính bằng mét

Hai tọa độ $x$ và $t$ có đơn vị khác nhau. Hãy đo thời gian bằng quãng đường ánh sáng đi được trong khoảng thời gian ấy, $ct$, khi đó cả hai tọa độ đều tính bằng mét. Với $\beta = v/c$, dòng thời gian của @eq:lrt-boost trở thành $ct' = \gamma(ct - \beta x)$, còn dòng không gian trở thành $x' = \gamma(x - \beta ct)$. Dưới dạng ma trận,

$$
\begin{pmatrix} ct' \\ x' \end{pmatrix} = \Lambda(\beta) \begin{pmatrix} ct \\ x \end{pmatrix} , \qquad \Lambda(\beta) = \begin{pmatrix} \gamma & -\beta\gamma \\ -\beta\gamma & \gamma \end{pmatrix} .
$$ {#eq:lrt-matrix}

Hai tọa độ $y$ và $z$ không đổi. Vậy ma trận đầy đủ tác dụng lên $(ct, x, y, z)$ có $\Lambda(\beta)$ ở góc trên bên trái, hai số 1 ở phần còn lại của đường chéo và các số không ở mọi chỗ khác. Chương 7 dùng dạng ấy. Ở đây khối $2 \times 2$ là đủ.

$\Lambda(\beta)$ là ma trận đối xứng. Thời gian $ct$ góp vào $x'$ với cùng trọng số $-\beta\gamma$ như vị trí $x$ góp vào $ct'$. Quy tắc Galilei không có sự đối xứng ấy: thời gian góp vào vị trí, như trong $x' = x - vt$, nhưng vị trí không bao giờ góp vào thời gian. Khi $\beta$ nhỏ, phần tử $\beta\gamma$ gần bằng $\beta$, còn $\gamma$ gần bằng 1 (@fig:lrt-beta-gamma). Khi $\beta$ tiến tới 1, cả hai tăng không giới hạn. Bình phương của chúng luôn hơn kém nhau đúng 1, vì $\gamma^2 - \beta^2\gamma^2 = \gamma^2(1 - \beta^2) = 1$.

::: figure fig:lrt-beta-gamma {fig=r1-04-beta-gamma width=1}
Hai phần tử của ma trận một phép chuyển hệ. (a) $\gamma$ và $\beta\gamma$ theo $\beta$. Khi $\beta$ nhỏ, $\gamma$ còn gần 1 và $\beta\gamma$ bám theo đường thẳng $\beta$. Gần $\beta = 1$, cả hai tăng không giới hạn. Các chấm đánh dấu $\beta = 0{,}6$, nơi $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$. (b) Mỗi phép chuyển hệ là một điểm $(\beta\gamma, \gamma)$ trên đường cong $\gamma^2 - (\beta\gamma)^2 = 1$. Các chấm ứng với $\beta = 0$; 0,6; 0,8 và 0,9.
:::

::: example ex:lrt-matrix-flash (Chớp sáng tính bằng ma trận)
*Bài toán.* Hãy giải lại @ex:lrt-flash bằng ma trận. Chớp sáng có $x = \qty{1200}{m}$ và $t = \qty{10.0}{\micro s}$ trong hệ quy chiếu của Trái Đất, và tên lửa chuyển động với tốc độ $0{,}6c$.

*Lời giải.* Tính bằng mét, $ct = 299{,}79 \times 10{,}0 = \qty{2997.9}{m}$. Khi $\beta = 0{,}6$, $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$. Vậy

$$
\begin{pmatrix} ct' \\ x' \end{pmatrix} = \begin{pmatrix} 1.25 & -0.75 \\ -0.75 & 1.25 \end{pmatrix} \begin{pmatrix} 2997.9 \\ 1200 \end{pmatrix} = \begin{pmatrix} 3747.4 - 900 \\ -2248.4 + 1500 \end{pmatrix} = \begin{pmatrix} 2847.4 \\ -748.4 \end{pmatrix} \mathrm{m} .
$$

Khi đó $t' = 2847{,}4/299{,}79 = \qty{9.50}{\micro s}$ và $x' = \qty{-748}{m}$.

*Kiểm tra.* Đây là các con số của @ex:lrt-flash. Ma trận chứa đúng những phép tính ấy, chỉ gọn gàng hơn.
:::

## Định thức và ánh sáng

Định thức của một phép chuyển hệ là

$$
\det \Lambda(\beta) = \gamma^2 - \beta^2\gamma^2 = 1 .
$$ {#eq:lrt-det}

Theo math3:A1, định thức là hệ số mà một ánh xạ tuyến tính nhân vào diện tích. Vậy một phép chuyển hệ làm đổi hình dạng của một miền các sự kiện trong mặt phẳng $ct$ và $x$, nhưng không làm đổi diện tích của nó.

Các tia sáng cho thấy hình dạng thay đổi ra sao. Một chớp sáng từ gốc phát ánh sáng về phía trước theo $x = ct$ và về phía sau theo $x = -ct$. Hãy cho ma trận tác dụng lên một sự kiện trên mỗi tia:

$$
\Lambda(\beta) \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \gamma\,(1 - \beta) \begin{pmatrix} 1 \\ 1 \end{pmatrix} , \qquad \Lambda(\beta) \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \gamma\,(1 + \beta) \begin{pmatrix} 1 \\ -1 \end{pmatrix} .
$$ {#eq:lrt-light-rays}

Mỗi sự kiện trên một tia sáng rơi lại đúng trên tia ấy, như @sec:lrt-derivation đã đòi hỏi. Chỉ khoảng cách của nó tới gốc là thay đổi. Khi $\beta = 0{,}6$, hai hệ số bằng $1{,}25 \times 0{,}4 = 0{,}5$ và $1{,}25 \times 1{,}6 = 2$. Tia đi tới co lại một nửa, còn tia đi lùi giãn ra gấp đôi (@fig:lrt-light-rays). Tích của chúng bằng 1, đúng bằng định thức. Chương 10 sẽ gặp lại hệ số $\gamma(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)}$ dưới tên hệ số Doppler của ánh sáng.

::: figure fig:lrt-light-rays {fig=r1-04-light-rays width=1}
Một phép chuyển hệ $0{,}6c$ tác dụng lên các sự kiện trong mặt phẳng $ct$ và $x$. (a) Gốc tọa độ, một sự kiện trên mỗi tia sáng, và hình vuông mà chúng căng nên. (b) Cũng các sự kiện ấy trong hệ quy chiếu chuyển động. Sự kiện trên tia đi tới $x = ct$ chỉ còn cách gốc một nửa, còn sự kiện trên tia đi lùi $x = -ct$ thì xa gấp đôi. Hình vuông trở thành một hình chữ nhật dài và hẹp nằm dọc theo các tia sáng, với cùng diện tích.
:::

## Phép biến đổi ngược

Quy tắc đi ngược từ $S'$ về $S$ phải hoàn tác phép chuyển hệ. Hãy nhân $\Lambda(\beta)$ với $\Lambda(-\beta)$:

$$
\begin{pmatrix} \gamma & -\beta\gamma \\ -\beta\gamma & \gamma \end{pmatrix} \begin{pmatrix} \gamma & \beta\gamma \\ \beta\gamma & \gamma \end{pmatrix} = \begin{pmatrix} \gamma^2 - \beta^2\gamma^2 & \beta\gamma^2 - \beta\gamma^2 \\ -\beta\gamma^2 + \beta\gamma^2 & \gamma^2 - \beta^2\gamma^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} .
$$

Vậy nghịch đảo của $\Lambda(\beta)$ là $\Lambda(-\beta)$, phép chuyển hệ với tốc độ ngược chiều. Viết ra đầy đủ, đó chính là @eq:lrt-inverse. Quy tắc tìm nghịch đảo của một ma trận $2 \times 2$ trong math3:A1 cho ngay kết quả ấy. Đổi chỗ hai phần tử trên đường chéo, đổi dấu hai phần tử còn lại, rồi chia cho định thức, ở đây bằng 1. Phép biến đổi ngược có cùng dạng với phép chuyển hệ, đúng như nguyên lí tương đối đòi hỏi. Một phép biến đổi có nghịch đảo mang dạng khác sẽ làm một trong hai hệ quy chiếu trở nên đặc biệt.

## Hai phép chuyển hệ cho một phép chuyển hệ

Cho $S'$ chuyển động với vận tốc $\beta_1 c$ dọc theo $S$, và cho $S''$ chuyển động với vận tốc $\beta_2 c$ dọc theo $S'$, cùng chiều. Tọa độ trong $S''$ suy ra từ tọa độ trong $S$ qua hai phép chuyển hệ nối tiếp nhau, nên ma trận đi từ $S$ sang $S''$ là tích $\Lambda(\beta_2)\Lambda(\beta_1)$.

::: derivation der:lrt-two-boosts (Tích của hai phép chuyển hệ)
Nhân hai ma trận theo quy tắc hàng nhân cột:

$$
\begin{pmatrix} \gamma_2 & -\beta_2\gamma_2 \\ -\beta_2\gamma_2 & \gamma_2 \end{pmatrix} \begin{pmatrix} \gamma_1 & -\beta_1\gamma_1 \\ -\beta_1\gamma_1 & \gamma_1 \end{pmatrix} = \gamma_1\gamma_2 \begin{pmatrix} 1 + \beta_1\beta_2 & -(\beta_1 + \beta_2) \\ -(\beta_1 + \beta_2) & 1 + \beta_1\beta_2 \end{pmatrix} .
$$

Tích là một ma trận đối xứng với hai phần tử trên đường chéo bằng nhau, giống một phép chuyển hệ. Định thức của nó là tích hai định thức, tức bằng 1. Vậy nó là một phép chuyển hệ $\Lambda(\beta)$, với

$$
\gamma = \gamma_1\gamma_2\,(1 + \beta_1\beta_2) , \qquad \beta\gamma = \gamma_1\gamma_2\,(\beta_1 + \beta_2) .
$$

Chia phương trình thứ hai cho phương trình thứ nhất:

$$
\beta = \frac{\beta_1 + \beta_2}{1 + \beta_1\beta_2} .
$$ {#eq:lrt-two-boosts}
:::

Công thức đối xứng theo $\beta_1$ và $\beta_2$, nên hai phép chuyển hệ dọc theo một đường thẳng cho cùng một kết quả dù thực hiện theo thứ tự nào. Với các tốc độ nhỏ, mẫu số gần bằng 1 và $\beta$ gần bằng $\beta_1 + \beta_2$, tức tổng Galilei. Với các tốc độ lớn, mẫu số kìm tổng lại.

::: example ex:lrt-two-halves (Hai phép chuyển hệ với nửa tốc độ ánh sáng)
*Bài toán.* Một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}5c$ dọc theo $S$, và $S''$ chuyển động với tốc độ $0{,}5c$ dọc theo $S'$. Đối với $S$, hệ $S''$ chuyển động nhanh đến đâu?

*Lời giải.* Theo @eq:lrt-two-boosts, $\beta = (0{,}5 + 0{,}5)/(1 + 0{,}25) = 0{,}8$. Vậy $S''$ chuyển động với tốc độ $0{,}8c$, chứ không phải $c$ (@fig:lrt-two-boosts).

*Kiểm tra.* Ở tốc độ $0{,}5c$, $\gamma_1 = \gamma_2 = 1{,}1547$. Công thức tích cho $\gamma = 1{,}1547^2 \times 1{,}25 = 1{,}667$, còn @eq:pst-gamma cho $1/\sqrt{1 - 0{,}64} = 1/0{,}6 = 1{,}667$ ở tốc độ $0{,}8c$. Hai kết quả khớp nhau.
:::

::: figure fig:lrt-two-boosts {fig=r1-04-two-boosts width=1}
Hai phép chuyển hệ $0{,}5c$ nối tiếp nhau. Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}5c$ dọc theo $S$, và $S''$ chuyển động với tốc độ $0{,}5c$ dọc theo $S'$. Tích của hai ma trận là phép chuyển hệ $0{,}8c$, nên $S''$ chuyển động với tốc độ $0{,}8c$ dọc theo $S$. Quy tắc Galilei sẽ cho $1{,}0c$.
:::

Tàu thăm dò của @fig:lrt-opening đứng yên trong một hệ quy chiếu cách Trái Đất hai phép chuyển hệ $0{,}6c$. Theo @eq:lrt-two-boosts, đối với Trái Đất nó chuyển động với tốc độ $1{,}2/1{,}36 = 0{,}88c$, nhỏ hơn $c$. Mục thứ tư của chương suy ra cùng quy tắc ấy cho một vật có vận tốc bất kì, mà không cần gắn hệ quy chiếu nào vào vật.

::: check chk:lrt-matrix
1. Viết $\Lambda(0{,}8)$ bằng phân số, rồi tìm định thức của nó.
2. Cho $\Lambda(0{,}8)$ tác dụng lên các cột $(1, 1)$ và $(1, -1)$.
3. Gộp hai phép chuyển hệ $0{,}6c$ thành một. Tìm $\beta$ và $\gamma$ của nó.
4. Vì sao, trước mọi phép tính, $\Lambda(\beta)\Lambda(-\beta)$ phải là ma trận đơn vị?
:::
