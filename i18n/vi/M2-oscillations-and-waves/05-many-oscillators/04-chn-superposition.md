---
title: Mọi chuyển động là tổng các mode
source: content/M2-oscillations-and-waves/05-many-oscillators/04-chn-superposition.md
source_hash: "3d0e6fc4"
translator: agent:e1ch02
reviewed_by: ""
---

Một chuỗi hiếm khi bắt đầu đúng ở một mode. Hãy kéo một vật lệch đi rồi thả ra: chẳng bao lâu mọi vật đều chuyển động, không theo dạng ổn định nào. Chương 4 đã viết mọi chuyển động của hai vật nặng thành tổng của hai mode (@eq:cpl-general). Ở đây ta làm điều tương tự cho $N$ vật nặng, và công cụ là [tính trực giao]{.idx key="tính trực giao!của các mode chuẩn"} của các vectơ sin.

## Các vectơ sin trực giao với nhau

::: derivation der:chn-orthogonal (Tính trực giao của các vectơ sin)
Với hai mode $n \ne n'$ của một chuỗi có hai đầu cố định,
$$ \sum_{j=1}^{N} u_{nj}\,u_{n'j} = \sum_{j=1}^{N}\sin\frac{jn\pi}{N + 1}\,\sin\frac{jn'\pi}{N + 1} = 0. $$ {#eq:chn-orthogonal}
Ma trận $\mathsf{K}$ đối xứng, các khối lượng bằng nhau, và hai mode có tần số khác nhau, vì $\sin$ tăng trên khoảng của @eq:chn-omega-n. Vậy @der:cpl-orthogonal áp dụng được với $\mathsf{M} = m\mathsf{I}$, và hai dạng trực giao với nhau.

Với $n' = n$, viết $\sin^2 x = (1 - \cos 2x)/2$:
$$ \sum_{j=1}^{N}\sin^2\frac{jn\pi}{N + 1} = \frac{N}{2} - \frac12\sum_{j=1}^{N}\cos\frac{2jn\pi}{N + 1} = \frac{N + 1}{2}. $$ {#eq:chn-norm}
Bước cuối đúng vì $N + 1$ góc $2jn\pi/(N + 1)$ với $j = 0$ đến $N$ phân bố đều quanh đường tròn, nên tổng các côsin của chúng bằng không, và số hạng $j = 0$ bằng 1.
:::

@fig:chn-orthogonality cho thấy tổng này với các mode 1 và 2 của năm vật nặng. Mode 1 đối xứng qua điểm giữa và mode 2 đổi dấu tại đó, nên các tích trên hai nửa triệt tiêu nhau.

::: figure fig:chn-orthogonality {fig=m2-05-orthogonality width=1}
(a) Mode 1 và (b) mode 2 của một chuỗi năm vật nặng, dưới dạng các cột. (c) Các tích $u_{1j}u_{2j}$ của hai mode: các cột bên trái dương, các cột bên phải âm, và cột giữa bằng không, nên tổng của chúng bằng không. (d) Các tích $u_{1j}u_{1j}$, có tổng bằng $(N + 1)/2 = 3$.
:::

## Tổng các mode

Mỗi mode là một nghiệm của @eq:chn-chain, và phương trình này [tuyến tính]{.idx key="tính tuyến tính"}, nên một tổng các mode với các biên độ bất kì cũng là một nghiệm. Với $N$ mode, mỗi mode có một biên độ và một pha, tổng có $2N$ hằng số. Như vậy là đủ để khớp với mọi cách bắt đầu, với $N$ độ dịch chuyển và $N$ vận tốc.

::: definition def:chn-superposition (Chồng chất các mode)
**Chồng chất các mode** viết mọi chuyển động của một chuỗi $N$ vật nặng thành
$$ y_j(t) = \sum_{n=1}^{N} q_n(t)\,u_{nj}, \qquad q_n(t) = q_n(0)\cos\omega_n t + \frac{\dot q_n(0)}{\omega_n}\sin\omega_n t, $$ {#eq:chn-superposition}
trong đó mỗi [tọa độ chuẩn]{.idx} $q_n$ dao động như một dao động tử với tần số $\omega_n$ của mode của nó.
:::

Để tìm các hệ số từ cách bắt đầu, nhân @eq:chn-superposition với $u_{n'j}$, và cộng theo $j$. Theo @eq:chn-orthogonal và @eq:chn-norm, chỉ còn lại số hạng $n = n'$, nên
$$ q_n(t) = \frac{2}{N + 1}\sum_{j=1}^{N} u_{nj}\,y_j(t). $$ {#eq:chn-coefficients}
Tại $t = 0$, công thức này cho $q_n(0)$ từ các vị trí ban đầu, và cùng tổng đó của các vận tốc ban đầu cho $\dot q_n(0)$. Đây là @eq:cpl-coefficients của Chương 4 cho $N$ vật nặng.

::: example ex:chn-middle (Vật giữa bị kéo lệch)
Một chuỗi năm vật nặng bắt đầu từ trạng thái nghỉ. Vật giữa bị kéo lệch một đoạn $y_0$, và các vật khác ở vị trí cân bằng. Tìm biên độ của các mode và phần năng lượng trong mỗi mode.

*Ước lượng.* Cách bắt đầu đối xứng qua điểm giữa, nên các mode đổi dấu tại điểm giữa, tức các mode chẵn, sẽ không tham gia. Một vật duy nhất bị kéo lệch tạo một đỉnh nhọn, nên các mode cao sẽ mang nhiều năng lượng.

*Lời giải.* Chỉ có $y_3 = y_0$ khác không, nên @eq:chn-coefficients cho $q_n(0) = \frac{2}{6}\,u_{n3}\,y_0 = \frac13\sin(n\pi/2)\,y_0$:
$$ q_1(0) = \tfrac13 y_0, \quad q_2(0) = 0, \quad q_3(0) = -\tfrac13 y_0, \quad q_4(0) = 0, \quad q_5(0) = \tfrac13 y_0. $$
Kiểm tra tại vật 3: $\frac13(1 \cdot 1 + (-1)(-1) + 1 \cdot 1)\,y_0 = y_0$. Năng lượng của một mode cho bởi @eq:chn-mode-energy ở dưới. Vì mọi $q_n(0)$ có cùng độ lớn, các phần năng lượng tỉ lệ với $\omega_n^2$, tức là với $0.268$, $2$ và $3.732$ lần $\omega_0^2$. Vậy mode 1 có \qty{4.5}{\%} năng lượng, mode 3 có \qty{33.3}{\%} và mode 5 có \qty{62.2}{\%}.
:::

@fig:chn-middle-start vẽ cách bắt đầu này thành tổng của ba mode, cùng các năng lượng. Phần lớn năng lượng của cách bắt đầu này nằm ở mode cao nhất.

::: figure fig:chn-middle-start {fig=m2-05-middle-start width=1}
(a) Cách bắt đầu của @ex:chn-middle: vật 3 bị kéo lệch và các vật khác ở vị trí cân bằng. (b) Ba mode 1, 3 và 5 với các biên độ $\frac13 y_0$, $-\frac13 y_0$ và $\frac13 y_0$. Cộng các cột của mỗi vật trong (b) để được (a). (c) Phần năng lượng trong mỗi mode. Các mode chẵn không có năng lượng.
:::

## Năng lượng của mỗi mode

Năng lượng của chuỗi là động năng của các vật cộng với thế năng của các lò xo. Thay @eq:chn-superposition vào cả hai. Theo tính trực giao, mọi tích của hai mode khác nhau có tổng bằng không, như trong @der:cpl-mode-energy, và năng lượng là [một tổng theo các mode]{.idx key="năng lượng!của các mode chuẩn"}:
$$ E = \sum_{n=1}^{N} E_n, \qquad E_n = \frac{N + 1}{4}\,m\left(\dot q_n^2 + \omega_n^2 q_n^2\right). $$ {#eq:chn-mode-energy}
Mỗi $E_n$ là năng lượng của một dao động tử, nên nó không đổi. Các vật không ngừng truyền năng lượng cho nhau, còn các mode thì không bao giờ. Với @ex:chn-middle, tổng là $\frac{6}{4}\,m\omega_0^2\,\frac19\,(0.268 + 2 + 3.732)\,y_0^2 = \kappa y_0^2$, năng lượng của hai lò xo ở hai bên vật 3, mỗi lò xo giãn một đoạn $y_0$.

## Một cú gảy

Kéo vật 5 của một chuỗi 20 vật nặng lệch sang bên, với các vật khác nằm trên hai đường thẳng nối đến hai bức tường, rồi thả ra. Đây là [sợi dây bị gảy]{.idx key="dây!bị gảy"} của @sec:stw-pluck-point, được làm từ các hạt. Chương trình `chain` tìm năng lượng của mỗi mode bằng @eq:chn-coefficients và @eq:chn-mode-energy. Mode 1 có \qty{51.8}{\%} năng lượng, và mode 2 có \qty{28.0}{\%}. Bốn phần lớn nhất, của các mode 1, 2, 3 và 6, cộng lại được \qty{90.6}{\%}, nhưng để đạt 99 phần trăm cần 14 phần lớn nhất. @fig:chn-pluck-energy cho thấy các phần năng lượng.

::: figure fig:chn-pluck-energy {fig=m2-05-pluck-energy width=0.9}
Phần năng lượng trong mỗi mode của 20 mode của một chuỗi 20 vật nặng bị gảy tại vật 5, từ chương trình `chain`, theo thang logarit. Mode 1 có hơn một nửa. Các mode 4, 8, 13 và 17 có rất ít, vì vật 5 nằm gần một trong các điểm không của chúng.
:::

Một cách bắt đầu trơn, không có góc nhọn, đặt phần lớn năng lượng vào các mode thấp. Góc ở vật 5 cần các sóng ngắn, nên các mode cao cũng có một ít năng lượng. @fig:chn-pluck-motion cho thấy chuyển động sau đó. Góc nhọn tách thành hai góc chạy dọc chuỗi và phản xạ ở hai bức tường. Tổng các năng lượng mode bằng năng lượng ban đầu với sai số $2 \times 10^{-15}$. Chương trình cũng cho mỗi vật chuyển động theo từng bước bằng định luật Newton, và hai chuyển động khớp nhau đến $2 \times 10^{-7}$ trong một chu kì của mode 1.

::: figure fig:chn-pluck-motion {fig=m2-05-pluck-motion width=1 interactive=chn-pluck}
Chuỗi 20 vật nặng bị gảy tại vật 5, tại sáu thời điểm từ lúc bắt đầu đến nửa chu kì của mode 1, từ chương trình `chain`. Các đường cong được vẽ qua các vật. Góc nhọn ban đầu tách thành hai góc chạy ra xa nhau. Trên trang web, bạn kéo một vật bất kì rồi thả ra, và một biểu đồ cột cho thấy năng lượng của các mode.
:::

::: check chk:chn-three-start
Một chuỗi ba vật nặng bắt đầu từ trạng thái nghỉ với $y_1 = \qty{1.0}{cm}$ và $y_2 = y_3 = 0$. (a) Tìm $q_1(0)$, $q_2(0)$ và $q_3(0)$. (b) Mode nào có phần năng lượng lớn nhất?
:::
