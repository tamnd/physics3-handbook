---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/summary.md
source_hash: "2a6b5a9e"
translator: agent
reviewed_by: ""
---

- Một đoàn xung có chu kì $T$ có các vạch tại $\omega_n = 2\pi n/T$, và $Tc_n = \tilde{p}(\omega_n)$ lấy mẫu một hàm duy nhất của xung. Khi $T$ tăng các mẫu dồn sát lại, và ở giới hạn chuỗi trở thành biến đổi $\tilde{f}(\omega) = \int f\,e^{-i\omega t}\,\mathrm{d}t$ với nghịch đảo $f = (1/2\pi)\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$. Với một $f$ thực, $\tilde{f}(-\omega)$ là liên hợp phức của $\tilde{f}(\omega)$. Các sách khác đặt $2\pi$ ở chỗ khác hoặc dùng $\nu$ hoặc dấu ngược lại; vật lí vẫn như nhau.
- Xung chữ nhật độ dài $\tau$ có biến đổi $\tau\operatorname{sinc}(\omega\tau/2)$, với các không điểm tại các bội của $1/\tau$ theo tần số và các thùy bên giảm như $1/\omega$; thùy thứ nhất bằng $0{,}217$ của đỉnh, thấp hơn $13{,}3$ đêxiben. Một xung \qty{1.0}{V} trong \qty{1.0}{ms} có $\tilde{f}(0) = \qty{1.0e-3}{V s}$.
- Hàm Gauss $e^{-t^2/2\sigma^2}$ có biến đổi Gauss $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$; đưa về bình phương đủ và dời đường đi trở lại trục thực bằng định lí Cauchy cho kết quả đó. Một sự phân rã $e^{-\gamma t}e^{i\omega_0 t}$ từ $t = 0$ có biến đổi $1/(\gamma + i(\omega - \omega_0))$, và phổ năng lượng của nó là hàm Lorentz có nửa bề rộng $\gamma$.
- Một trạng thái phân rã với tốc độ $A$ có một vạch với bề rộng toàn phần $A$ theo tần số góc. Vạch D2 của natri, với $A = \qty{6.16e7}{s^{-1}}$, có bề rộng tự nhiên \qty{9.80}{MHz}, hẹp hơn tần số của nó $5{,}19 \times 10^{7}$ lần.
- Các quy tắc: một độ trễ $t_0$ nhân biến đổi với $e^{-i\omega t_0}$, một sóng mang $\cos\omega_0 t$ dời phổ tới $\pm\omega_0$, một xung được phát nhanh hơn $a$ lần có phổ rộng hơn $a$ lần, một đạo hàm nhân với $i\omega$, và một tích chập $f * g$ trở thành tích $\tilde{f}\tilde{g}$. Một trung bình trượt trong \qty{20}{ms} loại bỏ điện lưới \qty{50}{Hz} và các họa âm của nó.
- Đồng nhất thức Parseval: $\int|f|^2\,\mathrm{d}t = (1/2\pi)\int|\tilde{f}|^2\,\mathrm{d}\omega$, và $|\tilde{f}|^2/2\pi$ là phổ năng lượng. Một vạch Lorentz chứa một nửa năng lượng của nó trong phạm vi một nửa bề rộng quanh tâm và $0{,}795$ trong phạm vi ba nửa bề rộng.
- Các bề rộng căn quân phương thỏa mãn $\Delta t\,\Delta\omega \ge 1/2$, suy ra từ quy tắc đạo hàm, đồng nhất thức Parseval và bất đẳng thức Cauchy-Schwarz, và chỉ hàm Gauss đạt tới cận này. Xung cos² có tích thời gian và băng thông $0{,}513$, xung tam giác $0{,}548$ và hàm mũ hai phía $0{,}707$.
- Với một xung Gauss, các bề rộng tại nửa cực đại của cường độ cho $\Delta t_{1/2}\,\Delta\nu_{1/2} = 2\ln 2/\pi = 0{,}441$. Một xung \qty{10}{fs} ở \qty{800}{nm} cần một dải \qty{44.1}{THz}, rộng \qty{94}{nm}, và chứa ít hơn bốn chu kì của sóng mang của nó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tilde{f}$ | biến đổi Fourier của $f$ | @sec:ftr-series-to-transform |
| $T$ | chu kì của một đoàn xung | @sec:ftr-series-to-transform |
| $c_n$ | hệ số của vạch tại $\omega_n$ | @sec:ftr-series-to-transform |
| $\omega_n$ | tần số góc $2\pi n/T$ của một vạch | @sec:ftr-series-to-transform |
| $\tau$ | độ dài của một xung chữ nhật | @sec:ftr-pulses |
| $\operatorname{sinc}$ | hàm $\sin x/x$ | @sec:ftr-pulses |
| $\sigma$ | bề rộng của một xung Gauss $e^{-t^2/2\sigma^2}$ | @sec:ftr-pulses |
| $\gamma$ | tốc độ tắt dần của biên độ | @sec:ftr-pulses |
| $A$ | tốc độ phân rã của độ cư trú của một trạng thái | @sec:ftr-pulses |
| $t_0$ | một độ trễ | @sec:ftr-rules |
| $f * g$ | tích chập của $f$ và $g$ | @sec:ftr-rules |
| $\Delta t$ | thời lượng căn quân phương của một xung | @sec:ftr-widths |
| $\Delta\omega$ | băng thông căn quân phương của một xung | @sec:ftr-widths |
| $\Delta\nu_{1/2}$ | bề rộng toàn phần tại nửa cực đại của một phổ | @sec:ftr-widths |
