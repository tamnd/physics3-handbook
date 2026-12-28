---
title: Bài tập
source: content/F6-data-analysis-for-physicists/01-probability-for-data/exercises.md
source_hash: "694cd928"
translator: agent:m1ch08
reviewed_by: ""
---

## Xác suất là gì

::: exercise exr:prb-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Một khoảng kì vọng 1,4 sự kiện và chứa 7. Sự ngẫu nhiên cho 7 sự kiện trở lên thường đến đâu? (b) Một máy dò có $\varepsilon = 0.95$ cho mỗi lepton tìm thấy trọn vẹn bao nhiêu phần các sự kiện bốn lepton? (c) Hai mươi lần đạt trong hai mươi lần thử nói gì về hiệu suất? Ở chỗ bạn đoán sai, hãy nói bạn đã bỏ sót ý nào của chương.
:::

::: exercise exr:prb-dice {level=1 kind=computation}
Gieo hai con xúc xắc cân đối. (a) Dùng quy tắc cộng có phần chồng lấn để tìm xác suất có ít nhất một mặt sáu. (b) Tìm lại nó bằng 1 trừ xác suất không có mặt sáu nào. (c) Vì sao $1/6 + 1/6$ là sai?
:::

::: exercise exr:prb-base-rate {level=1 kind=computation}
Phép nhận dạng của @ex:prb-lepton-id được dùng trên một mẫu mà cứ một nghìn ứng viên thì có một electron thật. (a) $P(\text{thật} \mid \text{đạt})$ bằng bao nhiêu? (b) Tỉ lệ vết giả phải bằng bao nhiêu để một nửa số ứng viên đạt là thật?
:::

::: exercise exr:prb-two-tags {level=2 kind=computation}
Một ứng viên phải đạt hai phép nhận dạng. Mỗi phép nhận một electron thật với xác suất 0,95 và một vết giả với 0,01, và hai phép độc lập với nhau. Cứ mười ứng viên thì có một là thật. (a) Xác suất để một ứng viên đạt cả hai phép là thật bằng bao nhiêu? (b) Hai phép nhận dạng dùng cùng một nhiệt lượng kế. Khi đó con số nào đáng ngờ nhất, và nó sẽ dịch theo chiều nào?
:::

## Hiệu suất và phân bố nhị thức

::: exercise exr:prb-binomial-moments {level=2 kind=derivation}
(a) Chứng tỏ rằng $k \binom{n}{k} = n \binom{n-1}{k-1}$. (b) Dùng nó để chứng tỏ từ @eq:prb-binomial rằng $\sum_k k\,P(k \mid n, \varepsilon) = n\varepsilon$, không dùng mẹo tổng các lần thử. (c) Kiểm tra kết quả với $n = 2$ bằng cách liệt kê ba giá trị của $k$.
:::

::: exercise exr:prb-two-of-four {level=2 kind=computation}
Mỗi lepton trong bốn lepton được tìm thấy với $\varepsilon = 0.95$, độc lập với nhau. (a) Xác suất tìm thấy ít nhất hai lepton là bao nhiêu? (b) Một bộ kích hoạt phát tín hiệu nếu ít nhất một trong bốn lepton đạt một phép thử có hiệu suất 0,9. Hiệu suất của nó cho sự kiện là bao nhiêu? (c) Vì sao các phép chọn lọc cần cả bốn lepton dễ hỏng hơn các bộ kích hoạt chỉ cần một?
:::

::: exercise exr:prb-tag-probe-size {level=2 kind=computation}
Một phép nhận dạng muon có hiệu suất gần 0,94. (a) Phép gắn thẻ và thăm dò cần bao nhiêu đầu dò để $u(\hat\varepsilon) = 0.001$? (b) Người ta muốn biết hiệu suất trong 10 khoảng động lượng, mỗi khoảng chính xác tới 0,001. Khi đó cần bao nhiêu đầu dò? (c) Điều gì đặt một mức sàn dưới độ bất định mà thêm đầu dò cũng không hạ được?
:::

::: exercise exr:prb-rule-three {level=1 kind=computation}
Một bộ kích hoạt được thử trên 300 sự kiện, và không lần nào trượt. (a) Quy tắc số ba cho cận trên nào của tỉ lệ trượt? (b) Tìm cận chính xác từ $\varepsilon^n = 0.05$. (c) Cần bao nhiêu sự kiện để đưa cận xuống dưới 0,001?
:::

## Số đếm trên nền phông

::: exercise exr:prb-poisson-limit {level=2 kind=derivation}
(a) Chứng tỏ rằng $(1 - \mu/n)^n$ tiến tới $e^{-\mu}$ khi $n$ tăng, bằng cách lấy logarit của nó và dùng $\ln(1 - x) = -x - x^2/2 - \cdots$. (b) Tính $(1 - \mu/n)^n$ với $\mu = 2$, $n = 10$ và $n = 1000$, rồi so với $e^{-2}$. (c) Ô (b) của @fig:prb-poisson-limit cho thấy cột nhị thức ở $k = 0$ thấp hơn hẳn chấm của nó. Cột đó là con số nào trong các số bạn vừa tính?
:::

::: exercise exr:prb-single-bin {level=1 kind=computation}
Khoảng từ 124 đến 127 GeV chứa 7 sự kiện, và phông phẳng là 1,4 mỗi khoảng. (a) Tìm $P(7 \mid 1.4)$ và $P(k \ge 7 \mid 1.4)$. (b) Vì sao số thứ hai mới là số nên báo cáo? (c) @fig:prb-opening có 37 khoảng. Tìm xác suất để ít nhất một khoảng trong số đó, chỉ với phông, đạt tới một đuôi nhỏ như vậy.
:::

::: exercise exr:prb-sum-poisson {level=2 kind=computation}
Giả sử phông 4,2 sự kiện trong cửa sổ được chia đều cho sáu số đếm của @fig:prb-channels, mỗi số 0,7. (a) Theo @eq:prb-poisson-sum, xác suất để sáu số đếm cộng lại được từ 12 trở lên là bao nhiêu? (b) Xác suất để một số đếm cho trước đạt từ 6 trở lên là bao nhiêu, và để ít nhất một trong sáu số đạt như vậy là bao nhiêu? (c) Nêu hai lí do vì sao chia đều không đúng với các dữ liệu này.
:::

::: exercise exr:prb-excess {level=2 kind=computation}
Một sinh viên viết phần dư của cửa sổ là $12 - 4.2 = 7.8$ sự kiện với độ bất định $\sqrt{7.8}$. (a) $\sqrt{7.8}$ sai ở đâu? (b) Hãy cho độ bất định chuẩn của phần dư từ số đếm 12 và độ bất định 1,12 của $b$, như trong @eq:dis-net-rate. (c) Số hạng nào trong hai số hạng chiếm ưu thế, và điều gì sẽ làm nó giảm?
:::

::: exercise exr:prb-sideband-choice {level=3 kind=context}
Ba cách chọn dải biên cho $b = 2.25$, 4,2 và 4,5, và các đuôi từ $4.5 \times 10^{-6}$ đến 0,0024. (a) Liệt kê những gì một dải biên tốt cần có: khoảng cách tới cửa sổ, độ rộng, tính đối xứng, và không chứa tín hiệu. (b) Lập luận cho một trong ba cách chọn, khi nhìn vào phổ của @fig:prb-sidebands. (c) Viết quy tắc bạn sẽ cố định trước khi nhìn vào cửa sổ, và nói vì sao nó phải được cố định trước.
:::

## Nhiễu Gauss và đuôi dày

::: exercise exr:prb-gauss-nine {level=1 kind=computation}
Một cửa sổ kì vọng 9 sự kiện phông và chứa 18. (a) Tìm đuôi Gauss bằng @eq:prb-gauss-tail, có và không có nửa số đếm. (b) Đuôi Poisson $P(k \ge 18 \mid 9)$ là 0,0053. Mỗi đáp số Gauss nhỏ đi bao nhiêu lần? (c) So với hệ số 7,5 của 12 trên 4,2, và nói vì sao ở đây nó nhỏ hơn.
:::

::: exercise exr:prb-largest-sample {level=3 kind=computation}
Dữ liệu LIGO của @sec:prb-gaussian có 16 711 680 mẫu. (a) Nếu chúng là các mẫu Gauss độc lập, bạn kì vọng trung bình có một mẫu nằm ngoài giá trị $|z|$ nào? (b) So với các mẫu lớn nhất của @fig:prb-ligo-noise ngoài nhiễu đột biến, 5,47 và 5,32. (c) Các mẫu liền nhau tương quan với nhau, nên số mẫu độc lập ít hơn. Điều đó làm đáp số của câu (a) tăng hay giảm?
:::

## Những đại lượng tính từ dữ liệu

::: exercise exr:prb-two-photons {level=2 kind=derivation}
Một hạt phân rã thành hai photon, có năng lượng $E_1$ và $E_2$, bay theo hai hướng hợp với nhau góc $\theta$. Một photon có $|\mathbf{p}| = E$. (a) Từ @eq:prb-mass viết cho hai hạt, hãy chứng tỏ rằng $m^2 = 2E_1E_2(1 - \cos\theta)$. (b) Với $m = 125$ GeV, $E_1 = 100$ GeV và $E_2 = 50$ GeV, hãy tìm $\theta$. (c) Góc nhỏ nhất mà hai photon 62,5 GeV mỗi hạt có thể có khi đến từ hạt này là bao nhiêu?
:::

::: exercise exr:prb-z-width {level=2 kind=data}
Đọc các sự kiện từ 80 đến 100 GeV bằng gói `fourlep`. (a) Tính độ lệch chuẩn của chúng và `RobustSigma`. (b) Bỏ hai sự kiện xa trung vị nhất rồi tính lại cả hai. (c) Thước đo nào xê dịch nhiều hơn, và vì sao đó là thước đo nên tránh với một đỉnh Breit-Wigner?
:::
