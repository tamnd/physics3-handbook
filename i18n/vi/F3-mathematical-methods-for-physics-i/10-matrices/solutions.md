---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/10-matrices/solutions.md
source_hash: "cee5c976"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mtx-ready
1. $\mathbf{a} \cdot \mathbf{b} = 2 \times 1 + (-1) \times 4 + 3 \times 1 = 1$.
2. $5 \times 0{,}6 = 3$ dọc theo $x$, và $5 \times 0{,}8 = 4$ dọc theo $y$ nếu vectơ hướng lên, hoặc $-4$ nếu nó hướng xuống.
3. $\partial(x, y)/\partial(u, v) = 2 \times 3 - 1 \times 1 = 5$.
4. $V = RI = (\qty{2.0}{kΩ})(\qty{3.0}{mA}) = \qty{6.0}{V}$.
5. Cộng hai phương trình: $2x = 6$, nên $x = 3$ và $y = 2$.
:::

::: answer chk:mtx-circuits
1. $(\qty{3.0}{kΩ})\,I = \qty{6.0}{V}$, nên $I = \qty{2.0}{mA}$.
2. $R_8 = \qty{6.8}{kΩ}$, nhánh nối nút ở tâm với góc dưới bên trái, chung cho mạch vòng 3 và mạch vòng 4.
3. Bằng không. Phần tử ngoài đường chéo bằng trừ điện trở chung, và hai mạch vòng này không có điện trở chung nào.
:::

::: answer chk:mtx-elimination
1. Trừ 3 lần phương trình thứ nhất khỏi phương trình thứ hai: $-2y = -9$, nên $y = 4{,}5$ và $x = 5 - 9 = -4$. Kiểm tra: $3 \times (-4) + 4 \times 4{,}5 = 6$.
2. Đổi chỗ hàng thứ nhất với một hàng bên dưới có phần tử khác không ở cột thứ nhất.
3. Phương trình thứ hai là một bội của phương trình thứ nhất, nên cả hai cho cùng một đường thẳng, và mỗi điểm của đường thẳng đó là một nghiệm.
:::

::: answer chk:mtx-matrices
1. Theo hàng, $(1 - 2,\ 3 - 4) = (-1, -1)$. Theo cột, $1 \times (1, 3) - 1 \times (2, 4) = (-1, -1)$.
2. $\mathsf{R}(180^\circ)$, với các hàng $(-1, 0)$ và $(0, -1)$. Đó là phép quay nửa vòng, và nó đưa mỗi vectơ tới vectơ đối.
3. Có. Mỗi cột có $0{,}36 + 0{,}64 = 1$, và tích vô hướng của hai cột là $-0{,}48 + 0{,}48 = 0$. Đó là $\mathsf{R}(53{,}1^\circ)$, và ma trận nghịch đảo là ma trận chuyển vị, với các hàng $(0{,}6; 0{,}8)$ và $(-0{,}8; 0{,}6)$.
:::

::: answer chk:mtx-determinant
1. $\det = 2 \times 4 - 1 \times 3 = 5$. Hình vuông có diện tích \qty{4}{cm^2}, nên ảnh của nó có diện tích \qty{20}{cm^2}.
2. $\cos^2\theta + \sin^2\theta = 1$.
3. $\det = k - 6$, nên $k = 6$. Khi đó đường thẳng thứ hai song song với đường thẳng thứ nhất, và hệ không có nghiệm.
:::

::: answer chk:mtx-structures
1. Mỗi gối đỡ chịu \qty{5.0}{kN}. Bây giờ giàn giống nhau ở hai bên, và mômen lực quanh A cho $\qty{10}{kN} \times \qty{2.0}{m} = B_y \times \qty{4.0}{m}$.
2. $n = 3$, $\sum x_i = 3$, $\sum x_i^2 = 5$, $\sum y_i = 8$ và $\sum x_i y_i = 11$. Các phương trình $3a + 3b = 8$ và $3a + 5b = 11$ cho $b = 1{,}5$ và $a = 1{,}17$.
3. Phần dư của một mô hình tốt là các sai số ngẫu nhiên của phép đo, và chúng không có quy luật nào. Một quy luật cho thấy một phần của xu hướng mà mô hình bỏ sót.
:::

::: answer chk:mtx-ill-conditioned
1. Ma trận kéo giãn $x$ theo hệ số 2 và $y$ theo hệ số 0,5, nên $\kappa = 2/0{,}5 = 4$.
2. Không. Sai số có thể tăng tới $10^6$ lần, và $10^6 \times 0{,}1$ phần trăm lớn hơn 100 phần trăm rất nhiều. Nghiệm có thể không có chữ số nào đúng.
3. Không. Với một hệ có điều kiện xấu, một nghiệm ở xa nghiệm đúng vẫn có thể có phần dư nhỏ.
:::

## Mạch điện như hệ phương trình

::: answer exr:mtx-two-cells
(a) Các hàng $(6, -4)$ và $(-4, 5)$, và $\mathbf{b} = (12, -6)$. (b) $I_1 = \qty{2.57}{mA}$, $I_2 = \qty{0.857}{mA}$, và $R_3$ mang dòng \qty{1.71}{mA}. (c) Đi xuống, vào cực $+$: nguồn đang được nạp điện.
:::

::: solution exr:mtx-two-cells
(a) Mạch vòng 1 có $R_1 + R_3 = \qty{6.0}{kΩ}$ trên vòng, và nguồn \qty{12.0}{V} đẩy $I_1$ theo chiều thuận. Mạch vòng 2 có $R_2 + R_3 = \qty{5.0}{kΩ}$, và nguồn \qty{6.0}{V} đẩy ngược chiều $I_2$. Với kΩ, mA và V,

$$ \begin{pmatrix} 6 & -4 \\ -4 & 5 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \end{pmatrix} = \begin{pmatrix} 12 \\ -6 \end{pmatrix} . $$

(b) Định thức là $30 - 16 = 14$. Theo @eq:mtx-cramer, $I_1 = (60 - 24)/14 = \qty{2.57}{mA}$ và $I_2 = (-36 + 48)/14 = \qty{0.857}{mA}$. $R_3$ mang dòng $I_1 - I_2 = \qty{1.71}{mA}$ hướng xuống.

(c) $I_2$ dương, nên nó chạy theo chiều kim đồng hồ, đi xuống qua nguồn \qty{6.0}{V}. Nó đi vào ở cực $+$, nên nguồn đang được nạp điện. Kiểm tra công suất: nguồn \qty{12.0}{V} cấp \qty{30.9}{mW}, các điện trở nhận \qty{25.7}{mW}, và nguồn đang được nạp nhận \qty{5.1}{mW}.
:::

::: answer exr:mtx-bridge
(b) \qty{0.209}{mA} từ B đến D. (c) $R_4 = \qty{4.0}{kΩ}$.
:::

::: solution exr:mtx-bridge
(a) Mạch vòng 1 có $R_1 + R_\mathrm{g} + R_3 = 4$, mạch vòng 2 có $R_2 + R_4 + R_\mathrm{g} = 6$, và mạch vòng 3 có $R_3 + R_4 = 5$. Mạch vòng 1 và 2 có chung $R_\mathrm{g}$, mạch vòng 1 và 3 có chung $R_3$, và mạch vòng 2 và 3 có chung $R_4$:

$$ \begin{pmatrix} 4 & -1 & -2 \\ -1 & 6 & -3 \\ -2 & -3 & 5 \end{pmatrix} \begin{pmatrix} I_1 \\ I_2 \\ I_3 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 9 \end{pmatrix} . $$

Mỗi điện trở chung xuất hiện hai lần, ở cùng một vị trí ở hai bên đường chéo.

(b) Cộng $1/4$ của hàng 1 vào hàng 2, và $1/2$ của nó vào hàng 3. Sau đó cộng $3{,}5/5{,}75$ của hàng 2 mới vào hàng 3. Các phần tử trụ là 4; 5,75 và 1,870, và định thức là 43. Phép thế ngược cho $I_3 = \qty{4.81}{mA}$, $I_2 = \qty{2.93}{mA}$ và $I_1 = \qty{3.14}{mA}$. Điện kế mang dòng $I_1 - I_2 = \qty{0.209}{mA}$ từ B đến D.

(c) Điện kế chỉ số không khi B và D có cùng điện thế, nên $R_1/R_2 = R_3/R_4$ và $R_4 = \qty{4.0}{kΩ}$. Với $R_4 = 4$, ma trận có các hàng $(4, -1, -2)$, $(-1, 7, -4)$ và $(-2, -4, 6)$, và nghiệm là $I_1 = I_2 = \qty{3.0}{mA}$, $I_3 = \qty{4.5}{mA}$. Vậy $I_1 - I_2 = 0$.
:::

::: answer exr:mtx-count-loops
(a) $9 - 5 + 1 = 5$. (b) 9 ẩn, 4 phương trình nút và 5 phương trình vòng. (c) 6.
:::

::: solution exr:mtx-count-loops
(a) 8 điện trở và nguồn tạo thành $b = 9$ nhánh. Các nút là bốn góc và tâm, $n = 5$. Vậy $b - n + 1 = 5$.

(b) 9 ẩn. 5 nút cho 4 phương trình độc lập, vì phương trình thứ năm suy ra từ các phương trình kia. 5 mạch vòng cho 5 phương trình, và $4 + 5 = 9$. Các dòng điện vòng chỉ cần 5 ẩn.

(c) Hình lập phương có 12 cạnh và nguồn thêm một nhánh nữa, nên $b = 13$, và nó có $n = 8$ đỉnh. Bạn cần $13 - 8 + 1 = 6$ dòng điện vòng.
:::

## Phép khử

::: answer exr:mtx-eliminate
$(x, y, z) = (1, 2, 3)$, với các phần tử trụ 2; 2,5 và 5, và $\det = 25$.
:::

::: solution exr:mtx-eliminate
Trừ $1/2$ của hàng 1 khỏi hàng 2, và $3/2$ của nó khỏi hàng 3. Các hàng trở thành $(0;\ 2{,}5;\ 2{,}5 \mid 12{,}5)$ và $(0;\ -2{,}5;\ 2{,}5 \mid 2{,}5)$. Cộng hàng 2 mới vào hàng 3: $(0,\ 0,\ 5 \mid 15)$. Vậy $z = 3$, $y = (12{,}5 - 2{,}5 \times 3)/2{,}5 = 2$ và $x = (1 - 2 + 3)/2 = 1$. Các phần tử trụ là 2; 2,5 và 5, và $\det = 25$. Kiểm tra: $2 + 2 - 3 = 1$, $1 + 6 + 6 = 13$ và $3 - 2 + 3 = 4$.
:::

::: answer exr:mtx-pivot
(a) $x = 1{,}0001$, $y = 0{,}9999$. (b) $x = 0$, $y = 1{,}00$. (c) $x = 1{,}00$, $y = 1{,}00$.
:::

::: solution exr:mtx-pivot
(a) Trừ phương trình thứ nhất khỏi phương trình thứ hai: $0{,}9999\,x = 1$, nên $x = 1{,}0001$ và $y = 2 - x = 0{,}9999$.

(b) Trừ $10000$ lần hàng 1 khỏi hàng 2: $-9999\,y = -9998$, làm tròn thành $-1{,}00 \times 10^4\,y = -1{,}00 \times 10^4$. Vậy $y = 1{,}00$, và $x = (1 - 1{,}00)/0{,}0001 = 0$. Giá trị của $x$ sai.

(c) Sau khi đổi chỗ, trừ $0{,}0001$ lần hàng 1 mới khỏi hàng 2 mới: $0{,}9999\,y = 0{,}9998$, làm tròn thành $1{,}00\,y = 1{,}00$. Vậy $y = 1{,}00$ và $x = 2 - 1{,}00 = 1{,}00$, đúng tới ba chữ số. Phần tử trụ nhỏ ở (b) cho một hệ số nhân lớn, và khi đó phép làm tròn xóa mất những gì phương trình thứ hai nói. Hàng 2 mới chỉ còn chứa phương trình thứ nhất, và $x$ là hiệu của hai số gần bằng nhau, chia cho một phần tử trụ nhỏ.
:::

::: answer exr:mtx-planes
(a) Điểm $(1, 1, 1)$. (b) Đường thẳng $(2 - t, 1, t)$. (c) Không có nghiệm.
:::

::: solution exr:mtx-planes
(a) Trừ hàng 1 khỏi hàng 2 và hàng 3: $-2y = -2$ và $-2z = -2$. Vậy $y = 1$, $z = 1$ và $x = 1$. Ba mặt phẳng cắt nhau tại điểm $(1, 1, 1)$.

(b) Trừ hàng 1 khỏi hàng 2, và 2 lần hàng 1 khỏi hàng 3. Cả hai cho $-2y = -2$, và hàng cuối trở thành $(0,\ 0,\ 0 \mid 0)$. Vậy $y = 1$ và $x + z = 2$. Ba mặt phẳng cắt nhau theo đường thẳng $(2 - t,\ 1,\ t)$ với mọi $t$. Phương trình thứ ba là tổng của hai phương trình đầu.

(c) Hàng cuối trở thành $(0,\ 0,\ 0 \mid 1)$, tức là $0 = 1$. Ba mặt phẳng không có điểm chung. Mỗi cặp mặt phẳng cắt nhau theo một đường thẳng, và ba đường thẳng đó song song.
:::

## Ma trận như những ánh xạ

::: answer exr:mtx-rotate
(a) $(-1, 2)$ và $(0{,}707; 2{,}121)$, cả hai có độ dài $\sqrt{5}$. (b) $36{,}9^\circ$.
:::

::: solution exr:mtx-rotate
(a) $\mathsf{R}(90^\circ)(2, 1) = (-1, 2)$. $\mathsf{R}(45^\circ)(2, 1) = (0{,}7071 \times 2 - 0{,}7071,\ 0{,}7071 \times 2 + 0{,}7071) = (0{,}707; 2{,}121)$. Các độ dài là $\sqrt{5}$, như độ dài của $(2, 1)$.

(b) $\cos\theta = 0{,}8$ và $\sin\theta = 0{,}6$, nên $\theta = 36{,}9^\circ$.

(c) Tích có các phần tử $\cos^2\theta + \sin^2\theta = 1$ trên đường chéo, và $\cos\theta\sin\theta - \sin\theta\cos\theta = 0$ ngoài đường chéo. Vậy nó là $\mathsf{I}$: một phép quay góc $-\theta$ hoàn tác một phép quay góc $\theta$.
:::

::: answer exr:mtx-order
(b) $(-4, 0)$ và $(-2, 0)$: cán cờ có độ dài 4 ở (b) và 2 ở (c). (c) Chẳng hạn $2\,\mathsf{I}$.
:::

::: solution exr:mtx-order
(a) Các tích là các tích của @eq:mtx-order. Chẳng hạn, hàng 1 của $\mathsf{S}$ nhân với cột 2 của $\mathsf{R}$ là $2 \times (-1) + 0 \times 0 = -2$.

(b) $\mathsf{S}\mathsf{R}(0, 2) = \mathsf{S}(-2, 0) = (-4, 0)$, nên ở (b) cán cờ có độ dài 4. $\mathsf{R}\mathsf{S}(0, 2) = \mathsf{R}(0, 2) = (-2, 0)$, nên ở (c) nó giữ độ dài 2.

(c) Một phép kéo giãn với cùng một hệ số theo cả hai trục, như $\mathsf{S}' = 2\,\mathsf{I}$. Nó nhân mỗi vectơ với $2$, nên thứ tự với $\mathsf{R}$ không quan trọng.
:::

::: answer exr:mtx-tilted-axes
(b) \qty{-20.7}{N} dọc theo $x'$ và \qty{-44.4}{N} dọc theo $y'$. (c) \qty{49.0}{N} trong cả hai hệ trục.
:::

::: solution exr:mtx-tilted-axes
(a) $mg = (\qty{5.0}{kg})(\const{g}) = \qty{49.0}{N}$, nên trọng lực là $(0, \qty{-49.0}{N})$.

(b) $\mathsf{R}(25^\circ)^\mathsf{T}$ có các hàng $(\cos 25^\circ, \sin 25^\circ)$ và $(-\sin 25^\circ, \cos 25^\circ)$. Các thành phần là $-mg\sin 25^\circ = \qty{-20.7}{N}$ dọc theo $x'$, hướng xuống dốc, và $-mg\cos 25^\circ = \qty{-44.4}{N}$ dọc theo $y'$, hướng vào mặt nghiêng.

(c) $\sqrt{20{,}7^2 + 44{,}4^2}\ \mathrm{N} = \qty{49.0}{N}$. Ma trận chuyển vị của một ma trận quay là một ma trận quay, nên nó giữ nguyên độ dài.
:::

## Định thức

::: answer exr:mtx-det3
8, với các phần tử trụ 2; 2,5 và 1,6. Thể tích là 8.
:::

::: solution exr:mtx-det3
(a) $2\,(3 \times 2 - 1 \times 1) - 1\,(1 \times 2 - 1 \times 0) + 0 = 10 - 2 = 8$.

(b) Trừ $1/2$ của hàng 1 khỏi hàng 2: $(0; 2{,}5; 1)$. Trừ $1/2{,}5$ của hàng 2 mới khỏi hàng 3: $(0; 0; 1{,}6)$. Các phần tử trụ 2; 2,5 và 1,6 có tích bằng 8.

(c) Thể tích là $\lvert \det \rvert = 8$.
:::

::: answer exr:mtx-shear-reflect
(b) Các định thức là 1, $-1$ và 0. (c) $-1$.
:::

::: solution exr:mtx-shear-reflect
(a) Phép trượt đưa $\mathbf{e}_1$ tới $(1, 0)$ và $\mathbf{e}_2$ tới $(1, 1)$. Phép đối xứng gương qua đường thẳng $y = x$ đổi chỗ hai vectơ đó, nên các cột của nó là $(0, 1)$ và $(1, 0)$. Ánh xạ thứ ba đưa cả hai tới $(1; 0{,}5)$, nên các cột của nó là $(1; 0{,}5)$ và $(1; 0{,}5)$.

(b) Các định thức là $1$, $-1$ và $0$. Phép trượt giữ nguyên diện tích, phép đối xứng gương giữ nguyên diện tích và lật mặt phẳng, còn ánh xạ thứ ba ép dẹt hình vuông thành đoạn thẳng từ $(0, 0)$ đến $(2, 1)$. Phép trượt và phép đối xứng gương có ma trận nghịch đảo. Ma trận nghịch đảo của phép trượt có các cột $(1, 0)$ và $(-1, 1)$, và phép đối xứng gương là nghịch đảo của chính nó. Ánh xạ thứ ba không có ma trận nghịch đảo.

(c) $\det = 1 \times (-1) = -1$. Tích của phép đối xứng gương và phép trượt có các cột $(0, 1)$ và $(1, 1)$, và $0 \times 1 - 1 \times 1 = -1$.
:::

::: answer exr:mtx-cramer
(a) $x = 1$, $y = 2$. (b) $I_2 = (27 - 4\,\mathcal{E}_2)/11$ mA, bằng không khi $\mathcal{E}_2 = \qty{6.75}{V}$.
:::

::: solution exr:mtx-cramer
(a) $\det \mathsf{A} = 3 \times (-1) - 2 \times 1 = -5$. Khi đó $x = (7 \times (-1) - 2 \times (-1))/(-5) = 1$ và $y = (3 \times (-1) - 7 \times 1)/(-5) = 2$.

(b) Vế phải là $(9{,}0; -\mathcal{E}_2)$, nên $I_2 = (4{,}0 \times (-\mathcal{E}_2) + 3{,}0 \times 9{,}0)/11{,}0 = (27 - 4\,\mathcal{E}_2)/11$ tính bằng mA, với $\mathcal{E}_2$ tính bằng V. Nó bằng không khi $\mathcal{E}_2 = \qty{6.75}{V}$.

(c) Khi không có dòng điện qua $R_2$, $R_1$ và $R_3$ mang cùng một dòng điện $\qty{9.0}{V}/\qty{4.0}{kΩ} = \qty{2.25}{mA}$. Khi đó hiệu điện thế giữa hai đầu $R_3$ là \qty{6.75}{V}, và nguồn cân bằng với hiệu điện thế này.
:::

## Kết cấu, khớp dữ liệu và máy tính

::: answer exr:mtx-bracket
(a) $T_\mathrm{AC} = \qty{3.61}{kN}$ và $T_\mathrm{BC} = \qty{-3.00}{kN}$. (b) AC. (c) $\det = h/\sqrt{1{,}44 + h^2}$, và các lực tăng theo $1/h$.
:::

::: solution exr:mtx-bracket
(a) Lấy C làm điểm đặt của các lực. Một thanh chịu lực căng kéo C về phía đầu kia của nó. Vectơ đơn vị từ C đến A là $(-1{,}2; 0{,}80)/1{,}442 = (-0{,}832; 0{,}555)$, và từ C đến B là $(-1, 0)$. Với các lực tính bằng kN,

$$ -0.832\,T_\mathrm{AC} - T_\mathrm{BC} = 0 , \qquad 0.555\,T_\mathrm{AC} = 2.0 . $$

Vậy $T_\mathrm{AC} = \qty{3.61}{kN}$ và $T_\mathrm{BC} = \qty{-3.00}{kN}$.

(b) AC chịu lực căng, còn BC chịu lực nén: nó đẩy C ra xa tường.

(c) Với $L = \sqrt{1{,}44 + h^2}$, ma trận có các hàng $(-1{,}2/L; -1)$ và $(h/L, 0)$, và định thức của nó là $h/L$. Khi đó $T_\mathrm{AC} = 2{,}0\,L/h$ và $T_\mathrm{BC} = -2{,}4/h$. Khi $h$ tiến tới không, định thức tiến tới không và các lực tăng theo $1/h$. Tại $h = 0$, cả hai thanh nằm trên một đường thẳng, và không lực nào dọc theo chúng giữ được một tải thẳng đứng.
:::

::: answer exr:mtx-co2-quadratic
$y = 379{,}46 + 2{,}014\,x + 0{,}0196\,x^2$, với các phần dư khoảng \qty{0.44}{µmol/mol}. Tốc độ tăng là \qty{1.43}{µmol/mol} mỗi năm vào năm 1990 và \qty{2.60}{µmol/mol} mỗi năm vào năm 2020, và giá trị của năm 2025 là \qty{427.6}{µmol/mol}.
:::

::: hint exr:mtx-co2-quadratic
Với $x$ từ $-15$ đến 15, mỗi tổng của một lũy thừa lẻ của $x$ bằng không: $\sum x_i = \sum x_i^3 = 0$. Khi đó phương trình chuẩn thứ hai chỉ chứa $b$, và nó cho hệ số góc của @ex:mtx-co2. Phương trình thứ nhất và phương trình thứ ba chứa $a$ và $c$. Bạn cần $\sum x_i^2 = 2480$, $\sum x_i^4 = 356624$, và từ bộ dữ liệu, $\sum y_i = 11811{,}87$, $\sum x_i y_i = 4995{,}74$ và $\sum x_i^2 y_i = 948050{,}78$. So sánh độ phân tán của các phần dư với độ bất định \qty{0.12}{µmol/mol} của mỗi giá trị.
:::

::: answer exr:mtx-go-solver
(b) \qty{-0.573}{mA}. (c) Với $n$ lớn, thời gian tăng khoảng 8 lần mỗi khi $n$ tăng gấp đôi.
:::

::: solution exr:mtx-go-solver
(a) Chương trình tạo ma trận và vế phải của @eq:mtx-opening-system dưới dạng các slice, gọi `Solve`, rồi gọi `Residual`. Nó in ra các dòng điện vòng của @sec:mtx-elimination, từ \qty{3.589}{mA} đến \qty{6.409}{mA}, với phần dư cỡ $10^{-15}$.

(b) Các phần tử chứa $R_8$ thay đổi: $A_{33} = 1{,}5 + 1{,}0 + 2{,}2 = 4{,}7$, $A_{44} = 3{,}3 + 4{,}7 + 1{,}0 = 9{,}0$ và $A_{34} = A_{43} = -1{,}0$. Các dòng điện vòng trở thành \qty{3.714}{mA}, \qty{2.403}{mA}, \qty{4.210}{mA}, \qty{4.783}{mA} và \qty{6.479}{mA}. Bây giờ $R_8$ mang dòng $I_3 - I_4 = \qty{-0.573}{mA}$, gấp ba lần trước đây, vẫn từ mạch vòng 4 sang mạch vòng 3.

(c) Đường chéo được cộng thêm giữ cho các phần tử trụ ở xa không. Với $n$ lớn, thời gian tăng khoảng 8 lần mỗi khi $n$ tăng gấp đôi, như $n^3$ cho biết. Với $n$ nhỏ, việc khởi động chương trình và việc sao chép ma trận chiếm một phần lớn thời gian, và thời gian tăng chậm hơn.
:::

## Khi một hệ phương trình nhạy cảm

::: answer exr:mtx-near-parallel
(a) Định thức là $\varepsilon$. (c) $\delta = 0{,}001$, tức 0,05 phần trăm.
:::

::: solution exr:mtx-near-parallel
(a) $1 + 1 = 2$ và $1 + (1 + \varepsilon) = 2 + \varepsilon$. Định thức là $(1 + \varepsilon) - 1 = \varepsilon$.

(b) Trừ phương trình thứ nhất khỏi phương trình thứ hai: $\varepsilon\,y = \varepsilon + \delta$, nên $y = 1 + \delta/\varepsilon$, và $x = 2 - y = 1 - \delta/\varepsilon$.

(c) $\delta = \varepsilon = 0{,}001$. Đó là $0{,}001/2{,}001$, tức 0,05 phần trăm, của vế phải.
:::

::: answer exr:mtx-centring
(b) $a = 381{,}03$ và $b = 2{,}014$, cùng một đường thẳng. (c) $\kappa = 1170$ và 80.
:::

::: solution exr:mtx-centring
(a) Với $\sum x_i = 0$, ma trận của @eq:mtx-normal là ma trận đường chéo, với các phần tử $n$ và $\sum x_i^2$. Vậy $n a = \sum y_i$ và $b \sum x_i^2 = \sum x_i y_i$.

(b) $a = 11811{,}87/31 = 381{,}03$ và $b = 4995{,}74/2480 = 2{,}014$. Độ dốc giống như ở @ex:mtx-co2, và $381{,}03 - 15 \times 2{,}014 = 350{,}81$ là tung độ gốc khi gốc của $x$ ở năm 1990. Đó là cùng một đường thẳng, với gốc của $x$ dời đi 15 năm.

(c) Ma trận của @ex:mtx-co2 có các trị riêng 9478 và 8,1, nên $\kappa = 1170$. Ma trận đường chéo có $\kappa = 2480/31 = 80$.
:::

## Bài thực hành với mạng điện

::: answer exr:mtx-lab-analysis
(a) Cột $V/R$ của bảng. (b) Các dòng điện vòng là \qty{3.729}{mA}, \qty{2.524}{mA}, \qty{4.554}{mA}, \qty{4.772}{mA} và \qty{6.640}{mA}, và các số đọc thấp hơn từ 0,24 đến 0,51 phần trăm. (c) Mạch vòng 5 lệch \qty{0.030}{V}, các mạch vòng khác lệch \qty{0.008}{V} hoặc ít hơn; hãy đo lại cục pin.
:::

::: solution exr:mtx-lab-analysis
(a) Chẳng hạn $\qty{3.68}{V}/\qty{0.990}{kΩ} = \qty{3.717}{mA}$ với $R_1$, và $\qty{1.432}{V}/\qty{6.61}{kΩ} = \qty{0.217}{mA}$ với $R_8$.

(b) Với các giá trị đo được, đường chéo của ma trận là 6,713; 5,503; 10,301; 14,72 và 4,871. Các phần tử ngoài đường chéo là $-1{,}013$, $-4{,}71$, $-2{,}22$, $-6{,}61$, $-1{,}471$ và $-3{,}40$, ở cùng các vị trí như trong @eq:mtx-opening-system. Phép khử cho các dòng điện vòng của đáp số. Khi đó $R_8$ mang $I_4 - I_3 = \qty{0.218}{mA}$, $R_3$ mang $I_5 - I_3 = \qty{2.086}{mA}$, và cứ thế, như trong cột "Hệ". Mỗi số đọc thấp hơn hệ, trung bình 0,38 phần trăm.

(c) Quanh mạch vòng 1, $V_1 + V_6 - V_5 = 3{,}68 + 1{,}218 - 4{,}89 = \qty{0.008}{V}$. Các mạch vòng 2, 3 và 4 cho $-0{,}008$, $-0{,}002$ và \qty{-0.008}{V}. Quanh mạch vòng 5, $9{,}42 - 6{,}33 - 3{,}06 = \qty{0.030}{V}$, gần gấp bốn lần giá trị lớn nhất của các mạch vòng khác. Ở tâm, \qty{2.240}{mA} đi vào và \qty{2.240}{mA} đi ra. Hãy đo lại hiệu điện thế của cục pin, rồi $V_3$ và $V_4$.
:::

::: answer exr:mtx-lab-tolerance
(a) $-1{,}27$ phần trăm với $R_3$; $-0{,}71$ phần trăm với $R_1$, và $-0{,}47$ phần trăm trong dòng điện của $R_1$. (b) \qty{0.131}{mA} và \qty{0.248}{mA}, $-30$ và $+32$ phần trăm.
:::

::: solution exr:mtx-lab-tolerance
(a) Với $R_3 = \qty{1.515}{kΩ}$, các phần tử $A_{33}$ và $A_{55}$ tăng 0,015, và $A_{35}$ và $A_{53}$ giảm 0,015. Dòng điện trong $R_8$ giảm 1,27 phần trăm. Với $R_1 = \qty{1.01}{kΩ}$ chỉ $A_{11}$ thay đổi. Dòng điện trong $R_8$ giảm 0,71 phần trăm, và dòng điện trong $R_1$ giảm 0,47 phần trăm.

(b) Tìm dấu của độ thay đổi với mỗi điện trở như trong (a). Dòng điện trong $R_8$ giảm khi $R_1$, $R_3$, $R_5$, $R_6$ hay $R_8$ tăng và khi $R_2$, $R_4$ hay $R_7$ giảm. Với mỗi điện trở lệch 5 phần trăm theo chiều làm giảm nó, dòng điện là \qty{0.131}{mA}, thấp hơn 30 phần trăm. Theo các chiều ngược lại, nó là \qty{0.248}{mA}, cao hơn 32 phần trăm.

(c) Dòng điện trong $R_8$ là $I_4 - I_3$, hiệu của \qty{4.59}{mA} và \qty{4.41}{mA}. Một thay đổi 1 phần trăm chỉ riêng trong $I_3$, tức \qty{0.044}{mA}, bằng 23 phần trăm của hiệu. Dòng điện trong $R_1$ là dòng điện vòng $I_1$, và sai số tương đối của nó là sai số tương đối của $I_1$.
:::

::: answer exr:mtx-lab-ammeter
(a) Chỉ $A_{11}$, tăng 0,010. (b) \qty{3.589}{mA} khi không có và \qty{3.572}{mA} khi có đồng hồ, ít hơn 0,47 phần trăm. (c) Lớn bằng các độ chênh lệch của bài thực hành, nên có.
:::

::: solution exr:mtx-lab-ammeter
(a) $R_1$ chỉ nằm trong mạch vòng 1, nên đồng hồ thêm \qty{0.010}{kΩ} vào tổng quanh mạch vòng 1. Phần tử $A_{11}$ tăng từ 6,7 lên 6,71, và không phần tử nào khác thay đổi.

(b) Khi không có đồng hồ, $I_1 = \qty{3.589}{mA}$, như trong @sec:mtx-elimination. Giải lại với $A_{11} = 6{,}71$: $I_1 = \qty{3.572}{mA}$. Dòng điện ít hơn 0,47 phần trăm.

(c) Các độ chênh lệch giữa số đọc và hệ trong @lab:mtx-network là từ 0,24 đến 0,51 phần trăm. Đồng hồ ở thang đo dòng điện làm thay đổi dòng điện mà nó đo đúng cỡ đó. Vì vậy bài thực hành đo $V$ bằng vôn kế, vốn lấy ít hơn \qty{1}{µA}, và tìm $I$ bằng $V/R$.
:::
