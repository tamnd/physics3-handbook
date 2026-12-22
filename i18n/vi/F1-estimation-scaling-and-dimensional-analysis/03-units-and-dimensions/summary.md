---
title: "Tóm tắt"
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/summary.md
source_hash: "0e111483"
translator: agent:f1
reviewed_by: ""
---

- Từ năm 2019, SI cố định giá trị chính xác của bảy hằng số, từ tần số của xêsi đến hiệu suất phát sáng, và định nghĩa bảy đơn vị cơ bản từ chúng. Đơn vị dẫn xuất là tích các lũy thừa của các đơn vị cơ bản. Các đơn vị ngoài SI, như foot và dặm, được định nghĩa bằng đơn vị SI, và một chuỗi các phân số bằng 1 đổi chúng: 70 mph là 31,29 m/s.
- Một đại lượng là một con số nhân với một đơn vị, $x = \{x\}\,[x]$. Thứ nguyên của nó là một tích các lũy thừa của $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, $\mathsf{I}$, $\Theta$, $\mathsf{N}$ và $\mathsf{J}$, và trong cơ học là một cột ba số mũ. Một tích cộng các cột: $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$, và độ nhớt có $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$.
- Mỗi số hạng của một phương trình vật lí có cùng một thứ nguyên, vì phương trình phải vẫn đúng khi đơn vị thay đổi. Phép kiểm tra tìm ra một lũy thừa sai, như trong $T = 2\pi\sqrt{g/L}$, nhưng không tìm ra một số thuần túy sai. Các đối số của $\exp$, $\ln$ và $\sin$ phải không thứ nguyên.
- Tỉ số, biến dạng, số đếm và góc không có thứ nguyên, và con số của chúng như nhau trong mọi đơn vị. Rađian là một cung chia cho một bán kính, và giải tích cần góc theo rađian. Các hằng số như $c$ và $G$ mang một thứ nguyên, và các hằng số của một quy tắc khớp với dữ liệu cũng vậy.
- Trong bảng của Bộ luật Giao thông Đường bộ Anh, quãng đường phản xạ chia cho tốc độ là 0,671 s ở mỗi hàng, và quãng đường phanh tỉ lệ với $v^{2}$, với độ dốc log-log $2.008 \pm 0.014$. Quy tắc $d = v + v^{2}/20$ theo foot ẩn thời gian 0,682 s và gia tốc $a_\text{b} = 6.56$ m/s², và với đơn vị sai nó cho quãng đường gấp 2,4 lần.
- Sáu ý là sai. Một đơn vị không phải là một thứ nguyên, và một đại lượng không thứ nguyên có ý nghĩa. Một công thức đồng nhất vẫn có thể sai, và một độ dài không có lôgarit. Đạo hàm của sin cần rađian, và các hằng số của một quy tắc mang đơn vị.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $v$ | một tốc độ; tốc độ của một ô tô | @sec:dim-dimensions |
| $\{x\}$ | con số của một đại lượng $x$ | @sec:dim-dimensions |
| $[x]$ | đơn vị của một đại lượng $x$ | @sec:dim-dimensions |
| $\dim Q$ | thứ nguyên của một đại lượng $Q$ | @sec:dim-dimensions |
| $\mathsf{L}$ | thứ nguyên của độ dài | @sec:dim-dimensions |
| $\mathsf{M}$ | thứ nguyên của khối lượng | @sec:dim-dimensions |
| $\mathsf{T}$ | thứ nguyên của thời gian | @sec:dim-dimensions |
| $\mathsf{I}$ | thứ nguyên của cường độ dòng điện | @sec:dim-dimensions |
| $\Theta$ | thứ nguyên của nhiệt độ | @sec:dim-dimensions |
| $\mathsf{N}$ | thứ nguyên của lượng chất | @sec:dim-dimensions |
| $\mathsf{J}$ | thứ nguyên của cường độ sáng | @sec:dim-dimensions |
| $F$ | một lực | @sec:dim-dimensions |
| $G$ | hằng số hấp dẫn | @sec:dim-dimensions |
| $m_1$ | khối lượng thứ nhất trong hai khối lượng | @sec:dim-dimensions |
| $m_2$ | khối lượng thứ hai trong hai khối lượng | @sec:dim-dimensions |
| $r$ | khoảng cách giữa hai khối lượng; bán kính của một đường tròn | @sec:dim-dimensions |
| $\eta$ | độ nhớt của một chất lưu | @sec:dim-dimensions |
| $u$ | tốc độ ban đầu của một vật trên một đường thẳng | @sec:dim-homogeneity |
| $a$ | gia tốc của một vật trên một đường thẳng | @sec:dim-homogeneity |
| $s$ | quãng đường của một vật trên một đường thẳng; độ dài của một cung | @sec:dim-homogeneity |
| $t$ | một thời gian | @sec:dim-homogeneity |
| $T$ | chu kì của một con lắc | @sec:dim-homogeneity |
| $L$ | chiều dài của một con lắc | @sec:dim-homogeneity |
| $g$ | gia tốc rơi tự do | @sec:dim-homogeneity |
| $\omega$ | một tần số góc | @sec:dim-homogeneity |
| $\tau$ | một hằng số thời gian | @sec:dim-homogeneity |
| $\theta$ | một góc | @sec:dim-dimensionless |
| $\alpha$ | hằng số cấu trúc tinh tế | @sec:dim-dimensionless |
| $d$ | quãng đường dừng xe của một ô tô | @sec:dim-stopping-lab |
| $t_\text{r}$ | thời gian phản xạ của người lái | @sec:dim-stopping-lab |
| $a_\text{b}$ | gia tốc hãm của một ô tô | @sec:dim-stopping-lab |
