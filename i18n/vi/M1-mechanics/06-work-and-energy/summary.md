---
title: Tóm tắt
source: content/M1-mechanics/06-work-and-energy/summary.md
source_hash: "4dca7e72"
translator: agent:m1ch06
reviewed_by: ""
---

- Công. Một lực thực hiện công $W = \int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ lên một vật chuyển động dọc theo đường đi $C$ (@eq:work-line-integral). Với một lực không đổi, $W = F\,\Delta r\cos\theta$. Công dương khi lực có một phần dọc theo chuyển động, bằng không khi lực vuông góc với chuyển động, và âm khi lực ngược chiều chuyển động. Trên một trục, công là diện tích có dấu dưới đồ thị của $F_x$ theo $x$. Đơn vị: jun, $1\,\mathrm{J} = 1\,\mathrm{N\,m}$.
- Định lí động năng. Công toàn phần thực hiện lên một vật bằng độ biến thiên động năng $K = \tfrac12 mv^2$ của vật (@thm:work-energy). Đó là định luật 2 Newton, được lấy tích phân dọc theo đường đi. Định lí đúng trong mọi hệ quy chiếu quán tính, với một vật mà ta có thể coi là chất điểm. Quãng đường phanh tăng theo $v^2$.
- Lực thế. Công của trọng lực, $-mg\,\Delta y$, và công của lò xo không phụ thuộc vào đường đi. Công của lực ma sát thì phụ thuộc. Một lực thế có thế năng $U$ với $W = -\Delta U$ và $F_x = -\mathrm{d}U/\mathrm{d}x$, hay $\mathbf{F} = -\nabla U$. Gần mặt đất, $U_g = mgy$, với trục $y$ hướng lên. Với lò xo, $U_s = \tfrac12 kx^2$, chừng nào lò xo còn tuân theo định luật Hooke. Chỉ độ biến thiên của $U$ mới có ý nghĩa, nên bạn tự chọn gốc thế năng. Một lực trong mặt phẳng có rot bằng không trên một miền không có lỗ thủng thì có thế năng.
- Cân bằng năng lượng. $\Delta K + \Delta U = W_\text{nc}$ (@eq:energy-balance). Khi chỉ có các lực thế thực hiện công, cơ năng $E = K + U$ như nhau tại mọi điểm trên đường đi (@thm:conservation-of-mechanical-energy). Năng lượng cho tốc độ tại mỗi điểm, nhưng không cho thời gian. Một vật trượt không ma sát quanh một vòng nhào lộn bán kính $R$ phải xuất phát ở độ cao ít nhất $\tfrac52 R$ so với điểm thấp nhất.
- Ma sát. Lực ma sát trượt biến cơ năng thành nội năng: $\Delta K + \Delta U + \Delta E_\text{int} = 0$, với $\Delta E_\text{int} = f_k s$ (@eq:energy-with-friction). Các tàu lượn trên @fig:coaster-opening giữ lại từ 89 đến 100 phần trăm năng lượng của đoạn đổ dốc đầu tiên. @fig:summary-energy-flow vẽ các dòng năng lượng này.

::: figure fig:summary-energy-flow {fig=m1-06-summary-energy-flow width=0.8}
Các ý tưởng của chương dưới dạng một dòng năng lượng. Công toàn phần làm thay đổi động năng $K$. Các lực thế tích trữ công của chúng dưới dạng thế năng $U$ rồi trả lại. Lực ma sát biến cơ năng thành nội năng $E_\text{int}$, và nội năng này không trở lại thành $K$ hay $U$.
:::

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| công | $W$ | $\int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ | J |
| động năng | $K$ | $\tfrac12 mv^2$ | J |
| thế năng của trọng lực gần mặt đất | $U_g$ | $mgy$ | J |
| thế năng của lò xo | $U_s$ | $\tfrac12 kx^2$ | J |
| cơ năng | $E$ | $K + U$ | J |
| công của các lực không thế | $W_\text{nc}$ | $\Delta E$ | J |
| nội năng do ma sát | $\Delta E_\text{int}$ | $f_k s$ | J |
