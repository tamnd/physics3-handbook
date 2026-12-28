---
title: Bên trong bộ sạc điện thoại
source: content/E2-electronics/03-diodes/04-dio-charger.md
source_hash: "563b90bd"
translator: agent
reviewed_by: ""
---

Mạch chỉnh lưu ở mục trước cần một biến áp hạ điện lưới xuống ở $\qty{50}{Hz}$. Biến áp ấy là bộ phận nặng nhất của bộ nguồn. Thế mà một bộ sạc điện thoại $\qty{10}{W}$ chỉ nặng vài chục gam và nằm gọn trong lòng bàn tay. Nó trả lời câu hỏi của chương, bằng chính những điốt và tụ điện ấy, nhưng xếp theo thứ tự khác. Mục này lần theo dòng công suất đi qua nó, từ phích cắm tới dây cáp, và tìm ra vì sao nó nhỏ được như vậy. Mục này cũng cho thấy vì sao bạn không bao giờ nên mở nó ra.

## Đường đi của công suất

::: figure fig:dio-charger {fig=e2-03-charger width=1}
Các tầng của bộ sạc điện thoại, từ trái sang phải, kèm hình phác hiệu điện thế sau mỗi tầng. Điện lưới, $\qty{230}{V}$ hiệu dụng. Mạch chỉnh lưu cầu và tụ lọc nguồn: khoảng $\qty{300}{V}$ một chiều, với gợn sóng ở $\qty{100}{Hz}$. Khoá chuyển mạch bằng tranzito băm hiệu điện thế này ở khoảng $\qty{100}{kHz}$ rồi đặt lên cuộn sơ cấp của một biến áp nhỏ. Điốt nhanh và tụ điện ở phía cuộn thứ cấp: $\qty{5.0}{V}$ một chiều cho dây cáp. Đường hồi tiếp từ đầu ra về khoá vượt qua khe cách điện, vẽ nét đứt, dưới dạng ánh sáng.
:::

Bộ sạc là một **nguồn xung**: nó băm nhanh một hiệu điện thế một chiều rồi làm phẳng lại. Nó có bốn tầng (@fig:dio-charger). Thứ nhất, một mạch chỉnh lưu cầu làm việc thẳng trên điện lưới, không có biến áp nào đứng trước. Nó nạp một **tụ lọc nguồn** tới giá trị đỉnh của điện lưới, $\sqrt{2} \times \qty{230}{V} = \qty{325}{V}$. Tụ này nhỏ so với nhiệm vụ của nó, thường chỉ $\qty{10}{\mu F}$. Bộ sạc $\qty{10}{W}$ hao mất 15 % công suất vào thì lấy vào khoảng $\qty{12}{W}$; ở khoảng $\qty{300}{V}$, đó là $\qty{40}{mA}$. Theo @eq:dio-ripple, gợn sóng khi đó là
$$ \Delta V = \frac{\qty{0.040}{A}}{\qty{100}{Hz} \times \qty{10e-6}{F}} = \qty{40}{V} , $$
nên hiệu điện thế trên tụ lọc nguồn dao động giữa khoảng $\qty{325}{V}$ và $\qty{285}{V}$. Chỉ riêng gợn sóng $\qty{40}{V}$ đã đủ làm hỏng một bộ nguồn. Ở đây nó không quan trọng, vì các tầng phía sau bù lại cho nó.

Thứ hai, một khoá chuyển mạch bằng tranzito nối hiệu điện thế cao vào cuộn sơ cấp của biến áp rồi lại ngắt ra, khoảng một trăm nghìn lần mỗi giây. Chương 4 cho thấy tranzito làm việc như một khoá ra sao. Lúc này, cứ coi nó là một khoá mà một hiệu điện thế nhỏ đóng và mở. Nhờ vậy cuộn sơ cấp nhận được một hiệu điện thế biến đổi nhanh, đúng thứ mà biến áp cần. Thứ ba, cuộn thứ cấp cho hiệu điện thế vài vôn, cũng thành từng xung. Một điốt nhanh chỉnh lưu nó, và một tụ điện làm phẳng nó thành $\qty{5.0}{V}$ của dây cáp. Ở $\qty{100}{kHz}$, cứ $\qty{10}{\mu s}$ lại có một đỉnh, dày hơn một nghìn lần so với ở $\qty{100}{Hz}$. Vậy theo @eq:dio-ripple, tụ điện nhỏ hơn một nghìn lần cho cùng gợn sóng.

Thứ tư, bộ sạc phải giữ hiệu điện thế ra ở $\qty{5.0}{V}$ trong khi điện lưới, tụ lọc nguồn và tải đều thay đổi. Một mạch nhỏ ở đầu ra so sánh hiệu điện thế ra với một mức chuẩn và gửi độ chênh lệch về khoá. Khi đó, trong mỗi chu kì, khoá đóng lâu hơn nếu hiệu điện thế ra thấp, và ngắn hơn nếu nó cao. Đây là hồi tiếp, và Chương 6 sẽ bàn trọn vẹn về nó. Tín hiệu phải đi từ phía đầu ra sang phía điện lưới mà không qua dây dẫn nào. Phía đầu ra không được có dây nào nối với điện lưới. Tín hiệu đi qua dưới dạng ánh sáng. **Bộ ghép quang** chứa một điốt phát quang và một đầu thu ánh sáng trong cùng một vỏ kín, cách nhau vài milimét trong lớp cách điện trong suốt. Nửa sau của chương bàn về cả hai linh kiện này.

Bộ sạc theo chuẩn USB Power Delivery có thể cho $\qty{5}{V}$, $\qty{9}{V}$, $\qty{15}{V}$ hoặc $\qty{20}{V}$. Điện thoại yêu cầu một mức qua dây cáp, và bộ sạc đổi mức chuẩn trong mạch hồi tiếp của nó. Các tầng vẫn giữ nguyên.

## Vì sao nó nhỏ

Lí do nằm ở biến áp. Hãy lấy biến áp của E1, @ex:far-transformer. Nó hạ $\qty{230}{V}$ ở $\qty{50}{Hz}$, với 2160 vòng dây trên lõi tiết diện $\qty{4.0}{cm^2}$. Hiệu điện thế trên mỗi vòng dây bằng $\omega B_0 A/\sqrt2$, tỉ lệ với tần số $f$, cảm ứng từ cực đại $B_0$ và tiết diện $A$ của lõi. Vì vậy, để chịu được một hiệu điện thế cho trước, tích của số vòng dây và tiết diện phải tỉ lệ với $1/(fB_0)$.

::: estimate est:dio-core (Lõi biến áp ở 100 kHz)
Lõi thép của E1 có thể dao động tới $B_0 = \qty{1.2}{T}$ ở $\qty{50}{Hz}$. Ở $\qty{100}{kHz}$, thép sẽ mất quá nhiều năng lượng do dòng điện Foucault, dù được ghép từ những lá mỏng. Vì thế bộ sạc dùng lõi ferit, một loại gốm từ các ôxit sắt, hầu như không dẫn điện. Ferit bão hoà ở cảm ứng từ thấp hơn, và ở tần số này nó có thể dao động tới khoảng $B_0 = \qty{0.2}{T}$. Tích $fB_0$ tăng lên theo hệ số
$$ \frac{\qty{100e3}{Hz} \times \qty{0.2}{T}}{\qty{50}{Hz} \times \qty{1.2}{T}} \approx 330 . $$
Với biến áp của E1, tích số vòng dây và tiết diện là $2160 \times \qty{4.0}{cm^2} \approx \qty{8600}{cm^2}$. Ở $\qty{100}{kHz}$, cùng hiệu điện thế ấy chỉ cần $\qty{8600}{cm^2}/330 \approx \qty{26}{cm^2}$. Chẳng hạn, đó là 130 vòng dây trên lõi $\qty{0.2}{cm^2}$, một lõi rộng khoảng $\qty{16}{mm}$.
:::

::: figure fig:dio-core {fig=e2-03-core width=1}
Hai lõi biến áp vẽ cùng tỉ lệ. (a) Lõi lá thép ở @ex:far-transformer, cho $\qty{230}{V}$ ở $\qty{50}{Hz}$, tiết diện $\qty{4.0}{cm^2}$ và 2160 vòng dây ở cuộn sơ cấp. (b) Lõi ferit cho bộ sạc ở $\qty{100}{kHz}$, tiết diện $\qty{0.2}{cm^2}$ và khoảng 130 vòng dây. Cả hai chịu cùng một hiệu điện thế: ở (b), $fB_0$ lớn gấp 330 lần, nên tích số vòng dây và tiết diện có thể nhỏ đi 330 lần.
:::

Vậy tần số cao thu nhỏ biến áp đi rất nhiều lần, và cả các tụ điện nữa (@fig:dio-core). Cái giá phải trả là một mạch vài chục linh kiện thay cho cuộn dây đồng trên lõi thép. Mỗi linh kiện phải làm việc được ở $\qty{100}{kHz}$. Bộ sạc tốt chuyển được 85 đến 90 % công suất vào thành công suất ra, nhiều hơn biến áp điện lưới với mạch chỉnh lưu. Khi không cắm điện thoại, nó tiêu thụ chưa tới một phần mười oát.

## Điốt nhanh

Điốt ở phía cuộn thứ cấp có thể là điốt chỉnh lưu thông thường không? Điốt chỉnh lưu dùng cho điện lưới cần vài micrô giây mới ngừng dẫn khi hiệu điện thế trên nó đổi chiều. Trước hết, điện tích mà dòng thuận để lại trong lớp chuyển tiếp phải chảy ra hết. Ở $\qty{50}{Hz}$, vài micrô giây chẳng đáng gì. Ở $\qty{100}{kHz}$, cả chu kì chỉ dài $\qty{10}{\mu s}$, và điốt sẽ dẫn ngược trong một phần lớn của mỗi chu kì. Bảng thông số của 1N4148 cho **thời gian phục hồi ngược** này tối đa là $\qty{4}{ns}$, nên nó được bán như một điốt chuyển mạch nhanh [@vishay2024diode].

Với bộ sạc, từng phần mười vôn cũng đáng kể. Với đầu ra $\qty{5.0}{V}$, $\qty{2.0}{A}$, một điốt sụt áp $\qty{0.7}{V}$ tiêu tốn $\qty{1.4}{W}$, bằng 14 % công suất ra. Nó sẽ cần một miếng kim loại lớn để giữ mát. **Điốt Schottky** dùng lớp tiếp xúc giữa kim loại và chất bán dẫn thay cho lớp chuyển tiếp pn. Ở những dòng điện như thế, sụt áp của nó vào khoảng $\qty{0.4}{V}$, và nó hầu như không tích điện tích, nên ngừng dẫn ngay lập tức. Nó chỉ tiêu tốn $\qty{0.4}{V} \times \qty{2.0}{A} = \qty{0.8}{W}$. Nhiều bộ sạc còn đi xa hơn, thay điốt bằng một tranzito. Một mạch điều khiển đóng tranzito đúng vào lúc điốt lẽ ra dẫn. Tranzito $\qty{10}{m\Omega}$ ở $\qty{2.0}{A}$ chỉ tiêu tốn $(\qty{2.0}{A})^2 \times \qty{0.010}{\Omega} = \qty{0.04}{W}$.

## Vì sao không bao giờ mở nó ra

Khi bộ sạc làm việc, tụ lọc nguồn nằm ở trên $\qty{300}{V}$, và nó có thể giữ lại phần lớn điện tích ấy sau khi bạn rút phích cắm. Ở $\qty{325}{V}$, tụ điện $\qty{10}{\mu F}$ tích được
$$ \tfrac12 CV^2 = \tfrac12 \times \qty{10e-6}{F} \times (\qty{325}{V})^2 = \qty{0.53}{J} . $$
Chừng đó đủ gây một cú giật đau và bỏng, còn bộ nguồn lớn hơn tích được nhiều hơn hẳn. Khi bộ sạc đang cắm, toàn bộ phía sơ cấp nối với điện lưới. Chỉ có khe cách điện trong biến áp và trong bộ ghép quang giữ cho phía dây cáp an toàn. Khe đó được thử ở vài nghìn vôn. Một bộ sạc đã bị mở ra, bị rơi mạnh hay bị ướt có thể không còn giữ được lớp cách điện ấy. Vì thế các bài thực hành của tập sách này không bao giờ dùng điện lưới. Cũng vì thế, một bộ sạc rẻ tiền không có dấu an toàn thì không đáng đồng tiền bỏ ra.

::: check chk:dio-charger
1. Một bộ sạc $\qty{20}{W}$ lấy $\qty{80}{mA}$ từ tụ lọc nguồn $\qty{22}{\mu F}$. Tìm gợn sóng trên tụ.
2. Ở Việt Nam, điện lưới là $\qty{220}{V}$ hiệu dụng. Tìm hiệu điện thế đỉnh trên tụ lọc nguồn và năng lượng mà tụ $\qty{10}{\mu F}$ tích được ở giá trị đỉnh đó.
3. Vì sao không thể làm biến áp $\qty{50}{Hz}$ nhỏ như biến áp $\qty{100}{kHz}$ chỉ bằng cách giảm số vòng dây?
4. Một bộ sạc cho $\qty{5.0}{V}$, $\qty{3.0}{A}$. Tìm công suất hao phí trên điốt Schottky có sụt áp $\qty{0.45}{V}$, và trên tranzito $\qty{10}{m\Omega}$ làm cùng nhiệm vụ.
:::
