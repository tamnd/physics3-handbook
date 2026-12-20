---
title: Tóm tắt
source: content/M2-oscillations-and-waves/03-resonance/summary.md
source_hash: "f0ab8ad8"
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
