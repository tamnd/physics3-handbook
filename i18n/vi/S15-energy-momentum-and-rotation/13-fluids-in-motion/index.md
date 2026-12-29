---
title: Chất lưu chuyển động
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/index.md
source_hash: "09116932"
translator: agent
reviewed_by: ""
---

::: figure fig:flu-opening {fig=s15-13-opening width=0.9}
(a) Ống tưới vườn khi để hở đầu ống, và khi ngón cái bịt một phần đầu ống. (b) Dòng nước chảy từ vòi nước rơi xuống. Hãy nhìn xem mỗi tia nước đi xa tới đâu, và bề rộng của dòng nước trên đường rơi.
:::

Hãy tưới vườn bằng ống tưới, @fig:flu-opening. Khi đầu ống để hở, nước tuôn ra và rơi xuống ngay gần chân bạn. Lấy ngón cái bịt một phần đầu ống, và một tia nước mảnh bay vượt qua cả khu vườn. Ngón cái không thêm chút nước nào, vì nó chỉ làm cho chỗ nước ra nhỏ lại. Bây giờ hãy nhìn một dòng nước nhỏ chảy chậm từ vòi nước trong bếp: dòng nước rộng ở gần vòi và hẹp dần khi rơi. Trong cả hai trường hợp, nước chảy nhanh hơn ở chỗ đường đi của nó hẹp. Vì sao nước chảy nhanh lên trong ống hẹp?

Chất lỏng hay chất khí đều chảy được, và ta gọi chung chúng là chất lưu. Chương này bắt đầu với chất lưu đứng yên. @sec:flu-pressure định nghĩa áp suất và tìm xem áp suất tăng theo độ sâu dưới nước ra sao. @sec:flu-buoyancy giải thích vì sao vật ở dưới nước có vẻ nhẹ đi, và khi nào vật nổi. @sec:flu-continuity theo dòng nước dọc theo một ống và trả lời câu hỏi về ống tưới. @sec:flu-bernoulli áp dụng sự bảo toàn năng lượng ở @sec:cen-mechanical-energy cho nước đang chảy, và tìm tốc độ của tia nước phun ra từ một lỗ trên bể. @sec:flu-bottle-lab kiểm tra tốc độ đó tại nhà bằng một cái chai, một cái khay và một điện thoại, và @sec:flu-misconceptions bàn về bốn quan niệm sai.

::: note {for=teachers}
Mục tiêu: phương trình Bernoulli là định luật bảo toàn năng lượng cho chất lưu đang chảy. Nhiều học sinh cho rằng chất lưu chảy càng nhanh thì áp suất càng lớn. Một số khác đã gặp câu chuyện "thời gian đi qua bằng nhau": không khí phía trên cánh máy bay phải gặp lại không khí phía dưới ở mép sau. Cách giúp: tiến hành thí nghiệm ống nằm ngang ở @fig:flu-pipe, khi nước đang chảy, như một thí nghiệm biểu diễn tương tác [@sokoloff1997]. Trước khi thu hẹp ống, hãy hỏi nước trong ống đứng trên phần hẹp sẽ dâng cao hơn hay hạ thấp hơn. Với cánh máy bay, cho học sinh thổi dọc theo mặt trên của một dải giấy treo xuống từ môi dưới. Dải giấy nâng lên vì không khí đi theo chỗ cong của nó và bị bẻ hướng xuống, nên không khí đẩy dải giấy lên. Thí nghiệm này không cho thấy không khí chuyển động nhanh hơn thì có áp suất thấp hơn. Hơi thở ra khỏi miệng ở áp suất của căn phòng. Một tờ giấy phẳng treo thẳng xuống cũng không chuyển động khi thổi không khí dọc theo một mặt của nó [@babinsky2003, pp. 498-500].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm áp suất dưới nước và áp suất của không khí;
- dùng định luật Archimedes để tìm lực đẩy Archimedes, và nói được khi nào vật nổi;
- dùng phương trình liên tục cho một ống và cho dòng nước chảy từ vòi;
- dùng phương trình Bernoulli như định luật bảo toàn năng lượng cho chất lưu, và tìm tốc độ của nước phun ra từ một lỗ;
- giải thích vì sao câu chuyện "thời gian đi qua bằng nhau" về cánh máy bay là sai.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:flu-ready
1. Tìm trọng lượng của một túi \qty{2.0}{kg}. (@sec:wgt-weight)
2. Tìm diện tích hình chữ nhật \qty{0.30}{m} nhân \qty{0.20}{m}, và diện tích hình tròn bán kính \qty{0.10}{m}. (math3:S12)
3. Quả bóng \qty{0.50}{kg} chuyển động với tốc độ \qty{4.0}{m/s}. Tìm động năng của quả bóng. Sau đó tìm độ tăng thế năng trọng trường của nó khi được nâng lên \qty{2.0}{m}. (@sec:kpe-kinetic-energy, @sec:kpe-gravity)
4. Hòn đá rơi từ trạng thái đứng yên qua độ cao \qty{5.0}{m}, không có lực cản của không khí. Dùng định luật bảo toàn cơ năng để tìm tốc độ của hòn đá ở cuối quãng rơi. (@sec:cen-mechanical-energy)
5. Quả bóng lăn ra khỏi mặt bàn cao \qty{0.80}{m} với tốc độ \qty{2.0}{m/s}. Quả bóng chạm đất cách bàn bao xa? (@sec:tdm-horizontal-launch)
6. Tìm $x$ dương thoả mãn $x^2 = 0{,}49$, và $x$ dương thoả mãn $x^2 = 19{,}6$. (math3:S15, Chương 2)
:::

## Dự đoán

Hãy nhìn lại dòng nước chảy từ vòi ở @fig:flu-opening. Nước rời vòi chậm và chảy nhanh dần khi rơi. Vì sao dòng nước hẹp dần trên đường rơi? Viết ra câu trả lời và lí do của bạn trước khi đọc tiếp; @sec:flu-continuity sẽ cho đáp án.
