---
title: Tóm tắt
source: content/M2-oscillations-and-waves/02-damping/summary.md
source_hash: "f3df2b80"
translator: agent
reviewed_by: ""
---

- Mọi dao động tử thật đều mất năng lượng cho các lực chống lại chuyển động của nó: ma sát, lực cản của không khí hay dầu, âm thanh mà nó phát ra. Sự mất năng lượng này là sự tắt dần. Nếu mỗi lần dao động giữ lại cùng một tỉ lệ biên độ của lần trước, biên độ giảm theo hàm mũ, và $\ln A$ theo thời gian là một đường thẳng.
- Lực cản của không khí lên một vật dao động hiếm khi tỉ lệ bậc nhất với tốc độ. Dù vậy lực cản bậc nhất $-b\dot{x}$ vẫn là mô hình chuẩn: nó khớp với bộ giảm chấn dầu, phanh dòng điện Foucault và điện trở, nó giữ cho phương trình tuyến tính, và nó mô tả trung bình qua một chu kì mọi sự mất mát yếu.
- Với lực cản bậc nhất, phương trình chuyển động là $m\ddot{x} + b\dot{x} + kx = 0$, hay $\ddot{x} + \gamma\dot{x} + \omega_0^2x = 0$, với hệ số tắt dần $\gamma = b/m$ và $\omega_0 = \sqrt{k/m}$.
- Thử $x = e^{st}$, ta biến phương trình thành $s^2 + \gamma s + \omega_0^2 = 0$, có các nghiệm $s_\pm = -\gamma/2 \pm \sqrt{\gamma^2/4 - \omega_0^2}$.
- Với $\gamma < 2\omega_0$ (tắt dần yếu), các nghiệm là số phức, và $x = Ae^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi)$ với $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2/4}$. Các đường cong $\pm Ae^{-\gamma t/2}$ là đường bao. Các nghiệm nằm trên đường tròn $|s| = \omega_0$.
- Sự tắt dần chỉ thay đổi chu kì ở bậc hai, $\omega_\mathrm{d}/\omega_0 \approx 1 - \gamma^2/8\omega_0^2$. Một dao động tử mất gần một nửa biên độ trong mỗi chu kì có chu kì chỉ dài hơn 0,5 %.
- Với $\gamma > 2\omega_0$ (tắt dần mạnh), cả hai nghiệm đều thực và âm, và chuyển động trở về từ từ không dao động, với tốc độ chậm $\omega_0^2/\gamma$ khi $\gamma \gg \omega_0$. Tắt dần càng mạnh thì sự trở về càng chậm.
- Khi tắt dần tới hạn, $\gamma = 2\omega_0$ hay $b = b_\mathrm{c} = 2\sqrt{km}$, chuyển động là $x = (C + Dt)e^{-\omega_0t}$. Đó là sự trở về trạng thái nghỉ nhanh nhất không có vọt lố: $\omega_0t_\mathrm{s} = 5{,}83$ với một dải 2 %. Tắt dần ít hơn một chút, $\gamma \approx 1{,}56\,\omega_0$, ổn định trong $3{,}6/\omega_0$ với một lần vọt lố lớn bằng dải.
- Bộ đóng cửa và đồng hồ đo được chỉnh gần tắt dần tới hạn. Ô tô con dùng khoảng 0,3 độ tắt dần tới hạn, cho êm ái, và ổn định sau khoảng một lần nảy.
- Năng lượng giảm với tốc độ $\mathrm{d}E/\mathrm{d}t = -b\dot{x}^2$, và trung bình $E \approx E_0e^{-\gamma t}$, với thời gian tắt dần $\tau = 1/\gamma$.
- Hệ số phẩm chất là $Q = \omega_0/\gamma = \omega_0\tau$. Trong $Q$ chu kì, biên độ giảm còn $e^{-\pi} = 4{,}3\,\%$. Khi tắt dần yếu, $Q \approx 2\pi E/\Delta E$, trong đó $\Delta E$ là năng lượng mất đi trong một chu kì, với sai số tương đối khoảng $\pi/Q$.
- Giảm lượng lôga là $\Lambda = \ln(x_n/x_{n+1}) = \gamma T_\mathrm{d}/2 \approx \pi/Q$. Một phép khớp đường thẳng $\ln x_n$ theo $n$ cho nó từ cả một bản ghi.
- $Q$ trải từ 0,5 với một bộ đóng cửa và 1,7 với một chiếc ô tô tới $10^4$ với một âm thoa thạch anh trong chân không. Nó đạt $2 \times 10^9$ với các sợi treo gương của LIGO và $5 \times 10^9$ với một hốc cộng hưởng siêu dẫn. Nó thuộc về cả dao động tử, không chỉ thuộc về vật liệu của nó.
- Ma sát khô có độ lớn không đổi $F_\mathrm{f}$ lấy đi cùng một lượng, $2F_\mathrm{f}/k$, ở mỗi điểm quay lui. Đường bao là một đường thẳng, chu kì không đổi, và chuyển động dừng lại trong vùng chết $|x| \le x_\mathrm{f} = F_\mathrm{f}/k$ sau một số hữu hạn lần dao động.
- Lực cản bậc hai $-B\dot{x}|\dot{x}|$ lấy đi $\tfrac83 B\omega_0^2A^3$ trong một chu kì. Khi đó $\mathrm{d}A/\mathrm{d}t = -\kappa A^2$ với $\kappa = 4B\omega_0/3\pi m$, và $1/A = 1/A_0 + \kappa t$: mỗi lần biên độ giảm một nửa mất thời gian gấp đôi lần trước.
- Năng lượng mất trong một chu kì tăng theo $A^p$ thì $Q \propto A^{2-p}$. Chỉ lực cản bậc nhất cho một $Q$ không phụ thuộc biên độ. Đồ thị nào trong ba đồ thị $A$, $\ln A$ và $1/A$ theo thời gian là đường thẳng thì cho biết đó là lực nào: ma sát khô, lực cản bậc nhất hay lực cản bậc hai.
- Trong bài thực hành, các số đọc mô phỏng của một chai cát treo trên một sợi dây cho $Q \approx 620$ trong không khí, với một phần bậc hai nhỏ mà các phần dư làm lộ ra. Trong nước $1/A$ là đường thẳng, và hệ số góc cho $C_\mathrm{D} \approx 1{,}3$. Chu kì trong nước gấp 1,8 lần chu kì trong không khí, do lực đẩy Archimedes và khối lượng kèm theo của nước.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\gamma$ | hệ số tắt dần | @sec:dmp-equation |
| $\omega_\mathrm{d}$ | tần số góc của một dao động tử tắt dần | @sec:dmp-equation |
| $T_\mathrm{d}$ | chu kì của một dao động tử tắt dần | @sec:dmp-equation |
| $b_\mathrm{c}$ | hệ số cản khi tắt dần tới hạn | @sec:dmp-regimes |
| $\tau$ | thời gian tắt dần của năng lượng của một dao động tử | @sec:dmp-energy-q |
| $Q$ | hệ số phẩm chất của một dao động tử | @sec:dmp-energy-q |
| $\Lambda$ | giảm lượng lôga | @sec:dmp-energy-q |
| $x_\mathrm{f}$ | nửa bề rộng của vùng chết của ma sát khô, $F_\mathrm{f}/k$ | @sec:dmp-friction-laws |
| $\kappa$ | hằng số của đường bao khi có lực cản bậc hai | @sec:dmp-friction-laws |
| $m_\mathrm{a}$ | khối lượng kèm theo của một vật trong chất lưu | @sec:dmp-decay-lab |
