---
title: Bài tập
source: content/F5-computational-physics/03-roots-and-minima/exercises.md
source_hash: "9924c08f"
translator: agent
reviewed_by: ""
---

## Phương pháp chia đôi

::: exercise exr:rts-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Cần bao nhiêu lần chia đôi để thu một khoảng chứa nghiệm dài $\pi$ xuống còn $10^{-12}$? (b) Một phương pháp tăng gấp đôi số chữ số đúng sau mỗi bước, bắt đầu với một chữ số. Nó cần bao nhiêu bước để có 15 chữ số? (c) Phương pháp Newton có thể nhảy qua lại mãi giữa hai điểm không? Hãy nêu ví dụ của @sec:rts-newton.
:::

::: exercise exr:rts-steps {level=1 kind=computation}
(a) Một nghiệm nằm trong $[0; 100]$, và bạn muốn có một khoảng chứa nghiệm dài không quá $5 \times 10^{-5}$. Phương pháp chia đôi cần bao nhiêu lần chia đôi? Nếu mỗi lần tính $f$ là một mô phỏng chạy mất một giờ, thì cuộc tìm kiếm kéo dài bao lâu, tính cả hai đầu mút? (b) Một nghiệm gần $10^{6}$ nằm trong $[0; 2 \times 10^{6}]$. Hãy tìm khoảng cách giữa các số `float64` kề nhau gần $10^{6}$. Cần bao nhiêu lần chia đôi để đạt dung sai $4\epsilon_\mathrm{m}\lvert r \rvert$ của @sec:rts-bisection? (c) Vì sao một dung sai $10^{-12}$ trong câu (b) chỉ làm lần chạy `Bisect` tốn thêm vài lần tính? Khi đó kết quả nói gì về đáp số?
:::

## Phương pháp Newton

::: exercise exr:rts-reciprocal {level=2 kind=derivation}
Các máy tính đầu tiên không có mạch chia, và một số máy tìm $1/a$ bằng phương pháp Newton áp dụng cho $f(x) = 1/x - a$. (a) Chứng minh rằng bước Newton là $x_{n+1} = x_n(2 - a x_n)$, không dùng phép chia nào. (b) Đặt $r_n = 1 - a x_n$. Chứng minh rằng $r_{n+1} = r_n^2$ một cách chính xác. (c) Với $a > 0$, phương pháp hội tụ với những điểm xuất phát $x_0$ nào? (d) Lấy $a = 3$ và $x_0 = 0{,}3$. Hãy cho $r_n$ của bốn bước đầu, và cho biết sau bước nào kết quả đúng tới bit cuối cùng của `float64`.
:::

::: exercise exr:rts-kepler-july {level=2 kind=computation}
Dùng quỹ đạo của sao chổi Encke trong `kepler.go` cho ngày 1 tháng 7 năm 2026, ứng với ngày Julius 2461222,5. (a) Tìm dị thường trung bình theo độ, và giá trị $M$ của nó theo radian đã đưa về $[-\pi; \pi]$. (b) Chạy phương pháp Newton cho @eq:rts-kepler-f từ $E_0 = -\pi$, và cho các giá trị đoán cùng sai số của chúng. Hãy so tỉ số $e_3/e_2^2$ với $C = f''(r)/(2f'(r))$. (c) Tìm khoảng cách $r = a(1 - e\cos E)$ và dị thường thực $\nu$ từ $\tan(\nu/2) = \sqrt{(1 + e)/(1 - e)}\,\tan(E/2)$. Sao chổi đang tiến lại gần Mặt Trời hay đi ra xa, và nó cách điểm cận nhật bao nhiêu ngày?
:::

::: exercise exr:rts-multiple {level=2 kind=derivation}
Cho $f(x) = (x - r)^m g(x)$ với một số nguyên $m \ge 2$, trong đó $g$ có đạo hàm liên tục và $g(r) \ne 0$. Khi đó nghiệm $r$ có bội $m$. (a) Chứng minh rằng bước Newton cho $e_{n+1}/e_n \to 1 - 1/m$. Vậy sự hội tụ là tuyến tính. (b) Chứng minh rằng bước $x_{n+1} = x_n - m f(x_n)/f'(x_n)$ cho $e_{n+1}/e_n \to 0$. (c) Với những $m$ nào thì phương pháp chia đôi tìm được nghiệm? Hãy kiểm tra câu trả lời của bạn trên $(x - 1)^2$ và $(x - 1)^3$.
:::

## Phương pháp dây cung

::: exercise exr:rts-orders {level=2 kind=computation}
Nếu $\lvert e_{n+1} \rvert = A\lvert e_n \rvert^p$, thì $p$ gần bằng $\ln\lvert e_{n+1}/e_n \rvert / \ln\lvert e_n/e_{n-1} \rvert$. (a) Hãy áp dụng điều này cho các sai số dây cung $5{,}08 \times 10^{-4}$; $3{,}97 \times 10^{-6}$; $1{,}46 \times 10^{-9}$ và $4{,}3 \times 10^{-15}$ của @sec:rts-secant, và cho các sai số Newton $4{,}947 \times 10^{-4}$; $1{,}774 \times 10^{-7}$ và $2{,}276 \times 10^{-14}$ của @sec:rts-newton. (b) Giả sử tính đạo hàm tốn gấp $w$ lần tính $f$. Chứng minh rằng bậc của phương pháp Newton tính trên mỗi lần tính hàm là $2^{1/(1 + w)}$. Với $w$ dưới mức nào thì phương pháp Newton thắng phương pháp dây cung khi tính trên mỗi lần tính hàm?
:::

::: exercise exr:rts-secant-law {level=3 kind=derivation}
Bài tập này dẫn ra định luật sai số @eq:rts-secant-error của phương pháp dây cung. Viết $e_n = x_n - r$. Với các điểm phân biệt, dùng các tỉ sai phân $f[a, b] = (f(b) - f(a))/(b - a)$ và $f[a, b, c] = (f[b, c] - f[a, b])/(c - a)$. Giả sử $x_{n-1}$, $x_n$ và $r$ phân biệt. (a) Chứng minh rằng $f(x_n) = f[x_n, r]\, e_n$. (b) Viết bước dây cung @eq:rts-secant dưới dạng $x_{n+1} = x_n - f(x_n)/f[x_{n-1}, x_n]$. Trừ đi $r$ và chứng minh rằng $e_{n+1} = e_n\,(f[x_{n-1}, x_n] - f[x_n, r])/f[x_{n-1}, x_n]$. (c) Chứng minh rằng hiệu trên tử số bằng $f[r, x_n, x_{n-1}]\, e_{n-1}$, nên đẳng thức $e_{n+1} = \dfrac{f[r, x_n, x_{n-1}]}{f[x_{n-1}, x_n]}\, e_n e_{n-1}$ đúng chính xác. (d) Cho $f''$ liên tục gần $r$ và $f'(r) \ne 0$. Chứng minh rằng $f[a, b, c] = f''(\eta)/2$ với một $\eta$ nào đó nằm giữa số nhỏ nhất và số lớn nhất trong $a$, $b$ và $c$. Sau đó chứng minh rằng thừa số trong câu (c) tiến tới $C = f''(r)/(2f'(r))$ khi $x_{n-1}$ và $x_n$ tiến tới $r$.
:::

::: exercise exr:rts-beam {level=2 kind=computation}
Một cây thước bị kẹp ở một đầu và tự do ở đầu kia dao động theo các mode. Với một cây thước dài $L$, mode $n$ có $kL = x_n$, trong đó $x_n$ là nghiệm thứ $n$ của $\cos x \cosh x + 1 = 0$. Tần số tăng theo $x_n^2$. (a) Viết một hàm đi dọc $[0; 12]$ với bước 0,5, tìm các khoảng mà $f$ đổi dấu, và gọi `Safe` trên từng khoảng. Hãy cho bốn nghiệm đầu tiên. (b) Chứng minh rằng với $x$ lớn, các nghiệm tiến tới $(2n - 1)\pi/2$, và hãy so sánh. (c) Tỉ số giữa tần số thứ hai và tần số thứ nhất là bao nhiêu? (d) Ở đây một bước bằng 2 vẫn tìm được cả bốn nghiệm. Vì sao một bước quá lớn có thể bỏ sót hai nghiệm của một hàm, và bạn sẽ chọn bước như thế nào?
:::

## Cực tiểu

::: exercise exr:rts-golden-ratio {level=2 kind=derivation}
(a) Một khoảng chứa $[0, 1]$ có hai điểm bên trong tại $1 - r$ và $r$, với $\tfrac12 < r < 1$. Phần $[r, 1]$ bị bỏ đi. Chứng minh rằng điểm cũ $1 - r$ nằm ở một vị trí mà cùng quy tắc ấy chọn trong khoảng chứa mới chỉ khi $r^2 = 1 - r$. (b) Cần bao nhiêu bước lát cắt vàng để thu một khoảng chứa dài 1 xuống còn $10^{-8}$? Đó là bao nhiêu lần tính, và phương pháp chia đôi tìm nghiệm sẽ cần bao nhiêu lần? So sánh với lần chạy `Golden` trong @sec:rts-minima. (c) Vì sao với cực tiểu của thế Lennard-Jones, dung sai $10^{-12}$ không tốt hơn $10^{-8}$?
:::

## Nghiệm trong vật lí

::: exercise exr:rts-wien-frequency {level=2 kind=computation}
Tính trên một đơn vị tần số, định luật Planck có dạng $u_\nu = (8\pi h\nu^3/c^3)/(e^{h\nu/(kT)} - 1)$. (a) Với $x = h\nu/(kT)$, chứng minh rằng đỉnh của $u_\nu$ thỏa mãn $x = 3(1 - e^{-x})$. (b) Tìm nghiệm khác 0 bằng `Bisect` hoặc `Newton`, rồi cho giá trị $\nu_\mathrm{max}/T$ theo Hz/K. (c) Chứng minh rằng ở cùng một nhiệt độ, $\lambda_\mathrm{max}\nu_\mathrm{max} = 0{,}568\,c$, trong đó $\lambda_\mathrm{max}$ là đỉnh của @eq:rts-wien. Vì sao tích đó không bằng $c$?
:::

::: exercise exr:rts-l2 {level=2 kind=computation}
Điểm L2 nằm trên đường thẳng đi từ Mặt Trời qua Trái Đất, ở phía bên kia Trái Đất, cách Trái Đất một khoảng $r$. Kính viễn vọng không gian James Webb bay quanh điểm này. (a) Trong các đơn vị của @sec:rts-physics, chứng minh rằng điều kiện cân bằng ở đó là $(1 - \mu)/(1 + r)^2 + \mu/r^2 - (1 - \mu + r) = 0$. (b) Chứng minh rằng ước lượng Hill @eq:rts-hill cũng đúng cho L2. (c) Giải điều kiện cân bằng bằng `Safe` trên $[r_\mathrm{H}/2, 2r_\mathrm{H}]$ với $\mu = 3{,}040423 \times 10^{-6}$, rồi cho khoảng cách theo km. L2 gần hơn hay xa hơn ước lượng Hill, và so với L1 thì sao?
:::

::: exercise exr:rts-well-count {level=2 kind=derivation}
(a) Từ @eq:rts-well-smooth, chứng minh rằng một giếng thế hữu hạn có ít nhất một mức chẵn, dù $z_0$ nhỏ đến đâu. (b) Chứng minh rằng giếng có $\lceil 2z_0/\pi \rceil$ mức. (c) Với $z_0 = 0{,}5$, tìm mức năng lượng và cho biết nó nằm dưới miệng giếng bao nhiêu, tính theo phần của $V_0$. (d) Giếng của @sec:rts-physics, rộng $1{,}00$ nm, phải sâu bao nhiêu để có mức thứ hai? So sánh với mức thấp nhất của giếng vô hạn có cùng bề rộng.
:::
