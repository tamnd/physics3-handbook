---
title: Nảy và va chạm
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/index.md
source_hash: "3620667e"
translator: agent
reviewed_by: ""
---

::: figure fig:bnc-opening {fig=b1-03-opening width=1}
Một quả bóng quần chạm một sàn cứng ở $\qty{5}{m/s}$, trong năm khung hình cách nhau $\qty{0.5}{ms}$. Hình vẽ lấy từ mô hình của @sec:bnc-where-energy-goes, không phải từ một bức ảnh. Quả bóng bị nén, mặt tiếp xúc phẳng của nó với sàn rộng ra rồi hẹp lại, và nó rời sàn với tốc độ nhỏ hơn tốc độ lúc tới. Vạch dưới mỗi khung hình là bề rộng của mặt tiếp xúc.
:::

Hãy thả một quả bóng quần từ một ngăn tủ. Nó chạm sàn với một tiếng đục và nảy lên vài xentimét. Bây giờ hãy giữ chính quả bóng đó trong nước ấm năm phút rồi thả lại. Nó nảy lên cao khoảng gấp đôi. Luật của môn này yêu cầu một quả bóng ở $\qty{23}{°C}$ nảy tới ít nhất $12$ phần trăm độ cao thả, và cùng quả bóng ở $\qty{45}{°C}$ nảy tới $25$ đến $30$ phần trăm [@wsf2021squashball]. Người chơi biết điều này: trước một trận đấu họ đánh bóng vài phút, và chỉ sau đó bóng mới nảy tốt. Một quả bóng quần vợt, một quả bóng bàn và một quả bóng rổ không thay đổi nhiều theo nhiệt độ của một căn phòng, nhưng mỗi quả đều mất một ít năng lượng ở mỗi lần nảy.

Câu hỏi của chương này là: vì sao một quả bóng quần lạnh gần như không nảy? Để trả lời, chúng ta cần biết năng lượng của một lần nảy đi đâu. Một quả bóng không phải là một điểm cứng. Nó bị nén trong vài mili giây, và trong thời gian đó sàn đẩy lên nó với một lực lớn hơn trọng lượng của nó nhiều lần (@fig:bnc-opening). Một phần công của sự nén quay lại khi quả bóng bật ra. Phần còn lại ở lại trong quả bóng dưới dạng nội năng.

Chương đi theo thứ tự này. Trước hết chúng ta đo hệ số phục hồi $e$ của M1 cho bóng của một số môn thể thao, cùng với độ bất định của nó. Sau đó chúng ta mô hình hoá một quả bóng như một lò xo và một bộ giảm chấn, và tìm thời gian tiếp xúc và năng lượng mất đi. Rồi chúng ta chuyển sang một quả bóng chạm đất theo một góc hoặc có xoáy, sang điểm ngọt của một cây gậy, và sang một quả bóng nhỏ nảy khỏi một quả bóng lớn. Một bài thực hành đo $e$ của một quả bóng quần khi lạnh và khi ấm từ âm thanh của các lần nảy.

## Mục tiêu

Sau chương này bạn có thể:

- đo hệ số phục hồi của một quả bóng từ các độ cao và từ thời gian giữa các lần nảy, và tìm độ bất định của mỗi cách;
- mô hình hoá một lần nảy như một khối lượng trên một lò xo có bộ giảm chấn, và tìm thời gian tiếp xúc và năng lượng mất đi từ mô hình;
- giải thích năng lượng mất đi của một lần nảy đi đâu, và vì sao lần nảy của một quả bóng quần phụ thuộc vào nhiệt độ của nó;
- giải thích lần nảy của một quả bóng chạm đất theo một góc, có hoặc không có xoáy, và vì sao một quả bóng đang lăn rời đất với 5/7 tốc độ dọc theo mặt đất của nó;
- tìm tâm va chạm của một cây gậy hoặc một thanh, và giải thích điểm ngọt;
- tìm tốc độ của một quả bóng nhỏ nảy khỏi một quả bóng lớn, và nêu các giới hạn của mô hình đàn hồi.

## Bạn đã sẵn sàng chưa?

Chương này dùng hệ số phục hồi và xung lượng của M1, mômen quán tính và chuyển động lăn của M1, và dao động tử tắt dần của M2. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:bnc-ready
1. Một quả bóng thả từ $\qty{2.0}{m}$ nảy lên tới $\qty{1.2}{m}$. Bỏ qua không khí. $e$ bằng bao nhiêu, và quả bóng giữ lại phần nào của động năng của nó ở lần nảy? (M1, @eq:e-from-heights)
2. Một quả bóng khối lượng $\qty{60}{g}$ chạm một bức tường ở $\qty{20}{m/s}$ và rời tường ở $\qty{15}{m/s}$ theo chiều ngược lại. Bức tường cho nó xung lượng bao nhiêu? (M1, @eq:impulse-momentum)
3. Mômen quán tính của một quả cầu đặc khối lượng $\qty{0.14}{kg}$ và bán kính $\qty{26}{mm}$ quanh một trục qua tâm của nó là bao nhiêu? (M1, @eq:i-ball)
4. Một quả bóng bán kính $\qty{3.0}{cm}$ lăn không trượt ở $\qty{1.5}{m/s}$. Tốc độ góc của nó là bao nhiêu? (M1, @eq:rolling-condition)
5. Một khối lượng trên một lò xo có bộ giảm chấn có $\omega_0 = \qty{600}{rad/s}$ và $\gamma = \qty{200}{s^{-1}}$. Tần số góc $\omega_\mathrm{d}$ của dao động của nó là bao nhiêu? (M2, @eq:dmp-omega-d)
:::

## Dự đoán

@fig:bnc-predict cho thấy hai thí nghiệm. Trong thí nghiệm thứ nhất, một quả bóng quần được thả từ $\qty{1}{m}$, một lần ở nhiệt độ của căn phòng và một lần sau năm phút trong nước ấm. Trong thí nghiệm thứ hai, một quả bóng bàn nằm trên một quả bóng rổ, và hai quả được thả cùng nhau từ $\qty{1}{m}$.

::: figure fig:bnc-predict {fig=b1-03-predict width=0.8}
Bên trái: một quả bóng quần thả từ $\qty{1}{m}$, khi lạnh và khi ấm. Bên phải: một quả bóng bàn trên một quả bóng rổ, thả cùng nhau từ $\qty{1}{m}$. Các dấu hỏi hỏi mỗi quả bóng nảy lên cao bao nhiêu. Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Quả bóng quần ấm nảy cao hơn, cao bằng, hay thấp hơn quả bóng lạnh, và phần chênh lệch năng lượng đi đâu? Quả bóng bàn nảy lên tới $\qty{1}{m}$, tới $\qty{2}{m}$ hay cao hơn? @sec:bnc-where-energy-goes trả lời câu hỏi thứ nhất, và @sec:bnc-stacked-balls trả lời câu hỏi thứ hai.
