---
title: Bài tập
source: content/F5-computational-physics/09-boundary-value-problems/exercises.md
source_hash: "6f2c6072"
translator: agent
reviewed_by: ""
---

## Phương pháp bắn

::: exercise exr:bvp-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Trong 10 giá trị riêng của hộp trên 10 điểm, có bao nhiêu giá trị nằm trong khoảng 10 phần trăm quanh các mức thật? Dùng các tỉ số mà `Example_box` in ra. (b) Khi bước giảm một nửa thì sai số của mức thấp nhất giảm đi bao nhiêu lần? Đọc nó từ `Example_boxError`. (c) Phương pháp bắn có tìm được các mức của giếng điều hoà đến chín chữ số không, dù các độ lệch lớn tới hàng triệu? `Example_harmonicShoot` tìm được gì?
:::

::: exercise exr:bvp-cable-parabola {level=1 kind=derivation}
(a) Thay $\sqrt{1 + y'^2}$ bằng 1 trong @eq:bvp-cable. Giải phương trình với $y(0) = 0$ và $y'(0) = s$, và chứng tỏ rằng độ lệch là $m(s) = sL + kL^2/2$, tuyến tính đúng theo $s$. (b) Chứng tỏ rằng khi đó một bước dây cung từ hai giá trị đoán bất kì cho $s = -kL/2$. Tìm giá trị ấy cho sợi cáp của @fig:bvp-cable. (c) So sánh nó với hệ số góc $-0{,}100167$ của phương trình đầy đủ, và với bước dây cung đầu tiên $-0{,}10066$ của `Example_cable`. Điều gì đẩy bước dây cung đầu tiên ra khỏi nghiệm?
:::

::: exercise exr:bvp-harmonic-steps {level=2 kind=computation}
`Example_harmonicShoot` tìm được các mức 1,000000000, 3,000000002, 5,000000007 và 7,000000018 của giếng điều hoà, mà các mức đúng là những số nguyên lẻ. (a) Chạy nó với 2400 bước thay cho 1200, và in ra mười chữ số thập phân. Các sai số thay đổi thế nào? (b) Chạy lại từ $-7$ đến 7, với 1400 bước, để bước vẫn là 0,01. (c) Kết quả của bạn chỉ về nguồn sai số nào, các bước Runge-Kutta hay việc bắt đầu ở một khoảng cách hữu hạn? Vì sao các sai số tăng theo $\varepsilon$?
:::

::: exercise exr:bvp-half-well {level=2 kind=computation}
Giếng điều hoà đối xứng, nên mỗi hàm sóng là chẵn hoặc lẻ. Một hàm chẵn có $\psi'(0) = 0$, và một hàm lẻ có $\psi(0) = 0$. (a) Bắn từ $x = 0$ đến 6 trong 600 bước, với $\psi(0) = 1$ và $\psi'(0) = 0$, và dùng `Levels` tìm mọi năng lượng dưới 8 mà ở đó $\psi(6)$ đổi dấu. (b) Làm như thế với $\psi(0) = 0$ và $\psi'(0) = 1$. (c) So sánh cả hai danh sách với các mức của `Example_harmonicShoot`. Mỗi phát bắn tiết kiệm được bao nhiêu công?
:::

## Sai phân hữu hạn

::: exercise exr:bvp-fin-heat {level=2 kind=computation}
Nhiệt mà thanh của @eq:bvp-fin truyền cho không khí phải đi vào qua chân thanh. (a) Từ @eq:bvp-fin-exact, chứng tỏ rằng nhiệt ấy là $kA\mu\theta_\mathrm{b}\tanh\mu L$, và nó bằng 0,304090 W với thanh của `Example_fin`. (b) Từ lưới có $n$ khoảng, hãy ước lượng nó theo hai cách. Trước hết lấy sai phân một phía $kA(\theta_0 - \theta_1)/h$ ở chân thanh. Sau đó cộng phần nhiệt mà bề mặt truyền cho không khí, $\alpha P\theta$ dọc theo thanh, bằng quy tắc hình thang. Làm với $n = 5$, 10 và 20. (c) Ước lượng nào có sai số cỡ $h$, và ước lượng nào có sai số cỡ $h^2$?
:::

::: exercise exr:bvp-fin-tip {level=2 kind=derivation}
Một đầu mút thật cũng truyền một ít nhiệt cho không khí: $-k\theta'(L) = \alpha\,\theta(L)$. (a) Chứng tỏ rằng khi đó nghiệm đúng có $\theta(L) = \theta_\mathrm{b}/(\cosh\mu L + (\alpha/k\mu)\sinh\mu L)$, và tính giá trị ấy cho thanh của `Example_fin`. (b) Viết điều kiện bằng sai phân trung tâm và một điểm ảo. Chứng tỏ rằng hàng cuối trở thành $2\theta_{n-1} - (2 + \mu^2h^2 + 2h\alpha/k)\,\theta_n = 0$. (c) Sửa `Fin` và tìm nhiệt độ đầu mút với $n = 5$, 10, 20 và 40. Sai số có còn cỡ $h^2$ không? Đầu mút này lạnh hơn một đầu mút cách nhiệt bao nhiêu?
:::

::: exercise exr:bvp-fin-march {level=3 kind=computation}
Sai số làm tròn của @sec:bvp-differences đến từ việc lưu số $2 + \mu^2h^2$. Đây là một cách tránh nó. (a) Đặt $\delta_i = \theta_i - \theta_{i-1}$. Chứng tỏ rằng @eq:bvp-fin-row nói $\delta_i = \delta_{i+1} - \mu^2h^2\,\theta_i$, và điểm ảo cho $\delta_n = -\mu^2h^2\,\theta_n/2$. (b) Các hàng là tuyến tính. Vậy hãy bắt đầu ở đầu mút với $\theta_n = 1$, đi dần về chân thanh, rồi nhân mọi giá trị với $\theta_\mathrm{b}/\theta_0$. Lập trình cách này. (c) Tìm sai số của đầu mút với $n = 10$ đến $10^6$, với $\mu^2 = 40$ trên mỗi m$^2$, và so sánh với `Example_finRounding`. Vì sao bây giờ không chữ số nào của $\mu^2h^2$ bị mất? (d) Cách đi dần này là bắn từ đầu mút. Vì sao nó không bị một nghiệm tăng nhanh làm hỏng, như ở giếng điều hoà?
:::

## Giá trị riêng

::: exercise exr:bvp-count-hand {level=1 kind=computation}
Lấy ma trận cỡ 3 có 2 trên đường chéo và $-1$ ở hai bên, với các giá trị riêng 0,59, 2 và 3,41. (a) Đếm các phần tử trụ âm của nó tại $x = 3{,}5$. (b) Tại $x = 2$ phần tử trụ đầu tiên bằng không. Làm theo `Count`, hàm thay nó bằng $10^{-300}$, và tìm số đếm. Nó đếm những giá trị riêng nào? (c) Quy tắc Gershgorin cho khoảng chứa từ 0 đến 4. Làm bằng tay ba bước chia đôi cho giá trị riêng thấp nhất.
:::

::: exercise exr:bvp-points-per-wave {level=2 kind=derivation}
(a) Đặt $p = 2/(kh)$ là số bước trong một bước sóng của mức $k$ của hộp. Từ @eq:bvp-box-exact, chứng tỏ rằng tỉ số giữa giá trị riêng của lưới và giá trị thật là $(\sin z/z)^2$ với $z = \pi/p$. (b) Cần bao nhiêu bước trên một bước sóng để một mức sai không quá 1 phần trăm? Không quá 0,1 phần trăm? (c) Những mức nào của hộp trên 10 điểm sai không quá 1 phần trăm? (d) Một lưới 1000 điểm cho một hộp: bạn có thể tin nó đến 1 phần trăm cho tới mức nào?
:::

::: exercise exr:bvp-well-walls {level=2 kind=computation}
Trong `Example_tiltedWell` lưới kết thúc ở $\pm 10$ nm, nơi $\psi = 0$. (a) Dời hai đầu ra $\pm 15$ nm và giữ bước 0,005 nm, với 5999 điểm. Tìm ba giá trị riêng thấp nhất trong điện trường 1,2 MV/cm. (b) Giá trị nào giữ nguyên, và giá trị nào dịch chuyển? (c) Giả sử giá trị dịch chuyển hành xử như một mức của một hộp rộng bằng lưới, tức tỉ lệ nghịch với bình phương độ rộng. Hãy ước lượng giá trị mới của nó, rồi so sánh.
:::

::: exercise exr:bvp-red-shift {level=1 kind=context}
Trong điện trường 1,2 MV/cm, mức thấp của electron hạ xuống 16,8 meV. (a) Tìm năng lượng của một photon 450 nm, với $hc = 1239{,}84$ eV nm. (b) Hạ nó xuống 16,8 meV và tìm bước sóng mới. Ánh sáng đã dịch đi bao nhiêu nanômét? (c) Lỗ trống trong giếng của nó cũng dịch chuyển. Độ dịch của nó cộng thêm vào độ dịch của electron hay trừ bớt đi? Dùng hình ảnh điện trường đẩy hai hạt về hai phía ngược nhau của giếng.
:::
