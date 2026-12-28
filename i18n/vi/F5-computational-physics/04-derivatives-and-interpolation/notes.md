---
title: Ghi chú
source: content/F5-computational-physics/04-derivatives-and-interpolation/notes.md
source_hash: "d65e65c4"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Brook Taylor in chuỗi mang tên ông vào năm 1715, trong một cuốn sách về phép tính sai phân hữu hạn [@taylor1715]. Ông đi tới nó từ một công thức nội suy với các bước đều nhau, bằng cách cho bước dần tới không. Như vậy chuỗi của @sec:drv-differences ra đời từ các sai phân, và chương này dùng nó để đi theo chiều ngược lại. Phần dư ở dạng dùng trong chương là của Lagrange, vào cuối cùng thế kỉ đó.
:::

::: note {for=history}
Năm 1911, Lewis Fry Richardson giải bằng tay các phương trình ứng suất trong một đập xây trên một lưới điểm [@richardson1911]. Ông nhận thấy kết quả trên hai lưới chênh nhau một lượng giảm theo bình phương khoảng cách lưới. Ông kết hợp chúng để loại bỏ số hạng đó, như @eq:drv-richardson-step làm với một đạo hàm. Năm 1927, ông trở lại ý tưởng này cùng J. A. Gaunt, dưới tên gọi "cách tiếp cận giới hạn trì hoãn". Áp dụng cho quy tắc hình thang, cùng bảng đó trở thành phương pháp Romberg vào năm 1955.
:::

::: note {for=history}
Các thiết bị laser ở Berlin năm 2009 đo khoảng cách tới mỗi vận động viên nhiều lần trong một giây [@graubner2011]. Các thời điểm qua mốc của @fig:drv-opening lấy từ số liệu đó. Nhóm nghiên cứu cho tốc độ cao nhất của Bolt là 12,34 m/s, đạt ở 67,9 m. Tốc độ trung bình của anh trên 10 m cuối, 11,90 m/s, thấp hơn 3,6 phần trăm so với trung bình tốt nhất của anh trên 10 m. Một tốc độ lấy từ số liệu laser cũng là đạo hàm của các vị trí được lấy mẫu, nên nó cũng gặp những câu hỏi của chương này.
:::

::: note {for=history}
Carl Runge công bố hàm của mình năm 1901, trong một bài báo về phép nội suy tại các tung độ cách đều [@runge1901]. Ông chỉ ra rằng các đa thức đi qua ngày càng nhiều điểm của $1/(1 + 25x^2)$ phân kì gần hai đầu, trong khi chúng hội tụ ở giữa. Ông truy nguyên hiện tượng này về các điểm phức nơi hàm số có cực điểm, như @sec:drv-interpolation đã làm. Trước đó nửa thế kỉ, Chebyshev đã nghiên cứu đa thức có giá trị lớn nhất nhỏ nhất, đa thức cho các nút của @eq:drv-chebyshev.
:::

::: note {for=history}
Những người vẽ kĩ thuật và thợ đóng tàu uốn các thanh gỗ mỏng, gọi là spline, qua các chốt để vẽ đường nét của thân tàu. Năm 1946, trong một bài báo về làm trơn các bảng số liệu, Isaac Schoenberg mượn cái tên này [@schoenberg1946]. Ông dùng nó cho các đa thức từng khúc nối với nhau có đạo hàm liên tục. Spline bậc ba gần với hình dạng của một thanh bị uốn, hình dạng có năng lượng uốn nhỏ nhất. Spline và các họ hàng của nó lan rộng cùng máy tính, vào việc thiết kế thân xe hơi và kiểu chữ.
:::

::: note {for=history}
Abraham Savitzky và Marcel Golay là những nhà hóa học làm trơn các phổ được ghi tại các bước đều nhau. Năm 1964, họ in các bảng trọng số cố định cho các đa thức bình phương tối thiểu cục bộ [@savitzky1964]. Các bảng cho giá trị đã làm trơn và cả các đạo hàm của nó. Đường thẳng qua một cửa sổ ở @sec:drv-noisy-data là trường hợp đơn giản nhất. Các trọng số đó cho phép một máy tính nhỏ làm trơn một bản ghi chỉ với vài phép nhân cho mỗi điểm. Bài báo trở thành một trong những bài được trích dẫn nhiều nhất của tạp chí đó.
:::

## Đi tiếp về đâu

Chương 5 hỏi chiếc điện thoại của @sec:drv-phone-lab đã đi được bao xa, chỉ từ gia tốc kế của nó. @exr:drv-phone-sum cho thấy trước một phần câu trả lời. Chương đó cũng áp dụng phép ngoại suy Richardson cho quy tắc hình thang, từ đó cho phương pháp Romberg. Chương 6 thay các đạo hàm trong một phương trình chuyển động bằng các sai phân, và sai số của nó có các bậc tìm được ở đây. Chương 9 viết đạo hàm cấp hai của một hàm sóng dưới dạng @eq:drv-second trên một lưới. Sai số làm tròn dấu phẩy động, nguyên nhân của các hình chữ V, được trình bày ở Chương 2. Chương 10 trình bày các bộ lọc, mà đường thẳng qua một cửa sổ là một trường hợp đơn giản. Định lí Taylor với phần dư được trình bày dưới góc độ toán học ở math3:N1, còn nội suy và spline ở math3:C1.

## Các sách khác

Press và các đồng tác giả [@press2007] trình bày đạo hàm số ở Mục 5.7. Họ cho các bước tốt nhất, bảng Richardson và một chương trình thực dụng có ước lượng sai số. Newman [@newman2013] trình bày đạo hàm ở Chương 5. Ông bàn về sự cân bằng giữa sai số cắt cụt và sai số làm tròn, kèm các chương trình ngắn bằng Python. Higham [@higham2002] cho mô hình làm tròn đứng sau @eq:drv-forward-bound, và bổ đề Sterbenz, với chứng minh đầy đủ. Trefethen [@trefethen2019] giải thích phép nội suy tại các điểm Chebyshev và hiện tượng Runge trong những chương ngắn, mỗi chương kèm vài dòng mã. Press và các đồng tác giả cho spline của @eq:drv-spline-system cùng một chương trình ở Mục 3.3. Mục 14.9 của họ trình bày bộ lọc Savitzky-Golay.
