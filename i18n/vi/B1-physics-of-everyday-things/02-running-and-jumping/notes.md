---
title: Ghi chú
source: content/B1-physics-of-everyday-things/02-running-and-jumping/notes.md
source_hash: "453579eb"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một bài giảng về kích thước.** Archibald Vivian Hill cùng nhận giải Nobel Sinh lí học hoặc Y học năm 1922 cho công trình của ông về nhiệt và công của cơ. Năm 1949, ông giảng một bài ở Viện Hoàng gia ở London về kích thước của các con vật, được in năm 1950 [@hill1950]. Ông lập luận rằng các con vật giống nhau có kích thước khác nhau sẽ nhảy cao gần như nhau và chạy với tốc độ cao nhất gần như nhau. Lí do của ông là mỗi kilôgam cơ cho gần như cùng một công trong một lần co. @sec:jmp-scaling đi theo lập luận của ông cho cú nhảy.

**Kiểu nhảy Fosbury.** Trong những năm 1960, phần lớn vận động viên nhảy cao vượt qua xà với mặt úp xuống, theo kiểu nhảy úp bụng. Thay vào đó, Dick Fosbury, một sinh viên người Mỹ, vượt qua xà với đầu đi trước và lưng hướng xuống. Ông thắng nội dung nhảy cao của Thế vận hội năm 1968 ở Thành phố Mexico với kiểu nhảy này, và chỉ trong vài năm phần lớn vận động viên nhảy cao đã dùng nó. @fig:jmp-fosbury cho thấy vì sao việc uốn cong cơ thể có ích.
:::

## Nguồn và tài liệu đọc thêm

- **Bật nhảy tại chỗ.** Linthorne trình bày rõ ràng bản ghi lực của một lần bật nhảy tại chỗ, xung lượng, tốc độ rời đất và các sai số của thời gian bay, viết cho sinh viên vật lí [@linthorne2001b]. Bản ghi mô hình của @fig:jmp-opening có dạng các bản ghi của ông.
- **Công suất của một lần nhảy.** Sayers và các cộng sự đưa ra phép khớp của @eq:jmp-sayers và so sánh nó với các phương trình cũ hơn cho công suất đỉnh từ độ cao của một lần nhảy [@sayers1999]. Hãy đọc bài báo của họ để biết nhóm người mà phép khớp đúng với.
- **Chạy nhanh.** Weyand và các cộng sự đã đo lực, thời gian tiếp xúc và thời gian vung của 33 người chạy, từ chậm tới nhanh, ở tốc độ cao nhất của mỗi người [@weyand2000]. Bài báo sau của họ so sánh việc chạy với việc nhảy lò cò trên một chân ở tốc độ cao nhất, và cho dữ liệu của @sec:jmp-running [@weyand2010].
- **Chân như những lò xo.** Blickhan đã xây dựng mô hình lò xo khối lượng cho chạy và nhảy lò cò [@blickhan1989]. McMahon và Cheng đã tìm ra cách độ cứng của chân và độ cứng thẳng đứng thay đổi theo tốc độ [@mcmahon1990]. Morin và các cộng sự đưa ra phương pháp của @eq:jmp-fmax và @eq:jmp-drop và kiểm tra nó với một bàn đo lực [@morin2005].
- **Kích thước và cú nhảy.** Bài giảng của Hill ngắn và gần như không có toán [@hill1950]. McMahon và Bonner đã viết một cuốn sách về các quy luật của kích thước trong thế giới sống [@mcmahon1983]. Bennet-Clark và Lucey đã đo cú nhảy của bọ chét thỏ và tìm ra kho đàn hồi của nó [@bennetclark1967]. Bennet-Clark đã làm điều tương tự với châu chấu [@bennetclark1975], và Burrows đã đo con rầy bọt [@burrows2003]. Burrows kể một lịch sử ngắn về việc nghiên cứu cú nhảy của bọ chét [@burrows2009]. Các kỉ lục thế giới lấy từ sách kỉ lục của tổ chức điền kinh thế giới [@hymans2015].
- **Bài thực hành.** Staacks và các cộng sự mô tả ứng dụng phyphox và cách nó đọc các cảm biến của một chiếc điện thoại [@staacks2018].

## Giới hạn của mô hình

- **Thời gian bay.** @eq:jmp-height-flight cần khối tâm ở cùng một độ cao lúc rời đất và lúc tiếp đất, và không khí không sinh công. Một cú tiếp đất với đầu gối co phá vỡ điều kiện thứ nhất và cho một độ cao quá lớn.
- **Phép khớp của Sayers.** @eq:jmp-sayers là một phép khớp với 108 người trẻ trưởng thành, không phải một định luật vật lí. Nó đúng với những người giống những người trong nghiên cứu, với độ cao từ bài kiểm tra bật nhảy chạm tay, và nó cho công suất đỉnh, không phải công suất trung bình.
- **Cân bằng của một bước.** @eq:jmp-step-force cần một tốc độ đều trên mặt đất bằng phẳng, với mỗi bước giống bước trước. Người chạy mô hình của @mod:jmp-runner còn giữ cố định độ dài tiếp xúc $L_\mathrm{c}$ và thời gian vung $t_\mathrm{sw}$. Người chạy thật thay đổi $L_\mathrm{c}$ theo tốc độ, nên mô hình phóng đại mức tăng của lực.
- **Chân lò xo.** Mô hình lò xo khối lượng có một lò xo tuyến tính không khối lượng và không mất năng lượng. Một chân thật mất năng lượng trong mỗi pha tiếp xúc, và các cơ phải bù lại năng lượng đó. Nửa chu kì $\pi\sqrt{m/k}$ chỉ là thời gian tiếp xúc khi lực đỉnh gấp nhiều lần trọng lượng. Với một lần nhảy lò cò hay khi chạy, cần dùng @eq:jmp-contact-exact. Phương pháp của @eq:jmp-fmax và @eq:jmp-drop cần một pha tiếp xúc đối xứng và gần với một nửa hình sin.
- **Kích thước.** @eq:jmp-height-size giả định cùng một công $w$ trên mỗi kilôgam cơ và cùng một tỉ lệ cơ $\phi$ ở mọi kích thước, và không có không khí. Nó không đúng ở đầu nhỏ, nơi không khí lấy đi một phần lớn của độ cao và cơ không thể cho công suất của một pha đẩy ngắn như vậy. Nó cũng không đúng ở đầu lớn, nơi ứng suất trong xương giới hạn lực.

## Ứng dụng ngày nay

- **Các bài kiểm tra bật nhảy.** Huấn luyện viên và bác sĩ thể thao đo các lần nhảy trên bàn đo lực, trên thảm tiếp xúc và bằng điện thoại. Độ cao của một lần bật nhảy tại chỗ giảm từ tuần này sang tuần sau có thể cho thấy một vận động viên đang mệt hoặc chưa hồi phục sau một chấn thương.
- **Lưỡi chạy.** Những người chạy bị mất một chân dưới đầu gối có thể chạy trên một lưỡi chạy bằng sợi carbon. Lưỡi chạy hoạt động như lò xo của @sec:jmp-legs-as-springs, và độ cứng của nó được chọn theo khối lượng của người chạy và tốc độ.
- **Giày và đường chạy.** Các nhà sản xuất giày chạy và đường chạy đo cách chiếc giày hay mặt đường tích trữ và trả lại năng lượng trong mỗi pha tiếp xúc.
- **Rô bốt biết chạy.** Các rô bốt có chân biết nhảy lò cò và chạy thường dùng lò xo trong chân và một bộ điều khiển xây dựng trên mô hình lò xo khối lượng.

## Thảo luận

1. Một người bạn nói rằng một cầu thủ bóng rổ nhảy được cao thì cũng phải là một vận động viên chạy nước rút nhanh. Bạn sẽ đo những đại lượng nào của chương này để kiểm tra nhận định đó?
2. Một người chạy trên Mặt Trăng có cùng đôi chân và cùng thời gian vung như trên Trái Đất. Tốc độ cao nhất sẽ lớn hơn hay nhỏ hơn? Những phần nào của @eq:jmp-top-speed thay đổi, và những điều kiện nào của @mod:jmp-runner có thể không còn đúng?
3. Một con mèo nhảy lên được một chiếc bàn cao hơn đầu nó nhiều, nhưng một người không thể nhảy lên mái nhà. @eq:jmp-height-size dự đoán gì cho hai trường hợp? Đại lượng nào của mô hình phải lớn hơn ở con mèo?

Chỉ cho một người bạn: để bạn của bạn bật nhảy tại chỗ cao hết mức có thể, với một chiếc điện thoại trong túi đeo ở thắt lưng và phyphox đang chạy. Cho bạn xem bản ghi và chỉ ra phần đứng yên, pha nhún, pha đẩy và pha bay, như trong @fig:jmp-opening.

## Đi tiếp đến đâu

Lò xo của @sec:jmp-legs-as-springs còn trở lại trong chương 3, nơi một quả bóng bị nén lại trên mặt đất rồi bật lên. Ở đó lò xo có một bộ giảm chấn, và năng lượng mất đi trong pha tiếp xúc quyết định quả bóng nảy cao bao nhiêu. Chương 4 hỏi công của các cơ đến từ đâu: thức ăn, ô xi và nhiệt mà cơ thể phải thải ra khi chạy. M2 bàn đầy đủ về vật nặng gắn trên lò xo, và nửa chu kì $\pi\sqrt{m/k}$ của nó là thời gian của một pha tiếp xúc trong chương này. Cân bằng của một bước trong @eq:jmp-step-force chỉ dùng xung lượng, nên nó đúng với mọi người chạy và mọi con vật nhảy lò cò, từ con người tới con kanguru.
