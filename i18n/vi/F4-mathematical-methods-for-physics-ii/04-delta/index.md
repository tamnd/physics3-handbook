---
title: Hàm delta Dirac
source: content/F4-mathematical-methods-for-physics-ii/04-delta/index.md
source_hash: "1fab1b60"
translator: agent
reviewed_by: ""
---

Lấy đầu bút chì gõ nhẹ vào ly rượu vang. Bút chạm vào ly chừng một phần mười mili giây, còn ly ngân suốt một giây (@fig:dlt-opening). Vì sao cú đẩy gần như không kéo dài chút nào lại truyền cho ly một cú hích hữu hạn? Cú hích phụ thuộc vào diện tích dưới đường lực, tức xung lượng, và hầu như không phụ thuộc vào thời gian lực tác dụng. Cú đẩy có xung lượng mà không có bề dài là hàm delta Dirac, công cụ của chương này.

::: figure fig:dlt-opening {fig=f4-04-opening width=1}
(a) Bút chì gõ vào miệng ly rượu vang, và chiếc điện thoại đặt gần đó ghi lại âm thanh. (b) Mô hình lực của cú gõ: nửa hình sin kéo dài \qty{0.10}{ms}, với đỉnh \qty{157}{N} và xung lượng \qty{0.010}{N s}. (c) Mô hình tiếng ngân theo sau, vẽ bằng đường bao: âm \qty{880}{Hz} có biên độ giảm $e$ lần sau \qty{0.40}{s}. (d) \qty{5}{ms} đầu tiên của cùng tiếng ngân, thấy rõ từng chu kì.
:::

Vì sao phải quan tâm đến một cú gõ? Cái ly, sợi dây đàn hay mạch điện đáp ứng tỉ lệ với cú đẩy thì cộng các đáp ứng lại với nhau. Khi đó mọi lực đều là dãy các cú hích ngắn, mỗi cú tại một thời điểm. Đáp ứng với lực là tổng các tiếng ngân mà các cú hích khởi ra. Vì thế tiếng ngân sau một cú gõ cho biết ly đáp ứng thế nào với mọi cú đẩy khác.

Hàm delta xuất hiện ở bất cứ chỗ nào vật lí coi một vật là điểm. Điện tích điểm là điện tích nằm trên quả cầu nhỏ tới mức không đáng kể. Tiếng tách là xung ngắn tới mức không đáng kể, còn vạch phổ là đỉnh hẹp tới mức không phân giải được. Mỗi lần như thế, chi tiết của hình dạng biến mất và chỉ diện tích ở lại. Hàm delta là quy tắc giữ diện tích và quên hình dạng.

Trước hết, chương dựng hàm delta như giới hạn của các xung hẹp có diện tích cố định, rồi nêu đơn vị và quy tắc chọn lọc của nó (@sec:dlt-impulse). Sau đó chương tìm xem phép giãn và phép đổi biến làm gì với hàm delta, và hàm bậc thang nhảy ra sao (@sec:dlt-rules). Hàm delta trong không gian cho mật độ của điện tích điểm, của dây và của mặt tích điện, cùng toán tử Laplace của $1/r$ (@sec:dlt-point-sources). Biến đổi của hàm delta là phẳng, còn dãy hàm delta có biến đổi cũng là dãy hàm delta (@sec:dlt-fourier). Nửa sau của chương tìm tiếng ngân của dao động tử sau một cú hích, và đáp ứng với mọi cú đẩy dưới dạng tích chập. Nó cũng nói hàm delta thực chất là gì, và đo tiếng ngân của một chiếc ly thật.

Math 3.0 cho các chứng minh. Phân bố và hàm delta có trong math3:N7 và math3:N8, còn định lí divergence có trong math3:N2. Ở đây mỗi quy tắc đi kèm hình các xung hẹp tuân theo nó, còn mỗi phương pháp kết thúc bằng con số bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả cú đẩy ngắn bằng xung lượng, và hàm delta như giới hạn của các xung hẹp có diện tích cố định, cùng đơn vị của nó;
- dùng quy tắc chọn lọc, $\delta(ax)$, $\delta(g(x))$ và hàm bậc thang $\Theta$ với $\Theta' = \delta$;
- viết mật độ của điện tích điểm, điện tích dây và điện tích mặt bằng hàm delta, và chứng tỏ $\nabla^2(1/r) = -4\pi\,\delta^3(\mathbf{r})$;
- dùng biến đổi của hàm delta và của hàm lược;
- tìm đáp ứng xung của dao động tử, và đáp ứng với mọi lực dưới dạng tích chập;
- giải thích vì sao hàm delta không phải là hàm số, và nó có nghĩa gì khi là hàm suy rộng.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên bốn công cụ đã gặp. Xung lượng lấy từ M1, Chương 5, còn định lí divergence từ F3, Chương 8. Dao động tử tắt dần lấy từ M2, Chương 2, còn phép biến đổi từ Chương 3. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:dlt-ready
1. Quả bóng \qty{0.057}{kg} bay tới với tốc độ \qty{20}{m/s} và bật ra theo chiều ngược lại với tốc độ \qty{20}{m/s}. Vợt đã truyền cho bóng xung lượng bao nhiêu? (M1, Chương 5, Xung lượng và động lượng)
2. Trường $\mathbf{E} = q\,\hat{\mathbf{r}}/(4\pi\varepsilon_0 r^2)$ đi qua mặt cầu bán kính $R$ bao quanh điện tích. Thông lượng của trường bằng bao nhiêu, và có phụ thuộc vào $R$ không? (F3, Chương 8, Định luật Gauss ở hai dạng)
3. Tính $\int_{-\infty}^{\infty}e^{-x^2/2\sigma^2}\,\mathrm{d}x$, và độ cao mà hàm Gauss có dạng này cần có để diện tích bằng $1$. (Chương 3, Xung và vạch)
4. Dao động tử tắt dần tuân theo $\ddot{x} + (\omega_0/Q)\dot{x} + \omega_0^2 x = 0$. Sau bao lâu thì biên độ giảm $e$ lần, khi $Q = 50$ và $\omega_0/2\pi = \qty{880}{Hz}$? (M2, Chương 2, Dao động tử tắt dần)
5. Biến đổi của hình chữ nhật cao $1/\tau$ và dài $\tau$ là gì, và nó trở thành gì khi $\tau$ co lại? (Chương 3, Xung và vạch)
:::

## Dự đoán

::: figure fig:dlt-predict {fig=f4-04-predict width=0.8}
Hai cú đẩy lên cùng một chiếc xích đu đang đứng yên, vẽ dưới dạng lực theo thời gian. (a) Hình chữ nhật \qty{40}{N} trong \qty{0.05}{s}. (b) Hình tam giác kéo dài \qty{0.20}{s} với đỉnh \qty{20}{N}. Xích đu có chu kì \qty{3.0}{s}.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho câu hỏi về @fig:dlt-predict. Cả hai cú đẩy đều ngắn so với chu kì của xích đu. Cú nào làm xích đu dao động với biên độ lớn hơn, hay hai cú cho như nhau? Con số duy nhất nào của mỗi cú đẩy quyết định điều đó? @exr:dlt-predict-check trả lời cả hai câu hỏi.
