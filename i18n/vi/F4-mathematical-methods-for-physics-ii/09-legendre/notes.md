---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/notes.md
source_hash: "eeadda07"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Các đa thức này ra đời từ hình dạng Trái Đất. Newton từng lập luận rằng Trái Đất quay thì phình ra ở xích đạo, và câu hỏi là một vật như thế hút ra sao. Legendre xét một vật tròn xoay và một điểm bên ngoài nó. Ông khai triển lực hút theo lũy thừa của tỉ số khoảng cách, và các hệ số chính là các đa thức của @eq:lgd-generating [@legendre1785].
:::

::: note {for=history}
Cũng trong những năm ấy, Laplace đi bước tiếp theo. Ông bỏ trục đối xứng và viết thế bên ngoài một vật bất kì thành tổng các hình cũng xoay quanh trục, tức các hàm điều hòa cầu của nửa sau chương này. Dạng đóng của @eq:lgd-rodrigues có muộn hơn, trong luận án tiến sĩ của Olinde Rodrigues, in năm 1816 [@rodrigues1816]. Ngày nay Rodrigues được biết đến nhiều hơn với tư cách nhà ngân hàng đã góp vốn cho những tuyến đường sắt đầu tiên của Pháp.
:::

## Đi tiếp đến đâu

Chương 10 làm cho hình trụ điều mà chương này làm cho hình cầu, với các hàm Bessel thay cho lũy thừa của $r$. Ở Q1, phần góc của nguyên tử hiđrô là một hàm điều hòa cầu, và nhãn $\ell$ của chương này trở thành số lượng tử mômen động lượng. Mômen lưỡng cực và mômen tứ cực mô tả phân tử và hạt nhân. Khai triển đa cực cũng tách trường ở xa của ăngten, và phương pháp đa cực nhanh dùng nó để cộng lực giữa hàng triệu điện tích trên máy tính.

## Dữ liệu

Các hệ số của phần mở đầu lấy từ IGRF-14 [@beggan2026], lưu trong `data/F4/igrf14` cùng nguồn, giấy phép và mã kiểm tra. Điện trường lúc trời quang, khoảng \qty{100}{V/m} gần mặt đất, là giá trị làm tròn; nó thay đổi theo thời tiết và theo giờ, và có thể đảo chiều dưới đám mây dông. Mômen của nam châm trong @exr:lgd-magnet-phone, \qty{0.1}{A.m^2}, là mômen của \qty{0.1}{cm^3} nam châm neođim, từ hóa tới khoảng \qty{1e6}{A/m}. Một thanh dài \qty{2.5}{cm} và dày \qty{2}{mm} có thể tích ấy, và hai cực cách nhau khoảng \qty{2}{cm}, đúng như câu (d) giả thiết. Từ trường Trái Đất ở Hà Nội, \qty{46}{\mu T}, được làm tròn từ cùng mô hình đó.

## Các sách khác

Boas [@boas2006, Chương 12 và 13] trình bày các đa thức Legendre, hàm sinh của chúng và phương trình Laplace trong hình cầu, với nhiều bài giải mẫu. Riley, Hobson và Bence [@riley2006, Chương 18 và 21] trình bày các hàm Legendre và phép tách biến trong tọa độ cầu. Arfken, Weber và Harris [@arfken2013, Chương 15] trình bày đầy đủ các hàm Legendre, cùng các hệ thức truy hồi và chuẩn của chúng. Griffiths [@griffiths2017, Chương 3] giải bài toán quả cầu trong điện trường đều và khai triển thế theo các đa cực ở mức của chương này. Jackson [@jackson1999, Chương 3 và 4] đi xa hơn, tới điện tích ảnh trong hình cầu và các đa cực của một phân bố điện tích bất kì. math3:N23 cho các chứng minh.
