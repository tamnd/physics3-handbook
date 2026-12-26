---
title: Ghi chú
source: content/E3-optics/07-optical-interference/notes.md
source_hash: "b00c81c7"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Newton nghiên cứu màu của các bản mỏng trong nhiều năm. Trong Quyển II của *Opticks*, ông ép thấu kính lên tấm kính phẳng và đo các vân tròn bằng compa [@newton1704]. Ông thấy rằng bình phương đường kính của các vân tròn sáng tăng theo các số lẻ $1, 3, 5, \ldots$. Bình phương đường kính của các vân tròn tối tăng theo các số chẵn. Ông thấy khe hở ở vân tròn tối thứ nhất là $1/89000$ inch ở giữa dải màu. Khi có nước trong khe hở, các vân tròn co lại theo tỉ số khoảng bảy trên tám. Newton giải thích các vân tròn bằng những trạng thái dễ phản xạ và dễ truyền qua của tia sáng, chứ không bằng sóng.
:::

::: note {for=history}
Ngày 12 tháng 11 năm 1801, Thomas Young trình bày Bài giảng Bakerian về lí thuyết ánh sáng và màu sắc trước Hội Hoàng gia [@young1802]. Ông phát biểu rằng hai phần của cùng một ánh sáng giao thoa với nhau. Từ các độ dày của Newton, ông tính độ dài của một gợn sóng cho mỗi màu. Năm 1804, ông tạo ra vân trong bóng của tấm bìa mỏng [@young1804]. Năm 1834, Humphrey Lloyd dùng một gương duy nhất để chứng tỏ rằng vân ở gương là vân tối [@lloyd1837].
:::

::: note {for=history}
Albert Michelson dựng giao thoa kế đầu tiên năm 1881, ở Berlin và Potsdam, với các nhánh dài khoảng \qty{1.2}{m}. Dụng cụ này không thấy dao động nào, nhưng dao động dự kiến chỉ là 0,04 vân [@michelson1887]. Cùng Edward Morley ở Cleveland, ông dựng dụng cụ lớn hơn trên phiến đá. Tháng Bảy năm 1887, họ lấy các số đọc của chương này vào buổi trưa và buổi tối [@michelson1887]. Về sau Michelson dùng giao thoa kế ở Văn phòng Cân đo Quốc tế tại Sèvres. Ở đó ông đo mét chuẩn theo bước sóng của vạch đỏ của cadmi [@michelson1903]. Năm 1907, ông nhận Giải Nobel Vật lí cho các dụng cụ quang học chính xác và các phép đo mà ông thực hiện với chúng.
:::

## Đi tiếp đến đâu

Chương 8 làm cho độ dài kết hợp chính xác và liên hệ nó với độ trải của phổ. Ở đó, giao thoa kế Michelson quét gương để đo phổ bằng phương pháp phổ học biến đổi Fourier. Chương 9 cộng nhiều chùm sáng, trong giao thoa kế Fabry-Pérot và trong chồng các lớp một phần tư bước sóng tạo thành gương và kính lọc. Các nhánh của LIGO chứa những hốc cộng hưởng nhiều chùm như vậy. Chương 10 thêm bề rộng của mỗi khe, và Chương 12 dùng nhiều khe trong cách tử. R1 xây dựng thuyết tương đối hẹp trên kết quả không của Michelson và Morley. Giao thoa trên bản mỏng cũng tạo nên màu của một số loại lông chim và cánh của một số loài bướm.

## Dữ liệu

Bảng bước sóng của Young nằm ở trang 39 trong bài giảng của ông, tính bằng inch trong không khí [@young1802]. Các hình đổi bảng này với 1 inch = \qty{25.4}{mm}. Các số của Newton về vân tròn lấy từ quan sát thứ sáu và thứ mười trong Quyển II, Phần I của *Opticks* [@newton1704]. Ta đọc các số này trong văn bản miễn phí của lần xuất bản thứ tư. Hàm hiệu suất sáng $V(\lambda)$ là bộ dữ liệu `cie-vlambda` [@cie2019]. Chiết suất của N-BK7 lấy từ công thức Sellmeier của Schott [@schott2014nbk7]. Chiết suất của MgF₂ lấy từ công thức của Dodge cho tia thường [@dodge1984]. Cả hai đều lấy qua refractiveindex.info [@polyanskiy2024]. Chiết suất của nước là 1,333. Chiết suất của dầu, 1,47, là giá trị điển hình của dầu khoáng, không phải số đo. Màu của các màng được tính từ độ phản xạ ở mỗi bước sóng, với nguồn trắng có công suất bằng nhau ở mọi bước sóng. Phép tính dùng phép khớp của Wyman, Sloan và Shirley cho các hàm phối màu của CIE [@wyman2013]. Các bước nhảy pha ở @fig:ifr-phase-jumps là mô phỏng. Các số đọc của Michelson và Morley là bộ dữ liệu `michelson-morley-1887`, lấy từ bảng ở trang 340 trong bài báo của họ [@michelson1887]. Ta đọc bảng này trong văn bản miễn phí trên Wikisource và đối chiếu với bản quét của tạp chí. Các phép khớp ở @tbl:ifr-mm-fits do ta tự làm: mỗi loạt số đọc được khớp bằng bình phương tối thiểu với một hằng số, một đường thẳng và một dao động hai lần trong mỗi vòng quay. Bộ dữ liệu cho lại các giá trị trung bình mà Michelson và Morley đã in. Hệ số nở dài của nhôm và đồng lấy từ CRC Handbook [@haynes2016]. Các số vân của bài thực hành là mô phỏng.

## Các sách khác

Hecht [@hecht2017, Chapter 9] trình bày giao thoa bằng cùng công thức hai chùm và nhiều ví dụ về màng mỏng, nêm và giao thoa kế Michelson. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapters 8 and 22] trình bày hai chùm sáng, rồi đến màng nhiều lớp bằng phương pháp ma trận. M2, Chương 12, trình bày cùng hiện tượng giao thoa đó với sóng âm và sóng nước. Michelson kể lại câu chuyện về giao thoa kế của ông và về mét trong chính các bài giảng của ông, có thể đọc miễn phí [@michelson1903].
