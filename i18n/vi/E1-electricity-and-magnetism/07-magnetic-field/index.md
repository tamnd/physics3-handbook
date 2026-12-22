---
title: Từ trường
source: content/E1-electricity-and-magnetism/07-magnetic-field/index.md
source_hash: "6169e7a6"
translator: agent
reviewed_by: ""
---

::: figure fig:mag-opening {fig=e1-07-opening width=1}
(a) Thí nghiệm của Oersted năm 1820, nhìn từ trên xuống. Một sợi dây chạy theo hướng bắc nam, nằm phía trên một kim la bàn. Khi không có dòng điện, kim nằm ngay dưới sợi dây. Khi một cục pin cho dòng điện $I$ chạy qua dây, kim quay lệch ra khỏi sợi dây. (b) Cùng loại lực đó ở quy mô lớn, không theo tỉ lệ. Các hạt mang điện từ Mặt Trời chuyển động theo đường xoắn ốc dọc theo các đường sức từ của Trái Đất, vẽ bằng màu nhấn, và đi vào không khí ở gần các cực từ. Ở đó chúng tạo ra cực quang, một vòng sáng quanh mỗi cực.
:::

Năm 1820, Hans Christian Oersted, một giáo sư vật lí ở Copenhagen, đặt một sợi dây phía trên một kim la bàn và song song với kim, rồi nối hai đầu dây với một cục pin. Kim quay lệch khỏi hướng bắc và đứng ở một góc lớn so với sợi dây (@fig:mag-opening). Khi ông đặt sợi dây ở dưới kim, kim quay theo chiều ngược lại. Khi ông cho dòng điện chạy theo chiều ngược lại, kim lại quay theo chiều ngược lại. Một cái kim bằng đồng thau hay bằng thuỷ tinh thì không chuyển động. Những tấm thuỷ tinh, gỗ, kim loại hay đá, hoặc một lớp nước, đặt giữa sợi dây và kim không làm mất hiệu ứng này. Oersted mô tả tất cả những điều đó trong một bài báo ngắn bằng tiếng Latinh, mà ông gửi tới các nhà khoa học ở châu Âu vào tháng 7 năm 1820 [@oersted1820]. Trước bài báo đó, điện và từ là hai môn học tách biệt. Chỉ trong vài tháng, Ampère, Biot và Savart ở Paris đã tìm ra các định luật của lực mà dòng điện tác dụng lên nam châm và lên các dòng điện khác.

Cực quang là cùng một hiện tượng vật lí đó ở kích thước của cả hành tinh. Các electron và proton nhanh đến từ Mặt Trời. Từ trường của Trái Đất uốn cong đường đi của chúng thành những đường xoắn ốc quanh các đường sức từ, và các đường sức dẫn chúng xuống không khí ở gần hai cực từ, nơi chúng làm cho không khí phát sáng.

Chương này hỏi: một từ trường làm gì? Nó không đẩy một điện tích đứng yên. Nó đẩy một điện tích chuyển động, theo phương vuông góc với chuyển động, nên nó uốn cong đường đi nhưng không bao giờ làm thay đổi tốc độ. Một sợi dây có dòng điện là một dòng các điện tích chuyển động, nên nó cũng chịu một lực, và một vòng dây chịu một mômen lực làm nó quay. Mômen lực này làm quay cái kim của Oersted và trục của mọi động cơ điện. Sau đó Chương 8 đặt câu hỏi theo chiều ngược lại: một dòng điện tạo ra từ trường như thế nào?

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa từ trường bằng lực tác dụng lên một điện tích chuyển động, và tính lực $q\mathbf{v}\times\mathbf{B}$ cả về độ lớn lẫn hướng;
- tính đường tròn hoặc đường xoắn ốc của một điện tích trong từ trường đều, cùng bán kính và chu kì của nó, và giải thích bộ lọc vận tốc, khối phổ kế và cyclotron;
- tính lực tác dụng lên một sợi dây có dòng điện, và chứng tỏ rằng một vòng dây kín trong từ trường đều không chịu hợp lực nào;
- tính mômen lực tác dụng lên một vòng dây và mômen lưỡng cực từ của nó, và giải thích động cơ điện;
- giải thích hiệu ứng Hall, và dùng nó để tìm dấu và số hạt tải điện trên một đơn vị thể tích;
- đo từ trường của Trái Đất và góc từ khuynh của nó bằng một chiếc điện thoại, và so sánh kết quả với mô hình từ trường cho nơi bạn ở.

## Bạn đã sẵn sàng chưa?

::: check chk:mag-ready
1. Tính các tích có hướng $(2, 0, 0) \times (0, 3, 0)$ và $(0, 1, 0) \times (0, 0, 1)$. Hai vectơ có độ dài 2 và 3 hợp với nhau một góc $30^\circ$. Tích có hướng của chúng có độ dài bao nhiêu? math3:A1, Chương 1, trình bày tích có hướng.
2. Một quả bóng khối lượng \qty{0.20}{kg} chuyển động trên một đường tròn bán kính \qty{0.50}{m} với tốc độ không đổi \qty{3.0}{m/s}. Tìm độ lớn và hướng của gia tốc của nó và của hợp lực tác dụng lên nó. Nếu bạn chưa chắc, hãy đọc lại M1, Chương 2, về chuyển động tròn.
3. Một proton bắt đầu từ trạng thái nghỉ và đi qua một hiệu điện thế \qty{1000}{V}. Tìm động năng của nó theo electronvôn và theo jun, và tốc độ của nó. Chương 4 trình bày electronvôn.
4. Một dòng điện \qty{2.0}{A} chạy trong một sợi dây trong một phút. Có bao nhiêu điện tích đi qua một điểm của sợi dây, và lượng đó ứng với bao nhiêu electron? Một dòng điện một ampe mang một culông mỗi giây (Chương 6).
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:mag-predict {fig=e1-07-predict width=0.7}
Một proton chuyển động sang phải và đi vào một vùng có từ trường đều $\mathbf{B}$. Các dấu chữ thập cho biết $\mathbf{B}$ hướng vào trong trang giấy. Một proton thứ hai đi vào tại cùng điểm đó với tốc độ gấp đôi.
:::

@fig:mag-predict cho thấy một proton đi vào một vùng có từ trường đều. Hãy viết ra câu trả lời của bạn trước khi đọc tiếp. Ở trong từ trường, tốc độ của proton tăng, giảm hay giữ nguyên? Đường đi của nó cong lên, cong xuống hay vẫn thẳng? Một proton thứ hai đi vào tại cùng điểm đó với tốc độ gấp đôi. Đường đi của nó cong nhiều hơn hay ít hơn đường đi của proton thứ nhất? Nó cần nhiều thời gian hơn, ít thời gian hơn hay cùng một thời gian để quay được nửa vòng tròn? @sec:mag-motion trả lời cả bốn câu hỏi này.
