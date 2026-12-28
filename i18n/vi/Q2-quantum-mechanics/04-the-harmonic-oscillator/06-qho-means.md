---
title: Giá trị kì vọng từ chiếc thang
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/06-qho-means.md
source_hash: "c9c0414a"
translator: agent
reviewed_by: ""
---

Ở trạng thái $n = 7$, hạt đi xa khỏi điểm giữa bao nhiêu? Cách làm trực tiếp là một tích phân của $x^2$ nhân với bình phương của một đa thức bậc 7. Chiếc thang thì cho câu trả lời với mọi $n$ cùng một lúc, không cần tích phân. Nó còn cho bạn biết phân tử nhận được ánh sáng nào.

## Vị trí và động lượng trên chiếc thang

Hãy cộng hai toán tử trong @eq:qho-ladder, và đạo hàm biến mất. Hãy trừ chúng, và $\xi$ biến mất. Vậy vị trí và động lượng đều là tổng của một bước lên và một bước xuống:
$$ x = \frac{x_0}{\sqrt2}\,\bigl(\hat{a} + \hat{a}^\dagger\bigr) , \qquad \hat{p} = \frac{i\hbar}{\sqrt2\,x_0}\,\bigl(\hat{a}^\dagger - \hat{a}\bigr) . $$ {#eq:qho-xp}
Cho $x$ tác dụng lên một trạng thái. Theo @eq:qho-roots, hai trạng thái kề bên hiện ra:
$$ x\,\psi_n = \frac{x_0}{\sqrt2}\,\bigl(\sqrt n\;\psi_{n-1} + \sqrt{n + 1}\;\psi_{n+1}\bigr) . $$ {#eq:qho-neighbours}
Bây giờ, mọi giá trị kì vọng chỉ còn là chuyện đếm. Hai trạng thái khác nhau thì không chồng phủ lên nhau, còn mỗi trạng thái có chuẩn bằng 1 (@eq:sst-orthonormal). Vậy một tích phân của $\psi_m\psi_k$ bằng 1 hoặc 0.

Trước hết là vị trí trung bình. Trong $\int\psi_n\,x\,\psi_n\,\mathrm{d}x$, trạng thái $\psi_n$ chỉ gặp hai trạng thái kề bên, không bao giờ gặp chính nó. Vậy $\langle x\rangle = 0$. Cũng vì lí do ấy, $\langle p\rangle = 0$.

::: derivation der:qho-spreads (Hai độ tản mạn)
Trung bình của $x^2$ là tích phân của $(x\psi_n)^2$. Hãy bình phương @eq:qho-neighbours. Số hạng chéo có tích phân bằng 0, còn hai bình phương mỗi cái cho 1, nhân với thừa số của nó:
$$ \langle x^2\rangle = \tfrac12x_0^2\,\bigl(n + (n + 1)\bigr) = \bigl(n + \tfrac12\bigr)\,x_0^2 . $$
Với động lượng, một lần tích phân từng phần chuyển một $\hat{p}$ sang phía bên kia, và $\langle p^2\rangle$ là tích phân của $|\hat{p}\psi_n|^2$. Dấu trừ trong @eq:qho-xp đứng trước số hạng chéo, mà số hạng ấy lại cho 0. Vậy
$$ \langle p^2\rangle = \frac{\hbar^2}{2x_0^2}\,\bigl(n + (n + 1)\bigr) = \bigl(n + \tfrac12\bigr)\,\frac{\hbar^2}{x_0^2} . $$
:::

Cả hai giá trị trung bình đều bằng không, nên đây là bình phương của các độ tản mạn. Hãy nhân chúng với nhau rồi khai căn. Độ dài $x_0$ biến mất:
$$ \Delta x\,\Delta p = \bigl(n + \tfrac12\bigr)\,\hbar . $$ {#eq:qho-product}
Ở trạng thái thấp nhất, tích này là $\hbar/2$, giá trị nhỏ nhất mà tự nhiên cho phép. Mỗi bậc thêm vào một $\hbar$.

Với cacbon monoxit, độ dài của liên kết có độ tản mạn $\qty{3.37}{pm}$ ở trạng thái thấp nhất và $\qty{5.83}{pm}$ ở trạng thái $n = 1$. Đó là 3 % và 5 % của độ dài liên kết. Chuyển động cũng không hề chậm. Ở trạng thái thấp nhất, hai nguyên tử lại gần nhau hoặc ra xa nhau với một tốc độ có độ tản mạn $\qty{1.4}{km/s}$.

## Mỗi bên một nửa

Bao nhiêu phần năng lượng nằm trong chuyển động, và bao nhiêu nằm trong lò xo? Với $x_0^2 = \hbar/(m\omega)$, hai giá trị trung bình cho
$$ \frac{\langle p^2\rangle}{2m} = \tfrac12m\omega^2\langle x^2\rangle = \tfrac12\bigl(n + \tfrac12\bigr)\,\hbar\omega . $$ {#eq:qho-half}
Ở mọi trạng thái, mỗi bên có một nửa năng lượng. Quả bóng trên lò xo cũng theo quy tắc ấy, nếu bạn lấy trung bình trong một chu kì. Cả $\langle x^2\rangle$ của nó cũng thế, $\frac12A_n^2$ với điểm quay lui của @eq:qho-turning. Một trạng thái thì không dao động, nhưng các giá trị trung bình của nó là của một quả bóng đang dao động.

@fig:qho-phase vẽ lại điều này. Một trục là vị trí, trục kia là động lượng. Trong mặt phẳng ấy, quả bóng trên lò xo chạy theo một elip. Tính theo đơn vị $x_0$ và $\hbar/x_0$, elip là một đường tròn bán kính $\sqrt{2n + 1}$. Diện tích của nó là $2\pi\hbar\,(n + \frac12) = h\,(n + \frac12)$. Vậy từ trạng thái này sang trạng thái kế tiếp, diện tích tăng đúng một $h$. Trước khi có phương trình sóng, các nhà vật lí đã tìm các mức theo cách này. Họ chỉ cho phép những quỹ đạo có diện tích bằng một số nguyên lần $h$. Với dao động tử, họ chỉ thiếu mất cái một nửa.

::: figure fig:qho-phase {fig=q2-04-phase width=1}
(a) Vị trí và động lượng của một quả bóng có các năng lượng từ $E_0$ đến $E_4$. Vành giữa hai đường kề nhau lúc nào cũng có diện tích $h$. (b) Hai độ tản mạn của các trạng thái, $\Delta x/x_0$ và $\Delta p\,x_0/\hbar$. Chúng bằng nhau và tăng theo $\sqrt{n + \frac12}$. Đường đứt nét là $\sqrt n$.
:::

::: example ex:qho-x4 (Trung bình của luỹ thừa bốn)
Về sau bạn sẽ cần trung bình của $x^4$, khi lò xo không đúng hẳn là một parabol. Nó là tích phân của $(x^2\psi_n)^2$. Vậy hãy cho $x$ tác dụng hai lần, và chỉ viết các thừa số:
$$ x^2\,\psi_n = \tfrac12x_0^2\,\Bigl(\sqrt{n(n - 1)}\;\psi_{n-2} + (2n + 1)\,\psi_n + \sqrt{(n + 1)(n + 2)}\;\psi_{n+2}\Bigr) . $$
Số hạng có $\psi_n$ đến từ hai nguồn: lên rồi xuống, với thừa số $n + 1$, và xuống rồi lên, với thừa số $n$. Bây giờ hãy bình phương ba thừa số rồi cộng lại:
$$ \langle x^4\rangle = \tfrac14x_0^4\,\bigl(n(n - 1) + (2n + 1)^2 + (n + 1)(n + 2)\bigr) = \tfrac34x_0^4\,\bigl(2n^2 + 2n + 1\bigr) . $$ {#eq:qho-x4}
Với $n = 0$, nó bằng $\frac34x_0^4$. Vì $s = x_0/\sqrt2$, đó là $3s^4$, đúng như một hàm Gauss phải có.
:::

## Ánh sáng làm được những bước nào

Ở phần mở đầu chương, phân tử bước lên một bậc $\qty{0.27}{eV}$. Vì sao nó không bước hai bậc một lúc, với một photon $\qty{0.53}{eV}$? Xét riêng các mức thì chẳng có gì cấm.

Điện trường của ánh sáng kéo hai đầu tích điện của phân tử. Tác động của nó lên hàm sóng tỉ lệ với $x$. Một sóng $\psi_n$ bị đẩy như thế sẽ có thêm một chút $x\,\psi_n$. Khi đó @eq:qho-neighbours cho biết thứ được thêm vào: $\psi_{n-1}$ và $\psi_{n+1}$, ngoài ra không có gì khác. Vậy ánh sáng đưa hạt trên lò xo lên một bậc hoặc xuống một bậc:
$$ n \to n \pm 1 . $$ {#eq:qho-rule}
Ở Chương 2, khi ánh sáng nâng một electron trong một lớp mỏng, số $n$ không thay đổi (@eq:sst-photon). Ở đó, ánh sáng nâng electron ra khỏi một liên kết chứ không đẩy nó dọc theo $x$. Ở đây ánh sáng đẩy dọc theo $x$ thật, và số ấy buộc phải thay đổi.

@fig:qho-table cho thấy cùng điều đó dưới dạng một bảng. Số ở hàng $m$, cột $n$ là tích phân của $\psi_m\,x\,\psi_n$. Chỉ những ô nằm sát đường chéo có số. Độ mạnh của một bước tỉ lệ với bình phương của số trong ô, tức là với số lớn hơn trong hai số. Bước từ 1 lên 2 mạnh gấp đôi bước từ 0 lên 1.

::: figure fig:qho-table {fig=q2-04-table width=1}
Hai bảng cho các trạng thái từ 0 đến 5. Số ở hàng $m$, cột $n$ là (a) tích phân của $\psi_m\,x\,\psi_n$ theo đơn vị $x_0$, (b) tích phân của $\psi_m\,x^2\,\psi_n$ theo đơn vị $x_0^2$. Các ô trống bằng không, đúng hoàn toàn.
:::

Phân tử thật có theo quy tắc này không? Gần như thế. Cacbon monoxit có một dải yếu ở gần $\qty{4260}{cm^{-1}}$, ứng với các phân tử đi từ 0 lên 2 chỉ trong một bước. Nó yếu hơn dải thứ nhất 130 lần [@maki1992]. Một lò xo hoàn hảo, bị đẩy đúng tỉ lệ với $x$, thì hoàn toàn không có dải này. Vậy dải yếu ấy nói cho ta hai điều. Cái giếng không đúng hẳn là một parabol, và điện tích ở hai đầu không tăng đều theo $x$. Ánh sáng đẩy một sóng như thế nào, và nhanh đến đâu, là chủ đề của Chương 13. Còn quy tắc thì ở lại.

::: check chk:qho-means
1. Ở một trong các trạng thái, hạt trên lò xo có $\Delta x = 1{,}58\,x_0$. Đó là trạng thái nào, và $\Delta p$ bằng bao nhiêu?
2. Tìm tích phân của $\psi_4\,x\,\psi_3$, và tích phân của $\psi_5\,x\,\psi_3$.
3. Một người bạn nói: "Ở trạng thái thấp nhất, hai nguyên tử chỉ có thế năng, vì chúng nằm yên." Hãy sửa lại cho bạn ấy, bằng các con số của cacbon monoxit.
:::
