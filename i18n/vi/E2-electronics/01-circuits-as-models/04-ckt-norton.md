---
title: Mạch Norton và phép biến đổi nguồn
source: content/E2-electronics/01-circuits-as-models/04-ckt-norton.md
source_hash: "0bce505f"
translator: agent
reviewed_by: ""
---

Mạch tương đương Thévenin đặt một nguồn áp lí tưởng sau một điện trở. Có một cách thứ hai để vẽ cùng hai con số ấy, với một nguồn dòng lí tưởng mắc song song với một điện trở, và việc chuyển qua lại giữa hai cách vẽ giúp rút gọn một mạng mà không cần viết một phương trình nút nào. Mục này tìm dạng thứ hai, dùng nó cho mạng hai mắt của E1, và xét xem dạng nào mô tả một nguồn thật tốt hơn.

## Cùng một đường, đọc theo chiều kia

Viết đường của mạch tương đương Thévenin, @eq:ckt-thevenin, theo dòng điện thay vì theo hiệu điện thế:
$$ I = \frac{V_\mathrm{Th}}{R_\mathrm{Th}} - \frac{V}{R_\mathrm{Th}} = I_\mathrm{sc} - \frac{V}{R_\mathrm{Th}} . $$
Hãy đọc nó như một mạch điện. Một nguồn dòng lí tưởng đẩy dòng $I_\mathrm{sc}$ vào cực $a$. Một điện trở $R_\mathrm{Th}$ nối từ $a$ đến $b$ lấy đi một phần $V/R_\mathrm{Th}$, và phần còn lại, $I$, đi ra tải. Đó là một nguồn dòng mắc song song với một điện trở, và nó cho đúng đường của mạch tương đương Thévenin (@fig:ckt-norton).

**Định lí Norton** phát biểu: nhìn từ hai cực của nó, một mạng tuyến tính gồm các điện trở và các nguồn lí tưởng tác dụng lên mọi tải như một nguồn dòng lí tưởng $I_\mathrm{N}$ mắc song song với một điện trở $R_\mathrm{N}$, với
$$ I_\mathrm{N} = I_\mathrm{sc} , \qquad R_\mathrm{N} = R_\mathrm{Th} = \frac{V_\mathrm{oc}}{I_\mathrm{sc}} . $$ {#eq:ckt-norton}
Cặp này là *mạch tương đương Norton* của mạng. Nó không cần chứng minh mới: đó chính là đường Thévenin của @der:ckt-thevenin, chỉ đọc với $V$ là nguyên nhân và $I$ là kết quả. Hai mạch tương đương có chung điện trở, và nguồn của mỗi mạch là một đầu mút của đường: điện áp hở mạch với Thévenin, dòng đoản mạch với Norton.

::: figure fig:ckt-norton {fig=e2-01-norton width=1}
(a) Mạch tương đương Thévenin của một mạng: $V_\mathrm{Th}$ nối tiếp với $R_\mathrm{Th}$. (b) Mạch tương đương Norton của nó: một nguồn dòng $I_\mathrm{N} = V_\mathrm{Th}/R_\mathrm{Th}$ song song với $R_\mathrm{N} = R_\mathrm{Th}$. (c) Cả hai cho cùng đường $V = V_\mathrm{Th} - R_\mathrm{Th}I$. Nguồn Thévenin là chỗ đường cắt trục hiệu điện thế, còn nguồn Norton là chỗ đường cắt trục dòng điện.
:::

Chiếc hộp ở @fig:ckt-predict chỉ $\qty{6.0}{V}$ khi để hở và có $R_\mathrm{Th} = \qty{0.50}{kΩ}$. Mạch tương đương Norton của nó là một nguồn dòng $\qty{6.0}{V}/\qty{0.50}{kΩ} = \qty{12}{mA}$ song song với $\qty{0.50}{kΩ}$. Khi mắc tải $\qty{2.0}{kΩ}$, dòng của nguồn chia cho hai điện trở song song. Hai điện trở có cùng hiệu điện thế, nên dòng qua mỗi cái tỉ lệ nghịch với điện trở của nó, và tải nhận phần $R_\mathrm{N}/(R_\mathrm{N} + R_\mathrm{L})$, ở đây là $\qty{12}{mA} \times 0{,}50/2{,}50 = \qty{2.4}{mA}$; hiệu điện thế trên tải là $\qty{2.4}{mA} \times \qty{2.0}{kΩ} = \qty{4.8}{V}$. Đó đúng là đáp số của @ex:ckt-box, và phải như vậy.

## Phép biến đổi nguồn

Hai mạch tương đương dùng được cho một nguồn và một điện trở cũng như cho một mạng lớn. Một nguồn áp $V_\mathrm{s}$ nối tiếp với một điện trở $R$, nhìn từ hai đầu, tác dụng như một nguồn dòng $V_\mathrm{s}/R$ song song với chính điện trở $R$ đó, và ngược lại. Thay dạng này bằng dạng kia là một **phép biến đổi nguồn**. Nó không làm thay đổi điều gì mà phần còn lại của mạch có thể thấy.

Ích lợi của nó là mỗi dạng ghép với nhau theo cách riêng. Các nguồn áp nối tiếp thì cộng lại, các điện trở nối tiếp cũng vậy. Các nguồn dòng song song thì cộng lại, còn các điện trở song song ghép với nhau qua điện dẫn của chúng. Vì thế có thể rút gọn một mạng từng bước: đổi mỗi nhánh sang dạng ghép được với nhánh bên cạnh, ghép lại, rồi đổi kết quả về dạng cũ nếu điều đó giúp cho bước sau.

::: example ex:ckt-transform (Mạng hai mắt của E1 giải bằng phép biến đổi nguồn)
*Bài toán.* Mạng ở @fig:ckt-nodes có một nguồn $\qty{12}{V}$ sau điện trở $\qty{2.0}{Ω}$ và một nguồn $\qty{6.0}{V}$ sau điện trở $\qty{3.0}{Ω}$, cả hai nối từ nút $a$ đến nút gốc. Một điện trở $\qty{6.0}{Ω}$ nối giữa chính hai nút đó. Tìm điện thế của nút $a$ bằng phép biến đổi nguồn. Sau đó tìm mạch tương đương Thévenin mà điện trở $\qty{6.0}{Ω}$ nhìn thấy.

*Lời giải.* Đổi mỗi nguồn cùng điện trở của nó sang dạng Norton: $\qty{12}{V}/\qty{2.0}{Ω} = \qty{6.0}{A}$ song song với $\qty{2.0}{Ω}$, và $\qty{6.0}{V}/\qty{3.0}{Ω} = \qty{2.0}{A}$ song song với $\qty{3.0}{Ω}$ (@fig:ckt-transform-chain). Bây giờ mọi phần tử đều mắc song song giữa nút $a$ và nút gốc. Hai nguồn dòng cộng lại thành $\qty{8.0}{A}$. Ba điện trở có điện dẫn $0{,}50$, $0{,}333$ và $\qty{0.167}{S}$, tổng là $\qty{1.00}{S}$, nên gộp lại chúng bằng $\qty{1.0}{Ω}$. Dòng $\qty{8.0}{A}$ qua $\qty{1.0}{Ω}$ cho $V_a = \qty{8.0}{V}$.

Để tìm mạch tương đương mà điện trở $\qty{6.0}{Ω}$ nhìn thấy, hãy bỏ nó ra. Phần còn lại là $\qty{8.0}{A}$ song song với $\qty{2.0}{Ω}$ và $\qty{3.0}{Ω}$; hai điện trở này song song bằng $\qty{1.2}{Ω}$. Đó là một mạch tương đương Norton với $I_\mathrm{N} = \qty{8.0}{A}$ và $R_\mathrm{N} = \qty{1.2}{Ω}$. Thêm một phép biến đổi nữa cho dạng Thévenin: $V_\mathrm{Th} = \qty{8.0}{A} \times \qty{1.2}{Ω} = \qty{9.6}{V}$ sau $R_\mathrm{Th} = \qty{1.2}{Ω}$.

*Kiểm tra.* Phương trình nút ở @sec:ckt-node-voltages đã cho $\qty{8.0}{V}$. Với mạch tương đương, điện trở $\qty{6.0}{Ω}$ là nửa dưới của một mạch chia điện áp: $\qty{9.6}{V} \times 6{,}0/7{,}2 = \qty{8.0}{V}$, lại đúng như trước.
:::

::: figure fig:ckt-transform-chain {fig=e2-01-transform-chain width=1}
Mạng ở @fig:ckt-nodes, gồm hai nguồn, mỗi nguồn sau một điện trở, và $\qty{6.0}{Ω}$ giữa nút $a$ và nút gốc, được rút gọn bằng phép biến đổi nguồn. (a) Mỗi nguồn cùng điện trở của nó ở dạng Norton: $\qty{6.0}{A}$ song song với $\qty{2.0}{Ω}$ và $\qty{2.0}{A}$ song song với $\qty{3.0}{Ω}$. (b) Các nguồn song song cộng lại thành $\qty{8.0}{A}$, ba điện trở song song bằng $\qty{1.0}{Ω}$, nên nút $a$ ở điện thế $\qty{8.0}{V}$.
:::

Phép biến đổi nguồn là cách nhanh cho một mạch hình thang gồm các nguồn và điện trở. Một mạng có cầu nối và các nhánh bắt chéo có thể không có hai phần nào nối tiếp hay song song. Với mạng như thế, phương pháp điện thế nút ở @sec:ckt-node-voltages là cách chắc chắn, và máy tính cũng làm đúng như thế cho một mạng trăm nút.

## Giống nhau bên ngoài, khác nhau bên trong

Một mạch tương đương là một khẳng định về các cực. Bên trong, hai dạng có thể khác nhau rất xa, và dạng Norton của một cục pin cho thấy điều đó. Cục pin ở phần mở đầu có $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$, nên mạch tương đương Norton của nó là một nguồn dòng $\qty{2.35}{A}$ song song với $\qty{4.0}{Ω}$. Khi nằm trên giá, không nối với gì, toàn bộ $\qty{2.35}{A}$ của mô hình chạy qua điện trở của nó và biến $(\qty{2.35}{A})^2 \times \qty{4.0}{Ω} = \qty{22}{W}$ thành nhiệt. Một cục pin thật nằm trên giá vẫn nguội suốt nhiều năm. Dạng Thévenin của cùng cục pin ấy không có dòng điện khi nằm trên giá, và tình cờ điều đó khớp với những gì có bên trong cục pin. Không dạng nào nói được điều gì đúng về nhiệt, về các phản ứng hoá học hay về lượng điện tích còn lại bên trong. Chúng chỉ khớp với cục pin ở hai cực, và chỉ trong khoảng mà đường còn thẳng.

## Khi nào nguồn dòng là hình ảnh tốt hơn

Mọi nguồn tuyến tính đều có cả hai dạng, nên chọn dạng nào là chọn cách hình dung. Một nguồn có điện áp hầu như không đổi theo tải, như cục pin hay bộ sạc, có $R_\mathrm{Th}$ nhỏ. Dạng Thévenin nói ngay điều đó: một nguồn áp lí tưởng với một điện trở nhỏ mắc nối tiếp. Một nguồn có dòng điện hầu như không đổi theo tải thì có $R_\mathrm{N}$ lớn, và với nó dạng Norton là tự nhiên.

Một điốt quang có hiệu điện thế ngược đặt vào là một nguồn như vậy. Ánh sáng giải phóng các hạt tải điện bên trong nó, và mỗi hạt đều đi qua lớp chuyển tiếp, nên dòng điện do ánh sáng quyết định và ít thay đổi theo hiệu điện thế. Một điốt quang nhỏ trong một căn phòng sáng cho vài chục micrôampe. Mạch tương đương Norton của nó là một nguồn dòng cỡ đó song song với một điện trở nhiều megaôm. Dòng điện vẫn như nhau dù tải là $\qty{1}{kΩ}$ hay $\qty{10}{kΩ}$, miễn là hiệu điện thế trên tải còn nhỏ hơn hiệu điện thế phân cực điốt. Côlectơ của tranzito ở Chương 4 là một nguồn khác thuộc loại này: dòng của nó do bazơ quyết định, và khi hiệu điện thế của nó thay đổi, dòng gần như không nhúc nhích.

Hai nguồn lí tưởng là hai đầu của dải này. Một nguồn áp lí tưởng có $R_\mathrm{Th} = 0$, nên nó không có dạng Norton: dòng đoản mạch của nó sẽ là vô hạn. Một nguồn dòng lí tưởng có $R_\mathrm{N} \to \infty$, nên nó không có dạng Thévenin. Mọi nguồn thật đều có điện trở hữu hạn nên có cả hai dạng.

Khi nguồn là đầu ra của một tầng, điện tử học đặt cho điện trở của mạch tương đương một tên riêng. Điện trở nhìn ngược vào đầu ra, $R_\mathrm{Th}$ hay $R_\mathrm{N}$, là *điện trở ra* $R_\mathrm{out}$ của tầng đó. Một tầng có $R_\mathrm{out}$ nhỏ cấp cho tải như một nguồn áp, còn một tầng có $R_\mathrm{out}$ lớn cấp cho tải như một nguồn dòng. Từ Chương 5 trở đi, mỗi bộ khuếch đại được mô tả một phần bằng chính con số này.

::: check chk:ckt-norton
1. Một nguồn chỉ $\qty{3.0}{V}$ khi để hở và cho $\qty{15}{mA}$ qua một dây dẫn nối qua hai cực của nó. Vẽ mạch tương đương Norton của nó cùng hai con số.
2. Đổi một nguồn dòng $\qty{4.0}{mA}$ song song với $\qty{2.5}{kΩ}$ sang dạng Thévenin.
3. Hai nguồn Norton, $\qty{1.0}{mA}$ song song với $\qty{3.0}{kΩ}$ và $\qty{2.0}{mA}$ song song với $\qty{6.0}{kΩ}$, được mắc song song với nhau, mũi tên cùng chiều. Tìm nguồn Norton duy nhất thay thế chúng, và điện áp của nó khi không có tải.
4. Khi không nối với gì, mạch tương đương Norton của cục pin ở phần mở đầu biến $\qty{22}{W}$ thành nhiệt. Vì sao mô hình vẫn đúng về mọi điều mà một tải có thể đo được?
:::
