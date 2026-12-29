---
title: Những lời đoán đầu tiên
source: content/Q2-quantum-mechanics/12-variational-and-wkb/02-vwk-first-guesses.md
source_hash: "125a9a0e"
translator: agent
reviewed_by: ""
---

Một phương pháp mới nên được thử trước hết ở nơi bạn kiểm tra được. Vậy ta hãy đoán trạng thái cơ bản của cái hộp và của hiđrô, như thể chưa từng thấy các trạng thái thật. Phương pháp cần ba bước. Chọn một hàm có hình dạng chung đúng. Tính năng lượng trung bình của nó. Nếu hàm có một số tự do, hãy vặn số ấy cho đến khi năng lượng thấp nhất.

## Một mẹo cho động năng

Năng lượng trung bình có hai phần. Phần thế năng là tích phân của $U(x)$ trên mật độ. Phần động năng chứa đạo hàm bậc hai của lời đoán, mà các lời đoán lại hay có góc gãy. Lấy tích phân từng phần, ta được một dạng tốt hơn:
$$ -\frac{\hbar^2}{2m}\int\phi\,\phi''\,\mathrm{d}x = \frac{\hbar^2}{2m}\int(\phi')^2\,\mathrm{d}x . $$ {#eq:vwk-kinetic}
Số hạng ở hai đầu bằng không, vì $\phi$ bằng không ở đó. Công thức này đúng với hàm thực, và cho một trạng thái cơ bản ta không cần hàm nào khác.

Dạng mới có một ý nghĩa nhìn thấy được. Động năng nằm trong các độ dốc. Một hàm sóng dốc thì tốn động năng, một hàm sóng phẳng thì không tốn gì. Trạng thái cơ bản là cách dàn xếp tốt nhất giữa hai mong muốn. Hạt muốn ở nơi thế năng thấp, và nó muốn có những sườn thoai thoải.

## Một parabol trong hộp

Một lời đoán cho cái hộp phải bằng không ở cả hai vách, và nên có một chỗ nhô lên ở giữa. Hàm đơn giản nhất thuộc loại này là một parabol.

::: example ex:vwk-parabola (Một parabol trong hộp)
Lấy $\phi = x(L - x)$ cho một cái hộp dài $L$. Hãy tìm năng lượng trung bình của nó, và so với mức chính xác.

*Chuẩn.* $\int_0^Lx^2(L - x)^2\,\mathrm{d}x = L^5\left(\frac13 - \frac12 + \frac15\right) = \frac{L^5}{30}$.

*Độ dốc.* $\phi' = L - 2x$, và $\int_0^L(L - 2x)^2\,\mathrm{d}x = \frac{L^3}{3}$.

*Năng lượng.* Thương của hai kết quả là $10/L^2$, nên
$$ \langle E\rangle = \frac{\hbar^2}{2m}\,\frac{10}{L^2} . $$
Mức chính xác có $\pi^2 = 9{,}870$ ở chỗ số 10 (@eq:sst-box).

*So sánh.* $10/\pi^2 = 1{,}0132$. Lời đoán cao hơn giá trị thật 1,3 phần trăm.

*Đọc kết quả.* Bạn đã tìm ra trạng thái cơ bản của một cái hộp mà không cần hàm sin, cũng không cần phương trình vi phân. Tiện thể, giờ bạn còn biết rằng $\pi^2$ nhỏ hơn 10.
:::

::: figure fig:vwk-guesses {fig=q2-12-guesses width=1}
Ba lời đoán cho một cái hộp, vẽ màu đỏ, và trạng thái cơ bản chính xác, vẽ màu đen. Tất cả đều đã chuẩn hoá. Dưới mỗi hình là năng lượng trung bình của lời đoán, tính theo đơn vị $E_1$. (a) Parabol. (b) Một cái lều. (c) Một quả chuông có hai đầu phẳng, $x^2(L - x)^2$. Cái lều và quả chuông có cùng năng lượng, và cả hai đều kém, nhưng vì những lí do khác nhau.
:::

@fig:vwk-guesses so sánh ba lời đoán. Cái lều có một đỉnh nhọn. Quả chuông bắt đầu bằng một đoạn phẳng ở mỗi vách, nên vào sâu hơn nó phải dốc. Tình cờ cả hai đều có năng lượng $12/\pi^2 = 1{,}216$ theo đơn vị $E_1$. Parabol không mắc lỗi nào trong số này.

Xét như một *trạng thái*, parabol tốt đến đâu? Độ chồng phủ với trạng thái chính xác cho một phần bằng 0,9986 (@eq:sst-overlap). Phần sai lớn nhất là $\psi_3$, chiếm 0,0014. Trạng thái 2 không có mặt, vì parabol đối xứng qua chính giữa. Vậy phần sai chỉ khoảng một phần nghìn, nhưng nó tốn một phần trăm năng lượng, vì $E_3 = 9E_1$.

## Hiđrô với đường cong sai

Bây giờ đến một lời đoán có một số tự do. Trạng thái cơ bản thật của hiđrô là $e^{-r/a_0}$ (@eq:hyd-ground). Hãy giả vờ như bạn không biết nó, và thử một đường hình chuông, tức một hàm Gauss. Nhiều người sẽ làm thế, vì hàm Gauss dễ lấy tích phân.

::: example ex:vwk-gauss (Một hàm Gauss cho hiđrô)
Lấy $\phi = e^{-\alpha r^2/a_0^2}$ với một số tự do $\alpha$. Hãy tìm năng lượng trung bình thấp nhất.

*Động năng.* Độ dốc là $-2\alpha r\phi/a_0^2$. Với các lớp vỏ $4\pi r^2\,\mathrm{d}r$, các tích phân cho $\langle T\rangle = 3\alpha E_\mathrm{R}$. Một đám mây hẹp có $\alpha$ lớn và động năng lớn.

*Thế năng.* Trung bình của $1/r$ là $\sqrt{8\alpha/\pi}/a_0$, nên $\langle U\rangle = -2\sqrt{8\alpha/\pi}\,E_\mathrm{R}$. Một đám mây hẹp thì ở gần proton hơn.

*Giá trị tốt nhất.* Tổng là $E_\mathrm{R}\left(3\alpha - 2\sqrt{8\alpha/\pi}\right)$. Cho đạo hàm bằng không: $3 = \sqrt{8/(\pi\alpha)}$, nên $\alpha = 8/(9\pi) = 0{,}283$.

*Năng lượng.* Thay vào:
$$ \langle E\rangle = -\frac{8}{3\pi}\,E_\mathrm{R} = -0.849\,E_\mathrm{R} = -\qty{11.5}{eV} . $$

*Đọc kết quả.* Giá trị thật là $-\qty{13.6}{eV}$. Lời đoán nằm cao hơn 15 phần trăm, ở đúng phía mà nó phải nằm.
:::

::: figure fig:vwk-gauss {fig=q2-12-gauss width=1 interactive=vwk-guess}
Một hàm Gauss làm lời đoán cho hiđrô. (a) Năng lượng trung bình theo số tự do $\alpha$. Điểm thấp nhất nằm trên mức thật (đường đỏ). (b) Hàm Gauss tốt nhất (đỏ) và trạng thái cơ bản thật (đen). Hàm Gauss quá thấp ở proton, và quá thấp ở xa bên ngoài. Trên trang web, bạn tự tay thay đổi độ rộng và hình dạng của lời đoán.
:::

Một số tự do là điều tốt, nhưng nó chỉ chọn được thành viên tốt nhất của một *họ*. Không hàm Gauss nào có hình dạng đúng, nên không $\alpha$ nào dẫn tới $-\qty{13.6}{eV}$. Nếu trạng thái thật thuộc về họ ấy, phương pháp sẽ tìm ra nó. Hãy thử họ $e^{-r/s}$ với độ dài tự do $s$, và bạn được $s = a_0$ cùng với mức chính xác.

## Lời đoán sai ở đâu?

Hàm Gauss tốt nhất sai ở chỗ nào? @fig:vwk-gauss (b) cho thấy hai lỗi. Trạng thái thật có một mũi nhọn ở proton, gọi là **đỉnh nhọn**. Hàm Gauss thì tròn ở đó, và mật độ của nó ở proton chỉ bằng 0,24 mật độ thật. Còn ở xa bên ngoài, hàm Gauss tắt đi quá nhanh. Người ta gặp electron thật ở ngoài $5a_0$ trong 28 trên 10 000 trường hợp, còn hàm Gauss cho 3 phần triệu.

Ở đây bạn đã biết sự thật. Bạn có tìm được lỗi của một lời đoán khi không ai biết trạng thái thật không? Có. Một trạng thái thật thoả mãn $\hat{H}\psi = E\psi$. Vậy phân số
$$ E_\mathrm{loc}(\mathbf{r}) = \frac{\hat{H}\phi}{\phi} $$ {#eq:vwk-local}
có cùng một giá trị $E$ ở mọi nơi, nếu $\phi$ là một trạng thái thật. Với một lời đoán, nó thay đổi từ chỗ này sang chỗ khác. Nó được gọi là năng lượng cục bộ, và trung bình của nó trên mật độ $|\phi|^2$ là năng lượng trung bình $\langle E\rangle$.

::: figure fig:vwk-local {fig=q2-12-local width=1}
Năng lượng cục bộ của hàm Gauss tốt nhất cho hiđrô. Với trạng thái thật, nó sẽ là đường đỏ. Nó cho thấy lời đoán kém ở đâu: ở sát proton, và ở xa bên ngoài. Đường xám cho thấy người ta gặp electron ở đâu.
:::

Với hàm Gauss, năng lượng cục bộ là
$$ E_\mathrm{loc} = E_\mathrm{R}\left(6\alpha - \frac{4\alpha^2r^2}{a_0^2} - \frac{2a_0}{r}\right) . $$
@fig:vwk-local vẽ nó ra. Ở sát proton, nó lao xuống $-\infty$. Thế năng cũng lao xuống như thế, và một đỉnh tròn không có động năng nào để bù lại. Đỉnh nhọn của trạng thái thật có đúng nhiệm vụ này. Ở khoảng giữa, từ chừng $0{,}7a_0$ đến $2{,}5a_0$, nó không lệch khỏi mức thật quá $\qty{9}{eV}$. Vậy hình vẽ cho biết phải sửa chỗ nào, và để dùng nó, bạn không cần biết gì về sự thật.

::: check chk:vwk-first-guesses
1. Vì sao bạn không được lấy $\phi = 1$, một hằng số, làm lời đoán cho cái hộp? @eq:vwk-kinetic nói gì về năng lượng của nó, và vì sao định lí không hỏng?
2. Giá trị tốt nhất của một số tự do làm cho năng lượng trung bình thấp nhất. Nó có làm cho độ chồng phủ với trạng thái thật lớn nhất không?
3. Năng lượng cục bộ của $\phi = x(L - x)$ trong một cái hộp là $\dfrac{\hbar^2}{m\,x(L - x)}$. Ở đâu lời đoán có năng lượng quá thấp, và ở đâu quá cao?
:::
