---
title: Đo chuyển động
source: content/S14-motion-and-newtons-laws/01-measuring-motion/index.md
source_hash: "58a2c405"
translator: agent
reviewed_by: ""
---

::: figure fig:msr-opening {fig=s14-01-opening width=1}
Vạch xuất phát và vạch đích của trận chung kết 100 m nam tại Giải vô địch thế giới ở Berlin năm 2009, vẽ nhìn từ trên xuống. Bàn đạp của mỗi làn đo thời điểm vận động viên đạp chân lần đầu. Bảng giờ ở vạch đích hiện kết quả của người thắng tới một phần trăm giây.
:::

Trong trận chung kết 100 m nam ở Berlin năm 2009, Usain Bolt chạy 100 m trong \qty{9.58}{s}, @fig:msr-opening. Đồng hồ bắt đầu chạy cùng tiếng súng. Các cảm biến trong bàn đạp của anh cho thấy anh đạp chân \qty{0.146}{s} sau tiếng súng [@graubner2011]. Đồng hồ ở vạch đích dừng khi thân người anh qua vạch. Các đồng hồ này đọc tới một phần nghìn giây cho lúc xuất phát và tới một phần trăm giây cho kết quả. Một người cầm đồng hồ bấm giờ ở vạch đích cũng có một thời gian. Nhưng người đó phản ứng chậm, và độ trễ thay đổi từ lần thử này sang lần thử khác.

Câu hỏi của chương này là: đồng hồ bấm giờ của điện thoại cho một thời gian tin được tới mức nào? Màn hình điện thoại hiện hai chữ số sau dấu phẩy. Chương này cho thấy bàn tay trên nút bấm không thể cho cả hai chữ số đó. Để trả lời câu hỏi, bạn cần đơn vị, các số lớn và nhỏ, một cách nói một phép đo chắc chắn đến đâu, và một đồ thị. Bài thực hành ở cuối chương cho câu trả lời bằng chính điện thoại của bạn.

::: note {for=teachers}
Mục tiêu: một số có đơn vị và độ bất định là ngôn ngữ của cả cuốn sách. Những ý mà học sinh mang tới: nhiều em chép mọi chữ số của máy tính bỏ túi, và nhiều em nghĩ rằng độ bất định và lỗi là một. Cách giúp: trước bài thực hành, cho mỗi học sinh bấm giờ cùng một sự kiện, ví dụ một quả bóng lăn xuống một máng nghiêng, rồi viết các thời gian lên bảng. Độ tản mát của các thời gian trên bảng dạy về độ bất định tốt hơn một định nghĩa.
:::

## Mục tiêu

Sau chương này bạn có thể:

- gọi tên các đơn vị cơ bản SI của thời gian, độ dài và khối lượng, và nói bằng lời mỗi đơn vị được định nghĩa ngày nay như thế nào;
- viết một phép đo bằng kí hiệu khoa học và bằng một tiền tố, và đổi km/h ra m/s;
- đọc một thang đo, và nói điều gì giới hạn số đọc;
- lặp lại một phép đo, tìm giá trị trung bình và khoảng biến thiên, và cho kết quả cùng độ bất định của nó;
- cho một kết quả tính toán với số chữ số có nghĩa mà các số liệu vào cho phép;
- vẽ dữ liệu có thanh sai số, kẻ một đường thẳng qua chúng và tìm độ dốc của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép tính với số thập phân, lũy thừa của 10 và độ dốc của một đường thẳng. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:msr-ready
1. Tính $3{,}6 \times 2{,}5$ và $100 \div 9{,}58$ bằng máy tính bỏ túi. Cho mỗi đáp số với ba chữ số. (math3:S15, Chương 1)
2. Viết $10^3 \times 10^4$ và $10^{6} \div 10^{2}$ thành một lũy thừa của 10. (math3:S15, Chương 1)
3. Một đường thẳng đi qua các điểm (1; 3) và (5; 11). Tìm độ dốc của nó. (math3:S14, Chương 2)
4. Năm số là 4, 7, 5, 6 và 8. Tìm giá trị trung bình và khoảng biến thiên của chúng. (math3:S13, Chương 3)
:::

## Dự đoán

Bạn bấm giờ một người bạn chạy 100 m. Đồng hồ bấm giờ của điện thoại hiện 14,37 s. Trước khi đọc tiếp, hãy viết câu trả lời của bạn cho câu hỏi này: bạn có thể tin bao nhiêu trong bốn chữ số của 14,37? Cả bốn, ba, hay chỉ hai? @sec:msr-how-sure cho các công cụ, và bài thực hành của @sec:msr-stopwatch-lab cho câu trả lời.
