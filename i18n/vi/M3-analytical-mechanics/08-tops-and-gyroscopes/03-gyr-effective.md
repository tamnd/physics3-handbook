---
title: Chỉ còn một tọa độ
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/03-gyr-effective.md
source_hash: "48bee566"
translator: agent:m1ch12
reviewed_by: ""
---

Con quay có ba góc và ba hằng số, $p_\psi$, $p_\phi$ và $E$. Hai động lượng xác định $\dot\psi$ và $\dot\phi$ ở mỗi độ nghiêng theo @eq:gyr-phidot, nên chỉ còn phải tìm độ nghiêng, và năng lượng cho ta độ nghiêng ấy. Kết quả có dạng một hạt chuyển động trên một đường thẳng trong một thế năng, giống như bán kính của quỹ đạo ở @sec:orb-effective.

## Thế năng hiệu dụng

Thay $\dot\phi$ từ @eq:gyr-phidot vào năng lượng @eq:gyr-energy. Phải thay vào năng lượng chứ không vào hàm Lagrange, vì hàm Lagrange sẽ cho số hạng mới sai dấu (@sec:noe-cyclic). Chuyển năng lượng không đổi của sự tự quay sang vế trái và đặt $E' = E - p_\psi^2/2I_3$. Khi đó

$$ E' = \tfrac12 I_1\dot\theta^2 + V(\theta) , \qquad V(\theta) = \frac{(p_\phi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta . $$ {#eq:gyr-veff}

Độ nghiêng chuyển động như một hạt khối lượng $I_1$ trong thế năng hiệu dụng $V$. Số hạng thứ nhất là năng lượng của chuyển động quay quanh phương thẳng đứng. Giống như hàng rào thế của quỹ đạo, nó tăng vô hạn tại $\theta = 0$ và $\theta = \pi$, trừ khi $p_\phi = \pm p_\psi$. Vì thế trục không thể tới phương thẳng đứng nếu hai động lượng của nó không khớp nhau. Số hạng thứ hai là trọng lượng, và giữa hai đầu, $V$ chỉ có một cực tiểu.

## Các điểm quay lui

Độ nghiêng có thể tăng đến khi con quay nằm bẹp không? Không, nếu $E'$ quá nhỏ. Vì $\tfrac12 I_1\dot\theta^2 \ge 0$, độ nghiêng chỉ ở những chỗ có $V(\theta) \le E'$. Đường nằm ngang ở độ cao $E'$ cắt hố thế $V$ tại hai góc $\theta_1 < \theta_2$, là các điểm quay lui của độ nghiêng (@fig:gyr-potential). Tại đó $\dot\theta = 0$ và trục quay ngược lại, nên độ nghiêng dao động mãi giữa $\theta_1$ và $\theta_2$. Dao động này chính là sự gật của M1, chương động. Nếu $E'$ nằm ở đáy hố, hai điểm quay lui nhập làm một và độ nghiêng giữ nguyên. Đó là tuế sai đều của @sec:gyr-precession.

::: figure fig:gyr-potential {fig=m3-08-potential width=1}
Con quay của @fig:gyr-opening, quay 20 vòng mỗi giây và được thả không vận tốc đầu ở $30^\circ$. (a) Thế năng hiệu dụng $V(\theta)$, tính bằng milijun. Đường $E'$ cắt nó tại các điểm quay lui $30^\circ$ và $38{,}1^\circ$, còn đáy hố nằm gần $33{,}8^\circ$. (b) Cùng chuyển động ấy theo $u = \cos\theta$: đa thức bậc ba $f(u) = \dot u^2$ dương giữa hai nghiệm $u_2 = 0{,}787$ và $u_1 = 0{,}866$.
:::

## Đa thức bậc ba

Các điểm quay lui dễ tìm hơn theo $u = \cos\theta$, với $\dot u = -\sin\theta\,\dot\theta$ và $\sin^2\theta = 1 - u^2$. Nhân @eq:gyr-veff với $2(1 - u^2)/I_1$ và đặt

$$ \alpha = \frac{2E'}{I_1} , \qquad \beta = \frac{2mgl}{I_1} , \qquad a = \frac{p_\psi}{I_1} , \qquad b = \frac{p_\phi}{I_1} . $$

Phương trình trở thành

$$ \dot u^2 = f(u) = (1 - u^2)(\alpha - \beta u) - (b - au)^2 . $$ {#eq:gyr-cubic}

Hàm $f$ là một đa thức bậc ba theo $u$, với số hạng bậc cao nhất $\beta u^3$. Ở hai đầu khoảng, nó âm hoặc bằng không, $f(\pm1) = -(b \mp a)^2$, còn khi $u$ lớn thì nó dương. Một chuyển động thật cần $f \ge 0$ ở đâu đó giữa $-1$ và $1$, nên $f$ có hai nghiệm $u_2 \le u_1$ trong khoảng ấy và một nghiệm thứ ba lớn hơn $1$ (math3:N1). Nghiệm thứ ba không có ý nghĩa gì với chuyển động, còn hai nghiệm kia là $\cos\theta_2$ và $\cos\theta_1$.

Độ nghiêng có tới điểm quay lui sau một thời gian hữu hạn không? Gần một nghiệm đơn, $f(u)$ gần bằng $c\,(u_1 - u)$, nên thời gian để tới đó là $\int\mathrm{d}u/\sqrt{c\,(u_1 - u)}$. Tích phân này hội tụ (math3:N1), như đối với quỹ đạo. Vậy độ nghiêng tới nơi, quay ngược lại, và sự gật có chu kì

$$ T_\theta = 2\int_{u_2}^{u_1} \frac{\mathrm{d}u}{\sqrt{f(u)}} . $$ {#eq:gyr-nod-period}

::: example ex:gyr-let-go (Con quay được thả không vận tốc đầu)
*Bài toán.* Con quay của @fig:gyr-opening quay 20 vòng mỗi giây, $\omega_3 = \qty{125.66}{rad/s}$. Người ta giữ trục của nó ở $\theta_0 = 30^\circ$ rồi thả ra với $\dot\theta = \dot\phi = 0$. Tìm xem trục chúc xuống bao nhiêu, và so sánh với cùng cách thả ở 100 vòng mỗi giây.

*Ước lượng.* Lúc đầu trục đứng yên, nên chuyển động quay quanh phương thẳng đứng không có năng lượng. Khi trục chúc xuống, trọng lượng truyền năng lượng cho chuyển động quay ấy. Sự tự quay biến chuyển động quay ấy thành một lực nâng, nên với con quay nhanh trục chỉ chúc xuống một chút. Quay chậm thì trục có thể tụt vài độ, còn quay nhanh thì chỉ một phần nhỏ của một độ.

*Lời giải.* Lúc đầu, @eq:gyr-momenta cho $p_\phi = p_\psi u_0$, với $u_0 = \cos\theta_0$, và $E' = mgl\,u_0$. Vậy $b = au_0$ và $\alpha = \beta u_0$, và @eq:gyr-cubic tách thành hai thừa số,
$$ f(u) = (u_0 - u)\left[\beta(1 - u^2) - a^2(u_0 - u)\right] . $$
Một nghiệm chính là $u_0$, nên con quay bắt đầu tại một điểm quay lui, điểm cao hơn. Biểu thức trong ngoặc bằng không khi $u^2 - 2\lambda u + 2\lambda u_0 - 1 = 0$, với $\lambda = a^2/2\beta = p_\psi^2/(4I_1 mgl)$. Nghiệm nhỏ hơn $1$ của nó là
$$ u_2 = \lambda - \sqrt{\lambda^2 - 2\lambda u_0 + 1} . $$
Với $p_\psi = \qty{2.827e-3}{kg m^2/s}$ thì $\lambda = 2{,}415$ và $u_2 = 0{,}7873$, nên $\theta_2 = 38{,}06^\circ$ và trục chúc xuống $8{,}06^\circ$. Nghiệm thứ ba là $\lambda + \sqrt{\cdots} = 4{,}04$, lớn hơn $1$ đúng như phải thế. Ở 100 vòng mỗi giây, $\lambda$ tăng 25 lần, lên $60{,}39$, và $\theta_2 = 30{,}240^\circ$, nên độ chúc chỉ còn $0{,}240^\circ$.

*Kiểm tra.* Khi $\lambda$ lớn, độ chúc nhỏ, và biểu thức trong ngoặc cho $u_0 - u_2 \approx \sin^2\theta_0/2\lambda$, tức là
$$ \theta_2 - \theta_0 \approx \frac{2I_1\,mgl\sin\theta_0}{I_3^2\omega_3^2} . $$
Công thức này cho $0{,}237^\circ$ ở 100 vòng mỗi giây và $5{,}93^\circ$ ở 20 vòng mỗi giây. Độ chúc tỉ lệ với $1/\omega_3^2$. Quy tắc này đúng tốt cho con quay nhanh, nhưng với con quay chậm thì thiếu mất một phần tư. Mô phỏng của @fig:gyr-opening đạt tới $38{,}06^\circ$, và @eq:gyr-nod-period cho chu kì của sự gật là \qty{0.153}{s}, đúng như mô phỏng.
:::

::: check chk:gyr-effective
1. Hãy thay $\dot\phi$ từ @eq:gyr-phidot vào hàm Lagrange thay vì vào năng lượng. Số hạng của chuyển động quay quanh phương thẳng đứng sai ở chỗ nào?
2. Một con quay có $p_\phi = p_\psi$. $V(0)$ bằng bao nhiêu, và trục của nó làm được điều gì mà trục của các con quay khác không làm được?
3. Đa thức bậc ba của một con quay có một nghiệm kép giữa $-1$ và $1$. Trục làm gì?
:::
