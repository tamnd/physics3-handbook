---
title: Các lực trong đời sống hằng ngày
source: content/M1-mechanics/04-everyday-forces/index.md
source_hash: "1e746f93"
translator: agent:m1ch04
reviewed_by: ""
---

::: figure fig:opening-book-on-slope {fig=m1-04-opening-book-on-slope width=1.0}
(a) Một quyển sách nằm trên một tấm ván, và tấm ván quay chậm quanh một bản lề ở đầu dưới. Một điện thoại đặt trên tấm ván ghi lại góc nghiêng. (b) Góc nghiêng theo thời gian. Ở 22° quyển sách bắt đầu trượt. Bản ghi này là một lần chạy mô phỏng theo mô hình, không phải số đo; bài thực hành ở Mục 4.8 chỉ cho bạn cách tạo một bản ghi thật.
:::

Đặt một quyển sách lên một tấm ván rồi nâng chậm một đầu ván lên. Một lúc lâu không có gì xảy ra. Tấm ván nghiêng 5°, rồi 10°, rồi 15°, và quyển sách vẫn nằm yên. Rồi đến khoảng 22°, quyển sách bắt đầu trượt, và khi đã chuyển động thì nó nhanh dần rất nhanh. Điện thoại trên tấm ván ở @fig:opening-book-on-slope ghi góc nghiêng tại mỗi thời điểm, nên bạn đọc được góc lúc sách trượt với sai số dưới một độ.

Cái gì giữ quyển sách trên tấm ván khi góc chưa tới 22°, và điều gì thay đổi ở 22°? Chương 3 cho ta phương pháp: vẽ vật, vẽ từng lực tác dụng lên nó, rồi áp dụng định luật 2 Newton. Nhưng phương pháp này cần giá trị của từng lực. Trọng lực, lực đẩy của tấm ván, độ bám của bề mặt, lực kéo của sợi dây, lực cản của không khí: mỗi lực có quy tắc riêng. Chương này đưa ra các quy tắc cho các lực trong đời sống hằng ngày, và chỉ ra chỗ mỗi quy tắc không còn đúng.

Phần lớn các quy tắc này là mô hình, không phải định luật của tự nhiên. Lực ma sát giữa quyển sách và tấm ván sinh ra từ rất nhiều điểm tiếp xúc nhỏ giữa hai bề mặt nhám, và không ai tính nó từ lực giữa các nguyên tử. Ta dùng một quy tắc đơn giản, khớp với số đo đủ tốt cho phần lớn các ứng dụng, và nói rõ khi nào nó sai. Lò xo, sợi dây và lực cản của không khí cũng vậy.

## Mục tiêu

Sau chương này, bạn có thể:

- vẽ giản đồ lực của một vật chịu trọng lượng, phản lực pháp tuyến, lực ma sát, lực đàn hồi của lò xo, lực căng và lực cản, rồi giải nó để tìm gia tốc hay một lực chưa biết;
- đo $\mu_s$ và $\mu_k$ của một điện thoại trên tấm ván bằng cảm biến của điện thoại, và nêu mỗi giá trị kèm độ bất định chuẩn của nó;
- tính lực giữ của một sợi dây quấn quanh một cái cọc, và số vòng quấn cần cho một lực kéo cho trước;
- tìm tốc độ giới hạn của một vật rơi từ định luật lực cản, và kiểm tra định luật $v^2$ bằng các tờ lọc cà phê với sai số khoảng 10 phần trăm;
- chỉ ra lực nào gây ra gia tốc hướng tâm của một ô tô ở khúc cua, của một con lắc nón và của một xe goòng ở đỉnh một vòng lộn.

## Bạn đã sẵn sàng chưa?

1. Một mặt dốc nghiêng 30°. Một lực 10 N hướng thẳng xuống. Thành phần của nó dọc theo mặt dốc và vuông góc với mặt dốc bằng bao nhiêu? Tập S14 của bậc phổ thông, Chương 10, phân tích một lực thành các thành phần; math3:S23, Chương 3, cho thành phần theo một phương.
2. Một lò xo dãn 2,0 cm dưới tải 1,0 N. Dưới tải 3,0 N nó dãn bao nhiêu? Đọc S14, Chương 12, về định luật Hooke.
3. Một hộp 4,0 kg chịu hai lực nằm ngang, 10 N hướng sang phải và 6 N hướng sang trái. Vẽ giản đồ lực của hộp và tìm gia tốc của nó. Chương 3 cho phương pháp.
4. Một ô tô chạy trên một đường tròn bán kính 50 m với tốc độ 10 m/s. Gia tốc của nó lớn bao nhiêu, và hướng về đâu? Chương 2 trình bày chuyển động tròn.

Đáp số: 5,0 N dọc mặt dốc và 8,7 N vuông góc với mặt dốc; 6,0 cm; 1,0 m/s² hướng sang phải; 2,0 m/s², hướng vào tâm.

## Dự đoán

::: figure fig:predict-filters {fig=m1-04-predict-filters width=0.45}
Một tờ lọc cà phê bằng giấy và một chồng bốn tờ lọc lồng vào nhau, giữ ở độ cao 2 m so với sàn. Bạn thả cả hai cùng một lúc.
:::

Một tờ lọc cà phê bằng giấy rơi chậm và đều. Một chồng bốn tờ lọc lồng vào nhau có cùng hình dạng và khối lượng gấp bốn. Bạn thả một tờ lọc và chồng bốn tờ từ độ cao 2 m cùng một lúc, như trên @fig:predict-filters. Hãy viết câu trả lời của bạn trước khi đọc tiếp. Chồng bốn tờ chạm sàn sau cùng khoảng thời gian như tờ lọc đơn, sau một phần tư thời gian đó, sau một nửa, hay sau một khoảng thời gian khác? Mục 4.6 trả lời câu hỏi này, và bài thực hành với tờ lọc cà phê ở Mục 4.8 kiểm tra câu trả lời.
