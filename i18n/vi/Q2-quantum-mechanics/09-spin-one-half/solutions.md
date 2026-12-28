---
title: Lời giải
source: content/Q2-quantum-mechanics/09-spin-one-half/solutions.md
source_hash: "d95a0119"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spn-two-numbers
1. Danh sách ấy là $\lvert{-x}\rangle$, nên nam châm dọc theo $x$ chắc chắn cho $-\frac12\hbar$. Nam châm dọc theo $z$ cho cả hai kết quả với xác suất $\frac12$.
2. Hai danh sách đầu. Nhân $(1, i)$ với $i$, bạn được $(i, -1)$. Danh sách thứ ba là $\lvert{-y}\rangle$.
3. $180°$. Lên và xuống loại trừ nhau.
:::

::: answer chk:spn-pauli
1. $\hat{\sigma}_x$ cho $(0, 1)$, còn $\hat{\sigma}_y$ cho $(0, i)$. Cả hai đều là $\lvert{-z}\rangle$, vì hệ số chung $i$ không tạo ra khác biệt nào.
2. $\hat{\sigma}_x\hat{\sigma}_y = i\,\hat{\sigma}_z$, và $\hat{\sigma}_z$ có bình phương bằng 1. Vậy tích là con số $i$.
3. Các giá trị là 7 và 1. Giá trị 7 là chắc chắn ở trạng thái $\lvert{+x}\rangle$.
:::

::: answer chk:spn-directions
1. Một nửa của góc là $60°$, nên danh sách là $(0{,}500;\ 0{,}866)$. Xác suất của $+\frac12\hbar$ là 0,25, còn của $-\frac12\hbar$ là 0,75.
2. $\frac12$. Không cần danh sách nào, vì góc giữa hai hướng là $90°$.
3. Nó là $+0{,}8$ hoặc $-0{,}8$. Ba giá trị trung bình là các thành phần của một mũi tên dài 1, và $0{,}6^2 + 0{,}8^2 = 1$.
:::

::: answer chk:spn-filters
1. Hai bước, mỗi bước $60°$ với tỉ lệ 0,75. Cả hai bước cho 0,5625.
2. Nếu chùm $-x$ bị chặn, mọi nguyên tử đi qua với $\lvert{+x}\rangle$. Nếu chùm $+x$ bị chặn, không có gì đi ra.
3. 50 và 50. Dấu vết vẫn ở đó, dù có ai nhìn nó hay không.
:::

::: answer chk:spn-field
1. $\qty{28.0}{GHz/T} \times \qty{0.34}{T} = \qty{9.52}{GHz}$, một vi sóng.
2. Nó không chuyển động chút nào. Đây là một trạng thái có một năng lượng xác định, và nó chỉ có một kim.
3. Các tốc độ quay là $\qty{28.0}{GHz/T}$ và $\qty{42.6}{MHz/T}$, nên electron quay nhanh gấp khoảng 660 lần. Hai giá trị $\gamma$ trái dấu, nên chúng quay ngược chiều nhau.
:::

::: answer chk:spn-full-turn
1. Có. Mỗi vòng cho thừa số $-1$, quanh trục nào cũng vậy, và $(-1)(-1) = 1$.
2. $P_1 = \frac12(1 + \cos 60°) = 0{,}75$. Máy đếm thứ hai không nhận được gì ở $0°$, $720°$, $1440°$ và cứ thế.
3. Giống như khi không có từ trường nào. Cả hai phần đều có thừa số $-1$, nên đó là một dấu chung.
:::

::: answer chk:spn-two-spins
1. Trạng thái triplet. Đó là tổng của $\lvert 1, 1\rangle$ và $\lvert 1, -1\rangle$, và cả hai đều có spin toàn phần bằng 1.
2. $P_{++} = \frac12\sin^2 30° = 0{,}125$, vậy khoảng 125 trong 1000 cặp.
3. $\frac12$. Tích trong với singlet là $1/\sqrt2$.
:::

::: answer chk:spn-space
1. 0,36, ở mọi vị trí mà bạn có thể gặp nguyên tử.
2. $2 \times 3^2 = 18$.
3. Hãy nhập hai chùm lại thật chính xác, không để lại dấu vết nào của đường đi, rồi hỏi dọc theo $x$. Nếu mỗi nguyên tử hoặc hướng lên hoặc hướng xuống, nam châm dọc theo $x$ sẽ cho một nửa và một nửa. Thực tế lần nào nó cũng cho câu trả lời cũ.
:::

::: answer chk:spn-belt
1. Không. Còn lại một vòng, mà 1 là số lẻ.
2. Vào chiếc khoá. Trên đường đi nó không được quay, nên hãy theo dõi mũi tên trên nó.
3. $(-1)^5 = -1$.
:::

## Bài tập

::: answer exr:spn-two-lists
(a) 0,36 và 0,64 cho cả hai. (b) 0,98 cho spin thứ nhất và 0,50 cho spin thứ hai. (c) 0,50 và 0,02. (d) Có.
:::

::: solution exr:spn-two-lists
(a) $+\frac12\hbar$ có xác suất $0{,}6^2 = 0{,}36$, còn $-\frac12\hbar$ có $0{,}8^2 = 0{,}64$. Ở đây thừa số $-i$ không có ảnh hưởng gì.

(b) Tích trong của $\lvert{+x}\rangle$ với danh sách thứ nhất là $(0{,}6 + 0{,}8)/\sqrt2 = 0{,}990$, và xác suất là 0,98. Với danh sách thứ hai, nó là $(0{,}6 - 0{,}8i)/\sqrt2$. Bình phương độ lớn của nó là $(0{,}36 + 0{,}64)/2 = 0{,}50$.

(c) Bra của $\lvert{+y}\rangle$ có các số $(1, -i)/\sqrt2$. Danh sách thứ nhất cho $(0{,}6 - 0{,}8i)/\sqrt2$, nên lại được 0,50. Danh sách thứ hai cho $(0{,}6 - i \cdot (-0{,}8i))/\sqrt2 = (0{,}6 - 0{,}8)/\sqrt2$. Bình phương của nó là 0,02.

(d) Có. Hãy xoay nam châm dọc theo $x$. Loại này đi lên trong 98 trên 100 lần, còn loại kia trong 50 trên 100 lần. Một nguyên tử riêng lẻ thì không cho bạn biết chắc.
:::

::: answer exr:spn-bars
(a) $(0{,}707;\ 0{,}424 + 0{,}566i)$. (b) $(0{,}949;\ 0{,}316)$. (c) Mũi tên của các giá trị trung bình sẽ dài quá. (d) Không. Các nguyên tử không có chung một trạng thái.
:::

::: solution exr:spn-bars
Mỗi giá trị trung bình là $2P - 1$, theo đơn vị $\frac12\hbar$.

(a) Các trung bình là 0,6; 0,8 và 0. Trung bình dọc theo $z$ bằng không, nên cả hai số có độ lớn 0,707. Góc giữa hai kim có $\cos\phi = 0{,}6$ và $\sin\phi = 0{,}8$, nên $\phi = 53{,}1°$. Danh sách là $(0{,}707;\ 0{,}707 \times (0{,}6 + 0{,}8i))$.

(b) Các trung bình là 0,6; 0 và 0,8. $|a|^2 = 0{,}9$ và $|b|^2 = 0{,}1$, nên các độ lớn là 0,949 và 0,316. Trung bình dọc theo $y$ bằng không, nên $\phi$ là $0°$ hoặc $180°$. Trung bình dọc theo $x$ dương, nên $\phi = 0$. Kiểm tra: $2 \times 0{,}949 \times 0{,}316 = 0{,}60$.

(c) Các trung bình là 0,8; 0 và 0,8. Với một danh sách, bình phương của ba trung bình cộng lại bằng 1, theo @eq:spn-mean-arrow. Ở đây tổng là 1,28.

(d) Cả ba trung bình đều bằng không. Không mũi tên nào dài 1 mà có tính chất ấy, nên không có danh sách nào. Mỗi nguyên tử có thể có một trạng thái, nhưng chùm là một hỗn hợp gồm những nguyên tử ở các trạng thái khác nhau. Một danh sách mô tả những nguyên tử đã được chuẩn bị theo cùng một cách, chẳng hạn bằng một bộ lọc.
:::

::: answer exr:spn-fourth-axis
(a) Nó sẽ cần $\cos\phi = 0$ và $\sin\phi = 0$. (b) Xác suất dọc theo $z$ phải là $\frac12$. (c) Hai. (d) Không hướng nào vuông góc với cả ba trục.
:::

::: solution exr:spn-fourth-axis
(a) Xác suất dọc theo $x$ là $\frac12(1 + \cos\phi)$, như trong @der:spn-y. Tích trong với $\lvert{+y}\rangle$ là $\frac12(1 - i\,e^{i\phi})$, và bình phương độ lớn của nó là $\frac12(1 + \sin\phi)$. Cả hai phải bằng $\frac12$. Vậy $\cos\phi = 0$ và $\sin\phi = 0$. Nhưng $\cos^2\phi + \sin^2\phi = 1$.

(b) Xác suất $\frac12$ dọc theo $z$ cho cả hai số độ lớn $1/\sqrt2$. Có thể làm cho số thứ nhất là số thực, vì pha chung không tính.

(c) Hai. Bên cạnh $\pm z$, chỉ $e^{i\phi} = \pm1$ là số thực. Đó là cặp $\pm x$.

(d) Xác suất $\frac12$ có nghĩa là hai hướng vuông góc. Trong không gian không có hướng thứ tư nào vuông góc với $x$, $y$ và $z$.
:::

::: answer exr:spn-read-table
(a) $c_0 = 2$ và $\mathbf{c} = (3, 4, 0)$. (b) 7 và $-3$. (c) $(1;\ 0{,}6 + 0{,}8i)/\sqrt2$. (d) 2.
:::

::: solution exr:spn-read-table
(a) Cả hai số trên đường chéo là 2, nên $c_0 = 2$ và $c_z = 0$. Số ở góc dưới bên trái là $c_x + ic_y = 3 + 4i$.

(b) Mũi tên có độ dài 5. Các giá trị là $2 + 5 = 7$ và $2 - 5 = -3$.

(c) Giá trị lớn hơn ứng với một spin dọc theo mũi tên. Nó nằm trên xích đạo, $\theta = 90°$, và $e^{i\phi} = 0{,}6 + 0{,}8i$. Theo @eq:spn-n-state, danh sách là $(1;\ 0{,}6 + 0{,}8i)/\sqrt2$. Thử hàng thứ nhất: $2 + (3 - 4i)(0{,}6 + 0{,}8i) = 2 + 5 = 7$.

(d) Trung bình ở $\lvert{+z}\rangle$ là số ở góc trên bên trái, tức là 2. Mỗi kết quả riêng lẻ là 7 hoặc $-3$, mỗi giá trị với xác suất $\frac12$.
:::

::: answer exr:spn-two-arrows
(b) Con số $|\mathbf{a}|^2$. (c) Khi hai hướng trùng nhau hoặc ngược nhau. (d) Khi hai hướng vuông góc.
:::

::: solution exr:spn-two-arrows
(a) Hãy nhân ra. Có chín số hạng. Ba số hạng có hai ma trận giống nhau cho $a_xb_x + a_yb_y + a_zb_z = \mathbf{a}\cdot\mathbf{b}$. Các số hạng có $\hat{\sigma}_x\hat{\sigma}_y$ và $\hat{\sigma}_y\hat{\sigma}_x$ cho $(a_xb_y - a_yb_x)\,i\,\hat{\sigma}_z$. Biểu thức trong ngoặc là thành phần dọc theo $z$ của $\mathbf{a}\times\mathbf{b}$. Bốn số hạng còn lại cho các thành phần dọc theo $x$ và $y$ theo cùng cách ấy.

(b) $\mathbf{a}\times\mathbf{a} = 0$, nên bình phương là con số $|\mathbf{a}|^2$. Đó là @der:spn-arrow-value.

(c) Khi đổi thứ tự, tích có hướng đổi dấu, còn tích vô hướng thì không. Vậy các toán tử giao hoán nếu $\mathbf{a}\times\mathbf{b} = 0$. Khi đó hai mũi tên nằm trên cùng một đường thẳng.

(d) Nếu $\mathbf{a}\cdot\mathbf{b} = 0$, chỉ còn phần có tích có hướng, và phần này đổi dấu.
:::

::: answer exr:spn-circuit
(a) $2\sqrt{c_x^2 + c_z^2}/h$. (b) $\qty{5.4}{GHz}$. (c) $\qty{1.9}{GHz}$. (d) $\qty{2.8}{\micro A}$. (e) Mỗi chiều với xác suất $\frac12$.
:::

::: solution exr:spn-circuit
(a) Theo @eq:spn-values, các mức là $c_0 \pm |\mathbf{c}|$. Khoảng cách giữa chúng là $2|\mathbf{c}|$, viết thành tần số là $2\sqrt{c_x^2 + c_z^2}/h$.

(b) Ở $x = 0$, phần $c_z$ bằng không. Điểm thấp nhất của đường cong là $2|c_x|/h = \qty{5.4}{GHz}$.

(c) Ở $x = \qty{6}{\micro A}$, khoảng cách vào khoảng $\qty{12.6}{GHz}$. Vậy $2c_z/h = \sqrt{12{,}6^2 - 5{,}4^2} = \qty{11.4}{GHz}$. Mỗi micrôampe ứng với $\qty{1.9}{GHz}$.

(d) $1{,}9\,x = 5{,}4$ cho $x = \qty{2.8}{\micro A}$. Khoảng cách ở đó là $5{,}4 \times \sqrt2 = \qty{7.6}{GHz}$.

(e) Mũi tên hướng dọc theo $x$, nên trạng thái dưới là $\lvert{+x}\rangle$ hoặc $\lvert{-x}\rangle$, tuỳ trạng thái nào có năng lượng thấp hơn. Cả hai biên độ có cùng độ lớn. Bạn gặp mỗi chiều trong một nửa số phép đo, dù năng lượng là xác định.
:::

::: answer exr:spn-there-and-back
(a) $(1;\ 0{,}5 + 0{,}866i)/\sqrt2$. (b) $\theta = 106{,}3°$, $\phi = 180°$. (c) Dọc theo $-y$. (d) $(1;\ -0{,}5 - 0{,}866i)/\sqrt2$.
:::

::: solution exr:spn-there-and-back
(a) Một nửa của $\theta$ là $45°$. Vậy cả hai độ lớn là $1/\sqrt2$, và $e^{i\,60°} = 0{,}5 + 0{,}866i$.

(b) $\cos\frac{\theta}{2} = 0{,}6$ cho $\frac{\theta}{2} = 53{,}1°$ và $\theta = 106{,}3°$. Dấu trừ của số thứ hai là pha $180°$. Spin chỉ về phía $-x$ và chúi xuống $16{,}3°$ dưới xích đạo.

(c) Hãy tách thừa số $i$ ra: $(i, 1) = i\,(1, -i)$. Đó là $\lvert{-y}\rangle$.

(d) Hướng ngược lại có $\theta = 90°$ và $\phi = 240°$. Tích trong của hai trạng thái là $\frac12\bigl(1 + e^{-i\,60°}e^{i\,240°}\bigr) = \frac12(1 - 1) = 0$.
:::

::: answer exr:spn-globe
(a) $69°$ và $41°$. (b) Trên xích đạo. (c) $83°$. (d) 0,56.
:::

::: solution exr:spn-globe
(a) $\theta$ đếm từ Bắc Cực, nên là $90° - 21° = 69°$ và $90° - 49° = 41°$. Hà Nội có danh sách $(0{,}824;\ 0{,}566\,e^{i\,106°})$. Paris có $(0{,}937;\ 0{,}350\,e^{i\,2°})$.

(b) Trên xích đạo, nơi $\cos\theta = 0$. Singapore ở gần đó.

(c) Với các vĩ độ $\beta_1$ và $\beta_2$, tích vô hướng là
$$ \sin\beta_1\sin\beta_2 + \cos\beta_1\cos\beta_2\cos(\phi_1 - \phi_2) = 0.270 + 0.934 \times 0.656 \times \cos 104° = 0.122 . $$
Đó là cosin của $83°$.

(d) Theo @eq:spn-two-directions, xác suất là $\frac12(1 + 0{,}122) = 0{,}56$.
:::

::: answer exr:spn-three-rows
(a) 0,81. (b) 0,25. (c) 0. (d) 0,41.
:::

::: solution exr:spn-three-rows
(a) Ba bước, mỗi bước $30°$. Mỗi bước có tỉ lệ $\cos^2 15° = 0{,}933$, và $0{,}933^3 = 0{,}81$.

(b) Hai bước $90°$ cho $0{,}5^2 = 0{,}25$.

(c) Bước đầu tiên, $180°$, chặn hết. Bộ lọc cuối có hướng của bộ lọc đầu, nhưng không có gì đến được đó.

(d) Bộ lọc đầu cho qua một nửa số nguyên tử từ lò. Vậy $0{,}5 \times 0{,}81 = 0{,}41$.
:::

::: answer exr:spn-which-row
(a) Đường 1 là của $180°$, đường 2 của $90°$, đường 3 của $0°$. (c) $45°$. (d) $60°$ và 0,56.
:::

::: solution exr:spn-which-row
(a) Ở $\beta = 0$, bộ lọc ở giữa giống hệt bộ lọc đầu, nên chỉ bước cuối là quan trọng. Nó cho 0 với $180°$, 0,5 với $90°$ và 1 với $0°$. Đó là các đường cong 1, 2 và 3.

(b) Tỉ lệ là $\cos^2\frac{\beta}{2}$ của bước thứ nhất nhân với tỉ lệ của bước thứ hai. Với $0°$, đó là $\cos^4\frac{\beta}{2}$. Với $90°$, đó là $\cos^2\frac{\beta}{2}\cos^2\frac{90° - \beta}{2}$. Với $180°$, đó là $\cos^2\frac{\beta}{2}\sin^2\frac{\beta}{2} = \frac14\sin^2\beta$.

(c) Góc tốt nhất là $45°$, với 0,73. Khi đó hai bước lớn bằng nhau. Nếu bước này nhỏ đi một chút, bước kia lớn thêm đúng góc ấy. Góc càng lớn thì cosin giảm càng nhanh, nên bạn mất nhiều hơn được.

(d) Ở giữa vẫn là tốt nhất, $\beta = 60°$. Cả hai bước có tỉ lệ $\cos^2 30° = 0{,}75$, và $0{,}75^2 = 0{,}56$. Không có bộ lọc ở giữa thì chỉ $\cos^2 60° = 0{,}25$ đi qua.
:::

::: answer exr:spn-real-filters
(b) Khoảng 247. (c) Khoảng 16. (d) 0,73.
:::

::: solution exr:spn-real-filters
(a) Với một góc nhỏ $\epsilon$ tính bằng radian, $\cos^2\epsilon \approx 1 - \epsilon^2$. Ở đây $\epsilon = \pi/2N$. Mỗi bước mất $\pi^2/4N^2$, và $N$ bước mất khoảng $\pi^2/4N$.

(b) $\pi^2/4N = 0{,}01$ cho $N = 247$.

(c) Bây giờ tổng phần mất đi vào khoảng $\pi^2/4N + 0{,}01\,N$. Phần đầu giảm theo $N$, còn phần sau tăng. Tổng nhỏ nhất khi hai phần bằng nhau: $N^2 = \pi^2/0{,}04 = 247$, nên $N \approx 16$.

(d) $\bigl(\cos^2\frac{90°}{16}\bigr)^{16} \times 0{,}99^{16} = 0{,}857 \times 0{,}851 = 0{,}73$. Thêm bộ lọc không phải lúc nào cũng tốt hơn.
:::

::: hint exr:spn-longer-way
Hãy viết $\lvert{+z}\rangle$ qua hai trạng thái dọc theo $x$. Nhân một trong hai với $e^{i\delta}$, rồi trở về cơ sở dọc theo $z$. Với câu (c), trước hết hãy tách pha $e^{i\delta/2}$ ra.
:::

::: answer exr:spn-longer-way
(a) $\frac12(1 + e^{i\delta},\; 1 - e^{i\delta})$. (b) $\sin^2\frac{\delta}{2}$; nửa bước sóng. (c) Trong mặt phẳng của $y$ và $z$, ở góc $\delta$ tính từ $z$, về phía $-y$. (d) 50 và 50.
:::

::: solution exr:spn-longer-way
(a) Theo @eq:spn-x, $\lvert{+z}\rangle = (\lvert{+x}\rangle + \lvert{-x}\rangle)/\sqrt2$. Sau nam châm thứ hai, trạng thái là $(\lvert{+x}\rangle + e^{i\delta}\lvert{-x}\rangle)/\sqrt2$. Với danh sách của hai trạng thái, đó là $\frac12(1 + e^{i\delta},\; 1 - e^{i\delta})$.

(b) Xác suất là $\frac14\,|1 - e^{i\delta}|^2 = \frac12(1 - \cos\delta) = \sin^2\frac{\delta}{2}$. Nó bằng 1 khi $\delta = 180°$. Con đường phải dài hơn nửa bước sóng, hoặc $1\frac12$, $2\frac12$ bước sóng, và cứ thế.

(c) Hãy tách $e^{i\delta/2}$ ra. Số thứ nhất là $\frac12(e^{-i\delta/2} + e^{i\delta/2}) = \cos\frac{\delta}{2}$. Số thứ hai là $\frac12(e^{-i\delta/2} - e^{i\delta/2}) = -i\sin\frac{\delta}{2}$. So với @eq:spn-n-state: $\theta = \delta$ và $\phi = -90°$. Mũi tên bắt đầu ở $+z$, chạy về phía $-y$ rồi đến $-z$. Nó quay quanh trục $x$. Vậy một con đường dài hơn cho một trong hai chùm làm quay spin.

(d) Trung bình của $\sin^2\frac{\delta}{2}$ trên mọi $\delta$ là $\frac12$. Nam châm cuối cho 50 và 50, như thể một máy đếm đã ghi lại đường đi. Ở đây không có gì ghi lại cả. Nhưng với một chùm có nhiều bước sóng, kết quả trông giống hệt.
:::

::: answer exr:spn-scanner
(a) $\qty{128}{MHz}$. (b) $\qty{5.3e-7}{eV}$ và $\qty{2.3}{m}$. (c) Khoảng 10.
:::

::: solution exr:spn-scanner
(a) $\qty{42.6}{MHz/T} \times \qty{3.0}{T} = \qty{128}{MHz}$.

(b) $\Delta E = h\nu = \qty{4.136e-15}{eV.s} \times \qty{1.28e8}{Hz} = \qty{5.3e-7}{eV}$. Bước sóng là $c/\nu = \qty{2.3}{m}$, dài hơn chiều cao của hầu hết bệnh nhân.

(c) Tỉ số $\Delta E/k_\mathrm{B}T$ là $2{,}0 \times 10^{-5}$, nên số proton ở mức trên bằng $1 - 2{,}0 \times 10^{-5}$ nhân với số ở mức dưới. Mỗi mức chứa khoảng nửa triệu proton. Phần chênh lệch là nửa triệu nhân với $2{,}0 \times 10^{-5}$, tức là khoảng 10.

(d) Nước chiếm khoảng 60 phần trăm cơ thể. Vậy nước trong một gam của cơ thể chứa khoảng $4 \times 10^{22}$ proton. Mười trong mỗi triệu proton làm thành $4 \times 10^{17}$ proton trong một gam. Mômen từ của chúng cộng lại cho một tín hiệu mà một cuộn dây thu được.
:::

::: answer exr:spn-bl
(a) 6,6. (b) Khoảng $24°$. (c) $\qty{0.10}{\micro T}$.
:::

::: solution exr:spn-bl
(a) Trong một giây, spin quay $\qty{29.2}{MHz/T} \times \qty{50}{\micro T} = 1460$ vòng. Chuyến bay kéo dài $\qty{10}{m}/\qty{2200}{m/s} = \qty{4.5}{ms}$. Vậy spin quay 6,6 vòng.

(b) Neutron chậm hơn bay lâu hơn 1 phần trăm. Nó quay thêm 0,066 vòng, tức là $24°$.

(c) $5°$ là $\frac{1}{72}$ vòng. Từ trường chỉ được bằng giá trị cũ chia cho $6{,}6 \times 72 = 477$, tức là $\qty{50}{\micro T}/477 = \qty{0.10}{\micro T}$. Có những căn phòng như thế. Tường của chúng làm bằng một kim loại dẫn từ trường đi vòng quanh phòng.
:::

::: answer exr:spn-read-precession
(a) Khoảng $\qty{0.74}{\micro s}$; muon. (b) $40°$ hoặc $140°$. (c) $-60°$. (d) Một nam châm dọc theo $z$.
:::

::: solution exr:spn-read-precession
(a) Các chỗ thấp nhất nằm ở 0,25, 0,98 và $\qty{1.72}{\micro s}$. Một vòng mất $\qty{0.74}{\micro s}$, nên tần số quay là $\qty{1.35}{MHz}$. Chia cho $\qty{10}{mT}$: $\qty{135}{MHz/T}$. Đó là muon. Để quay một vòng, proton cần $\qty{2.3}{\micro s}$, neutron cần $\qty{3.4}{\micro s}$, còn electron chỉ cần $\qty{3.6}{ns}$.

(b) Tỉ lệ là $\frac12(1 + \sin\theta\cos\phi)$. Nó dao động giữa 0,18 và 0,82, nên $\sin\theta = 0{,}64$. Từ đó $\theta = 40°$ hoặc $140°$.

(c) Chấm đầu tiên ở 0,66, nên $\cos\phi_0 = 0{,}32/0{,}64 = 0{,}5$ và $\phi_0 = \pm60°$. Với $\gamma$ dương, góc giảm theo thời gian, $\phi = \phi_0 - \omega_\mathrm{L}t$. Nếu bắt đầu từ $+60°$, trước tiên nó sẽ đi về $0°$, và tỉ lệ sẽ tăng. Ở đây tỉ lệ giảm, nên $\phi_0 = -60°$. Sau một phần ba vòng, $\phi$ là $-180°$, và ở đó tỉ lệ thấp nhất.

(d) Một nam châm dọc theo $z$. Nó cho $+\frac12\hbar$ với xác suất $\cos^2 20° = 0{,}88$ nếu góc là $40°$, và với xác suất 0,12 nếu góc là $140°$.
:::

::: answer exr:spn-tilted-field
(a) Dọc theo $+x$. (d) Chỉ với $\beta = 90°$.
:::

::: solution exr:spn-tilted-field
(a) Mũi tên giữ nguyên góc $45°$ với từ trường. Sau nửa vòng, nó ở phía bên kia của từ trường, và đó chính là hướng $+x$.

(b) Với $180°$, toán tử là $-i\,\hat{\sigma}_{\mathbf{n}}$, trong đó $\hat{\sigma}_{\mathbf{n}} = (\hat{\sigma}_x + \hat{\sigma}_z)/\sqrt2$. $\hat{\sigma}_x$ biến $(1, 0)$ thành $(0, 1)$, còn $\hat{\sigma}_z$ giữ nguyên nó. Kết quả là $-i\,(1, 1)/\sqrt2$, tức là $\lvert{+x}\rangle$ với một thừa số chung.

(c) Bây giờ $\hat{\sigma}_{\mathbf{n}} = \sin\beta\,\hat{\sigma}_x + \cos\beta\,\hat{\sigma}_z$. Trong @eq:spn-turn, chỉ phần có $\hat{\sigma}_x$ dẫn từ $\lvert{+z}\rangle$ đến $\lvert{-z}\rangle$. Biên độ là $-i\sin\beta\sin\frac{\alpha}{2}$ với $\alpha = \omega_\mathrm{L}t$. Hãy bình phương độ lớn của nó.

(d) Giá trị lớn nhất là $\sin^2\beta$. Nó chỉ bằng 1 khi $\beta = 90°$, tức là khi từ trường vuông góc với spin. Một từ trường có một phần dọc theo spin không bao giờ lật ngược được spin hoàn toàn.
:::

::: answer exr:spn-plate
(a) Bị xoắn, với khuỷu tay chỉ lên trên. (b) Như lúc đầu. (d) Nó nhận thừa số $-1$, rồi $+1$.
:::

::: solution exr:spn-plate
(a) Chiếc đĩa đã trở về, nhưng cánh tay bạn bị xoắn, và khuỷu tay chỉ lên trên. Bạn không thể làm nó thẳng ra mà không xoay đĩa.

(b) Vòng xoắn đã mất, và cánh tay trở lại như cũ. Chiếc đĩa đã quay hai vòng trọn vẹn theo cùng một chiều.

(c) Vai bạn là quyển sách, cánh tay là thắt lưng, và bàn tay cầm đĩa là khoá.

(d) Sau vòng thứ nhất, trạng thái có thừa số $-1$, và sau vòng thứ hai là $+1$.
:::

::: answer exr:spn-which-neutron
(a) Ở $\qty{2.4e-4}{T.m}$, góc $720°$. (b) $\qty{3500}{m/s}$ và $\qty{0.113}{nm}$. (c) $\qty{0.057}{nm}$.
:::

::: solution exr:spn-which-neutron
(a) Các chấm trở lại 1 ở $B\ell = \qty{2.4e-4}{T.m}$. Theo @eq:spn-paths, đó là $\alpha = 720°$.

(b) Một vòng cần $\qty{1.2e-4}{T.m}$. Theo @eq:spn-angle, $v = \qty{29.2}{MHz/T} \times \qty{1.2e-4}{T.m} = \qty{3500}{m/s}$. Bước sóng là $h/(mv) = \qty{0.113}{nm}$.

(c) Bạn ấy coi $\qty{2.4e-4}{T.m}$ là một vòng. Khi đó vận tốc gấp đôi, $\qty{7000}{m/s}$, và bước sóng còn một nửa, $\qty{0.057}{nm}$.

(d) Hãy đo bước sóng mà không dùng đến spin. Cho chùm đi đến một tinh thể có khoảng cách giữa các mặt đã biết, rồi tìm góc mà ở đó nó bị phản xạ. Bạn cũng có thể đo vận tốc bằng thời gian bay.
:::

::: hint exr:spn-no-repair
Với câu (a), hãy ghi lại mỗi nửa vòng làm gì với dấu của $x$, $y$ và $z$. Với câu (c), hãy dùng $\hat{\sigma}_y\hat{\sigma}_x = -i\,\hat{\sigma}_z$ từ @eq:spn-products.
:::

::: answer exr:spn-no-repair
(b) $+1$ hoặc $-1$. (c) $\lambda_z$ sẽ phải là $+i$ hoặc $-i$.
:::

::: solution exr:spn-no-repair
(a) Nửa vòng quanh $x$ biến $(x, y, z)$ thành $(x, -y, -z)$. Nửa vòng quanh $y$ đổi dấu số thứ nhất và số thứ ba, nên kết quả là $(-x, -y, z)$. Đó là nửa vòng quanh $z$.

(b) $\hat{U}_x^2 = \lambda_x^2\,\hat{\sigma}_x^2 = \lambda_x^2$. Nó phải bằng 1, nên $\lambda_x = \pm1$. Với hai thừa số kia cũng vậy.

(c) $\hat{U}_y\hat{U}_x = \lambda_x\lambda_y\,\hat{\sigma}_y\hat{\sigma}_x = -i\,\lambda_x\lambda_y\,\hat{\sigma}_z$. Tích này là $\hat{U}_z$ nếu $\lambda_z = -i\,\lambda_x\lambda_y$. Với các giá trị của câu (b), vế phải là $+i$ hoặc $-i$. Nhưng theo câu (b), $\lambda_z$ là $+1$ hoặc $-1$. Không thể có cả hai cùng một lúc.

(d) Với $-i$ ở cả ba chỗ, mỗi bình phương là $-1$, và $\hat{U}_y\hat{U}_x = -\hat{U}_z$. Các toán tử chỉ đi theo các phép quay của mũi tên sai khác một dấu. Bạn có thể đẩy cái dấu này từ chỗ này sang chỗ khác. Bạn không thể bỏ nó đi ở mọi chỗ.
:::

::: answer exr:spn-total
(a) $(\cos\frac{\vartheta}{2};\ \sin\frac{\vartheta}{2};\ 0;\ 0)$. (c) $180°$, với $\frac12$. (d) Một phần tư số cặp.
:::

::: solution exr:spn-total
(a) Spin thứ nhất có danh sách $(1, 0)$ và spin thứ hai có danh sách $(\cos\frac{\vartheta}{2}, \sin\frac{\vartheta}{2})$. Hãy nhân chúng với nhau. Theo thứ tự $++$, $+-$, $-+$, $--$, các biên độ là $\cos\frac{\vartheta}{2}$, $\sin\frac{\vartheta}{2}$, 0 và 0.

(b) Tích trong với singlet (@eq:spn-singlet) là $\frac{1}{\sqrt2}\sin\frac{\vartheta}{2}$. Bình phương của nó là $\frac12\sin^2\frac{\vartheta}{2} = \frac14(1 - \cos\vartheta)$.

(c) Ở $180°$, nó bằng $\frac12$. Khi đó cặp ở trạng thái $\lvert{+}{-}\rangle$, và trạng thái này là $(\lvert 1, 0\rangle + \lvert 0, 0\rangle)/\sqrt2$. Trong singlet, không spin nào có hướng riêng của mình. Vậy hai spin mà mỗi spin có một hướng không bao giờ có thể là một singlet thuần tuý.

(d) Trung bình của $\cos\vartheta$ trên mọi hướng bằng không, nên xác suất là $\frac14$. Bạn cũng thấy được điều này mà không cần tính: có bốn trạng thái cơ sở, và một trong số đó là singlet.
:::

::: answer exr:spn-three-sources
(a) Như nhau: một spin đi qua và spin kia bị chặn. (b) 1 là nguồn của $\lvert 1, 0\rangle$, 2 là nguồn có đồng xu, 3 là nguồn singlet. (c) $\frac12$ với $\lvert 1, 0\rangle$, $\frac14$ với đồng xu và 0 với singlet. (d) Nguồn thứ ba.
:::

::: solution exr:spn-three-sources
(a) Ở cả ba nguồn, dọc theo $z$ một spin hướng lên và spin kia hướng xuống, mỗi thứ tự chiếm một nửa số lần. Hai bộ lọc không bao giờ cho cả hai đi qua. Phép đo này không phân biệt được các nguồn.

(b) Ở mỗi nguồn, spin bên trái đi qua với xác suất $\frac12$. Sau đó hãy nhìn spin bên phải. Với singlet, nó ở trạng thái $\lvert{-x}\rangle$. Với $\lvert 1, 0\rangle$, tích trong với $\lvert{+x}\rangle$ ở bên trái để lại $\lvert{+}\rangle + \lvert{-}\rangle$ ở bên phải, và đó là $\lvert{+x}\rangle$. Với đồng xu, nó là $\lvert{+z}\rangle$ hoặc $\lvert{-z}\rangle$, thường xuyên như nhau. Góc từ bộ lọc bên phải đến $+x$ là $90° - \beta$. Vậy
$$ P_{++} = \tfrac14(1 - \sin\beta) , \qquad \tfrac14(1 + \sin\beta) , \qquad \tfrac14 $$
với singlet, với $\lvert 1, 0\rangle$ và với đồng xu. Đó là các đường cong 3, 1 và 2.

(c) Thay $\sin 90° = 1$: 0, $\frac12$ và $\frac14$.

(d) Nguồn thứ ba. Ở đó, mỗi spin có hướng của mình ngay từ đầu. Với một singlet, hai kết quả dọc theo $x$ cũng ngược nhau, còn với đồng xu thì chúng không liên quan gì đến nhau.
:::

::: answer exr:spn-short-arrow
(a) 0,36. (b) $0{,}48\,s\,\hbar$, 0 và $-0{,}14\,\hbar$. (c) 1, 0,56 và 0,28, theo đơn vị $\frac12\hbar$. (d) Chỉ với $s = 1$.
:::

::: solution exr:spn-short-arrow
(a) $0{,}6^2 = 0{,}36$, vì $f$ đã chuẩn hoá.

(b) Theo @eq:spn-overlap, $\langle S_x\rangle = \hbar \times 0{,}6 \times 0{,}8 \times s = 0{,}48\,s\,\hbar$. Với $S_y$, cần đến phần ảo của cùng tích phân ấy, và nó bằng không. $\langle S_z\rangle = \frac12\hbar\,(0{,}36 - 0{,}64) = -0{,}14\,\hbar$.

(c) Theo đơn vị $\frac12\hbar$, độ dài là $\sqrt{(0{,}96\,s)^2 + 0{,}28^2}$. Kết quả là 1,00, 0,56 và 0,28.

(d) Một spin chỉ về một hướng nào đó có mũi tên dài bằng 1 (@eq:spn-mean-arrow). Vậy điều ấy chỉ đúng với $s = 1$, khi $f$ và $g$ là cùng một hàm. Trong các trường hợp khác, spin gắn với vị trí. Cả nguyên tử thì có một trạng thái xác định, nhưng spin của nó không có danh sách riêng. Nó giống như một spin của singlet.
:::

::: hint exr:spn-overlap
Đường cong hình chuông có độ rộng $\sigma$ là $e^{-z^2/2\sigma^2}/(\sigma\sqrt{2\pi})$, và căn của nó có $e^{-z^2/4\sigma^2}$. Với câu (a), hãy cộng hai số mũ rồi xếp theo luỹ thừa của $z$. Với câu (b), bạn được dùng kết quả sau: trung bình của $\cos\kappa z$ trên đường cong hình chuông là $e^{-\kappa^2\sigma^2/2}$.
:::

::: answer exr:spn-overlap
(c) $\qty{0.57}{ns}$ và $1{,}7 \times 10^{-9}$; chuyển động quay. (d) $\qty{4.0}{\micro m}$.
:::

::: solution exr:spn-overlap
(a) Theo @eq:spn-overlap, bạn cần $\hbar\int\psi_+^*\psi_-\,\mathrm{d}z$. Tích của hai căn có số mũ
$$ -\frac{(z - \frac{d}{2})^2 + (z + \frac{d}{2})^2}{4\sigma^2} = -\frac{z^2}{2\sigma^2} - \frac{d^2}{8\sigma^2} . $$
Phần đầu lại là đường cong hình chuông, và tích phân của nó bằng 1. Phần sau là một con số. Cùng với thừa số $\frac12$ của hai lần $\frac{1}{\sqrt2}$, bạn được $\frac12\hbar\,e^{-d^2/8\sigma^2}$.

(b) Bây giờ $\psi_+^*\psi_- = \frac12\,g^2\,e^{i\kappa z}$. Phần thực của tích phân bằng một nửa trung bình của $\cos\kappa z$ trên đường cong hình chuông. Vậy bạn được $\frac12\hbar\,e^{-\kappa^2\sigma^2/2}$.

(c) $|\gamma|$ là $2\pi \times \qty{28.0}{GHz/T} = \qty{1.76e11}{s^-1.T^-1}$. Vậy $t = 1/(|\gamma|G\sigma) = \qty{0.57}{ns}$. Đến lúc đó, $d = \qty{5.2e4}{m/s^2} \times (\qty{5.7e-10}{s})^2 = \qty{1.7e-14}{m}$, và $d/\sigma = 1{,}7 \times 10^{-9}$. Trên thực tế, số mũ ở câu (a) vẫn bằng không. Chuyển động quay làm mất câu trả lời.

(d) Xác suất của $+\frac12\hbar$ là $\frac12(1 + e^{-d^2/8\sigma^2})$. Nó bằng 0,99 khi hàm mũ bằng 0,98. Khi đó $d^2/8\sigma^2 = 0{,}0202$ và $d = 0{,}40\,\sigma = \qty{4.0}{\micro m}$. Vậy hai bó sóng không cần nằm chồng khít lên nhau. Còn chuyển động quay thì phải được xoá đi chính xác hơn nhiều.
:::
