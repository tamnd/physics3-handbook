---
title: Xe đạp và thăng bằng
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/index.md
source_hash: "36467f04"
translator: agent
reviewed_by: ""
---

::: figure fig:bik-opening {fig=b1-05-opening width=1}
Vết bánh của chiếc xe đạp đã chạy từ trái sang phải trên nền đất ướt, nhìn từ trên xuống. Bánh sau để lại đường cong trơn. Vết bánh trước lượn ra xa hơn về mỗi bên và cắt vết bánh sau hết lần này đến lần khác. Hình được vẽ từ mô hình của hai vết bánh, không phải ảnh chụp.
:::

Hãy đạp xe qua đoạn đường ướt rồi nhìn lại phía sau (@fig:bik-opening). Bạn thấy hai vệt chứ không phải một. Bánh sau để lại đường cong trơn. Bánh trước để lại đường lượn quanh nó, lúc sang bên này, lúc sang bên kia. Mỗi lần lượn như vậy là một lần xoay nhẹ tay lái đã giữ cho xe khỏi đổ.

Vậy vì sao xe đạp đang chạy thì đứng được, còn xe đứng yên thì đổ? Đó là câu hỏi của chương này. Xe đạp đứng trên hai bánh mỏng xếp thành một hàng, nên chân đế chỉ là một đường không có bề rộng. Buông tay khỏi chiếc xe đứng yên, nó đổ trong khoảng một giây. Thế nhưng trẻ con vẫn đi được xe đạp, và chiếc xe không người lái được đẩy đi có thể lăn một quãng dài rồi mới đổ. Câu trả lời nằm ở việc lái. Người đi xe giữ xe đứng bằng cách lái hai bánh trở lại dưới khối tâm. Ở một số tốc độ, xe còn tự lái lấy.

Trước hết ta coi chiếc xe đứng yên như con lắc ngược. Ta tìm xem nó đổ nhanh đến đâu, và việc lái kéo nó trở lại ra sao. Sau đó ta tìm góc nghiêng khi rẽ và giới hạn mà ma sát đặt ra cho góc ấy. Từ đó ta hiểu vì sao muốn rẽ trái thì trước hết phải lái sang phải. Tiếp theo là hình học của phuộc, góc cổ lái và khoảng vết, cùng các mômen lực làm quay bánh trước. Rồi ta gặp chiếc xe đạp tự chạy vững khi vượt một tốc độ nào đó, và mô hình đã được đo của nó. Cuối cùng ta tìm công suất để chạy ở một tốc độ và cú dừng gấp nhất trước khi xe lật qua bánh trước. Bài thực hành đẩy chiếc xe không người lái ở năm tốc độ.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích rằng người đi xe giữ thăng bằng bằng cách lái hai bánh xuống dưới khối tâm, và ước lượng xe đạp đứng yên đổ nhanh đến đâu;
- tìm góc nghiêng khi rẽ đều từ tốc độ và bán kính, tìm bán kính nhỏ nhất mà ma sát cho phép, và giải thích đánh lái ngược;
- mô tả hình học của bộ lái gồm góc cổ lái, độ lệch phuộc và khoảng vết, rồi tìm khoảng vết và các mômen lực do nó sinh ra;
- giải thích sự tự ổn định, và nói con quay của bánh trước và khoảng vết góp phần gì vào đó, không góp phần gì;
- tìm công suất để chạy ở một tốc độ từ lực cản lăn và lực cản không khí, và độ giảm tốc lớn nhất trước khi xe lật qua bánh trước.

## Bạn đã sẵn sàng chưa?

Chương này dùng gia tốc hướng tâm, lực ma sát nghỉ và mômen lực của M1. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ ghi sau câu hỏi.

::: check chk:bik-ready
1. Người đi xe chạy với tốc độ $\qty{5.0}{m/s}$ trên đường tròn bán kính $\qty{10}{m}$. Gia tốc hướng tâm bằng bao nhiêu? (M1, @eq:centripetal-acceleration)
2. Hệ số ma sát nghỉ giữa lốp và mặt đường là 0,80, phản lực pháp tuyến lên lốp là $\qty{785}{N}$. Mặt đường tạo ra lực ma sát lớn nhất bằng bao nhiêu? (M1, @eq:static-friction)
3. Lực $\qty{300}{N}$ tác dụng lên vật ở khoảng cách vuông góc $\qty{0.050}{m}$ tính từ một trục. Mômen lực đối với trục có độ lớn bao nhiêu? (M1, @eq:torque)
4. Hãy tìm $\tan 20°$, và góc có tang bằng 0,50.
5. Hãy đổi $\qty{20}{km/h}$ ra mét trên giây.
:::

## Dự đoán

@fig:bik-predict nêu hai câu hỏi. Bên trái, người đi xe dừng ở đèn đỏ mà không đặt chân xuống đất. Bên phải, người đi xe trên đường thẳng muốn rẽ sang trái.

::: figure fig:bik-predict {fig=b1-05-predict width=0.85}
Bên trái: xe đạp và người đi xe nhìn từ phía sau, đứng yên và nghiêng 5°. Bao lâu thì xe đổ? Bên phải: người đi xe nhìn từ trên xuống, trên đường thẳng trước khúc cua sang trái. Người ấy xoay tay lái về phía nào trước tiên? Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Chiếc xe đứng yên đổ trong một phần mười giây, trong khoảng một giây hay trong mười giây? Để bắt đầu rẽ trái, người đi xe xoay tay lái sang trái hay sang phải trước? @sec:bik-balance-by-steering trả lời câu thứ nhất, còn @sec:bik-turning trả lời câu thứ hai.
