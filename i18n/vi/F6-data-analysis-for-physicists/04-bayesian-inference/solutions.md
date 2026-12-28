---
title: Lời giải
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/solutions.md
source_hash: "ab4fe1bb"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bay-ready
1. Các electron được cho qua chiếm $0.95 \times 0.2 = 0.19$ số ứng viên, và các pion được cho qua chiếm $0.01 \times 0.8 = 0.008$. Tỉ lệ cần tìm là $0.19/0.198 = 0.960$.
2. $P(12 \mid 10) = e^{-10}\, 10^{12}/12! = 0.0948$.
3. Tại $\mu = 12$. Khoảng gồm những giá trị mà tại đó $\ln L$ nằm trong phạm vi $\tfrac{1}{2}$ dưới cực đại (@eq:lik-half), từ 8,86 đến 15,81.
4. Các trọng số bằng nhau, nên trung bình là 5,3, với độ bất định $0.2/\sqrt{2} = 0.14$.
:::

::: answer chk:bay-theorem
1. $p(\mu \mid 5) = \mu^5 e^{-\mu}/5!$, với trung bình 6 và mốt 5.
2. $\mu^3 e^{-\mu} \cdot \mu^7 e^{-\mu} = \mu^{10} e^{-2\mu}$, mật độ gamma có hình dạng 11 và tốc độ 2, với trung bình 5,5.
3. Nó không phụ thuộc vào $\theta$. Nó nhân cả đường cong với một con số, con số chỉ làm cho diện tích bằng 1.
:::

::: answer chk:bay-priors
1. Lần lượt 11, 10,5 và 10.
2. $\ln 10/\ln 1000 = 1/3$.
3. Các trọng số là 11,1 và 6,25, nên hậu nghiệm là Gauss với trung bình 10,22 và độ rộng 0,24.
:::

::: answer chk:bay-grid
1. Độ rộng là $h = 0.2$, nên bằng chứng là $4.0 \times 0.2 = 0.8$.
2. Có $100^5 = 10^{10}$ ô, mất $10^4$ s, gần ba giờ.
3. Hàm hợp lí của nhiều số đọc có thể nhỏ hơn số độ chính xác kép nhỏ nhất, và hàm mũ của nó sẽ bằng không ở mọi ô. Sau phép trừ, ô cao nhất bằng $e^0 = 1$.
:::

## Từ hàm hợp lí đến hậu nghiệm

::: answer exr:bay-predict-check
(a) Với 3 số đếm. (b) $1/\mu^2$, không phẳng. (c) $100^{20} = 10^{40}$.
:::

::: solution exr:bay-predict-check
(a) Hai trung bình ngoài cùng cách nhau 1 với cả hai số đếm. Với 3 số đếm, đó là nửa độ rộng 2 của hậu nghiệm; với 300, đó là một phần mười bảy độ rộng 17,3. Tiên nghiệm quan trọng khi dữ liệu ít. (b) Theo @eq:prb-density-change, một mật độ phẳng theo $\tau$ tỉ lệ với $|\mathrm{d}\tau/\mathrm{d}\mu| = 1/\mu^2$ khi viết theo $\mu$. Nó cho trung bình hậu nghiệm 11 với 12 số đếm, trong khi tiên nghiệm phẳng theo $\mu$ cho 13. (c) Cần $100^{20} = 10^{40}$ ô, vượt xa mọi máy tính; Chương 5 lấy mẫu hậu nghiệm thay vì làm thế.
:::

::: answer exr:bay-signal
(a) $9.43 \times 10^{-4}$ và 0,114. (b) 0,0082. (c) 0,45. (d) Đuôi là xác suất của dữ liệu khi không có tín hiệu, cộng trên cả những số đếm không thấy; câu hỏi lại hỏi xác suất không có tín hiệu khi đã biết dữ liệu.
:::

::: solution exr:bay-signal
(a) $P(12 \mid 4.2) = e^{-4.2}\, 4.2^{12}/12! = 9.43 \times 10^{-4}$ và $P(12 \mid 12.2) = e^{-12.2}\, 12.2^{12}/12! = 0.114$. Tỉ số của chúng là 0,00826.

(b) Theo @eq:prb-bayes cùng @eq:prb-total,
$$ P(\text{không} \mid 12) = \frac{0.5 \times 9.43 \times 10^{-4}}{0.5 \times 9.43 \times 10^{-4} + 0.5 \times 0.114} = 0.0082 . $$

(c) Cho trường hợp không có tín hiệu tiên nghiệm 0,99 và tín hiệu 0,01. Khi đó tử số là $9.34 \times 10^{-4}$ và số hạng thứ hai là $1.14 \times 10^{-3}$. Vậy $P(\text{không} \mid 12) = 0.45$. Cùng 12 sự kiện ấy để lại một tín hiệu vốn khó xảy ra với khả năng gần ngang với không có gì.

(d) Đuôi 0,00137 là $P(k \ge 12 \mid \text{không})$. Nó là xác suất của dữ liệu, và nó gồm cả các số đếm 13 trở lên vốn không được thấy. Xác suất để không có tín hiệu cần một tiên nghiệm và một giả thuyết thay thế, và với chúng nó trải từ 0,008 đến 0,45 ở đây. Lẫn lộn hai thứ chính là phép đảo điều kiện của @sec:prb-rules.
:::

::: answer exr:bay-gamma
(a) $k!/k! = 1$. (b) Trung bình $k + 1$, phương sai $k + 1$. (c) $\mu = k$. (d) $1/\sqrt{13} = 0.28$ độ lệch chuẩn.
:::

::: solution exr:bay-gamma
(a) $\int_0^\infty \mu^k e^{-\mu}\,\mathrm{d}\mu/k! = k!/k! = 1$. (b) Trung bình là $\int_0^\infty \mu^{k+1} e^{-\mu}\,\mathrm{d}\mu/k! = (k+1)!/k! = k + 1$. Trung bình của $\mu^2$ là $(k+2)!/k! = (k+2)(k+1)$. Phương sai là $(k+2)(k+1) - (k+1)^2 = k + 1$. (c) Logarit $k \ln \mu - \mu$ có đạo hàm $k/\mu - 1$, bằng không tại $\mu = k$. (d) Với $k = 12$, trung bình 13 nằm trên mốt 12 một đơn vị, và độ lệch chuẩn là $\sqrt{13} = 3.61$, nên khoảng cách là 0,28 độ lệch chuẩn.
:::

::: answer exr:bay-two-runs
(d) Mật độ gamma có hình dạng $k_1 + k_2 + 1$ và tốc độ $t_1 + t_2$: trung bình $(k_1 + k_2 + 1)/(t_1 + t_2)$ và độ lệch chuẩn $\sqrt{k_1 + k_2 + 1}/(t_1 + t_2)$.
:::

::: solution exr:bay-two-runs
(a) $L_1(\lambda) = (\lambda t_1)^{k_1} e^{-\lambda t_1}/k_1!$, và $L_2$ cũng vậy. (b) Sau lần đo thứ nhất, hậu nghiệm tỉ lệ với $\lambda^{k_1} e^{-\lambda t_1}$. Nhân với $L_2$, nó trở thành tỉ lệ với $\lambda^{k_1 + k_2} e^{-\lambda (t_1 + t_2)}$. (c) Một lần đo $t_1 + t_2$ giây với $k_1 + k_2$ số đếm có hàm hợp lí $[\lambda(t_1 + t_2)]^{k_1 + k_2} e^{-\lambda(t_1 + t_2)}/(k_1 + k_2)!$. Là hàm của $\lambda$, nó có cùng hình dạng, nên cho cùng hậu nghiệm. (d) Hậu nghiệm là mật độ gamma có hình dạng $a = k_1 + k_2 + 1$ và tốc độ $b = t_1 + t_2$, với trung bình $a/b$ và độ lệch chuẩn $\sqrt{a}/b$, theo @exr:bay-gamma với $\mu = b\lambda$.
:::

::: answer exr:bay-tau
(b) Trung bình 11 và mốt 10. (c) Mỗi hậu nghiệm là hàm hợp lí được chỉnh cho diện tích bằng 1 theo chính biến của nó, và đó là lí do chúng khác nhau.
:::

::: solution exr:bay-tau
(a) Theo @eq:prb-density-change, $p_\mu(\mu) = p_\tau(\tau)\,|\mathrm{d}\tau/\mathrm{d}\mu|$. Với $p_\tau$ là hằng số và $\tau = 1/\mu$, đó là một hằng số nhân $1/\mu^2$. (b) Hậu nghiệm tỉ lệ với $\mu^{12} e^{-\mu}/\mu^2 = \mu^{10} e^{-\mu}$, có diện tích $10!$. Theo @exr:bay-gamma với $k = 10$, trung bình là 11 và mốt là 10. (c) Cả hai. Tiên nghiệm phẳng theo $\mu$ cho chính $L(\mu)$, có diện tích theo $\mu$ bằng 1. Tiên nghiệm phẳng theo $\tau$, khi viết thành mật độ theo $\tau$, cho hàm hợp lí $L(1/\tau)$ nhân 132, thừa số làm diện tích của nó bằng 1. Chuyển ngược về $\mu$, đó là $132\,\mu^{10} e^{-\mu}/12! = \mu^{10} e^{-\mu}/10!$. Chỉnh hàm hợp lí cho diện tích bằng 1 cho một hậu nghiệm khác nhau với mỗi biến.
:::

## Tiên nghiệm

::: answer exr:bay-jeffreys
(a) $I(\mu) = 1/\mu$. (b) $\tau^{-3/2}$. (c) $\sqrt{I}$ biến đổi theo biến giống như một mật độ.
:::

::: hint exr:bay-jeffreys
Với (a), $I(\mu)$ là số đối của trung bình của $\mathrm{d}^2 \ln L/\mathrm{d}\mu^2$, nên hãy lấy trung bình theo $k$ của đạo hàm bậc hai. Với (b), lấy đạo hàm $\ln L$ hai lần theo $\tau$ bằng quy tắc dây chuyền. Một số hạng chứa $\mathrm{d}\ln L/\mathrm{d}\mu = k/\mu - 1$, mà trung bình của nó bằng không. Với (c), khi đổi biến, một mật độ nhân thêm thừa số $|\mathrm{d}\mu/\mathrm{d}\tau|$.
:::

::: solution exr:bay-jeffreys
(a) $\mathrm{d}^2 \ln L/\mathrm{d}\mu^2 = -k/\mu^2$. Trung bình của $k$ là $\mu$, nên $I(\mu) = \mu/\mu^2 = 1/\mu$. (b) Hàm điểm theo $\tau$ là hàm điểm theo $\mu$ nhân $\mathrm{d}\mu/\mathrm{d}\tau$, nên $I$ nhận thêm bình phương của thừa số ấy. Với $\mu = 1/\tau$, ta có $|\mathrm{d}\mu/\mathrm{d}\tau| = 1/\tau^2$, và $I(\tau) = \tau \cdot \tau^{-4} = 1/\tau^3$. Quy tắc cho $\sqrt{I(\tau)} = \tau^{-3/2}$. (c) $\mu^{-1/2}\,|\mathrm{d}\mu/\mathrm{d}\tau| = \tau^{1/2}\,\tau^{-2} = \tau^{-3/2}$. Vì $\sqrt{I(\tau)} = \sqrt{I(\mu)}\,|\mathrm{d}\mu/\mathrm{d}\tau|$, căn bậc hai của thông tin tuân theo cùng quy tắc với một mật độ, @eq:prb-density-change. Vậy quy tắc áp dụng theo $\tau$ cho đúng tiên nghiệm áp dụng theo $\mu$ rồi chuyển sang $\tau$, và mọi câu hỏi về tham số đều nhận cùng một câu trả lời.
:::

::: answer exr:bay-zero-levels
(a) 2,30 và 4,61. (b) 1,35 và 3,32. (c) 1,70 lần ở mức 90 phần trăm và 1,39 lần ở mức 99 phần trăm.
:::

::: solution exr:bay-zero-levels
(a) Hậu nghiệm phẳng $e^{-\mu}$ để lại $e^{-\mu_\alpha}$ phía trên giới hạn. Khi đó $\mu_{90} = \ln 10 = 2.30$ và $\mu_{99} = \ln 100 = 4.61$. (b) Giới hạn thoả mãn $\sqrt{2\mu} = 1.645$ hoặc 2,576, nên $\mu_{90} = 1.645^2/2 = 1.35$ và $\mu_{99} = 2.576^2/2 = 3.32$. (c) $2.30/1.35 = 1.70$ và $4.61/3.32 = 1.39$. Mức càng cao, giới hạn càng phụ thuộc vào đuôi của hàm hợp lí, phần mà hai tiên nghiệm có chung, và càng ít phụ thuộc vào tiên nghiệm gần số không.
:::

::: answer exr:bay-gauss-product
(a) $a = w_1 + w_2$ và $b = w_1 x_1 + w_2 x_2$. (d) Kết quả có độ bất định nhỏ hơn.
:::

::: solution exr:bay-gauss-product
(a) Số mũ là $-\tfrac{1}{2}[w_1(\theta - x_1)^2 + w_2(\theta - x_2)^2]$ với $w_i = 1/u_i^2$. Khai triển ra, $a = w_1 + w_2$, $b = w_1 x_1 + w_2 x_2$ và $c = w_1 x_1^2 + w_2 x_2^2$. (b) $a\theta^2 - 2b\theta + c = a(\theta - b/a)^2 + c - b^2/a$. Hai số hạng cuối không phụ thuộc vào $\theta$, nên chúng đi vào hằng số chuẩn hoá. Phần còn lại là một phân bố Gauss có trung bình $b/a$ và phương sai $1/a$. (c) $b/a = (w_1 x_1 + w_2 x_2)/(w_1 + w_2)$ và $1/u^2 = a = w_1 + w_2$, như trong @eq:bay-gauss-product. (d) Kết quả có trọng số lớn hơn, tức độ bất định nhỏ hơn. Gọi kết quả nào là tiên nghiệm cũng không làm thay đổi gì.
:::

::: answer exr:bay-h0-order
(a) Lại là $68.46 \pm 0.45$. (b) $\chi^2 = 23.9$ với một bậc tự do. (c) $68.5 \pm 2.2$; nó che giấu sự bất đồng chứ không giải quyết nó.
:::

::: solution exr:bay-h0-order
(a) @eq:bay-gauss-product đối xứng giữa hai kết quả, nên hậu nghiệm vẫn thế, $68.46 \pm 0.45$. (b) Các số hạng là $(67.4 - 68.46)^2/0.5^2 = 4.5$ và $(73.04 - 68.46)^2/1.04^2 = 19.4$, nên $\chi^2 = 23.9$. Đó là $4.9^2$, bình phương của khoảng cách tính bằng độ lệch chuẩn. (c) Tỉ số Birge là $\sqrt{23.9} = 4.89$, và độ bất định trở thành $0.45 \times 4.89 = 2.2$. Kết quả $68.5 \pm 2.2$ thừa nhận rằng hai giá trị bất đồng, nhưng không nói gì về nguyên nhân. Nếu một trong hai có một sai số mà nó không báo cáo, giá trị kết hợp sẽ sai. Bản báo cáo hữu ích đưa ra cả hai kết quả và độ lớn của sự bất đồng giữa chúng.
:::

## Hậu nghiệm trên lưới

::: answer exr:bay-cells
(a) 13,0068, 12,99999 và 12,99999. (c) Mật độ của nó trơn và giảm về không ở cả hai đầu miền.
:::

::: solution exr:bay-cells
(a) Lưới cho 13,0068 với 10 ô, $13 - 1.0 \times 10^{-5}$ với 20 ô và $13 - 6.0 \times 10^{-6}$ với 40 ô. (b) Trên $[0, 40]$, trung bình là $\int_0^{40} \mu^{13} e^{-\mu}\,\mathrm{d}\mu/12!$ chia cho $\int_0^{40} \mu^{12} e^{-\mu}\,\mathrm{d}\mu/12!$. Tích phân thứ nhất bằng 13 lần diện tích dưới 40 của mật độ gamma hình dạng 14. Vậy trung bình bằng 13 nhân tỉ số giữa diện tích dưới 40 của hình dạng 14 và của hình dạng 13, tức $13 - 5.95 \times 10^{-6}$. Thêm ô cũng không đạt tới 13, vì miền dừng ở 40. (c) Các trung điểm lấy mẫu một mật độ trơn đã tắt dần trước khi tới hai đầu miền, và khi đó tổng hội tụ nhanh. Hậu nghiệm Jeffreys vô hạn ở một đầu, và ô đầu tiên bỏ sót một phần diện tích của nó dù ô nhỏ đến đâu.
:::

::: answer exr:bay-sqrt
(b) Số hạng thứ nhất là $\ln p$ tại $\mu = s^2$, và số hạng thứ hai là $\ln |\mathrm{d}\mu/\mathrm{d}s|$. (c) Theo $s$, mật độ trơn và hữu hạn.
:::

::: solution exr:bay-sqrt
(a) $\mu = s^2$, nên $|\mathrm{d}\mu/\mathrm{d}s| = 2s$ và $p(s) = s^{-1} e^{-s^2}/\sqrt{\pi} \cdot 2s = 2e^{-s^2}/\sqrt{\pi}$. (b) `PoissonPost(0, JeffreysPrior)(s*s)` là $\ln$ của hàm hợp lí nhân tiên nghiệm tại $\mu = s^2$. Số hạng `math.Log(2*s)` là logarit của $|\mathrm{d}\mu/\mathrm{d}s|$, thừa số của @eq:prb-density-change. (c) Mật độ theo $s$ là nửa phân bố Gauss, trơn và hữu hạn tại $s = 0$. Các trung điểm lấy mẫu nó tốt, như trong @exr:bay-cells. Theo $\mu$, chỗ vô hạn tại 0 dồn nhiều diện tích vào ô đầu tiên, nơi một trung điểm không thể thấy hết.
:::

::: answer exr:bay-cost
(a) Khoảng 12 phút. (b) Khoảng $10^{16}$ năm, gần một triệu lần tuổi của vũ trụ. (c) Một ngày chỉ đủ cho 3 ô mỗi trục.
:::

::: solution exr:bay-cost
(a) Có $30^6 = 7.3 \times 10^8$ ô, mất 730 s, khoảng 12 phút. (b) Có $30^{20} = 3.5 \times 10^{29}$ ô, mất $3.5 \times 10^{23}$ s, tức $1.1 \times 10^{16}$ năm. Con số ấy bằng $8 \times 10^5$ lần tuổi của vũ trụ. (c) Một ngày là $8.6 \times 10^4$ s, đủ cho $8.6 \times 10^{10}$ ô. Với 20 tham số, đó là $(8.6 \times 10^{10})^{1/20} = 3.5$ ô mỗi trục. Ba giá trị của mỗi tham số không thể cho thấy hình dạng của một hậu nghiệm.
:::

::: answer exr:bay-offset
(b) $M = -19.200$ cho $H_0 = 73$, và $M = -19.374$ cho $H_0 = 67.4$. (c) Chênh 0,17 cấp sao.
:::

::: solution exr:bay-offset
(a) Theo @eq:bay-modulus, $m_i = M + 5 \log_{10} d_L + 25$. Khoảng cách của @eq:bay-dl tỉ lệ nghịch với $H_0$, nên $d_L(z;\, H_0,\, q_0) = d_L(z;\, 70,\, q_0) \cdot 70/H_0$. Khi đó $y_i = m_i - M_{70} = 5 \log_{10} d_L(z_i;\, 70,\, q_0) + 25 + M - M_{70} - 5 \log_{10}(H_0/70)$, chính là @eq:bay-offset. (b) $M = M_{70} + \Delta + 5 \log_{10}(H_0/70)$. Với $H_0 = 73$, đó là $-19.3232 + 0.0317 + 0.0911 = -19.200$. Với $H_0 = 67.4$, đó là $-19.3232 + 0.0317 - 0.0822 = -19.374$. (c) Chênh 0,17 cấp sao, nhiều hơn độ tản mát của một siêu tân tinh. Giản đồ chỉ xác định $\Delta$, và mọi cặp $M$ và $H_0$ có cùng $\Delta$ đều khớp với nó tốt như nhau. Chỉ một khoảng cách đo bằng cách khác, chẳng hạn các sao Cepheid trong một thiên hà có siêu tân tinh, mới xác định được $M$.
:::
