---
title: Định luật lan truyền độ bất định
source: content/F2-measurement-and-uncertainty/06-propagation/02-prp-law.md
source_hash: "322d45f8"
translator: agent
reviewed_by: ""
---

Một mô hình có nhiều đầu vào, $Y = f(X_1, \dots, X_N)$, có một sai số trong mỗi đầu vào. Mỗi đầu vào $X_i$ có một ước lượng $x_i$ và một sai số $\delta_i$ mà bạn không biết. Gần các ước lượng, một hàm trơn của nhiều biến nằm sát mặt phẳng tiếp xúc của nó (math3:N2, Chương 4), nên sai số của đầu ra gần với một tổng:
$$ f(x_1 + \delta_1, \dots, x_N + \delta_N) - f(x_1, \dots, x_N) \approx \sum_{i=1}^{N} c_i\, \delta_i , \qquad c_i = \frac{\partial f}{\partial X_i} \bigg|_{x_1, \dots, x_N} . $$ {#eq:prp-sensitivity}
Đạo hàm riêng $c_i$, lấy tại các ước lượng, là **hệ số độ nhạy** của đầu vào $X_i$. Nó cho biết đầu ra thay đổi bao nhiêu trên một đơn vị thay đổi của đầu vào đó, khi các đầu vào khác được giữ ở ước lượng của chúng. Nó có đơn vị: đơn vị của $Y$ chia cho đơn vị của $X_i$. Chương 5 đã tìm cùng con số này dưới dạng tỉ số của một bước của $y$ với một bước của $x_i$ (@eq:bdg-step). Đạo hàm là giới hạn của tỉ số đó khi bước nhỏ dần.

@fig:prp-surface vẽ mặt phẳng tiếp xúc cho hai đầu vào. Mặt cong của mô hình và mặt phẳng tiếp xúc của nó gặp nhau tại các ước lượng. Trên một mảnh nhỏ chúng nằm sát nhau, và quy tắc lan truyền đúng bên trong mảnh đó.

::: figure fig:prp-surface {fig=f2-06-surface width=1}
Một mô hình hai đầu vào và mặt phẳng tiếp xúc của nó, với $g = 4\pi^2 L/T^2$ gần $L = \qty{0.800}{m}$ và $T = \qty{1.794}{s}$. (a) Các đường mức của $g$ tính bằng m/s² trên một miền của $L$ và $T$ rộng hơn nhiều so với độ bất định của chúng. Các đường mức là những đường cong xòe ra. (b) Cùng bản đồ đó phóng to vào một mảnh $\pm 3$ độ bất định chuẩn quanh các ước lượng. Các đường mức của $g$, nét liền, và của mặt phẳng tiếp xúc của nó, nét đứt, là những đường thẳng, song song và trùng lên nhau.
:::

@fig:prp-slopes lấy hai lát cắt qua ước lượng, là hai lát xác định các hệ số độ nhạy. Một lát giữ $T$ và cho $L$ thay đổi; lát kia giữ $L$ và cho $T$ thay đổi. Độ dốc của mỗi lát tại ước lượng là $c_i$.

::: figure fig:prp-slopes {fig=f2-06-slopes width=1}
Các hệ số độ nhạy của $g = 4\pi^2 L/T^2$ dưới dạng độ dốc của hai lát cắt. (a) $g$ theo $L$ khi giữ $T = \qty{1.794}{s}$: một đường thẳng có độ dốc $c_L = \qty{12.27}{s^{-2}}$. (b) $g$ theo $T$ khi giữ $L = \qty{0.800}{m}$: một đường cong đi xuống với tiếp tuyến có độ dốc $c_T = \qty{-10.94}{m/s^3}$ tại ước lượng. Các dải $\pm u$ của mỗi đầu vào và các dải của $g$ mà chúng tạo ra được tô màu.
:::

## Phương sai của một tổng tuyến tính

Vế phải của @eq:prp-sensitivity là một tổng tuyến tính của các sai số. Phương sai của nó suy ra từ các quy tắc của Chương 3 cho một tổng (@sec:rep-standard-error và math3:P1, Chương 4). Với các hằng số $c_i$ và các sai số $\delta_i$,
$$ \operatorname{Var}\Bigl( \sum_i c_i \delta_i \Bigr) = \sum_i c_i^2 \operatorname{Var}(\delta_i) + 2 \sum_{i<j} c_i c_j \operatorname{Cov}(\delta_i, \delta_j) . $$ {#eq:prp-var-linear}
Một hằng số ra khỏi phương sai dưới dạng bình phương, vì thế dấu không quan trọng trong tổng thứ nhất. Tổng thứ hai chứa các hiệp phương sai, mỗi cặp đầu vào một hiệp phương sai. Nếu sai số của các đầu vào độc lập, mọi hiệp phương sai bằng không và tổng thứ hai biến mất.

## Định luật

Lấy độ lệch chuẩn của mỗi sai số làm độ bất định chuẩn của đầu vào tương ứng, $u(x_i)$. Khi đó @eq:prp-var-linear cho các đầu vào độc lập cho
$$ u_\mathrm{c}^2(y) = \sum_{i=1}^{N} c_i^2\, u^2(x_i) . $$ {#eq:prp-law}
Đây là **định luật lan truyền độ bất định** cho các đầu vào độc lập [@jcgm2008gum]. Mỗi số hạng là bình phương của một thành phần độ bất định $u_i(y) = \lvert c_i \rvert u(x_i)$. Vậy @eq:prp-law chính là căn bậc hai của tổng các bình phương của Chương 5 (@eq:bdg-rss), với mỗi thành phần được tìm từ một đạo hàm.

Định luật đúng với các điều kiện đã nêu, và mỗi điều kiện là một phần của định luật:

- *Mô hình gần tuyến tính trên các độ bất định.* Với mỗi đầu vào, độ dốc thay đổi ít trên vài $u(x_i)$, như trong @sec:prp-one-input. Một bước $\pm u(x_i)$ làm $y$ thay đổi $\pm \lvert c_i \rvert u(x_i)$ với sai khác vài phần trăm là một dấu hiệu tốt.
- *Các đầu vào độc lập.* Sai số của chúng có hiệp phương sai bằng không. Các đầu vào có chung một nguyên nhân thì tương quan, như một thước dây cho hai chiều dài hay một nhiệt kế cho hai hiệu chính. Với chúng, @eq:prp-var-linear giữ lại tổng thứ hai, và Chương 7 xử lí nó.
- *Các hệ số được lấy tại các ước lượng.* $c_i$ là một con số, độ dốc tại $x_1, \dots, x_N$, không phải một công thức để tính tại một điểm khác.

Định luật không cần các sai số có phân bố chuẩn. Nó chỉ cần phương sai của chúng. Thứ nó cho là một độ bất định chuẩn, không phải một khoảng với một xác suất đã nêu. Chương 13 biến cái này thành cái kia.

::: example ex:prp-pendulum (Độ bất định của g từ một con lắc)
Một con lắc có chiều dài $L = \qty{0.800}{m}$ với $u(L) = \qty{0.002}{m}$ và chu kì $T = \qty{1.794}{s}$ với $u(T) = \qty{0.002}{s}$. Hai đại lượng được đo bằng hai dụng cụ khác nhau, nên sai số của chúng độc lập. Tìm $g = 4\pi^2 L/T^2$ và $u_\mathrm{c}(g)$, cùng tỉ phần của mỗi đầu vào.

*Ước lượng.* Chiều dài biết tới 0,25 phần trăm và chu kì tới 0,11 phần trăm. $T$ đi vào dưới dạng bình phương, nên nó cho khoảng 0,22 phần trăm của $g$. Tổng hợp lại, khoảng $\sqrt{0{,}25^2 + 0{,}22^2} = 0{,}33$ phần trăm của 9,8 m/s², gần 0,033 m/s².

*Giải.* $g = 4\pi^2 \times 0{,}800 / 1{,}794^2 = \qty{9.81307}{m/s^2}$. Các hệ số độ nhạy tại các ước lượng là
$$ c_L = \frac{4\pi^2}{T^2} = \qty{12.2663}{s^{-2}} , \qquad c_T = -\frac{8\pi^2 L}{T^3} = \qty{-10.9399}{m/s^3} . $$
Các thành phần là $u_L(g) = 12{,}2663 \times 0{,}002 = \qty{0.024533}{m/s^2}$ và $u_T(g) = 10{,}9399 \times 0{,}002 = \qty{0.021880}{m/s^2}$. Theo @eq:prp-law,
$$ u_\mathrm{c}(g) = \sqrt{0.0245327^2 + 0.0218798^2}\ \mathrm{m/s^2} = \qty{0.032872}{m/s^2} . $$
Vậy $g = \qty{9.813}{m/s^2}$ với $u_\mathrm{c}(g) = \qty{0.033}{m/s^2}$. Chiều dài chiếm 55,7 phần trăm của $u_\mathrm{c}^2$, và chu kì 44,3 phần trăm.

*Kiểm tra.* Thay đổi mỗi đầu vào thêm $+u$, như Chương 5 đã làm. Một bước của $L$ làm $g$ thay đổi $+\qty{0.024533}{m/s^2}$, bằng $c_L u(L)$, vì $g$ tuyến tính theo $L$. Một bước của $T$ làm $g$ thay đổi $-\qty{0.021843}{m/s^2}$, sai khác $c_T u(T)$ không quá 0,2 phần trăm. Mô hình thẳng trên cả hai dải. @fig:prp-pendulum-g vẽ các thành phần.
:::

::: figure fig:prp-pendulum-g {fig=f2-06-pendulum-g width=1 interactive=contributions}
Bảng tổng hợp của $g$ trong @ex:prp-pendulum. (a) Hai thành phần dưới dạng các cột, tính bằng m/s²: chiều dài, 0,0245, và chu kì, 0,0219, với độ bất định chuẩn tổng hợp 0,0329 bên dưới. (b) Cùng các số đó dưới dạng các cạnh của một tam giác vuông: hai thành phần là hai cạnh góc vuông và $u_\mathrm{c}(g)$ là cạnh huyền. Các hình vuông dựng trên hai cạnh góc vuông bằng 55,7 và 44,3 phần trăm hình vuông dựng trên cạnh huyền, hình vuông được ghi 100 phần trăm.
:::

Dấu của $c_T$ là âm: một chu kì dài hơn nghĩa là một $g$ nhỏ hơn. Trong @eq:prp-law dấu bị bình phương làm mất đi. Nó quay lại khi hai đầu vào tương quan, vì số hạng hiệp phương sai của @eq:prp-var-linear mang $c_i c_j$ cùng với dấu của nó. Chương 7 dùng dấu đó để làm cho một số tương quan có lợi.

::: check chk:prp-law
1. Tìm các hệ số độ nhạy của $v = s/t$ với $s = \qty{2.00}{m}$ và $t = \qty{0.80}{s}$, cùng đơn vị của chúng.
2. Hai đầu vào có $c_1 u(x_1) = 0{,}30$ và $c_2 u(x_2) = -0{,}40$, theo đơn vị của $y$. Tìm $u_\mathrm{c}(y)$ với các đầu vào độc lập.
3. Điều kiện nào của định luật không thỏa mãn với hai chiều dài của một cái bàn đo bằng một thước dây có thang đo lệch một thừa số chưa biết?
:::
