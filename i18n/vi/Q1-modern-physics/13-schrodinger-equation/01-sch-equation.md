---
title: Một phương trình cho sóng vật chất
source: content/Q1-modern-physics/13-schrodinger-equation/01-sch-equation.md
source_hash: "58c99e42"
translator: agent
reviewed_by: ""
---

Chương 12 cho một bó sóng chuyển động bằng cách cộng các sóng phẳng, mỗi sóng có tần số riêng $\omega(k) = \hbar k^2/2m$ (@eq:wpk-free). Cách đó dùng được cho hạt tự do. Một electron trong nguyên tử chịu một lực, và các sóng của nó không phải là sóng phẳng. Mục này tìm phương trình mà sóng vật chất tuân theo, trước hết cho hạt tự do, sau đó khi có thế năng.

## Một sóng phẳng

Một hạt tự do có động lượng $p$ và năng lượng $E$ có sóng
$$
\Psi(x, t) = A\,e^{i(kx - \omega t)}, \qquad p = \hbar k, \qquad E = \hbar\omega,
$$ {#eq:sch-plane}
trong đó $A$ là một hằng số. Các hệ thức này là của de Broglie, ở dạng @eq:wpk-hbar. Ta viết $\Psi$ bằng chữ hoa cho một sóng phụ thuộc cả vị trí lẫn thời gian. Theo công thức Euler, sóng bằng $A\cos(kx - \omega t) + iA\sin(kx - \omega t)$ (math3:N1, Chương 16). Phần thực và phần ảo của nó là hai sóng côsin lệch nhau một phần tư bước sóng, @fig:sch-plane-wave (a). Giá trị tuyệt đối của nó bằng $|A|$ ở mọi nơi và mọi lúc.

::: figure fig:sch-plane-wave {fig=q1-13-plane-wave width=1}
Sóng phẳng @eq:sch-plane. (a) Tại $t = 0$: phần thực (nét liền), phần ảo (nét đứt) và giá trị tuyệt đối $|\Psi| = A$ (đường nằm ngang), theo vị trí tính bằng bước sóng. (b) Giá trị của $\Psi$ tại $x = 0$, vẽ thành một mũi tên trong mặt phẳng phức, ở ba thời điểm. Mũi tên giữ nguyên độ dài $A$ và quay theo chiều kim đồng hồ một vòng trong chu kì $T = 2\pi/\omega$.
:::

Tại một vị trí cố định, giá trị $\Psi$ là một số phức quay tròn, @fig:sch-plane-wave (b). Trong thời gian $t$ nó quay được góc $\omega t$ theo chiều kim đồng hồ, và độ dài của nó vẫn là $|A|$. Các đỉnh của phần thực chạy dọc theo $x$ với vận tốc pha $\omega/k$.

## Đọc phương trình từ sóng

Lấy đạo hàm của @eq:sch-plane. Đạo hàm theo thời gian đưa ra thừa số $-i\omega$, còn hai lần đạo hàm theo không gian đưa ra $(ik)^2 = -k^2$. Do đó
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = \hbar\omega\,\Psi = E\,\Psi, \qquad -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2} = \frac{(\hbar k)^2}{2m}\,\Psi = \frac{p^2}{2m}\,\Psi.
$$ {#eq:sch-derivatives}
Kí hiệu $\partial$ chỉ đạo hàm riêng, lấy khi giữ biến kia không đổi (math3:N4, Chương 7). Một hạt tự do chậm so với ánh sáng có $E = p^2/(2m)$. Khi đó hai vế phải bằng nhau, nên hai vế trái cũng bằng nhau:
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2}.
$$ {#eq:sch-free}
Một sóng phẳng là nghiệm của @eq:sch-free khi tần số và số sóng của nó thoả mãn $\hbar\omega = \hbar^2k^2/(2m)$, và không sóng phẳng nào khác là nghiệm. Đây chính là hệ thức $\omega(k)$ của hạt tự do trong Chương 12.

Phương trình biến năng lượng và động lượng thành các phép toán tác dụng lên sóng. Năng lượng trở thành $i\hbar\,\partial/\partial t$. Động lượng trở thành $-i\hbar\,\partial/\partial x$, vì với sóng phẳng thì $-i\hbar\,\partial\Psi/\partial x = \hbar k\,\Psi$. Đặt các phép toán này vào $E = p^2/(2m)$, cho hai vế tác dụng lên $\Psi$, ta được @eq:sch-free. Q2 xây cả lí thuyết của mình trên quy tắc này.

Sóng trên dây tuân theo phương trình sóng của M2, $\partial^2y/\partial t^2 = v^2\,\partial^2y/\partial x^2$ (@eq:weq-wave). Nó có hai lần đạo hàm theo thời gian, và mọi sóng điều hoà với $\omega = vk$ đều là nghiệm. Sóng vật chất cần $\omega \propto k^2$, nên một lần đạo hàm theo thời gian phải ứng với hai lần theo không gian. Sự khác biệt này có hai hệ quả. Thứ nhất, sóng ở một thời điểm quyết định toàn bộ tương lai của nó. Một sợi dây thì cần cả hình dạng lẫn vận tốc của nó lúc đầu. Thứ hai, sóng phải là số phức, như phần cuối của mục này cho thấy.

## Thêm thế năng

Bây giờ cho một lực tác dụng lên hạt, với thế năng $U(x)$. Năng lượng của hạt là $E = p^2/(2m) + U(x)$, và cùng quy tắc ấy biến hệ thức này thành một phương trình. Schrödinger tìm ra nó vào mùa đông năm 1925 sang 1926, trước hết ở dạng ứng với một năng lượng cố định mà Mục 3 sẽ rút ra [@schrodinger1926]. Dạng có thời gian xuất hiện vài tháng sau.

::: law law:sch-schrodinger (Phương trình Schrödinger) {lean="none: a postulate of quantum mechanics; the evidence is the agreement of its solutions with measured spectra, which Q2 starts with hydrogen"}
Một hạt khối lượng $m$ chuyển động dọc trục $x$ với thế năng $U(x)$ có sóng $\Psi(x, t)$ tuân theo
$$
i\hbar\,\frac{\partial\Psi}{\partial t} = -\frac{\hbar^2}{2m}\,\frac{\partial^2\Psi}{\partial x^2} + U(x)\,\Psi.
$$ {#eq:sch-schrodinger}
Định luật đúng cho một hạt chậm so với ánh sáng, trong một thế năng thực, khi spin của nó không đóng vai trò gì. Thế năng cũng có thể thay đổi theo thời gian.
:::

Đây là **phương trình Schrödinger** một chiều. Trong ba chiều, đạo hàm cấp hai được thay bằng tổng các đạo hàm cấp hai theo $x$, $y$ và $z$. Ba số hạng đọc như một phép cân bằng năng lượng. Vế trái ứng với năng lượng toàn phần. Ở vế phải, số hạng đầu ứng với động năng, số hạng cuối ứng với thế năng.

Mỗi số hạng có đơn vị bằng đơn vị năng lượng nhân với đơn vị của $\Psi$. Với số hạng đầu ở vế phải, $\hbar^2/m$ chia cho bình phương độ dài có đơn vị $\mathrm{J^2\,s^2/(kg\,m^2)} = \mathrm{J}$, vì $\mathrm{J} = \mathrm{kg\,m^2/s^2}$. Phép kiểm tra này giúp tìm ra một thừa số bị sót trong một phép tính dài.

Phương trình không được suy ra. Sóng phẳng gợi ý nó, và $E = p^2/(2m) + U$ cố định dạng của nó. Một giả thuyết về vật chất được kiểm chứng bằng các tiên đoán của nó. Phép thử đầu tiên là nguyên tử hiđrô. Trong bài báo đầu tiên của Schrödinger, phương trình cho đúng các mức năng lượng của Bohr mà không cần thêm quy tắc lượng tử hoá nào. Mục 4 thực hiện phép thử đầu tiên của chương này.

## Tính tuyến tính

Mỗi số hạng của @eq:sch-schrodinger chứa $\Psi$ đúng một lần, ở luỹ thừa bậc nhất. Nếu $\Psi_1$ và $\Psi_2$ là nghiệm thì
$$
\Psi = c_1\Psi_1 + c_2\Psi_2
$$ {#eq:sch-superposition}
cũng là nghiệm, với mọi số phức $c_1$ và $c_2$. Hãy đặt tổng vào phương trình. Đạo hàm của một tổng bằng tổng các đạo hàm. Vì vậy mỗi số hạng tách thành một phần chứa $\Psi_1$ và một phần chứa $\Psi_2$, và cả hai phần đều cân bằng. Phương trình là tuyến tính.

Từ đó suy ra ngay hai điều. Một bó sóng của Chương 12 là tổng các sóng phẳng, mỗi sóng là nghiệm của @eq:sch-free, nên bó sóng cũng là nghiệm. Và biên độ của hai đường đi qua hai khe có thể cộng với nhau, như quy tắc Born cho hai khe đã làm (@eq:dbw-two-slit). Bình phương của một nghiệm, hay giá trị tuyệt đối của nó, nói chung không phải là nghiệm.

::: example ex:sch-standing (Một sóng vật chất dừng)
Chứng tỏ rằng $\Psi(x, t) = A\sin(kx)\,e^{-i\omega t}$ là nghiệm của @eq:sch-free khi $\hbar\omega = \hbar^2k^2/(2m)$, và mô tả mật độ $|\Psi|^2$ của nó.

Theo công thức Euler, $\sin kx = (e^{ikx} - e^{-ikx})/(2i)$. Vậy $\Psi$ là tổng của hai sóng phẳng có động lượng $+\hbar k$ và $-\hbar k$ và cùng tần số $\omega$, mỗi sóng nhân với một hằng số. Mỗi sóng là nghiệm của @eq:sch-free với điều kiện đã nêu, và theo tính tuyến tính thì tổng cũng là nghiệm. Kiểm tra trực tiếp cũng cho kết quả ấy: $\partial\Psi/\partial t = -i\omega\Psi$ và $\partial^2\Psi/\partial x^2 = -k^2\Psi$, nên hai vế là $\hbar\omega\Psi$ và $(\hbar^2k^2/2m)\Psi$.

Mật độ là $|\Psi|^2 = |A|^2\sin^2 kx$, vì $|e^{-i\omega t}| = 1$. Nó không đổi theo thời gian. Nó bằng không tại các nút $x = 0, \pi/k, 2\pi/k$ và tiếp tục như thế, và các nút đứng yên. Một sóng như vậy vừa khít giữa hai bức tường có khoảng cách bằng một số nguyên lần nửa bước sóng. Mục 4 dùng đến nó.
:::

## Vì sao sóng là số phức

Liệu một sóng thực có làm được việc ấy không? Thử $\Psi = \cos(kx - \omega t)$ trong @eq:sch-free. Vế trái cho $i\hbar\omega\sin(kx - \omega t)$, còn vế phải cho $(\hbar^2k^2/2m)\cos(kx - \omega t)$. Một hàm sin ảo không thể bằng một hàm côsin thực ở mọi nơi và mọi lúc. Lập luận này đúng với mọi $\Psi$ thực và mọi $U$ thực. Khi đó vế trái của @eq:sch-schrodinger là số ảo còn vế phải là số thực, nên cả hai phải bằng không. Một nghiệm thực không thể thay đổi theo thời gian. Một sóng chuyển động phải là số phức.

Nghiệm $\Psi(x, t)$ là **hàm sóng** của hạt. Nó là biên độ xác suất của Chương 11, nay được viết thành hàm của vị trí và thời gian (@sec:dbw-one-at-a-time). Vì là số phức, nó không phải là độ dời của một thứ gì mà đầu dò có thể chạm tới. Cả phần thực lẫn phần ảo của nó đều không đo được riêng rẽ. Điều mà phép đo cho thấy là $|\Psi|^2$, theo quy tắc Born, và Mục 2 làm điều này thành chính xác.

::: example ex:sch-electron-10 (Sóng của một electron 10 eV)
Một electron có động năng $\qty{10.0}{eV}$. Tìm số sóng, bước sóng và tần số góc của sóng phẳng của nó, và thời gian để $\Psi$ tại một nơi quay một vòng. Kiểm tra rằng phương trình tự do được thoả mãn.

Năng lượng là $E = \qty{1.602e-18}{J}$, và động lượng là $p = \sqrt{2m_\mathrm{e}E} = \qty{1.708e-24}{kg.m/s}$. Khi đó
$$
k = \frac{p}{\hbar} = \frac{\qty{1.7085e-24}{kg.m/s}}{\qty{1.0546e-34}{J.s}} = \qty{1.620e10}{m^{-1}},
$$
và bước sóng là $2\pi/k = \qty{0.388}{nm}$. Tần số góc là $\omega = E/\hbar = \qty{1.519e16}{s^{-1}}$. Một vòng quay mất $2\pi/\omega = h/E = \qty{0.414}{fs}$. Để kiểm tra, $\hbar^2k^2/(2m_\mathrm{e}) = p^2/(2m_\mathrm{e}) = \qty{1.602e-18}{J}$, bằng $\hbar\omega$. Các đỉnh sóng chạy với tốc độ $\omega/k = \qty{9.38e5}{m/s}$, bằng một nửa tốc độ $p/m_\mathrm{e} = \qty{1.88e6}{m/s}$ của electron, như trong @eq:wpk-free.
:::

::: check chk:sch-equation
1. Sóng phẳng của một electron tự do có $\hbar\omega = \qty{2.0}{eV}$. Động năng của electron là bao nhiêu?
2. $\Psi_1$ và $\Psi_2$ là nghiệm của @eq:sch-schrodinger với cùng một $U$. $\Psi_1 - 3i\Psi_2$ có là nghiệm không? Còn $\Psi_1^2$ thì sao?
3. Vì sao một hàm thực thay đổi theo thời gian không thể là nghiệm của @eq:sch-free?
:::
