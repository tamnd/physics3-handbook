---
title: Đồng hồ vạn năng và giới hạn của nó
source: content/E2-electronics/01-circuits-as-models/05-ckt-multimeter.md
source_hash: "f74b321f"
translator: agent
reviewed_by: ""
---

Mọi con số trong các bài thực hành của tập này đều đến từ một chiếc đồng hồ đo, và đồng hồ cũng là một phần của mạch như mọi phần tử khác. Nó có mô hình riêng: một điện trở giữa hai que đo, một thang đo chỉ đúng đến một số phần trăm nào đó, và một quy tắc cho biết nó xử lí thế nào một hiệu điện thế thay đổi theo thời gian. Mục này xây dựng mô hình ấy cho một chiếc đồng hồ vạn năng cầm tay thông dụng, dựa trên bảng thông số của nó [@fluke2020]. Có mô hình này, bạn biết một số chỉ đáng tin đến đâu, và nhiều khi còn hiệu chỉnh được nó.

## Vôn kế là một điện trở lớn

Ở thang đo điện áp một chiều, đồng hồ vạn năng số là một chuỗi điện trở tổng cộng $\qty{10}{MΩ}$ giữa hai que đo. Một bộ chuyển đổi bên trong đọc hiệu điện thế trên một đầu của chuỗi và bản thân nó hầu như không lấy dòng (@fig:ckt-meters). Vì thế mô hình của đồng hồ là một điện trở $\qty{10}{MΩ}$, kèm một đồng hồ lí tưởng đọc hiệu điện thế giữa hai đầu điện trở đó. Điện trở ấy là **điện trở vào** $R_\mathrm{in}$ của đồng hồ, tức điện trở mà một nguồn nhìn thấy khi nó cấp điện cho đầu vào. Bảng thông số của Fluke 115, một đồng hồ thông dụng loại này, cho điện trở vào lớn hơn $\qty{10}{MΩ}$ ở thang điện áp một chiều và lớn hơn $\qty{5}{MΩ}$ ở thang điện áp xoay chiều [@fluke2020].

::: figure fig:ckt-meters {fig=e2-01-meters width=1}
Các mô hình của một đồng hồ vạn năng, là khung nét đứt. (a) Ở thang điện áp một chiều, nó là một điện trở $R_\mathrm{in} = \qty{10}{MΩ}$ giữa hai que đo, kèm một đồng hồ lí tưởng (vòng tròn) đọc hiệu điện thế trên điện trở đó. (b) Ở thang dòng điện, nó là một điện trở nhỏ $R_\mathrm{in}$, gồm điện trở sun và cầu chì, mắc nối tiếp với mạch. Đồng hồ đọc hiệu điện thế trên điện trở sun, và dòng điện bằng hiệu điện thế ấy chia cho điện trở sun. Mỗi mô hình là một tải đặt lên mạch mà nó đo.
:::

Một nguồn có mạch tương đương Thévenin $V_\mathrm{Th}$ và $R_\mathrm{Th}$ cấp điện cho đồng hồ như cho một tải, nên đồng hồ chỉ
$$ V_\mathrm{m} = V_\mathrm{Th}\,\frac{R_\mathrm{in}}{R_\mathrm{Th} + R_\mathrm{in}} . $$ {#eq:ckt-meter-reading}
Số chỉ thấp hơn điện áp hở mạch một phần bằng $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in})$. Sự thay đổi của đại lượng do chính việc đo nó gây ra gọi là **sai số do tải**. Đó không phải lỗi của đồng hồ. Một đồng hồ $\qty{10}{MΩ}$ hoàn hảo cũng mắc sai số này, vì nó đọc hiệu điện thế có mặt sau khi nó đã được nối vào.

## Sai số do tải và cách hiệu chỉnh

Sai số do tải chỉ phụ thuộc vào một tỉ số, $R_\mathrm{Th}/R_\mathrm{in}$. Với một cục pin, $R_\mathrm{Th}$ chỉ vài ôm, sai số cỡ vài phần mười triệu, nhỏ hơn rất xa mọi thứ đồng hồ có thể hiển thị. Với mạch chia điện áp cỡ megaôm ở @ex:ckt-meter-divider, sai số là 5 % (@fig:ckt-meter-loading). Cách khắc phục là biết $R_\mathrm{Th}$. Khi đó có thể đảo ngược @eq:ckt-meter-reading:
$$ V_\mathrm{Th} = V_\mathrm{m}\left(1 + \frac{R_\mathrm{Th}}{R_\mathrm{in}}\right) . $$ {#eq:ckt-meter-correction}

::: figure fig:ckt-meter-loading {fig=e2-01-meter-loading interactive=ckt-meter-loading width=1}
Số chỉ của một đồng hồ có $R_\mathrm{in} = \qty{10}{MΩ}$ trên một mạch chia điện áp gồm hai điện trở bằng nhau $R$ mắc trên $\qty{10.0}{V}$, vẽ theo $R$ trên thang lôgarit. Hiệu điện thế thật là $\qty{5.00}{V}$ với mọi $R$ (nét đứt). Đến khoảng $\qty{100}{kΩ}$, số chỉ lệch khỏi giá trị đó chưa đến 0,5 %; ở $R = \qty{1}{MΩ}$ nó là $\qty{4.76}{V}$, và ở $R = \qty{100}{MΩ}$ nó chỉ còn một phần sáu hiệu điện thế thật. Đường chấm đánh dấu $R = R_\mathrm{in}$, nơi số chỉ bằng một phần ba của $\qty{10.0}{V}$. Trên trang web, bạn có thể chỉnh điện trở của hai nửa và điện trở vào, rồi xem số chỉ và sai số của nó.
:::

::: example ex:ckt-meter-correct (Hiệu chỉnh số chỉ vì đồng hồ là một tải)
*Bài toán.* Đồng hồ ở @ex:ckt-meter-divider chỉ $\qty{4.76}{V}$ trên điện trở dưới của một mạch chia điện áp gồm $\qty{1.0}{MΩ}$ và $\qty{1.0}{MΩ}$ mắc trên $\qty{10.0}{V}$. Điện trở vào của nó là $\qty{10}{MΩ}$. Khi bỏ đồng hồ ra, hiệu điện thế trên điện trở đó là bao nhiêu?

*Lời giải.* Nhìn từ đồng hồ, mạch chia điện áp có $R_\mathrm{Th} = \qty{0.50}{MΩ}$ (@ex:ckt-meter-divider). Theo @eq:ckt-meter-correction, $V_\mathrm{Th} = \qty{4.76}{V} \times (1 + 0{,}50/10) = \qty{4.76}{V} \times 1{,}05 = \qty{5.00}{V}$.

*Kiểm tra.* Mạch chia điện áp gồm hai điện trở bằng nhau cho một nửa của $\qty{10.0}{V}$ khi không có tải, tức $\qty{5.00}{V}$. Phép hiệu chỉnh chỉ tốt bằng hai điện trở có trong nó, và dòng "lớn hơn $\qty{10}{MΩ}$" trên bảng thông số vẫn để ngỏ một sai số. Nếu điện trở vào thực ra là $\qty{11}{MΩ}$ thì phép hiệu chỉnh đúng cho số chỉ $\qty{4.76}{V}$ là $\qty{4.76}{V} \times (1 + 0{,}50/11) = \qty{4.98}{V}$, chứ không phải $\qty{5.00}{V}$. Khi sai số do tải lớn, hãy đo $R_\mathrm{in}$ của chính đồng hồ mình, hoặc dùng một đồng hồ có điện trở vào lớn hơn.
:::

Khi chưa biết $R_\mathrm{Th}$, một số chỉ thứ hai sẽ tìm ra nó. Mắc một điện trở đã biết nối tiếp với đồng hồ rồi đọc lại. Hai số chỉ là hai điểm cùng loại với hai tải ở @ex:ckt-two-readings, và chúng xác định cả $V_\mathrm{Th}$ lẫn $R_\mathrm{Th}$; @exr:ckt-meter-series làm trọn một ví dụ như thế.

## Ampe kế là một điện trở nhỏ

Để đo dòng điện, đồng hồ được mắc vào mạch, nối tiếp, và dòng điện chạy qua nó. Bên trong, dòng điện đi qua một điện trở nhỏ là điện trở sun, và một cầu chì, còn đồng hồ đọc hiệu điện thế trên điện trở sun (@fig:ckt-meters). Mô hình là một điện trở nhỏ $R_\mathrm{in}$ mắc nối tiếp với mạch. Hiệu điện thế trên nó, $IR_\mathrm{in}$, là **sụt áp trên đồng hồ**: phần hiệu điện thế mà đồng hồ lấy đi của mạch để đo nó. Bảng thông số của Fluke 115 cho sụt áp điển hình $\qty{37}{mV}$ cho mỗi ampe ở đầu vào $\qty{10}{A}$ [@fluke2020]. Những đồng hồ đơn giản hơn thường có thang $\qty{20}{mA}$ với điện trở sun $\qty{10}{Ω}$, để dòng đầy thang cho $\qty{200}{mV}$; tức là sụt áp $\qty{10}{mV}$ cho mỗi miliampe.

::: example ex:ckt-ammeter-burden (Sụt áp trên ampe kế trong một mạch nhỏ)
*Bài toán.* Một nguồn $\qty{1.5}{V}$ không có điện trở trong cấp điện cho một điện trở $\qty{100}{Ω}$. Một ampe kế ở thang $\qty{20}{mA}$, có $R_\mathrm{in} = \qty{10}{Ω}$, được mắc nối tiếp để đo dòng điện. Nó chỉ bao nhiêu, và sụt áp trên nó là bao nhiêu?

*Lời giải.* Khi chưa có đồng hồ, dòng điện là $\qty{1.5}{V}/\qty{100}{Ω} = \qty{15.0}{mA}$. Khi có đồng hồ, mạch vòng có $\qty{110}{Ω}$, và đồng hồ chỉ $\qty{1.5}{V}/\qty{110}{Ω} = \qty{13.6}{mA}$, thấp hơn 9 %. Sụt áp trên nó là $\qty{13.6}{mA} \times \qty{10}{Ω} = \qty{0.14}{V}$.

*Kiểm tra.* Nhìn từ chỗ hở nơi đồng hồ được mắc vào, phần còn lại của mạch là một nguồn Thévenin có $R_\mathrm{Th} = \qty{100}{Ω}$. Đồng hồ là một tải $\qty{10}{Ω}$ đặt lên nguồn đó, và dòng điện giảm theo hệ số $R_\mathrm{Th}/(R_\mathrm{Th} + R_\mathrm{in}) = 100/110$. Phép hiệu chỉnh $I = I_\mathrm{m}(1 + R_\mathrm{in}/R_\mathrm{Th}) = \qty{13.6}{mA} \times 1{,}1 = \qty{15.0}{mA}$ trả lại dòng điện khi không có đồng hồ.
:::

Như vậy hai loại đồng hồ đòi hỏi những điều ngược nhau. Vôn kế đo tốt khi $R_\mathrm{in}$ lớn so với $R_\mathrm{Th}$ mà nó nhìn thấy, còn ampe kế đo tốt khi $R_\mathrm{in}$ nhỏ so với điện trở ấy. Sụt áp $\qty{0.14}{V}$ hầu như không đáng kể trong một mạch $\qty{9}{V}$, nhưng nó bằng một phần mười của một mạch $\qty{1.5}{V}$. Còn trong mạch của một điốt hay một tranzito, nơi một phần mười vôn làm dòng điện thay đổi khoảng năm mươi lần, nó có thể làm thay đổi tất cả. Thường thì cách tốt hơn để tìm một dòng điện là đọc hiệu điện thế trên một điện trở vốn đã có trong mạch, rồi chia cho điện trở đã đo của nó. Khi đó vôn kế gần như không làm thay đổi mạch.

## Điện trở nhỏ: đo bằng bốn dây

Ở thang đo điện trở, đồng hồ cho một dòng nhỏ đã biết chạy qua linh kiện, dưới $\qty{350}{\mu A}$ với Fluke 115, và đọc hiệu điện thế giữa hai que đo của chính nó [@fluke2020]. Hai que đo và dây của chúng nằm trên đường đi đó, và bản thân chúng có vài phần mười ôm. Bước nhỏ nhất của đồng hồ là $\qty{0.1}{Ω}$ ở thang thấp nhất. Vì thế một đoạn dây đồng ngắn, như đoạn dài $\qty{1.0}{m}$, tiết diện $\qty{0.25}{mm^2}$ ở @exr:ckt-wire-model với $\qty{0.067}{Ω}$, bị lẫn vào điện trở của dây đo.

Cách chữa là dùng những dây riêng cho dòng điện và cho hiệu điện thế (@fig:ckt-four-wire). Hai dây dẫn một dòng lớn hơn qua linh kiện. Hai dây khác nối vôn kế vào chính hai đầu của linh kiện, phía trong hai điểm mà dòng điện đi vào và đi ra. Vôn kế hầu như không lấy dòng, nên trên dây của nó hầu như không có hiệu điện thế, và nó đọc đúng hiệu điện thế của linh kiện giữa hai điểm đó, không lẫn gì khác. Đây là phương pháp bốn dây, còn gọi là phương pháp Kelvin.

::: figure fig:ckt-four-wire {fig=e2-01-four-wire width=1}
Phương pháp bốn dây đo một điện trở nhỏ $R_x$. Một cục pin cho dòng điện chạy qua một điện trở $\qty{47}{Ω}$ và linh kiện. Một vôn kế mắc trên điện trở $\qty{47}{Ω}$ cho biết dòng điện. Một vôn kế thứ hai, nối bằng dây riêng vào hai điểm phía trong của linh kiện, chỉ đọc hiệu điện thế trên linh kiện. Điện trở của các dây dẫn dòng và của các chỗ tiếp xúc nằm ngoài hai điểm mà nó đọc.
:::

::: example ex:ckt-four-wire (Điện trở của một mét dây đo bằng bốn dây)
*Bài toán.* Đoạn dây ở @exr:ckt-wire-model được mắc nối tiếp với một điện trở $\qty{47}{Ω}$ vào cục pin 9 V ở phần mở đầu. Hiệu điện thế trên điện trở chỉ $\qty{8.66}{V}$, còn hiệu điện thế giữa hai điểm trên dây cách nhau $\qty{1.000}{m}$ chỉ $\qty{12.4}{mV}$ ở thang $\qty{600.0}{mV}$. Tìm điện trở của đoạn dây, và độ bất định mà độ chính xác của đồng hồ, $\pm(0{,}5\,\% + 2 \text{ đơn vị đếm})$, gây ra cho số chỉ thứ hai.

*Lời giải.* Dòng điện là $\qty{8.66}{V}/\qty{47}{Ω} = \qty{0.184}{A}$, nên $R_x = \qty{12.4}{mV}/\qty{0.184}{A} = \qty{0.067}{Ω}$. Ở thang $\qty{600.0}{mV}$, một đơn vị đếm là $\qty{0.1}{mV}$, nên số chỉ chính xác đến $\pm(0{,}005 \times \qty{12.4}{mV} + \qty{0.2}{mV}) = \pm\qty{0.26}{mV}$, tức 2 %.

*Kiểm tra.* Điện trở suất của đồng cho $\qty{1.68e-8}{Ω m} \times \qty{1.0}{m}/\qty{0.25e-6}{m^2} = \qty{0.067}{Ω}$. Điện trở $\qty{47}{Ω}$ ở đây tiêu thụ $\qty{1.6}{W}$, nên phải dùng loại $\qty{2}{W}$ và chỉ nối trong tối đa mười giây, như trong bài thực hành ở @sec:ckt-battery-lab.
:::

## Phần trăm cộng đơn vị đếm

Bảng thông số cho độ chính xác của mỗi thang đo gồm hai phần: một phần trăm của số chỉ, và một số đơn vị đếm, tức các bước của chữ số cuối. Fluke 115 có 6000 đơn vị đếm, nên các thang của nó là $\qty{600.0}{mV}$, $\qty{6.000}{V}$, $\qty{60.00}{V}$ và $\qty{600.0}{V}$. Ở điện áp một chiều, nó cho $\pm(0{,}5\,\% + 2)$ trên mọi thang [@fluke2020]. Khi đó số chỉ $\qty{4.762}{V}$ ở thang $\qty{6.000}{V}$ chính xác đến $\pm(0{,}024 + 0{,}002)\ \mathrm{V} = \pm\qty{0.026}{V}$. Số chỉ $\qty{100.0}{mV}$ ở thang $\qty{600.0}{mV}$ chính xác đến $\pm(0{,}5 + 0{,}2)\ \mathrm{mV} = \pm\qty{0.7}{mV}$.

Từ đó rút ra hai bài học. Phần đơn vị đếm quan trọng nhất khi số chỉ nhỏ mà thang lớn, nên hãy dùng thang thấp nhất còn chứa được số chỉ. Số chỉ $\qty{0.300}{V}$ ở thang $\qty{600.0}{V}$ hiện thành $\qty{0.3}{V}$, với sai số hai đơn vị đếm là $\pm\qty{0.2}{V}$. Còn phần phần trăm chủ yếu là sai số của thang, cùng một hệ số cho mọi số chỉ trên thang đó. Nó triệt tiêu trong tỉ số của hai số chỉ trên cùng một thang, chẳng hạn độ sụt áp của cục pin khi có tải chia cho điện áp hở mạch của nó. Bài thực hành ở @sec:ckt-battery-lab dùng đúng điều này.

Độ chính xác trên bảng thông số nói về hiệu điện thế ở hai que đo. Nó không tính đến sai số do tải. Ở @ex:ckt-meter-correct, đồng hồ lệch không quá $\pm\qty{0.026}{V}$ so với $\qty{4.76}{V}$ ở hai que đo của nó, trong khi hiệu điện thế lúc không có đồng hồ cao hơn $\qty{0.24}{V}$. Một đồng hồ có thể chính xác mà số chỉ vẫn sai so với câu hỏi bạn đặt ra.

## Giá trị trung bình hay giá trị hiệu dụng

Ở thang điện áp một chiều, đồng hồ đọc giá trị trung bình của hiệu điện thế trong một khoảng thời gian ngắn hơn một giây. Nó hiện bốn số chỉ mỗi giây, và làm giảm một gợn sóng $\qty{50}{Hz}$ hay $\qty{60}{Hz}$ hơn 60 đêxiben, tức hơn một nghìn lần về hiệu điện thế [@fluke2020]. Ở thang điện áp xoay chiều, một đồng hồ đo giá trị hiệu dụng thực đọc giá trị hiệu dụng của E1, Chương 11, nhưng chỉ của phần hiệu điện thế biến thiên: đầu vào được nối qua một tụ điện chặn giá trị trung bình. Fluke 115 được bảo đảm cho phép đo này từ $\qty{45}{Hz}$ đến $\qty{500}{Hz}$ [@fluke2020]. Một đồng hồ rẻ hơn thường không đo giá trị hiệu dụng thực: nó đo giá trị trung bình của độ lớn phần biến thiên rồi nhân với $1{,}11$, tỉ số giữa giá trị hiệu dụng và giá trị trung bình ấy đối với sóng hình sin. Đồng hồ như thế đọc đúng sóng hình sin và đọc sai mọi dạng sóng khác, như sóng vuông ở @fig:ckt-mean-rms cho thấy.

::: figure fig:ckt-mean-rms {fig=e2-01-mean-rms width=1}
Một sóng vuông từ $\qty{0}{V}$ đến $\qty{5.0}{V}$, ở mức cao trong một nửa thời gian. Ở thang điện áp một chiều, đồng hồ đọc giá trị trung bình của nó, $\qty{2.5}{V}$ (nét đứt). Phần biến thiên của nó đi từ $-\qty{2.5}{V}$ đến $+\qty{2.5}{V}$, nên một đồng hồ đo giá trị hiệu dụng thực ở thang xoay chiều chỉ $\qty{2.5}{V}$; một đồng hồ chỉ đúng với sóng hình sin thì chỉ $\qty{2.78}{V}$. Giá trị hiệu dụng của toàn bộ sóng, $\qty{3.54}{V}$ (đường chấm), mới quyết định công suất trên một điện trở, và không thang đo nào của đồng hồ cho thấy nó.
:::

Lấy một sóng vuông từ $\qty{0}{V}$ đến $\qty{5.0}{V}$, ở mức cao trong một nửa thời gian, như sóng mà một chân của vi điều khiển tạo ra (@fig:ckt-mean-rms). Ở thang điện áp một chiều, đồng hồ chỉ $\qty{2.5}{V}$. Phần biến thiên là $\pm\qty{2.5}{V}$, nên một đồng hồ đo giá trị hiệu dụng thực ở thang xoay chiều cũng chỉ $\qty{2.5}{V}$, còn đồng hồ chỉ đúng với sóng hình sin thì chỉ $1{,}11 \times \qty{2.5}{V} = \qty{2.78}{V}$. Công suất mà sóng cấp cho một điện trở do giá trị hiệu dụng của toàn bộ sóng quyết định, $\qty{5.0}{V}/\sqrt{2} = \qty{3.54}{V}$. Giá trị đó bằng $\sqrt{2{,}5^2 + 2{,}5^2}$ vôn: bình phương của giá trị trung bình và bình phương của giá trị hiệu dụng phần biến thiên cộng lại với nhau. Vì vậy, với một sóng không phải hình sin, hãy đọc cả hai thang, và biết rõ đồng hồ của mình thuộc loại nào.

::: check chk:ckt-multimeter
1. Một đồng hồ $\qty{10}{MΩ}$ đo một nguồn có $R_\mathrm{Th} = \qty{100}{kΩ}$. Số chỉ thấp hơn bao nhiêu phần trăm?
2. Một số chỉ $\qty{1.234}{V}$ ở thang $\qty{6.000}{V}$ của một đồng hồ có độ chính xác $\pm(0{,}5\,\% + 2)$. Hãy cho khoảng các giá trị có thể của hiệu điện thế thật.
3. Một ampe kế có $R_\mathrm{in} = \qty{1.0}{Ω}$ được mắc vào một mạch vòng gồm $\qty{9.0}{V}$ và $\qty{10}{Ω}$. Tìm số chỉ và sụt áp trên đồng hồ.
4. Một sóng có giá trị $\qty{3.0}{V}$ trong một nửa thời gian và $\qty{1.0}{V}$ trong nửa còn lại. Đồng hồ chỉ bao nhiêu ở thang điện áp một chiều, và một đồng hồ đo giá trị hiệu dụng thực chỉ bao nhiêu ở thang xoay chiều?
:::
