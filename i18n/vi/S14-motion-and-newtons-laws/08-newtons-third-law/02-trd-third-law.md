---
title: Định luật 3 Newton
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/02-trd-third-law.md
source_hash: "c0ada96b"
translator: agent
reviewed_by: ""
---

Hai lực của một tương tác lớn bao nhiêu? Hãy móc hai lực kế vào nhau rồi kéo ra, mỗi tay cầm một cái, @fig:trd-scales (a). Mỗi lực kế chỉ lực kéo lên móc của chính nó. Vậy lực kế 1 chỉ lực kéo của lực kế 2 lên lực kế 1, và lực kế 2 chỉ lực kéo của lực kế 1 lên lực kế 2. Hai lực kế chỉ cùng một số. Kéo mạnh hơn, hoặc móc một lực kế vào tường: hai số chỉ cùng thay đổi và vẫn bằng nhau. Bạn có thể tự đo điều này trong @lab:trd-two-scales.

::: figure fig:trd-scales {fig=s14-08-scales width=1}
Hai lực kế móc vào nhau. (a) Hai bàn tay kéo hai đầu tự do ra xa nhau. (b) Bức tường giữ một đầu, bàn tay kéo đầu kia. (c) Bàn tay kéo mạnh hơn. Ở mỗi hàng, hai kim chỉ cùng một vạch chia. Hình không ghi giá trị: @sec:trd-scales-lab sẽ đo chúng.
:::

## Định luật 3 Newton

Mọi phép đo kiểu này, bằng lực kế, bàn đo lực hay xe đẩy va chạm nhau, đều cho cùng một kết quả. Đó là định luật chuyển động thứ ba.

::: law law:trd-third-law (Định luật 3 Newton) {evidence=lab:trd-two-scales lean="none: an empirical law; the evidence is the two scales of the lab, force plates, colliding carts and every pair of forces that has been measured"}
Khi vật A tác dụng một lực lên vật B, vật B tác dụng một lực lên vật A. Hai lực có cùng độ lớn và ngược chiều. Chúng cùng loại, và tác dụng lên hai vật khác nhau.
:::

**Định luật 3 Newton** nói rằng lực chỉ xuất hiện thành từng cặp lực tương tác. Dùng cách gọi tên ở @sec:trd-interactions, định luật chỉ là một phương trình:

$$ \mathbf{F}_\text{AB} = -\mathbf{F}_\text{BA} $$ {#eq:trd-third-law}

Dấu trừ cho biết hai lực ngược chiều. Hai lực có độ lớn bằng nhau, $F_\text{AB} = F_\text{BA}$. Trên một đường thẳng, với một trục, hai lực cùng độ lớn và trái dấu.

Hãy để ý những điều định luật không đòi hỏi. Định luật đúng ở mọi thời điểm, cả khi lực đang tăng hay giảm, như lúc hai người trượt băng đẩy nhau ra. Định luật đúng cho vật đứng yên lẫn vật chuyển động, nhanh hay chậm, nhẹ hay nặng. Định luật đúng cho lực đẩy tiếp xúc và cho lực hút từ xa, chẳng hạn lực hút hấp dẫn. Bạn không cần biết vật nào "khơi mào" tương tác.

Newton đưa ra hai ví dụ như sau [@newton1999, p. 417]. Lấy ngón tay ấn vào hòn đá, thì hòn đá cũng ấn vào ngón tay. Con ngựa kéo hòn đá bằng sợi dây thừng, thì sợi dây cũng kéo con ngựa ngược về phía hòn đá. Dây kéo ngựa lùi lại mạnh đúng bằng lực dây kéo hòn đá về phía trước.

## Xe tải và con ruồi

Giờ hãy trả lời phần Dự đoán, @fig:trd-predict. Lực đẩy của xe tải lên con ruồi và lực đẩy của con ruồi lên xe tải là một cặp lực tương tác. Theo định luật 3, hai lực có cùng độ lớn ở mọi thời điểm của cú va chạm. Nhiều người nghĩ xe tải đẩy mạnh hơn vì nó lớn hơn và nhanh hơn. Định luật 3 nói không phải vậy.

Thế thì vì sao con ruồi bị nát, còn người lái xe chẳng cảm thấy gì? Câu trả lời là định luật 2, $a = F_\text{net}/m$ (@law:snd-second-law). Cùng một lực tác dụng lên hai khối lượng chênh nhau rất nhiều lần, @fig:trd-truck-fly. Lấy con ruồi \qty{20}{mg}, tức \qty{2.0e-5}{kg}, và xe tải \qty{1.0e4}{kg} chạy với \qty{25}{m/s}. Giả sử con ruồi đạt tốc độ của xe tải trong khoảng \qty{1.0}{ms}.

Khi đó gia tốc của con ruồi vào khoảng $\qty{25}{m/s} / \qty{0.0010}{s} = \qty{2.5e4}{m/s^2}$. Lực tác dụng lên ruồi là $\qty{2.0e-5}{kg} \times \qty{2.5e4}{m/s^2} = \qty{0.50}{N}$. Xe tải cũng chịu đúng \qty{0.50}{N}, hướng về phía sau. Gia tốc của xe là $\qty{0.50}{N} / \qty{1.0e4}{kg} = \qty{5.0e-5}{m/s^2}$. Trong \qty{1.0}{ms}, xe tải chỉ mất \qty{5.0e-8}{m/s} tốc độ.

::: figure fig:trd-truck-fly {fig=s14-08-truck-fly width=1}
Xe tải và con ruồi của phần Dự đoán, trong lúc va chạm. Con ruồi vẽ hơi lệch ra trước kính chắn gió để mỗi mũi tên nằm trên vật của nó. Hai lực đẩy có cùng độ lớn. Không theo tỉ lệ.
:::

Hai lực bằng nhau, nhưng hai gia tốc thì không. Tỉ số hai gia tốc bằng nghịch đảo tỉ số hai khối lượng, $5 \times 10^{8}$. Hai người trượt băng ở @fig:trd-skaters cũng vậy. Hai lực đẩy lên họ bằng nhau, nên người nhẹ hơn có gia tốc lớn hơn và trượt ra xa nhanh hơn.

::: example ex:trd-apple (Trái Đất rơi về phía quả táo)
Quả táo \qty{0.20}{kg} rơi từ cành cây cao \qty{1.5}{m} so với mặt đất. Lực hút của Trái Đất lên quả táo là \qty{1.96}{N} (Chương 9 cho thấy cách tìm lực này). Khối lượng Trái Đất là \qty{5.97e24}{kg}. Tìm gia tốc của Trái Đất trong lúc quả táo rơi. Trái Đất dịch về phía quả táo được bao xa?

*Lực lên Trái Đất.* Lực hút của Trái Đất lên quả táo và lực hút của quả táo lên Trái Đất là một cặp lực tương tác. Theo @eq:trd-third-law, quả táo hút Trái Đất với \qty{1.96}{N}, hướng lên về phía quả táo, @fig:trd-apple-earth (a).

*Gia tốc.* Theo định luật 2, gia tốc của Trái Đất là
$$ a_\text{E} = \frac{F}{m_\text{E}} = \frac{\qty{1.96}{N}}{\qty{5.97e24}{kg}} = \qty{3.3e-25}{m/s^2}. $$
Kết quả chỉ giữ hai chữ số, như khối lượng quả táo. Các vật khác cũng kéo Trái Đất, nhưng ở đây ta chỉ xét lực hút của quả táo.

*Quãng đường.* Quả táo và Trái Đất cùng xuất phát từ trạng thái đứng yên và chuyển động trong cùng một khoảng thời gian. Vì thế quãng đường đi được tỉ lệ với gia tốc, tức là tỉ lệ nghịch với khối lượng. Trái Đất dịch được
$$ d_\text{E} = \qty{1.5}{m} \times \frac{\qty{0.20}{kg}}{\qty{5.97e24}{kg}} = \qty{5.0e-26}{m}. $$
Khoảng này nhỏ hơn rất nhiều so với proton, vốn có bề ngang khoảng \qty{2e-15}{m}. Không dụng cụ nào thấy được, @fig:trd-apple-earth (b).

Kiểm tra: gia tốc của quả táo là $\qty{1.96}{N} / \qty{0.20}{kg} = \qty{9.8}{m/s^2}$. Tỉ số hai gia tốc, $9{,}8 / (3{,}3 \times 10^{-25})$, vào khoảng $3 \times 10^{25}$, bằng tỉ số hai khối lượng.
:::

::: figure fig:trd-apple-earth {fig=s14-08-apple-earth width=1}
Quả táo và Trái Đất của @ex:trd-apple; Trái Đất không vẽ theo tỉ lệ. (a) Hai lực hút hấp dẫn có cùng độ lớn. (b) Chỉ gia tốc của quả táo là vẽ được.
:::

## Vì sao hai lực không triệt tiêu nhau

Nếu hai lực trong một cặp bằng nhau và ngược chiều, sao vật nào lại chuyển động được? Vì hai lực tác dụng lên hai vật khác nhau. Lực chỉ triệt tiêu nhau khi cùng tác dụng lên một vật: hợp lực (@sec:inr-force) là tổng các lực lên một vật. Hai lực trong một cặp không bao giờ nằm trong cùng một tổng.

Một người đẩy cái thùng trên sàn, bắt đầu từ trạng thái đứng yên, @fig:trd-push-box. Hai tay cô đẩy thùng với \qty{60}{N}, và thùng đẩy lại hai tay cô với \qty{60}{N}. Hai lực này, $\mathbf{F}_\text{HB}$ và $\mathbf{F}_\text{BH}$, là một cặp (H là hai tay, B là cái thùng). Muốn biết thùng chuyển động thế nào, chỉ cộng các lực tác dụng lên thùng. Lực ma sát của sàn lên thùng là \qty{50}{N} hướng về phía sau (Chương 10). Hợp lực lên thùng là \qty{10}{N} hướng về phía trước, nên thùng \qty{20}{kg} có gia tốc $\qty{10}{N} / \qty{20}{kg} = \qty{0.50}{m/s^2}$.

Người \qty{60}{kg} chuyển động cùng cái thùng, với \qty{0.50}{m/s^2}. Vậy hợp lực lên cô là $\qty{60}{kg} \times \qty{0.50}{m/s^2} = \qty{30}{N}$ hướng về phía trước. Thùng đẩy cô về phía sau với \qty{60}{N}, nên phải có lực \qty{90}{N} hướng về phía trước tác dụng lên cô. Đó là lực đẩy của sàn lên bàn chân cô. @sec:trd-walking cho thấy lực này từ đâu ra.

::: figure fig:trd-push-box {fig=s14-08-push-box width=1}
Một người đẩy cái thùng, bắt đầu từ trạng thái đứng yên. (a) Hai lực của cặp lực ở hai bàn tay, mỗi lực nằm trên vật của nó. (b) Các lực tác dụng lên cái thùng. (c) Các lực tác dụng lên người. Các lực ở (b) và (c) vẽ theo cùng một tỉ lệ. Cặp lực ở (a) xuất hiện một lần ở (b) và một lần ở (c), không bao giờ hai lần trong cùng một hình.
:::

Như vậy, định luật 3 cho biết độ lớn và hướng của lực tác dụng lên vật thứ hai. Định luật 2 cho biết từng vật chuyển động thế nào. Để dùng định luật 2, trước hết bạn phải chọn một vật và chỉ liệt kê các lực tác dụng lên vật đó. @sec:trd-fbd biến việc này thành một hình vẽ.

::: check chk:trd-third-law
1. Phát biểu định luật 3 Newton bằng lời. Sau đó viết định luật thành phương trình cho lực của vật P lên vật Q.
2. Ô tô nhỏ đâm trực diện vào xe tải nặng. So sánh lực của xe tải lên ô tô với lực của ô tô lên xe tải. Sau đó so sánh gia tốc của hai xe.
3. Quả bóng \qty{0.50}{kg} bị đá với lực \qty{200}{N}. Quả bóng tác dụng lực nào lên bàn chân, và theo hướng nào?
4. Một học sinh nói: "Con ngựa kéo xe, và xe kéo ngựa lại với cùng một lực. Vậy hai lực triệt tiêu nhau và xe không thể chuyển động." Câu này sai ở đâu?
5. Quả bóng \qty{2.0}{kg} rơi tự do, và lực hút của Trái Đất lên nó là \qty{19.6}{N}. Tìm gia tốc của Trái Đất do quả bóng gây ra. Lấy khối lượng Trái Đất là \qty{5.97e24}{kg}.
:::
