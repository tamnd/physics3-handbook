---
title: Ghi chú
source: content/E2-electronics/05-operational-amplifiers/notes.md
source_hash: "c2afcd2e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Tháng 8 năm 1927, Harold Black, một kĩ sư ở Bell Labs, đang đi phà qua sông Hudson để tới chỗ làm. Các bộ khuếch đại của những đường dây điện thoại dài là bài toán của ông: đèn điện tử của chúng bị trôi, và mỗi bộ lại làm méo cuộc gọi thêm một chút. Trên một trang báo New York Times, ông phác ra cách chữa. Hãy làm một bộ khuếch đại có hệ số khuếch đại lớn hơn nhiều so với mức cần, rồi đưa một phần đầu ra của nó, lộn ngược, trở về đầu vào. Khi đó hệ số khuếch đại chỉ còn phụ thuộc vào mạch hồi tiếp. Cơ quan sáng chế hoài nghi điều đó suốt nhiều năm, và bài báo của ông ra đời năm 1934 [@black1934]. Trong Chiến tranh thế giới thứ hai, các bộ khuếch đại đèn điện tử có hồi tiếp tính toán đường ngắm cho pháo phòng không. Năm 1947, John Ragazzini và các đồng nghiệp ở Columbia đặt tên cho loại bộ khuếch đại ấy là bộ khuếch đại thuật toán [@ragazzini1947]. Nó thực hiện các phép toán của một máy tính tương tự: cộng, tích phân và vi phân. George Philbrick bán chiếc đầu tiên như một linh kiện vào năm 1952, gồm hai đèn điện tử trên một đế tám chân. Năm 1964, Bob Widlar và Dave Talbert ở Fairchild đặt cả một bộ khuếch đại thuật toán lên một chip silic, chiếc µA702. Chiếc kế tiếp năm 1965, µA709, là chiếc đầu tiên bán được với số lượng lớn. Chiếc µA741 năm 1968 của Dave Fullagar thêm một tụ điện bên trong, giúp nó ổn định ngay cả khi làm bộ lặp điện áp, và đến nay nó vẫn được sản xuất. MCP6002 của chương này, một cặp bộ khuếch đại thuật toán trong tám chân, giá chưa tới một euro.
:::

## Đi tiếp về đâu

Nửa sau của chương đặt một tụ điện vào đường hồi tiếp, để làm mạch tích phân và bộ lọc tích cực. Sau đó nó đọc các giới hạn của một bộ khuếch đại thuật toán thật từ bảng thông số. Hệ số khuếch đại giảm theo tần số, đầu ra có một tốc độ tối đa, còn các đầu vào có điện áp lệch và dòng phân cực. Chương kết thúc bằng một bài thực hành về mạch tích phân. Chương 6 tháo rời vòng hồi tiếp. Nó cho thấy vì sao một vòng có thể dao động ngân hay tự dao động, như bộ khuếch đại xuyên trở khi thiếu tụ, và dùng hồi tiếp dương cho các mạch dao động và mạch so sánh. Chương 7 lắp một bộ khuếch đại có hệ số khuếch đại 1000 từ hai bộ khuếch đại thuật toán, để nghe nhiễu của một điện trở và đo hằng số Boltzmann. Chương 9 đặt một bộ lọc trước bộ chuyển đổi. Chương 11 lắp một bộ khuếch đại khoá pha (lock-in) quanh một bộ khuếch đại xuyên trở và một điốt quang, để kéo một tín hiệu ánh sáng ra khỏi nhiễu.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 4] dựng các mạch dùng bộ khuếch đại thuật toán từ hai quy tắc vàng, như chương này. Hai ông thêm một danh sách dài các trường hợp thực tế và những cái bẫy của linh kiện thật. Sedra và Smith [@sedra2015, Chương 2] suy ra từng cấu hình với hệ số khuếch đại vòng hở hữu hạn, và trình bày đầy đủ bộ khuếch đại hiệu cùng bộ khuếch đại đo lường.
