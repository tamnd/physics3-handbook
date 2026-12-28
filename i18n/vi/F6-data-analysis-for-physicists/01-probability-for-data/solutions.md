---
title: Lời giải
source: content/F6-data-analysis-for-physicists/01-probability-for-data/solutions.md
source_hash: "fef009d8"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:prb-ready
1. $u(N) = \sqrt{400} = 20$.
2. $P(0) = e^{-2} = 0.135$.
3. 14 nằm trên giá trị trung bình hai độ lệch chuẩn, nên khoảng 0,023 số lần đọc.
4. Giá trị trung bình của $M$ lần chạy dao động quanh giá trị trung bình chính xác một lượng bằng độ lệch chuẩn của một lần chạy chia cho $\sqrt{M}$. Một dung sai cố định sẽ quá lỏng khi có nhiều lần chạy, và sẽ làm mã đúng thất bại khi có ít lần chạy.
:::

::: answer chk:prb-rules
1. $P(\text{không ra sáu}) = 1 - 1/6 = 5/6$.
2. $P(\text{trượt}) = 1 - 0.104 = 0.896$, hoặc $0.005 + 0.891$ từ các lá của @fig:prb-tree.
3. $P(\text{thật} \mid \text{trượt}) = 0.005/0.896 = 0.0056$.
:::

::: answer chk:prb-binomial
1. $0.9^2 = 0.81$.
2. $\binom{4}{2}\,0.5^2\,0.5^2 = 6/16 = 0.375$.
3. $3/50 = 0.06$.
:::

::: answer chk:prb-poisson
1. Phân bố Poisson với giá trị trung bình $1.5 + 2.5 = 4$, theo @eq:prb-poisson-sum.
2. $b = 20 \times 10/40 = 5.0$ và $u(b) = \sqrt{20} \times 0.25 = 1.1$, nên $b = 5.0 \pm 1.1$.
3. $1 - P(0) = 1 - e^{-1} = 0.632$.
:::

::: answer chk:prb-gaussian
1. $z = (34.5 - 25)/5 = 1.9$, nên đuôi vào khoảng 0,029. Đuôi Poisson là 0,034.
2. Phân bố Poisson có giá trị trung bình nhỏ thì lệch về bên phải và có đuôi dài hơn ở phía ấy. Phân bố Gauss đối xứng giảm như $e^{-z^2/2}$, nhanh hơn đuôi Poisson.
3. Khoảng $10^8 \times 5.7 \times 10^{-7} = 57$.
:::

::: answer chk:prb-transform
1. Tổng năng lượng là 125 GeV và tổng động lượng là $(-5, 0, 0)$ GeV, nên $m = \sqrt{125^2 - 5^2} = 124.9$ GeV.
2. $x = \sqrt{y}$ và $\mathrm{d}y/\mathrm{d}x = 2x$, nên $f_y(y) = 1/(2\sqrt{y}) = 1$ tại $y = 0.25$.
3. Phân bố Breit-Wigner có đuôi dày, và vài sự kiện ở xa kéo độ lệch chuẩn lên. Thước đo bền vững không bị chúng làm xê dịch.
:::

::: answer chk:prb-lab
1. Thứ tự các cột có thể khác nhau giữa các tệp, như giữa các tệp thô và bản trích. Tên cột tìm đúng cột trong cả hai, và một tên bị thiếu sẽ báo lỗi.
2. Có với 121,00 GeV, vì `Count` tính cả biên dưới. Không với 130,00 GeV, vì nó bỏ biên trên.
3. $b = 18 \times 9/36 = 4.5$.
:::

## Xác suất là gì

::: answer exr:prb-predict-check
(a) Khoảng một lần trong 1600: $P(k \ge 7 \mid 1.4) = 0.00062$. (b) 0,81. (c) Không phải là hiệu suất bằng 1: tỉ lệ trượt nhỏ hơn $3/20 = 0.15$ ở mức 95 phần trăm.
:::

::: solution exr:prb-predict-check
(a) Đuôi được tính ở @sec:prb-poisson. Nhiều người đoán một phần mười hoặc một phần trăm, vì 7 trông không xa 1,4 lắm. Các xác suất Poisson giảm theo thừa số $1.4/(k+1)$ từ số đếm này sang số đếm kế tiếp, và như thế là giảm nhanh. (b) $0.95^4 = 0.81$ theo @eq:prb-four: mất một lepton trong hai mươi thành ra mất một sự kiện trong năm. (c) @eq:prb-efficiency cho độ bất định 0 khi $k = n$, điều này không thể đúng. Quy tắc số ba, @eq:prb-rule-of-three, chặn tỉ lệ trượt ở $3/n$.
:::

::: answer exr:prb-dice
(a) và (b) $11/36 = 0.306$. (c) Nó đếm lần gieo được hai mặt sáu hai lần.
:::

::: solution exr:prb-dice
(a) Mỗi con xúc xắc ra mặt sáu với xác suất $1/6$, và cả hai cùng ra với $1/36$ theo quy tắc nhân cho các lần gieo độc lập. Quy tắc cộng có phần chồng lấn cho $1/6 + 1/6 - 1/36 = 11/36$. (b) Không con nào ra mặt sáu có xác suất $(5/6)^2 = 25/36$, nên có ít nhất một mặt sáu có xác suất $1 - 25/36 = 11/36$. (c) Hai mệnh đề "con thứ nhất ra mặt sáu" và "con thứ hai ra mặt sáu" có thể cùng đúng. Cộng các xác suất của chúng là đếm trường hợp hai mặt sáu hai lần; $1/6 + 1/6 = 12/36$ thừa $1/36$.
:::

::: answer exr:prb-base-rate
(a) 0,087. (b) Tỉ lệ vết giả 0,00095.
:::

::: solution exr:prb-base-rate
(a) Thật và đạt có xác suất $0.95 \times 0.001 = 0.00095$. Giả và đạt có $0.01 \times 0.999 = 0.00999$. Định lí Bayes cho $0.00095/(0.00095 + 0.00999) = 0.087$. Cứ mười hai ứng viên đạt thì mười một là vết giả. (b) Một nửa số ứng viên đạt là thật khi hai tích bằng nhau: $0.95 \times 0.001 = f \times 0.999$, nên $f = 0.00095$. Tín hiệu hiếm hơn mười lần thì tỉ lệ vết giả phải giảm hơn mười lần mới theo kịp.
:::

::: answer exr:prb-two-tags
(a) 0,9990. (b) Tỉ lệ vết giả của cặp phép thử, $0.01^2$, và nó sẽ tăng.
:::

::: solution exr:prb-two-tags
(a) Nếu các phép thử độc lập, một electron thật đạt cả hai với xác suất $0.95^2 = 0.9025$, và một vết giả với $0.01^2 = 0.0001$. Khi đó $P(\text{thật} \mid \text{đạt cả hai}) = 0.1 \times 0.9025/(0.1 \times 0.9025 + 0.9 \times 0.0001) = 0.09025/0.09034 = 0.9990$. (b) Một vết giả đã lừa được nhiệt lượng kế một lần, chẳng hạn một pion tạo thác hạt sớm, thường cũng lừa được nó lần thứ hai. Khi đó các vết giả đạt phép thử thứ nhất sẽ đạt phép thứ hai thường hơn 0,01 rất nhiều. Tỉ lệ của cặp nằm giữa $0.01^2$ và 0,01, và đáp số của (a) quá cao. Hiệu suất $0.95^2$ ít đáng ngờ hơn, nhưng nó cũng sẽ tăng vì cùng lí do.
:::

## Hiệu suất và phân bố nhị thức

::: answer exr:prb-binomial-moments
(a) Cả hai vế đều bằng $n!/((k-1)!\,(n-k)!)$. (b) Tổng bằng $n\varepsilon$ nhân với một tổng nhị thức trên $n - 1$ lần thử, mà tổng ấy bằng 1. (c) Với $\varepsilon = 0.3$ nó cho 0,6.
:::

::: solution exr:prb-binomial-moments
(a) $k \binom{n}{k} = k\,n!/(k!\,(n-k)!) = n!/((k-1)!\,(n-k)!)$, và $n \binom{n-1}{k-1} = n\,(n-1)!/((k-1)!\,(n-k)!)$ cũng vậy. (b) Số hạng $k = 0$ không đóng góp gì. Với $k \ge 1$,
$$ \sum_{k=1}^{n} n \binom{n-1}{k-1} \varepsilon^k (1 - \varepsilon)^{n-k} = n\varepsilon \sum_{j=0}^{n-1} \binom{n-1}{j} \varepsilon^j (1 - \varepsilon)^{n-1-j} = n\varepsilon , $$
với $j = k - 1$. Tổng cuối là phân bố nhị thức của $n - 1$ lần thử, cộng trên mọi giá trị của nó, nên bằng 1. (c) Với $n = 2$, các giá trị là $k = 0$, 1 và 2 với các xác suất $(1 - \varepsilon)^2$, $2\varepsilon(1 - \varepsilon)$ và $\varepsilon^2$. Giá trị trung bình là $2\varepsilon(1 - \varepsilon) + 2\varepsilon^2 = 2\varepsilon$. Với $\varepsilon = 0.3$ nó bằng 0,6.
:::

::: answer exr:prb-two-of-four
(a) 0,99952. (b) 0,9999. (c) Mất bất kì một vật nào trong bốn vật là mất cả sự kiện.
:::

::: solution exr:prb-two-of-four
(a) Theo @eq:prb-binomial với $n = 4$, các trường hợp $k = 2$, 3 và 4 có xác suất $6 \times 0.95^2 \times 0.05^2 = 0.01354$, $4 \times 0.95^3 \times 0.05 = 0.17148$ và $0.95^4 = 0.81451$. Chúng cộng lại được 0,99952. (b) Bộ kích hoạt chỉ hỏng khi cả bốn đều trượt, với xác suất $0.1^4 = 0.0001$. Vậy nó phát tín hiệu với xác suất 0,9999. (c) Đòi cả bốn là nhân bốn hiệu suất nhỏ hơn 1, và mỗi lần mất là mất hẳn. Chỉ đòi một là cho bốn cơ hội, và lúc này các tỉ lệ trượt mới nhân với nhau. Vì thế một bộ kích hoạt có thể hiệu quả với những bộ phận tầm thường, còn một phép chọn lọc đầy đủ cần mọi bộ phận đều xuất sắc.
:::

::: answer exr:prb-tag-probe-size
(a) 56 400. (b) 564 000. (c) Độ tinh khiết của các đầu dò và cách chúng được chọn.
:::

::: solution exr:prb-tag-probe-size
(a) Từ @eq:prb-efficiency, $n = \varepsilon(1 - \varepsilon)/u^2 = 0.94 \times 0.06/0.001^2 = 56\,400$. (b) Mỗi khoảng cần ngần ấy, nên tổng cộng cần gấp mười, 564 000. (c) Một số đầu dò không phải là muon thật, vì vài cặp gần khối lượng Z là phông. Và các đầu dò chọn nhờ một thẻ có thể khác các muon của phép phân tích, về động lượng hay về mức độ đông đúc của sự kiện. Các hiệu ứng này không giảm theo $n$. Chúng là các độ bất định hệ thống, chủ đề của Chương 8.
:::

::: answer exr:prb-rule-three
(a) 0,01. (b) 0,00994. (c) 3000 theo quy tắc số ba, 2995 nếu tính chính xác.
:::

::: solution exr:prb-rule-three
(a) $3/n = 3/300 = 0.01$. (b) $1 - 0.05^{1/300} = 1 - e^{\ln 0.05/300} = 1 - e^{-0.009986} = 0.00994$. Quy tắc số ba rất sát. (c) $3/n < 0.001$ đòi $n > 3000$. Tính chính xác, $(1 - 0.001)^n < 0.05$ đòi $n > \ln 0.05/\ln 0.999 = 2994.2$, nên cần 2995 sự kiện.
:::

## Số đếm trên nền phông

::: answer exr:prb-poisson-limit
(a) Logarit bằng $-\mu - \mu^2/(2n) - \cdots$, và nó tiến tới $-\mu$. (b) 0,1074 và 0,1351, so với 0,1353. (c) Cột đó là $0.8^{10} = 0.1074$, giá trị ứng với $n = 10$.
:::

::: solution exr:prb-poisson-limit
(a) $\ln (1 - \mu/n)^n = n \ln(1 - \mu/n) = n(-\mu/n - \mu^2/(2n^2) - \cdots) = -\mu - \mu^2/(2n) - \cdots$. Mọi số hạng sau số hạng đầu đều giảm theo $n$, nên logarit tiến tới $-\mu$ và luỹ thừa tiến tới $e^{-\mu}$. (b) $0.8^{10} = 0.1074$ và $0.998^{1000} = 0.1351$, còn $e^{-2} = 0.1353$. Sai số của số thứ nhất bằng $e^{-2}$ nhân với khoảng $\mu^2/(2n) = 0.2$, như (a) dự đoán. (c) Xác suất nhị thức để không lần nào đạt là $(1 - \varepsilon)^n$, tức $0.8^{10} = 0.1074$. Chấm là $e^{-2} = 0.1353$. Khoảng chênh, 0,028, gần bằng khoảng chênh lớn nhất trong ô; cột ở $k = 2$ cao hơn chấm của nó 0,031.
:::

::: answer exr:prb-single-bin
(a) $P(7 \mid 1.4) = 0.00052$ và $P(k \ge 7 \mid 1.4) = 0.00062$. (c) 0,023.
:::

::: solution exr:prb-single-bin
(a) $P(7 \mid 1.4) = 1.4^7 e^{-1.4}/7! = 0.00052$. Đuôi cộng thêm $P(8) = 0.00009$ và các số hạng nhỏ hơn, thành 0,00062. (b) Bất cứ số đếm chính xác nào cũng khó xảy ra, kể cả số đếm có xác suất lớn nhất; $P(1 \mid 1.4) = 0.35$. Câu hỏi là một số đếm lớn chừng này hoặc lớn hơn có hiếm không, và chỉ đuôi mới trả lời được. (c) Nếu 37 khoảng độc lập, không khoảng nào đạt tới đuôi với xác suất $(1 - 0.00062)^{37} = 0.977$. Vậy ít nhất một khoảng đạt tới với xác suất 0,023, khoảng một phần 44. Khoảng chứa 7 sự kiện bớt đáng ngạc nhiên hẳn, một khi bạn thừa nhận rằng khoảng nào nổi lên bạn cũng sẽ để ý.
:::

::: answer exr:prb-sum-poisson
(a) 0,00137, như với số đếm đã gộp. (b) 0,000090 và 0,00054. (c) Các năm và các trạng thái cuối khác nhau về số va chạm và về hiệu suất.
:::

::: solution exr:prb-sum-poisson
(a) Theo @eq:prb-poisson-sum, tổng của sáu số đếm có phân bố Poisson với giá trị trung bình $6 \times 0.7 = 4.2$, dù chia thế nào. Vậy đuôi là 0,00137, như trong @ex:prb-tail. (b) Với một số đếm, $P(k \ge 6 \mid 0.7) = 0.000090$. Ít nhất một trong sáu số đạt tới đó với xác suất $1 - (1 - 0.000090)^6 = 0.00054$. 6 sự kiện hai electron và hai muon năm 2012 trông nổi bật hơn tổng rất nhiều, nhưng đó chỉ là hệ quả của cách chia. (c) Dữ liệu mở năm 2012 có nhiều va chạm hơn năm 2011, nên trạng thái cuối nào cũng kì vọng nhiều sự kiện hơn trong năm 2012. Và trạng thái cuối hai electron và hai muon có thể hình thành theo số cách gấp đôi các trạng thái khác, nên nó kì vọng số sự kiện khoảng gấp đôi, dù là tín hiệu hay phông.
:::

::: answer exr:prb-excess
(a) Phần dư không phải là một số đếm. (b) $u = \sqrt{12 + 1.12^2} = 3.6$. (c) Số đếm 12.
:::

::: solution exr:prb-excess
(a) Quy tắc căn bậc hai của @eq:dis-sqrt-n đúng cho một số đếm sự kiện. Phần dư là hiệu của hai ước lượng, một số đếm 12 và một phông ước lượng từ 14 sự kiện khác. Độ tản của nó đến từ cả hai. (b) Phương sai của số đếm vào khoảng 12, và của $b$ là $1.12^2 = 1.25$. Chúng độc lập, nên các phương sai cộng lại, như trong @eq:dis-net-rate: $u = \sqrt{12 + 1.25} = 3.6$. Phần dư là $7.8 \pm 3.6$. (c) Số đếm 12, với phương sai 12 so với 1,25. Các dải biên rộng hơn sẽ làm số hạng thứ hai nhỏ đi, nhưng chỉ có thêm va chạm mới làm số hạng thứ nhất nhỏ đi.
:::

::: answer exr:prb-sideband-choice
Câu hỏi mở. Một câu trả lời tốt chọn cách chọn chính, đối xứng và đủ rộng, và cố định quy tắc trước khi nhìn.
:::

::: solution exr:prb-sideband-choice
(a) Một dải biên phải nằm ngoài tầm với của tín hiệu, cỡ vài GeV với độ phân giải của máy dò này. Nó phải đủ rộng để chứa nhiều sự kiện, sao cho $\sqrt{N_\mathrm{sb}}$ chỉ là một phần nhỏ. Nó phải nằm đối xứng quanh cửa sổ, để một phông tăng theo đường thẳng vẫn được ước lượng đúng. Nó phải đủ gần để hình dạng của phông gần như thẳng. (b) Cách chọn hẹp chứa 3 sự kiện, nên $b$ của nó có độ bất định hơn một nửa. Cách chọn rộng chạm tới 100 GeV, gần đuôi của đỉnh Z, nên thêm vào những sự kiện không thuộc phông dưới 125 GeV. Cách chọn chính, từ 103 đến 118 GeV và từ 133 đến 148 GeV, đối xứng, chứa 14 sự kiện và tránh xa đỉnh Z. (c) Chẳng hạn: hai dải biên mỗi dải 15 GeV, bắt đầu cách 3 GeV bên ngoài một cửa sổ rộng ba lần độ phân giải, có tâm ở khối lượng cần kiểm tra. Quy tắc phải có trước. Nếu nó được chọn sau khi đã nhìn cửa sổ, thì cách chọn làm đuôi nhỏ nhất là cách hấp dẫn nhất. Khi đó đuôi được báo cáo quá nhỏ, theo một thừa số không ai tính được.
:::

::: hint exr:prb-sideband-choice
Hãy xem mỗi cách chọn đặt gì vào các dải biên của nó: bao nhiêu sự kiện, và có sự kiện nào thuộc đỉnh Z dưới 100 GeV không.
:::

## Nhiễu Gauss và đuôi dày

::: answer exr:prb-gauss-nine
(a) 0,0023 khi có nửa số đếm và 0,0013 khi không có. (b) Nhỏ đi 2,3 và 3,9 lần. (c) Giá trị trung bình lớn hơn làm phân bố Poisson gần đối xứng hơn.
:::

::: solution exr:prb-gauss-nine
(a) Độ lệch chuẩn là $\sqrt{9} = 3$. Khi có nửa số đếm, $z = (17.5 - 9)/3 = 2.83$, và $1 - \Phi(2.83) = 0.0023$. Khi không có, $z = (18 - 9)/3 = 3$, và đuôi là 0,00135. (b) $0.0053/0.0023 = 2.3$ và $0.0053/0.00135 = 3.9$. (c) Ở đây số đếm cách 3 độ lệch chuẩn, so với 3,8 của 12 trên 4,2, và giá trị trung bình lớn hơn. Độ lệch của phân bố Poisson giảm như $1/\sqrt{\mu}$, nên tại $\mu = 9$ nó nhỏ hơn tại 4,2, và phân bố Gauss gần đúng hơn.
:::

::: answer exr:prb-largest-sample
(a) Khoảng 5,4. (b) Chúng khớp nhau: 5,47 đúng là chỗ mẫu lớn nhất trong ngần ấy mẫu Gauss phải nằm. (c) Giảm: với số mẫu độc lập bằng một phần tư, nó vào khoảng 5,2.
:::

::: solution exr:prb-largest-sample
(a) Đặt số mẫu kì vọng nằm ngoài $\pm z$ bằng 1: $16\,711\,680 \times 2[1 - \Phi(z)] = 1$, nên $1 - \Phi(z) = 3.0 \times 10^{-8}$. Đuôi của @sec:dis-gaussian là $2.9 \times 10^{-7}$ tại 5 và giảm nhanh sau đó. Thử dần các giá trị cho $z = 5.42$. (b) Mẫu lớn nhất trong $N$ mẫu Gauss nằm gần giá trị $z$ này; trung vị của nó là 5,48. Vậy 5,47 là điều nhiễu Gauss vẫn cho, và mẫu 5,32 vào lúc GW150914 không có gì đáng chú ý. Chỉ nhiễu đột biến ở 11,7 là vượt xa. (c) Ít mẫu độc lập hơn thì ít cơ hội đạt một giá trị lớn hơn, nên mẫu lớn nhất kì vọng thấp hơn. Với một phần tư số mẫu, $z = 5.17$. Đáp số chỉ xê dịch vài phần mười, vì đuôi giảm rất dốc.
:::

::: hint exr:prb-largest-sample
Ở câu (a), bạn cần giá trị $z$ mà số mẫu kì vọng nằm ngoài nó, $N \times 2[1 - \Phi(z)]$, bằng 1. Hãy thử $z = 5$, tại đó $2[1 - \Phi] = 5.7 \times 10^{-7}$, rồi lớn hơn một chút.
:::

## Những đại lượng tính từ dữ liệu

::: answer exr:prb-two-photons
(a) Xem lời giải. (b) $\theta = 124^\circ$. (c) $180^\circ$: hai photon phải bay ngược chiều nhau.
:::

::: solution exr:prb-two-photons
(a) Với hai hạt, $m^2 = (E_1 + E_2)^2 - |\mathbf{p}_1 + \mathbf{p}_2|^2 = E_1^2 + E_2^2 + 2E_1E_2 - p_1^2 - p_2^2 - 2\,\mathbf{p}_1 \cdot \mathbf{p}_2$. Với photon, $p_1 = E_1$ và $p_2 = E_2$, còn $\mathbf{p}_1 \cdot \mathbf{p}_2 = E_1E_2\cos\theta$. Vậy $m^2 = 2E_1E_2(1 - \cos\theta)$. (b) $1 - \cos\theta = 125^2/(2 \times 100 \times 50) = 1.5625$, nên $\cos\theta = -0.5625$ và $\theta = 124^\circ$. (c) $1 - \cos\theta = 125^2/(2 \times 62.5^2) = 2$, nên $\cos\theta = -1$. Khi hai năng lượng bằng nhau, góc không thể nhỏ hơn $180^\circ$. Đó là phân rã của hạt đứng yên.
:::

::: answer exr:prb-z-width
(a) 3,35 GeV và 2,49 GeV. (b) 3,13 GeV và 2,46 GeV. (c) Độ lệch chuẩn, giảm 6 phần trăm so với 1 phần trăm.
:::

::: solution exr:prb-z-width
(a) 47 sự kiện có giá trị trung bình 90,85 GeV, độ lệch chuẩn 3,35 GeV và độ lệch chuẩn bền vững 2,49 GeV. (b) Hai sự kiện xa trung vị nhất nằm ở 97,49 và 84,64 GeV. Bỏ chúng đi, độ lệch chuẩn là 3,13 GeV và độ lệch chuẩn bền vững là 2,46 GeV. (c) Độ lệch chuẩn giảm 6 phần trăm, thước đo bền vững giảm 1 phần trăm. Chỉ hai trong 47 sự kiện đã làm độ lệch chuẩn xê dịch chừng ấy. Một đỉnh Breit-Wigner luôn có những sự kiện ở xa như thế, nên độ lệch chuẩn của nó phụ thuộc vào sự may rủi của vài sự kiện, và vào chỗ cắt cửa sổ.
:::
