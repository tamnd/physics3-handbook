---
title: Bài tập
source: content/F5-computational-physics/02-numbers-in-a-computer/exercises.md
source_hash: "e995f08a"
translator: agent
reviewed_by: ""
---

## Số nguyên và số dấu phẩy động

::: exercise exr:flt-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Một chương trình được gì khi cộng 0,1 vào một tổng mười lần, bắt đầu từ 0? (b) Sai số của một tổng một triệu số gần 0,5 bằng `float64` lớn cỡ nào, và ước lượng nào của @sec:flt-roundoff cho ra nó? (c) Nên cộng các số hạng của $\sum 1/k^2$ theo thứ tự nào, và vì sao?
:::

::: exercise exr:flt-clocks {level=1 kind=computation}
Nhiều máy tính nhỏ đếm số mili giây kể từ khi được bật trong một `uint32`. (a) Sau bao nhiêu ngày thì số đếm quay vòng? (b) Một số đếm giây có dấu kể từ ngày 1 tháng 1 năm 1970 trong 32 bit quay vòng vào ngày 19 tháng 1 năm 2038. Một số đếm không dấu 32 bit sẽ quay vòng vào ngày nào? (c) Một chương trình lưu tốc độ theo xentimét trên giây trong một `int16`. Tốc độ lớn nhất nó chứa được là bao nhiêu? Nó có chứa được tốc độ âm thanh trong không khí, 343 m/s, không?
:::

::: exercise exr:flt-fields {level=1 kind=computation}
Tìm bằng tay bit dấu, trường số mũ $e$ và phần phân số trong hệ mười sáu của ba số `float64`: 1, $-0{,}75$ và $10^8$. Sau đó kiểm tra chúng bằng `Parts`. Vì sao mỗi phần phân số kết thúc bằng một dãy chữ số không?
:::

::: exercise exr:flt-third {level=2 kind=computation}
(a) Tìm trường số mũ và phần phân số của số `float64` gần 1/3 nhất. Nó được làm tròn lên hay xuống? (b) Chứng tỏ rằng số được lưu là $\tfrac13 (1 - 2^{-54})$, và nêu sai số tương đối của nó dưới dạng một bội của $\epsilon_\mathrm{m}$. (c) Trong Go, với `x := 1.0 / 3`, phép thử `3*x == 1` cho kết quả đúng. Tìm tích chính xác của 3 với số được lưu, và dùng quy tắc của @sec:flt-floats để giải thích vì sao tích đã làm tròn bằng 1.
:::

::: exercise exr:flt-physics-gaps {level=1 kind=computation}
(a) Tìm khoảng cách giữa các số `float64` lân cận gần mỗi độ lớn trong ba độ lớn sau. Đó là bán kính Trái Đất, $6{,}371 \times 10^{6}$ m; đơn vị thiên văn, $1{,}496 \times 10^{11}$ m; và tuổi của vũ trụ, $4{,}355 \times 10^{17}$ s. (b) Tìm các khoảng cách đó cho `float32`. (c) Một chương trình lưu vị trí của Trái Đất trên quỹ đạo theo mét tính từ Mặt Trời. Nó có dùng được `float32` không nếu vị trí phải đúng tới 1 km?
:::

## Sai số làm tròn

::: exercise exr:flt-kahan-toy {level=1 kind=computation}
Một máy tính thập phân giữ 4 chữ số có nghĩa và làm tròn tới số gần nhất. Nó cộng 1000; 0,4; 0,4 và 0,4. (a) Tổng thường cho kết quả gì? (b) Theo dõi tổng Kahan từng bước, với $y$, $t$, $c$ và $s$ sau mỗi số hạng. Nó cho kết quả gì? (c) So cả hai với tổng chính xác làm tròn tới 4 chữ số.
:::

::: exercise exr:flt-harmonic {level=2 kind=computation}
Sửa `Basel32` để nó cộng $1/k$ thay vì $1/k^2$, theo chiều xuôi bằng `float32`. Tổng riêng chính xác gần bằng $\ln k + 0{,}5772$. (a) Gần $k = 2 \times 10^{6}$, tổng nằm giữa hai lũy thừa nào của 2? Từ $k$ nào trở đi thì $1/k$ nhỏ hơn nửa khoảng cách ở đó? (b) Chạy vòng lặp cho tới khi tổng ngừng thay đổi. Nó dừng ở $k$ nào, và ở giá trị nào? So với $\ln k + 0{,}5772$. (c) Ước lượng xem cùng tổng đó bằng `float64` sẽ dừng ở đâu, và mất bao lâu để tới đó với $10^{9}$ phép cộng mỗi giây.
:::

::: exercise exr:flt-walk-ratio {level=2 kind=derivation}
Lấy $n$ số hạng đều bằng $\bar x > 0$, và lấy mỗi khoảng cách bằng $\epsilon_\mathrm{m} \hat S_k$, đầu trên của @eq:flt-gap. (a) Chứng tỏ rằng cận của @eq:flt-sum-bound gần bằng $\epsilon_\mathrm{m} n^2 \bar x/4$ khi $n$ lớn. (b) Chứng tỏ rằng ước lượng của @eq:flt-walk gần bằng $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) Tìm tỉ số của hai đại lượng đó. Vì sao nó không phụ thuộc vào độ lớn của các khoảng cách? So sánh nó với $n = 10^6$ với tỉ số giữa cận và ước lượng trong @sec:flt-roundoff.
:::

## Sự triệt tiêu và đơn vị rút gọn

::: exercise exr:flt-expm1 {level=2 kind=computation}
Định luật Planck và tiếng ồn nhiệt của một điện trở đều chứa $e^x - 1$, với $x = h\nu/k_\mathrm{B}T$, và $x$ có thể rất nhỏ. (a) In `math.Exp(x) - 1` và `math.Expm1(x)` với $x = 10^{-5}$, $10^{-10}$ và $10^{-12}$, rồi tìm sai số tương đối của mỗi dạng so với $x + x^2/2 + x^3/6$. (b) Giải thích sai số của dạng thứ nhất bằng @eq:flt-diff, giả sử `math.Exp` được làm tròn đúng. (c) Công suất tiếng ồn của một điện trở trên một đơn vị băng thông là $h\nu/(e^x - 1)$, tiến tới $k_\mathrm{B}T$ khi $x$ nhỏ. Tìm $x$ ở 300 K và 1 kHz, rồi chặn sai số tương đối của công suất tiếng ồn tính bằng `math.Exp`.
:::

::: exercise exr:flt-variance {level=2 kind=computation}
Một máy đếm đọc tần số của một bộ dao động ba lần: $1{,}7 \times 10^{9}$ Hz cộng 0,1; 0,2 và 0,4 Hz. (a) Tính phương sai bằng `float64` theo công thức một lượt $s^2 = (\sum x_k^2 - (\sum x_k)^2/n)/(n - 1)$, cộng theo thứ tự đã cho. (b) Tính lại bằng công thức hai lượt: trước hết tìm trung bình $\bar x$, rồi cộng các $(x_k - \bar x)^2$. (c) Giải thích kết quả của (a) bằng khoảng cách của `float64` gần $\sum x_k^2$. (d) Chứng tỏ rằng công thức một lượt áp dụng cho $x_k - x_1$ cho cùng phương sai như (b), và nói vì sao.
:::

::: exercise exr:flt-reduced-oscillator {level=1 kind=derivation}
Một vật khối lượng $m$ gắn vào lò xo độ cứng $k$, với hệ số cản $b$, tuân theo $m\ddot x + b\dot x + kx = 0$. (a) Đo thời gian bằng đơn vị $\sqrt{m/k}$ và độ dài bằng đơn vị độ dời ban đầu $x_0$. Chứng tỏ rằng phương trình trở thành $\tilde x'' + 2\zeta \tilde x' + \tilde x = 0$, với $\zeta = b/(2\sqrt{mk})$, và $\tilde x(0) = 1$. (b) Nếu vật bắt đầu từ trạng thái nghỉ thì còn lại bao nhiêu tham số? (c) Tìm đơn vị thời gian và $\zeta$ với $m = 0{,}2$ kg, $k = 50$ N/m và $b = 0{,}3$ kg/s. Một lần chạy dài 100 đơn vị thời gian kéo dài bao nhiêu giây?
:::

::: exercise exr:flt-argon-state {level=1 kind=computation}
Argon lỏng sôi ở 87,3 K dưới áp suất một atmôtphe, khi đó khối lượng riêng của nó là 1395,4 kg/m³. Lấy $\varepsilon/k_\mathrm{B} = 120$ K, $\sigma = 0{,}34$ nm và $m = 39{,}948$ u, với $1\ \mathrm{u} = 1{,}66053906660 \times 10^{-27}$ kg. (a) Cho nhiệt độ rút gọn $T^* = k_\mathrm{B}T/\varepsilon$. (b) Cho mật độ hạt $n$ và mật độ rút gọn $\rho^* = n\sigma^3$. (c) Khoảng cách trung bình $n^{-1/3}$ giữa hai nguyên tử lân cận, tính theo đơn vị $\sigma$, là bao nhiêu? So nó với cực tiểu của thế năng, $2^{1/6}$.
:::

::: exercise exr:flt-clock-fix {level=2 kind=computation}
(a) Sửa `Clock` để nó trả về thêm `float64(n) * 0.1` như một đồng hồ thứ năm. Tìm độ lớn lớn nhất của sai số của nó qua mọi nhịp trong 100 giờ, nhịp mà tại đó nó xảy ra, và sai số tại 100 giờ. Giải thích độ lớn ấy bằng các khoảng cách của `float64`. (b) Thanh ghi của Patriot cắt 1/10 sau 23 chữ số nhị phân. Nó cần bao nhiêu chữ số sau dấu phẩy để giữ độ trôi dưới 1 ms sau 100 giờ? Dùng `ChoppedTenth`, và lưu ý rằng không phải chữ số nào được thêm vào cũng làm phần bị bỏ nhỏ đi.
:::
