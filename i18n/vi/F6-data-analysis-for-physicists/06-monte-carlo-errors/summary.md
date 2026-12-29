---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/summary.md
source_hash: "ec3ac270"
translator: agent:m1ch08
reviewed_by: ""
---

- Các điểm của một chuỗi Markov có tương quan với nhau, và $\sigma/\sqrt{N}$ đánh giá thấp sai số của trung bình của chúng. Hai chuỗi một triệu bước trên hậu nghiệm của 12 số đếm đều cho $\sigma/\sqrt{N} = 0.0036$. Sai số của chúng, ước lượng từ hàm tự tương quan, là 0,0079 và 0,079.
- Phương sai của một trung bình có tương quan là $2\tau_\mathrm{int}\sigma^2/N$, với thời gian tự tương quan tích phân $\tau_\mathrm{int} = \tfrac12 + \sum_k \rho(k)$. Cỡ mẫu hiệu dụng là $N/(2\tau_\mathrm{int})$. Nhiều chương trình gọi $2\tau_\mathrm{int}$ là thời gian.
- Chuỗi AR(1) $x_t = \phi x_{t-1} + \sqrt{1 - \phi^2}\, z_t$ có $\rho(k) = \phi^k$ và $\tau_\mathrm{int} = (1 + \phi)/(2(1 - \phi))$, bằng 9,5 khi $\phi = 0.9$. Nó dùng để thử mọi phương pháp của chương.
- Ước lượng $\hat\rho(k)$ bám theo $0.9^k$ xuống tới khoảng 0,05, rồi chạy bên dưới nó một lượng bằng nhiễu của chuỗi, khoảng 0,004. Cộng trên mọi độ trễ, $\tfrac12 + \sum_k \hat\rho(k)$ đúng bằng 0 với mọi chuỗi, nên tổng phải dừng ở một cửa sổ. Cửa sổ của Sokal dừng ở $W$ đầu tiên thỏa $W \ge 5\hat\tau(W)$. Trên $2^{20}$ bước, nó cho $\tau_\mathrm{int} = 9.28 \pm 0.13$ và sai số 0,0042 của trung bình, so với giá trị chính xác 0,00426.
- Trên 400 chuỗi 16 384 bước, độ tản mát của các trung bình là 0,0340, và sai số từ $\hat\tau$ trung bình là 0,0339. Sai số ngây thơ là 0,0078.
- Chuỗi đã chỉnh của phần mở đầu có $\hat\tau = 2.39$ và được tính như 209 000 lần rút độc lập. Chuỗi rụt rè có $\hat\tau = 241$ và được tính như 2075 lần rút.
- Phân tích chia khối cắt chuỗi thành các khối $b$ bước và coi các trung bình khối là độc lập. Sai số tăng theo $b$ và dừng ở một vùng phẳng, đó là sai số thật. Với chuỗi AR(1), đường tăng là $F(b) = 2\tau_\mathrm{int} - 2\phi(1 - \phi^b)/(b(1 - \phi)^2)$.
- Vùng phẳng cần các khối dài ít nhất $20\tau_\mathrm{int}$ bước và khoảng một trăm khối, tức một chuỗi cỡ $2000\,\tau_\mathrm{int}$ bước. Trên chuỗi AR(1), các khối từ 256 tới 1024 bước cho từ 0,0041 tới 0,0042. Các khối 512 bước cho $\tau_\mathrm{int} = 9.15$.
- Bootstrap rút $N$ số đo có hoàn lại từ $N$ số đo và tính lại thống kê. Độ tản mát của $B$ giá trị như thế là sai số của nó. Một mẫu bootstrap chứa khoảng 64 phần trăm số đo.
- Với trung bình của 15 chu kì, bootstrap cho 0,0134 s, so với $s/\sqrt{N} = 0.0137$ s. Với trung vị của chúng, 2,03 s, nó cho 0,0238 s, và các trung vị bootstrap chỉ rơi đúng vào các số đo. Công thức cho mẫu lớn cho 0,0171 s.
- Tỉ số chu kì của hai con lắc là $2.031 \pm 0.025$, so với 2 cho hai chiều dài có tỉ số 4. Sai số bootstrap 0,0247 và sai số lan truyền 0,0253 khớp nhau tới 2 phần trăm. Khoảng phân vị chạy từ 1,984 tới 2,080.
- Một sai số bootstrap từ $B$ mẫu có sai số ngẫu nhiên bằng $1/\sqrt{2B}$ giá trị của nó. Vài trăm mẫu là đủ cho một sai số, còn một khoảng thì cần nhiều hơn. Không $B$ nào xóa được độ bất định của một mẫu nhỏ. Lấy mẫu lại từng điểm của một chuỗi cho sai số ngây thơ, nên phải lấy mẫu lại các khối của chuỗi.
- Phương pháp jackknife bỏ đi từng số đo một và nhân độ tản mát của $N$ giá trị lên $N - 1$ lần. Với trung bình, nó cho đúng $s/\sqrt{N}$, không có sai số ngẫu nhiên.
- Độ chệch của Quenouille, $b_\mathrm{J} = (N - 1)(\bar\theta_{(\cdot)} - \theta)$, xóa số hạng theo $1/N$. Với phương sai chia cho $N$, nó cho đúng $s^2$. Với $g = 4\pi^2 L/\bar T^2$, nó cho 0,00132 m/s$^2$, bằng giá trị của bậc hai của phép lan truyền và bằng 1 phần trăm của sai số: $g = 9.64 \pm 0.13$ m/s$^2$.
- Với tỉ số của hai chu kì, phương pháp jackknife cho $2.0308 \pm 0.0253$, so với 0,02532 từ phép lan truyền.
- Bootstrap theo khối và jackknife theo khối lấy mẫu lại các khối của một chuỗi. Trên chuỗi AR(1) dài 16 384 bước, các khối 256 bước cho 0,0346 và 0,0335, so với giá trị chính xác 0,0340.
- Mười lăm trung vị jackknife chỉ nhận hai giá trị, và trung vị đã hiệu chỉnh, 2,142 s, nằm trên mọi số đo. Với số lớn nhất của 50 số đo, 63,6 phần trăm các mẫu bootstrap trả về số đo lớn nhất, và không mẫu nào vượt quá nó.
- Với ba số đo phân bố chuẩn, khoảng phân vị 95 phần trăm chứa trung bình thật 74 lần trong 100, còn khoảng Student chứa 95 lần.
- Trong bài thực hành, nhiễu của các lần cắt làm cho hai chu kì kề nhau có tương quan $-1/2$, và $\tau_\mathrm{int} = 0$. Chu kì trung bình là $(t_N - t_0)/N$, với sai số $s/N = 0.0168$ ms. Sai số ấy chỉ khoảng một phần mười sai số ngây thơ và sai số bootstrap, 0,176 ms. Các khối không tìm thấy vùng phẳng, vì chu kì trôi 1,6 ms khi dao động tắt dần.
- Biên độ đẩy $g$ từ 9,7925 lên 9,8102 m/s$^2$, và chiều dài quyết định sai số: $g = 9.810 \pm 0.025$ m/s$^2$.
- Tỉa chuỗi không bao giờ làm giảm sai số của trung bình của nó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho(k)$ | tự tương quan của hai điểm cách nhau $k$ bước | @sec:mce-autocorrelation |
| $\tau_\mathrm{int}$ | thời gian tự tương quan tích phân, tính bằng bước | @sec:mce-autocorrelation |
| $\hat\rho(k)$, $\hat\tau$ | ước lượng của chúng từ một chuỗi | @sec:mce-autocorrelation |
| $\hat C(k)$ | hiệp phương sai ước lượng ở độ trễ $k$ | @sec:mce-autocorrelation |
| $\phi$ | tương quan của hai điểm kề nhau trong một chuỗi AR(1) | @sec:mce-autocorrelation |
| $W$ | cửa sổ: độ trễ cuối cùng được cộng vào $\hat\tau$ | @sec:mce-autocorrelation |
| $c$ | hệ số của cửa sổ Sokal, $W \ge c\,\hat\tau(W)$ | @sec:mce-autocorrelation |
| $b$ | số bước trong một khối | @sec:mce-binning |
| $m_j$ | trung bình của khối $j$ | @sec:mce-binning |
| $s_m$ | độ lệch chuẩn của các trung bình khối | @sec:mce-binning |
| $\epsilon(b)$ | sai số của trung bình từ các khối $b$ bước | @sec:mce-binning |
| $F(b)$ | $b$ nhân phương sai của một trung bình khối, khi $\sigma = 1$ | @sec:mce-binning |
| $\theta$, $\theta^*$ | một thống kê của dữ liệu, và giá trị của nó trên một mẫu bootstrap | @sec:mce-bootstrap |
| $B$ | số mẫu bootstrap | @sec:mce-bootstrap |
| $\theta_{(i)}$ | thống kê của các số đo khi bỏ đi số đo $i$ | @sec:mce-jackknife |
| $\bar\theta_{(\cdot)}$ | trung bình của $N$ giá trị jackknife | @sec:mce-jackknife |
| $\sigma_\mathrm{J}$ | sai số jackknife | @sec:mce-jackknife |
| $b_\mathrm{J}$, $\theta_\mathrm{J}$ | độ chệch jackknife, và thống kê đã hiệu chỉnh độ chệch ấy | @sec:mce-jackknife |
| $t_i$, $T_i$ | thời điểm của lần cắt $i$, và chu kì $t_i - t_{i-1}$ | @sec:mce-pendulum-lab |
| $\sigma_t$ | sai số ngẫu nhiên của một thời điểm cắt | @sec:mce-pendulum-lab |
| $A$ | biên độ của một dao động | @sec:mce-pendulum-lab |
