---
title: Tóm tắt
source: content/M2-oscillations-and-waves/03-resonance/summary.md
source_hash: "efbfddbb"
translator: agent
reviewed_by: ""
---

- Một dao động tử cưỡng bức tuân theo $m\ddot{x} + b\dot{x} + kx = F_0\cos\omega t$, hay $\ddot{x} + \gamma\dot{x} + \omega_0^2x = (F_0/m)\cos\omega t$. Phương trình là tuyến tính, nên mọi nghiệm đều là một nghiệm riêng cộng với một chuyển động tự do của Chương 2.
- Với lực phức $F_0e^{i\omega t}$, nghiệm thử $\tilde{x}e^{i\omega t}$ cho biên độ phức $\tilde{x} = (F_0/m)/(\omega_0^2 - \omega^2 + i\gamma\omega) = Ae^{-i\delta}$. Trạng thái ổn định là $x = A\cos(\omega t - \delta)$, với tần số của lực cưỡng bức.
- Phần tự do của chuyển động, quá trình quá độ, tắt dần theo $e^{-\gamma t/2}$. Phần còn lại, trạng thái ổn định, không phụ thuộc vào lúc bắt đầu.
- Theo đơn vị độ giãn tĩnh $F_0/k$ và đơn vị $\omega_0$, $A/(F_0/k) = 1/\sqrt{(1 - u^2)^2 + u^2/Q^2}$ và $\tan\delta = (u/Q)/(1 - u^2)$, với $u = \omega/\omega_0$. Chỉ có $u$ và $Q$ xuất hiện.
- Các số hạng lò xo, lực cản và quán tính của phương trình, vẽ trong mặt phẳng phức, khép kín một tam giác với lực. Độ trễ $\delta$ là góc của lực so với $\tilde{x}$.
- Ở xa phía dưới cộng hưởng, lò xo cân bằng với lực cưỡng bức: $A \approx F_0/k$ và $\delta \approx 0$. Tại $\omega_0$, lò xo và quán tính triệt tiêu nhau, và riêng lực cản cân bằng với lực cưỡng bức: $A = Q\,F_0/k$ và $\delta = 90^\circ$. Ở xa phía trên cộng hưởng, quán tính cân bằng với lực cưỡng bức: $A \approx F_0/m\omega^2$ và $\delta \approx 180^\circ$.
- Biên độ đạt đỉnh ở $\omega_0\sqrt{1 - 1/2Q^2}$ với độ cao $Q/\sqrt{1 - 1/4Q^2}$ lần $F_0/k$, và không có đỉnh khi $Q \le 1/\sqrt{2}$. Biên độ vận tốc và công suất đạt đỉnh đúng tại $\omega_0$.
- Công suất trung bình mà lực cưỡng bức truyền cho vật là $\langle P\rangle = \tfrac12F_0\omega A\sin\delta = \tfrac12b\omega^2A^2$, bằng công suất mà lực cản lấy đi. Đỉnh của nó là $F_0^2/2b$, tại $\omega_0$.
- Công suất bằng một nửa giá trị đỉnh tại $\omega_\pm = \sqrt{\omega_0^2 + \gamma^2/4} \pm \gamma/2$, nơi độ trễ là $45^\circ$ và $135^\circ$. Độ rộng cộng hưởng đúng bằng $\Delta\omega = \gamma = \omega_0/Q$, nên $Q = f_0/\Delta f$ cho một cách thứ hai để đo $Q$.
- Gần một đỉnh nhọn, đường cong công suất là đường Lorentz $(\gamma/2)^2/((\omega - \omega_0)^2 + (\gamma/2)^2)$.
- Một âm thoa đồng hồ thạch anh ở $\qty{32768}{Hz}$ có độ rộng khoảng $\qty{1.2}{Hz}$ trong chân không, $Q \approx 2{,}7\times10^4$, và khoảng $\qty{4.3}{Hz}$ trong không khí.
- Khi được bật lên tại cộng hưởng từ trạng thái nghỉ, chuyển động lớn dần bên trong đường bao $Q(F_0/k)(1 - e^{-\gamma t/2})$ và đạt 63 % biên độ ổn định tại $t = 2Q/\omega_0$. Ngoài cộng hưởng, quá trình quá độ tạo phách với trạng thái ổn định ở tần số $|\omega - \omega_\mathrm{d}|$ trước khi tắt đi.
- Một cộng hưởng nhọn là một cộng hưởng chậm: độ rộng nhân với thời gian tắt dần của năng lượng là $\Delta\omega\,\tau = 1$. Một chiếc li rượu có $Q = 1000$ ở $\qty{800}{Hz}$ có độ rộng $\qty{0.8}{Hz}$ và cần khoảng $\qty{0.4}{s}$ để đáp ứng.
- Một máy đo địa chấn là một dao động tử cưỡng bức trong một cái vỏ trên mặt đất đang chuyển động: $Z/X_\mathrm{g} = u^2/\sqrt{(1 - u^2)^2 + u^2/Q^2}$. Xa phía trên cộng hưởng, nó ghi lại độ dời của mặt đất, xa phía dưới thì ghi gia tốc. Tắt dần tới $Q \approx 0{,}7$ giữ cho cả hai phía phẳng.
- Gần cộng hưởng, độ trễ là $\delta \approx \pi/2 + 2Q(u - 1)$. Một đồng hồ thạch anh có $Q = 2{,}7\times10^4$ biến một sai số pha $\qty{0.01}{rad}$ thành một sai số tần số chỉ $1{,}85\times10^{-7}$.
- Một cỗ máy trên các giá đỡ mềm truyền tới sàn phần $T = \sqrt{1 + u^2/Q^2}/\sqrt{(1 - u^2)^2 + u^2/Q^2}$ của lực của nó. Các giá đỡ chỉ cách li khi $u > \sqrt2$, nên $f_0$ phải thấp hơn nhiều so với tần số chạy.
- Một bộ giảm chấn khối lượng điều hưởng có tỉ số khối lượng $r$ và không có bộ giảm chấn nhớt tách cộng hưởng thành hai đỉnh ở $u^2 = 1 + r/2 \pm \sqrt{r + r^2/4}$. Với cách điều hưởng và sự tắt dần của Den Hartog, cả hai đỉnh đều thấp: với $r = 0{,}02$ và $Q = 50$, chuyển động lớn nhất giảm đi gần 6 lần.
- Người đi bộ trên một mặt cầu đang đung đưa đẩy cùng pha với vận tốc của nó và làm hệ số tắt dần giảm xuống $\gamma_\mathrm{eff} = \gamma - Nb_\mathrm{w}/2M$. Khi có hơn $N_\mathrm{L} = 2M\gamma/b_\mathrm{w}$ người đi bộ, sự đung đưa tự lớn lên. Với nhịp phía bắc của cầu Thiên niên kỉ, $N_\mathrm{L} = 68$.
- Cầu Tacoma Narrows hỏng vì sự rung lắc khí đàn hồi, không phải vì cộng hưởng: gió ổn định cho chuyển động xoắn một sự tắt dần âm, và cây cầu quyết định tần số.
- Tiếng ngân của một chiếc li cho $Q = \pi f_0/|s|$ từ hệ số góc $s = -\gamma/2$ của $\ln a$ theo $t$, và lần quét cho $Q = f_0/\Delta f$. Các số đọc mô phỏng của bài thực hành, tạo ra với $Q = 900$, cho $905 \pm 5$ và $905 \pm 13$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F_0$ | biên độ của lực cưỡng bức | @sec:rsn-driven |
| $\omega$ | tần số góc của lực cưỡng bức | @sec:rsn-driven |
| $\tilde{x}$ | biên độ phức của trạng thái ổn định | @sec:rsn-driven |
| $\delta$ | độ trễ pha của chuyển động so với lực cưỡng bức | @sec:rsn-driven |
| $u$ | tần số cưỡng bức theo đơn vị $\omega_0$ | @sec:rsn-driven |
| $\langle P\rangle$ | công suất trung bình mà lực cưỡng bức truyền cho vật | @sec:rsn-power |
| $P_\mathrm{max}$ | công suất trung bình tại $\omega_0$ | @sec:rsn-power |
| $\omega_\pm$ | các điểm nửa công suất | @sec:rsn-power |
| $\Delta\omega$ | độ rộng toàn phần của một cộng hưởng ở nửa công suất | @sec:rsn-power |
| $X_\mathrm{g}$ | biên độ chuyển động của mặt đất | @sec:rsn-applications |
| $Z$ | biên độ của vật nặng trong máy đo địa chấn so với vỏ | @sec:rsn-applications |
| $T$ | hệ số truyền của một giá đỡ | @sec:rsn-applications |
| $M$, $K$ | khối lượng mode và độ cứng của một công trình | @sec:rsn-applications |
| $m_\mathrm{d}$, $k_\mathrm{d}$, $b_\mathrm{d}$ | vật nặng, lò xo và bộ giảm chấn của một bộ giảm chấn khối lượng điều hưởng | @sec:rsn-applications |
| $r$ | tỉ số khối lượng $m_\mathrm{d}/M$ | @sec:rsn-applications |
| $b_\mathrm{w}$ | hệ số cản ngang của một người đi bộ, mang dấu ngược | @sec:rsn-applications |
| $\gamma_\mathrm{eff}$ | hệ số tắt dần của một mode khi có người đi bộ trên đó | @sec:rsn-applications |
| $N_\mathrm{L}$ | số người đi bộ mà ở đó sự đung đưa tự bắt đầu | @sec:rsn-applications |
