---
title: Vectơ Jones và ma trận Jones
source: content/E3-optics/05-polarization/03-pol-jones.md
source_hash: "3232ffdf"
translator: agent
reviewed_by: ""
---

Ánh sáng trong màn hình, camera hay kính hiển vi đi lần lượt qua nhiều kính phân cực, bản tinh thể và lớp vật liệu. Lần theo trường qua một chuỗi như vậy, từng góc một, chẳng mấy chốc trở nên dài dòng. Năm 1941, R. Clark Jones viết mỗi trạng thái thành một cặp số phức, và mỗi phần tử thành một ma trận $2 \times 2$ [@jones1941]. Khi đó chuỗi phần tử là tích các ma trận, như với các ma trận tia ở @sec:lns-matrices.

## Vectơ Jones

Viết hai thành phần trong @eq:pol-components thành phần thực của các sóng phức:
$$ E_x = \mathrm{Re}\left[E_{0x}\,e^{i(\omega t - kz)}\right] , \qquad E_y = \mathrm{Re}\left[E_{0y}e^{i\delta}\,e^{i(\omega t - kz)}\right] . $$
Thừa số $e^{i(\omega t - kz)}$ như nhau ở cả hai thành phần và không cho biết gì về trạng thái. Phần còn lại là **vectơ Jones**
$$ \mathbf{J} = \begin{pmatrix} E_{0x} \\ E_{0y}\,e^{i\delta} \end{pmatrix} . $$ {#eq:pol-jones-vector}
Hai phần tử của vectơ cho các biên độ và độ lệch pha, nên chúng xác định trạng thái. Độ rọi năng lượng tỉ lệ với $\lvert J_x \rvert^2 + \lvert J_y \rvert^2$, và ta thường chuẩn hóa $\mathbf{J}$ để tổng này bằng 1. Một thừa số chung $e^{i\varphi}$ ở cả hai phần tử chỉ dời gốc thời gian và không làm đổi trạng thái.

| Trạng thái | Vectơ Jones |
| --- | --- |
| phân cực thẳng theo $x$ | $(1,\ 0)$ |
| phân cực thẳng theo $y$ | $(0,\ 1)$ |
| phân cực thẳng ở góc $\theta$ | $(\cos\theta,\ \sin\theta)$ |
| phân cực tròn phải | $(1,\ i)/\sqrt{2}$ |
| phân cực tròn trái | $(1,\ -i)/\sqrt{2}$ |
| phân cực elip | $(E_{0x},\ E_{0y}e^{i\delta})$ |

: Các vectơ Jones theo quy ước của sách này, viết thành hàng cho gọn. Ánh sáng phân cực tròn phải quay theo chiều kim đồng hồ khi người nhận nhìn vào. {#tbl:pol-jones-vectors}

Để đọc trạng thái từ vectơ, hãy xét tỉ số $J_y/J_x = (E_{0y}/E_{0x})e^{i\delta}$. Tỉ số thực nghĩa là ánh sáng phân cực thẳng. Tỉ số $+i$ hay $-i$ nghĩa là ánh sáng phân cực tròn phải hay trái. Mọi tỉ số khác cho ánh sáng phân cực elip, là elip phải nếu tỉ số có phần ảo dương.

Hai trạng thái phân cực tròn tạo thành một cặp, từ đó có thể dựng mọi trạng thái khác. Chẳng hạn, ánh sáng phân cực thẳng là tổng của ánh sáng phân cực tròn phải và tròn trái có biên độ bằng nhau:
$$ \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix} = \frac{e^{-i\theta}}{\sqrt{2}}\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ i \end{pmatrix} + \frac{e^{i\theta}}{\sqrt{2}}\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -i \end{pmatrix} . $$ {#eq:pol-linear-circular}
Pha giữa hai phần tròn quyết định hướng của đường thẳng.

Nhiều sách, trong đó có sách của Hecht, viết sóng dưới dạng $e^{i(kz - \omega t)}$ [@hecht2017]. Vectơ Jones của họ cho cùng ánh sáng là liên hợp phức của vectơ Jones ở đây. Vì vậy họ viết ánh sáng phân cực tròn phải là $(1,\ -i)/\sqrt{2}$. Ánh sáng và tên gọi không đổi, chỉ dấu của $i$ đổi. Khi lấy vectơ Jones từ sách khác, trước hết hãy xem sách đó viết sóng thế nào.

::: example ex:pol-read-jones (Đọc một vectơ Jones)
Ánh sáng có vectơ Jones $\mathbf{J} = (1,\ 1 + i)/\sqrt{3}$. Mô tả trạng thái của ánh sáng.

*Ước lượng.* Tỉ số $J_y/J_x = 1 + i$ không thực và không bằng $\pm i$, nên ánh sáng phân cực elip. Phần ảo dương cho thấy đó là phân cực elip phải.

*Lời giải.* $1 + i = \sqrt{2}\,e^{i\pi/4}$, nên $E_{0y}/E_{0x} = \sqrt{2}$ và $\delta = 45^\circ$. @eq:pol-tilt cho $\tan 2\psi = 2\sqrt{2}\cos 45^\circ/(1 - 2) = -2$. Trục lớn nằm giữa trục $x$ và trục $y$, nên $2\psi = 180^\circ - 63{,}4^\circ = 116{,}6^\circ$ và $\psi = 58{,}3^\circ$.

*Kiểm tra.* Vectơ đã được chuẩn hóa: $(1 + 2)/3 = 1$. Thành phần $y$ lớn hơn thành phần $x$, nên trục lớn phải gần trục $y$ hơn trục $x$, và góc $58{,}3^\circ$ đúng là như vậy.
:::

## Ma trận Jones

Kính phân cực, bản tinh thể hay lớp tinh thể lỏng tác dụng lên hai thành phần của trường một cách tuyến tính. Mỗi thành phần của ánh sáng đi ra là tổng của hai thành phần đi vào, với các trọng số phức. Vậy phần tử có một **ma trận Jones** $\mathsf{M}$, với
$$ \mathbf{J}_\mathrm{out} = \mathsf{M}\,\mathbf{J}_\mathrm{in} . $$ {#eq:pol-jones-matrix}
Độ rọi năng lượng phía sau phần tử là $I_\mathrm{out} = I_\mathrm{in}\,\lvert\mathbf{J}_\mathrm{out}\rvert^2/\lvert\mathbf{J}_\mathrm{in}\rvert^2$.

Kính phân cực lí tưởng có trục theo $x$ giữ $J_x$ và loại bỏ $J_y$. Khi trục theo vectơ đơn vị $\mathbf{u} = (\cos\theta,\ \sin\theta)$, kính giữ phần của trường dọc theo $\mathbf{u}$:
$$ \mathsf{P}(\theta) = \mathbf{u}\,\mathbf{u}^\mathsf{T} = \begin{pmatrix} \cos^2\theta & \cos\theta\sin\theta \\ \cos\theta\sin\theta & \sin^2\theta \end{pmatrix} . $$ {#eq:pol-polarizer-matrix}
Với mọi $\mathbf{J}$, $\mathsf{P}(\theta)\,\mathbf{J} = \mathbf{u}\,(\mathbf{u}\cdot\mathbf{J})$, tức hình chiếu của $\mathbf{J}$ lên trục (@fig:pol-jones-polarizer). Với ánh sáng phân cực thẳng ở góc $\varphi$, $\mathbf{u}\cdot\mathbf{J} = \cos(\theta - \varphi)$, và từ đó suy ra định luật Malus. Một kính phân cực thứ hai giống hệt không thay đổi gì, và quả thật $\mathsf{P}^2 = \mathsf{P}$.

::: figure fig:pol-jones-polarizer {fig=e3-05-jones-polarizer width=0.7}
Kính phân cực như một phép chiếu. Trục của kính phân cực là vectơ đơn vị $\mathbf{u}$ ở góc $\theta$. Ánh sáng phân cực thẳng $\mathbf{J}_\mathrm{in}$ ở góc $\varphi$ đi ra thành $\mathbf{J}_\mathrm{out} = \mathbf{u}\cos(\theta - \varphi)$, là hình chiếu của $\mathbf{J}_\mathrm{in}$ lên trục. Đường nét đứt vuông góc với trục.
:::

Bộ quay phân cực làm ánh sáng phân cực thẳng quay góc $\alpha$ và giữ nguyên độ rọi năng lượng. Dung dịch đường làm được điều này, và lớp xoắn của điểm ảnh LCD cũng vậy, với độ gần đúng tốt. Ma trận của bộ quay phân cực là ma trận quay
$$ \mathsf{R}(\alpha) = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} . $$ {#eq:pol-rotator}
Phần tử xoay đi góc $\theta$ có ma trận $\mathsf{R}(\theta)\,\mathsf{M}\,\mathsf{R}(-\theta)$. Hãy đọc tích này từ phải sang trái. Xoay ánh sáng ngược lại góc $\theta$, cho phần tử tác dụng trong các trục riêng, rồi xoay ánh sáng trở lại. Với kính phân cực, $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta)$ cho @eq:pol-polarizer-matrix.

Tấm thật có trục theo $x$ cho qua tỉ lệ $T_1$ và $T_2$ của độ rọi năng lượng theo $x$ và theo $y$. Vậy tấm nhân hai thành phần của trường với $\sqrt{T_1}$ và $\sqrt{T_2}$. Ma trận của tấm là ma trận chéo có hai phần tử này trên đường chéo.

## Chuỗi phần tử

Ánh sáng đi lần lượt qua các phần tử $\mathsf{M}_1$, $\mathsf{M}_2$ và $\mathsf{M}_3$ sẽ ra khỏi chuỗi dưới dạng
$$ \mathbf{J}_\mathrm{out} = \mathsf{M}_3\,\mathsf{M}_2\,\mathsf{M}_1\,\mathbf{J}_\mathrm{in} . $$ {#eq:pol-chain}
Phần tử đầu tiên đứng bên phải, cạnh vectơ, như với các ma trận tia. Thứ tự là quan trọng, vì các ma trận không giao hoán. Xét ánh sáng phân cực thẳng theo $x$ và ba kính phân cực lí tưởng ở $0^\circ$, $45^\circ$ và $90^\circ$. Khi đó $\mathsf{P}(0)$ giữ nguyên $(1,\ 0)$, $\mathsf{P}(45^\circ)$ cho $\tfrac12(1,\ 1)$, và $\mathsf{P}(90^\circ)$ cho $\tfrac12(0,\ 1)$. Một phần tư độ rọi năng lượng đi qua, như ở @ex:pol-three. Đổi chỗ hai tấm cuối, thì $\mathsf{P}(45^\circ)\,\mathsf{P}(90^\circ)\,\mathsf{P}(0)$ không cho gì đi qua, vì $\mathsf{P}(90^\circ)\,\mathsf{P}(0)$ bằng không.

Điểm ảnh LCD ở @sec:pol-polarizers là chuỗi ngắn. Khi không có điện áp, lớp tinh thể lỏng tác dụng như $\mathsf{R}(90^\circ)$, và
$$ \mathsf{P}(90^\circ)\,\mathsf{R}(90^\circ)\,\mathsf{P}(0)\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \mathsf{P}(90^\circ)\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} , $$
nên toàn bộ ánh sáng đi qua. Khi có điện áp, lớp có ma trận đơn vị, và $\mathsf{P}(90^\circ)\,\mathsf{P}(0) = 0$ chặn ánh sáng.

Vectơ Jones mô tả ánh sáng phân cực hoàn toàn. Với ánh sáng không phân cực, hãy lần lượt cho hai trạng thái phân cực thẳng vuông góc nhau đi qua chuỗi. Sau đó cộng hai độ rọi năng lượng, mỗi cái với trọng số $\tfrac12$. Hai trạng thái không có pha cố định giữa chúng, nên các độ rọi năng lượng cộng lại, còn các trường thì không. Ánh sáng phân cực một phần cần bốn con số, các tham số Stokes, mà sách này không dùng.

::: check chk:pol-jones
1. Viết vectơ Jones của ánh sáng phân cực thẳng ở $-45^\circ$, và của ánh sáng phân cực tròn trái.
2. Trạng thái $(1,\ -2i)/\sqrt{5}$ là phân cực thẳng, tròn hay elip? Nó quay theo chiều nào?
3. Tìm $\mathsf{P}(45^\circ)$. Chứng tỏ rằng nó biến ánh sáng phân cực tròn phải thành ánh sáng phân cực thẳng ở $45^\circ$, với nửa độ rọi năng lượng.
4. Một bộ quay phân cực tác dụng lên ánh sáng phân cực tròn phải. Chứng tỏ rằng $\mathsf{R}(\alpha)(1,\ i) = e^{-i\alpha}(1,\ i)$, và cho biết điều này có ý nghĩa gì với trạng thái.
:::
