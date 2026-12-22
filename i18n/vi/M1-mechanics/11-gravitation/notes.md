---
title: Ghi chú
source: content/M1-mechanics/11-gravitation/notes.md
source_hash: "ea8a8776"
translator: agent:m1ch11
reviewed_by: ""
---

## Lịch sử

Newton đưa phép thử Mặt Trăng vào cuốn Principia năm 1687, ở Quyển 3, Mệnh đề 4 [@newton1999, Quyển 3, Mệnh đề 4]. Ông lấy khoảng cách trung bình của Mặt Trăng là 60 lần bán kính Trái Đất, và chu kì của nó so với các ngôi sao là 27 ngày 7 giờ 43 phút. Với chu vi của Trái Đất, ông lấy 123 249 600 bộ Paris, theo phép đo của người Pháp. Từ các số này, ông tìm ra rằng nếu Mặt Trăng mất chuyển động dọc theo quỹ đạo của nó, nó sẽ rơi về phía Trái Đất $15\tfrac{1}{12}$ bộ Paris trong phút đầu tiên. Một bộ Paris khoảng \qty{0.325}{m}, nên quãng rơi này là \qty{4.90}{m}, chính là số trên @fig:moon-falls. Theo định luật nghịch đảo bình phương, một vật ở gần mặt đất phải rơi cùng quãng đường đó trong giây đầu tiên. Huygens đã tìm ra từ các con lắc rằng một vật rơi 15 bộ Paris, 1 insơ và $1\tfrac{7}{9}$ ligne trong một giây, trong đó một ligne bằng một phần mười hai insơ. Hai số này khớp nhau, sai lệch chưa đến 1 phần trăm.

Nếu bạn làm lại phép tính với các số trên, bạn được 15,01 bộ, không phải $15\tfrac{1}{12}$. Newton biết rằng khoảng cách 60 lần bán kính chỉ là một giá trị làm tròn. Ông cũng biết rằng Trái Đất còn chuyển động quanh khối tâm chung của Trái Đất và Mặt Trăng (Chương 12). Trong lần xuất bản thứ hai năm 1713, ông làm lại phép thử với các hiệu chỉnh và tuyên bố một sự phù hợp chặt chẽ hơn nhiều. Westfall lập luận rằng độ chính xác của sự phù hợp đó vượt quá những gì số liệu có thể cho [@westfall1973]. Bản thân phép thử thì vững chắc: với các số liệu ngày nay, nó phù hợp đến khoảng 1 phần trăm. Phần chênh lệch có độ lớn và dấu đúng như các hiệu chỉnh của @sec:moon-test dự đoán.

Định lí vỏ cầu là Mệnh đề 70 và 71 của Quyển 1 [@newton1999, Quyển 1, Mệnh đề 70 và 71]. Newton chứng minh chúng bằng hình học của các hình nón nhỏ và các vành, không dùng tích phân. Nếu không có các mệnh đề này, phép thử Mặt Trăng sẽ so sánh Mặt Trăng với một vật ở gần mặt đất mà không có quy tắc rõ ràng nào cho khoảng cách. Mặt đất ở gần một số phần của Trái Đất và ở xa các phần khác.

John Michell thiết kế cân xoắn để cân Trái Đất, nhưng ông mất năm 1793 trước khi kịp dùng nó. Cavendish dựng lại phần lớn dụng cụ và thực hiện các phép đo của mình trong các năm 1797 và 1798. Ông đặt cân trong một căn phòng đóng kín và quan sát nó qua các kính viễn vọng từ bên ngoài [@cavendish1798]. Ông đưa ra kết quả dưới dạng khối lượng riêng của Trái Đất, không phải một giá trị của $G$; hai cách nói này tương đương nhau, qua @eq:density-earth. Bài báo của ông cho giá trị trung bình 5,48. Giá trị trung bình của 29 giá trị của ông là 5,448: khi tính trung bình, ông đã dùng 5,88 thay cho giá trị thứ ba là 4,88. Bạn có thể tìm ra lỗi nhầm này bằng số liệu của @lab:cavendish, và @exr:cavendish-wires xem xét việc thay sợi dây.

## Ứng dụng ngày nay

Trường bên trong Trái Đất trên @fig:field-inside-earth không đến từ các lỗ khoan xuống đất. Nó đến từ thời gian truyền của các sóng động đất. Các nhà địa chấn học khớp một mô hình của khối lượng riêng, tốc độ sóng và các hằng số đàn hồi với hàng nghìn thời gian truyền như vậy. Mô hình tìm được cũng phải cho đúng khối lượng đo được của Trái Đất và mômen quán tính của nó. PREM, năm 1981, là mô hình chuẩn thuộc loại đó [@dziewonski1981]. Khi đó phép cộng theo các vỏ như trong @eq:field-inside-ball cho trường và áp suất ở mỗi độ sâu.

Sự chồng chất các trường của @eq:gravitation-sum là nền tảng của mọi chương trình tính đường đi của một tàu vũ trụ. Một chương trình như vậy cộng lực hút của Mặt Trời, các hành tinh và các vệ tinh lớn ở mỗi bước, như phép tính của @fig:newtons-cannon làm cho một vật.

Trọng lực kế tìm ra quặng, vòm muối và các hầm lò cũ nhờ những dị thường nhỏ của @sec:g-on-the-earth. Các cặp vệ tinh đo khoảng cách giữa chúng theo dõi những thay đổi của trường của toàn bộ Trái Đất từ tháng này sang tháng khác. Từ những thay đổi đó, các nhà địa vật lí tìm ra lượng nước di chuyển trong các khối băng lớn và dưới lòng đất. Mỗi cuộc khảo sát như vậy trước hết trừ đi trọng lực chuẩn của @eq:normal-gravity, vì các dị thường nhỏ hơn $g$ một triệu lần.

## Đi tiếp đến đâu

Thế năng $-GMm/r$ của @sec:gravitational-potential-energy và năng lượng của một vật trong giếng thế của @fig:potential-well-earth là nền tảng của Chương 12. Ở đó, định luật hấp dẫn và định lí vỏ cầu cho các định luật Kepler và quỹ đạo của các hành tinh và vệ tinh. Mức không của năng lượng, ứng với tốc độ vũ trụ cấp II của @der:escape-speed, phân chia các quỹ đạo kín với các quỹ đạo hở. Chương 13 xét thủy triều, sinh ra từ sự thay đổi của trường trên phạm vi một vật. Nó cũng xét nguyên lí tương đương, xuất phát từ sự bằng nhau của khối lượng hấp dẫn và khối lượng quán tính. Trong tập E1, trường của một điện tích tuân theo cùng định luật nghịch đảo bình phương. Định lí vỏ cầu và phương trình trường của @rem:gauss-gravity đúng cho nó, với dấu ngược lại. Thuyết tương đối rộng thay thế định luật hấp dẫn khi trường mạnh hoặc khi tốc độ gần tốc độ ánh sáng.

## Sách tham khảo khác

Bài giảng của Feynman trình bày định luật hấp dẫn và lịch sử của nó trong một chương, và trường của một vỏ cầu trong chương về thế năng [@feynman1963, Chương 7 và 13]. Kleppner và Kolenkow suy ra lực của một vỏ cầu và trình bày lực hấp dẫn với nhiều toán học hơn [@kleppner2014]. Morin có nhiều bài tập khó về lực hấp dẫn, phần lớn có lời giải đầy đủ [@morin2008]. Lời của chính Newton có trong bản dịch của Cohen và Whitman, kèm một phần hướng dẫn dài [@newton1999].

## Thảo luận

- Mặt Trăng rơi về phía Trái Đất liên tục. Vì sao nó không bao giờ rơi xuống mặt đất? Điều gì phải thay đổi để nó rơi xuống?
- Nếu bạn có thể tắt lực hấp dẫn của Trái Đất trong một giây, điều gì sẽ xảy ra với Mặt Trăng trong giây đó?
- Bên trong một hành tinh rỗng, bạn sẽ lơ lửng. Bạn sẽ lơ lửng ở mọi điểm bên trong hay chỉ ở tâm? Làm thế nào để kiểm tra điều đó?
- Cavendish quan sát cân của mình qua các kính viễn vọng từ bên ngoài căn phòng đóng kín. Điều gì sẽ sai đi nếu ông đứng ngay cạnh nó?
