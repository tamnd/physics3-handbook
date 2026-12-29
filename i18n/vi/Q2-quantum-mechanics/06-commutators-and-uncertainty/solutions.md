---
title: Lời giải
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/solutions.md
source_hash: "38ab23d3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmt-order
1. Nếu tấm phim ở $0°$ đứng trước, một nửa đi qua nó, và một nửa số này đi qua tấm phim ở $45°$: một phần tư. Theo thứ tự kia, mọi photon đi qua tấm phim ở $45°$, và một nửa đi qua tấm phim ở $0°$: một nửa. Hai con số đã đổi chỗ cho nhau.
2. Nó bằng không. Các bảng đường chéo nhân từng số với từng số, nên chúng luôn giao hoán.
3. Đúng nếu $\hat{B}$ giao hoán với $[\hat{A}, \hat{B}]$, chẳng hạn khi giao hoán tử là một con số. Nói chung, quy tắc cho một tích cho $[\hat{A}, \hat{B}]\,\hat{B} + \hat{B}\,[\hat{A}, \hat{B}]$.
:::

::: answer chk:cmt-xp
1. $[\hat{p}, \hat{x}] = -i\hbar$ theo @eq:cmt-rules. $[\hat{x}, \hat{x}^3] = 0$. Quy tắc cho một tích cho $[\hat{x}, \hat{p}^2] = 2i\hbar\,\hat{p}$.
2. Bạn ấy quên hàm ở đầu bên phải. Đạo hàm tác dụng lên $x\psi$, chứ không phải chỉ lên $x$. Kết quả đúng là $\hat{p}\hat{x} = -i\hbar + \hat{x}\hat{p}$.
3. Năm số 1 rồi đến số $-5$. Vết lại bằng không.
:::

::: answer chk:cmt-compatible
1. Cặp thứ nhất và cặp thứ hai. Giao hoán tử của $x$ và $p_x^2$ là $2i\hbar\,\hat{p}_x$, và nó khác không.
2. Các trạng thái ở hàng dưới phù hợp, với $E = 0$ và $E = +2$. Bạn cần biết thêm giá trị của $M_1$: $+1$ nghĩa là 0, và $-1$ nghĩa là $+2$.
3. Không. $\hat{x}$ giao hoán với $\hat{y}$, và $\hat{y}$ giao hoán với $\hat{p}_x$. Nhưng $\hat{x}$ và $\hat{p}_x$ không giao hoán.
:::

::: answer chk:cmt-robertson
1. Hai thành phần có độ lớn bằng nhau, nên $\langle A\rangle = 0$ và $\Delta A = 1$. Tấm phim ở $45°$ cho một nửa đi qua, nên $\langle B\rangle = 0$ và $\Delta B = 1$. Giới hạn là $|\langle C\rangle| = 1$. Tích nằm đúng ở giới hạn.
2. Ở bước 1, nơi dấu ngoặc chuyển từ bra sang ket, và một lần nữa ở bước 4.
3. Nó nói rằng $\Delta A\,\Delta B \ge 0$, và đây không phải là một giới hạn. Chúng không nhất thiết phải xác định. Tổng của hai trạng thái chung có độ tản ở cả hai đại lượng. Nhưng với các đại lượng tương thích, bạn tìm được những trạng thái mà ở đó cả hai cùng xác định.
:::

::: answer chk:cmt-least
1. $\Delta x$ giảm một nửa và $\Delta p$ tăng gấp đôi. Vậy $\gamma$ lớn gấp bốn lần.
2. Lúc này $\Delta p = 0{,}5/0{,}35 = 1{,}4$ theo đơn vị $\hbar/x_0$. Sau một phần tư chu kì, hai độ tản đã đổi vai cho nhau: $\Delta x = 1{,}4\,x_0$ và $\Delta p = 0{,}35\,\hbar/x_0$.
3. Bước sóng giảm một nửa. Khe tốt nhất tỉ lệ với căn bậc hai của bước sóng, nên nó hẹp lại, chỉ còn 0,71 lần.
:::

::: answer chk:cmt-conserved
1. Chỉ có năng lượng. Trọng lượng là một lực, nên động lượng thay đổi. Thế năng $mgx$ không có gương nào cả.
2. Không. Ở một trạng thái có năng lượng xác định, mọi giá trị trung bình đều không đổi. Hãy lấy một bó sóng bay qua bay lại trong hộp: động lượng của nó thay đổi mỗi lần gặp vách.
3. Lại được $-1$, chừng nào bên ngoài không có gì làm phiền ion. Sau phép đo đầu tiên, ion ở một trạng thái lẻ, và tính chẵn lẻ được bảo toàn.
:::

::: answer chk:cmt-energy-time
1. Nó là vô hạn. $\Delta E = 0$, và không giá trị trung bình nào nhúc nhích.
2. $t_A = \hbar/(2\,\Delta E) = \qty{6.58e-16}{eV.s}/\qty{2.0}{eV} = \qty{0.33}{fs}$.
3. Vạch phổ của hạt nhân thứ nhất rộng bằng một nửa.
:::

::: answer chk:cmt-lab
1. Trong thời gian $L/v$, phân tử dời sang bên một đoạn $q$. Vậy vận tốc ngang của nó là $qv/L$, và động lượng là $mvq/L$. Góc phải nhỏ, và ở đây nó chỉ khoảng $3 \times 10^{-5}$.
2. Khe sẽ rộng $\qty{0.037}{\micro m}$. Chùm vẫn rộng như trước, nên $\Delta p$ giữ nguyên, và tích giảm từ 0,93 xuống 0,5.
3. Khe hẹp hơn, vì khi ấy chùm rộng hơn cái bóng nhiều. Nhưng số phân tử lọt qua sẽ ít đi. Hơn nữa phải biết bề rộng của cái khe hẹp như thế đến mức 5 %, tức là vài phần triệu milimét.
:::

## Thứ tự của hai mệnh lệnh

::: answer exr:cmt-half-turns
(a) $(-x, y, -z)$. (b) Chúng giao hoán, và kết quả là một phép quay nửa vòng quanh $z$. (c) Không: một thứ tự cho $(0, 1, 0)$ và thứ tự kia cho $(0, -1, 0)$.
:::

::: solution exr:cmt-half-turns
(a) Trục $y$ đứng yên, và hai toạ độ kia đổi dấu: $(-x, y, -z)$.

(b) Trước hết quanh $x$: $(x, -y, -z)$. Rồi quanh $y$: toạ độ thứ nhất và toạ độ thứ ba đổi dấu, $(-x, -y, z)$. Thứ tự kia cũng đổi đúng những dấu ấy, nên kết quả như nhau. $(-x, -y, z)$ là phép quay nửa vòng quanh $z$.

(c) Trước hết quay nửa vòng quanh $x$: $(1, 0, 0)$ nằm trên trục và đứng yên. Rồi phép quay một phần tư vòng biến nó thành $(0, 1, 0)$. Theo thứ tự kia, phép quay một phần tư vòng làm trước, đến $(0, 1, 0)$, rồi phép quay nửa vòng đưa đến $(0, -1, 0)$. Hai kết quả đối nhau.

(d) Với (b), hãy lật quyển sách một lần quanh trục đi từ trái sang phải, và một lần quanh trục đi từ trước ra sau. Theo cả hai thứ tự, sách nằm trên bàn với bìa ngửa lên, đã xoay đi $180°$.
:::

::: answer exr:cmt-two-films
(a) Các hàng là $(0{,}750;\ 0{,}433)$ và $(0{,}433;\ 0{,}250)$. (b) Các hàng là $(0;\ 0{,}433)$ và $(-0{,}433;\ 0)$. (c) 0,5625 nếu tấm phim ở $0°$ đứng trước, và 0,75 nếu nó đứng sau. (d) Chỉ $0°$ và $90°$.
:::

::: solution exr:cmt-two-films
(a) $\cos^2 30° = 0{,}75$, $\sin^2 30° = 0{,}25$ và $\sin 30°\cos 30° = 0{,}433$.

(b) $\hat{P}_0$ ở bên trái giữ hàng thứ nhất của $\hat{P}_{30}$ và biến hàng thứ hai thành không. Ở bên phải, nó giữ cột thứ nhất. Hiệu có các hàng $(0;\ 0{,}433)$ và $(-0{,}433;\ 0)$.

(c) Tấm phim ở $0°$ đứng trước: $\cos^2 30° = 0{,}75$ đi qua nó. Bây giờ chúng có hướng $0°$, và 0,75 số ấy đi qua tấm phim ở $30°$: tất cả là 0,5625. Tấm phim ở $30°$ đứng trước: mọi photon đi qua nó, rồi 0,75 đi qua tấm phim ở $0°$.

(d) Giao hoán tử có các số $\pm\sin\theta\cos\theta$. Chúng bằng không khi $\theta = 0$ và $\theta = 90°$. Hai tấm phim cùng trục hỏi cùng một câu. Hai tấm phim bắt chéo không cho gì đi qua, theo thứ tự nào cũng vậy. Trong mọi trường hợp khác, tấm thứ nhất làm các photon quay khỏi hướng mà tấm thứ hai hỏi đến, và thứ tự là quan trọng.
:::

::: answer exr:cmt-unknown-films
(a) $F$: $35°$ hoặc $-35°$. $G$: $65°$ hoặc $-65°$. (b) $30°$, vậy chúng ở cùng một phía. (c) Chừng 39 photon, và chừng $0{,}3°$. (d) $50°$ hoặc $140°$ (hoặc các ảnh gương). Hai tấm phim không giao hoán.
:::

::: solution exr:cmt-unknown-films
(a) Định luật Malus cho $\cos^2\alpha = 0{,}6686$, nên $\alpha = \pm35{,}1°$ với $F$. Với $G$ thì $\cos^2\beta = 0{,}1826$ và $\beta = \pm64{,}7°$. Một tấm phim có góc ở phía bên kia của $0°$ cho cùng những số đếm ấy.

(b) $5014/6686 = 0{,}750$ và $1373/1826 = 0{,}752$. Cả hai đều cho góc $30°$ giữa hai trục. Nếu hai trục ở hai phía khác nhau, góc sẽ là $99{,}8°$, và chỉ 3 % đi qua tấm phim thứ hai. Vậy chúng ở cùng một phía.

(c) Theo quy tắc của @ex:brk-count, độ tản là $\sqrt{10000 \times 0{,}183 \times 0{,}817} = 39$. Đó là 0,0039 của tổng số photon. $\cos^2\beta$ thay đổi $\sin 2\beta = 0{,}77$ cho mỗi radian. Vậy sai số của $\beta$ là $0{,}0039/0{,}77 = 0{,}005$, tức là $0{,}3°$.

(d) Tấm phim thứ hai cho qua 0,75 theo cả hai thứ tự. Vậy hai tấm phim khi đứng đầu phải cho qua cùng một phần, và photon phải làm với hai trục những góc bằng nhau. Đó là $50°$, ở chính giữa $35°$ và $65°$, hoặc $140°$, vuông góc với nó. Nếu cả hai trục nằm ở phía bên kia của $0°$, thì đó là $-50°$ hoặc $40°$. Hai tấm phim không giao hoán, dù các số đếm trùng nhau. Theo thứ tự này, các photon đi ra với hướng của $G$, còn theo thứ tự kia, với hướng của $F$.
:::

## Vị trí và động lượng

::: answer exr:cmt-momentum-commutators
(a) $2i\hbar\,\hat{p}$ và $3i\hbar\,\hat{p}^2$. (b) $i\hbar\,n\,\hat{p}^{n-1}$. (c) $\hbar k\,e^{ikx}$. (d) $p_0 + \hbar k$.
:::

::: solution exr:cmt-momentum-commutators
(a) $[\hat{x}, \hat{p}\hat{p}] = [\hat{x}, \hat{p}]\,\hat{p} + \hat{p}\,[\hat{x}, \hat{p}] = 2i\hbar\,\hat{p}$. Với luỹ thừa ba, hãy lấy $\hat{p}^2\hat{p}$: $2i\hbar\,\hat{p}\,\hat{p} + \hat{p}^2\,i\hbar = 3i\hbar\,\hat{p}^2$.

(b) Mỗi thừa số $\hat{p}$ phải trả một $i\hbar$, nên kết quả là $i\hbar\,n\,\hat{p}^{n-1}$. Đây là $i\hbar$ nhân với đạo hàm của $p^n$ theo $p$.

(c) $-i\hbar\,(e^{ikx}\psi)' = -i\hbar\,(ik\,e^{ikx}\psi + e^{ikx}\psi')$. Trừ đi $e^{ikx}(-i\hbar\psi')$, còn lại $\hbar k\,e^{ikx}\psi$.

(d) Theo (c), $\hat{p}\,e^{ikx}\psi = e^{ikx}\hat{p}\,\psi + \hbar k\,e^{ikx}\psi = (p_0 + \hbar k)\,e^{ikx}\psi$. Thừa số $e^{ikx}$ đẩy cho hạt một động lượng $\hbar k$.
:::

::: answer exr:cmt-any-function
(b) $i\hbar\,k\,\hat{x}$. (c) $i\hbar\,mg$. (d) Không, với bất cứ trạng thái nào. (e) Giao hoán tử là một toán tử, và nó có thể bằng không ở một trạng thái nào đó. Nhưng không trạng thái nào của lò xo làm được như vậy.
:::

::: solution exr:cmt-any-function
(a) $f\hat{p}\,\psi = -i\hbar f\psi'$. Theo thứ tự kia, $\hat{p}f\,\psi = -i\hbar\,(f\psi)' = -i\hbar f'\psi - i\hbar f\psi'$. Hiệu là $i\hbar f'\psi$, với mọi $\psi$.

(b) Chỉ $U$ góp phần, và $U' = kx$. Vậy $[\hat{H}, \hat{p}] = i\hbar\,k\,\hat{x}$.

(c) $U' = mg$, nên giao hoán tử là con số $i\hbar\,mg$.

(d) Nếu cả hai cùng xác định, giao hoán tử sẽ biến trạng thái thành không. Một con số khác không thì không bao giờ làm thế. Trong một lực không đổi, không trạng thái nào có cả năng lượng xác định lẫn động lượng xác định. Lực làm động lượng thay đổi suốt.

(e) $i\hbar\,k\,\hat{x}\,\lvert\psi\rangle = 0$ đòi hỏi $x\,\psi(x) = 0$ ở khắp nơi. Khi đó $\psi$ bằng không ở mọi chỗ trừ $x = 0$, và đó không phải là một hàm sóng. Vậy ở đây cũng không có trạng thái nào như thế, nhưng phải xem xét mới biết.
:::

::: answer exr:cmt-nested
(c) $d$ nhân với hàm mũ, và hàm mũ là toán tử dời $\hat{D}$. (d) $-\hat{a}$ và $+\hat{a}^\dagger$. (e) Nó có mức $n - 1$.
:::

::: solution exr:cmt-nested
(a) $[\hat{A}, \hat{B}\hat{B}] = c\hat{B} + \hat{B}c = 2c\,\hat{B}$. Thêm một thừa số nữa thì được $2c\,\hat{B}\hat{B} + \hat{B}^2c = 3c\,\hat{B}^2$. Cũng như vậy, mỗi thừa số mới thêm một $c$, và $[\hat{A}, \hat{B}^n] = nc\,\hat{B}^{n-1}$.

(b) Lấy từng số hạng của chuỗi. Con số $f_0$ giao hoán. Số hạng $f_n\hat{B}^n$ cho $c\,f_n\,n\,\hat{B}^{n-1}$. Đây là $c$ nhân với đạo hàm của số hạng ấy.

(c) Ở đây $\hat{A} = \hat{x}$, $\hat{B} = \hat{p}$ và $c = i\hbar$. Đạo hàm của $e^{-ipd/\hbar}$ là $-\frac{id}{\hbar}$ nhân với chính hàm ấy, và $i\hbar \cdot (-id/\hbar) = d$. Vậy giao hoán tử là $d\,e^{-i\hat{p}d/\hbar}$. Đó là @eq:cmt-shift với $\hat{D} = e^{-i\hat{p}d/\hbar}$. Toán tử @eq:cmt-small-move là phần đầu của chuỗi này.

(d) $[\hat{a}^\dagger\hat{a}, \hat{a}] = \hat{a}^\dagger[\hat{a}, \hat{a}] + [\hat{a}^\dagger, \hat{a}]\,\hat{a} = -\hat{a}$. Cũng vậy, $[\hat{a}^\dagger\hat{a}, \hat{a}^\dagger] = \hat{a}^\dagger[\hat{a}, \hat{a}^\dagger] = \hat{a}^\dagger$.

(e) $\hat{a}^\dagger\hat{a}\,\hat{a}\,\lvert n\rangle = \hat{a}\,\hat{a}^\dagger\hat{a}\,\lvert n\rangle - \hat{a}\,\lvert n\rangle = (n - 1)\,\hat{a}\,\lvert n\rangle$. Từ giao hoán tử, bạn thấy rằng $\hat{a}$ dẫn xuống một bậc. Ở Chương 7, bạn dùng lại mẹo này cho mômen động lượng.
:::

::: answer exr:cmt-grid
(b) 3; 2,5 và 1,5, trong khi $\psi$ là 4; 3 và 1. (c) $-3$; 2,5 và $-1{,}5$, trong khi $\psi$ là 4; $-3$ và 1. (d) Nó có $\frac12 i\hbar$ ở hai bên đường chéo và các số không trên đường chéo. Vết bằng không. (e) Lấy bước nhỏ hơn mười lần.
:::

::: solution exr:cmt-grid
(a) $x_j(\hat{p}\psi)_j - (\hat{p}x\psi)_j$ bằng $-i\hbar/(2h)$ nhân với
$$ x_j\psi_{j+1} - x_j\psi_{j-1} - x_{j+1}\psi_{j+1} + x_{j-1}\psi_{j-1} = -h\,\psi_{j+1} - h\,\psi_{j-1} . $$
Bước $h$ mất đi, và còn lại kết quả trong đề bài. Chính giá trị $\psi_j$ không có mặt trong đó.

(b) Trung bình của hai điểm bên cạnh là $(3 + 3)/2 = 3$ tại điểm 0, $(4 + 1)/2 = 2{,}5$ tại điểm 1, và $(3 + 0)/2 = 1{,}5$ tại điểm 2. Ở đó hàm có các giá trị 4; 3 và 1. Giao hoán tử gần bằng $i\hbar\,\psi$, nhưng bước vẫn còn thô.

(c) Tại 0, cả hai điểm bên cạnh là $-3$, nên kết quả là $-3$ thay vì 4. Tại 1, nó là $(4 + 1)/2 = 2{,}5$ thay vì $-3$, và tại 2, nó là $-1{,}5$ thay vì 1. Dấu đã sai. Với một hàm nhảy từ điểm này sang điểm kia, giao hoán tử gần bằng $-i\hbar$. Trên lưới có những hàm mà với chúng toán tử động lượng của lưới trở nên vô nghĩa.

(d) Theo (a), hàng $j$ có $\frac12 i\hbar$ ở các cột $j - 1$ và $j + 1$, và số không ở mọi chỗ khác. Đường chéo trống. Vậy vết bằng không, như @der:cmt-trace đòi hỏi ở mọi bảng hữu hạn.

(e) Với một hàm trơn, trung bình của hai điểm bên cạnh là $\psi + \frac12h^2\psi''$. Sai số tỉ lệ với $h^2$. Bước $h/10$ làm nó nhỏ đi 100 lần.
:::

::: hint exr:cmt-scale
Với (b), hãy viết mỗi tích bằng quy tắc cho một tích, và chỉ dùng $[\hat{x}, \hat{p}] = i\hbar$. Với (d), hãy cho $\hat{H}$ tác dụng một lần sang phải và một lần sang trái.
:::

::: answer exr:cmt-scale
(a) Có. (c) $2i\hbar\,\hat{T} - i\hbar\,n\,\hat{U}$. (d) $2\langle T\rangle = n\,\langle U\rangle$. (e) Với dao động tử, hai phần bằng nhau. Với $U = cx^4$, động năng chiếm hai phần ba.
:::

::: solution exr:cmt-scale
(a) Lấy đối xứng qua đường chéo rồi thêm dấu sao, $\hat{x}\hat{p}$ thành $\hat{p}\hat{x}$. Vậy tổng của hai tích giữ nguyên, và $\hat{S}$ là Hermite. Riêng từng tích thì không.

(b) $[\hat{x}\hat{p}, \hat{x}] = \hat{x}\,[\hat{p}, \hat{x}] = -i\hbar\,\hat{x}$, và $[\hat{p}\hat{x}, \hat{x}] = [\hat{p}, \hat{x}]\,\hat{x} = -i\hbar\,\hat{x}$. Một nửa của tổng là $-i\hbar\,\hat{x}$. Với $\hat{p}$, cả hai tích đều cho $+i\hbar\,\hat{p}$ theo cùng cách ấy.

(c) Mỗi thừa số $\hat{p}$ cho $+i\hbar$, và mỗi thừa số $\hat{x}$ cho $-i\hbar$. Vậy $[\hat{S}, \hat{p}^2] = 2i\hbar\,\hat{p}^2$ và $[\hat{S}, \hat{x}^n] = -i\hbar\,n\,\hat{x}^n$. Cộng lại, $[\hat{S}, \hat{H}] = 2i\hbar\,\hat{T} - i\hbar\,n\,\hat{U}$.

(d) Cho $\hat{H}\,\lvert\psi\rangle = E\,\lvert\psi\rangle$. Trong $\langle\psi\rvert\,\hat{S}\hat{H}\,\lvert\psi\rangle$, năng lượng tác dụng sang phải và cho $E\langle S\rangle$. Trong $\langle\psi\rvert\,\hat{H}\hat{S}\,\lvert\psi\rangle$, nó tác dụng sang trái và cho cùng kết quả. Hiệu bằng không, nên $2\langle T\rangle = n\,\langle U\rangle$. Ta đã tìm ra hai phần mà không cần biết một hàm sóng nào.

(e) Với dao động tử $n = 2$, nên $\langle T\rangle = \langle U\rangle$, như ở Chương 4. Khi $n = 4$ thì $\langle T\rangle = 2\langle U\rangle$, nên hai phần ba năng lượng là động năng.

Quy tắc này gọi là định lí virial. Nó cũng đúng cho các hành tinh và các ngôi sao.
:::

## Cùng xác định

::: answer exr:cmt-pairs
Có với (a), (c) và (f). Không với (b), (d) và (e).
:::

::: solution exr:cmt-pairs
(a) Có. $\hat{H} = \hat{p}^2/2m$ giao hoán với $\hat{p}$. Các sóng phẳng là chung cho cả hai.

(b) Không. $[\hat{H}, \hat{x}] = -i\hbar\,\hat{p}/m$.

(c) Có. Bảng của tinh thể ở $90°$ là bảng của tinh thể ở $0°$ với dấu ngược lại. Nó hỏi cùng một câu và gọi hai câu trả lời bằng tên khác.

(d) Không. $\hat{A}\hat{C}$ có các hàng $(0, -i)$ và $(-i, 0)$, còn $\hat{C}\hat{A}$ có các hàng $(0, i)$ và $(i, 0)$. Hiệu là $-2i\hat{B}$.

(e) Không. $\hat{M}$ biến $x\,\psi(x)$ thành $-x\,\psi(-x)$. Theo thứ tự kia thì được $+x\,\psi(-x)$. Một hạt chắc chắn ở $x = 1$ thì sau gương chắc chắn ở $x = -1$.

(f) Có. $x^2$ có cùng một giá trị ở hai bên, nên $\hat{M}x^2\,\psi$ và $x^2\hat{M}\,\psi$ bằng nhau. Nếu bạn biết khoảng cách đến điểm giữa, dấu của gương vẫn còn để ngỏ.
:::

::: answer exr:cmt-cube
(a) $-3$, $-1$, $-1$ và $+3$. (b) Danh sách thứ nhất, thứ hai và thứ tư. (c) $E = -(M_1 + M_2 + M_3)$, với 1, 3, 3 và 1 trạng thái cho $-3$, $-1$, $+1$ và $+3$. (d) Hai trạng thái. Hãy đo thêm $M_2$ hoặc $M_3$.
:::

::: solution exr:cmt-cube
(a) Ở (a), mỗi đỉnh có ba đỉnh bên cạnh mang $+1$. Toán tử biến chúng thành $-3$, nên $E = -3$. Ở (b), mỗi đỉnh có hai đỉnh bên cạnh cùng dấu và một đỉnh trái dấu. Tổng bằng $+1$ nhân với dấu của chính nó, và $E = -1$. Ở (c), một đỉnh mang $+1$ có các đỉnh bên cạnh là $+1$, 0 và 0, và nó nhận $-1$. Một đỉnh mang 0 có một dấu cộng, một dấu trừ và một số 0, và nó vẫn là 0. Vậy lại có $E = -1$. Ở (d), cả ba đỉnh bên cạnh đều trái dấu, và $E = +3$.

(b) Ở (a), cả ba giá trị là $+1$. Ở (b), trái và phải trái dấu nhau: $M_1 = -1$, $M_2 = M_3 = +1$. Ở (d), cả ba là $-1$. Danh sách (c) có $M_3 = +1$ xác định. Nhưng $M_1$ biến nó thành một danh sách khác, không phải là bội của danh sách cũ. Danh sách (c) là một nửa của tổng của danh sách (b) và một danh sách có dấu cộng ở trên, dấu trừ ở dưới.

(c) Một đỉnh bên cạnh nằm phía bên kia một chiếc gương có giá trị $+1$ hạ năng lượng xuống 1, và với giá trị $-1$ thì nâng năng lượng lên 1. Vậy $E = -(M_1 + M_2 + M_3)$. Có $2 \times 2 \times 2 = 8$ bộ ba giá trị. Một bộ có $E = -3$, ba bộ có $-1$, ba bộ có $+1$, và một bộ có $+3$.

(d) $E = -1$ cần hai giá trị $+1$ và một giá trị $-1$. Khi $M_1 = +1$, cặp $(M_2, M_3)$ là $(+1, -1)$ hoặc $(-1, +1)$. Đó là hai trạng thái. Thêm một chiếc gương nữa thì phân định được, và khi đó ta biết tất cả. Ba đại lượng $E$, $M_1$ và $M_2$ cho mỗi trạng thái một cái tên riêng.
:::

::: answer exr:cmt-after
(b) $-2$ và $+2$, mỗi kết quả một phần tư, và 0 một nửa. (c) $(1, 0, 0, -1)/\sqrt2$ theo thứ tự trên trái, trên phải, dưới trái, dưới phải. Electron ở trong giếng trên bên trái hoặc dưới bên phải. (d) Lại là 0, chắc chắn. Trạng thái là $\frac12(1, 1, -1, -1)$. (e) Năng lượng lại để ngỏ, như ở (b).
:::

::: solution exr:cmt-after
Hãy viết các giếng theo thứ tự trên trái, trên phải, dưới trái, dưới phải. Bốn trạng thái trong hình là $\frac12(1, 1, 1, 1)$, $\frac12(1, -1, 1, -1)$, $\frac12(1, 1, -1, -1)$ và $\frac12(1, -1, -1, 1)$, có các năng lượng $-2$, 0, 0 và $+2$.

(a) Electron có danh sách $(1, 0, 0, 0)$. Tích trong của nó với mỗi trạng thái trong bốn trạng thái ấy là $\frac12$. Vậy nó là tổng của cả bốn, mỗi trạng thái có thừa số $\frac12$.

(b) Mỗi trạng thái đến với xác suất $\frac14$. Hai trạng thái có $E = 0$. Vậy $-2$ đến với một phần tư, 0 với một nửa, và $+2$ với một phần tư.

(c) Giữ lại hai phần có $E = 0$: $\frac14(1, -1, 1, -1) + \frac14(1, 1, -1, -1) = \frac12(1, 0, 0, -1)$. Kéo dài đến độ dài 1 thì được $(1, 0, 0, -1)/\sqrt2$. Người ta tìm thấy electron trong giếng trên bên trái hoặc giếng dưới bên phải, với cơ hội như nhau, và không bao giờ trong hai giếng kia.

(d) Giá trị $M_1 = +1$ giữ lại phần $\frac12(1, 1, -1, -1)$. Năng lượng của nó là 0. Vậy năng lượng chắc chắn là 0, và gương không làm hỏng nó. Bây giờ cái tên $\lvert0, +1\rangle$ đã đầy đủ.

(e) Vị trí không giao hoán với năng lượng. Sau khi electron được tìm thấy trong giếng trên bên trái, danh sách của nó là $(1, 0, 0, 0)$. Ta trở lại lúc đầu, và $-2$, 0 và $+2$ đều có thể xảy ra.
:::

::: hint exr:cmt-ring
Với (b), cho cả hai tích tác dụng lên $(u, v, w)$ rồi so hai danh sách. Với (c), giả sử mỗi năng lượng chỉ có một trạng thái, và dùng chứng minh trong @der:cmt-common. Với (e), thử các danh sách $(1, z, z^2)$ có $z^3 = 1$.
:::

::: answer exr:cmt-ring
(b) Chỉ các danh sách $(u, u, u)$. (d) $E = -2$ cho $(1, 1, 1)/\sqrt3$, và $E = +1$ cho $(1, -1, 0)/\sqrt2$ và $(1, 1, -2)/\sqrt6$. (e) $(1, 1, 1)/\sqrt3$ và $(1, z, z^2)/\sqrt3$ với $z = e^{\pm2\pi i/3}$. $\hat{R}$ cho 1 và $e^{\mp2\pi i/3}$.
:::

::: solution exr:cmt-ring
(a) $\hat{H}$ thay mỗi biên độ bằng tổng của hai biên độ kia, kèm dấu trừ. Nếu bạn đặt tên các giếng theo cách khác, quy tắc này vẫn thế. Vậy quay trước hay áp dụng $\hat{H}$ trước đều như nhau, và với gương cũng vậy.

(b) Trước $\hat{M}$, sau $\hat{R}$: $(u, v, w)$ thành $(v, u, w)$ rồi thành $(w, v, u)$. Trước $\hat{R}$, sau $\hat{M}$: nó thành $(w, u, v)$ rồi thành $(u, w, v)$. Hai kết quả chỉ trùng nhau khi $u = w$ và $v = w$. Vậy chỉ $(u, u, u)$ qua được phép thử @eq:cmt-one-state.

(c) Giả sử mỗi năng lượng chỉ có một trạng thái. Theo trường hợp thứ nhất của @der:cmt-common, trạng thái ấy sẽ là vectơ riêng của $\hat{R}$, và cũng là vectơ riêng của $\hat{M}$. Khi đó ba trạng thái là một cơ sở chung cho $\hat{R}$ và $\hat{M}$, và hai toán tử này phải giao hoán. Nhưng chúng không giao hoán. Vậy ít nhất một năng lượng có hai trạng thái. Khi một hệ có hai chiếc gương hay hai phép quay không giao hoán, một số mức của nó phải có nhiều trạng thái dùng chung.

(d) $(1, 1, 1)$ cho $-2$ nhân với chính nó. Với một danh sách có tổng bằng không, tổng của hai số kia bằng trừ của chính biên độ ấy, nên $E = +1$. Trong các danh sách này, $(1, -1, 0)$ có giá trị gương $-1$, và $(1, 1, -2)$ có giá trị $+1$. Chúng trực giao.

(e) $\hat{R}$ biến $(1, z, z^2)$ thành $(z^2, 1, z)$. Với $z^3 = 1$, đó là $z^2(1, z, z^2)$. Vậy danh sách này là một vectơ riêng ứng với số $z^2 = 1/z$. Ba nghiệm là $z = 1$ và $z = e^{\pm2\pi i/3}$. Hai nghiệm sau có tổng $1 + z + z^2 = 0$, nên $E = +1$. Các số của $\hat{R}$ là số phức, vì một phép quay không phải là đại lượng quan sát được. Nó là unita, và định lí cũng đúng cho những toán tử như thế. Ở một trong hai trạng thái, electron đi vòng quanh theo chiều trái, còn ở trạng thái kia theo chiều phải.
:::

## Giới hạn

::: answer exr:cmt-three-limits
(a) $\Delta x\,\Delta(p^2) \ge \hbar\,|\langle p\rangle|$. (b) Bằng không. (c) $\qty{0.33}{eV}$. (d) $\Delta A = 0{,}96$, $\Delta B = 1$, và giới hạn là 0,96.
:::

::: solution exr:cmt-three-limits
(a) $[\hat{x}, \hat{p}^2] = 2i\hbar\,\hat{p}$. Một nửa độ lớn của giá trị trung bình của nó là $\hbar\,|\langle p\rangle|$.

(b) Trong một chiếc hộp $\langle p\rangle = 0$, nên hệ thức không nói gì. Năng lượng xác định, $\Delta(p^2) = 0$, còn $\Delta x$ khác không.

(c) Chia (a) cho $2m$. Với $\langle p\rangle = mv$, ta được $\Delta x\,\Delta T \ge \hbar v/2$. Vậy $\Delta T \ge \qty{1.055e-34}{J.s} \times \qty{1.0e6}{m/s}/(2 \times \qty{1.0e-9}{m}) = \qty{5.3e-20}{J}$, tức là $\qty{0.33}{eV}$. Chính động năng thì vào khoảng $\qty{2.8}{eV}$.

(d) $\langle A\rangle = 0{,}36 - 0{,}64 = -0{,}28$, nên $\Delta A = \sqrt{1 - 0{,}0784} = 0{,}96$. $\langle B\rangle$ bằng hai lần phần thực của $0{,}6 \times 0{,}8i$, tức là bằng không. Vậy $\Delta B = 1$. $\langle C\rangle$ bằng hai lần phần ảo, 0,96. Tích và giới hạn bằng nhau.
:::

::: answer exr:cmt-groups
(b) B. (c) A, và có thể cả F. (d) D có trạng thái thấp nhất trong một chiếc hộp $\qty{5.5}{nm}$. E có trạng thái thứ hai trong một chiếc hộp $\qty{7.5}{nm}$. (e) Không. Giới hạn nằm trong khoảng sai số.
:::

::: solution exr:cmt-groups
(a) Theo đơn vị của hình vẽ, $\hbar/2$ là 0,527. Vậy đường ấy đi qua các điểm $(0{,}1;\ 5{,}27)$ và $(1;\ 0{,}527)$. Nếu $\Delta x$ tăng một số lần thì $\Delta p$ giảm đúng bấy nhiêu lần. Trên các thang mà mỗi bước là một phép nhân, đó là một đường thẳng, và nó đi xuống với hệ số góc $-1$.

(b) Các tích theo đơn vị $\hbar$ là A 0,50; B 0,28; C 1,90; D 0,57; E 1,67 và F 0,48. B nằm thấp hơn $\frac12$ rất xa. Hai sai số 10 % làm tích thay đổi chừng 14 %, và như thế không đủ.

(c) Chỉ hàm Gauss đạt tới $0{,}50$. A có giá trị này, và F có thể có nó trong khoảng sai số. Nhưng 0,52 hay 0,55 cũng phù hợp, nên hình dạng chưa chắc chắn.

(d) Theo @eq:cmt-box, các tích của chiếc hộp là 0,568 và 1,67. Vậy D có $n = 1$ và E có $n = 2$. Công thức của $\Delta x$ cho $0{,}181\,a$ và $0{,}266\,a$. Vậy các bề rộng là $1{,}0/0{,}181 = \qty{5.5}{nm}$ và $2{,}0/0{,}266 = \qty{7.5}{nm}$. Các động lượng cũng khớp, $\Delta p = n\pi\hbar/a$.

(e) Không. Tích là $0{,}48 \pm 0{,}07$, và $0{,}50$ nằm trong khoảng đó. Một tích đo được có thể tình cờ nằm thấp hơn giới hạn một chút. Tích thật thì không.
:::

::: answer exr:cmt-peak
(a) $\Delta x = 1/(\sqrt2\,\kappa)$. (b) $\langle p^2\rangle = \hbar^2\kappa^2$, và tích là $\hbar/\sqrt2 = 0{,}707\,\hbar$. (c) $\qty{0.20}{nm}$ và $\qty{3.8e-25}{kg.m/s}$. (d) Trung bình của các bình phương không thể âm. Bạn ấy đã bỏ sót đỉnh nhọn.
:::

::: solution exr:cmt-peak
(a) Mật độ $\kappa e^{-2\kappa|x|}$ đối xứng, nên $\langle x\rangle = 0$. Hai nửa cộng lại cho $\langle x^2\rangle = 2\kappa/(4\kappa^3) = 1/(2\kappa^2)$.

(b) $\psi' = \mp\kappa\psi$ ở hai bên, nên $|\psi'|^2 = \kappa^2|\psi|^2$. Tích phân là $\kappa^2$. Với $\langle p\rangle = 0$, ta được $\Delta p = \hbar\kappa$. Tích là $\hbar\kappa/(\sqrt2\,\kappa) = 0{,}707\,\hbar$.

(c) $\kappa = \sqrt{2m \times \qty{0.50}{eV}}/\hbar = \qty{3.62e9}{m^{-1}}$. Vậy $\Delta x = \qty{1.95e-10}{m}$ và $\Delta p = \qty{3.82e-25}{kg.m/s}$.

(d) $p^2$ không bao giờ âm, nên trung bình của nó không thể âm. Phương trình $\psi'' = \kappa^2\psi$ đúng ở hai bên. Tại đỉnh, độ dốc nhảy từ $+\kappa\psi(0)$ xuống $-\kappa\psi(0)$. Ở đó $\psi''$ là một hàm delta có diện tích $-2\kappa\psi(0)$. Nó đóng góp thêm $\hbar^2 \cdot 2\kappa\,\psi(0)^2 = 2\hbar^2\kappa^2$, và tổng lại là $+\hbar^2\kappa^2$.
:::

::: hint exr:cmt-sum-of-squares
Với (a), hãy bắt đầu từ $(\Delta A - \Delta B)^2$. Với (b), gọi các thành phần là $a$ và $b$. Khi đó $\langle B\rangle$ và $\langle C\rangle$ bằng hai lần phần thực và hai lần phần ảo của $a^*b$.
:::

::: answer exr:cmt-sum-of-squares
(c) Nó bằng $1 + \langle C\rangle^2$, nên ít nhất là 1. (d) $0 + 1$, và $\frac12 + \frac12$. (e) Với hai trạng thái tròn, khi đó nó bằng 2.
:::

::: solution exr:cmt-sum-of-squares
(a) Một bình phương không âm, nên $(\Delta A)^2 + (\Delta B)^2 \ge 2\,\Delta A\,\Delta B$. Theo @eq:cmt-robertson, vế phải ít nhất bằng $|\langle[\hat{A}, \hat{B}]\rangle|$.

(b) Với các thành phần $a$ và $b$, các trung bình là $\langle A\rangle = |a|^2 - |b|^2$ và $\langle B\rangle + i\langle C\rangle = 2a^*b$. Vậy $\langle B\rangle^2 + \langle C\rangle^2 = 4|a|^2|b|^2$. Cộng với $(|a|^2 - |b|^2)^2$ thì được $(|a|^2 + |b|^2)^2 = 1$.

(c) Bình phương của mọi kết quả đều là 1. Vậy $(\Delta A)^2 = 1 - \langle A\rangle^2$, và với $B$ cũng thế. Tổng là $2 - \langle A\rangle^2 - \langle B\rangle^2 = 1 + \langle C\rangle^2$. Nó không bao giờ nhỏ hơn 1. Điều này mạnh hơn (a), vì (a) chỉ cho $2|\langle C\rangle|$.

(d) Ở $0°$, $A$ xác định và $\Delta B = 1$. Ở $22{,}5°$, cả hai trung bình là $\cos 45° = 0{,}707$, nên bình phương của cả hai độ tản là $\frac12$. Cả hai lần, tổng đều là 1. Nếu bình phương độ tản của đại lượng này nhỏ đi bao nhiêu thì của đại lượng kia lớn lên bấy nhiêu.

(e) Khi $\langle C\rangle = \pm1$. Ở các trạng thái tròn, cả hai đại lượng đều bất định hết mức có thể.
:::

::: hint exr:cmt-stronger
$|z|^2$ là bình phương phần thực cộng với bình phương phần ảo. Phần thực là $\frac12(z + z^*)$. Với (c), hãy hỏi có bao nhiêu hướng vuông góc với $\lvert\psi\rangle$.
:::

::: answer exr:cmt-stronger
(b) $0{,}750^2 + 0{,}2165^2 = 0{,}609 = 0{,}7806^2$. (c) Cả hai phần vuông góc nằm trên một đường thẳng. (d) Bước 2.
:::

::: solution exr:cmt-stronger
(a) Bước 2 nói rằng $(\Delta A)^2(\Delta B)^2 \ge |z|^2$. Phần ảo ta đã biết từ bước 4. Phần thực là $\frac12(z + z^*)$ với $z = \langle\hat{A}\hat{B}\rangle - \langle A\rangle\langle B\rangle$ và $z^* = \langle\hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle$. Đó là dấu ngoặc thứ hai.

(b) Với hai tinh thể, $\hat{A}\hat{B} + \hat{B}\hat{A} = 0$, xem @ex:cmt-crystals. Vậy phần thực là $-\langle A\rangle\langle B\rangle$. Các trung bình là $\langle A\rangle = 0{,}75 - 0{,}25 = 0{,}5$ và $\langle B\rangle = 2 \times 0{,}866 \times 0{,}5 \times \cos 60° = 0{,}433$. Tích của chúng là 0,2165. Và $0{,}5625 + 0{,}0469 = 0{,}609$. Căn bậc hai là 0,781, đúng như trong hình.

(c) $\lvert f\rangle$ và $\lvert g\rangle$ đều trực giao với $\lvert\psi\rangle$. Với một photon, chỉ có một trạng thái như thế, nếu không kể một thừa số. Vậy hai mũi tên nằm trên một đường thẳng, và bước 2 không làm mất gì. Hệ thức mới giữ lại tất cả ở bước 3. Vậy không có gì bị mất.

(d) Với $\psi$ thực, động lượng trung bình bằng không, và $\langle\hat{x}\hat{p}\rangle = -i\hbar\int x\psi\psi'\,\mathrm{d}x$ là một số thuần ảo. Trung bình của $\hat{p}\hat{x}$ là số ấy có dấu sao. Vậy tổng của hai số bằng không, và số hạng mới cũng thế. Bước 3 không mất gì, và chiếc hộp chỉ mất ở bước 2: $x\psi$ và $\psi'$ không phải là bội của nhau. Với những hàm nào thì chúng là bội của nhau? Đó là con đường dẫn đến trạng thái có độ tản nhỏ nhất.
:::

## Độ tản nhỏ nhất

::: answer exr:cmt-atom-beam
(a) $\qty{37}{\micro m}$. (b) $\qty{6.1}{\micro m}$. (c) $s = \qty{4.3}{\micro m}$, và có. (d) $\qty{2.4}{mm}$.
:::

::: solution exr:cmt-atom-beam
(a) Giới hạn @eq:cmt-two-places là $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{0.10}{s}/\qty{2.88e-25}{kg} = \qty{3.66e-11}{m^2}$. Chia cho $\qty{1.0e-6}{m}$: ít nhất $\qty{37}{\micro m}$.

(b) Hai độ tản cùng bằng căn bậc hai của số này, $\qty{6.1}{\micro m}$.

(c) Từ giữa chặng đến mỗi đầu là một thời gian $t/2$. Vậy ở cả hai đầu, bình phương của độ tản là $s^2 + (\hbar t/4ms)^2$. Tích của hai số hạng không đổi, nên tổng của chúng nhỏ nhất khi hai số hạng bằng nhau. Từ đó $s^2 = \hbar t/4m$, tức là $s = \qty{4.3}{\micro m}$. Khi ấy tổng bằng $2s^2 = \hbar t/2m$. Đó đúng là giới hạn.

(d) Khối lượng nhỏ đi $1{,}6 \times 10^5$ lần, nên độ tản lớn lên bằng căn bậc hai của số ấy, tức là 400 lần. Electron cần ít nhất $\qty{2.4}{mm}$.
:::

::: answer exr:cmt-breathing
(a) $\qty{2.0}{MHz}$. (b) A: 0,35 và 1,41; B: 0,50 và 2,0. Động lượng có 1,41 và 2,0. (c) A, nhưng không phải mọi lúc. (d) A và B. (e) 1,1 và 2,1. (f) Mức $n = 1$.
:::

::: solution exr:cmt-breathing
(a) Các đường lặp lại sau $\qty{0.25}{\micro s}$. Đó là nửa chu kì, vì bó sóng rộng như nhau ở hai phía của vòng dao động. Vậy chu kì là $\qty{0.50}{\micro s}$ và tần số là $\qty{2.0}{MHz}$.

(b) A có 0,35 và 1,41, B có 0,50 và 2,0. Trong một phần tư chu kì, động lượng trở thành vị trí. Vậy lúc bó sóng hẹp nhất, hãy xem vị trí sẽ có độ tản bao nhiêu sau đó một phần tư chu kì. Con số ấy là độ tản của động lượng lúc này, theo đơn vị $\hbar/x_0$: 1,41 cho A và 2,0 cho B.

(c) A có $0{,}35 \times 1{,}41 = 0{,}49$, bằng $\frac12$ trong phạm vi sai số khi đọc hình. B có 1,0, gấp đôi giới hạn. Sau một phần tư chu kì, A lại nằm ở giới hạn. Ở khoảng giữa, hình elip của nó nằm nghiêng, và tích lớn hơn.

(d) Ở trạng thái thấp nhất, cả hai độ tản bằng 0,71. A và B đều có lúc có độ tản dưới con số này, nên cả hai ở trạng thái nén. Một trạng thái nén không nhất thiết nằm ở giới hạn.

(e) Vị trí trung bình đứng yên tại không, nên động lượng trung bình cũng bằng không. Khi ấy năng lượng là $\frac12\bigl((\Delta p)^2 + (\Delta x)^2\bigr)$ theo các đơn vị này. Với A, nó bằng $\frac12(1{,}99 + 0{,}12) = 1{,}1$, với B, nó bằng $\frac12(4{,}0 + 0{,}25) = 2{,}1$.

(f) Muốn có đường nằm ngang, độ tản của vị trí và của động lượng phải bằng nhau. C cho 1,22, và $1{,}22^2 = 1{,}5 = n + \frac12$. Vậy đó có thể là mức $n = 1$. Tích của nó là 1,5, không phải giới hạn $\frac12$. Cũng có những trạng thái khác cho đường nằm ngang.
:::

## Không đổi hay thay đổi

::: answer exr:cmt-which-constant
(a) Cả ba. (b) Năng lượng và tính chẵn lẻ. (c) Năng lượng. (d) Năng lượng. (e) Năng lượng và tính chẵn lẻ. (f) Tất cả.
:::

::: solution exr:cmt-which-constant
Bên ngoài không có gì thay đổi theo thời gian, nên năng lượng được bảo toàn trong mọi trường hợp.

(a) Không có lực nào, và trong không gian trống, đặt gương ở đâu cũng được. Động lượng và tính chẵn lẻ được bảo toàn.

(b) Lò xo kéo, nên động lượng thay đổi. $U = \frac12m\omega^2x^2$ có gương tại $x = 0$, và tính chẵn lẻ được bảo toàn.

(c) Thế năng là một con dốc thẳng. Có lực, và không có gương.

(d) Các vách làm động lượng quay ngược lại. Chiếc hộp có một cái gương, nhưng nó đứng tại $x = a/2$. Cái gương tại $x = 0$ sẽ đưa chiếc hộp sang phía bên kia của số không, nên tính chẵn lẻ này không được bảo toàn.

(e) Như câu (b): có lực, và có gương tại $x = 0$.

(f) Một mức là một trạng thái có năng lượng xác định. Giá trị trung bình của mọi đại lượng đều không đổi, chẳng hạn $\langle x\rangle = 0$, $\langle p\rangle = 0$ và $\langle x^2\rangle = 3{,}5\,x_0^2$. Dù vậy, động lượng của ion không phải là một đại lượng bảo toàn.
:::

::: answer exr:cmt-wells-in-time
(a) $\qty{10}{ps}$. (b) $\frac14$, $\frac12$, $\frac14$. (c) $\qty{2.1e-4}{eV}$. (d) 0 và 0,71. (e) $\qty{2.3}{ps}$ và $\hbar/2$. (f) Lúc nào cũng bằng 0.
:::

::: solution exr:cmt-wells-in-time
(a) Lúc $\qty{10}{ps}$, xác suất của giếng phải bằng 1.

(b) Số đầu tiên của mỗi trạng thái là biên độ cần tìm. Các trạng thái là $(1, \sqrt2, 1)/2$, $(1, 0, -1)/\sqrt2$ và $(1, -\sqrt2, 1)/2$. Bình phương lên, bạn được $\frac14$, $\frac12$ và $\frac14$.

(c) Gọi một bậc là $\hbar\omega$. Kim của ba trạng thái quay với các tần số $-\omega$, 0 và $+\omega$. Sau thời gian $t$ mà $\omega t = \pi$, hai kim ngoài đã quay nửa vòng. Danh sách khi ấy là $-(0, 0, 1)$, tức là giếng phải. Vậy $\hbar\omega = \pi\hbar/\qty{10}{ps} = h/\qty{20}{ps} = \qty{2.1e-4}{eV}$.

(d) Lúc $\qty{5}{ps}$, các xác suất là $\frac14$, $\frac12$ và $\frac14$. Vậy $\langle X\rangle = 0$ và $\langle X^2\rangle = \frac12$. Độ tản bằng 0,71.

(e) $t_X = 0{,}707 \times \qty{10}{ps}/\pi = \qty{2.25}{ps}$. Các năng lượng là $-\hbar\omega$, 0, $\hbar\omega$ với các xác suất ở câu (b), nên $\Delta E = \hbar\omega/\sqrt2 = \qty{1.46e-4}{eV}$. Tích bằng $\qty{3.3e-16}{eV.s}$, và đó là $\hbar/2$. Vị trí $X$ thay đổi nhanh hết mức mà độ tản của năng lượng cho phép.

(f) Lúc đầu, ảnh gương là giếng phải, và nó không chồng lên giếng trái chút nào. Vậy $\langle M\rangle = 0$. Cái gương giao hoán với $\hat{H}$, nên trung bình của nó mãi mãi bằng không. Bạn cũng có thể dùng câu (b): hai trạng thái ngoài có $M = +1$ với xác suất tổng cộng $\frac12$, trạng thái giữa có $M = -1$ cũng với xác suất $\frac12$.
:::

::: hint exr:cmt-falling-packet
Theo @eq:cmt-rate, một toán tử biến đổi với nhịp $\frac{i}{\hbar}[\hat{H}, \hat{A}]$. Hãy bắt đầu với $\hat{p}$. Với câu (b), hãy nhớ lại một hằng số cộng thêm làm gì với độ tản.
:::

::: answer exr:cmt-falling-packet
(d) Lúc đầu bó sóng hẹp lại. Nó hẹp nhất tại $t = -mK/(\Delta p)^2$. (e) $\qty{3.1}{mm}$, sau khi rơi $\qty{4.9}{m}$.
:::

::: solution exr:cmt-falling-packet
(a) $[\hat{H}, \hat{p}] = -F\,[\hat{x}, \hat{p}] = -i\hbar F$, nên nhịp biến đổi của động lượng là $\frac{i}{\hbar}(-i\hbar F) = F$. Đó là một con số, và nó cộng dồn thành $\hat{p}_t = \hat{p} + Ft$. Nhịp biến đổi của vị trí là $\hat{p}_t/m = \hat{p}/m + Ft/m$. Cộng dồn theo thời gian, bạn được công thức cho $\hat{x}_t$.

(b) Lực chỉ có mặt trong con số $Ft^2/2m$. Nó dời mọi kết quả đi cùng một đoạn, và điều đó không làm thay đổi độ tản mạn của chúng.

(c) Vậy chỉ cần xét $\hat{x} + \hat{p}\,t/m$. Bình phương của nó là $\hat{x}^2 + (\hat{x}\hat{p} + \hat{p}\hat{x})\,t/m + \hat{p}^2t^2/m^2$. Lấy trung bình rồi trừ đi bình phương của trung bình, $(\langle x\rangle + \langle p\rangle t/m)^2$. Xếp các số hạng theo luỹ thừa của $t$.

(d) Nếu $K$ âm, các phần của bó sóng chạy lại gần nhau: phần nào đứng bên phải thì chạy sang trái, so với trung bình. Bình phương của bề rộng là một parabol theo $t$. Đạo hàm $2K/m + 2(\Delta p)^2t/m^2$ của nó bằng không tại $t = -mK/(\Delta p)^2$. Sau đó bó sóng rộng ra mãi. Một thấu kính cho nguyên tử tạo ra một $K$ như thế.

(e) @eq:cmt-two-places cho $\hbar t/2m = \qty{1.055e-34}{J.s} \times \qty{1.0}{s}/\qty{3.35e-27}{kg} = \qty{3.15e-8}{m^2}$. Chia cho $\qty{10}{\micro m}$: ít nhất $\qty{3.1}{mm}$. Neutron rơi được $\frac12gt^2 = \qty{4.9}{m}$, và theo câu (b), điều này không ảnh hưởng gì đến độ tản.
:::

## Năng lượng và thời gian

::: answer exr:cmt-widths
(a) $\qty{5.6e-24}{s}$ và $\qty{1.7}{fm}$. (b) $\qty{3.0e-10}{eV}$. (c) $\qty{1.3}{Hz}$. (d) Độ rộng cho (a), đồng hồ cho (b) và (c).
:::

::: solution exr:cmt-widths
(a) $\tau = \hbar/\Gamma = \qty{6.58e-22}{MeV.s}/\qty{117}{MeV} = \qty{5.6e-24}{s}$. Ánh sáng đi được $\qty{1.7}{fm}$, chừng bằng đường kính của một proton.

(b) $\Gamma = \qty{6.58e-16}{eV.s}/\qty{2.2e-6}{s} = \qty{3.0e-10}{eV}$. Con số này bằng $3 \times 10^{-18}$ năng lượng nghỉ. Khối lượng của muon coi như xác định hoàn toàn.

(c) $\Gamma/h = 1/(2\pi\tau) = 1/(2\pi \times \qty{0.12}{s}) = \qty{1.3}{Hz}$.

(d) Không đồng hồ nào theo kịp $\qty{5.6e-24}{s}$, nhưng độ rộng $\qty{117}{MeV}$ thì dễ thấy. Với muon thì ngược lại: đối với đồng hồ, vài micrô giây là dài, còn không ai thấy nổi độ rộng $\qty{3.0e-10}{eV}$ trong $\qty{105.7}{MeV}$. Thời gian sống 0,12 s cũng dễ đo bằng đồng hồ. Độ rộng 1,3 Hz thì khó thấy, tuy những laser tốt nhất đủ sắc để làm việc ấy.
:::

::: answer exr:cmt-line-shape
(a) $\qty{2.0}{MHz}$. (b) 0,10 và gần bằng 0. Vạch có hai sườn dài là của các nguyên tử đứng yên. (c) $\qty{80}{ns}$. (d) Nó là vô hạn. (e) Không.
:::

::: solution exr:cmt-line-shape
(a) Cả hai vạch xuống còn nửa chiều cao tại $\qty{1.0}{MHz}$ ở mỗi bên, nên bề rộng là $\qty{2.0}{MHz}$.

(b) Tại $\qty{3}{MHz}$, một vạch vẫn còn 0,10 chiều cao của nó. @eq:cmt-line cho $1/(1 + 3^2) = 0{,}10$. Vậy đó là vạch của các nguyên tử đứng yên. Vạch kia là một hàm Gauss, vì vận tốc trong chất khí phân bố như thế. Tại đó nó chỉ còn $2^{-9} = 0{,}002$.

(c) $\tau = 1/(2\pi \times \qty{2.0}{MHz}) = \qty{80}{ns}$.

(d) Trung bình của bình phương tăng theo cửa sổ, không có điểm dừng. Vậy độ lệch chuẩn là vô hạn, và không phép đo nào tìm được một con số cố định: ai nhìn ra xa hơn thì được số lớn hơn. Bề rộng ở nửa chiều cao không gặp chuyện này.

(e) Không. Bề rộng của nó cho biết các nguyên tử chuyển động nhanh đến đâu. Bạn chỉ có thể nói rằng độ rộng tự nhiên nhỏ hơn $\qty{2}{MHz}$ nhiều, nên thời gian sống dài hơn $\qty{80}{ns}$ nhiều.
:::

::: hint exr:cmt-speed-limit
Một phép chiếu thoả mãn $\hat{A}^2 = \hat{A}$. Với câu (b), đặt kết quả (a) vào bất đẳng thức của @der:cmt-energy-time. Với câu (c), lấy đạo hàm của $\cos^2\varphi$.
:::

::: answer exr:cmt-speed-limit
(d) $h/(4\,\Delta E)$. (e) Nguyên tử nitơ mất đúng thời gian này, $\qty{20.9}{ps}$. Electron cần $\qty{10}{ps}$, còn giới hạn là $\qty{7.1}{ps}$. (f) Khoảng $10^{15}$ lần.
:::

::: solution exr:cmt-speed-limit
(a) $\langle A^2\rangle = \langle A\rangle = P$, vì chiếu lần thứ hai không thay đổi gì nữa. Vậy $(\Delta A)^2 = P - P^2$.

(b) Bất đẳng thức trong @der:cmt-energy-time là $\frac{\hbar}{2}\,|\mathrm{d}P/\mathrm{d}t| \le \Delta E\,\Delta A$. Đặt (a) vào.

(c) $\mathrm{d}P/\mathrm{d}t = -2\cos\varphi\sin\varphi\,\mathrm{d}\varphi/\mathrm{d}t$, và $\sqrt{P(1 - P)} = \cos\varphi\sin\varphi$ với các góc đến $90°$. Thừa số ấy mất đi, và còn lại $|\mathrm{d}\varphi/\mathrm{d}t| \le \Delta E/\hbar$. Lúc đầu $\varphi = 0$. Vậy $\varphi \le \Delta E\,t/\hbar$, và $P \ge \cos^2(\Delta E\,t/\hbar)$ cho đến khi góc bằng $90°$.

(d) Vuông góc nghĩa là $\varphi = \pi/2$. Việc này mất ít nhất $t = \pi\hbar/(2\,\Delta E) = h/(4\,\Delta E)$.

(e) Với amoniac, $\Delta E = \Delta/2$, nên giới hạn là $h/(2\Delta)$. Đó là $t_\mathrm{over}$ trong @eq:brk-above. Với ba cái giếng, $\Delta E = \qty{1.46e-4}{eV}$ và $h/(4\,\Delta E) = \qty{7.1}{ps}$. Electron cần $\qty{10}{ps}$, vì nó phải đi qua giếng giữa.

(f) $h/(4\,\Delta E) = \qty{4.14e-15}{eV.s}/\qty{4.0}{eV} = \qty{1.0e-15}{s}$. Vậy trong một giây nó lật được nhiều nhất $10^{15}$ lần. Các con chip thật chậm hơn thế $10^5$ lần có dư.
:::

::: answer exr:cmt-loan
(a) $\qty{1.4}{fm}$. (b) Câu nói rằng năng lượng ấy được vay. (c) $\qty{0.20}{nm}$. (d) $\qty{0.20}{nm}$. (e) Vì chỉ có thể ghép ra một độ dài duy nhất.
:::

::: solution exr:cmt-loan
(a) $\hbar c/\qty{140}{MeV} = \qty{197.3}{MeV.fm}/\qty{140}{MeV} = \qty{1.41}{fm}$.

(b) Câu nói rằng năng lượng được vay. $\hat{H}$ giao hoán với chính nó, nên xác suất của mỗi năng lượng không đổi ở mọi thời điểm. Không có khoảng thời gian ngắn nào mà ở đó chuyện lại khác đi. Còn @eq:cmt-energy-time nói về nhịp của những thay đổi, chứ không nói về một món nợ.

(c) Thời gian là $\qty{6.58e-16}{eV.s}/\qty{2.0}{eV} = \qty{0.33}{fs}$. Tốc độ là $\sqrt{2 \times \qty{1.602e-19}{J}/\qty{9.11e-31}{kg}} = \qty{5.93e5}{m/s}$. Vậy electron vào sâu $\qty{0.20}{nm}$.

(d) $1/\kappa = \hbar/\sqrt{2m \times \qty{1.0}{eV}} = \qty{0.20}{nm}$. Ở đây chẳng có gì được vay. Cái đuôi thuộc về một trạng thái có đúng một năng lượng xác định.

(e) Từ $\hbar$, khối lượng và một năng lượng, bạn chỉ ghép được một độ dài duy nhất, sai khác một thừa số. Với electron, đó là $\hbar/\sqrt{2mE}$, với pion, đó là $\hbar/mc$. Câu chuyện nào dùng ba đại lượng này cũng phải đi đến đó. Câu chuyện đúng cho pion thì giống câu (d): trường của nó giảm như một cái đuôi có độ dài ấy. Các con số khớp nhau không chứng tỏ rằng câu chuyện là thật.
:::
