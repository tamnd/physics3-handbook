---
title: Không gian pha
source: content/F5-computational-physics/07-hamiltonian-integrators/01-ham-phase-space.md
source_hash: "92b39829"
translator: agent
reviewed_by: ""
---

Một con lắc không ma sát dao động mãi mãi. Một hành tinh quay quanh Mặt Trời hàng tỉ năm. Các nguyên tử trong tinh thể rung quanh vị trí của chúng mà không truyền năng lượng cho thứ gì khác. Mỗi hệ như thế đều giữ nguyên năng lượng của mình. Một phương pháp dành cho các lượt chạy dài cần tôn trọng điều đó. Muốn thấy cách làm, ta phải viết chuyển động sao cho năng lượng đứng ở vị trí trung tâm.

## Phương trình Hamilton

Mô tả trạng thái bằng một vị trí $q$ và một động lượng $p$, rồi viết năng lượng thành hàm của hai biến ấy. Với một vật khối lượng $m$ trong thế năng $V(q)$, năng lượng là

$$ H(q, p) = \frac{p^2}{2m} + V(q). $$ {#eq:ham-energy}

$H$ được gọi là *hàm Hamilton*. Năm 1835, William Rowan Hamilton viết chuyển động theo hàm này [@hamilton1835]:

$$ \dot q = \frac{\partial H}{\partial p}, \qquad \dot p = -\frac{\partial H}{\partial q}. $$ {#eq:ham-equations}

Với @eq:ham-energy, phương trình thứ nhất cho $\dot q = p/m$, còn phương trình thứ hai cho $\dot p = -V'(q)$, tức là lực. Gộp lại, chúng chính là định luật II Newton, tách thành hai phương trình cấp một như ở Chương 6 (@sec:ode-first-order). Khi có nhiều tọa độ, $q$ và $p$ trở thành vectơ, và @eq:ham-equations đúng cho từng cặp $(q_i, p_i)$.

Vì sao lại viết theo cách này? Vì khi đó năng lượng được bảo toàn nhờ chính dạng của các phương trình. Giả sử $H$ không phụ thuộc tường minh vào $t$. Các bước như sau:

- Dọc theo một nghiệm, quy tắc đạo hàm hàm hợp cho $\mathrm{d}H/\mathrm{d}t = (\partial H/\partial q)\,\dot q + (\partial H/\partial p)\,\dot p$.
- Thay @eq:ham-equations vào: $\mathrm{d}H/\mathrm{d}t = (\partial H/\partial q)(\partial H/\partial p) - (\partial H/\partial p)(\partial H/\partial q)$.
- Hai số hạng triệt tiêu nhau, nên $\mathrm{d}H/\mathrm{d}t = 0$.

Trong chương này ta lấy $m = 1$, để $p$ chính là vận tốc, và dùng ba hệ:

- dao động tử, $H = (p^2 + q^2)/2$, với thời gian đo bằng đơn vị $1/\omega$;
- con lắc, $H = p^2/2 - \cos q$, trong đó $q$ là góc tính từ vị trí thấp nhất và thời gian đo bằng đơn vị $\sqrt{L/g}$;
- một hành tinh quanh Mặt Trời đứng yên, $H = |\mathbf{p}|^2/2 - GM/|\mathbf{q}|$ trên một đơn vị khối lượng, tính theo au và năm.

Với con lắc chiều dài $L$, năng lượng là $\tfrac12 mL^2\dot\theta^2 - mgL\cos\theta$. Chia nó cho $mgL$, và đo thời gian bằng đơn vị $\sqrt{L/g}$. Kết quả là hàm $H$ trong danh sách trên, với $q = \theta$.

## Mặt phẳng pha

Trạng thái $(q, p)$ là một điểm trong một mặt phẳng, gọi là *mặt phẳng pha*. Khi thời gian trôi, điểm này chạy dọc một đường cong. $H$ không đổi trong chuyển động, nên mỗi đường cong là một đường mức của $H$. Hai đường cong không bao giờ cắt nhau, vì một trạng thái chỉ có một tương lai.

@fig:ham-phase (a) vẽ các đường mức của con lắc. Với $H < 1$, chúng là những đường khép kín, và con lắc dao động qua lại. Với $H > 1$, chúng chạy suốt dải giá trị của $q$, và con lắc quay vòng qua đỉnh. Nằm giữa hai loại là đường $H = 1$, đi qua đỉnh tại $q = \pm\pi$, với $p = \pm 2\cos(q/2)$.

::: figure fig:ham-phase {fig=f5-07-phase width=1}
Không gian pha của con lắc $H = p^2/2 - \cos q$. (a) Các đường mức của $H$. Đường đậm $H = 1$ ngăn cách các dao động qua lại với các vòng quay qua đỉnh. Một đĩa bán kính 0,35 có tâm tại $q = 1{,}2$, $p = 0$ được chuyển động chính xác mang đi. Đĩa được vẽ tại $t = 0$, 2, 10 và 19. Mép ngoài của đĩa dao động chậm hơn mép trong, nên đĩa bị kéo thành một cung mảnh. (b) Diện tích của mảng trạng thái theo thời gian, với chuyển động chính xác, với phương pháp Euler và với phương pháp nhảy cóc khi $h = 0{,}1$. Phương pháp Euler làm diện tích tăng từ 0,385 lên 0,642 khi tới $t = 10$.
:::

## Định lí Liouville

Bây giờ ta không theo một trạng thái nữa mà theo cả một mảng trạng thái. Đó có thể là một nghìn con lắc mà ta chỉ biết đại khái lúc xuất phát của chúng. Trong @fig:ham-phase (a), mảng trạng thái lúc đầu là một đĩa bán kính 0,35. Các trạng thái ở mép ngoài dao động rộng hơn và cần lâu hơn cho mỗi lần dao động. Vì thế đĩa bị kéo dài dọc theo các đường mức và uốn thành một cung. Đến $t = 19$, nó trải từ $q = -1{,}42$ đến $q = 0{,}75$. Thế nhưng diện tích của nó vẫn bằng $\pi \times 0{,}35^2 = 0{,}38485$. Hình vẽ theo dõi 720 trạng thái trên mép đĩa. Đa giác nối các trạng thái đó có diện tích 0,38484 lúc đầu và cả tại $t = 10$. Tại $t = 19$, diện tích ấy là 0,38483, vì các cạnh thẳng của đa giác cắt ngang những chỗ uốn của cung mảnh.

Đây là *định lí Liouville*. Giả sử $H$ có các đạo hàm cấp hai liên tục. Khi đó chuyển động theo @eq:ham-equations giữ nguyên diện tích của mọi mảng trong mặt phẳng pha, tại mọi thời điểm. Ta viết $H_p$ thay cho $\partial H/\partial p$, $H_{qp}$ thay cho $\partial^2 H/\partial q\,\partial p$, và tương tự. Các bước như sau:

- Trong một khoảng thời gian ngắn $\delta t$, chuyển động đưa $(q, p)$ tới $(q + H_p\,\delta t,\ p - H_q\,\delta t)$, sai khác các số hạng cỡ $\delta t^2$.
- Ma trận các đạo hàm của phép biến đổi này là $J = \begin{pmatrix} 1 + H_{pq}\,\delta t & H_{pp}\,\delta t \\ -H_{qq}\,\delta t & 1 - H_{qp}\,\delta t \end{pmatrix}$, cũng sai khác các số hạng cỡ $\delta t^2$.
- Một hình chữ nhật nhỏ biến thành một hình bình hành có diện tích bằng $\det J$ lần diện tích cũ.
- $\det J = 1 + (H_{pq} - H_{qp})\,\delta t + O(\delta t^2)$. Các đạo hàm hỗn hợp bằng nhau, nên $\det J = 1 + O(\delta t^2)$.
- Một khoảng thời gian $t$ gồm $t/\delta t$ khoảng ngắn. Diện tích thay đổi theo thừa số $(1 + O(\delta t^2))^{t/\delta t} = 1 + O(\delta t)$, và thừa số này tiến tới 1 khi $\delta t$ nhỏ dần.

Vậy diện tích được giữ nguyên một cách chính xác. Nếu xem chuyển động như một dòng chảy, thì vận tốc $(H_p, -H_q)$ trong mặt phẳng pha có độ phân kì bằng không. Các trạng thái di chuyển như một chất lỏng không nén được. Với $n$ tọa độ, cũng các bước ấy cho thấy thể tích trong không gian $2n$ chiều được bảo toàn.

Một phép biến đổi của mặt phẳng pha giữ nguyên diện tích cùng với hướng của nó được gọi là *symplectic*. Trong mặt phẳng, điều này có nghĩa là ma trận các đạo hàm của nó có định thức bằng $+1$ tại mọi điểm. Khi có nhiều tọa độ hơn, tính symplectic đòi hỏi nhiều hơn việc giữ thể tích. Một phép biến đổi symplectic giữ nguyên tổng các diện tích hình chiếu của một mảng lên các mặt phẳng $(q_i, p_i)$. Chuyển động theo @eq:ham-equations là symplectic trên mọi khoảng thời gian [@hairer2006]. Một phương pháp có bước tính là một phép biến đổi symplectic được gọi là *phương pháp tích phân symplectic*.

Ma sát phá vỡ quy tắc này. Với $\ddot q = -q - \gamma\dot q$, độ phân kì của dòng chảy là $-\gamma$, và diện tích co lại theo $e^{-\gamma t}$ (@exr:ham-friction). Mảng trạng thái dồn dần về điểm nghỉ.

## Phương pháp Euler trong mặt phẳng pha

Phương pháp Euler dời cả hai tọa độ theo độ dốc tại đầu bước:

$$ q_{n+1} = q_n + h\,p_n, \qquad p_{n+1} = p_n + h\,a(q_n), $$ {#eq:ham-euler}

trong đó $a(q) = -V'(q)$ là gia tốc. Ma trận các đạo hàm của bước này là $\begin{pmatrix} 1 & h \\ h\,a'(q_n) & 1 \end{pmatrix}$, với định thức $1 - h^2 a'(q_n)$. Định thức này khác 1, nên phương pháp Euler không symplectic.

Với dao động tử, $a'(q) = -1$, và mỗi bước nhân mọi diện tích lên $1 + h^2$ lần. Bước tính là tuyến tính và biến các đường tròn tâm gốc tọa độ thành các đường tròn. Vì thế bình phương bán kính, tức hai lần năng lượng, cũng tăng $1 + h^2$ lần. Đó chính là @eq:ode-euler-growth của Chương 6, nhìn dưới góc độ diện tích. Với 64 bước mỗi chu kì, năng lượng tăng $(1 + h^2)^{64} = 1{,}84762$ lần sau một chu kì.

::: example ex:ham-euler-area (Diện tích qua một bước Euler trên con lắc)
Tìm xem một bước Euler với $h = 0{,}1$ làm thay đổi các diện tích nhỏ của con lắc ra sao, tại $q = 1{,}2$ và tại $q = 2{,}5$. Sau đó so sánh với mảng trạng thái trong @fig:ham-phase.

*Bằng tay.* Với con lắc, $a(q) = -\sin q$, nên $a'(q) = -\cos q$. Định thức là $1 + h^2\cos q$:

- tại $q = 1{,}2$, nó bằng $1 + 0{,}01 \times 0{,}36236 = 1{,}00362$;
- tại $q = 2{,}5$, nó bằng $1 + 0{,}01 \times (-0{,}80114) = 0{,}99199$.

Một bước làm diện tích tăng ở nơi $|q| < \pi/2$, và làm diện tích giảm ở gần đỉnh hơn. Một con lắc dao động dưới $90$ độ thì ở mọi lúc đều nằm trong vùng diện tích tăng.

*Kiểm tra.* Qua 30 bước đến $t = 3$, mảng trạng thái trong @fig:ham-phase (b) tăng diện tích từ 0,38484 lên 0,46995 dưới phương pháp Euler. Đó là thừa số 1,2212, trung bình 1,00668 mỗi bước. Vậy $\cos q$ có giá trị trung bình khoảng 0,67 trên mảng và qua 30 bước, nằm giữa $\cos 1{,}2 = 0{,}36$ và $\cos 0 = 1$, đúng như các dao động của mảng gợi ý.
:::

Đến đây câu hỏi thứ nhất trong phần Dự đoán đã có lời đáp. Bước của phương pháp Euler kéo giãn mặt phẳng pha, và năng lượng của dao động tử tăng 85 phần trăm sau một chu kì. Đĩa của con lắc trả lời câu hỏi thứ tư: chuyển động thật giữ nguyên diện tích của nó. Mục tiếp theo dựng một bước cũng giữ nguyên diện tích.

::: check chk:ham-phase-space
1. Viết phương trình Hamilton cho $H = p^2/2 + q^4/4$.
2. Một nghìn con lắc xuất phát bên trong một mảng có diện tích 0,2 trong mặt phẳng pha. Chúng chuyển động không ma sát trong một giờ. Khi đó mảng chứa chúng có diện tích bằng bao nhiêu?
3. Tìm định thức của một bước Euler cho con lắc với $h = 0{,}2$, tại $q = 0$ và tại $q = \pi$.
:::
