---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/notes.md
source_hash: "5d0f275f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Gabriel Lamé đến với tọa độ cong từ dòng nhiệt dừng trong các vật có hình dạng cong, và gom các phương pháp của mình trong một cuốn sách bài giảng năm 1859 [@lame1859]. Cuốn sách viết phép chuyển từ $x$, $y$, $z$ sang các tọa độ trực giao bất kì, rồi chuyển động của một điểm trong các tọa độ đó, dẫn tới lí thuyết chuyển động tương đối của Coriolis, rồi nhiệt độ dừng trong các vật hình cầu và các hình khác, và cuối cùng là các phương trình đàn hồi, với các thành hình cầu và hình trụ làm ví dụ. Công cụ chính của ông, "tham số vi phân" của một tọa độ, là độ thay đổi của tọa độ trên một đơn vị độ dài, nghịch đảo của hệ số tỉ lệ của @sec:crv-scale-factors; các hệ số tỉ lệ $h_i$ thường được gọi là các hệ số Lamé theo tên ông. Định thức của các đạo hàm riêng, có giá trị $r^2\sin\theta$ là thừa số của phần tử thể tích cầu, là của Carl Gustav Jacob Jacobi năm 1841 [@jacobi1841].
:::

## Đi tiếp đến đâu

Các toán tử của chương này trở lại mỗi khi một trường có hình dạng tròn. Chương 8 ghép các hộp cong nhỏ thành những hộp lớn, và thông lượng của $\nabla(1/r)$ ra khỏi một mặt cầu trở thành định lí divergence áp dụng cho một nguồn điểm. Trong @sec:crv-earth-field, thế của một nam châm nhỏ trở thành trường của Trái Đất, và @lab:crv-field-here đo nó bằng một chiếc điện thoại. Ngoài tập này, E1 tính divergence của điện trường trong tọa độ cầu và điện dung của các hình trụ đồng trục, và F4 đề cập đến phép tách biến và các hàm đặc biệt mà nó mang lại.

## Dữ liệu

Mô hình Từ trường Thế giới năm 2025, do NOAA và Cơ quan Khảo sát Địa chất Anh xây dựng, có hiệu lực từ thời điểm 2025,0 đến 2030,0 và cho trường chính của lõi dưới dạng 168 hệ số tới bậc 12, mỗi hệ số cùng với tốc độ thay đổi của nó [@chulliat2025]. Nó bỏ qua trường của vỏ Trái Đất và của các dòng điện phía trên Trái Đất. Bộ dữ liệu `wmm2025` chứa các hệ số và một chương trình kiểm tra các tổng của nó với các giá trị kiểm thử của mô hình.

## Các sách khác

Boas [@boas2006, Chương 10] rút ra các hệ số tỉ lệ và các toán tử trong tọa độ cong trực giao. Griffiths [@griffiths2017, Chương 1] cho các toán tử trong tọa độ cầu và tọa độ trụ ở dạng mà vật lí dùng, với phép rút ra trong một phụ lục. Riley, Hobson và Bence [@riley2006, Chương 10] trình bày tọa độ trụ, tọa độ cầu và tọa độ cong tổng quát.
