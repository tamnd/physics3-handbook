---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/summary.md
source_hash: "9b1131a9"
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
- Một lưới tính được mọi hậu nghiệm của một hoặc hai tham số. Nó làm việc với logarit và trừ đi đỉnh trước khi lấy hàm mũ. Nó thất bại trước một mật độ vô hạn, điều mà phép đổi biến chữa được, và trước một miền cắt mất hậu nghiệm, điều mà `Edge` phát hiện được.
- Từ 955 siêu tân tinh dưới $z = 0.5$ ta có độ dời của các môđun $\Delta = 0.0317 \pm 0.0082$ và độ giảm tốc $q_0 = -0.449 \pm 0.027$, tương quan với hệ số 0,835, chỉ với độ bất định thống kê. Độ dời gói $M$ và $H_0$ lại với nhau, nên muốn có $H_0$ cần một $M$ đã hiệu chuẩn.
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
