---
title: Tích và lũy thừa
source: content/F2-measurement-and-uncertainty/06-propagation/03-prp-products.md
source_hash: "8aa1f220"
translator: agent
reviewed_by: ""
---

Nhiều mô hình trong vật lí là tích của các lũy thừa: $g = 4\pi^2 L T^{-2}$, một thể tích $\pi D^3/6$, một khối lượng riêng $m/V$. Với chúng, định luật lan truyền có một dạng đơn giản theo các đại lượng tương đối. **Độ bất định chuẩn tương đối** của một ước lượng $x \neq 0$ là độ bất định chuẩn của nó chia cho độ lớn của ước lượng,
$$ u_\mathrm{r}(x) = \frac{u(x)}{\lvert x \rvert} . $$
TCVN 6165:2009 gọi nó là *độ không đảm bảo đo chuẩn tương đối*. Nó không có đơn vị, và thường được cho theo phần trăm hoặc theo phần triệu [@jcgm2012vim]. Nó không xác định với một ước lượng bằng không.

## Quy tắc cho tích và lũy thừa

Xét một mô hình $Y = c X_1^{p_1} X_2^{p_2} \cdots X_N^{p_N}$, trong đó $c$ và các số mũ $p_i$ là những số chính xác. Hệ số độ nhạy của $X_i$ là
$$ c_i = \frac{\partial f}{\partial X_i} = p_i \frac{c X_1^{p_1} \cdots X_N^{p_N}}{X_i} = p_i \frac{y}{x_i} , $$
lấy tại các ước lượng. Thay nó vào @eq:prp-law và chia hai vế cho $y^2$. Mỗi số hạng trở thành $p_i^2 u^2(x_i)/x_i^2$, nên
$$ u_\mathrm{r}^2(y) = \sum_{i=1}^{N} p_i^2\, u_\mathrm{r}^2(x_i) . $$ {#eq:prp-power}
Các độ bất định tương đối cộng theo cầu phương, mỗi độ bất định nhân với số mũ của nó. Bình phương làm một độ bất định tương đối tăng gấp đôi, căn bậc hai làm nó giảm một nửa. Một thương cộng nó như thể đó là một tích, vì $p = -1$ có $p^2 = 1$. Hằng số $c$ biến mất. Quy tắc này chính là định luật của @sec:prp-law, nên các điều kiện của nó cũng vậy: các đầu vào độc lập, và một mô hình gần tuyến tính trên các độ bất định. Với một lũy thừa, điều này nghĩa là $\lvert p_i \rvert u_\mathrm{r}(x_i)$ nhỏ so với một. Mọi ước lượng cũng phải khác không.

@eq:prp-power còn có một cách đọc thứ hai. Lôgarit của mô hình là một tổng, $\ln y = \ln c + \sum_i p_i \ln x_i$. Một sai số nhỏ của $x_i$ làm $\ln x_i$ thay đổi khoảng $\delta_i/x_i$, tức sai số tương đối của nó. Vì vậy trên một đồ thị log-log, mỗi lũy thừa là một đường thẳng có độ dốc $p_i$. @fig:prp-power-rule vẽ ba đường như thế.

::: figure fig:prp-power-rule {fig=f2-06-power-rule width=1 interactive=power-rule}
Quy tắc lũy thừa dưới dạng một độ dốc trên các trục log-log. (a) $y = x^p$ với $p = 1/2$, 1 và 2 từ $x = 0{,}5$ đến 2, cả hai trục theo thang lôgarit. Mỗi đường là một đường thẳng có độ dốc $p$. Một dải $\pm 5$ phần trăm quanh $x = 1$ trở thành một dải $\pm 2{,}5$, $\pm 5$ và $\pm 10$ phần trăm của $y$. (b) Độ bất định tương đối của $x^p$ theo $p$ từ $-3$ đến 3 với $u_\mathrm{r}(x) = 1$ phần trăm: một chữ V gồm các đường thẳng với giá trị $\lvert p \rvert$ phần trăm.
:::

## Con lắc theo các đại lượng tương đối

Với $g = 4\pi^2 L T^{-2}$, các số mũ là 1 cho $L$ và $-2$ cho $T$. Với các số của @ex:prp-pendulum, $u_\mathrm{r}(L) = 0{,}002/0{,}800 = 0{,}250$ phần trăm và $u_\mathrm{r}(T) = 0{,}002/1{,}794 = 0{,}1115$ phần trăm. Theo @eq:prp-power,
$$ u_\mathrm{r}(g) = \sqrt{(0.250\ \%)^2 + (2 \times 0.1115\ \%)^2} = \sqrt{(0.250\ \%)^2 + (0.2230\ \%)^2} = 0.3350\ \% . $$
Nhân với $g = \qty{9.81307}{m/s^2}$, ta được $u_\mathrm{c}(g) = \qty{0.032872}{m/s^2}$, giống @ex:prp-pendulum tới từng chữ số. Điều đó là tất yếu, vì quy tắc chính là định luật viết lại. Thừa số 2 trên $T$ là lí do một chu kì biết tới 0,11 phần trăm đóng góp gần bằng một chiều dài biết tới 0,25 phần trăm. Câu trả lời cho câu hỏi thứ ba của phần Dự đoán là chiều dài, nhưng với một khoảng cách nhỏ.

::: example ex:prp-sphere (Thể tích của một viên bi ổ trục)
Một viên bi thép có đường kính $D = \qty{25.40}{mm}$, đo bằng một panme với $u(D) = \qty{0.02}{mm}$. Tìm thể tích $V = \pi D^3/6$ của nó và $u(V)$.

*Ước lượng.* Đường kính biết tới khoảng 0,08 phần trăm. Lũy thừa bậc ba nhân nó lên ba lần, thành khoảng 0,24 phần trăm của một thể tích gần $0{,}52 \times 25^3$, khoảng 8000 mm³. Vậy $u(V)$ gần 20 mm³.

*Giải.* $V = \pi \times 25{,}40^3/6\ \mathrm{mm^3} = \qty{8580.247}{mm^3}$. Độ bất định tương đối của đường kính là $u_\mathrm{r}(D) = 0{,}02/25{,}40 = 0{,}07874$ phần trăm. Số mũ là 3 và $\pi/6$ là chính xác, nên theo @eq:prp-power,
$$ u_\mathrm{r}(V) = 3 \times 0.07874\ \% = 0.2362\ \% , \qquad u(V) = 3 \times \frac{0.02}{25.40} \times \qty{8580.247}{mm^3} = \qty{20.268}{mm^3} . $$
Vậy $V = \qty{8580}{mm^3}$ với $u(V) = \qty{20}{mm^3}$.

*Kiểm tra.* Một bước $+u(D)$ cho một thể tích lớn hơn $\qty{20.284}{mm^3}$, và một bước $-u(D)$ cho một thể tích nhỏ hơn $\qty{20.252}{mm^3}$. Trung bình của chúng là 20,268 mm³, giá trị của quy tắc, và chúng khác nhau 0,16 phần trăm. @fig:prp-sphere cho thấy vì sao một lớp vỏ mỏng chiếm $3\,\delta/D$ của thể tích.
:::

::: figure fig:prp-sphere {fig=f2-06-sphere width=0.9}
Vì sao thể tích của một viên bi có độ bất định tương đối gấp ba lần độ bất định tương đối của đường kính (@ex:prp-sphere). (a) Một viên bi đường kính $D$ bên trong một lớp vỏ dày $\delta/2$, không theo tỉ lệ: một đường kính lớn hơn $\delta$. Thể tích của lớp vỏ bằng diện tích $\pi D^2$ của nó nhân với độ dày, $\pi D^2 \delta/2$, tức $3\delta/D$ của thể tích. (b) Các độ bất định tương đối của $D$, 0,079 phần trăm, và của $V$, 0,236 phần trăm, dưới dạng các cột.
:::

Hãy lưu ý điều mà @eq:prp-power không nói. Nó không cộng các độ bất định tương đối bằng tổng thông thường, $\lvert p_1 \rvert u_\mathrm{r}(x_1) + \lvert p_2 \rvert u_\mathrm{r}(x_2)$. Tổng đó, 0,473 phần trăm với con lắc, là một cận trên của sai số tương đối nếu mỗi sai số không lớn hơn độ bất định của nó. Nó không phải là một độ bất định chuẩn, và ở đây nó phóng đại $u_\mathrm{r}(g)$ thêm 41 phần trăm. Quy tắc cũng không đúng cho một tổng: độ bất định tương đối của $a + b$ không tìm được từ độ bất định tương đối của $a$ và $b$ theo @eq:prp-power. Với một tổng, hãy quay lại @eq:prp-law, với mọi $c_i = 1$.

::: check chk:prp-products
1. Một hình trụ có $V = \pi r^2 h$, với $r$ biết tới 0,5 phần trăm và $h$ tới 0,3 phần trăm, một cách độc lập. Tìm $u_\mathrm{r}(V)$.
2. Một khối lượng riêng là $\rho = m/V$, với $u_\mathrm{r}(m) = 0{,}1$ phần trăm và $u_\mathrm{r}(V) = 0{,}4$ phần trăm. Tìm $u_\mathrm{r}(\rho)$.
3. Vì sao @eq:prp-power không thể cho $u_\mathrm{r}$ của một chiều dài đo được bằng không?
:::
