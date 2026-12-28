---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/summary.md
source_hash: "0f53eafc"
translator: agent:m1ch08
reviewed_by: ""
---

- Định lí Bayes cho một tham số là $p(\theta \mid D) = L(\theta)\,p(\theta)/P(D)$. Tiên nghiệm $p(\theta)$ là điều bạn tin trước khi có dữ liệu, hàm hợp lí $L$ là xác suất của dữ liệu, và hậu nghiệm là điều bạn tin sau khi có dữ liệu. Bằng chứng $P(D)$ làm diện tích bằng 1 và không đổi hình dạng.
- Suy luận Bayes cho một xác suất ứng với mỗi giá trị của tham số. Nó hiểu xác suất là mức độ tin tưởng, điều mà riêng hàm hợp lí không cho được.
- Với tiên nghiệm phẳng, 12 số đếm cho mật độ gamma $\mu^{12} e^{-\mu}/12!$: trung bình 13, độ lệch chuẩn 3,61, mốt 12 và trung vị 12,67. Xác suất để $\mu$ lớn hơn 15 là 0,268.
- Hậu nghiệm của lần đo này là tiên nghiệm của lần đo sau. Số đếm 8 rồi 12 cho hậu nghiệm của 20 số đếm trong một lần đo dài gấp đôi, với trung bình 10,5 và độ lệch chuẩn 2,29.
- Một tiên nghiệm phẳng là một lựa chọn: phẳng theo $\tau = 1/\mu$, nó cho trung bình 11 với 12 số đếm thay vì 13. Tiên nghiệm phẳng theo $\ln \mu$ hợp với một thang đo chưa biết. Tiên nghiệm Jeffreys, $\mu^{-1/2}$ cho một trung bình Poisson, cho cùng đáp số dù tham số được gọi là gì.
- Tiên nghiệm dời hậu nghiệm khoảng một số đếm, trong khi độ rộng tăng như $\sqrt{k}$. Nó quan trọng với 3 số đếm và hầu như không với 300.
- Sau 0 số đếm, giới hạn trên 95 phần trăm là 3,00 với tiên nghiệm phẳng và 1,92 với tiên nghiệm Jeffreys. Tiên nghiệm phẳng theo $\ln \mu$ không cho hậu nghiệm nào, dù lưới vẫn trả về một con số.
- Một tiên nghiệm Gauss từ một kết quả trước nhân với một hàm hợp lí Gauss cho trung bình có trọng số của F2. Trước hết hãy kiểm tra hai kết quả có phù hợp không: Planck và SH0ES vênh nhau 4,9 độ lệch chuẩn, và giá trị kết hợp của chúng không mô tả kết quả nào.
- Một tiên nghiệm gamma có trung bình $\mu_\mathrm{p}$ và tốc độ 4 tác động như 4 khoảng đo trước đó. Sau $n$ số đếm, trung bình hậu nghiệm là $w \mu_\mathrm{p} + (1 - w) \bar k$ với $w = 4/(4 + n)$. Hai mươi số đếm có trung bình 6,10 đưa một tiên nghiệm có trung bình 4 thành $5.75 \pm 0.49$.
- Một lưới tính được mọi hậu nghiệm của một hoặc hai tham số. Nó làm việc với logarit và trừ đi đỉnh trước khi lấy hàm mũ. Nó thất bại trước một mật độ vô hạn, điều mà phép đổi biến chữa được, và trước một miền cắt mất hậu nghiệm, điều mà `Edge` phát hiện được.
- Từ 955 siêu tân tinh dưới $z = 0.5$ ta có độ dời của các môđun $\Delta = 0.0317 \pm 0.0082$ và độ giảm tốc $q_0 = -0.449 \pm 0.027$, tương quan với hệ số 0,835, chỉ với độ bất định thống kê. Độ dời gói $M$ và $H_0$ lại với nhau, nên muốn có $H_0$ cần một $M$ đã hiệu chuẩn.
- Biên hoá lấy tích phân bỏ đi một tham số mà câu hỏi không quan tâm. Hậu nghiệm biên của $\Delta$ là $0.0317 \pm 0.0082$. Một lát cắt ở mốt của $q_0$ có độ rộng bằng $\sqrt{1 - r^2}$ lần, tức 0,0045, và một lát cắt ở $q_0 = -0.55$ dời trung bình tới 0,0052.
- Trung bình, trung vị và mốt trả lời những câu hỏi khác nhau. Chỉ trung vị đi theo phép đổi biến: theo $\tau = 1/\mu$, mốt và trung bình của 12 số đếm đổi chỗ cho nhau.
- Một khoảng khả tín chứa một xác suất đã nêu của hậu nghiệm. Với 12 số đếm ở mức 95 phần trăm, khoảng trung tâm chạy từ 6,92 đến 20,96 và khoảng mật độ cao nhất từ 6,40 đến 20,19. Ở mức 68 phần trăm, khoảng mật độ cao nhất chính là khoảng hợp lí của Chương 2.
- Trên một phông đã biết bằng 4,2, với tiên nghiệm phẳng cho tín hiệu, 0 số đếm cho giới hạn trên 3,00. Giới hạn cổ điển không để lại tín hiệu nào, và với 2 số đếm nó chỉ bằng một nửa giới hạn khả tín.
- Với $M = -19.253 \pm 0.027$ của SH0ES, 955 siêu tân tinh cho $H_0 = 71.27 \pm 0.93$ km/s/Mpc, trong đó 0,89 của độ bất định đến từ $M$. SH0ES tìm được 73,04 với cùng giá trị $M$. Khoảng cách 0,054 cấp sao trong $\Delta$ đến từ một phép chuẩn hoá và một mẫu khác, không phải từ may rủi.
- Một lưới 100 ô mỗi trục cần $100^d$ ô cho $d$ tham số, tức $10^{40}$ cho 20 tham số. Chương 5 lấy mẫu thay vì dùng lưới.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$ | một tham số | @sec:bay-theorem |
| $D$ | dữ liệu | @sec:bay-theorem |
| $p(\theta)$ | mật độ tiên nghiệm | @sec:bay-theorem |
| $p(\theta \mid D)$ | mật độ hậu nghiệm | @sec:bay-theorem |
| $P(D)$ | bằng chứng | @sec:bay-theorem |
| $\mu$ | trung bình của một số đếm Poisson | @sec:bay-theorem |
| $\tau$ | thời gian trung bình giữa hai số đếm, $1/\mu$ | @sec:bay-theorem |
| $I(\mu)$ | thông tin Fisher | @sec:bay-priors |
| $w_i$ | trọng số $1/u_i^2$ của một kết quả | @sec:bay-priors |
| $h$ | độ rộng của một ô lưới | @sec:bay-grid |
| $d_L$ | khoảng cách độ sáng | @sec:bay-grid |
| $q_0$ | độ giảm tốc của sự giãn nở | @sec:bay-grid |
| $j_0$ | độ giật của sự giãn nở, cố định bằng 1 | @sec:bay-grid |
| $y_i$ | môđun khoảng cách của siêu tân tinh $i$, như DES công bố | @sec:bay-grid |
| $M_{70}$ | cấp sao tuyệt đối mà DES trừ đi, $-19.3232$ | @sec:bay-grid |
| $\Delta$ | độ dời của các môđun, $M - M_{70} - 5\log_{10}(H_0/70)$ | @sec:bay-grid |
| $\mu_\mathrm{p}$ | trung bình của một tiên nghiệm gamma có tốc độ 4 | @sec:bay-priors |
| $w$ | trọng số của tiên nghiệm trong trung bình hậu nghiệm | @sec:bay-priors |
| $\bar k$ | số đếm trung bình của $n$ khoảng | @sec:bay-priors |
| $r$ | hệ số tương quan của hai tham số | @sec:bay-marginal |
| $\sigma_{\Delta \mid q_0}$ | độ lệch chuẩn của $\Delta$ trên một lát cắt với $q_0$ cố định | @sec:bay-marginal |
| $s$ | trung bình của một tín hiệu | @sec:bay-intervals |
| $b$ | trung bình đã biết của một phông | @sec:bay-intervals |
| $H_0$ | hằng số Hubble | @sec:bay-hubble-lab |
| $M$ | cấp sao tuyệt đối của một siêu tân tinh loại Ia | @sec:bay-hubble-lab |
