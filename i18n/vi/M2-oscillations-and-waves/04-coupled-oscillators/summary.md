---
title: Tóm tắt
source: content/M2-oscillations-and-waves/04-coupled-oscillators/summary.md
source_hash: "5a22643f"
translator: agent:e1ch02
reviewed_by: ""
---

- Các phương trình liên kết. Hai vật khối lượng $m$ với các lò xo ngoài $k$ và một lò xo liên kết $k_\mathrm{c}$ tuân theo $m\ddot x_1 = -kx_1 + k_\mathrm{c}(x_2 - x_1)$ và $m\ddot x_2 = -kx_2 - k_\mathrm{c}(x_2 - x_1)$ (@eq:cpl-equations). Chỉ hiệu $x_2 - x_1$ có mặt trong lực liên kết. Hai con lắc dao động nhỏ tuân theo cùng các phương trình đó với $k = mg/L$.
- Mode chuẩn. Trong một mode chuẩn, mọi phần của hệ dao động với cùng một tần số, cùng pha hoặc ngược pha (@def:cpl-normal-mode). Hai vật giống nhau có mode 1, $x_1 = x_2$, với $\omega_1 = \sqrt{k/m}$, và mode 2, $x_1 = -x_2$, với $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m}$ (@eq:cpl-mode-1, @eq:cpl-mode-2). Với vật \qty{0.5}{kg} trên các lò xo 50, 10 và \qty{50}{N/m}, hai tần số này là \qty{10.0}{rad/s} và \qty{11.8}{rad/s}.
- Tọa độ chuẩn. $q_1 = x_1 + x_2$ và $q_2 = x_1 - x_2$ tuân theo hai phương trình dao động tử riêng rẽ (@eq:cpl-normal-equations). Mọi chuyển động là tổng của hai mode, $x_1 = \frac12(q_1 + q_2)$ và $x_2 = \frac12(q_1 - q_2)$ (@eq:cpl-general). Trong mặt phẳng của $x_1$ và $x_2$, các trục của hai mode là hai đường chéo.
- Năng lượng của các mode. Năng lượng là tổng năng lượng của hai mode, không có số hạng chéo (@eq:cpl-mode-energy). Mỗi mode giữ nguyên năng lượng của nó. Năng lượng chuyển giữa hai vật, không chuyển giữa hai mode.
- Bài toán trị riêng. Viết bằng ma trận, $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ (@eq:cpl-matrix), với một ma trận độ cứng $\mathsf{K}$ đối xứng (@def:cpl-stiffness-matrix). Một mode $\mathbf{a}\cos(\omega t - \varphi)$ cần $(\mathsf{K} - \omega^2\mathsf{M})\mathbf{a} = \mathbf{0}$, nên $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ (@eq:cpl-det). Khi các khối lượng bằng nhau, dạng của các mode là các vectơ riêng của $\mathsf{K}$.
- Khối lượng khác nhau. Hai vật 1 và \qty{2}{kg} trên ba lò xo \qty{100}{N/m} có $\omega = \qty{7.96}{rad/s}$ và \qty{15.4}{rad/s}, với các dạng $(1, 1.37)$ và $(1, -0.37)$. Các mode có tần số khác nhau trực giao với trọng số là các khối lượng, $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$, và nhờ đó ta tìm được biên độ của mỗi mode từ trạng thái ban đầu (@eq:cpl-coefficients).
- Phách. Cho một vật bắt đầu dao động, khi đó $x_1 = A\cos\frac12(\omega_2 - \omega_1)t\,\cos\bar\omega t$, $x_2 = A\sin\frac12(\omega_2 - \omega_1)t\,\sin\bar\omega t$ (@eq:cpl-beats). Chuyển động truyền từ dao động tử này sang dao động tử kia và trở lại một lần trong chu kì phách $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1)$ (@eq:cpl-beat-period). Khi liên kết yếu, $T_\mathrm{b} \approx T_0/\varepsilon$ (@eq:cpl-weak): hai con lắc dài \qty{1}{m} với liên kết một phần trăm trao đổi chuyển động trong khoảng \qty{200}{s}.
- Sự truyền năng lượng. Khi liên kết yếu, $E_1 \approx E\cos^2\frac12(\omega_2 - \omega_1)t$ và $E_2 \approx E\sin^2\frac12(\omega_2 - \omega_1)t$ (@eq:cpl-beat-energy). Liên kết tác dụng lên dao động tử lúc đầu đứng yên một lực cưỡng bức có đúng tần số của nó, sớm pha một phần tư chu kì so với chuyển động của nó.
- Phách trong âm thanh. Hai âm có tần số $f_1$ và $f_2$ nghe như một âm có độ to tăng giảm $|f_2 - f_1|$ lần mỗi giây. Người chơi nhạc lên dây cho đến khi hết phách.
- Phân tử và con lắc. Trong mô hình, $\mathrm{CO_2}$ có các mode co giãn với $\omega_\mathrm{a}/\omega_\mathrm{s} = \sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = 1.92$, còn phổ cho 1,76. Con lắc kép với góc nhỏ có $\omega = 0.765\,\omega_0$ và $1.848\,\omega_0$ (@eq:cpl-double-pendulum).
- Tránh giao cắt. Chỉnh dần tần số của một dao động tử cho đi qua tần số của dao động tử kia, hai tần số chuẩn đến gần nhau nhưng không bao giờ cắt nhau; khe hở nhỏ nhất do liên kết quyết định (@eq:cpl-avoided). Một liên kết yếu chỉ chuyển được nhiều năng lượng giữa các dao động tử có tần số gần nhau.
- Bài thực hành. Hai chai treo trên các sợi chỉ dài $L$ từ hai nút buộc trên một sợi dây, cách nhau $d$ và chùng xuống $h$. Sợi dây làm mode 1 thành một con lắc dài $L + h$ và mode 2 thành một con lắc dài $L + hd/D$ (@eq:cpl-lab-modes). Dời các nút buộc ra xa nhau làm liên kết yếu đi. Trong các số đọc mô phỏng, chu kì phách tăng từ \qty{20}{s} tới \qty{78}{s}, và phách đo một liên kết yếu tốt hơn hai mode thuần túy.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_1$, $x_2$ | độ dịch chuyển của hai dao động tử khỏi vị trí cân bằng | @sec:cpl-equations |
| $k_\mathrm{c}$ | độ cứng của lò xo liên kết | @sec:cpl-equations |
| $q_1$, $q_2$ | các tọa độ chuẩn | @sec:cpl-normal-modes |
| $\omega_1$, $\omega_2$ | tần số góc của hai mode chuẩn | @sec:cpl-normal-modes |
| $E_{q_1}$, $E_{q_2}$ | năng lượng của hai mode chuẩn | @sec:cpl-normal-modes |
| $\mathsf{K}$ | ma trận độ cứng | @sec:cpl-eigenvalues |
| $\mathsf{M}$ | ma trận khối lượng | @sec:cpl-eigenvalues |
| $\mathbf{a}$ | dạng của một mode chuẩn | @sec:cpl-eigenvalues |
| $\bar\omega$ | tần số góc trung bình của hai mode | @sec:cpl-beats |
| $T_\mathrm{b}$ | chu kì phách | @sec:cpl-beats |
| $f_\mathrm{b}$ | tần số phách | @sec:cpl-beats |
| $\varepsilon$ | tỉ số liên kết $k_\mathrm{c}/k$ | @sec:cpl-beats |
| $E_1$, $E_2$ | năng lượng của hai dao động tử | @sec:cpl-beats |
| $\Omega_\mathrm{a}$, $\Omega_\mathrm{b}$ | tần số góc của mỗi dao động tử khi giữ dao động tử kia đứng yên | @sec:cpl-examples |
| $\Omega_\mathrm{c}$ | tần số liên kết, $\Omega_\mathrm{c}^2 = k_\mathrm{c}/m$ | @sec:cpl-examples |
