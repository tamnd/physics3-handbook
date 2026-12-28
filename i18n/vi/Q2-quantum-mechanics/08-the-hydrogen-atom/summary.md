---
title: Tóm tắt
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/summary.md
source_hash: "da2cf5ac"
translator: agent
reviewed_by: ""
---

- Có thể mô tả một electron và một proton như hai hạt độc lập. Một hạt là cả nguyên tử với khối lượng $M$. Hạt kia có khối lượng rút gọn $\mu$, và vị trí của nó là khoảng cách giữa hai hạt thật (@eq:hyd-split).
- Proton cũng chuyển động. Đám mây của nó có dạng của đám mây electron và nhỏ hơn 1837 lần (@ex:hyd-proton-moves).
- Các hằng số $\hbar$, $\mu$ và $e^2/4\pi\varepsilon_0$ cho một độ dài, $a = \qty{53}{pm}$, và một năng lượng, $E_\mathrm{R} = \qty{13.6}{eV}$ (@eq:hyd-units). Theo các đơn vị này, mọi nguyên tử có một electron đều có cùng một phương trình (@eq:hyd-unitless).
- Với $l \ge 1$, có một quả đồi đứng trước proton. Đáy của cái giếng phía sau đồi nằm ở $-1/l(l + 1)$ (@eq:hyd-bottom). Vậy trạng thái cơ bản phải có $l = 0$.
- Gần proton, $u$ tỉ lệ với $\rho^{\,l + 1}$, còn ở xa thì nó giảm như $e^{-\kappa\rho}$. Tích của hai đầu là một trạng thái chính xác khi $\kappa = 1/(l + 1)$ (@eq:hyd-top).
- Trạng thái cơ bản là $\psi = e^{-r/a}/\sqrt{\pi a^3}$ (@eq:hyd-ground). Nó có một đỉnh nhọn ở proton.
- Electron không rơi vào, vì một đám mây hẹp tốn quá nhiều động năng. Cái giá ấy tăng như $1/b^2$, còn phần lợi nhờ lực hút chỉ tăng như $2/b$ (@eq:hyd-size).
- Mọi trạng thái khác đến từ một chuỗi đặt giữa hai đầu. Mỗi hệ số cho hệ số kế tiếp (@eq:hyd-recursion).
- Nếu chuỗi không dừng, ở xa hàm tăng như $e^{+\kappa\rho}$, và nó không phải là một trạng thái (@fig:hyd-runaway).
- Chuỗi chỉ dừng khi $\kappa = 1/n$. Vậy các mức là $-E_\mathrm{R}/n^2$, như trong lí thuyết của Bohr, và $l$ đi từ 0 đến $n - 1$ (@thm:hyd-levels).
- Số $n - l - 1$ đếm các nút trên đường đi ra, còn $l$ đếm các đường bằng không trên quả cầu. Các số nguyên đến từ các nút, chẳng ai tự tay đưa chúng vào.
- Trên số không, năng lượng nào cũng được phép. Ở đó electron được tự do.
- Mức $n$ có $n^2$ trạng thái, và $2n^2$ nếu kể cả spin (@eq:hyd-squares).
- Các trạng thái có $m_l$ khác nhau chung một năng lượng vì lực hướng về một tâm. Các trạng thái có $l$ khác nhau chung năng lượng vì lực tỉ lệ với $1/r^2$. Lí do thứ hai này cũng làm cho đường elip của hành tinh khép kín (@fig:hyd-ellipses).
- Trong natri, lực hút mạnh hơn ở gần tâm. Khi đó các mức nằm ở $-1/(n - \delta)^2$, và độ hụt lượng tử $\delta$ lớn nhất với $l = 0$ (@eq:hyd-defect).
- Mật độ tại một điểm lớn nhất ở proton. Khả năng trong một lớp vỏ lớn nhất ở $r = a$ (@eq:hyd-shell). Ở trạng thái cơ bản, electron ở bên trong $a$ trong 32 trên 100 phép đo (@eq:hyd-share).
- Kích thước của các trạng thái tăng như $n^2$ (@eq:hyd-mean-r). Với $l = n - 1$, khoảng cách dễ gặp nhất là bán kính Bohr $n^2a$.
- So với các electron khác cùng mức, người ta gặp electron s cả ở xa hơn lẫn ở gần hơn (@fig:hyd-shells).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M$ | khối lượng của cả nguyên tử | @sec:hyd-one-particle |
| $X$ | vị trí của khối tâm | @sec:hyd-one-particle |
| $x$ | hiệu vị trí của hai hạt | @sec:hyd-one-particle |
| $\mu$ | khối lượng rút gọn | @sec:hyd-one-particle |
| $\psi$ | hàm sóng của mũi tên từ proton đến electron | @sec:hyd-one-particle |
| $l$ | số lượng tử quỹ đạo | @sec:hyd-one-particle |
| $u$ | khoảng cách $r$ nhân với phần của hàm sóng phụ thuộc vào nó | @sec:hyd-one-particle |
| $a$ | đơn vị độ dài của nguyên tử hiđrô, $\qty{52.95}{pm}$ | @sec:hyd-one-particle |
| $E_\mathrm{R}$ | đơn vị năng lượng của nguyên tử hiđrô, $\qty{13.598}{eV}$ | @sec:hyd-one-particle |
| $\rho$ | khoảng cách theo đơn vị $a$ | @sec:hyd-one-particle |
| $\varepsilon$ | năng lượng theo đơn vị $E_\mathrm{R}$ | @sec:hyd-one-particle |
| $a_0$ | bán kính Bohr | @sec:hyd-one-particle |
| $\kappa$ | hằng số của cái đuôi, $\sqrt{-\varepsilon}$ | @sec:hyd-ends |
| $N$ | thừa số chuẩn hoá trạng thái cơ bản | @sec:hyd-ends |
| $b$ | kích thước của một đám mây theo đơn vị $a$ | @sec:hyd-ends |
| $E$ | năng lượng của đám mây có kích thước $b$ theo đơn vị $E_\mathrm{R}$; ở chỗ khác là năng lượng của một trạng thái | @sec:hyd-ends |
| $c_k$ | hệ số của $\rho^k$ trong chuỗi | @sec:hyd-series |
| $g$ | chuỗi luỹ thừa giữa hai đầu của $u$ | @sec:hyd-series |
| $k$ | số thứ tự của một số hạng trong chuỗi | @sec:hyd-series |
| $n$ | số lượng tử chính | @sec:hyd-series |
| $E_n$ | mức của hiđrô có số $n$ | @sec:hyd-series |
| $m_l$ | số lượng tử từ | @sec:hyd-counting |
| $\beta$ | độ mạnh của lực hút thêm ở gần tâm | @sec:hyd-counting |
| $\delta$ | độ hụt lượng tử | @sec:hyd-counting |
| $P$ | xác suất gặp electron ở trong một quả cầu | @sec:hyd-radial |
| $R$ | phần của hàm sóng phụ thuộc vào khoảng cách | @sec:hyd-radial |
