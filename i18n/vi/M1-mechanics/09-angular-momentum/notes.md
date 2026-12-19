---
title: Ghi chú
source: content/M1-mechanics/09-angular-momentum/notes.md
source_hash: "fdd40776"
translator: agent:m1ch09
reviewed_by: ""
---

## Lịch sử

Mômen động lượng bước vào vật lí qua các hành tinh. Năm 1609, từ các quan sát Sao Hỏa của Tycho Brahe, Johannes Kepler tìm ra rằng đoạn thẳng nối Mặt Trời với một hành tinh quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau [@kepler1609]. Ông không biết vì sao có quy luật đó. Năm 1687, Isaac Newton đưa ra lời giải thích. Mệnh đề thứ nhất của *Principia* xét một vật bị kéo về một tâm cố định bởi một lực có độ lớn bất kì. Mệnh đề chứng minh rằng vật chuyển động trong một mặt phẳng và quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau quanh tâm [@newton1999, Book 1, Proposition 1]. Chứng minh của ông dùng những cú hích ngắn hướng về tâm và những tam giác bằng nhau, cùng một hình học như @fig:area-swept. Theo ngôn ngữ của chương này, lực xuyên tâm không gây mômen, nên $\mathbf{L}$ không đổi, và tốc độ quét diện tích bằng $L/(2m)$.

Newton không đặt tên cho đại lượng $\mathbf{r}\times\mathbf{p}$. Trong thế kỉ XVIII, Daniel Bernoulli và Leonhard Euler dùng mômen của chuyển động đối với một trục trong từng bài toán riêng lẻ. Năm 1775, Euler phát biểu hai định luật cho một vật có hình dạng bất kì. Tốc độ biến thiên của động lượng bằng tổng lực. Tốc độ biến thiên của mômen động lượng đối với một điểm cố định bằng tổng mômen lực. Ông coi định luật thứ hai là một định luật độc lập, không phải là hệ quả của định luật thứ nhất. Mục 9.2 suy ra định luật này từ định luật thứ nhất, nhưng phải thêm một giả thiết: các lực giữa các hạt nằm trên những đường nối các hạt.

Chuyển động tuế sai của trục Trái Đất được phát hiện rất lâu trước khi có ai giải thích được nó. Khoảng năm 130 TCN, Hipparchus so sánh vị trí các ngôi sao mà ông đo với vị trí do các nhà thiên văn khoảng 150 năm trước ông ghi lại. Mọi ngôi sao đều đã dịch đi gần cùng một góc dọc theo hoàng đạo, như thể bầu trời tự quay chậm. Ông thấy độ dịch ít nhất là một độ mỗi thế kỉ. Newton là người đầu tiên giải thích hiện tượng này, trong Quyển 3 của *Principia*. Trái Đất phình ra ở xích đạo, và Mặt Trời cùng Mặt Trăng hút phần phình đó. Mômen lực của chúng làm trục quay trên một mặt nón [@newton1999, Book 3, Proposition 39]. Các con số của ông chỉ đúng một phần, nhưng ý tưởng chính là ý tưởng của @sec:precession.

Sự dài ra chậm chạp của ngày được phát hiện qua Mặt Trăng. Năm 1695, Edmond Halley so sánh các ghi chép về nhật thực và nguyệt thực từ Babylon và từ các nhà thiên văn Hi Lạp và Ả Rập với các bảng tính thời của ông. Các lần thực cổ không khớp: Mặt Trăng dường như quay quanh Trái Đất nhanh dần từ thế kỉ này sang thế kỉ khác. Đó là gia tốc thế kỉ của Mặt Trăng. Một thế kỉ sau, Pierre-Simon Laplace giải thích một phần của nó bằng một sự thay đổi chậm của quỹ đạo Trái Đất. Năm 1853, John Couch Adams chỉ ra rằng điều đó chỉ giải thích được khoảng một nửa. Phần còn lại hoàn toàn không nằm ở Mặt Trăng. Trái Đất quay chậm hơn, do ma sát của thuỷ triều, nên một đồng hồ đếm theo ngày chạy chậm. Ngày nay, các ghi chép về nhật thực từ Babylon, Trung Quốc, thế giới Ả Rập và châu Âu cho biết độ dài của ngày trong gần ba nghìn năm. Mỗi ghi chép cho biết bóng của Mặt Trăng đã rơi xuống chỗ nào trên Trái Đất. Nếu ngày giữ nguyên độ dài, bóng của nhiều lần nhật thực cổ đã rơi xuống cách đó hàng nghìn kilômét về phía tây. @sec:length-of-the-day trình bày phần vật lí.

Năm 1894, Étienne-Jules Marey quay phim một con mèo được ông thả rơi ngửa bụng lên trên, và trình bày các hình ảnh ở Viện Hàn lâm Khoa học Paris. Con mèo lật mình trong không khí và tiếp đất bằng bốn chân, dù không có mômen lực nào từ bên ngoài và lúc đầu không có mômen động lượng. Các thành viên của Viện Hàn lâm tranh luận nhiều tuần về việc điều này xảy ra như thế nào. Lời giải không vi phạm định luật bảo toàn mômen động lượng: con mèo quay mình bằng cách thay đổi hình dạng, giống như người đi trên bàn xoay ở Mục 9.3, và như @fig:cat-righting cho thấy.

## Ứng dụng ngày nay

Một kính thiên văn không gian không có gì để đẩy vào, nên nó xoay mình nhờ định luật bảo toàn mômen động lượng. Kính thiên văn Hubble mang bốn bánh xe nặng và cần ba trong số đó. Một động cơ điện quay một bánh xe theo một chiều, và kính thiên văn quay theo chiều ngược lại, để mômen động lượng toàn phần không đổi. Khi động cơ dừng bánh xe, kính thiên văn cũng dừng. Bằng cách này, Hubble quay được $90^\circ$ trong khoảng mười lăm phút, rồi giữ một ngôi sao đứng yên đến vài phần nghìn giây cung. Cánh quạt đuôi của trực thăng trong @exr:helicopter-tail giải bài toán ngược lại: nó tạo ra mômen lực giữ cho thân không quay ngược chiều với cánh quạt chính.

Con quay hồi chuyển của điện thoại trong @lab:swivel-chair không dùng một bánh xe quay. Nó là một khối nhỏ gắn trên lò xo trong một con chip silic, dao động qua lại hàng nghìn lần mỗi giây. Khi điện thoại quay, khối dao động chịu một lực ngang trong hệ quy chiếu gắn với điện thoại, tỉ lệ với tốc độ quay. Chương 13 suy ra lực này, lực Coriolis.

## Đi tiếp đến đâu

Chương 10 dùng định lí mômen động lượng cho một vật đứng yên: $\mathbf{L}$ luôn bằng không, nên tổng các mômen ngoại lực đối với mọi điểm bằng không. Chương 12 bắt đầu từ $\mathbf{L}$ không đổi của một hành tinh: nó cho định luật diện tích, và cùng với năng lượng, nó đưa quỹ đạo về một chuyển động trên một đường thẳng trong một thế năng hiệu dụng. Chương 13 mô tả chuyển động trong một hệ quy chiếu quay, nơi xuất hiện lực Coriolis của con quay hồi chuyển trong điện thoại. Các tập sau đưa mômen động lượng đi xa hơn nhiều. @sec:l-not-parallel-to-omega đã cho thấy $\mathbf{L}$ và $\boldsymbol{\omega}$ không nhất thiết cùng phương. Tập M3 viết $\mathbf{L}$ cho một vật có hình dạng bất kì bằng tenxơ quán tính, một ma trận biến $\boldsymbol{\omega}$ thành $\mathbf{L}$, và giải đầy đủ bài toán con quay cùng chuyển động chương động của nó. Tập M3 cũng suy ra định luật bảo toàn mômen động lượng từ tính đối xứng của không gian đối với phép quay. Tập E1 nối mômen động lượng của electron trong nguyên tử với mômen từ của nó. Trong cơ học lượng tử, ở các tập Q1 và Q2, mômen động lượng chỉ thay đổi theo từng bậc bằng hằng số Planck rút gọn $\hbar$. Electron có một mômen động lượng riêng mà không chuyển động quay nào của một quả cầu nhỏ giải thích được.

## Sách khác

- Kleppner và Kolenkow trình bày mômen động lượng với sự cẩn thận về việc chọn điểm, kèm nhiều ví dụ giải sẵn về chuyển động quay quanh trục cố định [@kleppner2014, Chapters 7 and 8].
- Morin chia chủ đề thành mômen động lượng có phương cố định và trường hợp tổng quát, với nhiều bài tập khó có lời giải đầy đủ [@morin2008, Chapters 8 and 9].
- Giáo trình miễn phí OpenStax có một cách trình bày nhập môn với nhiều ví dụ giải sẵn, trong đó có vận động viên trượt băng và va chạm với một thanh [@ling2016, Chapter 11].
- Feynman xây dựng chuyển động quay trong mặt phẳng trước, rồi trong không gian với tích có hướng [@feynman1963, Chapters 18 and 20].

## Thảo luận

- Nếu mọi người trên Trái Đất cùng lúc chạy về phía đông, ngày sẽ dài hơn hay ngắn hơn? Hãy ước tính độ thay đổi. Có ai đo được nó không?
- Một vận động viên trượt băng thu tay vào thì có động năng lớn hơn nhưng mômen động lượng không đổi. Bạn sẽ gọi đại lượng nào trong hai đại lượng đó là “lượng quay”? Vì sao?
- Một vận động viên nhảy cầu rời ván mà hoàn toàn không quay. Cô ấy có thể bắt đầu một vòng lộn trong không khí không? Cô ấy có thể tiếp nước ở một tư thế khác với tư thế lúc rời ván không?
- Trong Mục 9.1, một hạt chuyển động trên một đường thẳng có mômen động lượng khác không. Nói rằng một chiếc ô tô trên con đường thẳng “quay” quanh một cái cây bên đường có hợp lí không? Điều gì giống và điều gì khác so với một bánh xe đang quay?
