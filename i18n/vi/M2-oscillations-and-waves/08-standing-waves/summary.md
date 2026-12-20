---
title: Tóm tắt
source: content/M2-oscillations-and-waves/08-standing-waves/summary.md
source_hash: "cdabd43d"
translator: agent:e1ch03
reviewed_by: ""
---

- Sóng dừng. Hai sóng điều hoà có cùng biên độ và tần số chạy ngược chiều nhau cộng lại thành $y = 2A\cos(kx)\cos(\omega t)$ (@eq:stw-standing). Mọi điểm chuyển động cùng pha, với biên độ phụ thuộc vào vị trí của điểm. Các nút, là những điểm không chuyển động, cách nhau nửa bước sóng, và các bụng nằm chính giữa chúng. Một sóng phản xạ tại một đầu cố định tạo ra một sóng dừng có nút ở đầu đó (@eq:stw-standing-fixed). Năng lượng của một sóng dừng chuyển từ động năng sang thế năng rồi ngược lại hai lần trong mỗi chu kì, nhưng không phần nào của nó đi qua một nút (@eq:stw-energy-density).
- Các mode của dây. Một sợi dây có hai đầu cố định chỉ giữ được những sóng vừa khít: $\lambda_n = 2L/n$ và $f_n = nv/(2L) = (n/(2L))\sqrt{F_\mathrm{T}/\mu}$ (@eq:stw-string-frequencies). Tần số cơ bản là $f_1$, và các hoạ âm là các bội nguyên của nó. Một dây đàn guitar dài $\qty{0.65}{m}$, căng với lực $\qty{70}{N}$ và có $\qty{0.40}{g/m}$, có $f_1 = \qty{322}{Hz}$. Các mode của một chuỗi $N$ hạt trở thành các mode của một sợi dây khi $n \ll N$ (@eq:stw-chain-limit). Các phím của đàn guitar làm dây ngắn đi theo thừa số $2^{-1/12}$ cho mỗi nửa cung.
- Cột không khí. Âm thanh trong một ống là một sóng dừng dọc. Một đầu hở là một nút của áp suất và một bụng của độ dịch chuyển; một đầu kín thì ngược lại. Một ống hở hai đầu có $f_n = nv/(2L)$ (@eq:stw-open-tube); một ống kín một đầu có $f_n = nv/(4L)$ với $n$ chỉ nhận giá trị lẻ (@eq:stw-closed-tube). Tốc độ âm trong không khí là $\qty{343}{m/s}$ ở $\qty{20}{°C}$. Bụng ở một đầu hở nằm ngoài đầu ống khoảng $0{,}6r$ (@eq:stw-end-correction).
- Chuỗi Fourier. Một hình dạng trên $[0, L]$ là tổng của các hình dạng mode, $y_0(x) = \sum b_n\sin(n\pi x/L)$ (@eq:stw-sine-series). Các hình dạng mode trực giao với nhau (@eq:stw-orthogonality), nên mỗi hệ số được tính từ một tích phân, $b_n = (2/L)\int_0^L y_0(x)\sin(n\pi x/L)\,\mathrm{d}x$ (@eq:stw-coefficients). Một cú gảy tại $d$ lên độ cao $h$ có các hệ số giảm theo $1/n^2$ và bằng không với các mode có nút tại $d$ (@eq:stw-pluck-coefficients). Tại một bước nhảy, các hệ số giảm theo $1/n$, và các tổng riêng vượt quá khoảng 9 phần trăm độ lớn của bước nhảy dù có bao nhiêu số hạng đi nữa: đó là hiện tượng Gibbs. Đẳng thức Parseval chia giá trị trung bình bình phương cho các mode (@eq:stw-parseval).
- Âm sắc. Một dây được gảy chuyển động như tổng của các mode của nó (@eq:stw-pluck-motion): hai góc nhọn chạy ra xa nhau, phản xạ và gặp lại nhau sau chu kì $2L/v$. Năng lượng của mode $n$ là $\tfrac14\mu L\omega_n^2 b_n^2$ (@eq:stw-mode-energy), và phần của âm cơ bản là $2\sin^2\theta/(\theta(\pi - \theta))$ với $\theta = \pi d/L$ (@eq:stw-energy-share): $0{,}811$ khi gảy ở giữa, $0{,}215$ khi gảy ở một phần mười chiều dài. Phần năng lượng của các hoạ âm quyết định âm sắc. Một búa gõ hẹp cho các hoạ âm những phần năng lượng không giảm theo $n$, còn lớp nỉ và thời gian tiếp xúc của một búa thật cắt bớt các hoạ âm cao nhất.
- Bài thực hành. Trong @lab:stw-string-tube, các tần số tạo vòng của một sợi dây khớp với $f_n = nf_1$, và $v = 2Lf_1$ (@eq:stw-lab-string) phù hợp với $\sqrt{F_\mathrm{T}/\mu}$ tính từ trọng lượng của một chai nước. Các chiều dài làm ống trong nước kêu to khớp với $L_j = vt_j - \Delta L$ (@eq:stw-lab-tube), cho tốc độ âm và hiệu chỉnh đầu ống từ một đường thẳng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $L$ | chiều dài của một sợi dây hoặc một ống | m | @sec:stw-fixed-ends |
| $n$ | số thứ tự của một mode, một số nguyên | | @sec:stw-fixed-ends |
| $k_n$, $\lambda_n$, $f_n$ | số sóng, bước sóng và tần số của mode $n$ | rad/m, m, Hz | @sec:stw-fixed-ends |
| $f_1$ | tần số cơ bản | Hz | @sec:stw-harmonics |
| $u_K$, $u_U$ | động năng và thế năng trên một đơn vị chiều dài của một sợi dây | J/m | @sec:stw-energy |
| $r$ | bán kính trong của một ống | m | @sec:stw-end-correction |
| $L_\mathrm{eff}$ | chiều dài của một ống có tính hiệu chỉnh đầu ống | m | @sec:stw-end-correction |
| $b_n$ | hệ số Fourier của mode $n$ | như $y_0$ | @sec:stw-sine-series |
| $S_N$ | tổng riêng của một chuỗi Fourier tới mode $N$ | như $y_0$ | @sec:stw-gibbs |
| $d$ | điểm gảy hoặc gõ trên dây | m | @sec:stw-coefficients |
| $h$ | độ cao của một cú gảy | m | @sec:stw-coefficients |
| $E_n$ | năng lượng của mode $n$ | J | @sec:stw-mode-energy |
| $\theta$ | điểm gảy biểu diễn dưới dạng góc, $\pi d/L$ | rad | @sec:stw-mode-energy |
| $m$ | khối lượng của chai kéo căng sợi dây | kg | @sec:stw-lab-models |
| $L_j$ | chiều dài thứ $j$ của cột không khí làm ống kêu to | m | @sec:stw-lab-models |
| $t_j$ | thời gian âm đi qua $2j - 1$ phần tư bước sóng, $(2j - 1)/(4f)$ | s | @sec:stw-lab-models |
| $\Delta L$ | hiệu chỉnh đầu ống | m | @sec:stw-lab-models |
