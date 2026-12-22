---
title: Chạy và nhảy
source: content/B1-physics-of-everyday-things/02-running-and-jumping/index.md
source_hash: "586886b6"
translator: agent
reviewed_by: ""
---

::: figure fig:jmp-opening {fig=b1-02-opening width=1}
Bản ghi của bàn đo lực cho một lần bật nhảy tại chỗ, của một người $\qty{70}{kg}$. Đường cong là lực thẳng đứng của sàn lên bàn chân, $F_\mathrm{N}$, chia cho trọng lượng $mg$, theo thời gian. Bản ghi là một mô hình do chương trình của hình tạo ra, không phải một phép đo; dạng của nó là dạng của các bản ghi của những lần nhảy thật [@linthorne2001b]. Các hình người que cho thấy các pha: người đứng yên, nhún xuống, đẩy, rời sàn ở $\qty{1.10}{s}$, bay trong $\qty{0.572}{s}$ và tiếp đất. Đường nét đứt là trọng lượng.
:::

Hãy đứng lên một cái cân trong phòng tắm và nhảy. Kim cân dao động. Trước hết nó giảm xuống dưới trọng lượng của bạn, sau đó nó tăng lên cao hơn nhiều, rồi nó chỉ số không khi bạn ở trên không, và nó lại dao động lên cao khi bạn tiếp đất. Một bàn đo lực trong phòng thí nghiệm thể thao là một cái cân cứng loại này, đọc lực hàng trăm lần mỗi giây. @fig:jmp-opening cho thấy bản ghi của một lần nhảy. Mọi tác dụng của sàn lên người nhảy đều ở trong đường cong này. Từ đường cong, chúng ta có thể tìm người nhảy rời sàn nhanh bao nhiêu, khối tâm lên cao bao nhiêu và chân cho công suất bao nhiêu.

Câu hỏi của chương này là: bạn có thể nhảy cao bao nhiêu, và vì sao một con bọ chét có thể nhảy cao gần bằng bạn? Một người bật nhảy tại chỗ nâng khối tâm lên khoảng 0,3 tới 0,5 m. Một con bọ chét dài vài milimét, nhưng nó nhảy tới một độ cao mà chúng ta có thể so sánh với độ cao của chúng ta. Để giải thích điều này, chúng ta cần lực của mặt đất, xung lượng và công của nó, rồi một mô hình của chân và một lập luận từ kích thước.

Chương đi theo thứ tự này. Trước hết chúng ta tìm độ cao của một lần nhảy theo ba cách: từ tốc độ rời đất, từ thời gian trên không và từ lực lên mặt đất. Sau đó chúng ta tìm công suất của chân. Rồi chúng ta chuyển sang chạy, khi bàn chân đẩy xuống trong một thời gian ngắn ở mỗi bước, và chúng ta mô hình hoá chân như một lò xo. Cuối cùng, chúng ta hỏi kích thước của một con vật thay đổi cú nhảy của nó như thế nào. Một bài thực hành đo cú nhảy của chính bạn bằng một chiếc điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- tìm độ cao của một lần nhảy từ tốc độ rời đất, từ thời gian bay và từ lực lên mặt đất theo thời gian, và nêu các điều kiện của mỗi phương pháp;
- dùng xung lượng của phản lực của mặt đất (M1) để tìm tốc độ rời đất của một lần nhảy;
- ước lượng công suất trung bình và công suất đỉnh của chân trong một lần nhảy, và dùng một hệ thức đo được giữa công suất, độ cao nhảy và khối lượng trong phạm vi của nó;
- giải thích tốc độ chạy tối đa bằng lực lên mặt đất trong một lần tiếp xúc ngắn, không phải bằng đôi chân nhanh;
- mô hình hoá một chân đang chạy như một lò xo với một khối lượng, và tìm thời gian tiếp xúc và độ cứng của chân;
- dùng quy luật tỉ lệ để giải thích vì sao các con vật có kích thước khác nhau nhảy tới các độ cao gần nhau, và vì sao các kỉ lục nhảy tăng ngày càng ít.

## Bạn đã sẵn sàng chưa?

Chương này dùng vật ném, xung lượng, công suất và khối lượng gắn với lò xo của M1, và tích phân như một diện tích. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:jmp-ready
1. Một quả bóng rời tay bạn thẳng lên ở $\qty{3.0}{m/s}$. Khi không có không khí, nó lên cao bao nhiêu so với tay bạn, và nó cần bao lâu để lên tới đỉnh? (M1, @mod:projectile)
2. Một hợp lực $\qty{140}{N}$ tác dụng trong $\qty{0.50}{s}$ lên một vật $\qty{70}{kg}$ đang đứng yên. Tốc độ của vật lúc cuối là bao nhiêu? (M1, @eq:impulse-momentum)
3. Một lực $\qty{600}{N}$ đẩy một vật dọc theo vận tốc $\qty{2.0}{m/s}$ của nó. Lực cho công suất bao nhiêu? (M1, @eq:power-force-velocity)
4. Một khối lượng $\qty{70}{kg}$ treo trên một lò xo có độ cứng $\qty{20}{kN/m}$. Tìm tần số góc và chu kì dao động của nó. (M1, @eq:oscillator-omega)
5. Một lực tăng đều từ $0$ tới $\qty{1000}{N}$ trong $\qty{0.20}{s}$. Diện tích dưới đồ thị của lực theo thời gian là bao nhiêu, và đơn vị của nó là gì? (math3:N1, Chương 10)
:::

## Dự đoán

@fig:jmp-predict cho thấy hai người ở trên không phía trên một sàn nhà. Cả hai bật nhảy thẳng lên tại chỗ, và cả hai tiếp đất ở cùng tư thế như khi rời đất. Người A ở trên không trong $\qty{0.30}{s}$. Người B ở trên không trong $\qty{0.60}{s}$, lâu gấp đôi.

::: figure fig:jmp-predict {fig=b1-02-predict width=0.6}
Hai người ở trên không, A và B, phía trên sàn. A ở trên không trong $\qty{0.30}{s}$ và B trong $\qty{0.60}{s}$. Các mũi tên hỏi khối tâm của mỗi người lên cao bao nhiêu. Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Khối tâm của B lên cao bằng của A, cao gấp đôi hay cao gấp bốn lần? Và một câu hỏi thứ hai: một con bọ chét có khối lượng nhỏ hơn một phần triệu khối lượng của bạn. Nó nhảy tới một phần triệu độ cao của bạn, tới một phần nghìn, hay tới một độ cao gần với độ cao của bạn? @sec:jmp-standing-jump trả lời câu hỏi thứ nhất, và @sec:jmp-scaling trả lời câu hỏi thứ hai.
