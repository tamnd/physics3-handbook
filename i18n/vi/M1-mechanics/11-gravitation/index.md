---
title: Vạn vật hấp dẫn
source: content/M1-mechanics/11-gravitation/index.md
source_hash: "cb5d64ab"
translator: agent:m1ch11
reviewed_by: ""
---

::: figure fig:moon-falls {fig=m1-11-opening-moon-falls width=1}
Một phút trên đường đi của Mặt Trăng, không theo tỉ lệ. Nếu không có lực, Mặt Trăng sẽ tiếp tục đi theo đường thẳng. Trong một phút, nó rơi về phía Trái Đất, xuống dưới đường thẳng đó \qty{4.9}{m}. Một quả táo gần mặt đất cũng rơi \qty{4.9}{m} như vậy trong giây đầu tiên. Mặt Trăng ở xa tâm Trái Đất gấp 60 lần, và cần thời gian dài gấp 60 lần để rơi được quãng đường ấy.
:::

Vì sao Mặt Trăng không rơi xuống? Thật ra nó có rơi. Một vật chuyển động trên đường tròn có gia tốc hướng về tâm, nên Mặt Trăng luôn luôn rơi về phía Trái Đất. Nó chuyển động sang ngang đủ nhanh để không bao giờ đến gần hơn. @fig:moon-falls vẽ một phút trên đường đi của nó. Trong phút đó, Mặt Trăng rơi \qty{4.9}{m} xuống dưới đường thẳng mà nó sẽ đi theo nếu không có lực nào tác dụng lên nó.

Một quả táo gần mặt đất rơi \qty{4.9}{m} trong giây đầu tiên. Mặt Trăng rơi cùng quãng đường đó trong một phút, tức 60 giây. Quãng đường rơi tăng theo bình phương thời gian, nên gia tốc của Mặt Trăng nhỏ hơn gia tốc của quả táo $60^2 = 3600$ lần. Mặt Trăng cũng ở xa tâm Trái Đất hơn quả táo khoảng 60 lần. Newton thấy rằng hai con số này khớp nhau nếu lực hút của Trái Đất giảm theo nghịch đảo bình phương khoảng cách. Khi đó lực kéo quả táo rơi xuống và lực giữ Mặt Trăng trên quỹ đạo chỉ là một.

Chương này bắt đầu từ phép thử đó và đi đến định luật hấp dẫn của Newton cho hai chất điểm. Nhưng hành tinh không phải là một điểm, nên sau đó ta cộng lực hút của mọi phần của nó. Kết quả là một vật hình cầu hút như thể toàn bộ khối lượng tập trung ở tâm. Cũng phép cộng ấy cho trường bên trong Trái Đất. Từ công của lực, ta có thế năng $-GMm/r$ và tốc độ nhỏ nhất mà một vật cần để thoát khỏi một hành tinh. Cuối cùng ta trở về mặt đất, và bạn sẽ thấy vì sao $g$ thay đổi theo nơi đo trên Trái Đất. Bạn cũng sẽ thấy Cavendish đã cân Trái Đất vào năm 1798 như thế nào, với bốn quả cầu chì và một sợi dây mảnh.

## Mục tiêu

Sau chương này, bạn có thể:

- làm phép thử Mặt Trăng với số liệu thực, và chứng tỏ từ các vệ tinh của Sao Mộc rằng lực hút giảm theo nghịch đảo bình phương khoảng cách;
- dùng định luật hấp dẫn và tổng các lực để tìm trường hấp dẫn của một vài chất điểm, và tìm điểm tại đó trường bằng không;
- suy ra trường của một vỏ cầu mỏng, bên trong và bên ngoài, bằng tích phân theo các vành tròn, rồi dùng nó cho một quả cầu đặc và cho Trái Đất thực;
- suy ra thế năng $-GMm/r$ từ công của lực, và tốc độ thoát khỏi một hành tinh;
- đo $g$ tại nơi bạn ở bằng một con lắc gắn điện thoại, chính xác đến khoảng 0,2 phần trăm, và so sánh nó với công thức cho vĩ độ của bạn;
- tìm khối lượng riêng của Trái Đất từ 29 phép đo của Cavendish, cùng với độ bất định của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng chuyển động tròn của Chương 2, thế năng của Chương 6 và các tích phân trên mặt cầu của Math 3.0. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:gravitation-ready
1. Một vật chuyển động trên đường tròn bán kính \qty{2.0}{m}, cứ \qty{4.0}{s} được một vòng. Gia tốc hướng về tâm của nó bằng bao nhiêu? (Chương 2, chuyển động tròn đều)
2. Một lực trên một đường thẳng là $F_x = -k x$. Hãy cho một thế năng của lực này. (Chương 6, thế năng)
3. Một vỏ cầu mỏng có bán kính $R$. Viết diện tích của dải nằm giữa các góc cực $\theta$ và $\theta + \mathrm{d}\theta$. (math3:N2, Chương 11)
4. Một con lắc đơn có chiều dài \qty{1.00}{m}. Chu kì dao động nhỏ của nó bằng bao nhiêu, với $g = \qty{9.8}{m/s^2}$? (S17, Chương 10)
:::

## Dự đoán

Một đường hầm thẳng đi qua tâm, từ phía này sang phía kia của Trái Đất, như trên @fig:predict-tunnel. Trong đường hầm không có không khí. Bạn thả một quả bóng vào đó.

::: figure fig:predict-tunnel {fig=m1-11-predict-tunnel width=0.5}
Một đường hầm thẳng qua tâm Trái Đất. Một quả bóng rơi vào từ miệng trên.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Lực hút của Trái Đất lên quả bóng lớn hơn ở tâm hay ở nửa đường xuống? Quả bóng làm gì khi đến tâm? @sec:shell-theorem trả lời cả hai câu hỏi, và tìm thời gian quả bóng cần để đến phía bên kia.
