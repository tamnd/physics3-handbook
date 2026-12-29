---
title: Lời giải
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/solutions.md
source_hash: "59edc2d7"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mce-ready
1. $2/\sqrt{100} = 0.2$. Sai số 0,02 cần $(2/0.02)^2 = 10\,000$ lần rút.
2. $\operatorname{Var}(x + y) = 1 + 1 + 2\rho = 2(1 + \rho)$.
3. $R = 2.0$, và cả hai sai số tương đối đều bằng 0,02. Cộng bình phương, chúng cho 0,028, nên sai số của $R$ là 0,057.
4. Một chuỗi rụt rè: các bước của nó ngắn, và gần như bước nào cũng được chấp nhận.
:::

::: answer chk:mce-autocorrelation
1. $\rho(2) = 0.5^2 = 0.25$ và $\tau_\mathrm{int} = 1.5/(2 \times 0.5) = 1.5$.
2. Sai số là $2\sqrt{100/200\,000} = 0.045$, và cỡ mẫu hiệu dụng là $200\,000/100 = 2000$.
3. Thời gian mà chương trình báo là $2\tau_\mathrm{int}$, nên $\tau_\mathrm{int} = 10$.
:::

::: answer chk:mce-binning
1. Các khối cần ít nhất $20 \times 30 = 600$ bước, và cần khoảng một trăm khối, nên mỗi khối nhiều nhất 1000 bước. Các khối 600 bước cho 166 khối, còn các khối 1000 bước cho 100 khối. Chuỗi $3300\,\tau_\mathrm{int}$ bước chỉ để lại khoảng hẹp này.
2. $\tau_\mathrm{int} = \tfrac12 (0.010/0.002)^2 = 12.5$.
3. Có lẽ là có. Một trăm khối 1000 bước cho sai số với độ chính xác khoảng 7 phần trăm, còn mười khối 10 000 bước cho khoảng 24 phần trăm. Hai giá trị khớp nhau tốt trong phạm vi các độ bất định ấy. Hãy báo 0,051, lấy từ 100 khối.
:::

::: answer chk:mce-bootstrap
1. $(14/15)^{15} = 0.355$.
2. Trung vị của một số lẻ giá trị là giá trị nằm giữa. Mỗi giá trị của một mẫu bootstrap là một trong các số đo.
3. Gấp $\sqrt{2\tau_\mathrm{int}} = 10$ lần.
:::

::: answer chk:mce-jackknife
1. Có 40 giá trị, mỗi giá trị tính từ 39 số đo.
2. $\sigma_\mathrm{J} = \sqrt{N - 1} \times 0.03 = 3 \times 0.03 = 0.09$.
3. $b_\mathrm{J} = 19 \times 0.01 = 0.19$, nên giá trị đã hiệu chỉnh là $5.00 - 0.19 = 4.81$.
:::

::: answer chk:mce-failures
1. Không. Các khối phải chứa ít nhất $20\,\tau_\mathrm{int} = 400$ bước. Các khối 50 bước cắt ngang tương quan và cho một sai số quá nhỏ.
2. Trung vị của 14 giá trị là trung bình của giá trị thứ bảy và giá trị thứ tám. Bỏ đi một số đo nằm dưới trung vị thì được 2,03 s, còn bỏ đi bất kì số đo nào khác thì được 2,015 s.
3. $1 - (1 - 1/200)^{200} = 1 - 0.367 = 0.633$.
:::

## Các mẫu có tương quan

::: answer exr:mce-predict-check
(a) Khoảng 4 lần, chính xác là $\sqrt{19} = 4.36$. (b) Nó tăng và dừng ở một vùng phẳng gần $b = 256$. (c) Khoảng 9,7, và ba mẫu chứa 10, 11 và 8.
:::

::: solution exr:mce-predict-check
(a) Chuỗi này là chuỗi AR(1) với $\phi = 0.9$. Theo @eq:mce-tau-ar1, thời gian tích phân của nó là 9,5 bước, và sai số của trung bình của nó bằng $\sqrt{2 \times 9.5} = 4.36$ lần $\sigma/\sqrt{N}$. Dự đoán 1,1 chỉ tính đến tương quan giữa các điểm kề nhau. Dự đoán 10 ứng với $\phi = 0.98$. (b) Sai số từ các khối một bước là sai số ngây thơ 0,00097. Nó tăng dần khi các khối dài ra và đạt 0,0041 tại $b = 256$. Nó ở gần 0,0042 cho tới $b = 1024$, và các khối dài hơn cho một giá trị nhiễu. (c) Một mẫu cỡ 15 chứa trung bình $15[1 - (14/15)^{15}] = 9.7$ số đo phân biệt (@exr:mce-boot-distinct). Ba mẫu của @fig:mce-resample chứa 10, 11 và 8.
:::

::: answer exr:mce-ch5-chain
(a) 0,031. (b) 2,4 sai số. (c) Khoảng một triệu.
:::

::: solution exr:mce-ch5-chain
(a) Theo @eq:mce-tauint, sai số là $3.56\sqrt{2 \times 3.84/100\,000} = 0.0312$. Phép kiểm thử `TestChapter5` kiểm tra giá trị này. (b) Trung bình cách 13 là $(13 - 12.926)/0.0312 = 2.4$ sai số. Một độ lệch lớn như thế, theo chiều nào cũng vậy, xảy ra khoảng một lần trong 60 chuỗi. Nó đáng để chạy thêm một chuỗi nữa, chứ chưa đáng lo. (c) Sai số giảm theo $1/\sqrt{N}$, nên $N = 2 \times 3.84 \times 3.56^2/0.01^2 = 973\,000$ bước, khoảng một triệu.
:::

::: answer exr:mce-var-mean
(a) Có $N$ cặp ở khoảng cách 0 và $2(N - k)$ cặp ở khoảng cách $k$. (b) Hai tổng như nhau. (c) 0,0340, trùng nhau tới ba chữ số.
:::

::: solution exr:mce-var-mean
(a) Trung bình là $\bar x = N^{-1}\sum_t x_t$, nên $\operatorname{Var}(\bar x) = N^{-2}\sum_{s,t}\operatorname{Cov}(x_s, x_t)$. Hiệp phương sai là $\sigma^2\rho(|s - t|)$. Trong $N^2$ cặp, có $N$ cặp với $s = t$, và $2(N - k)$ cặp với $|s - t| = k$. Các cặp với $t = s + k$ có $s$ chạy từ 1 tới $N - k$, và các cặp đổi chỗ cũng nhiều như thế. Vậy $\operatorname{Var}(\bar x) = N^{-2}\sigma^2[N + 2\sum_k (N - k)\rho(k)]$, đó chính là @eq:mce-var-mean. (b) Với $\rho(k) = \phi^k$, biểu thức trong ngoặc là $1 + 2\sum_{k=1}^{N-1}(1 - k/N)\phi^k$. Đây là tổng của @eq:mce-block-ar1 với $b = N$, nên nó bằng $F(N)$. (c) $F(16\,384) = 19 - 1.8/(16\,384 \times 0.01) = 18.989$, và sai số là $\sqrt{18.989/16\,384} = 0.03404$. Dạng cho $N$ lớn cho $\sqrt{19/16\,384} = 0.03405$. Một chuỗi dài gấp 1700 lần $\tau_\mathrm{int}$ là đủ dài để dùng @eq:mce-tauint.
:::

::: answer exr:mce-negative
(a) $1/6$. (b) Sai số bằng $\sqrt{1/3} = 0.58$ lần $\sigma/\sqrt{N}$, và cỡ mẫu hiệu dụng là $3N$. (c) Có, một phần, bằng cách trộn các phép đối xứng với các bước thông thường.
:::

::: solution exr:mce-negative
(a) $\tau_\mathrm{int} = (1 - 0.5)/(2 \times 1.5) = 1/6$. (b) Sai số là $\sigma\sqrt{2\tau_\mathrm{int}/N} = \sigma\sqrt{1/(3N)}$, bằng 0,58 lần $\sigma/\sqrt{N}$. Chuỗi có giá trị như $N/(2\tau_\mathrm{int}) = 3N$ lần rút độc lập. Các tương quan âm triệt tiêu một phần nhiễu của trung bình. (c) Với một phân bố đích đối xứng qua trung bình của nó, điểm đối xứng có cùng mật độ, và bước chuyển luôn được chấp nhận. Một chuỗi chỉ gồm các phép đối xứng nhảy qua lại giữa hai điểm và không bao giờ khám phá được gì. Khi trộn với các bước thông thường, các phép đối xứng làm cho các điểm kề nhau nằm ở hai phía đối nhau của trung bình. Các nhà vật lí dùng những bước như thế dưới tên gọi quá giãn (overrelaxation) trong các mô hình spin.
:::

::: answer exr:mce-window-tail
(a) 0,38; 0,064 và 0,0002. (b) 0,10; 0,13 và 0,19. (c) 0,40; 0,14 và 0,19: cửa sổ 47 là tốt nhất.
:::

::: solution exr:mce-window-tail
(a) $0.9^{31}/0.1 = 0.38$, $0.9^{48}/0.1 = 0.064$ và $0.9^{101}/0.1 = 0.0002$. Chúng lần lượt bằng 4,0 phần trăm, 0,67 phần trăm và 0,003 phần trăm của 9,5. (b) $\sqrt{2(2W + 1)/2^{20}} \times 9.5$ cho 0,103; 0,128 và 0,186. (c) Cộng bình phương, các tổng là 0,395; 0,143 và 0,186. Cửa sổ ngắn làm mất tương quan thật, còn cửa sổ dài cộng cả nhiễu. Cửa sổ của Sokal với $c = 5$ nằm gần điểm cân bằng tốt nhất cho một $\rho$ dạng mũ.
:::

::: answer exr:mce-sum-zero
(a) $\hat C(0) = 14/3$, $\hat C(1) = -1/3$ và $\hat C(2) = -2$, nên $\tfrac12 - \tfrac1{14} - \tfrac37 = 0$. (b) Bình phương bằng không và bằng $N\hat C(0) + 2N\sum_k \hat C(k)$. (c) $-9.278$.
:::

::: solution exr:mce-sum-zero
(a) Trung bình là 3, nên các độ lệch là $-2$, $-1$ và 3. Khi đó $\hat C(0) = (4 + 1 + 9)/3 = 14/3$, $\hat C(1) = (2 - 3)/3 = -1/3$ và $\hat C(2) = -6/3 = -2$. Vậy $\hat\rho(1) = -1/14$ và $\hat\rho(2) = -3/7$, và $\tfrac12 - \tfrac1{14} - \tfrac6{14} = 0$. (b) Đặt $d_t = x_t - \bar x$, có tổng bằng không. Khai triển bình phương, $(\sum_t d_t)^2 = \sum_t d_t^2 + 2\sum_{k=1}^{N-1} \sum_{t=1}^{N-k} d_t d_{t+k} = N\hat C(0) + 2N\sum_{k=1}^{N-1} \hat C(k)$. Nó bằng không, và chia cho $2N\hat C(0)$ thì được kết quả. (c) Tổng đầy đủ bằng không, nên các độ trễ sau 47 có tổng $-9.278$. Mỗi độ trễ rất nhỏ, trung bình khoảng $-9.3/N$, nhưng gộp lại chúng triệt tiêu toàn bộ thời gian. Vì thế tổng phải dừng ở một cửa sổ, và một tổng dài hơn không tiến tới $\tau_\mathrm{int}$.
:::

::: answer exr:mce-ess-cost
(a) 1000 s, khoảng 17 phút. (b) Khoảng $10^8$ bước, 28 giờ. (c) Việc chỉnh chuỗi rẻ và tiết kiệm được một thừa số 100.
:::

::: solution exr:mce-ess-cost
(a) Chuỗi đã chỉnh đạt 0,0079 với một triệu bước của nó, trong $10^6 \times 10^{-3}$ s $= 1000$ s. (b) Sai số tỉ lệ với $\sqrt{\tau_\mathrm{int}/N}$, nên cùng sai số ấy cần $N = 10^6 \times 241/2.39 = 1.0 \times 10^8$ bước, tức $1.0 \times 10^5$ s, 28 giờ. (c) Vài lần chạy ngắn để chỉnh bước chỉ tốn vài phút, và chúng tiết kiệm hơn một ngày cho mỗi kết quả. Một lần chạy dài của một chuỗi chưa chỉnh phí gần hết thời gian của nó.
:::

## Chia khối

::: answer exr:mce-block-ar1
(a) Đó là biểu thức trong ngoặc của @eq:mce-var-mean với $N = b$. (b) Số hạng $\phi^b$ trở nên không đáng kể. (c) Khoảng 480 bước, cỡ 50 lần $\tau_\mathrm{int}$.
:::

::: solution exr:mce-block-ar1
(a) Một khối $b$ bước là một chuỗi $b$ bước. Theo @eq:mce-var-mean, $b$ nhân với phương sai của trung bình của nó là $1 + 2\sum_{k=1}^{b-1}(1 - k/b)\phi^k$, với $\sigma = 1$. Hãy dùng $\sum_{k=1}^{b-1}\phi^k = (\phi - \phi^b)/(1 - \phi)$ và $\sum_{k=1}^{b-1}k\phi^k = \phi[1 - b\phi^{b-1} + (b - 1)\phi^b]/(1 - \phi)^2$. Gom các số hạng lại, ta được $F(b) = 2\tau_\mathrm{int} - 2\phi(1 - \phi^b)/(b(1 - \phi)^2)$. (b) Khi $b \gg \tau_\mathrm{int}$, $\phi^b$ không đáng kể, và $F(b)/2\tau_\mathrm{int} = 1 - 2\phi/(2\tau_\mathrm{int}\, b(1 - \phi)^2)$. Với $\phi = 0.9$, hệ số là $1.8/(19 \times 0.01) = 9.47$. (c) Sai số bằng $\sqrt{F(b)/2\tau_\mathrm{int}}$ lần vùng phẳng, và mức 0,99 đòi hỏi $F/2\tau_\mathrm{int} = 0.980$, nên $9.47/b = 0.0199$ và $b = 476$. Đó là 50 lần $\tau_\mathrm{int}$. Quy tắc $20\tau_\mathrm{int}$ ở @sec:mce-binning đạt 97,5 phần trăm.
:::

::: answer exr:mce-blocks-few
(a) 8,9 và 27 phần trăm. (b) 201 khối. (c) Khoảng một triệu bước.
:::

::: solution exr:mce-blocks-few
(a) $1/\sqrt{126} = 0.089$ và $1/\sqrt{14} = 0.27$. (b) $1/\sqrt{2(n - 1)} = 0.05$ cho $n - 1 = 200$, nên $n = 201$. (c) Các khối cần $20 \times 241 = 4820$ bước, và 201 khối như thế tạo thành 969 000 bước. Chuỗi rụt rè một triệu bước nằm ngay ở giới hạn ấy, và vì thế vùng phẳng của nó trên @fig:mce-plateau hầu như không thấy rõ.
:::

::: answer exr:mce-tuned-blocks
(a) 2,35. (b) Thấp hơn 2 phần trăm. (c) 976 khối, và 2,3 phần trăm.
:::

::: solution exr:mce-tuned-blocks
(a) $\tau_\mathrm{int} = \tfrac12(0.007812/0.003607)^2 = 2.35$. (b) Nó thấp hơn 2,39 là 2 phần trăm, nằm trong độ bất định của sai số từ các khối. (c) $10^6/1024 = 976$ khối, với độ bất định tương đối $1/\sqrt{2 \times 975} = 0.023$. Các sai số từ các khối 256 và 1024 bước khớp nhau trong phạm vi ấy.
:::

## Phương pháp bootstrap

::: answer exr:mce-boot-distinct
(a) Mỗi lần rút bỏ qua nó với xác suất $1 - 1/N$. (b) 9,67 khi $N = 15$. (c) $1 - 1/\mathrm{e} = 0.632$.
:::

::: solution exr:mce-boot-distinct
(a) Mỗi lần trong $N$ lần rút chọn số đo đã cho với xác suất $1/N$, độc lập với nhau, nên số đo ấy không bao giờ được chọn với xác suất $(1 - 1/N)^N$. (b) Số các số đo phân biệt là tổng theo $N$ số đo, trong đó mỗi số đo góp 1 nếu được chọn và 0 nếu không. Trung bình của nó là $N[1 - (1 - 1/N)^N]$. Khi $N = 15$, giá trị này là $15(1 - 0.355) = 9.67$. (c) $(1 - 1/N)^N$ tiến tới $\mathrm{e}^{-1} = 0.368$, nên tỉ lệ tiến tới 0,632.
:::

::: answer exr:mce-boot-factor
(a) Mỗi lần rút là một số đo được chọn với trọng số $1/N$. (b) Hãy chia phương sai của một lần rút cho $N$. (c) 0,0132 s.
:::

::: solution exr:mce-boot-factor
(a) Một lần rút nhận mỗi số đo $x_i$ với xác suất $1/N$. Trung bình của nó là $N^{-1}\sum_i x_i = \bar x$, và phương sai của nó là $N^{-1}\sum_i (x_i - \bar x)^2 = (N - 1)s^2/N$. (b) $N$ lần rút của một mẫu là độc lập, nên phương sai của trung bình của chúng bằng phương sai của một lần rút chia cho $N$: $\operatorname{Var}(\bar x^*) = (N - 1)s^2/N^2$. (c) $\sqrt{14/15} \times 0.0137 = 0.0132$ s. Mười nghìn mẫu cho 0,0134 s, chênh 0,0002 s. Sai số ngẫu nhiên của $B = 10\,000$ mẫu là $0.0132/\sqrt{20\,000} = 0.0001$ s.
:::

::: hint exr:mce-median-exact
Mỗi lần rút bootstrap không vượt quá $v$ với xác suất $n_v/15$, trong đó $n_v$ là số các số đo không vượt quá $v$. Hãy đếm xem bao nhiêu trong 15 lần rút phải nằm tại hoặc dưới $v$ để giá trị nhỏ thứ tám cũng nằm ở đó.
:::

::: answer exr:mce-median-exact
(a) Giá trị nhỏ thứ tám không vượt quá $v$ khi và chỉ khi có từ 8 giá trị trở lên không vượt quá $v$. (b) $\sum_{j=8}^{15}\binom{15}{j}(7/15)^j(8/15)^{15-j}$. (c) 0,371; 0,391 và 0,188.
:::

::: solution exr:mce-median-exact
(a) Nếu có ít nhất 8 lần rút không vượt quá $v$, giá trị nhỏ thứ tám nằm trong số đó và không vượt quá $v$. Nếu chỉ có 7 lần hoặc ít hơn, giá trị nhỏ thứ tám lớn hơn $v$. (b) Số lần rút không vượt quá 2,00 s tuân theo phân bố nhị thức với 15 lần thử và $p = 7/15$. Trung vị không vượt quá 2,00 s khi số ấy từ 8 trở lên. (c) Cũng tổng ấy với $p = 4/15$, 7/15, 9/15 và 11/15 cho 0,0255; 0,3964; 0,7870 và 0,9747. Đó là xác suất để trung vị không vượt quá 1,99; 2,00; 2,03 và 2,06 s. Hiệu của chúng cho 0,371 với 2,00 s, 0,391 với 2,03 s và 0,188 với 2,06 s. Tần suất bootstrap là 0,377; 0,384 và 0,188. Chúng lệch khỏi các giá trị chính xác nhiều nhất 0,007, khoảng một lần rưỡi sai số ngẫu nhiên $\sqrt{0.37 \times 0.63/10\,000} = 0.005$.
:::

::: answer exr:mce-ratio-prop
(a) 0,68 và 1,05 phần trăm. (b) 0,025. (c) 1,2 sai số.
:::

::: solution exr:mce-ratio-prop
(a) $0.0137/2.0240 = 0.0068$ và $0.0105/0.9967 = 0.0105$. (b) Sai số tương đối của tỉ số là $\sqrt{0.0068^2 + 0.0105^2} = 0.0125$. Nhân với tỉ số 2,0308, nó cho 0,0254, hay 0,0253 nếu dùng các sai số chưa làm tròn. (c) $(2.0308 - 2)/0.0247 = 1.25$ sai số. Dữ liệu phù hợp với một chu kì tăng theo căn bậc hai của chiều dài.
:::

::: answer exr:mce-block-bootstrap
(a) Nó bằng $\sqrt{(N - 1)/N}\, s/\sqrt{N}$. (b) 0,0036 so với 0,079, chỉ bằng 1/22. (c) Các trung bình khối thế chỗ các số đo.
:::

::: solution exr:mce-block-bootstrap
(a) Việc lấy mẫu lại bỏ qua thứ tự của các điểm. Theo @exr:mce-boot-factor, sai số bootstrap của trung bình là $\sqrt{(N - 1)/N}\, s/\sqrt{N}$, và với $N$ lớn thì đó là sai số ngây thơ $s/\sqrt{N}$. (b) Với chuỗi rụt rè, $3.58/\sqrt{10^6} = 0.0036$, so với 0,079 tính từ $\hat\tau$. Tỉ số là 22, gần với $\sqrt{2 \times 241} = 21.9$. (c) Trung bình của chuỗi là trung bình của $n$ trung bình khối $m_j$. Một mẫu gồm $n$ khối rút có hoàn lại có trung bình với phương sai bootstrap bằng $(n - 1)s_m^2/n^2$, theo @exr:mce-boot-factor áp dụng cho các $m_j$. Với các khối dài hơn nhiều so với $\tau_\mathrm{int}$, các trung bình khối gần như độc lập, và đại lượng này là $\epsilon(b)^2$ của @eq:mce-blocks, sai khác một thừa số $(n - 1)/n$.
:::

## Phương pháp jackknife

::: answer exr:mce-jack-mean
(a) Hãy trừ $\bar x$ khỏi $(N\bar x - x_i)/(N - 1)$. (b) Các độ lệch $x_i - \bar x$ có tổng bằng không. (c) $\sigma_\mathrm{J}^2 = \sum_i (x_i - \bar x)^2/(N(N - 1)) = s^2/N$.
:::

::: solution exr:mce-jack-mean
(a) Khi bỏ $x_i$, tổng các số đo là $N\bar x - x_i$, nên $\bar x_{(i)} = (N\bar x - x_i)/(N - 1)$. Khi đó $\bar x_{(i)} - \bar x = (N\bar x - x_i - (N - 1)\bar x)/(N - 1) = -(x_i - \bar x)/(N - 1)$. (b) Lấy tổng theo $i$, vế phải cho $-\sum_i (x_i - \bar x)/(N - 1) = 0$. Vậy $\bar\theta_{(\cdot)} = \bar x = \theta$, và $b_\mathrm{J} = (N - 1)(\bar x - \bar x) = 0$. Trung bình không có độ chệch, và phương pháp jackknife không tìm thấy độ chệch nào. (c) Theo (a) và (b), $\theta_{(i)} - \bar\theta_{(\cdot)} = -(x_i - \bar x)/(N - 1)$. Khi đó @eq:mce-jack-error cho $\sigma_\mathrm{J}^2 = \frac{N - 1}{N} \sum_i \frac{(x_i - \bar x)^2}{(N - 1)^2} = \frac{1}{N} \frac{\sum_i (x_i - \bar x)^2}{N - 1} = \frac{s^2}{N}$.
:::

::: hint exr:mce-jack-var
Khi bỏ $x_i$, trung bình dời tới $\bar x - d_i/(N - 1)$, và các độ lệch còn lại có tổng $-d_i$.
:::

::: answer exr:mce-jack-var
(a) Hãy khai triển bình phương của $d_j + d_i/(N - 1)$ rồi lấy tổng theo $j \ne i$. (b) Trung bình là $S(N - 2)/(N - 1)^2$. (c) $\theta_\mathrm{J} = S/N + S/(N(N - 1)) = S/(N - 1)$, và $b_\mathrm{J} = -0.00018648$ s$^2$.
:::

::: solution exr:mce-jack-var
(a) Theo @exr:mce-jack-mean, trung bình khi bỏ $x_i$ là $\bar x - d_i/(N - 1)$. Các số đo còn lại lệch khỏi nó những lượng $d_j + d_i/(N - 1)$. Tổng bình phương của chúng là $\sum_{j \ne i} d_j^2 + \frac{2 d_i}{N - 1}\sum_{j \ne i} d_j + \frac{d_i^2}{N - 1}$. Tổng thứ nhất là $S - d_i^2$ và tổng thứ hai là $-d_i$. Kết quả là $S - d_i^2 - d_i^2/(N - 1) = S - N d_i^2/(N - 1)$. (b) Giá trị jackknife là $\theta_{(i)} = [S - N d_i^2/(N - 1)]/(N - 1)$. Trung bình của $d_i^2$ theo $i$ là $S/N$, nên $\bar\theta_{(\cdot)} = [S - S/(N - 1)]/(N - 1) = S(N - 2)/(N - 1)^2$. Khi đó $b_\mathrm{J} = (N - 1)[S(N - 2)/(N - 1)^2 - S/N] = S\,\frac{N(N - 2) - (N - 1)^2}{N(N - 1)} = -\frac{S}{N(N - 1)}$. (c) $\theta_\mathrm{J} = S/N + S/(N(N - 1)) = S/(N - 1) = s^2$. Với 15 chu kì, $S = 15 \times 0.0026107 = 0.039161$ s$^2$, và $b_\mathrm{J} = -0.039161/210 = -0.00018648$ s$^2$.
:::

::: answer exr:mce-g-bias
(a) $g'' = 6g/T^2$. (b) 0,00132 m/s$^2$ và 0,130 m/s$^2$, tỉ số là 0,010. (c) 6,7 phần trăm.
:::

::: solution exr:mce-g-bias
(a) Các đạo hàm là $g' = -8\pi^2 L/T^3 = -2g/T$ và $g'' = 24\pi^2 L/T^4 = 6g/T^2$. Tới bậc hai, $g(\bar T) = g(\mu) + g'(\mu)(\bar T - \mu) + \tfrac12 g''(\mu)(\bar T - \mu)^2$. Số hạng bậc nhất có trung bình bằng không, và bình phương có trung bình $\sigma_{\bar T}^2$. Vậy trung bình của $g(\bar T)$ vượt $g(\mu)$ một lượng $3g\,\sigma_{\bar T}^2/\mu^2$. (b) Tỉ số là $(3g\,\sigma_{\bar T}^2/\mu^2)/(2g\,\sigma_{\bar T}/\mu) = 1.5\,\sigma_{\bar T}/\mu$. Với $g = 9.637$ m/s$^2$ và $\sigma_{\bar T}/\bar T = 0.006747$, độ chệch là $3 \times 9.637 \times 0.006747^2 = 0.00132$ m/s$^2$. Sai số là $2 \times 9.637 \times 0.006747 = 0.130$ m/s$^2$, và tỉ số là 0,0101. (c) $1.5\,\sigma_{\bar T}/\mu = 0.1$ đòi hỏi $\sigma_{\bar T}/\mu = 0.067$. Độ tản mát của một chu kì riêng lẻ của con lắc dài chỉ là 2,6 phần trăm. Vì thế độ chệch của $g$ tính từ các chu kì bấm giờ vẫn nhỏ hơn một phần mười sai số, ngay cả với một chu kì.
:::

## Khi việc lấy mẫu lại thất bại

::: answer exr:mce-block-jack
(a) Chuỗi khi bỏ khối $j$ có tổng $b(n\bar x - m_j)$ trên $b(n - 1)$ bước. (b) Sai số jackknife của $n$ trung bình khối là $s_m/\sqrt n$. (c) 0,0078, tức sai số ngây thơ, và 0,0335.
:::

::: solution exr:mce-block-jack
(a) Tổng của chuỗi là $N\bar x = b\sum_j m_j = bn\bar x$. Khi bỏ khối $j$, tổng còn lại là $b(n\bar x - m_j)$ trên $b(n - 1)$ bước, và trung bình là $(n\bar x - m_j)/(n - 1)$. (b) Đây là các trung bình jackknife của $n$ số $m_j$, có trung bình là $\bar x$. Theo @exr:mce-jack-mean, sai số jackknife của chúng là $s_m/\sqrt n$, trong đó $s_m$ là độ lệch chuẩn của các trung bình khối. Với $n = N/b$, đây đúng là $\epsilon(b)$ của @eq:mce-blocks. (c) Các điểm riêng lẻ là các khối một bước, nên phương pháp jackknife cho $\epsilon(1) = 0.0078$, tức sai số ngây thơ. Các khối 256 bước cho $\epsilon(256) = 0.0335$, gần với giá trị chính xác 0,0340. Sai số chính xác gấp 4,4 lần sai số jackknife theo từng điểm.
:::

::: answer exr:mce-boot-max
(a) 0,636, so với 0,632 từ các mẫu. (b) 0,234, so với 0,235. (c) Số đo lớn nhất không vượt quá $x$ khi cả $N$ số đo đều như vậy, với xác suất $x^N$. Với $N = 50$, trung bình là 0,980 và độ lệch chuẩn là 0,0192.
:::

::: solution exr:mce-boot-max
(a) Giá trị lớn nhất của một mẫu bằng $x_{[1]}$ khi mẫu chứa $x_{[1]}$. Theo @exr:mce-boot-distinct, một mẫu bỏ sót nó với xác suất $(1 - 1/N)^N$. Với $N = 50$, $1 - 0.98^{50} = 1 - 0.3642 = 0.6358$. Con số 6321 mẫu thấp hơn 6358 là 37, nằm trong sai số ngẫu nhiên $\sqrt{10\,000 \times 0.636 \times 0.364} = 48$. (b) Giá trị lớn nhất bằng $x_{[2]}$ khi mẫu không chứa $x_{[1]}$ nhưng chứa $x_{[2]}$. Mẫu không chứa $x_{[1]}$ với xác suất $(1 - 1/N)^N$, và không chứa cả hai với xác suất $(1 - 2/N)^N$. Hiệu của hai xác suất này là xác suất cần tìm. Với $N = 50$, nó bằng $0.3642 - 0.96^{50} = 0.3642 - 0.1299 = 0.2343$. Cột ấy chứa 2348 mẫu, và sai số ngẫu nhiên là 42. (c) Các số đo độc lập, nên cả $N$ số đo nằm dưới $x$ với xác suất $x^N$. Đạo hàm của nó là mật độ $N x^{N-1}$. Trung bình là $\int_0^1 x \cdot N x^{N-1}\, dx = N/(N + 1)$, và trung bình bình phương là $N/(N + 2)$. Phương sai là $N/(N + 2) - N^2/(N + 1)^2 = N/((N + 1)^2 (N + 2))$. Với $N = 50$, trung bình là 0,9804 và độ lệch chuẩn là 0,0192. Bootstrap cho 0,0170.
:::

::: answer exr:mce-coverage
(a) 1,600 so với 4,303: khoảng Student rộng gấp 2,69 lần. (b) 1,927 so với 2,045, chỉ rộng hơn 6 phần trăm. (c) 0,749 so với 0,741, và 0,811 so với 0,813.
:::

::: solution exr:mce-coverage
(a) $1.96\sqrt{2/3} = 1.600$, và $4.303/1.600 = 2.69$. (b) $1.96\sqrt{29/30} = 1.927$, và $2.045/1.927 = 1.061$. (c) Khoảng phân vị trải tới khoảng $\pm 1.600$ theo đơn vị $s/\sqrt N$. Vì thế nó phải chứa trung bình thật với xác suất 0,749, và các mẫu mô phỏng cho 0,741. Khoảng $\pm 1.96\,s/\sqrt N$ phải chứa trung bình thật với xác suất 0,811, và các mẫu mô phỏng cho 0,813. Cả hai chênh lệch đều nhỏ hơn sai số ngẫu nhiên của 4000 mẫu, $\sqrt{0.75 \times 0.25/4000} = 0.007$. Phần lớn sự thiếu hụt độ phủ đến từ việc dùng một hệ số của phân bố chuẩn ở chỗ lẽ ra phải dùng hệ số Student.
:::

## Thực hành: một chu kì đo bằng điện thoại

::: answer exr:mce-lab-ends
(a) $T_i$ và $T_{i+1}$ có chung lần cắt $t_i$ với dấu ngược nhau. (b) Biểu thức trong ngoặc của @eq:mce-var-mean bằng $1/N$. (c) $\sigma_t = 1.31$ ms, sai số là 0,0168 ms, và cần 12 100 chu kì độc lập để có cùng sai số ấy.
:::

::: solution exr:mce-lab-ends
(a) $T_i = t_i^0 - t_{i-1}^0 + e_i - e_{i-1}$, nên $\operatorname{Var}(T_i) = \sigma_t^2 + \sigma_t^2 = 2\sigma_t^2$. Hai chu kì kề nhau có chung $e_i$, với dấu $+$ trong $T_i$ và dấu $-$ trong $T_{i+1}$. Vậy $\operatorname{Cov}(T_i, T_{i+1}) = -\sigma_t^2$. Các chu kì cách xa hơn không có chung lần cắt nào, và hiệp phương sai của chúng bằng không. (b) Biểu thức trong ngoặc là $1 + 2(1 - 1/N)(-\tfrac12) = 1/N$. Với $\sigma^2 = 2\sigma_t^2$, $\operatorname{Var}(\bar T) = 2\sigma_t^2/N^2$. Tính từ hai đầu, $\operatorname{Var}((t_N - t_0)/N) = (\sigma_t^2 + \sigma_t^2)/N^2$, cũng như vậy. (c) $\sigma_t = s/\sqrt2 = 1.31$ ms, và sai số là $s/N = 1.85/110 = 0.0168$ ms. Các chu kì độc lập cho $s/\sqrt{N'}$, bằng $s/N$ khi $N' = N^2 = 12\,100$. Đó là sáu giờ dao động.
:::

::: answer exr:mce-lab-amplitude
(a) 1,79680 s và 1,79525 s, cách nhau 1,55 ms. (b) 0,18 phần trăm. (c) Khoảng 410 s.
:::

::: solution exr:mce-lab-amplitude
(a) $1.79428 \times (1 + 0.150^2/16) = 1.79428 \times 1.001406 = 1.79680$ s, và $1.79428 \times (1 + 0.093^2/16) = 1.79428 \times 1.000541 = 1.79525$ s. Chúng chênh nhau 1,55 ms, đúng bằng độ tụt của đường mô hình trên @fig:mce-lab-periods. (b) $g$ tỉ lệ với $1/T^2$, nên công thức đơn giản cho $g/1.00090^2 = 0.99820\,g$, tức thấp hơn 0,18 phần trăm. (c) $\tau_\mathrm{d} = 196/\ln(0.150/0.093) = 196/0.478 = 410$ s. Giá trị đó cao hơn 400 s là 2,5 phần trăm. Các biên độ được đọc với độ chính xác cỡ 0,01, và một sai số 1 phần trăm trong tỉ số của chúng làm $\tau_\mathrm{d}$ dời đi 2 phần trăm.
:::

::: answer exr:mce-lab-data
(a) Cả hai cách đều cho 1,795879 s, và $\hat\rho(1) = -0.485$. (b) 1,796255 s và 1,795504 s, với sai số 0,034 ms tính từ hai đầu và 0,25 ms theo sai số ngây thơ. (c) Cách nhau 16 sai số theo sai số từ hai đầu, và 2,1 sai số theo sai số ngây thơ. Sự trôi là có thật.
:::

::: solution exr:mce-lab-data
(a) Trung bình của các chu kì là 1,7958793 s, còn $(198.6087 - 1.0620)/110 = 1.7958791$ s. Chúng chỉ chênh nhau do việc làm tròn các lần cắt trong tệp, vì tổng các chu kì bằng $t_{110} - t_0$. Tương quan giữa các chu kì kề nhau là $\hat\rho(1) = -0.485$. (b) Năm mươi lăm chu kì đầu có trung bình 1,796255 s, và 55 chu kì cuối có trung bình 1,795504 s. Sai số từ hai đầu là $1.85/55 = 0.034$ ms cho mỗi nửa, và sai số ngây thơ là $1.85/\sqrt{55} = 0.25$ ms. (c) Hai nửa chênh nhau 0,751 ms. Theo hai đầu, sai số của hiệu là $\sqrt2 \times 0.034 = 0.048$ ms, nên hiệu bằng 16 sai số. Theo sai số ngây thơ, $\sqrt2 \times 0.25 = 0.35$ ms, hiệu chỉ bằng 2,1 sai số. Sự trôi là có thật, và mô hình của biên độ giải thích được nó. Sai số ngây thơ lẽ ra đã che giấu nó.
:::

## Những quan niệm sai

::: answer exr:mce-thin
(a) $\operatorname{Var}\big(\frac1k\sum_j \bar x_j\big) \le \big(\frac1k\sum_j \sigma_{\bar x_j}\big)^2$. (b) 1,035 và 0,500. (c) 0,00426; 0,00444 và 0,00977: cả chuỗi, $k = 1$, là tốt nhất.
:::

::: solution exr:mce-thin
(a) Lấy $N$ là một bội của $k$. Mỗi bước thuộc về một chuỗi đã tỉa, và mỗi chuỗi đã tỉa có $N/k$ bước. Vậy trung bình của cả chuỗi là $\frac1k\sum_j \bar x_j$. Phương sai của nó là $k^{-2}\sum_{j,l}\operatorname{Cov}(\bar x_j, \bar x_l)$. Mỗi hiệp phương sai không vượt quá phương sai chung $\sigma_1^2$ của các trung bình đã tỉa, nên phương sai không vượt quá $\sigma_1^2$. Nó chỉ bằng $\sigma_1^2$ khi $k$ trung bình tương quan hoàn toàn. (b) Khi $k = 10$, $0.9^{10} = 0.3487$ và $\tau_\mathrm{int} = 1.3487/(2 \times 0.6513) = 1.035$. Khi $k = 100$, $0.9^{100} = 0.00003$ và $\tau_\mathrm{int} = 0.500$. (c) Sai số là $\sqrt{2\tau_\mathrm{int}\,k/N}$. Khi $k = 1$, $\sqrt{19/1\,048\,576} = 0.00426$. Khi $k = 10$, $\sqrt{2.070/104\,858} = 0.00444$. Khi $k = 100$, $\sqrt{1.000/10\,486} = 0.00977$. Cả chuỗi cho sai số nhỏ nhất, đúng như (a) đòi hỏi.
:::
