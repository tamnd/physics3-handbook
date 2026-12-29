---
title: Hai spin cùng nhau
source: content/Q2-quantum-mechanics/09-spin-one-half/07-spn-two-spins.md
source_hash: "f98fe7bd"
translator: agent
reviewed_by: ""
---

Một nguyên tử hiđrô có hai spin, một của electron và một của proton. Một nguyên tử heli có hai electron. Trạng thái của hai spin là gì, và hai nửa cộng lại như thế nào? Câu trả lời có một điều bất ngờ: hai spin cùng nhau có thể biết một điều mà không spin nào biết một mình.

## Bốn trạng thái

Hãy hỏi cả hai spin dọc theo $z$. Có bốn cặp câu trả lời, nên có bốn trạng thái cơ sở:
$$ \lvert{+}{+}\rangle , \qquad \lvert{+}{-}\rangle , \qquad \lvert{-}{+}\rangle , \qquad \lvert{-}{-}\rangle . $$
Dấu thứ nhất thuộc về spin thứ nhất, và dấu thứ hai thuộc về spin thứ hai. Một trạng thái tổng quát có bốn biên độ, mỗi cặp một biên độ. Toán tử $\hat{\mathbf{S}}_1$ chỉ tác dụng lên dấu thứ nhất, và $\hat{\mathbf{S}}_2$ chỉ lên dấu thứ hai. Tổng của chúng, $\hat{\mathbf{S}} = \hat{\mathbf{S}}_1 + \hat{\mathbf{S}}_2$, là spin toàn phần.

Dọc theo $z$, các câu trả lời cộng lại. Bốn trạng thái có thành phần toàn phần là $+\hbar$, $0$, $0$ và $-\hbar$. Spin toàn phần là một mômen động lượng, nên nó phải đứng trên những cái thang của Chương 7. Cái thang có các bậc $+\hbar$, $0$ và $-\hbar$ là thang ứng với số 1. Nó dùng ba trạng thái. Còn thừa một trạng thái, và đó phải là một cái thang chỉ có một bậc, ở số không.

::: derivation der:spn-triplet (Ba trạng thái và một trạng thái)
*Ba.* Bắt đầu từ bậc trên cùng, $\lvert{+}{+}\rangle$, rồi bước xuống. Bước $\hat{S}_- = \hat{S}_{1-} + \hat{S}_{2-}$ lật một spin, khi thì spin thứ nhất, khi thì spin thứ hai:
$$ \hat{S}_-\,\lvert{+}{+}\rangle = \hbar\,\bigl(\lvert{-}{+}\rangle + \lvert{+}{-}\rangle\bigr) . $$
Chia cho độ dài, và bạn có trạng thái ở giữa. Bước thêm một bước nữa, bạn được $\lvert{-}{-}\rangle$.

*Một.* Trạng thái cuối có thành phần toàn phần bằng không, nên nó là $c\,\lvert{+}{-}\rangle + d\,\lvert{-}{+}\rangle$. Nó phải trực giao với trạng thái ở giữa, nên $c + d = 0$. Điều này quyết định nó, chỉ còn tự do một pha chung.

*Thử lại.* Từ nó, hãy bước lên. Cả $\lvert{+}{-}\rangle$ và $\lvert{-}{+}\rangle$ đều thành $\lvert{+}{+}\rangle$, với dấu ngược nhau, và tổng bằng không. Bước xuống cũng cho số không. Vậy cái thang chỉ có một bậc, và spin toàn phần bằng 0.
:::

Ba trạng thái có spin toàn phần bằng 1 là các **trạng thái triplet**:
$$ \lvert 1, 1\rangle = \lvert{+}{+}\rangle , \qquad \lvert 1, 0\rangle = \frac{\lvert{+}{-}\rangle + \lvert{-}{+}\rangle}{\sqrt2} , \qquad \lvert 1, -1\rangle = \lvert{-}{-}\rangle . $$ {#eq:spn-triplet}
Trạng thái có spin toàn phần bằng 0 là **trạng thái singlet**:
$$ \lvert 0, 0\rangle = \frac{\lvert{+}{-}\rangle - \lvert{-}{+}\rangle}{\sqrt2} . $$ {#eq:spn-singlet}
Chỉ một cái dấu phân biệt $\lvert 1, 0\rangle$ với $\lvert 0, 0\rangle$. Hai nam châm dọc theo $z$ không cho thấy khác biệt nào giữa chúng. Ở cả hai trạng thái, một spin hướng lên và spin kia hướng xuống.

## Hai spin đứng với nhau thế nào

Cái dấu trở nên quan trọng ngay khi bạn hỏi về góc giữa hai spin. Hãy bình phương spin toàn phần:
$$ \hat{\mathbf{S}}^2 = \hat{\mathbf{S}}_1^2 + \hat{\mathbf{S}}_2^2 + 2\,\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 . $$
Mỗi bình phương trong hai bình phương đầu là $\frac34\hbar^2$. Vế trái là $2\hbar^2$ ở triplet và 0 ở singlet. Vậy
$$ \hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 = +\tfrac14\hbar^2 \quad \text{(triplet)} , \qquad \hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 = -\tfrac34\hbar^2 \quad \text{(singlet)} . $$ {#eq:spn-scalar}
Hãy hình dung hai mũi tên dài $\sqrt{3/4}\,\hbar$, @fig:spn-two-arrows. Ở singlet, chúng ngược chiều nhau hoàn toàn. Ở triplet, chúng tạo với nhau góc $70{,}5°$, trong cả ba trạng thái. Người ta thường gọi hai trường hợp này là "song song" và "đối song". Từ thứ nhất không chính xác.

::: figure fig:spn-two-arrows {fig=q2-09-two-arrows width=0.9}
Hai spin vẽ thành mũi tên. Góc giữa chúng suy ra từ @eq:spn-scalar. (a) Ở một trạng thái triplet, tổng có độ dài $\sqrt2\,\hbar$. (b) Ở trạng thái singlet, tổng bằng không.
:::

::: example ex:spn-hydrogen-line (Vạch vô tuyến của hiđrô)
Trong nguyên tử hiđrô, spin của electron và spin của proton tác dụng lên nhau. Ở trạng thái cơ bản, điều này thêm vào một năng lượng $A\,\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2/\hbar^2$ với $A$ là một số dương. (a) Mức này tách ra như thế nào? (b) Các kính thiên văn vô tuyến thu được một vạch của hiđrô ở $\qty{1420.4}{MHz}$ [@ewen1951]. Hãy tìm $A$ và bước sóng.

*(a)* Ba trạng thái triplet đi lên $\frac14A$, còn singlet đi xuống $\frac34A$. Khoảng cách là $A$. Trung bình của bốn mức vẫn ở chỗ cũ, vì $3 \times \frac14 = \frac34$.

*(b)* $A = h \times \qty{1420.4}{MHz} = \qty{5.87e-6}{eV}$. Bước sóng là $c/\nu = \qty{21.1}{cm}$.

*Đọc kết quả.* Năng lượng này chỉ bằng một phần hai triệu năng lượng liên kết của nguyên tử. Thế mà khí lạnh giữa các ngôi sao vẫn phát sáng ở bước sóng ấy. Nhờ nó, người ta đã vẽ được các nhánh của Thiên Hà chúng ta.
:::

## Một cặp không có hướng

Mục 3 nói rằng spin nào cũng chỉ về một hướng nào đó. Vậy hai spin của một singlet chỉ về đâu?

::: example ex:spn-singlet-x (Singlet dọc theo $x$)
Hãy viết singlet bằng các trạng thái dọc theo $x$.

*Các tích.* Theo @eq:spn-x, tích của $\lvert{+x}\rangle$ cho spin thứ nhất và $\lvert{-x}\rangle$ cho spin thứ hai là
$$ \tfrac12\bigl(\lvert{+}{+}\rangle - \lvert{+}{-}\rangle + \lvert{-}{+}\rangle - \lvert{-}{-}\rangle\bigr) . $$
Tích theo thứ tự ngược lại là
$$ \tfrac12\bigl(\lvert{+}{+}\rangle + \lvert{+}{-}\rangle - \lvert{-}{+}\rangle - \lvert{-}{-}\rangle\bigr) . $$

*Hiệu.* Lấy tích thứ hai trừ tích thứ nhất, rồi chia cho $\sqrt2$. Các số hạng ở hai đầu triệt tiêu, và còn lại $(\lvert{+}{-}\rangle - \lvert{-}{+}\rangle)/\sqrt2$. Đó là singlet.

*Đọc kết quả.* Dọc theo $x$, singlet có cùng dạng như dọc theo $z$: một spin $+$ và spin kia $-$, với một dấu trừ giữa hai trường hợp.
:::

Điều này đúng với mọi hướng. Spin toàn phần bằng không, nên khi quay cả hai spin cùng nhau, phép quay không có gì để tác dụng lên. Trạng thái giữ nguyên. Không hướng nào trong nó là đặc biệt.

Vậy một nam châm đặt ở một trong hai spin cho $+\frac12\hbar$ và $-\frac12\hbar$ với xác suất $\frac12$ mỗi bên, theo mọi hướng. Không danh sách $(a, b)$ nào làm được thế. Spin thứ nhất của singlet không có trạng thái của riêng mình. Bạn cũng thấy điều đó từ các biên độ. Giả sử spin thứ nhất có danh sách $(a, b)$ và spin thứ hai có danh sách $(c, d)$. Khi đó cặp có các biên độ $ac$, $ad$, $bc$ và $bd$. Ở singlet, biên độ đầu và biên độ cuối bằng không, còn hai biên độ ở giữa thì khác không. Nếu $ac = 0$, thì $a$ hoặc $c$ bằng không, và một trong hai biên độ ở giữa cũng bằng không. Vậy không có những danh sách như thế.

Cặp spin có một trạng thái hoàn toàn xác định: spin toàn phần bằng không, chắc chắn như vậy. Từng phần của nó thì không có trạng thái nào.

## Hai bộ lọc

Cho hai spin của một singlet bay ra xa nhau, một sang trái và một sang phải. Mỗi bên có một bộ lọc, @fig:spn-two-filters (a). Hai bộ lọc hướng theo $\mathbf{n}$ và $\mathbf{m}$, với góc $\vartheta$ giữa chúng.

::: derivation der:spn-two-filters (Cả hai đi qua, hay chỉ một)
Viết singlet bằng các trạng thái dọc theo $\mathbf{n}$. Spin thứ nhất qua bộ lọc của mình với xác suất $\frac12$. Theo quy tắc chiếu, chỉ còn lại số hạng có $+$ ở bên trái, và ở số hạng đó, spin thứ hai ở trạng thái $\lvert{-\mathbf{n}}\rangle$.

Bây giờ bộ lọc thứ hai hỏi về $+$ dọc theo $\mathbf{m}$. Giữa $-\mathbf{n}$ và $\mathbf{m}$ là góc $180° - \vartheta$. Theo @eq:spn-two-directions, xác suất là $\cos^2(90° - \frac{\vartheta}{2}) = \sin^2\frac{\vartheta}{2}$.
:::

Vậy
$$ P_{++} = \tfrac12\sin^2\tfrac{\vartheta}{2} , \qquad P_{+-} = \tfrac12\cos^2\tfrac{\vartheta}{2} , $$ {#eq:spn-pairs}
và hai trường hợp kia có cùng xác suất: $P_{--} = P_{++}$ và $P_{-+} = P_{+-}$. Hãy cho mỗi kết quả số $+1$ hoặc $-1$ rồi nhân hai số của một cặp với nhau. Trung bình của các tích là
$$ P_{++} + P_{--} - P_{+-} - P_{-+} = \sin^2\tfrac{\vartheta}{2} - \cos^2\tfrac{\vartheta}{2} = -\cos\vartheta . $$ {#eq:spn-correlation}
Khi hai hướng bằng nhau, hai kết quả luôn trái dấu. Ở $90°$, chúng không liên quan gì đến nhau.

::: figure fig:spn-two-filters {fig=q2-09-two-filters width=1}
(a) Hai spin của một singlet bay đến hai bộ lọc. (b) Xác suất để cả hai đi qua ($P_{++}$, đỏ) và để spin thứ nhất đi qua còn spin thứ hai bị chặn ($P_{+-}$, đen), theo góc giữa hai bộ lọc.
:::

Spin đến bộ lọc nào trước có quan trọng không? Không. Công thức chỉ chứa góc, và bạn được cùng kết quả nếu bắt đầu từ bên phải. Người ở bên trái có thể dùng cách này gửi một tin nhắn không? Cũng không. Dù bên trái làm gì, bên phải vẫn thấy một nửa và một nửa. Mối liên hệ chỉ hiện ra khi người ta đem hai danh sách kết quả đặt cạnh nhau.

Có phải hai spin đã hẹn trước câu trả lời ngay từ đầu? Hai chiếc găng trong hai cái hộp đã là chiếc trái và chiếc phải trước khi có ai nhìn vào. Với hai bộ lọc cùng hướng, ý tưởng này dùng được. Với mọi góc cùng một lúc thì không, và thí nghiệm có thể phân xử. Đó là chủ đề của Tập Q5.

::: check chk:spn-two-spins
1. Hai spin ở trạng thái $(\lvert{+}{+}\rangle + \lvert{-}{-}\rangle)/\sqrt2$. Đây là trạng thái triplet, singlet hay không phải cả hai?
2. Hai bộ lọc phía sau một singlet nghiêng với nhau $60°$. Trong 1000 cặp, có bao nhiêu cặp mà cả hai spin đều đi qua?
3. Một cặp được chuẩn bị ở trạng thái $\lvert{+}{-}\rangle$. Xác suất để đo được spin toàn phần bằng 0 là bao nhiêu?
:::
