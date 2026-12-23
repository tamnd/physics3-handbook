---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/10-matrices/notes.md
source_hash: "d98cd88d"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phép khử đã có từ lâu. Cuốn sách Trung Hoa *Cửu chương toán thuật*, viết cách đây khoảng hai nghìn năm, giải các hệ ba phương trình bằng các que tính bày trên một mặt bàn, từng cột một, theo thứ tự của @sec:mtx-elimination. Năm 1750, Gabriel Cramer in quy tắc của ông cho các ẩn dưới dạng tỉ số của các định thức, trong một cuốn sách về các đường cong. Năm 1805, Adrien-Marie Legendre đưa ra phương pháp bình phương tối thiểu để khớp quỹ đạo của các sao chổi. Carl Friedrich Gauss viết vào năm 1809 rằng ông đã dùng phương pháp này từ năm 1795. Năm 1810, ông giải hệ phương trình chuẩn cho quỹ đạo của tiểu hành tinh Pallas bằng phép khử mà nay mang tên ông. Năm 1845, Gustav Kirchhoff, khi đó là một sinh viên 21 tuổi ở Königsberg, phát biểu hai quy tắc của một mạch điện [@kirchhoff1845]. James Joseph Sylvester đặt tên cho ma trận vào năm 1850, và Arthur Cayley đưa ra tích của các ma trận vào năm 1858. Năm 1948, Alan Turing nghiên cứu sai số làm tròn của phép khử trên những máy tính đầu tiên, và ông đặt tên cho số điều kiện. Năm 1958, Charles David Keeling bắt đầu đo khí cacbon điôxit ở Mauna Loa, và chuỗi số liệu của @sec:mtx-structures bắt đầu từ công trình của ông [@keeling1976].
:::

## Đi tiếp về đâu

Chương 11 hỏi những vectơ nào chỉ bị ma trận kéo giãn mà không bị quay, $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$. Đó là các vectơ riêng, và chúng cho các dao động riêng của những vật nối với nhau bằng lò xo và của một tòa tháp. Các hệ số kéo giãn của @sec:mtx-ill-conditioned tính được từ các trị riêng của $\mathsf{A}^\mathsf{T}\mathsf{A}$, và với một ma trận đối xứng thì từ các trị riêng của $\mathsf{A}$. Bài thực hành của Chương 13 khớp một mô hình với hiệu điện thế của một mạch điện bằng phương pháp bình phương tối thiểu, như trong @sec:mtx-structures. Ngoài tập này, E1 dùng quy tắc vòng cho các mạch điện có nhiều mạch vòng, và một giáo trình cơ học dùng các ma trận quay cho một vật rắn.

## Máy tính giải một mạch điện lớn như thế nào

Một chương trình thiết kế vi mạch giải mạch điện trước khi có ai chế tạo nó. Chương trình SPICE, viết tại Berkeley vào đầu những năm 1970, đặt ra phương pháp mà phần lớn các chương trình như vậy vẫn dùng. Nó viết một phương trình cho mỗi nút, với các điện thế là các ẩn, và nhận được một ma trận có hàng triệu hàng. Gần như mọi phần tử đều bằng không, vì mỗi nút chỉ nối một vài linh kiện. Chương trình chỉ lưu các phần tử khác không, và nó chọn thứ tự của phép khử sao cho ít phần tử mới xuất hiện. Một điốt hay một tranzito làm các phương trình trở thành phi tuyến. Khi đó chương trình đoán các điện thế, viết hệ phương trình tuyến tính của các thay đổi nhỏ, giải nó, và lặp lại cho tới khi các thay đổi đủ nhỏ.

## Các sách khác

Strang [@strang2016] dạy đại số tuyến tính xuất phát từ các cột của một ma trận, như trong @sec:mtx-matrices, với nhiều ví dụ từ mạng điện và phép khớp. Boas [@boas2006, Chapter 3] và Riley, Hobson và Bence [@riley2006, Chapter 8] trình bày ma trận, định thức và hệ phương trình tuyến tính cho các ngành khoa học vật lí, với nhiều bài tập. Trefethen và Bau [@trefethen1997] giải thích máy tính giải một hệ phương trình tuyến tính như thế nào, với chọn trụ và số điều kiện được trình bày chi tiết. Horowitz và Hill [@horowitz2015, Chapter 1] trình bày mạng điện trở từ góc nhìn của phòng thí nghiệm. Chuỗi số liệu khí cacbon điôxit của @sec:mtx-structures lấy từ Phòng thí nghiệm Giám sát Toàn cầu của NOAA [@noaagml2026].
