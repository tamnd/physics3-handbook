---
title: Ghi chú
source: content/E2-electronics/05-operational-amplifiers/notes.md
source_hash: "df3332e6"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Tháng 8 năm 1927, Harold Black, một kĩ sư ở Bell Labs, đang đi phà qua sông Hudson để tới chỗ làm. Các bộ khuếch đại của những đường dây điện thoại dài là bài toán của ông: đèn điện tử của chúng bị trôi, và mỗi bộ lại làm méo cuộc gọi thêm một chút. Trên một trang báo New York Times, ông phác ra cách chữa. Hãy làm một bộ khuếch đại có hệ số khuếch đại lớn hơn nhiều so với mức cần, rồi đưa một phần đầu ra của nó, lộn ngược, trở về đầu vào. Khi đó hệ số khuếch đại chỉ còn phụ thuộc vào mạch hồi tiếp. Cơ quan sáng chế hoài nghi điều đó suốt nhiều năm, và bài báo của ông ra đời năm 1934 [@black1934]. Trong Chiến tranh thế giới thứ hai, các bộ khuếch đại đèn điện tử có hồi tiếp tính toán đường ngắm cho pháo phòng không. Năm 1947, John Ragazzini và các đồng nghiệp ở Columbia đặt tên cho loại bộ khuếch đại ấy là bộ khuếch đại thuật toán [@ragazzini1947]. Nó thực hiện các phép toán của một máy tính tương tự: cộng, tích phân và vi phân. George Philbrick bán chiếc đầu tiên như một linh kiện vào năm 1952, gồm hai đèn điện tử trên một đế tám chân. Năm 1964, kĩ sư công nghệ Dave Talbert và nhà thiết kế Bob Widlar ở Fairchild làm ra µA702, một bộ khuếch đại thuật toán trên một chip silic. Chiếc kế tiếp của họ năm 1965, µA709, tạo ra một thị trường lớn cho các vi mạch tương tự. Chiếc µA741 năm 1968 của Dave Fullagar thêm một tụ điện bên trong, giúp nó ổn định ngay cả khi làm bộ lặp điện áp, và đến nay nó vẫn được sản xuất. Năm 1955, R. P. Sallen và E. L. Key làm việc ở Phòng thí nghiệm Lincoln của MIT. Hai người chỉ ra cách dùng điện trở, tụ điện và một bộ khuếch đại có hệ số khuếch đại nhỏ để làm các bộ lọc có sườn dốc ở tần số thấp mà không cần cuộn cảm [@sallen1955]. MCP6002 của chương này, một cặp bộ khuếch đại thuật toán trong tám chân, giá chưa tới một euro.
:::

## Đi tiếp về đâu

Tích hệ số khuếch đại và dải thông cùng tốc độ biến thiên của chương này là những dấu hiệu đầu tiên cho thấy vòng hồi tiếp có giới hạn. Chương 6 tháo rời vòng hồi tiếp. Nó cho thấy vì sao một vòng có thể dao động ngân hay tự dao động, như bộ khuếch đại xuyên trở khi thiếu tụ, và dùng hồi tiếp dương cho các mạch dao động và bộ so sánh. Chương 7 lắp một bộ khuếch đại có hệ số khuếch đại 1000 từ hai bộ khuếch đại thuật toán, để nghe nhiễu của một điện trở và đo hằng số Boltzmann. Chương 9 đặt một bộ lọc trước bộ chuyển đổi. Chương 11 lắp một bộ khuếch đại khoá pha (lock-in) quanh một bộ khuếch đại xuyên trở và một điốt quang, để kéo một tín hiệu ánh sáng ra khỏi nhiễu.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 4] dựng các mạch dùng bộ khuếch đại thuật toán từ hai quy tắc vàng, như chương này. Hai ông thêm một danh sách dài các trường hợp thực tế và những cái bẫy của linh kiện thật. Sedra và Smith [@sedra2015, Chương 2] suy ra từng cấu hình với hệ số khuếch đại vòng hở hữu hạn, và trình bày đầy đủ bộ khuếch đại hiệu cùng bộ khuếch đại đo lường. Với các bộ lọc tích cực bậc cao, và với điện áp lệch và sự trôi của linh kiện thật, Horowitz và Hill dành hẳn những chương riêng [@horowitz2015, Chương 5 và 6].
