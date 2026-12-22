---
title: Xe đạp và thăng bằng
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/index.md
source_hash: "603e2646"
translator: agent
reviewed_by: ""
---

::: figure fig:bik-opening {fig=b1-05-opening width=1}
Các vết bánh của một chiếc xe đạp đã chạy từ trái sang phải trên nền đất ướt, nhìn từ trên xuống. Vết của bánh sau là đường cong trơn. Vết của bánh trước lượn ra xa hơn về mỗi bên và cắt vết bánh sau nhiều lần. Hình được vẽ từ một mô hình của hai vết bánh, không phải một bức ảnh.
:::

Hãy đạp xe qua một con đường ướt và nhìn lại các vết bánh (@fig:bik-opening). Có hai đường, không phải một. Bánh sau để lại một đường cong trơn. Bánh trước để lại một đường lượn quanh nó, lúc sang bên này, lúc sang bên kia. Mỗi lần lượn của vết bánh trước là một lần xoay nhỏ của tay lái đã giữ cho xe đứng.

Câu hỏi của chương này là: vì sao một chiếc xe đạp đang chạy thì đứng được, còn một chiếc đứng yên thì đổ? Một chiếc xe đạp đứng trên hai bánh mỏng nằm trên một đường thẳng, nên chân đế của nó là một đường không có bề rộng. Buông một chiếc xe đạp đứng yên ra và nó đổ trong khoảng một giây. Thế nhưng một đứa trẻ có thể đi xe đạp, và một chiếc xe đạp không có người lái được đẩy đi có thể lăn một quãng dài trước khi đổ. Câu trả lời nằm ở việc lái. Người đi xe giữ cho xe đứng bằng cách lái các bánh trở lại dưới khối tâm, và ở một số tốc độ chiếc xe tự lái lấy.

Chương đi theo thứ tự này. Trước hết chúng ta xem một chiếc xe đạp đứng yên như một con lắc ngược và tìm xem nó đổ nhanh thế nào, và việc lái đưa nó trở lại ra sao. Sau đó chúng ta tìm góc nghiêng khi rẽ và giới hạn mà ma sát đặt lên nó, và chúng ta thấy vì sao muốn rẽ sang trái thì trước hết bạn phải lái sang phải. Rồi chúng ta xem hình học của phuộc, góc cổ lái và khoảng vết, và các mômen lực làm quay bánh trước. Tiếp theo chúng ta gặp chiếc xe đạp tự chạy vững trên một tốc độ nào đó, và mô hình đã được đo của nó. Cuối cùng chúng ta tìm công suất để chạy ở một tốc độ và lần dừng gấp nhất trước khi xe lật qua bánh trước. Một bài thực hành đẩy một chiếc xe đạp không có người lái ở năm tốc độ.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích rằng người đi xe giữ thăng bằng cho xe đạp bằng cách lái các bánh xuống dưới khối tâm, và ước lượng một chiếc xe đạp đứng yên đổ nhanh thế nào;
- tìm góc nghiêng trong một lần rẽ đều từ tốc độ và bán kính, và bán kính nhỏ nhất mà ma sát cho phép, và giải thích đánh lái ngược;
- mô tả hình học của bộ lái, góc cổ lái, độ lệch phuộc và khoảng vết, và tìm khoảng vết và các mômen lực mà nó tạo ra;
- giải thích sự tự ổn định, và nói con quay của bánh trước và khoảng vết thêm gì vào nó và không thêm gì;
- tìm công suất để chạy ở một tốc độ từ lực cản lăn và lực cản của không khí, và độ giảm tốc lớn nhất trước khi xe lật qua bánh trước.

## Bạn đã sẵn sàng chưa?

Chương này dùng gia tốc hướng tâm, lực ma sát nghỉ và mômen lực của M1. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:bik-ready
1. Một người đi xe chuyển động với tốc độ $\qty{5.0}{m/s}$ trên một đường tròn bán kính $\qty{10}{m}$. Gia tốc hướng tâm là bao nhiêu? (M1, @eq:centripetal-acceleration)
2. Hệ số ma sát nghỉ giữa một lốp xe và mặt đường là 0,80, và phản lực pháp tuyến lên lốp là $\qty{785}{N}$. Lực ma sát lớn nhất mà mặt đường có thể tạo ra là bao nhiêu? (M1, @eq:static-friction)
3. Một lực $\qty{300}{N}$ tác dụng lên một vật ở khoảng cách vuông góc $\qty{0.050}{m}$ tính từ một trục. Độ lớn mômen lực của nó đối với trục là bao nhiêu? (M1, @eq:torque)
4. Hãy tìm $\tan 20°$, và góc có tang bằng 0,50.
5. Hãy viết $\qty{20}{km/h}$ theo mét trên giây.
:::

## Dự đoán

@fig:bik-predict cho thấy hai câu hỏi. Bên trái, một người đi xe dừng ở đèn đỏ và không đặt chân xuống đất. Bên phải, một người đi xe trên một con đường thẳng muốn rẽ sang trái.

::: figure fig:bik-predict {fig=b1-05-predict width=0.85}
Bên trái: một chiếc xe đạp và người đi xe, nhìn từ phía sau, đứng yên và nghiêng 5°. Xe mất bao lâu để đổ? Bên phải: một người đi xe nhìn từ trên xuống, trên một con đường thẳng trước một khúc cua sang trái. Người đi xe xoay tay lái về phía nào trước tiên? Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Chiếc xe đạp đứng yên đổ trong một phần mười giây, trong khoảng một giây hay trong mười giây? Để bắt đầu rẽ sang trái, người đi xe xoay tay lái sang trái hay sang phải trước tiên? @sec:bik-balance-by-steering trả lời câu hỏi thứ nhất, và @sec:bik-turning trả lời câu hỏi thứ hai.
