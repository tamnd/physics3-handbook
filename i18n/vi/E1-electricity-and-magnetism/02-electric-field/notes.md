---
title: Ghi chú
source: content/E1-electricity-and-magnetism/02-electric-field/notes.md
source_hash: "2055d787"
translator: agent:e1ch02
reviewed_by: ""
---

## Lịch sử

Định luật hấp dẫn của Newton và định luật Coulomb năm 1785 là các định luật tác dụng từ xa: một vật ở đây kéo một vật ở kia, ngay lập tức, mà không có gì ở giữa. Nhiều nhà vật lí thời đó không thích điều này, nhưng các định luật cho kết quả đúng, và họ dùng chúng. Michael Faraday, người không được học toán, lại nghĩ về khoảng không gian giữa các vật. Trong những năm 1830 và 1840, ông rắc mạt sắt quanh các nam châm và nghiên cứu cách các điện tích tác dụng qua các chất cách điện, và ông mô tả các lực bằng các đường sức lấp đầy không gian quanh một điện tích hay một nam châm. Với Faraday, các đường sức là những vật có thật, có sức căng dọc theo chúng và lực đẩy ngang giữa chúng.

James Clerk Maxwell, một người trẻ vừa tốt nghiệp Cambridge, đã đưa các đường sức của Faraday vào toán học. Trong bài báo *On Faraday's Lines of Force* (Về các đường sức của Faraday), đọc năm 1855 và 1856, ông so sánh các đường sức với dòng chảy của một chất lưu không có khối lượng, mà tốc độ tại mỗi điểm cho biết hướng và độ mạnh của lực. Mười năm sau, các phương trình của ông cho thấy rằng một điện trường biến đổi truyền đi trong không gian như một sóng với tốc độ ánh sáng, như tin tức trên @fig:efl-news. Từ đó, điện trường không chỉ là một cách để tính lực. Nó mang năng lượng và động lượng, như Chương 13 sẽ cho thấy.

Năm 1897 J. J. Thomson dùng điện trường để xác định tia âm cực là gì [@thomson1897]. Heinrich Hertz không thấy tia bị lệch giữa hai bản tích điện, và nhiều nhà vật lí Đức kết luận rằng tia là một sóng trong ête. @sec:efl-motion kể lại cách Thomson làm cho tia bị lệch. Ông đo $m/e$ theo hai cách: từ nhiệt lượng và điện tích mà tia mang vào một cốc kim loại, và từ độ lệch trong điện trường và từ trường của @sec:efl-motion. Cả hai cách cho giá trị nhỏ hơn khoảng một nghìn lần so với ion hiđrô, với mọi chất khí và mọi kim loại làm catôt mà ông đã thử. Ông gọi các hạt này là tiểu thể (corpuscle); ngày nay chúng là electron. Bài báo của ông in tất cả các lần đo, nên @exr:efl-thomson có thể làm lại phép phân tích của ông.

## Ứng dụng ngày nay

Máy đo điện trường kiểu cối xoay (field mill) đo điện trường của không khí gần mặt đất. Các bãi phóng tàu vũ trụ dùng cả một mạng lưới các máy này: điện trường khi trời quang khoảng \qty{100}{N/C}, khi nó tăng lên hàng nghìn niutơn trên culông, hoặc đổi dấu, thì đó là dấu hiệu có mây dông, và vụ phóng phải chờ. Các máy in phun công nghiệp in ngày tháng và mã lên chai lọ lái các giọt mực tích điện bằng một điện trường cố định, như @sec:efl-motion mô tả. Ống tia âm cực của dao động kí đã nhường chỗ cho màn hình phẳng. Cách làm lệch đó vẫn lái chùm tia trong một số kính hiển vi điện tử và trong các máy vẽ hình mẫu của chip máy tính. Máy photocopy và máy in laser dùng điện trường của một trống tích điện. Ánh sáng làm mất điện tích ở một số phần của trống, và điện trường của phần điện tích còn lại làm dịch chuyển mực. Trong máy photocopy, mực đến những chỗ mà ánh sáng không làm mất điện tích. Trong phần lớn các máy in laser, mực đến những chỗ mà tia laser đã làm mất điện tích. Lò vi sóng làm nóng thức ăn bằng một điện trường dao động qua lại 2,45 tỉ lần mỗi giây, và các lưỡng cực nước của @sec:efl-dipole quay qua quay lại theo nó và làm ấm thức ăn. Các chương trình vẽ đường sức điện, như các hình của chương này, giúp kĩ sư thấy chỗ nào gần một đường dây cao thế hay một bảng mạch có điện trường đủ mạnh để gây ra tia lửa điện.

## Sách khác

Purcell và Morin giới thiệu điện trường và điện trường của điện tích phân bố liên tục trong chương đầu tiên, cùng với định luật Gauss, và đưa ra nhiều bài toán khó [@purcell2013, Chapter 1]. Griffiths trình bày điện trường của điện tích phân bố liên tục với nhiều giải tích vectơ hơn, rồi đi thẳng đến định luật Gauss [@griffiths2017, Chapter 2]. Bộ bài giảng Feynman bắt đầu tĩnh điện học từ điện trường và thông lượng của điện trường, và một chương sau về điện của khí quyển giải thích điện trường khi trời quang và mây dông [@feynman1964, Chapters 4 and 9].

## Thảo luận

- Nếu điện trường của một điện tích chỉ là một cách để tính lực lên một điện tích khác, thì nó có thật không? Tin tức trên @fig:efl-news thêm gì vào lập luận này?
- Một điện tích thử phải nhỏ để nó không làm dịch chuyển các điện tích khác. Bạn có thể đo điện trường gần một quả cầu kim loại bằng một điện tích thử có độ lớn bằng điện tích trên quả cầu không? Khi đó có gì không ổn?
- Đường sức điện là một hình vẽ. Những phát biểu nào của chương này về các đường sức là phát biểu về điện trường, và những phát biểu nào chỉ nói về cách ta vẽ nó?

## Đi tiếp đến đâu

Chương 3 biến việc đếm đường sức điện thành định luật Gauss, và nhờ đó tìm điện trường của quả cầu, đường thẳng và mặt phẳng chỉ trong vài dòng, không cần các tích phân của @sec:efl-continuous. Chương 4 gán cho mỗi điểm một điện thế, và từ đó suy ra điện trường ở xa của lưỡng cực. Chương 5 ghép hai bản tích điện thành một tụ điện, với điện trường $\sigma/\varepsilon_0$ giữa chúng, và cho thấy các lưỡng cực của một vật liệu làm thay đổi điện trường bên trong nó như thế nào. Chương 7 đưa ra lực từ $q\mathbf{v} \times \mathbf{B}$ mà Thomson đã dùng để tìm tốc độ của tia. Chương 13 cho thấy rằng một biến đổi của điện trường truyền đi trong không gian trống như một sóng với tốc độ ánh sáng, như chỗ gấp khúc trên @fig:efl-news, và ánh sáng chính là một sóng như vậy.
