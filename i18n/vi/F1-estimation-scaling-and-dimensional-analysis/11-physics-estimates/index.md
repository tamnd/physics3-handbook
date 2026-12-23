---
title: Ước lượng bằng vật lí
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/index.md
source_hash: "69c03716"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:phe-opening {fig=f1-11-opening width=1}
Ngọn núi cao nhất của năm thiên thể trong hệ Mặt Trời, vẽ theo cùng một thang độ cao, từ chân đến đỉnh. Dải màu xanh ở Trái Đất là biển, phủ 6 km phía dưới của Mauna Kea. Dưới mỗi ngọn núi là gia tốc trọng trường ở bề mặt thiên thể của nó. Các bề rộng không theo thang.
:::

Đỉnh Everest cao 8,8 km so với mực nước biển, còn Mauna Kea cao 10,2 km tính từ đáy đại dương. Olympus Mons trên Sao Hỏa cao khoảng 22 km tính từ chân. @fig:phe-opening đặt các ngọn núi cao nhất của năm thiên thể cạnh nhau. Hai ngọn cao nhất nằm trên Sao Hỏa và Io, nơi trọng trường chưa bằng một nửa trọng trường của chúng ta. Nhưng trọng trường của Mặt Trăng còn yếu hơn, và ngọn núi cao nhất của nó lại thấp hơn ngọn núi cao nhất của Trái Đất. Các giọt nước trên mặt bàn cho thấy một giới hạn cùng loại: giọt nhỏ giữ dạng tròn, còn giọt lớn loang thành vũng dẹt. Trọng trường có quyết định độ cao của ngọn núi cao nhất không, và nếu có thì tại sao Mặt Trăng không có ngọn núi như vậy?

Mỗi câu trả lời đến từ sự cân bằng của hai hiệu ứng, và mỗi sự cân bằng cho một kích thước. Một ngọn núi cao đến mức đá của nó còn chịu được. Một giọt giữ dạng tròn khi sức căng mặt ngoài của nó còn mạnh hơn trọng lượng. Một nguyên tử nhỏ đến mức vật lí lượng tử cho phép electron. Trong mỗi trường hợp, bạn viết ra hai hiệu ứng, cho chúng bằng nhau và giải ra kích thước. Kết quả có đúng bậc độ lớn, và thường đúng trong phạm vi hệ số hai. Nhà vật lí Victor Weisskopf đã tìm theo cách này kích thước của nguyên tử, năng lượng của chất rắn và độ cao của núi [@weisskopf1975].

Chương này dùng các công cụ của tập sách cho vật lí thật. Bạn dùng các bậc độ lớn của Chương 2, các nhóm của Chương 5 và các định luật tỉ lệ của Chương 7. Sức căng mặt ngoài và độ dài mao dẫn lấy từ B1, còn nguyên lí bất định lấy từ Chương 2. Math 3.0 cho các bất đẳng thức và các cận, cùng các hàm lũy thừa, trong math3:N1.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng độ dài mao dẫn để nói khi nào sức căng mặt ngoài hay trọng lực thắng, với giọt, côn trùng và vũng nước, và tính số Bond;
- ước lượng ngọn núi cao nhất trên một hành tinh từ độ bền của đá và gia tốc trọng trường ở bề mặt, và kiểm tra $h \propto 1/g$ trên các hành tinh;
- ước lượng khoảng cách giữa các nguyên tử, khối lượng riêng và độ cứng của chất rắn từ các hằng số vật lí, theo phương pháp của Weisskopf;
- ước lượng năng lượng trong thức ăn, trong một pin, một ô tô và Mặt Trời, và so sánh chúng trên một thang;
- cân các giọt từ một ống nhỏ giọt và so sánh khối lượng của chúng với ước lượng từ độ dài mao dẫn.

## Bạn đã sẵn sàng chưa?

Chương này dùng áp suất, lực căng mặt ngoài và nguyên lí bất định. Hãy thử các câu hỏi. Nếu một đáp số sai, hãy đọc lại @sec:oom-natural-scales và chương của B1 về nước ở các thang nhỏ.

::: check chk:phe-ready
1. Một cột nước cao 10 m. Hãy tìm áp suất ở đáy của nó, phần cao hơn áp suất không khí, với $g = \qty{9.8}{m/s^2}$.
2. Một màng xà phòng kéo một sợi dây dài 5 cm với một lực 3 mN. Màng có hai mặt. Hãy tìm sức căng mặt ngoài của nó.
3. Một electron bị giữ trong một vùng 0,1 nm. Hãy tìm bậc độ lớn của động lượng của nó từ $p \approx \hbar/r$.
:::

## Dự đoán

Một giọt nước treo ở đầu một ống nhỏ giọt có miệng rộng 2 mm, rồi rơi. Hãy đoán khối lượng của nó: khoảng 0,5 mg, khoảng 50 mg hay khoảng 5 g? @sec:phe-capillary cho câu trả lời.
