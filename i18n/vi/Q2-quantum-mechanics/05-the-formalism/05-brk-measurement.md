---
title: Phép đo làm gì
source: content/Q2-quantum-mechanics/05-the-formalism/05-brk-measurement.md
source_hash: "d4ddb6ed"
translator: agent
reviewed_by: ""
---

Một dụng cụ đo chỉ một trong các số của nó, một cách ngẫu nhiên. Rồi bạn đo thêm một lần nữa. Lần này kết quả là gì? Ba tấm phim đã trả lời rồi, và mục này biến câu trả lời ấy thành một quy tắc cho mọi đại lượng. Thêm nó vào, danh sách của ta đã đủ: sáu quy tắc, và mọi phần còn lại của tập này đều suy ra từ chúng.

## Hỏi lại cùng một câu

Đặt một tinh thể canxit thứ hai vào chùm trên, phía sau tinh thể thứ nhất, với vạch ở cùng một góc. Photon nào đến đó cũng lại đi ra ở lối trên. Ở chùm dưới cũng thế: tinh thể thứ hai đặt ở đó đưa mọi photon ra lối dưới. Bạn cứ tiếp tục như vậy bao lâu cũng được. Trước tinh thể thứ nhất, kết quả còn để ngỏ. Phía sau nó, kết quả đã chắc chắn.

Trạng thái chắc chắn cho giá trị $a_n$ là vectơ riêng $\lvert a_n\rangle$. Vậy bây giờ photon ở trong trạng thái ấy. Một **phép đo lượng tử** đối với đại lượng $A$ cho ngẫu nhiên một trong các giá trị $a_n$ của nó. Sau phép đo, hệ ở trong trạng thái ứng với giá trị này.

Bây giờ hãy chen một câu hỏi khác vào giữa. Trên @fig:brk-tree, một photon có hướng $30°$ gặp ba tinh thể, với vạch lần lượt ở $0°$, ở $45°$ và lại ở $0°$. Tinh thể thứ nhất đưa nó lên trên với xác suất 0,75. Phía sau, photon là $\lvert\mathrm{H}\rangle$. Nhưng tinh thể thứ hai hỏi về góc $45°$, và với câu hỏi này $\lvert\mathrm{H}\rangle$ không có câu trả lời chắc chắn. Hai kết quả có khả năng như nhau, và sau mỗi kết quả, photon có một trạng thái mới. Khi tinh thể thứ ba lặp lại câu hỏi đầu tiên, một nửa số photon trả lời ngược lại. Kết quả mới đã xoá sạch kết quả cũ.

::: figure fig:brk-tree {fig=q2-05-tree width=1 interactive=brk-measure}
Một photon gặp ba tinh thể. Các mũi tên ngắn cho biết trạng thái của nó ở mỗi chặng, còn các số là xác suất của từng nhánh. Ở chặng cuối, photon đã trả lời câu hỏi đầu tiên lần thứ hai. Câu trả lời là $+1$ hoặc $-1$ với khả năng như nhau, dù trước đó nó là gì.
:::

::: example ex:brk-two-orders (Hai câu hỏi theo hai thứ tự)
Một photon có các thành phần $(0{,}6;\ 0{,}8)$. Bạn hỏi tinh thể ở $0°$ trước, rồi đến tinh thể ở $45°$. Xác suất để cả hai lần đều được $+1$ là bao nhiêu? Còn theo thứ tự ngược lại thì sao?

*$0°$ trước.* Kết quả $+1$ thứ nhất có xác suất $0{,}6^2 = 0{,}36$. Khi đó trạng thái là $\lvert\mathrm{H}\rangle$, và kết quả $+1$ thứ hai có xác suất $\frac12$. Nhân lại, ta được 0,18.

*$45°$ trước.* Biên độ là $0{,}7071 \times (0{,}6 + 0{,}8) = 0{,}990$, nên kết quả $+1$ thứ nhất có xác suất 0,98. Khi đó trạng thái là $\lvert45°\rangle$, và kết quả $+1$ thứ hai có xác suất $\frac12$. Nhân lại, ta được 0,49.

Vậy thứ tự của hai phép đo có thể làm nên khác biệt. Chương 6 nói về những cặp đại lượng như thế.
:::

## Phần được giữ lại

Phép đo làm gì với một mũi tên? Nó giữ lại một phần của mũi tên. Với giá trị $a_n$, phần này là hình chiếu lên $\lvert a_n\rangle$:
$$ \hat{P}_n\,\lvert\psi\rangle = \lvert a_n\rangle\,\langle a_n\vert\psi\rangle , \qquad \hat{P}_n = \lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-projection}
Hãy đọc từ phải sang trái. Tích trong cho biết có bao nhiêu phần của $\lvert a_n\rangle$ ở đó, còn ket cho biết phải vẽ phần ấy theo hướng nào. $\hat{P}_n$ là một toán tử, gọi là *phép chiếu*. Dùng nó lần thứ hai thì không có gì thay đổi, vì $\langle a_n\vert a_n\rangle = 1$. Vậy $\hat{P}_n^2 = \hat{P}_n$.

Phần này ngắn hơn 1. Độ dài của nó là $|\langle a_n\vert\psi\rangle|$, tức là căn bậc hai của xác suất $P(a_n)$. Một trạng thái phải có độ dài 1, nên ta kéo dài nó ra. Sau kết quả $a_n$, trạng thái là
$$ \lvert\psi'\rangle = \frac{\hat{P}_n\,\lvert\psi\rangle}{\sqrt{P(a_n)}} , \qquad P(a_n) = \langle\psi\rvert\,\hat{P}_n\,\lvert\psi\rangle . $$ {#eq:brk-after}
@fig:brk-projection vẽ hai bước này. Phương trình thứ hai đúng vì $\langle\psi\vert a_n\rangle\langle a_n\vert\psi\rangle$ chính là quy tắc Born. Vậy một phép chiếu cũng là một đại lượng quan sát được. Nó hỏi "có phải $a_n$ không?", với giá trị 1 cho câu trả lời có và 0 cho câu trả lời không. Trung bình của nó là xác suất của câu trả lời có.

::: figure fig:brk-projection {fig=q2-05-projection width=1}
Một phép đo gồm hai bước. (a) Kết quả chọn ra một phần của mũi tên: hình chiếu của nó lên trục ứng với kết quả. Phần còn lại bị bỏ đi. (b) Phần được chọn được kéo dài đến độ dài 1. Mọi mũi tên có độ dài này đều kết thúc trên đường tròn đứt nét.
:::

Với photon, kết quả chính là $\lvert a_n\rangle$, có thể kèm theo một pha mà không ai nhìn thấy. Vậy đi đường vòng để làm gì? Vì một giá trị có thể thuộc về nhiều trạng thái.

## Một giá trị cho hai trạng thái

Một hạt ở trong một trong ba ô, với các biên độ $(0{,}60;\ 0{,}48;\ 0{,}64)$. Bạn đặt máy dò ở ô thứ nhất, và không đặt ở ô nào khác. Nó cho giá trị 1 khi "hạt ở đây" và 0 khi "hạt không ở đây". Hai trạng thái $\lvert2\rangle$ và $\lvert3\rangle$ đều có giá trị 0, và mọi tổng của chúng cũng thế. Sách vở gọi một giá trị như vậy là suy biến.

Giả sử máy dò im lặng. Nó không hề hỏi hạt ở ô thứ hai hay ô thứ ba. Vậy nó không được phép quyết định điều đó. Nó giữ lại toàn bộ phần của mũi tên nằm trong mặt phẳng của $\lvert2\rangle$ và $\lvert3\rangle$, @fig:brk-plane. Phép chiếu ứng với giá trị 0 là tổng của cả hai:
$$ \hat{P}_0 = \lvert2\rangle\langle2\rvert + \lvert3\rangle\langle3\rvert . $$ {#eq:brk-plane}

::: figure fig:brk-plane {fig=q2-05-plane width=0.75}
Ba ô là ba trục. Giá trị 0, "không ở ô 1", thuộc về cả một mặt phẳng trạng thái (màu xám). Mũi tên sẫm là trạng thái trước phép đo. Hình chiếu của nó lên mặt phẳng (đứt nét) được kéo dài đến độ dài 1, và đó là trạng thái mới (mũi tên màu).
:::

::: example ex:brk-silent (Một máy dò im lặng)
Hãy tìm xác suất để máy dò im lặng, và trạng thái sau đó.

Phần nằm trong mặt phẳng là $(0;\ 0{,}48;\ 0{,}64)$. Bình phương độ dài của nó là $0{,}2304 + 0{,}4096 = 0{,}64$, và đây là xác suất cần tìm. Độ dài là 0,8. Vậy trạng thái mới là $(0;\ 0{,}6;\ 0{,}8)$.

Biên độ thứ hai và thứ ba đều tăng lên $1/0{,}8$ lần. Tỉ số của chúng vẫn như cũ, và góc giữa hai kim của chúng cũng thế. Xác suất tìm thấy hạt trong ô thứ hai đã tăng từ 0,23 lên 0,36.
:::

Không có tiếng tách nào, thế mà trạng thái đã thay đổi. Im lặng cũng là một câu trả lời. Hãy lấy ba khe của @sec:wfn-three-slits, với một máy dò hoàn hảo đặt ở khe thứ nhất. Những electron mà nó không thấy là những electron đến từ khe thứ hai và khe thứ ba, và chúng tạo ra hình giao thoa của hai khe. Muốn thế, tỉ số của hai biên độ phải còn nguyên.

## Sáu quy tắc

Bây giờ ta gom lại những gì chương này đã tìm ra. Quy tắc cuối cùng là phương trình Schrödinger của các chương đầu, và @sec:brk-time viết nó bằng ngôn ngữ mới.

::: law law:brk-rules (Các quy tắc của cơ học lượng tử) {evidence=lab:brk-films}
1. *Trạng thái.* Trạng thái của một hệ là một ket $\lvert\psi\rangle$ có độ dài 1. Một thừa số pha chung không tạo ra khác biệt nào.
2. *Đại lượng.* Mỗi đại lượng $A$ đo được có một toán tử Hermite $\hat{A}$.
3. *Kết quả.* Một phép đo $A$ cho một trong các giá trị riêng $a_n$ của $\hat{A}$, và không cho gì khác.
4. *Xác suất.* Xác suất của $a_n$ là $\langle\psi\rvert\,\hat{P}_n\,\lvert\psi\rangle$. Khi chỉ có một vectơ riêng, nó bằng $|\langle a_n\vert\psi\rangle|^2$.
5. *Sau phép đo.* Trạng thái sau kết quả $a_n$ là $\hat{P}_n\,\lvert\psi\rangle$, kéo dài đến độ dài 1.
6. *Thời gian.* Giữa hai phép đo, trạng thái tuân theo phương trình Schrödinger, $i\hbar\,\dfrac{\mathrm{d}}{\mathrm{d}t}\lvert\psi\rangle = \hat{H}\,\lvert\psi\rangle$.
:::

Sách vở gọi chúng là các tiên đề của cơ học lượng tử. Không ai suy ra chúng từ một điều gì sâu hơn. Chúng đứng vững nhờ những gì chúng đoán trước được, và @tbl:brk-evidence nêu một thí nghiệm cho mỗi quy tắc. @fig:brk-rules cho thấy chúng phối hợp với nhau ra sao: một trạng thái được tạo ra, nó biến đổi, một câu hỏi được đặt ra, và kết quả cho một trạng thái mới.

| Quy tắc | Một thí nghiệm làm chỗ dựa | Ở đâu |
| --- | --- | --- |
| 1 Trạng thái | sau hai khe, các biên độ cộng lại chứ không phải các số đếm | @sec:wfn-two-slits |
| 2 Đại lượng | tinh thể ở góc nào cũng có hai giá trị ấy, như các giá trị riêng của ma trận của nó | @sec:brk-observables |
| 3 Kết quả | một phân tử chỉ nhận ánh sáng có những tần số nhất định | @sec:qho-molecules |
| 4 Xác suất | tiếng tách sau một tấm phim; không có số hạng thừa sau ba khe | @sec:brk-three-films, @sec:wfn-three-slits |
| 5 Sau phép đo | tấm phim thứ ba đưa ánh sáng trở lại | @sec:brk-three-films |
| 6 Thời gian | electron đi qua đi lại giữa hai lớp mỏng | @sec:sst-double-well |

: Mỗi quy tắc dựa vào đâu. Thí nghiệm nào cũng kiểm tra nhiều quy tắc cùng một lúc. {#tbl:brk-evidence}

::: figure fig:brk-rules {fig=q2-05-rules width=1}
Sáu quy tắc theo thứ tự bạn dùng đến chúng. Giữa hai phép đo, trạng thái biến đổi êm ả, không có gì ngẫu nhiên. Ở phép đo, ngẫu nhiên quyết định, và một trạng thái mới bắt đầu.
:::

Các quy tắc còn để ngỏ một câu hỏi. Phép đo là gì? Tinh thể và máy dò đều làm bằng nguyên tử, và mỗi nguyên tử tuân theo quy tắc 6. Từ chỗ nào thì quy tắc 5 thay vào? Trong thực hành không có gì phải ngờ. Hễ có một dấu vết lâu dài để lại, như một tiếng tách hay một hạt bạc trên phim ảnh, thì quy tắc 5 cho các con số đúng. Vì sao như vậy thì các nhà vật lí vẫn còn bàn, và Tập Q5 góp phần vào cuộc bàn luận ấy. Thêm một điều thực tế: phần lớn máy dò nuốt mất photon mà chúng đếm. Khi đó quy tắc 5 không còn gì để mô tả.

::: check chk:brk-measurement
1. Một photon ở trạng thái $\lvert\mathrm{C}_+\rangle$ ra khỏi tinh thể ở $0°$ bằng lối trên. Bây giờ trạng thái của nó là gì? Một tinh thể ở $45°$ sẽ cho kết quả nào?
2. Trong @ex:brk-silent, máy dò được đặt ở ô thứ ba, và nó im lặng. Hãy tìm xác suất và trạng thái mới.
3. Một người bạn đo một photon, được $+1$, và nói: "Vậy là trước đó nó ở trạng thái $\lvert\mathrm{H}\rangle$." Bạn kết luận được gì về trạng thái trước phép đo?
:::
