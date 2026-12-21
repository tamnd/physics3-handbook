---
title: Phân tích Fourier các tín hiệu
source: content/M2-oscillations-and-waves/09-fourier-analysis/index.md
source_hash: "de3fd26a"
translator: agent:e1ch03
reviewed_by: ""
---

::: figure fig:fou-opening {fig=m2-09-opening width=1}
Mô hình của một giọng nói đọc các nguyên âm /a/, /i/ và /u/ trong một hơi trong khi độ cao của giọng giảm dần. (a) Tín hiệu. (b) Phổ đồ của nó: trục ngang là thời gian, trục đứng là tần số, chỗ nào âm mạnh hơn thì đậm hơn, với các tần số cao được tăng cường như thường làm với tiếng nói. Hãy tìm các vạch mảnh cùng dốc xuống với nhau, và các dải đậm nhảy từ nguyên âm này sang nguyên âm kia. Tín hiệu được tính từ mô hình ở @sec:fou-voice; nó không phải là một bản ghi âm.
:::

Hãy nói "ah", rồi "ee", rồi "oo", trên cùng một nốt. Độ cao giữ nguyên, vậy mà ai cũng phân biệt được ba nguyên âm, kể cả qua một đường dây điện thoại kém. Cái gì thay đổi? Tín hiệu của một micrô ở @fig:fou-opening (a) không cho biết nhiều: nó dao động nhanh trong cả ba nguyên âm. Phổ đồ ở @fig:fou-opening (b) cho biết nhiều hơn hẳn. Nó cho thấy, tại mỗi thời điểm, âm mạnh đến đâu ở mỗi tần số. Trong mỗi nguyên âm có một chồng vạch mảnh, cách đều nhau, cùng dốc xuống khi độ cao giảm. Và có các dải đậm, ở những vị trí thay đổi từ nguyên âm này sang nguyên âm khác. Các vạch mang độ cao của âm, còn các dải mang nguyên âm.

Chương này xây dựng các công cụ tạo ra một bức hình như vậy. Chương 8 viết hình dạng của một sợi dây thành tổng của các hình dạng của các mode. Ở đây ta viết mọi tín hiệu theo thời gian thành tổng của các dao động $e^{i\omega t}$, mỗi dao động có biên độ và pha riêng. Danh sách các biên độ là phổ của tín hiệu. Một tín hiệu tuần hoàn có phổ gồm các vạch, còn một xung đơn lẻ có phổ trơn. Một tín hiệu mà điện thoại hay máy đo thủy triều ghi lại, từng mẫu một, có phổ mà máy tính tìm được bằng biến đổi Fourier rời rạc. Cùng một công cụ đó đọc được một giọng nói, một tiếng huýt sáo, một dây đàn guitar và một tháng thủy triều.

Kế hoạch của chương như sau. @sec:fou-complex-series viết một tín hiệu tuần hoàn bằng các hàm mũ phức và chia công suất của nó cho các hoạ âm. @sec:fou-transform cho chu kì tăng không giới hạn và tìm biến đổi Fourier của một xung và của một nốt tắt dần. @sec:fou-uncertainty chỉ ra rằng một tín hiệu không thể vừa ngắn về thời gian vừa hẹp về tần số. @sec:fou-dft lấy mẫu tín hiệu và tính phổ của nó, với các cái bẫy của sự chồng phổ và sự rò rỉ phổ. @sec:fou-spectra đọc phổ của một giọng nói, một tiếng huýt sáo, một cây đàn guitar và thủy triều ở Boston. @sec:fou-voice-spectrum ghi âm các nguyên âm của chính bạn, một tiếng huýt sáo và một dây đàn được gảy bằng một chiếc điện thoại, và @sec:fou-misconceptions kết thúc với năm lỗi hay gặp.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một tín hiệu tuần hoàn thành một chuỗi Fourier phức, và chia công suất trung bình của nó cho các hoạ âm bằng đẳng thức Parseval;
- tìm biến đổi Fourier của một xung, của một hàm Gauss và của một nốt tắt dần, và liên hệ độ rộng của nốt theo tần số với $Q$ của nó;
- dùng quy tắc gần đúng rằng tích các độ rộng toàn phần của một xung theo thời gian và theo tần số vào khoảng 1, và cận chính xác $\sigma_t\sigma_f \ge 1/(4\pi)$ cho các độ rộng căn quân phương;
- tính biến đổi Fourier rời rạc của $N$ mẫu, và dùng độ rộng ô, tần số Nyquist và cửa sổ Hann;
- đọc độ cao và các formant của một nguyên âm từ một phổ và một phổ đồ;
- tìm các chu kì của thủy triều trong một bản ghi mực nước biển, cùng với độ dài bản ghi mà mỗi cặp chu kì cần.

## Bạn đã sẵn sàng chưa?

Chương này dùng biên độ phức của Chương 1, cùng sự tắt dần của một dao động tử tắt dần và $Q$ của nó ở Chương 2. Chương này cũng dùng độ rộng cộng hưởng của Chương 3 và chuỗi Fourier của Chương 8. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi đó.

::: check chk:fou-ready
1. Viết $3\cos(\omega t) - 4\sin(\omega t)$ dưới dạng $\operatorname{Re}(\tilde{x}e^{i\omega t})$, và tìm $\lvert\tilde{x}\rvert$. (@sec:sho-complex)
2. Tính $\int_0^{2\pi} e^{i3\theta}\,\mathrm{d}\theta$ và $\int_0^{2\pi} \lvert e^{i3\theta}\rvert^2\,\mathrm{d}\theta$. (math3:S23)
3. Một dao động tử tắt dần có $f_0 = \qty{50}{Hz}$ và $Q = 200$. Biên độ của nó cần bao lâu để giảm đi $e$ lần? (@eq:dmp-q)
4. Đường cong công suất của một cộng hưởng có độ rộng toàn phần $\Delta\omega$ ở nửa độ cao của nó. $\Delta\omega$ liên hệ với $\gamma$ như thế nào? (@eq:rsn-width)
5. Sóng vuông nhảy giữa $-h$ và $h$ có các hệ số sin $4h/(n\pi)$ với $n$ lẻ. Số hạng đầu tiên chứa bao nhiêu phần của trung bình bình phương của nó? (@sec:stw-parseval)
:::

## Dự đoán

::: figure fig:fou-predict {fig=m2-09-predict width=1}
Hai đoạn âm ngắn của cùng một âm, nốt La $\qty{440}{Hz}$, vẽ trên cùng một trục thời gian: (a) bốn chu kì, (b) bốn mươi chu kì.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho hai câu hỏi về @fig:fou-predict. Thứ nhất: khi phát qua loa, hai đoạn âm có cùng một độ cao rõ ràng không? Thứ hai: nếu bạn tính phổ của mỗi đoạn âm, đoạn nào có đỉnh hẹp hơn, và hẹp hơn bao nhiêu? Hãy viết một lí do kèm theo mỗi câu trả lời. @sec:fou-uncertainty trả lời cả hai câu hỏi.
