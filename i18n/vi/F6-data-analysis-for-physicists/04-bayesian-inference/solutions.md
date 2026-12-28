---
title: Lời giải
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/solutions.md
source_hash: "a4dda374"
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

::: answer chk:bay-marginal
1. $0.3 \sqrt{1 - 0.6^2} = 0.3 \times 0.8 = 0.24$.
2. Lát cắt giữ $q_0$ ở một giá trị. Hậu nghiệm biên để $q_0$ chạy khắp hậu nghiệm của nó, và hệ số tương quan 0,835 biến khoảng chạy ấy thành một độ trải của $\Delta$. Hai cái trùng nhau khi hệ số tương quan bằng không.
3. Tại $\ln 4 = 1.386$, vì logarit giữ nguyên thứ tự của các giá trị.
:::

::: answer chk:bay-intervals
1. Khoảng trung tâm chạy từ $-\ln 0.95 = 0.051$ đến $\ln 20 = 3.00$. Khoảng mật độ cao nhất chạy từ 0 đến $\ln 10 = 2.30$, vì mật độ lớn nhất tại 0.
2. Với tiên nghiệm phẳng, hậu nghiệm là hàm hợp lí được nhân hệ số để có diện tích 1. Hai đầu ở cùng độ cao của mật độ là hai đầu có cùng hàm hợp lí. Khoảng hợp lí là khoảng có hai đầu nằm dưới đỉnh $\tfrac{1}{2}$ theo $\ln L$, và nó chứa 68,0 phần trăm.
3. Giới hạn cổ điển cần $e^{-(s + 4.2)} = 0.05$, nên $s = -1.20$, và không còn tín hiệu $s \ge 0$ nào. Tiên nghiệm phẳng cho 3,00, giống như khi không có phông.
:::

::: answer chk:bay-hubble
1. $70 \times 10^{(-19.253 + 19.3232 - 0.0317)/5} = 70 \times 10^{0.0077} = 71.25$ km/s/Mpc.
2. Khoảng 0,52: phần đến từ $M$ giảm từ 0,89 xuống 0,44, và $\sqrt{0.44^2 + 0.27^2} = 0.52$.
3. SH0ES dùng cùng giá trị $M$. Thay đổi $M$ nhân cả hai giá trị $H_0$ với cùng một thừa số, và khoảng cách giữa chúng vẫn như cũ.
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

## Biên hoá

::: answer exr:bay-gauss-slice
(c) Dời đi $r \sigma_\Delta \times 0.101/\sigma_{q_0} = 0.0259$, tới 0,0058. Lưới cho 0,0052.
:::

::: solution exr:bay-gauss-slice
(a) Các số hạng chứa $x$ là $x^2/\sigma_x^2 - 2rxy_0/(\sigma_x \sigma_y) = (x - r\sigma_x y_0/\sigma_y)^2/\sigma_x^2 - r^2 y_0^2/\sigma_y^2$. Số hạng cuối không phụ thuộc vào $x$. Vậy lát cắt tỉ lệ với $\exp[-(x - r\sigma_x y_0/\sigma_y)^2/(2\sigma_x^2(1 - r^2))]$, một hàm Gauss có trung bình $r\sigma_x y_0/\sigma_y$ và độ lệch chuẩn $\sigma_x\sqrt{1 - r^2}$.

(b) Theo cùng cách ấy, biểu thức trong ngoặc bằng $(y - r\sigma_y x/\sigma_x)^2/\sigma_y^2 + (1 - r^2)x^2/\sigma_x^2$. Tích phân của $\exp[-(y - r\sigma_y x/\sigma_x)^2/(2\sigma_y^2(1 - r^2))]$ theo $y$ là $\sigma_y\sqrt{2\pi(1 - r^2)}$, như nhau với mọi $x$. Phần còn lại là $\exp(-x^2/2\sigma_x^2)$, một hàm Gauss có độ lệch chuẩn $\sigma_x$.

(c) Độ dốc là $r\sigma_\Delta/\sigma_{q_0} = 0.835 \times 0.0082/0.0267 = 0.256$. Một bước $-0.101$ theo $q_0$ dời trung bình đi $-0.0259$, từ 0,0317 tới 0,0058. Lưới cho 0,0052. Hai kết quả khớp nhau tới 0,0006, chưa bằng một phần bảy độ rộng của lát cắt, vì hậu nghiệm gần với một hàm Gauss.
:::

::: answer exr:bay-log-centres
(b) $\lambda = \ln 13$, nên $\mu = 13$. (c) Logarit giữ nguyên thứ tự của các giá trị. (d) $e^{2.5260} = 12.50$. Theo $\lambda$, thứ tự là 12,50, 12,668 và 13 cho trung bình, trung vị và mốt. Theo $\mu$, thứ tự là 12, 12,668 và 13 cho mốt, trung vị và trung bình.
:::

::: solution exr:bay-log-centres
(a) Với $\mu = e^\lambda$, ta có $|\mathrm{d}\mu/\mathrm{d}\lambda| = e^\lambda$. Mật độ $\mu^{12} e^{-\mu}/12!$ trở thành $e^{12\lambda} \exp(-e^\lambda)\, e^\lambda/12! = e^{13\lambda}\exp(-e^\lambda)/12!$. (b) Logarit của nó, $13\lambda - e^\lambda$, có đạo hàm $13 - e^\lambda$, bằng không tại $\lambda = \ln 13$. Đó là $\mu = 13$, trung bình theo $\mu$ chứ không phải mốt. (c) Hậu nghiệm chứa một nửa xác suất dưới $\mu = 12.668$. Các giá trị $\lambda$ dưới $\ln 12.668$ ứng đúng với những giá trị $\mu$ ấy, nên chúng chứa cùng một nửa. (d) Trung bình của $\lambda$ cho $\mu = e^{2.5260} = 12.50$. Mốt và trung bình đổi chỗ cho nhau, còn trung vị vẫn ở giữa. Trung bình của $\ln \mu$ không phải là logarit của trung bình của $\mu$.
:::

::: answer exr:bay-slices
(a) $\Delta = 0.0442$ và $H_0 = 70.84$ tại $q_0 = -0.40$; $\Delta = 0.0185$ và $H_0 = 71.69$ tại $q_0 = -0.50$. (b) Độ dốc 0,257, so với 0,256. (c) $0.257 \times 0.0267 = 0.0069$, và $\sqrt{0.0069^2 + 0.0045^2} = 0.0082$, đúng độ rộng của hậu nghiệm biên.
:::

::: solution exr:bay-slices
(a) Các lát cắt là `Posterior(func(x float64) float64 { return LogLikeSN(sn)(x, q0) }, -0.1, 0.2, 3000)` với hai giá trị của $q_0$. Trung bình của chúng là 0,0442 và 0,0185, và @eq:bay-h0 đổi chúng thành 70,84 và 71,69. Phép kiểm thử `TestExercises` kiểm tra bốn con số này. (b) $(0.0442 - 0.0185)/0.10 = 0.257$, và $r\sigma_\Delta/\sigma_{q_0} = 0.835 \times 0.0082/0.0267 = 0.256$. (c) $q_0$ chạy khắp hậu nghiệm của nó với độ rộng 0,0267, và trung bình của lát cắt đi theo với độ dốc 0,257. Điều đó thêm một độ trải 0,0069 vào độ rộng 0,0045 của mỗi lát cắt. Cộng bình phương, hai con số thành 0,0082. Với hàm Gauss, kết quả này là chính xác: $\sigma_\Delta^2 (1 - r^2) + r^2 \sigma_\Delta^2 = \sigma_\Delta^2$.
:::

## Khoảng khả tín

::: answer exr:bay-three-intervals
(a) Khoảng trung tâm chạy từ 1,09 đến 8,77, và khoảng mật độ cao nhất từ 0,71 đến 7,95. (b) Lần lượt 7,68 và 7,24. (c) Chỉ khoảng mật độ cao nhất.
:::

::: solution exr:bay-three-intervals
(a) Trên một lưới từ 0 đến 40, `Quantile(0.025)` và `Quantile(0.975)` cho 1,090 và 8,767, còn `HPD(0.95)` cho 0,712 đến 7,948. (b) Khoảng mật độ cao nhất ngắn hơn 0,44, vì hậu nghiệm lệch có nhiều xác suất hơn gần đỉnh của nó tại 3. (c) Giá trị $\mu = 1$ nằm trong khoảng mật độ cao nhất và nằm ngoài khoảng trung tâm. Cả hai khoảng đều chứa 95 phần trăm, vậy mà một khoảng giữ lí thuyết lại, còn khoảng kia bác bỏ nó. Một khoảng không phải là một phép kiểm định, và một báo cáo dùng khoảng để đánh giá một lí thuyết phải nói rõ đó là khoảng nào. Chương 10 so sánh trực tiếp các mô hình.
:::

::: answer exr:bay-signal-prior
(b) Giới hạn là 2,53 với $b = 1$, và 2,78 với $b = 4.2$. (c) Với $b = 0$, hậu nghiệm chính là hậu nghiệm Jeffreys. (d) Tiến về 3,00, giới hạn của tiên nghiệm phẳng.
:::

::: hint exr:bay-signal-prior
Với 0 số đếm, hàm hợp lí là $e^{-(s + b)}$, và $e^{-b}$ là một hằng số. Trên lưới, logarit của hậu nghiệm là `-s - 0.5*math.Log(s+b)`. Với (d), hãy so sánh $1/\sqrt{s + b}$ tại $s = 0$ và tại $s = 3$ khi $b = 100$.
:::

::: solution exr:bay-signal-prior
(a) Hậu nghiệm tỉ lệ với $e^{-s}/\sqrt{s + b}$ với $s \ge 0$. Tiên nghiệm chứa $b$, nên hậu nghiệm cũng chứa $b$, khác với tiên nghiệm phẳng của @sec:bay-intervals. (b) Trên một lưới 400 000 ô từ 0 đến 40, điểm 95 phần trăm là 2,532 với $b = 1$ và 2,776 với $b = 4.2$. Phép kiểm thử `TestExercises` kiểm tra cả hai. (c) Với $b = 0$, hậu nghiệm là $s^{-1/2} e^{-s}$, tức hậu nghiệm Jeffreys của @ex:bay-zero, với giới hạn $1.960^2/2 = 1.92$. (d) Với $b$ lớn, tiên nghiệm hầu như không đổi ở vùng mà $e^{-s}$ chưa nhỏ. Tại $b = 100$, nó chỉ giảm 1,5 phần trăm từ $s = 0$ đến $s = 3$. Khi đó hậu nghiệm tiến tới $e^{-s}$, và giới hạn tiến tới $\ln 20 = 3.00$. Giới hạn tăng từ 1,92 về phía 3,00 khi phông tăng: kết quả phụ thuộc vào phông qua tiên nghiệm, dù 0 số đếm không mang tin tức gì về phông.
:::

::: answer exr:bay-one-count
(a) Giới hạn là 3,51. (b) $\mu = 4.744$, nên $s < 0.54$. (c) Giới hạn khả tín là 3,00, 3,51 và 4,14 với 0, 1 và 2 số đếm; giới hạn cổ điển là không có, 0,54 và 2,10.
:::

::: solution exr:bay-one-count
(a) Với $n = 1$, xác suất phía trên $s$ là $(1 + s + 4.2)e^{-(s + 4.2)}/[(1 + 4.2)e^{-4.2}] = (5.2 + s)e^{-s}/5.2$. Nó bằng 0,05 tại $s = 3.51$. Một lưới 60 000 ô từ 0 đến 60 cho 3,512. (b) $P(k \le 1 \mid \mu) = (1 + \mu)e^{-\mu} = 0.05$ tại $\mu = 4.744$. Trừ đi phông, ta được $s < 0.544$. (c) Cả hai giới hạn đều tăng theo số đếm, nhưng giới hạn cổ điển tăng từ dưới không. Với 1 số đếm, nó chưa bằng một phần sáu giới hạn khả tín, và nó sẽ loại bỏ một tín hiệu bằng 1, thứ mà máy đếm rất dễ bỏ lỡ.
:::

## Bài thực hành

::: answer exr:bay-hubble-prior
(c) Dời đi $-0.93^2/71.27 = -0.012$, tới 71,258.
:::

::: solution exr:bay-hubble-prior
(a) Một mật độ phẳng theo $\ln H_0$ tỉ lệ với $1/H_0$ theo $H_0$, theo @eq:prb-density-change. Hậu nghiệm là hàm hợp lí nhân với tiên nghiệm, nên nó bằng hậu nghiệm cũ nhân với $1/H_0$, rồi chuẩn hoá lại. (b) Trung bình mới bằng trung bình cũ của $H_0 \times (1/H_0)$ chia cho trung bình cũ của $1/H_0$, tức là $1/\langle 1/H_0 \rangle$. Khai triển $1/H_0$ quanh $\bar H$ tới bậc hai: $\langle 1/H_0 \rangle \approx (1 + \sigma^2/\bar H^2)/\bar H$. Khi đó trung bình mới vào khoảng $\bar H(1 - \sigma^2/\bar H^2) = \bar H - \sigma^2/\bar H$. (c) $0.93^2/71.27 = 0.012$, nên trung bình dời từ 71,270 tới 71,258. Phép kiểm thử tìm được 71,258 trên lưới. Tiên nghiệm dời kết quả chưa tới một phần bảy mươi độ bất định của nó, nên ở đây dữ liệu quyết định.
:::

::: answer exr:bay-hubble-fifty
(a) $\Delta = 0.0281 \pm 0.0174$. (b) $H_0 = 71.39 \pm 1.06$. (c) Phần từ các siêu tân tinh là 0,57, phần từ $M$ là 0,89. (d) $\Delta = 0.0251$, đẩy $H_0$ lên 0,10; điều này ít quan trọng.
:::

::: hint exr:bay-hubble-fifty
Đọc mọi siêu tân tinh bằng `ReadSN(extract, 2)`, xếp chúng theo độ dịch đỏ, và giữ 50 siêu tân tinh đầu tiên. Có hai siêu tân tinh cùng độ dịch đỏ 0,03117, nên một ngưỡng cắt ở độ dịch đỏ cố định sẽ giữ 51. Phần độ bất định đến từ các siêu tân tinh bằng $H_0 \ln 10/5$ nhân với độ rộng của $\Delta$.
:::

::: solution exr:bay-hubble-fifty
(a) Năm mươi siêu tân tinh có độ dịch đỏ thấp nhất đạt tới $z = 0.0312$. Trên một lưới từ $-0.3$ đến 0,4 với $q_0 = -0.449$, ta được $\Delta = 0.0281 \pm 0.0174$. Độ rộng này gấp 3,9 lần độ rộng của lát cắt từ 955 siêu tân tinh. (b) `PostH0` trên 2000 ô từ 50 đến 95 cho $71.39 \pm 1.06$. (c) Thừa số $H_0 \ln 10/5$ bằng 32,9 km/s/Mpc cho mỗi cấp sao. Các siêu tân tinh cho $32.9 \times 0.0174 = 0.57$ và $M$ cho $32.9 \times 0.027 = 0.89$. Cộng bình phương, chúng thành 1,06. Trong bài thực hành, các siêu tân tinh chỉ cho 0,27; với 50 siêu tân tinh thì phần của chúng đáng kể, nhưng $M$ vẫn quyết định phần lớn độ bất định. (d) Với $q_0 = -0.55$, ta được $\Delta = 0.0251$, và $H_0$ tăng 0,10, chưa tới một phần năm phần đến từ các siêu tân tinh. Dưới $z = 0.031$, số hạng $(1 - q_0)z/2$ của @eq:bay-dl thay đổi khoảng cách nhiều nhất $0.101 \times 0.0312/2 = 0.16$ phần trăm, tức 0,0034 cấp sao. Vậy các siêu tân tinh gần cho $H_0$ gần như không cần đến mô hình của sự giãn nở. Phép kiểm thử `TestExercises` kiểm tra các con số này.
:::

::: answer exr:bay-update
(a) Mật độ gamma có hình dạng 45 và tốc độ 9: $5.00 \pm 0.745$, với $w = 4/9$. (b) Hình dạng 138 và tốc độ 24: $5.75 \pm 0.49$, với $w = 1/6$. (c) Hình dạng 123 và tốc độ 20: $6.15 \pm 0.555$. (d) Bằng 16 số đếm trong 4 khoảng, xuất phát từ tiên nghiệm phẳng theo $\ln \mu$.
:::

::: solution exr:bay-update
(a) Tổng 5 số đếm là 29. `GammaUpdate(16, 4, UpdateCounts[:5])` cho hình dạng $16 + 29 = 45$ và tốc độ $4 + 5 = 9$. Trung bình là $45/9 = 5.00$ và độ lệch chuẩn là $\sqrt{45}/9 = 0.745$. Theo @eq:bay-gamma-update, $w = 4/9$, và $\tfrac{4}{9} \times 4 + \tfrac{5}{9} \times 5.8 = 5.00$. (b) Tổng 20 số đếm là 122: hình dạng 138, tốc độ 24, trung bình 5,75 và độ lệch chuẩn $\sqrt{138}/24 = 0.49$. Giờ $w = 4/24 = 1/6$. (c) $1 + 122 = 123$ và $0 + 20 = 20$, nên kết quả là $6.15 \pm 0.555$. Tiên nghiệm phẳng cho số đếm trung bình cộng thêm $1/20$, còn tiên nghiệm gamma kéo nó thấp hơn 0,40, về phía 4. (d) Tiên nghiệm phẳng theo $\ln \mu$ là mật độ gamma có hình dạng 0 và tốc độ 0. Thêm 16 số đếm trong 4 khoảng cho hình dạng 16 và tốc độ 4. Vậy tiên nghiệm tác động như 4 khoảng đo trước đó với số đếm trung bình 4. Sau 20 khoảng mới, dữ liệu nặng gấp năm lần tiên nghiệm.
:::
