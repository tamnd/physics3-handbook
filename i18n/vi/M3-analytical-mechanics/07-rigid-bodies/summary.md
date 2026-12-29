---
title: Tóm tắt
source: content/M3-analytical-mechanics/07-rigid-bodies/summary.md
source_hash: "8890b84d"
translator: agent:m1ch12
reviewed_by: ""
---

- Vật rắn có sáu bậc tự do. Các điểm của nó nằm tại $\mathbf{r} = \mathbf{r}_C + \mathsf{R}\,\mathbf{s}$, với tọa độ gắn với vật $\mathbf{s}$ cố định và ma trận quay $\mathsf{R}$ thỏa $\mathsf{R}^\mathsf{T}\mathsf{R} = \mathsf{1}$ và $\det\mathsf{R} = 1$.
- Ma trận $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T}$ phản đối xứng, nên ba phần tử của nó tạo thành một vectơ $\boldsymbol\omega$. Mọi điểm chuyển động với $\mathbf{v} = \mathbf{v}_C + \boldsymbol\omega\times(\mathbf{r} - \mathbf{r}_C)$, và $\boldsymbol\omega$ như nhau với mọi cách chọn $C$.
- Các vận tốc góc cộng được, $\boldsymbol\omega = \boldsymbol\Omega + \boldsymbol\omega_\mathrm{rel}$, còn các phép quay hữu hạn không giao hoán. Bánh xe bán kính \qty{0.30}{m} chạy \qty{15}{m/s} trong khúc cua bán kính \qty{50}{m} có $\boldsymbol\omega = (0; 50; 0{,}30)\,\unit{rad/s}$. Đường đứng yên của nó cắt trục của khúc cua ở độ cao của moay ơ.
- Định lí Chasles: tại mỗi thời điểm, vật quay quanh một đường thẳng và trượt dọc theo nó, với bước vít $p = \boldsymbol\omega\cdot\mathbf{v}_C/\omega^2$. Đường thẳng ấy nằm tại $\boldsymbol\omega\times\mathbf{v}_C/\omega^2$ tính từ $C$.
- Quanh một điểm cố định, động năng là $K = \tfrac12\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega$, với $I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j)$. Mômen động lượng là $\mathbf{L} = \partial K/\partial\boldsymbol\omega = \mathsf{I}\boldsymbol\omega$, và $K = \tfrac12\boldsymbol\omega\cdot\mathbf{L}$.
- Trong hệ trục gắn với vật, $\mathsf{I}$ không đổi, còn trong hệ trục của phòng nó là $\mathsf{R}\,\mathsf{I}_\mathrm{b}\mathsf{R}^\mathsf{T}$. Một đĩa máy mài \qty{0.10}{kg}, bán kính \qty{62.5}{mm}, quay 11 000 vòng mỗi phút và lắp lệch $1{,}0^\circ$. $\mathbf{L}$ của nó lệch khỏi trục $0{,}50^\circ$, và nó cần một mômen lực quay vòng \qty{2.26}{N m}.
- Trong hệ trục chính, $K = \tfrac12\sum I_i\omega_i^2$ và $L_i = I_i\omega_i$. Vật tự do chỉ quay đều được quanh một trục chính.
- Mỗi mômen chính không lớn hơn tổng hai mômen kia, vì $I_1 + I_2 - I_3 = 2\sum m\,x_3^2$. Chiếc điện thoại có $I_1 + I_2 = \qty{3.852e-4}{kg m^2}$, so với $I_3 = \qty{3.835e-4}{kg m^2}$.
- Pháp tuyến của một mặt phẳng gương là một trục chính. Một trục quay đối xứng với góc $120^\circ$ hoặc nhỏ hơn là trục chính, và hai mômen vuông góc với nó bằng nhau. Hình lập phương có mômen $Ma^2/6$ quanh mọi đường thẳng qua tâm.
- Quanh một điểm $O$ với khối tâm tại $\mathbf{d}$, $I^O_{ij} = I^\mathrm{cm}_{ij} + M(d^2\delta_{ij} - d_id_j)$. Quanh một góc của mặt máy, chiếc điện thoại có các mômen $1{,}125 \times 10^{-4}$, $1{,}423 \times 10^{-3}$ và \qty{1.534e-3}{kg m^2}, mômen nhỏ nhất quanh trục lệch $21{,}8^\circ$ so với cạnh dài.
- Trong chuyển động tổng quát, $K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12\boldsymbol\omega\cdot\mathsf{I}_\mathrm{cm}\boldsymbol\omega$. Với $L$ cho trước, $K = \sum L_i^2/2I_i$ nằm giữa $L^2/2I_3$ và $L^2/2I_1$, và $\omega_i = \partial K/\partial L_i$.
- Cuốn sách tung với $L = \qty{0.020}{kg m^2/s}$ có \qty{0.101}{J} với \qty{10.1}{rad/s} quanh gáy và \qty{0.035}{J} với \qty{3.5}{rad/s} xuyên qua các trang.
- Trong vật tự do, đầu mút của $\mathbf{L}$ chạy theo giao tuyến của mặt cầu bán kính $L$ với elipxoit năng lượng. Các đường đi là những vòng quanh trục 1 và trục 3, được tách bởi hai đường cong cắt nhau tại trục 2 khi $L^2 = 2KI_2$.
- Poinsot: elipxoit quán tính $\boldsymbol\omega\cdot\mathsf{I}\boldsymbol\omega = 2K$ lăn không trượt trên một mặt phẳng cố định vuông góc với $\mathbf{L}$, cách tâm một khoảng $2K/L$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{R}$ | ma trận quay từ hệ trục gắn với vật sang hệ trục của phòng | @sec:rgd-angular-velocity |
| $\mathbf{s}$ | tọa độ cố định của một điểm của vật trong hệ trục gắn với vật | @sec:rgd-angular-velocity |
| $\mathsf{W}$ | ma trận phản đối xứng $\dot{\mathsf{R}}\mathsf{R}^\mathsf{T}$ | @sec:rgd-angular-velocity |
| $\boldsymbol\omega_\mathrm{rel}$ | vận tốc góc của vật đối với một hệ quay | @sec:rgd-angular-velocity |
| $p$ | bước của trục vít | @sec:rgd-angular-velocity |
| $\mathsf{I}$ | tenxơ quán tính | @sec:rgd-inertia-tensor |
| $I_{ij}$ | phần tử của $\mathsf{I}$ ở hàng $i$ và cột $j$ | @sec:rgd-inertia-tensor |
| $\mathsf{I}_\mathrm{b}$ | tenxơ quán tính trong hệ trục gắn với vật | @sec:rgd-inertia-tensor |
| $I_1$, $I_2$, $I_3$ | các mômen quán tính chính, $I_1 \le I_2 \le I_3$ | @sec:rgd-principal-axes |
| $\mathbf{d}$ | vị trí của khối tâm nhìn từ điểm $O$ | @sec:rgd-principal-axes |
| $I^O_{ij}$ | các phần tử của tenxơ quán tính quanh điểm $O$ | @sec:rgd-principal-axes |
