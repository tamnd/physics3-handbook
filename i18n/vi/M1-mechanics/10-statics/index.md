---
title: Tĩnh học
source: content/M1-mechanics/10-statics/index.md
source_hash: "0aeaab3a"
translator: agent:m1ch10
reviewed_by: ""
---

::: figure fig:opening-ladder-angles {fig=m1-10-opening-ladder-angles width=1}
Một cây thước dài $\qty{30}{cm}$ dựa vào thành một cái hộp đặt trên một tờ giấy, ở năm góc khác nhau so với mặt bàn. Từ $75^\circ$ xuống đến $55^\circ$, thước đứng yên ở chỗ bạn đặt. Ở $48^\circ$, chân thước trượt ra và thước đổ. Với hệ số ma sát $\mu_f = 0{,}35$ ở chân thước và $\mu_w = 0{,}30$ ở thành hộp, mô hình của @sec:ladder dự đoán rằng một cây thước đồng chất sẽ trượt khi góc nhỏ hơn $52^\circ$. Dải tô màu trên thang chia độ đánh dấu các góc nhỏ hơn giới hạn đó.
:::

Hãy dựa một cây thước vào thành một cái hộp, như @fig:opening-ladder-angles cho thấy. Khi dựng dốc, thước đứng yên. Hạ đầu trên của thước xuống từng chút một, đến một góc nào đó chân thước trượt ra và thước đổ nằm xuống. Một cái thang dựa vào tường cũng như vậy, và ngã từ thang là một trong những tai nạn thường gặp nhất trong nhà. Ở góc nào thì cái thang bị trượt? Vì sao một người đứng cao trên thang làm thang dễ trượt hơn, còn cũng người đó đứng ở bậc thấp nhất thì không?

Trong chương này không có gì chuyển động, và đó chính là chủ đề của chương. Một vật đứng yên có gia tốc bằng không, nên các định luật Newton cho ta các phương trình, chứ không cho chuyển động. Các lực tác dụng lên vật phải có tổng bằng không, và tác dụng làm quay của chúng, tức các mômen lực, cũng phải có tổng bằng không. Trong mặt phẳng, đó là ba phương trình. Với ba phương trình này, bạn tìm được lực trong sợi cáp giữ một tấm biển, tải trọng trên mỗi gối đỡ của một cây cầu và lực kéo của cơ trong cánh tay bạn. Bạn cũng tìm được góc mà tại đó cây thước bị trượt. Cũng các phương trình đó cho thấy chúng dừng lại ở đâu: một cái bàn bốn chân có nhiều lực chưa biết hơn số phương trình, và mô hình vật rắn của chương này không thể cho biết các chân chia nhau tải trọng như thế nào.

Câu hỏi cuối cùng là một vật đang đứng yên có còn đứng yên sau một cú đẩy nhẹ hay không. Một cái hộp bị nghiêng ít sẽ ngả trở lại; một cái hộp bị nghiêng nhiều sẽ đổ. Độ cao của trọng tâm quyết định trường hợp nào xảy ra, thông qua giản đồ năng lượng của Chương 6. Tháp nghiêng Pisa nghiêng dần thêm suốt tám thế kỉ. Tháp đã gần sụp đổ ở một độ nghiêng thấp hơn nhiều so với giới hạn của một tòa tháp cứng, vì lớp đất dưới tháp bị lún.

## Mục tiêu

Sau chương này, bạn có thể:

- viết hai điều kiện cân bằng của một vật rắn, dưới dạng ba phương trình trong mặt phẳng, và giải chúng để tìm các lực chưa biết;
- chứng minh rằng mômen lực của một hệ lực có tổng bằng không là như nhau đối với mọi điểm, và dùng điều này để chọn điểm làm cho các phương trình ngắn gọn;
- tìm trọng tâm của một vật bằng thí nghiệm, với một dây dọi hay hai cái cân, và bằng tính toán;
- tìm các lực đỡ của dầm, đòn bẩy, dầm công xôn và giàn đơn giản, và lực của một cơ;
- nhận biết khi nào một bài toán là siêu tĩnh, và vì sao mô hình vật rắn không dùng được ở đó;
- dự đoán góc mà tại đó một cái thang bị trượt từ các hệ số ma sát đo được, với sai số trong phạm vi $3^\circ$;
- xác định một vị trí cân bằng có bền hay không từ độ cao của trọng tâm, và tìm góc mà tại đó một vật bị lật.

## Bạn đã sẵn sàng chưa?

Chương này dùng mômen lực của Chương 8, lực ma sát của Chương 4, khối tâm của Chương 5 và giản đồ năng lượng của Chương 6. Chương này cũng giải các hệ phương trình tuyến tính nhỏ. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:statics-ready
1. Bạn đẩy một cái cờ lê với lực $\qty{20}{N}$ vuông góc với tay cầm, cách tâm bu lông $\qty{0.25}{m}$. Độ lớn của mômen lực đối với bu lông bằng bao nhiêu? (Chương 8, mômen lực)
2. Một cái hộp $\qty{12}{kg}$ đặt trên sàn với $\mu_s = 0{,}50$. Lực đẩy theo phương ngang lớn nhất mà không làm hộp trượt bằng bao nhiêu? (Chương 4, lực ma sát nghỉ)
3. Một vật $\qty{2.0}{kg}$ ở $x = 0$ và một vật $\qty{3.0}{kg}$ ở $x = \qty{1.0}{m}$. Khối tâm của chúng ở đâu? (@sec:centre-of-mass)
4. Một vật chuyển động trên một đường thẳng với thế năng $U(x) = U_0\cos(x/b)$, trong đó $U_0 > 0$. Vị trí cân bằng tại $x = 0$ là bền hay không bền? (@sec:energy-diagrams)
5. Giải hệ $2a + b = 7$ và $a - b = -1$ để tìm $a$ và $b$. (math3:A1, Chương 2)
:::

## Dự đoán

Một người leo lên một cái thang đặt trên sàn nhám và dựa vào một bức tường nhẵn, như @fig:predict-ladder-climber cho thấy. Góc nghiêng của thang không đổi.

::: figure fig:predict-ladder-climber {fig=m1-10-predict-ladder-climber width=1}
Cùng một cái thang dựa vào bức tường nhẵn, với một người đứng ở bậc thấp nhất (trái) và ở gần đỉnh (phải). Hình nào gần với lúc thang trượt hơn?
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Thang dễ trượt hơn khi người đứng gần chân thang hay gần đỉnh thang? Câu trả lời có phụ thuộc vào khối lượng của người đó không? @sec:ladder trả lời cả hai câu hỏi bằng một phương trình.
