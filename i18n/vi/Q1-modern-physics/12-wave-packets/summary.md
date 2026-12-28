---
title: Tóm tắt
source: content/Q1-modern-physics/12-wave-packets/summary.md
source_hash: "f41c39fb"
translator: agent
reviewed_by: ""
---

- Dựng một bó sóng từ các sóng. Với $p = \hbar k$ và $E = \hbar\omega$ (@eq:wpk-hbar), một sóng phẳng có một động lượng duy nhất và trải khắp không gian. Hai sóng cách nhau $\delta k$ tạo ra các phách dài $2\pi/\delta k$ (@eq:wpk-two-waves). Một bó sóng duy nhất cần một dải số sóng liên tục, tức là tích phân Fourier @eq:wpk-fourier, và khi đó $|\phi(k)|^2$ là phân bố của động lượng (@eq:wpk-parseval). Bó sóng Gauss độ rộng $\sigma$ có biến đổi Fourier là một hàm Gauss độ rộng $1/(2\sigma)$, tâm tại $k_0$ (@thm:wpk-gaussian). Bó sóng chuyển động với vận tốc nhóm $\mathrm{d}\omega/\mathrm{d}k$ (@eq:wpk-group). Với hạt tự do, $\omega = \hbar k^2/2m$ cho $v_\mathrm{g} = v$ và $v_\mathrm{p} = v/2$ (@eq:wpk-free). Vận tốc pha phụ thuộc vào mốc của năng lượng và không đo được. Một electron $\qty{100}{eV}$ có $v = \qty{5.93e6}{m/s}$ và $k_0 = \qty{5.12e10}{m^{-1}}$ (@ex:wpk-electron-100).
- Độ rộng trong không gian và độ rộng theo số sóng. Các độ rộng $\Delta x$ và $\Delta k$ là độ lệch chuẩn của $|\psi|^2$ và $|\phi|^2$ (@eq:wpk-width-x, @eq:wpk-width-k). Chúng mô tả sự phân tán của các kết quả đo trên nhiều hạt ở cùng một trạng thái. Với hàm Gauss, $\Delta x\,\Delta k = 1/2$ ở mọi độ rộng (@eq:wpk-gauss-widths). Một bó sóng rộng $\qty{1}{nm}$ có $\Delta k = \qty{5.0e8}{m^{-1}}$, bằng 1 phần trăm $k_0$ ở $\qty{100}{eV}$ (@ex:wpk-dk-1nm). Mọi bó sóng đều thoả mãn $\Delta x\,\Delta k \geq 1/2$, dấu bằng chỉ xảy ra với hàm Gauss (@thm:wpk-width-bound). Bó sóng tam giác cho 0,548, còn bó sóng vuông không có $\Delta k$ hữu hạn. Theo thời gian, cùng định lí ấy là $\sigma_t\sigma_f \geq 1/(4\pi)$, nên một tiếng bíp 2 ms có dải tần rộng ít nhất $\qty{39.8}{Hz}$.
- Hệ thức Heisenberg. Với $\Delta p_x = \hbar\,\Delta k$, độ lệch chuẩn của vị trí và động lượng trong cùng một trạng thái thoả mãn $\Delta x\,\Delta p_x \geq \hbar/2$ theo cùng một trục (@thm:wpk-heisenberg). Kennard chứng minh dạng này vào năm 1927. Các độ rộng là độ trải của một trạng thái trên nhiều bản sao, không phải sai số của dụng cụ. Một electron với $\Delta x = \qty{0.1}{nm}$ có độ trải tốc độ ít nhất $\qty{5.8e5}{m/s}$ và động năng ít nhất $\qty{0.95}{eV}$ (@ex:wpk-atom-electron). Kính hiển vi Heisenberg cho $\Delta x\,\Delta p_x \approx h$ từ cú hích của một photon (@eq:wpk-microscope), đó là hình ảnh của một lần đo chứ không phải của trạng thái. Một khe rộng $a$ làm động lượng trải ra cỡ $p_y \approx h/a$ (@eq:wpk-slit). Ánh sáng $\qty{650}{nm}$ qua khe $\qty{0.10}{mm}$ cho hai chỗ tối đầu tiên cách nhau $\qty{26}{mm}$ trên tường cách xa $\qty{2.0}{m}$ (@ex:wpk-laser-slit).
- Sự nhoè của một bó sóng tự do. Những phần có $k$ lớn hơn của một bó sóng tự do chạy lên trước, nên độ rộng tăng theo $\sigma_0\sqrt{1 + (t/\tau)^2}$ với $\tau = 2m\sigma_0^2/\hbar$, trong khi $\Delta p_x$ không đổi (@thm:wpk-spreading). Ở thời điểm muộn, $\sigma \approx (\Delta p_x/m)\,t$ (@eq:wpk-late). Thời gian để rộng gấp đôi là $\sqrt{3}\,\tau$ (@eq:wpk-doubling). Nó bằng $\qty{3.0e-16}{s}$ với một electron có $\sigma_0 = \qty{0.1}{nm}$, và khoảng một năm với một hạt bụi $\qty{1e-15}{kg}$ có $\sigma_0 = \qty{1}{\micro m}$ (@ex:wpk-doubling). Va chạm với không khí và chuyển động nhiệt che lấp sự nhoè của hạt bụi. Ánh sáng trong chân không có $\omega = ck$ và không nhoè.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hbar$ | hằng số Planck rút gọn, $h/2\pi$ | @sec:wpk-packets |
| $k$ | số sóng | @sec:wpk-packets |
| $\omega$ | tần số góc | @sec:wpk-packets |
| $p$, $E$ | động lượng và năng lượng của hạt | @sec:wpk-packets |
| $\delta k$ | hiệu của hai số sóng; khoảng cách giữa các số sóng | @sec:wpk-packets |
| $\bar{k}$ | trung bình của hai số sóng | @sec:wpk-packets |
| $\psi$ | biên độ của bó sóng theo vị trí | @sec:wpk-packets |
| $\phi$ | biên độ của sóng phẳng có số sóng $k$ | @sec:wpk-packets |
| $k_0$ | số sóng trung bình của bó sóng | @sec:wpk-packets |
| $\sigma$ | độ lệch chuẩn của $\lvert\psi\rvert^2$ với bó sóng Gauss | @sec:wpk-packets |
| $\omega_0$ | tần số góc tại $k_0$ | @sec:wpk-packets |
| $v_\mathrm{g}$, $v_\mathrm{p}$ | vận tốc nhóm và vận tốc pha | @sec:wpk-packets |
| $m$ | khối lượng của hạt | @sec:wpk-packets |
| $v$ | tốc độ của hạt | @sec:wpk-packets |
| $C$ | hằng số cộng thêm vào năng lượng; trong phần bài tập là hằng số chuẩn hoá | @sec:wpk-packets |
| $\langle x\rangle$, $\langle k\rangle$ | vị trí trung bình và số sóng trung bình | @sec:wpk-widths |
| $\Delta x$, $\Delta k$ | độ lệch chuẩn của vị trí và của số sóng | @sec:wpk-widths |
| $\beta$ | số thực trong chứng minh hệ thức giữa các độ rộng | @sec:wpk-widths |
| $b$ | nửa bề rộng của bó sóng tam giác hoặc bó sóng vuông | @sec:wpk-widths |
| $\sigma_t$, $\sigma_f$ | độ lệch chuẩn của một tín hiệu theo thời gian và theo tần số | @sec:wpk-widths |
| $\Delta p_x$ | độ lệch chuẩn của động lượng theo trục $x$ | @sec:wpk-heisenberg |
| $\lambda$ | bước sóng | @sec:wpk-heisenberg |
| $\alpha$ | nửa góc mở của thấu kính kính hiển vi | @sec:wpk-heisenberg |
| $a$ | độ rộng của khe | @sec:wpk-heisenberg |
| $\theta_1$ | góc của các chỗ tối đầu tiên sau khe | @sec:wpk-heisenberg |
| $p_y$ | động lượng theo bề rộng của khe | @sec:wpk-heisenberg |
| $\sigma_0$, $\sigma(t)$ | độ rộng của bó sóng Gauss tự do lúc đầu và tại thời điểm $t$ | @sec:wpk-spreading |
| $\tau$ | thang thời gian của sự nhoè, $2m\sigma_0^2/\hbar$ | @sec:wpk-spreading |
| $t_2$ | thời gian để độ rộng tăng gấp đôi | @sec:wpk-spreading |
| $k_\mathrm{B}$, $T$ | hằng số Boltzmann và nhiệt độ; trong phần bài tập, $T$ còn là thời gian bay | @sec:wpk-spreading |
