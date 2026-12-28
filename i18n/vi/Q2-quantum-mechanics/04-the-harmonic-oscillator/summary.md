---
title: Tóm tắt
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/summary.md
source_hash: "1c4a1dd1"
translator: agent
reviewed_by: ""
---

- Cực tiểu là một lò xo. Ở gần một cực tiểu, mọi thế năng trơn đều có dạng $\frac12kx^2$ với $k = U''$ tại cực tiểu (@eq:qho-stiffness). Với cacbon monoxit, điều này đúng đến 10 % trong phạm vi $\qty{4}{pm}$ quanh độ dài liên kết.
- Hai nguyên tử dao động như một vật có khối lượng rút gọn $\mu$ trên cùng một lò xo (@fig:qho-two-atoms). Liên kết của cacbon monoxit có $k = \qty{1902}{N/m}$. Một đồng vị nặng hơn có cùng lò xo và dao động chậm hơn, theo $1/\sqrt\mu$.
- Mỗi lò xo có một độ dài và một năng lượng riêng: $x_0 = \sqrt{\hbar/(m\omega)}$ (@eq:qho-length) và $\hbar\omega$. Theo các đơn vị này, mọi lò xo có cùng một phương trình, $\psi'' = (\xi^2 - 2\varepsilon)\,\psi$ (@eq:qho-unitless).
- Trạng thái thấp nhất là một hàm Gauss, $\psi_0 \propto e^{-x^2/(2x_0^2)}$, có năng lượng $\frac12\hbar\omega$ và độ tản mạn $x_0/\sqrt2$ (@eq:qho-ground, @eq:qho-psi0).
- Không trạng thái nào có năng lượng nhỏ hơn. Sóng hẹp thì chuyển động tốn năng lượng, sóng rộng thì lò xo tốn năng lượng, và $\frac12\hbar\omega$ là sự thoả hiệp rẻ nhất (@eq:qho-floor). Năng lượng điểm không lộ ra ở hiđrô nặng: muốn phá vỡ liên kết của nó cần thêm $\qty{0.078}{eV}$ (@fig:qho-bonds).
- Với $\psi = g(\xi)\,e^{-\xi^2/2}$, một chuỗi luỹ thừa cho ta $g$. Mỗi hệ số suy ra từ hệ số đứng trước nó hai chỗ (@eq:qho-recursion).
- Chuỗi vô hạn thì tăng như $e^{\xi^2}$ và đặt hạt ở vô cực. Chuỗi chỉ kết thúc khi $\varepsilon = n + \frac12$.
- Các mức là $E_n = (n + \frac12)\hbar\omega$ với $n = 0, 1, 2, \dots$ (@eq:qho-levels). Với cacbon monoxit, mỗi bậc là $\qty{0.269}{eV}$, còn bậc thứ nhất đo được là $\qty{0.266}{eV}$.
- Các bậc bằng nhau vì khoảng trống và động lượng đều tăng theo $\sqrt E$. Trong hộp, các bậc cao dần, còn trong một giếng mở rộng nhanh hơn parabol thì chúng thấp dần (@fig:qho-why-equal).
- Trạng thái $n$ có $n$ nút, và đa thức của nó là đa thức Hermite $H_n$ (@tbl:qho-hermite, @eq:qho-states). Các trạng thái chẵn, lẻ xen kẽ nhau.
- Một quả bóng có năng lượng $E_n$ quay lại tại $\sqrt{2n + 1}\,x_0$ (@eq:qho-turning). Sóng thì đi xa hơn. Xác suất tìm thấy hạt ở ngoài là 0,157 với $n = 0$ và 0,048 với $n = 20$.
- Khi $n$ lớn, mật độ lên xuống quanh mật độ của một quả bóng, $1/(\pi\sqrt{A^2 - x^2})$ (@eq:qho-classical, @fig:qho-high).
- Một trạng thái riêng lẻ thì không dao động. Tổng của các trạng thái thì có. Sau một chu kì của quả bóng, mọi mật độ trên lò xo đều trở lại (@eq:qho-return), và sau nửa chu kì nó là ảnh gương của chính mình.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r$, $r_\mathrm{e}$ | khoảng cách của hai nguyên tử, và độ dài liên kết | @sec:qho-everywhere |
| $x$ | khoảng cách tính từ cực tiểu | @sec:qho-everywhere |
| $k$ | độ cứng của lò xo | @sec:qho-everywhere |
| $\mu$ | khối lượng rút gọn | @sec:qho-everywhere |
| $\omega$ | tần số góc của lò xo | @sec:qho-everywhere |
| $x_0$ | độ dài riêng của dao động tử | @sec:qho-equation |
| $\xi$ | khoảng cách theo đơn vị $x_0$ | @sec:qho-equation |
| $\varepsilon$ | năng lượng theo đơn vị $\hbar\omega$ | @sec:qho-equation |
| $s$ | độ tản mạn của vị trí ở một trạng thái bất kì | @sec:qho-equation |
| $\Delta x$ | độ tản mạn của vị trí ở trạng thái thấp nhất | @sec:qho-equation |
| $g$ | phần đa thức của hàm sóng | @sec:qho-series |
| $a_j$ | hệ số của $\xi^j$ trong $g$ | @sec:qho-series |
| $n$ | số thứ tự của trạng thái, đếm từ 0 | @sec:qho-series |
| $E_n$ | các mức của dao động tử | @sec:qho-series |
| $H_n$ | đa thức Hermite | @sec:qho-series |
| $\psi_n$ | các trạng thái của dao động tử | @sec:qho-states |
| $A$, $A_n$ | khoảng cách quay lui của quả bóng | @sec:qho-states |
| $P_\mathrm{out}$ | xác suất tìm thấy hạt ở ngoài hai điểm quay lui | @sec:qho-states |
| $T$ | chu kì của dao động | @sec:qho-states |
