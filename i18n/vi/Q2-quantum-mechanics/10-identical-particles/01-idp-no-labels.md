---
title: Không có nhãn
source: content/Q2-quantum-mechanics/10-identical-particles/01-idp-no-labels.md
source_hash: "44f7b989"
translator: agent
reviewed_by: ""
---

Hai electron lại gần nhau, một từ bên trái và một từ bên phải. Một lát sau, một electron bay lên và electron kia bay xuống. Electron nào đã đến từ bên trái? Với hai quả bi-a, bạn trả lời được. Với hai electron thì không, và điều này chẳng liên quan gì đến mắt kém. Mục này cho thấy có thể suy ra bao nhiêu điều khi một câu hỏi không có câu trả lời.

## Hai quả bóng và hai electron

Lấy hai quả bi-a trắng, giống nhau hết mức mà nhà máy làm được. Có hai cách để phân biệt chúng. Bạn có thể chấm một chấm sơn nhỏ lên một quả. Hoặc bạn để nguyên chúng và quay phim. Mỗi quả có một đường đi, và bạn dò theo nó từ hình này sang hình khác, @fig:idp-balls (a). Đường đi làm thay công việc của một cái tên.

Với electron, cả hai cách đều hỏng. Không có chỗ nào để chấm sơn. Mọi electron có cùng khối lượng, cùng điện tích và cùng độ lớn của spin. Chưa thí nghiệm nào tìm ra một tính chất khác mà hai electron có thể khác nhau. Nếu bạn đánh dấu được một electron, nó đã là một loại hạt mới. Và cũng không có phim. Electron không có đường đi để bạn dò theo, nó có một sóng. Khi hai electron lại gần nhau, sóng của chúng chồng lên nhau, @fig:idp-balls (b). Sau chỗ gặp, bạn tìm thấy một electron ở trên và một electron ở dưới. Không gì trên đời còn ghi lại ai là ai.

::: figure fig:idp-balls {fig=q2-10-balls width=1}
(a) Hai quả bóng gặp nhau. Mỗi quả có một đường đi, nên cuối cùng bạn biết quả nào đã đến từ bên trái. (b) Hai electron gặp nhau. Trong vùng tô xám, bạn có thể gặp electron nào cũng được, và không đường đi nào dẫn qua vùng ấy.
:::

Những hạt giống nhau ở mọi tính chất cố định được gọi là **các hạt đồng nhất**. Tính chất cố định là tính chất mà bạn không thể thay đổi nếu không biến hạt thành một loại hạt khác, như khối lượng hay điện tích. Vị trí, tốc độ và hướng của spin thì không cố định. Chúng thuộc về trạng thái. Mọi electron là đồng nhất, electron trong ngón tay bạn cũng như electron trong một ngôi sao. Mọi proton cũng vậy, và mọi neutron cũng vậy. Cả nguyên tử cũng có thể đồng nhất. Hai nguyên tử heli 4 bất kì là hai hạt đồng nhất. Nếu một trong hai đang ở mức cao hơn, thì đó là chuyện của trạng thái.

## Một hàm cho hai hạt

Ta mô tả hai electron như thế nào? Một electron trên một đường thẳng có hàm sóng $\psi(x)$. Với hai electron, ta cần một hàm của hai vị trí, $\psi(x_1, x_2)$. Bình phương $|\psi(x_1, x_2)|^2$ là mật độ xác suất để tìm thấy electron thứ nhất ở $x_1$ và electron thứ hai ở $x_2$. Đó là một hàm duy nhất cho cả cặp. Bạn đã gặp điều này với hai spin, khi bốn biên độ thuộc về cả cặp chứ không thuộc về từng spin (@sec:spn-two-spins).

Nên vẽ một mặt phẳng với $x_1$ hướng sang phải và $x_2$ hướng lên trên, @fig:idp-plane-points. Một điểm của mặt phẳng này không phải là một chỗ trong căn phòng. Nó ứng với một cách sắp xếp cả hai electron. Điểm P nói: electron thứ nhất ở 0,2 và electron thứ hai ở 0,7. Điểm P′ nói ngược lại. Hai điểm là ảnh gương của nhau, và gương là đường $x_1 = x_2$.

::: figure fig:idp-plane-points {fig=q2-10-plane-points width=1}
(a) Hai cách sắp xếp hai hạt trên một đoạn thẳng dài $L$. (b) Cũng hai cách sắp xếp ấy, vẽ thành hai điểm của mặt phẳng. Hoán đổi hai hạt là lấy đối xứng qua đường đứt nét. Trên đường này, hai hạt ở cùng một vị trí.
:::

Nhưng với hai electron, P và P′ là cùng một cách sắp xếp. Có một electron ở 0,2 và một electron ở 0,7, và không thể nói gì hơn. Các số 1 và 2 chỉ là những cái tên mà ta dùng để viết hàm ra. Vậy hàm không được phép bận tâm đến chúng. Đòi hỏi này mạnh đến đâu?

::: derivation der:idp-sign (Hoán đổi hai lần)
*Một lần.* Hãy hoán đổi hai số. Hàm mới có giá trị $\psi(x_2, x_1)$ ở chỗ mà hàm cũ có $\psi(x_1, x_2)$. Nó phải mô tả cùng một trạng thái. Hai hàm mô tả cùng một trạng thái nếu chúng chỉ khác nhau một thừa số chung. Vậy có một số $c$ sao cho
$$ \psi(x_2, x_1) = c\,\psi(x_1, x_2) \quad \text{với mọi } x_1 \text{ và } x_2 . $$

*Hai lần.* Quy tắc đúng với mọi vị trí, nên nó cũng đúng khi đổi chỗ hai vị trí: $\psi(x_1, x_2) = c\,\psi(x_2, x_1)$. Thay dòng đầu vào đây:
$$ \psi(x_1, x_2) = c^2\,\psi(x_1, x_2) . $$

*Thừa số.* Hàm không bằng không ở khắp nơi, nên $c^2 = 1$. Chỉ hai số có bình phương bằng 1.
:::

Vậy mọi trạng thái của hai hạt đồng nhất đều có một dấu:
$$ \psi(x_2, x_1) = +\psi(x_1, x_2) \qquad \text{hoặc} \qquad \psi(x_2, x_1) = -\psi(x_1, x_2) . $$ {#eq:idp-sign}
Ở trường hợp đầu, hàm là đối xứng, và ở trường hợp sau, hàm là phản đối xứng. Trong cả hai trường hợp, bình phương ở P và ở P′ bằng nhau, đúng như phải thế. Dấu trừ có vẻ là chuyện nhỏ, vì mật độ không cho thấy nó. Nhưng không thể bỏ nó đi, và bạn sẽ thấy cả ngành hoá học treo trên cái dấu ấy.

Cần nói thêm một điều. Electron có spin, và spin là một phần của những gì electron mang theo. Hoán đổi là đổi tất cả: cả vị trí lẫn spin. Chừng nào hai spin còn chỉ cùng một hướng, bạn chỉ thấy vị trí thay đổi, và @eq:idp-sign là đầy đủ. Ta giữ trường hợp này cho đến khi gặp nguyên lí Pauli.

::: example ex:idp-product (Một trạng thái biết quá nhiều)
Hai electron có cùng spin ở trong một cái hộp từ 0 đến $L$. Một người bạn đề nghị trạng thái $\psi(x_1, x_2) = \psi_1(x_1)\,\psi_2(x_2)$, với hai trạng thái thấp nhất của hộp. Trạng thái này có được phép không?

*Thử.* Lấy hai điểm đối xứng nhau: điểm $x_1 = \frac14L$, $x_2 = \frac12L$ và điểm có hai vị trí đổi chỗ. Hai trạng thái là $\psi_1 = \sqrt{2/L}\,\sin(\pi x/L)$ và $\psi_2 = \sqrt{2/L}\,\sin(2\pi x/L)$.

*Điểm thứ nhất.* Ở giữa hộp, $\psi_2$ có nút. Vậy $\psi(\frac14L, \frac12L) = 0$.

*Điểm thứ hai.* Ở đây $\psi_1(\frac12L) = \sqrt{2/L}$ và $\psi_2(\frac14L) = \sqrt{2/L}$. Tích là $2/L$, và mật độ là $4/L^2$.

*Đọc kết quả.* Ở một điểm, mật độ bằng không, còn ở ảnh gương của nó, mật độ lớn hết mức có thể. Không thừa số $c$ nào biến giá trị này thành giá trị kia. Trạng thái không được phép. Nó nói rằng electron 1 ở trạng thái thấp nhất và electron 2 ở trạng thái kế tiếp, và đó là một cái nhãn.
:::

## Dấu không đổi

Dấu của một cặp có thể thay đổi theo thời gian không? Hamiltonian của cặp gồm hai động năng, các lực từ bên ngoài, và lực giữa hai hạt. Các electron có cùng điện tích và cùng khối lượng góp vào đó theo cùng một cách. Vậy không có gì trong $\hat{H}$ thay đổi khi bạn hoán đổi hai số. Khi bạn làm một điều với một hệ mà định luật của hệ vẫn như cũ, thì có một đại lượng được bảo toàn (@sec:cmt-conserved). Ở đây, đó là cái dấu. Một cặp hôm nay phản đối xứng thì hôm qua đã phản đối xứng và ngày mai vẫn thế, dù bạn bật trường nào đi nữa.

Vậy dấu không phải là một tính chất mà bạn chuẩn bị được, như động lượng hay hướng của spin. Nó thuộc về loại hạt. Mọi cặp electron từng được khảo sát đều có dấu trừ. Chưa ai tìm thấy một cặp electron nào có dấu cộng. Với photon thì ngược lại. Mục tiếp theo cho thấy hai cái dấu làm được những gì.

::: check chk:idp-no-labels
1. Ba hàm của $x_1$ và $x_2$ có chung thừa số $e^{-(x_1^2 + x_2^2)/w^2}$. Đứng trước nó là (a) $x_1 - x_2$, (b) $x_1$, (c) $x_1x_2$. Hàm nào có thể là trạng thái của hai hạt đồng nhất, và với dấu nào?
2. Hai electron trong một nam châm có spin ngược nhau, một hướng lên và một hướng xuống. Chúng có còn là hai hạt đồng nhất không?
3. Nguyên tử hiđrô gồm hai hạt. Trạng thái của nó có bắt buộc phải có một dấu khi bạn hoán đổi chúng không?
:::
