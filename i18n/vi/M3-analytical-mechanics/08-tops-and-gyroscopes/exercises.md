---
title: Bài tập
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/exercises.md
source_hash: "d50c5017"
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

## Chương động

::: exercise exr:gyr-path-kind {level=1 kind=computation}
Một con quay bắt đầu ở độ nghiêng $\theta_0$ với $\dot\theta = 0$ và tốc độ $\dot\phi_0$. (a) Dùng @eq:gyr-momenta để chứng minh rằng $b/a = u_0 + \dot\phi_0\sin^2\theta_0/a$, với $a = I_3\omega_3/I_1$. (b) Con quay mẫu quay 20 vòng mỗi giây ở $\theta_0 = 30^\circ$. Tìm $b/a$ với $\dot\phi_0 = -4$, $-1$, $0$ và $\qty{3}{rad/s}$. (c) Các độ nghiêng quay lui phía dưới của bốn lần khởi động là $43{,}47^\circ$, $39{,}43^\circ$, $38{,}06^\circ$ và $33{,}91^\circ$. Với mỗi lần, cho biết trục vẽ vòng xoắn, điểm lùi hay đường lượn sóng.
:::

::: exercise exr:gyr-cycloid {level=2 kind=derivation}
Xét con quay nhanh thả không vận tốc đầu của @eq:gyr-fast-nod. (a) Lấy tích phân $\dot\phi$ để tìm $\phi(t)$, với $\phi(0) = 0$. (b) Đầu trục, cách mũi một khoảng $l$, đi dọc theo đường tròn của nó một đoạn $s = l\sin\theta_0\,\phi$ và hạ xuống một đoạn $y = l\,x/\sin\theta_0$. Chứng minh rằng $s = r(at - \sin at)$ và $y = r(1 - \cos at)$ với cùng một $r = l\beta\sin\theta_0/(2a^2)$, nên đường đi là một đường cycloid. (c) Tìm $r$, bề rộng $2\pi r$ và chiều cao $2r$ của một vòm cho con quay mẫu ở 100 và ở 20 vòng mỗi giây.
:::

::: exercise exr:gyr-sleeping-cone {level=2 kind=computation}
Hình nón của @exr:gyr-cone quay thẳng đứng trên đỉnh nhọn. (a) Tìm tốc độ tự quay nhỏ nhất để nó có thể ngủ. (b) Ở 50 vòng mỗi giây, tìm hai tốc độ mà trục của nó đi vòng sau một cú đẩy nhỏ. (c) Nó được đặt xuống ở 100 vòng mỗi giây, và ma sát làm nó chậm đi theo thừa số $\mathrm{e}$ sau mỗi \qty{20}{s}. Khi nào nó thức dậy?
:::

::: exercise exr:gyr-near-vertical {level=3 kind=derivation}
Gần phương thẳng đứng, hãy mô tả trục bằng số phức $\zeta = \theta\,\mathrm{e}^{\mathrm{i}\phi}$, vị trí của đầu trục nhìn từ trên xuống. (a) Giữ $p_\psi$ cố định và khử $\psi$ theo quy tắc Routh: hàm $R = \mathcal{L} - p_\psi\dot\psi$, với $\dot\psi$ viết qua $p_\psi$, đóng vai hàm Lagrange của $\theta$ và $\phi$. Khác với $\mathcal{L}$ khi thay $\dot\psi$ vào (@sec:noe-cyclic), nó cho đúng các dấu. Chứng minh rằng, đến bậc hai theo $\theta$ và sai khác một hằng số và một đạo hàm toàn phần, $R = \tfrac12 I_1(\dot x^2 + \dot y^2) - \tfrac12 p_\psi(x\dot y - y\dot x) + \tfrac12 mgl(x^2 + y^2)$, với $x = \theta\cos\phi$ và $y = \theta\sin\phi$. Từ đó suy ra $I_1\ddot\zeta - \mathrm{i}I_3\omega_3\dot\zeta - mgl\,\zeta = 0$. (b) Thử $\zeta = \mathrm{e}^{\mathrm{i}\Omega t}$ và tìm phương trình cho $\Omega$. Khi nào cả hai nghiệm đều thực? (c) Với con quay mẫu, tìm các nghiệm ở 15 vòng mỗi giây, và tốc độ tăng cùng tốc độ quay vòng ở 12 vòng mỗi giây.
:::

## Trái Đất

::: exercise exr:gyr-sun-moon {level=1 kind=computation}
(a) Chứng minh rằng tỉ số giữa phần của Mặt Trăng và phần của Mặt Trời trong tuế sai là $(T_\odot/T_\mathrm{m})^2\,\mu/(1 + \mu)$, trong đó $T_\odot$ và $T_\mathrm{m}$ là năm thiên văn và tháng thiên văn, nếu cả hai quỹ đạo là đường tròn nằm trong mặt phẳng hoàng đạo. Tính giá trị của nó. (b) Không có Mặt Trăng thì một vòng của trục mất bao lâu? (c) Mặt Trăng lùi xa Trái Đất \qty{3.83}{cm} mỗi năm, ở khoảng cách trung bình \qty{384400}{km}. Phần của nó trong tuế sai thay đổi bao nhiêu trong một triệu năm?
:::

::: exercise exr:gyr-earth-moment {level=2 kind=computation}
(a) Dùng $J_2 = 1{,}0826359\times10^{-3}$ và $H = 3{,}273795\times10^{-3}$ để tìm $C/(M_\oplus R_\mathrm{e}^2)$ của Trái Đất. (b) Mô hình hóa Trái Đất như một lõi bán kính $0{,}546R_\mathrm{e}$, khối lượng riêng $\rho_\mathrm{c}$, nằm trong một lớp manti khối lượng riêng $\rho_\mathrm{m}$, với khối lượng riêng trung bình \qty{5513}{kg/m^3}. Tìm hai khối lượng riêng cho $C/(M_\oplus R_\mathrm{e}^2)$ mà bạn đã tìm. (c) Với $M_\oplus = \qty{5.972e24}{kg}$ và $R_\mathrm{e} = \qty{6378.137}{km}$, tìm $C$, mômen động lượng $C\omega$, và mômen lực trung bình làm nó quay với \qty{50.385}{″/yr} ở độ nghiêng $23{,}44^\circ$. So sánh với M1.
:::

::: exercise exr:gyr-moon-nod {level=3 kind=derivation}
Lực hút trung bình của một vành khối lượng nằm trong mặt phẳng có pháp tuyến đơn vị $\mathbf{p}$ làm trục $\mathbf{s}$ của Trái Đất quay theo $\dot{\mathbf{s}} = -\kappa\,(\mathbf{p}\cdot\mathbf{s})\,\mathbf{p}\times\mathbf{s}$. (a) Với $\mathbf{p} = \hat{\mathbf{z}}$, cực hoàng đạo, chứng minh rằng $\mathbf{s}$ đi vòng quanh $\hat{\mathbf{z}}$ theo chiều ngược với tốc độ $\kappa\cos\varepsilon$, nên với Mặt Trăng $\kappa\cos\varepsilon = \Omega_\mathrm{m}$. (b) Đặt $\mathbf{p} = \hat{\mathbf{z}} + \boldsymbol\delta$, với $\boldsymbol\delta = i(\cos N, \sin N, 0)$ nhỏ. Lấy trục tại $\mathbf{s} = (0, -\sin\varepsilon, \cos\varepsilon)$ ở một thời điểm. Đến bậc nhất theo $i$, tìm các phần thêm của $\dot{\mathbf{s}}$ dọc theo $\partial\mathbf{s}/\partial\varepsilon$ và dọc theo $\hat{\mathbf{z}}\times\mathbf{s}$, và chứng minh rằng chúng cho hai tốc độ của @sec:gyr-earth. (c) Với $N$ quay với tốc độ $-\nu$, lấy tích phân chúng để được @eq:gyr-earth-nod, và tính cả hai biên độ.
:::

## Thực hành

::: exercise exr:gyr-hum {level=1 kind=computation}
Một điện thoại đặt cạnh con quay hồi chuyển đồ chơi của @sec:gyr-gyroscope-lab cho thấy phổ của @fig:gyr-exr-hum. (a) Tìm tốc độ tự quay của rôto. (b) Dự đoán chu kì của một vòng quanh tháp, và độ chúc của trục nếu nó được thả ở vị trí nằm ngang với tốc độ tự quay này. (c) Vì sao đỉnh ở tần số thấp nhất yếu hơn đỉnh kế tiếp?
:::

::: figure fig:gyr-exr-hum {fig=m3-08-exr-hum width=0.7}
Phổ tính bằng máy của tiếng ù của một con quay hồi chuyển đồ chơi, như một điện thoại có thể hiển thị, tính bằng đêxiben theo tần số. Bốn đỉnh hẹp nổi lên trên nền nhiễu.
:::

::: exercise exr:gyr-lab-tilt {level=2 kind=computation}
Trong một lần chạy của bài thực hành, trục không nằm ngang mà chĩa lên trên phương nằm ngang $30^\circ$, $\theta = 60^\circ$. (a) Với đồ chơi của @sec:gyr-gyroscope-lab, tìm tốc độ chậm từ @eq:gyr-two-rates ở 80 và ở 40 vòng mỗi giây, và so sánh mỗi giá trị với $mgl/(I_3\omega_3)$. (b) Một phép khớp $\Omega$ theo $1/\omega_3$ trên một lần chạy từ 80 xuống 40 vòng mỗi giây bị buộc đi qua gốc. Nó cho $I_3$ quá lớn hay quá nhỏ, và chừng bao nhiêu? (c) Nếu trục chĩa xuống dưới phương nằm ngang $30^\circ$ thì sao?
:::
