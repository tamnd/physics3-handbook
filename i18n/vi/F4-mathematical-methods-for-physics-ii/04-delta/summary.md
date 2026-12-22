---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/04-delta/summary.md
source_hash: "09235980"
translator: agent
reviewed_by: ""
---

- Cú đẩy ngắn làm động lượng thay đổi đúng bằng xung lượng $J = \int F\,\mathrm{d}t$ của nó. Khi cú đẩy ngắn so với các thời gian của vật, hình dạng của nó hầu như không quan trọng. Cú gõ \qty{0.010}{N s} trong \qty{1.0}{ms} có thể là hình chữ nhật \qty{10}{N}, nửa hình sin đỉnh \qty{15.7}{N} hay hình tam giác đỉnh \qty{20}{N}.
- Các xung có diện tích $1$ và bề rộng $\varepsilon$ cao lên và hẹp lại khi $\varepsilon$ co lại, dù là hàm Gauss, hình chữ nhật hay hàm Lorentz. Giới hạn của chúng là hàm delta $\delta(x)$, bằng không ở xa $0$, có diện tích $1$ và đơn vị của $1/x$. Cú hích là $J\,\delta(t - t_0)$.
- Quy tắc chọn lọc $\int f(x)\,\delta(x - a)\,\mathrm{d}x = f(a)$ đúng với mọi $f$ liên tục tại $a$. Với $\cos x$, hàm Gauss bề rộng $0{,}3$ cho $0{,}955997$ của $f(0)$, hình chữ nhật cho $0{,}996254$ và hàm Lorentz cho $0{,}740818$, và cả ba đều tiến về $1$.
- Hàm delta co giãn theo $\delta(ax) = \delta(x)/|a|$. Hàm delta của một hàm, $\delta(g(x))$, là tổng các hàm delta tại các không điểm đơn của $g$ với trọng số $1/|g'(x_i)|$, nên $\int e^{-x/4}\,\delta(x^2 - 4)\,\mathrm{d}x = \cosh(1/2)/2 = 0{,}563813$.
- Hàm bậc thang $\Theta$ là diện tích tích lũy của hàm delta, và $\Theta' = \delta$. Hàm có bước nhảy thì đạo hàm của nó chứa hàm delta, với trọng số bằng độ cao của bước nhảy.
- Trong ba chiều $\delta^3(\mathbf{r}) = \delta(x)\,\delta(y)\,\delta(z)$, và trong tọa độ trụ xuất hiện thừa số $1/s_0$. Điện tích điểm có mật độ $q\,\delta^3(\mathbf{r} - \mathbf{r}_0)$, điện tích dây có $\lambda\,\delta(x)\,\delta(y)$. Vòng \qty{1.0}{nC} bán kính \qty{5.0}{cm} có điện thế \qty{179.75}{V} tại tâm.
- Thông lượng của gradient của $1/r$ qua mọi mặt cầu bao quanh gốc là $-4\pi$, nên $\nabla^2(1/r) = -4\pi\,\delta^3(\mathbf{r})$. Nhờ đó phương trình Poisson cho điện thế của điện tích điểm, và một bướu trơn có tích phân cố định cho thấy cùng giới hạn ấy.
- Hàm delta có phổ phẳng: cú hích xung lượng $J$ có $\tilde{F} = J$ ở mọi tần số. Nửa hình sin \qty{1.0}{ms} nằm trong phạm vi $1\,\%$ của $J$ tới \qty{103.6}{Hz}, còn nửa hình sin \qty{0.10}{ms} tới \qty{1036}{Hz}. Tại \qty{880}{Hz} các cú gõ \qty{1.0}{ms}, \qty{0.30}{ms} và \qty{0.10}{ms} cho $0{,}443$, $0{,}936$ và $0{,}993$ của $J$.
- Các sóng phẳng với mọi số sóng, trọng số bằng nhau, cộng lại thành $2\pi\,\delta(x)$. Hàm cosin có hai vạch, $\pi\,\delta(\omega \mp \omega_0)$, và các sóng phẳng có tần số khác nhau thì trực giao.
- Hàm lược gồm các cú hích cách nhau $T_\mathrm{s}$ có biến đổi $\omega_\mathrm{s}\sum_m\delta(\omega - m\omega_\mathrm{s})$, tức hàm lược gồm các vạch cách nhau $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$. Lấy mẫu là nhân tín hiệu với hàm lược, và các bản sao của phổ là các răng của hàm lược.
- Cú hích $J\,\delta(t)$ giữ nguyên vị trí của dao động tử đang đứng yên và đặt vận tốc của nó bằng $J/m$. Tiếng ngân sau đó là $J\,h(t)$, với đáp ứng xung $h(t) = \Theta(t)\,e^{-\gamma t}\sin\omega_\mathrm{d}t/m\omega_\mathrm{d}$. Mode \qty{0.10}{kg} ở \qty{880}{Hz} với $Q = 50$ ngân với biên độ đầu \qty{18.087}{\mu m} sau cú hích \qty{0.010}{N s}.
- Mọi lực là một dãy cú hích, nên đáp ứng của hệ tuyến tính là tích chập $x = h * F$. Cận trên là thời điểm hiện tại, vì cú hích chưa đến thì chưa tác dụng gì. Cú đẩy đều kéo dài nửa chu kì để lại tiếng ngân $1{,}969\,F_0/k$, còn cú đẩy kéo dài trọn một chu kì để lại $0{,}0609\,F_0/k$.
- Trong miền tần số, tích chập thành tích $\tilde{x} = \tilde{h}\tilde{F}$. Cú gõ chỉ quyết định trọng số của các mode, qua $\tilde{F}$, còn chiếc ly quyết định tần số và bề rộng của chúng. Cú gõ đầu tẩy \qty{1.0}{ms} chỉ cho mode \qty{2311}{Hz} $0{,}0275$ của xung lượng.
- Không hàm nào thỏa quy tắc chọn lọc, vì hàm bằng không ở xa $0$ có tích phân bằng $0$. Hàm delta là hàm suy rộng, quy tắc $\langle\delta, \varphi\rangle = \varphi(0)$ trên các hàm thử trơn như hàm bướu $e^{-1/(1 - x^2)}$.
- Đạo hàm của hàm suy rộng chuyển sang hàm thử kèm dấu trừ. Vì thế $\Theta' = \delta$ đúng chính xác, và $\langle\delta', \varphi\rangle = -\varphi'(0)$. Lưỡng cực điểm có mômen $p$ có mật độ $-p\,\delta'(x)$ và năng lượng $pV'(0)$. Cặp điện tích cách nhau \qty{2.0}{mm} trong trường uốn cong trên \qty{1.0}{cm} lệch khỏi giá trị đó $0{,}17\,\%$.
- Bài thực hành đo tiếng ngân của chiếc ly sau cú gõ. Hai mode mạnh nhất, tại \qty{880.4}{Hz} và \qty{2311}{Hz}, tắt dần trong \qty{0.3977}{s} và \qty{0.1474}{s}, với $Q = 1100$ và $1070$. Sự tắt dần cho bề rộng vạch \qty{0.80}{Hz}, mịn hơn mức phổ của một giây có thể cho thấy.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J$ | xung lượng của cú hích | @sec:dlt-impulse |
| $\delta(x)$ | hàm delta Dirac | @sec:dlt-impulse |
| $\delta_\varepsilon$ | xung hẹp có diện tích $1$ và bề rộng $\varepsilon$ | @sec:dlt-impulse |
| $\varepsilon$ | bề rộng của xung hẹp | @sec:dlt-impulse |
| $\Theta(x)$ | hàm bậc thang | @sec:dlt-rules |
| $\delta^3(\mathbf{r})$ | hàm delta trong ba chiều | @sec:dlt-rules |
| $\rho$ | mật độ điện tích | @sec:dlt-point-sources |
| $\lambda$ | mật độ điện tích dài | @sec:dlt-point-sources |
| $T_\mathrm{s}$ | khoảng cách giữa các cú hích của hàm lược | @sec:dlt-fourier |
| $\omega_\mathrm{s}$ | tần số góc lấy mẫu $2\pi/T_\mathrm{s}$ | @sec:dlt-fourier |
| $h(t)$ | đáp ứng xung | @sec:dlt-response |
| $\omega_0$ | tần số góc riêng | @sec:dlt-response |
| $\gamma$ | hệ số tắt dần của dao động tử | @sec:dlt-response |
| $\omega_\mathrm{d}$ | tần số góc của dao động tử tắt dần | @sec:dlt-response |
| $Q$ | hệ số phẩm chất của dao động tử | @sec:dlt-response |
| $\tilde{h}(\omega)$ | hàm truyền, biến đổi của $h$ | @sec:dlt-response |
| $\varphi$ | hàm thử | @sec:dlt-distributions |
| $\langle T, \varphi\rangle$ | con số mà hàm suy rộng $T$ gán cho hàm thử $\varphi$ | @sec:dlt-distributions |
| $p$ | mômen lưỡng cực $qd$ | @sec:dlt-distributions |
| $\tau$ | thời gian tắt dần của biên độ một mode | @sec:dlt-tap-lab |
