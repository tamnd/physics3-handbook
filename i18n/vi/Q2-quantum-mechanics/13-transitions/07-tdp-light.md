---
title: Nguyên tử và ánh sáng
source: content/Q2-quantum-mechanics/13-transitions/07-tdp-light.md
source_hash: "b00ed9cf"
translator: agent
reviewed_by: ""
---

Một nguyên tử hiđrô ở trạng thái 2p phát ra ánh sáng tử ngoại, và sau một hai nanogiây nó đã ở trạng thái cơ bản. Một nguyên tử ở trạng thái 2s có năng lượng gần như thế, vậy mà nó chờ một phần mười giây. Như thế là lâu gấp khoảng 75 triệu lần. Vì sao ánh sáng đối xử với hai người hàng xóm khác nhau đến vậy?

## Ánh sáng đẩy một nguyên tử ra sao

Điện trường của một sóng ánh sáng tại chỗ của nguyên tử là $\mathcal{E}_0\cos\omega t$. Nguyên tử rộng chừng $\qty{0.1}{nm}$, còn sóng dài hàng trăm nanomét. Vậy điện trường như nhau ở mọi nơi trong nguyên tử, và chỉ có thời gian là đáng kể. Nếu nó hướng dọc theo $z$, năng lượng của electron trong đó là $e\,\mathcal{E}_0z\cos\omega t$ (@eq:ptb-field). Đây là một cú đẩy theo đường thẳng với độ mạnh $W = e\,\mathcal{E}_0\,z_{21}$. Theo @eq:tdp-strength,
$$ \Omega = \frac{e\,\mathcal{E}_0\,|z_{21}|}{\hbar} , \qquad z_{21} = \langle2\rvert z\lvert1\rangle . $$ {#eq:tdp-dipole}
Nguyên tử chỉ góp vào một độ dài, $z_{21}$. Trong tổng của hai trạng thái, đám mây electron đung đưa dọc theo $z$, và $z_{21}$ cho biết nó đi xa đến đâu. Nếu đám mây không đung đưa, ánh sáng không có chỗ để nắm lấy nó.

## Những bước nào được phép?

Nhiều con số $z_{21}$ bằng không, và bạn thấy được điều đó trước khi tính.

*Số $m_l$.* $z$ giao hoán với $\hat{L}_z$. Vậy theo @eq:ptb-symmetry, nó chỉ nối các trạng thái có cùng $m_l$. Nếu điện trường hướng dọc theo $x$ hoặc $y$, hoặc quay, thì $m_l$ thay đổi 1 đơn vị.

*Số $l$.* Góc trong $z = r\cos\theta$ tự nó là một hàm cầu với $l = 1$. Nếu bạn nhân $Y_{l,m}$ với nó, bạn chỉ nhận được hai hàng xóm $l + 1$ và $l - 1$. Bạn đã dùng điều này cho phân tử quay trong @sec:agm-molecule.

Vậy với electron của một nguyên tử hiđrô
$$ \Delta l = \pm1 , \qquad \Delta m_l = 0, \pm1 . $$ {#eq:tdp-rule}
Đây là một **quy tắc lọc lựa**. Số $n$ được thay đổi bao nhiêu cũng được.

::: figure fig:tdp-allowed {fig=q2-13-allowed width=1}
Các mức của hiđrô cho tới $n = 4$, xếp theo $l$. Các đường nối là những bước mà ánh sáng gây ra được. Mỗi bước đi sang một cột bên cạnh. Trạng thái 2s không có mức nào thấp hơn ở cột bên cạnh.
:::

::: example ex:tdp-allowed (Từ 3d đi xuống)
Một nguyên tử ở trạng thái 3d đi được những bước nào bằng cách phát ánh sáng?

*Sang cột bên cạnh.* 3d có $l = 2$, nên trạng thái cuối có $l = 1$ hoặc $l = 3$. Dưới 3d chỉ có 2p là có $l = 1$. Không có trạng thái nào với $l = 3$ ở dưới $n = 4$.

*Vậy chỉ có một đường.* Nguyên tử đi tới 2p, với vạch đỏ ở $\qty{656}{nm}$. Rồi nó đi từ 2p xuống 1s, với vạch ở $\qty{122}{nm}$. Nó phát ra hai photon, và nó không nhảy thẳng xuống 1s được.
:::

Từ *cấm* có nghĩa là "không phải bằng cách này". Một nguyên tử ở 2s không xuống 1s được nhờ cú đẩy của @eq:tdp-dipole. Nhưng nó phát được hai photon cùng một lúc, và việc này trung bình mất $\qty{0.12}{s}$ [@goldman1981]. Trong một chất khí, một va chạm còn đến sớm hơn thế.

## Lên và xuống mạnh như nhau

Hãy nhìn lại @eq:tdp-rabi. Nếu hệ xuất phát từ trạng thái 2 chứ không phải trạng thái 1, công thức cho sự thay đổi vẫn y như vậy. Vậy ánh sáng đưa được một nguyên tử từ 1 lên 2 thì cũng đẩy được một nguyên tử từ 2 xuống 1, *với cùng một xác suất*.

Quá trình thứ nhất là hấp thụ, và một photon biến mất. Trong quá trình thứ hai, nguyên tử trao năng lượng của nó cho sóng, và có thêm một photon. Đó là **phát xạ kích thích**. Nó không cần gì đặc biệt cả. Nguyên tử chỉ cần ở trạng thái trên.

::: figure fig:tdp-emission {fig=q2-13-emission width=1}
Ánh sáng có tần số đúng đi qua một chất khí. (a) Phần lớn nguyên tử ở trạng thái dưới. Số photon bị lấy đi nhiều hơn số được trao lại, và ánh sáng yếu đi. (b) Phần lớn nguyên tử ở trạng thái trên. Ánh sáng mạnh lên.
:::

Trong một chất khí bình thường, gần như mọi nguyên tử đều ở trạng thái dưới, nên ánh sáng yếu đi, @fig:tdp-emission. Nếu ai đó đưa được số nguyên tử ở trạng thái trên lên nhiều hơn số ở trạng thái dưới, ánh sáng mạnh lên. Đó là trái tim của laser. Trong Chương 10, bạn đã thấy cũng điều ấy từ phía bên kia: photon là boson, và chúng thích đến nơi các photon khác đang ở.

## Ánh sáng không cần cú đẩy

Bây giờ hãy tắt đèn. Khi ấy $\mathcal{E}_0 = 0$, cú đẩy bằng không, và các phương trình của ta nói: một nguyên tử ở 2p ở yên đó mãi mãi. Nhưng không phải thế. Trung bình sau $\qty{1.6}{ns}$, nó đã phát ra một photon.

Thiếu một điều gì đó, và bạn biết đó là gì. Ta đã coi nguyên tử là một hệ lượng tử, còn ánh sáng là một cú đẩy cho sẵn. Nhưng ánh sáng cũng là một hệ lượng tử. Nó có các trạng thái của riêng mình, không có photon nào, có một photon, và cứ thế. Trạng thái "nguyên tử ở 2p, không photon" liên kết với các trạng thái "nguyên tử ở 1s, một photon". Có photon cho mọi hướng và mọi tần số, nên các trạng thái cuối sát nhau vô hạn. Đây là việc của quy tắc vàng.

Q4 xây dựng lí thuyết này và tìm $w$ cùng $\varrho$. Ở đây ta mượn kết quả. Một nguyên tử đi từ trạng thái trên xuống trạng thái dưới với tốc độ
$$ A = \frac{\omega_0^3\,d^2}{3\pi\varepsilon_0\hbar c^3} , \qquad d = e\,|z_{21}| . $$ {#eq:tdp-spontaneous}
Đó là *phát xạ tự phát*. (Công thức dùng được nguyên như vậy nếu chỉ $z$ nối hai trạng thái. Nếu cả $x$ và $y$ cũng nối, hãy cộng ba bình phương lại.) Thừa số $\omega_0^3$ rất quan trọng. Một bước có năng lượng nhỏ thì chậm.

::: example ex:tdp-lifetime (Thời gian sống của 2p)
Tìm thời gian sống của trạng thái 2p của hiđrô, với $m_l = 0$.

*Độ dài.* Hai hàm là $\psi_{1\mathrm{s}} = e^{-\rho}/\sqrt{\pi a_0^3}$ và $\psi_{2\mathrm{p}} = \rho\cos\theta\,e^{-\rho/2}/\sqrt{32\pi a_0^3}$, với $\rho = r/a_0$. Các góc lại cho $\frac{4\pi}{3}$, và phần còn lại là $\int_0^\infty\rho^4e^{-3\rho/2}\,\mathrm{d}\rho = 24 \cdot (\frac23)^5$. Gộp lại, ta có
$$ z_{21} = \frac{128\sqrt2}{243}\,a_0 = 0.745\,a_0 . $$

*Lưỡng cực.* $d = e \times \qty{3.94e-11}{m} = \qty{6.32e-30}{C.m}$.

*Tốc độ.* Năng lượng của bước này là $\qty{10.2}{eV}$, nên $\omega_0 = \qty{1.55e16}{s^{-1}}$. @eq:tdp-spontaneous cho $A = \qty{6.27e8}{s^{-1}}$.

*Thời gian sống.* 2p không có đường nào khác để đi xuống. Vậy $\tau = 1/A = \qty{1.60}{ns}$. Bảng của NIST có $A = \qty{6.2648e8}{s^{-1}}$ [@kramida2026].

*So sánh.* Trong thời gian này, sóng ánh sáng dao động bốn triệu lần. Theo thước đo của nguyên tử, 2p sống lâu.
:::

::: check chk:tdp-light
1. Ánh sáng có đưa được một nguyên tử hiđrô từ 1s lên 3d trong một bước không? Còn từ 1s lên 4p?
2. Ánh sáng đi qua một chất khí mà đúng một nửa số nguyên tử ở trạng thái trên. Nó yếu đi hay mạnh lên?
3. Hai bước có cùng $|z_{21}|$. Một bước cho ánh sáng $\qty{100}{nm}$, bước kia $\qty{1000}{nm}$. So sánh tốc độ của chúng.
:::
