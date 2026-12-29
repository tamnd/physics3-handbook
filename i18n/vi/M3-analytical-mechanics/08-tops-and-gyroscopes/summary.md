---
title: Tóm tắt
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/summary.md
source_hash: "1403e2c4"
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
- Trục đi vòng với $\dot\phi = (b - au)/(1 - u^2)$, chỉ đổi dấu tại $u = b/a$. Nếu $b/a$ nằm giữa hai điểm quay lui, trục vẽ vòng xoắn; tại điểm quay lui phía trên, điểm lùi; bên ngoài, đường lượn sóng. Con quay thả không vận tốc đầu vẽ các điểm lùi. Tốc độ trung bình hầu như không phụ thuộc vào cách khởi động: 5,64; 5,72 và \qty{5.76}{rad/s} với con quay mẫu ở 20 vòng mỗi giây, so với tốc độ đều \qty{5.78}{rad/s}.
- Con quay nhanh thả không vận tốc đầu gật với tốc độ $a = I_3\omega_3/I_1$, tốc độ của dao động lắc tự do. Tốc độ $\dot\phi = (mgl/I_3\omega_3)(1 - \cos at)$ của nó dao động giữa không và hai lần tốc độ chậm, và đầu trục vẽ một đường cycloid. Ma sát làm tắt sự gật, và còn lại tuế sai đều.
- Con quay đứng thẳng, gọi là con quay ngủ, khi $I_3^2\omega_3^2 > 4I_1\,mgl$, tức \qty{80.86}{rad/s} hay 12,87 vòng mỗi giây với con quay mẫu. Dưới tốc độ tự quay ấy, một độ nghiêng nhỏ tăng với tốc độ $\gamma = \sqrt{4I_1\,mgl - I_3^2\omega_3^2}/2I_1$, và con quay thức dậy.
- Mặt Trời và Mặt Trăng kéo chỗ phình của Trái Đất với thế năng trung bình $-(3GM/4r^3)(C - A)\cos^2\varepsilon$. Trục đi vòng theo chiều ngược với tốc độ $\Omega = (3GM/2r^3\omega)H\cos\varepsilon$: \qty{15.95}{″/yr} từ Mặt Trời và \qty{34.36}{″/yr} từ Mặt Trăng, tổng cộng \qty{50.31}{″/yr}, so với \qty{50.385}{″/yr} của mô hình IAU.
- Giá trị của $H$ được khớp theo tuế sai. Cùng với $J_2$, nó cho $C/(M_\oplus R_\mathrm{e}^2) = 0{,}3307$, thấp hơn giá trị $0{,}4$ của quả cầu đồng chất, nên Trái Đất đặc hơn về phía tâm.
- Cực của quỹ đạo Mặt Trăng đi vòng quanh cực hoàng đạo ở $i = 5{,}145^\circ$ trong 18,6 năm, và trục gật với chu kì ấy: $\Delta\varepsilon = \Omega_\mathrm{m}\sin i/\nu = \qty{9.13}{″}$ và $\Delta\phi = 2\Delta\varepsilon\cot2\varepsilon = \qty{17.09}{″}$, so với \qty{9.205}{″} và \qty{17.206}{″} của IAU.
- IERS đo thiên cực bằng các kính thiên văn vô tuyến. Từ năm 2000, thiên cực luôn nằm trong phạm vi 1,3 mili giây cung so với mô hình IAU, với căn quân phương gần 0,2 mili giây cung. Phần còn lại gồm cả chương động tự do của lõi, một đường tròn theo chiều ngược cỡ 0,14 mili giây cung với chu kì 437 ngày.
- Con quay hồi chuyển có trục nằm ngang tuế sai với tốc độ đúng bằng $mgl/(I_3\omega_3)$. Một đồ chơi có tốc độ tự quay đọc từ tiếng ù và các vòng được bấm giờ trên phim cho $\Omega$ nằm trên một đường thẳng qua gốc theo $1/\omega_3$, với hệ số góc $mgl/I_3$.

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
| $x$ | $u_0 - u$, độ giảm của $\cos\theta$ so với giá trị ban đầu | @sec:gyr-nutation |
| $\Delta$ | độ sâu của sự gật của con quay nhanh theo $u$ | @sec:gyr-nutation |
| $\gamma$ | tốc độ tăng của độ nghiêng của con quay quá chậm để ngủ | @sec:gyr-nutation |
| $C$ | mômen quán tính của Trái Đất quanh trục của nó | @sec:gyr-earth |
| $A$ | mômen quán tính của Trái Đất quanh một đường thẳng nằm trong mặt phẳng xích đạo | @sec:gyr-earth |
| $H$ | độ dẹt động lực $(C - A)/C$ | @sec:gyr-earth |
| $\chi$ | góc từ trục Trái Đất đến Mặt Trời hoặc Mặt Trăng | @sec:gyr-earth |
| $\varepsilon$ | độ nghiêng của trục Trái Đất so với cực hoàng đạo | @sec:gyr-earth |
| $\Omega$ | tốc độ tuế sai của trục Trái Đất | @sec:gyr-earth |
| $\Omega_\odot$ | phần của Mặt Trời trong $\Omega$ | @sec:gyr-earth |
| $\Omega_\mathrm{m}$ | phần của Mặt Trăng trong $\Omega$ | @sec:gyr-earth |
| $n_\odot$ | tốc độ của Mặt Trời quanh Trái Đất | @sec:gyr-earth |
| $n_\mathrm{m}$ | tốc độ của Mặt Trăng quanh Trái Đất | @sec:gyr-earth |
| $\mu$ | khối lượng Mặt Trăng chia cho khối lượng Trái Đất | @sec:gyr-earth |
| $J_2$ | $(C - A)/(M_\oplus R_\mathrm{e}^2)$, suy từ trường hấp dẫn | @sec:gyr-earth |
| $i$ | độ nghiêng của quỹ đạo Mặt Trăng so với mặt phẳng hoàng đạo | @sec:gyr-earth |
| $N$ | hướng của cực quỹ đạo Mặt Trăng quanh cực hoàng đạo | @sec:gyr-earth |
| $\nu$ | tốc độ của cực ấy, một vòng trong 18,6 năm | @sec:gyr-earth |
| $\Delta\varepsilon$ | biên độ dao động của độ nghiêng của Trái Đất trong sự gật 18,6 năm | @sec:gyr-earth |
| $\Delta\phi$ | biên độ dao động của góc quay quanh cực hoàng đạo trong sự gật ấy | @sec:gyr-earth |
| $X$, $Y$ | các độ lệch của thiên cực | @sec:gyr-earth |
| $\mathrm{d}X$, $\mathrm{d}Y$ | các độ lệch của cực đo được so với mô hình IAU | @sec:gyr-earth |
| $\Omega_\mathrm{n}$ | hoàng kinh của nút quỹ đạo Mặt Trăng | @sec:gyr-earth |
| $f$ | tốc độ tự quay tính bằng vòng mỗi giây | @sec:gyr-gyroscope-lab |
| $T$ | chu kì của một vòng quanh tháp | @sec:gyr-gyroscope-lab |
| $T_k$ | chu kì của vòng $k$ trên phim | @sec:gyr-gyroscope-lab |
| $s$ | hệ số góc của $\Omega$ theo $1/\omega_3$ | @sec:gyr-gyroscope-lab |
| $\delta$ | độ võng của trục dưới phương nằm ngang | @sec:gyr-gyroscope-lab |
