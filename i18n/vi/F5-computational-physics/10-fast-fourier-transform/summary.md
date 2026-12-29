---
title: Tóm tắt
source: content/F5-computational-physics/10-fast-fourier-transform/summary.md
source_hash: "0a455208"
translator: agent
reviewed_by: ""
---

- Một dây được gảy phát ra các âm thành phần ở những bội nguyên của tần số thấp nhất của nó. Được gảy ở một phần năm chiều dài, dây La buông 110 Hz thiếu âm thành phần thứ năm và thứ mười, vì chúng có một nút ở đó. Phép biến đổi của một bản ghi cho thấy những âm thành phần nào có mặt và mỗi âm mạnh bao nhiêu.
- Một chiếc điện thoại lấy mẫu âm thanh ở $f_\mathrm{s} = 48$ kHz. Biến đổi Fourier rời rạc @eq:fft-dft của $N$ mẫu là tích phân của hệ số Fourier được thay bằng một tổng theo các mẫu. Nó cho $N$ số phức $X_k$.
- Các luỹ thừa của $e^{2\pi i/N}$ có tổng bằng không, trừ khi số mũ là bội của $N$, @eq:fft-orthogonal. Điều đó cho phép biến đổi ngược @eq:fft-idft, chỉ khác ở dấu của số mũ và thừa số $1/N$, và đẳng thức Parseval @eq:fft-parseval.
- Ô $k$ thuộc về tần số $kf_\mathrm{s}/N$, và các ô cách nhau $\Delta f = 1/T$, @eq:fft-freqs. Nửa trên của danh sách chứa các tần số âm. Với các mẫu thực, nó là ảnh gương của nửa dưới, @eq:fft-real, nên các ô từ 0 đến $f_\mathrm{s}/2$ chứa mọi thông tin.
- Một hàm sin biên độ $a$ nằm trên một ô cho $|X_k| = aN/2$. Trong @ex:fft-eight, một hằng số, một hàm côsin 1 Hz và một hàm sin 2 Hz, được lấy mẫu 8 lần, cho $X = (8, 8, -4i, 0, 0, 0, 4i, 8)$. Một hàm côsin cho một ô thực và một hàm sin cho một ô thuần ảo.
- Một giây ở 48 kHz cho các ô cách nhau 1 Hz tới 24 kHz. Phép biến đổi cơ số 2 chỉ dùng được 32768 mẫu đầu, với các ô cách nhau 1,465 Hz; 4096 mẫu cho 11,7 Hz.
- Tổng trực tiếp tốn $N^2$ phép nhân. Việc tách các mẫu thành mẫu chẵn và mẫu lẻ viết một phép biến đổi $N$ mẫu thành hai phép biến đổi $N/2$ mẫu, nối với nhau bằng các phép bướm @eq:fft-butterfly. Khi $N$ là một luỹ thừa của 2, việc tách đi xuống tới từng mẫu đơn và tốn $\frac12N\log_2N$ phép nhân, @eq:fft-cost.
- Ở tầng dưới cùng của việc tách, các mẫu đứng theo thứ tự bit đảo ngược. `Transform` xếp chúng theo thứ tự đó rồi làm các phép bướm từng tầng một trong cùng một mảng. Phép biến đổi ngược chỉ đổi dấu của góc và chia cho $N$.
- Với 1024 mẫu ngẫu nhiên, FFT khớp với tổng trực tiếp tới sai số tương đối $2 \times 10^{-15}$, và đẳng thức Parseval đúng tới mọi chữ số được in. Với $N = 4096$, tổng trực tiếp mất 0,26 s và FFT mất 0,20 ms trên máy tính của người viết.
- Một hàm sin tần số $f$ cho cùng các mẫu như một hàm sin tần số $f - mf_\mathrm{s}$. Phép biến đổi cho thấy nó ở tần số chồng phổ @eq:fft-alias, gập xuống dưới tần số Nyquist $f_\mathrm{s}/2$: một âm đơn 30 kHz ghi ở 48 kHz hiện ra ở 18 kHz. Một máy ghi âm phải lọc bỏ mọi thứ trên $f_\mathrm{s}/2$ trước khi lấy mẫu.
- Một âm đơn nằm giữa hai ô rò rỉ sang tất cả các ô, @eq:fft-leak, với phần rò rỉ chỉ giảm như $1/|k - \kappa|$: một âm đơn 440 Hz trong 4096 mẫu vẫn cho $-48$ dB ở 996 Hz. Nguyên nhân là bước nhảy giữa chỗ kết thúc và chỗ bắt đầu của bản ghi.
- Cửa sổ Hann @eq:fft-hann giảm êm về không ở cả hai đầu của chu kì. Nó hạ phần rò rỉ ở 996 Hz xuống $3 \times 10^{-6}$, để phần rò rỉ giảm như $1/|k - \kappa|^3$, và làm mỗi đỉnh rộng gấp khoảng hai lần. Nó làm các biên độ giảm một nửa, và chương trình nhân trở lại.
- Thêm số 0 làm các ô gần nhau hơn nhưng không thêm thông tin nào. Hai âm đơn cách nhau 6 Hz trong 4096 mẫu vẫn là một đỉnh khi được thêm số 0 tới 65536, và chỉ tách ra trong một bản ghi 0,68 s. Để phân biệt hai âm đơn cách nhau $\delta f$ với cửa sổ Hann, hãy ghi trong khoảng $2/\delta f$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_\mathrm{s}$ | tần số lấy mẫu | @sec:fft-dft |
| $N$ | số mẫu | @sec:fft-dft |
| $x_j$ | mẫu $j$, lấy ở thời điểm $t_j = j/f_\mathrm{s}$ | @sec:fft-dft |
| $T$ | độ dài của bản ghi, $N/f_\mathrm{s}$ | @sec:fft-dft |
| $c_k$ | hệ số thứ $k$ của một chuỗi Fourier | @sec:fft-dft |
| $X_k$ | ô $k$ của biến đổi Fourier rời rạc | @sec:fft-dft |
| $\omega$ | $e^{2\pi i/N}$ | @sec:fft-dft |
| $f_k$ | tần số của ô $k$ | @sec:fft-dft |
| $\Delta f$ | khoảng cách giữa các ô, $f_\mathrm{s}/N$ | @sec:fft-dft |
| $a$ | biên độ của một hàm sin | @sec:fft-dft |
| $W$ | $e^{-2\pi i/N}$, cơ số của các thừa số xoay $W^k$ | @sec:fft-fast |
| $E_k$ | phép biến đổi của các mẫu chẵn | @sec:fft-fast |
| $O_k$ | phép biến đổi của các mẫu lẻ | @sec:fft-fast |
| $P(N)$ | số phép nhân phức của một FFT $N$ mẫu | @sec:fft-fast |
| $f_\mathrm{alias}$ | tần số mà ở đó phép biến đổi cho thấy một hàm sin | @sec:fft-sampling |
| $m$ | một số nguyên vòng trong @eq:fft-alias; trong @sec:fft-fast, chỉ số của một cặp mẫu | @sec:fft-sampling |
| $f_\mathrm{max}$ | tần số cao nhất trong một âm thanh | @sec:fft-sampling |
| $\kappa$ | vị trí của một âm đơn giữa các ô, theo đơn vị $\Delta f$ | @sec:fft-sampling |
| $w_j$ | trọng số của mẫu $j$ trong một cửa sổ | @sec:fft-sampling |
