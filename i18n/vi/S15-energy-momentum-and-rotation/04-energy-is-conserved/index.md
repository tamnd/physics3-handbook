---
title: Bảo toàn năng lượng
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:cen-opening {fig=s15-04-opening width=1}
Đường ray của tàu lượn siêu tốc nhìn từ bên cạnh, vẽ theo tỉ lệ, với mặt đất là mức không. Xích kéo toa lên đồi đầu tiên. Qua khỏi đỉnh, toa tự chạy qua hai đồi thấp hơn tới chỗ phanh. Hãy so sánh độ cao của mỗi đồi phía sau với độ cao của đồi đầu tiên.
:::

Xích kéo toa tàu lượn siêu tốc chậm rãi lên đồi đầu tiên, cao \qty{40}{m} so với mặt đất, @fig:cen-opening. Trên đỉnh, xích nhả toa ra. Từ đó toa tự chạy, xuống một dốc dài rồi vượt qua hai đồi thấp hơn, cao \qty{25}{m} và \qty{18}{m}. Không động cơ nào đẩy toa thêm lần nào nữa trước chỗ phanh ở cuối. Vì sao tàu lượn siêu tốc không cần động cơ sau đồi đầu tiên?

Chương này trả lời bằng các kho năng lượng của Chương 3. Trọng lực và lò xo chuyển năng lượng qua lại giữa động năng và thế năng, và tổng giữ nguyên. Quy tắc đó cho tốc độ ở chân cầu trượt, trên mỗi đồi của tàu lượn và ở điểm thấp nhất của con lắc. Sau đó lực ma sát biến một phần năng lượng thành nhiệt năng, làm đường ray và không khí ấm lên. Khi tính đủ mọi kho, không có năng lượng nào mất đi. Trong bài thực hành, bạn quay video con lắc và theo dõi năng lượng của nó qua từng lần dao động. Các mục cuối hỏi khi nào năng lượng là công cụ tốt hơn, và khi nào các định luật Newton tốt hơn.

::: note {for=teachers}
Mục tiêu: bảo toàn năng lượng là việc ghi sổ năng lượng cho một hệ đã nêu. Năng lượng của hệ chỉ thay đổi khi năng lượng đi qua biên của hệ, dưới dạng công của ngoại lực. Học sinh nói rằng năng lượng bị dùng hết, và nhầm cơ năng với năng lượng nói chung. Cách giúp: trước mỗi bài toán, yêu cầu học sinh gọi tên hệ. Giữ một cột cho $E_\text{th}$ trong mọi biểu đồ cột, để trống khi không có gì cọ xát. Như vậy kho này đã sẵn sàng khi lực ma sát xuất hiện [@vanheuvelen2001]. Hãy yêu cầu dự đoán bằng văn bản trước mỗi ví dụ mẫu [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định luật bảo toàn cơ năng cùng điều kiện, rồi áp dụng cho cầu trượt, tàu lượn siêu tốc và con lắc;
- tìm phần năng lượng mà lực ma sát biến thành nhiệt năng;
- phát biểu định luật bảo toàn năng lượng cho một hệ, gọi tên các kho và các sự truyền năng lượng giữa chúng;
- chọn giữa các định luật Newton và năng lượng cho một bài toán;
- đo năng lượng của con lắc đang dao động từ video.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở Chương 2 hoặc Chương 3, và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:cen-ready
1. Xe đẩy \qty{2.0}{kg} chuyển động với tốc độ \qty{3.0}{m/s}. Tìm động năng của xe. (@sec:kpe-kinetic-energy)
2. Túi \qty{4.0}{kg} nằm trên giá cao \qty{1.5}{m} so với sàn. Tìm thế năng trọng trường của túi, với mức không ở sàn. (@sec:kpe-gravity)
3. Lò xo có $k = \qty{400}{N/m}$ bị nén \qty{0.050}{m}. Tìm thế năng đàn hồi của lò xo. (@sec:kpe-springs)
4. Quả bóng được ném thẳng đứng lên. Vẽ các cột $K$ và $U_g$ lúc ném và ở đỉnh quỹ đạo, không có số. (@sec:kpe-bar-charts)
5. Cái hộp trượt \qty{3.0}{m} trên sàn, chịu lực ma sát trượt \qty{6.0}{N}. Tìm công của lực ma sát lên hộp. (@sec:wrk-angle)
:::

## Dự đoán

Toa bắt đầu từ trạng thái đứng yên trên đỉnh đồi đầu tiên của tàu lượn siêu tốc, @fig:cen-predict. Sau đó không có xích hay động cơ nào giúp toa nữa. Đồi phía sau có thể cao hơn đồi đầu tiên mà toa vẫn vượt qua được không? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:cen-roller-coaster.

::: figure fig:cen-predict {fig=s15-04-predict width=0.6}
Toa đứng yên trên đỉnh đồi đầu tiên của tàu lượn siêu tốc. Một đồi phía sau, vẽ nét đứt, nhô cao hơn đồi đầu tiên. Hãy dự đoán: toa có lên tới đỉnh đồi đó không?
:::
