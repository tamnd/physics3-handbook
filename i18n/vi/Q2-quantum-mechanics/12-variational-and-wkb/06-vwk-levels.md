---
title: Đếm sóng giữa hai điểm quay lui
source: content/Q2-quantum-mechanics/12-variational-and-wkb/06-vwk-levels.md
source_hash: "a94aab9e"
translator: agent
reviewed_by: ""
---

Một sợi dây chỉ kêu ở những âm mà sóng của chúng vừa khít giữa hai đầu dây. Với sóng WKB, bạn đếm được như thế cho một hạt trong bất cứ thung lũng trơn tru nào. Bạn cần pha từ đầu này đến đầu kia, và một quy tắc cho biết điều gì xảy ra ở hai đầu.

## Hai bức tường cứng

Hãy lấy một cái hộp có những vách mà không gì lọt vào được. Sàn của nó có thể nhấp nhô. Hàm sóng bằng không ở cả hai vách, nên giữa chúng pha phải tăng thêm một số nguyên lần nửa vòng, tức $n\pi$:
$$ \int_{x_1}^{x_2}p(x)\,\mathrm{d}x = n\,\pi\hbar , \qquad n = 1, 2, 3, \dots $$ {#eq:vwk-hard}
Với sàn phẳng, $p$ không đổi, và ta được $p = n\pi\hbar/L$. Đó là các mức chính xác của cái hộp. Với cái sàn nghiêng của Chương 2, nó cho $\qty{9.14}{eV}$ cho trạng thái số 8, đúng như máy tính (@ex:sst-ramp).

## Tường mềm lùi ra xa hơn một chút

Ở điểm quay lui không có bức tường nào. Hạt dừng lại trên một con dốc, và sóng của nó rỉ sang bên kia một chút. Vậy sóng không nhất thiết phải bằng không ở $x_2$. Nó có thêm một ít chỗ, @fig:vwk-turning. Thêm bao nhiêu?

::: derivation der:vwk-quarter (Phần của một bức tường mềm)
*Mọi bức tường mềm đều giống nhau.* Gần $x_2$, thế năng gần như là một con dốc thẳng với lực $F$, nên $U - E = F(x - x_2)$. Đo khoảng cách từ điểm quay lui bằng độ dài
$$ \ell = \left(\frac{\hbar^2}{2mF}\right)^{1/3} , \qquad s = \frac{x - x_2}{\ell} . $$ {#eq:vwk-soft-length}
Khi đó phương trình Schrödinger là $\psi'' = s\,\psi$. Nó không còn chứa con số nào của bài toán. Vậy cùng một đường cong hợp với mọi bức tường mềm, chỉ khác ở chỗ được kéo giãn. Tên của nó là hàm Airy (math3:N4).

*Ở xa bức tường.* Đi xuống dốc một đoạn, đường cong này là một sóng WKB. Hãy tính pha của nó từ điểm quay lui:
$$ \psi \approx \frac{C}{\sqrt{p}}\,\sin\left(\frac1\hbar\int_{x}^{x_2}p\,\mathrm{d}x' + \beta\right) . $$ {#eq:vwk-soft-wall}
Với tường cứng, $\beta$ bằng không. Với tường mềm, nó là một góc cố định nào đó, và góc ấy như nhau cho mọi bức tường mềm.

*Khép sóng lại.* Một thung lũng có một bức tường mềm ở mỗi bên. Sóng tính từ đầu trái và sóng tính từ đầu phải phải là cùng một sóng. Điều này chỉ được khi pha giữa hai đầu cộng với hai phần $\beta$ bằng $n\pi$.

*Lấy góc từ một bài toán bạn đã biết.* Với dao động tử, tích phân của $p$ là nửa diện tích của một hình elip, $\pi E/\omega$. Các mức của nó là $\hbar\omega$ nhân với $\frac12, \frac32, \frac52, \dots$ (@eq:qho-levels). Vậy pha là $\pi E/\hbar\omega = (n - \frac12)\pi$, nếu bạn đếm từ $n = 1$. Hai bức tường phải bù phần $\frac12\pi$ còn thiếu. Mỗi bức cho
$$ \beta = \frac{\pi}{4} . $$
:::

Góc $\pi/4$ là một phần tám vòng. Vậy một bức tường mềm có tác dụng như một bức tường cứng đứng lùi ra ngoài thêm một phần tám bước sóng. Với phần này, bạn đếm được trong mọi thung lũng:
$$ \int_{x_1}^{x_2}\sqrt{2m\,\bigl(E - U(x)\bigr)}\;\mathrm{d}x = \left(n - \tfrac12\right)\pi\hbar , \qquad n = 1, 2, 3, \dots $$ {#eq:vwk-rule}
Ở đây $n$ là số bướu, như ở Chương 2. Quy tắc này dành cho hai bức tường mềm. @tbl:vwk-walls liệt kê các trường hợp khác.

| Hai bức tường | Pha $\frac1\hbar\int p\,\mathrm{d}x$ | Ví dụ |
| --- | --- | --- |
| hai tường cứng | $n\pi$ | một cái hộp |
| một tường cứng và một tường mềm | $\left(n - \frac14\right)\pi$ | một quả bóng trên sàn |
| hai tường mềm | $\left(n - \frac12\right)\pi$ | một vật treo vào lò xo |

: Điều kiện để có một mức. Mỗi bức tường mềm bớt đi $\frac14\pi$. {#tbl:vwk-walls}

::: figure fig:vwk-close {fig=q2-12-close width=1 interactive=vwk-phase}
Sóng WKB tính từ đầu trái (đen) và từ đầu phải (đỏ) của cùng một thung lũng, ở ba năng lượng. (a) Dưới mức thứ ba, hai sóng không khớp nhau. (b) Ở đúng mức, chúng là một sóng. (c) Trên mức ấy, chúng lại lệch nhau. Trên trang web, bạn chọn năng lượng và hình dạng của thung lũng.
:::

## Electron trong một cái nêm

Quy tắc này chính xác với cái hộp và với dao động tử. Đó là món quà riêng của hai bài toán ấy. Bây giờ hãy thử nó ở nơi nó phải làm việc thật.

::: example ex:vwk-wedge (Một electron trong cái nêm)
Thế năng là $U = F|x|$ với $F = \qty{1.0}{eV/nm}$. Vậy từ cả hai phía, một lực không đổi kéo electron về giữa. Hãy tìm các mức đầu tiên.

*Pha.* Các điểm quay lui nằm ở $\pm E/F$. Hai nửa cho cùng một tích phân:
$$ 2\int_0^{E/F}\sqrt{2m(E - Fx)}\,\mathrm{d}x = \frac{4\sqrt{2m}}{3F}\,E^{3/2} . $$

*Quy tắc.* Cho nó bằng $(n - \frac12)\pi\hbar$ rồi giải ra năng lượng:
$$ E_n = \left[\frac{3\pi}{4}\left(n - \frac12\right)\right]^{2/3}\left(\frac{\hbar^2F^2}{2m}\right)^{1/3} . $$

*Con số.* $\hbar^2/2m = \qty{0.0381}{eV.nm^2}$, nên thừa số cuối là $0{,}0381^{1/3} = \qty{0.3365}{eV}$. Với $n = 1, 2, 3, 4$, quy tắc cho 0,375, 0,781, 1,098 và $\qty{1.373}{eV}$.

*So sánh.* Máy tính tìm được 0,343, 0,787, 1,093 và $\qty{1.376}{eV}$. Mức thấp nhất cao hơn giá trị đúng 9 phần trăm. Mọi mức khác đều sai chưa đến 1 phần trăm.
:::

::: figure fig:vwk-levels {fig=q2-12-levels width=1}
Sai số của các mức WKB, tính bằng phần trăm, cho ba thung lũng. Dao động tử không có sai số. Với hai thung lũng kia, sai số giảm nhanh khi số bướu tăng. Nó chỉ lớn ở mức thấp nhất.
:::

@fig:vwk-levels cho cùng một bức tranh với hai thung lũng. Với $U \propto x^4$, mức thấp nhất lệch 18 phần trăm, mức thứ hai lệch 1,3 và mức thứ năm lệch 0,2. Một trạng thái cao có nhiều sóng giữa hai bức tường, nên bước sóng thay đổi ít từ sóng này sang sóng kế tiếp. Với trạng thái cơ bản, nửa sóng phải làm tất cả. Điều này ngược hẳn với các mục trước: phương pháp biến phân tốt nhất cho trạng thái cơ bản, còn WKB tốt nhất cho các trạng thái cao. Hai phương pháp chia nhau công việc.

## Mỗi trạng thái chiếm diện tích h

Đằng sau quy tắc này có một bức tranh. Hãy vẽ chuyển động trong mặt phẳng của vị trí và động lượng. Một hạt chạy tới chạy lui trong thung lũng sẽ đi vòng theo một đường cong kín ở đó. Nửa trên là $p(x)$, nửa dưới là $-p(x)$. Diện tích bên trong bằng hai lần tích phân trong @eq:vwk-rule, nên
$$ \oint p\,\mathrm{d}x = \left(n - \tfrac12\right)h . $$ {#eq:vwk-area}

::: figure fig:vwk-area {fig=q2-12-area width=1}
Bốn mức đầu, vẽ thành các đường cong kín trong mặt phẳng của vị trí và động lượng. (a) Một vật treo vào lò xo. (b) Cái nêm của @ex:vwk-wedge. Giữa hai đường cong kề nhau là diện tích $h$, dù thung lũng có hình dạng nào.
:::

Từ mức này sang mức kế tiếp, diện tích tăng thêm $h$, @fig:vwk-area. Bạn đã thấy điều này với lò xo ở Chương 4 (@fig:qho-phase), và bây giờ bạn biết nó đúng trong mọi thung lũng trơn tru. Vậy bạn đếm được các trạng thái mà không phải giải gì cả. Lấy diện tích trong mặt phẳng, chia cho $h$, và bạn có số trạng thái.

Bức tranh còn cho *khoảng cách* giữa các mức. Hãy để năng lượng tăng một chút, $\Delta E$. Ở mỗi chỗ, động lượng tăng $\Delta E/v$, vì $\mathrm{d}E/\mathrm{d}p = v$. Vậy diện tích tăng $\Delta E\oint\mathrm{d}x/v$. Tích phân ấy cộng thời gian của từng đoạn đường, và đó là chu kì $T$ của chuyển động. Cho một bậc, diện tích phải tăng $h$, nên
$$ E_{n+1} - E_n \approx \frac{h}{T} = hf . $$ {#eq:vwk-spacing}
Một hạt chạy tới chạy lui $f$ lần mỗi giây có các mức cách nhau $hf$. Nguyên tử của Bohr có tính chất này với các quỹ đạo lớn (@sec:bhr-limits). Ở đây nó hiện ra như một định luật chung. Với các mức cao, cơ học lượng tử và cơ học cũ cho cùng những tần số.

::: check chk:vwk-levels
1. Vì sao một bức tường mềm hạ các mức xuống, so với một bức tường cứng đặt ở cùng điểm quay lui?
2. Một thung lũng có tường cứng ở bên trái và tường mềm ở bên phải. Với trạng thái thứ năm, pha giữa chúng lớn bao nhiêu, tính theo đơn vị $\pi$?
3. Trong cái nêm, chu kì của chuyển động tăng theo năng lượng. @eq:vwk-spacing nói gì về khoảng cách giữa các mức? Hãy kiểm tra bằng các con số của @ex:vwk-wedge.
:::
