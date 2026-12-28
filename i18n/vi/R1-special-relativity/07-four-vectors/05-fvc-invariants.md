---
title: Các bất biến của hai hạt
source: content/R1-special-relativity/07-four-vectors/05-fvc-invariants.md
source_hash: "1d2b8ad7"
translator: agent
reviewed_by: ""
---

Tích vô hướng của hai vectơ bốn chiều như nhau trong mọi hệ quy chiếu (@der:fvc-invariant). Với hai hạt, điều này cho những con số mà mọi hệ quy chiếu đều đồng ý. Mỗi số có một ý nghĩa rõ ràng trong một hệ quy chiếu, nên ta có thể tính nó trong bất kì hệ quy chiếu nào thuận tiện.

## Tốc độ tương đối

Xét hai hạt có vận tốc bốn chiều $U_1$ và $U_2$. Trong hệ quy chiếu mà hạt thứ nhất đứng yên, $U_1 = (c, 0, 0, 0)$, còn hạt thứ hai chuyển động với một tốc độ $u_\mathrm{rel}$ nào đó, nên $U_2 = \gamma_\mathrm{rel}\,(c, \mathbf{u}_\mathrm{rel})$. Tích vô hướng của chúng trong hệ quy chiếu đó là $c \times \gamma_\mathrm{rel} c$. Nó có cùng giá trị trong mọi hệ quy chiếu, nên

$$
\gamma_\mathrm{rel} = \frac{U_1 \cdot U_2}{c^2} .
$$ {#eq:fvc-relative}

Tốc độ của hạt này do hạt kia thấy suy ra từ các vận tốc bốn chiều trong bất kì hệ quy chiếu nào, không cần phép chuyển hệ.

::: example ex:fvc-head-on (Hai proton bay ngược chiều)
*Bài toán.* Hai proton bay về phía nhau, mỗi hạt với tốc độ $0{,}6c$ trong hệ quy chiếu phòng thí nghiệm. Trong hệ quy chiếu của hạt này, hạt kia chuyển động nhanh bao nhiêu?

*Lời giải.* Với $\gamma = 1{,}25$, các vận tốc bốn chiều là $U_1 = 1{,}25\,(c, 0{,}6c, 0, 0)$ và $U_2 = 1{,}25\,(c, -0{,}6c, 0, 0)$. Tích vô hướng của chúng là $1{,}25^2\,(1 + 0{,}36)\,c^2 = 2{,}125\,c^2$. Vậy $\gamma_\mathrm{rel} = 2{,}125$, và

$$
\beta_\mathrm{rel} = \sqrt{1 - \frac{1}{2.125^2}} = \sqrt{0.77855} = 0.88235 .
$$

*Kiểm tra.* Quy tắc của @eq:lrt-add-across cho $(0{,}6 + 0{,}6)/(1 + 0{,}36) = 1{,}2/1{,}36 = 0{,}88235$, cùng kết quả.
:::

## Năng lượng mà một hạt thấy

Đặt một động lượng bốn chiều vào chỗ của vận tốc bốn chiều thứ hai. Trong hệ quy chiếu mà hạt thứ nhất đứng yên, $U_1 \cdot P_2 = c \times E_2^*/c$, trong đó $E_2^*$ là năng lượng của hạt thứ hai trong hệ quy chiếu đó. Vậy

$$
E_2^* = U_1 \cdot P_2 = \frac{P_1 \cdot P_2}{m_1} .
$$ {#eq:fvc-energy-seen}

Hai proton của @ex:fvc-head-on mỗi hạt có năng lượng \qty{1172.84}{MeV} trong phòng thí nghiệm. Trong hệ quy chiếu của một hạt, hạt kia có $E^* = \gamma_\mathrm{rel}\,mc^2 = 2{,}125 \times 938{,}272 = \qty{1993.83}{MeV}$. Mọi hệ quy chiếu đều đồng ý về con số này, dù mỗi proton có một năng lượng khác nhau trong mỗi hệ quy chiếu.

## Chuẩn của một tổng

Tổng của hai động lượng bốn chiều là một vectơ bốn chiều, nên chuẩn của nó cũng là một bất biến. Khai triển nó theo các quy tắc của tích vô hướng, và dùng @eq:fvc-p-norm cho mỗi hạt:

$$
(P_1 + P_2) \cdot (P_1 + P_2) = m_1^2 c^2 + m_2^2 c^2 + 2\,P_1 \cdot P_2 .
$$ {#eq:fvc-pair-norm}

Cho hai hạt là sản phẩm của một phân rã. Theo sự bảo toàn động lượng bốn chiều, tổng của chúng là động lượng bốn chiều của hạt mẹ, có chuẩn $M^2 c^2$. Viết $P_1 \cdot P_2 = E_1 E_2/c^2 - p_1 p_2 \cos\theta$, với $\theta$ là góc giữa hai động lượng, rồi nhân với $c^2$:

$$
(Mc^2)^2 = (m_1 c^2)^2 + (m_2 c^2)^2 + 2\left( E_1 E_2 - p_1 p_2 c^2 \cos\theta \right) .
$$ {#eq:fvc-pair-mass}

Vế phải chỉ chứa những đại lượng đo được trên các sản phẩm. Vế trái là khối lượng của một hạt mẹ có thể không để lại vết nào. Trong hình (b) của @fig:fvc-decay, các pion có $E_1 = 465{,}486$ và $E_2 = 156{,}528$ MeV, các động lượng 444,069 và $70{,}861$ MeV/$c$, theo hai chiều ngược nhau. Vậy $\cos\theta = -1$, và

$$
(Mc^2)^2 = 2 \times 139.570^2 + 2\,(72861.6 + 31467.2) = 38959.6 + 208657.6 = 247617.2 ,
$$

suy ra $Mc^2 = \qty{497.61}{MeV}$, đó là kaon. Chương 9 dùng quy tắc này để tìm các hạt mới từ vết của các hạt con.

::: check chk:fvc-invariants
1. Hai electron chuyển động với tốc độ $0{,}8c$ trong phòng thí nghiệm, cùng một hướng. Tìm $U_1 \cdot U_2$ và tốc độ tương đối của chúng.
2. Một pion đứng yên bị một proton có năng lượng \qty{1172.84}{MeV} đập vào. Tìm $P_\pi \cdot P_\mathrm{p}$, với các năng lượng tính bằng MeV.
3. Hai photon bay cùng một hướng. Chuẩn của tổng các động lượng bốn chiều của chúng bằng bao nhiêu?
:::
