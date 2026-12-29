---
title: Bài tập
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/exercises.md
source_hash: "5c37808a"
translator: agent:m1ch12
reviewed_by: ""
---

## Góc Euler

::: exercise exr:gyr-matrix {level=1 kind=computation}
(a) Nhân các ma trận của @eq:gyr-euler-matrix với $\phi = 90^\circ$, $\theta = 90^\circ$ và $\psi = 0$. Cho biết các trục gắn với vật $\mathbf{e}_1$, $\mathbf{e}_2$ và $\mathbf{e}_3$ chỉ theo hướng nào. (b) Đối chiếu $\mathbf{e}_3$ và $\mathbf{n}$ với @eq:gyr-axis. (c) Với các góc bất kì, tìm cột thứ ba của $\mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)$, và giải thích vì sao $\mathsf{R}_z(\psi)$ không làm nó thay đổi.
:::

::: exercise exr:gyr-omega-room {level=2 kind=derivation}
(a) Dùng @eq:gyr-axis để viết $\boldsymbol\omega$ của @eq:gyr-omega-sum theo các thành phần trong các trục của phòng. (b) Chứng minh rằng $\lvert\boldsymbol\omega\rvert^2 = \dot\phi^2 + \dot\theta^2 + \dot\psi^2 + 2\dot\phi\dot\psi\cos\theta$. (c) Tìm lại tổng ấy từ các thành phần trong các trục gắn với vật của @eq:gyr-omega.
:::

::: exercise exr:gyr-gimbal {level=2 kind=computation}
Một máy ảnh đặt trên giá các-đăng chĩa gần như thẳng lên trên, với $\theta = 2{,}0^\circ$ và $\psi = 0$. Máy phải quay với \qty{0.10}{rad/s} quanh đường nằm ngang vuông góc với $n$. (a) Dùng @eq:gyr-axis để viết đường ấy thành tổng của $\hat{\mathbf{z}}$ và $\mathbf{e}_3$. (b) Tìm các tốc độ $\dot\phi$, $\dot\theta$ và $\dot\psi$ cho phép quay này. (c) Chúng thay đổi thế nào khi $\theta \to 0$? Liên hệ câu trả lời với @eq:gyr-gimbal-det.
:::

## Con quay nặng

::: exercise exr:gyr-torque {level=2 kind=derivation}
Không dùng các phương trình Lagrange, hãy chứng minh rằng mômen lực @eq:gyr-torque giữ $L_z$ và $\mathbf{L}\cdot\mathbf{e}_3$ không đổi. (a) Chứng minh rằng $\boldsymbol\tau\cdot\hat{\mathbf{z}} = 0$. (b) Với con quay đối xứng, viết $\mathbf{L} = I_1\boldsymbol\omega + (I_3 - I_1)\,\omega_3\mathbf{e}_3$. Dùng $\dot{\mathbf{e}}_3 = \boldsymbol\omega\times\mathbf{e}_3$ để chứng minh rằng $\mathbf{L}\cdot\dot{\mathbf{e}}_3 = 0$. (c) Suy ra $\mathrm{d}(\mathbf{L}\cdot\mathbf{e}_3)/\mathrm{d}t = 0$. Bước nào không còn đúng khi $I_1 \ne I_2$?
:::

::: exercise exr:gyr-hanging {level=2 kind=computation}
Một con quay treo ở mũi, với khối tâm nằm bên dưới mũi, nên $\theta > 90^\circ$. (a) Chứng minh rằng khi đó @eq:gyr-steady có hai nghiệm thực trái dấu với mọi tốc độ tự quay. (b) Tìm cả hai nghiệm cho con quay mẫu quay 100 vòng mỗi giây ở $\theta = 120^\circ$. So sánh nghiệm chậm với $mgl/(I_3\omega_3)$. (c) Tìm tốc độ khi $\omega_3 = 0$, và chứng minh rằng đó là tốc độ của con lắc nón.
:::

## Còn lại một tọa độ

::: exercise exr:gyr-turning {level=2 kind=computation}
Con quay mẫu quay 100 vòng mỗi giây. Nó bắt đầu ở $\theta_0 = 30^\circ$ với $\dot\theta = 0$ và $\dot\phi = \qty{2.0}{rad/s}$, khoảng gấp đôi tốc độ chậm. (a) Dùng @eq:gyr-theta để xem lúc đầu trục nâng lên hay hạ xuống. (b) Chứng minh rằng $u_0 = \cos\theta_0$ là nghiệm của @eq:gyr-cubic. (c) Tìm điểm quay lui còn lại, bằng máy tính, hoặc bằng tay cho con quay nhanh.
:::

::: exercise exr:gyr-period {level=3 kind=derivation}
Với con quay thả không vận tốc đầu, @ex:gyr-let-go đã tìm ra $f(u) = \beta(u_0 - u)(u - u_2)(u_3 - u)$. (a) Đặt $u = u_2 + (u_0 - u_2)\sin^2 s$ và chứng minh rằng $\int_{u_2}^{u_0}\mathrm{d}u/\sqrt{(u_0 - u)(u - u_2)} = \pi$. (b) Với con quay nhanh, $u_3 \gg u_0$. Chứng minh rằng khi đó @eq:gyr-nod-period cho $T_\theta \approx 2\pi I_1/(I_3\omega_3)$. (c) Tính giá trị này ở 100 và ở 20 vòng mỗi giây, và so sánh với các chu kì chính xác \qty{0.0252}{s} và \qty{0.153}{s}.
:::

## Tuế sai đều

::: exercise exr:gyr-predict-check {level=1 kind=computation}
Hai con quay của @fig:gyr-predict là các con quay mẫu nghiêng $30^\circ$, quay 25 và 50 vòng mỗi giây. (a) Tìm tốc độ chậm của mỗi con quay từ @eq:gyr-two-rates, và thời gian của một vòng. (b) Tìm tỉ số của hai tốc độ. Vì sao nó không đúng bằng 2? (c) Tìm các tốc độ nhanh và tỉ số của chúng.
:::

::: exercise exr:gyr-cone {level=2 kind=computation}
Một hình nón đặc \qty{30}{g} quay trên đỉnh nhọn (@fig:gyr-exr-cone). Chiều cao của nó là $h = \qty{4.0}{cm}$ và bán kính đáy là $R = \qty{2.0}{cm}$. Quanh trục của nón $I_3 = \tfrac{3}{10}mR^2$, còn quanh đường thẳng qua đỉnh vuông góc với trục $I_1 = \tfrac35 m\left(\tfrac14 R^2 + h^2\right)$. Khối tâm cách đỉnh $l = \tfrac34 h$. (a) Tìm $I_3$, $I_1$ và $mgl$. (b) Nón quay 50 vòng mỗi giây với trục nghiêng $20^\circ$. Tìm $\omega_\mathrm{min}$ và cả hai tốc độ tuế sai đều. (c) So sánh tốc độ chậm với $mgl/(I_3\omega_3)$. Vì sao quy tắc của M1 sai nhiều đến thế với con quay này?
:::

::: figure fig:gyr-exr-cone {fig=m3-08-exr-cone width=0.4}
Hình nón đặc có chiều cao $h$ và bán kính đáy $R$ quay trên đỉnh nhọn $O$. Khối tâm $C$ nằm trên trục, cách $O$ một khoảng $l = \tfrac34 h$.
:::

::: exercise exr:gyr-wheel {level=1 kind=computation}
Bánh xe đạp của @ex:bicycle-wheel-precession có $I_3 = \qty{0.18}{kg m^2}$, $m = \qty{2.0}{kg}$ và $d = \qty{0.20}{m}$, và quay với \qty{62.8}{rad/s}. Toàn bộ khối lượng của nó nằm ở vành, nên mômen quán tính quanh một đường kính là $\tfrac12 I_3$. (a) Tìm $I_1$ quanh điểm mà sợi dây giữ trục bánh xe. (b) Tìm tốc độ chậm của tuế sai đều khi trục nghiêng $30^\circ$ trên phương nằm ngang và $30^\circ$ dưới phương nằm ngang. (c) So sánh cả hai với \qty{0.347}{rad/s}. M1 có đúng khi nói độ nghiêng không làm thay đổi tốc độ không?
:::
