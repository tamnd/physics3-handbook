---
title: "Entropy"
source: content/T1-thermal-physics/08-entropy/index.md
source_hash: "95cfab1d"
translator: agent
reviewed_by: ""
---

::: figure fig:ent-opening {fig=t1-08-opening width=1}
Một viên nước đá \qty{25}{g} ở \qty{0}{°C} tan trong \qty{200}{g} nước ở \qty{20}{°C}, và cuối cùng cả cốc ở \qty{8.9}{°C}. Nước mất \qty{9.28}{kJ} nhiệt lượng, nước đá nhận đúng \qty{9.28}{kJ} ấy. Hãy chia từng phần nhỏ của nhiệt lượng này cho nhiệt độ của vật nhận hay nhả nó. Khi đó phần nước đá được lớn hơn phần nước mất.
:::

Thả một viên nước đá vào cốc nước rồi ngồi nhìn. Viên đá nhỏ dần, nước lạnh đi, và sau mười phút trong cốc chỉ còn nước lạnh. Bạn đã thấy cảnh này hàng trăm lần. Bạn chưa bao giờ thấy đoạn phim ấy chạy ngược: trong cốc nước lạnh, một viên đá lớn dần lên, còn nước quanh nó ấm lên.

Nguyên lí thứ nhất không hề cấm đoạn phim chạy ngược. Khi viên đá đông lại, nó nhả ra đúng nhiệt lượng mà nước nhận vào, không thiếu một jun nào. @sec:sdl-statements cho biết điều gì cấm nó. Nhiệt không bao giờ truyền từ vật lạnh sang vật nóng hơn mà không kèm theo thay đổi nào khác. Đó là một lệnh cấm nói bằng lời. Nó không cho biết một quá trình còn cách quá trình thuận nghịch bao xa, hay một động cơ dùng năm nguồn nhiệt thì được làm những gì. Muốn biết thế, ta cần một con số.

Con số ấy đến từ một phép chia. Lấy nhiệt lượng mà vật nhận, chia cho nhiệt độ lúc nó nhận. Ở @fig:ent-opening, nước đá nhận \qty{9.28}{kJ} và nước nhả cũng \qty{9.28}{kJ}. Nhưng nước đá nhận khi nó còn lạnh, ở gần \qty{273}{K}, còn nước nhả khi nó ấm hơn. Vì thế nước đá được thêm \qty{33.9}{J/K}, mà nước chỉ mất \qty{32.3}{J/K}. Năng lượng của cả cốc vẫn như cũ. Còn đại lượng mới này thì cả cốc có thêm \qty{1.6}{J/K}. Đoạn phim chạy ngược đòi nó phải bớt đi \qty{1.6}{J/K}.

Đại lượng này là entropy. Chưa ai từng thấy một quá trình nào làm tổng entropy giảm, khi đã tính đủ mọi vật tham gia. Chương này trước hết tìm quy tắc cho một chu trình có bao nhiêu nguồn nhiệt cũng được, đó là bất đẳng thức Clausius. Quy tắc ấy cho thấy vật ở một trạng thái xác định thì có entropy xác định, cũng như nó có năng lượng xác định. Sau đó ta học cách tính entropy, cho nước nóng lên, nước đá tan và khí nở ra. Tiếp theo là định luật nói rằng tổng entropy không bao giờ giảm, cùng với điều nó cho biết về công bị mất và về chiều của thời gian. Cách phát biểu của Carathéodory nói cùng nguyên lí ấy mà không cần tới động cơ nào. Cuối chương, bạn đo entropy của nước đá tan ngay ở nhà, với một bình giữ nhiệt và một cái cân nhà bếp.

Chương này dùng nguyên lí thứ nhất và công của chất khí ở Chương 3, nhiệt dung và ẩn nhiệt ở Chương 4. Nó lấy chu trình Carnot từ Chương 6, và lấy nguyên lí thứ hai theo phát biểu Kelvin từ Chương 7.

## Mục tiêu

Học xong chương này, bạn có thể:

- suy ra bất đẳng thức Clausius, và dùng nó để kiểm tra xem một máy có nhiều nguồn nhiệt có thể tồn tại hay không;
- giải thích vì sao entropy là hàm trạng thái, và tính độ biến thiên của nó dọc theo một đường đi thuận nghịch;
- tìm độ biến thiên entropy của một vật nóng lên, của một chất nóng chảy hay sôi, và của khí lí tưởng;
- vẽ một chu trình trên giản đồ $T$-$S$, rồi đọc nhiệt lượng và công của nó từ các diện tích;
- tính entropy sinh ra khi pha trộn, khi nhiệt truyền đi và khi khí giãn tự do, cùng với công bị mất theo;
- phát biểu nguyên lí thứ hai theo cách của Carathéodory;
- đo ẩn nhiệt và entropy nóng chảy của nước đá ngay ở nhà.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu sau trước. Nếu trả lời sai, hãy đọc lại @sec:hwk-first-law và @sec:hwk-pv-work, hoặc @sec:cal-latent-heat, hoặc @sec:eng-carnot.

::: check chk:ent-ready
1. Cần bao nhiêu nhiệt lượng để làm tan \qty{25}{g} nước đá ở \qty{0}{°C}?
2. \qty{0.10}{mol} khí lí tưởng tăng thể tích lên gấp đôi ở nhiệt độ không đổi \qty{300}{K}. Tìm nhiệt lượng khí nhận vào.
3. Một động cơ Carnot nhận \qty{500}{J} ở \qty{500}{K} và nhả nhiệt ở \qty{300}{K}. Tìm nhiệt lượng nó nhả ra. Chia mỗi nhiệt lượng cho nhiệt độ tương ứng.
4. Khí nở ra theo hai cách: từ từ, đẩy một pit-tông không ma sát, hoặc ùa qua một cái van mở vào hộp rỗng. Cách nào cho chạy ngược lại được?
5. Tìm $\displaystyle\int_{T_1}^{T_2} \frac{\mathrm{d}T}{T}$.
:::

## Dự đoán

Khí có thể tăng thể tích lên gấp đôi theo hai cách (@fig:ent-predict). Ở (a), nó đẩy pit-tông từ từ, còn một bể nước giữ nó ở \qty{300}{K} và cấp nhiệt cho nó. Ở (b), van mở ra và khí ùa vào một bình rỗng. Nó không nhận nhiệt, không sinh công, và cuối cùng cũng ở \qty{300}{K}. Trong trường hợp nào entropy của khí tăng nhiều hơn: (a), (b), hay như nhau? Hãy ghi lại dự đoán và lí do của bạn. @sec:ent-changes sẽ cho câu trả lời.

::: figure fig:ent-predict {fig=t1-08-predict width=1}
Hai cách tăng gấp đôi thể tích của một khối khí ở \qty{300}{K}. (a) Khí đẩy pit-tông từ từ và nhận nhiệt từ bể nước. (b) Khí ùa qua van vào một bình rỗng, xung quanh cách nhiệt hoàn toàn.
:::
