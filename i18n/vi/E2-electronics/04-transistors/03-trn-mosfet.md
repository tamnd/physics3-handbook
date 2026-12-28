---
title: MOSFET
source: content/E2-electronics/04-transistors/03-trn-mosfet.md
source_hash: "49097a65"
translator: agent
reviewed_by: ""
---

Khoá ở @sec:trn-switch lấy $\qty{6.7}{mA}$ từ chân suốt thời gian rơle đóng. Một bo mạch có tám lối ra như thế sẽ cần nhiều dòng điện hơn mức các chân được phép cấp. Chân của bo mạch ESP32 còn yếu hơn: chúng cho $\qty{3.3}{V}$, chứ không phải $\qty{5}{V}$. Có một loại tranzito thứ hai hoàn toàn không cần dòng điện không đổi. Một hiệu điện thế trên một bản cách điện điều khiển nó, như điện tích trên một tụ điện điều khiển điện trường giữa hai bản. Mục này mô tả nó theo bảng thông số của 2N7000 [@onsemi2025mosfet], và hỏi một chân $\qty{3.3}{V}$ có mở được nó không.

## Cực cổng trên một lớp cách điện

::: figure fig:trn-mosfet-structure {fig=e2-04-mosfet-structure width=1}
(a) Mặt cắt của một MOSFET kênh n, phóng to rất nhiều. Hai đảo loại n, cực nguồn và cực máng, nằm trong một khối loại p. Giữa chúng, một lớp ôxit mỏng ngăn cách cực cổng với silic. Cực cổng dương hút electron vào một kênh dẫn mỏng dưới lớp ôxit, nối cực nguồn với cực máng. (b) Kí hiệu, cùng với điốt do khối và cực máng tạo thành. Bên cạnh là vỏ của 2N7000 nhìn từ mặt phẳng, với các chân S, G và D từ trái sang phải [@onsemi2025mosfet].
:::

@fig:trn-mosfet-structure (a) cho thấy bên trong. Một khối silic loại p có hai đảo loại n ở mặt trên, là cực nguồn và cực máng. Khi cực cổng không có hiệu điện thế, đường từ cực nguồn sang cực máng đi qua hai lớp chuyển tiếp pn quay lưng vào nhau, và không có dòng điện. Trên khe giữa hai đảo là một lớp silic điôxit dày vài chục nanômét. Trên lớp đó là một bản dẫn điện, gọi là cực cổng. Ôxit là chất cách điện tốt, nên không có dòng điện không đổi nào chạy vào cực cổng.

Hãy làm cho cực cổng dương so với cực nguồn và khối. Cực cổng và lớp silic dưới nó tạo thành một tụ điện, với lớp ôxit ở giữa. Điện tích dương trên cực cổng hút electron lên bề mặt silic. Khi có đủ electron, một lớp mỏng của khối p chuyển thành loại n. Kênh electron này nối cực nguồn với cực máng, và dòng điện có thể chạy giữa chúng. Hiệu điện thế của cực cổng càng lớn, kênh càng có nhiều electron, và điện trở của nó càng nhỏ.

::: definition def:trn-mosfet (MOSFET)
**Tranzito hiệu ứng trường** là tranzito có dòng điện chạy dọc một kênh dẫn, được mở và đóng bởi điện trường của một cực thứ ba, cực cổng. **MOSFET** (tranzito hiệu ứng trường kim loại – ôxit – bán dẫn) là tranzito hiệu ứng trường có cực cổng cách điện với kênh dẫn bằng một lớp ôxit mỏng. Các cực của nó là cực nguồn, cực cổng và cực máng. Trong MOSFET kênh n, dòng điện cực máng $I_\mathrm{D}$ chạy vào cực máng, còn các hiệu điện thế $V_\mathrm{GS}$ và $V_\mathrm{DS}$ được tính từ cực nguồn.
:::

Tranzito lưỡng cực và MOSFET khác nhau ở thứ điều khiển chúng. Tranzito lưỡng cực cần một dòng điện vào cực gốc, vì dòng điện cực gốc là một phần trong cách nó làm việc. MOSFET chỉ cần một hiệu điện thế trên cực cổng, và chỉ có dòng điện vào cực cổng khi điện tích của nó thay đổi. Bảng thông số của 2N7000 cho phép nhiều nhất $\qty{10}{nA}$ vào cực cổng ở $V_\mathrm{GS} = \qty{15}{V}$ [@onsemi2025mosfet]. Con số ấy nhỏ hơn dòng điện cực gốc của @ex:trn-lamp một triệu lần.

## Ngưỡng và các đường đặc trưng

Vài electron ở bề mặt chưa tạo thành kênh dẫn. Hiệu điện thế của cực cổng trước hết phải vượt qua một giá trị nhất định.

::: definition def:trn-threshold (Điện áp ngưỡng)
**Điện áp ngưỡng** $V_\mathrm{th}$ của MOSFET là hiệu điện thế của cực cổng mà ở đó kênh dẫn bắt đầu dẫn điện. Bảng thông số cho nó là giá trị $V_\mathrm{GS}$ mà ở đó dòng điện cực máng đạt một giá trị nhỏ được nêu rõ. Với 2N7000, giá trị ấy là $\qty{1}{mA}$, khi cực máng nối với cực cổng.
:::

Bảng thông số của 2N7000 cho ngưỡng ít nhất là $\qty{0.8}{V}$, điển hình là $\qty{2.1}{V}$, và nhiều nhất là $\qty{3.0}{V}$ [@onsemi2025mosfet]. Độ phân tán này lớn ngang với độ phân tán của $\beta$ ở tranzito lưỡng cực. Nó đến từ các điện tích bị bẫy trong lớp ôxit và ở bề mặt của nó, vốn thay đổi từ lô này sang lô khác. Ngưỡng cũng giảm vài milivôn cho mỗi kelvin.

::: figure fig:trn-mosfet-curves {fig=e2-04-mosfet-curves width=1}
Các đường đặc trưng của một mô hình 2N7000, khớp với các đường đặc trưng ra điển hình trong bảng thông số [@onsemi2025mosfet]. (a) Dòng điện cực máng theo $V_\mathrm{GS}$ ở $V_\mathrm{DS} = \qty{10}{V}$. Đường liền là linh kiện điển hình, có ngưỡng $\qty{2.5}{V}$; các chấm được đọc từ bảng thông số. Đường đứt là một linh kiện có ngưỡng lớn nhất trong bảng thông số, $\qty{3.0}{V}$. Ở $\qty{3.3}{V}$, hai linh kiện mang nhiều nhất $\qty{152}{mA}$ và $\qty{36}{mA}$. (b) Dòng điện cực máng của linh kiện điển hình theo $V_\mathrm{DS}$, với bốn hiệu điện thế của cực cổng. Mỗi đường bắt đầu bằng một đoạn thẳng, tức là một điện trở, rồi nằm ngang. Đường đứt đánh dấu mức $\qty{200}{mA}$ của một quạt nhỏ.
:::

@fig:trn-mosfet-curves (a) cho thấy dòng điện theo hiệu điện thế của cực cổng. Dưới ngưỡng không có dòng điện. Trên ngưỡng, dòng điện tăng gần như theo bình phương của $V_\mathrm{GS} - V_\mathrm{th}$, và chậm hơn khi dòng điện lớn. Các đường đặc trưng điển hình trong bảng thông số cho $\qty{70}{mA}$ ở $\qty{3}{V}$ và $\qty{400}{mA}$ ở $\qty{4}{V}$. Chúng thuộc về một linh kiện có ngưỡng khoảng $\qty{2.5}{V}$, cao hơn giá trị điển hình trong bảng một chút. Một linh kiện có ngưỡng lớn nhất, $\qty{3.0}{V}$, có cùng đường cong ấy dịch sang phải nửa vôn.

Các đường đặc trưng ra trên @fig:trn-mosfet-curves (b) trông giống của tranzito lưỡng cực, với hiệu điện thế của cực cổng thay cho dòng điện cực gốc. Mỗi đường nằm ngang khi $V_\mathrm{DS}$ lớn: ở đó MOSFET là một nguồn dòng do cực cổng đặt ra. Khi $V_\mathrm{DS}$ nhỏ, mỗi đường là một đoạn thẳng qua gốc toạ độ, nên kênh dẫn là một điện trở. Điện trở ấy là *điện trở khi mở* $R_\mathrm{on}$, và khoá làm việc ở đó. Bảng thông số cho nhiều nhất $\qty{5.3}{Ω}$ ở $V_\mathrm{GS} = \qty{4.5}{V}$ và $\qty{5}{Ω}$ ở $\qty{10}{V}$; giá trị điển hình là $\qty{1.8}{Ω}$ và $\qty{1.2}{Ω}$ [@onsemi2025mosfet]. Như vậy MOSFET đang mở là một điện trở nhỏ, còn tranzito lưỡng cực bão hoà có một sụt áp cố định khoảng $\qty{0.2}{V}$.

## Khoá điều khiển từ chân 3,3 V

::: figure fig:trn-esp32 {fig=e2-04-esp32 width=0.7}
Một chân của ESP32 đóng ngắt một LED đỏ từ nguồn $\qty{5.0}{V}$ qua một 2N7000. Điện trở $\qty{220}{Ω}$ nối tiếp với cực cổng giới hạn dòng điện ồ vào lúc đầu. Điện trở $\qty{100}{kΩ}$ giữ cực cổng ở mức đất khi chân bị thả nổi. LED của @fig:dio-led, cùng điện trở $\qty{330}{Ω}$ của nó, lấy $\qty{9.7}{mA}$.
:::

@fig:trn-esp32 là khoá ấy. Nó trông giống @fig:trn-switch, với một MOSFET thay cho tranzito lưỡng cực. Cực cổng không lấy dòng điện không đổi, nên chân giữ trọn $\qty{3.3}{V}$ của nó. Câu hỏi là $\qty{3.3}{V}$ có đủ hay không. Bảng trong bảng thông số chỉ cam kết $R_\mathrm{on}$ ở $\qty{4.5}{V}$ và $\qty{10}{V}$. Ở $\qty{3.3}{V}$, nó không cam kết gì, và ngưỡng có thể cao tới $\qty{3.0}{V}$.

::: example ex:trn-esp32 (Điều khiển 2N7000 từ một chân của ESP32)
*Bài toán.* Một chân của ESP32 đặt $\qty{3.3}{V}$ vào cực cổng của một 2N7000. Nó có đóng ngắt được LED đỏ trên @fig:trn-esp32, ở khoảng $\qty{10}{mA}$ không? Nó có đóng ngắt được một quạt nhỏ $\qty{5}{V}$ lấy $\qty{200}{mA}$ không?

*Lời giải.* Với linh kiện điển hình, mô hình của @fig:trn-mosfet-curves cho nhiều nhất $\qty{152}{mA}$ ở $V_\mathrm{GS} = \qty{3.3}{V}$ và $R_\mathrm{on} = \qty{2.66}{Ω}$ khi dòng điện nhỏ. Khi đó LED lấy $\qty{9.7}{mA}$, và MOSFET chỉ sụt $\qty{9.7}{mA} \times \qty{2.66}{Ω} = \qty{26}{mV}$. Một linh kiện có ngưỡng lớn nhất vẫn cho tới $\qty{36}{mA}$, với $R_\mathrm{on} = \qty{4.85}{Ω}$, và LED vẫn sáng hẳn. Cái quạt thì khác. Ngay cả linh kiện điển hình cũng chỉ cho tối đa $\qty{152}{mA}$, còn linh kiện tệ nhất cho $\qty{36}{mA}$. Quạt sẽ chỉ nhận một phần hiệu điện thế, còn MOSFET nhận phần còn lại và nóng lên.

*Kiểm tra.* Các đáp số cho linh kiện tệ nhất đến từ mô hình, dịch tới ngưỡng $\qty{3.0}{V}$, chứ không phải từ một cam kết của bảng thông số. Khoảng dư cho LED rất lớn, nên đáp số vẫn đứng vững. Với cái quạt, hãy dùng một MOSFET mà bảng thông số cho $R_\mathrm{on}$ ở $V_\mathrm{GS} = \qty{2.5}{V}$ hoặc thấp hơn, hoặc điều khiển cực cổng từ $\qty{5}{V}$.
:::

Quy tắc của ví dụ là chung. MOSFET chỉ là một khoá an toàn khi bảng thông số của nó cho $R_\mathrm{on}$ ở hiệu điện thế cực cổng mà bạn có. Ngưỡng thấp hơn hiệu điện thế của chân là chưa đủ, vì ở ngưỡng linh kiện chỉ mang $\qty{1}{mA}$.

## Cực cổng là một tụ điện

Cực cổng có lấy dòng điện trong lúc nó được nạp. Bảng thông số cho điện dung vào là $\qty{20}{pF}$, nhiều nhất $\qty{50}{pF}$ [@onsemi2025mosfet]. Muốn mở MOSFET, chân phải nạp điện dung ấy tới $\qty{3.3}{V}$, và muốn tắt thì phải xả nó. Điện trở $\qty{220}{Ω}$ trên @fig:trn-esp32 giới hạn dòng điện đỉnh ở $\qty{3.3}{V}/\qty{220}{Ω} = \qty{15}{mA}$. Với $\qty{50}{pF}$, hằng số thời gian là $\qty{220}{Ω} \times \qty{50}{pF} = \qty{11}{ns}$, nên khoá vẫn nhanh. Điện trở này cũng làm tắt dao động ngân trên dây nối của cực cổng.

Điện trở $\qty{100}{kΩ}$ từ cực cổng xuống đất có một việc khác. Trong lúc bo mạch khởi động hoặc khởi động lại, các chân của nó bị thả nổi, không nối với gì cả. Cực cổng thả nổi giữ điện tích nó có lần cuối, hoặc nhận điện tích từ tay người hay từ một dây dẫn gần đó. Nó có thể nằm gần ngưỡng, và MOSFET sẽ mở một nửa và nóng lên. Điện trở xả điện tích trong $\qty{100}{kΩ} \times \qty{50}{pF} = \qty{5}{\mu s}$, và giữ cực cổng ở mức đất. Nó chỉ lấy $\qty{33}{\mu A}$ từ chân khi chân ở mức cao.

Lớp ôxit mỏng có hai điểm yếu. Hiệu điện thế cực cổng trên $\qty{20}{V}$ đánh thủng nó vĩnh viễn [@onsemi2025mosfet]. Một tia lửa tĩnh điện cũng làm được điều đó, và một người đi trên thảm mang trên mình hàng nghìn vôn. Hãy để linh kiện trong túi cho tới khi dùng, và chạm vào một vật kim loại nối đất trước.

Kí hiệu trên @fig:trn-mosfet-structure (b) có một điốt. Khối được nối với cực nguồn, và khối cùng cực máng tạo thành một lớp chuyển tiếp pn. Nó dẫn điện khi cực máng xuống thấp hơn cực nguồn. Nó không thay được điốt dập của cuộn dây, vì tia lửa của cuộn dây đẩy cực máng lên, chứ không đẩy xuống. MOSFET đóng ngắt một rơle cần một điốt dập riêng, như trên @fig:trn-flyback.

## Chọn tranzito nào làm khoá

Hai loại tranzito làm cùng một việc theo những cách khác nhau. Bảng dưới đặt 2N3904 và 2N7000 cạnh nhau, khi dùng làm khoá điều khiển từ một chân.

| | 2N3904 | 2N7000 |
| --- | --- | --- |
| Được điều khiển bằng | dòng điện cực gốc, khoảng một phần mười dòng điện của tải | hiệu điện thế cực cổng, cao hơn ngưỡng vài vôn |
| Dòng điện không đổi lấy từ chân | $\qty{6.7}{mA}$ cho tải $\qty{60}{mA}$ | nhiều nhất $\qty{10}{nA}$ |
| Mở ở | $V_\mathrm{BE} \approx \qty{0.65}{V}$, từ chân bất kì | $V_\mathrm{th}$ từ $\qty{0.8}{V}$ đến $\qty{3.0}{V}$ |
| Khi mở | sụt áp từ $\qty{0.2}{V}$ đến $\qty{0.3}{V}$ | một điện trở, nhiều nhất $\qty{5.3}{Ω}$ ở $\qty{4.5}{V}$ |
| Dòng điện và hiệu điện thế lớn nhất | $\qty{200}{mA}$, $\qty{40}{V}$ | $\qty{200}{mA}$, $\qty{60}{V}$ |
| Điểm yếu | dòng điện cực gốc; tắt chậm | ngưỡng khi hiệu điện thế cực cổng thấp; tĩnh điện |

Từ một chân $\qty{5}{V}$, loại nào cũng dùng được cho tải tới khoảng $\qty{100}{mA}$. Từ một chân $\qty{3.3}{V}$, tranzito lưỡng cực là lựa chọn an toàn hơn, trừ khi MOSFET có bảng thông số cho hiệu điện thế đó. Với tải lớn hơn, các quy tắc vẫn như vậy, với linh kiện lớn hơn. Một MOSFET công suất có $R_\mathrm{on}$ vài miliôm đóng ngắt được hàng chục ampe. Ngày nay nó là khoá quen dùng của động cơ và bộ sạc.

::: check chk:trn-mosfet
1. Một 2N7000 có $R_\mathrm{on} = \qty{1.8}{Ω}$. Ở $\qty{150}{mA}$, nó sụt bao nhiêu vôn và nhận công suất bao nhiêu?
2. Vì sao MOSFET cần một điện trở từ cực cổng xuống đất, còn khoá lưỡng cực trên @fig:trn-switch thì không?
3. Một cực cổng $\qty{50}{pF}$ được điều khiển qua $\qty{1.0}{kΩ}$. Nó mất bao lâu để nạp tới 63 % hiệu điện thế của chân?
4. Ngưỡng của một linh kiện là $\qty{2.1}{V}$. Điều đó có nghĩa là nó mang dòng điện lớn ở $\qty{2.5}{V}$ không?
:::
