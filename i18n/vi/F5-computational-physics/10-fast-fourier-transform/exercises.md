---
title: Bài tập
source: content/F5-computational-physics/10-fast-fourier-transform/exercises.md
source_hash: "834cae76"
translator: agent
reviewed_by: ""
---

## Phép biến đổi rời rạc

::: exercise exr:fft-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Các ô của 1 s ở 48 kHz cách nhau bao xa? Hãy đọc từ `Example_resolution`. (b) Một âm đơn 30 kHz hiện ra ở đâu khi lấy mẫu ở 48 kHz? Hãy đọc từ `Example_alias`. (c) Thêm số 0 cho 4096 mẫu tới 65536 có tách được hai âm đơn cách nhau 6 Hz không? `Example_padding` tìm thấy gì?
:::

::: exercise exr:fft-hand-four {level=1 kind=computation}
(a) Tìm bằng tay phép biến đổi của bốn mẫu $0, 1, 0, -1$. Đó là hàm sin nào? (b) Kiểm tra @eq:fft-real và đẳng thức Parseval @eq:fft-parseval với đáp số của bạn. (c) Kiểm tra lại bằng `DFT`.
:::

::: exercise exr:fft-parseval-proof {level=2 kind=derivation}
(a) Viết $\sum_k |X_k|^2$ thành $\sum_k X_k X_k^*$, thay @eq:fft-dft vào cả hai thừa số, và dùng @eq:fft-orthogonal để chứng minh đẳng thức Parseval @eq:fft-parseval. (b) Chứng tỏ rằng với một hàm sin biên độ $a$ nằm trên ô $k_0$, với $0 < k_0 < N/2$, cả hai vế đều bằng $Na^2/2$.
:::

::: exercise exr:fft-shift {level=2 kind=derivation}
Dịch các mẫu đi một vị trí theo vòng tròn: $y_j = x_{j-1}$, với $y_0 = x_{N-1}$. (a) Từ @eq:fft-dft, chứng tỏ rằng $Y_k = e^{-2\pi i k/N}X_k$. Phép dịch làm đổi pha của các ô nhưng không đổi độ lớn của chúng. (b) Dịch 8 mẫu của @ex:fft-eight đi một vị trí và tìm $Y_1$ và $Y_2$ theo quy tắc này. (c) Kiểm tra chúng bằng `DFT`.
:::

::: exercise exr:fft-two-real {level=3 kind=computation}
Hai danh sách mẫu thực $x$ và $y$ có thể dùng chung một phép biến đổi phức. (a) Đặt $z_j = x_j + iy_j$. Dùng @eq:fft-real để chứng tỏ rằng $X_k = (Z_k + Z_{N-k}^*)/2$ và $Y_k = (Z_k - Z_{N-k}^*)/(2i)$, với $Z_N$ nghĩa là $Z_0$. (b) Viết một hàm biến đổi hai danh sách thực độ dài 1024 bằng một lần gọi `Transform`, và so sánh cả hai kết quả với `FFT`. (c) Cách này tiết kiệm được bao nhiêu công?
:::

## Thuật toán nhanh

::: exercise exr:fft-trace {level=1 kind=computation}
Theo dõi mẫu 5 qua @fig:fft-butterfly. (a) Nó đi vào ở vị trí nào, và vì sao? (b) Nó đi qua bao nhiêu phép bướm trước khi tới $X_3$? (c) Đếm mọi phép nhân phức của hình và so sánh với @eq:fft-cost.
:::

::: exercise exr:fft-inverse-conj {level=2 kind=computation}
(a) Từ @eq:fft-dft và @eq:fft-idft, chứng tỏ rằng phép biến đổi ngược của $X$ bằng $\frac1N$ nhân với liên hợp phức của phép biến đổi xuôi của $X^*$. Vậy chỉ một FFT xuôi cũng làm được cả hai việc. (b) Dùng điều này với `Transform` để đảo ngược phép biến đổi của 1024 mẫu ngẫu nhiên, và tìm sai số lớn nhất.
:::

::: exercise exr:fft-pad-cost {level=2 kind=computation}
Một bản ghi có 48000 mẫu. (a) Tổng trực tiếp cần bao nhiêu phép nhân phức? (b) FFT cơ số 2 cần bao nhiêu sau khi thêm số 0 tới 65536? (c) Chỉ giữ 32768 mẫu đầu còn rẻ hơn nữa. Cái giá phải trả về khoảng cách giữa các ô là gì? (d) Đo thời gian của `DFT` với 48000 mẫu và của `Transform` với 65536 mẫu trên máy tính của bạn.
:::

## Lấy mẫu và cửa sổ

::: exercise exr:fft-leak-formula {level=3 kind=derivation}
Lấy âm đơn phức $x_j = e^{2\pi i\kappa j/N}$, với $\kappa$ không phải là số nguyên. (a) Tính tổng @eq:fft-dft như một cấp số nhân, và chứng tỏ rằng $|X_k| = |\sin\pi(k - \kappa)| / |\sin(\pi(k - \kappa)/N)|$. (b) Với $|k - \kappa|$ nhỏ hơn nhiều so với $N$, chứng tỏ rằng $|X_k|/N$ gần bằng @eq:fft-leak. (c) Một hàm sin thực là hai âm đơn như thế, ở $\kappa$ và $-\kappa$. Chứng tỏ rằng âm thứ hai thêm vào một số hạng nhỏ hơn, và dùng điều đó để giải thích vì sao ô 85 của `Example_leakage` cho $4{,}2 \times 10^{-3}$, chứ không phải $6{,}6 \times 10^{-3}$ của riêng @eq:fft-leak.
:::

::: exercise exr:fft-alias-bat {level=2 kind=computation}
Một con dơi kêu ở 25 kHz, và một chiếc điện thoại ghi tiếng kêu ấy ở 44,1 kHz. (a) Theo @eq:fft-alias, tiếng kêu hiện ra ở đâu? (b) Kiểm tra bằng `FFT` với 4096 mẫu. (c) Ở 48 kHz thì nó sẽ hiện ra ở đâu? Chỉ từ phép biến đổi, bạn có biết được tiếng kêu không phải là một âm thanh ở tần số đó không?
:::

::: exercise exr:fft-close-tones {level=2 kind=computation}
Sửa `Example_padding` cho các âm đơn 440 và 443 Hz. (a) Quy tắc của @sec:fft-sampling đòi một bản ghi dài bao nhiêu? (b) Thử 32768 và 65536 mẫu ở 48 kHz, với cửa sổ Hann. Trường hợp nào tách được các âm đơn? (c) Thử 32768 mẫu không có cửa sổ. Bạn thấy gì, và vì sao?
:::
