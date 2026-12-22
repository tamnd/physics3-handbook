---
title: Tóm tắt
source: content/M2-oscillations-and-waves/05-many-oscillators/summary.md
source_hash: "99008496"
translator: agent:e1ch02
reviewed_by: ""
---

- Chuỗi. $N$ vật nặng bằng nhau $m$ nối với nhau bằng $N + 1$ liên kết giống nhau có độ cứng $\kappa$ tuân theo $m\ddot y_j = \kappa(y_{j+1} - 2y_j + y_{j-1})$ (@eq:chn-chain). Mỗi vật chỉ chịu lực của hai vật bên cạnh. Với hai đầu cố định, $y_0 = y_{N+1} = 0$ (@eq:chn-fixed-ends). Các hạt trên một sợi dây có lực căng $F_\mathrm{T}$ và khoảng cách $a$ là một chuỗi với $\kappa = F_\mathrm{T}/a$ cho chuyển động vuông góc với sợi dây (@eq:chn-string-kappa).
- Ma trận. Ma trận độ cứng bằng $\kappa$ nhân với một ma trận có 2 trên đường chéo và $-1$ ở hai bên (@eq:chn-stiffness). Các mode là các vectơ riêng của nó (@eq:chn-eigen). Ma trận này đối xứng, nên có $N$ mode, và chúng trực giao với nhau.
- Các mode sin. Mode $n$ có dạng $u_{nj} = \sin(jn\pi/(N + 1))$ (@eq:chn-sine-shape) và $\omega_n = 2\omega_0\sin(n\pi/(2(N + 1)))$, với $\omega_0 = \sqrt{\kappa/m}$ (@eq:chn-omega-n). Với $N = 5$, các tỉ số $\omega_n/\omega_0$ là 0,518; 1; 1,414; 1,732 và 1,932. Mode $n$ đổi dấu $n - 1$ lần, và trong mode cao nhất hai vật kề nhau dao động ngược pha.
- Số sóng. Mode $n$ có $k = n\pi/L$, với $L = (N + 1)a$ (@eq:chn-k-n), và tần số chỉ phụ thuộc vào $k$: $\omega = 2\omega_0\lvert\sin(ka/2)\rvert$ (@eq:chn-dispersion). Đây là hệ thức tán sắc của chuỗi.
- Sóng dài. Khi $ka \ll 1$, $\omega \approx vk$ với $v = a\sqrt{\kappa/m} = \sqrt{F_\mathrm{T}/\mu}$ (@eq:chn-long-wave), tức là tốc độ của sợi dây của @sec:weq-continuum. Mười đai ốc trên một sợi dây có $f_1 = \qty{6.41}{Hz}$, so với \qty{6.43}{Hz} của sợi dây trơn, nhưng $f_{10} = \qty{44.6}{Hz}$, so với \qty{64.3}{Hz}.
- Tần số cắt. Không mode nào có tần số góc lớn hơn $\omega_\mathrm{max} = 2\sqrt{\kappa/m}$ (@eq:chn-cut-off). Một lực cưỡng bức có tần số cao hơn không tạo ra sóng: biên độ giảm theo thừa số $r$ từ mỗi vật sang vật kế tiếp, với $\omega^2/\omega_0^2 = 2 + r + 1/r$. Với các nguyên tử trong một chất rắn, tần số cắt vào khoảng \qty{2e13}{rad/s} (@ex:chn-lattice).
- Sự chồng phổ. Các số sóng $k$ và $2\pi/a - k$ cho cùng các độ dịch chuyển tại các vật. Một sóng ngắn hơn $2a$ là cùng một chuyển động với một sóng dài hơn, nên chỉ cần $0 < ka \le \pi$.
- Tính trực giao. $\sum_j u_{nj}u_{n'j} = 0$ khi $n \ne n'$, và bằng $(N + 1)/2$ khi $n = n'$ (@eq:chn-orthogonal, @eq:chn-norm).
- Tổng các mode. Mọi chuyển động là $y_j = \sum_n q_n(t)\,u_{nj}$ (@eq:chn-superposition), với $q_n = \frac{2}{N + 1}\sum_j u_{nj}y_j$ (@eq:chn-coefficients). Năng lượng là tổng các năng lượng mode $E_n$, không có số hạng chéo (@eq:chn-mode-energy). Gảy hạt 5 của 20 hạt đặt \qty{52}{\%} năng lượng vào mode 1, và 14 mode giữ \qty{99}{\%}.
- Tính đối xứng. Khi lật chuỗi qua gương, mode $n$ được nhân với $(-1)^{n + 1}$ (@eq:chn-mirror): một cách bắt đầu đối xứng chỉ kích thích các mode lẻ. Một vòng $N$ vật nặng có $k = 2\pi p/(Na)$ (@eq:chn-ring) và hai mode cho hầu hết các tần số. Một chuỗi gồm các vật nặng $m$ và $2m$ có một khe không có mode nào giữa $\omega_0$ và $1.414\,\omega_0$.
- Bài thực hành. Năm hạt \qty{20.6}{g} nằm cách nhau \qty{20}{cm} trên một sợi dây chun, được kẹp ở hai điểm cách nhau \qty{1.20}{m}. Trọng lượng của chúng làm sợi dây võng \qty{7}{cm} và làm lực căng tăng 3 phần trăm (@eq:chn-lab-sag). Trong các số đọc mô phỏng, năm tần số khớp với @eq:chn-omega-n trong phạm vi một độ bất định. Mode 5 thấp hơn đường thẳng của sợi dây trơn 27 phần trăm: hệ thức tán sắc, đo được (@sec:chn-beaded-string).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $y_j$ | độ dịch chuyển của vật $j$ của một chuỗi khỏi vị trí cân bằng | @sec:chn-matrix |
| $\kappa$ | độ cứng của một liên kết của một chuỗi | @sec:chn-matrix |
| $N$ | số vật nặng của một chuỗi | @sec:chn-matrix |
| $a$ | khoảng cách giữa các hạt của một chuỗi | @sec:chn-matrix |
| $\omega_0$ | tần số góc riêng $\sqrt{\kappa/m}$ của một liên kết và một vật | @sec:chn-matrix |
| $\mathbf{u}$ | dạng của một mode chuẩn của một chuỗi | @sec:chn-matrix |
| $u_{nj}$ | độ dịch chuyển của vật $j$ trong dạng của mode $n$ | @sec:chn-sine-modes |
| $\omega_n$ | tần số góc của mode chuẩn $n$ | @sec:chn-sine-modes |
| $k$ | số sóng | @sec:chn-dispersion |
| $L$ | chiều dài của một chuỗi từ đầu cố định này đến đầu cố định kia | @sec:chn-dispersion |
| $v$ | tốc độ sóng của các sóng dài trên một chuỗi | @sec:chn-dispersion |
| $\omega_\mathrm{max}$ | tần số góc cắt của một chuỗi | @sec:chn-dispersion |
| $q_n$ | tọa độ chuẩn của mode $n$ | @sec:chn-superposition |
| $E_n$ | năng lượng của mode $n$ | @sec:chn-superposition |
