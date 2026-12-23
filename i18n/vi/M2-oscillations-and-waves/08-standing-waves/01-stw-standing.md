---
title: Sóng dừng
source: content/M2-oscillations-and-waves/08-standing-waves/01-stw-standing.md
source_hash: "71330d23"
translator: agent:e1ch03
reviewed_by: ""
---

Buộc một đầu của một sợi dây thừng dài vào tay nắm cửa và rung đầu kia lên xuống đều đặn. Các sóng chạy tới cửa, phản xạ, rồi quay lại. Chẳng bao lâu sau, bạn không còn thấy sóng nào chạy trên dây nữa. Nó dao động thành những múi đứng yên tại chỗ. Một số điểm trên dây hầu như không chuyển động, còn các điểm nằm giữa chúng thì dao động lên xuống xa nhất mà sợi dây cho phép. Ta dễ nghĩ rằng các sóng đã dừng lại. Thật ra không phải: hai sóng vẫn chạy trên dây, ngược chiều nhau, và hình ảnh bạn thấy là tổng của chúng.

## Hai sóng chạy ngược chiều {#sec:stw-two-waves}

Lấy một sợi dây có tốc độ sóng $v$, như ở Chương 6, và cho hai sóng điều hòa chạy dọc theo nó với cùng biên độ $A$, cùng tần số góc $\omega$ và cùng số sóng $k = \omega/v$. Một sóng chạy theo chiều $+x$, sóng kia theo chiều $-x$:
$$ y_1 = A\cos(\omega t - kx), \qquad y_2 = A\cos(\omega t + kx). $$
Phương trình sóng là tuyến tính, nên tổng của hai nghiệm cũng là một nghiệm. Công thức $\cos a + \cos b = 2\cos\tfrac{a + b}{2}\cos\tfrac{a - b}{2}$, với $a = \omega t - kx$ và $b = \omega t + kx$, cho
$$ y = y_1 + y_2 = 2A\cos(kx)\cos(\omega t) . $$ {#eq:stw-standing}
Tổng này là tích của một hàm chỉ phụ thuộc $x$ và một hàm chỉ phụ thuộc $t$. Mỗi điểm của dây chuyển động như một dao động tử điều hòa đơn giản với tần số góc $\omega$, như ở Chương 1, và biên độ $2A\lvert\cos kx\rvert$ của nó phụ thuộc vào vị trí của điểm đó. Mọi điểm nằm giữa hai không điểm liên tiếp của $\cos kx$ chuyển động cùng pha: chúng lên tới vị trí cao nhất cùng một lúc. Các điểm trong múi kế bên chuyển động cùng pha với nhau và ngược pha với múi thứ nhất. Không có gì chạy dọc theo dây. Một sóng loại này là một **sóng dừng**. @fig:stw-two-waves cho thấy nó hình thành từ hai sóng chạy như thế nào.

::: figure fig:stw-two-waves {fig=m2-08-two-waves width=1 interactive=stw-two-waves}
Hai sóng điều hòa có cùng biên độ và tần số, một sóng chạy sang phải (màu nhấn) và một sóng chạy sang trái (nét đứt màu xám), cùng với tổng của chúng (màu mực), ở năm thời điểm cách nhau một phần tám chu kì. Hãy theo một đỉnh của mỗi sóng từ hàng này sang hàng khác, rồi nhìn vào những điểm mà tại đó tổng luôn bằng không.
:::

Những điểm tại đó $\cos kx = 0$ không bao giờ chuyển động. Chúng là các **nút** của sóng dừng, nằm tại
$$ x = \frac{\lambda}{4}, \ \frac{3\lambda}{4}, \ \frac{5\lambda}{4}, \ \dots $$
trong đó $\lambda = 2\pi/k$ là bước sóng. Những điểm tại đó $\lvert\cos kx\rvert = 1$ dao động với biên độ lớn nhất, $2A$. Chúng là các **bụng**, nằm tại $x = 0, \lambda/2, \lambda, \dots$. @fig:stw-nodes đánh dấu cả hai loại điểm. Hai nút cạnh nhau cách nhau nửa bước sóng, và mỗi bụng nằm chính giữa hai nút, cách mỗi nút một phần tư bước sóng. Đây là điều mà các bài thí nghiệm sử dụng: đo khoảng cách giữa hai nút, bạn có nửa bước sóng của các sóng chạy tạo nên hình ảnh đó.

::: figure fig:stw-nodes {fig=m2-08-nodes width=1}
Một sóng dừng $y = 2A\cos(kx)\cos(\omega t)$ ở chín thời điểm trong một nửa chu kì, với các nút (vòng tròn rỗng) và các bụng (vòng tròn đặc) của nó. Các đường nét đứt là đường bao $\pm 2A\cos kx$. Hãy so sánh khoảng cách từ một nút đến nút kế tiếp với khoảng cách từ một nút đến bụng kế tiếp.
:::

Hãy so sánh sóng dừng với một sóng chạy. Trong $y_1$, mọi điểm của dây dao động với cùng biên độ $A$, và các đỉnh sóng chạy đi. Mỗi điểm lên tới vị trí cao nhất muộn hơn một chút so với điểm trước nó, vì pha $\omega t - kx$ phụ thuộc vào $x$. Trong một sóng dừng, pha bằng $\omega t$ với mọi điểm trong một múi, và chỉ có biên độ phụ thuộc vào $x$. Hai ảnh chụp nhanh của một sóng chạy khác nhau một phép dịch. Hai ảnh chụp nhanh của một sóng dừng khác nhau một thừa số.

::: example ex:stw-node-spacing (Các múi trên một sợi dây thừng)
Sóng chạy trên một sợi dây thừng với tốc độ $v = \qty{24}{m/s}$. Một sóng dừng trên dây có các nút cách nhau \qty{30}{cm}. Trước hết hãy ước lượng: bước sóng bằng hai lần khoảng cách giữa các nút, khoảng \qty{0.6}{m}, và một sóng có tốc độ khoảng \qty{25}{m/s} lặp lại khoảng 40 lần mỗi giây. Tính chi tiết,
$$ \lambda = 2(\qty{0.30}{m}) = \qty{0.60}{m}, \qquad f = \frac{v}{\lambda} = \qty{40}{Hz} . $$
Kiểm tra đơn vị: $(\mathrm{m/s})/\mathrm{m} = \mathrm{1/s}$. Mỗi bụng dao động lên xuống 40 lần mỗi giây, và hai múi cạnh nhau luôn nằm ở hai phía đối diện của vị trí cân bằng của dây.
:::

## Một đầu cố định {#sec:stw-fixed-end}

Sợi dây thừng buộc vào tay nắm cửa tự tạo ra sóng dừng của nó, chỉ với một nguồn. Chương 7 đã tìm ra rằng một sóng trên dây phản xạ tại một đầu cố định thì bị lộn ngược và giữ nguyên biên độ. Vậy sóng tới và sóng phản xạ là hai sóng có cùng biên độ chạy ngược chiều nhau, đúng là tình huống của @eq:stw-standing. Đặt đầu cố định tại $x = 0$, và cho sóng tới $A\cos(\omega t + kx)$ đi tới từ bên phải. Đầu dây không chuyển động, nên sóng phản xạ phải triệt tiêu sóng tới tại $x = 0$ ở mọi thời điểm. Sóng phản xạ là $-A\cos(\omega t - kx)$, và tổng là
$$ y = A\cos(\omega t + kx) - A\cos(\omega t - kx) = -2A\sin(kx)\sin(\omega t) . $$ {#eq:stw-standing-fixed}
Đây lại là một sóng dừng, lần này có một nút ở [đầu cố định]{.idx key="dây!đầu cố định"}, tại $x = 0$, và các nút khác tại $x = \lambda/2, \lambda, \dots$. @fig:stw-fixed-end vẽ hai sóng và tổng của chúng. Một [đầu tự do]{.idx key="dây!đầu tự do"}, chẳng hạn một vòng nhẹ trượt trên một cây cột nhẵn, phản xạ sóng mà không lộn ngược, và khi đó @eq:stw-standing áp dụng được với một bụng ở đầu dây.

::: figure fig:stw-fixed-end {fig=m2-08-fixed-end width=0.9}
Một sóng (màu nhấn) đi tới từ bên phải về phía một sợi dây buộc vào tường tại $x = 0$, và sóng phản xạ của nó (nét đứt màu xám) chạy ra xa tường, bị lộn ngược. Tổng của chúng (màu mực) bằng không tại tường ở mọi thời điểm. Hãy nhìn xem các không điểm khác của tổng nằm ở đâu.
:::

Đầu dây không nhất thiết phản xạ toàn bộ sóng. Khi nó hấp thụ một phần năng lượng, [sóng phản xạ]{.idx key="sóng!phản xạ"} nhỏ hơn sóng tới. Khi đó tổng là một sóng dừng cộng với một sóng chạy nhỏ, và những điểm chuyển động ít nhất vẫn chuyển động một chút. [Tỉ số giữa biên độ lớn nhất và biên độ nhỏ nhất]{.idx key="tỉ số sóng dừng"} dọc theo dây cho biết đầu dây phản xạ bao nhiêu phần của sóng. Các kĩ sư dùng tỉ số này để kiểm tra một sợi cáp hay một cái loa kèn.

## Năng lượng của sóng dừng {#sec:stw-energy}

Một sóng chạy mang năng lượng dọc theo dây. Một sóng dừng là tổng của hai sóng chạy mang cùng một công suất theo hai chiều ngược nhau, nên ta đoán rằng tổng cộng không có dòng năng lượng nào. Năng lượng vẫn ở đó, và nó di chuyển qua lại bên trong mỗi múi. Để thấy nó di chuyển thế nào, hãy dùng các năng lượng trên một đơn vị chiều dài của Chương 7: động năng trên một đơn vị chiều dài $u_K = \tfrac12\mu(\partial y/\partial t)^2$ và thế năng trên một đơn vị chiều dài $u_U = \tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$, tức công thực hiện để kéo giãn dây khi nó nghiêng đi.

::: derivation der:stw-energy-loop (Năng lượng ở yên trong mỗi phần tư bước sóng)
Lấy sóng dừng $y = 2A\sin(kx)\sin(\omega t)$ của @eq:stw-standing-fixed, bỏ dấu trừ. Các đạo hàm của nó là
$$ \frac{\partial y}{\partial t} = 2A\omega\sin(kx)\cos(\omega t), \qquad \frac{\partial y}{\partial x} = 2Ak\cos(kx)\sin(\omega t) . $$
Với $F_\mathrm{T}k^2 = \mu v^2 k^2 = \mu\omega^2$, hai năng lượng trên một đơn vị chiều dài là
$$ u_K = 2\mu\omega^2A^2\sin^2(kx)\cos^2(\omega t), \qquad u_U = 2\mu\omega^2A^2\cos^2(kx)\sin^2(\omega t) . $$ {#eq:stw-energy-density}
Cộng chúng trên một phần tư bước sóng, từ nút tại $x = 0$ đến bụng tại $x = \lambda/4$. Trên khoảng này, giá trị trung bình của $\sin^2 kx$ và của $\cos^2 kx$ đều bằng $\tfrac12$, nên mỗi tích phân của một bình phương bằng $\lambda/8$:
$$ \int_0^{\lambda/4} (u_K + u_U)\,\mathrm{d}x = 2\mu\omega^2A^2\left(\frac{\lambda}{8}\cos^2\omega t + \frac{\lambda}{8}\sin^2\omega t\right) = \frac{\mu\omega^2A^2\lambda}{4} . $$
Thời gian đã biến mất khỏi kết quả. Năng lượng giữa một nút và bụng kế tiếp không đổi, nên không có năng lượng nào đi qua một nút hay một bụng.
:::

@fig:stw-standing-energy cho thấy điều gì xảy ra bên trong một phần tư bước sóng. Khi dây đi qua vị trí cân bằng, $\sin\omega t = 0$ và toàn bộ năng lượng là động năng. Nó tập trung ở các bụng, nơi dây chuyển động nhanh nhất. Một phần tư chu kì sau, dây đứng yên ở hình dạng cong nhất, và toàn bộ năng lượng là thế năng. Nó tập trung gần các nút, nơi dây nghiêng nhiều nhất. Hai lần trong mỗi chu kì, năng lượng chảy từ các bụng tới các nút rồi quay lại, mỗi chiều đi một phần tư bước sóng. Công suất đi qua một điểm, $-F_\mathrm{T}\,(\partial y/\partial x)(\partial y/\partial t)$ theo Chương 7, bằng không tại một nút, vì ở đó dây không chuyển động, và bằng không tại một bụng, vì ở đó dây nằm ngang. Kết quả của @der:stw-energy-loop cũng khớp với hai sóng chạy: mỗi sóng mang $\tfrac12\mu\omega^2A^2$ trên một đơn vị chiều dài, và hai sóng mang $\mu\omega^2A^2$ trên một đơn vị chiều dài, tức $\mu\omega^2A^2\lambda/4$ trên một phần tư bước sóng.

::: figure fig:stw-standing-energy {fig=m2-08-standing-energy width=1}
Động năng trên một đơn vị chiều dài (màu nhấn) và thế năng trên một đơn vị chiều dài (màu xám) dọc theo một bước sóng của một sóng dừng, (a) khi dây đi qua vị trí cân bằng, (b) một phần tám chu kì sau, (c) một phần tư chu kì sau, khi dây đứng yên. Hình dạng của dây được vẽ phía trên mỗi đồ thị. Hãy theo dõi năng lượng di chuyển từ các bụng (vòng tròn đặc) tới các nút (vòng tròn rỗng).
:::

::: check chk:stw-standing
1. Hai sóng có biên độ \qty{0.50}{cm} và bước sóng \qty{40}{cm} chạy ngược chiều nhau trên một sợi dây. Các nút cách nhau bao xa, và biên độ tại một bụng lớn bao nhiêu?
2. Vào những thời điểm nào trong một chu kì thì dây của @eq:stw-standing thẳng? Khi đó năng lượng của nó ở đâu?
3. Tìm biên độ của điểm nằm cách một nút một phần tám bước sóng, tính theo phần của biên độ tại một bụng.
:::
