---
title: Quay các trục
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/02-tns-rotations.md
source_hash: "9e45ccd5"
translator: agent
reviewed_by: ""
---

Một cơn gió \qty{10.0}{m/s} thổi từ hướng bắc qua một sân bay. Với đài khí tượng, đó là một vectơ, $(0; -10{,}0)$ tính bằng mét trên giây, với trục $x$ hướng đông và trục $y$ hướng bắc. Với một phi công hạ cánh xuống đường băng chạy theo hướng $30^\circ$ lệch đông so với hướng bắc, nó gồm một thành phần gió ngược và một thành phần gió ngang, và chính gió ngang quyết định việc hạ cánh có an toàn hay không. Cơn gió vẫn là một, chỉ có hệ trục là khác. Mục này tìm xem các thành phần của một vectơ thay đổi thế nào khi các trục quay. Sau đó nó tìm quy tắc cho một bảng nối hai vectơ, và chính quy tắc ấy làm cho một bảng trở thành một tenxơ.

## Các thành phần trong hệ trục đã quay

Gọi $\hat{\mathbf{e}}_1$, $\hat{\mathbf{e}}_2$, $\hat{\mathbf{e}}_3$ là các vectơ đơn vị của một hệ trục, và $\hat{\mathbf{e}}'_1$, $\hat{\mathbf{e}}'_2$, $\hat{\mathbf{e}}'_3$ là các vectơ đơn vị của một hệ trục quay đi từ hệ ấy, cùng gốc (@fig:tns-axes). Một vectơ có các thành phần $v_j = \mathbf{v}\cdot\hat{\mathbf{e}}_j$ trong hệ thứ nhất và $v'_i = \mathbf{v}\cdot\hat{\mathbf{e}}'_i$ trong hệ thứ hai. Viết $\mathbf{v} = v_j\hat{\mathbf{e}}_j$ rồi nhân vô hướng với $\hat{\mathbf{e}}'_i$:
$$ v'_i = R_{ij}\,v_j , \qquad R_{ij} = \hat{\mathbf{e}}'_i\cdot\hat{\mathbf{e}}_j . $$ {#eq:tns-vector-rule}
Phần tử $R_{ij}$ là côsin của góc giữa trục mới $i$ và trục cũ $j$, và hàng $i$ của $\mathsf{R}$ chứa các thành phần cũ của $\hat{\mathbf{e}}'_i$. Các vectơ đơn vị mới có độ dài 1 và vuông góc với nhau, nên các hàng của $\mathsf{R}$ cũng vậy:
$$ R_{ik}\,R_{jk} = \delta_{ij} , \qquad \mathsf{R}\,\mathsf{R}^\mathsf{T} = \mathsf{R}^\mathsf{T}\mathsf{R} = 1 . $$ {#eq:tns-orthogonal}
Một ma trận như thế gọi là ma trận trực giao. Nghịch đảo của nó là ma trận chuyển vị, nên các thành phần cũ được lấy lại bằng $v_j = R_{ij}v'_i$. Độ dài không đổi: $v'_iv'_i = R_{ij}R_{ik}v_jv_k = \delta_{jk}v_jv_k = v_jv_j$. Với hệ trục trong mặt phẳng quay một góc $\phi$ ngược chiều kim đồng hồ,
$$ \mathsf{R} = \begin{pmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{pmatrix} . $$ {#eq:tns-turn-plane}
Đây là chuyển vị của ma trận ở F3, Chương 10, dùng để quay một vectơ một góc $\phi$. Quay các trục theo một chiều thì, nhìn từ các trục, giống như quay vectơ theo chiều ngược lại. Trong không gian, phép quay các trục quanh $x_3$ có khối này ở hai hàng và hai cột đầu, số 1 ở góc, và các số 0 ở những chỗ còn lại.

::: figure fig:tns-axes {fig=f4-12-axes width=1 interactive=tns-turn}
Một cơn gió và hai hệ trục. (a) Cơn gió \qty{10.0}{m/s} từ hướng bắc, với các trục hướng đông và hướng bắc. Các thành phần của nó là $0$ và $-10{,}0$ tính bằng mét trên giây. (b) Cũng cơn gió ấy với các trục của một đường băng chạy theo hướng $30^\circ$ lệch đông so với hướng bắc, tức là quay $\phi = 60^\circ$ so với hướng đông. Các thành phần của nó, là các hình chiếu nét đứt, bằng $-8{,}66$ dọc đường băng và $-5{,}00$ ngang đường băng. Trong hình động, hãy quay các trục: các thành phần thay đổi, còn độ dài của cơn gió và vết của bảng $\rho v_iv_j$ giữ nguyên.
:::

::: example ex:tns-runway (Gió ngang)
Một máy bay nhỏ hạ cánh xuống đường băng chạy theo hướng $30^\circ$ lệch đông so với hướng bắc. Gió thổi từ hướng bắc với tốc độ \qty{10.0}{m/s}. Sổ tay của máy bay cho phép gió ngang tới \qty{7}{m/s}. Tìm gió ngược và gió ngang. Việc hạ cánh có nằm trong giới hạn không?

*Ước lượng.* Gió lệch $30^\circ$ so với đường băng. Phần lớn của nó, $\cos 30^\circ$ hay khoảng \qty{9}{m/s}, nằm dọc đường băng, còn phần ngang đường băng là $\sin 30^\circ$, một nửa cơn gió, tức \qty{5}{m/s}.

*Lời giải.* Với $x_1$ hướng đông và $x_2$ hướng bắc, gió là $\mathbf{v} = (0; -10{,}0)$ tính bằng mét trên giây. Đường băng chạy theo hướng $30^\circ$ lệch đông so với hướng bắc, tức là $60^\circ$ ngược chiều kim đồng hồ tính từ hướng đông, nên $\hat{\mathbf{e}}'_1 = (\cos 60^\circ, \sin 60^\circ)$ chỉ dọc theo nó và $\hat{\mathbf{e}}'_2 = (-\sin 60^\circ, \cos 60^\circ)$ chỉ sang bên trái nó. Theo @eq:tns-vector-rule và @eq:tns-turn-plane với $\phi = 60^\circ$,
$$ v'_1 = \cos 60^\circ\times 0 + \sin 60^\circ\times(-10.0) = \qty{-8.66}{m/s} , \qquad v'_2 = -\sin 60^\circ\times 0 + \cos 60^\circ\times(-10.0) = \qty{-5.00}{m/s} . $$
Gió thổi ngược vào máy bay \qty{8.66}{m/s}, đó là gió ngược, và \qty{5.00}{m/s} sang bên phải máy bay, tức là từ bên trái thổi tới. Gió ngang nằm dưới giới hạn \qty{7}{m/s}.

*Kiểm tra.* Độ dài là $\sqrt{8{,}66^2 + 5{,}00^2} = 10{,}0$, đúng như phải thế. Gió lệch $90^\circ$ so với đường băng sẽ hoàn toàn là gió ngang, còn gió dọc đường băng thì không có gió ngang. Phi công đọc đúng hai con số này từ một biểu đồ $\cos$ và $\sin$ của góc giữa gió và đường băng.
:::

## Quy tắc cho một bảng

Nhiều định luật vật lí nối hai vectơ bằng một bảng chín số: $u_i = T_{ij}v_j$. Mômen động lượng của một vật và chuyển động quay của nó được nối với nhau như thế, lực trên một mặt và hướng của mặt ấy cũng vậy. Định luật đúng trong mọi hệ trục, nhưng trong mỗi hệ, bảng có những phần tử khác nhau. Chúng thay đổi thế nào? Hãy quay các trục. Vectơ $\mathbf{u}$ tuân theo @eq:tns-vector-rule, và $\mathbf{v}$ cũng thế, với các thành phần cũ là $v_l = R_{jl}v'_j$:
$$ u'_i = R_{ik}u_k = R_{ik}T_{kl}v_l = R_{ik}R_{jl}T_{kl}\,v'_j . $$
Trong hệ trục mới, định luật viết là $u'_i = T'_{ij}v'_j$, nên
$$ T'_{ij} = R_{ik}\,R_{jl}\,T_{kl} , \qquad \mathsf{T}' = \mathsf{R}\,\mathsf{T}\,\mathsf{R}^\mathsf{T} . $$ {#eq:tns-tensor-rule}
Mỗi chỉ số của bảng quay với một thừa số $\mathsf{R}$ riêng, giống như chỉ số duy nhất của một vectơ. Đó là **quy tắc biến đổi tenxơ**. Một bảng có các phần tử trong mọi hệ trục, liên hệ với nhau bởi @eq:tns-tensor-rule, là một tenxơ hạng 2 (math3:A2). Một vectơ, với một chỉ số, là tenxơ hạng 1, còn một số như nhau trong mọi hệ trục là tenxơ hạng 0.

Có những số dựng từ một tenxơ không thay đổi khi các trục quay. Đơn giản nhất là vết, tổng các phần tử trên đường chéo. Theo @eq:tns-orthogonal,
$$ T'_{ii} = R_{ik}\,R_{il}\,T_{kl} = \delta_{kl}\,T_{kl} = T_{kk} . $$ {#eq:tns-trace}
Các phần tử trên đường chéo thay đổi khi các trục quay, nhưng tổng của chúng thì giữ nguyên. Với tenxơ quán tính, tổng ấy là tổng các mômen quán tính quanh ba trục, nên nó phải như nhau với ba cạnh của chiếc điện thoại và với ba trục vuông góc bất kì khác qua tâm của nó.

## Một tenxơ và một bảng không phải tenxơ

Gió mang theo động lượng. Qua một ô cửa nhỏ vuông góc với $x_j$, mỗi giây và trên mỗi mét vuông, nó mang theo động lượng $\Pi_{ij} = \rho v_iv_j$ theo hướng $i$. Với cơn gió của @ex:tns-runway, với $\rho = \qty{1.20}{kg/m^3}$, hệ trục đông và bắc cho $\Pi_{22} = \qty{1.20}{kg/m^3}\times(\qty{10.0}{m/s})^2 = \qty{120}{Pa}$, còn ba phần tử kia bằng không. Bảng này là một tenxơ, vì trong hệ trục của đường băng nó được dựng theo cùng cách từ $v'_i$, mà $v'_i$ tuân theo @eq:tns-vector-rule. Quy tắc @eq:tns-tensor-rule cho
$$ \Pi'_{11} = R_{12}R_{12}\Pi_{22} = \qty{90.0}{Pa} , \qquad \Pi'_{12} = R_{12}R_{22}\Pi_{22} = \qty{52.0}{Pa} , \qquad \Pi'_{22} = R_{22}R_{22}\Pi_{22} = \qty{30.0}{Pa} , $$
và $\rho v'_iv'_j$ cũng cho đúng như vậy: $1{,}20\times 8{,}66^2 = 90{,}0$, $1{,}20\times 8{,}66\times 5{,}00 = 52{,}0$ và $1{,}20\times 5{,}00^2 = 30{,}0$. Vết bằng \qty{120}{Pa} trong cả hai hệ trục.

Bây giờ hãy lấy một cách dựng khác. Trong mỗi hệ trục, ghi $\rho v_1^2$ và $\rho v_2^2$ lên đường chéo và các số 0 ở ngoài đường chéo. Trong hệ đông và bắc, cách này cho cùng bảng với $\Pi$, với \qty{120}{Pa} ở một góc. Trong hệ trục của đường băng, nó cho \qty{90.0}{Pa} và \qty{30.0}{Pa} trên đường chéo và các số 0 ở ngoài, nhưng quy tắc, áp dụng cho bảng của hệ đông và bắc, đòi hỏi \qty{52.0}{Pa} ở ngoài đường chéo (@fig:tns-table). Hai bảng khớp nhau trong một hệ trục và lệch nhau trong một hệ khác. Vậy cách dựng ấy không mô tả một đối tượng duy nhất nhìn từ các hệ trục khác nhau, và bảng của nó không phải là tenxơ. Một bảng là tenxơ chỉ khi các phần tử của nó trong mỗi hệ trục suy ra được từ các phần tử trong một hệ bất kì khác theo @eq:tns-tensor-rule. Mọi bảng nối hai vectơ trong một định luật đúng ở mọi hệ trục đều qua được phép thử này, như cách suy ra @eq:tns-tensor-rule đã cho thấy.

::: figure fig:tns-table {fig=f4-12-table width=1}
Phép thử tenxơ, cho cơn gió của @fig:tns-axes. (a) Thông lượng động lượng $\rho v_iv_j$ trong hệ đông và bắc, và trong hệ trục của đường băng, nơi các phần tử của nó suy ra từ hệ thứ nhất theo @eq:tns-tensor-rule. (b) Cách dựng "bình phương trên đường chéo, số không ở ngoài" cho cùng một bảng trong hệ đông và bắc, nhưng trong hệ trục của đường băng, các số 0 ngoài đường chéo của nó trái với giá trị $52{,}0$ mà quy tắc đòi hỏi. Các phần tử tính bằng pascal.
:::

::: check chk:tns-rotations
1. Chứng minh rằng ma trận @eq:tns-turn-plane thỏa mãn @eq:tns-orthogonal.
2. Đường băng của @ex:tns-runway được dùng theo chiều ngược lại, hướng $210^\circ$ tính từ hướng bắc. Gió ngược và gió ngang bằng bao nhiêu?
3. Một tenxơ có $T_{11} = 3$, $T_{22} = 5$ và $T_{12} = T_{21} = 0$ trong một hệ trục trong mặt phẳng. Trong hệ trục quay $40^\circ$, $T'_{11} + T'_{22}$ bằng bao nhiêu?
:::
