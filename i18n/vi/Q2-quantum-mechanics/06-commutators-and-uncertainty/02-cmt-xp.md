---
title: Vị trí và động lượng
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/02-cmt-xp.md
source_hash: "e8a3bb53"
translator: agent
reviewed_by: ""
---

Giao hoán tử của vị trí và động lượng là gì? Không cần ý tưởng nào tài tình. Ta biết một toán tử qua việc nó làm gì với các hàm, vậy hãy lấy một hàm mà thử. Hai dòng là đủ. Hai dòng ấy chứa lí do của kích thước nguyên tử, của các mức trong một chiếc hộp, và của chùm hạt không chịu mảnh thêm.

## Thử với một hàm

Toán tử $\hat{x}$ nói "nhân với $x$", còn $\hat{p}$ nói "lấy đạo hàm rồi nhân với $-i\hbar$" (@eq:wfn-p-operator). Hãy cho cả hai tích tác dụng lên một hàm $\psi(x)$ mà không ai chọn lựa gì đặc biệt.

::: derivation der:cmt-xp (Hai thứ tự)
Trước $\hat{p}$, sau $\hat{x}$ thì được
$$ \hat{x}\hat{p}\,\psi = x \cdot \Bigl(-i\hbar\,\frac{\mathrm{d}\psi}{\mathrm{d}x}\Bigr) = -i\hbar\,x\psi' . $$
Trước $\hat{x}$, sau $\hat{p}$ thì phải lấy đạo hàm của một tích:
$$ \hat{p}\hat{x}\,\psi = -i\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}\bigl(x\psi\bigr) = -i\hbar\,\psi - i\hbar\,x\psi' . $$
Lấy dòng thứ nhất trừ dòng thứ hai. Các phần có $\psi'$ triệt tiêu, và còn lại $i\hbar\,\psi$.
:::

Điều này đúng với mọi $\psi$, nên ta có thể bỏ nó đi:
$$ [\hat{x}, \hat{p}] = i\hbar . $$ {#eq:cmt-xp}
Ở vế phải là một con số, nhân với toán tử "không làm gì cả". @fig:cmt-test-function vẽ hai kết quả cho một hàm. Ở mọi chỗ trên trục, khoảng cách giữa chúng bằng giá trị của chính hàm ấy. Đạo hàm gặp chữ $x$ đứng trước $\psi$, và một số hạng nữa xuất hiện. Tất cả nằm ở số hạng này.

::: figure fig:cmt-test-function {fig=q2-06-test-function width=1}
Hai thứ tự cho một hàm. (a) Một hàm $\psi$ không có đối xứng nào. (b) Trước lấy đạo hàm, sau nhân với $x$ (nét đứt). Trước nhân với $x$, sau lấy đạo hàm (nét liền). Các vạch cho thấy khoảng cách giữa hai đường tại năm chỗ. (c) Khoảng cách tại mọi chỗ. Nó lại là đường cong ở (a).
:::

Khi tính với các toán tử, hãy luôn giữ một hàm ở đầu bên phải. Thiếu nó, người ta dễ viết rằng đạo hàm của $x$ là 1, và làm mất số hạng kia.

## Dòng ấy nghĩa là gì

Có một cách nhìn ra kết quả mà không cần đạo hàm. Hãy nghĩ đến một toán tử $\hat{D}$ dời một trạng thái sang phải một khoảng $d$. Tại $x$, hàm mới có giá trị mà hàm cũ đã có tại $x - d$. Bây giờ hãy thử nghịch với nó, @fig:cmt-shift. Một hạt nằm ở vị trí 3, và $d = 2$. Đọc vị trí rồi mới dời hạt: số đọc là 3. Dời hạt rồi mới đọc vị trí: số đọc là 5. Hai số đọc chênh nhau $d$, dù hạt ở đâu đi nữa.

::: figure fig:cmt-shift {fig=q2-06-shift width=1}
Đọc và dời. (a) Đọc trước, rồi dời đi $d = 2$. Số đọc là 3. (b) Dời trước, rồi đọc. Số đọc là 5. Hai số đọc chênh nhau $d$ với mọi vị trí của hạt.
:::

Với một hàm tuỳ ý, cũng phép tính ấy cho
$$ \hat{x}\hat{D}\,\psi - \hat{D}\hat{x}\,\psi = x\,\psi(x - d) - (x - d)\,\psi(x - d) = d\;\psi(x - d) . $$ {#eq:cmt-shift}
Vậy $[\hat{x}, \hat{D}] = d\,\hat{D}$. Điều này liên quan gì đến động lượng? Hãy lấy $d$ nhỏ tuỳ ý. Khi đó $\psi(x - d)$ là $\psi - d\,\psi'$, và với $\psi' = i\hat{p}\psi/\hbar$, toán tử dời là
$$ \hat{D} \approx 1 - \frac{i\,d}{\hbar}\,\hat{p} . $$ {#eq:cmt-small-move}
Toán tử động lượng chính là mệnh lệnh "dời đi một chút", chỉ khác thừa số $-id/\hbar$. Hãy đưa biểu thức này vào $[\hat{x}, \hat{D}] \approx d$. Số 1 giao hoán với mọi thứ, và còn lại $-\frac{id}{\hbar}\,[\hat{x}, \hat{p}] = d$. Đó lại là @eq:cmt-xp. Vị trí và động lượng không giao hoán, vì dời đi thì vị trí thay đổi. Không thể nào khác được.

Độ lớn của bước này là $\hbar$, và với những vật thường ngày thì nó bé tí. Một người nặng $\qty{60}{kg}$ đi được một mét với tốc độ $\qty{1}{m/s}$ có $xp = \qty{60}{J.s}$. Hai thứ tự chênh nhau $\qty{1.05e-34}{J.s}$. Sẽ không bao giờ có ai nhận ra. Với electron trong nguyên tử, $x$ vào cỡ $\qty{5e-11}{m}$ và $p$ vào cỡ $\qty{2e-24}{kg.m/s}$. Tích là $\qty{1e-34}{J.s}$, lớn bằng chính chỗ chênh. Ở đó, thứ tự là tất cả.

## Thêm nhiều điều từ một dòng

Có @eq:cmt-xp và quy tắc cho một tích @eq:cmt-product, bạn không bao giờ cần đến hàm thử nữa.

::: example ex:cmt-x-squared (Bình phương của vị trí)
Tìm $[\hat{x}^2, \hat{p}]$. Hãy xem $\hat{x}^2$ là tích $\hat{x}\hat{x}$, và cho $\hat{p}$ đi qua nó:
$$ [\hat{x}\hat{x}, \hat{p}] = \hat{x}\,[\hat{x}, \hat{p}] + [\hat{x}, \hat{p}]\,\hat{x} = 2i\hbar\,\hat{x} . $$
Thừa số $i\hbar$ là một số, nên được đứng ra phía trước. Bây giờ kiểm tra bằng một hàm. Lấy $x^2(-i\hbar\psi')$ trừ đi $-i\hbar(x^2\psi)'$, còn lại $i\hbar \cdot 2x\,\psi$. Khớp.

Mỗi thừa số $\hat{x}$ phải trả một $i\hbar$. Vậy $\hat{x}^n$ cho $i\hbar\,n\,\hat{x}^{n-1}$. Đây là $i\hbar$ nhân với đạo hàm của $x^n$.
:::

Ví dụ này cho thấy một quy luật. Với động lượng, hàm nào của vị trí cũng cho ra đạo hàm của nó:
$$ [f(\hat{x}), \hat{p}] = i\hbar\,f'(\hat{x}) . $$ {#eq:cmt-function}
Bạn chứng minh điều này trong @exr:cmt-any-function. Còn năng lượng $\hat{H} = \hat{p}^2/2m + U(\hat{x})$ thì với vị trí và với động lượng cho
$$ [\hat{H}, \hat{x}] = -\frac{i\hbar}{m}\,\hat{p} , \qquad [\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x}) . $$ {#eq:cmt-energy}
Ở hệ thức thứ nhất chỉ có $\hat{p}^2$ góp phần, vì $U(\hat{x})$ giao hoán với $\hat{x}$. Nó cho $[\hat{p}^2, \hat{x}] = -2i\hbar\,\hat{p}$, theo đúng các bước của ví dụ trên. Ở hệ thức thứ hai chỉ có $U$ góp phần. Hãy nhìn các vế phải. Một vế chứa vận tốc $p/m$, vế kia chứa lực $-U'$. Cơ học Newton ẩn trong hai giao hoán tử này. Về sau ta sẽ thấy nó bước ra bằng cách nào.

Cái thang của Chương 4 cũng nằm ở đây. @eq:qho-order nói rằng $[\hat{a}, \hat{a}^\dagger] = 1$. Đó là @eq:cmt-xp viết trong đơn vị khác, và mọi mức của dao động tử đều từ đó mà ra.

## Không bảng hữu hạn nào làm được

Ở chương trước, toán tử nào cũng là một bảng. Vậy phải có một bảng cho $\hat{x}$ và một bảng cho $\hat{p}$. Những bảng nào thoả mãn @eq:cmt-xp? Hãy thử các bảng hai hàng, một trăm hàng, một triệu hàng. Bạn sẽ không tìm được bảng nào, và có một con số cho biết vì sao. Hãy cộng các số trên đường chéo của bảng. Tổng ấy gọi là *vết* của bảng.

::: derivation der:cmt-trace (Vết của một giao hoán tử bằng không)
Số đầu tiên trên đường chéo của $\hat{A}\hat{B}$ là tổng của mọi $A_{1k}B_{k1}$. Vết của tích cộng các tổng như thế qua mọi hàng, nên nó là tổng của mọi $A_{jk}B_{kj}$, với mọi $j$ và mọi $k$.

Với $\hat{B}\hat{A}$, nó là tổng của mọi $B_{jk}A_{kj}$. Đó vẫn là những tích ấy, chỉ đổi tên $j$ và $k$ cho nhau. Vậy hai tích có cùng một vết, và vết của hiệu bằng không.

Bảng $i\hbar$ có $i\hbar$ ở mọi chỗ trên đường chéo. Với $N$ hàng, vết của nó là $N i\hbar$, và số này khác không.
:::

Vậy vị trí và động lượng cần những bảng không có điểm cuối. Với một bảng vô tận, các tổng trong chứng minh trên không nhất thiết hữu hạn, và lập luận không còn đúng. Vì thế cơ học lượng tử của một hạt cần đến các hàm, trong khi một photon với những tấm phim của nó chỉ cần hai con số.

Nếu cắt cụt một bảng vô tận thì cái gì hỏng? Hãy lấy các toán tử bậc thang trong cơ sở của các mức, và chỉ giữ bốn mức thấp nhất. Theo @eq:qho-roots, $\hat{a}$ có các số $\sqrt1$, $\sqrt2$ và $\sqrt3$ nằm sát đường chéo. @fig:cmt-cut-ladder vẽ giao hoán tử. Ba số trên đường chéo bằng 1, đúng như phải thế. Số cuối cùng là $-3$, để vết bằng không. Với một nghìn mức thì 999 số đúng, và số cuối cùng là $-999$. Lỗi lùi ra thật xa, nhưng không bao giờ biến mất. Một máy tính làm việc với bảng cắt cụt sẽ sai ở gần mép. Nó vẫn đúng chừng nào trạng thái chưa đi tới đó.

::: figure fig:cmt-cut-ladder {fig=q2-06-cut-ladder width=1}
Các toán tử bậc thang, cắt cụt sau bốn mức. (a) Bảng của $\hat{a}$. Các ô trống là số không. (b) Bảng của $[\hat{a}, \hat{a}^\dagger]$. Lẽ ra mọi chỗ trên đường chéo phải là 1. Số cuối cùng trả nợ cho các số kia.
:::

Max Born tìm ra @eq:cmt-xp vào mùa hè năm 1925, trong các bảng số của Heisenberg, trước khi có ai viết ra phương trình sóng. Ông đã tính đường chéo, và ông đoán rằng mọi số khác đều bằng không. Về sau ông kể rằng mình đã xúc động như một thuỷ thủ, sau chuyến đi dài, nhìn thấy từ xa mảnh đất hằng mong đợi [@born1955].

::: check chk:cmt-xp
1. Tìm $[\hat{p}, \hat{x}]$, $[\hat{x}, \hat{x}^3]$ và $[\hat{x}, \hat{p}^2]$ mà không dùng hàm thử.
2. Một bạn viết $\hat{p}\hat{x} = -i\hbar$, "vì đạo hàm của $x$ là 1". Bạn ấy quên điều gì?
3. Các toán tử bậc thang bị cắt cụt sau sáu mức. Đường chéo của $[\hat{a}, \hat{a}^\dagger]$ trông thế nào?
:::
