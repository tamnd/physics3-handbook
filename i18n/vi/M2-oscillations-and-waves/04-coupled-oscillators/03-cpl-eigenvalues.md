---
title: Bài toán trị riêng
source: content/M2-oscillations-and-waves/04-coupled-oscillators/03-cpl-eigenvalues.md
source_hash: "85a6535e"
translator: agent:e1ch02
reviewed_by: ""
---

Hãy chồng thêm một vật nữa lên một trong hai vật, và chiếc gương ở @sec:cpl-normal-modes không còn giúp được gì, vì hai bên giờ đã khác nhau. Khi hai khối lượng hoặc hai lò xo ngoài khác nhau, không còn tính đối xứng nào cho ta các mode, và chúng không còn là $x_1 = \pm x_2$. Trong mục này, ta tìm các mode của hai dao động tử liên kết bất kì bằng một phương pháp. Phương pháp đó cũng dùng được cho ba, mười hay một nghìn vật, và Chương 5 dùng nó cho một chuỗi.

## Các phương trình dưới dạng ma trận

Cho vật 1 có khối lượng $m_1$ và lò xo ngoài $k_1$, vật 2 có khối lượng $m_2$ và lò xo ngoài $k_2$. Lò xo liên kết $k_\mathrm{c}$ nối hai vật. Các lực vẫn như ở @sec:cpl-equations, và định luật 2 Newton cho
$$ m_1\ddot x_1 = -(k_1 + k_\mathrm{c})\,x_1 + k_\mathrm{c}x_2, \qquad m_2\ddot x_2 = k_\mathrm{c}x_1 - (k_2 + k_\mathrm{c})\,x_2. $$
Xếp các độ dịch chuyển thành một cột $\mathbf{x} = (x_1, x_2)$. Khi đó hai phương trình trở thành một phương trình ma trận:
$$ \mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}, \qquad \mathsf{M} = \begin{pmatrix} m_1 & 0 \\ 0 & m_2 \end{pmatrix}, \qquad \mathsf{K} = \begin{pmatrix} k_1 + k_\mathrm{c} & -k_\mathrm{c} \\ -k_\mathrm{c} & k_2 + k_\mathrm{c} \end{pmatrix}. $$ {#eq:cpl-matrix}

::: definition def:cpl-stiffness-matrix (Ma trận độ cứng và ma trận khối lượng)
Với một hệ các vật liên kết có các độ dịch chuyển $\mathbf{x}$, **ma trận độ cứng** $\mathsf{K}$ cho lực của các lò xo, $\mathbf{F} = -\mathsf{K}\mathbf{x}$. Phần tử $\mathsf{K}_{ij}$ của nó là lực lên vật $i$, đổi dấu, khi vật $j$ dời đi một đơn vị độ dài và các vật khác đứng yên ở vị trí cân bằng. [Ma trận khối lượng]{.idx key="ma trận khối lượng"} $\mathsf{M}$ có các khối lượng trên đường chéo. Phương trình chuyển động là $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$.
:::

Các chữ $\mathsf{K}$ và $\mathsf{M}$ được viết bằng kiểu chữ không chân, như các ma trận trong Math 3.0 A1 Đại số tuyến tính. Các chữ nghiêng $K$ và $M$ giữ nghĩa của chúng trong M1: một động năng và một khối lượng.

Khi vật 2 dời sang phải một đơn vị độ dài, lò xo liên kết giãn ra đúng khoảng đó, và nó kéo vật 1 sang phải với lực $k_\mathrm{c}$. Vậy $\mathsf{K}_{12} = -k_\mathrm{c}$. Khi vật 1 dời sang phải một đơn vị độ dài, chính lò xo đó bị nén đúng khoảng ấy, và nó đẩy vật 2 sang phải với lực có cùng độ lớn. Vậy cũng có $\mathsf{K}_{21} = -k_\mathrm{c}$. Một lò xo tác dụng lên hai đầu của nó những lực có cùng độ lớn. Vậy $\mathsf{K}_{12} = \mathsf{K}_{21}$, và ma trận độ cứng là ma trận đối xứng. Đây không phải là tính chất riêng của các lò xo này. Nó đúng mỗi khi các lực suy ra được từ một thế năng, như M3 Cơ học giải tích chỉ ra.

::: check chk:cpl-matrix
Viết $\mathsf{K}$ và $\mathsf{M}$ cho hai vật \qty{0.20}{kg} và \qty{0.30}{kg}, với các lò xo ngoài \qty{10}{N/m} và \qty{20}{N/m} và một lò xo liên kết \qty{5}{N/m}.
:::

## Điều kiện để có một mode

Trong một mode, cả hai vật dao động với cùng một tần số góc và cùng một pha ban đầu, sai khác nhau tối đa một dấu. Vậy ta thử
$$ \mathbf{x}(t) = \mathbf{a}\cos(\omega t - \varphi), $$
trong đó cột $\mathbf{a} = (a_1, a_2)$ cho dạng của mode: tỉ số của hai biên độ và dấu của chúng. Khi đó $\ddot{\mathbf{x}} = -\omega^2\mathbf{x}$, và @eq:cpl-matrix trở thành $-\omega^2\mathsf{M}\mathbf{a}\cos(\omega t - \varphi) = -\mathsf{K}\mathbf{a}\cos(\omega t - \varphi)$ tại mọi thời điểm, nên
$$ (\mathsf{K} - \omega^2\mathsf{M})\,\mathbf{a} = \mathbf{0}. $$ {#eq:cpl-eigen}

Đây là một cặp phương trình tuyến tính cho $a_1$ và $a_2$, không có số hạng ở vế phải. Nghiệm $\mathbf{a} = \mathbf{0}$ luôn thỏa mãn, nhưng khi đó không có chuyển động nào. Một hệ phương trình tuyến tính với một ma trận vuông có nghiệm khác không chỉ khi [định thức]{.idx} của ma trận bằng không (Math 3.0 A1 Đại số tuyến tính). Vậy các tần số chuẩn là các nghiệm của
$$ \det(\mathsf{K} - \omega^2\mathsf{M}) = 0. $$ {#eq:cpl-det}
Với hai vật, @eq:cpl-det là một phương trình bậc hai theo $\omega^2$, có hai nghiệm $\omega_1^2$ và $\omega_2^2$. Với mỗi nghiệm, @eq:cpl-eigen cho tỉ số $a_2/a_1$, tức là dạng của mode đó. Khi mọi khối lượng bằng nhau, $\mathsf{M} = m\mathsf{I}$, và @eq:cpl-eigen trở thành $\mathsf{K}\mathbf{a} = m\omega^2\mathbf{a}$. Khi đó các dạng mode là các [vectơ riêng]{.idx} của $\mathsf{K}$, và các giá trị $m\omega^2$ là các [trị riêng]{.idx} của nó.

::: derivation der:cpl-eigen (Các mode của hệ đối xứng là các vectơ riêng)
Với hai vật giống nhau và hai lò xo ngoài giống nhau, $\mathsf{M} = m\mathsf{I}$, và
$$ \det(\mathsf{K} - m\omega^2\mathsf{I}) = (k + k_\mathrm{c} - m\omega^2)^2 - k_\mathrm{c}^2 = 0 , $$
nên $k + k_\mathrm{c} - m\omega^2 = \pm k_\mathrm{c}$, và hai trị riêng của $\mathsf{K}$ là
$$ m\omega_1^2 = k, \qquad m\omega_2^2 = k + 2k_\mathrm{c}. $$
Với $m\omega_1^2 = k$, hàng thứ nhất của @eq:cpl-eigen là $k_\mathrm{c}a_1 - k_\mathrm{c}a_2 = 0$, nên $\mathbf{a} = (1, 1)$. Với $m\omega_2^2 = k + 2k_\mathrm{c}$, hàng đó là $-k_\mathrm{c}a_1 - k_\mathrm{c}a_2 = 0$, nên $\mathbf{a} = (1, -1)$. Đây là hai mode của @sec:cpl-normal-modes, với $\omega_1^2 = k/m$ và $\omega_2^2 = (k + 2k_\mathrm{c})/m$.
:::

::: lean der:cpl-eigen
Lean kiểm tra phép suy ra này với mọi $k$ và $k_\mathrm{c}$ thực, với $\lambda = m\omega^2$ và ma trận độ cứng $\mathsf{K}$ của hệ đối xứng. Nó chỉ ra rằng $\det(\mathsf{K} - \lambda\mathsf{I}) = (k + k_\mathrm{c} - \lambda)^2 - k_\mathrm{c}^2$, và định thức này bằng không khi và chỉ khi $\lambda = k$ hoặc $\lambda = k + 2k_\mathrm{c}$. Nó chỉ ra rằng $(1, 1)$ và $(1, -1)$ là các vectơ riêng ứng với các trị riêng này. Với $k_\mathrm{c} \ne 0$, nó cũng chỉ ra rằng mỗi vectơ riêng ứng với $k$ có $a_2 = a_1$ và mỗi vectơ riêng ứng với $k + 2k_\mathrm{c}$ có $a_2 = -a_1$. Lean cũng kiểm tra @der:cpl-orthogonal, với số vật bất kì và mọi $\mathsf{K}$ và $\mathsf{M}$ đối xứng. Nó chỉ ra $(\omega_1^2 - \omega_2^2)\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$, và $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$ khi $\omega_1^2 \ne \omega_2^2$.
:::

@fig:cpl-determinant vẽ định thức theo $\omega^2$ cho các vật của @ex:cpl-modes. Nó là một parabol cắt trục hoành tại hai tần số chuẩn. Một liên kết mạnh hơn đẩy nghiệm thứ hai ra xa hơn và giữ nguyên nghiệm thứ nhất.

::: figure fig:cpl-determinant {fig=m2-04-determinant width=1}
Định thức $D = \det(\mathsf{K} - \omega^2\mathsf{M})$ theo $\omega^2$ cho hai vật \qty{0.5}{kg} với các lò xo ngoài \qty{50}{N/m}. Lò xo liên kết có $k_\mathrm{c} = \qty{5}{N/m}$, \qty{10}{N/m} hoặc \qty{20}{N/m}. Các nghiệm nằm ở $\omega^2 = k/m$ cho cả ba trường hợp, và ở $(k + 2k_\mathrm{c})/m$.
:::

Phương pháp có năm bước:

1. Viết các ma trận $\mathsf{K}$ và $\mathsf{M}$ từ các lò xo và các khối lượng.
2. Giải $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ để tìm các tần số chuẩn.
3. Với mỗi tần số, giải @eq:cpl-eigen để tìm dạng $\mathbf{a}$ của mode.
4. Viết chuyển động tổng quát dưới dạng tổng các mode, mỗi mode có biên độ và pha ban đầu riêng.
5. Tìm các biên độ và các pha ban đầu từ điều kiện ban đầu.

## Các khối lượng khác nhau

::: example ex:cpl-unequal (Hai vật 1 kg và 2 kg)
Hai vật $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{2.0}{kg}$ được nối bằng ba lò xo giống nhau có $k = \qty{100}{N/m}$, với $k_1 = k_2 = k_\mathrm{c} = k$. Tìm các tần số chuẩn và dạng của các mode.

Các ma trận là $\mathsf{K} = \begin{pmatrix} 200 & -100 \\ -100 & 200 \end{pmatrix}\,\mathrm{N/m}$ và $\mathsf{M} = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}\,\mathrm{kg}$. Gọi $\lambda$ là giá trị của $\omega^2$ tính theo $\mathrm{s^{-2}}$. Khi đó @eq:cpl-det trở thành $(200 - \lambda)(200 - 2\lambda) - 100^2 = 0$, hay $\lambda^2 - 300\lambda + 15\,000 = 0$, nên $\lambda = 150 \mp \sqrt{7500} = 150 \mp 86.6$. Hai tần số chuẩn là $\omega_1 = \sqrt{63.4}\ \mathrm{rad/s} = \qty{7.96}{rad/s}$ và $\omega_2 = \sqrt{236.6}\ \mathrm{rad/s} = \qty{15.4}{rad/s}$. Hàng thứ nhất của @eq:cpl-eigen cho $a_2/a_1 = (200 - \lambda)/100$. Vậy mode 1 có $a_2/a_1 = 1.37$: hai vật chuyển động cùng chiều, và vật nặng chuyển động nhiều hơn. Mode 2 có $a_2/a_1 = -0.37$: hai vật chuyển động ngược chiều, và vật nhẹ đi xa gần gấp ba lần vật nặng. Các tỉ số chính xác là $(1 \pm \sqrt3)/2$.
:::

Trong cả hai mode, vật nặng và vật nhẹ chuyển động với cùng một tần số. Các dạng mode không còn là $(1, \pm1)$, và chúng không vuông góc với nhau trong mặt phẳng của $x_1$ và $x_2$. Tích vô hướng của chúng là $1 + (1.366)(-0.366) = 0.50$, và góc giữa chúng là $73.9^\circ$.

## Các mode trực giao với nhau

Các dạng mode [trực giao]{.idx key="tính trực giao!của các mode chuẩn"} theo một nghĩa khác. Nhân mỗi tích với khối lượng của vật tương ứng: $a_1 b_1 m_1 + a_2 b_2 m_2 = (1)(1)(1) + (1.366)(-0.366)(2) = 0$. Viết bằng ma trận, $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$. Điều này đúng cho hai mode bất kì có tần số khác nhau.

::: derivation der:cpl-orthogonal (Các mode trực giao với trọng số là các khối lượng)
Cho $\mathbf{a}$ và $\mathbf{b}$ là dạng của hai mode, với $\mathsf{K}\mathbf{a} = \omega_1^2\mathsf{M}\mathbf{a}$ và $\mathsf{K}\mathbf{b} = \omega_2^2\mathsf{M}\mathbf{b}$. Nhân bên trái phương trình thứ nhất với $\mathbf{b}^\mathsf{T}$ và phương trình thứ hai với $\mathbf{a}^\mathsf{T}$:
$$ \mathbf{b}^\mathsf{T}\mathsf{K}\mathbf{a} = \omega_1^2\,\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{a}, \qquad \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{b} = \omega_2^2\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b}. $$
Cả hai ma trận đều đối xứng, nên $\mathbf{b}^\mathsf{T}\mathsf{K}\mathbf{a} = \mathbf{a}^\mathsf{T}\mathsf{K}\mathbf{b}$ và $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{a} = \mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b}$. Trừ hai phương trình cho nhau:
$$ (\omega_1^2 - \omega_2^2)\,\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0. $$
Khi $\omega_1 \neq \omega_2$, ta được $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{b} = 0$.
:::

@fig:cpl-unequal-modes cho thấy hai dạng mode của @ex:cpl-unequal. Trong mặt phẳng của $x_1$ và $x_2$, chúng hợp với nhau một góc $73.9^\circ$. Trong mặt phẳng của $\sqrt{m_1}\,x_1$ và $\sqrt{m_2}\,x_2$, các tích có thêm trọng số là các khối lượng, và chính hai dạng đó vuông góc với nhau.

::: figure fig:cpl-unequal-modes {fig=m2-04-unequal-modes width=1}
Dạng của hai mode của @ex:cpl-unequal, $\mathbf{a} = (1, 1.37)$ và $\mathbf{b} = (1, -0.37)$. (a) Trong mặt phẳng của $x_1$ và $x_2$, góc giữa chúng là $73.9^\circ$. (b) Trong mặt phẳng của $\sqrt{m_1}\,x_1$ và $\sqrt{m_2}\,x_2$, góc đó là $90^\circ$.
:::

Nhờ tính trực giao, ta tìm được ngay biên độ của các mode. Cho các vật bắt đầu đứng yên tại $\mathbf{x}(0)$. Khi đó $\mathbf{x}(t) = c_1\mathbf{a}\cos\omega_1 t + c_2\mathbf{b}\cos\omega_2 t$, và tại $t = 0$, $\mathbf{x}(0) = c_1\mathbf{a} + c_2\mathbf{b}$. Nhân bên trái với $\mathbf{a}^\mathsf{T}\mathsf{M}$. Số hạng chứa $\mathbf{b}$ bằng không, và
$$ c_1 = \frac{\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0)}{\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a}}, \qquad c_2 = \frac{\mathbf{b}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0)}{\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b}}. $$ {#eq:cpl-coefficients}
Chương 8 tìm một [hệ số Fourier]{.idx} theo cách này, với một tổng trên nhiều vật thay cho hai vật.

::: check chk:cpl-coefficients
Các vật của @ex:cpl-unequal bắt đầu đứng yên với $x_1 = 0$ và $x_2 = \qty{1.0}{cm}$. Tìm $c_1$ và $c_2$ từ @eq:cpl-coefficients, và kiểm tra rằng $c_1\mathbf{a} + c_2\mathbf{b} = \mathbf{x}(0)$.
:::

Phương pháp của mục này không phụ thuộc vào số vật. Với $N$ vật, $\mathsf{K}$ và $\mathsf{M}$ là các ma trận $N \times N$, @eq:cpl-det có $N$ nghiệm, và có $N$ mode, trực giao với nhau với trọng số là các khối lượng. Chương 5 tìm các mode đó cho một chuỗi các vật giống nhau. M3 Cơ học giải tích viết $\mathsf{K}$ và $\mathsf{M}$ từ thế năng và động năng của một hệ bất kì gần một vị trí [cân bằng bền]{.idx key="cân bằng!bền"}, với các góc và các tọa độ khác thay cho các độ dịch chuyển.

::: simulation sim:cpl-chain (Các mode chuẩn từ các ma trận) {sim=chain}
Chương trình `chain` tìm các mode chuẩn của các vật nối bằng lò xo dưới dạng các trị riêng và các vectơ riêng của một ma trận lập từ $\mathsf{K}$ và $\mathsf{M}$. Chương trình cũng cho các vật chuyển động, vừa như một tổng các mode, vừa theo từng bước thời gian. Phép thử của nó với hai vật giống nhau cho $\sqrt{k/m}$ khi cùng pha và $\sqrt{(k + 2k_\mathrm{c})/m}$ khi ngược pha, đúng tới sai số làm tròn của máy tính. Bạn chọn các khối lượng, các hằng số lò xo và số vật. Chương 5 dùng cùng chương trình này cho các chuỗi nhiều vật.
:::
