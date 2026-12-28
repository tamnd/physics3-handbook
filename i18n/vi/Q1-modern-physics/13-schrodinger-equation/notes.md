---
title: Ghi chú
source: content/Q1-modern-physics/13-schrodinger-equation/notes.md
source_hash: "6e6d17ba"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Erwin Schrödinger, khi ấy là giáo sư ở Zurich, nghỉ Giáng sinh năm 1925 tại Arosa, một làng trên dãy Alps của Thuỵ Sĩ. Ở đó ông tìm ra phương trình của chương này. Bài báo đầu tiên của ông, được tạp chí Annalen der Physik nhận ngày 27 tháng 1 năm 1926, giải phương trình cho hiđrô và thu được các mức của Bohr dưới dạng giá trị riêng [@schrodinger1926]. Ba bài báo nữa tiếp theo trong vòng sáu tháng. Ông chia giải Nobel Vật lí năm 1933 với Paul Dirac.
:::

Schrödinger xuất phát từ luận án của de Broglie, công trình mà Einstein đã khen ngợi. Về sau Felix Bloch kể lại một buổi seminar ở Zurich, tại đó Peter Debye nhận xét rằng đã là sóng thì phải có phương trình sóng. Schrödinger viết ra trước tiên một phương trình tương đối tính, trong đó năng lượng xuất hiện dưới dạng bình phương. Cấu trúc tinh tế của hiđrô mà nó cho không khớp với các vạch đo được, và ông gác nó lại, đó là phương trình của @exr:sch-klein-gordon. Dạng cho hạt chậm trong chương này cho đúng chính xác các mức của Bohr.

Vài tháng trước đó, Heisenberg, Born và Jordan đã xây dựng một cơ học lượng tử dùng ma trận. Hai lí thuyết trông chẳng giống nhau chút nào, một bên là các bảng số, một bên là sóng. Năm 1926 Schrödinger chứng tỏ rằng chúng cho cùng kết quả. Các nhà vật lí đón nhận ngay cách dùng sóng, vì phương trình vi phân vốn quen thuộc với họ.

Schrödinger hi vọng electron chính là sóng, một đám mây điện tích. Mùa hè năm 1926, Max Born ở Göttingen tính sự tán xạ của electron bằng phương trình Schrödinger [@born1926]. Trong một ghi chú thêm vào lúc sửa bản in, ông viết rằng bình phương của biên độ, chứ không phải biên độ, cho xác suất. Ông nhận giải Nobel Vật lí năm 1954 cho cách hiểu này. Schrödinger không bao giờ hài lòng với nó.

Mùa hè năm 1928, George Gamow, một nhà vật lí trẻ từ Leningrad sang thăm Göttingen, tìm ra cách một hạt alpha rời khỏi hạt nhân qua một bức tường mà nó không trèo qua được [@gamow1928]. Ronald Gurney và Edward Condon ở Princeton cũng tìm ra lời giải ấy cùng lúc. Đó là lần đầu cơ học lượng tử được dùng bên trong hạt nhân, và nó giải thích quy tắc Geiger và Nuttall năm 1911.

Hans Kuhn, một nhà hoá học ở Basel, đặt các electron π của chất màu vào một hộp trong những năm 1948 và 1949 [@kuhn1949]. Gần như cùng lúc, một số người khác cũng có ý tưởng ấy. Mô hình cho các nhà hoá học một cách tính màu chỉ bằng bút chì, từ rất lâu trước khi máy tính giải được phương trình cho cả một phân tử.

Gerd Binnig và Heinrich Rohrer, ở phòng thí nghiệm của IBM gần Zurich, đo dòng điện xuyên hầm qua một khe chân không năm 1981 [@binnig1982]. Họ thấy dòng giảm theo hàm mũ khi khe rộng ra, đúng như @eq:sch-tunnel. Chưa đầy hai năm sau, kính hiển vi của họ đã cho thấy các nguyên tử trên một bề mặt silic.

## Ứng dụng ngày nay

Những hạt bán dẫn có bề ngang vài nanômét, gọi là chấm lượng tử, phát sáng với màu do kích thước của chúng quyết định, như trong @fig:sch-opening. Alexei Ekimov phát hiện hiệu ứng này trong thuỷ tinh màu vào đầu những năm 1980, còn Louis Brus phát hiện nó ở các hạt trong chất lỏng. Năm 1993 Moungi Bawendi tìm ra cách chế tạo các hạt cùng một kích thước. Ba người chia giải Nobel Hoá học năm 2023. Các màn hình bán ra với tên QLED dùng những chấm như vậy để biến ánh sáng lam thành ánh sáng lục và đỏ tinh khiết.

Nhiều điốt laser, như trong mạng cáp quang và trong đầu đọc đĩa, chứa một lớp bán dẫn dày vài nanômét. Các lớp của một chất bán dẫn khác bao quanh nó. Các electron trong lớp mỏng tạo thành một hộp giống như hộp ở @sec:sch-box. Độ dày quyết định các mức, và qua đó quyết định màu của laser.

Bộ nhớ của điện thoại hay của thẻ nhớ lưu mỗi bit dưới dạng điện tích trên một hòn đảo silic nhỏ, được bao kín bằng một lớp ôxit dày khoảng $\qty{10}{nm}$. Để ghi hay xoá một bit, một điện trường mạnh đẩy electron xuyên qua lớp ôxit nhờ hiệu ứng đường hầm. Khi không có điện trường, bức tường giữ điện tích được tới mười năm.

Phương trình của chương này, mở rộng cho nhiều electron, là nền tảng của hoá học tính toán trên máy tính. Các chương trình giải nó bằng những phép gần đúng giúp bài toán trở nên khả thi. Chúng tiên đoán hình dạng của phân tử và độ bền của vật liệu trước khi những thứ ấy được chế tạo.

## Sách khác

Krane giải phương trình Schrödinger cho hộp thế, giếng thế hữu hạn và dao động tử ở trình độ của tập sách này [@krane2019]. Eisberg và Resnick trình bày kĩ hơn lập luận dẫn đến phương trình và ý nghĩa của hàm sóng [@eisberg1985]. Griffiths và Schroeter mở đầu cuốn sách bằng phương trình và quy tắc Born, rồi trình bày đầy đủ hộp thế và phương pháp tách biến [@griffiths2018]. Trong Chương 16 của tập ba bộ sách của Feynman, Leighton và Sands, phương trình được rút ra từ các biên độ trên một dãy nguyên tử. Sách có thể đọc miễn phí trên mạng [@feynman1965].

## Thảo luận

- Phương trình Schrödinger không được suy ra từ điều gì có trước. Dựa vào đâu mà người ta chấp nhận nó?
- Sóng trên dây là thực, còn sóng vật chất phải là phức. Hàm sóng có tồn tại theo cách một sợi dây tồn tại không?
- Quy tắc Born chỉ cho xác suất. Tính ngẫu nhiên nằm trong tự nhiên, hay trong hiểu biết của chúng ta về tự nhiên?
- Một hạt ở trạng thái $\psi_2$ được tìm thấy ở cả hai phía của nút, nhưng không bao giờ ở chính nút. Hỏi nó đi qua bằng cách nào thì có đúng không?
- Năng lượng của một trạng thái dừng chứa một hằng số tuỳ ý, và tốc độ quay của $\Psi$ cũng vậy. Đại lượng nào của lí thuyết là có thật, và đại lượng nào chỉ là sổ sách?
- Một viên bi trong hộp cũng có các mức tách rời. Vì sao không ai nhận ra chúng?
- Trong hiệu ứng đường hầm, hạt đi qua một bức tường mà nó không đủ năng lượng để trèo qua. Có thể nói nó đã từng ở bên trong bức tường theo nghĩa nào?
- Mô hình hộp thế của chất màu khớp với các xianin và thất bại với cà rốt. Khi nào một mô hình thất bại dạy ta nhiều hơn một mô hình khớp?

## Đi tiếp đến đâu

Phương trình Schrödinger cho hàm sóng của một hạt chuyển động dưới tác dụng của lực, còn quy tắc Born biến bình phương của nó thành xác suất. Khi thế năng không thay đổi theo thời gian, nghiệm tách thành một pha quay và một hình dạng. Những hình dạng chuẩn hoá được chọn ra các mức năng lượng. Giữa hai bức tường, các mức là $n^2h^2/(8mL^2)$. Mục 5 hạ thấp các bức tường và cho hạt chui qua chúng. Mục 6 tìm màu của chất màu và của các hạt bán dẫn từ kích thước hộp của chúng. Mục 7 tìm các mức của dao động tử và của nguyên tử hiđrô từ cùng phương trình ấy. Q2 xây dựng lí thuyết đầy đủ trên cùng phương trình này, trong ba chiều và có spin.
