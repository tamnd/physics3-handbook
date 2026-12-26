---
title: Ghi chú
source: content/Q2-quantum-mechanics/01-the-wave-function/notes.md
source_hash: "d978420b"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Lúc đầu, Schrödinger hi vọng rằng bình phương của sóng là một đám mây điện tích trải rộng trong không gian. Max Born, ở Göttingen, không tin điều đó. Khi ấy các nhà vật lí đã đếm được từng hạt bằng ống Geiger, và mỗi tiếng tách của ống ứng với một hạt nguyên vẹn. Trong bài giảng Nobel, Born kể cách hiểu của ông bắt nguồn từ đâu [@born1955]. Einstein đã coi bình phương của sóng ánh sáng là mật độ xác suất của photon. Born chuyển ý tưởng ấy sang $\Psi$ và thử nó với các electron bị một nguyên tử tán xạ. Bài báo có dòng chú thích cuối trang ấy ra đời năm 1926 [@born1926]. Giải Nobel đến vào năm 1954.
:::

Trong một thời gian dài, thí nghiệm hai khe chỉ là thí nghiệm trên giấy. Claus Jönsson, ở Tübingen, là người đầu tiên làm nó với electron và những khe thật. Các khe rộng $\qty{0.3}{\micro m}$, cách nhau $\qty{1}{\micro m}$, nhiều nhất là năm khe liền nhau trên một màng đồng mỏng. Bài báo của ông ra bằng tiếng Đức năm 1961 và bằng tiếng Anh năm 1974 [@jonsson1974].

Năm 1989, Akira Tonomura và bốn đồng nghiệp ghi lại các vân hình thành từ từng electron, như một đoạn phim [@tonomura1989]. Họ không dùng khe. Một sợi dây mảnh tích điện bẻ hai phần sóng electron ở hai bên dây hướng về phía nhau. Thí nghiệm năm 2013 gộp cả hai điều ấy lại: các khe đóng mở được, và electron đến từng hạt một [@bach2013].

## Ứng dụng ngày nay

Những kính hiển vi chụp được các nguyên tử của một protein phải làm việc với ít electron, như trong @exr:wfn-cryo. Độ tản mạn của số đếm đặt ra giới hạn, nên máy tính cộng ảnh của hàng nghìn phân tử lại. Jacques Dubochet, Joachim Frank và Richard Henderson nhận giải Nobel hoá học năm 2017 nhờ phương pháp này.

Pha tương đối là một công cụ đo tinh tế. Trong giao thoa kế nguyên tử, sóng của một nguyên tử đang rơi đi theo hai đường. Trọng lực làm pha của hai đường khác nhau, và các số đếm ở cuối cho biết trọng lực mạnh bao nhiêu [@peters1999].

Ai chuẩn bị một thí nghiệm đếm hạt cũng phải trả lời câu hỏi của @eq:wfn-needed trước tiên. Cần bao nhiêu hạt, và phải chạy chùm trong bao lâu?

## Sách khác

Griffiths và Schroeter mở đầu cuốn sách của mình bằng hàm sóng, xác suất và phép chuẩn hoá, ở mức của chương này [@griffiths2018]. Shankar xây dựng phần toán của các trạng thái trước, rồi mới đến hai khe [@shankar1994]. Feynman bắt đầu từ hai khe, và chương thứ ba của ông phát biểu các quy tắc cho biên độ bằng lời [@feynman1965]. Bài báo của Bach và các cộng sự được đọc miễn phí, và bây giờ bạn đã hiểu được phần lớn bài báo đó [@bach2013].

## Thảo luận

- Mở thêm một khe thì có những chỗ tối đi. Bạn có nghĩ ra trường hợp nào trong đời sống mà thêm một đường đến một nơi lại làm ít người đến hơn không? Đó có phải cùng một hiệu ứng không?
- Mỗi electron tạo ra một chấm. Nếu phải cần một nghìn electron mới thấy được sóng, thì nói "sóng của một electron" có nghĩa là gì?
- Pha chung của mọi đường không bao giờ đo được. Một lí thuyết có nên chứa một đại lượng mà không ai đo được không?
- Bạn xem một bức ảnh có 209 chấm. Thay vì chỉ nhìn, bạn có thể tính gì để quyết định xem có vân hay không?
- Born viết quy tắc đúng trong một dòng chú thích cuối trang. Nếu xác suất là chính biên độ chứ không phải bình phương của nó thì điều gì sẽ sai?
- Sóng phẳng không chuẩn hoá được, vậy mà ta vẫn dùng nó. Vật lí còn dùng những thứ không thể có thật nào nữa, như mặt phẳng nghiêng không ma sát?
- Kết quả đo bằng laser năm 2010 cách không bốn độ lệch chuẩn, vậy mà các tác giả vẫn tin quy tắc Born. Đến khi nào thì bạn bắt đầu nghi ngờ một quy tắc?

## Đi tiếp đến đâu

Nửa đầu chương này xem xét từng phần của quy tắc Born. Biên độ của các đường cộng với nhau, bình phương cho mật độ, và diện tích dưới mật độ là xác suất. Từ đó suy ra số đếm của nhiều hạt cùng độ tản mạn của nó, còn điều kiện ở @sec:wfn-normalization định độ lớn của sóng. Nửa sau đem sóng ra dùng. Nó tính các giá trị trung bình, theo dõi xác suất chảy từ nơi này sang nơi khác, và đọc động lượng từ sóng. Sau đó Chương 2 giải phương trình Schrödinger cho các giếng thế, ở đó chính điều kiện hạt phải ở đâu đó chọn ra các mức năng lượng.
