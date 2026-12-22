---
title: Các ma trận đối xứng
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/03-eig-symmetric.md
source_hash: "24d4a0f0"
translator: agent
reviewed_by: ""
---

Tấm cao su của @sec:eig-directions và các xe của @sec:eig-two-masses đều cho hai trị riêng thực và hai vectơ riêng vuông góc với nhau. Đó không phải là may mắn. Cả hai ma trận đều đối xứng, $\mathsf{A}^\mathsf{T} = \mathsf{A}$, và mọi ma trận đối xứng thực đều như vậy. Phần lớn các ma trận của vật lí là đối xứng: ma trận độ cứng theo định luật III Newton, ma trận khối lượng, và tenxơ quán tính của @sec:eig-molecules.

## Trị riêng thực, vectơ riêng vuông góc

Với một ma trận đối xứng 2 nhân 2 có các phần tử $a$, $b$, $b$ và $d$, @eq:eig-char2 có các nghiệm
$$ \lambda = \frac{a + d}{2} \pm \sqrt{\Big(\frac{a - d}{2}\Big)^2 + b^2} . $$ {#eq:eig-sym2}
Số dưới dấu căn là một tổng các bình phương, nên nó không bao giờ âm, và cả hai nghiệm đều thực. Chúng chỉ bằng nhau khi $a = d$ và $b = 0$, tức là khi ma trận là một bội của $\mathsf{I}$.

Với một ma trận đối xứng có kích thước bất kì, các vectơ riêng ứng với hai trị riêng khác nhau thì vuông góc với nhau. Lấy $\mathsf{A}\mathbf{v}_1 = \lambda_1\mathbf{v}_1$ và $\mathsf{A}\mathbf{v}_2 = \lambda_2\mathbf{v}_2$. Khi đó
$$ \mathbf{v}_2^\mathsf{T}\mathsf{A}\mathbf{v}_1 = \lambda_1\,\mathbf{v}_2^\mathsf{T}\mathbf{v}_1 , \qquad \mathbf{v}_1^\mathsf{T}\mathsf{A}\mathbf{v}_2 = \lambda_2\,\mathbf{v}_1^\mathsf{T}\mathbf{v}_2 . $$
Hai vế trái là chuyển vị của nhau, và mỗi vế là một số, nên chúng bằng nhau khi $\mathsf{A}^\mathsf{T} = \mathsf{A}$. Trừ hai đẳng thức cho nhau: $(\lambda_1 - \lambda_2)\,\mathbf{v}_1 \cdot \mathbf{v}_2 = 0$. Với $\lambda_1 \ne \lambda_2$, tích vô hướng bằng không. M2 đưa ra cùng lập luận này cho các mode của một chuỗi trong @der:cpl-orthogonal. Cũng các bước đó với các vectơ phức cho thấy cả $n$ trị riêng đều thực, và phần ghi chú ở cuối chương trình bày các bước này.

## Một phép quay, một phép kéo giãn và một phép quay ngược lại

Chuẩn hóa các vectơ riêng về độ dài 1, và đặt chúng làm các cột của một ma trận $\mathsf{Q}$. Các cột vuông góc với nhau và có độ dài 1, nên $\mathsf{Q}$ là ma trận trực giao, $\mathsf{Q}^\mathsf{T}\mathsf{Q} = \mathsf{I}$, như trong @eq:mtx-orthogonal. $n$ phương trình $\mathsf{A}\mathbf{v}_i = \lambda_i\mathbf{v}_i$ gộp thành một phương trình ma trận, $\mathsf{A}\mathsf{Q} = \mathsf{Q}\mathsf{\Lambda}$, trong đó $\mathsf{\Lambda}$ là ma trận đường chéo của các trị riêng. Nhân bên phải với $\mathsf{Q}^\mathsf{T}$:
$$ \mathsf{A} = \mathsf{Q}\,\mathsf{\Lambda}\,\mathsf{Q}^\mathsf{T} . $$ {#eq:eig-spectral}
Đây là [định lí phổ]{.idx} cho các ma trận đối xứng (math3:A1, Chương 12). Đọc từ phải sang trái, nó cho biết $\mathsf{A}$ tác dụng lên một vectơ như thế nào. $\mathsf{Q}^\mathsf{T}$ quay vectơ sao cho các vectơ riêng nằm dọc theo các trục. $\mathsf{\Lambda}$ kéo giãn mỗi trục theo trị riêng của nó. $\mathsf{Q}$ quay trở lại. Với tấm cao su, $\mathsf{Q}$ là phép quay $45^\circ$, và $\mathsf{\Lambda}$ có các phần tử 3 và 1. Trong các trục đã quay, tức là các [trục chính]{.idx} của $\mathsf{A}$, phép biến đổi chỉ là hai phép kéo giãn đơn giản.

## Cái bát năng lượng

Thế năng của các lò xo nối các xe trong @eq:eig-carts là
$$ U = \tfrac{1}{2}k x_1^2 + \tfrac{1}{2}k(x_2 - x_1)^2 + \tfrac{1}{2}k x_2^2 = \tfrac{1}{2}\,\mathbf{x}^\mathsf{T}\mathsf{K}\,\mathbf{x} . $$ {#eq:eig-energy}
Hãy nhân khai triển $\mathbf{x}^\mathsf{T}\mathsf{K}\mathbf{x}$ để kiểm tra: số hạng chéo $-2kx_1x_2$ đến từ hai phần tử $-k$. Trên mặt phẳng $(x_1, x_2)$, $U$ là một cái bát, và các đường đồng mức của nó là các elip, như trong @fig:eig-ellipse. Bây giờ viết độ dời theo các vectơ riêng đơn vị, $\mathbf{x} = q_1\mathbf{v}_1 + q_2\mathbf{v}_2$, tức là $\mathbf{x} = \mathsf{Q}\mathbf{q}$. Theo @eq:eig-spectral,
$$ U = \tfrac{1}{2}\,\mathbf{q}^\mathsf{T}\mathsf{\Lambda}\,\mathbf{q} = \tfrac{1}{2}\lambda_1 q_1^2 + \tfrac{1}{2}\lambda_2 q_2^2 . $$ {#eq:eig-energy-modes}
Số hạng chéo đã biến mất. Động năng $\tfrac{1}{2}m(\dot{x}_1^2 + \dot{x}_2^2) = \tfrac{1}{2}m(\dot{q}_1^2 + \dot{q}_2^2)$ giữ nguyên dạng, vì một phép quay giữ nguyên độ dài. Vậy mỗi [[normal coordinate|tọa độ chuẩn]] $q_i$ là một dao động tử riêng rẽ, với $m\omega_i^2 = \lambda_i$, và chuyển động với mọi điểm xuất phát là tổng của hai dao động đó, như trong @eq:eig-start-c. @fig:eig-mode-split tách cách thả C của @fig:eig-predict theo cách này.

::: figure fig:eig-mode-split {fig=f3-11-mode-split width=1}
Cách thả C của @fig:eig-predict được tách thành các mode. (a) Quỹ đạo của điểm $(x_1, x_2)$ trong \qty{5}{s}, tính bằng xentimét, với hai trục mode (màu nhấn). Nó nằm trong một hình vuông có các cạnh song song với các trục. (b) Hai tọa độ chuẩn theo thời gian: $q_1$ dao động với tần số \qty{1.01}{Hz} và $q_2$ với tần số \qty{1.74}{Hz}, mỗi tọa độ có biên độ \qty{0.71}{cm} và một tần số duy nhất.
:::


::: figure fig:eig-ellipse {fig=f3-11-ellipse width=1}
Cái bát năng lượng của các xe trong @ex:eig-carts. (a) Các đường đồng mức của $U$ của @eq:eig-energy theo các độ dời $x_1$ và $x_2$, tại 1, 2, 3 và \qty{4}{mJ}. Các trục của các elip nằm dọc theo các dạng mode $(1, 1)$ và $(1, -1)$ (màu nhấn). Bát thoải dọc theo $(1, 1)$, mode chậm, và dốc dọc theo $(1, -1)$, mode nhanh. (b) Cũng các đường đồng mức đó theo các tọa độ mode $q_1$ và $q_2$: các elip thẳng đứng, không có số hạng chéo.
:::

Đường đồng mức $U = U_0$ cắt trục của mode $i$ tại $q_i = \sqrt{2U_0/\lambda_i}$. Vậy trục dài của mỗi elip ứng với trị riêng nhỏ, và tỉ số của các trục là $\sqrt{\lambda_2/\lambda_1} = \sqrt{3}$ với các xe, bằng tỉ số của hai tần số. Một hòn bi lăn trong một cái bát như vậy, nếu bắt đầu trên một trục, sẽ lăn thẳng qua đáy bát rồi trở lại. Nếu bắt đầu ở bất kì chỗ nào khác, nó không lăn như vậy.

## Các tần số gần nhau

Khi hai trị riêng gần nhau, một thay đổi nhỏ của ma trận làm các vectơ riêng quay đi rất xa. Lấy hai con lắc có chiều dài hơi khác nhau, với lò xo yếu của @eq:eig-pendulums nối giữa chúng. Chia $\mathsf{K}$ cho $m\omega_0^2$, trong đó $\omega_0^2$ là trung bình của hai phần tử đường chéo của $\mathsf{K}/m$:
$$ \frac{1}{m\omega_0^2}\,\mathsf{K} = \begin{pmatrix} 1 + \delta & -c \\ -c & 1 - \delta \end{pmatrix} , $$ {#eq:eig-detuned}
trong đó $\delta$ là độ lệch giữa hai con lắc và $c$ là độ liên kết. Theo @eq:eig-sym2 các trị riêng là $1 \pm \sqrt{\delta^2 + c^2}$. Khi không có liên kết, chúng là hai đường thẳng $1 \pm \delta$, cắt nhau tại $\delta = 0$. Khi có liên kết, chúng không bao giờ gặp nhau, và khoảng cách giữa chúng ít nhất là $2c$. Đây là hiện tượng [[avoided crossing|tránh giao cắt]] của M2, vẽ trong @fig:cpl-avoided-crossing.

Với $\delta$ lớn hơn nhiều so với $c$, các vectơ riêng gần với $(1, 0)$ và $(0, 1)$: mỗi mode chỉ nằm trên một con lắc, và lò xo yếu hầu như không có vai trò gì. Với $\delta$ nhỏ hơn $c$, chúng gần với $(1, 1)$ và $(1, -1)$: mỗi mode được chia đều cho hai con lắc, dù lò xo yếu đến đâu. Đó là lí do sự trao đổi trọn vẹn của @ex:eig-beat cần hai con lắc có cùng chiều dài. Khi $\delta$ lớn hơn $c$, quả nặng thứ nhất chỉ truyền một phần dao động của nó cho quả thứ hai.

## Khi ma trận không đối xứng

Không có tính đối xứng, không điều gì ở trên được bảo đảm. Ma trận
$$ \mathsf{B} = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix} $$ {#eq:eig-not-symmetric}
có vết 3 và định thức 2, nên các trị riêng của nó là 1 và 2, đều thực. Các vectơ riêng của nó là $(1, 0)$ với $\lambda = 2$ và $(1, -1)$ với $\lambda = 1$, hợp với nhau một góc $45^\circ$, không phải $90^\circ$. @fig:eig-not-symmetric cho thấy phép biến đổi này: đường tròn vẫn trở thành một elip, nhưng các trục của elip không phải là các vectơ riêng. Những ma trận không đối xứng khác có các trị riêng phức, như phép quay của @eq:eig-rotation, hoặc có quá ít vectơ riêng, như phép trượt của @exr:eig-shear. Vì vậy, trước khi tìm các mode, hãy kiểm tra rằng $\mathsf{K}$ đối xứng. Nếu nó không đối xứng, thì một lò xo đã bị đưa vào hai lần hoặc một dấu đã bị mất.

::: figure fig:eig-not-symmetric {fig=f3-11-not-symmetric width=1}
Một ma trận không đối xứng, $\mathsf{B}$ của @eq:eig-not-symmetric. (a) Đường tròn đơn vị và ảnh của nó, một elip. Hai vectơ riêng (màu nhấn) vẫn nằm trên đường của chúng, nhưng chúng hợp với nhau một góc $45^\circ$, và không vectơ nào nằm dọc theo một trục của elip (nét đứt). (b) Để so sánh, tấm cao su đối xứng của @eq:eig-sheet: các vectơ riêng của nó là các trục của elip.
:::

::: check chk:eig-symmetric
1. Tìm các trị riêng của $\begin{pmatrix} 3 & 4 \\ 4 & -3 \end{pmatrix}$ bằng @eq:eig-sym2, và kiểm tra rằng các vectơ riêng vuông góc với nhau.
2. Một vectơ riêng của một ma trận đối xứng 2 nhân 2 là $(3, 4)$. Viết ra vectơ riêng kia mà không cần biết ma trận.
3. Trong @eq:eig-detuned, lấy $c = 0{,}05$ và $\delta = 0{,}15$. Tìm hai trị riêng và khoảng cách giữa chúng.
:::
