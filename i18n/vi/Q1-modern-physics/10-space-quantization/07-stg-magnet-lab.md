---
title: "Thực hành: nam châm trong gradient từ trường"
source: content/Q1-modern-physics/10-space-quantization/07-stg-magnet-lab.md
source_hash: "5545b767"
translator: agent
reviewed_by: ""
---

Gerlach và Stern cần một gradient từ trường cỡ một nghìn tesla trên mét để đẩy nguyên tử lệch sang bên một phần năm milimét. Một nam châm cầm vừa tay có mômen từ lớn gấp hơn $10^{22}$ lần mômen từ của một nguyên tử. Chỉ một gradient yếu cũng đẩy nó bằng một lực mà bạn cân được. Trong bài thực hành này, một chiếc cân nhà bếp đo lực của @eq:stg-force-z tác dụng lên một nam châm nhỏ. Từ kế trong điện thoại của bạn đo gradient. Hệ số góc của đường lực theo gradient cho mômen từ của nam châm, và từ đó suy ra mômen từ của một nguyên tử trong nó.

## Từ trường của một nam châm nhỏ

Ở xa nam châm, từ trường của nó là từ trường của một lưỡng cực từ có mômen $\mu$. Trên trục của lưỡng cực, ở khoảng cách $z$ tính từ tâm, từ trường hướng dọc theo trục và có độ lớn
$$
B = \frac{\mu_0 \mu}{2\pi z^3}.
$$ {#eq:stg-axis-field}
Từ trường giảm theo lập phương khoảng cách, nên gradient của nó dọc theo trục có độ lớn
$$
G = \left|\frac{\mathrm{d}B}{\mathrm{d}z}\right| = \frac{3B}{z}.
$$ {#eq:stg-axis-gradient}
Cả hai công thức đòi hỏi $z$ lớn so với kích thước nam châm. Đặt một nam châm thứ hai có mômen $\mu'$ trên cùng trục, cùng chiều hoặc ngược chiều từ trường. Theo @eq:stg-force-z, nó chịu một lực có độ lớn $F = \mu'G$. Khi hai cực cùng tên đối diện nhau, mômen thứ hai ngược chiều từ trường, và lực đẩy hai nam châm ra xa. Lật nam châm thứ hai lại thì mômen của nó cùng chiều từ trường. Khi đó lực kéo hai nam châm lại gần với cùng độ lớn. Ở điểm này nam châm khác nguyên tử bạc. Một nam châm nghiêng góc $\theta$ chịu lực $\mu'G\cos\theta$, có thể là bất kì giá trị nào giữa hai giá trị trên. Nguyên tử chỉ cho đúng hai giá trị.

## Bài thực hành

::: lab lab:stg-magnet-gradient (Lực tác dụng lên nam châm trong gradient từ trường) {kind=home kit=extras}
*Mục tiêu.* Ở các khoảng cách từ 25 đến $\qty{60}{mm}$, đo từ trường của một nam châm đĩa bằng điện thoại và đo lực lên nam châm thứ hai bằng cân. Tìm mômen từ từ hệ số góc của đường lực theo gradient, rồi tìm mômen từ của một nguyên tử trong nam châm.

*Dụng cụ.* Hai nam châm đĩa neođim, đường kính $\qty{10}{mm}$ và dày $\qty{3}{mm}$. Một cân nhà bếp đọc được $\qty{0.01}{g}$. Một thước kẻ, băng dính, một chiếc kẹp phơi quần áo bằng gỗ và một chồng sách. Một chiếc cốc thuỷ tinh nặng 100 đến $\qty{200}{g}$, nhẹ hơn tải tối đa của cân. Một điện thoại cài phyphox, có từ kế cho ba thành phần của từ trường tính bằng micrôtesla [@staacks2018].

*Lắp đặt.* Từ kế nằm ở một điểm bên trong điện thoại. Trước hết hãy tìm điểm ấy: di chuyển một nam châm ở độ cao khoảng $\qty{5}{cm}$ phía trên điện thoại, mặt phẳng hướng xuống, và đánh dấu chỗ số chỉ lớn nhất. Để đo từ trường, đặt điện thoại nằm phẳng và dùng kẹp giữ một nam châm phía trên dấu, mặt phẳng của nam châm hướng xuống, @fig:stg-magnet-setup (a). Kẹp nam châm ở tận đầu hai má kẹp, để lò xo thép của kẹp cách nó ít nhất $\qty{3}{cm}$. Để đo lực, úp ngược cốc thuỷ tinh trên cân và dán nam châm thứ hai lên đáy phẳng của cốc, @fig:stg-magnet-setup (b). Chiếc cốc giữ nam châm cách phần thép bên trong cân $\qty{8}{cm}$. Khi bị lật ngược, nam châm thứ hai bị hút lên bằng một lực có thể bằng trọng lượng của vật nặng $\qty{9}{g}$, gấp năm lần trọng lượng của chính nó. Vì vậy phải dán chặt nó lên một vật đỡ nặng hơn lực hút ấy nhiều. Băng dính cũng giữ cho lực đẩy giữa hai cực cùng tên không làm nam châm trượt sang bên hay lật úp. Giữ nam châm thứ nhất phía trên nó bằng chiếc kẹp được chèn dưới chồng sách, sao cho hai cực cùng tên đối diện nhau.

::: figure fig:stg-magnet-setup {fig=q1-10-magnet-setup width=1}
Hai cách lắp đặt của bài thực hành. (a) Điện thoại đo từ trường $B$ của một nam châm được giữ ở khoảng cách $d$ phía trên mặt lưng điện thoại. Cảm biến nằm sâu hơn vài milimét. (b) Cân đo lực lên nam châm thứ hai ở khoảng cách $z$ giữa hai tâm. Nam châm được dán lên một cốc thuỷ tinh úp ngược, cốc giữ nó xa phần thép của cân.
:::

*Các bước.*

1. Úp ngược cốc thuỷ tinh trên cân và chỉnh cân về không. Đặt một nam châm lên cốc và ghi lại khối lượng.
2. Khởi động từ kế của phyphox khi không có nam châm nào gần điện thoại. Ghi lại thành phần vuông góc với màn hình, tức nền từ trường của Trái Đất và của căn phòng.
3. Giữ nam châm ở $d = 25, 30, 35, 40, 45, 50$ và $\qty{60}{mm}$ phía trên mặt lưng điện thoại, đo đến tâm nam châm. Ở mỗi khoảng cách, đọc cùng thành phần ấy và trừ đi nền.
4. Dán nam châm thứ hai vào giữa đáy cốc, rồi chỉnh cân về không lần nữa.
5. Giữ nam châm thứ nhất ở bảy khoảng cách như trên phía trên nam châm thứ hai, đo từ tâm đến tâm. Đọc số chỉ của cân ở mỗi khoảng cách.
6. Gỡ nam châm thứ hai ra, lật lại, dán chặt lần nữa và chỉnh cân về không. Đọc cân lần nữa ở mỗi khoảng cách. Lúc này số chỉ xuống dưới không.

*Phân tích.* Cảm biến nằm dưới mặt lưng điện thoại vài milimét, ở chỗ mắt không thấy được. Lệch $\qty{2}{mm}$ ở $\qty{25}{mm}$ làm $B$ thay đổi khoảng 25 phần trăm, nên trước hết hãy tìm độ sâu ấy. Theo @eq:stg-axis-field, $B = k/z^3$ với $k$ là hằng số, nên $B^{-1/3} = z/k^{1/3}$ tăng tỉ lệ với $z$. Vẽ $B^{-1/3}$ theo $d$: các điểm nằm trên một đường thẳng, cắt trục $d$ tại điểm có giá trị bằng độ sâu của cảm biến, mang dấu trừ. Cộng độ sâu vào mỗi $d$ để được $z$. Sau đó vẽ $\ln B$ theo $\ln z$. Theo @eq:stg-axis-field, các điểm phải nằm trên một đường thẳng có hệ số góc $-3$. Nếu đúng vậy, tính $k = Bz^3$ ở mỗi khoảng cách và lấy trung bình. Khi đó $\mu = 2\pi k/\mu_0$, và theo @eq:stg-axis-gradient, $G = 3k/z^4$ ở mỗi khoảng cách. Số chỉ của cân thay đổi một lượng $\Delta M$ nghĩa là có lực $F = \Delta M \times \qty{9.81}{m/s^2}$. Vẽ $F$ theo $G$ và khớp một đường thẳng qua gốc toạ độ (math3:P2, Chương 10). Hệ số góc của nó là $\mu'$, mômen từ của nam châm thứ hai.

*Một bộ số liệu mẫu.* Các số đo trong @tbl:stg-magnet-record là số liệu mô phỏng, không phải số đo thật. Mô hình coi cả hai nam châm là lưỡng cực điểm với $\mu = \qty{0.24}{A.m^2}$. Nó thêm sai số ngẫu nhiên $\qty{0.3}{mm}$ vào mỗi khoảng cách, 1 phần trăm cộng $\qty{3}{\micro T}$ vào mỗi số đo từ trường, và $\qty{0.02}{g}$ vào mỗi số chỉ của cân. Nam châm mô phỏng nặng $\qty{1.77}{g}$. Mô hình biết khoảng cách thật tới cảm biến, nên bảng ghi trực tiếp $z$. Hãy tự đo và dùng số liệu của chính bạn.

| $z$ (mm) | $B$ ($\mu$T) | số chỉ, hai cực cùng tên đối diện (g) | số chỉ, nam châm thứ hai lật ngược (g) |
| --- | --- | --- | --- |
| 25 | 3077 | 8,83 | −9,01 |
| 30 | 1821 | 4,48 | −3,95 |
| 35 | 1080 | 2,39 | −2,40 |
| 40 | 751 | 1,40 | −1,34 |
| 45 | 519 | 0,88 | −0,89 |
| 50 | 384 | 0,56 | −0,55 |
| 60 | 224 | 0,27 | −0,32 |

: Bộ số liệu mô phỏng: từ trường của một nam châm, đã trừ nền, và độ thay đổi số chỉ của cân dưới nam châm thứ hai. Các số đo lấy từ một mô hình, không phải từ bộ dụng cụ thật. {#tbl:stg-magnet-record}

*Kết quả.* Đường khớp $\ln B$ theo $\ln z$ có hệ số góc $-3{,}00 \pm 0{,}03$, vậy từ trường giảm theo $1/z^3$, @fig:stg-magnet-record (a). Trung bình của $Bz^3$ là $k = \qty{4.79e-8}{T.m^3}$, với sai số chuẩn 0,7 phần trăm. Từ đó nam châm thứ nhất có $\mu = 2\pi k/\mu_0 = \qty{0.239}{A.m^2}$. Gradient đi từ $\qty{0.368}{T/m}$ ở $\qty{25}{mm}$ xuống $\qty{0.011}{T/m}$ ở $\qty{60}{mm}$. Lực theo gradient nằm trên một đường thẳng qua gốc, @fig:stg-magnet-record (b), với hệ số góc $\mu' = \qty{0.238}{A.m^2}$. Sai số của nó gồm hai phần: $\qty{0.0020}{A.m^2}$ do độ tản mạn của các điểm, và 0,7 phần trăm, tức $\qty{0.0017}{A.m^2}$, do $k$. Phần thứ hai đi vào mọi $G$ theo cùng một cách, nên không bị trung bình hoá đi. Gộp lại, ta được $\mu' = (0{,}238 \pm 0{,}003)\ \mathrm{A\,m^2}$. Khi lật nam châm, hệ số góc là $\qty{-0.237}{A.m^2}$, cùng độ lớn nhưng ngược dấu. Hai nam châm có mômen từ như nhau trong phạm vi sai số, đúng như hai nam châm cùng một lô sản xuất.

::: figure fig:stg-magnet-record {fig=q1-10-magnet-record width=1}
Bộ số liệu mô phỏng của bài thực hành, lấy từ mô hình hai lưỡng cực điểm có sai số ngẫu nhiên, không phải từ bộ dụng cụ thật. (a) Từ trường trên trục của một nam châm giảm theo $1/z^3$, @eq:stg-axis-field. (b) Lực lên nam châm thứ hai theo gradient $G = 3k/z^4$. Các đường thẳng qua gốc có hệ số góc $\qty{0.238}{A.m^2}$ và $\qty{-0.237}{A.m^2}$.
:::

*Mômen từ của một nguyên tử.* Nam châm làm bằng $\mathrm{Nd_2Fe_{14}B}$, có khối lượng mol $\qty{1081}{g/mol}$. Khối nam châm mô phỏng $\qty{1.77}{g}$ chứa $9{,}86 \times 10^{20}$ đơn vị công thức, mỗi đơn vị có 14 nguyên tử sắt. Mômen từ là $\mu'/\mu_\mathrm{B} = 2{,}57 \times 10^{22}$ magneton Bohr, tức 26 cho mỗi đơn vị công thức. Chia đều cho các nguyên tử sắt, mỗi nguyên tử được $1{,}86\,\mu_\mathrm{B}$, gần với $2{,}2\,\mu_\mathrm{B}$ của một nguyên tử trong sắt nguyên chất [@coey2010]. Mỗi nguyên tử sắt có khoảng hai spin electron không ghép cặp, và trong nam châm chúng đều hướng về một phía.

*Những điều còn ngờ.* Một chiếc đĩa đường kính $\qty{10}{mm}$ không phải là một điểm. Với hình dạng này, từ trường thật trên trục thấp hơn @eq:stg-axis-field 5 phần trăm ở $\qty{25}{mm}$ và 1 phần trăm ở $\qty{60}{mm}$. Số đo thật sẽ cho $Bz^3$ tăng chậm theo $z$, nên hãy bỏ những điểm gần nhất nếu chúng nằm dưới đường thẳng. Khó đọc khoảng cách chính xác hơn nửa milimét. Vì $F$ tỉ lệ với $z^{-4}$, lệch $\qty{0.5}{mm}$ ở $\qty{25}{mm}$ làm $F$ thay đổi 8 phần trăm. Một số cảm biến điện thoại dừng ở khoảng $\qty{4900}{\micro T}$; nếu máy bạn như vậy, hãy bắt đầu ở xa hơn. Phép đếm mômen từ cho mỗi nguyên tử bỏ qua các nguyên tử neođim, vốn cũng có mômen từ riêng. Nó cũng bỏ qua việc các hạt tinh thể trong nam châm thật không thẳng hàng hết.

*Số liệu của bạn.* Lập bảng như trên và vẽ hai đồ thị như trên bằng số đo của chính bạn. Sau đó giữ nam châm phía trên ở $\qty{30}{mm}$. Dán nam châm thứ hai lên một mẩu bìa kê trên cốc, nghiêng $45^\circ$, sau đó $90^\circ$. Lực có giảm theo $\cos\theta$ không, và một nguyên tử bạc thì sẽ làm gì?

::: safety
Nam châm neođim kẹp vào da rất đau, và chúng vỡ khi đập vào nhau. Hãy trượt chúng ra, đừng kéo. Giữ chúng xa máy tạo nhịp tim, thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt phải. Giữ nam châm cách điện thoại ít nhất $\qty{2}{cm}$. Dán chặt nam châm phía dưới trước khi đưa nam châm kia lại gần, và không để khoảng cách nhỏ hơn $\qty{25}{mm}$.
:::
:::

::: check chk:stg-magnet-lab
1. Lực lên nam châm thứ hai giảm bao nhiêu lần khi khoảng cách tăng gấp đôi?
2. Vì sao số chỉ của cân xuống dưới không khi lật nam châm thứ hai?
3. Một học sinh đặt nam châm thứ hai thẳng lên đĩa thép của cân. Vì sao số liệu bị sai?
:::
