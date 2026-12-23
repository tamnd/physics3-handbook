---
title: Chuỗi Fourier
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/index.md
source_hash: "6e63d0ba"
translator: agent
reviewed_by: ""
---

::: figure fig:fsr-opening {fig=f3-14-opening width=1 interactive=fsr-build-wave}
Một sóng vuông dựng từ các hàm sin. (a) Sóng vuông có biên độ $A$ (màu đen) và các tổng riêng $S_N$ của nó tới các hoạ âm $N = 1$, 3 và 9. (b) Phổ vạch của nó: hệ số $b_n$ của mỗi hoạ âm. Chỉ có các hoạ âm lẻ, và độ lớn của chúng giảm theo $4/(n\pi)$.
:::

Sóng vuông có những góc nhọn, còn hàm sin thì không có góc nào. Vậy mà ta có thể ghép các hàm sin để được một sóng vuông, như @fig:fsr-opening cho thấy. Chỉ một hàm sin có chu kì phù hợp đã là một bản sao thô. Thêm một hàm sin có tần số gấp ba và độ lớn bằng một phần ba, bản sao phẳng hơn. Cứ tiếp tục như vậy tới tần số gấp chín, bản sao đã rất gần với sóng, trừ chỗ sát mỗi bước nhảy. Điện thoại của bạn có thể phát một sóng vuông, và một điện thoại khác có thể hiện phổ của nó, tức là các vạch ở @fig:fsr-opening b. Làm thế nào một sóng có góc lại là tổng của những hàm sin trơn, và chiếc điện thoại kia nghe thấy gì?

Điện áp của mạng điện, tiếng của một nhạc cụ và vòng quay của các mùa đều lặp lại, và mỗi tín hiệu ấy là một tổng của các hàm sin và côsin. Tần số của các hàm trong tổng đều là bội nguyên của cùng một tần số, và mỗi số hạng được gọi là một hoạ âm. Tổng này là chuỗi Fourier của tín hiệu. Độ lớn của mỗi số hạng cho biết hoạ âm đó góp vào tín hiệu nhiều hay ít. Người làm vật lí cần các độ lớn này vì hai lẽ. Chỉ với vài con số, chúng cho biết một nhạc cụ có âm sắc ra sao, hay một chu kì hằng năm có dạng thế nào. Hơn nữa, một mạch điện hay một chiếc loa xử lí mỗi hoạ âm theo một cách riêng, nên ta có thể theo dõi một tín hiệu phức tạp qua từng hàm sin một. Trong chương này bạn tính các độ lớn đó bằng tích phân, và nhìn dạng của tín hiệu để biết những độ lớn nào bằng không. Bạn cũng gặp một điều bất ngờ: tại một bước nhảy, tổng vọt lố, và thêm số hạng không làm mất độ vọt lố.

M2, Chương 8 dùng chuỗi sin cho các mode của một sợi dây, và M2, Chương 9 đi tiếp tới biến đổi Fourier của các tín hiệu không lặp lại. Các chứng minh nằm trong Toán 3.0: chuỗi Fourier, sự hội tụ của nó và hiện tượng Gibbs ở math3:N8, chuỗi hàm ở math3:N1, Chương 14, và tính trực giao ở math3:A1, Chương 10. Ở đây ta dùng chuỗi Fourier cho những tín hiệu mà bạn đo được. Ở cuối chương, bạn khớp chu kì hằng năm của khí cacbon điôxit tại Mauna Loa bằng hai hoạ âm. Trong bài thực hành, bạn đo các hoạ âm của một sóng vuông phát ra từ điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- tính các hệ số Fourier của một tín hiệu tuần hoàn, và dựa vào tính đối xứng của tín hiệu để biết những hệ số nào bằng không;
- dựng sóng vuông, sóng tam giác và sóng răng cưa từ các hàm sin, và cho biết mỗi chuỗi hội tụ nhanh hay chậm;
- mô tả độ vọt lố Gibbs tại một bước nhảy, và nêu ý nghĩa của nó đối với một tín hiệu đo được;
- dùng đẳng thức Parseval để chia công suất của một tín hiệu cho các hoạ âm của nó, và tính các mức theo đêxiben;
- khớp chu kì hằng năm của khí cacbon điôxit bằng một chuỗi Fourier ngắn, và đọc các phần dư của nó;
- ghi một sóng vuông từ một điện thoại và so sánh các biên độ hoạ âm đo được với $1/n$.

## Bạn đã sẵn sàng chưa?

Chương này dùng các tích phân của Chương 3, số phức và công thức Euler từ Chương 1, và tổng của chuỗi từ Chương 2. Hãy thử các câu hỏi sau. Nếu trả lời sai câu nào, hãy đọc lại phần ghi ở cuối câu đó.

::: check chk:fsr-ready
1. Tìm $\int_0^{2\pi} \cos^2 x\,\mathrm{d}x$. Dùng $\cos^2 x = (1 + \cos 2x)/2$. (Chương 3, tích phân)
2. Chứng tỏ $\sin a \sin b = \tfrac{1}{2}\left[\cos(a - b) - \cos(a + b)\right]$ từ các công thức của $\cos(a \pm b)$. (Chương 1, @eq:vec-addition-formulas)
3. Viết $\cos\theta$ dưới dạng một tổ hợp của $e^{i\theta}$ và $e^{-i\theta}$. (Chương 1, @eq:vec-euler)
4. Một hàm sin có tần số \qty{50}{Hz}. Tìm chu kì và tần số góc của nó.
5. Tìm $1 + 1/4 + 1/16 + 1/64 + \dots$. (Chương 2, chuỗi cấp số nhân)
:::

## Dự đoán

::: figure fig:fsr-predict {fig=f3-14-predict width=1}
Hai tín hiệu ghép từ cùng tám hoạ âm, với cùng các độ lớn $4A/(n\pi)$, $n = 1, 3, \dots, 15$. (a) Các hoạ âm là các hàm sin, như trong sóng vuông. (b) Mỗi hoạ âm được dời đi một phần tư chu kì của chính nó, nên trở thành một hàm côsin.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi sau về @fig:fsr-predict. Hai tín hiệu có cùng các hoạ âm với cùng độ lớn. Tín hiệu nào có đỉnh cao hơn? Công suất là giá trị trung bình của $s^2$ trong một chu kì; có tín hiệu nào mang nhiều công suất hơn không? Nếu phát hai tín hiệu qua loa ở \qty{200}{Hz}, bạn có nghe thấy chúng khác nhau không? Câu trả lời nằm ở @sec:fsr-power.
