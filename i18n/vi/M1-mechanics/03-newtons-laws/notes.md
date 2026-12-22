---
title: Ghi chú
source: content/M1-mechanics/03-newtons-laws/notes.md
source_hash: "73af2042"
translator: agent:m1ch03
reviewed_by: ""
---

## Lịch sử

Aristotle dạy rằng một vật chỉ chuyển động khi có cái gì đó đẩy nó, và hòn đá đã rời tay còn bay tiếp là do không khí đẩy nó. Vào thế kỉ XIV, Jean Buridan thay lực đẩy của không khí bằng một cái "đà" (impetus): người ném truyền đà vào hòn đá, và đà này mất dần. Trong cuốn *Two New Sciences* năm 1638, Galilei nhận ra rằng một quả bóng trên mặt phẳng nằm ngang không có vật cản thì giữ nguyên tốc độ [@galilei1914, Fourth Day]. Năm 1644, Descartes phát biểu định luật quán tính cho chuyển động thẳng. Năm 1687, Newton đặt nó lên đầu ba định luật trong cuốn *Principia* [@newton1999]. @fig:newton-principia-laws trình bày các định luật theo lời văn của lần xuất bản đầu tiên.

::: figure fig:newton-principia-laws {fig=m1-03-newton-principia-laws width=1 alt="Ba định luật chuyển động bằng tiếng Latinh trong cuốn Principia năm 1687, Lex I, Lex II và Lex III, mỗi định luật có một bản dịch tiếng Anh bên dưới."}
Ba định luật bằng tiếng Latinh trong cuốn *Principia* (1687), mỗi định luật kèm một bản dịch tiếng Anh sát nghĩa. "Sự thay đổi chuyển động" của Newton chính là sự thay đổi động lượng theo cách nói ngày nay, và "lực gây chuyển động" của ông tác dụng trong một khoảng thời gian. Vì vậy định luật 2 gần với $\Delta\mathbf{p} = \mathbf{F}\,\Delta t$.
:::

::: note {for=history}
Newton không dùng phương trình $\mathbf{F} = m\mathbf{a}$. Ông viết bằng lời và bằng hình học. Năm 1750, Leonhard Euler viết định luật 2 thành các phương trình vi phân theo từng thành phần, và đó là dạng được dùng trong chương này.
:::

Chính Newton đã kiểm tra định luật 3. Trong phần Chú giải sau các định luật, ông mô tả va chạm của những quả cầu treo trên các sợi dây dài 10 feet. Ông cũng mô tả một viên nam châm với một miếng sắt cùng nổi trên mặt nước mà không chuyển động ra xa [@newton1999, Scholium to the laws]. Năm 1927, Furusawa, Hill và Parkinson đo thời gian của các vận động viên chạy nước rút bằng các cuộn dây dọc đường chạy và một nam châm gắn trên người chạy. Họ thấy rằng tốc độ tăng theo $V(1 - e^{-t/k})$, chính là mô hình mà @sec:equations-of-motion khớp với cuộc đua năm 2009 [@furusawa1927].

Kilôgam năm 1889 là một khối trụ bằng platin và iriđi, gọi là Kilôgam chuẩn quốc tế. Định nghĩa mới năm 2019 cố định giá trị của hằng số Planck. Ngày nay có hai phương pháp để tạo ra một kilôgam đúng theo định nghĩa: cân Kibble và phép đếm nguyên tử trong một quả cầu silic 28 [@bipm2019; @robinson2016].

## Ứng dụng ngày nay

- Mọi chương trình làm một vật chuyển động trên màn hình, từ trò chơi điện tử đến mô phỏng va chạm ô tô, đều giải định luật 2 từng bước một. @sec:equations-of-motion trình bày phương pháp đơn giản nhất thuộc loại này.
- Điện thoại có một gia tốc kế, là một khối nhỏ gắn trên các lò xo. Nó đo lực mà vỏ máy phải tác dụng lên khối nhỏ, và định luật 2 đổi lực này thành gia tốc. Chương 13 giải thích vì sao cảm biến như vậy chỉ số không khi rơi tự do.
- Huấn luyện viên và các nhà khoa học thể thao khớp những mô hình như @mod:sprinter với thời gian từng chặng của các cuộc đua, để so sánh phần xuất phát và tốc độ cực đại của các vận động viên [@graubner2011].
- Kĩ sư tính toán phanh của ô tô, thang máy và tàu hỏa từ $\mathbf{F}_\text{net} = m\mathbf{a}$, như trong @ex:car-braking.

## Phát triển tiếp theo

Định luật 2 đòi ta biết các lực, nhưng không nói đó là những lực nào. Chương 4 tìm các lực có mặt trong $\mathbf{F}_\text{net}$ ở đời sống hằng ngày: trọng lượng, phản lực pháp tuyến, lực ma sát, lực đàn hồi của lò xo, lực căng và lực cản. Sau đó, chính định luật này cho hai lối đi tắt. Chương 5 cộng nó theo thời gian, dùng định luật 3 cho từng cặp lực, và tìm ra rằng động lượng được bảo toàn. Chương 6 cộng nó theo quãng đường, như @eq:force-of-x đã bắt đầu làm, và tìm ra công và động năng. Chương 8 và 9 viết các định luật cho một vật quay. Chương 11 thêm định luật hấp dẫn, và Chương 12 giải phương trình chuyển động của một hành tinh. Chương 13 trở lại các hệ quy chiếu không quán tính, và đo sự quay của Trái Đất. Phương pháp Euler của @sec:equations-of-motion trở lại trong mỗi chương có giải phương trình chuyển động bằng máy tính.

## Sách tham khảo khác

- Kleppner và Kolenkow trình bày cẩn thận các định luật và các hệ quy chiếu quán tính, ở mức cao hơn chương này một chút [@kleppner2014, Chapter 2].
- Bài giảng của Feynman xem định luật 2 như một chương trình để dự đoán, và giải nó từng bước bằng một bảng số [@feynman1963, Chapter 9].
- Morin có nhiều bài tập hay về giản đồ lực và các vật nối với nhau [@morin2008, Chapter 3].
- French viết rất kĩ về lực, khối lượng và các hệ quy chiếu quán tính, cùng với lịch sử của chúng [@french1971].

## Thảo luận

1. Một hành khách nói: "Khi xe buýt phanh, có một lực đẩy tôi về phía trước." Vật nào tác dụng lực này? Hãy giải thích đúng hơn trong hệ quy chiếu gắn với mặt đất.
2. Định luật 1 có phải là một trường hợp riêng của định luật 2 không? Nêu một lí do để trả lời có và một lí do để trả lời không.
3. Trước năm 2019, làm sao một phòng thí nghiệm biết được rằng chính kilôgam chuẩn không thay đổi? Một định nghĩa dựa trên hằng số tự nhiên cho ta điều gì mà một khối trụ kim loại không cho được?
