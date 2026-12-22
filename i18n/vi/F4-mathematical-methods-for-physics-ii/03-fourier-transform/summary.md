---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/summary.md
source_hash: "144cf8e8"
translator: agent
reviewed_by: ""
---

- Đoàn xung có chu kì $T$ có các vạch tại $\omega_n = 2\pi n/T$, và $Tc_n = \tilde{p}(\omega_n)$ lấy mẫu cùng một hàm của xung. Khi $T$ tăng, các mẫu dồn sát lại, và ở giới hạn chuỗi trở thành biến đổi $\tilde{f}(\omega) = \int f\,e^{-i\omega t}\,\mathrm{d}t$ với nghịch đảo $f = (1/2\pi)\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$. Với $f$ thực, $\tilde{f}(-\omega)$ là liên hợp phức của $\tilde{f}(\omega)$. Sách khác có thể đặt $2\pi$ ở chỗ khác, dùng $\nu$ hoặc dùng dấu ngược lại, nhưng vật lí vẫn như nhau.
- Xung chữ nhật độ dài $\tau$ có biến đổi $\tau\operatorname{sinc}(\omega\tau/2)$. Biến đổi này có các không điểm tại các bội của $1/\tau$ theo tần số, và các thùy bên giảm như $1/\omega$. Thùy thứ nhất bằng $0{,}217$ lần đỉnh, thấp hơn $13{,}3$ đêxiben. Xung \qty{1.0}{V} trong \qty{1.0}{ms} có $\tilde{f}(0) = \qty{1.0e-3}{V s}$.
- Biến đổi của hàm Gauss $e^{-t^2/2\sigma^2}$ cũng là hàm Gauss, $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$. Ta có kết quả này nhờ đưa về bình phương đủ, rồi dời đường đi về trục thực bằng định lí Cauchy. Sự phân rã $e^{-\gamma t}e^{i\omega_0 t}$ bắt đầu từ $t = 0$ có biến đổi $1/(\gamma + i(\omega - \omega_0))$, và phổ năng lượng là hàm Lorentz có nửa bề rộng $\gamma$.
- Trạng thái phân rã với tốc độ $A$ cho vạch có bề rộng toàn phần $A$ theo tần số góc. Vạch D2 của natri, với $A = \qty{6.16e7}{s^{-1}}$, có bề rộng tự nhiên \qty{9.80}{MHz}, hẹp hơn tần số của vạch $5{,}19 \times 10^{7}$ lần.
- Các quy tắc: độ trễ $t_0$ nhân biến đổi với $e^{-i\omega t_0}$, và sóng mang $\cos\omega_0 t$ dời phổ tới $\pm\omega_0$. Xung phát nhanh hơn $a$ lần có phổ rộng hơn $a$ lần, và đạo hàm nhân biến đổi với $i\omega$. Tích chập $f * g$ trở thành tích $\tilde{f}\tilde{g}$. Trung bình trượt trong \qty{20}{ms} loại bỏ điện lưới \qty{50}{Hz} cùng các họa âm của nó.
- Đồng nhất thức Parseval: $\int|f|^2\,\mathrm{d}t = (1/2\pi)\int|\tilde{f}|^2\,\mathrm{d}\omega$, và $|\tilde{f}|^2/2\pi$ là phổ năng lượng. Vạch Lorentz chứa một nửa năng lượng trong phạm vi một nửa bề rộng quanh tâm. Trong phạm vi ba nửa bề rộng, nó chứa $0{,}795$ năng lượng.
- Các bề rộng căn quân phương thỏa mãn $\Delta t\,\Delta\omega \ge 1/2$. Bất đẳng thức này suy ra từ quy tắc đạo hàm, đồng nhất thức Parseval và bất đẳng thức Cauchy-Schwarz. Chỉ hàm Gauss đạt tới cận này. Xung cos² có tích thời gian và băng thông $0{,}513$, xung tam giác $0{,}548$ và hàm mũ hai phía $0{,}707$.
- Với xung Gauss, các bề rộng tại nửa cực đại của cường độ cho $\Delta t_{1/2}\,\Delta\nu_{1/2} = 2\ln 2/\pi = 0{,}441$. Xung \qty{10}{fs} ở \qty{800}{nm} cần dải \qty{44.1}{THz}, rộng \qty{94}{nm}, và chứa chưa tới bốn chu kì sóng mang.
- Ở trường xa, lỗ mở $a(x)$ gửi biên độ $\tilde{a}(k\sin\theta)$ theo hướng $\theta$, khi $L \gg d^2/\lambda$. Khe rộng $d$ có các chỗ tối cách nhau $\lambda L/d$ trên tường. Sợi tóc cho cùng các chỗ tối, cộng thêm vết hẹp của chùm tia ở giữa (Babinet). Các vết cách nhau \qty{20.5}{mm} ở \qty{2.50}{m} với ánh sáng \qty{650}{nm} ứng với sợi tóc \qty{79.3}{\mu m}.
- Hai khe cho hình của một khe nhân với vân $\cos^2(\pi s\sin\theta/\lambda)$, và bậc $s/d$ biến mất khi $s/d$ là số nguyên. Chùm Gauss bán kính $w$ loe theo góc $\lambda/(\pi w)$, bằng \qty{4.1e-4}{rad} với bút laser có $w = \qty{0.5}{mm}$.
- Mẫu lấy theo bước $T_\mathrm{s}$ chỉ biết phổ qua các bản sao cách nhau $2\pi/T_\mathrm{s}$. Tín hiệu không có tần số nào bằng hoặc cao hơn nửa tần số lấy mẫu thì được các mẫu xác định, qua tổng các hàm sinc. Xung Gauss với $\sigma = \qty{1.0}{ms}$ cần tần số lấy mẫu trên \qty{1.673}{kHz} để các bản sao dưới $10^{-6}$ lần đỉnh.
- Biến đổi rời rạc nhân với bước là các mẫu của phép biến đổi tại các tần số cách nhau $1/(NT_\mathrm{s})$. Điều này đòi hỏi tín hiệu nằm gọn trong bản ghi và các bản sao nhỏ. Mẫu tại chỗ nhảy chỉ tính một nửa. Biến đổi nhanh cần cỡ $N\log_2 N$ phép nhân thay vì $N^2$.
- Bài thực hành tìm bề rộng sợi tóc từ độ dốc của vị trí các vết tối theo bậc. Kết quả là \qty{71.8}{\mu m}, với độ bất định chuẩn \qty{1.1}{\mu m}. Khoảng cách giữa các vết tăng tỉ lệ với $L$ trong phạm vi $0{,}5\,\%$, và bước sóng ghi trên nhãn quyết định phần lớn độ bất định.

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
| $a(x)$ | biên độ mà màn để lọt qua tại độ cao $x$ | @sec:ftr-diffraction |
| $L$ | khoảng cách từ màn tới tường | @sec:ftr-diffraction |
| $d$ | bề rộng của khe hoặc sợi tóc | @sec:ftr-diffraction |
| $s$ | khoảng cách giữa tâm hai khe | @sec:ftr-diffraction |
| $w$ | bán kính của chùm Gauss | @sec:ftr-diffraction |
| $T_\mathrm{s}$ | bước giữa các mẫu | @sec:ftr-sampling |
| $\omega_\mathrm{s}$ | tần số góc lấy mẫu $2\pi/T_\mathrm{s}$ | @sec:ftr-sampling |
| $F_k$ | biến đổi rời rạc của $N$ mẫu | @sec:ftr-sampling |
