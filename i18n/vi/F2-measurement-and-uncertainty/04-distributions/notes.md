---
title: Ghi chú
source: content/F2-measurement-and-uncertainty/04-distributions/notes.md
source_hash: "9041ad3f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Abraham de Moivre tìm ra hình chuông năm 1733, như giới hạn của các xác suất nhị thức khi tung đồng xu nhiều lần [@stigler1986]. Carl Friedrich Gauss năm 1809 lấy nó làm quy luật sai số của các quan sát, và chỉ ra rằng nó làm cho giá trị trung bình, và bình phương tối thiểu, thành ước lượng tốt nhất. Pierre-Simon Laplace năm 1810 chứng minh dạng tổng quát đầu tiên của định lí giới hạn trung tâm: một tổng của nhiều sai số nhỏ độc lập tiến tới hình chuông, dù hình dạng của chúng là gì. Điều đó cho quy luật của Gauss một lí do. Siméon Denis Poisson công bố định luật của ông năm 1837, trong một cuốn sách về xác suất của các phán quyết tại tòa án. Nó vẫn chỉ là một điều lạ cho đến khi Ladislaus von Bortkiewicz năm 1898 khớp nó với các sự kiện hiếm. Trong số đó có số binh lính quân đội Phổ bị ngựa đá chết. Năm 1908, William Sealy Gosset, nhà hóa học ở nhà máy bia Guinness với bút danh "Student", tìm ra phân bố của giá trị trung bình của ít số đọc với một độ lệch chuẩn ước lượng. Các số đếm alpha của Rutherford và Geiger năm 1910, cùng ghi chú của Bateman, là một trong những phép kiểm tra đầu tiên của định luật Poisson trong vật lí [@rutherford1910]. Chúng cho thấy các phân rã phóng xạ là các sự kiện độc lập.
:::

## Đi tiếp về đâu

Chương 5 gán cho mỗi đầu vào của một bảng ngân sách một phân bố. Một giá trị trung bình loại A nhận một phân bố Gauss, một số đọc được làm tròn hay một giới hạn trong bảng dữ liệu nhận một hình chữ nhật, và một số đếm nhận định luật Poisson. Chương 6 truyền các độ lệch chuẩn qua một mô hình, và Chương 7 thêm các hiệp phương sai. Chương 10 kiểm tra các số đếm của Rutherford với định luật Poisson bằng một con số cho mọi lớp, khi bình phương của một bảng. Chương 11 truyền toàn bộ các phân bố bằng mô phỏng, ở những chỗ mà định lí giới hạn trung tâm có thể thất bại. Chương 13 dùng phân bố Gauss và phân bố $t$ của @eq:dis-student-t để biến một độ bất định chuẩn thành một khoảng phủ.

## Các sách khác

GUM [@jcgm2008gum] trình bày phân bố chữ nhật trong mục 4.3.7 của nó, và định lí giới hạn trung tâm cùng phân bố $t$ trong Phụ lục G của nó. VIM [@jcgm2012vim; @tcvn2009vim] định nghĩa sai số ngẫu nhiên. Taylor [@taylor1997] trình bày phân bố chuẩn trong Chương 5 và phân bố Poisson trong Chương 11 của ông. Hughes và Hase [@hughes2010] trình bày phân bố Gauss, định luật Poisson và định lí giới hạn trung tâm trong Chương 3 của họ. Knoll [@knoll2000] trình bày thống kê số đếm, với phông và thời gian chết, cho các detector bức xạ. Stigler [@stigler1986] kể lịch sử của định luật chuẩn từ de Moivre đến Laplace.
