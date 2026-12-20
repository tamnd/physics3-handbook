---
title: Ghi chú
source: content/M2-oscillations-and-waves/09-fourier-analysis/notes.md
source_hash: "528e821c"
translator: agent:e1ch03
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fourier viết các hàm có góc gãy và bước nhảy thành các tổng hàm sin trong công trình của ông về nhiệt, được in năm 1822 [@fourier1822]. Tích phân đưa một xung tới một phổ trơn, @eq:fou-transform, cũng ra đời từ công trình đó, khi khoảng của chuỗi tăng lên không giới hạn.

Hermann von Helmholtz phân tích các nguyên âm vào những năm 1860 với một bộ cộng hưởng đã lên dây, là các quả cầu thủy tinh mà mỗi quả chỉ đáp lại một tần số. Ông thấy rằng một nguyên âm là một tập các hoạ âm có độ mạnh phụ thuộc vào hình dạng của miệng, và rằng tai hầu như không nghe được pha của các hoạ âm [@helmholtz1885]. Năm 1960 Gunnar Fant biến nguồn và bộ lọc ở @sec:fou-voice thành một lí thuyết đầy đủ [@fant1960].

Năm 1872 William Thomson, sau này là Lord Kelvin, chế tạo một cỗ máy cộng các vạch của thủy triều bằng ròng rọc và một sợi dây, và vẽ thủy triều của một cảng cho cả một năm tới. Các cỗ máy loại này đã dự báo thủy triều của thế giới trong gần một thế kỉ. Chúng chạy chuỗi @eq:fou-real-series theo chiều ngược lại: từ biên độ và pha của các vạch tới độ cao của mặt biển.

Năm 1928 Harry Nyquist chỉ ra rằng một kênh có thể mang nhiều nhất hai số độc lập mỗi giây cho mỗi héc của dải của nó. Năm 1949 Claude Shannon phát biểu định lí lấy mẫu cho các kĩ sư: một tín hiệu không có tần số nào trên $f_\mathrm{s}/2$ được xác định hoàn toàn bởi các mẫu của nó. Năm 1946 Dennis Gabor viết rằng một tín hiệu có các ô trong mặt phẳng thời gian và tần số với một kích thước nhỏ nhất, và suy ra @eq:fou-uncertainty cho các tín hiệu [@gabor1946].

Biến đổi Fourier nhanh có một quá khứ dài. Khoảng năm 1805 Carl Friedrich Gauss đã dùng cùng cách chia một tổng thành hai nửa để khớp quỹ đạo của các tiểu hành tinh Pallas và Juno, nhưng các ghi chép của ông chỉ được in sau khi ông mất, bằng tiếng Latinh. James Cooley và John Tukey tìm lại phương pháp này năm 1965 [@cooley1965], vào lúc máy tính làm cho nó trở nên quan trọng, và nó lan rộng chỉ trong vài năm.
:::

## Ứng dụng ngày nay

- Mọi ứng dụng lên dây đàn trên điện thoại đều chạy một FFT của một cửa sổ âm ngắn, tìm các đỉnh và đọc độ cao từ khoảng cách giữa chúng, như @ex:fou-pitch làm.
- Wi-Fi gửi dữ liệu trên nhiều âm đơn cùng một lúc. Một kênh $\qty{20}{MHz}$ được chia thành 64 âm đơn cách nhau $\qty{312.5}{kHz}$, và 52 trong số đó mang tín hiệu. Mỗi kí hiệu kéo dài $\qty{3.2}{\mu s}$, bằng một chia cho khoảng cách giữa các âm đơn. Máy thu chạy một DFT 64 điểm cho mỗi kí hiệu, và mỗi âm đơn rơi đúng vào một ô mà không rò rỉ, như ở @sec:fou-leakage.
- Các tệp âm thanh MP3 và AAC cắt âm thanh thành các cửa sổ ngắn và chỉ giữ các tần số mà tai sẽ nhận ra. Độ dài của các cửa sổ chuyển giữa cửa sổ dài cho các nốt đều và cửa sổ ngắn cho các tiếng bật sắc: đó là sự đánh đổi ở @sec:fou-spectrogram.
- Bảng thủy triều đến nay vẫn được tính như tổng các vạch, với biên độ và pha được khớp từ các bản ghi nhiều năm tại mỗi cảng. Một bản ghi một năm tách được S2 khỏi K2, hai vạch chỉ cách nhau $\qty{0.0055}{d^{-1}}$.
- Một ứng dụng nhận ra bài hát từ vài giây của nó lấy phổ đồ của âm thanh và giữ các đỉnh mạnh nhất. Nó so mẫu hình của các đỉnh theo thời gian và tần số với một danh sách lớn.

## Đi tiếp đến đâu

Chương 10 xây dựng các bó sóng từ nhiều sóng (@sec:dsp-packet-sum) và thấy rằng một bó sóng ngắn trong không gian có một dải số sóng rộng, chính là quy tắc ở @sec:fou-bursts trong không gian. Chương 12 tìm hình ảnh của sóng sau một khe (@eq:itf-gap-intensity), một hàm sinc bình phương giống như ở @eq:fou-rect: hình ảnh đó là biến đổi Fourier của khe. Tập Q1 (Vật lí hiện đại) biến @eq:fou-uncertainty thành các hệ thức bất định của Heisenberg, và Tập M6 (Âm học) trình bày đầy đủ về giọng nói và các nhạc cụ. Math 3.0 chứng minh sự hội tụ của chuỗi Fourier và đẳng thức Parseval (math3:N8), và trình bày DFT và FFT (math3:C6).

## Sách tham khảo khác

- Bracewell trình bày biến đổi Fourier với hình vẽ của nhiều cặp tín hiệu và phổ, cùng các ứng dụng của nó trong vật lí và kĩ thuật [@bracewell2000].
- French trình bày chuỗi Fourier và biến đổi của một xung ở mức của chương này [@french1971waves].
- Georgi trình bày tín hiệu và biến đổi Fourier như một phần của một giáo trình về sóng, và cuốn sách được tác giả cho đọc miễn phí trên mạng [@georgi1993].
- Fant trình bày nguồn và bộ lọc của giọng nói, với các hình dạng đo được của ống phát âm [@fant1960].

## Thảo luận

1. Một người bạn nói rằng một đoạn âm gồm bốn chu kì có tần số $\qty{440}{Hz}$, vì sóng bên trong nó có tần số đó. Câu này đúng theo nghĩa nào, và sai theo nghĩa nào?
2. Một phổ giữ độ lớn của các hoạ âm và bỏ đi pha của chúng. Những tín hiệu nào trông giống nhau trong một phổ mà nghe khác nhau? Những tín hiệu nào trông khác nhau mà nghe giống nhau?
3. Bản ghi thủy triều một tháng không thể cho thấy N2, nhưng một phép khớp các tần số đã biết bằng bình phương tối thiểu lại tìm được nó. Phép khớp biết điều gì mà phổ không biết, và khi nào hiểu biết đó có thể đánh lừa bạn?
