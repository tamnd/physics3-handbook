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
- Năng lượng của lò xo gần như là một hiệu hai bình phương. Tách nó ra, bạn được hai toán tử bậc thang $\hat{a}$ và $\hat{a}^\dagger$ (@eq:qho-ladder). Thứ tự của chúng có ý nghĩa: $\hat{a}\,\hat{a}^\dagger - \hat{a}^\dagger\,\hat{a} = 1$ (@eq:qho-order).
- $\hat{a}^\dagger$ đưa lên một bậc với thừa số $\sqrt{n + 1}$, còn $\hat{a}$ đưa xuống một bậc với thừa số $\sqrt n$ (@eq:qho-roots). Từ $\hat{a}\,\psi_0 = 0$ suy ra trạng thái thấp nhất, rồi mọi trạng thái khác (@eq:qho-all).
- Ở trạng thái $n$, hai độ tản mạn là $\Delta x = \sqrt{n + \frac12}\,x_0$ và $\Delta p = \sqrt{n + \frac12}\,\hbar/x_0$. Tích của chúng là $(n + \frac12)\hbar$ (@eq:qho-product). Chuyển động và lò xo mỗi bên giữ một nửa năng lượng (@eq:qho-half).
- $x$ chỉ nối các trạng thái kề nhau, nên ánh sáng đưa phân tử đi một bậc (@eq:qho-rule). Từ trạng thái này sang trạng thái kế tiếp, diện tích trong mặt phẳng vị trí và động lượng tăng thêm $h$ (@fig:qho-phase).
- Trạng thái thấp nhất, bị dời sang bên rồi được thả ra, dao động như một quả bóng và giữ nguyên hình dạng (@eq:qho-coherent). Trạng thái kết hợp này là một tổng của các mức, có trọng số theo phân bố Poisson với trung bình $d^2/(2x_0^2)$ (@eq:qho-poisson, @eq:qho-mean-n). Các bó sóng có bề rộng khác thì phập phồng (@eq:qho-breathing).
- Ở phân tử thật, mỗi bậc thấp hơn bậc trước $2\chi\,\hbar\omega$ (@eq:qho-shrink). Với cacbon monoxit, $\chi = 0{,}0061$, và chiếc thang hết sau khoảng 80 bậc.
- Những bậc thấp nhất báo trước độ sâu của giếng, $D = \hbar\omega/(4\chi)$ (@eq:qho-depth). Với cacbon monoxit, công thức này cho $\qty{11.0}{eV}$, còn giá trị đo được là $\qty{11.2}{eV}$.
- Một đồng vị nặng hơn có cùng cái giếng. $\hbar\omega$ giảm theo thừa số $\rho$ và phần hiệu chỉnh giảm theo $\rho^2$. Với $\mathrm{^{13}CO}$, điều này cho $\qty{2096.04}{cm^{-1}}$, còn giá trị đo được là 2096,07.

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
| $\hat{a}$, $\hat{a}^\dagger$ | hai toán tử bậc thang, xuống một bậc và lên một bậc | @sec:qho-ladder |
| $\hat{H}$ | toán tử năng lượng | @sec:qho-ladder |
| $\hat{p}$ | toán tử động lượng | @sec:qho-means |
| $\Delta p$ | độ tản mạn của động lượng | @sec:qho-means |
| $d$ | khoảng cách mà một trạng thái bị dời đi | @sec:qho-coherent |
| $\alpha$ | con số gắn với một trạng thái kết hợp | @sec:qho-coherent |
| $c_n$ | biên độ của trạng thái $n$ trong một tổng | @sec:qho-coherent |
| $\bar{n}$ | số bậc trung bình | @sec:qho-coherent |
| $\chi$ | độ phi điều hoà của một phân tử | @sec:qho-molecules |
| $D$ | độ sâu cái giếng của một phân tử | @sec:qho-molecules |
| $b$ | hằng số trong số mũ của giếng Morse | @sec:qho-molecules |
| $\rho$ | thừa số của tần số đối với một đồng vị nặng hơn | @sec:qho-molecules |
