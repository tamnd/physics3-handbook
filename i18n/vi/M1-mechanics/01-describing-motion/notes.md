---
title: Ghi chú
source: content/M1-mechanics/01-describing-motion/notes.md
source_hash: "40b55ee8"
translator: agent:m1ch01
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Đồ thị chuyển động trước Galileo.** Khoảng năm 1350, học giả người Pháp Nicole Oresme vẽ tốc độ của một vật thành một đường phía trên một trục thời gian. Hình nằm dưới đường đó biểu diễn toàn bộ chuyển động [@clagett1968]. Khi tốc độ tăng đều, hình đó là một tam giác. Oresme dùng nó để chỉ ra rằng vật đi được quãng đường đúng bằng quãng đường của một vật khác, chuyển động đều trong cùng khoảng thời gian với tốc độ tại thời điểm giữa. Vài năm trước đó, khoảng năm 1335, William Heytesbury và các học giả khác ở Merton College, Oxford, đã phát biểu "quy tắc tốc độ trung bình" này bằng lời [@clagett1968]. Oresme và các học giả Merton không kiểm tra nó trên một chuyển động rơi thật.
:::

::: note {for=history}
**Galileo đo đạc.** Khoảng năm 1604, Galileo Galilei cho một quả cầu lăn xuống một mặt dốc thoải và đánh dấu vị trí của nó sau những khoảng thời gian bằng nhau. Tờ 107v trong các ghi chép của ông về chuyển động liệt kê tám quãng đường tính từ điểm xuất phát, theo một đơn vị nhỏ của riêng ông, gọi là punto: 33, 130, 298, 526, 824, 1192, 1620 và 2104 [@drake1978]. Quãng đường trong các khoảng liên tiếp tăng theo các số lẻ 1, 3, 5, 7, và tổng quãng đường tăng theo bình phương của thời gian. @exr:galileo-odd đề nghị bạn kiểm tra điều này. Mặt dốc làm chuyển động chậm lại, nhờ vậy ông đo được thời gian bằng đồng hồ nước và bằng cảm nhận nhịp điệu của mình. Trong cuốn "Hai khoa học mới" năm 1638, ông phát biểu định luật: một vật rơi từ trạng thái nghỉ đi được quãng đường tăng theo bình phương của thời gian. Quy tắc này đúng với mọi độ dốc [@galilei1638].
:::

::: note {for=history}
**Tháp Pisa.** Câu chuyện Galileo thả những quả cầu có trọng lượng khác nhau từ tháp nghiêng Pisa bắt nguồn từ Vincenzo Viviani, học trò cuối cùng của ông. Viviani viết lại nó vào năm 1654, hơn mười năm sau khi Galileo qua đời. Chính các tác phẩm của Galileo không mô tả thí nghiệm như vậy, và các nhà sử học không thống nhất về việc nó có diễn ra hay không [@drake1978]. Kết quả thì không còn nghi ngờ: khi ảnh hưởng của không khí không đáng kể, các vật có khối lượng khác nhau rơi cùng nhau.
:::

## Đi tiếp đến đâu

Quả bóng ném xiên vừa đi lên vừa đi về phía trước, nên một trục là không đủ cho nó. Chương 2 biến vị trí, vận tốc và gia tốc thành các vectơ. Khi đó các phương trình của gia tốc không đổi đúng cho từng thành phần của chuyển động ném. Ta cũng chưa nói điều gì làm cho một vật có gia tốc. Chương 3 đặt câu hỏi này và trả lời bằng định luật 2 Newton. Với cùng một $g$ cho mọi vật, định luật này cho trọng lượng của một vật, $mg$. Chương 11 cho biết vì sao $g$ như nhau với mọi vật. Chương 4 cho lực của không khí, nhờ đó tìm được tốc độ ổn định của tờ giấy ở @sec:where-air-matters. Bằng phản lực pháp tuyến, chương ấy còn giải thích vì sao điện thoại nằm yên chỉ $g$, còn điện thoại rơi tự do chỉ số không (@mis:sensor-reads-acceleration). Chương 13 trở lại câu hỏi đó. Ở Chương 6 bạn sẽ gặp lại @eq:const-a-speed dưới dạng định lí động năng cho một lực không đổi.

## Ứng dụng ngày nay

- **Chiếc điện thoại trong túi bạn.** Gia tốc kế của nó là một khối nhỏ gắn trên lò xo, được cắt từ silicon. Khi điện thoại có gia tốc, khối này dịch đi một chút và làm thay đổi một điện dung. Ứng dụng phyphox lấy số liệu của gia tốc kế, cùng với micrô và khí áp kế, và xuất ra các số liệu [@staacks2018].
- **Dẫn đường không cần bản đồ.** Máy bay, tàu thủy, tàu ngầm và tàu vũ trụ mang theo gia tốc kế và con quay hồi chuyển, và lấy tích phân bản ghi của chúng hai lần. Vì tích phân như vậy bị trôi, chúng phải hiệu chỉnh vị trí theo vệ tinh hoặc theo các vì sao.
- **An toàn trong ô tô.** Gia tốc kế của túi khí ghi nhận gia tốc rất lớn của một vụ va chạm và bung túi khí trong vòng vài mili giây.
- **Đo g.** Một trọng lực kế tuyệt đối thả một gương rơi trong chân không và đo thời gian rơi của nó bằng laser. Nó đo $g$ với độ chính xác khoảng một phần $10^{8}$ hoặc tốt hơn, đủ để thấy mặt đất nâng lên và hạ xuống theo thủy triều và để tìm đá đặc hay hang rỗng dưới mặt đất.
- **Thể thao.** Thời gian từng chặng lấy từ video và laser, như cuộc chạy của Bolt trong chương này [@graubner2011], cho thấy vận động viên tăng tốc độ và mất tốc độ ở đâu. Helene và Yamashita khớp một mô hình của lực và công suất với cùng cuộc đua này [@helene2010].

## Sách khác

- Kleppner và Kolenkow, Chương 1, trình bày động học bằng vectơ và giải tích ngay từ đầu, với các bài tập khó hơn sách này [@kleppner2014].
- Morin, Chương 1, là một khóa học ngắn về phân tích thứ nguyên, các trường hợp giới hạn và ước lượng [@morin2008].
- French, Chương 1 đến 3, đặt mỗi ý tưởng cạnh các phép đo làm nền cho nó [@french1971].
- Feynman, Leighton và Sands, Tập I, Chương 8, "Chuyển động", xây dựng tốc độ và gia tốc từ các bảng số, như chương này; sách được đọc miễn phí trên mạng [@feynman1963].

## Thảo luận

1. Đồng hồ tốc độ cho biết tốc độ, không cho biết vận tốc. Có thiết bị nào trong ô tô cho biết vận tốc không? Nó cần biết thêm điều gì?
2. Điện thoại báo rằng hôm nay bạn đã đi 8000 bước. Nó có thể tìm quãng đường bằng cách lấy tích phân hai lần số liệu của gia tốc kế không? Thay vào đó nó làm gì, và vì sao?
3. Galileo làm chậm chuyển động rơi bằng một mặt dốc. Ông được lợi gì, và ông phải giả thiết điều gì?

Cho bạn bè xem: giữ một cây thước phía trên các ngón tay đang mở của một người bạn và thả thước mà không báo trước, như trong @exr:ruler-drop. Đo thời gian phản ứng của mỗi người năm lần, rồi so sánh các giá trị trung bình cùng với độ bất định của chúng.
