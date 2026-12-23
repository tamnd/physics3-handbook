---
title: Lực cản
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/index.md
source_hash: "b2d4ed91"
translator: agent
reviewed_by: ""
---

::: figure fig:drg-opening {fig=s14-11-opening width=1}
Mưa. (a) Các giọt nước trên cửa kính, với vài giọt lớn chảy xuống và để lại một vệt. (b) Một giọt nhỏ và một giọt lớn rơi trong không khí lặng với tốc độ không đổi. Mỗi giọt chịu hai lực: trọng lượng và lực cản của không khí. Hãy nhìn hai mũi tên trên mỗi giọt: chúng dài bằng nhau.
:::

Giọt mưa bắt đầu rơi từ trên cao trong đám mây, thường cao hơn một kilômét. Nếu không có không khí, giọt nước rơi \qty{1}{km} từ trạng thái đứng yên sẽ chạm đất với \qty{140}{m/s}. Tốc độ ấy nhanh hơn xe đua, và mưa sẽ làm người ta đau. Mưa thật chạm đất với vài mét trên giây, và giọt nhỏ chạm đất chậm hơn giọt lớn, @fig:drg-opening. Vậy giọt mưa rơi nhanh tới đâu, và điều gì ngăn nó rơi nhanh hơn?

Chương này trả lời bằng lực cản của không khí, tức lực đẩy của không khí lên vật chuyển động trong nó. Chương 4 đã gặp lực này, nguyên nhân làm chiếc lông chim rơi chậm. Ở đây bạn đo lực cản: nó tăng theo tốc độ, và với vật chuyển động nhanh, nó tăng theo bình phương của tốc độ. Vật đang rơi nhanh dần cho tới khi lực cản lên nó bằng trọng lượng. Từ đó hợp lực bằng không, và vật rơi với tốc độ không đổi, gọi là tốc độ giới hạn. Bạn tìm tốc độ này bằng một công thức, và theo dõi chuyển động rơi từ trạng thái đứng yên từng bước trong một bảng. Sau đó bạn so sánh các giọt mưa với số liệu của một thí nghiệm nổi tiếng, và thấy chiếc dù hoạt động ra sao. Cuối chương là bài thực hành với các cốc giấy rơi.

::: note {for=teachers}
Mục tiêu: tốc độ giới hạn là một ví dụ của định luật 1, vì trọng lượng và lực cản cân bằng nhau. Học sinh thường mang tới hai ý sai. Ý thứ nhất: không có hợp lực thì không có chuyển động, nên ở tốc độ giới hạn "vẫn phải có gì đó đẩy vật xuống". Ý thứ hai: khi bung ra, chiếc dù kéo người nhảy dù đi lên. Cách giúp: trước hết hãy yêu cầu học sinh dự đoán. Rồi thả một cốc giấy và một chồng bốn cốc từ cùng một độ cao, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Sau đó hãy yêu cầu vẽ giản đồ lực của cốc giấy ở tốc độ giới hạn. Force Concept Inventory [@hestenes1992], một bài kiểm tra khái niệm lực, có câu hỏi về vật chuyển động với tốc độ không đổi. Các câu này cho thấy cả lớp có còn tìm một lực theo chiều chuyển động hay không.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói được rằng lực cản của không khí ngược chiều chuyển động của vật trong không khí, và tăng theo tốc độ;
- dùng mô hình $F_D = b v^2$ cho vật cỡ thường ngày đi nhanh qua không khí, và nêu điều kiện của mô hình;
- nói được thừa số cản $b$ phụ thuộc thế nào vào kích thước và hình dạng của vật;
- vẽ giản đồ lực của vật đang rơi lúc bắt đầu rơi, giữa chừng, và ở tốc độ giới hạn;
- tìm tốc độ giới hạn từ sự cân bằng giữa trọng lượng và lực cản;
- tính chuyển động rơi có lực cản từng bước trong một bảng, và phác họa đồ thị vận tốc theo thời gian;
- so sánh tốc độ giới hạn của các giọt mưa với số liệu của Gunn và Kinzer;
- giải thích cách dù làm người nhảy dù rơi chậm lại;
- đo thừa số cản của cốc giấy từ tốc độ giới hạn của các chồng cốc giấy.

## Bạn đã sẵn sàng chưa?

Chương này dùng trọng lượng ở Chương 9, định luật 1 ở Chương 6 và định luật 2 ở Chương 7. Chương cũng dùng quy tắc của Chương 7 cho lực thay đổi, và giản đồ lực ở Chương 8. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:drg-ready
1. Tìm trọng lượng của cái túi \qty{2.5}{kg}. (@sec:wgt-weight)
2. Ô tô chạy với tốc độ không đổi trên đường thẳng, nằm ngang. Hợp lực tác dụng lên ô tô bằng bao nhiêu? (@sec:inr-equilibrium)
3. Hợp lực \qty{0.20}{N} tác dụng lên quả bóng \qty{0.050}{kg}. Tìm gia tốc của quả bóng. (@sec:snd-law)
4. Xe đẩy có gia tốc \qty{2.0}{m/s^2} trong \qty{0.10}{s}. Vận tốc của xe thay đổi bao nhiêu? (@sec:snd-changing-force)
5. Hòn đá rơi thẳng xuống trong không khí. Vẽ giản đồ lực của hòn đá. (@sec:trd-fbd)
:::

## Dự đoán

Lấy các cốc giấy làm bánh cùng loại. Một tay cầm một cốc, tay kia cầm một chồng bốn cốc lồng vào nhau, ở cùng một độ cao. Thả cả hai cùng lúc, như ở @fig:drg-predict. Chồng cốc có trọng lượng gấp bốn lần cốc đơn, nhưng cùng kích thước và hình dạng. Chồng cốc rơi nhanh bằng một cốc, nhanh gấp đôi, hay nhanh gấp bốn lần? Hãy viết câu trả lời và lí do, rồi tìm đáp án ở @sec:drg-raindrops.

::: figure fig:drg-predict {fig=s14-11-predict width=0.9}
Các cốc giấy làm bánh cùng loại, được thả cùng lúc từ cùng một độ cao. (a) Một cốc giấy. (b) Một chồng bốn cốc giấy lồng vào nhau. Hãy dự đoán tốc độ rơi của chúng so với nhau ra sao.
:::
