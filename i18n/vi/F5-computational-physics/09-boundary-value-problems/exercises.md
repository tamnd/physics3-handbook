---
title: Bài tập
source: content/F5-computational-physics/09-boundary-value-problems/exercises.md
source_hash: "63902f6c"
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

## Các giếng

::: exercise exr:bvp-jump-width {level=2 kind=computation}
Trong `Example_tiltedWell` khi không có điện trường, các điểm lưới ở $\pm 1{,}5$ nm nằm trên các thành giếng, nơi chương trình lấy $V = 0$. (a) Giải thích vì sao khi đó lưới thấy một giếng hẹp hơn khoảng $h$. (b) Điều kiện khớp cho $\mathrm{d}E/\mathrm{d}w = -0{,}049$ eV/nm với mức dưới và $-0{,}135$ eV/nm với mức trên. Ước lượng sai số của cả hai mức với $h = 0{,}005$ nm, và so sánh chúng với 0,2 và 0,7 meV của @sec:bvp-eigen. (c) Thay vào đó, cho các điểm trên thành giếng giá trị trung bình $-0{,}25$ eV, và tìm hai mức. Các sai số giảm đi bao nhiêu lần? So sánh với các sai số mà `Example_jump` in ra, chia tỉ lệ theo $h^2$.
:::

::: exercise exr:bvp-harmonic-p4 {level=2 kind=derivation}
(a) Trạng thái kích thích thứ nhất của giếng điều hoà là $\psi_1 = \sqrt 2\,\pi^{-1/4}\,x\,e^{-x^2/2}$. Chứng tỏ rằng $\int\psi_1''^2\,\mathrm{d}x = 15/4$, để @eq:bvp-level-error cho sai số $-5h^2/16$. Bạn cần $\int x^{2k}e^{-x^2}\mathrm{d}x = \sqrt\pi\,(2k - 1)(2k - 3)\cdots 1/2^k$. (b) Sửa `Example_harmonicGrid` để in ra sai số của bốn mức thấp nhất với $h = 0{,}1$ và $0{,}05$, và so sánh chúng với $-(h^2/16)(2n^2 + 2n + 1)$. (c) Bước nào cho mức 3 với sai số dưới $5 \times 10^{-7}$, không dùng bước Richardson?
:::

::: exercise exr:bvp-quartic-scale {level=2 kind=derivation}
(a) Đặt $x = s u$ trong $-\psi'' + \lambda x^4\psi = \varepsilon\psi$, với $s = \lambda^{-1/6}$. Chứng tỏ rằng các mức là $\lambda^{1/3}\varepsilon_n$, trong đó $\varepsilon_n$ là các mức ứng với $\lambda = 1$. (b) Một electron với khối lượng tự do của nó, $\hbar^2/2m = 0{,}0381$ eV nm$^2$, chuyển động trong $V = a x^4$ với $a = 1$ eV/nm$^4$. Tìm hai mức thấp nhất của nó, tính bằng eV, từ các mức của `Example_quartic`. (c) Với $n$ lớn, @eq:bvp-quartic-wkb làm các mức tăng như $(n + \tfrac12)^{4/3}$. So sánh $\varepsilon_3/\varepsilon_2$ với $(3{,}5/2{,}5)^{4/3}$.
:::

::: exercise exr:bvp-spurious-airy {level=3 kind=computation}
Trong `Example_spurious`, hai trạng thái thấp nhất nằm trong góc giữa đầu lưới ở $z_0 = -10$ nm, nơi $\psi = 0$, và thế $V = Fz$ tăng lên từ đó, với $F = 0{,}12$ eV/nm. Góc ấy là một giếng tam giác, có các mức $E_n = Fz_0 + a_n (cF^2)^{1/3}$, với các không điểm $a_1 = 2{,}33811$ và $a_2 = 4{,}08795$ của hàm Airy và $c = 0{,}2117$ eV nm$^2$. (a) Tính cả hai mức và so sánh chúng với $-0{,}8610$ và $-0{,}6073$ eV. (b) Dời đầu lưới tới $-15$ nm, giữ bước 0,005 nm, và tìm bốn giá trị riêng thấp nhất cùng các $\langle z \rangle$ của chúng. Công thức dự đoán được những giá trị nào? (c) Vì sao công thức đúng tốt như vậy, dù giếng vuông chỉ cách đầu lưới 8,5 nm?
:::

## Dầm và thước

::: exercise exr:bvp-beam-roots {level=2 kind=derivation}
(a) Kiểm tra rằng $(\cosh bx - \cos bx)/2b^2$ và $(\sinh bx - \sin bx)/2b^3$ là nghiệm của @eq:bvp-beam với các giá trị đầu của `BeamEnd`, và suy ra @eq:bvp-beam-exact từ các đạo hàm bậc hai và bậc ba của chúng tại $x = 1$. (b) Với $b$ lớn, $\cos b = -1/\cosh b \approx -2e^{-b}$. Đặt $b = (k - \tfrac12)\pi + \epsilon$ và chứng tỏ rằng $\epsilon \approx 2(-1)^{k+1}e^{-(k - 1/2)\pi}$. (c) Tính $\epsilon$ với $k = 3$ và 4 và so sánh với các nghiệm của `Example_beam`.
:::

::: exercise exr:bvp-tuning-fork {level=1 kind=context}
Mỗi nhánh của một âm thoa dao động như một dầm bị kẹp ở chuôi. (a) Một âm thoa thép có các nhánh dày 5,0 mm theo phương chuyển động, với $E = 200$ GPa và $\rho = 7850$ kg/m$^3$. Các nhánh phải dài bao nhiêu để cho 440 Hz? (b) Khi gõ mạnh, âm thoa phát ra một tiếng "keng" cao và ngắn trước âm thuần. Bạn chờ đợi nó ở tần số nào? (c) Vì sao một âm thoa cho nốt thấp hơn có các nhánh dài hơn, và dài hơn bao nhiêu với 220 Hz?
:::

::: exercise exr:bvp-ruler-origin {level=2 kind=computation}
Lấy các số đọc mô phỏng của `Example_rulerLab`. (a) Khớp $1/\sqrt f = L/\sqrt K$, một đường thẳng qua gốc tọa độ, bằng bình phương tối thiểu, và tìm $K$. In ra các phần dư của phép khớp này theo phần trăm với mỗi chiều dài. Chúng cho thấy dạng nào? (b) Dự đoán âm ở $L = 20$ cm từ phép khớp này và từ phép khớp có $\delta$. (c) Một độ lệch kẹp 0,44 cm làm âm ở 20 cm thấp đi bao nhiêu phần trăm? Vì sao ở đó nó ít quan trọng hơn ở 5 cm?
:::
