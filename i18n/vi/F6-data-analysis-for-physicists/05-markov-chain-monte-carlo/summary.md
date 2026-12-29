---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/summary.md
source_hash: "be5aea8f"
translator: agent:m1ch08
reviewed_by: ""
---

- Một lưới 100 ô mỗi trục cần $10^{40}$ ô cho 20 tham số. Một chuỗi Markov lấy mẫu hậu nghiệm với số lần tính tăng gần như tỉ lệ với số tham số.
- Thuật toán Metropolis đề xuất một điểm gần đó và chuyển tới đó với xác suất $\min(1, p(\theta')/p(\theta))$. Nếu không, nó đứng yên, và điểm cũ được đếm thêm một lần. Bằng chứng triệt tiêu trong tỉ số.
- Trên hậu nghiệm của 12 số đếm, 100 000 bước có độ rộng 4 cho trung bình 12,93 và độ lệch chuẩn 3,56, so với 13 và 3,61. Chuỗi chấp nhận 66,7 phần trăm số bước.
- Một bước bị từ chối phải lặp lại điểm cũ. Riêng các điểm phân biệt tuân theo $p(\theta)\, a(\theta)$, và với 12 số đếm, trung bình của chúng là 13,14.
- Một nhân chuyển có cân bằng chi tiết, $\pi_i P_{ij} = \pi_j P_{ji}$, giữ nguyên phân bố đích của nó. Trên ba trạng thái với phân bố đích $(0.5, 0.3, 0.2)$, một chuỗi từ trạng thái 3 đạt tới phân bố đích, sai khác dưới $10^{-4}$, sau 10 bước.
- Một đề xuất không đối xứng cần hệ số Hastings. Với bước $\mu e^{sz}$, hệ số ấy là $\mu'/\mu$. Thiếu nó, chuỗi trên 12 số đếm cho trung bình 12,03, tức hậu nghiệm của tiên nghiệm phẳng theo $\ln \mu$.
- Trên các siêu tân tinh của Chương 4, chuỗi cho $\Delta = 0.0317 \pm 0.0082$, $q_0 = -0.449 \pm 0.027$. Hệ số tương quan của chúng là 0,837, như trên lưới.
- Một chuỗi rụt rè chấp nhận gần như mọi bước và chỉ bò. Một chuỗi liều lĩnh từ chối gần như mọi bước và đứng yên. Bước nhảy bình phương trung bình đo tiến độ: chuỗi đã chỉnh trên các siêu tân tinh nhảy xa gấp 36 lần chuỗi rụt rè.
- Trên một phân bố đích Gauss, tỉ lệ chấp nhận của một bước có độ rộng $s$ là $(2/\pi) \arctan(2/s)$. Bước nhảy lớn nhất ở gần $s = 2.4$, nơi tỉ lệ là 0,44. Trong $d$ chiều, bước tốt nhất là $2.38/\sqrt{d}$ độ lệch chuẩn, với tỉ lệ 0,234.
- Các bước dọc theo trục của một hậu nghiệm có tương quan bị từ chối thường xuyên hơn. Một bước rút từ ma trận hiệp phương sai làm cho tỉ lệ không phụ thuộc vào hệ số tương quan.
- Giai đoạn khởi động là đoạn đường từ điểm xuất phát tới hậu nghiệm. Từ hai điểm xuất phát nằm xa bên ngoài, các chuỗi trên các siêu tân tinh tới nơi ở bước 94 và 66. Trong hậu nghiệm, $\ln p$ trung bình nằm thấp hơn đỉnh của nó $d/2$.
- Chuỗi 100 000 bước trên các độ dời của 20 nhóm siêu tân tinh chấp nhận 24,8 phần trăm số bước. Nó tìm ra mọi trung bình chính xác, sai khác dưới 0,055 độ lệch chuẩn.
- Khi độ giật được tự do, $q_0$ và $j_0$ có hệ số tương quan $-0.960$, và hậu nghiệm là một thung lũng dài, hẹp. Các bước dọc theo trục thôi tiến thêm ở gần bước nhảy bình phương trung bình 0,02 theo $j_0$.
- Bước kéo giãn của Goodman và Weare đề xuất $y = x_j + z(x_k - x_j)$, với $g(z) \propto 1/\sqrt{z}$ trên $[1/a, a]$. Nó chấp nhận với xác suất $\min(1, z^{d-1} p(y)/p(x_k))$. Nó không có cỡ bước và không thay đổi dưới bất kì ánh xạ tuyến tính nào của các tham số.
- Trong thung lũng, 32 người đi nhảy xa gấp 3,3 lần cho mỗi lần tính so với chuỗi Metropolis tốt nhất. Những người đi phải trải ra khắp không gian, và bước di chuyển hợp với những hậu nghiệm có ít tham số và một đỉnh.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta_t$ | điểm của chuỗi sau $t$ bước | @sec:mcm-metropolis-hastings |
| $\theta'$ | một điểm được đề xuất | @sec:mcm-metropolis-hastings |
| $s$ | độ rộng của một bước Gauss | @sec:mcm-metropolis-hastings |
| $z$ | một giá trị rút từ $N(0, 1)$; trong bước kéo giãn, thừa số của bước | @sec:mcm-metropolis-hastings |
| $\alpha$ | xác suất để một đề xuất được chấp nhận | @sec:mcm-metropolis-hastings |
| $q(\theta' \mid \theta)$ | mật độ của một đề xuất từ $\theta$ | @sec:mcm-metropolis-hastings |
| $P_{ij}$ | nhân chuyển: xác suất của một bước từ trạng thái $i$ sang trạng thái $j$ | @sec:mcm-metropolis-hastings |
| $\pi_i$ | xác suất đích của trạng thái $i$ | @sec:mcm-metropolis-hastings |
| $a(s)$ | tỉ lệ chấp nhận trên một phân bố đích Gauss | @sec:mcm-tuning |
| $d$ | số tham số | @sec:mcm-tuning |
| $j_0$ | độ giật của sự giãn nở | @sec:mcm-ensemble |
| $x_k$ | một người đi của tập hợp, được dịch chuyển dọc đường thẳng qua một người đi khác $x_j$ | @sec:mcm-ensemble |
| $K$ | số người đi | @sec:mcm-ensemble |
| $a$ | độ kéo giãn lớn nhất, thường bằng 2 | @sec:mcm-ensemble |
| $g(z)$ | mật độ của thừa số của bước kéo giãn | @sec:mcm-ensemble |
