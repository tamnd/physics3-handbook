---
title: Tóm tắt
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/summary.md
source_hash: "16b4b260"
translator: agent:m1ch12
reviewed_by: ""
---

- Ba phép quay đặt một vật có điểm cố định vào vị trí: $\phi$ quanh $z$, $\theta$ quanh đường nút $n$, và $\psi$ quanh trục $\mathbf{e}_3$. Ma trận là $\mathsf{R} = \mathsf{R}_z(\phi)\,\mathsf{R}_x(\theta)\,\mathsf{R}_z(\psi)$, và cột thứ ba của nó là $\mathbf{e}_3 = (\sin\theta\sin\phi; -\sin\theta\cos\phi; \cos\theta)$.
- Với con quay, $\theta$ là độ nghiêng. Sự thay đổi của $\phi$ là tuế sai, của $\theta$ là chương động, và của $\psi$ là sự tự quay.
- Các tốc độ cộng lại thành $\boldsymbol\omega = \dot\phi\,\hat{\mathbf{z}} + \dot\theta\,\mathbf{n} + \dot\psi\,\mathbf{e}_3$. Trong các trục gắn với vật, $\omega_1^2 + \omega_2^2 = \dot\theta^2 + \dot\phi^2\sin^2\theta$ và $\omega_3 = \dot\phi\cos\theta + \dot\psi$. Con quay mẫu quay 100 vòng mỗi giây, tuế sai với \qty{1.044}{rad/s} ở $30^\circ$, có $\boldsymbol\omega$ lệch khỏi trục không quá $0{,}048^\circ$.
- Ánh xạ từ các tốc độ sang $\boldsymbol\omega$ có định thức $-\sin\theta$. Tại $\theta = 0$ chỉ có $\phi + \psi$ là đáng kể. Đây là khóa gimbal của con quay hồi chuyển có trục rôto trùng với trục ngoài.
- Con quay đối xứng nặng có $\mathcal{L} = \tfrac12 I_1(\dot\theta^2 + \dot\phi^2\sin^2\theta) + \tfrac12 I_3(\dot\psi + \dot\phi\cos\theta)^2 - mgl\cos\theta$, với $I_1$ tính quanh mũi. Con quay mẫu, một đĩa \qty{50}{g} bán kính \qty{3.0}{cm} có tâm cao \qty{3.0}{cm}, có $I_3 = \qty{2.25e-5}{kg m^2}$, $I_1 = \qty{5.625e-5}{kg m^2}$ và $mgl = \qty{0.01471}{J}$.
- Các góc $\phi$ và $\psi$ là cyclic. $p_\psi = I_3\omega_3 = \mathbf{L}\cdot\mathbf{e}_3$ và $p_\phi = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta = L_z$ không đổi, vì mômen lực $mgl\sin\theta\,\mathbf{n}$ nằm ngang và vuông góc với trục. Năng lượng $E$ cũng không đổi.
- Với $E' = E - p_\psi^2/2I_3$, độ nghiêng tuân theo $E' = \tfrac12 I_1\dot\theta^2 + V(\theta)$, với $V = (p_\phi - p_\psi\cos\theta)^2/(2I_1\sin^2\theta) + mgl\cos\theta$. Nó dao động giữa hai điểm quay lui, nơi $V = E'$.
- Theo $u = \cos\theta$, $\dot u^2 = f(u)$ là đa thức bậc ba có hai nghiệm trong $[-1, 1]$ và một nghiệm lớn hơn $1$. Con quay được thả không vận tốc đầu bắt đầu tại điểm quay lui phía trên. Ở 20 vòng mỗi giây, con quay mẫu chúc từ $30^\circ$ xuống $38{,}06^\circ$ và gật một lần sau mỗi \qty{0.153}{s}. Ở 100 vòng mỗi giây, nó chúc $0{,}240^\circ$, gần bằng $2I_1\,mgl\sin\theta/(I_3\omega_3)^2$.
- Tuế sai đều cần $I_1\cos\theta\,\dot\phi^2 - I_3\omega_3\dot\phi + mgl = 0$. Với $\theta < 90^\circ$, có hai tốc độ khi $\omega_3 \ge 2\sqrt{I_1\,mgl\cos\theta}/I_3$. Tích của chúng là $mgl/(I_1\cos\theta)$.
- Với con quay nhanh, tốc độ chậm là $mgl/(I_3\omega_3)$, tốc độ của M1, còn tốc độ nhanh là $L/I_1$, dao động lắc tự do với $\mathbf{L}$ thẳng đứng. Con quay mẫu ở 100 vòng mỗi giây và $30^\circ$ đi một vòng trong \qty{6.017}{s}, và quy tắc của M1 thấp hơn $0{,}36\%$. Khi trục nằm ngang, quy tắc của M1 là chính xác.
- Tự quay nhanh gấp đôi thì tốc độ chậm giảm còn khoảng một nửa và tốc độ nhanh tăng gấp đôi. Con quay được thả không vận tốc đầu đi vòng với tốc độ trung bình gần với tốc độ chậm.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\phi$, $\theta$, $\psi$ | các góc Euler: tuế sai, độ nghiêng và sự tự quay | @sec:gyr-euler-angles |
| $n$, $\mathbf{n}$ | đường nút và vectơ đơn vị dọc theo nó | @sec:gyr-euler-angles |
| $\mathsf{R}_z$, $\mathsf{R}_x$ | các phép quay quanh trục $z$ và trục $x$ | @sec:gyr-euler-angles |
| $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ | các trục gắn với vật, với $\mathbf{e}_3$ là trục của con quay | @sec:gyr-euler-angles |
| $\omega_1$, $\omega_2$, $\omega_3$ | các thành phần của $\boldsymbol\omega$ trong các trục gắn với vật | @sec:gyr-euler-angles |
| $\theta_\omega$ | góc giữa $\boldsymbol\omega$ và trục | @sec:gyr-euler-angles |
| $I_1$, $I_3$ | các mômen của con quay quanh mũi, vuông góc với trục và dọc trục | @sec:gyr-lagrangian |
| $l$ | khoảng cách từ mũi đến khối tâm | @sec:gyr-lagrangian |
| $p_\phi$, $p_\psi$ | các động lượng bảo toàn, $L_z$ và $\mathbf{L}\cdot\mathbf{e}_3$ | @sec:gyr-lagrangian |
| $E$ | năng lượng của con quay | @sec:gyr-lagrangian |
| $E'$ | năng lượng trừ đi năng lượng không đổi của sự tự quay | @sec:gyr-effective |
| $V(\theta)$ | thế năng hiệu dụng của độ nghiêng | @sec:gyr-effective |
| $\theta_1$, $\theta_2$ | các điểm quay lui của độ nghiêng | @sec:gyr-effective |
| $u$ | $\cos\theta$ | @sec:gyr-effective |
| $f(u)$ | đa thức bậc ba $\dot u^2$ | @sec:gyr-effective |
| $\alpha$, $\beta$, $a$, $b$ | $2E'/I_1$, $2mgl/I_1$, $p_\psi/I_1$ và $p_\phi/I_1$ | @sec:gyr-effective |
| $u_1$, $u_2$, $u_3$ | các nghiệm của $f$, với $u_2 \le u_1 \le 1 < u_3$ | @sec:gyr-effective |
| $\lambda$ | $p_\psi^2/(4I_1\,mgl)$, với con quay được thả không vận tốc đầu | @sec:gyr-effective |
| $T_\theta$ | chu kì của sự gật | @sec:gyr-effective |
| $\dot\phi_\pm$ | tốc độ nhanh và tốc độ chậm của tuế sai đều | @sec:gyr-precession |
| $\omega_\mathrm{min}$ | sự tự quay nhỏ nhất để có tuế sai đều ở một độ nghiêng | @sec:gyr-precession |
