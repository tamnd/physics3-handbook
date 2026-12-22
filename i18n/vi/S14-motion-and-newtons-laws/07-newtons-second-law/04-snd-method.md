---
title: Dùng định luật 2 Newton
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/04-snd-method.md
source_hash: "cedf0017"
translator: agent
reviewed_by: ""
---

Định luật 2 Newton, @eq:snd-second-law, nối hợp lực tác dụng lên một vật với gia tốc của nó. Một bài toán cho một số lực và hỏi về chuyển động, hoặc nó cho chuyển động và hỏi về một lực. Một phương pháp gồm năm bước giải được cả hai loại. Mục này trình bày phương pháp đó trên bốn vật: một ô tô, một vận động viên chạy nước rút, một người trượt băng và một xe trượt tuyết.

## Phương pháp gồm năm bước

@fig:snd-method cho thấy năm bước cho một cái hộp mà một người đẩy dọc theo sàn nhà.

1. *Một vật.* Hãy nói rõ vật nào bạn xét. Chỉ các lực tác dụng lên vật này mới được đưa vào tổng; một lực mà vật tác dụng lên một thứ khác thì không (@sec:inr-force).
2. *Các lực tác dụng lên nó.* Hãy tìm mọi lực tác dụng lên vật, và gọi tên mỗi lực bằng vật tác dụng lực đó. Ví dụ là lực đẩy của bàn tay, lực ma sát của sàn nhà, trọng lượng (lực kéo của Trái Đất) và lực đẩy của sàn nhà. Mỗi thứ chạm vào vật đều có thể đẩy hoặc kéo nó. Hãy vẽ mỗi lực thành một mũi tên đi ra từ vật.
3. *Một trục.* Hãy chọn một đường thẳng cho chuyển động và một chiều dương dọc theo nó. Một lực theo chiều dương mang dấu cộng, và một lực theo chiều ngược lại mang dấu trừ.
4. *Tổng.* Hãy cộng các lực có dấu dọc theo trục để được hợp lực, $F_\text{net} = F_1 + F_2 + \dots$, như ở @eq:inr-net-line. Các lực vuông góc với trục không được đưa vào tổng này. Với một vật luôn ở trên một sàn nằm ngang, các lực hướng lên và hướng xuống cân bằng nhau.
5. *Giải.* Hãy viết $F_\text{net} = m a$ và giải nó để tìm ẩn số. Hãy kiểm tra đơn vị và dấu của câu trả lời, và tự hỏi độ lớn của nó có hợp lí không.

Định luật đúng trong một hệ quy chiếu quán tính (@sec:inr-frames). Trong mục này hệ quy chiếu là mặt đất, một hệ quy chiếu quán tính với một phép gần đúng tốt. Chương 8 biến bước 2 thành một giản đồ lực đầy đủ.

::: figure fig:snd-method {fig=s14-07-method width=1}
Năm bước cho một cái hộp mà một người đẩy dọc theo sàn nhà. (1) Cái hộp là một vật được xét. (2) Bốn lực tác dụng lên cái hộp, mỗi lực được gọi tên bằng vật tác dụng lực đó. (3) Một trục dọc theo sàn nhà, với các lực dọc theo nó mang dấu cộng hoặc trừ. (4) Hai lực dọc theo trục, nối đầu với đuôi, cho hợp lực. (5) Gia tốc hướng cùng chiều với hợp lực, và độ lớn của nó là $F_\text{net}/m$.
:::

## Một ô tô tăng tốc

::: example ex:snd-car (Một ô tô tăng tốc)
Ô tô của @ex:inr-car có khối lượng $m = \qty{1300}{kg}$. Nó chạy với tốc độ đều \qty{100}{km/h}, với lực cản của không khí \qty{320}{N} và lực cản lăn \qty{130}{N}. Người lái xe nhấn bàn đạp ga, và lực đẩy về phía trước của mặt đường lên các lốp xe tăng lên \qty{1750}{N} (các số liệu giả định). Tìm gia tốc của ô tô, và thời gian nó cần để đạt \qty{110}{km/h} nếu các lực giữ nguyên.

*Một vật:* ô tô. *Các lực tác dụng lên nó:* lực đẩy về phía trước của mặt đường, lực cản của không khí, lực cản lăn, trọng lượng và lực đẩy lên của mặt đường, @fig:snd-car. *Một trục:* dọc theo mặt đường, chiều dương hướng về phía trước. Ô tô luôn ở trên mặt đường, nên trọng lượng của nó và lực đẩy lên của mặt đường cân bằng nhau.

*Tổng:* $F_\text{net} = \qty{1750}{N} - \qty{320}{N} - \qty{130}{N} = \qty{1300}{N}$.

*Giải:* $a = F_\text{net}/m = \qty{1300}{N} / \qty{1300}{kg} = \qty{1.00}{m/s^2}$, hướng về phía trước. Độ thay đổi tốc độ là $\qty{110}{km/h} - \qty{100}{km/h} = \qty{10}{km/h} = \qty{2.78}{m/s}$. Theo @eq:acc-definition, thời gian là $\Delta t = \Delta v / a = \qty{2.78}{m/s} / \qty{1.00}{m/s^2} = \qty{2.78}{s}$.

Kiểm tra: một niutơn là một $\mathrm{kg\,m/s^2}$ (@sec:snd-law), nên niutơn chia cho kilôgam cho $\mathrm{m/s^2}$. Câu trả lời là dương, nên gia tốc hướng về phía trước, cùng chiều với hợp lực.
:::

::: figure fig:snd-car {fig=s14-07-car width=1}
Ô tô của @ex:snd-car. (a) Ô tô trên mặt đường, với vận tốc của nó (mũi tên rỗng) và gia tốc của nó (mũi tên mảnh). (b) Các lực tác dụng lên ô tô. Ba lực dọc theo mặt đường được vẽ theo tỉ lệ; trọng lượng và lực đẩy lên của mặt đường bằng nhau và không theo tỉ lệ. (c) Ba lực dọc theo mặt đường nối đầu với đuôi, và hợp lực.
:::

Một ô tô thật cần lâu hơn \qty{2.78}{s} một chút. Lực cản của không khí tăng theo tốc độ (Chương 11): ở \qty{110}{km/h} nó khoảng \qty{390}{N}. Vì vậy hợp lực và gia tốc giảm đi một chút khi ô tô tăng tốc.

## Bolt lúc xuất phát

Định luật 2 Newton cũng dùng được theo chiều ngược lại: từ một chuyển động đo được, nó cho hợp lực. Trong trận chung kết 100 m ở Berlin năm 2009, Usain Bolt đạp khỏi bàn đạp xuất phát \qty{0.146}{s} sau tiếng súng, và anh vượt qua vạch 10 m \qty{1.88}{s} sau tiếng súng [@graubner2011]. Đây là số liệu của @sec:msr-graphs.

::: example ex:snd-bolt (Hợp lực tác dụng lên Bolt lúc xuất phát)
Lấy khối lượng của Bolt là $m = \qty{94}{kg}$ (một ước lượng; bộ số liệu không cho khối lượng của anh). Giả sử gia tốc của anh không đổi trong 10 m đầu tiên. Tìm gia tốc này và hợp lực tác dụng lên anh.

*Một vật:* Bolt. *Các lực tác dụng lên nó:* dọc theo đường chạy, lực đẩy của mặt đường chạy lên bàn chân anh, hướng về phía trước (một lực ma sát, Chương 10), và lực cản của không khí, hướng về phía sau và nhỏ ở các tốc độ này (Chương 11). Theo phương thẳng đứng, trọng lượng của anh và lực đẩy lên của mặt đường chạy. *Một trục:* dọc theo đường chạy, chiều dương hướng về phía trước.

Bolt không chuyển động trong thời gian phản ứng của anh. Vì vậy chuyển động của anh bắt đầu lúc đạp, và thời gian cho 10 m đầu tiên là $t = \qty{1.88}{s} - \qty{0.146}{s} = \qty{1.734}{s}$. Anh xuất phát từ trạng thái đứng yên, nên @eq:acc-x với $v_0 = 0$ cho $\Delta x = \frac{1}{2} a t^2$, và
$$ a = \frac{2\,\Delta x}{t^2} = \frac{2 \times \qty{10}{m}}{(\qty{1.734}{s})^2} = \qty{6.65}{m/s^2}. $$

*Giải:* $F_\text{net} = m a = \qty{94}{kg} \times \qty{6.65}{m/s^2} = \qty{625}{N}$, hướng về phía trước.

Kiểm tra: với thời gian tính từ tiếng súng, \qty{1.88}{s}, cùng các bước đó cho \qty{5.66}{m/s^2} và \qty{532}{N}, nhỏ hơn khoảng 15 phần trăm. Câu trả lời đó sai, vì thời gian phản ứng là một phần của cuộc đua nhưng không phải là một phần của chuyển động.
:::

Gia tốc có không đổi không? Với $a = \qty{6.65}{m/s^2}$ trong \qty{1.734}{s}, Bolt sẽ vượt qua vạch 10 m với $\qty{6.65}{m/s^2} \times \qty{1.734}{s} = \qty{11.5}{m/s}$. Nhưng 10 m tiếp theo anh mất \qty{1.00}{s}, một tốc độ trung bình \qty{10.0}{m/s}, và khi đó anh vẫn đang tăng tốc, @fig:snd-bolt-speed. Vậy ở vạch 10 m tốc độ của anh nhỏ hơn \qty{10.0}{m/s}, và mô hình sai ở các chi tiết. Gia tốc của anh lớn nhất lúc đạp và nhỏ hơn ở gần vạch 10 m. Giá trị \qty{625}{N} là hợp lực không đổi đưa anh qua 10 m đầu tiên trong cùng thời gian đó. Hợp lực thật lớn hơn giá trị này lúc đạp và nhỏ hơn ở vạch 10 m.

::: figure fig:snd-bolt-speed {fig=s14-07-bolt-speed width=0.9}
Tốc độ trung bình của Bolt trên mỗi đoạn 10 m của trận chung kết ở Berlin, được vẽ tại thời điểm giữa của khoảng thời gian tương ứng, từ các thời gian từng đoạn của Graubner và Nixdorf (2011). Đường thẳng là mô hình của @ex:snd-bolt, một gia tốc không đổi từ lúc đạp. Hãy nhìn điểm thứ hai: nó nằm thấp hơn nhiều so với đường thẳng, nên gia tốc đã giảm sau lúc xuất phát.
:::

## Làm dừng một người trượt băng

::: example ex:snd-skater (Lực làm dừng một người trượt băng)
Một người trượt băng có khối lượng $m = \qty{60}{kg}$ lướt với tốc độ \qty{5.0}{m/s} trên mặt băng nằm ngang. Cô xoay các lưỡi giày trượt ngang qua đường đi của mình và dừng lại trong \qty{2.0}{s}. Giả sử hợp lực không đổi. Hãy tìm nó, và tìm quãng đường cô trượt được trong khi dừng lại.

*Một vật:* người trượt băng. *Các lực tác dụng lên nó:* dọc theo mặt băng, lực ma sát của mặt băng lên các lưỡi giày trượt của cô, hướng về phía sau (Chương 10). Theo phương thẳng đứng, trọng lượng của cô và lực đẩy lên của mặt băng, hai lực này cân bằng nhau, @fig:snd-skater. *Một trục:* dọc theo đường đi của cô, chiều dương hướng về phía trước.

Vận tốc của cô thay đổi từ $v_0 = \qty{5.0}{m/s}$ tới $v = 0$ trong $t = \qty{2.0}{s}$, nên theo @eq:acc-definition
$$ a = \frac{v - v_0}{t} = \frac{0 - \qty{5.0}{m/s}}{\qty{2.0}{s}} = \qty{-2.5}{m/s^2}. $$

*Giải:* $F_\text{net} = m a = \qty{60}{kg} \times (\qty{-2.5}{m/s^2}) = \qty{-150}{N}$. Hợp lực là \qty{150}{N}, hướng về phía sau. Theo @eq:acc-x-mean, cô trượt được $\Delta x = \frac{1}{2}(v_0 + v)\,t = \frac{1}{2} \times \qty{5.0}{m/s} \times \qty{2.0}{s} = \qty{5.0}{m}$.

Kiểm tra: hợp lực hướng về phía sau, ngược với vận tốc của cô, nên cô chậm lại, đúng như cô đã chậm lại. Quãng đường là diện tích dưới đồ thị vận tốc - thời gian, một tam giác (@sec:acc-area).
:::

::: figure fig:snd-skater {fig=s14-07-skater width=1}
Người trượt băng của @ex:snd-skater. (a) Cô trượt về phía trước (mũi tên rỗng), và gia tốc của cô (mũi tên mảnh) hướng về phía sau. (b) Các lực tác dụng lên cô: lực ma sát của mặt băng lên các lưỡi giày trượt của cô hướng về phía sau, còn trọng lượng của cô và lực đẩy lên của mặt băng cân bằng nhau. (c) Vận tốc của cô theo thời gian giảm theo một đường thẳng về không; tam giác tô màu là quãng đường cô trượt được.
:::

## Một xe trượt tuyết được kéo trên tuyết

::: example ex:snd-sled (Một xe trượt tuyết được kéo ngược với lực ma sát)
Một đứa trẻ kéo một xe trượt tuyết có khối lượng $m = \qty{20}{kg}$ trên mặt tuyết nằm ngang bằng một sợi dây song song với mặt đất. Lực kéo của dây lên xe trượt tuyết là \qty{60}{N}, và lực ma sát của mặt tuyết lên xe trượt tuyết là \qty{20}{N}. Xe trượt tuyết xuất phát từ trạng thái đứng yên. Tìm gia tốc của nó và tốc độ của nó sau \qty{3.0}{s}.

*Một vật:* xe trượt tuyết, không phải đứa trẻ và không phải sợi dây. *Các lực tác dụng lên nó:* lực kéo của dây, hướng về phía trước; lực ma sát của mặt tuyết, hướng về phía sau; trọng lượng, hướng xuống; và lực đẩy của mặt tuyết, hướng lên, @fig:snd-sled-pull. *Một trục:* dọc theo mặt đất, chiều dương hướng về phía trước. Trọng lượng và lực đẩy của mặt tuyết cân bằng nhau.

*Tổng:* $F_\text{net} = \qty{60}{N} - \qty{20}{N} = \qty{40}{N}$.

*Giải:* $a = F_\text{net}/m = \qty{40}{N} / \qty{20}{kg} = \qty{2.0}{m/s^2}$, hướng về phía trước. Theo @eq:acc-v với $v_0 = 0$, sau \qty{3.0}{s} tốc độ là $v = a t = \qty{2.0}{m/s^2} \times \qty{3.0}{s} = \qty{6.0}{m/s}$.

Kiểm tra: nếu không có lực ma sát, gia tốc sẽ là $\qty{60}{N} / \qty{20}{kg} = \qty{3.0}{m/s^2}$. Lực ma sát làm cho gia tốc nhỏ hơn, như nó phải thế.
:::

::: figure fig:snd-sled-pull {fig=s14-07-sled-pull width=1}
Xe trượt tuyết của @ex:snd-sled. (a) Một đứa trẻ kéo xe trượt tuyết trên mặt tuyết nằm ngang bằng một sợi dây song song với mặt đất. (b) Bốn lực tác dụng lên xe trượt tuyết, mỗi lực được gọi tên bằng vật tác dụng lực đó. Lực kéo của dây và lực ma sát của mặt tuyết được vẽ theo tỉ lệ.
:::

Một lỗi thường gặp là chỉ đưa lực kéo của dây vào $F = m a$ và được \qty{3.0}{m/s^2}. Định luật 2 Newton cần hợp lực của tất cả các lực tác dụng lên vật. Lực kéo của dây là một lực, không phải hợp lực.

::: check chk:snd-method
1. Một người đẩy một cái hộp \qty{25}{kg} trên một sàn nhà nằm ngang với một lực \qty{80}{N}. Lực ma sát của sàn nhà lên cái hộp là \qty{55}{N}. Hãy theo năm bước và tìm gia tốc của cái hộp.
2. Một ô tô \qty{1500}{kg} phanh từ \qty{20}{m/s} tới khi dừng hẳn trong \qty{4.0}{s}. Tìm hợp lực tác dụng lên nó, cùng với dấu của nó, khi chiều dương hướng về phía trước.
3. Đứa trẻ của @ex:snd-sled bây giờ đi chậm với tốc độ đều, và lực ma sát của mặt tuyết vẫn là \qty{20}{N}. Lực kéo của dây là bao nhiêu? Định luật nào cho câu trả lời?
4. Trong @ex:snd-bolt, vì sao bạn phải bắt đầu tính thời gian từ lúc đạp khỏi bàn đạp xuất phát mà không phải từ tiếng súng?
:::
