---
title: Ghi chú
source: content/M1-mechanics/07-collisions/notes.md
source_hash: "25659cad"
translator: agent:m1ch07
reviewed_by: ""
---

## Lịch sử

Những định luật đúng đầu tiên về va chạm đàn hồi đến từ Christiaan Huygens. Ông tìm ra chúng trong những năm 1650 và in một bản tóm tắt ngắn vào năm 1669, nhưng toàn bộ chuyên luận của ông, *De motu corporum ex percussione*, chỉ ra đời vào năm 1703, sau khi ông mất [@blackwell1977]. Phương pháp của ông chính là phương pháp của @sec:centre-of-mass-frame. Ông bắt đầu từ một trường hợp mà tính đối xứng quyết định được: hai vật giống nhau gặp nhau với tốc độ bằng nhau và ngược chiều thì nảy ngược lại với cùng tốc độ đó. Sau đó ông đặt va chạm lên một chiếc thuyền chạy dọc theo một con kênh với tốc độ không đổi. Một người trên thuyền thấy va chạm đối xứng, còn một người trên bờ thấy va chạm của một vật đang chuyển động với một vật đang đứng yên. Cả hai người đều phải thấy một va chạm có thể xảy ra. Với những chiếc thuyền có tốc độ khác, Huygens thu được mọi va chạm của các vật giống nhau, và với thêm một số bước nữa, cả va chạm của các vật khác nhau. Ông cũng nêu ra hai quy tắc đúng trong mỗi va chạm đàn hồi. Tốc độ tương đối trước và sau va chạm là như nhau, và tổng của các khối lượng nhân với bình phương các tốc độ cũng vậy.

Cũng trong những năm đó, Wallis, Wren và Huygens gửi các định luật của họ đến Hội Hoàng gia (@sec:conservation-of-momentum, Chương 5). Newton kiểm tra các định luật đó bằng hai quả cầu treo trên những sợi dây dài, trong phần Scholium đi sau các định luật chuyển động của ông [@newton1999, Scholium sau các định luật]. Ông để một quả cầu đung đưa tới đập vào quả kia từ một độ cao đã biết và đọc độ cao của các dao động sau va chạm. Ông đã cẩn thận hiệu chỉnh cho lực cản của không khí. Với các quả cầu làm bằng len quấn chặt, tốc độ tương đối sau va chạm bằng khoảng 5/9 tốc độ tương đối trước va chạm, và với các quả cầu thủy tinh, khoảng 15/16. Các tỉ số này là những hệ số phục hồi khoảng 0,56 và 0,94. Newton thấy rằng tỉ số của một cặp quả cầu gần như không đổi trong các lần thử khác của ông, và đó chính là mô hình của @sec:restitution.

## Ứng dụng ngày nay

Luật thi đấu thể thao quy định hệ số phục hồi của quả bóng. Luật quần vợt quy định độ cao nảy lên của một quả bóng được thả từ \qty{254}{cm} (@ex:tennis-ball-e). Môn golf giới hạn "hiệu ứng giống lò xo" của mặt gậy. Các nhà sản xuất những loại bóng khác, như bóng squash và bóng bàn, cũng kiểm tra độ nảy của bóng theo cách đó.

Các kĩ sư nghiên cứu va chạm ô tô dùng hệ quy chiếu khối tâm. Năng lượng mà một vụ va chạm phải hấp thụ là $\tfrac12 \mu v_\text{rel}^2$, và độ biến thiên vận tốc của mỗi xe, $\Delta v$, là con số dự đoán các chấn thương trong xe đó. Các thử nghiệm đâm vào một rào chắn cứng với một tốc độ cố định đại diện cho va chạm trực diện của hai ô tô giống nhau (@ex:head-on-vs-wall).

Con lắc Newton, món đồ chơi để bàn của @fig:newtons-cradle, cho thấy các va chạm đàn hồi của @sec:collisions-in-1d. Kéo một quả cầu ra rồi thả, và một quả cầu rời đi ở đầu kia. Thả hai quả cầu, và hai quả cầu rời đi. Định luật bảo toàn động lượng cũng cho phép một quả cầu rời đi với tốc độ gấp đôi, nhưng khi đó động năng sẽ lớn gấp đôi lúc đầu. Khi một số quả cầu rời đi với cùng một tốc độ còn các quả khác đứng yên, chỉ có cùng số quả cầu mới giữ được cả hai đại lượng. Món đồ chơi thật thì phức tạp hơn. Các quả cầu chạm nhau, nên cú đẩy truyền qua hàng cầu như một sóng. Kết quả gần với kết quả của các va chạm riêng rẽ nhưng không hoàn toàn như vậy. Các quả cầu ở giữa chuyển động một chút, và sau nhiều lần lắc cả hàng cầu cùng lắc theo.

::: figure fig:newtons-cradle {fig=m1-07-newtons-cradle width=1}
Con lắc Newton. (a) Một quả cầu lắc vào và một quả cầu lắc ra ở đầu kia. (b) Hai quả cầu vào, hai quả cầu ra. (c) Điều mà động lượng cho phép nhưng năng lượng cấm: một quả cầu ra với tốc độ gấp đôi. Động năng của nó sẽ gấp đôi động năng của hai quả cầu đi vào.
:::

Khối lượng rút gọn có mặt ở khắp nơi trong vật lí phân tử và nguyên tử. Dao động của một phân tử hai nguyên tử có tần số góc $\sqrt{k/\mu}$, với $k$ là độ cứng của liên kết. Vì vậy, cùng phân tử đó với một đồng vị nặng hơn sẽ dao động chậm hơn, và các vạch hồng ngoại của nó dịch chuyển. Các vạch của deuterium trong @exr:deuterium-line là một ví dụ khác.

## Kiến thức này dẫn tới đâu

Góc tán xạ của @sec:collisions-in-2d là công cụ chính của vật lí hạt nhân và vật lí hạt. Cách các góc của những hạt bay ra phụ thuộc vào tham số va chạm cho biết lực giữa chúng, như các hạt alpha của Geiger và Marsden đã cho thấy. Đường đi của một tàu thăm dò trong một lần trợ lực hấp dẫn (@sec:real-collisions) là một hypebol, một trong các quỹ đạo của Chương 12. Chương 9 bổ sung mômen động lượng, đại lượng thứ hai được bảo toàn trong một va chạm không có mômen ngoại lực; một quả bóng đập vào gậy lệch tâm cũng bắt đầu xoay. Chương 12 dùng lại khối lượng rút gọn. Hai vật hút nhau chuyển động giống như một vật có khối lượng $\mu$ quanh một tâm cố định, và định luật thứ ba của Kepler nhận tổng các khối lượng. Tập M3, về cơ học giải tích, rút gọn bài toán hai vật theo cùng cách đó bằng một hàm Lagrange. Tập T3, về thuyết động học, coi một chất khí như một số rất lớn các va chạm đàn hồi giữa các phân tử, và từ đó tìm ra áp suất, độ nhớt và sự dẫn nhiệt của chất khí. Trong vật lí hạt, năng lượng mà một va chạm có thể sử dụng là năng lượng trong hệ quy chiếu khối tâm, và đó là lí do các máy va chạm cho hai chùm hạt lao vào nhau.

## Các sách khác

- Kleppner và Kolenkow trình bày va chạm trong hệ quy chiếu khối tâm, với khối lượng rút gọn và sự tán xạ của các hạt [@kleppner2014].
- Morin có nhiều bài tập khó về va chạm, với lời giải đầy đủ [@morin2008, Chương 5].
- French trình bày cẩn thận về va chạm, cùng với các thí nghiệm và lịch sử [@french1971, Chương 9].
- Feynman cho thấy định luật bảo toàn động lượng và tính đối xứng của một va chạm trong một hệ quy chiếu chuyển động cho ra các kết quả của Huygens như thế nào [@feynman1963, Chương 10].

## Thảo luận

- Người ta nói rằng một ô tô nặng "thắng" trong vụ va chạm với một ô tô nhẹ. Chính xác thì nó thắng được gì? Hãy dùng độ biến thiên vận tốc của mỗi xe trong câu trả lời của bạn.
- Ở mỗi lần nảy, một quả bóng giữ lại cùng một phần tốc độ của nó. Việc nó dừng lại sau một khoảng thời gian hữu hạn có đáng ngạc nhiên không? Hãy so sánh với nghịch lí Achilles và con rùa.
- Vì sao làm vỡ một chiếc cốc thủy tinh trên sàn lát gạch dễ hơn trên sàn gỗ? Sàn thay đổi điều gì: $e$, thời gian tiếp xúc, hay cả hai?
- Trong @fig:lab-to-cm-frame, cùng một va chạm trông khác nhau trong hai hệ quy chiếu. Hệ quy chiếu nào là hệ quy chiếu thật?
