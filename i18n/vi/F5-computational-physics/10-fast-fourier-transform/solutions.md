---
title: Lời giải
source: content/F5-computational-physics/10-fast-fourier-transform/solutions.md
source_hash: "72643da1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fft-ready
1. $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$ và $\sin\theta = (e^{i\theta} - e^{-i\theta})/2i$.
2. $1$, $-i$, $-1$ và $i$: bốn điểm cách nhau một phần tư vòng trên đường tròn đơn vị, đi theo chiều kim đồng hồ.
3. $(1 - z^N)/(1 - z)$.
4. $\log_2 1024 = 10$, nên nó vừa 102,4 lần.
:::

::: answer chk:fft-dft
1. Các mẫu $1, 0, 0, 0$ cho $X_k = 1$ với mọi $k$: một tiếng tách đơn lẻ chứa mọi tần số như nhau. Các mẫu $1, 1, 1, 1$ cho $4, 0, 0, 0$: một hằng số chỉ chứa tần số 0.
2. 88200 mẫu. Các ô cách nhau $1/T = 0{,}5$ Hz, và ô 1000 là 500 Hz.
3. Theo @eq:fft-real, $X_5 = X_{8-3} = X_3^* = 2 + 5i$.
:::

::: answer chk:fft-fast
1. $0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15$.
2. $2^{19} \times 20 = 1{,}05 \times 10^7$, so với $2^{40} = 1{,}1 \times 10^{12}$ của tổng trực tiếp.
3. $W^0 = 1$, nên $X_0 = a + b$ và $X_1 = a - b$.
:::

::: answer chk:fft-sampling
1. Nó quay $23 - 24 = -1$ vòng mỗi giây: nó có vẻ quay chậm ngược lại, mỗi giây một vòng.
2. $|1000 - 1500| = 500$ Hz.
3. Khoảng $2/(1\ \mathrm{Hz}) = 2$ s.
:::

## Phép biến đổi rời rạc

::: answer exr:fft-predict-check
(a) 1 Hz. (b) Ở 18 kHz, với đủ biên độ của nó. (c) Không: phép biến đổi đã thêm số 0 cho thấy một đỉnh, ở 443,1 Hz. Chỉ 32768 mẫu, 0,68 s, mới tách được các âm đơn.
:::

::: solution exr:fft-predict-check
(a) Theo @eq:fft-freqs khoảng cách là $1/T$, nên 1 s cho 1 Hz bất kể tần số lấy mẫu. Tần số lấy mẫu chỉ quyết định tần số cao nhất, 24 kHz. (b) Theo @eq:fft-alias với $m = 1$, $|30 - 48| = 18$ kHz. (c) Thêm số 0 đặt các ô cách nhau 0,73 Hz, nhưng độ rộng của một đỉnh do 0,085 s âm thanh thật quyết định, khoảng 23 Hz với cửa sổ Hann. Hai âm đơn cách nhau 6 Hz nằm trong một đỉnh.
:::

::: answer exr:fft-hand-four
(a) $X = (0, -2i, 0, 2i)$; các mẫu là $\sin(2\pi j/4)$, một chu kì của một hàm sin. (b) $X_3 = X_1^*$; cả hai vế của đẳng thức Parseval đều bằng 2. (c) `DFT` cho cùng kết quả, với $2 \times 10^{-16}$ ở các phần thực.
:::

::: solution exr:fft-hand-four
(a) Các thừa số $e^{-2\pi i jk/4}$ là $(-i)^{jk}$. $X_0 = 0 + 1 + 0 - 1 = 0$. $X_1 = 1 \cdot (-i) + (-1)(-i)^3 = -i - i = -2i$. $X_2 = 1 \cdot (-1) + (-1)(-1)^3 = 0$. $X_3 = 1 \cdot i + (-1)\,i^3 = 2i$. Một hàm sin biên độ 1 trên ô 1 cho $N/2i = -2i$ ở $k = 1$, như đã tìm được, và biên độ là $2|X_1|/N = 1$. (b) $X_3 = 2i = (-2i)^*$. Ở vế trái của @eq:fft-parseval, $0 + 1 + 0 + 1 = 2$; ở vế phải, $(0 + 4 + 0 + 4)/4 = 2$. (c) Các phần thực $\pm 2{,}4 \times 10^{-16}$ là sai số làm tròn từ các thừa số.
:::

::: answer exr:fft-parseval-proof
(a) Tổng kép theo các mẫu thu gọn lại thành $N\sum_j |x_j|^2$. (b) Mỗi vế bằng $Na^2/2$.
:::

::: solution exr:fft-parseval-proof
(a) $\sum_k X_kX_k^* = \sum_k \sum_j \sum_l x_j x_l^*\, e^{-2\pi i k(j - l)/N} = \sum_j\sum_l x_jx_l^* \sum_k \omega^{k(l - j)}$. Theo @eq:fft-orthogonal tổng cuối bằng $N$ khi $l = j$ và bằng 0 trong các trường hợp khác, nên còn lại $N\sum_j |x_j|^2$. Chia cho $N$. (b) Ở vế trái, $\sum_j a^2\sin^2(2\pi k_0j/N) = Na^2/2$, vì giá trị trung bình của $\sin^2$ trên những chu kì trọn vẹn là $1/2$. Ở vế phải, hai ô $k_0$ và $N - k_0$ mỗi ô chứa $|X| = aN/2$, nên $(2 \cdot a^2N^2/4)/N = Na^2/2$.
:::

::: answer exr:fft-shift
(b) $Y_1 = 8e^{-i\pi/4} = 5{,}657 - 5{,}657i$ và $Y_2 = -i \cdot (-4i) = -4$. (c) `DFT` cho $5{,}6569 - 5{,}6569i$ và $-4{,}0000$.
:::

::: solution exr:fft-shift
(a) $Y_k = \sum_j x_{j-1}W^{jk}$ với $W = e^{-2\pi i/N}$. Đặt $m = j - 1$, tính theo mod $N$: $Y_k = \sum_m x_m W^{(m+1)k} = W^k X_k$, vì $W^{Nk} = 1$ cho phép $m$ chạy qua cùng $N$ giá trị. $|W^k| = 1$, nên độ lớn được giữ nguyên. (b) $W = e^{-i\pi/4}$. $Y_1 = W X_1 = 8(\cos\frac\pi4 - i\sin\frac\pi4) = 4\sqrt2(1 - i)$. $Y_2 = W^2X_2 = (-i)(-4i) = -4$: hàm sin 2 Hz, bị trễ $1/8$ s, tức một phần tư chu kì của nó, đã trở thành một hàm côsin đổi dấu.
:::

::: answer exr:fft-two-real
(b) Cả hai kết quả khớp với `FFT` tới $6 \times 10^{-14}$, so với các ô lớn tới khoảng 100. (c) Một phép biến đổi thay cho hai, khoảng một nửa công.
:::

::: solution exr:fft-two-real
(a) $Z_k = X_k + iY_k$, vì phép biến đổi là tuyến tính. Lấy liên hợp của $Z_{N-k}$ và dùng @eq:fft-real cho $X$ và cho $Y$: $Z_{N-k}^* = X_{N-k}^* - iY_{N-k}^* = X_k - iY_k$. Cộng và trừ hai phương trình. (b) Trong Go:

```go file=examples/F5/fft/fft_test.go region=tworeal
// twoReal returns the transforms of two real lists of the same length, a
// power of 2, from one complex transform (exr:fft-two-real).
func twoReal(x, y []float64) (X, Y []complex128, err error) {
    n := len(x)
    z := make([]complex128, n)
    for j := range z {
        z[j] = complex(x[j], y[j])
    }
    if err := Transform(z, false); err != nil {
        return nil, nil, err
    }
    X, Y = make([]complex128, n), make([]complex128, n)
    for k := range z {
        zc := cmplx.Conj(z[(n-k)%n])
        X[k] = (z[k] + zc) / 2
        Y[k] = (z[k] - zc) / 2i
    }
    return X, Y, nil
}
```

`TestTwoReal` trong `fft_test.go` thử nó trên 1024 số ngẫu nhiên phân bố chuẩn trong mỗi danh sách; các chênh lệch lớn nhất so với `FFT` là $5{,}4 \times 10^{-14}$ và $5{,}9 \times 10^{-14}$. (c) Việc tách kết quả tốn khoảng $N$ phép tính, ít hơn nhiều so với một phép biến đổi.
:::

::: hint exr:fft-two-real
Áp dụng @eq:fft-real cho $X$ và cho $Y$: $X_{N-k}^* = X_k$ và $Y_{N-k}^* = Y_k$. Sau đó lấy liên hợp của $Z_{N-k} = X_{N-k} + iY_{N-k}$.
:::

## Thuật toán nhanh

::: answer exr:fft-trace
(a) Ở vị trí 5. (b) Ba, mỗi tầng một phép. (c) $3 \times 4 = 12 = \frac82\log_2 8$.
:::

::: solution exr:fft-trace
(a) Trong hệ nhị phân 5 là 101, đọc ngược vẫn như vậy. (b) Mỗi tầng kết hợp nó với một bạn đồng hành: trước hết là mẫu 1 (vị trí 4), thành một phép biến đổi 2 mẫu; rồi cặp 3, 7, thành một phép biến đổi 4 mẫu; rồi các mẫu chẵn, thành phép biến đổi 8 mẫu. Mọi đầu ra, kể cả $X_3$, đều phụ thuộc vào mọi mẫu, và mỗi đường đi qua một phép bướm ở mỗi tầng. (c) Mỗi tầng có $N/2 = 4$ phép bướm với một phép nhân mỗi phép. Một số thừa số là 1 hoặc $-i$, mà một chương trình khéo hơn có thể bỏ qua; @eq:fft-cost đếm tất cả.
:::

::: answer exr:fft-inverse-conj
(b) Các mẫu quay trở lại tới $1{,}2 \times 10^{-15}$.
:::

::: solution exr:fft-inverse-conj
(a) Liên hợp của @eq:fft-idft là $x_j^* = \frac1N\sum_k X_k^* e^{-2\pi i jk/N}$, tức là $\frac1N$ nhân với phép biến đổi xuôi của $X^*$. Lấy liên hợp một lần nữa. (b) Biến đổi, lấy liên hợp của mọi ô, biến đổi lần nữa, lấy liên hợp, và chia cho $N$.
:::

::: answer exr:fft-pad-cost
(a) $2{,}3 \times 10^9$. (b) $5{,}2 \times 10^5$. (c) Các ô cách nhau 1,465 Hz thay vì 1 Hz, với $2{,}5 \times 10^5$ phép nhân. (d) Trên máy tính của người viết, FFT của 65536 mẫu mất 6,4 ms; theo @fig:fft-cost tổng trực tiếp của 48000 mẫu sẽ mất khoảng nửa phút.
:::

::: solution exr:fft-pad-cost
(a) $48000^2 = 2{,}30 \times 10^9$. (b) $\frac{65536}{2} \times 16 = 524288$, tức tổng trực tiếp cần gấp 4400 lần. (c) $T = 0{,}683$ s, nên $\Delta f = 1{,}465$ Hz, và phép biến đổi tốn $16384 \times 15 = 245760$ phép nhân. (d) Nhân 0,26 s của 4096 mẫu với $(48000/4096)^2 = 137$: khoảng 35 s, lâu hơn nếu các mảng không còn nằm vừa trong bộ nhớ nhanh hơn.
:::

## Lấy mẫu và cửa sổ

::: answer exr:fft-leak-formula
(c) Âm đơn ở $-\kappa$ thêm vào $2{,}57 \times 10^{-3}$ với pha lệch $16{,}8^\circ$ so với pha ngược lại, nên còn lại khoảng $4{,}2 \times 10^{-3}$.
:::

::: solution exr:fft-leak-formula
(a) $X_k = \sum_j q^j$ với $q = e^{2\pi i(\kappa - k)/N}$, nên $X_k = (1 - q^N)/(1 - q)$. Viết $1 - e^{i\phi} = -2i\,e^{i\phi/2}\sin(\phi/2)$ cho tử số và mẫu số: $|X_k| = |\sin\pi(\kappa - k)|/|\sin(\pi(\kappa - k)/N)|$. (b) Với một góc nhỏ $\sin(\pi u/N) \approx \pi u/N$, điều này cho $|X_k|/N \approx |\sin\pi u|/(\pi|u|)$ với $u = k - \kappa$. Một hàm sin thực biên độ 1 là $(e^{i\theta} - e^{-i\theta})/2i$, nên mỗi âm đơn mang một nửa, và biên độ $2|X_k|/N$ của @sec:fft-dft cho @eq:fft-leak. (c) Âm đơn ở $-\kappa$ được nhìn từ ô $k$ ở khoảng cách $k + \kappa = 122{,}5$ ô, và cho $|\sin\pi u|/(\pi u) = 2{,}57 \times 10^{-3}$. Âm đơn ở $+\kappa$ cho $6{,}64 \times 10^{-3}$. Để cộng chúng, phải giữ các pha. Hàm sin thực cho $X_k = (S_+ - S_-)/(2i)$, với $S_\pm = (1 - e^{\pm 2\pi i\kappa})/(1 - q_\pm)$ và $q_\pm = e^{2\pi i(\pm\kappa - k)/N}$. Cả hai mẫu số đều gần $2\pi i(k \mp \kappa)/N$, cùng dấu. Tử số của $S_-$ bằng $-e^{-2\pi i\kappa}$ nhân với tử số của $S_+$, nên phần thứ hai là phần thứ nhất được quay đi một góc $e^{-2\pi i\kappa}$ và thu nhỏ lại. Ở đây $\kappa = 37{,}547$, và góc quay là 0,547 vòng, tức $196{,}8^\circ$, lệch $16{,}8^\circ$ so với ngược nhau. Hai phần gần như triệt tiêu nhau: $\sqrt{6{,}64^2 + 2{,}57^2 - 2 \times 6{,}64 \times 2{,}57\cos 16{,}8^\circ} = 4{,}24$, theo đơn vị $10^{-3}$. Các mẫu số cũng mang những pha nhỏ, $-2{,}1^\circ$ và $-5{,}4^\circ$. Chúng đưa hai phần lại gần ngược nhau thêm $3{,}3^\circ$ và cho giá trị chính xác $4{,}18 \times 10^{-3}$, tức 4,2 được in ra.
:::

::: hint exr:fft-leak-formula
Tổng $\sum_{j=0}^{N-1} q^j$ bằng $(1 - q^N)/(1 - q)$, và $q^N = e^{2\pi i(\kappa - k)}$. Ở câu (c), viết hàm sin thực thành $(e^{i\theta} - e^{-i\theta})/(2i)$ và để ý thừa số pha mà $q^N$ cho mỗi phần, chứ không chỉ dấu của nó.
:::

::: answer exr:fft-alias-bat
(a) $|25 - 44{,}1| = 19{,}1$ kHz. (b) Đỉnh ở 19100 Hz, biên độ 1,000. (c) Ở 23 kHz. Không: các mẫu của 25 kHz và của tần số chồng phổ của nó là như nhau.
:::

::: solution exr:fft-alias-bat
(a) $25/44{,}1 = 0{,}57$, nên $m = 1$. (b) Các ô cách nhau $44100/4096 = 10{,}77$ Hz, và 19,1 kHz rơi gần như đúng trên ô 1774. (c) $|25 - 48| = 23$ kHz, nằm giữa hai ô, nên ô đỉnh chỉ cho 0,83. Các mẫu giống hệt nhau, nên không chương trình nào phân biệt được tiếng kêu với một âm đơn 19,1 hay 23 kHz. Chỉ bộ lọc đặt trước bộ chuyển đổi, hoặc một bản ghi thứ hai ở tần số lấy mẫu khác, mới làm được. Ở tần số lấy mẫu khác, một âm đơn thật vẫn đứng yên còn một tần số chồng phổ thì dịch đi.
:::

::: answer exr:fft-close-tones
(a) Khoảng $2/(3\ \mathrm{Hz}) = 0{,}67$ s. (b) 32768 mẫu cho thấy một đỉnh, ở 442,4 Hz; 65536 mẫu cho thấy hai đỉnh, ở 440,2 và 443,1 Hz. (c) Không có cửa sổ, 32768 mẫu cho thấy hai đỉnh, ở 439,5 và 443,9 Hz.
:::

::: solution exr:fft-close-tones
(a) Cửa sổ Hann làm một đỉnh rộng khoảng $2/T$. (b) 32768 mẫu kéo dài 0,683 s, vừa đúng giới hạn, và hai đỉnh nhập lại; 65536 mẫu kéo dài 1,37 s. (c) Không có cửa sổ, một đỉnh chỉ rộng khoảng $1/T$, nên các âm đơn tách ra, nhưng mỗi âm bị bao quanh bởi phần rò rỉ chỉ giảm như $1/|k - \kappa|$. Cửa sổ đổi độ sắc lấy độ sạch; phép biến đổi không có cửa sổ là cái sắc hơn trong hai cái khi không có gì lớn nằm gần.
:::
