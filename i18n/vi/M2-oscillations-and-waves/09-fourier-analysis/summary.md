---
title: Tóm tắt
source: content/M2-oscillations-and-waves/09-fourier-analysis/summary.md
source_hash: "434e9f44"
translator: agent:e1ch03
reviewed_by: ""
---

- Chuỗi Fourier phức. Một tín hiệu có chu kì $T$ là một tổng các mũi tên quay, $x(t) = \sum c_n e^{in\omega_1 t}$ với $\omega_1 = 2\pi/T$ (@eq:fou-series), và mỗi hệ số được tính từ một tích phân trên một chu kì, $c_n = (1/T)\int_0^T x\,e^{-in\omega_1 t}\,\mathrm{d}t$ (@eq:fou-coefficients), vì các hàm mũ trực giao với nhau (@eq:fou-orthogonality). Với một tín hiệu thực, $c_{-n} = \overline{c_n}$ (@eq:fou-conjugate), và họa âm $n$ có biên độ phức $2c_n$. Phổ là tập các độ lớn $\lvert c_n\rvert$ tại các tần số $nf_1$. Một sóng vuông chỉ có các họa âm lẻ, với $\lvert c_n\rvert = 2A/(\pi n)$.
- Đẳng thức Parseval. Giá trị trung bình bình phương của một tín hiệu là tổng các $\lvert c_n\rvert^2$ (@eq:fou-parseval), nên công suất chia cho các họa âm mà không có số hạng chéo. Âm cơ bản của một sóng vuông giữ $8/\pi^2 = 0{,}811$ công suất, và của một sóng răng cưa giữ $6/\pi^2 = 0{,}608$.
- Biến đổi Fourier. Một xung không lặp lại có một phổ trơn, $X(f) = \int x(t)\,e^{-i2\pi ft}\,\mathrm{d}t$ (@eq:fou-transform), là giới hạn của $Tc_n$ khi chu kì tăng lên. Biến đổi ngược là @eq:fou-inverse, và $\lvert X\rvert^2$ là năng lượng trên một đơn vị tần số (@eq:fou-plancherel). Một hình chữ nhật có độ rộng $t_w$ có $X = t_w\operatorname{sinc}(ft_w)$ (@eq:fou-rect), và một hàm Gauss có biến đổi cũng là một hàm Gauss (@eq:fou-gaussian).
- Một nốt tắt dần. Một nốt có năng lượng giảm theo $e^{-t/\tau}$ có phổ công suất dạng Lorentz (@eq:fou-note-spectrum), chính là đường cộng hưởng của Chương 3. Độ rộng toàn phần ở nửa công suất của nó là $1/(2\pi\tau) = f_0/Q$ (@eq:fou-note-width). Theo thời gian $2\tau$ mà trong đó biên độ giảm đi $e$ lần, độ rộng là $1/(\pi \cdot 2\tau)$ và $Q = \pi f_0 \cdot 2\tau$. Một dây G có $Q = 1000$ cho một vạch rộng $\qty{0.196}{Hz}$.
- Thời gian và tần số. Một tín hiệu ngắn theo thời gian thì rộng theo tần số. Với các độ rộng toàn phần, $t_wf_w \approx 1$ là một quy tắc thô, có con số phụ thuộc vào hình dạng và vào cách đo các độ rộng (@eq:fou-rough-rule). Với các độ rộng căn quân phương, giới hạn chính xác là $\sigma_t\sigma_f \ge 1/(4\pi)$, chỉ đạt dấu bằng với một hàm Gauss (@eq:fou-uncertainty). Một nốt ngắn không có độ cao rõ nét, một xung radar tách được các mục tiêu gần nhau phải chiếm một dải rộng, và cùng định lí đó với $E = hf$ là hệ thức năng lượng và thời gian của vật lí lượng tử.
- Biến đổi Fourier rời rạc. Một bản ghi gồm $N$ mẫu với tần số lấy mẫu $f_\mathrm{s} = 1/\Delta t$ có DFT là $X_j$ (@eq:fou-dft), với biến đổi ngược @eq:fou-idft. Các ô của nó cách nhau $\delta f = 1/(N\Delta t)$ (@eq:fou-bin), tức là một chia cho độ dài của bản ghi. Một âm đơn có biên độ $A$ nằm trên một ô cho $\lvert X_j\rvert = NA/2$. FFT tính DFT với khoảng $N\log_2 N$ phép nhân thay vì $N^2$.
- Chồng phổ và rò rỉ. Không tần số nào trên tần số Nyquist $f_\mathrm{s}/2$ có thể nhìn thấy được: $f_\mathrm{s} - f$ cho cùng các mẫu như $f$ (@eq:fou-alias). Một âm đơn không vừa khít một số nguyên lần trong bản ghi sẽ rò rỉ sang nhiều ô. Cửa sổ Hann (@eq:fou-hann) cắt bớt sự rò rỉ ở xa âm đơn và làm đỉnh rộng ra đến $2\,\delta f$ ở mỗi bên. Với cửa sổ này, hai vạch có độ lớn gần nhau cần khoảng hai ô giữa chúng, nên bản ghi phải dài khoảng gấp đôi $1/\Delta$, và dài hơn nữa khi một vạch yếu hơn nhiều.
- Đọc phổ. Một nguyên âm là một tập các họa âm của độ cao, với độ mạnh do các formant của ống phát âm quyết định; độ cao là khoảng cách giữa các vạch. Một phổ đồ cho thấy phổ của các cửa sổ ngắn nối tiếp nhau, và độ dài của cửa sổ đổi độ nét theo thời gian lấy độ nét theo tần số. Một tháng thủy triều ở Boston cho thấy M2, K1 và O1 là các đỉnh, S2 là một chỗ vai trên M2, còn N2 thì không hiện ra chút nào.
- Bài thực hành. Trong @lab:fou-voice-spectrum, độ cao của một nguyên âm là tần số của vạch 10 chia cho 10, và mỗi formant được đọc từ vạch mạnh nhất của cái bướu của nó, với sai số chừng nửa độ cao. Số đọc mô phỏng của năm nguyên âm nằm trong khoảng \qty{45}{Hz} quanh các giá trị trung bình của Peterson và Barney. Một đoạn Hann của một tiếng huýt sáo đều cho một vạch rộng $f_w = 2/t_w$ (@eq:fou-lab-width), và một dây đàn được gảy tại $L/4$ mất các họa âm 4 và 8, như $\lvert\sin(n\pi d/L)\rvert/n$ dự đoán (@eq:fou-lab-pluck).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $T$ | chu kì của một tín hiệu tuần hoàn | s | @sec:fou-series |
| $f_1$, $\omega_1$ | tần số và tần số góc của âm cơ bản, $1/T$ và $2\pi/T$ | Hz, rad/s | @sec:fou-series |
| $c_n$ | hệ số Fourier phức của họa âm $n$ | như $x$ | @sec:fou-series |
| $X(f)$ | biến đổi Fourier của một tín hiệu $x(t)$ | như $x$ nhân s | @sec:fou-pulse-train |
| $t_w$ | độ dài toàn phần của một xung, một đoạn âm hoặc một cửa sổ | s | @sec:fou-pulse-train |
| $t_0$ | thời gian quyết định độ rộng của một xung Gauss | s | @sec:fou-gaussian |
| $f_w$ | độ rộng toàn phần của một đỉnh của phổ | Hz | @sec:fou-bursts |
| $E$ | năng lượng của một tín hiệu, $\int\lvert x\rvert^2\,\mathrm{d}t$ | như $x^2$ nhân s | @sec:fou-bound |
| $\sigma_t$, $\sigma_f$ | độ rộng căn quân phương của một tín hiệu theo thời gian và theo tần số | s, Hz | @sec:fou-bound |
| $x_n$ | mẫu thứ $n$ của một bản ghi | như $x$ | @sec:fou-samples |
| $N$ | số mẫu của một bản ghi | | @sec:fou-samples |
| $\Delta t$ | thời gian giữa hai mẫu | s | @sec:fou-samples |
| $f_\mathrm{s}$ | tần số lấy mẫu, $1/\Delta t$ | Hz | @sec:fou-samples |
| $X_j$ | biến đổi Fourier rời rạc tại ô $j$ | như $x$ | @sec:fou-samples |
| $\delta f$ | độ rộng của một ô, $1/(N\Delta t)$ | Hz | @sec:fou-samples |
| $w_n$ | trọng số của mẫu $n$ trong một cửa sổ | | @sec:fou-leakage |
| $\Delta$ | khoảng cách giữa tần số của hai vạch | Hz | @sec:fou-resolution |
| $F_1$, $F_2$, $F_3$ | ba formant đầu tiên của một nguyên âm | Hz | @sec:fou-voice |
| $L$ | chiều dài của một dây đàn từ lược đàn đến ngựa đàn | m | @sec:fou-lab-reading |
| $d$ | khoảng cách từ ngựa đàn đến điểm gảy một dây đàn | m | @sec:fou-lab-reading |
