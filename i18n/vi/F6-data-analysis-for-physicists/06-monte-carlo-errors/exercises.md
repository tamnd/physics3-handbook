---
title: Bài tập
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/exercises.md
source_hash: "13f78501"
translator: agent:m1ch08
reviewed_by: ""
---

## Các mẫu có tương quan

::: exercise exr:mce-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Với chuỗi có $\rho(k) = 0.9^k$, sai số của trung bình lớn hơn $\sigma/\sqrt{N}$ bao nhiêu lần? (b) Xem ô (a) của @fig:mce-plateau. Sai số từ các khối thay đổi thế nào khi $b$ tăng, và nó dừng ở đâu? (c) Một mẫu bootstrap cỡ 15 chứa trung bình bao nhiêu chu kì phân biệt, và ba mẫu của @fig:mce-resample chứa bao nhiêu?
:::

::: exercise exr:mce-ch5-chain {level=1 kind=computation}
Chuỗi của @sec:mcm-metropolis-hastings, với các bước có độ rộng 4, chạy 100 000 bước trên hậu nghiệm của 12 số đếm. Nó cho trung bình 12,926 và độ lệch chuẩn 3,56, và `TauInt` cho nó $\hat\tau = 3.84$. (a) Hãy tính sai số của trung bình. (b) Trung bình cách giá trị chính xác 13 bao nhiêu sai số? Điều đó có đáng lo không? (c) Cần bao nhiêu bước để đưa sai số xuống 0,01?
:::

::: exercise exr:mce-var-mean {level=2 kind=derivation}
(a) Hãy viết $\operatorname{Var}(\bar x)$ dưới dạng $N^{-2} \sum_{s, t} \operatorname{Cov}(x_s, x_t)$, rồi đếm số cặp ở mỗi khoảng cách để suy ra @eq:mce-var-mean. (b) Hãy chứng tỏ rằng với $\rho(k) = \phi^k$, biểu thức trong ngoặc bằng $F(N)$ của @eq:mce-block-ar1. (c) `TestToys` dùng các chuỗi 16 384 bước với $\phi = 0.9$. Hãy tính sai số chính xác của một trung bình, và so sánh nó với $\sqrt{19/16\,384}$.
:::

::: exercise exr:mce-negative {level=2 kind=derivation}
Một chuỗi AR(1) có $\phi = -0.5$, nên mỗi điểm có xu hướng nằm ở phía bên kia trung bình so với điểm trước nó. (a) Hãy tính $\tau_\mathrm{int}$ từ @eq:mce-tau-ar1. (b) Sai số của trung bình nhỏ hơn $\sigma/\sqrt{N}$ bao nhiêu lần? Cỡ mẫu hiệu dụng của một chuỗi $N$ bước là bao nhiêu? (c) Một chuỗi Metropolis có thể hành xử như thế không? Hãy nghĩ tới một chuỗi có đề xuất là điểm đối xứng với điểm hiện tại qua trung bình.
:::

::: exercise exr:mce-window-tail {level=2 kind=computation}
Với chuỗi AR(1) gồm $2^{20}$ bước và $\phi = 0.9$, hãy lấy ba cửa sổ $W = 30$, 47 và 100. (a) Với mỗi cửa sổ, hãy tính phần tương quan thật bị bỏ đi sau $W$, tức $\phi^{W+1}/(1 - \phi)$. (b) Hãy tính nhiễu của $\hat\tau(W)$ từ @eq:mce-tau-error, với $\tau_\mathrm{int} = 9.5$. (c) Hãy cộng bình phương hai đại lượng ấy. Cửa sổ nào cho sai số tổng của $\hat\tau$ nhỏ nhất?
:::

::: exercise exr:mce-sum-zero {level=2 kind=derivation}
Tổng đầy đủ của hàm tự tương quan ước lượng luôn bằng không. (a) Với chuỗi 1, 2, 6, hãy tính $\hat C(0)$, $\hat C(1)$ và $\hat C(2)$ từ @eq:mce-rho-hat. Hãy kiểm tra rằng $\tfrac12 + \hat\rho(1) + \hat\rho(2) = 0$. (b) Hãy chứng minh điều ấy cho mọi chuỗi $N$ điểm, xuất phát từ bình phương của $\sum_t (x_t - \bar x)$. (c) Trên chuỗi AR(1) gồm $2^{20}$ bước, cửa sổ $W = 47$ cho $\hat\tau = 9.278$. Các độ trễ từ 48 tới $N - 1$ có tổng bằng bao nhiêu?
:::

::: exercise exr:mce-ess-cost {level=1 kind=computation}
Mỗi bước của một chuỗi mất một mili giây. (a) Chuỗi đã chỉnh của phần mở đầu cần bao lâu để đạt sai số 0,0079? (b) Chuỗi rụt rè cần bao nhiêu bước, và bao lâu, để đạt cùng sai số ấy? Hãy dùng $\hat\tau = 2.39$ và 241. (c) Điều này nói gì về giá trị của việc chỉnh một chuỗi trước khi chạy nó thật lâu?
:::

## Chia khối

::: exercise exr:mce-block-ar1 {level=2 kind=derivation}
(a) Hãy thay $N$ bằng $b$ trong @eq:mce-var-mean. Hãy chứng tỏ rằng $b$ nhân với phương sai của một trung bình khối của chuỗi AR(1) bằng $F(b)$ của @eq:mce-block-ar1. (b) Hãy chứng tỏ rằng với $b$ lớn, $F(b)/2\tau_\mathrm{int} \approx 1 - 2\phi/(2\tau_\mathrm{int} b (1 - \phi)^2)$, tức là $1 - 9.47/b$ khi $\phi = 0.9$. (c) Các khối phải dài bao nhiêu để sai số từ các khối đạt 99 phần trăm của vùng phẳng?
:::

::: exercise exr:mce-blocks-few {level=1 kind=computation}
Độ lệch chuẩn của $n$ giá trị độc lập phân bố chuẩn có độ bất định tương đối $1/\sqrt{2(n - 1)}$. (a) Độ bất định tương đối của $\epsilon(b)$ từ 64 khối là bao nhiêu? Từ 8 khối thì sao? (b) Bao nhiêu khối cho 5 phần trăm? (c) Với một chuỗi có $\tau_\mathrm{int} = 241$, các khối phải có ít nhất $20\tau_\mathrm{int}$ bước. Chuỗi cần bao nhiêu bước để đạt 5 phần trăm?
:::

::: exercise exr:mce-tuned-blocks {level=1 kind=computation}
Chuỗi đã chỉnh của phần mở đầu có sai số ngây thơ 0,003607. Các sai số từ các khối 64, 256 và 1024 bước của nó là 0,007719; 0,007812 và 0,007887. (a) Từ các khối 256 bước, hãy tính $\tau_\mathrm{int}$. (b) Hãy so sánh nó với $\hat\tau = 2.39$ từ cửa sổ. (c) Chuỗi một triệu bước có bao nhiêu khối khi $b = 1024$, và độ bất định của $\epsilon(1024)$ lớn bao nhiêu?
:::

## Phương pháp bootstrap

::: exercise exr:mce-boot-distinct {level=2 kind=derivation}
Một mẫu bootstrap rút $N$ số đo có hoàn lại từ $N$ số đo. (a) Hãy chứng tỏ rằng một số đo cho trước bị bỏ sót với xác suất $(1 - 1/N)^N$. (b) Hãy chứng tỏ rằng mẫu chứa trung bình $N[1 - (1 - 1/N)^N]$ số đo phân biệt. Hãy tính giá trị ấy khi $N = 15$. (c) Hãy tìm giới hạn của tỉ lệ số đo phân biệt khi $N$ lớn.
:::

::: exercise exr:mce-boot-factor {level=2 kind=derivation}
Gọi $\bar x$ và $s$ là trung bình và độ lệch chuẩn (tính với $N - 1$) của $N$ số đo. Một mẫu bootstrap có trung bình $\bar x^*$. (a) Hãy chứng tỏ rằng, xét theo phép chọn ngẫu nhiên, mỗi lần rút của mẫu có trung bình $\bar x$ và phương sai $(N - 1)s^2/N$. (b) Hãy chứng tỏ rằng $\operatorname{Var}(\bar x^*) = \frac{N - 1}{N} \frac{s^2}{N}$. (c) Với 15 chu kì, hãy tính sai số bootstrap mà một loạt mẫu dài vô tận sẽ cho, và so sánh nó với 0,0134 s.
:::

::: exercise exr:mce-median-exact {level=3 kind=derivation}
Phân bố bootstrap của một trung vị có thể tính được mà không cần số ngẫu nhiên. Sau khi sắp xếp, tám chu kì đầu của con lắc dài là 1,92; 1,95; 1,98; 1,99; 2,00; 2,00; 2,00 và 2,03 s. Bảy chu kì còn lại là 2,03; 2,06; 2,06; 2,07; 2,08; 2,09 và 2,10 s. (a) Trung vị của một mẫu cỡ 15 là giá trị nhỏ thứ tám. Hãy chứng tỏ rằng nó không vượt quá $v$ khi có ít nhất 8 trong 15 lần rút không vượt quá $v$. (b) Một lần rút không vượt quá 2,00 s với xác suất $7/15$. Hãy viết xác suất để trung vị không vượt quá 2,00 s dưới dạng một tổng theo phân bố nhị thức. (c) Hãy tính xác suất để trung vị bằng 2,00; 2,03 và 2,06 s. Hãy so sánh chúng với các số đếm 3769, 3836 và 1876 trong 10 000.
:::

::: exercise exr:mce-ratio-prop {level=1 kind=computation}
Con lắc dài cho $2.0240 \pm 0.0137$ s và con lắc ngắn cho $0.9967 \pm 0.0105$ s. (a) Hãy tính sai số tương đối của mỗi trung bình. (b) Hãy lan truyền chúng thành sai số của tỉ số, như ở @sec:prp-products. (c) Bootstrap cho 0,0247. Tỉ số cách 2 bao nhiêu sai số?
:::

::: exercise exr:mce-block-bootstrap {level=2 kind=derivation}
Một chuỗi $N$ bước với $\tau_\mathrm{int} \gg 1$ được lấy mẫu lại từng điểm một. (a) Hãy dùng @exr:mce-boot-factor để chứng tỏ rằng sai số bootstrap của trung bình của nó gần bằng $s/\sqrt{N}$. (b) Với chuỗi rụt rè của phần mở đầu, hãy so sánh giá trị ấy với sai số tính từ $\hat\tau$. (c) Bây giờ hãy cắt chuỗi thành $n$ khối $b \gg \tau_\mathrm{int}$ bước và lấy mẫu lại nguyên các khối. Hãy chứng tỏ rằng khi đó sai số bootstrap của trung bình gần bằng sai số từ các khối, $\epsilon(b)$.
:::
