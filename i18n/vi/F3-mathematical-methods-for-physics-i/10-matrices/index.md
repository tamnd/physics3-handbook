---
title: Ma trận và hệ phương trình tuyến tính
source: content/F3-mathematical-methods-for-physics-i/10-matrices/index.md
source_hash: "ab70db43"
translator: agent
reviewed_by: ""
---

::: figure fig:mtx-opening {fig=f3-10-opening width=1 interactive=circuit-solver}
Một mạng điện gồm tám điện trở và một nguồn \qty{9.0}{V}, với năm mạch vòng. (a) Sơ đồ mạch. Các điện trở tính bằng kΩ, và mỗi mạch vòng có dòng điện vòng của nó, từ $I_1$ tới $I_5$ (mũi tên màu nhấn). (b) Độ lớn của dòng điện trong mỗi điện trở, lấy từ nghiệm của hệ năm phương trình. Dòng điện trong $R_8$ nhỏ hơn \qty{0.2}{mA}.
:::

Bạn lắp mạng điện của @fig:mtx-opening trên một bảng mạch thử: tám điện trở, một nguồn và nhiều dây nối. Một đồng hồ vạn năng có thể đo từng dòng điện, nhưng trước hết bạn muốn biết nó sẽ chỉ bao nhiêu. Mỗi mạch vòng cho một phương trình, và mỗi phương trình chứa các dòng điện của những mạch vòng kề bên. Làm thế nào để tìm mọi dòng điện cùng một lúc mà không bị rối?

Mỗi quy tắc của mạch cho một phương trình tuyến tính: một tổng của các dòng điện chưa biết, mỗi dòng nhân với một điện trở, bằng một hiệu điện thế. Năm mạch vòng cho năm phương trình như vậy với năm ẩn. Một hệ loại này xuất hiện khắp nơi trong vật lí. Các lực trong các thanh của một cây cầu, đường thẳng đi qua một tập điểm dữ liệu và phép đổi trục trong không gian đều cho các hệ phương trình tuyến tính. Chương này viết một hệ như vậy trên một dòng, $\mathsf{A}\mathbf{x} = \mathbf{b}$, và giải nó.

Bảng $\mathsf{A}$ của các số đứng trước các ẩn là một ma trận. Bạn giải hệ bằng phép khử, bằng tay khi có ba ẩn và bằng một chương trình máy tính khi có nhiều ẩn hơn. Một ma trận cũng tác dụng lên các vectơ: nó quay, kéo giãn hay ép dẹt chúng. Định thức của một ma trận cho biết một ánh xạ làm thay đổi diện tích và thể tích bao nhiêu. Nó bằng không khi hệ không có một nghiệm duy nhất. Một phép quay là một ma trận giữ nguyên mọi độ dài. Ở cuối chương bạn thấy vì sao một số hệ rất nhạy: một sai số nhỏ trong dữ liệu cho một sai số lớn trong nghiệm.

Toán 3.0 cho các chứng minh. Hệ phương trình tuyến tính và phép khử ở math3:A1, Chương 2, ma trận ở Chương 3, ánh xạ tuyến tính ở Chương 6, định thức ở Chương 7 và bình phương tối thiểu ở Chương 11. Ở đây mỗi hệ đến từ một mạch điện, một kết cấu hay một tập dữ liệu. Trong bài thực hành bạn lắp mạng điện của phần mở đầu, đo nó bằng một đồng hồ vạn năng, và so sánh các dòng điện với nghiệm của hệ của nó.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán tuyến tính của vật lí, như một mạch điện, một kết cấu hay một phép khớp, dưới dạng $\mathsf{A}\mathbf{x} = \mathbf{b}$;
- giải một hệ phương trình tuyến tính bằng phép khử, bằng tay khi có ba ẩn và bằng một chương trình máy tính khi có nhiều ẩn hơn, và kiểm tra nghiệm bằng cách thay nó trở lại;
- nhân các ma trận, và dùng một ma trận để quay và kéo giãn các vectơ trong mặt phẳng và trong không gian;
- dùng định thức để biết khi nào một hệ có một nghiệm duy nhất, và đọc nó như sự thay đổi diện tích hay thể tích của một ánh xạ;
- kiểm tra rằng một phép quay giữ nguyên các độ dài, và tìm ma trận nghịch đảo của nó từ ma trận chuyển vị của nó;
- nhận ra khi nào một hệ rất nhạy, và ước lượng một sai số trong dữ liệu làm nghiệm thay đổi bao nhiêu;
- đo các dòng điện của một mạng điện trở bằng một đồng hồ vạn năng và so sánh chúng với nghiệm của hệ của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng các thành phần của vectơ và tích vô hướng từ Chương 1, định thức Jacobi từ Chương 4, và quy tắc vòng của một mạch điện. E1, Chương 6 cho quy tắc vòng. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:mtx-ready
1. Tìm tích vô hướng của $\mathbf{a} = 2\,\hat{\mathbf{x}} - \hat{\mathbf{y}} + 3\,\hat{\mathbf{z}}$ và $\mathbf{b} = \hat{\mathbf{x}} + 4\,\hat{\mathbf{y}} + \hat{\mathbf{z}}$. (Chương 1, tích vô hướng)
2. Một vectơ có độ dài 5 tạo góc $\theta$ với trục $x$, với $\cos\theta = 0{,}6$. Tìm các thành phần của nó. (Chương 1, các thành phần)
3. Tìm định thức Jacobi của ánh xạ $x = 2u + v$, $y = u + 3v$. (Chương 4, phép đổi biến)
4. Một điện trở \qty{2.0}{kΩ} có dòng điện \qty{3.0}{mA} chạy qua. Tìm hiệu điện thế giữa hai đầu nó. (E1, Chương 6, định luật Ohm)
5. Giải hệ hai phương trình $x + y = 5$ và $x - y = 1$.
:::

## Dự đoán

::: figure fig:mtx-predict {fig=f3-10-predict width=1}
Hai ánh xạ của mặt phẳng, áp dụng cho một lá cờ theo hai thứ tự. (a) Lá cờ. (b) Trước hết là phép quay một phần tư vòng $\mathsf{R}$, ngược chiều kim đồng hồ quanh gốc tọa độ, rồi đến phép kéo giãn $\mathsf{S}$, làm gấp đôi mỗi $x$. (c) Trước hết là phép kéo giãn $\mathsf{S}$, rồi đến phép quay một phần tư vòng $\mathsf{R}$.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:mtx-predict. Hai hình (b) và (c) có cho thấy cùng một lá cờ không? Nếu không, chúng khác nhau thế nào? Một học sinh nói rằng thứ tự của hai ánh xạ không thể quan trọng, vì tích của hai số không phụ thuộc vào thứ tự của chúng. Học sinh đó có đúng không? @sec:mtx-matrices cho các câu trả lời, và @exr:mtx-order yêu cầu bạn kiểm tra chúng bằng các ma trận.
