---
title: Ghi chú
source: content/E1-electricity-and-magnetism/12-maxwell-equations/notes.md
source_hash: "5599a9ba"
translator: agent:m1ch12
reviewed_by: ""
---

## Lịch sử

James Clerk Maxwell đọc cuốn *Experimental Researches* của Faraday trong những năm 1850 và tự đặt ra nhiệm vụ diễn tả các đường sức của Faraday bằng toán học. Năm 1861 và 1862 ông công bố một mô hình cơ học của trường: không gian chứa đầy những ô nhỏ quay tròn, với những hạt nhỏ nằm giữa chúng như các bánh xe đệm trong một cỗ máy. Một từ trường là sự quay của các ô, và một dòng điện là một dòng chảy của các hạt. Để mô hình dùng được trong một chất cách điện, ông cho các hạt dịch đi một chút khi có điện trường tác dụng lên chúng. Một sự thay đổi của độ dịch này là một dòng điện, dòng điện dịch, và nó tạo ra từ trường như mọi dòng điện khác. Ông thấy rằng một sóng trong môi trường này sẽ đi với một tốc độ do tỉ số các đơn vị mà Weber và Kohlrausch đã đo năm 1856 quyết định (@sec:mxw-weber-kohlrausch). Và tốc độ này gần bằng tốc độ ánh sáng.

Năm 1865 Maxwell công bố bài "A dynamical theory of the electromagnetic field" [@maxwell1865]. Ông bỏ các ô và các bánh xe và giữ lại các phương trình, gồm hai mươi phương trình với hai mươi ẩn, viết theo từng thành phần. Dòng điện dịch vẫn ở lại, và tên của nó cũng vậy. Bài báo tiên đoán các sóng của điện trường và từ trường đi với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$ theo cách viết ngày nay, và Maxwell kết luận rằng ánh sáng là một sóng như vậy.

Ít nhà vật lí thời đó chấp nhận lí thuyết này. Trong những năm 1880, Oliver Heaviside ở Anh và Heinrich Hertz ở Đức, mỗi người viết lại nó theo các trường, không dùng mô hình cơ học, và đưa ra bốn phương trình của chương này, viết bằng vectơ. Năm 1888 Hertz tạo ra sóng điện từ bằng một khe phóng tia lửa, đo bước sóng của chúng, và chứng tỏ rằng chúng phản xạ và khúc xạ như ánh sáng (Chương 13). Sau đó lí thuyết được chấp nhận.

Phải đến năm 1985 mới có một phép đo trực tiếp từ trường của dòng điện dịch. Bartlett và Corle nạp cho một tụ điện tròn, mỏng bằng một hiệu điện thế xoay chiều và đo từ trường trong khe bằng một cuộn dây nhỏ. Từ trường tăng tỉ lệ với khoảng cách đến trục, như @eq:mxw-b-inside cho biết [@bartlett1985].

## Ứng dụng ngày nay

Mọi chương trình mô phỏng mạch điện và mọi chương trình thiết kế ăngten đều giải các phương trình của chương này. Một phương pháp phổ biến, có từ năm 1966, đặt $\mathbf{E}$ và $\mathbf{B}$ trên hai lưới lệch nhau nửa ô, và cho hai phương trình rôta tiến từng bước theo thời gian. Đây là phương pháp mà @sec:mxw-conservation nhắc đến khi đếm các phương trình, và các phương trình divergence tự chúng giữ đúng. Các kĩ sư dùng nó để thiết kế ăngten của điện thoại, để kiểm tra rằng một bảng mạch không bức xạ, và để tính sự đốt nóng cơ thể do một chiếc điện thoại. Tụ điện trong bộ nguồn của một máy tính cho một dòng điện xoay chiều đi qua, như trong @exr:mxw-mains-capacitor, vì dòng điện dịch mang dòng điện qua khe của nó.

## Sách khác

Purcell và Morin đưa vào dòng điện dịch bằng tụ điện đang nạp và đi tiếp đến sóng [@purcell2013, Chapter 9]. Griffiths suy ra dòng điện dịch từ phương trình liên tục, như trong @sec:mxw-conservation, và cho bốn phương trình cùng với dạng của chúng trong vật chất [@griffiths2017, Section 7.3]. Các bài giảng của Feynman dành riêng một chương cho các phương trình, với một phần trình bày rõ ràng về ý nghĩa của từng số hạng [@feynman1964, Chapter 18]. Assis kể lại câu chuyện về phép đo của Weber và Kohlrausch và in một bản dịch tiếng Anh bài báo năm 1856 của họ [@assis2003].

## Thảo luận

- Dòng điện dịch tạo ra từ trường, nhưng không có điện tích nào chuyển động. Gọi nó là một dòng điện có đúng không? Một tên khác sẽ giúp người đọc, hay làm rối lịch sử?
- @ex:mxw-leaking-sphere có một dòng điện mà không có từ trường. Từ trường được "tạo ra" bởi dòng điện, hay bởi tổng của dòng điện và dòng điện dịch? Câu hỏi này có câu trả lời không?
- Từ năm 1983, tốc độ ánh sáng có một giá trị chính xác. @lab:mxw-speed-of-light có còn là một phép đo không? Nếu có, nó đo cái gì?
- Maxwell tìm ra số hạng của mình nhờ một mô hình mà về sau ông bỏ đi. Một mô hình sai có phải là một cách tốt để tìm ra một định luật đúng không? Hãy nêu một ví dụ khác trong vật lí.

## Đi tiếp đến đâu

Chương 13 lấy các phương trình khi không có điện tích và suy ra một phương trình sóng, với các sóng đi với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, rồi so nó với tốc độ ánh sáng. Thuyết tương đối hẹp (R1) chứng tỏ rằng các phương trình Maxwell có cùng dạng với mọi người quan sát chuyển động đều, và rằng $\mathbf{E}$ và $\mathbf{B}$ là các phần của một trường. Chương 13 cũng dùng tốc độ $c/\sqrt{\kappa\mu_\mathrm{r}}$ của @sec:mxw-matter cho ánh sáng trong thủy tinh và trong nước. E4, Điện động lực học, viết các phương trình bằng các thế và giải chúng để tìm trường của các điện tích chuyển động. Nó cũng theo dõi $\kappa$ khi nó thay đổi theo tần số, điều tạo ra các màu của một lăng kính. Trong điện động lực học lượng tử, các phương trình mô tả trường của một số rất lớn photon.
