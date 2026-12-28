---
title: Lời giải
source: content/F5-computational-physics/06-ordinary-differential-equations/solutions.md
source_hash: "1dab51ed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ode-ready
1. Đặt $v = y'$, ta được $y' = v$ và $v' = -y$.
2. $y(0{,}1) \approx 1 + 0{,}1 \times (-2) = 0{,}8$. Giá trị đúng là $e^{-0{,}2} = 0{,}81873$, nên bước này cho kết quả thấp hơn $0{,}0187$.
3. $f(t + h, y + k) \approx f(t, y) + h\,\partial f/\partial t + k\,\partial f/\partial y$.
4. $q = a(1 - e) = 2{,}2 \times 0{,}15$ au $= 0{,}33$ au.
:::

::: answer chk:ode-first-order
1. Trạng thái là $(y, y', y'')$. Đặt $y_1 = y$, $y_2 = y'$ và $y_3 = y''$, ta có $y_1' = y_2$, $y_2' = y_3$ và $y_3' = -y_1 y_3$.
2. Hàm $|y|$ thoả mãn, với $L = 1$, vì $\bigl||a| - |b|\bigr| \le |a - b|$. Hàm $\sqrt{|y|}$ thì không: độ dốc $1/(2\sqrt{|y|})$ của nó không bị chặn ở gần 0.
3. Mỗi bước nhân $y$ với $1 - 0{,}5 = 0{,}5$, nên $y(2) \approx 0{,}5^4 = 0{,}0625$. Giá trị đúng là $e^{-2} = 0{,}13534$, lớn hơn hai lần.
:::

::: answer chk:ode-runge-kutta
1. $k_1 = -2$, giá trị tại điểm giữa là $1 - 0{,}05 \times 2 = 0{,}9$, và $k_2 = -1{,}8$. Vậy $y(0{,}1) \approx 1 - 0{,}18 = 0{,}82$. Bước Euler cho 0,8, còn $e^{-0{,}2} = 0{,}81873$. Sai số giảm từ $-0{,}0187$ xuống $+0{,}0013$.
2. Tỉ số là $3{,}2 \times 10^{-5}/2{,}0 \times 10^{-6} = 16 = 2^4$, nên bậc của phương pháp là 4.
3. $y_{n+1} = y_n + h f(t_n + h/2)$, tức là quy tắc trung điểm cho $\int f\,\mathrm{d}t$ trên bước đó.
:::

::: answer chk:ode-adaptive
1. Theo @eq:ode-doubling, sai số của 1,000310 vào khoảng $(1{,}000250 - 1{,}000310)/15 = -4{,}0 \times 10^{-6}$. Giá trị đã hiệu chỉnh là $1{,}000310 + 0{,}000004 = 1{,}000314$.
2. Không, vì $3{,}2 \times 10^{-9} > 10^{-10}$. Bước được thử lại với $h_\mathrm{new} = 0{,}9 \times 2 \times (1/32)^{1/5}$ ngày $= 0{,}9$ ngày.
3. Tăng $2^{1/5} = 1{,}15$ lần, vì số bước tỉ lệ với $\mathrm{Tol}^{-1/5}$.
:::

## Hệ phương trình và phương pháp Euler

::: answer exr:ode-predict-check
(a) Cách Mặt Trời 12,09 au, xa hơn cả Sao Thổ. (b) Khoảng 16 lần, từ 13,4 đến 15,7 với dao động tử và từ 18,3 đến 16,3 với quỹ đạo. (c) Khoảng 76 lần.
:::

::: solution exr:ode-predict-check
(a) Bảng của `ExampleEuler_orbit` cho 12,089 au với 1207 bước, mỗi bước 0,9998 ngày. Gần điểm cận nhật, mỗi bước đi theo tiếp tuyến, một đường thẳng, trong khi đường đi thật cong về phía Mặt Trời. Sao chổi rơi vào chỗ xa hơn, với tốc độ quá lớn so với chỗ đó, nên năng lượng quỹ đạo của nó tăng sau mỗi bước, giống như với dao động tử. Quỹ đạo phình ra, và cuối cùng sao chổi ở rất xa.

(b) Với dao động tử, tỉ số giữa hai sai số liên tiếp lúc đầu là 13,45 và cuối cùng là 15,74. Với quỹ đạo, các tỉ số là 18,3; 17,2; 16,6 và 16,3. Cả hai dãy đều tiến tới $16 = 2^4$, ứng với bậc của RK4.

(c) Với $\mathrm{Tol} = 10^{-10}$, các bước dài từ 0,374 ngày đến 28,41 ngày. Tỉ số là 76, gần với con số 80 của lựa chọn thứ ba.
:::

::: answer exr:ode-drag
(a) $x' = v_x$, $z' = v_z$, $v_x' = -(k/m)|\mathbf{v}|v_x$ và $v_z' = -g - (k/m)|\mathbf{v}|v_z$. (b) $x = z = 1{,}0$ m, $v_x = 9{,}8586$ m/s và $v_z = 8{,}8776$ m/s. (c) Khi không có lực cản, $v_z = 9{,}019$ m/s, nên lực cản làm giảm 0,141 m/s.
:::

::: solution exr:ode-drag
(a) Trạng thái là $(x, z, v_x, v_z)$. Các toạ độ thay đổi với tốc độ $v_x$ và $v_z$. Vận tốc thay đổi với tốc độ bằng gia tốc, gồm trọng lực và lực cản. Lực cản ngược hướng với $\mathbf{v}$ và có độ lớn $(k/m)|\mathbf{v}|^2$.

(b) Lúc đầu $|\mathbf{v}| = \sqrt{200} = 14{,}1421$ m/s, nên $(k/m)|\mathbf{v}| = 0{,}141421\ \mathrm{s^{-1}}$. Các gia tốc là $a_x = -0{,}141421 \times 10 = -1{,}41421\ \mathrm{m/s^2}$ và $a_z = -9{,}81 - 1{,}41421 = -11{,}22421\ \mathrm{m/s^2}$. Một bước 0,1 s cho $x = 0{,}1 \times 10 = 1{,}0$ m và $z = 1{,}0$ m. Vận tốc trở thành $v_x = 10 - 0{,}141421 = 9{,}85858$ m/s và $v_z = 10 - 1{,}122421 = 8{,}87758$ m/s.

(c) Khi không có lực cản, $v_z = 10 - 0{,}981 = 9{,}019$ m/s. Lực cản làm $v_z$ giảm thêm 0,141 m/s. Các toạ độ sau bước đầu tiên như nhau trong cả hai trường hợp. Phương pháp Euler dịch chuyển chúng theo vận tốc ở đầu bước, khi lực cản chưa kịp tác dụng.
:::

::: answer exr:ode-blowup
(a) $y = 1/(1 - t)$, tiến ra vô cùng tại $t = 1$. (b) $|a^2 - b^2| = |a + b|\,|a - b| \le 2Y|a - b|$. Định lí chỉ cho một nghiệm trên một khoảng, và nghiệm này ra khỏi mọi miền bị chặn. (c) Các giá trị không ổn định dần khi $h$ giảm, nên chúng không xấp xỉ cho đại lượng nào cả.
:::

::: solution exr:ode-blowup
(a) Viết $\mathrm{d}y/y^2 = \mathrm{d}t$ rồi lấy tích phân: $-1/y = t + C$. Điều kiện đầu $y(0) = 1$ cho $C = -1$, nên $y = 1/(1 - t)$. Nghiệm tiến ra vô cùng khi $t \to 1$.

(b) Với $|a| \le Y$ và $|b| \le Y$ thì $|a + b| \le 2Y$, nên $|a^2 - b^2| \le 2Y|a - b|$. Điều kiện được thoả mãn trên mọi miền bị chặn, nhưng với một hằng số tăng theo kích thước của miền. Khi đó định lí cho một nghiệm trên một khoảng nào đó, mà không nói gì về độ dài của khoảng. Ở đây nghiệm vượt qua mọi chặn $Y$ trước $t = 1$, nên không có miền nào chứa trọn nghiệm cho tới $t = 1$.

(c) Khi bước ngắn đi mười lần, $y(1)$ tăng khoảng 5 lần, rồi khoảng 6 lần. Các giá trị tăng không giới hạn, giống như nghiệm thật ở gần $t = 1$. Không giá trị nào là xấp xỉ của $y(1)$, vì $y(1)$ không tồn tại. Chương trình có thể nhận ra điều này bằng cách chia đôi bước rồi so sánh: ở đây hai kết quả khác nhau nhiều lần, chứ không phải một phần nhỏ. Một bước thích nghi, như ở @sec:ode-adaptive, sẽ co lại mãi khi $t$ tới gần 1.
:::

::: answer exr:ode-euler-energy
(a) Biên độ tăng $\sqrt{1 + h^2}$ lần sau mỗi bước, và có $T/h$ bước. (b) $h \le 3{,}17 \times 10^{-4}$, khoảng 198 000 bước. (c) $h \le 0{,}47$, khoảng 134 bước.
:::

::: solution exr:ode-euler-energy
(a) Theo @eq:ode-euler-growth, bình phương biên độ tăng $1 + h^2$ lần sau mỗi bước, nên biên độ tăng $(1 + h^2)^{1/2}$ lần. Sau $T/h$ bước, hệ số là $(1 + h^2)^{T/(2h)}$. Logarit của nó là $\tfrac{T}{2h}\ln(1 + h^2)$. Với bước ngắn, $\ln(1 + h^2) \approx h^2$, nên logarit gần bằng $hT/2$, và hệ số gần bằng $e^{hT/2}$.

(b) Biên độ tăng không quá 1 phần trăm nếu $hT/2 \le \ln 1{,}01 = 0{,}0099503$. Với $T = 20\pi = 62{,}832$, điều này đòi hỏi $h \le 2 \times 0{,}0099503/62{,}832 = 3{,}167 \times 10^{-4}$. Tức là $62{,}832/(3{,}167 \times 10^{-4})$, khoảng 198 000 bước.

(c) Phần hao hụt sau $T/h$ bước vào khoảng $(T/h)\,h^6/144 = T h^5/144$. Nó nhỏ hơn 0,01 nếu $h^5 \le 1{,}44/62{,}832 = 0{,}022918$, tức là $h \le 0{,}470$. Như vậy cần khoảng $62{,}832/0{,}470 = 134$ bước. Một lượt chạy 134 bước kết thúc với biên độ 0,99043, hao hụt 0,96 phần trăm. RK4 cần ít bước hơn phương pháp Euler khoảng 1500 lần, dù mỗi bước tốn bốn lần tính độ dốc.
:::

## Các phương pháp Runge-Kutta

::: answer exr:ode-heun
(a) Kết quả của nó khớp với chuỗi Taylor đến số hạng $h^2$. (b) $y_{n+1} = y_n + \tfrac{h}{2}\bigl(f(t_n) + f(t_n + h)\bigr)$, tức là quy tắc hình thang. (c) $k_2 = \lambda y_n(1 + z)$ cho hệ số $1 + z + z^2/2$.
:::

::: solution exr:ode-heun
(a) Khai triển $k_2$ đến bậc nhất theo $h$, như ở @sec:ode-runge-kutta: $k_2 = f + h\,\partial f/\partial t + h k_1\,\partial f/\partial y + O(h^2)$, với mọi đại lượng lấy tại $(t_n, y_n)$. Khi đó
$$ y_{n+1} = y_n + h f + \frac{h^2}{2}\Bigl(\frac{\partial f}{\partial t} + f\frac{\partial f}{\partial y}\Bigr) + O(h^3). $$
Nghiệm đúng có $y'' = \partial f/\partial t + f\,\partial f/\partial y$, nên chuỗi Taylor của nó có cùng các số hạng đến $h^2$. Sai số của một bước có bậc $h^3$, và phương pháp có bậc 2.

(b) Cả hai độ dốc đều không phụ thuộc $y$: $k_1 = f(t_n)$ và $k_2 = f(t_n + h)$. Bước này chính là quy tắc hình thang cho $\int f\,\mathrm{d}t$ trên một khoảng.

(c) $k_1 = \lambda y_n$ và $k_2 = \lambda(y_n + h\lambda y_n) = \lambda y_n(1 + z)$. Vậy $y_{n+1} = y_n + \tfrac{h\lambda y_n}{2}(2 + z) = y_n(1 + z + z^2/2)$. Phương pháp điểm giữa cho cùng hệ số này, vì cả hai đều khớp với $e^z$ đến $z^2$ và chỉ dùng hai độ dốc.
:::

::: answer exr:ode-rk4-stability
(a) $z = -2{,}785$. (b) $|R(ih)|^2 = 1 - h^6/72 + h^8/576$, nhỏ hơn 1 khi và chỉ khi $h^2 < 8$. (c) $h \le 2{,}785 \times 10^{-3}$ s.
:::

::: hint exr:ode-rk4-stability
Ở câu (a), $R(z)$ có giá trị nhỏ nhất là $0{,}27$ ở gần $z = -1{,}6$, nên nó không bao giờ đạt tới $-1$. Hãy tìm điểm mà tại đó $R(z) = 1$ trở lại, và chia $R(z) - 1$ cho $z$. Ở câu (b), dùng công thức của $|R(ih)|^2$ ở @sec:ode-runge-kutta.
:::

::: solution exr:ode-rk4-stability
(a) $R(-2) = 1 - 2 + 2 - \tfrac43 + \tfrac23 = \tfrac13$. $R(-3) = 1 - 3 + 4{,}5 - 4{,}5 + 3{,}375 = 1{,}375$. Vậy điều kiện $|R| \le 1$ bị vi phạm ở đâu đó giữa $-2$ và $-3$. Giá trị nhỏ nhất của $R$ trên trục thực vào khoảng 0,27, ở gần $z = -1{,}60$, nên $R$ luôn dương, và điều kiện bị vi phạm tại chỗ $R(z) = 1$. Khi đó $z(1 + z/2 + z^2/6 + z^3/24) = 0$. Ngoài nghiệm $z = 0$, ta cần $z^3 + 4z^2 + 12z + 24 = 0$. Đa thức bậc ba này bằng $+0{,}0038$ tại $-2{,}785$ và $-0{,}0092$ tại $-2{,}786$, nên nghiệm của nó là $z = -2{,}785$. Với $-2{,}785 \le z \le 0$ thì $|R(z)| \le 1$.

(b) Với $z = ih$, @sec:ode-runge-kutta cho $|R(ih)|^2 = 1 - h^6/72 + h^8/576$. Biểu thức này nhỏ hơn 1 khi $h^8/576 < h^6/72$, tức là $h^2 < 8$, hay $h < 2\sqrt2 = 2{,}83$. Khi đó biên độ giảm dần. Với $h > 2\sqrt2$, biên độ tăng dần. Tại $h = 2{,}8$ bình phương này là 0,866, còn tại $h = 2{,}9$ nó là 1,42.

(c) Ở đây $z = -1000h$, với $h$ tính bằng giây. Nghiệm tính được không tăng nếu $1000h \le 2{,}785$, tức là $h \le 2{,}785 \times 10^{-3}$ s. Bản thân quá trình suy giảm chỉ kéo dài khoảng một mili giây, nên sau vài mili giây, giới hạn này do phương pháp áp đặt, chứ không phải do độ chính xác ta cần.
:::

::: answer exr:ode-order-measure
(a) 3,24; 3,79; 3,93 và 3,97, gần 4: bậc 2. (b) Khoảng 54 400 bước. (c) Khoảng $1{,}1 \times 10^8$ bước.
:::

::: solution exr:ode-order-measure
(a) $0{,}6319/0{,}1952 = 3{,}24$, $0{,}1952/0{,}05146 = 3{,}79$, $0{,}05146/0{,}01311 = 3{,}93$ và $0{,}01311/0{,}003304 = 3{,}97$. Các tỉ số tiến tới $4 = 2^2$, nên bậc của phương pháp là 2. Cũng như với phương pháp Euler, bậc chỉ lộ ra khi bước đã đủ ngắn.

(b) Sai số của RK4 tỉ lệ với $n^{-4}$ khi dùng $n$ bước. Từ hàng cuối của bảng, $n = 19\,312 \times (6{,}292 \times 10^{-9}/10^{-10})^{1/4} = 19\,312 \times 2{,}816 = 54\,390$. Một lượt chạy 54 390 bước kết thúc lệch $1{,}01 \times 10^{-10}$ au.

(c) Sai số của phương pháp điểm giữa tỉ lệ với $n^{-2}$. Vậy $n = 19\,312 \times (3{,}304 \times 10^{-3}/10^{-10})^{1/2} = 19\,312 \times 5748 = 1{,}11 \times 10^8$ bước. Số bước này gấp 2000 lần số bước của RK4, với một nửa số lần tính độ dốc cho mỗi bước.
:::

## Bước thích nghi

::: answer exr:ode-doubling-order
(a) 3 thay cho 15, và $1/3$ thay cho $1/5$. (b) $2^p - 1$ và $1/(p + 1)$.
:::

::: solution exr:ode-doubling-order
(a) Một bước của phương pháp điểm giữa gây sai số $\mathbf{C}h^3$. Hai nửa bước gây sai số $2\mathbf{C}(h/2)^3 = \mathbf{C}h^3/4$. Vậy $\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two} \approx \tfrac34\mathbf{C}h^3$, gấp 3 lần sai số của $\mathbf{y}_\mathrm{two}$. Do đó $\mathbf{y}_\mathrm{two} - \mathbf{y} \approx (\mathbf{y}_\mathrm{one} - \mathbf{y}_\mathrm{two})/3$. Ước lượng này tăng theo $h^3$, nên bước đưa nó về đúng dung sai là $h(\mathrm{Tol}/\mathrm{err})^{1/3}$.

(b) Sai số của một bước với phương pháp bậc $p$ là $\mathbf{C}h^{p+1}$. Hai nửa bước gây sai số $2\mathbf{C}(h/2)^{p+1} = \mathbf{C}h^{p+1}/2^p$. Hiệu giữa hai kết quả gấp $(2^p - 1)$ lần sai số đó, nên số chia là $2^p - 1$. Số mũ trong @eq:ode-new-step là $1/(p + 1)$. Với $p = 4$, ta được 15 và $1/5$.
:::

::: answer exr:ode-tol-steps
(a) 1440, 1600, 1710, 1800 và 1840. (b) $\mathrm{Tol} \approx 5 \times 10^{-14}$ và khoảng 1100 bước. (c) 13 500 lần tính độ dốc, so với 217 560: ít hơn 16 lần.
:::

::: solution exr:ode-tol-steps
(a) $1{,}44 \times 10^{-5}/10^{-8} = 1440$, rồi đến 1600, 1710, 1800 và 1840. Tỉ số tăng chậm khi dung sai giảm.

(b) Với tỉ số gần 1850, sai số $10^{-10}$ au đòi hỏi $\mathrm{Tol} \approx 10^{-10}/1850 = 5{,}4 \times 10^{-14}$. Số bước tỉ lệ với $\mathrm{Tol}^{-1/5}$, nên cần $627 \times (10^{-12}/5{,}4 \times 10^{-14})^{1/5} = 627 \times 1{,}79 = 1124$ bước. Lượt chạy với 1123 bước xác nhận điều này.

(c) Lượt chạy thích nghi thực hiện $1123 + 2 = 1125$ lần thử, mỗi lần 12 lần tính độ dốc, tổng cộng 13 500 lần. Bước cố định cần 54 390 bước, mỗi bước 4 lần tính độ dốc, tổng cộng 217 560 lần. Với cùng sai số, bước thích nghi rẻ hơn 16 lần. Mức tiết kiệm càng lớn khi tâm sai của quỹ đạo càng lớn.
:::

::: answer exr:ode-energy-check
(a) Hai đạo hàm theo thời gian triệt tiêu từng số hạng một. (b) Ngắn đi $1{,}1 \times 10^{-5}$ lần chính nó, tức 0,0134 ngày. (c) Sao chổi tới điểm cận nhật sớm 0,0134 ngày và đi thêm $0{,}0401 \times 0{,}0134 = 5{,}4 \times 10^{-4}$ au. (d) Phép kiểm tra ở cuối chỉ thấy một nửa sự thay đổi. (e) Không: một giá trị sai của $\mu$, hay một hành tinh bị bỏ sót, vẫn giữ nguyên $E$ và $L$.
:::

::: hint exr:ode-energy-check
Ở câu (a), lấy đạo hàm của $E$ và $L$ rồi thay các phương trình chuyển động vào. Ở câu (b), lấy logarit: $\mathrm{d}P/P = -\tfrac32\,\mathrm{d}E/E$. Ở câu (c), sao chổi đi trước một khoảng thời gian $\delta t$ sẽ cách sao chổi thật một đoạn $v_\mathrm{p}\,\delta t$ dọc theo quỹ đạo.
:::

::: solution exr:ode-energy-check
(a) $\mathrm{d}E/\mathrm{d}t = \mathbf{v}\cdot\mathbf{v}' + \mu\,\mathbf{r}\cdot\mathbf{r}'/r^3 = -\mu\,\mathbf{v}\cdot\mathbf{r}/r^3 + \mu\,\mathbf{r}\cdot\mathbf{v}/r^3 = 0$. Ở đây $\mathrm{d}r/\mathrm{d}t = \mathbf{r}\cdot\mathbf{v}/r$. Với $L$: $\mathrm{d}L/\mathrm{d}t = v_x v_y + x v_y' - v_y v_x - y v_x'$. Số hạng thứ nhất và thứ ba triệt tiêu nhau. Hai số hạng còn lại cho $-\mu x y/r^3 + \mu y x/r^3 = 0$.

(b) Năng lượng của một quỹ đạo liên kết là âm, và một thay đổi bằng $+7{,}4 \times 10^{-6}$ lần chính nó làm năng lượng âm hơn. Từ $P \propto |E|^{-3/2}$, ta có $\mathrm{d}P/P = -\tfrac32 \times 7{,}4 \times 10^{-6} = -1{,}11 \times 10^{-5}$. Với $P = 1206{,}71$ ngày, chu kì ngắn đi 0,0134 ngày, khoảng 19 phút.

(c) Sau mười ngày đầu, sao chổi tính được chuyển động trên một quỹ đạo hơi nhỏ hơn, với chu kì ngắn hơn. Nó trở về điểm cận nhật sớm 0,0134 ngày. Đến cuối lượt chạy, nó đã vượt qua điểm cận nhật một đoạn $0{,}0401 \times 0{,}0134 = 5{,}4 \times 10^{-4}$ au. Tại điểm cận nhật, quỹ đạo hướng theo chiều $+y$, nên sai số nằm dọc theo quỹ đạo, về phía trước. Sự thay đổi của $L$ hầu như không làm đổi hình dạng quỹ đạo, vì vậy gần như toàn bộ sai số là sai số về thời gian.

(d) Ở cuối lượt chạy, $E$ chỉ lệch $+3{,}6 \times 10^{-6}$. Chu kì tính từ giá trị này chỉ ngắn đi 0,0065 ngày, bằng một nửa khoảng đến sớm thật. Khoảng ấy tích luỹ dần trong suốt vòng quỹ đạo, theo năng lượng mà quỹ đạo có vào từng lúc. Phép kiểm tra ở cuối chỉ thấy năng lượng ở cuối, chứ không thấy năng lượng mà sao chổi đã có trên đường đi.

(e) Không. Các phương trình bảo toàn $E$ và $L$ với mọi giá trị của $\mu$. Một chương trình dùng $\mu$ sai vẫn bảo toàn $E$ và $L$ của chính nó đến từng chữ số, nhưng chu kì vẫn sai. Một mô hình chỉ có riêng Mặt Trời bảo toàn $E$ chính xác, trong khi sao chổi thật, bị Sao Mộc kéo, thì không. Sự bảo toàn kiểm tra phương pháp, chứ không kiểm tra mô hình.
:::
