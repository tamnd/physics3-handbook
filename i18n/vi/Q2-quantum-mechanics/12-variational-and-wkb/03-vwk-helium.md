---
title: Heli
source: content/Q2-quantum-mechanics/12-variational-and-wkb/03-vwk-helium.md
source_hash: "bc7fff47"
translator: agent
reviewed_by: ""
---

Với heli, không ai biết sự thật dưới dạng một công thức, nên bây giờ phương pháp phải làm việc thật. Nguyên tử này là nơi tốt để học xem các nhà vật lí đoán như thế nào. Mỗi lời đoán mới sẽ chứa một ý tưởng về việc hai electron làm gì.

## Ba loại năng lượng

Hạt nhân có điện tích $2e$ và đứng yên ở giữa. Hai electron cách nó các khoảng $r_1$ và $r_2$, và cách nhau một khoảng $r_{12}$, @fig:vwk-helium-atom. Toán tử năng lượng có năm số hạng thuộc ba loại:
$$ \hat{H} = \hat{T}_1 + \hat{T}_2 - \frac{Ze^2}{4\pi\varepsilon_0r_1} - \frac{Ze^2}{4\pi\varepsilon_0r_2} + \frac{e^2}{4\pi\varepsilon_0r_{12}} , \qquad Z = 2 . $$ {#eq:vwk-helium}
Hai số hạng là chuyển động, hai số hạng là lực hút, và một số hạng là lực đẩy. Nếu không có số hạng cuối, bài toán sẽ là hai nguyên tử riêng biệt, mỗi nguyên tử có một electron. Số hạng cuối buộc hai electron vào nhau, và vì thế không thể có lời giải chính xác.

::: figure fig:vwk-helium-atom {fig=q2-12-helium-atom width=1}
(a) Ba khoảng cách trong một nguyên tử heli. (b) Một electron nhìn hạt nhân qua đám mây của electron kia. Ở sát hạt nhân, nó cảm thấy gần như trọn điện tích 2, còn ở xa bên ngoài, nó cảm thấy điện tích 1.
:::

Ở Chương 11, mỗi electron ở trạng thái 1s của một hạt nhân có điện tích 2 (@ex:ptb-helium). Năng lượng trung bình của trạng thái này là $-\qty{74.8}{eV}$. Bây giờ bạn nói được con số ấy là gì. Nó là năng lượng trung bình của một lời đoán, nên nó buộc phải nằm trên giá trị thật.

## Một số tự do

Mỗi electron che bớt hạt nhân một chút trước mắt electron kia. Vậy mỗi electron cảm thấy một điện tích nhỏ hơn 2. Nhỏ hơn bao nhiêu? Đừng tự quyết định, hãy để ngỏ. Cho cả hai electron ở trạng thái 1s của một hạt nhân có điện tích tự do $\zeta$:
$$ \phi = e^{-\zeta r_1/a_0}\,e^{-\zeta r_2/a_0} . $$ {#eq:vwk-one-charge}
Hàm này đối xứng đối với hai vị trí. Vậy hai spin phải ngược nhau, đúng như Chương 10 đòi hỏi (@eq:idp-full). Số $\zeta$ thuộc về *lời đoán*. Hạt nhân trong toán tử năng lượng vẫn giữ điện tích thật $Z = 2$.

::: derivation der:vwk-helium (Ba phần của năng lượng)
*Chuyển động.* Trong nguyên tử hiđrô, $\langle T\rangle = E_\mathrm{R}$. Đám mây có $\zeta$ là một đám mây hiđrô mà mọi độ dài đều chia cho $\zeta$. Các độ dốc được nhân với $\zeta$, và động năng được nhân với $\zeta^2$. Với hai electron, đó là $2\zeta^2E_\mathrm{R}$.

*Lực hút.* Trong hiđrô, phần này là $-2E_\mathrm{R}$ (@eq:hyd-balance). Ở đây trung bình của $1/r$ lớn gấp $\zeta$ lần, và hạt nhân có $Z$ điện tích. Hai electron cho $-4Z\zeta E_\mathrm{R}$.

*Lực đẩy.* Phương trình @eq:ptb-helium cũng đúng cho hai đám mây có điện tích $\zeta$. Nó cho $\frac54\zeta E_\mathrm{R}$.
:::

Tổng là một parabol theo $\zeta$, @fig:vwk-helium-energy:
$$ \langle E\rangle = E_\mathrm{R}\left(2\zeta^2 - 4Z\zeta + \tfrac54\zeta\right) . $$ {#eq:vwk-helium-energy}
Điểm thấp nhất của nó là nơi đạo hàm bằng không, $4\zeta - 4Z + \frac54 = 0$:
$$ \zeta = Z - \tfrac{5}{16} , \qquad \langle E\rangle = -2\zeta^2E_\mathrm{R} . $$ {#eq:vwk-best-charge}

::: figure fig:vwk-helium-energy {fig=q2-12-helium-energy width=1}
(a) Ba phần của năng lượng trung bình của heli theo điện tích $\zeta$ của lời đoán. (b) Tổng của chúng ở gần điểm thấp nhất. Đường đứt nét đánh dấu $\zeta = 2$, lời đoán của Chương 11. Đường đỏ là giá trị đo được.
:::

::: example ex:vwk-helium (Điện tích tốt nhất của heli)
Hãy tìm $\zeta$ tốt nhất cho heli, năng lượng, và năng lượng cần để tách một electron ra.

*Điện tích.* $\zeta = 2 - \frac{5}{16} = 1{,}6875$.

*Năng lượng.* $-2 \times 1{,}6875^2 \times \qty{13.606}{eV} = -\qty{77.5}{eV}$. Giá trị đo được là $-\qty{79.0}{eV}$. Sai số là 1,9 phần trăm, còn ở Chương 11 nó là 5 phần trăm.

*Các phần.* Chuyển động cho $\qty{77.5}{eV}$, lực hút cho $-\qty{183.7}{eV}$ và lực đẩy cho $\qty{28.7}{eV}$. Toàn bộ thế năng là $-\qty{155.0}{eV}$, đúng bằng hai lần động năng với dấu trừ. Quy tắc của Chương 8 cũng đúng ở đây.

*Tách một electron ra.* Phần còn lại là một ion có một electron, và năng lượng của nó thì biết chính xác: $-4 \times \qty{13.606}{eV} = -\qty{54.4}{eV}$. Hiệu số là $77{,}5 - 54{,}4 = \qty{23.1}{eV}$. Giá trị đo được là $\qty{24.6}{eV}$ [@kramida2026].

*Đọc kết quả.* Sai số là $\qty{1.5}{eV}$ trong cả hai trường hợp. Với cả nguyên tử, đó là 2 phần trăm, còn với hiệu số thì là 6 phần trăm. Hoá học sống nhờ những hiệu nhỏ như thế giữa các số lớn, nên nó cần những lời đoán tốt.
:::

Con số 1,69 cho bạn biết gì? Mỗi electron che trước mắt electron kia $\frac{5}{16}$ của một điện tích, tức khoảng một phần ba. Nếu electron kia nằm đúng ở hạt nhân, nó sẽ che trọn một điện tích. Nếu nó ở xa bên ngoài, nó sẽ không che gì cả. Một phần ba thì nằm ở giữa. Nhưng 1,69 không phải là một tính chất của hạt nhân, và không ai đo được nó như một điện tích. Nó là con số tốt nhất cho *hình dạng này* của lời đoán.

## Cho hai electron thêm tự do

Làm sao để cải thiện một lời đoán? Hãy hỏi xem hai electron muốn làm điều gì mà chưa được phép.

*Kích thước khác nhau.* Cho đến giờ, hai electron có cùng một đám mây. Giả sử một electron ở gần hạt nhân trong khi electron kia ở xa hơn. Khi ấy chúng sẽ ít gặp nhau hơn. Vậy hãy cho chúng hai điện tích, $\zeta_1$ và $\zeta_2$. Các electron là đồng nhất, nên hàm sóng không được nói electron nào ở bên ngoài. Hãy cộng thêm trạng thái có hai vị trí đổi chỗ cho nhau:
$$ \phi = e^{-(\zeta_1r_1 + \zeta_2r_2)/a_0} + e^{-(\zeta_2r_1 + \zeta_1r_2)/a_0} . $$ {#eq:vwk-two-charges}
Máy tính tìm ra năng lượng thấp nhất ở $\zeta_1 = 2{,}18$ và $\zeta_2 = 1{,}19$. Vậy một electron nằm sâu bên trong, còn gần hạt nhân hơn cả khi không có electron kia. Electron bên ngoài chỉ cảm thấy nhiều hơn một điện tích đơn một chút. Năng lượng là $-\qty{78.25}{eV}$.

*Tránh xa nhau.* Trong cả hai lời đoán, mỗi electron đều không bận tâm electron kia đang ở đâu. Ngay cả khi chúng ở sát nhau, cũng chẳng có gì thay đổi. Trong một nguyên tử thật, mỗi electron lúc nào cũng tránh electron kia. Năm 1929, nhà vật lí Na Uy Egil Hylleraas đưa khoảng cách giữa chúng vào lời đoán [@hylleraas1929]. Dạng đơn giản nhất là
$$ \phi = e^{-\zeta(r_1 + r_2)/a_0}\left(1 + b\,\frac{r_{12}}{a_0}\right) . $$ {#eq:vwk-avoid}
Dấu ngoặc tăng theo khoảng cách, nên những vị trí mà hai electron ở xa nhau được tính nhiều hơn, @fig:vwk-avoid. Các giá trị tốt nhất là $\zeta = 1{,}85$ và $b = 0{,}37$, và năng lượng là $-\qty{78.67}{eV}$.

::: figure fig:vwk-avoid {fig=q2-12-avoid width=1}
Electron thứ hai ở đâu, nếu electron thứ nhất nằm ở điểm đỏ, cách hạt nhân $0{,}6a_0$? (a) Với một số tự do, đám mây không để ý gì đến điều đó. (b) Khi trong lời đoán có khoảng cách $r_{12}$, đám mây dời sang phía bên kia. Màu càng đậm thì mật độ càng lớn.
:::

@tbl:vwk-helium xếp các lời đoán thành hàng. Một số tự do đưa sai số từ 4,2 xuống $\qty{1.5}{eV}$. Khoảng cách đưa nó xuống $\qty{0.3}{eV}$. Với thêm một số hạng, rồi với sáu con số, Hylleraas đến gần tới mức lí thuyết và phép đo khớp nhau trong vòng vài phần trăm electronvôn. Đó là một thành công lớn của cơ học lượng tử mới. Lí thuyết cũ về các quỹ đạo đã thất bại hoàn toàn ở heli.

| Lời đoán | Số tự do | Năng lượng (eV) | Cao hơn (eV) |
| --- | --- | --- | --- |
| cả hai electron thấy điện tích 2 | 0 | $-74.83$ | 4.17 |
| cả hai thấy điện tích $\zeta$ | 1 | $-77.49$ | 1.52 |
| hai điện tích khác nhau | 2 | $-78.25$ | 0.75 |
| một điện tích và khoảng cách $r_{12}$ | 2 | $-78.67$ | 0.33 |
| như trên và thêm một số hạng | 3 | $-78.98$ | 0.03 |
| sáu số hạng | 6 | $-79.00$ | 0.00 |

: Năng lượng của heli từ những lời đoán ngày càng tốt. Cột cuối là khoảng cách đến giá trị đo được, $-\qty{79.005}{eV}$. Mọi giá trị đều tính cho một hạt nhân đứng yên. {#tbl:vwk-helium}

Hãy nhìn hai hàng có hai số tự do. Chúng có cùng số lượng số tự do, nhưng năng lượng thì không giống nhau. Có *ý tưởng* đúng thì lợi hơn là có nhiều con số.

Ở đây cần một lời cảnh báo. Các hàng cuối đến gần giá trị đo được tới mức những hiệu ứng nhỏ bắt đầu có ý nghĩa. Hạt nhân không đứng yên, và các electron thì nhanh. Những hiệu ứng như thế làm năng lượng của heli dịch đi khoảng $\qty{0.01}{eV}$. Định lí nói về toán tử mà bạn đã viết ra, chứ không nói về con số đo được.

## Một lời đoán chứng minh được điều gì

Một proton có giữ được hai electron không? Ion H⁻ sẽ là một thứ như vậy, một nguyên tử hiđrô thừa một electron. Với $Z = 1$, @eq:vwk-best-charge cho $\zeta = \frac{11}{16}$ và năng lượng $-0{,}945E_\mathrm{R}$. Một nguyên tử hiđrô và một electron tự do ở xa có tổng cộng $-E_\mathrm{R}$. Như thế còn thấp hơn. Theo lời đoán này, ion phải tan rã.

Điều này có chứng minh rằng H⁻ không tồn tại không? Không. Năng lượng ấy chỉ là một giới hạn trên, và sự thật có thể nằm thấp hơn. Hãy lấy lời đoán có hai điện tích. Các giá trị tốt nhất là 1,04 và 0,28, và năng lượng là $-1{,}027E_\mathrm{R}$. Bây giờ ion nằm *dưới* nguyên tử kèm electron tự do $\qty{0.36}{eV}$. Năng lượng thật còn nằm thấp hơn nữa. Vậy H⁻ tồn tại, và phép tính nhỏ này chứng minh điều đó.

Hãy để ý cách lập luận. Một lời đoán đủ thấp chứng minh rằng có một trạng thái liên kết. Một lời đoán quá cao thì chẳng chứng minh được gì. Giá trị đo được là $\qty{0.75}{eV}$, và mỗi ngày bạn đều nhìn thấy tác dụng của nó. Lớp ngoài của Mặt Trời chứa một ít ion như thế. Chúng nuốt phần lớn ánh sáng nhìn thấy đi từ bên dưới lên, nên ánh sáng đến mắt bạn xuất phát từ chính lớp này.

::: check chk:vwk-helium
1. Ion Li⁺ có hai electron và một hạt nhân với $Z = 3$. Hãy tính $\zeta$ tốt nhất và năng lượng.
2. Với $Z$ nào thì sai số của lời đoán có một số tự do lớn hơn, tính theo phần trăm: $Z = 2$ hay $Z = 10$? Hãy nghĩ đến độ lớn của lực đẩy.
3. Một lời đoán cho một ion âm mới cho năng lượng nằm trên nguyên tử trung hoà $\qty{0.1}{eV}$. Bạn của bạn kết luận rằng ion ấy không tồn tại. Bạn trả lời thế nào?
:::
