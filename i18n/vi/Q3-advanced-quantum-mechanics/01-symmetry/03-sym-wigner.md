---
title: Định lí Wigner
source: content/Q3-advanced-quantum-mechanics/01-symmetry/03-sym-wigner.md
source_hash: "74855e38"
translator: agent
reviewed_by: ""
---

Bạn có hai loại toán tử giữ nguyên mọi xác suất. Biết đâu còn loại thứ ba, một thứ hoang dã chẳng tuyến tính mà cũng chẳng phản tuyến tính. Phép thử thứ nhất không cấm nó. Phép thử ấy chỉ hỏi độ lớn của các tích trong, và không nói gì về tổng. Eugene Wigner trả lời câu hỏi này trong cuốn sách năm 1931 của ông về nhóm và quang phổ nguyên tử [@wigner1931]. Không có loại thứ ba.

## Phát biểu

Trước hết, hãy nhớ lại một sự tự do mà bạn đã biết từ Q2. Hai danh sách $\lvert\psi\rangle$ và $e^{i\delta}\lvert\psi\rangle$ mô tả cùng một trạng thái, và không thí nghiệm nào phân biệt được chúng. Vậy một phép biến đổi trạng thái chỉ quy định danh sách mới sai kém một thừa số như thế. Ta được tuỳ ý chọn thừa số cho mỗi danh sách mới. Định lí nói rằng có một cách chọn tốt.

::: theorem thm:sym-wigner (Định lí Wigner) {lean="none: Mathlib has unitary operators and antilinear maps, but not this theorem"}
Giả sử một phép biến đổi mọi trạng thái của một hệ giữ nguyên mọi xác suất $|\langle\phi\vert\psi\rangle|^2$. Khi đó có thể chọn thừa số của các danh sách mới sao cho một toán tử duy nhất làm toàn bộ phép biến đổi. Toán tử này hoặc unita, hoặc phản unita. Nó được xác định, chỉ còn tuỳ ý một thừa số chung $e^{i\delta}$.
:::

Đó là **định lí Wigner**. (Ta bỏ qua hệ tầm thường chỉ có một trạng thái, vì ở đó hai loại là một.) Hãy để ý giả thiết ít đến thế nào: chỉ có những con số mà một máy đếm cho thấy được. Và hãy để ý kết luận nhiều đến thế nào. Bạn được cộng các trạng thái trước hay sau phép biến đổi, và kết quả như nhau. Vậy các quy tắc tuyến tính của cơ học lượng tử sống sót qua mọi phép biến đổi vượt qua phép thử thứ nhất.

## Hai trạng thái: quay quả cầu hoặc soi gương nó

Với một hệ có hai trạng thái, bạn có thể *nhìn thấy* chứng minh. Hệ ấy có thể là một spin, một photon hay một phân tử amoniac. Mỗi trạng thái của nó là một điểm trên quả cầu các hướng (@fig:spn-ball).

::: derivation der:sym-wigner-two (Chứng minh trên quả cầu)
Hai trạng thái dọc theo các hướng $\mathbf{n}$ và $\mathbf{m}$ có xác suất $\cos^2\frac{\vartheta}{2}$, trong đó $\vartheta$ là góc giữa hai hướng (@eq:spn-two-directions). Nếu mọi xác suất giữ nguyên thì mọi góc cũng giữ nguyên.

*Các trục đi đâu?* Các hướng $x$, $y$ và $z$ vuông góc với nhau từng đôi một. Vậy ảnh của chúng cũng thế. Gọi các ảnh ấy là $x'$, $y'$ và $z'$.

*Mọi điểm khác đi đâu?* Một hướng được xác định bởi ba góc của nó với các trục. Ảnh của nó làm đúng ba góc ấy với $x'$, $y'$ và $z'$. Vậy ảnh của ba trục quyết định ảnh của mọi điểm.

*Hai trường hợp.* Hãy giơ ba ngón tay làm $x'$, $y'$ và $z'$. Chúng khớp với bàn tay phải của bạn, như các trục cũ, hoặc khớp với bàn tay trái. Trong trường hợp thứ nhất, bạn đưa được các trục cũ đến các trục mới bằng một phép quay, và @eq:spn-turn cho một toán tử unita làm việc đó. Trong trường hợp thứ hai, trước tiên hãy dùng $\hat{K}$. Nó biến $(a, b)$ thành $(a^*, b^*)$, nên nó đổi dấu của $\phi$ trong @eq:spn-n-state. Trên quả cầu, đó là một cái gương đưa $y$ đến $-y$ và để yên $x$ và $z$. Sau nó, các trục khớp với bàn tay trái, và một phép quay làm nốt phần còn lại. Toàn bộ phép biến đổi là $\hat{U}\hat{K}$, một toán tử phản unita.
:::

Vậy với hai trạng thái, định lí trở thành một câu nói về quả cầu, @fig:sym-ball. Một phép biến đổi giữ nguyên mọi góc hoặc là một phép quay, hoặc là một cái gương rồi đến một phép quay. Phép quay là unita, còn gương là phản unita.

::: figure fig:sym-ball {fig=q3-01-ball width=1 interactive=sym-maps}
Hai trạng thái trên quả cầu các hướng, và ba trục. (a) Trước phép biến đổi. (b) Sau một phép quay. (c) Sau một cái gương hoán đổi $y$ và $-y$. Góc giữa hai trạng thái là $60°$ ở cả ba hình, nên xác suất của chúng là 0,75. Ở (a) và (b), các trục $x$, $y$, $z$ khớp với bàn tay phải, còn ở (c) chúng khớp với bàn tay trái. Trong hình động, bạn chọn phép biến đổi và di chuyển một trong hai trạng thái.
:::

::: example ex:sym-opposite (Một dụng cụ lật ngược mọi spin)
Bạn muốn có một dụng cụ lật mọi spin thành spin ngược lại: $\lvert{+\mathbf{n}}\rangle$ thành $\lvert{-\mathbf{n}}\rangle$, với mọi hướng $\mathbf{n}$, kể cả khi không ai biết $\mathbf{n}$. Có chế tạo được không?

*Phép thử thứ nhất.* Góc giữa hai hướng ngược lại bằng góc giữa hai hướng cũ. Vậy phép biến đổi giữ nguyên mọi xác suất.

*Loại toán tử.* Ảnh của $x$, $y$ và $z$ là $-x$, $-y$ và $-z$. Nửa vòng quay quanh $z$ đưa $-x$ và $-y$ trở về, nhưng để yên $-z$. Không phép quay nào làm được phần còn lại. Ba ảnh khớp với bàn tay trái, nên toán tử là phản unita.

*Toán tử.* Đặt dấu sao vào danh sách, rồi quay $180°$ quanh $y$:
$$ (a, b) \;\to\; (a^*, b^*) \;\to\; (-b^*, a^*) . $$ {#eq:sym-opposite}
Tích trong của danh sách cũ với danh sách mới là $-a^*b^* + b^*a^* = 0$. Trạng thái mới loại trừ trạng thái cũ, vậy nó đúng là trạng thái ngược lại.

*Dụng cụ.* Một dụng cụ tác dụng bằng một toán tử unita, còn toán tử này là phản unita. Bạn không chế tạo được nó.

*Đọc kết quả.* Nửa vòng quay quanh $y$ lật ngược các spin dọc theo $x$ và $z$. Nó để yên các spin dọc theo $y$. (Hãy thử trong hình động của @fig:sym-ball.) Bạn lật được bất cứ spin nào mà bạn biết hướng. Một dụng cụ cho tất cả các spin thì không có, dù bạn khéo đến đâu.
:::

## Số trạng thái bất kì

Bây giờ cho hệ có ba trạng thái, hoặc vô số trạng thái. Hình ảnh quả cầu không còn, nhưng chỉ với cả hệ thôi. *Hai* trạng thái bất kì loại trừ nhau, cùng với mọi tổng của chúng, làm thành một hệ có hai trạng thái. Hệ ấy có quả cầu của riêng nó. Trên quả cầu này, phép biến đổi là một phép quay hoặc một cái gương.

Vậy câu hỏi duy nhất là mọi quả cầu ấy có đồng ý với nhau không. Phép biến đổi có thể quay quả này mà soi gương quả kia không? Hãy lấy ba trạng thái, với ảnh của cơ sở được chọn theo cách tốt nhất, sao cho mọi danh sách thực giữ nguyên. Giả sử cặp 1 và 2 được quay, còn cặp 1 và 3 bị soi gương. Khi đó trong danh sách $(1, i, i)$, số thứ hai giữ nguyên là $i$, còn số thứ ba thành $-i$. Bây giờ hãy nhìn xác suất tìm thấy trạng thái này ở $(0, 1, 1)$. Trước phép biến đổi, tích trong tỉ lệ với $i + i = 2i$. Sau đó, nó là $i - i = 0$. Một xác suất đã thay đổi, và điều này bị cấm. Vậy một cái gương nghĩa là đâu cũng là gương, và một phép quay nghĩa là đâu cũng là phép quay.

Đó là ý chính, chưa phải chứng minh đầy đủ. Bước "chọn theo cách tốt nhất" cần cẩn thận đôi chút. Valentine Bargmann đã viết ra mọi bước cho số trạng thái bất kì [@bargmann1964].

## Loại nào trong hai loại?

Muốn tìm loại của một phép biến đổi, bạn không cần liệt kê các trạng thái. Với phép dời và phép quay thì có câu trả lời nhanh. Bạn có thể làm nửa phép dời, rồi làm nửa còn lại. Vậy toán tử ấy là một việc được làm hai lần. Hai toán tử unita làm liên tiếp là unita, và hai toán tử phản unita làm liên tiếp cũng là unita. Vậy toán tử của một phép dời hay một phép quay luôn là unita. Điều đó đúng với mọi phép biến đổi mà bạn cắt được thành hai nửa bằng nhau.

Câu trả lời nhanh này không dùng được cho những phép biến đổi không có một nửa. Không có nửa cái gương nào cả. Khi ấy bạn phải nhìn vào một hệ thức có chứa số $i$. Một toán tử phản unita biến $i$ này thành $-i$, và hệ thức cho bạn biết tự nhiên có cho phép điều đó không. Bạn sẽ làm như thế với cái gương của không gian ở Mục 5.

::: check chk:sym-wigner
1. Trên quả cầu các hướng, một phép biến đổi đưa $x$ đến $y$, $y$ đến $x$ và để yên $z$. Toán tử của nó là unita hay phản unita?
2. Một phép khác đưa $x$ đến $y$, $y$ đến $z$ và $z$ đến $x$. Nó thuộc loại nào? Phép quay nào làm được việc này?
3. Phép quay $360°$ không làm thay đổi trạng thái nào. Với spin một nửa, toán tử của nó là $-1$. Điều này có trái với định lí không?
:::
