---
title: Linh kiện là những mô hình
source: content/E2-electronics/01-circuits-as-models/01-ckt-parts-as-models.md
source_hash: "aacfa3ef"
translator: agent
reviewed_by: ""
---

Sơ đồ mạch là một bản vẽ các quy tắc. Mỗi kí hiệu trong đó đại diện cho một quy tắc giữa dòng điện qua một linh kiện và hiệu điện thế giữa hai đầu nó. Linh kiện thật chỉ tuân theo quy tắc đó một phần: điện trở nóng lên và thay đổi, dây dẫn có một chút điện trở, pin cạn dần. Mục này nêu các quy tắc đơn giản mà điện tử học bắt đầu từ đó, và nói mỗi quy tắc thôi đúng ở đâu. Sau đó nó mô hình hoá một cục pin bằng hai quy tắc như thế, đọc xem một bảng dữ liệu thật nói gì về một cục pin thật, và tìm dòng điện qua một tải không tuân theo quy tắc đơn giản nào cả.

## Mô hình là một quy tắc và một phạm vi

Hãy chọn một linh kiện có hai cực. Gọi $I$ là dòng điện đi vào một cực và đi ra ở cực kia, và $V$ là hiệu điện thế giữa hai đầu linh kiện, đo theo quy ước dấu thụ động của E1: dòng điện đi vào ở đầu có điện thế cao hơn khi $V$ và $I$ đều dương. Trong tập sách này, một *mô hình* của linh kiện là một quy tắc giữa $I$ và $V$, cùng với phạm vi dòng điện, hiệu điện thế, tần số và nhiệt độ mà trong đó quy tắc đúng đủ tốt cho câu hỏi.

Mô hình được dùng nhiều nhất là mô hình của E1, @sec:cur-ohm. Một [[resistance|điện trở]] tuân theo [[ohms-law|định luật Ohm]], $V = IR$ (@eq:cur-ohm), với $R$ cố định. Một điện trở $\qty{1}{kΩ}$ bán ra với dung sai 1 % và công suất định mức $\qty{0.25}{W}$ tuân theo định luật đó tới 1 % khi nó còn dưới một phần tư oát và gần nhiệt độ phòng. Vượt quá mức đó, nó nóng lên, điện trở của nó trôi đi, và cuối cùng nó cháy. Vậy phạm vi là một phần của mô hình. Một mô hình không có phạm vi thì chưa phải là mô hình, mà chỉ là một hi vọng.

Đồ thị của $V$ theo $I$ là hình ảnh rõ nhất của một mô hình, và chương này vẽ mọi linh kiện theo cùng một cách, với $I$ theo chiều ngang và $V$ theo chiều đứng, như E1 đã vẽ hiệu điện thế giữa hai cực ở @fig:cur-terminal-voltage. Một điện trở là một đường thẳng đi qua gốc, với hệ số góc $R$ (@fig:ckt-ideal-parts a).

::: figure fig:ckt-ideal-parts {fig=e2-01-ideal-parts width=1}
Năm mô hình đơn giản nhất, mỗi mô hình là một đồ thị của hiệu điện thế $V$ theo dòng điện $I$. (a) Điện trở: một đường thẳng qua gốc với hệ số góc $R$. (b) Dây dẫn: $V = 0$ với mọi dòng điện. (c) Mạch hở: $I = 0$ với mọi hiệu điện thế. (d) Nguồn áp lí tưởng: $V = V_\mathrm{s}$ với mọi dòng điện. (e) Nguồn dòng lí tưởng: $I = I_\mathrm{s}$ với mọi hiệu điện thế.
:::

## Dây dẫn và mạch hở

Có hai mô hình đơn giản đến mức sơ đồ không vẽ chúng thành linh kiện. Một *dây dẫn* trong sơ đồ là một linh kiện có $V = 0$ với mọi dòng điện: một đường nằm ngang trên đồ thị (@fig:ckt-ideal-parts b). Nó là một điện trở với $R = 0$. Một sợi dây đồng thật, tiết diện $\qty{0.5}{mm^2}$ và dài $\qty{20}{cm}$, có khoảng $\qty{7}{mΩ}$. Nó là một dây dẫn tốt khi đặt cạnh một điện trở $\qty{1}{kΩ}$, và là một dây dẫn kém khi đặt cạnh $\qty{0.1}{Ω}$ của một ắc quy ô tô đang khởi động động cơ. Một *mạch hở*, một khe hở không có linh kiện nào, có $I = 0$ với mọi hiệu điện thế: một đường thẳng đứng (@fig:ckt-ideal-parts c). Nó là một điện trở với $R \to \infty$. Không khí giữa hai cực là một mạch hở với vài vôn; ở vài nghìn vôn trên mỗi milimét, nó bị đánh thủng và cho một tia lửa đi qua.

## Các nguồn lí tưởng

Một điện trở lấy năng lượng từ mạch. Một nguồn cấp năng lượng cho mạch. Hai mô hình của nguồn là những viên gạch dựng nên mọi mô hình trong tập sách này.

Một **nguồn áp lí tưởng** giữ hiệu điện thế $V_\mathrm{s}$ giữa hai cực của nó, bất kể dòng điện nào chạy qua nó. Đồ thị của nó là một đường nằm ngang ở $V = V_\mathrm{s}$ (@fig:ckt-ideal-parts d). Dòng điện do thứ bạn nối vào nó quyết định: một điện trở $R$ mắc vào nó nhận $I = V_\mathrm{s}/R$. Mô hình có một giới hạn mà không nguồn thật nào đạt được. Một dây dẫn nối vào một nguồn áp lí tưởng sẽ mang một dòng điện vô hạn. Một bộ nguồn phòng thí nghiệm tốt gần với mô hình trong phạm vi của nó, rồi dừng lại: nó giữ $\qty{5.00}{V}$ chính xác tới vài milivôn với mọi dòng điện cho tới giới hạn của nó, chẳng hạn $\qty{3}{A}$, rồi hạ hiệu điện thế xuống để giữ dòng ở mức đó.

Một **nguồn dòng lí tưởng** giữ dòng điện $I_\mathrm{s}$ qua nó, bất kể nó cần hiệu điện thế bao nhiêu để làm vậy. Đồ thị của nó là một đường thẳng đứng ở $I = I_\mathrm{s}$ (@fig:ckt-ideal-parts e). Kí hiệu của nó là một vòng tròn có mũi tên theo chiều dòng điện. Một nguồn $\qty{20}{mA}$ cho $\qty{2.0}{V}$ trên một điện trở $\qty{100}{Ω}$ và $\qty{20}{V}$ trên $\qty{1}{kΩ}$. Một mạch hở mắc vào nó sẽ cần một hiệu điện thế vô hạn, điều mà không nguồn thật nào cho được. Không có gì trong ngăn kéo nhà bếp trông giống một nguồn dòng. Nhưng dòng quang điện của một điốt quang và dòng côlectơ của một tranzito gần như cố định trong khi hiệu điện thế giữa hai đầu chúng thay đổi, và Chương 3 và 4 mô hình hoá chúng theo cách này. Một bộ sạc pin điện thoại giữ một dòng điện cố định trong phần lớn thời gian sạc.

## Cục pin như một mô hình

Một cục pin không phải là nguồn áp lí tưởng. Hiệu điện thế của nó giảm khi có tải, như ở @fig:ckt-opening. E1 đã mô hình hoá nó bằng một nguồn lí tưởng có [[electromotive-force|suất điện động]] $\mathcal{E}$ mắc nối tiếp với một điện trở $r$, là [[internal-resistance|điện trở trong]] của nó. Khi đó [[terminal-voltage|hiệu điện thế giữa hai cực]] là $V = \mathcal{E} - Ir$ (@eq:cur-terminal). Theo ngôn ngữ của mục này, mô hình là hai linh kiện lí tưởng mắc nối tiếp, và đồ thị của nó là một đường thẳng bắt đầu ở $\mathcal{E}$ khi $I = 0$ và đi xuống với hệ số góc $-r$ (@fig:ckt-real-source).

::: figure fig:ckt-real-source {fig=e2-01-real-source width=1}
(a) Mô hình của một cục pin: một nguồn áp lí tưởng $\mathcal{E}$ mắc nối tiếp với một điện trở $r$, bên trong hộp nét đứt, với hai cực ở bên ngoài. (b) Hiệu điện thế giữa hai cực theo dòng điện của nó, với cục pin của @fig:ckt-opening, $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$ (nét liền), bên cạnh một nguồn áp lí tưởng $\qty{9.40}{V}$ (nét đứt). Đường của mô hình sẽ về không ở $\mathcal{E}/r = \qty{2.35}{A}$; ở đó một cục pin thật đã cách xa mô hình.
:::

Một đường thẳng có hai con số, và hai số chỉ xác định chúng. Hãy đọc hiệu điện thế với hai tải, và bạn có $\mathcal{E}$ và $r$.

::: example ex:ckt-two-readings (Suất điện động và điện trở trong từ hai số chỉ)
*Bài toán.* Cục pin của @fig:ckt-opening chỉ $V_1 = \qty{9.36}{V}$ với tải $R_1 = \qty{1000}{Ω}$, và $V_2 = \qty{8.66}{V}$ với tải $R_2 = \qty{47}{Ω}$. Đây là các số chỉ mô phỏng từ một mô hình. Tìm $\mathcal{E}$ và $r$.

*Lời giải.* Các dòng điện là $I_1 = V_1/R_1 = \qty{9.36}{mA}$ và $I_2 = V_2/R_2 = \qty{184.3}{mA}$. Cả hai điểm nằm trên đường $V = \mathcal{E} - Ir$. Trừ hai phương trình cho nhau: $V_1 - V_2 = (I_2 - I_1)\,r$, nên
$$ r = \frac{V_1 - V_2}{I_2 - I_1} = \qty{4.00}{Ω} . $$
Khi đó $\mathcal{E} = V_1 + I_1 r = \qty{9.40}{V}$.

*Kiểm tra.* Mô hình phải cho được các số chỉ khác của @fig:ckt-opening. Với $\qty{100}{Ω}$, nó cho dòng điện $\qty{9.40}{V}/\qty{104}{Ω} = \qty{90.4}{mA}$ và hiệu điện thế $\qty{9.40}{V} \times 100/104 = \qty{9.04}{V}$, đúng bằng số chỉ. Suất điện động cao hơn chữ "9 V" trên nhãn một chút, như với mọi cục pin kiềm mới.
:::

Mô hình đúng trong vài giây. Qua nhiều phút và nhiều giờ, một cục pin hoàn toàn không phải là một cặp $\mathcal{E}$ và $r$ cố định, và bảng dữ liệu của nó cho thấy điều đó.

## Bảng dữ liệu nói gì

Nhà sản xuất một linh kiện cho biết nó làm gì trong một bảng dữ liệu. Bảng dữ liệu của Energizer 522, một loại pin kiềm 9 V phổ biến, cho biết hoá chất của nó (kẽm và mangan điôxit), hiệu điện thế danh định $\qty{9.0}{V}$, khối lượng $\qty{45}{g}$ và khoảng nhiệt độ làm việc, từ $\qty{-18}{°C}$ đến $\qty{55}{°C}$ [@energizer2019]. Nội dung chính của nó là một bộ đường cong: pin chạy được bao lâu ở một dòng điện không đổi cho tới khi hiệu điện thế của nó giảm xuống $\qty{4.8}{V}$. Đọc từ các đường cong này, điện lượng mà pin cho là khoảng $\qty{600}{mA h}$ ở $\qty{10}{mA}$, $\qty{560}{mA h}$ ở $\qty{25}{mA}$ và $\qty{440}{mA h}$ ở $\qty{50}{mA}$ (@fig:ckt-capacity).

::: figure fig:ckt-capacity {fig=e2-01-capacity width=0.8}
Điện lượng mà một cục Energizer 522 cho ở một dòng điện không đổi cho tới khi hiệu điện thế của nó giảm xuống $\qty{4.8}{V}$, ở $\qty{21}{°C}$, đọc từ các đường cong trong bảng dữ liệu của nó [@energizer2019]. Ở dòng gấp năm lần, pin cho khoảng ba phần tư điện lượng, và chạy trong $\qty{8.8}{h}$, không phải $\qty{12}{h}$.
:::

Có hai điều trong đó quan trọng đối với mô hình. Thứ nhất, điện lượng phụ thuộc vào dòng điện. Nếu pin là một kho điện lượng cố định thì $\qty{50}{mA}$ sẽ chạy được $600/50 = 12$ giờ; nó chỉ chạy được $440/50 = 8{,}8$ giờ. Các phản ứng hoá học gần các điện cực không theo kịp một dòng điện lớn, và hiệu điện thế giảm tới giới hạn trước khi kẽm được dùng hết. Thứ hai, bảng dữ liệu hoàn toàn không cho điện trở trong. Điện trở này thay đổi theo tuổi của pin, nhiệt độ của nó và dòng điện, và nhà sản xuất không cam kết một con số nào. Đó là lí do các số chỉ của @fig:ckt-opening được mô phỏng từ một mô hình, và lí do bài thực hành của chương này đo $r$ trên chính cục pin của bạn. Một con số trong tập sách này lấy từ một bảng dữ liệu sẽ nêu tên linh kiện và bảng dữ liệu; một con số được mô phỏng sẽ nói rõ như vậy.

## Đường tải

Hãy nối một tải vào một nguồn. Dòng điện và hiệu điện thế của tải bằng dòng điện và hiệu điện thế của nguồn: cùng một dòng chạy qua cả hai, và cùng một hiệu điện thế đặt giữa hai đầu cả hai. Trên đồ thị $V$ theo $I$, điểm của mạch nằm đồng thời trên đường của nguồn và trên đường cong của tải. Nó là chỗ hai đường cắt nhau.

Với một nguồn được mô hình hoá bằng $\mathcal{E}$ và $r$, hoặc bằng một nguồn áp lí tưởng $V_\mathrm{s}$ bất kì mắc nối tiếp với một điện trở $R$, đường của nguồn là
$$ V = V_\mathrm{s} - IR . $$ {#eq:ckt-load-line}
Nó được gọi là **đường tải**: nó đúng với bất kì tải nào bạn nối vào, và nó cắt trục hiệu điện thế ở $V_\mathrm{s}$ và trục dòng điện ở $V_\mathrm{s}/R$. Điểm mà đường cong của tải cắt nó là **điểm làm việc** của mạch. Với tải là một điện trở, giao điểm đến từ hai đường thẳng, và nó là kết quả của E1, $I = \mathcal{E}/(R + r)$. Đường tải xứng đáng với tên của nó khi tải không phải là điện trở: một bóng đèn, một điốt, một tranzito. Khi đó đường cong của tải không có công thức đơn giản, nhưng giao điểm vẫn đọc được trên đồ thị, như ở @fig:ckt-load-line.

::: figure fig:ckt-load-line {fig=e2-01-load-line width=1 interactive=ckt-load-line}
Một bóng đèn định mức $\qty{6.0}{V}$ và $\qty{0.30}{A}$ mắc vào một nguồn $\qty{9.0}{V}$ qua $\qty{10}{Ω}$. Đường cong liền là một mô hình của bóng đèn; các đường thẳng là đường tải với nguồn $\qty{9.0}{V}$ và $\qty{7.5}{V}$. Các điểm làm việc là nơi chúng cắt nhau. Đường nét đứt qua gốc là một điện trở cố định $\qty{20}{Ω}$, điện trở của bóng đèn ở điểm định mức. Trên trang web, bạn có thể chỉnh nguồn và điện trở nối tiếp rồi xem điểm làm việc trượt trên đường cong của bóng đèn.
:::

::: example ex:ckt-lamp (Bóng đèn và đường tải)
*Bài toán.* Một bóng đèn nhỏ định mức $\qty{6.0}{V}$ và $\qty{0.30}{A}$. Điện trở của nó tăng khi dây tóc nóng lên. Hãy mô hình hoá dòng điện của nó bằng $I = \qty{0.30}{A} \times (V/\qty{6.0}{V})^{0{,}6}$, một hàm khớp hợp với một bóng đèn nhỏ. Nó được nối vào một nguồn $V_\mathrm{s} = \qty{9.0}{V}$ qua $R = \qty{10}{Ω}$. (a) Tìm điểm làm việc. (b) Tìm công suất trên bóng đèn và trên điện trở. (c) Nguồn giảm xuống $\qty{7.5}{V}$. Tìm điểm làm việc mới, và so sánh với một mô hình coi bóng đèn là một điện trở cố định $\qty{20}{Ω}$.

*Lời giải.* (a) Đường tải @eq:ckt-load-line bắt đầu ở $\qty{9.0}{V}$ và cắt trục dòng điện ở $V_\mathrm{s}/R = \qty{0.90}{A}$ (@fig:ckt-load-line). Hãy thử điểm định mức của bóng đèn: ở $\qty{0.30}{A}$, đường tải cho $V_\mathrm{s} - (\qty{0.30}{A})R = \qty{6.0}{V}$, đúng bằng hiệu điện thế định mức. Vậy đường cong của bóng đèn cắt đường tải ở đó, và điểm làm việc là $\qty{6.0}{V}$ và $\qty{0.30}{A}$.

(b) Bóng đèn nhận $\qty{6.0}{V} \times \qty{0.30}{A} = \qty{1.8}{W}$, và điện trở nhận $(\qty{0.30}{A})^2 R = \qty{0.90}{W}$. Nguồn cấp $\qty{2.7}{W}$.

(c) Đường tải mới song song với đường cũ và bắt đầu ở $\qty{7.5}{V}$. Nó cắt đường cong của bóng đèn ở khoảng $\qty{4.86}{V}$ và $\qty{0.264}{A}$, nơi bóng đèn có $\qty{18.4}{Ω}$. Một điện trở cố định $\qty{20}{Ω}$ sẽ cho dòng điện $\qty{7.5}{V}/\qty{30}{Ω} = \qty{0.25}{A}$ và hiệu điện thế $\qty{5.0}{V}$.

*Kiểm tra.* Dây tóc nguội hơn có điện trở nhỏ hơn, nên nó nhận dòng lớn hơn điện trở cố định, nhưng nhỏ hơn ở câu (a). Kết quả của (c) nằm giữa hai giá trị đó, đúng như phải thế.
:::

Điện trở cố định $\qty{20}{Ω}$ là mô hình đúng của bóng đèn chỉ ở một điểm làm việc. Đó là một khuôn mẫu sẽ trở lại trong mọi chương của tập sách: một linh kiện không tuân theo định luật Ohm vẫn có thể được coi là một điện trở đối với những thay đổi nhỏ quanh điểm làm việc của nó, với một điện trở phụ thuộc vào điểm đó. Chương 3 làm điều này cho điốt và Chương 4 cho tranzito.

::: check chk:ckt-parts
1. Một linh kiện có $V = \qty{3.0}{V}$ với mọi dòng điện từ $\qty{0}{A}$ đến $\qty{1}{A}$. Trong phạm vi đó, nó là mô hình nào? Điều gì xảy ra nếu bạn nối một dây dẫn vào hai đầu nó?
2. Một nguồn $\qty{1.0}{mA}$, được mô hình hoá như một nguồn dòng lí tưởng, cấp cho một điện trở $\qty{4.7}{kΩ}$. Hiệu điện thế giữa hai đầu điện trở là bao nhiêu? Với một nguồn dòng thật, rủi ro nào lớn hơn: đoản mạch hay hở mạch?
3. Một cục pin chỉ $\qty{1.58}{V}$ khi hở mạch và $\qty{1.40}{V}$ với một tải $\qty{2.0}{Ω}$. Tìm điện trở trong của nó.
4. Một nguồn $\qty{5.0}{V}$ mắc nối tiếp với $\qty{50}{Ω}$ cấp cho một tải. Đường tải của nó cắt hai trục ở đâu? Một tải nhận $\qty{40}{mA}$ ở điểm làm việc. Hiệu điện thế giữa hai đầu tải là bao nhiêu?
:::
