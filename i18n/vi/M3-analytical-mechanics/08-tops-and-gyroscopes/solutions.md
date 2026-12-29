---
title: Lời giải
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/solutions.md
source_hash: "0db30400"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gyr-ready
1. Các vận tốc góc cộng lại, nên $\boldsymbol\omega = \Omega\,\hat{\mathbf{z}} + \omega\,\hat{\mathbf{x}} = (\omega, 0, \Omega)$.
2. Quanh thanh là $\tfrac12 mR^2$. Quanh đường thẳng qua đầu thanh là $\tfrac14 mR^2 + ml^2$, theo định lí trục song song.
3. Góc $\phi$ là tọa độ cyclic, và động lượng của nó $p_\phi = mr^2\dot\phi$ không đổi.
4. $E = \tfrac12 m\dot r^2 + p_\phi^2/(2mr^2) + U(r)$. Hàm $p_\phi^2/(2mr^2) + U(r)$ đóng vai trò thế năng.
5. $\Omega = Mgd/(I\omega) = (2{,}0 \times 9{,}807 \times 0{,}20)/(0{,}18 \times 62{,}8)\ \unit{rad/s} = \qty{0.347}{rad/s}$.
:::

::: answer chk:gyr-euler-angles
1. $\mathsf{R}_x(90^\circ) = \mathsf{R}_z(0)\,\mathsf{R}_x(90^\circ)\,\mathsf{R}_z(0)$, nên $\phi = 0$, $\theta = 90^\circ$ và $\psi = 0$. Đường nút nằm dọc theo $x$.
2. Mọi bộ tốc độ có $\dot\phi + \dot\psi = \Omega$. Ở $\theta = 0$ chỉ tổng là có nghĩa, đó là khóa gimbal của con quay đứng thẳng.
3. $\omega_1^2 + \omega_2^2 = \dot\theta^2$, và $\omega_3 = 0$.
:::

::: answer chk:gyr-lagrangian
1. $p_\phi$ vẫn không đổi, vì mômen lực của trọng lực không có thành phần dọc theo $z$. $p_\psi$ thì thay đổi, vì bây giờ $\psi$ có mặt trong $K$.
2. Cả hai bằng không, vì $\omega_3 = 0$ và $\dot\phi = 0$. Chúng giữ bằng không, nên trục không quay vòng. Con quay đổ xuống trong một mặt phẳng thẳng đứng, như con lắc dựng ngược.
3. Số hạng ở giữa, $-I_3\omega_3\dot\phi\sin\theta$. Tuế sai chậm quay cùng chiều với sự tự quay, nên tích $\omega_3\dot\phi$ giữ nguyên dấu và số hạng này vẫn nâng trục lên.
:::

::: answer chk:gyr-effective
1. Trong $\mathcal{L}$, số hạng của chuyển động quay vòng là một phần của $K$, mang dấu cộng. Đặt vào đó, nó tác dụng như một thế năng mang dấu trừ. Bức tường ở phương thẳng đứng trở thành một cái hố, kéo trục về phía phương thẳng đứng.
2. Vì $(1 - \cos\theta)/\sin\theta = \tan(\theta/2)$, thế năng là $V = p_\psi^2\tan^2(\theta/2)/2I_1 + mgl\cos\theta$, và $V(0) = mgl$ hữu hạn. Trục có thể tới phương thẳng đứng và đứng yên ở đó. Nó có ở lại đó hay không là chuyện của sự tự quay.
3. Hai điểm quay lui trùng nhau, nên độ nghiêng không đổi. Trục tuế sai đều.
:::

::: answer chk:gyr-precession
1. $mgl/(I_3\omega_3) = 0{,}01471/(2{,}25\times10^{-5} \times 314{,}2)\ \unit{rad/s} = \qty{2.08}{rad/s}$. Nghiệm chậm chính xác là \qty{2.11}{rad/s}.
2. Mômen lực $mgl\sin\theta$ và phần nằm ngang của $\mathbf{L}$ mà nó làm quay, $I_3\omega_3\sin\theta$, đều chứa thừa số $\sin\theta$. Tỉ số của chúng, tức tốc độ tuế sai, thì không.
3. $\omega_\mathrm{min} = 2\sqrt{I_1\,mgl\cos60^\circ}/I_3 = \qty{57.2}{rad/s}$, tức 9,1 vòng mỗi giây.
:::

::: answer chk:gyr-nutation
1. Vòng xoắn. Lúc đầu $\dot\phi = \qty{-1}{rad/s}$, theo chiều ngược, nhưng tốc độ trung bình theo chiều thuận, khoảng \qty{5.7}{rad/s}, nên $\dot\phi$ phải đổi dấu trong mỗi lần gật. Bằng số, $b/a = 0{,}8611$ nằm giữa $u_2 = 0{,}7724$ và $u_1 = 0{,}8660$.
2. Tại điểm lùi $\dot\theta = \dot\phi = 0$, nên năng lượng của chuyển động lắc, $\tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta)$, bằng không tại đó. Ở những chỗ khác nó dương, và nó chỉ có thể đến từ trọng lực, nên khối tâm phải thấp hơn ở mọi chỗ khác. Điểm lùi là vị trí cao nhất của trục.
3. Nó thức dậy khi tốc độ tự quay giảm xuống 12,87 vòng mỗi giây, sau $\qty{40}{s} \times \log_2(20/12{,}87) = \qty{25}{s}$.
:::

::: answer chk:gyr-earth
1. Trọng lực kéo trục của con quay ra xa phương thẳng đứng, còn Mặt Trời và Mặt Trăng kéo trục của Trái Đất về phía cực hoàng đạo. Mômen lực có dấu ngược lại, nên tuế sai đi theo chiều kia, với $\dot\phi = -U'/(p_\psi\sin\theta)$ trong cả hai trường hợp.
2. Lực kéo lên chỗ phình là hiệu của các lực kéo lên phía gần và phía xa của nó, nên nó tỉ lệ với $M/r^3$, không phải với $M/r^2$. Mặt Trời có khối lượng gấp $2{,}7\times10^7$ lần Mặt Trăng và ở xa gấp 389 lần, và $389^3 = 5{,}9\times10^7$. Tỉ số vào khoảng 2,2.
3. Không còn gì. Lực kéo của Mặt Trăng sẽ giữ nguyên hướng, và dao động 18,6 năm sẽ biến mất. Tuế sai vẫn còn, nhanh hơn một chút, và các dao động nhỏ chu kì nửa năm và nửa tháng cũng vậy.
:::

::: answer chk:gyr-lab
1. Nghiệm chậm thấp hơn một phần $I_1\,mgl\sin\delta/(I_3\omega_3)^2 = 0{,}94\%$.
2. Các đỉnh cách nhau \qty{52}{Hz}, nên rôto quay 52 vòng mỗi giây. Micrô của điện thoại nghe kém một nốt trầm như vậy, và đỉnh ở \qty{52}{Hz} bị chìm trong nhiễu.
3. Không. Mỗi điểm vẫn có $\Omega = mgl/(I_3\omega_3)$, miễn là sự tự quay thay đổi ít trong một vòng, nên hệ số góc là $mgl/I_3$ trong cả hai lần chạy. Lần chạy nhanh hơn cho ít điểm hơn.
:::

## Bài tập

::: answer exr:gyr-matrix
(a) $\mathbf{e}_1 = (0, 1, 0)$, $\mathbf{e}_2 = (0, 0, 1)$, $\mathbf{e}_3 = (1, 0, 0)$. (c) $(\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$.
:::

::: solution exr:gyr-matrix
(a) $\mathsf{R}_z(90^\circ)$ có các hàng $(0, -1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, và $\mathsf{R}_x(90^\circ)$ có các hàng $(1, 0, 0)$, $(0, 0, -1)$, $(0, 1, 0)$, nên tích có các hàng $(0, 0, 1)$, $(1, 0, 0)$, $(0, 1, 0)$. Các cột của nó là các trục gắn với vật: $\mathbf{e}_1$ dọc theo $y$, $\mathbf{e}_2$ dọc theo $z$ và $\mathbf{e}_3$ dọc theo $x$.

(b) @eq:gyr-axis cho $\mathbf{e}_3 = (\sin90^\circ\sin90^\circ, -\sin90^\circ\cos90^\circ, \cos90^\circ) = (1, 0, 0)$ và $\mathbf{n} = (0, 1, 0)$. Với $\psi = 0$ phép quay cuối cùng không làm gì, nên $\mathbf{e}_1 = \mathbf{n}$, đúng như đã tìm.

(c) $\mathsf{R}_x(\theta)$ đưa $(0, 0, 1)$ tới $(0, -\sin\theta, \cos\theta)$, và $\mathsf{R}_z(\phi)$ đưa vectơ này tới $(\sin\theta\sin\phi, -\sin\theta\cos\phi, \cos\theta)$. Cột thứ ba của $\mathsf{R}$ là $\mathsf{R}$ tác dụng lên $(0, 0, 1)$. $\mathsf{R}_z(\psi)$ giữ nguyên $(0, 0, 1)$, vì nó quay quanh chính trục ấy.
:::

::: answer exr:gyr-omega-room
(a) $\boldsymbol\omega = (\dot\theta\cos\phi + \dot\psi\sin\theta\sin\phi,\ \dot\theta\sin\phi - \dot\psi\sin\theta\cos\phi,\ \dot\phi + \dot\psi\cos\theta)$.
:::

::: solution exr:gyr-omega-room
(a) Đặt $\hat{\mathbf{z}} = (0, 0, 1)$, cùng $\mathbf{n}$ và $\mathbf{e}_3$ từ @eq:gyr-axis, vào @eq:gyr-omega-sum, rồi cộng các thành phần.

(b) Các vectơ đơn vị thỏa mãn $\mathbf{n}\cdot\hat{\mathbf{z}} = 0$, $\mathbf{n}\cdot\mathbf{e}_3 = 0$ và $\hat{\mathbf{z}}\cdot\mathbf{e}_3 = \cos\theta$. Vậy bình phương của tổng chỉ có một số hạng chéo, $2\dot\phi\dot\psi\cos\theta$.

(c) @eq:gyr-omega-across cho $\omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta$, và $\omega_3^2 = \dot\phi^2\cos^2\theta + 2\dot\phi\dot\psi\cos\theta + \dot\psi^2$. Tổng của chúng vẫn như trên, vì $\sin^2\theta + \cos^2\theta = 1$. Độ lớn của $\boldsymbol\omega$ không phụ thuộc vào các trục.
:::

::: answer exr:gyr-gimbal
(b) $\dot\theta = 0$, $\dot\phi = \qty{2.86}{rad/s}$, $\dot\psi = \qty{-2.87}{rad/s}$. (c) Cả hai tăng như $1/\theta$, không có giới hạn.
:::

::: solution exr:gyr-gimbal
(a) Gọi đường nằm ngang là $\mathbf{m} = \hat{\mathbf{z}}\times\mathbf{n} = (-\sin\phi, \cos\phi, 0)$. @eq:gyr-axis viết được thành $\mathbf{e}_3 = \cos\theta\,\hat{\mathbf{z}} - \sin\theta\,\mathbf{m}$, nên $\mathbf{m} = (\cos\theta\,\hat{\mathbf{z}} - \mathbf{e}_3)/\sin\theta$.

(b) Phép quay là $\boldsymbol\omega = 0{,}10\,\mathbf{m}$. Đối chiếu với @eq:gyr-omega-sum. Không có phần nào dọc theo $\mathbf{n}$, nên $\dot\theta = 0$. Khi đó $\dot\phi = 0{,}10\cos\theta/\sin\theta = \qty{2.86}{rad/s}$ và $\dot\psi = -0{,}10/\sin\theta = \qty{-2.87}{rad/s}$. Vòng ngoài và máy ảnh phải quay nhanh theo hai chiều ngược nhau để cho một phép quay chậm.

(c) Khi $\theta \to 0$ cả hai tốc độ tăng như $0{,}10/\theta$, không có giới hạn. Ở $\theta = 0$ không thể thực hiện phép quay quanh $\mathbf{m}$. Đó là nghiệm của định thức $-\sin\theta$ trong @eq:gyr-gimbal-det.
:::

::: answer exr:gyr-torque
(c) Bước $\mathbf{L} = I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$ cần $I_1 = I_2$.
:::

::: solution exr:gyr-torque
(a) $\boldsymbol\tau = mgl\sin\theta\,\mathbf{n}$, và $\mathbf{n}$ nằm trong mặt sàn, nên $\boldsymbol\tau\cdot\hat{\mathbf{z}} = 0$. Vì $\hat{\mathbf{z}}$ cố định, $\mathrm{d}L_z/\mathrm{d}t = \tau_z = 0$.

(b) Trong các trục gắn với vật $\mathbf{L} = (I_1\omega_1, I_1\omega_2, I_3\omega_3)$, tức là $I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$. Khi đó $\mathbf{L}\cdot(\boldsymbol\omega\times\mathbf{e}_3) = I_1\boldsymbol\omega\cdot(\boldsymbol\omega\times\mathbf{e}_3) + (I_3 - I_1)\,\omega_3\,\mathbf{e}_3\cdot(\boldsymbol\omega\times\mathbf{e}_3)$. Mỗi tích hỗn hợp đều có một vectơ xuất hiện hai lần, nên cả hai bằng không.

(c) $\mathrm{d}(\mathbf{L}\cdot\mathbf{e}_3)/\mathrm{d}t = \boldsymbol\tau\cdot\mathbf{e}_3 + \mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0 + 0$, vì $\mathbf{n}$ vuông góc với $\mathbf{e}_3$. Với $I_1 \ne I_2$, $\mathbf{L}$ không phải là tổng của $\boldsymbol\omega$ và $\mathbf{e}_3$, nên $\mathbf{L}\cdot\dot{\mathbf{e}}_3$ không nhất thiết bằng không.
:::

::: answer exr:gyr-hanging
(b) \qty{1.0384}{rad/s} và \qty{-503.7}{rad/s}. (c) \qty{22.9}{rad/s}, $\dot\phi^2 = mgl/(I_1\lvert\cos\theta\rvert)$.
:::

::: solution exr:gyr-hanging
(a) Với $\cos\theta < 0$, biểu thức dưới căn của @eq:gyr-two-rates là $I_3^2\omega_3^2 + 4I_1\,mgl\lvert\cos\theta\rvert > 0$. Tích hai nghiệm là $mgl/(I_1\cos\theta) < 0$, nên chúng trái dấu.

(b) Với $I_3\omega_3 = \qty{0.014137}{kg m^2/s}$ và $\cos\theta = -0{,}5$, @eq:gyr-two-rates cho \qty{1.0384}{rad/s} và \qty{-503.7}{rad/s}. Quy tắc $mgl/(I_3\omega_3)$ cho \qty{1.0405}{rad/s}, lần này hơi cao. Dù treo hay đứng, tốc độ chậm vẫn giữ nguyên chiều.

(c) Với $\omega_3 = 0$, @eq:gyr-steady cho $\dot\phi^2 = mgl/(I_1\lvert\cos\theta\rvert) = 0{,}01471/(5{,}625\times10^{-5} \times 0{,}5)\ \unit{s^-2}$, nên $\dot\phi = \qty{22.9}{rad/s}$. Với chất điểm gắn trên thanh nhẹ, $I_1 = ml^2$, và kết quả trở thành $\dot\phi^2 = g/(l\cos\alpha)$, với $\alpha = 180^\circ - \theta$ là góc tính từ phương thẳng đứng hướng xuống. Đó là con lắc nón.
:::

::: answer exr:gyr-turning
(a) Trục nâng lên, với $\ddot\theta = \qty{-119}{rad/s^2}$. (c) $\theta_1 = 29{,}78^\circ$.
:::

::: solution exr:gyr-turning
(a) @eq:gyr-theta cho $I_1\ddot\theta = \sin\theta_0\left(I_1\dot\phi^2\cos\theta_0 - I_3\omega_3\dot\phi + mgl\right) = 0{,}5\,(0{,}00019 - 0{,}02827 + 0{,}01471)\ \unit{J}$. Vậy $\ddot\theta = \qty{-119}{rad/s^2}$, và trục nâng lên. Trục quay vòng nhanh hơn tốc độ chậm, nên số hạng của sự tự quay thắng trọng lực.

(b) Vì lúc đầu $\dot\theta = 0$, tại đó $\dot u = 0$, nên $f(u_0) = \dot u^2 = 0$.

(c) Máy tính tìm ra nghiệm còn lại của @eq:gyr-cubic là $u_1 = 0{,}86793$, nên $\theta_1 = 29{,}78^\circ$. Bằng tay, cho con quay nhanh: gần $u_0$, $f(u) \approx f'(u_0)(u - u_0) - a^2(u - u_0)^2$. Ở đây $f'(u_0) = 2\ddot u_0 = -2\sin\theta_0\,\ddot\theta_0$. Vậy $\theta_1 - \theta_0 \approx 2\ddot\theta_0/a^2 = 2 \times (-119)/251{,}3^2 = \qty{-3.76e-3}{rad}$, tức $-0{,}216^\circ$. Trục gật giữa $29{,}78^\circ$ và $30^\circ$.
:::

::: answer exr:gyr-period
(b) $T_\theta \approx 2\pi/\sqrt{\beta u_3} \approx 2\pi/a$. (c) \qty{0.0250}{s} và \qty{0.125}{s}.
:::

::: hint exr:gyr-period
Ở câu (a), phép đổi biến biến căn bậc hai thành $(u_0 - u_2)\sin s\cos s$. Ở câu (b), lấy $u_3 - u \approx u_3$ và dùng $u_3 \approx 2\lambda$ từ @ex:gyr-let-go.
:::

::: solution exr:gyr-period
(a) Với $u = u_2 + (u_0 - u_2)\sin^2 s$ thì $\mathrm{d}u = 2(u_0 - u_2)\sin s\cos s\,\mathrm{d}s$, và $(u_0 - u)(u - u_2) = (u_0 - u_2)^2\sin^2 s\cos^2 s$. Biểu thức dưới dấu tích phân trở thành $2\,\mathrm{d}s$, từ $s = 0$ đến $\pi/2$, và tích phân bằng $\pi$.

(b) Với $u_3 \gg u_0$, thừa số $u_3 - u$ gần bằng $u_3$ trên cả khoảng. Vậy $T_\theta = 2\pi/\sqrt{\beta u_3}$. Trong @ex:gyr-let-go, $u_3 \approx 2\lambda = a^2/\beta$, nên $\beta u_3 \approx a^2$, và $T_\theta \approx 2\pi/a = 2\pi I_1/(I_3\omega_3)$.

(c) Ở 100 vòng mỗi giây $a = \qty{251.3}{s^-1}$ và $T_\theta \approx \qty{0.0250}{s}$, so với giá trị chính xác \qty{0.0252}{s}. Ở 20 vòng mỗi giây $a = \qty{50.27}{s^-1}$ và $T_\theta \approx \qty{0.125}{s}$, so với \qty{0.153}{s}. Quy tắc của con quay nhanh cho kết quả quá thấp khi tự quay chậm, giống như với độ hạ của trục.
:::

::: answer exr:gyr-predict-check
(a) \qty{4.433}{rad/s} trong \qty{1.417}{s}, và \qty{2.112}{rad/s} trong \qty{2.975}{s}. (b) $2{,}099$. (c) \qty{68.12}{rad/s} và \qty{142.99}{rad/s}, cũng theo tỉ số $2{,}099$.
:::

::: solution exr:gyr-predict-check
(a) Ở 25 vòng mỗi giây $\omega_3 = \qty{157.08}{rad/s}$, và @eq:gyr-two-rates cho $\dot\phi_- = \qty{4.433}{rad/s}$, một vòng trong \qty{1.417}{s}. Ở 50 vòng mỗi giây $\dot\phi_- = \qty{2.112}{rad/s}$, một vòng trong \qty{2.975}{s}.

(b) Tỉ số là $4{,}433/2{,}112 = 2{,}099$. Nghiệm chậm lớn hơn $mgl/(I_3\omega_3)$ một phần $I_1\,mgl\cos\theta/(I_3\omega_3)^2$, bằng $5{,}7\%$ ở tốc độ tự quay chậm hơn và $1{,}4\%$ ở tốc độ nhanh hơn. Vậy giảm tốc độ tự quay đi một nửa làm tốc độ tuế sai tăng hơn gấp đôi một chút.

(c) $\dot\phi_+ = \qty{68.12}{rad/s}$ và \qty{142.99}{rad/s}. Tích của hai nghiệm không phụ thuộc vào tốc độ tự quay. Vì vậy các tốc độ nhanh có cùng tỉ số với các tốc độ chậm, nhưng theo chiều ngược lại.
:::

::: answer exr:gyr-cone
(a) $I_3 = \qty{3.60e-6}{kg m^2}$, $I_1 = \qty{3.06e-5}{kg m^2}$, $mgl = \qty{8.83e-3}{J}$. (b) $\omega_\mathrm{min} = \qty{279.9}{rad/s}$, các tốc độ \qty{10.73}{rad/s} và \qty{28.60}{rad/s}. (c) \qty{7.80}{rad/s}, thấp hơn $27\%$.
:::

::: solution exr:gyr-cone
(a) $I_3 = 0{,}3 \times 0{,}030 \times 0{,}020^2\ \unit{kg m^2} = \qty{3.60e-6}{kg m^2}$. $I_1 = 0{,}6 \times 0{,}030 \times (1{,}0 + 16)\times10^{-4}\ \unit{kg m^2} = \qty{3.06e-5}{kg m^2}$. Với $l = \qty{3.0}{cm}$, $mgl = \qty{8.83e-3}{J}$.

(b) @eq:gyr-least-spin cho $\omega_\mathrm{min} = 2\sqrt{I_1\,mgl\cos20^\circ}/I_3 = \qty{279.9}{rad/s}$. Tốc độ tự quay là $2\pi \times 50 = \qty{314.2}{rad/s}$, chỉ lớn hơn giá trị ấy $12\%$. @eq:gyr-two-rates cho \qty{10.73}{rad/s} và \qty{28.60}{rad/s}.

(c) Quy tắc của M1 cho $mgl/(I_3\omega_3) = \qty{7.80}{rad/s}$, thấp hơn nghiệm chậm $27\%$. Xét quanh đỉnh, hình nón là vật dài, với $I_1 = 8{,}5\,I_3$, và $I_3$ nhỏ thì cần tốc độ tự quay lớn. Ở 50 vòng mỗi giây nó còn xa mới là con quay nhanh, và hai tốc độ tuế sai gần gặp nhau.
:::

::: answer exr:gyr-wheel
(a) \qty{0.170}{kg m^2}. (b) \qty{0.3479}{rad/s} khi ở trên phương nằm ngang và \qty{0.3461}{rad/s} khi ở dưới. (c) Cả hai đều cách \qty{0.347}{rad/s} không quá $0{,}3\%$.
:::

::: solution exr:gyr-wheel
(a) $I_1 = \tfrac12 I_3 + md^2 = 0{,}090 + 2{,}0 \times 0{,}20^2 = \qty{0.170}{kg m^2}$.

(b) Ở đây $I_3\omega_3 = \qty{11.30}{kg m^2/s}$ và $mgl = \qty{3.923}{J}$. Khi trục ở trên phương nằm ngang, $\theta = 60^\circ$, và @eq:gyr-two-rates cho \qty{0.3479}{rad/s}. Khi ở dưới, $\theta = 120^\circ$, và nghiệm chậm là \qty{0.3461}{rad/s}.

(c) Quy tắc của M1 cho \qty{0.3470}{rad/s}. Độ nghiêng làm tốc độ thay đổi $\pm0{,}26\%$, đúng bằng phần $I_1\,mgl\cos\theta/(I_3\omega_3)^2$. M1 đã đúng với bánh xe quay nhanh này, tới vài phần nghìn.
:::

::: answer exr:gyr-path-kind
(b) $0{,}8461$, $0{,}8611$, $0{,}8660$ và $0{,}8809$. (c) Vòng xoắn, vòng xoắn, điểm lùi và đường lượn sóng.
:::

::: solution exr:gyr-path-kind
(a) Theo @eq:gyr-momenta, $p_\phi = I_1\dot\phi_0\sin^2\theta_0 + p_\psi u_0$. Chia cho $I_1$: $b = \dot\phi_0\sin^2\theta_0 + a u_0$, rồi chia cho $a$.

(b) Ở đây $a = I_3\omega_3/I_1 = \qty{50.27}{rad/s}$ và $\sin^2\theta_0 = 0{,}25$, nên $b/a = 0{,}8660 + 0{,}004974\,\dot\phi_0$, với $\dot\phi_0$ tính bằng \unit{rad/s}. Điều này cho bốn giá trị ở trên.

(c) Trong cả bốn lần khởi động, trục rơi từ $30^\circ$, nên $u_1 = u_0 = 0{,}8660$. Các điểm quay lui phía dưới cho $u_2 = 0{,}7257$, $0{,}7724$, $0{,}7873$ và $0{,}8299$. Với $-4$ và $-1$, $b/a$ nằm giữa $u_2$ và $u_1$, nên $\dot\phi$ đổi dấu và trục vẽ vòng xoắn. Với $0$, $b/a = u_1$, các điểm lùi. Với $+3$, $b/a > u_1$, nên $\dot\phi$ giữ nguyên dấu và trục vẽ đường lượn sóng, như trong @fig:gyr-paths.
:::

::: answer exr:gyr-cycloid
(a) $\phi = (\beta/2a^2)(at - \sin at)$. (c) Ở 100 vòng mỗi giây, $r = \qty{0.062}{mm}$, vòm rộng \qty{0.39}{mm} và cao \qty{0.12}{mm}. Ở 20 vòng mỗi giây, $r = \qty{1.55}{mm}$, rộng \qty{9.8}{mm} và cao \qty{3.1}{mm}.
:::

::: solution exr:gyr-cycloid
(a) Lấy tích phân $\dot\phi = (\beta/2a)(1 - \cos at)$ từ $0$: $\phi = (\beta/2a)(t - \sin at/a) = (\beta/2a^2)(at - \sin at)$.

(b) $s = l\sin\theta_0\,\phi = (l\beta\sin\theta_0/2a^2)(at - \sin at)$. Theo @eq:gyr-fast-nod, $x = (\Delta/2)(1 - \cos at)$ với $\Delta = \beta\sin^2\theta_0/a^2$, nên $y = l\,x/\sin\theta_0 = (l\beta\sin\theta_0/2a^2)(1 - \cos at)$. Cả hai có cùng $r$, và $(s, y) = r(at - \sin at, 1 - \cos at)$ là đường đi của một điểm trên vành một bánh xe bán kính $r$ lăn dọc theo đường tròn. Các điểm lùi nằm trên đường tròn phía trên, nơi $y = 0$.

(c) $\beta = 2mgl/I_1 = \qty{523.0}{s^-2}$ và $l = \qty{3.0}{cm}$. Ở 100 vòng mỗi giây $a = \qty{251.3}{rad/s}$, nên $r/l = 523{,}0 \times 0{,}5/(2 \times 251{,}3^2) = 2{,}07\times10^{-3}$ và $r = \qty{0.062}{mm}$. Chiều cao $2r$ chia cho $l$ là độ chúc $0{,}237^\circ$. Ở 20 vòng mỗi giây $a$ bằng một phần năm giá trị ấy và $r$ lớn gấp 25 lần. Khi đó độ chúc $5{,}9^\circ$ không còn nhỏ, độ chúc chính xác là $8{,}1^\circ$, và đường cycloid chỉ là một chỉ dẫn thô cho các vòm của @fig:gyr-paths (b).
:::

::: answer exr:gyr-sleeping-cone
(a) \qty{288.7}{rad/s}, tức 45,95 vòng mỗi giây. (b) \qty{11.19}{rad/s} và \qty{25.77}{rad/s}. (c) Sau \qty{15.6}{s}.
:::

::: solution exr:gyr-sleeping-cone
(a) Từ @exr:gyr-cone, $I_3 = \qty{3.60e-6}{kg m^2}$, $I_1 = \qty{3.06e-5}{kg m^2}$ và $mgl = \qty{8.826e-3}{J}$. @eq:gyr-sleeping cho $\omega_3 > 2\sqrt{I_1\,mgl}/I_3 = 2\sqrt{2{,}701\times10^{-7}}/(3{,}60\times10^{-6})\ \unit{rad/s} = \qty{288.7}{rad/s}$.

(b) Ở 50 vòng mỗi giây $I_3\omega_3 = \qty{1.131e-3}{kg m^2/s}$. Các nghiệm của $I_1\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$ là \qty{11.19}{rad/s} và \qty{25.77}{rad/s}. Chúng nằm sát nhau, vì tốc độ tự quay chỉ cao hơn giới hạn $9\%$.

(c) Tốc độ tự quay giảm xuống 45,95 vòng mỗi giây khi nó đã giảm theo thừa số $0{,}4595$, tức tại $t = \qty{20}{s} \times \ln(100/45{,}95) = \qty{15.6}{s}$. Hình nón này có $I_3$ nhỏ và trục dài. Nó phải quay nhanh gần gấp bốn lần con quay mẫu mới ngủ được.
:::

::: answer exr:gyr-near-vertical
(b) $I_1\Omega^2 - I_3\omega_3\Omega + mgl = 0$, với các nghiệm thực khi $I_3^2\omega_3^2 \ge 4I_1\,mgl$. (c) \qty{9.16}{rad/s} và \qty{28.53}{rad/s}. Ở 12 vòng mỗi giây, $\gamma = \qty{5.84}{s^-1}$ và tốc độ quay vòng \qty{15.08}{rad/s}.
:::

::: hint exr:gyr-near-vertical
Với $p_\psi = I_3(\dot\psi + \dot\phi\cos\theta)$, hàm $R$ là $\tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta) - p_\psi^2/2I_3 + p_\psi\dot\phi\cos\theta - mgl\cos\theta$. Với $\theta$ nhỏ, $\dot x^2 + \dot y^2 = \dot\theta^2 + \theta^2\dot\phi^2$ và $x\dot y - y\dot x = \theta^2\dot\phi$.
:::

::: solution exr:gyr-near-vertical
(a) Gợi ý cho $R$. Với $\theta$ nhỏ, $\sin^2\theta \approx \theta^2$ và $\cos\theta \approx 1 - \theta^2/2$. Số hạng $p_\psi\dot\phi$ là một đạo hàm toàn phần, còn $p_\psi^2/2I_3$ và $mgl$ là các hằng số, nên cả ba đều không có mặt trong các phương trình. Phần còn lại là $R$ của bài tập. Phương trình Lagrange cho $x$ là $I_1\ddot x + p_\psi\dot y - mgl\,x = 0$, và cho $y$ là $I_1\ddot y - p_\psi\dot x - mgl\,y = 0$. Cộng phương trình thứ nhất với $\mathrm{i}$ lần phương trình thứ hai. Vì $\dot y - \mathrm{i}\dot x = -\mathrm{i}\dot\zeta$, ta được $I_1\ddot\zeta - \mathrm{i}p_\psi\dot\zeta - mgl\,\zeta = 0$, với $p_\psi = I_3\omega_3$.

(b) Với $\zeta = \mathrm{e}^{\mathrm{i}\Omega t}$ phương trình trở thành $-I_1\Omega^2 + I_3\omega_3\Omega - mgl = 0$. Đây là các tốc độ của @eq:gyr-two-rates ở $\theta = 0$. Cả hai nghiệm đều thực khi $I_3^2\omega_3^2 \ge 4I_1\,mgl$. Khi bất đẳng thức là chặt, như trong @eq:gyr-sleeping, các nghiệm khác nhau, và một chuyển động nhỏ gần phương thẳng đứng là tổng của hai đường tròn, đi với hai tốc độ ấy, và vẫn nhỏ. Khi có dấu bằng, nghiệm là nghiệm kép, và một phần của chuyển động tăng tỉ lệ với $t$.

(c) Ở 15 vòng mỗi giây, $I_3\omega_3 = \qty{2.121e-3}{kg m^2/s}$, và các nghiệm là \qty{9.16}{rad/s} và \qty{28.53}{rad/s}. Ở 12 vòng mỗi giây, $I_3^2\omega_3^2 = \qty{2.878e-6}{kg^2 m^4/s^2}$ nhỏ hơn $4I_1\,mgl = \qty{3.310e-6}{kg^2 m^4/s^2}$. Các nghiệm là $\Omega = I_3\omega_3/2I_1 \pm \mathrm{i}\gamma$, với phần thực \qty{15.08}{rad/s} và $\gamma = \qty{5.84}{s^-1}$. Một trong hai nghiệm tăng như $\mathrm{e}^{\gamma t}$, và trục xoắn ốc ra ngoài.
:::

::: answer exr:gyr-sun-moon
(a) $2{,}172$. (b) Khoảng 81 000 năm. (c) Nó giảm \qty{0.010}{″/yr}, một phần $3{,}0\times10^{-4}$.
:::

::: solution exr:gyr-sun-moon
(a) Theo @eq:gyr-earth-rate mỗi phần tỉ lệ với $GM/r^3$. Với Mặt Trời đại lượng này là $n_\odot^2$, và với Mặt Trăng là $n_\mathrm{m}^2\mu/(1 + \mu)$. Tỉ số của chúng là $(n_\mathrm{m}/n_\odot)^2\mu/(1 + \mu) = (365{,}256/27{,}3217)^2 \times 0{,}0123000/1{,}0123000 = 178{,}72 \times 0{,}012151 = 2{,}172$.

(b) Chỉ với Mặt Trời, $\Omega = \qty{15.95}{″/yr}$, và một vòng mất $1296000/15{,}95 = 81\,300$ năm.

(c) Phần của Mặt Trăng tỉ lệ với $1/r^3$, nên $\Delta\Omega_\mathrm{m}/\Omega_\mathrm{m} = -3\Delta r/r = -3 \times \qty{38.3}{km}/\qty{384400}{km} = -2{,}99\times10^{-4}$ trong một triệu năm. Trên \qty{34.36}{″/yr}, đó là \qty{0.0103}{″/yr}. Sự chậm lại của chuyển động tự quay của Trái Đất tác động theo chiều ngược lại, và trong thời gian dài phải tính cả hai cùng nhau.
:::

::: answer exr:gyr-earth-moment
(a) $0{,}3307$. (b) $\rho_\mathrm{m} \approx \qty{4150}{kg/m^3}$ và $\rho_\mathrm{c} \approx \qty{12500}{kg/m^3}$. (c) $C = \qty{8.03e37}{kg m^2}$, $C\omega = \qty{5.86e33}{kg m^2/s}$, và mômen lực \qty{1.80e22}{N m}, như trong M1.
:::

::: solution exr:gyr-earth-moment
(a) $C/(M_\oplus R_\mathrm{e}^2) = J_2/H = 1{,}0826359/3{,}273795 = 0{,}3307$.

(b) Đặt $k = 0{,}546$ và $\bar\rho = \qty{5513}{kg/m^3}$. Khối lượng cho $\rho_\mathrm{m} + (\rho_\mathrm{c} - \rho_\mathrm{m})k^3 = \bar\rho$. Mômen quán tính của một quả cầu bằng $\tfrac25$ khối lượng nhân bình phương bán kính, nên mômen quán tính cho $\tfrac25\left[\rho_\mathrm{m} + (\rho_\mathrm{c} - \rho_\mathrm{m})k^5\right] = 0{,}3307\,\bar\rho$. Với $k^3 = 0{,}1628$ và $k^5 = 0{,}0485$, chia phương trình thứ hai cho $\tfrac25$ rồi lấy phương trình thứ nhất trừ đi nó: $(\rho_\mathrm{c} - \rho_\mathrm{m})(k^3 - k^5) = (1 - 0{,}3307/0{,}4)\,\bar\rho$, nên $\rho_\mathrm{c} - \rho_\mathrm{m} = \qty{8360}{kg/m^3}$. Khi đó $\rho_\mathrm{m} = \qty{4150}{kg/m^3}$ và $\rho_\mathrm{c} = \qty{12500}{kg/m^3}$. Lõi và lớp manti thật không đồng chất, nhưng mô hình cho thấy một giá trị thấp hơn hẳn $0{,}4$ cần một lõi đặc gấp khoảng ba lần lớp manti.

(c) $M_\oplus R_\mathrm{e}^2 = \qty{2.430e38}{kg m^2}$, nên $C = \qty{8.03e37}{kg m^2}$ và $C\omega = \qty{5.86e33}{kg m^2/s}$. Tốc độ \qty{50.385}{″/yr} bằng \qty{7.74e-12}{rad/s}, và mômen lực là $C\omega\,\Omega\sin\varepsilon = \qty{1.80e22}{N m}$. M1 đã tìm ra cùng mômen lực ấy từ cùng tốc độ ấy.
:::

::: answer exr:gyr-moon-nod
(c) $\Delta\varepsilon = \Omega_\mathrm{m}\sin i/\nu = \qty{9.13}{″}$ và $\Delta\phi = 2\Delta\varepsilon\cot2\varepsilon = \qty{17.09}{″}$.
:::

::: hint exr:gyr-moon-nod
Ở câu (b), phần bậc nhất của $\dot{\mathbf{s}}$ là $-\kappa\left[(\boldsymbol\delta\cdot\mathbf{s})\,\hat{\mathbf{z}}\times\mathbf{s} + \cos\varepsilon\,\boldsymbol\delta\times\mathbf{s}\right]$. Tại thời điểm đã cho $\partial\mathbf{s}/\partial\varepsilon = (0, -\cos\varepsilon, -\sin\varepsilon)$ và $\hat{\mathbf{z}}\times\mathbf{s} = (\sin\varepsilon, 0, 0)$.
:::

::: solution exr:gyr-moon-nod
(a) Với $\mathbf{p} = \hat{\mathbf{z}}$, $\dot{\mathbf{s}} = -\kappa\cos\varepsilon\,\hat{\mathbf{z}}\times\mathbf{s}$. Đây là phép quay của $\mathbf{s}$ quanh $\hat{\mathbf{z}}$ với tốc độ $-\kappa\cos\varepsilon$, ở độ nghiêng cố định. Đó là tuế sai theo chiều ngược với tốc độ $\Omega_\mathrm{m} = \kappa\cos\varepsilon$.

(b) Ở đây $\boldsymbol\delta\cdot\mathbf{s} = -i\sin\varepsilon\sin N$ và $\boldsymbol\delta\times\mathbf{s} = i(\cos\varepsilon\sin N, -\cos\varepsilon\cos N, -\sin\varepsilon\cos N)$. Phần bậc nhất của $\dot{\mathbf{s}}$ trong gợi ý có thành phần $x$ là $-\kappa i\sin N(\cos^2\varepsilon - \sin^2\varepsilon) = -\kappa i\cos2\varepsilon\sin N$. Các thành phần $y$ và $z$ của nó là $-\kappa i\cos\varepsilon\cos N\,(-\cos\varepsilon, -\sin\varepsilon)$, tức $-\kappa i\cos\varepsilon\cos N$ nhân với $\partial\mathbf{s}/\partial\varepsilon$. Vậy $\dot\varepsilon = -\Omega_\mathrm{m} i\cos N$. Một phép quay góc $\mathrm{d}\phi$ quanh $\hat{\mathbf{z}}$ làm $\mathbf{s}$ dịch một đoạn $\sin\varepsilon\,\mathrm{d}\phi$ dọc theo $x$, nên $\dot\phi = -\kappa i\cos2\varepsilon\sin N/\sin\varepsilon = -2\Omega_\mathrm{m} i\cot2\varepsilon\sin N$.

(c) Với $N = N_0 - \nu t$, $\int\cos N\,\mathrm{d}t = -\sin N/\nu$ và $\int\sin N\,\mathrm{d}t = \cos N/\nu$. Vậy $\varepsilon$ dao động như $(\Omega_\mathrm{m} i/\nu)\sin N$ và $\phi$ như $-(2\Omega_\mathrm{m} i\cot2\varepsilon/\nu)\cos N$, đó chính là @eq:gyr-earth-nod. Với $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$, $\sin i = 0{,}0897$ (đến bậc nhất $i$ và $\sin i$ như nhau, và @eq:gyr-earth-nod viết $\sin i$) và $\nu = \qty{0.3376}{rad/yr}$, ta có $\Delta\varepsilon = \qty{9.13}{″}$, và với $2\cot2\varepsilon = 1{,}869$, $\Delta\phi = \qty{17.09}{″}$.
:::

::: answer exr:gyr-hum
(a) 47 vòng mỗi giây, $\omega_3 = \qty{295.3}{rad/s}$. (b) $T = \qty{2.16}{s}$, và độ chúc $4{,}5^\circ$. (c) Micrô của điện thoại nghe kém các nốt trầm.
:::

::: solution exr:gyr-hum
(a) Các đỉnh nằm ở 47, 94, 141 và \qty{188}{Hz}, cách nhau \qty{47}{Hz}. Rôto quay 47 vòng mỗi giây, và $\omega_3 = 2\pi \times 47 = \qty{295.3}{rad/s}$.

(b) $\Omega = (mgl/I_3)/\omega_3 = 858{,}1/295{,}3\ \unit{rad/s} = \qty{2.906}{rad/s}$, và $T = 2\pi/\Omega = \qty{2.16}{s}$. Độ chúc là $2I_1\,mgl/(I_3\omega_3)^2 = 2 \times 9{,}6\times10^{-5} \times 0{,}02059/(7{,}087\times10^{-3})^2 = \qty{0.0787}{rad}$, tức $4{,}5^\circ$.

(c) Sự rung của rôto mạnh nhất ở tần số quay của nó, nhưng một micrô nhỏ đáp ứng yếu với các nốt trầm cỡ \qty{47}{Hz}. Hoạ âm bậc hai, ở \qty{94}{Hz}, được nghe rõ hơn. Vì vậy hãy đọc tốc độ tự quay từ khoảng cách giữa các đỉnh.
:::

::: answer exr:gyr-lab-tilt
(a) Ở 80 vòng mỗi giây \qty{1.719}{rad/s} so với \qty{1.707}{rad/s}, cao hơn $0{,}7\%$. Ở 40, \qty{3.512}{rad/s} so với \qty{3.414}{rad/s}, cao hơn $2{,}9\%$. (b) Quá nhỏ, khoảng $2\%$. (c) Các tốc độ thấp hơn, và $I_3$ ra lớn hơn khoảng $2\%$.
:::

::: solution exr:gyr-lab-tilt
(a) Với $\cos\theta = 0{,}5$, @eq:gyr-two-rates cho các nghiệm chậm \qty{1.719}{rad/s} ở 80 vòng mỗi giây và \qty{3.512}{rad/s} ở 40. Quy tắc cho $858{,}1/\omega_3$, tức \qty{1.707}{rad/s} và \qty{3.414}{rad/s}. Phần chênh gần bằng $I_1\,mgl\cos\theta/(I_3\omega_3)^2$, tăng như $1/\omega_3^2$.

(b) Mọi điểm đều nằm phía trên đường $mgl/(I_3\omega_3)$, và càng cao hơn ở đầu chậm, nơi $1/\omega_3$ lớn và có trọng số lớn nhất trong một phép khớp qua gốc. Với một lần chạy chậm dần như trong @fig:gyr-lab-run từ 80 xuống 40 vòng mỗi giây, hệ số góc khớp được là \qty{873}{s^-2} thay vì \qty{858}{s^-2}, nên $I_3 = mgl/s$ ra nhỏ hơn $1{,}7\%$. Các điểm cũng cong lên một chút, lệch khỏi một đường thẳng.

(c) Dưới phương nằm ngang $\cos\theta = -0{,}5$, và các phần chênh đổi dấu. Hệ số góc ra \qty{844}{s^-2}, và $I_3$ lớn hơn $1{,}7\%$. Trục nằm ngang tránh được cả hai, vì ở $\theta = 90^\circ$ @eq:gyr-level đúng chính xác.
:::
