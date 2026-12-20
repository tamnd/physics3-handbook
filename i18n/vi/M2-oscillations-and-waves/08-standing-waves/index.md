---
title: Sóng dừng và chuỗi Fourier
source: content/M2-oscillations-and-waves/08-standing-waves/index.md
source_hash: "47f87ab4"
translator: agent:e1ch03
reviewed_by: ""
---

::: figure fig:stw-opening {fig=m2-08-opening width=1}
(a) Một dây đàn guitar được gảy tại một phần năm chiều dài của nó, vẽ ở lúc buông tay và ở bốn thời điểm sau đó. Dây được vẽ như một máy ảnh tốc độ cao sẽ chụp được, với độ cao phóng to hơn thực tế. (b) Biên độ của từng mode của dây sau cú gảy. Hãy tìm những cột bị thiếu. Các hình dạng và các cột được tính cho một sợi dây lí tưởng; chúng không phải là số đo.
:::

Hãy gảy dây trầm nhất của một cây đàn guitar và lắng nghe. Bạn nghe thấy một nốt, và bạn có thể hát theo độ cao của nó. Bây giờ hãy cầm một chiếc điện thoại có ứng dụng đo phổ âm thanh lại gần dây đàn. Màn hình không cho thấy một đỉnh duy nhất. Nó cho thấy một dãy đỉnh ở $\qty{82}{Hz}$, $\qty{165}{Hz}$, $\qty{247}{Hz}$ và cao hơn nữa, mỗi đỉnh bằng một số nguyên lần đỉnh đầu tiên. Gảy dây gần ngựa đàn thì các đỉnh cao lớn lên. Gảy ở giữa dây thì cứ cách một đỉnh lại có một đỉnh gần như biến mất. Độ cao của nốt trong mọi trường hợp là như nhau, nhưng âm thanh thì không. Một bức ảnh chụp với màn trập thật nhanh, như ở @fig:stw-opening (a), cho thấy lí do: dây không dao động thành một vòm cong trơn tru. Hai góc nhọn chạy dọc theo dây và nảy lại ở hai đầu.

Chương này giải thích dãy đỉnh đó. Một sợi dây được giữ ở hai đầu có thể dao động theo một tập hợp các hình dạng đặc biệt, gọi là các mode, và mỗi mode có tần số riêng của nó. Với một sợi dây lí tưởng, các tần số đó là $f_1$, $2f_1$, $3f_1$, v.v. Một cú gảy kích thích nhiều mode cùng lúc, và độ mạnh của mỗi mode phụ thuộc vào chỗ bạn gảy. Công cụ để tìm các độ mạnh này là chuỗi Fourier. Nó viết mọi hình dạng của dây thành tổng của các hình dạng của các mode. Fourier phát minh ra nó vào năm 1807 để nghiên cứu sự truyền nhiệt, và rồi cả vật lí học tiếp nhận nó: Chương 9 dùng nó cho mọi tín hiệu, còn cơ học lượng tử dùng nó cho mọi trạng thái.

Kế hoạch của chương như sau. @sec:stw-standing cộng hai sóng chạy ngược chiều nhau và tìm ra một sóng không chạy dọc theo dây. @sec:stw-string-modes giữ cố định hai đầu dây và tìm các mode của một sợi dây. @sec:stw-air-columns tìm các mode của không khí trong một ống, chúng tạo ra các nốt của sáo và kèn clarinet. @sec:stw-fourier-series dựng mọi hình dạng từ các mode, và @sec:stw-timbre dùng điều đó để dự đoán chuyển động và âm sắc của một dây được gảy. Trong @lab:stw-string-tube, một loa nhỏ làm rung một sợi dây, và các vòng trên dây cho tốc độ sóng trên nó; sau đó một cái ống dựng trong một xô nước cho tốc độ âm. @sec:stw-misconceptions kết thúc với năm lỗi hay gặp.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng một sóng dừng từ hai sóng chạy, và tìm các nút và các bụng của nó;
- tìm các mode và các tần số của một sợi dây có hai đầu cố định, $f_n = nv/(2L)$, và của một cột không khí có đầu hở và đầu kín;
- tính các hệ số của chuỗi Fourier của một hình dạng trên $[0, L]$ nhờ tính trực giao, và nói được các tổng riêng làm gì gần một góc nhọn và gần một bước nhảy;
- dự đoán những hoạ âm nào bị thiếu khi gảy dây tại một điểm cho trước, và năng lượng của dây được chia cho các mode như thế nào;
- đo tần số của các sóng dừng trên một sợi dây được kích thích, và đo tốc độ âm từ các chiều dài mà tại đó một cái ống kêu to.

## Bạn đã sẵn sàng chưa?

Chương này dùng các sóng điều hoà và tốc độ sóng $v = \sqrt{F_\mathrm{T}/\mu}$ của Chương 6, sự phản xạ tại một đầu cố định của Chương 7, các mode của một chuỗi hạt của Chương 5, và tích phân của tích các hàm sin. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi đó.

::: check chk:stw-ready
1. Một sóng điều hoà trên dây là $y = A\cos(\omega t - kx)$ với $\omega = \qty{60}{rad/s}$ và $k = \qty{2.5}{rad/m}$. Tìm tốc độ và bước sóng của nó, và cho biết nó chạy theo chiều nào. (Chương 6)
2. Một sợi dây có khối lượng trên một đơn vị chiều dài $\mu = \qty{5.0}{g/m}$ chịu lực căng $F_\mathrm{T} = \qty{20}{N}$. Tìm tốc độ của sóng trên dây. (Chương 6)
3. Một xung chạy dọc theo một sợi dây về phía một đầu buộc vào tường. Xung phản xạ trông như thế nào? (Chương 7)
4. Viết $\sin a\,\sin b$ và $\sin a + \sin b$ bằng các công thức cộng góc và trừ góc. (math3:N1)
5. Tính $\int_0^{\pi} \sin^2 x\,\mathrm{d}x$ và $\int_0^{\pi} x\sin x\,\mathrm{d}x$. (math3:N1)
:::

## Dự đoán

::: figure fig:stw-predict {fig=m2-08-predict width=0.9}
Cùng một sợi dây được gảy ở hai chỗ: (a) ở giữa, (b) gần ngựa đàn, tại một phần mười chiều dài.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho hai câu hỏi về @fig:stw-predict. Thứ nhất: hai cú gảy có cho cùng một độ cao không? Thứ hai: âm nào nghe sáng hơn, với nhiều hoạ âm cao hơn, và vì sao? Hãy viết một lí do kèm theo mỗi câu trả lời. @sec:stw-timbre trả lời cả hai câu hỏi.
