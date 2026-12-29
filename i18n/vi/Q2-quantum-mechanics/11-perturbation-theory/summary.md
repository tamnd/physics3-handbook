---
title: Tóm tắt
source: content/Q2-quantum-mechanics/11-perturbation-theory/summary.md
source_hash: "77694491"
translator: agent
reviewed_by: ""
---

- Tách toán tử năng lượng thành một phần giải được và một số hạng nhỏ, $\hat{H} = \hat{H}_0 + \hat{H}'$ (@eq:ptb-split). Nhỏ nghĩa là nhỏ so với khoảng cách đến các mức khác.
- Nhân số hạng nhỏ với $\eta$ và xếp theo các luỹ thừa của $\eta$. Mỗi bậc suy ra từ các bậc trước nó (@fig:ptb-orders).
- Bậc một: độ dịch của một mức là giá trị trung bình của số hạng nhỏ ở trạng thái cũ (@thm:ptb-first).
- Một cái gờ trong hộp làm một mức dời đi nhiều nhất nếu electron hay có mặt ở vị trí của cái gờ (@fig:ptb-bump).
- Trạng thái nhận vào một chút của các hàng xóm. Một hàng xóm vào nhiều nếu nó ở gần và được nối tốt (@eq:ptb-state).
- Bậc hai: độ dịch là một tổng trên các trạng thái khác, mỗi số hạng là một bình phương chia cho một khoảng cách (@eq:ptb-second). Hai mức có nối với nhau thì đẩy nhau ra xa.
- Ở bậc hai, mức thấp nhất luôn đi xuống (@thm:ptb-ground).
- Một điện trường kéo trạng thái cơ bản của hiđrô thành một lưỡng cực nhỏ. Độ dịch là $-\frac12\alpha_\mathrm{pol}\mathcal{E}^2$ (@eq:ptb-polarizability).
- Tổng của các bậc thường phân kì. Hãy dừng ở nơi các số hạng nhỏ nhất. Sự chui hầm không hiện ra ở bậc nào cả.
- Nếu các trạng thái chung một mức, hãy giải chính xác bảng số của số hạng nhỏ cho các trạng thái ấy. Giá trị riêng của bảng là các độ dịch, và vectơ riêng là các trạng thái đúng (@eq:ptb-table).
- Một đại lượng giao hoán với cả hai phần của năng lượng tìm ra các trạng thái đúng mà không cần bảng số (@eq:ptb-symmetry).
- Trong điện trường, mức $n = 2$ của hiđrô tách ra $\pm3ea_0\mathcal{E}$, tỉ lệ với trường (@eq:ptb-stark). Hai trong bốn đám mây bị lệch.
- Cấu trúc tinh tế của hiđrô có hai nguồn cùng cỡ. Electron thì nhanh, và spin của nó cảm thấy từ trường của proton chạy quanh nó.
- Với tốc độ và spin, các mức chỉ phụ thuộc vào $n$ và $j$ (@eq:ptb-fine). Mức $n = 2$ tách ra $\qty{45.3}{\micro eV}$, tức là $\qty{10.95}{GHz}$.
- Trong từ trường yếu, một mức tách thành $2j + 1$ phần với thừa số $g_j$ của riêng nó. Trong từ trường mạnh, quỹ đạo và spin đi theo đường riêng. Với 2p, sự thay đổi xảy ra ở khoảng $\qty{0.5}{T}$.
- Các vạch Balmer sau khi hiệu chỉnh khớp với các vạch đo được đến $\qty{0.01}{GHz}$. Các vạch từ 2s giữ lại phần dư $\qty{1.04}{GHz}$, đó là độ dịch Lamb.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{H}_0$ | toán tử năng lượng của bài toán đã giải | @sec:ptb-small |
| $\hat{H}'$ | số hạng nhỏ | @sec:ptb-small |
| $\eta$ | cái núm bật số hạng nhỏ lên | @sec:ptb-first |
| $E_n^{(0)}$, $E_n^{(1)}$, $E_n^{(2)}$ | mức khi không có số hạng nhỏ, độ dịch bậc một và bậc hai của nó | @sec:ptb-first |
| $\lvert n^{(1)}\rangle$ | thay đổi của trạng thái ở bậc một | @sec:ptb-first |
| $D$ | khoảng cách của hai mức | @sec:ptb-second |
| $W$ | con số nối hai trạng thái | @sec:ptb-second |
| $\mathcal{E}$ | độ mạnh của điện trường | @sec:ptb-second |
| $\alpha_\mathrm{pol}$ | độ phân cực hoá | @sec:ptb-second |
| $b$ | độ mạnh của số hạng có $x^4$ | @sec:ptb-test |
| $H'_{jk}$ | số trong bảng số của số hạng nhỏ | @sec:ptb-degenerate |
| $\hat{\mathbf{J}}$ | mômen động lượng toàn phần, gồm quỹ đạo và spin | @sec:ptb-fine |
| $j$, $m_j$ | các số của mômen động lượng toàn phần | @sec:ptb-fine |
| $\xi$ | độ mạnh của tương tác spin-quỹ đạo | @sec:ptb-zeeman |
| $g_j$ | thừa số g của một mức | @sec:ptb-zeeman |
