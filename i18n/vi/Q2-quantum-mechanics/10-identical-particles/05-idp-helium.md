---
title: Hai loại heli
source: content/Q2-quantum-mechanics/10-identical-particles/05-idp-helium.md
source_hash: "c5dd5a23"
translator: agent
reviewed_by: ""
---

Heli có nguyên tử đơn giản nhất với hai electron. Năm 1895, ánh sáng của nó làm mọi người đo nó phải bối rối. Các vạch chia thành hai nhóm, và không vạch nào nối một mức của nhóm này với một mức của nhóm kia. Có người nghĩ rằng chất khí ấy là hỗn hợp của hai nguyên tố. Nhưng không ai tách được chúng ra. Làm sao một loại nguyên tử lại hành xử như hai loại?

## Một vị trí và một spin

Đến đây, ta mới xét các electron có cùng spin. Bây giờ hãy cho các spin tham gia. Khi ấy trạng thái của một cặp có hai phần, một phần cho các vị trí và một phần cho các spin. Trong trường hợp đơn giản nhất, nó là một tích:
$$ \Psi = \psi(x_1, x_2) \times (\text{trạng thái của hai spin}) . $$ {#eq:idp-full}
Một lần hoán đổi đổi chỗ cả các vị trí *và* các spin. Với electron, cả tích phải đổi dấu. Có hai cách để làm điều đó. Hoặc phần không gian đổi dấu còn phần spin thì không, hoặc ngược lại.

Bạn đã biết các phần spin. Ba trạng thái triplet, có spin toàn phần 1, vẫn như cũ khi bạn hoán đổi hai spin (@eq:spn-triplet). Trạng thái singlet, có spin toàn phần 0, thì đổi dấu (@eq:spn-singlet). Vậy phải ghép chéo các phần với nhau, @fig:idp-space-spin:

- singlet đi với phần không gian đối xứng,
- triplet đi với phần không gian phản đối xứng.

::: figure fig:idp-space-spin {fig=q2-10-space-spin width=1}
Hai phần của trạng thái hai electron. Các hình vuông cho phần không gian, như trong @fig:idp-densities, và các mũi tên thay cho phần spin. Dấu trong mỗi ô là dấu mà cả trạng thái nhận được khi hoán đổi. Trong tự nhiên chỉ có hai ô mang dấu trừ.
:::

Cái bảng nhỏ này có một hệ quả lạ. Các spin của hai electron hầu như không cảm thấy nhau. Nhưng chúng quyết định cặp được có phần không gian nào. Và phần không gian quyết định hai electron ở gần nhau thường xuyên đến đâu.

## Trạng thái cơ bản không có lựa chọn

Đặt cả hai electron của heli vào 1s. Khi ấy phần không gian là $a(\vec r_1)\,a(\vec r_2)$. Nó đối xứng, và không có phần phản đối xứng nào, vì @eq:idp-pair cho số không. Vậy các spin phải tạo thành singlet. Hai hướng ngược nhau, đúng như bạn chờ đợi từ nguyên lí Pauli. Cái bảng nói thêm một chút: trạng thái ấy là singlet chứ không phải một trong các trạng thái triplet.

Bây giờ hãy nâng một electron lên 2s. Khi ấy cả hai dấu đều có thể, và có hai trạng thái khác nhau: 1s2s dưới dạng singlet và 1s2s dưới dạng triplet. Với 1s2p, 1s3s và mọi trạng thái khác cũng thế. Đó là câu đố của năm 1895. Một nhóm mức có spin toàn phần 0, và nhóm kia có spin toàn phần 1. Ánh sáng đẩy điện tích của electron và hầu như không đụng đến spin của nó. Vì vậy nó dẫn từ singlet sang singlet và từ triplet sang triplet, và gần như không bao giờ băng từ nhóm này sang nhóm kia.

::: figure fig:idp-helium-levels {fig=q2-10-helium-levels width=1}
Các mức của heli có một electron ở 1s, đo bằng electronvôn tính từ trạng thái cơ bản [@kramida2026]. Các vạch xám ở bên phải cho biết các mức của hiđrô sẽ nằm ở đâu dưới cùng giới hạn ấy, $\qty{24.59}{eV}$. Bản thân trạng thái cơ bản nằm rất xa bên dưới hình.
:::

Hãy nhìn @fig:idp-helium-levels. Có hai điều dễ thấy. Mỗi mức triplet nằm thấp hơn mức singlet cùng đôi với nó. Và hai mức đến gần nhau khi electron ngoài có $l$ lớn. Ở 1s3d, khoảng cách chỉ là $\qty{0.0004}{eV}$.

## Vì sao triplet nằm thấp hơn

Điều gì tạo ra hiệu $\qty{0.80}{eV}$ giữa hai mức 1s2s? Ý nghĩ đầu tiên là từ tính. Các spin là những nam châm nhỏ, và hai nam châm cùng chiều có năng lượng khác với hai nam châm ngược chiều. Nhưng ở khoảng cách $\qty{0.1}{nm}$, năng lượng này vào cỡ $10^{-4}\,\mathrm{eV}$. Nó chưa bằng một phần nghìn con số cần có.

Ý đúng là lực đẩy điện. Ở trạng thái triplet, phần không gian phản đối xứng, nên không bao giờ tìm thấy hai electron ở cùng một vị trí, và hiếm khi thấy chúng gần nhau. Ở trạng thái singlet, chúng ở gần nhau thường xuyên hơn mức ngẫu nhiên. Lực đẩy phụ thuộc vào khoảng cách, nên năng lượng trung bình của nó khác nhau.

::: derivation der:idp-exchange (Hai phần của năng lượng đẩy)
*Năng lượng đẩy.* Nó là $w(r_{12}) = e^2/4\pi\varepsilon_0r_{12}$, trong đó $r_{12}$ là khoảng cách của hai electron. Hãy lấy giá trị trung bình của nó với mật độ của @eq:idp-density, thay $x$ bằng $\vec r$.

*Phần trực tiếp.* Hai số hạng đầu của mật độ cho cùng một số. Cộng lại, chúng là
$$ J = \iint a(\vec r_1)^2\,b(\vec r_2)^2\,w(r_{12})\,\mathrm{d}V_1\,\mathrm{d}V_2 . $$
Đó là năng lượng đẩy của hai đám mây điện tích, một đám có dạng của $a^2$ và một đám có dạng của $b^2$.

*Số hạng chéo.* Nó cho $\pm K$ với
$$ K = \iint a(\vec r_1)\,b(\vec r_1)\,w(r_{12})\,a(\vec r_2)\,b(\vec r_2)\,\mathrm{d}V_1\,\mathrm{d}V_2 . $$

*Dấu của nó.* Hãy đọc $a\,b$ như một đám mây điện tích. Nó có vùng dương và vùng âm. Khi ấy $K$ là năng lượng của đám mây này trong trường của chính nó, được đếm hai lần. Năng lượng của một điện trường không bao giờ âm. Vậy $K > 0$.
:::

Vậy năng lượng đẩy trung bình là
$$ \langle w\rangle = J \pm K , $$ {#eq:idp-exchange}
với dấu cộng cho singlet và dấu trừ cho triplet. Hai mức cách nhau $2K$, và triplet là mức thấp hơn. Werner Heisenberg tìm ra điều này năm 1926 và dùng nó để giải câu đố của heli [@heisenberg1926]. Hiệu ứng ấy được gọi là **tương tác trao đổi**. Cái tên là một cái bẫy. Không có gì được trao đổi, và không có lực nào mới. Đó là lực đẩy bình thường của hai điện tích, và dấu của trạng thái quyết định cặp cảm thấy nó nhiều hay ít.

::: example ex:idp-helium-order (Đọc $K$ từ các mức)
Các mức 1s2s nằm ở 19,820 và $\qty{20.616}{eV}$, còn các mức 1s2p nằm ở 20,964 và $\qty{21.218}{eV}$. Mức nào là triplet? $K$ lớn bao nhiêu? Hãy so sánh với một electron chỉ thấy một điện tích.

*Thứ tự.* Trong mỗi cặp, triplet là mức thấp hơn.

*1s2s.* $2K = 20{,}616 - 19{,}820 = \qty{0.796}{eV}$, nên $K = \qty{0.398}{eV}$.

*1s2p.* $2K = \qty{0.254}{eV}$, nên $K = \qty{0.127}{eV}$. Ở đây tích $a\,b$ nhỏ hơn, vì 2p nhỏ ở nơi 1s lớn.

*Một điện tích.* Cho electron ngoài thấy hạt nhân và electron trong gộp lại như một điện tích $+e$. Khi ấy nó bị giữ với $13{,}606/2^2 = \qty{3.401}{eV}$. Giới hạn là $\qty{24.587}{eV}$, nên mức phải nằm ở $24{,}587 - 3{,}401 = \qty{21.186}{eV}$.

*Đọc kết quả.* Với 1s2p, giá trị này nằm giữa hai mức. Với 1s2s, cả hai mức nằm sâu hơn, trung bình là $\qty{1.0}{eV}$. Một electron s lặn vào đám mây bên trong và thấy hạt nhân nhiều hơn. Mục sau sẽ nói rõ điều này.
:::

Còn một điều phải nói. Phép tính dùng cùng những hàm $a$ và $b$ cho cả hai trạng thái. Thật ra các hàm tự điều chỉnh theo trạng thái. Ở triplet, các electron hiếm khi đến gần nhau, nên chúng che hạt nhân của nhau ít hơn. Vì thế cả hai nằm sâu hơn một chút. Những phép tính chính xác cho thấy phần lớn chỗ năng lượng thấp hơn ấy đến từ lực hút mạnh hơn này [@boyd1984]. Thứ tự các mức vẫn đúng như ta đã tìm, và lí do đứng sau nó, tức là cái dấu, cũng vậy.

## Một trạng thái không xuống được

Trạng thái triplet thấp nhất, 1s2s, ở trong một tình thế lạ. Bên dưới nó chỉ có trạng thái cơ bản, và đó là một singlet. Muốn xuống, một electron phải lật spin của mình, mà ánh sáng hầu như không bao giờ làm điều đó. Vậy là nguyên tử chờ. Năm 2009, thời gian sống trung bình của nó được đo với những nguyên tử lạnh, và kết quả là khoảng 7900 giây, hơn hai giờ [@hodgman2009]. Một trạng thái kích thích bình thường biến mất sau vài nanô giây.

Bạn đã gặp những nguyên tử này rồi. Trong @sec:idp-bunching, heli rơi xuống một máy đếm thấy được từng nguyên tử. Các nguyên tử ấy ở trạng thái này. Mỗi nguyên tử mang $\qty{19.8}{eV}$ và giải phóng nó khi đập vào máy đếm. Một nguyên tử ở trạng thái cơ bản sẽ không để lại dấu vết nào.

Quy tắc ấy cũng có tác dụng trong những nguyên tử lớn hơn. Nếu hai electron được chọn giữa vài hàm của cùng một lớp, chúng lấy những hàm khác nhau và hướng spin về cùng một phía. Khi ấy phần không gian của chúng phản đối xứng, và lực đẩy nhỏ hơn. Vì lí do này, trong sắt số electron hướng lên nhiều hơn số electron hướng xuống là bốn. Mômen của nguyên tử sắt từ đó mà ra.

::: check chk:idp-helium
1. Vì sao không có trạng thái triplet của heli với cả hai electron ở 1s?
2. Một cặp electron có phần không gian đối xứng. Có thể cả hai spin cùng hướng lên không?
3. Các mức 1s4p của heli nằm ở 23,708 và $\qty{23.742}{eV}$. Mức nào là triplet, và $K$ lớn bao nhiêu?
:::
