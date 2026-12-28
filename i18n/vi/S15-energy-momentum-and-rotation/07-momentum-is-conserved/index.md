---
title: Bảo toàn động lượng
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/index.md
source_hash: "f29d0896"
translator: agent
reviewed_by: ""
---

::: figure fig:mom-opening {fig=s15-07-opening width=1}
Hai ô tô đồ chơi lăn về phía nhau trên mặt bàn, ngay trước lúc va vào nhau. Chiều dương hướng sang phải.
:::

Cho hai ô tô đồ chơi lăn về phía nhau trên mặt bàn, @fig:mom-opening. Chỉ trong vài phần nghìn giây, hai xe va vào nhau, và vận tốc của cả hai xe đều thay đổi. Có lúc chúng nảy lại và tách xa nhau, có lúc chúng móc vào nhau rồi cùng lăn tiếp. Lực trong va chạm rất lớn và thay đổi rất nhanh, nên khó đo. Liệu ta vẫn dự đoán được hai xe chuyển động thế nào sau va chạm không?

Chương này trả lời bằng một định luật: trong va chạm, động lượng tổng của hai vật giữ nguyên. Mục đầu tiên tìm ra định luật này cùng điều kiện để định luật đúng. Năm mục tiếp theo dùng định luật cho các vật dính vào nhau hoặc nảy lại, cho sự giật lùi và cho va chạm trong mặt phẳng. Sau đó định luật cho ta tốc độ của một viên đạn súng hoả mai, và một bài thực hành kiểm tra định luật với hai ô tô đồ chơi.

::: note {for=teachers}
Mục tiêu: trong va chạm của hệ kín, động lượng luôn được bảo toàn, còn động năng chỉ đôi khi được bảo toàn. Nhiều học sinh coi hai đại lượng này là một, nên dùng định luật bảo toàn năng lượng cho các xe lăn dính vào nhau. Cách giúp: đo cả hai đại lượng trong cùng một bài thực hành, với hai xe dính vào nhau và hai xe nảy lại. Hãy để các con số quyết định. Trước đó, hãy yêu cầu mỗi học sinh viết ra dự đoán, như trong thí nghiệm biểu diễn tương tác [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định luật bảo toàn động lượng kèm điều kiện áp dụng, và suy ra định luật này từ định luật 3 Newton;
- giải va chạm một chiều khi hai vật dính vào nhau, nảy lại hoặc nảy lại một phần, và tìm động năng bị mất;
- tìm hệ số phục hồi của quả bóng nảy;
- giải các bài toán về sự giật lùi và vụ nổ;
- giải va chạm hai chiều theo các thành phần;
- dùng động lượng rồi đến năng lượng cho con lắc thử đạn.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:mom-ready
1. Chiều dương hướng sang phải. Tìm động lượng của quả bóng \qty{0.50}{kg} chuyển động sang trái với tốc độ \qty{0.80}{m/s}. (@sec:imp-momentum)
2. Động lượng của quả bóng thay đổi từ \qty{2.0}{kg m/s} thành \qty{-1.0}{kg m/s}. Tìm xung lượng tác dụng lên quả bóng. (@sec:imp-impulse)
3. Khối A đẩy khối B sang phải với lực \qty{6.0}{N}. Hãy cho biết lực đẩy của B lên A. (@sec:trd-third-law)
4. Tìm động năng của xe lăn \qty{1.5}{kg} chuyển động với tốc độ \qty{2.0}{m/s}. (@sec:kpe-kinetic-energy)
5. Giải hệ $x + y = 7$ và $2x + y = 10$ bằng phương pháp thế. (math3:S14, Chương 7)
:::

## Dự đoán

Xe lăn chạy trên đường ray nằm ngang về phía xe lăn cùng khối lượng đang đứng yên, @fig:mom-predict. Xe đang chạy sẽ dừng lại, lăn tiếp chậm hơn, hay nảy ngược lại? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:mom-elastic.

::: figure fig:mom-predict {fig=s15-07-predict width=0.6}
Xe lăn chuyển động về phía xe lăn cùng khối lượng đang đứng yên trên đường ray nằm ngang. Hãy dự đoán xe đang chuyển động sẽ làm gì sau va chạm.
:::
