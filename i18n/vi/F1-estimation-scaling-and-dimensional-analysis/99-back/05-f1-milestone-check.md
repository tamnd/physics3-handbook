---
title: Phép kiểm tra mốc
source: content/F1-estimation-scaling-and-dimensional-analysis/99-back/05-f1-milestone-check.md
source_hash: "3490ca0c"
translator: agent
reviewed_by: ""
---

Mốc của cuốn sách này là năng lượng của vụ thử Trinity tìm từ các bức ảnh quả cầu lửa của nó, như G. I. Taylor đã tìm năm 1950. Chương 5 tìm định luật của mặt sóng chỉ từ thứ nguyên, và Chương 10 tìm hằng số của nó. Trang này ghép hai bước đó lại với 25 điểm của Taylor. Hãy làm từng bước trên giấy trước khi đọc kết quả. Nếu một bước khó, hãy đọc lại mục trong ngoặc.

## Định luật từ thứ nguyên

Một năng lượng $E$ giải phóng tại một điểm vào không khí có khối lượng riêng $\rho_0$ tạo ra một mặt sóng có bán kính $R$ ở thời điểm $t$. Từ $R$, $t$, $E$ và $\rho_0$ chỉ lập được một nhóm không thứ nguyên, nên bán kính tuân theo @eq:bpi-blast, với một hằng số $S(\gamma)$ mà các nhóm không cho được (@sec:bpi-trinity). Trên trục log-log, định luật này là một đường thẳng có hệ số góc $\frac{2}{5}$.

Bộ dữ liệu `taylor-trinity` có 25 điểm, từ 11,1 m ở 0,10 ms đến 185 m ở 62 ms. Phép khớp với 24 điểm từ 19,9 m trở đi cho hệ số góc $0.390 \pm 0.002$, gần $\frac{2}{5}$. Với $S = 1$, khung hình ở 25,0 ms và 130 m cho 17,0 kt, và trung bình nhân của 24 điểm cho $19.5 \pm 0.5$ kt (@ex:bpi-trinity-energy). Một kilôtấn là $\qty{4.184e12}{J}$.

## Hằng số từ tính tự đồng dạng

Sau mặt sóng, các phân bố của dòng chảy giữ nguyên hình dạng, và năng lượng bằng một số thuần túy $\alpha$ nhân với $\rho_0 R^{5}/t^{2}$ (@eq:ssm-alpha). Với không khí, $\gamma = 1.4$, ta có $\alpha = 0.851$, nên $S = \xi_0 = 0.851^{-1/5} = 1.033$ (@eq:ssm-blast). Năng lượng tỉ lệ với $\xi_0^{-5}$, nên giá trị của Chương 5 giảm đi $1.175$ lần.

## Năng lượng và độ bất định của nó

Phép khớp với số mũ cố định bằng $\frac{2}{5}$ cho $E = 16.6 \pm 0.4$ kt, trong đó độ bất định đến từ độ tản mạn của các điểm (@ex:ssm-trinity-energy). Độ tản mạn chưa phải là tất cả. 13 điểm đầu cho 17,8 kt và 11 điểm cuối cho 15,3 kt, nên kết quả là $E = 17 \pm 1$ kt với $\gamma = 1.4$.

| Ước lượng | Năng lượng (kt) |
| --- | --- |
| định luật sóng nổ, $S = 1$, trung bình của 24 điểm | $19.5 \pm 0.5$ |
| định luật sóng nổ, $\xi_0 = 1.033$ | $17 \pm 1$ |
| Taylor, 1950 | 16,8 |
| Bộ Năng lượng Hoa Kỳ | 21 |
| Selby và các cộng sự, 2021 | $24.8 \pm 2.0$ |

Định luật sóng nổ cho khoảng hai phần ba đương lượng nổ của Selby và các cộng sự (@fig:ssm-yields). Khoảng cách này lớn hơn nhiều so với độ bất định của phép khớp, nên một điều kiện của định luật không được thỏa mãn. Không khí nóng trong quả cầu lửa hoạt động như một chất khí có $\gamma$ nhỏ hơn, và ánh sáng mang năng lượng ra khỏi quả cầu lửa. Dù vậy, một trang phân tích thứ nguyên và một bảng bán kính cho năng lượng đúng trong khoảng một phần ba.

## Tự kiểm tra

1. Lấy $\gamma = 1.3$, nên $\xi_0 = 0.974$. Tìm năng lượng từ phép khớp với số mũ cố định.
2. Tìm năng lượng từ điểm đầu tiên, 11,1 m ở 0,10 ms, với $\alpha = 0.851$. Vì sao nó thấp hơn hẳn các điểm khác?
3. Lấy đương lượng nổ của Selby và các cộng sự và $\gamma = 1.4$. Ở 25,0 ms, mặt sóng phải có bán kính bao nhiêu?

Đáp án. 1. Năng lượng tỉ lệ với $\xi_0^{-5}$, nên $16.6 \times (1.033/0.974)^{5} = 22.3$ kt. 2. $E = \alpha \rho_0 R^{5}/t^{2} = 0.851 \times 1.2 \times 11.1^{5}/(1.0 \times 10^{-4})^{2} = \qty{1.72e13}{J}$, tức là 4,1 kt. Sớm như vậy, năng lượng chưa chuyển hết vào chuyển động của không khí, và điều kiện giải phóng tại một điểm chưa đúng. 3. $R = 1.033 \times (1.038 \times 10^{14} \times 0.0250^{2}/1.2)^{1/5} = \qty{145}{m}$, lớn hơn 11 % so với 130 m của bức ảnh. Vì $E$ tỉ lệ với $R^{5}$, chênh lệch 11 % ở bán kính là chênh lệch 1,7 lần ở năng lượng.
