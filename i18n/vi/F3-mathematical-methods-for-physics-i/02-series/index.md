---
title: Đạo hàm và chuỗi
source: content/F3-mathematical-methods-for-physics-i/02-series/index.md
source_hash: "c3c5435a"
translator: agent
reviewed_by: ""
---

::: figure fig:ser-opening {fig=f3-02-opening width=1}
(a) Một chiếc xích đu ở sân chơi, một con lắc có chiều dài $L$ được thả ở biên độ $\theta_0$. (b) Chu kì $T$ chia cho chu kì dao động nhỏ $T_0 = 2\pi\sqrt{L/g}$, theo biên độ từ $0^\circ$ đến $90^\circ$. Đường nét liền là chu kì chính xác, và đường nét đứt là quy tắc góc nhỏ, $T = T_0$. Ở $90^\circ$ chu kì chính xác dài hơn 18 phần trăm.
:::

Đồng hồ quả lắc chạy đúng giờ vì, như Galileo đã viết [@galilei1638, First Day], con lắc dao động rộng hay hẹp thì cũng mất chừng ấy thời gian. Bạn đẩy một em bé trên xích đu nhẹ hay mạnh, chiếc xích đu dường như vẫn quay lại theo cùng một nhịp. Nếu điều đó đúng tuyệt đối, biên độ của quả lắc sẽ chẳng ảnh hưởng gì đến đồng hồ. Nhưng nó không đúng tuyệt đối. @fig:ser-opening vẽ chu kì của con lắc theo biên độ. Với dao động nhỏ, đường cong nằm ngang. Ở $30^\circ$, chu kì dài hơn 1,7 phần trăm so với dao động nhỏ, còn ở $90^\circ$ thì dài hơn 18 phần trăm. Một chiếc đồng hồ có biên độ tăng từ $3^\circ$ lên $4^\circ$ chạy chậm đi khoảng \qty{12}{s} mỗi ngày.

Như vậy chu kì phụ thuộc vào biên độ, nhưng chỉ một chút ở biên độ nhỏ. Một chút là bao nhiêu, và góc lớn đến đâu thì vẫn còn là nhỏ? Để trả lời, bạn cần hai công cụ. Công cụ thứ nhất là đạo hàm: nó cho biết một đại lượng thay đổi nhanh chậm ra sao theo một đại lượng khác, và cũng là hệ số góc của đường cong. Công cụ thứ hai là chuỗi Taylor, viết một hàm ở gần một điểm thành tổng các lũy thừa, $f(x) = f(0) + f'(0)\,x + \tfrac12 f''(0)\,x^2 + \dots$. Với $x$ nhỏ, vài số hạng đầu đã chiếm phần lớn giá trị, và số hạng tiếp theo cho bạn biết sai số cỡ bao nhiêu. Quy tắc góc nhỏ $\sin\theta \approx \theta$ là số hạng đầu tiên trong chuỗi của hàm sin. Chu kì của con lắc có biên độ $\theta_0$ cũng là một chuỗi:
$$ T = T_0 \left( 1 + \frac{\theta_0^2}{16} + \frac{11\,\theta_0^4}{3072} + \dots \right) , $$
với $\theta_0$ tính bằng radian. Số hạng đầu tiên là chiếc đồng hồ của Galileo, và số hạng thứ hai là hiệu chỉnh mà những người thợ đồng hồ phải tìm cách đối phó.

Các nhà vật lí dùng chuỗi trong hầu hết mọi phép tính. Trong công thức có một số nhỏ, như độ cao chia cho bán kính Trái Đất, tốc độ chia cho tốc độ ánh sáng, hay một góc. Khai triển theo số nhỏ đó và giữ lại vài số hạng đầu, bạn được một công thức đủ đơn giản để hiểu. Độ lớn của số hạng tiếp theo cho biết công thức đơn giản ấy đúng đến đâu. Chương này dạy phương pháp đó: tìm số nhỏ, khai triển, và kiểm tra sai số.

Cơ sở toán học của chương này nằm trong Math 3.0. Đạo hàm ở math3:N1, Chương 7, định lí giá trị trung bình ở Chương 8, định lí Taylor cùng phần dư ở Chương 9. Chuỗi và chuỗi lũy thừa ở các Chương 4 và 15, và các hàm sơ cấp ở Chương 16. Ở đây mỗi công cụ bắt đầu từ một phép đo hoặc một công thức vật lí. Trong bài thực hành, bạn treo một đai ốc vào sợi chỉ và đo thời gian dao động ở năm biên độ, từ $10^\circ$ đến $80^\circ$. Sau đó bạn so sánh các chu kì với chuỗi và với chu kì chính xác.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng đạo hàm như tốc độ biến thiên và như hệ số góc của một đường cong đo được, tính đạo hàm từ số liệu bằng sai phân hữu hạn, kèm theo sai số;
- viết chuỗi Taylor của các hàm của vật lí, $\sin x$, $\cos x$, $e^x$, $(1+x)^n$ và $\ln(1+x)$, đến bậc mà một bài toán cần;
- đưa một công thức về dạng không thứ nguyên, tìm tham số nhỏ, khai triển, và tìm hiệu chỉnh đầu tiên;
- chặn sai số của một chuỗi bị cắt, và kiểm tra cận đó với giá trị chính xác;
- thay thế năng ở gần cực tiểu bằng một parabol, và tìm tần số của các dao động nhỏ;
- đo chu kì của một con lắc ở năm biên độ và so sánh với $T = T_0\left(1 + \theta_0^2/16 + \dots\right)$.

## Bạn đã sẵn sàng chưa?

Chương này dùng các đạo hàm của giải tích phổ thông, sin và côsin của một góc nhỏ, và chu kì của con lắc trong vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại phần của S15 hoặc của toán phổ thông ghi sau câu đó.

::: check chk:ser-ready
1. Tìm đạo hàm của $x^3$, $\sin x$, $e^{2x}$ và $1/x$. (giải tích phổ thông)
2. Một ô tô ở vị trí $x = 5t^2$, tính bằng mét, tại thời điểm $t$ tính bằng giây. Tìm tốc độ ô tô tại $t = \qty{2}{s}$. (giải tích phổ thông)
3. Khai triển $(1 + x)^2$ và $(1 + x)^3$. Với $x = 0{,}01$, những số hạng nào nhỏ hơn $0{,}001$? (đại số phổ thông)
4. Với máy tính đặt ở chế độ radian, hãy so sánh $\sin 0{,}1$ với $0{,}1$, và $\sin 1$ với $1$. (lượng giác phổ thông)
5. Một con lắc dài \qty{1.0}{m}. Tìm chu kì dao động nhỏ với $g = \qty{9.81}{m/s^2}$. (S15, dao động)
:::

## Dự đoán

::: figure fig:ser-predict {fig=f3-02-predict width=1}
Bốn con lắc có cùng chiều dài, được thả ở $10^\circ$, $30^\circ$, $60^\circ$ và $90^\circ$ so với phương thẳng đứng.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho các câu hỏi sau về @fig:ser-predict. Bốn con lắc được thả cùng lúc. Chúng có dao động cùng nhịp với nhau không? Nếu không, con lắc nào bị tụt lại, và mỗi dao động nó chậm đi bao nhiêu: ít hơn 1 phần trăm, vài phần trăm, hay hơn 10 phần trăm? Trong bốn biên độ đó, đến biên độ nào thì quy tắc $T = 2\pi\sqrt{L/g}$ còn cho chu kì chính xác đến 1 phần trăm? Lời đáp nằm ở @sec:ser-pendulum, và trong @exr:ser-predict-check bạn sẽ tự tính ra.
