---
title: Các ma trận đối xứng
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/03-eig-symmetric.md
source_hash: "f04057d9"
translator: agent
reviewed_by: ""
---

Giữ xe 1 của mục trước lệch một xentimét sang phải, và cảm nhận lực đẩy lên xe 2. Rồi làm ngược lại: giữ xe 2 lệch một xentimét sang phải, và cảm nhận lực đẩy lên xe 1. Hai lực bằng nhau, vì chúng do cùng một lò xo gây ra. Do đó ma trận $\mathsf{K}$ đối xứng, $\mathsf{K}^\mathsf{T} = \mathsf{K}$. Ma trận của tấm cao su cũng đối xứng. Cả hai đều cho hai trị riêng thực và hai vectơ riêng vuông góc với nhau, và đó không phải là may mắn: mọi ma trận đối xứng thực đều như vậy. Nhiều ma trận trong vật lí thuộc loại này, như ma trận độ cứng, ma trận khối lượng và tenxơ quán tính của @sec:eig-molecules.

## Trị riêng thực, vectơ riêng vuông góc

Lấy một ma trận đối xứng 2 × 2 có các phần tử $a$, $b$, $b$ và $d$. Khi đó @eq:eig-char2 có các nghiệm
$$ \lambda = \frac{a + d}{2} \pm \sqrt{\Big(\frac{a - d}{2}\Big)^2 + b^2} . $$ {#eq:eig-sym2}
Số dưới dấu căn là một tổng các bình phương, nên nó không bao giờ âm, và cả hai nghiệm đều thực. Chúng chỉ bằng nhau khi $a = d$ và $b = 0$, tức là khi ma trận là một bội của $\mathsf{I}$.

Với một ma trận đối xứng có kích thước bất kì, các vectơ riêng ứng với hai trị riêng khác nhau thì vuông góc với nhau. Lấy $\mathsf{A}\mathbf{v}_1 = \lambda_1\mathbf{v}_1$ và $\mathsf{A}\mathbf{v}_2 = \lambda_2\mathbf{v}_2$. Khi đó
$$ \mathbf{v}_2^\mathsf{T}\mathsf{A}\mathbf{v}_1 = \lambda_1\,\mathbf{v}_2^\mathsf{T}\mathbf{v}_1 , \qquad \mathbf{v}_1^\mathsf{T}\mathsf{A}\mathbf{v}_2 = \lambda_2\,\mathbf{v}_1^\mathsf{T}\mathbf{v}_2 . $$
Hai vế trái là chuyển vị của nhau, và mỗi vế là một số, nên chúng bằng nhau khi $\mathsf{A}^\mathsf{T} = \mathsf{A}$. Trừ hai đẳng thức cho nhau: $(\lambda_1 - \lambda_2)\,\mathbf{v}_1 \cdot \mathbf{v}_2 = 0$. Với $\lambda_1 \ne \lambda_2$, tích vô hướng bằng không. Tập M2 dùng cùng lập luận này cho các mode của một chuỗi trong @der:cpl-orthogonal. Cả $n$ trị riêng cũng đều thực, và phần ghi chú ở cuối chương chứng minh điều này bằng các vectơ phức.

## Một phép quay, một phép kéo giãn và một phép quay ngược lại

Đặt các trục dọc theo các vectơ riêng, phép biến đổi sẽ trở nên đơn giản. Muốn vậy, hãy chuẩn hóa các vectơ riêng về độ dài 1, rồi lấy chúng làm các cột của một ma trận $\mathsf{Q}$. Các cột vuông góc với nhau và có độ dài 1, nên $\mathsf{Q}$ là ma trận trực giao, $\mathsf{Q}^\mathsf{T}\mathsf{Q} = \mathsf{I}$, như trong @eq:mtx-orthogonal. $n$ phương trình $\mathsf{A}\mathbf{v}_i = \lambda_i\mathbf{v}_i$ gộp thành một phương trình ma trận, $\mathsf{A}\mathsf{Q} = \mathsf{Q}\mathsf{\Lambda}$, trong đó $\mathsf{\Lambda}$ là ma trận đường chéo của các trị riêng. Nhân bên phải với $\mathsf{Q}^\mathsf{T}$:
$$ \mathsf{A} = \mathsf{Q}\,\mathsf{\Lambda}\,\mathsf{Q}^\mathsf{T} . $$ {#eq:eig-spectral}
Đây là [định lí phổ]{.idx} cho các ma trận đối xứng (math3:A1, Chương 12). Đọc từ phải sang trái, nó cho biết $\mathsf{A}$ tác dụng lên một vectơ như thế nào. $\mathsf{Q}^\mathsf{T}$ quay vectơ sao cho các vectơ riêng nằm dọc theo các trục. $\mathsf{\Lambda}$ kéo giãn dọc theo mỗi trục với hệ số là trị riêng tương ứng. $\mathsf{Q}$ quay trở lại. Với tấm cao su, $\mathsf{Q}$ là phép quay $45^\circ$, và $\mathsf{\Lambda}$ có các phần tử 3 và 1. Trong các trục đã quay, tức là các [trục chính]{.idx} của $\mathsf{A}$, phép biến đổi chỉ là hai phép kéo giãn đơn giản.

## Cái bát năng lượng

Thế năng của các lò xo nối các xe trong @eq:eig-carts là
$$ U = \tfrac{1}{2}k x_1^2 + \tfrac{1}{2}k(x_2 - x_1)^2 + \tfrac{1}{2}k x_2^2 = \tfrac{1}{2}\,\mathbf{x}^\mathsf{T}\mathsf{K}\,\mathbf{x} . $$ {#eq:eig-energy}
Hãy khai triển $\mathbf{x}^\mathsf{T}\mathsf{K}\mathbf{x}$ để kiểm tra: hai phần tử $-k$ cho số hạng chéo $-2kx_1x_2$. Trên mặt phẳng $(x_1, x_2)$, $U$ là một cái bát, và các đường đồng mức của nó là các elip, như trong @fig:eig-ellipse. Các elip này nằm nghiêng, và nguyên nhân là số hạng chéo. Vậy hãy lấy các trục mới dọc theo các vectơ riêng, và viết độ dịch chuyển thành $\mathbf{x} = q_1\mathbf{v}_1 + q_2\mathbf{v}_2$, tức là $\mathbf{x} = \mathsf{Q}\mathbf{q}$. Theo @eq:eig-spectral,
$$ U = \tfrac{1}{2}\,\mathbf{q}^\mathsf{T}\mathsf{\Lambda}\,\mathbf{q} = \tfrac{1}{2}\lambda_1 q_1^2 + \tfrac{1}{2}\lambda_2 q_2^2 . $$ {#eq:eig-energy-modes}
Số hạng chéo đã biến mất. Động năng $\tfrac{1}{2}m(\dot{x}_1^2 + \dot{x}_2^2) = \tfrac{1}{2}m(\dot{q}_1^2 + \dot{q}_2^2)$ giữ nguyên dạng, vì một phép quay giữ nguyên độ dài. Vậy mỗi [[normal coordinate|tọa độ chuẩn]] $q_i$ là một dao động tử riêng rẽ, với $m\omega_i^2 = \lambda_i$. Dù thả thế nào, chuyển động cũng là tổng của hai dao động đó, như trong @eq:eig-start-c. @fig:eig-mode-split tách cách thả C của @fig:eig-predict theo cách này.

::: figure fig:eig-mode-split {fig=f3-11-mode-split width=1}
Cách thả C của @fig:eig-predict được tách thành các mode. (a) Quỹ đạo của điểm $(x_1, x_2)$ trong \qty{5}{s}, tính bằng xentimét, với hai trục mode (màu nhấn). Nó nằm trong một hình vuông có các cạnh song song với các trục. (b) Hai tọa độ chuẩn theo thời gian: $q_1$ dao động với tần số \qty{1.01}{Hz} và $q_2$ với tần số \qty{1.74}{Hz}, mỗi tọa độ có biên độ \qty{0.71}{cm} và một tần số duy nhất.
:::


::: figure fig:eig-ellipse {fig=f3-11-ellipse width=1}
Cái bát năng lượng của các xe trong @ex:eig-carts. (a) Các đường đồng mức của $U$ của @eq:eig-energy theo các độ dịch chuyển $x_1$ và $x_2$, tại 1, 2, 3 và \qty{4}{mJ}. Các trục của các elip nằm dọc theo các dạng mode $(1, 1)$ và $(1, -1)$ (màu nhấn). Bát thoải dọc theo $(1, 1)$, mode chậm, và dốc dọc theo $(1, -1)$, mode nhanh. (b) Cũng các đường đồng mức đó theo các tọa độ mode $q_1$ và $q_2$: các elip thẳng đứng, không có số hạng chéo.
:::

Đường đồng mức $U = U_0$ cắt trục của mode $i$ tại $q_i = \sqrt{2U_0/\lambda_i}$. Vậy trục dài của mỗi elip ứng với trị riêng nhỏ. Với các xe, tỉ số hai trục là $\sqrt{\lambda_2/\lambda_1} = \sqrt{3}$, bằng tỉ số hai tần số. Hãy hình dung một hòn bi trong cái bát như vậy. Thả trên một trục, nó lăn thẳng qua đáy bát rồi trở lại. Thả ở chỗ khác thì không.

## Các tần số gần nhau

Hai con lắc ở mục trước trao đổi dao động trọn vẹn cho nhau. Chỉ cần nới một sợi dây dài thêm một ít, sự trao đổi có thể không còn trọn vẹn. Lí do là khi hai trị riêng gần nhau, một thay đổi nhỏ của ma trận làm các vectơ riêng quay một góc lớn. Vẫn giữ lò xo yếu của @eq:eig-pendulums giữa hai con lắc, và cho chiều dài của chúng hơi khác nhau. Chia $\mathsf{K}$ cho $m\omega_0^2$, trong đó $\omega_0^2$ là trung bình của hai phần tử đường chéo của $\mathsf{K}/m$:
$$ \frac{1}{m\omega_0^2}\,\mathsf{K} = \begin{pmatrix} 1 + \delta & -c \\ -c & 1 - \delta \end{pmatrix} , $$ {#eq:eig-detuned}
trong đó $\delta$ là độ lệch giữa hai con lắc và $c$ là độ liên kết. Theo @eq:eig-sym2 các trị riêng là $1 \pm \sqrt{\delta^2 + c^2}$. Khi không có liên kết, chúng là hai đường thẳng $1 \pm \delta$, cắt nhau tại $\delta = 0$. Khi có liên kết, chúng không bao giờ gặp nhau, và khoảng cách giữa chúng ít nhất là $2c$. Đây là hiện tượng [[avoided crossing|tránh giao cắt]] của M2, vẽ trong @fig:cpl-avoided-crossing.

Với $\delta$ lớn hơn $c$ nhiều, các vectơ riêng gần với $(1, 0)$ và $(0, 1)$. Khi đó mỗi mode gần như chỉ là dao động của một con lắc, và lò xo yếu hầu như không có vai trò gì. Với $\delta$ nhỏ hơn $c$ nhiều, chúng gần với $(1, 1)$ và $(1, -1)$: trong mỗi mode hai con lắc dao động gần như ngang nhau, dù lò xo yếu đến đâu. Đó là lí do sự trao đổi trọn vẹn của @ex:eig-beat cần hai con lắc có cùng chiều dài. Khi $\delta$ lớn hơn $c$, chưa đến một nửa năng lượng của quả nặng thứ nhất sang được quả thứ hai.

## Khi ma trận không đối xứng

Nếu ma trận không đối xứng, không điều gì ở trên còn chắc chắn. Ma trận
$$ \mathsf{B} = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix} $$ {#eq:eig-not-symmetric}
có vết 3 và định thức 2, nên các trị riêng của nó là 1 và 2, đều thực. Các vectơ riêng của nó là $(1, 0)$ với $\lambda = 2$ và $(1, -1)$ với $\lambda = 1$, hợp với nhau một góc $45^\circ$, không phải $90^\circ$. @fig:eig-not-symmetric cho thấy phép biến đổi này: đường tròn vẫn trở thành một elip, nhưng các trục của elip không phải là các vectơ riêng. Những ma trận không đối xứng khác có các trị riêng phức, như phép quay của @eq:eig-rotation, hoặc có quá ít vectơ riêng, như phép trượt của @exr:eig-shear. Vì vậy, trước khi tìm các mode, hãy kiểm tra rằng $\mathsf{K}$ đối xứng. Nếu không, hãy tìm xem có lò xo nào bạn mới ghi vào một chỗ, hoặc có dấu trừ nào bị sót.

::: figure fig:eig-not-symmetric {fig=f3-11-not-symmetric width=1}
Một ma trận không đối xứng, $\mathsf{B}$ của @eq:eig-not-symmetric. (a) Đường tròn đơn vị và ảnh của nó, một elip. Hai vectơ riêng (màu nhấn) vẫn nằm trên đường của chúng, nhưng chúng hợp với nhau một góc $45^\circ$, và không vectơ nào nằm dọc theo một trục của elip (nét đứt). (b) Để so sánh, tấm cao su đối xứng của @eq:eig-sheet: các vectơ riêng của nó là các trục của elip.
:::

::: check chk:eig-symmetric
1. Tìm các trị riêng của $\begin{pmatrix} 3 & 4 \\ 4 & -3 \end{pmatrix}$ bằng @eq:eig-sym2, và kiểm tra rằng các vectơ riêng vuông góc với nhau.
2. Một vectơ riêng của một ma trận đối xứng 2 × 2 là $(3, 4)$. Viết ra vectơ riêng kia mà không cần biết ma trận.
3. Trong @eq:eig-detuned, lấy $c = 0{,}05$ và $\delta = 0{,}15$. Tìm hai trị riêng và khoảng cách giữa chúng.
:::
