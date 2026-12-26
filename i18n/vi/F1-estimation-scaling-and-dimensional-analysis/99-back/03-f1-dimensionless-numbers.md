---
title: Các số không thứ nguyên
source: content/F1-estimation-scaling-and-dimensional-analysis/99-back/03-f1-dimensionless-numbers.md
source_hash: "891c6c8d"
translator: agent
reviewed_by: ""
---

Một số không thứ nguyên có cùng giá trị trong mọi hệ đơn vị (@sec:dim-dimensionless). Mỗi số trong bảng này so sánh hai hiệu ứng, hoặc cố định dạng của một định luật. Cột cuối nêu nơi cuốn sách đưa vào từng số.

| Số | Định nghĩa | Nó so sánh hay cố định gì | Ở đâu |
| --- | --- | --- | --- |
| góc | $\theta = s/r$ | một cung và bán kính của nó | @sec:dim-dimensionless |
| nhóm của con lắc | $T\sqrt{g/L}$ | chu kì và thời gian rơi qua $L$; cố định với dao động nhỏ | @eq:bpi-pendulum-groups |
| hệ số cản | $C_\mathrm{D} = F/(\frac{1}{2}\rho v^{2} A)$ | lực cản và động lượng mà chất lưu mang tới vật | @eq:bpi-cd |
| số Reynolds | $\mathrm{Re} = \rho v L/\eta = vL/\nu$ | quán tính và độ nhớt | @eq:smy-re |
| số Froude | $\mathrm{Fr} = v^{2}/(gL)$ | quán tính và trọng lực; đi bộ cần $\mathrm{Fr} \le 1$ | @eq:smy-fr, @eq:smy-walk-limit |
| nhóm của vụ nổ | $E t^{2}/(\rho_0 R^{5})$ | năng lượng của vụ nổ và năng lượng của khối không khí mà nó đã đẩy đi; bằng 0,851 với $\gamma = 1.4$ | @eq:bpi-blast, @eq:ssm-alpha |
| tỉ số của hai nhiệt dung | $\gamma$ | bằng 1,4 với không khí; nó quyết định hằng số của vụ nổ | @sec:bpi-trinity |
| biến đồng dạng của khuếch tán | $\eta = x/\sqrt{Dt}$ | một khoảng cách và độ dài mà sự khuếch tán đi được trong thời gian $t$ | @eq:ssm-eta |
| biến đồng dạng của vụ nổ | $\xi = r/R(t)$ | một bán kính và bán kính của mặt sóng | @eq:ssm-xi |
| số Bond | $\mathrm{Bo} = \rho g L^{2}/\gamma$ | trọng lượng và sức căng mặt ngoài; bằng 1 ở độ dài mao dẫn, 2,7 mm với nước | @eq:phe-bond |

Trong vụ nổ, $\gamma$ là tỉ số của hai nhiệt dung. Trong số Bond, $\gamma$ là sức căng mặt ngoài. Hai dòng này dùng chữ cái đó như các chương của chúng.

Hai quy tắc của các Chương 5 và 6 đi cùng bảng này. Một định luật giữa $n$ đại lượng có ma trận thứ nguyên hạng $r$ là một định luật giữa $n - r$ nhóm (@eq:bpi-pi). Và một mô hình hoạt động giống vật thật mà nó mô phỏng chỉ khi mọi nhóm của bài toán có cùng giá trị cho cả hai (@sec:smy-similarity). Khi hai nhóm không thể cùng khớp, như số Reynolds và số Froude của một con tàu, phép thử mô hình cần một hiệu chỉnh (@sec:smy-model-tests).
