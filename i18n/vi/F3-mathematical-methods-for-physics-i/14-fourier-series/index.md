---
title: Chuỗi Fourier
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/index.md
source_hash: "31f80743"
translator: agent
reviewed_by: ""
---

::: figure fig:fsr-opening {fig=f3-14-opening width=1 interactive=fsr-build-wave}
Một sóng vuông dựng từ các hàm sin. (a) Sóng vuông có biên độ $A$ (màu đen) và các tổng riêng $S_N$ của nó tới các hoạ âm $N = 1$, 3 và 9. (b) Phổ vạch của nó: hệ số $b_n$ của mỗi hoạ âm. Chỉ có các hoạ âm lẻ, và độ lớn của chúng giảm theo $4/(n\pi)$.
:::

Một sóng vuông có các góc nhọn, còn một hàm sin thì không có góc nào. Thế nhưng @fig:fsr-opening dựng một sóng vuông từ các hàm sin. Một hàm sin có chu kì đúng cho một bản sao thô. Thêm một hàm sin có tần số gấp ba và độ lớn bằng một phần ba, bản sao phẳng hơn. Với các hoạ âm tới hoạ âm thứ chín, bản sao gần với sóng, trừ ở sát mỗi bước nhảy. Điện thoại của bạn có thể phát một sóng vuông, và một điện thoại khác có thể hiện phổ của nó, các vạch của @fig:fsr-opening b. Làm thế nào một sóng có góc lại là tổng của các hàm sin trơn, và điện thoại nghe thấy gì?

Mỗi tín hiệu tuần hoàn của vật lí, như hiệu điện thế của một mạch điện, âm thanh của một nhạc cụ hay sự thay đổi theo mùa, là một tổng của các hàm sin và côsin. Các tần số là các bội nguyên của một tần số, các hoạ âm. Tổng này là chuỗi Fourier của tín hiệu. Độ lớn của mỗi số hạng cho biết tín hiệu có bao nhiêu hoạ âm đó. Trong chương này bạn tìm các độ lớn này bằng tích phân, biết số nào bằng không từ hình dạng của tín hiệu, và thấy tổng tiến tới tín hiệu nhanh thế nào. Tại một bước nhảy, tổng vọt lố, và thêm số hạng không làm mất độ vọt lố. Công suất của một tín hiệu là tổng các công suất của các hoạ âm của nó, nên bạn có thể nói mỗi hoạ âm chứa bao nhiêu phần của một âm thanh.

M2, Chương 8 dùng chuỗi sin cho các mode của một sợi dây, và M2, Chương 9 đi tiếp tới biến đổi Fourier của các tín hiệu không lặp lại. Toán 3.0 cho các chứng minh: chuỗi Fourier, sự hội tụ của nó và hiện tượng Gibbs ở math3:N8, chuỗi hàm ở math3:N1, Chương 14, và tính trực giao ở math3:A1, Chương 10. Ở đây chúng ta dùng chuỗi cho các tín hiệu mà bạn đo được. Ở cuối chương bạn khớp chu kì hằng năm của khí cacbon điôxit tại Mauna Loa bằng hai hoạ âm. Trong bài thí nghiệm bạn đo các hoạ âm của một sóng vuông phát từ một điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- tính các hệ số Fourier của một tín hiệu tuần hoàn, và dùng tính đối xứng của tín hiệu để tìm những hệ số bằng không;
- dựng sóng vuông, sóng tam giác và sóng răng cưa từ các hàm sin, và nói mỗi chuỗi hội tụ nhanh thế nào;
- mô tả độ vọt lố Gibbs tại một bước nhảy, và nói nó có nghĩa gì với một tín hiệu đo được;
- dùng đẳng thức Parseval để chia công suất của một tín hiệu cho các hoạ âm của nó, và cho các mức tính bằng đêxiben;
- khớp chu kì hằng năm của khí cacbon điôxit bằng một chuỗi Fourier ngắn, và đọc các phần dư của nó;
- ghi một sóng vuông từ một điện thoại và so sánh các biên độ hoạ âm đo được với $1/n$.

## Bạn đã sẵn sàng chưa?

Chương này dùng các tích phân của Chương 3, số phức và công thức Euler từ Chương 1, và tổng của chuỗi từ Chương 2. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần mà câu hỏi nêu tên.

::: check chk:fsr-ready
1. Tìm $\int_0^{2\pi} \cos^2 x\,\mathrm{d}x$. Dùng $\cos^2 x = (1 + \cos 2x)/2$. (Chương 3, tích phân)
2. Chứng tỏ $\sin a \sin b = \tfrac{1}{2}\left[\cos(a - b) - \cos(a + b)\right]$ từ các công thức của $\cos(a \pm b)$. (Chương 1, @eq:vec-addition-formulas)
3. Viết $\cos\theta$ dưới dạng một tổ hợp của $e^{i\theta}$ và $e^{-i\theta}$. (Chương 1, @eq:vec-euler)
4. Một hàm sin có tần số \qty{50}{Hz}. Tìm chu kì và tần số góc của nó.
5. Tìm $1 + 1/4 + 1/16 + 1/64 + \dots$. (Chương 2, chuỗi cấp số nhân)
:::

## Dự đoán

::: figure fig:fsr-predict {fig=f3-14-predict width=1}
Hai tín hiệu tạo từ cùng tám hoạ âm, với cùng các độ lớn $4A/(n\pi)$ cho $n = 1, 3, \dots, 15$. (a) Các hoạ âm là các hàm sin, như trong sóng vuông. (b) Mỗi hoạ âm được dời đi một phần tư chu kì của chính nó, nên nó là một hàm côsin.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:fsr-predict. Hai tín hiệu có cùng các hoạ âm với cùng các độ lớn. Tín hiệu nào có đỉnh cao hơn? Có tín hiệu nào mang nhiều công suất hơn không, tức là giá trị trung bình của $s^2$ trên một chu kì? Nếu bạn phát hai tín hiệu qua một loa ở \qty{200}{Hz}, chúng có nghe khác nhau không? @sec:fsr-power cho các câu trả lời.
