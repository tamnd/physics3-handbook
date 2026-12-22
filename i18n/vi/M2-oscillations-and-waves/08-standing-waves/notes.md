---
title: Ghi chú
source: content/M2-oscillations-and-waves/08-standing-waves/notes.md
source_hash: "7b6f4bf9"
translator: agent:e1ch03
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trong cuốn *Harmonie universelle* năm 1636, Marin Mersenne phát biểu độ cao của một dây đàn phụ thuộc thế nào vào chiều dài, lực căng và độ dày của nó: đó là các định luật ở @sec:stw-harmonics. Khoảng năm 1700, Joseph Sauveur nhận thấy rằng một dây dài phát ra nhiều độ cao cùng một lúc, và ông đặt tên cho các nút, các bụng và các họa âm. Những mẩu giấy nhỏ vắt lên dây cho thấy các nút: chúng bị hất khỏi dây đang dao động, trừ ở các nút.

Chuyển động của dây đàn đã mở đầu một cuộc tranh luận dài. Năm 1747 Jean d'Alembert viết phương trình sóng cho dây và tìm ra nghiệm của nó dưới dạng hai hình dạng chạy theo hai chiều ngược nhau. Leonhard Euler cho phép mọi hình dạng ban đầu, kể cả hình dạng có góc gãy như một lần gảy. Năm 1753 Daniel Bernoulli viết chuyển động thành một tổng các mode, như ở @eq:stw-motion-sum, và khẳng định rằng mọi chuyển động đều là một tổng như vậy. Euler và d'Alembert không tin rằng một tổng các hàm sin trơn lại có thể tạo ra một góc gãy, và câu hỏi này còn bỏ ngỏ suốt năm mươi năm.

Năm 1807 Joseph Fourier gửi công trình của ông về sự truyền nhiệt tới Viện Hàn lâm Paris. Ông khai triển các hình dạng có góc gãy, thậm chí có bước nhảy, thành các hàm sin, và cho các hệ số dưới dạng các tích phân ở @eq:stw-coefficients. Các giám khảo, trong đó có Lagrange, nghi ngờ khẳng định này, và công trình chỉ được in năm 1822 [@fourier1822]. Năm 1829 Peter Gustav Lejeune Dirichlet chứng minh rằng chuỗi hội tụ với một lớp rộng các hình dạng.

Năm 1848 Henry Wilbraham tính độ vọt lố tại một bước nhảy [@wilbraham1848], nhưng không ai để ý. Năm 1898 Albert Michelson và Samuel Stratton chế tạo một cỗ máy cộng 80 số hạng của một chuỗi Fourier bằng lò xo và đòn bẩy. Sau đó Michelson hỏi trong một lá thư gửi tạp chí *Nature* rằng làm sao một tổng các đường cong trơn lại có thể tiến tới một bước nhảy. Trong các lá thư tiếp theo, năm 1899 Josiah Willard Gibbs mô tả giới hạn của các tổng riêng gần một bước nhảy, với độ vọt lố không co lại [@gibbs1899].
:::

## Ứng dụng ngày nay

- Đàn guitar điện có các bộ thu âm (pickup) đặt dưới dây, và mỗi bộ thu cảm nhận từng mode tỉ lệ với chuyển động của đoạn dây ngay phía trên nó. Bộ thu gần ngựa đàn, nằm sát một nút của mọi mode, cảm nhận các mode cao gần như tốt bằng các mode thấp, và cho âm sáng; bộ thu gần chính giữa dây cho âm tròn. Đây là quy tắc ở @sec:stw-pluck-point, áp dụng cho việc nghe thay vì cho việc gảy.
- Đàn organ điện tử và máy tổng hợp âm tạo ra các âm bằng cách cộng các họa âm với biên độ được chọn, tức là chạy chuỗi Fourier theo chiều ngược lại. Các thanh kéo (drawbar) của đàn organ Hammond cho phép đặt bằng tay biên độ của chín âm, tất cả đều là họa âm của âm thấp nhất.
- Những người làm ống đàn organ, sáo và clarinet dùng các mode ở @sec:stw-air-columns, cùng với hiệu chỉnh đầu ống và sự thay đổi của lòng ống dọc theo ống, để đặt các lỗ bấm và chỉnh âm cho nhạc cụ.
- Máy tính lưu hình ảnh và âm thanh dưới dạng tổng các hàm sin và côsin với một vài hệ số lớn, như các tệp ảnh JPEG và tệp âm thanh MP3. Các gợn sóng gần những cạnh sắc của một bức ảnh bị nén mạnh chính là độ vọt lố Gibbs ở @sec:stw-gibbs.

## Đi tiếp đến đâu

Chương 9 viết chuỗi Fourier bằng các hàm mũ phức, lấy giới hạn chu kì dài để đi tới biến đổi Fourier, và tính chuỗi của các tín hiệu đo được bằng biến đổi Fourier rời rạc; phổ của một nốt guitar là một trong các ví dụ của chương đó. Chương 11 tìm các mode của một màng và của một tấm, có tần số không phải là bội nguyên của tần số thấp nhất, và Chương 12 cộng các sóng từ nhiều nguồn. Tập M6 (Âm học) trình bày đầy đủ âm trong ống và trong phòng, với hiệu chỉnh đầu ống và sự bức xạ từ một đầu hở mà chương này chỉ phát biểu. Tập Q1 (Vật lí hiện đại) gặp lại sóng dừng: một electron trong một hộp có các bước sóng $\lambda_n = 2L/n$ của một sợi dây, và vì thế nó chỉ có một số giá trị năng lượng nhất định. Math 3.0 chứng minh sự hội tụ của chuỗi Fourier và đẳng thức Parseval (math3:N8).

## Sách tham khảo khác

- French suy ra các mode của một sợi dây và chuỗi Fourier của một lần gảy, với nhiều ảnh chụp sóng dừng [@french1971waves].
- Georgi xây dựng các mode của một sợi dây như giới hạn của một chuỗi hạt, như ở @sec:stw-chain-limit, và xem chuỗi Fourier như một phép đổi cơ sở. Cuốn sách được tác giả cho đọc miễn phí trên mạng [@georgi1993].
- Rayleigh trình bày dây được gảy và dây được gõ, cùng năng lượng của từng mode, trong tập đầu của *The Theory of Sound*. Cuốn sách đến nay vẫn đáng đọc [@rayleigh1877].
- Fletcher và Rossing [@fletcher1998], cùng Chaigne và Kergomard [@chaigne2016], trình bày dây, ống và các nhạc cụ thật, cho bạn đọc muốn đi xa hơn dây lí tưởng.

## Thảo luận

1. Một người bạn nói rằng sóng dừng không phải là sóng, vì trong nó không có gì chuyển động dọc theo dây. Trong một sóng dừng, cái gì chuyển động và cái gì không? Có phép thử nào phân biệt một sóng dừng với hai sóng chạy không?
2. Bernoulli nói rằng mọi chuyển động của một sợi dây là một tổng các mode. Euler nói rằng một tổng các hàm sin trơn không thể tạo ra một góc gãy. Ai đúng, và mỗi người đúng theo nghĩa nào?
3. Hãy nhắm mắt, gảy một dây guitar ở chính giữa rồi gần ngựa đàn. Bạn có nghe ra các họa âm chẵn bị thiếu của lần gảy ở chính giữa không? Bạn cần gì để đo chúng?
