---
title: Định luật 3 Newton
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/02-trd-third-law.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hai lực của một tương tác lớn bao nhiêu? Hãy móc hai lực kế vào nhau và kéo chúng ra xa nhau, mỗi tay cầm một cái, @fig:trd-scales (a). Mỗi lực kế chỉ lực kéo lên cái móc của chính nó. Vậy lực kế 1 chỉ lực kéo của lực kế 2 lên lực kế 1, và lực kế 2 chỉ lực kéo của lực kế 1 lên lực kế 2. Cả hai lực kế chỉ cùng một số chỉ. Hãy kéo mạnh hơn, hoặc móc một lực kế vào tường: hai số chỉ thay đổi cùng nhau, và chúng vẫn bằng nhau. Bạn có thể tự đo điều này trong @lab:trd-two-scales.

::: figure fig:trd-scales {fig=s14-08-scales width=1}
Hai lực kế móc vào nhau. (a) Hai bàn tay kéo hai đầu tự do ra xa nhau. (b) Một bức tường giữ một đầu và một bàn tay kéo đầu kia. (c) Bàn tay kéo mạnh hơn. Trong mỗi hàng, hai kim chỉ ở cùng một vạch chia. Không có giá trị nào được cho: @sec:trd-scales-lab đo chúng.
:::

## Định luật 3 Newton

Những phép đo như thế này, với các lực kế, các bàn đo lực và các xe đẩy va chạm nhau, đều cho cùng một kết quả. Đó là định luật chuyển động thứ ba.

::: law law:trd-third-law (Định luật 3 Newton) {evidence=lab:trd-two-scales lean="none: an empirical law; the evidence is the two scales of the lab, force plates, colliding carts and every pair of forces that has been measured"}
Khi vật A tác dụng một lực lên vật B, vật B tác dụng một lực lên vật A. Hai lực có cùng độ lớn và ngược chiều nhau. Chúng có cùng loại, và chúng tác dụng lên hai vật khác nhau.
:::

**Định luật 3 Newton** nói rằng các lực chỉ xuất hiện thành từng cặp lực tương tác. Với các tên của @sec:trd-interactions, nó là một phương trình:

$$ \mathbf{F}_\text{AB} = -\mathbf{F}_\text{BA} $$ {#eq:trd-third-law}

Dấu trừ cho chiều ngược lại. Độ lớn của hai lực bằng nhau, $F_\text{AB} = F_\text{BA}$. Trên một đường thẳng, với một trục, hai lực có cùng độ lớn và ngược dấu.

Hãy để ý những gì định luật không cần. Nó đúng tại mọi thời điểm, trong khi các lực tăng lên hoặc giảm đi, như khi hai người trượt băng đẩy nhau ra. Nó đúng cho các vật đứng yên và cho các vật chuyển động, nhanh hay chậm, nhẹ hay nặng. Nó đúng cho các lực đẩy tiếp xúc và cho các lực hút từ xa, chẳng hạn lực hút hấp dẫn. Bạn không bao giờ cần biết vật nào đã "bắt đầu" tương tác.

Đây là hai ví dụ của Newton [@newton1999, p. 417]. Nếu bạn lấy ngón tay ấn vào một hòn đá, hòn đá ấn vào ngón tay bạn. Nếu một con ngựa kéo một hòn đá bằng một sợi dây thừng, sợi dây kéo con ngựa ngược về phía hòn đá, mạnh bằng lực nó kéo hòn đá về phía trước.

## Xe tải và con ruồi

Bây giờ hãy trả lời phần Dự đoán, @fig:trd-predict. Lực đẩy của xe tải lên con ruồi và lực đẩy của con ruồi lên xe tải là một cặp lực tương tác. Theo định luật 3, chúng có cùng độ lớn, tại mọi thời điểm của cú va chạm. Nhiều người chờ đợi rằng xe tải đẩy mạnh hơn vì nó lớn hơn và nhanh hơn. Định luật 3 nói rằng không phải vậy.

Vậy vì sao con ruồi bị hại, còn người lái xe không cảm thấy gì? Câu trả lời là định luật 2, $a = F_\text{net}/m$ (@law:snd-second-law). Cùng một lực tác dụng lên hai khối lượng khác nhau rất nhiều lần, @fig:trd-truck-fly. Hãy lấy một con ruồi \qty{20}{mg}, tức là \qty{2.0e-5}{kg}, và một xe tải \qty{1.0e4}{kg} chạy với \qty{25}{m/s}. Giả sử con ruồi đạt tới tốc độ của xe tải trong khoảng \qty{1.0}{ms}.

Khi đó gia tốc của con ruồi vào khoảng $\qty{25}{m/s} / \qty{0.0010}{s} = \qty{2.5e4}{m/s^2}$. Lực tác dụng lên nó là $\qty{2.0e-5}{kg} \times \qty{2.5e4}{m/s^2} = \qty{0.50}{N}$. Xe tải nhận cùng lực \qty{0.50}{N} đó, hướng về phía sau. Gia tốc của nó là $\qty{0.50}{N} / \qty{1.0e4}{kg} = \qty{5.0e-5}{m/s^2}$. Trong \qty{1.0}{ms}, xe tải chỉ mất \qty{5.0e-8}{m/s} tốc độ.

::: figure fig:trd-truck-fly {fig=s14-08-truck-fly width=1}
Xe tải và con ruồi của phần Dự đoán, trong cú va chạm. Con ruồi được vẽ hơi ở phía trước kính chắn gió để mỗi mũi tên nằm trên vật của nó. Hai lực đẩy có cùng độ lớn. Không theo tỉ lệ.
:::

Các lực bằng nhau, nhưng các gia tốc thì không. Tỉ số của các gia tốc bằng nghịch đảo của tỉ số các khối lượng, $5 \times 10^{8}$. Điều này cũng đúng với hai người trượt băng của @fig:trd-skaters. Hai lực đẩy tác dụng lên họ bằng nhau, nên người trượt băng nhẹ hơn có gia tốc lớn hơn và trượt ra xa nhanh hơn.

::: example ex:trd-apple (Trái Đất rơi về phía quả táo)
Một quả táo \qty{0.20}{kg} rơi từ một cành cây cao \qty{1.5}{m} so với mặt đất. Lực hút của Trái Đất lên quả táo là \qty{1.96}{N} (Chương 9 cho thấy cách tìm nó). Khối lượng của Trái Đất là \qty{5.97e24}{kg}. Tìm gia tốc của Trái Đất trong khi quả táo rơi. Trái Đất chuyển động về phía quả táo được bao xa?

*Lực tác dụng lên Trái Đất.* Lực hút của Trái Đất lên quả táo và lực hút của quả táo lên Trái Đất là một cặp lực tương tác. Theo @eq:trd-third-law, quả táo hút Trái Đất với \qty{1.96}{N}, hướng lên về phía quả táo, @fig:trd-apple-earth (a).

*Gia tốc.* Theo định luật 2, gia tốc của Trái Đất là
$$ a_\text{E} = \frac{F}{m_\text{E}} = \frac{\qty{1.96}{N}}{\qty{5.97e24}{kg}} = \qty{3.3e-25}{m/s^2}. $$
Kết quả chỉ có hai chữ số, như khối lượng của quả táo. Các vật khác cũng kéo Trái Đất, nhưng ở đây ta chỉ xét lực hút của quả táo.

*Quãng đường.* Quả táo và Trái Đất bắt đầu từ trạng thái đứng yên và chuyển động trong cùng một khoảng thời gian. Vì vậy các quãng đường mà chúng đi được tỉ lệ với các gia tốc của chúng, tức là tỉ lệ nghịch với các khối lượng của chúng. Trái Đất chuyển động được
$$ d_\text{E} = \qty{1.5}{m} \times \frac{\qty{0.20}{kg}}{\qty{5.97e24}{kg}} = \qty{5.0e-26}{m}. $$
Quãng đường này nhỏ hơn rất nhiều so với một proton, có bề ngang khoảng \qty{2e-15}{m}. Không dụng cụ nào có thể thấy nó, @fig:trd-apple-earth (b).

Kiểm tra: gia tốc của quả táo là $\qty{1.96}{N} / \qty{0.20}{kg} = \qty{9.8}{m/s^2}$. Tỉ số của hai gia tốc, $9{,}8 / (3{,}3 \times 10^{-25})$, vào khoảng $3 \times 10^{25}$, bằng tỉ số của các khối lượng.
:::

::: figure fig:trd-apple-earth {fig=s14-08-apple-earth width=1}
Quả táo và Trái Đất của @ex:trd-apple; Trái Đất không được vẽ theo tỉ lệ. (a) Hai lực hút hấp dẫn có cùng độ lớn. (b) Chỉ quả táo có một gia tốc vẽ được.
:::

## Vì sao hai lực không triệt tiêu nhau

Nếu hai lực của một cặp bằng nhau và ngược chiều, vì sao có vật nào chuyển động được? Vì hai lực tác dụng lên hai vật khác nhau. Các lực chỉ triệt tiêu nhau khi chúng tác dụng lên cùng một vật: hợp lực (@sec:inr-force) cộng các lực tác dụng lên một vật. Hai lực của một cặp không bao giờ có mặt trong cùng một tổng.

Một người đẩy một cái thùng trên sàn nhà, bắt đầu từ trạng thái đứng yên, @fig:trd-push-box. Hai tay cô đẩy cái thùng với \qty{60}{N}, và cái thùng đẩy ngược lại hai tay cô với \qty{60}{N}. Hai lực này, $\mathbf{F}_\text{HB}$ và $\mathbf{F}_\text{BH}$, là một cặp (H chỉ hai tay, B chỉ cái thùng). Để tìm chuyển động của cái thùng, chỉ cộng các lực tác dụng lên cái thùng. Lực ma sát của sàn nhà lên cái thùng là \qty{50}{N} hướng về phía sau (Chương 10). Hợp lực tác dụng lên cái thùng là \qty{10}{N} hướng về phía trước, và cái thùng \qty{20}{kg} có gia tốc $\qty{10}{N} / \qty{20}{kg} = \qty{0.50}{m/s^2}$.

Người \qty{60}{kg} chuyển động cùng cái thùng, với \qty{0.50}{m/s^2}. Vậy hợp lực tác dụng lên cô là $\qty{60}{kg} \times \qty{0.50}{m/s^2} = \qty{30}{N}$ hướng về phía trước. Cái thùng đẩy cô về phía sau với \qty{60}{N}, nên phải có một lực \qty{90}{N} hướng về phía trước tác dụng lên cô. Đó là lực đẩy của sàn nhà lên bàn chân cô. @sec:trd-walking cho thấy lực này từ đâu tới.

::: figure fig:trd-push-box {fig=s14-08-push-box width=1}
Một người đẩy một cái thùng, bắt đầu từ trạng thái đứng yên. (a) Hai lực của cặp lực ở hai bàn tay, mỗi lực trên vật của nó. (b) Các lực tác dụng lên cái thùng. (c) Các lực tác dụng lên người. Các lực ở (b) và (c) được vẽ theo cùng một tỉ lệ. Cặp lực của (a) xuất hiện một lần ở (b) và một lần ở (c), không bao giờ hai lần trong cùng một hình.
:::

Như vậy định luật 3 cho bạn biết độ lớn và hướng của một lực tác dụng lên một vật thứ hai. Định luật 2 cho bạn biết mỗi vật chuyển động thế nào. Để dùng định luật 2, trước hết bạn phải chọn một vật và chỉ liệt kê các lực tác dụng lên nó. @sec:trd-fbd biến việc này thành một hình vẽ.

::: check chk:trd-third-law
1. Hãy phát biểu định luật 3 Newton bằng lời. Sau đó hãy viết nó thành một phương trình cho một lực của vật P lên vật Q.
2. Một ô tô nhỏ đâm trực diện vào một xe tải nặng. Hãy so sánh lực của xe tải lên ô tô với lực của ô tô lên xe tải. Sau đó hãy so sánh gia tốc của hai xe.
3. Một quả bóng \qty{0.50}{kg} bị đá với một lực \qty{200}{N}. Quả bóng tác dụng lực nào lên bàn chân, và theo hướng nào?
4. Một học sinh nói: "Một con ngựa kéo một chiếc xe, và chiếc xe kéo con ngựa ngược lại với cùng một lực. Vậy hai lực triệt tiêu nhau và chiếc xe không thể chuyển động." Điều này sai ở chỗ nào?
5. Một quả bóng \qty{2.0}{kg} rơi tự do, và lực hút của Trái Đất lên nó là \qty{19.6}{N}. Tìm gia tốc của Trái Đất do quả bóng gây ra. Dùng \qty{5.97e24}{kg} cho khối lượng của Trái Đất.
:::
