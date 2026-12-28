---
title: Mômen lực và cân bằng
source: content/S15-energy-momentum-and-rotation/09-torque-and-balance/index.md
source_hash: "59856d43"
translator: agent
reviewed_by: ""
---

::: figure fig:trq-opening {fig=s15-09-opening width=0.9}
Người thợ sơn đứng ở khoảng giữa một cái thang nhẹ dựa vào tường. Hãy nhìn nửa bên phải: riêng cái thang với bốn lực tác dụng lên nó. Mỗi lực được vẽ tại điểm đặt của lực đó.
:::

Một người thợ sơn đứng ở khoảng giữa cái thang dựa vào tường, @fig:trq-opening. Mặt đất đẩy chân thang lên, và lực ma sát của mặt đất giữ cho chân thang không trượt ra. Tường đẩy vào đầu trên của thang, còn hai bàn chân người thợ sơn đè xuống một bậc thang. Mỗi lực này có thể gây ra hai tác dụng: làm thang dịch chuyển, và làm thang quay quanh một đầu. Nếu chân thang trượt ra, đầu trên trượt xuống dọc theo tường, thang quay và đổ sập xuống đất. Khi nào thì thang bị trượt?

Chương này nghiên cứu tác dụng làm quay của lực, gọi là mômen lực. @sec:trq-turning-effect định nghĩa mômen lực đối với một trục quay, và @sec:trq-angle tìm mômen của lực đặt xiên. @sec:trq-balance nêu hai điều kiện để vật đứng yên. @sec:trq-beams dùng hai điều kiện đó cho bập bênh, thanh dầm và chính cẳng tay của bạn. Với hai điều kiện này, @sec:trq-ladder quay lại với cái thang và tìm xem khi nào thang bị trượt, còn @sec:trq-stability tìm xem khi nào vật bị lật. Trong bài thực hành ở @sec:trq-ladder-lab, bạn đo ma sát của một cây thước kẻ dựa vào hộp. @sec:trq-misconceptions bàn về bốn quan niệm sai về mômen lực và cân bằng.

::: note {for=teachers}
Mục tiêu: không chỉ độ lớn mà cả điểm đặt và hướng của lực quyết định tác dụng làm quay của lực. Nhiều học sinh nghĩ rằng chỉ độ lớn của lực là quan trọng, và mỗi vật có một trục quay cố định. Nhiều học sinh cũng nghĩ rằng vật cân bằng tại điểm mà khối lượng ở hai bên bằng nhau [@ortiz2005]. Cách giúp: cho một học sinh đẩy mở cửa ở gần bản lề, rồi ở tay nắm cửa. Đặt thăng bằng một thước mét có treo quả nặng ở nhiều chỗ. Để học sinh tự chọn trục quay sao cho một lực chưa biết bị loại ra. Theo trình tự của AP Physics 1: mômen lực trước, cân bằng sau. Hãy yêu cầu học sinh giải thích vì sao chọn trục quay hay cách giải đó, không chỉ nêu con số. Tiến hành phần Dự đoán dưới đây như một thí nghiệm biểu diễn tương tác [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm mômen của một lực đối với một trục quay, từ cánh tay đòn và từ $rF\sin\theta$;
- phát biểu hai điều kiện để một vật ở trạng thái cân bằng, và dùng chúng cho bập bênh, thanh dầm và cẳng tay;
- tìm lực ma sát nhỏ nhất cần cho cái thang đặt ở một góc cho trước;
- cho biết khi nào một vật bị lật, và mặt chân đế cùng khối tâm quyết định điều đó như thế nào.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:trq-ready
1. Tìm trọng lượng của người thợ sơn \qty{70}{kg}. (@sec:wgt-weight)
2. Quyển sách nằm yên trên mặt bàn. Vẽ giản đồ lực của quyển sách và gọi tên từng lực tác dụng lên nó. (@sec:trd-fbd)
3. Cái đèn treo đứng yên dưới một sợi dây. Cho biết hợp lực tác dụng lên đèn. (@sec:inr-equilibrium)
4. Tam giác vuông có cạnh huyền \qty{0.50}{m}. Tìm cạnh đối của góc \qty{30}{°} trong tam giác đó. (@sec:fan-sine-cosine)
5. Thước mét đồng chất cân bằng trên một ngón tay ở đâu, và vì sao lại ở đó? (@sec:cmo-balance)
:::

## Dự đoán

Hai người thợ sơn dùng cùng một cái thang, @fig:trq-predict. Một người dựng thang dốc, hợp với mặt đất góc \qty{75}{°}, người kia đặt thang thoải, ở góc \qty{55}{°}. Mỗi người đứng ở khoảng giữa thang. Chân thang nào dễ bị trượt hơn? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:trq-ladder.

::: figure fig:trq-predict {fig=s15-09-predict width=0.7}
Cùng một cái thang, dựng dốc và đặt thoải, mỗi thang có một người thợ sơn đứng ở khoảng giữa. Hãy dự đoán thang nào bị trượt trước.
:::
