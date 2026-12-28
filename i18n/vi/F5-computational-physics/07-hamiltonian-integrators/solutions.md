---
title: Lời giải
source: content/F5-computational-physics/07-hamiltonian-integrators/solutions.md
source_hash: "b905934c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ham-ready
1. $E = (0 + 1)/2 = 1/2$. Điểm chạy quanh đường tròn bán kính 1 có tâm ở gốc toạ độ.
2. Bước này cho $q = 1$ và $\dot q = -0{,}1$. Vậy $q^2 + \dot q^2 = 1{,}01$, lớn hơn lúc đầu đúng bằng thừa số $1 + h^2 = 1{,}01$.
3. $|1 \times 1 - 0{,}5 \times (-0{,}5)| = 1{,}25$.
4. $E = -4\pi^2/2 = -2\pi^2 = -19{,}74\ \mathrm{au^2/yr^2}$.
:::

::: answer chk:ham-phase-space
1. $\dot q = \partial H/\partial p = p$ và $\dot p = -\partial H/\partial q = -q^3$.
2. 0,2. Theo định lí Liouville, mảng trạng thái giữ nguyên diện tích, dù hình dạng của nó thay đổi.
3. Định thức là $1 + h^2\cos q$. Tại $q = 0$ nó bằng $1{,}04$, còn tại $q = \pi$ nó bằng $0{,}96$.
:::

::: answer chk:ham-leapfrog
1. Nửa cú hích cho $p = -0{,}25$, bước trôi cho $q = 0{,}875$, và nửa cú hích thứ hai cho $p = -0{,}25 - 0{,}25 \times 0{,}875 = -0{,}46875$. Khi đó $q^2 + p^2 = 0{,}765625 + 0{,}219727 = 0{,}98535$.
2. 1001 lần: một lần trước bước đầu tiên, và một lần trong mỗi bước.
3. $h < 2/\omega = 0{,}2$ s.
:::

::: answer chk:ham-energy
1. Ở đây $\omega h = 2\pi/32 = 0{,}196$, và $\omega^2h^2/4 = 0{,}00964$, vào khoảng 0,96 phần trăm.
2. Mỗi bước làm mất $h^6/72 - h^8/576 = 8{,}84 \times 10^{-7}$ năng lượng. Một chu kì có $2\pi/0{,}2 = 31{,}4$ bước, nên mỗi chu kì mất $2{,}78 \times 10^{-5}$.
3. Nó giữ $\tilde H = p^2/2 + (1 - h^2/4)\,q^2/2$ của @eq:ham-shadow-osc. Nó không giữ $H$: $H$ dao động bên trong dải của nó. Nó cũng không giữ pha: dao động tử tính được chạy nhanh hơn dao động tử thật.
:::

::: answer chk:ham-orbits
1. Độ quay tỉ lệ với $h^2$, và bước ngắn đi 4 lần. Vậy độ quay là $-0{,}0150/16 = -9{,}4 \times 10^{-4}$ rad mỗi vòng.
2. Kích thước $a$ của một quỹ đạo do năng lượng quyết định, $a = -GM/(2E)$. Phương pháp nhảy cóc giữ năng lượng trong một dải hẹp, nên $a$ vẫn đúng. Không đại lượng nào mà nó giữ lại quyết định hướng của quỹ đạo. Lực của hàm Hamilton bóng không đúng bằng $1/r^2$, nên $\mathbf{A}$ không cố định. Sai số về hướng cộng dồn từ vòng này sang vòng khác, giống như pha của dao động tử.
3. Chọn mỗi bước theo cả hai đầu của nó, để quy tắc đọc ngược cũng như đọc xuôi. Khi đó phương pháp khả nghịch, và điều này chặn được sự trôi trên những quỹ đạo như vậy, nhưng nói chung không có hàm Hamilton bóng. Hoặc đổi thời gian, để một bước cố định trong thời gian mới trở nên ngắn khi gần điểm cận nhật. Chỉ cách thứ hai giữ được hàm bóng, vì theo thời gian mới bước là cố định.
:::

::: answer chk:ham-reversal
1. Nửa cú hích với $-1$ cho $p = -0{,}75 + 0{,}5 \times 0{,}5 = -0{,}5$. Bước trôi cho $q = 0{,}5 + 0{,}5 = 1$. Nửa cú hích thứ hai cho $p = -0{,}5 + 0{,}5 \times 1 = 0$. Bước đã về lại $(1, 0)$.
2. Mỗi cặp bước nhân biên độ với $|R(0{,}5i)|^2 = 0{,}999790$. Sau 1000 cặp, thừa số là $0{,}999790^{1000} = 0{,}810$.
3. Mỗi phép tính đều làm tròn kết quả, nên mỗi con số mất đi một chút. Bước lui làm việc trên các số đã làm tròn, và không lấy lại được phần đã mất.
:::

## Không gian pha

::: answer exr:ham-predict-check
(a) 1,85 lần, do diện tích bị giãn ra. (b) 45 phần trăm. (c) Trong khoảng từ 0,997590 đến 1 lần giá trị ban đầu. (d) Diện tích giữ nguyên.
:::

::: solution exr:ham-predict-check
(a) Với $h = 2\pi/64$, $(1 + h^2)^{64} = 1{,}84762$. Ma trận của bước Euler có định thức $1 + h^2$, nên mỗi bước giãn mọi diện tích theo thừa số ấy. Với dao động tử, năng lượng tỉ lệ với diện tích bên trong đường tròn đi qua trạng thái, nên năng lượng tăng theo diện tích.

(b) Phép thử cho 0,451617. Mỗi bước nhân năng lượng với $|R(ih)|^2 = 1 - 1{,}24 \times 10^{-8}$. Thừa số này như nhau ở mọi bước và nhỏ hơn 1, nên các hao hụt cứ nhân dồn lên nhau. Không có gì trong bước trả năng lượng lại.

(c) Phương pháp nhảy cóc giữ đúng $\tilde H$, và @eq:ham-band giữ $H$ ở giữa $\tilde H$ và $\tilde H/(1 - h^2/4)$. Lần chạy bắt đầu ở mép trên của dải ấy, nên $H/H_0$ nằm giữa 0,997590 và 1 trong suốt một triệu chu kì.

(d) Theo định lí Liouville, diện tích được giữ nguyên. Trong @fig:ham-phase, đĩa có diện tích 0,38485 bị kéo thành một cung mảnh khi $t = 19$. Đa giác gồm 720 trạng thái trên biên của nó giữ diện tích 0,38484, sai lệch không quá 0,00001.
:::

::: answer exr:ham-hamilton-check
(a) $\dot z = p/m$ và $\dot p = -mg$. (b) $p = p_0 - mgt$ và $z = z_0 + p_0t/m - \tfrac12 gt^2$. (c) Các parabol. (d) Ma trận $\begin{pmatrix} 1 & t/m \\ 0 & 1 \end{pmatrix}$ có định thức 1.
:::

::: solution exr:ham-hamilton-check
(a) $\partial H/\partial p = p/m$ và $-\partial H/\partial z = -mg$. Khi đó $m\ddot z = \dot p = -mg$, chính là định luật thứ hai của Newton với trọng lực.

(b) $\dot p = -mg$ không đổi, nên $p = p_0 - mgt$. Khi đó $\dot z = p_0/m - gt$, và $z = z_0 + p_0t/m - \tfrac12 gt^2$.

(c) Trên một đường $H = E$, $z = E/(mg) - p^2/(2m^2g)$. Mỗi đường là một parabol, cao nhất tại $p = 0$, là lúc quả bóng đổi chiều.

(d) Ánh xạ là $(z, p) = \begin{pmatrix} 1 & t/m \\ 0 & 1 \end{pmatrix}(z_0, p_0) + \bigl(-\tfrac12 gt^2,\ -mgt\bigr)$. Phép tịnh tiến dời mọi điểm đi cùng một lượng nên không làm thay đổi diện tích. Ma trận là một phép trượt với định thức $1 \times 1 - 0 = 1$. Vậy ánh xạ giữ nguyên diện tích, đúng như định lí Liouville khẳng định.
:::

::: answer exr:ham-friction
(a) $\dot q = p$ và $\dot p = -q - \gamma p$. (b) $-\gamma$. (d) $\ln 2/\gamma = 6{,}93$. (e) Không.
:::

::: solution exr:ham-friction
(b) Độ phân kì là $\partial\dot q/\partial q + \partial\dot p/\partial p = 0 + (-\gamma) = -\gamma$.

(c) Trong một khoảng thời gian ngắn $\delta t$, $(q, p)$ chuyển thành $\bigl(q + p\,\delta t,\ p - (q + \gamma p)\,\delta t\bigr)$. Ma trận các đạo hàm là $\begin{pmatrix} 1 & \delta t \\ -\delta t & 1 - \gamma\,\delta t \end{pmatrix}$. Định thức của nó là $1 - \gamma\,\delta t + \delta t^2$, tức là $1 - \gamma\,\delta t$ nếu bỏ qua số hạng $\delta t^2$. Sau thời gian $t$, diện tích thay đổi theo thừa số $(1 - \gamma\,\delta t)^{t/\delta t}$, và thừa số này dần tới $e^{-\gamma t}$.

(d) $e^{-0{,}1t} = 1/2$ cho $t = \ln 2/0{,}1 = 6{,}93$, tính theo đơn vị thời gian của dao động tử.

(e) Mọi $H(q, p)$ có đạo hàm cấp hai liên tục đều cho một dòng có độ phân kì bằng không, như ở @sec:ham-phase-space. Dòng này có độ phân kì $-\gamma$, nên không có $H$ nào như thế, với $p = \dot q$, sinh ra nó.
:::

::: answer exr:ham-euler-area
(b) $n = 3968$. (c) Gấp 62 lần.
:::

::: solution exr:ham-euler-area
(a) Một chu kì dài $2\pi$, nên $h = 2\pi/n$ và $h^2 = 4\pi^2/n^2$. Sau $n$ bước, năng lượng được nhân với $(1 + 4\pi^2/n^2)^n$.

(b) Lấy logarit. Với $n$ lớn, $n\ln(1 + 4\pi^2/n^2) \approx 4\pi^2/n$. Để năng lượng tăng dưới 1 phần trăm, cần có $4\pi^2/n < \ln 1{,}01 = 0{,}0099503$, nên $n > 39{,}478/0{,}0099503 = 3967{,}5$. Thừa số chính xác xác nhận điều này: nó bằng 1,0100014 với $n = 3967$ và 1,0099988 với $n = 3968$.

(c) $3968/64 = 62$. Mà đó mới chỉ là một chu kì: sau mười chu kì, phương pháp Euler với 3968 bước mỗi chu kì vẫn làm năng lượng tăng $1{,}01^{10} - 1 = 10{,}5$ phần trăm.
:::

## Phương pháp nhảy cóc

::: answer exr:ham-symplectic-matrix
(b) Một elip gần với đường tròn đơn vị, có các trục nằm dọc theo $q = \pm p$. (c) Ổn định khi $0 < h < 2$. (d) $(0{,}75, -0{,}5)$, $(0{,}3125, -0{,}875)$ và $(-0{,}203125, -1{,}03125)$, điểm nào cũng có $K = 1$.
:::

::: solution exr:ham-symplectic-matrix
(a) Một bước cho $q' = (1 - h^2)q + hp$ và $p' = -hq + p$. Khai triển $q'^2 + p'^2 - hq'p'$ rồi nhóm các số hạng:

- hệ số của $q^2$: $(1 - h^2)^2 + h^2 + h^2(1 - h^2) = 1$;
- hệ số của $qp$: $2h(1 - h^2) - 2h - h(1 - 2h^2) = -h$;
- hệ số của $p^2$: $h^2 + 1 - h^2 = 1$.

Vậy $K' = q^2 - hqp + p^2 = K$.

(b) $K = 1$ là một đường bậc hai có số hạng chéo nhỏ, tức là một elip. Trên đường thẳng $q = p$, nó cách gốc toạ độ một khoảng $1/\sqrt{1 - h/2}$, còn trên đường $q = -p$ là $1/\sqrt{1 + h/2}$.

(c) Vết là $2 - h^2$ và định thức là 1, giống như phương pháp nhảy cóc. Các trị riêng nằm trên đường tròn đơn vị khi $|2 - h^2| < 2$, tức là khi $0 < h < 2$.

(d) Các bước cho:

- $p = -0{,}5$, $q = 0{,}75$, và $K = 0{,}5625 + 0{,}25 + 0{,}1875 = 1$;
- $p = -0{,}875$, $q = 0{,}3125$, và $K = 0{,}09765625 + 0{,}765625 + 0{,}13671875 = 1$;
- $p = -1{,}03125$, $q = -0{,}203125$, và $K = 0{,}041259765625 + 1{,}0634765625 - 0{,}104736328125 = 1$.
:::

::: answer exr:ham-verlet-stormer
(c) Trừ hai biểu thức của $q_{n\pm1}$ cho nhau. (d) Phương trình thứ nhất của @eq:ham-velocity-verlet: $q_1 = q_0 + hp_0 + \tfrac{h^2}{2}a(q_0)$.
:::

::: solution exr:ham-verlet-stormer
(a) Thay $p_{n+1/2} = p_n + \tfrac{h}{2}a(q_n)$ vào bước trôi: $q_{n+1} = q_n + hp_n + \tfrac{h^2}{2}a(q_n)$. Cộng hai nửa cú hích: $p_{n+1} = p_n + \tfrac{h}{2}\bigl(a(q_n) + a(q_{n+1})\bigr)$.

(b) Với bước $-h$, nửa cú hích cho $p_n - \tfrac{h}{2}a(q_n)$, chính là $p_{n-1/2}$. Bước trôi cho $q_n - h\,p_{n-1/2} = q_{n-1}$. Viết theo $p_n$, kết quả là $q_n - hp_n + \tfrac{h^2}{2}a(q_n)$.

(c) Lấy phương trình thứ nhất của @eq:ham-velocity-verlet trừ đi kết quả của (b). Các số hạng chứa $h^2$ triệt tiêu, và còn lại $q_{n+1} - q_{n-1} = 2hp_n$.

(d) Phương trình thứ nhất của @eq:ham-velocity-verlet, với $n = 0$.
:::

::: answer exr:ham-leapfrog-order
(b) $q_1 = 1 - h^2/2$ lệch $-h^4/24$, còn $p_1 = -h + h^3/4$ lệch $h^3/12$. (c) 46,6 chu kì. (d) Tỉ lệ với $h^2$.
:::

::: solution exr:ham-leapfrog-order
(a) $q(t \pm h) = q \pm h\dot q + \tfrac12 h^2\ddot q \pm \tfrac16 h^3\dddot q + \tfrac{1}{24}h^4q^{(4)} \pm \dots$. Khi cộng lại, các số hạng bậc lẻ triệt tiêu, còn lại $2q + h^2\ddot q + \tfrac{1}{12}h^4q^{(4)} + O(h^6)$. Trừ đi $2q$.

(b) Cột thứ nhất của @eq:ham-leapfrog-matrix cho $q_1 = 1 - h^2/2$ và $p_1 = -h + h^3/4$. Giá trị đúng là $\cos h = 1 - h^2/2 + h^4/24 - \dots$ và $-\sin h = -h + h^3/6 - \dots$. Vậy $q_1$ lệch $-h^4/24$, còn $p_1$ lệch $h^3/4 - h^3/6 = h^3/12$. Sai số của một bước có cỡ $h^3$. Đi hết một khoảng thời gian cố định cần số bước gấp $1/h$ lần, nên sai số ở đó có cỡ $h^2$.

(c) Mỗi chu kì, phương pháp nhảy cóc vượt lên 0,010721 chu kì. Để vượt lên nửa chu kì, nó cần $0{,}5/0{,}010721 = 46{,}6$ chu kì.

(d) Mỗi bước quay trạng thái một góc $\theta \approx h + h^3/24$ thay vì $h$. Đi hết thời gian $T$ cần $T/h$ bước, nên sai số pha vào khoảng $Th^2/24$. Sai số này tỉ lệ với $h^2$ và tăng tỉ lệ với $T$.
:::

::: answer exr:ham-hexagon
(a) $\begin{pmatrix} 0{,}5 & 1 \\ -0{,}75 & 0{,}5 \end{pmatrix}$. (b) Trở lại $(1, 0)$. (d) 4,7 phần trăm.
:::

::: solution exr:ham-hexagon
(a) Với $h = 1$, $1 - h^2/2 = 0{,}5$ và $-h(1 - h^2/4) = -0{,}75$.

(b) Các bước đi từ $(1, 0)$ tới $(0{,}5, -0{,}75)$, $(-0{,}5, -0{,}75)$, $(-1, 0)$, $(-0{,}5, 0{,}75)$, $(0{,}5, 0{,}75)$ rồi trở về $(1, 0)$. Góc quay của một bước thoả mãn $\cos\theta = 1 - h^2/2 = 0{,}5$, nên $\theta = \pi/3$, và sáu bước làm thành đúng một vòng.

(c) Tại $(1, 0)$, $\tfrac34 \times 1 + 0 = \tfrac34$. Tại $(0{,}5, \pm0{,}75)$, $\tfrac34 \times 0{,}25 + 0{,}5625 = 0{,}75$. Các điểm còn lại suy ra từ tính đối xứng. Với $h = 1$, @eq:ham-shadow-osc cho $2\tilde H = p^2 + \tfrac34 q^2$, nên elip này chính là một đường mức của hàm Hamilton bóng.

(d) Chu kì tính được là 6, còn chu kì thật là $2\pi = 6{,}2832$. Phương pháp nhảy cóc chạy nhanh $2\pi/6 - 1 = 4{,}7$ phần trăm.
:::

## Năng lượng qua những lần chạy dài

::: answer exr:ham-drift-cost
(b) $n = 205$. (c) 820 lần tính lực mỗi chu kì, gấp 12,8 lần.
:::

::: hint exr:ham-drift-cost
Sau $N$ bước, năng lượng bằng $(|R|^2)^N$ lần giá trị ban đầu. Khi mức giảm còn nhỏ, nó xấp xỉ bằng $N(1 - |R|^2)$. Ở đây $N = 10^6 n$ và $h = 2\pi/n$.
:::

::: solution exr:ham-drift-cost
(a) Một triệu chu kì cần $N = 10^6 n$ bước, mỗi bước làm mất $h^6/72 = (2\pi)^6/(72\,n^6)$. Khi mức giảm còn nhỏ, nó bằng $N$ lần lượng ấy, tức là $10^6(2\pi)^6/(72\,n^5)$.

(b) $(2\pi)^6 = 61\,529$, và $61\,529/72 = 854{,}57$. Điều kiện $8{,}5457 \times 10^8/n^5 \le 0{,}0024096$ cho $n^5 \ge 3{,}5465 \times 10^{11}$, nên $n \ge 204{,}2$. Thừa số chính xác, có kể cả số hạng chứa $h^8$, cũng cho kết luận đó. Sau 204 bước, năng lượng còn 0,997584, hơi thấp hơn dải. Sau 205 bước, nó còn 0,997643. Vậy $n = 205$.

(c) $4 \times 205 = 820$ lần tính lực mỗi chu kì, và $820/64 = 12{,}8$.
:::

::: answer exr:ham-shadow-check
(a) $H + h^2(p^2/12 - q^2/24)$. (d) $\tilde H_0 - H_0 = -h^2/24 = -4{,}17 \times 10^{-4}$.
:::

::: hint exr:ham-shadow-check
Viết $H$ qua $\tilde H$ của @eq:ham-shadow-osc, dưới dạng $H = \tilde H + h^2q^2/8$, và giữ các số hạng tới $h^2$.
:::

::: solution exr:ham-shadow-check
(a) Với $V = q^2/2$, ta có $V' = q$ và $V'' = 1$. Khi đó @eq:ham-shadow cho $H + h^2(p^2/12 - q^2/24)$.

(b) Thay $H = \tilde H + h^2q^2/8$ vào. Kết quả là $\tilde H + h^2(q^2/8 - q^2/24 + p^2/12) = \tilde H + h^2(p^2 + q^2)/12$. Biểu thức $(p^2 + q^2)/12$ bằng $2H/12 = H/6$, và $H = \tilde H + O(h^2)$. Vậy kết quả là $(1 + h^2/6)\tilde H + O(h^4)$.

(c) Nếu $\tilde H$ có cùng một giá trị sau mỗi bước thì mọi hàm của $\tilde H$ cũng vậy. Vì thế hàm Hamilton bóng chỉ được xác định sai khác một phép đổi như thế. $(1 + h^2/6)\tilde H$ có cùng các đường mức với $\tilde H$, và cả hai đều cho dải @eq:ham-band, sai khác các số hạng cỡ $h^4$.

(d) Tại $q = \pi/2$ và $p = 0$, số hạng $V''p^2/12$ bằng 0 và $V'^2 = \sin^2(\pi/2) = 1$. Vậy $\tilde H_0 - H_0 = -h^2/24 = -0{,}01/24 = -4{,}17 \times 10^{-4}$.
:::

::: answer exr:ham-energy-size
(a) 9,02 fs và $\omega h = 0{,}697$. (b) 0,121, tức là 12 phần trăm. (c) 2,87 fs. (d) 0,287 fs.
:::

::: solution exr:ham-energy-size
(a) $T = 1/(2{,}99792458 \times 10^{10} \times 3700)$ s $= 9{,}015 \times 10^{-15}$ s $= 9{,}02$ fs. Khi đó $\omega = 2\pi/T = 0{,}6970\ \mathrm{fs^{-1}}$, và với $h = 1$ fs, $\omega h = 0{,}697$.

(b) $\omega^2h^2/4 = 0{,}697^2/4 = 0{,}121$. Năng lượng của liên kết dao động trong một khoảng rộng 12 phần trăm giá trị lớn nhất của nó. Theo @eq:ham-band, bề rộng này là chính xác, chứ không chỉ là số hạng đầu của một chuỗi: dải trải từ $\tilde H$ tới $\tilde H/(1 - \omega^2h^2/4)$.

(c) $h < 2/\omega = 2{,}87$ fs. Bước 1 fs vào khoảng một phần ba giá trị đó.

(d) Để $\omega^2h^2/4 = 0{,}01$ thì cần $\omega h = 0{,}2$, nên $h = 0{,}2/0{,}6970 = 0{,}287$ fs. Các mô phỏng nước thường giữ cố định độ dài của liên kết này, để bước được quyết định bởi một chuyển động chậm hơn.
:::

## Quỹ đạo

::: answer exr:ham-lrl
(c) $\mathbf{A} = (GMe, 0)$. (d) $r = (\ell^2/GM)/(1 + e\cos\phi)$, một elip nhận Mặt Trời làm một tiêu điểm.
:::

::: hint exr:ham-lrl
Ở câu (b), viết $\dot r = (q_xp_x + q_yp_y)/r$, quy mọi số hạng về mẫu $r^3$, rồi dùng $q_x^2 + q_y^2 = r^2$.
:::

::: solution exr:ham-lrl
(a) Theo quy tắc đạo hàm của tích, $\dot \ell = \dot q_xp_y + q_x\dot p_y - \dot q_yp_x - q_y\dot p_x$. Thay các phương trình chuyển động vào. Các số hạng $p_xp_y$ triệt tiêu nhau, các số hạng $GMq_xq_y/r^3$ cũng vậy. Do đó $\dot \ell = 0$.

(b) Vì $\ell$ không đổi, số hạng thứ nhất của $A_x$ có đạo hàm $\dot p_y\ell = -GMq_y(q_xp_y - q_yp_x)/r^3$. Số hạng thứ hai $GMq_x/r$ có đạo hàm $GM(p_x/r - q_x\dot r/r^2)$. Với $\dot r = (q_xp_x + q_yp_y)/r$, đạo hàm này bằng $GM\bigl(p_xr^2 - q_x^2p_x - q_xq_yp_y\bigr)/r^3$.

Lấy đạo hàm thứ nhất trừ đạo hàm thứ hai. Các số hạng $q_xq_yp_y$ triệt tiêu, và phần còn lại là $-GMp_x(r^2 - q_x^2 - q_y^2)/r^3$. Biểu thức trong ngoặc bằng 0, nên $dA_x/dt = 0$.

(c) Ở đây $\ell = a(1 - e)v$. Do đó $A_x = v\ell - GM = a(1 - e)v^2 - GM$. Giá trị $v^2$ đã cho làm $a(1 - e)v^2 = GM(1 + e)$, nên $A_x = GMe$. Mỗi số hạng của $A_y$ đều chứa $p_x = 0$ hoặc $q_y = 0$, nên $A_y = 0$. Vectơ hướng dọc theo $\mathbf{q}$, tới điểm cận nhật, và có độ dài $GMe$.

(d) $\mathbf{A} \cdot \mathbf{q} = \ell(q_xp_y - q_yp_x) - GM(q_x^2 + q_y^2)/r = \ell^2 - GMr$. Vế trái cũng bằng $GMe\,r\cos\phi$. Vậy $r(GM + GMe\cos\phi) = \ell^2$, và ta được phương trình quỹ đạo. Giá trị nhỏ nhất của $r$ đạt tại $\phi = 0$, nên $\mathbf{A}$ hướng tới điểm cận nhật.
:::

::: answer exr:ham-earth-step
(a) $C = 61{,}33$ rad. (b) $-6{,}13 \times 10^{-5}$ rad mỗi vòng. (c) Khoảng 35 600 bước mỗi năm. (d) Chỉ phụ thuộc vào hình dạng.
:::

::: solution exr:ham-earth-step
(a) $C = 3{,}7432 \times 10^{-3} \times 128^2 = 61{,}33$ rad. Các hàng với 32 và 64 bước cho 59,80 và 61,62, nên quy luật $C/n^2$ chỉ đúng tốt từ khoảng 64 bước trở lên.

(b) $61{,}33/1000^2 = 6{,}13 \times 10^{-5}$ rad mỗi vòng, theo chiều lùi. Con số đó bằng 0,0035 độ.

(c) Một thế kỉ có 100 vòng quỹ đạo của Trái Đất. Một giây cung mỗi thế kỉ là $4{,}848 \times 10^{-6}/100 = 4{,}848 \times 10^{-8}$ rad mỗi vòng. Vậy $n^2 \ge 61{,}33/(4{,}848 \times 10^{-8}) = 1{,}265 \times 10^9$, và $n \ge 35\,567$. Cần khoảng 35 600 bước mỗi năm.

(d) Đo độ dài theo đơn vị $a$ và thời gian theo đơn vị chu kì. Khi đó mọi quỹ đạo có cùng $e$ tuân theo cùng các phương trình, và cùng một số bước mỗi vòng gây ra cùng một sai số. Do đó $C$ chỉ phụ thuộc vào $e$. Nó bằng 61,33 với Trái Đất, có $e = 0{,}0167$, và 71,32 với Sao Thuỷ, có $e = 0{,}2056$.
:::

::: answer exr:ham-adaptive-cost
(a) $1{,}0 \times 10^{-7}$ mỗi vòng, nên sau khoảng 58 000 vòng. (b) 16,2, bậc 2. (c) 65. (d) Bước cố định, hoặc một bước thay đổi theo cách khả nghịch hay qua một phép đổi thời gian.
:::

::: solution exr:ham-adaptive-cost
(a) Sai số của bước theo $r$ là $9{,}99 \times 10^{-5}$ sau 1000 vòng. Nó tăng khoảng $1{,}0 \times 10^{-7}$ mỗi vòng. Nó đạt tới mức $5{,}76 \times 10^{-3}$ của bước cố định sau $5{,}76 \times 10^{-3}/(9{,}99 \times 10^{-8}) \approx 58\,000$ vòng. Số vòng đó gấp bốn lần so với khi dùng 1000 bước. Bước ngắn hơn làm điểm giao đến muộn hơn, nhưng không xoá được nó.

(b) $9{,}33 \times 10^{-2}/5{,}76 \times 10^{-3} = 16{,}2$. Bước ngắn đi 4 lần và sai số nhỏ đi 16 lần, đúng như một phương pháp bậc 2.

(c) Mức tăng mỗi vòng giảm từ $6{,}52 \times 10^{-6}$ xuống $9{,}99 \times 10^{-8}$, tức 65 lần. Con số này gần với $4^3 = 64$.

(d) Với 4000 bước mỗi vòng, bước theo $r$ trôi khoảng $1{,}0 \times 10^{-7} \times 10^6 = 0{,}1$ sau một triệu vòng. Bước cố định vẫn ở mức $5{,}76 \times 10^{-3}$, nhỏ hơn 17 lần. Bước cố định thắng. Tốt hơn nữa là một bước ngắn ở điểm cận nhật mà không trôi, như ở cuối @sec:ham-orbits. Một bước chọn theo cả hai đầu giữ cho phương pháp khả nghịch, và điều đó chặn được sự trôi trên những quỹ đạo như vậy, dù nói chung nó không cho hàm Hamilton bóng. Một phép đổi thời gian, với bước cố định theo thời gian mới, thì giữ được hàm bóng.
:::

## Đảo ngược thời gian

::: answer exr:ham-reverse-euler
(a) $(1 + h^2)$ nhân với ma trận đơn vị. (b) Tích là $\begin{pmatrix} 1 - h^2 + h^4 & -h^3 \\ -h^3 & 1 + h^2 \end{pmatrix}$, không phải ma trận đơn vị.
:::

::: solution exr:ham-reverse-euler
(a) $E(-h)E(h) = \begin{pmatrix} 1 & -h \\ h & 1 \end{pmatrix}\begin{pmatrix} 1 & h \\ -h & 1 \end{pmatrix} = \begin{pmatrix} 1 + h^2 & 0 \\ 0 & 1 + h^2 \end{pmatrix}$. Một bước tới và một bước lui nhân cả $q$ lẫn $p$ với $1 + h^2$. Vì thế trạng thái kết thúc xa gốc toạ độ gấp $1 + h^2$ lần.

(b) Trên dao động tử, phương pháp Euler symplectic có ma trận $S(h) = \begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$. Nhân $S(-h)S(h)$. Kết quả có $1 - h^2 + h^4$ và $1 + h^2$ trên đường chéo, và $-h^3$ ở ngoài đường chéo. Với $h = 0{,}5$, xuất phát từ $(1, 0)$, lần chạy dừng ở $(0{,}8125, -0{,}125)$.

(c) Cú hích và bước trôi cho $p' = p + h\,a(q)$ và $q' = q + h\,p'$. Bước trôi với $-h$ cho $q' - h\,p' = q$. Sau đó cú hích với $-h$ cho $p' - h\,a(q) = p$. Mỗi giai đoạn hoàn tác giai đoạn cuối cùng trước nó, theo thứ tự ngược lại. Ta không dùng tính chất nào của $a$, nên điều này đúng với mọi hệ.

(d) Cú hích và bước trôi với $h/2$ cho $p_1 = p + \tfrac{h}{2}a(q)$ và $q_1 = q + \tfrac{h}{2}p_1$. Bước trôi với $h/2$ cho $q + h\,p_1$. Cú hích với $h/2$ cho $p_1 + \tfrac{h}{2}a(q + h\,p_1)$. Đó chính là ba dòng của @eq:ham-leapfrog: nửa cú hích, một bước trôi trọn vẹn và nửa cú hích. Vậy phương pháp nhảy cóc là Euler symplectic trong nửa bước, tiếp theo là phép đảo của nó trong nửa bước.
:::

::: answer exr:ham-rk4-return
(a) $4{,}4 \times 10^{-5}$ với $T = 10$ và $4{,}4 \times 10^{-3}$ với $T = 1000$. (b) Lần chạy tới $T = 10$ khớp về độ lớn; lần chạy tới $T = 1000$ trượt xa gấp 130 lần.
:::

::: solution exr:ham-rk4-return
(a) Với $h = 0{,}2$, $|R(0{,}2i)|^2 = 1 - 8{,}889 \times 10^{-7} + 4{,}4 \times 10^{-9} = 1 - 8{,}844 \times 10^{-7}$. Một lần chạy tới $T = 10$ rồi về gồm 50 cặp bước. Nó nhân trạng thái với $(1 - 8{,}844 \times 10^{-7})^{50} = 0{,}999956$, nên điểm cuối cách điểm đầu $4{,}4 \times 10^{-5}$. Một lần chạy tới $T = 1000$ gồm 5000 cặp bước. Thừa số là 0,995588, và điểm cuối cách điểm đầu $4{,}4 \times 10^{-3}$.

(b) Với $T = 10$, con lắc trượt $8{,}7 \times 10^{-5}$, cùng cỡ. Với $T = 1000$, nó trượt 0,59, xa gấp khoảng 130 lần so với dao động tử.

(c) $R(-ih)R(ih) = |R(ih)|^2$ là một số thực dương. Vì thế một lần chạy tới rồi lui chỉ nhân trạng thái của dao động tử với một số, chứ không làm nó quay. Chu kì của dao động tử không phụ thuộc vào biên độ. Chu kì của con lắc thì phụ thuộc vào năng lượng của nó. RK4 làm thay đổi năng lượng ấy trên đường đi, nên lượt về đi với một nhịp khác. Phần pha mất đi trên đường đi không được lấy lại, và điểm cuối nằm lệch dọc theo đường cong đi qua điểm đầu.
:::

## Bài thực hành

::: answer exr:ham-lab-series
(a) 2,0025 s và 2,0397 s, thiếu 2,2 và 0,36 phần trăm. (b) 0,40 rad, tức 22,9 độ.
:::

::: solution exr:ham-lab-series
(a) $T_0 = 2\pi\sqrt{0{,}75/9{,}81} = 1{,}7373$ s, và $\theta_0 = 1{,}5629$ rad. Số hạng thứ hai là $\theta_0^2/16 = 0{,}1527$, nên hai số hạng cho $1{,}1527 \times 1{,}7373 = 2{,}0025$ s. Số hạng thứ ba là $11\theta_0^4/3072 = 0{,}0214$, và ba số hạng cho 2,0397 s. Phương pháp nhảy cóc cho 2,0470 s. Hai tổng thiếu 2,2 phần trăm và 0,36 phần trăm.

(b) Công thức cho dao động nhỏ thiếu 1 phần trăm khi $\theta_0^2/16 = 0{,}01$. Khi đó $\theta_0 = 0{,}40$ rad, tức 22,9 độ. Chu kì chính xác cho 22,8 độ.

(c) Ở 90 độ, chuỗi cần nhiều số hạng. Ngay cả với ba số hạng, nó vẫn thiếu 7 ms, gấp chín lần độ phân tán 0,82 ms giữa chu kì đo được và chu kì của phương pháp nhảy cóc. Gần 180 độ, chu kì tăng không giới hạn, và chuỗi không dùng được nữa. Phương pháp nhảy cóc với $h = 0{,}001$ cho chu kì ở mọi biên độ, chính xác tới khoảng $4 \times 10^{-8}$ giá trị của nó.
:::

::: answer exr:ham-lab-size
(a) 2,5 mm. (b) 0,17 phần trăm, tức 3,4 ms. (c) Nó vào cỡ 85 lần sai số chuẩn, nên sẽ lộ ra.
:::

::: solution exr:ham-lab-size
(a) $I/(mL) = b^2/(12L) = 0{,}15^2/(12 \times 0{,}75) = 0{,}0025$ m, tức 2,5 mm.

(b) Chu kì tỉ lệ với $\sqrt L$. Vì thế một phần chiều dài nhỏ tăng thêm $\Delta L$ làm chu kì dài thêm một phần $\Delta L/(2L) = 0{,}0025/1{,}5 = 0{,}0017$. Một chu kì 2,047 s dài thêm 3,4 ms.

(c) $3{,}4/0{,}04 \approx 85$. Mọi chu kì đo được sẽ dài hơn chu kì của phương pháp nhảy cóc khoảng 3,4 ms. Khi đó hiệu trung bình cách 0 khoảng 85 lần sai số chuẩn, nên nó sẽ lộ ra.

(d) Dùng chiều dài $L + I/(mL)$ trong $\omega_0 = \sqrt{g/L}$. Hoặc tìm chiều dài hiệu dụng từ chính bản ghi, bằng cách chọn chiều dài làm hiệu trung bình bằng 0.
:::
