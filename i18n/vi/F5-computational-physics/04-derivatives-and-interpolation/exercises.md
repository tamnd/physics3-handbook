---
title: Bài tập
source: content/F5-computational-physics/04-derivatives-and-interpolation/exercises.md
source_hash: "22e60bd7"
translator: agent
reviewed_by: ""
---

## Thương sai phân

::: exercise exr:drv-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Sai số của sai phân tiến của hàm sin tại 1 với $h = 0{,}01$ là bao nhiêu? Quy luật nào cho nó? (b) Có bước nào mà sai phân tiến hay sai phân trung tâm tính được chắc chắn cho $\cos 1$ tới cả 16 chữ số không? Hãy dùng các cận của @sec:drv-best-step. (c) Lấy trung bình của tốc độ tiến và tốc độ lùi của Bolt ở mốc 50 m. Độ bất định của trung bình đó lớn hơn hay nhỏ hơn so với khi hai tốc độ độc lập? Hãy cho cả hai giá trị.
:::

::: exercise exr:drv-backward-error {level=1 kind=derivation}
(a) Giả sử $f''$ liên tục trên $[x - h; x]$. Chứng tỏ rằng $D_- f(x) - f'(x) = -h f''(\xi)/2$ với một $\xi$ nào đó trong $[x - h; x]$. (b) Chứng tỏ rằng sai phân trung tâm chính xác với mọi đa thức bậc 2, và sai phân cấp hai chính xác với mọi đa thức bậc 3. (c) Với $f(x) = e^x$ tại $x = 0$, sai phân tiến là $(e^h - 1)/h$. Bước phải nhỏ hơn bao nhiêu để sai số cắt cụt của nó nhỏ hơn $10^{-3}$?
:::

::: exercise exr:drv-gay {level=2 kind=computation}
Tyson Gay về nhì trong cùng cuộc đua. Bộ số liệu `berlin-2009-100m` cho các thời điểm anh qua mười một mốc từ 0 tới 100 m. Chúng là 0,144; 1,91; 2,93; 3,84; 4,70; 5,54; 6,36; 7,19; 8,02; 8,86 và 9,71 s. Hãy lấy độ bất định chuẩn 0,02 s cho mỗi thời điểm, độc lập giữa các mốc. (a) Tìm tốc độ trung bình của anh trên mỗi đoạn 10 m. Nó lớn nhất trên đoạn nào? (b) Tìm tốc độ của anh ở mốc 50 m bằng sai phân tiến, lùi và trung tâm, mỗi giá trị kèm độ bất định của nó. (c) Số liệu laser cho tốc độ cao nhất của anh là 12,20 m/s ở 55,23 m [@graubner2011]. Giá trị đó có phù hợp với (a) không? (d) Tốc độ trung bình lớn nhất trên 10 m của Bolt là 12,35 m/s, trên đoạn từ 60 tới 70 m. Không dùng số liệu laser, các thời điểm qua mốc có cho thấy tốc độ cao nhất của Bolt lớn hơn của Gay không?
:::

## Bước tốt nhất

::: exercise exr:drv-second-best {level=2 kind=derivation}
Giả sử chỉ các giá trị của $f$ mang sai số làm tròn, mỗi giá trị có sai số tương đối không quá $\epsilon_\mathrm{m}/2$. (a) Chứng tỏ rằng sai số làm tròn của sai phân cấp hai @eq:drv-second không quá $2\epsilon_\mathrm{m}\lvert f \rvert/h^2$. (b) Cộng thêm sai số cắt cụt, rồi tìm bước làm cận nhỏ nhất và giá trị của cận tại đó. (c) Tính cả hai cho hàm sin tại 1, rồi so sánh với các sai số mà `ExampleSecond` in ra. Sai phân cấp hai có thể cho bao nhiêu chữ số đúng?
:::

::: exercise exr:drv-large-x {level=2 kind=computation}
Xét $f(x) = \ln x$ tại $x = 10^6$, nơi $f'(x) = 10^{-6}$. (a) Tìm khoảng cách giữa các số `float64` gần $10^6$. Với $h = 10^{-8}$, máy tính thực hiện bước nào? (b) Điều đó gây ra sai số tương đối lớn đến đâu cho một thương chia cho $h$ thay vì cho `xp - x`? (c) `Forward` với $h = 10^{-8}$ cho $1{,}0646 \times 10^{-6}$. Hãy so sánh sai số của nó với số hạng làm tròn của @eq:drv-forward-bound. (d) Tìm bước tốt nhất từ @eq:drv-forward-best, rồi so sánh nó với quy tắc $\sqrt{\epsilon_\mathrm{m}}\max(\lvert x \rvert, 1)$ của @sec:drv-best-step.
:::

## Ngoại suy Richardson

::: exercise exr:drv-five-point {level=2 kind=derivation}
(a) Đặt $k = h/2$. Chứng tỏ rằng một bước của @eq:drv-richardson-step cho *công thức năm điểm*
$$ \frac{f(x - 2k) - 8f(x - k) + 8f(x + k) - f(x + 2k)}{12k}. $$
(b) Dùng @eq:drv-even để chứng tỏ rằng sai số của nó, tới bậc chính, là $-k^4 f^{(5)}(x)/30$. (c) Hãy đối chiếu điều này với sai số $-2{,}87 \times 10^{-5}$ ở hàng thứ hai của `ExampleRichardson`.
:::

::: exercise exr:drv-order-exp {level=2 kind=computation}
(a) Sai phân trung tâm của $e^x$ tại 1 cho 2,722815; 2,719415 và 2,718565 ở các bước 0,1; 0,05 và 0,025. Tìm bậc từ @eq:drv-order. (b) Ước lượng sai số của giá trị cuối, và cho giá trị đã cải thiện. Nó cách $e$ bao xa? (c) Một chương trình lẽ ra tính sai phân trung tâm lại cho 2,858842; 2,787386 và 2,752545 ở cùng các bước. Bậc của nó là bao nhiêu, và lỗi có khả năng nằm ở đâu?
:::

## Nội suy

::: exercise exr:drv-lagrange-three {level=1 kind=derivation}
(a) Viết đa thức @eq:drv-lagrange đi qua ba điểm $(x - h, f(x - h))$, $(x, f(x))$ và $(x + h, f(x + h))$. Chứng minh rằng hệ số góc của nó tại $x$ là sai phân trung tâm @eq:drv-central, và đạo hàm cấp hai của nó là sai phân cấp hai @eq:drv-second. (b) Chứng minh rằng hệ số góc của đường thẳng qua hai điểm tại $x$ và $x + h$ là sai phân tiến. Như vậy mỗi sai phân của @sec:drv-differences là đạo hàm của một đa thức nội suy.
:::

::: exercise exr:drv-chebyshev-sine {level=2 kind=computation}
(a) Chuyển các nút Chebyshev sang $[a; b]$ như trong @sec:drv-interpolation. Chứng minh rằng khi đó tích nút thỏa mãn $\lvert w(x) \rvert \le 2\big((b - a)/4\big)^{n+1}$. (b) Dùng @eq:drv-interp-error để chặn sai số của đa thức đi qua 11 nút Chebyshev của $\sin x$ trên $[0; \pi]$. (c) Cần bao nhiêu nút Chebyshev để cận này nhỏ hơn $10^{-12}$?
:::

::: exercise exr:drv-spline-decay {level=2 kind=derivation}
Xét các nút cách đều và spline tự nhiên bằng 1 tại nút $j$ và bằng 0 tại mọi nút khác. (a) Chứng minh rằng @eq:drv-spline-system trở thành $m_{i-1} + 4m_i + m_{i+1} = 0$ tại mọi nút bên trong $i$ khác $j$ và hai nút kề nó. (b) Chứng minh rằng $m_i = C r^{\lvert i - j \rvert}$ là một nghiệm, với $r = -2 + \sqrt3$. Vì sao nghiệm kia của phương trình bậc hai theo $r$ không dùng được ở xa hai đầu? (c) Với hệ số góc tại 50 m, `ExampleSlopeWeights` cho các trọng số của các thời điểm tại 60, 70, 80 và 90 m. Chúng bằng 0,0804; $-0{,}0215$; 0,0057 và $-0{,}0014$ trên mét. So sánh tỉ số của các trọng số liên tiếp với $r$.
:::

## Đạo hàm của số liệu đo

::: exercise exr:drv-line-window {level=2 kind=computation}
Xét lò xo mô phỏng của @sec:drv-noisy-data, với $A = 0{,}1$ m, $\omega = 2\pi$ rad/s, $\sigma = 1$ mm và $h = 0{,}01$ s. (a) Với đường thẳng qua $2m + 1$ số đọc, nhiễu và sai số cắt cụt là độc lập. Hãy dự đoán sai số quân phương với $m = 2$, 4, 6 và 8 từ nhiễu của $\hat b$ và @eq:drv-line-bias. So sánh với kết quả của `ExampleLineSlope`. (b) Giá trị $m$ nào cho sai số dự đoán nhỏ nhất? (c) Nếu $\sigma$ bằng 0,5 mm thì cửa sổ tốt nhất rộng hơn hay hẹp hơn? Hãy tìm nó.
:::

::: exercise exr:drv-phone-sum {level=2 kind=data}
Dùng các số đọc mô phỏng của bộ dữ liệu `phone-push`, hoặc bản ghi của chính bạn từ @sec:drv-phone-lab. (a) Từ gia tốc hãm $a_\mathrm{f} = 2{,}451$ m/s² của đoạn trượt, hãy tìm hệ số ma sát trượt, với độ bất định do nhiễu của các số đọc. (b) Trừ độ lệch không 0,0163 m/s² khỏi mười sáu số đọc tại 1,00 s; 1,01 s; ...; 1,15 s. Cộng các kết quả, mỗi kết quả nhân với 0,01 s. Tổng bằng 1,154 m/s. Giải thích vì sao nó ước lượng tốc độ tại 1,155 s. Từ đó tìm tốc độ tại 1,16 s, và so sánh với $v_\mathrm{p}$. (c) Tìm độ lệch chuẩn của tổng từ nhiễu $\sigma = 0{,}0314$ m/s². Vì sao một tổng các số đọc ít nhiễu hơn nhiều so với một hiệu của chúng?
:::
