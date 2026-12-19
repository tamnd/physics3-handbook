---
title: Tóm tắt
source: content/M1-mechanics/06-work-and-energy/summary.md
source_hash: "b1c67735"
translator: agent:m1ch06
reviewed_by: ""
---

- Công. Một lực thực hiện công $W = \int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r}$ lên một vật chuyển động dọc theo đường đi $C$ (@eq:work-line-integral). Với một lực không đổi, $W = F\,\Delta r\cos\theta$. Công dương khi lực có một phần dọc theo chuyển động, bằng không khi lực vuông góc với chuyển động, và âm khi lực ngược chiều chuyển động. Trên một trục, công là diện tích có dấu dưới đồ thị của $F_x$ theo $x$. Đơn vị: jun, $\qty{1}{J} = \qty{1}{N m}$.
- Định lí động năng. Công toàn phần thực hiện lên một vật bằng độ biến thiên động năng $K = \tfrac12 mv^2$ của vật (@thm:work-energy). Đó là định luật 2 Newton, được lấy tích phân dọc theo đường đi. Định lí đúng trong mọi hệ quy chiếu quán tính, với một vật mà ta có thể coi là chất điểm. Quãng đường phanh tăng theo $v^2$.
- Lực thế. Công của trọng lực, $-mg\,\Delta y$, và công của lò xo không phụ thuộc vào đường đi. Công của lực ma sát thì phụ thuộc. Một lực thế có thế năng $U$ với $W = -\Delta U$ và $F_x = -\mathrm{d}U/\mathrm{d}x$, hay $\mathbf{F} = -\nabla U$. Gần mặt đất, $U_g = mgy$, với trục $y$ hướng lên. Với lò xo, $U_s = \tfrac12 kx^2$, chừng nào lò xo còn tuân theo định luật Hooke. Chỉ độ biến thiên của $U$ mới có ý nghĩa, nên bạn tự chọn gốc thế năng. Một lực trong mặt phẳng có rot bằng không trên một miền không có lỗ thủng thì có thế năng.
- Cân bằng năng lượng. $\Delta K + \Delta U = W_\text{nc}$ (@eq:energy-balance). Khi chỉ có các lực thế thực hiện công, cơ năng $E = K + U$ như nhau tại mọi điểm trên đường đi (@thm:conservation-of-mechanical-energy). Năng lượng cho tốc độ tại mỗi điểm, nhưng không cho thời gian. Một vật trượt không ma sát quanh một vòng nhào lộn bán kính $R$ phải xuất phát ở độ cao ít nhất $\tfrac52 R$ so với điểm thấp nhất.
- Ma sát. Lực ma sát trượt biến cơ năng thành nội năng: $\Delta K + \Delta U + \Delta E_\text{int} = 0$, với $\Delta E_\text{int} = F_{f,k} s$ (@eq:energy-with-friction). Các tàu lượn trên @fig:coaster-opening giữ lại từ 89 đến 100 phần trăm năng lượng của đoạn đổ dốc đầu tiên.
- Giản đồ năng lượng. Trên một trục, $\tfrac12 mv^2 = E - U(x)$, nên vật chỉ chuyển động ở nơi có $U(x) \le E$, và vật quay lại tại các điểm quay lui, nơi $U = E$ (@def:turning-point). Tại vị trí cân bằng, $U' = 0$. Cân bằng là bền tại một cực tiểu, $U'' > 0$, và không bền tại một cực đại. Dao động nhỏ quanh một cực tiểu có $\omega = \sqrt{U''(x_0)/m}$ (@eq:small-oscillation). Thời gian được tính từ tích phân $\int \mathrm{d}x/\sqrt{2(E - U)/m}$. Trong parabol của một lò xo, chu kì không phụ thuộc vào biên độ. Trong phần lớn các hố thế khác thì có phụ thuộc, như với con lắc.
- Công suất. $P = \mathrm{d}W/\mathrm{d}t = \mathbf{F}\cdot\mathbf{v}$, đơn vị oát. Một người đi xe đạp hay một ô tô trên đường bằng cần một công suất tăng theo $v^3$ ở tốc độ lớn, do lực cản của không khí. Hiệu suất của một máy là $P_\text{out}/P_\text{in}$, luôn nhỏ hơn 1.
- Hệ vật. Động năng của một hệ là $K_\mathrm{cm} + K_\text{rel}$ (@eq:k-cm-rel). Phương trình của khối tâm, $\Delta(\tfrac12 Mv_\mathrm{cm}^2) = \int \mathbf{F}_\text{ext}\cdot\mathrm{d}\mathbf{R}_\mathrm{cm}$, không phải là một phát biểu về công. Một lực đặt vào một điểm không chuyển động thì không thực hiện công: sàn nhà không cho người nhảy năng lượng nào, cơ bắp mới cho. Năng lượng của một hệ, $K + U + E_\text{int}$, chỉ thay đổi do công của các ngoại lực và do nhiệt.

@fig:summary-energy-flow vẽ các dòng năng lượng này.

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
| nội năng do ma sát | $\Delta E_\text{int}$ | $F_{f,k} s$ | J |
| tần số góc của dao động nhỏ | $\omega$ | $\sqrt{U''(x_0)/m}$ | rad/s |
| công suất | $P$ | $\mathrm{d}W/\mathrm{d}t = \mathbf{F}\cdot\mathbf{v}$ | W |
| động năng của một hệ | $K$ | $\tfrac12 Mv_\mathrm{cm}^2 + K_\text{rel}$ | J |
| năng lượng của một hệ | $E_\text{sys}$ | $K + U + E_\text{int}$ | J |
