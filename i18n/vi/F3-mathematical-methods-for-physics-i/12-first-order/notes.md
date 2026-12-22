---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/12-first-order/notes.md
source_hash: "1fb76101"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Isaac Newton công bố quy tắc làm nguội của mình năm 1701, trong một bài báo ngắn bằng tiếng Latin của Philosophical Transactions không ghi tên tác giả [@newton1701]. Mục đích của nó là một thang nhiệt độ vượt ra ngoài phạm vi của các nhiệt kế thời đó, lên tới một đống than hồng. Newton nung một miếng sắt, đặt nó trong một luồng gió đều, và đo thời gian nó nguội qua các điểm nóng chảy của vài kim loại và hợp kim. Ông coi nhiệt lượng mà miếng sắt mất trong những khoảng thời gian bằng nhau tỉ lệ với phần nhiệt của nó vượt trên không khí, để những khoảng thời gian nguội bằng nhau có nghĩa là những tỉ số bằng nhau của phần vượt, và các thời gian cho các mức nhiệt cao. Leonhard Euler đưa ra phương pháp các bước nhỏ trong tập đầu tiên của cuốn phép tính tích phân của ông năm 1768 [@euler1768], trong chương về tích phân gần đúng các phương trình vi phân: trên mỗi khoảng ngắn tốc độ được giữ ở giá trị đầu khoảng, và các bước được nối với nhau.
:::

## Đi tiếp đến đâu

Các phương trình của chương này quay lại như các phần cấp một của những bài toán lớn hơn. Chương 13 giải các phương trình cấp hai, lò xo có tắt dần và mạch RLC, với cùng cách chia thành trạng thái ổn định và phần quá độ và cùng hàm mũ, giờ với một tốc độ phức. Chương 11 biến các phương trình chuyển động liên kết của nhiều vật thành các mode chuẩn độc lập nhờ các vectơ riêng của một ma trận. Ngoài tập này, định luật làm nguội là khởi đầu của lí thuyết dòng nhiệt trong T1 Vật lí nhiệt, mạch RC là khởi đầu của các mạch điện trong E1 Điện học và từ học, và định luật phân rã là khởi đầu của vật lí hạt nhân trong H1 Vật lí hạt nhân và hạt cơ bản; F5 Vật lí tính toán xét các phương pháp giải bằng máy tính, sự làm tròn của chúng và các phương trình cứng của @exr:fod-stable.

## Dữ liệu

Khí quyển Chuẩn Hoa Kỳ năm 1976 [@ussa1976] cố định nhiệt độ của không khí thành một đường gấp khúc theo độ cao tới \qty{86}{km}, và cho áp suất và khối lượng riêng từ trọng lượng của không khí phía trên. Bộ dữ liệu `ussa1976` chứa các giá trị của nó cho mỗi kilômét, được tính từ các hằng số định nghĩa của khí quyển chuẩn và được kiểm tra với các bảng in của nó. @ex:fod-half-pressure và @exr:fod-troposphere dùng nó.

## Các sách khác

Boas [@boas2006, Chapter 8] giải các phương trình cấp một tách biến và tuyến tính, với nhiều bài tập từ vật lí. Riley, Hobson và Bence [@riley2006, Chapter 14] xét các phương trình cấp một sâu hơn, và [@riley2006, Chapter 27] cho các phương pháp số để giải chúng. Krane [@krane1988, Chapter 6] xét sự phân rã phóng xạ, với các chuỗi phân rã cần đến phương trình tuyến tính có nguồn.
