---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/notes.md
source_hash: "f334d419"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Gabriel Lamé tìm ra tọa độ cong khi nghiên cứu dòng nhiệt dừng trong các vật có hình dạng cong. Năm 1859 ông tập hợp các phương pháp của mình trong một cuốn sách bài giảng [@lame1859]. Cuốn sách bắt đầu với phép chuyển từ $x$, $y$, $z$ sang tọa độ trực giao bất kì. Tiếp theo là chuyển động của một điểm trong các tọa độ đó, dẫn tới lí thuyết chuyển động tương đối của Coriolis. Sau đó là nhiệt độ dừng trong các vật hình cầu và các vật có hình khác. Phần cuối dành cho lí thuyết đàn hồi, với các thành hình cầu và hình trụ làm ví dụ. Công cụ chính của ông là "tham số vi phân" của một tọa độ, tức là độ thay đổi của tọa độ trên một đơn vị chiều dài. Đó là nghịch đảo của hệ số tỉ lệ trong @sec:crv-scale-factors, và các hệ số tỉ lệ $h_i$ thường được gọi là hệ số Lamé theo tên ông. Định thức của các đạo hàm riêng, có giá trị $r^2\sin\theta$ là thừa số của phần tử thể tích cầu, là của Carl Gustav Jacob Jacobi năm 1841 [@jacobi1841].
:::

## Đi tiếp về đâu

Bạn sẽ cần các toán tử của chương này mỗi khi một trường có dạng tròn. Trong chương này, chúng đã đưa bạn từ thế của một nam châm nhỏ tới trường của Trái Đất (@sec:crv-earth-field), và bạn đã đo trường đó bằng điện thoại (@lab:crv-field-here). Thông lượng của $\nabla(1/r)$ ra khỏi một mặt cầu chính là định lí divergence của Chương 8, áp dụng cho một nguồn điểm. Trong E1 bạn sẽ tính divergence của điện trường trong tọa độ cầu và điện dung của hai hình trụ đồng trục. F4 trình bày phép tách biến và những hàm đặc biệt xuất hiện từ đó.

## Dữ liệu

Mô hình Từ trường Thế giới năm 2025, do NOAA và Cơ quan Khảo sát Địa chất Anh xây dựng, có hiệu lực từ thời điểm 2025,0 đến 2030,0 và cho trường chính sinh ra trong lõi dưới dạng 168 hệ số tới bậc 12, mỗi hệ số kèm theo tốc độ thay đổi [@chulliat2025]. Mô hình không tính trường của vỏ Trái Đất và trường của các dòng điện phía trên Trái Đất. Bộ dữ liệu `wmm2025` chứa các hệ số và một chương trình đối chiếu các tổng tính được với các giá trị kiểm thử của mô hình.

## Các sách khác

Boas [@boas2006, Chương 10] rút ra các hệ số tỉ lệ và các toán tử trong tọa độ cong trực giao. Griffiths [@griffiths2017, Chương 1] cho các toán tử trong tọa độ cầu và tọa độ trụ ở dạng mà vật lí dùng, còn cách rút ra thì nằm trong một phụ lục. Riley, Hobson và Bence [@riley2006, Chương 10] trình bày tọa độ trụ, tọa độ cầu và tọa độ cong tổng quát.
