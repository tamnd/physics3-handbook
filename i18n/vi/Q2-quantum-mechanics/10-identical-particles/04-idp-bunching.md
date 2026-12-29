---
title: Cùng nhau hay tránh nhau
source: content/Q2-quantum-mechanics/10-identical-particles/04-idp-bunching.md
source_hash: "8c38fe41"
translator: agent
reviewed_by: ""
---

Hai hạt không có điện tích ở trong một cái hộp và hoàn toàn không tác dụng lên nhau. Vị trí của hạt này có thể cho bạn biết điều gì về vị trí của hạt kia không? Với hai hạt khác loại thì không. Với hai hạt đồng nhất thì có. Mục này đo hiệu ứng ấy bằng một cái thước, trước hết trong một cái hộp, rồi với những nguyên tử rơi xuống một máy đếm.

## Khoảng cách trung bình

Con số đơn giản nhất để hỏi là trung bình của bình phương khoảng cách, $\langle(x_1 - x_2)^2\rangle$. Lấy một hạt ở trạng thái $a$ và một hạt ở $b$. Viết $\langle x\rangle_a$ cho trung bình của $x$ ở trạng thái $a$, và $x_{ab}$ cho tích phân của $a^*(x)\,x\,b(x)$ trên cả hộp.

::: derivation der:idp-distance (Cái dấu trong khoảng cách)
*Ba phần.* Nhân ra:
$$ \langle(x_1 - x_2)^2\rangle = \langle x_1^2\rangle + \langle x_2^2\rangle - 2\,\langle x_1x_2\rangle . $$

*Các bình phương.* Trong $\psi_\pm$, mỗi hạt ở $a$ hoặc ở $b$ với trọng số bằng nhau. Các số hạng chéo chứa tích phân của $a^*b$, và tích phân này bằng không. Vậy $\langle x_1^2\rangle = \langle x_2^2\rangle = \frac12\bigl(\langle x^2\rangle_a + \langle x^2\rangle_b\bigr)$, với cả hai dấu.

*Tích.* Ở đây các số hạng chéo ở lại. Hai số hạng thẳng cho $\langle x\rangle_a\langle x\rangle_b$. Mỗi số hạng chéo là một tích phân theo $x_1$ nhân với một tích phân theo $x_2$, và cả hai cùng cho $\pm|x_{ab}|^2$. Vậy
$$ \langle x_1x_2\rangle = \langle x\rangle_a\langle x\rangle_b \pm |x_{ab}|^2 . $$
:::

Ghép các phần lại:
$$ \langle(x_1 - x_2)^2\rangle_\pm = \langle x^2\rangle_a + \langle x^2\rangle_b - 2\,\langle x\rangle_a\langle x\rangle_b \mp 2\,|x_{ab}|^2 . $$ {#eq:idp-distance}
Nếu bỏ số hạng cuối, đây là kết quả cho hai hạt khác loại. Số hạng cuối thì mới. Hai boson ở gần nhau hơn thế, và hai fermion ở xa nhau hơn.

::: example ex:idp-box-distance (Trong hộp thì cách nhau bao xa?)
Hai hạt ở trong một cái hộp dài $L$, một ở $\psi_1$ và một ở $\psi_2$. Hãy tìm căn của trung bình bình phương khoảng cách cho hai hạt khác loại, cho hai boson, và cho hai fermion có cùng spin.

*Các số của hộp.* Vị trí trung bình là $\frac12L$ ở cả hai trạng thái. Trung bình của bình phương là $\langle x^2\rangle_n = L^2\,\bigl(\frac13 - \frac{1}{2n^2\pi^2}\bigr)$. Ta được $0{,}28267\,L^2$ và $0{,}32067\,L^2$. Tích phân của $\psi_1\,x\,\psi_2$ là $-16L/9\pi^2 = -0{,}1801\,L$, nên $2\,|x_{12}|^2 = 0{,}06489\,L^2$.

*Hai hạt khác loại.* $0{,}28267 + 0{,}32067 - 2 \times 0{,}25 = 0{,}10334$. Căn của nó là $0{,}321\,L$.

*Hai boson.* $0{,}10334 - 0{,}06489 = 0{,}03845$. Căn là $0{,}196\,L$.

*Hai fermion.* $0{,}10334 + 0{,}06489 = 0{,}16823$. Căn là $0{,}410\,L$.

*Đọc kết quả.* Hai fermion cách nhau xa khoảng gấp đôi hai boson. Ba cặp có cùng năng lượng, $E_1 + E_2$, và mật độ của từng hạt riêng lẻ cũng như nhau.
:::

@fig:idp-distance cho thấy nhiều hơn giá trị trung bình. Khoảng cách thường gặp nhất của hai boson là số không. Với hai fermion, đường cong bắt đầu từ số không, và đỉnh của nó ở hơn một phần ba hộp một chút.

::: figure fig:idp-distance {fig=q2-10-distance width=0.9}
Mỗi khoảng cách của hai hạt trong hộp, một ở $\psi_1$ và một ở $\psi_2$, có xác suất lớn đến đâu? Diện tích dưới mỗi đường cong bằng 1.
:::

## Đó không phải là một lực

Trông cứ như các boson hút nhau và các fermion đẩy nhau. Nhiều sách nói đến một "lực trao đổi". Nhưng một lực thì phải ứng với một số hạng trong Hamiltonian, và ở đây không có số hạng nào. Một lực sinh công khi khoảng cách thay đổi, còn năng lượng $E_1 + E_2$ thì không phụ thuộc vào dấu. Tốt hơn là nói đúng điều đang xảy ra: trong mọi cách sắp xếp hai hạt, cái dấu làm cho một số cách có xác suất lớn hơn và một số cách có xác suất nhỏ đi.

Khi nào bạn được quên cái dấu? Hãy nhìn $x_{ab}$. Nếu hai sóng $a$ và $b$ không chồng lên nhau, tích $a^*b$ bằng không ở khắp nơi, và tích phân cũng thế. Khi ấy @eq:idp-distance cho cùng kết quả với boson, với fermion và với hai hạt khác loại. Một electron trong ngón tay bạn và một electron trên Mặt Trăng không chồng lên nhau. Bạn không cần viết một hàm phản đối xứng cho hai hạt ấy, dù bạn được phép làm vậy. Đó là tin tốt, vì nếu không, ta chẳng thể nói về một electron mà không kéo theo mọi electron khác trên đời.

## Những nguyên tử rơi

Có thể thấy hiệu ứng này với các hạt tự do, không có hộp không? Năm 2007, một nhóm ở Amsterdam và Orsay đã làm được điều đó với hai loại heli [@jeltes2007]. Hai khối khí có gần như cùng nhiệt độ và cùng kích thước. Chỉ có họ hạt là khác nhau.

::: experiment xp:idp-falling (Những cặp nguyên tử rơi)
Một cái bẫy từ giữ một đám mây khoảng 70 000 nguyên tử heli ở nửa phần triệu kelvin. Đám mây dài và mảnh, và từ trên xuống dưới, độ lớn rms của nó chỉ là $s = \qty{12}{\micro m}$. Người ta tắt bẫy, và các nguyên tử rơi xuống. Trên một máy đếm ở phía dưới $\qty{63}{cm}$, mỗi nguyên tử đếm được cho biết vị trí và thời điểm của nó. Khi đến nơi, đám mây là một quả cầu mềm, to vài xentimét. Các nhà vật lí lấy mọi cặp nguyên tử và đo xem hai nguyên tử của cặp đến cách nhau bao xa. Rồi họ so số cặp ấy với số cặp mà sự ngẫu nhiên sẽ cho. Họ làm như thế với khoảng 1000 đám mây heli 4 và 1000 đám mây heli 3 [@jeltes2007].
:::

::: figure fig:idp-falling {fig=q2-10-falling width=1}
Số cặp có khoảng cách $d$ theo phương thẳng đứng, chia cho số cặp mà sự ngẫu nhiên cho [@jeltes2007]. Chấm đỏ: heli 4, boson. Chấm đen: heli 3, fermion. Các đường cong có dạng của @eq:idp-pairs, với độ tương phản nhỏ hơn.
:::

@fig:idp-falling cho thấy kết quả. Khi ở xa nhau, các nguyên tử của cả hai loại rơi xuống độc lập với nhau, và tỉ số bằng 1. Những cặp heli 4 cách nhau chưa tới một milimét thì quá nhiều. Những cặp heli 3 như thế thì quá ít. Vậy mà phần lớn thời gian các nguyên tử ở xa nhau, và trên đường rơi chúng hầu như không chạm vào nhau.

Điều gì đưa cặp hạt lại gần nhau? Lấy hai nguyên tử xuất phát ở các vị trí A và B trong đám mây, @fig:idp-two-ways. Sau đó, một nguyên tử đến điểm 1 và một nguyên tử đến điểm 2. Việc này có thể xảy ra theo hai cách. Hoặc nguyên tử từ A đến 1 và nguyên tử từ B đến 2. Hoặc nguyên tử từ A đến 2 và nguyên tử từ B đến 1. Cuối cùng thì cùng một việc đã xảy ra: một nguyên tử ở 1 và một nguyên tử ở 2. Không cái nhãn nào cho biết đó là cách nào. Vậy biên độ của hai cách cộng với nhau ở boson, và trừ nhau ở fermion.

::: figure fig:idp-two-ways {fig=q2-10-two-ways width=1 interactive=idp-pairs}
Hai nguyên tử xuất phát ở A và B rồi đến 1 và 2. Có hai cách, và cuối cùng không gì cho biết đó là cách nào. Biên độ của hai cách được cộng hoặc trừ. Trong hình động, từng cặp nguyên tử rơi xuống một máy đếm, và bạn thấy các khoảng cách làm đầy một biểu đồ tần suất.
:::

::: derivation der:idp-pairs (Gần thế nào thì là gần?)
*Một sóng ở xa.* Một nguyên tử đã đi quãng đường $D$ trong thời gian $t$ có động lượng $mD/t$. Ở đó, sóng của nó có số sóng $k = mD/\hbar t$.

*Điểm 1.* Cho B nằm cao hơn A một đoạn $r$. Nguyên tử từ B đi xa hơn một đoạn $r$. Điều này làm pha của sóng ở điểm 1 thay đổi $k_1r$.

*Điểm 2.* Cũng như thế, pha ở điểm 2 thay đổi $k_2r$. Nếu hai điểm cách nhau $d$, thì $k_1$ và $k_2$ khác nhau $md/\hbar t$.

*Hai cách.* Ở cách thứ nhất, nguyên tử từ B đến 2, và ở cách thứ hai, nó đến 1. Pha của hai cách khác nhau
$$ \delta = (k_1 - k_2)\,r = \frac{m\,r\,d}{\hbar t} . $$ {#eq:idp-phase}
Hai biên độ có độ lớn bằng nhau, với pha này ở giữa chúng, cho một xác suất tỉ lệ với $1 \pm \cos\delta$.

*Mọi cặp.* Các nguyên tử của một đám mây xuất phát ở nhiều khoảng cách $r$ khác nhau. Khi $d = 0$, mọi cặp đều có $\delta = 0$. Khi $d$ lớn, các cosin của những cặp ấy triệt tiêu nhau. Nếu đám mây là một hàm Gauss với độ lớn rms $s$, trung bình của cosin là $e^{-(d/\ell)^2}$ với $\ell = \hbar t/ms$.
:::

Vậy số cặp, chia cho số cặp do ngẫu nhiên, là
$$ g(d) = 1 \pm e^{-(d/\ell)^2} , \qquad \ell = \frac{\hbar t}{m\,s} . $$ {#eq:idp-pairs}
Tại $d = 0$, nó bằng 2 với boson và bằng 0 với fermion. Chỗ lõm và chỗ lồi có bề rộng $\ell$. Bề rộng này lớn nếu đám mây nhỏ, giống như hình ảnh ở phía sau một khe hẹp.

::: example ex:idp-helium-width (Bề rộng của chỗ lõm)
Các nguyên tử rơi $\qty{63}{cm}$. Hãy tính $\ell$ cho cả hai loại heli với $s = \qty{12}{\micro m}$.

*Thời gian.* $t = \sqrt{2 \times 0{,}63/9{,}81}\,\mathrm{s} = \qty{0.358}{s}$.

*Heli 3.* Khối lượng là $\qty{5.01e-27}{kg}$. Vậy $\ell = \hbar t/ms = \qty{0.63}{mm}$.

*Heli 4.* Khối lượng là $\qty{6.65e-27}{kg}$, và $\ell = \qty{0.47}{mm}$.

*So sánh.* Các bề rộng đo được là $0{,}75 \pm 0{,}07$ và $0{,}56 \pm 0{,}08$ milimét. Cả hai đều lớn hơn giá trị tính được một chút. Trong tỉ số của chúng, kích thước của đám mây tự triệt tiêu. Tỉ số ấy phải bằng nghịch đảo tỉ số các khối lượng, tức là 1,33, và giá trị đo được là $1{,}3 \pm 0{,}2$.
:::

Vì sao đường cong đo được chỉ lên đến 1,03 mà không lên đến 2? Đám mây dài $\qty{110}{\micro m}$, gấp chín lần bề dày của nó. Vậy theo @eq:idp-pairs, hình ảnh theo phương này chỉ rộng bằng một phần chín, chưa đến một phần mười milimét. Theo phương ấy, máy đếm làm nhoè các khoảng cách đi nửa milimét. Vì thế, phần lớn các cặp mà nó coi là gần thì chưa đủ gần. Độ nhoè lấy đi phần lớn độ tương phản, và nó làm như vậy với cả hai loại.

Các con số thì nhỏ, nhưng điều chúng nói lên thì mạnh. Những nguyên tử trung hoà, ở xa nhau và không có lực nào giữa chúng, đến nơi theo cặp hoặc tránh nhau. Một neutron trong hạt nhân quyết định chúng làm điều nào.

::: check chk:idp-bunching
1. Hai electron ở trong một cái hộp, một ở $\psi_1$ và một ở $\psi_2$. Một electron có spin hướng lên và electron kia có spin hướng xuống, và bạn đo cả spin. Đường nào trong ba đường cong của @fig:idp-distance ứng với chúng?
2. Đám mây heli 3 được làm lớn gấp đôi. Bề rộng $\ell$ của chỗ lõm thay đổi thế nào?
3. Một hạt ở nửa bên trái của một cái ống dài, và một hạt thứ hai cùng loại ở nửa bên phải. Một bức tường ở giữa ngăn chúng ra. Cái dấu có quan trọng đối với khoảng cách trung bình của chúng không?
:::
