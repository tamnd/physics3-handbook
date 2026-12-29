---
title: Lời giải
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/solutions.md
source_hash: "90ce4ac3"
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
