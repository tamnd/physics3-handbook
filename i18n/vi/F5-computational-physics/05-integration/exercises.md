---
title: Bài tập
source: content/F5-computational-physics/05-integration/exercises.md
source_hash: "b6d3905f"
translator: agent
reviewed_by: ""
---

## Quy tắc hình thang và quy tắc Simpson

::: exercise exr:qdr-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Sai số của quy tắc hình thang cho $\int_0^\pi \sin x\,\mathrm{d}x$ với 8 khoảng là bao nhiêu? Định luật nào cho giá trị đó? (b) Với $\int_0^{2\pi} e^{\cos x}\,\mathrm{d}x$ và 8 khoảng, quy tắc nào tốt hơn, và tốt hơn bao nhiêu? (c) Sau bao lâu thì một độ lệch nền 0,01 m/s² làm vị trí tính được lệch đi 1 m?
:::

::: exercise exr:qdr-midpoint-simpson {level=2 kind=derivation}
Quy tắc trung điểm $M(h)$ lấy giá trị tại điểm giữa của mỗi khoảng, nhân với $h$. (a) Dùng khai triển ở @sec:qdr-trapezoid để chứng tỏ rằng một khoảng của quy tắc trung điểm có sai số $-h^3 f''(m)/24$, sai khác một số hạng bậc $h^5$. (b) Chứng tỏ rằng $(2M(h) + T(h))/3$ khử được số hạng bậc $h^3$. (c) Chứng tỏ rằng đó là quy tắc Simpson với bước $h/2$.
:::

::: exercise exr:qdr-simpson-estimate {level=1 kind=computation}
(a) Chứng tỏ, như với @eq:qdr-two-step, rằng sai số của $S(h/2)$ gần bằng $(S(h) - S(h/2))/15$. (b) Với $\int_0^\pi \sin x\,\mathrm{d}x$, quy tắc Simpson cho 2,0045598 với 4 khoảng và 2,0002692 với 8 khoảng. Ước lượng sai số của kết quả thứ hai, rồi so sánh với sai số thật.
:::

::: exercise exr:qdr-root {level=2 kind=computation}
Xét $\int_0^1 \sqrt{x}\,\mathrm{d}x = \tfrac23$. Quy tắc hình thang có các sai số $-2{,}338 \times 10^{-2}$; $-8{,}536 \times 10^{-3}$; $-3{,}085 \times 10^{-3}$ và $-1{,}108 \times 10^{-3}$ với 4, 8, 16 và 32 khoảng. (a) Tìm tỉ số của các sai số liên tiếp. Chúng gợi ý lũy thừa nào của $h$? (b) Vì sao @eq:qdr-trapezoid-error không áp dụng được? (c) Thế $x = u^2$. Chứng tỏ rằng tích phân trở thành $\int_0^1 2u^2\,\mathrm{d}u$, và quy tắc Simpson với 2 khoảng cho kết quả đúng chính xác.
:::

## Bảng Romberg và quy tắc Gauss

::: exercise exr:qdr-romberg-exp {level=1 kind=computation}
Với $\int_0^1 e^x\,\mathrm{d}x = e - 1$, quy tắc hình thang cho 1,8591409; 1,7539311 và 1,7272219 với 1, 2 và 4 khoảng. (a) Dựng ba hàng của bảng Romberg theo @eq:qdr-romberg. (b) Cho biết sai số của mỗi phần tử ở hàng cuối. (c) Bảng đã dùng bao nhiêu giá trị của $e^x$?
:::

::: exercise exr:qdr-periodic {level=3 kind=derivation}
(a) Chứng tỏ rằng quy tắc hình thang với $n$ khoảng trên $[0; 2\pi]$ lấy tích phân đúng chính xác hàm $\cos m\theta$, trừ khi $m$ là một bội khác 0 của $n$. Với các giá trị $m$ như thế, chứng tỏ rằng nó cho $2\pi$ thay vì 0. (b) Chuỗi Fourier $e^{\cos\theta} = I_0(1) + 2\sum_{m \ge 1} I_m(1)\cos m\theta$ đúng với mọi $\theta$. Chứng tỏ rằng quy tắc hình thang cho $Z$ có sai số $4\pi\bigl(I_n(1) + I_{2n}(1) + \dots\bigr)$. (c) Với $I_4(1) = 0{,}0027371$ và $I_8(1) = 9{,}9606 \times 10^{-8}$, hãy so sánh với các sai số ở @sec:qdr-romberg.
:::

::: exercise exr:qdr-gauss-three {level=2 kind=derivation}
(a) Tìm quy tắc Gauss ba điểm trên $[-1; 1]$ từ điều kiện nó đúng chính xác với $1, t, \dots, t^5$. Giả thiết quy tắc đối xứng, với các nút $0$ và $\pm t_1$. (b) Kiểm tra rằng các nút là nghiệm của $P_3 = (5t^3 - 3t)/2$. (c) Quy tắc cho kết quả gì với $\int_{-1}^1 t^6\,\mathrm{d}t$, và sai số của nó là bao nhiêu?
:::

::: exercise exr:qdr-gauss-exp {level=2 kind=computation}
(a) Đổi quy tắc Gauss hai điểm sang đoạn $[0; 1]$ và dùng nó cho $\int_0^1 e^x\,\mathrm{d}x$. (b) So sánh sai số của nó với các cận suy từ @eq:qdr-gauss-error, dùng $1 \le e^\xi \le e$. (c) Quy tắc Simpson với 2 khoảng dùng ba giá trị. Quy tắc nào tốt hơn, và vì sao nó dùng ít giá trị hơn?
:::

## Hàm dưới dấu tích phân vô hạn và dữ liệu

::: exercise exr:qdr-small-swing {level=2 kind=derivation}
(a) Với $k$ nhỏ, khai triển hàm dưới dấu tích phân của @eq:qdr-pendulum-smooth tới số hạng chứa $k^2$. Chứng tỏ rằng $P/P_0 \approx 1 + k^2/4$. (b) Chứng tỏ rằng giá trị này gần bằng $1 + \theta_0^2/16$ khi $\theta_0$ nhỏ. (c) Tỉ số chính xác là 1,017409 ở 30° và 2,439363 ở 170°. Công thức $1 + \theta_0^2/16$ cho kết quả tốt đến đâu ở mỗi biên độ?
:::

::: exercise exr:qdr-tail {level=2 kind=derivation}
(a) Lấy tích phân từng phần ba lần để chứng tỏ rằng $\int_L^\infty x^3 e^{-x}\,\mathrm{d}x = (L^3 + 3L^2 + 6L + 6)e^{-L}$. (b) Vì sao giá trị này gần bằng phần đuôi của @eq:qdr-planck khi $L$ lớn? Nó lớn hơn hay nhỏ hơn phần đuôi? (c) Phải cắt khoảng ở đâu để phần đuôi nhỏ hơn $10^{-6}$ lần tích phân?
:::

::: exercise exr:qdr-offset-budget {level=2 kind=context}
Trong bài thực hành ở @sec:qdr-phone-lab, khoảng tích phân kéo dài 0,75 s, và độ lệch nền được đo từ 3,25 s số đọc lúc đứng yên. (a) Nếu không trừ độ lệch nền, khoảng đó sẽ cho quãng đường bằng bao nhiêu? Kết quả có phù hợp với số đo bằng thước không? (b) Dùng @eq:qdr-drift-ratio. Điện thoại phải đứng yên bao lâu để độ lệch nền còn dư trôi bằng nhiễu? (c) Một cú đẩy dài kéo dài 3 s, với cùng thời gian đứng yên 3,25 s. Tìm $u(x)$ từ @eq:qdr-offset-drift và @eq:qdr-noise-x.
:::

::: exercise exr:qdr-noise-density {level=3 kind=derivation}
Một gia tốc kế đọc thường xuyên gấp $n$ lần thì lấy trung bình trong một thời gian ngắn hơn $n$ lần. Khi đó nhiễu của nó có độ lệch chuẩn $\sigma = \sigma_1/\sqrt{\Delta t}$, trong đó $\sigma_1$ là một đặc trưng của cảm biến. (a) Chứng tỏ rằng khi đó $\sigma_v$ và $\sigma_x$ từ @eq:qdr-noise-v và @eq:qdr-noise-x không phụ thuộc vào $\Delta t$. (b) Tìm $\sigma_1$ cho chiếc điện thoại trong bài thực hành, theo $\mathrm{m/s^{3/2}}$. (c) Điều này nói gì về quan niệm sai rằng càng nhiều số đọc càng có ích?
:::
