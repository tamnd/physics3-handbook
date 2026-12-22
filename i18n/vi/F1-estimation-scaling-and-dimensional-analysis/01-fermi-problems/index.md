---
title: Bài toán Fermi
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/index.md
source_hash: "8d764e84"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:fer-opening {fig=f1-01-opening width=1}
(a) Vụ thử nguyên tử đầu tiên, Trinity, New Mexico, ngày 16 tháng 7 năm 1945, vẽ theo lời kể của Enrico Fermi và không theo tỉ lệ. Fermi đứng ở trại chính, cách quả bom khoảng mười dặm (\qty{16}{km}). Khoảng \qty{40}{s} sau chớp sáng, mặt sóng nổ của không khí tới chỗ ông. (b) Khi mặt sóng đi qua, ông thả những mẩu giấy nhỏ từ độ cao khoảng \qty{1.8}{m}. Các mẩu rơi trước và sau mặt sóng thì rơi thẳng xuống. Các mẩu rơi trong lúc mặt sóng đi qua thì dịch ra xa quả bom khoảng \qty{2.5}{m}.
:::

Ngày 16 tháng 7 năm 1945, quả bom nguyên tử đầu tiên nổ trong sa mạc New Mexico. Enrico Fermi đứng ở trại chính, cách nó khoảng mười dặm. Khoảng 40 giây sau chớp sáng, luồng đẩy của không khí tới chỗ ông. Ông đã cầm sẵn một nắm mẩu giấy nhỏ, và ông thả chúng từ độ cao của đầu khi luồng nổ đi qua. Chúng dịch đi khoảng 2,5 mét. Chỉ từ một con số này, Fermi ước lượng năng lượng của quả bom bằng năng lượng của mười nghìn tấn TNT [@fermi1945]. Các phép đo trong những tuần sau đó cho khoảng gấp đôi con số của ông. Một nghiên cứu năm 2021 cho 24,8 nghìn tấn [@selby2021].

Fermi không có dụng cụ nào đo được luồng nổ, và không có thời gian để tính nó. Ông có một hình dung về cách một luồng nổ lan ra, một cảm nhận về độ lớn của mỗi con số trong đó, và một cách ghép chúng lại. Những câu hỏi như của ông ngày nay được gọi là bài toán Fermi. Ông thích hỏi sinh viên của mình những câu như vậy: có bao nhiêu thợ lên dây đàn piano làm việc ở Chicago? Một con quạ bay bao xa trong đời nó? Có bao nhiêu giọt nước trong biển? Mỗi câu hỏi trông như cần những số liệu mà bạn không có. Mỗi câu đều có một đáp số, đúng trong phạm vi một hệ số vài lần, từ những gì bạn đã biết.

Chương này dạy phương pháp đó. Bạn tách câu hỏi thành các thừa số mà bạn đoán được, cho mỗi thừa số một cận dưới và một cận trên, và lấy trung bình nhân của hai cận. Sau đó bạn nhân lại. Đáp số ít bất định hơn bạn có thể nghĩ, vì sai số của các thừa số bù trừ nhau một phần, và chương này chỉ ra bù trừ bao nhiêu. Sau đó bạn kiểm tra các đáp số với số liệu: số thợ lên dây đàn piano mà Cục Thống kê Lao động Hoa Kỳ công bố, và lượng nước dùng của Thành phố New York từ năm 1979. Trong bài thực hành, bạn ước lượng lượng nước mà nhà bạn dùng trong một ngày, rồi bạn đọc đồng hồ nước.

Math 3.0 cho các công cụ. Logarit và các quy tắc của nó ở math3:N1, Chương 16, và phương sai của một tổng các biến ngẫu nhiên ở math3:P1. Chương này dùng chúng cho những con số của thế giới. Chương không cần kiến thức vật lí nào ngoài chương trình phổ thông, và mọi chương sau của cuốn sách đều dùng các phương pháp của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tách một câu hỏi mà bạn không tra cứu được thành các thừa số mà bạn đoán được, và vẽ cây ước lượng với đơn vị của mỗi thừa số;
- đoán một thừa số từ một cận dưới và một cận trên, và lấy trung bình nhân của hai cận;
- nói vì sao sai số của một tích nhiều thừa số bù trừ nhau một phần;
- tính hệ số bất định của một tích từ độ trải của các thừa số, với hiệp phương sai khi hai thừa số có chung một sai số;
- kiểm tra một ước lượng với số liệu đã công bố, và nói thế nào là gần;
- ước lượng lượng nước dùng của nhà bạn và của thành phố bạn, đo giá trị của nhà bạn, và so giá trị của thành phố với số liệu mở.

## Bạn đã sẵn sàng chưa?

Chương này dùng các lũy thừa của mười, các đơn vị SI và các quy tắc của logarit. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại các câu hỏi của @sec:f1-are-you-ready, và phần về logarit của math3:N1.

::: check chk:fer-ready
1. Viết $3.6 \times 10^{4} \times 2.5 \times 10^{-2}$ dưới dạng một số nhân với một lũy thừa của mười, không dùng máy tính.
2. Một lần tắm vòi sen dùng 8 lít nước mỗi phút. Một lần tắm 5 phút dùng bao nhiêu mét khối nước?
3. Dùng $\ln 2 = 0.693$ và $\ln 3 = 1.099$ để tìm $\ln 6$ và $\ln 1.5$.
4. Tìm căn bậc hai của $10 \times 1000$, và căn bậc hai của $2 \times 8$.
5. Một năm có bao nhiêu giây, lấy hai chữ số?
:::

## Dự đoán

::: figure fig:fer-predict {fig=f1-01-predict width=0.8}
Một trục số theo thang logarit, từ 1 đến 100 000, cho số thợ lên dây đàn piano làm việc ở vùng Chicago, khoảng 9,4 triệu người. Mỗi lũy thừa của mười có cùng một độ dài trên trục. Hãy đánh dấu giá trị đoán của bạn, một cận dưới và một cận trên.
:::

Trước khi đọc tiếp, hãy viết ra ba con số. Có bao nhiêu thợ lên dây đàn piano làm việc ở vùng Chicago, một thành phố cùng các vùng ven với khoảng 9,4 triệu người? Hãy cho giá trị đoán tốt nhất của bạn, một cận dưới và một cận trên, sao cho bạn dám cược hai ăn một rằng con số nằm giữa hai cận. Đánh dấu chúng trên @fig:fer-predict. Giá trị đoán tốt nhất của bạn có nằm ở giữa hai cận trên trục không? Nó có nằm ở giữa hai cận khi xét như những con số không? @sec:fer-first-estimate làm phép ước lượng, và @sec:fer-checking so nó với số đếm của chính phủ.
