---
title: Bài tập
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/exercises.md
source_hash: "913b6f40"
translator: agent:m1ch08
reviewed_by: ""
---

## Thuật toán Metropolis-Hastings

::: exercise exr:mcm-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Trong các chuỗi của @fig:mcm-traces, một chuỗi chấp nhận 92,7 phần trăm và một chuỗi khác chấp nhận 21,4 phần trăm. Chuỗi nào nhảy xa hơn tính theo bình phương trung bình, và xa gấp bao nhiêu lần? (b) Xem ô (b) của @fig:mcm-burnin. Năm mươi điểm đầu tiên của mỗi chuỗi có phải là một mẫu của hậu nghiệm không? (c) Trong bảng của @sec:mcm-ensemble, bước nhảy của $j_0$ thay đổi thế nào khi bước vượt quá 0,4 lần bước đầy đủ? Loại bước nào sẽ hợp với thung lũng? (d) Bốn chuỗi của @sec:mcm-convergence xuất phát trong cùng một cực tiểu giả. $\hat R$ của chúng cho $f$ là bao nhiêu, và chúng đã tìm ra hậu nghiệm chưa?
:::

::: exercise exr:mcm-first-steps {level=1 kind=computation}
Chuỗi của `TestPoisson` lấy mẫu $p(\mu) \propto \mu^{12} e^{-\mu}$ từ $\mu = 12$. (a) Đề xuất đầu tiên của nó là 10,658. Hãy tính xác suất của bước chuyển. (b) Chuỗi chuyển đi, và đề xuất thứ hai của nó là 8,004. Hãy tính xác suất của bước chuyển ấy. (c) Đề xuất thứ ba bị từ chối. Điểm thứ ba của chuỗi là gì? (d) Một đề xuất bằng $-1.5$ xuất hiện. Chuỗi làm gì, và vì sao?
:::

::: exercise exr:mcm-repeat {level=2 kind=derivation}
Gọi $a(\theta)$ là xác suất để một bước từ $\theta$ được chấp nhận. (a) Khi chuỗi đã chuyển tới $\theta$, hãy chứng tỏ rằng trung bình nó ở lại đó $1/a(\theta)$ bước. (b) Chuỗi dành một phần $p(\theta)$ số bước của nó ở gần $\theta$. Hãy chứng tỏ rằng các điểm phân biệt của chuỗi, khi bỏ đi các lần lặp lại, tuân theo một mật độ tỉ lệ với $p(\theta)\, a(\theta)$. (c) Với 12 số đếm và bước 4, $a$ bằng 0,58 tại $\mu = 6$, 0,65 tại 12 và 0,68 tại 20. Việc bỏ đi các lần lặp lại dời trung bình về phía nào, và vì sao $a$ nhỏ nhất ở $\mu$ nhỏ?
:::

::: exercise exr:mcm-two-state {level=2 kind=derivation}
Một chuỗi có hai trạng thái với phân bố đích $(\pi_1, \pi_2)$, và đề xuất luôn là trạng thái còn lại. (a) Dùng `Kernel` để viết ma trận $P$ cho $\pi = (0.7, 0.3)$, và kiểm tra cân bằng chi tiết. (b) Hãy chứng tỏ rằng ở mỗi bước, hiệu giữa phân bố của chuỗi và phân bố đích được nhân với $1 - P_{12} - P_{21}$. Hãy tính thừa số ấy. (c) Bây giờ lấy $\pi = (0.5, 0.5)$. Hãy viết $P$, và mô tả chuỗi xuất phát từ trạng thái 1. Phân bố đích có dừng không? Chuỗi có đạt tới nó không?
:::

::: exercise exr:mcm-hastings-factor {level=2 kind=derivation}
Đề xuất $\mu' = \mu\, e^{s z}$, với $z$ rút từ $N(0, 1)$, làm cho $\ln \mu'$ phân bố Gauss quanh $\ln \mu$ với độ rộng $s$. (a) Dùng @eq:prb-density-change để viết mật độ $q(\mu' \mid \mu)$. (b) Hãy chứng tỏ rằng $q(\mu \mid \mu')/q(\mu' \mid \mu) = \mu'/\mu$. (c) Một chuỗi bỏ qua hệ số này. Hãy chứng tỏ rằng nó có cân bằng chi tiết với phân bố đích $p(\mu)/\mu$. (d) Với 12 số đếm và một tiên nghiệm phẳng, trung bình của phân bố đích ấy là bao nhiêu?
:::

::: exercise exr:mcm-cost {level=1 kind=computation}
Một lưới 100 ô mỗi trục cần $100^d$ lần tính cho $d$ tham số. Giả sử một chuỗi Metropolis cần $50\,000\, d$ bước cho cùng hậu nghiệm ấy, mỗi bước một lần tính. (a) Với $d = 2$, cách nào rẻ hơn, và chi phí của nó bằng mấy phần của cách kia? (b) Từ $d$ bằng bao nhiêu thì chuỗi rẻ hơn? (c) Với $d = 20$, ở mức một micrô giây cho mỗi lần tính, mỗi cách mất bao lâu?
:::

## Điều chỉnh một chuỗi

::: exercise exr:mcm-rate {level=3 kind=derivation}
Hãy suy ra @eq:mcm-rate. Phân bố đích là $p = N(0, 1)$ và bước là $\theta' = \theta + s z$. (a) Viết tỉ lệ chấp nhận trung bình dưới dạng một tích phân kép của $p(\theta)\, q(\theta' \mid \theta) \min[1, p(\theta')/p(\theta)]$. Hãy chứng tỏ rằng nó bằng $\iint q \min[p(\theta), p(\theta')]$. Rồi dùng tính đối xứng của $q$ để chứng tỏ rằng nó bằng hai lần xác suất để $|\theta'| < |\theta|$, với $\theta$ rút từ $p$. (b) Viết $\theta'^2 - \theta^2 = u v$ với $u = s z$ và $v = 2\theta + s z$. Hãy tìm phương sai của $u$ và $v$ cùng hệ số tương quan $\rho$ của chúng. (c) Hai biến Gauss có trung bình 0 và hệ số tương quan $\rho$ cùng dấu với xác suất $\tfrac12 + \arcsin(\rho)/\pi$. Hãy chứng tỏ rằng $a(s) = 1 - (2/\pi) \arctan(s/2) = (2/\pi) \arctan(2/s)$.
:::

::: exercise exr:mcm-tilt {level=2 kind=derivation}
Một hậu nghiệm có dạng Gauss với trung bình $m$ và ma trận hiệp phương sai $\Sigma = L L^\mathsf{T}$. Một chuỗi đề xuất $\theta' = \theta + s L z$, với $z$ rút từ $N(0, 1)$ ở mỗi tọa độ. (a) Đổi biến sang $u = L^{-1}(\theta - m)$. Hãy chứng tỏ rằng phân bố đích trở thành $N(0, 1)$ ở mỗi tọa độ của $u$, và đề xuất trở thành $u' = u + s z$. (b) Từ đó kết luận rằng tỉ lệ chấp nhận không phụ thuộc vào hệ số tương quan. (c) Với hai tham số và $s = 2.38/\sqrt{2}$, bạn chờ đợi tỉ lệ nào, theo ô (b) của @fig:mcm-accept? Hãy so nó với 21,4 phần trăm của chuỗi trên các siêu tân tinh.
:::

::: exercise exr:mcm-burnin-level {level=2 kind=computation}
Với một hậu nghiệm Gauss của $d$ tham số, $\ln p - \ln p_\mathrm{max} = -\chi^2/2$, trong đó $\chi^2$ tuân theo phân bố khi bình phương với $d$ bậc tự do. (a) Hãy tìm trung bình và độ lệch chuẩn của $\ln p - \ln p_\mathrm{max}$. (b) Với $d = 2$, hai chuỗi của @fig:mcm-burnin có trung bình $-0.87$ và $-0.83$ trên 151 bước từ 150 tới 300. Hãy so chúng với (a), trước hết như thể các điểm là độc lập. (c) Vì sao các chênh lệch ấy không đáng lo?
:::

::: exercise exr:mcm-moving {level=1 kind=context}
Trong hình chuyển động @fig:mcm-chain, hãy đặt hệ số tương quan bằng 0,99. (a) Với bước 1, chuỗi chấp nhận 11,8 phần trăm, và với bước 0,3 nó chấp nhận 35,8 phần trăm. Vì sao bước phải ngắn hơn khi hệ số tương quan mạnh hơn? (b) Hãy tính bề rộng của phân bố đích theo chiều ngang của elip, $\sqrt{1 - r^2}$, với $r = 0.9$ và $r = 0.99$. (c) Ở bước 0,3, phần hiển thị cho độ lệch chuẩn của $x$ bằng 0,71, dù phân bố đích có độ lệch chuẩn 1. Điều đó nói gì về 1000 bước?
:::

## Một tập hợp người đi

::: exercise exr:mcm-zdraw {level=1 kind=computation}
(a) Với $g(z) \propto 1/\sqrt{z}$ trên $[1/a, a]$, hãy tìm hằng số làm cho diện tích bằng 1. (b) Hãy chứng tỏ rằng $z = u^2/a$, với $u$ phân bố đều trên $[1, a]$, có mật độ $g$. (c) Với $a = 2$, hãy tìm trung bình và trung vị của $z$.
:::

::: exercise exr:mcm-zfactor {level=3 kind=derivation}
Hãy chứng tỏ rằng bước kéo giãn có cân bằng chi tiết với thừa số $z^{d-1}$. Đặt $r = |x_k - x_j|$. (a) Đề xuất đặt xác suất $g(z)\, \mathrm{d}z$ lên một điểm cách $x_j$ một khoảng $zr$ trên tia đi qua $x_k$. Trong tọa độ cực quanh $x_j$, phần tử thể tích là $\rho^{d-1}\, \mathrm{d}\rho\, \mathrm{d}\Omega$. Hãy chứng tỏ rằng mật độ của đề xuất trong $d$ chiều tỉ lệ với $g(z)/(r^d z^{d-1})$. (b) Bước quay lại từ $y$ về $x_k$ dùng cùng $x_j$ và thừa số $1/z$. Hãy chứng tỏ rằng $g(1/z) = z\, g(z)$, và tỉ số của hai mật độ đề xuất bằng $z^{d-1}$. (c) Từ @eq:mcm-hastings, hãy kết luận @eq:mcm-stretch-accept.
:::

::: exercise exr:mcm-line {level=2 kind=context}
(a) Ba người đi trong ba chiều cùng xuất phát trên mặt phẳng $j_0 = 1$. Hãy chứng tỏ rằng không bước kéo giãn nào đưa được một người đi ra khỏi mặt phẳng ấy. (b) Những người đi của `TestJerk` xuất phát với các độ trải 0,01, 0,03 và 0,1 quanh $(0.03, -0.45, 1)$. Vì sao một độ trải nhỏ như thế không gây hại? (c) Vì sao về nguyên tắc $K$ người đi với $K$ lớn hơn $d$ là đủ, và vì sao $2d$ là mức tối thiểu an toàn hơn?
:::

::: exercise exr:mcm-per-eval {level=1 kind=computation}
Dùng các con số của @sec:mcm-ensemble. (a) Phương sai của $j_0$ là $0.78^2$. Trung bình, chuỗi Metropolis tốt nhất cần bao nhiêu lần tính để đi xa chừng ấy tính theo bình phương trung bình? Một người đi của tập hợp cần bao nhiêu lượt, đó là bao nhiêu lần tính, và cái giá cho mỗi người đi là bao nhiêu? (b) Tập hợp đã chạy 2000 lượt của 32 người đi, và bỏ đi 250 lượt. Còn lại bao nhiêu điểm, và bao nhiêu điểm được vẽ trong ô (a) của @fig:mcm-valley, nơi giữ lại một lượt trong mỗi mười lượt?
:::

## Monte Carlo Hamilton

::: exercise exr:mcm-leapfrog-exact {level=2 kind=derivation}
Hãy chứng tỏ rằng bước chấp nhận của @eq:mcm-hmc-accept làm cho Monte Carlo Hamilton chính xác. (a) Một nửa cú hích làm $\phi$ thay đổi một lượng chỉ phụ thuộc vào $\theta$. Một bước trôi làm $\theta$ thay đổi một lượng chỉ phụ thuộc vào $\phi$. Hãy chứng tỏ rằng định thức Jacobi của mỗi ánh xạ bằng 1, để $L$ bước nhảy cóc giữ nguyên thể tích của không gian pha. (b) Chạy $L$ bước từ $(\theta, \phi)$ tới $(\theta', \phi')$, đảo dấu động lượng, rồi chạy thêm $L$ bước. Hãy chứng tỏ rằng bạn quay về $(\theta, -\phi)$. (c) Ghép ánh xạ với phép đảo dấu động lượng ở cuối nó. Hãy chứng tỏ rằng đề xuất này là nghịch đảo của chính nó và giữ nguyên thể tích, rồi từ @eq:mcm-hastings suy ra rằng xác suất chấp nhận là $\min(1, e^{-\Delta H})$.
:::

::: exercise exr:mcm-hmc-period {level=2 kind=computation}
Trên phân bố đích chuẩn tắc, bước nhảy cóc cỡ $\epsilon$ cho $\theta_n = \theta_0 \cos n\vartheta + (\epsilon \phi_0/\sin\vartheta) \sin n\vartheta$, với $\cos\vartheta = 1 - \epsilon^2/2$. (a) Kiểm tra công thức với $n = 1$. (b) Với $\epsilon = 0.3$, hãy tìm $\vartheta$. Với $\theta_0$ và $\phi_0$ rút từ $N(0, 1)$, hãy tìm trung bình của $(\theta_L - \theta_0)^2$ khi $L = 10$ và $L = 20$. (c) Mỗi quỹ đạo tốn $L + 1$ lần tính. Hãy so bước nhảy cho mỗi lần tính với bảng của @sec:mcm-hamiltonian. Vì sao hai giá trị ứng với $L = 10$ trong bảng ấy chênh nhau 15 phần trăm?
:::

::: exercise exr:mcm-hmc-ridge {level=2 kind=computation}
Trên hình sin tắt dần của @sec:mcm-convergence, cực tiểu giả ở 3,47 Hz có $\chi^2 = 2419.2$, còn sống núi ở 3,18 Hz có $\chi^2 = 2430.7$. (a) Một chuỗi phải leo bao nhiêu đơn vị của $U$ để vượt sống núi? (b) Trong hai chiều, động năng $\tfrac12(\phi_1^2 + \phi_2^2)$ của một động lượng mới rút có mật độ $e^{-K}$. Xác suất để nó vượt độ cao ở (a) là bao nhiêu? (c) Một chuỗi Hamilton có thể rời cực tiểu giả trong 10 000 quỹ đạo không? Câu (b) đã bỏ qua điều gì? (d) Từ cực tiểu ở 4,18 Hz, với $\chi^2 = 2403.9$, sống núi ở 3,83 Hz có $\chi^2 = 2436.0$. Hãy làm lại (a) và (b).
:::

## Chuỗi đã hội tụ chưa?

::: exercise exr:mcm-rhat-two {level=2 kind=derivation}
Hai chuỗi, mỗi chuỗi gồm $n$ điểm độc lập, lấy mẫu các phân bố chuẩn có cùng phương sai $\sigma^2$. (a) Cả hai có trung bình $\mu$. Hãy chứng tỏ rằng $W$ và $B$ đều có kì vọng gần bằng $\sigma^2$, nên $\hat R$ gần bằng 1. (b) Nếu các trung bình của chúng là $\mu \pm \delta$, hãy chứng tỏ rằng khi $n$ lớn, $B$ gần bằng $2 n \delta^2$ và $\hat R^2$ gần bằng $1 + 2\delta^2/\sigma^2$. (c) Hãy tìm $\hat R$ khi $\delta = \sigma/2$ và khi $\delta = 0.05\sigma$. Ngưỡng 1,01 bắt được trường hợp nào?
:::

::: exercise exr:mcm-rhat-ring {level=1 kind=computation}
Bốn chuỗi của @sec:mcm-convergence có các tần số trung bình 2,0073; 2,0074; 3,4713 và 4,1825 Hz, và $\hat R = 33.05$. (a) Hãy tính phương sai của bốn trung bình. (b) Khi $n$ lớn, $\hat R^2 - 1$ gần bằng phương sai ấy chia cho $W$. Hãy ước lượng $W$ và căn bậc hai của nó. (c) Hai chuỗi ở đỉnh thật có độ lệch chuẩn 0,005 Hz. Những chuỗi nào quyết định $W$?
:::

## Thực hành: hằng số Hubble và mật độ vật chất

::: exercise exr:mcm-lab-low-z {level=2 kind=derivation}
Hãy khai triển @eq:mcm-lcdm khi $z$ nhỏ. (a) Chứng tỏ rằng $1/E(z) = 1 - \tfrac32 \Omega_m z + O(z^2)$. (b) Chứng tỏ rằng $d_L = (cz/H_0)[1 + (1 - \tfrac34 \Omega_m) z + O(z^2)]$. (c) So sánh với @eq:bay-dl và chứng tỏ rằng $q_0 = \tfrac32 \Omega_m - 1$.
:::

::: exercise exr:mcm-lab-cost {level=1 kind=computation}
Bài thực hành tốn 256 000 lần tính hậu nghiệm. (a) Mỗi lần tính cần $n^2$ phép nhân cho $n$ môđun. Với một nanô giây cho mỗi phép nhân, các phép nhân mất bao lâu với 1829 siêu tân tinh và với 20 nút? (b) `MuFlat` tính 9 giá trị của $1/E$ cho mỗi nút: quy tắc Simpson trên 8 khoảng chia. Bài thực hành tính tất cả bao nhiêu giá trị của $1/E$? (c) Vì sao nghịch đảo của ma trận hiệp phương sai được tính một lần, bên ngoài hậu nghiệm?
:::

::: exercise exr:mcm-lab-tension {level=1 kind=computation}
Planck cho $\Omega_m = 0.315 \pm 0.007$. (a) Hãy tìm hiệu giữa giá trị $0.3529 \pm 0.0168$ của bài thực hành và Planck, tính theo độ lệch chuẩn kết hợp. (b) Làm lại với phép khớp bỏ qua các sai số hệ thống, $0.3635 \pm 0.0114$. (c) Một báo cáo bỏ qua ma trận hiệp phương sai của DES sẽ khẳng định điều gì?
:::
