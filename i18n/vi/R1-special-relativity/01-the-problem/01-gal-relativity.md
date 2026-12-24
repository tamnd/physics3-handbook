---
title: Con tàu của Galilei
source: content/R1-special-relativity/01-the-problem/01-gal-relativity.md
source_hash: "b50962a3"
translator: agent
reviewed_by: ""
---

Trên một chuyến bay dài, khi máy bay đang bay bằng, hành khách rót nước và nước rơi thẳng vào cốc. Chiếc bút đánh rơi trên bàn gấp chạm bàn ngay dưới bàn tay. Máy bay có thể bay với tốc độ \qty{250}{m/s} so với mặt đất, nhưng trong khoang không có gì cho thấy điều đó. Có thí nghiệm nào trong khoang, với cửa sổ đóng kín, tìm ra được tốc độ ấy không? Mục này trả lời là không, với mọi thí nghiệm cơ học, và biến câu trả lời thành một nguyên lí.

## Khoang tàu thủy

Galilei đặt cùng câu hỏi ấy về một con tàu, trong cuốn *Đối thoại* năm 1632 [@galilei1967, Ngày thứ hai]. Nhân vật Salviati của ông bảo người đọc hãy "tự giam mình cùng một người bạn trong khoang chính dưới boong của một con tàu lớn". Hãy mang theo ruồi và bướm, một bát có cá bơi, và một cái chai nhỏ giọt vào chiếc lọ miệng hẹp đặt bên dưới. Trước hết hãy quan sát chúng khi tàu thả neo. Ruồi bay đều về mọi phía, cá bơi về mọi phía của bát, và các giọt nước rơi vào lọ. Rồi cho tàu chạy nhanh tùy ý, miễn là chuyển động êm và không chòng chành. Không gì thay đổi. Các giọt vẫn rơi vào lọ, và chúng không bị tụt về phía đuôi tàu, dù tàu tiến về phía trước trong lúc mỗi giọt rơi. Một cú nhảy đưa bạn đi xa về phía mũi tàu đúng bằng về phía đuôi tàu (@fig:gal-ship).

::: figure fig:gal-ship {fig=r1-01-ship width=1}
Khoang tàu của Galilei, theo cuốn *Đối thoại* năm 1632 [@galilei1967]. (a) Tàu thả neo: các giọt từ chai rơi vào lọ bên dưới, cá bơi về mọi phía, bướm bay về mọi phía. (b) Tàu chạy êm sang phải: mọi thứ trong khoang diễn ra y như trước. Chỉ khi nhìn ra cửa sổ mới thấy chuyển động.
:::

M1 đã vẽ cùng sự thật này cho quả bóng thả rơi trong toa tàu (@fig:galilean-frames). Trong hệ quy chiếu của tàu, bóng rơi thẳng xuống. Trong hệ quy chiếu của mặt đất, bóng chuyển động theo đường parabol, và bàn tay cũng chuyển động cùng nó, nên trong cả hai hệ bóng đều rơi xuống dưới bàn tay. Hai hệ mô tả cùng một lần rơi theo hai cách, và cả hai đồng ý về chỗ bóng chạm sàn.

Galilei dùng khoang tàu cho một lập luận về Trái Đất. Những người phản đối ông nói rằng Trái Đất không thể quay và chuyển động quanh Mặt Trời, vì ta sẽ cảm thấy điều đó: hòn đá thả từ đỉnh tháp sẽ rơi xa về phía tây so với chân tháp. Khoang tàu cho thấy vì sao ta không cảm thấy gì. Trên Trái Đất, tất cả chúng ta ở chung một khoang tàu lớn.

## Điện thoại trên máy bay

Điện thoại có cảm biến gia tốc, nên nó có thể làm thí nghiệm trên máy bay. @fig:gal-plane cho các số đọc mà một chuyến bay như vậy cho ra. Các số đọc là mô phỏng, với nhiễu của một chiếc điện thoại thật. Trong lúc chạy đà cất cánh, điện thoại đọc được khoảng \qty{2.5}{m/s^2} về phía trước, và khi hạ cánh khoảng \qty{3}{m/s^2} về phía sau. Khi bay bằng, suốt nhiều giờ, nó đọc bằng không trong phạm vi nhiễu, bất kể tốc độ của máy bay.

::: figure fig:gal-plane {fig=r1-01-plane width=1}
Gia tốc theo chiều tiến mà điện thoại đặt trên bàn gấp ghi lại trong một chuyến bay. Các số đọc là mô phỏng, với nhiễu \qty{0.05}{m/s^2}. (a) Cả chuyến bay: lúc chạy đà cất cánh gần \qty{2.5}{m/s^2}, lúc lên cao, một giờ bay bằng gần không, và lúc hạ cánh gần \qty{-3}{m/s^2}. (b) Mười phút bay bằng ở tốc độ \qty{250}{m/s}: các số đọc tản mạn quanh không.
:::

Điện thoại đo gia tốc, không đo vận tốc. Vận tốc thay đổi thì có số đọc. Vận tốc không đổi, lớn bao nhiêu cũng vậy, cho số đọc bằng không.

::: example ex:gal-plane-speed (Điện thoại có tìm được tốc độ của máy bay không?)
*Ước lượng.* Trên @fig:gal-plane, lúc chạy đà cất cánh kéo dài khoảng \qty{30}{s} với gia tốc khoảng \qty{2.5}{m/s^2}. Liệu điện thoại có thể cộng dồn các số đọc trong cả chuyến bay, và theo cách ấy tìm ra tốc độ khi bay bằng? Cảm biến gia tốc của nó có độ lệch nhỏ khoảng \qty{0.02}{m/s^2}, tức là số đọc khác không khi gia tốc bằng không.

*Lời giải.* Lúc chạy đà cho tốc độ khoảng $2{,}5 \times 30 = \qty{75}{m/s}$, tốc độ mà máy bay rời mặt đất. Lúc lên cao thêm tốc độ nữa, với những gia tốc quá nhỏ để đọc tốt. Mỗi giây, độ lệch thêm vào \qty{0.02}{m/s} tốc độ giả, và trong một giờ bay bằng là $0{,}02 \times 3600 = \qty{72}{m/s}$. Vậy sau một giờ, tổng các số đọc trôi đi một tốc độ bằng một phần ba tốc độ thật. Hơn nữa, phép cộng chỉ dùng được vì lúc đầu điện thoại ở trên mặt đất. Bị giam trong khoang khi đang bay bằng, không có số liệu từ lúc đầu, nó không có gì để cộng dồn.

*Kiểm tra.* Hệ thống dẫn đường trên máy bay có cộng dồn gia tốc, với những cảm biến có độ lệch nhỏ hơn hàng nghìn lần. Ngay cả chúng cũng được hiệu chỉnh lại từ bên ngoài, nhờ đài vô tuyến hoặc vệ tinh. Không gì trong khoang có thể cho biết tốc độ của khoang.
:::

## Hệ quy chiếu quán tính

M1 gọi hệ quy chiếu trong đó vật không chịu lực giữ nguyên vận tốc là [[inertial-frame|hệ quy chiếu quán tính]] (@def:inertial-frame). Khoang máy bay khi bay bằng đều là hệ quy chiếu quán tính, với độ gần đúng tốt. Hệ gắn với mặt đất cũng vậy, nếu bỏ qua sự quay của Trái Đất. Hệ chuyển động với vận tốc không đổi so với hệ quán tính cũng là hệ quán tính, vì hai hệ đo được cùng một gia tốc cho mọi vật (@prop:same-acceleration). Vật không chịu lực có gia tốc bằng không trong hệ này, nên cũng có gia tốc bằng không trong hệ kia.

Vậy không chỉ có một hệ quy chiếu quán tính mà có cả một họ, hệ nọ chuyển động với vận tốc không đổi so với hệ kia. Lúc cất cánh và hạ cánh thì khác. Khi đó khoang có gia tốc, chiếc bút trên bàn gấp trượt đi, và điện thoại đọc được giá trị khác không. Hệ có gia tốc không phải là hệ quán tính, và gia tốc của nó cảm thấy được (M1, Chương 13).

## Nguyên lí tương đối

Khoang tàu của Galilei và chiếc điện thoại là hai trường hợp của cùng một khẳng định. Newton đưa nó vào cuốn *Principia* như một hệ quả của các định luật của ông: các vật trong một không gian kín chuyển động với nhau như nhau, dù không gian ấy đứng yên hay chuyển động thẳng đều [@newton1999, Hệ quả 5 của các Định luật]. Ngày nay các nhà vật lí phát biểu nó thành một nguyên lí.

::: definition def:gal-relativity (Nguyên lí tương đối của cơ học)
**Nguyên lí tương đối** của cơ học: các định luật cơ học có cùng dạng trong mọi hệ quy chiếu quán tính. Không thí nghiệm cơ học nào làm trong một phòng thí nghiệm kín có thể cho biết phòng đứng yên hay chuyển động với vận tốc không đổi.
:::

Nguyên lí nói về định luật, không nói về giá trị của các đại lượng. Trong khoang máy bay, chiếc bút đứng yên không có động năng. Trong hệ quy chiếu của mặt đất, cũng chiếc bút ấy chuyển động với tốc độ \qty{250}{m/s} và có động năng lớn. Vận tốc, động lượng và động năng thay đổi từ hệ này sang hệ khác. Cái giữ nguyên là dạng của các định luật liên hệ chúng: định luật II, định luật bảo toàn động lượng, định luật hấp dẫn. @sec:gal-transformation cho thấy điều này diễn ra thế nào.

Nguyên lí cũng nói điều gì đó về sự đứng yên. Nếu không thí nghiệm nào phân biệt được đứng yên với chuyển động thẳng đều, thì "đứng yên" không phải là tính chất riêng của vật. Vật đứng yên trong hệ này và chuyển động trong các hệ khác, và không hệ nào là hệ đứng yên thật sự. Chính Trái Đất chuyển động quanh Mặt Trời với tốc độ khoảng \qty{30}{km/s}, và Mặt Trời chuyển động quanh tâm Thiên Hà với tốc độ khoảng \qty{230}{km/s}. Không tốc độ nào trong hai tốc độ ấy cảm thấy được trong một căn phòng kín.

::: check chk:gal-relativity
1. Đoàn tàu chạy trên đường ray thẳng, phẳng với tốc độ không đổi \qty{40}{m/s}. Một em bé tung quả bóng thẳng lên trong toa. Bóng rơi xuống đâu, và vì sao?
2. Thang máy rơi tự do trong giếng thang. Hệ quy chiếu của nó có phải là hệ quán tính không? Điện thoại trong thang sẽ đọc được gì?
3. Quỹ đạo của Trái Đất cong với bán kính \qty{1.5e11}{m}, ở tốc độ \qty{29.8}{km/s}. Hãy tìm gia tốc của Trái Đất hướng về Mặt Trời, và cho biết hệ quy chiếu của Trái Đất có phải là hệ quán tính với một thí nghiệm trên mặt bàn không.
4. Trong khoang máy bay khi bay bằng, cốc trà không có động năng; nhìn từ mặt đất, nó có rất nhiều động năng. Điều này có vi phạm nguyên lí tương đối không?
:::
