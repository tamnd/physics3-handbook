---
title: "Tóm tắt"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/summary.md
source_hash: "a95a730a"
translator: agent:f1
reviewed_by: ""
---

- Một nhóm không thứ nguyên là một tích lũy thừa của các đại lượng của một bài toán có thứ nguyên 1. Giá trị của nó không phụ thuộc vào đơn vị. Một định luật vật lí đúng trong mọi hệ đơn vị, nên nó là một hệ thức giữa các nhóm. Con lắc có các nhóm $T\sqrt{g/L}$ và $\theta_0$, và các chu kì của nó trên Trái Đất và trên Mặt Trăng nằm trên cùng một đường cong của hai nhóm.
- Ma trận thứ nguyên có một cột cho mỗi đại lượng và một hàng cho mỗi thứ nguyên cơ bản. Các vectơ số mũ của các nhóm là không gian không của ma trận, và hạng $r$ là số hàng độc lập.
- Định lí pi: nếu danh sách đầy đủ và định luật đúng trong mọi hệ đơn vị, định luật là một hệ thức giữa $k = n - r$ nhóm độc lập. Số nhóm là định lí hạng và số chiều không gian không. Hạng có thể nhỏ hơn số thứ nguyên cơ bản: nước trong một ống có $n = 5$, $r = 2$ và ba nhóm. Khi $k = 1$, định luật là một tích lũy thừa với một hằng số.
- Phương pháp các đại lượng lặp lại cho một nhóm với mỗi đại lượng không lặp lại. Các nhóm là một cơ sở của không gian không, nên các cơ sở khác cho các tập khác, như $C_\mathrm{D}$ và $\mathrm{Re}$ hoặc $C_\mathrm{D}\mathrm{Re}^{2}$ và $\mathrm{Re}$. Các nhóm tốt chứa đại lượng chưa biết một lần, có ý nghĩa và dùng các số mũ nguyên nhỏ.
- Lực cản lên một quả cầu nhẵn tuân theo $C_\mathrm{D} = f(\mathrm{Re})$, và các thí nghiệm cho $f$. Với $\mathrm{Re} \ll 1$ khối lượng riêng bị loại ra và $C_\mathrm{D} = 24/\mathrm{Re}$, định luật Stokes. Từ $\mathrm{Re} = 10^{3}$ đến $2 \times 10^{5}$, $C_\mathrm{D}$ nằm trong khoảng 0,39 đến 0,48, và sau đó là khủng hoảng lực cản. Một quả bóng 0,10 m ở 15 m/s trong không khí và ở 1,002 m/s trong nước có cùng một $C_\mathrm{D}$, và lực cản trong nước lớn hơn 3,70 lần.
- Sóng nổ có các nhóm $E t^{2}/(\rho_0 R^{5})$ và $\gamma$, nên $R = S(\gamma)(E t^{2}/\rho_0)^{1/5}$ khi năng lượng giải phóng tại một điểm, sóng xung kích mạnh và không khí đồng nhất. 24 điểm của Taylor từ 0,24 ms cho độ dốc $0.390 \pm 0.002$, gần $\frac{2}{5}$. Với $S = 1$ chúng cho 19,5 kt, với độ bất định 0,5 kt từ độ phân tán, so với 16,8 kt của Taylor và 24,8 kt của Selby và cộng sự.
- Trong bài thực hành, các nhóm và tốc độ Torricelli cho $t_\text{d} \propto d^{-2}$. Bốn lỗ cho độ dốc $-1.96 \pm 0.05$ và thừa số của tia nước 0,61. Các số đọc của bài thực hành là mô phỏng.
- Sáu ý là sai. Các nhóm không duy nhất, và định lí không cho hàm số. Số nhóm là $n - r$, không phải luôn là $n - 3$, và thêm đại lượng không phải lúc nào cũng có ích. Taylor không cần gì bí mật, và một nhóm không nhất thiết là một số nhỏ.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pi$ | một nhóm không thứ nguyên | @sec:bpi-groups |
| $T$ | chu kì của một con lắc | @sec:bpi-groups |
| $L$ | độ dài của một con lắc | @sec:bpi-groups |
| $m$ | khối lượng quả nặng của một con lắc | @sec:bpi-groups |
| $g$ | gia tốc rơi tự do | @sec:bpi-groups |
| $\theta_0$ | biên độ của một con lắc | @sec:bpi-groups |
| $f$ | một hàm của các nhóm | @sec:bpi-groups |
| $v$ | một tốc độ | @sec:bpi-groups |
| $D$ | đường kính của một quả cầu hoặc của một cái chai | @sec:bpi-groups |
| $\rho$ | khối lượng riêng của một chất lưu | @sec:bpi-groups |
| $\eta$ | độ nhớt của một chất lưu | @sec:bpi-groups |
| $F$ | lực cản | @sec:bpi-groups |
| $\mathrm{Re}$ | số Reynolds | @sec:bpi-groups |
| $\mathbf{D}$ | ma trận thứ nguyên | @sec:bpi-matrix |
| $\mathbf{x}$ | vectơ các số mũ của một tích | @sec:bpi-matrix |
| $r$ | hạng của ma trận thứ nguyên | @sec:bpi-matrix |
| $n$ | số đại lượng | @sec:bpi-theorem |
| $k$ | số nhóm độc lập | @sec:bpi-theorem |
| $\Phi$ | một hệ thức giữa các nhóm | @sec:bpi-theorem |
| $h$ | độ cao của nước trong một ống | @sec:bpi-theorem |
| $r_\text{t}$ | bán kính trong của một ống | @sec:bpi-theorem |
| $\gamma_\mathrm{s}$ | sức căng bề mặt của nước | @sec:bpi-theorem |
| $w$ | trọng lượng riêng của nước, $\rho g$ | @sec:bpi-theorem |
| $\theta$ | góc tiếp xúc của nước trên thủy tinh | @sec:bpi-theorem |
| $C_\mathrm{D}$ | hệ số cản | @sec:bpi-choosing |
| $A$ | diện tích chính diện của một vật | @sec:bpi-choosing |
| $P$ | công suất chống lại lực cản | @sec:bpi-drag |
| $E$ | năng lượng của một vụ nổ | @sec:bpi-trinity |
| $\rho_0$ | khối lượng riêng của không khí phía trước sóng xung kích | @sec:bpi-trinity |
| $R$ | bán kính của mặt sóng xung kích | @sec:bpi-trinity |
| $t$ | thời gian sau vụ nổ | @sec:bpi-trinity |
| $\gamma$ | tỉ số của hai nhiệt dung của không khí | @sec:bpi-trinity |
| $S$ | hằng số không thứ nguyên của định luật sóng nổ | @sec:bpi-trinity |
| $p_0$ | áp suất của không khí phía trước sóng xung kích | @sec:bpi-trinity |
| $t_\text{d}$ | thời gian tháo nước của một cái chai | @sec:bpi-draining-lab |
| $d$ | đường kính của lỗ | @sec:bpi-draining-lab |
| $h_1$ | độ cao của vạch trên phía trên lỗ | @sec:bpi-draining-lab |
| $h_2$ | độ cao của vạch dưới phía trên lỗ | @sec:bpi-draining-lab |
| $c$ | thừa số diện tích của tia nước | @sec:bpi-draining-lab |
