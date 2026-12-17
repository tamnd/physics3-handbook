---
title: Bộ dụng cụ
source: content/M1-mechanics/00-front/03-m1-kit.md
source_hash: "8b76e817"
translator: agent
reviewed_by: ""
---

Mỗi bài thí nghiệm ở nhà của cuốn sách cần một điện thoại và đồ dùng trong nhà. Không bài nào cần phòng thí nghiệm. @fig:m1-kit-matrix cho thấy bài thí nghiệm nào dùng dụng cụ nào, và bảng dưới đây cho giá ước chừng của những thứ bạn có thể phải mua.

::: figure fig:m1-kit-matrix {fig=m1-00-kit-matrix width=1.0}
Bộ dụng cụ của các bài thí nghiệm ở nhà. Một chấm nghĩa là bài thí nghiệm của chương đó dùng dụng cụ đó. Mọi bài thí nghiệm đều dùng điện thoại. Phần lớn các dụng cụ khác phục vụ một, hai hoặc ba bài.
:::

| Dụng cụ | Bài thí nghiệm (chương) | Giá ước chừng |
| --- | --- | --- |
| một điện thoại có phyphox | tất cả | điện thoại bạn đang có; phyphox miễn phí |
| một điện thoại thứ hai, để quay phim hoặc ghi số liệu | 12, 13 | mượn một chiếc |
| một thước dây dài từ 3 m trở lên | 1, 2, 10, 11, 12 | 3 đô la Mỹ |
| dây chắc, dài khoảng 3 m | 3, 11, 12 | 1 đô la Mỹ |
| các vật nặng nhỏ: một ống chỉ, đai ốc hoặc vòng đệm | 3, 12 | có sẵn trong nhà |
| một xe đồ chơi và hai ô tô đồ chơi | 3, 5 | 5 đô la Mỹ |
| một tấm ván hoặc một tấm kệ dài khoảng 1 m, làm mặt phẳng nghiêng | 2, 4, 8 | có sẵn trong nhà |
| bi ve và bóng ba loại | 2, 7, 8, 13 | 3 đô la Mỹ |
| một rổ quay rau | 2 | 8 đô la Mỹ |
| giấy lọc cà phê | 4 | 2 đô la Mỹ |
| đất nặn | 5 | 2 đô la Mỹ |
| một cân nhà bếp đọc đến 1 g | 6 | 8 đô la Mỹ |
| dây chun | 6 | 1 đô la Mỹ |
| chai nhựa | 6, 9 | có sẵn trong nhà |
| hộp đồ hộp, và một vật hình vòng như một cuộn băng dính | 8 | có sẵn trong nhà |
| một ghế xoay | 9 | có sẵn trong nhà |
| một cái hộp | 10 | có sẵn trong nhà |
| một mâm xoay đặt trên bàn ăn | 13 | 8 đô la Mỹ |

Nếu mua mọi thứ, bộ dụng cụ tốn khoảng 45 đô la Mỹ. Giá chỉ là ước chừng và thay đổi theo từng nơi. Hãy dùng những gì bạn có: một cái khay trên một bàn tròn có thể làm mâm xoay, và một chồng sách có thể kê một mặt phẳng nghiêng.

## phyphox

phyphox là một ứng dụng miễn phí cho Android và iOS của Đại học RWTH Aachen. Nó đọc các cảm biến của điện thoại: gia tốc kế, con quay hồi chuyển, từ kế, khí áp kế, micrô và định vị vệ tinh. Nó hiện số liệu thành đồ thị trong lúc ghi, và xuất chúng thành một bảng số. Bạn có thể bắt đầu và dừng ghi từ một máy tính trong cùng mạng, để không phải chạm vào điện thoại khi nó đang chuyển động.

Điện thoại lấy mẫu mỗi cảm biến với một tần số phụ thuộc vào điện thoại, thường từ 100 lần mỗi giây trở lên. phyphox hiện tần số của điện thoại bạn. Hãy ghi nó lại trong mỗi bài thí nghiệm, vì nó giới hạn những gì bạn đo được.

## Các trục của điện thoại

Các cảm biến dùng ba trục gắn với điện thoại, như @fig:m1-phone-axes cho thấy. Trục $x$ hướng sang phải màn hình, trục $y$ hướng lên đầu màn hình, và trục $z$ hướng ra khỏi màn hình. Con quay hồi chuyển cho vận tốc góc quanh cùng ba trục đó.

::: figure fig:m1-phone-axes {fig=m1-00-phone-axes width=1.0}
(a) Các trục của cảm biến, gắn với điện thoại. (b) Một điện thoại nằm yên, ngửa mặt trên bàn, đọc khoảng 9,8 m/s² theo $z$, hướng lên. (c) Một điện thoại rơi tự do đọc khoảng không trên mỗi trục. Gia tốc kế không đo gia tốc của điện thoại: nó đo lực đẩy của mọi thứ trừ trọng lực, trên mỗi kilôgam.
:::

Số đọc của gia tốc kế làm phần lớn mọi người ngạc nhiên. Một điện thoại nằm yên trên bàn không có gia tốc, nhưng nó đọc 9,8 m/s² hướng lên. Một điện thoại rơi tự do có gia tốc 9,8 m/s² hướng xuống, nhưng nó đọc không. Cảm biến giữ một khối lượng nhỏ trên các lò xo, và nó đo các lò xo dãn bao nhiêu. Các lò xo dãn khi vỏ máy đẩy khối lượng, còn trọng lực kéo vỏ máy và khối lượng như nhau. Vì vậy cảm biến đo lực tác dụng lên điện thoại từ mọi thứ trừ trọng lực, chia cho khối lượng. Chương 1 dùng điều này trong bài thí nghiệm đầu tiên, Chương 4 giải thích nó bằng phản lực pháp tuyến, và Chương 13 quay lại nó với nguyên lí tương đương.

phyphox có hai công cụ đo gia tốc. "Acceleration with g" (gia tốc có g) hiện số đọc của cảm biến. "Acceleration without g" (gia tốc không có g) trừ đi một ước lượng của trọng lực mà điện thoại tính từ các cảm biến khác. Các bài thí nghiệm dùng công cụ thứ nhất, để bạn biết các con số có nghĩa là gì.

## Quay phim

Một số bài thí nghiệm quay phim một chuyển động và đo các vị trí theo từng khung hình: các ô tô đồ chơi của Chương 5, cuộc đua lăn của Chương 8 và viên bi trên mâm xoay của Chương 13. Tracker, một chương trình miễn phí của dự án Open Source Physics, làm phép đo đó. Hãy quay với điện thoại đặt trên một giá cố định, vuông góc với chuyển động, với một cây thước trong khung hình để làm tỉ lệ. Hãy dùng chế độ quay chậm của điện thoại khi chuyển động nhanh, và ghi lại tốc độ khung hình của nó.

## Trước mỗi bài thí nghiệm

- Lắp ốp cho điện thoại. Làm việc phía trên một cái giường, một ghế sofa hoặc một cái gối khi điện thoại có thể rơi.
- Lưu mỗi bản ghi với ngày, tên bài thí nghiệm và số thứ tự lần đo trong tên tệp.
- Giữ tệp gốc. Phần phân tích bắt đầu từ nó, và một người đọc thứ hai có thể kiểm tra công việc của bạn.
