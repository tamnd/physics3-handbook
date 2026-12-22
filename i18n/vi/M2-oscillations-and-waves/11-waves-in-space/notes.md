---
title: Ghi chú
source: content/M2-oscillations-and-waves/11-waves-in-space/notes.md
source_hash: "d3150608"
translator: agent:m1ch13
reviewed_by: ""
---

## Lịch sử

Ernst Chladni công bố các hình cát của ông năm 1787 [@chladni1787]. Ông trình diễn chúng ở các thành phố châu Âu, và ở Paris ông trình diễn chúng cho Napoléon xem. Napoléon bỏ tiền cho một giải thưởng về lí thuyết của các hình đó. Sophie Germain đoạt giải năm 1816 với một lí thuyết về sự uốn của các tấm mỏng. Một tấm thì cứng, nên phương trình của nó có đạo hàm bậc bốn, giống như dây cứng ở @sec:dsp-bending, và các tần số của nó khác các tần số của màng ở @sec:wsp-membrane-forces.

Lord Rayleigh giải màng chữ nhật và màng tròn trong tập đầu của cuốn *The Theory of Sound* năm 1877 [@rayleigh1877]. Ông dùng hàm Bessel cho trống, và đưa ra các đường tròn nút và các mode suy biến ở @sec:wsp-square. Năm 1934 C. V. Raman đo các mặt trống có miếng đắp của tabla và mridanga, và chỉ ra cách miếng đắp ở tâm dời chín mode về năm họa âm [@raman1934].

Christian Doppler đề xuất hiệu ứng này ở Praha năm 1842 [@doppler1842]. Năm 1845 Buys Ballot kiểm tra nó trên đường sắt gần Utrecht [@buysballot1845]. Các nghệ sĩ kèn trên một toa hở giữ một nốt trong khi đoàn tàu chạy qua, và các nhạc công bên đường ray ghi lại cao độ mà họ nghe được. Độ dịch khớp với công thức của Doppler cho âm. Năm 1887 Ernst Mach và Peter Salcher công bố những bức ảnh đầu tiên chụp nón sóng xung kích của một viên đạn bay nhanh hơn âm. Số Mach và nón Mach mang tên ông.

## Ứng dụng ngày nay

- Bác sĩ đo tốc độ của máu trong động mạch và trong tim bằng siêu âm. Đầu dò phát ra một sóng vài megahertz, và các tế bào máu đang chuyển động gửi nó trở lại với một độ dịch Doppler. Mỗi tế bào trước hết là một người quan sát chuyển động, rồi trở thành một nguồn chuyển động, như ở @sec:wsp-both-moving.
- Các radar thời tiết đo tốc độ của gió trong các cơn bão từ độ dịch Doppler của sóng vô tuyến mà các giọt mưa gửi trở lại. Súng bắn tốc độ đo tốc độ của ô tô theo cùng cách đó.
- Bản đồ tiếng ồn của đường phố và sân bay dùng định luật nghịch đảo bình phương ở @eq:wsp-inverse-square, với các hiệu chỉnh ở @sec:wsp-inverse-square-limits cho mặt đất, cho tường và cho sự hấp thụ của không khí.
- Người làm đàn violin và guitar gõ vào các tấm mặt và tấm lưng còn rời, và nhìn các hình Chladni của chúng, để chỉnh các tấm trước khi dán.
- Nhiều nước không cho máy bay dân dụng bay nhanh hơn âm trên đất liền, vì nón Mach ở @sec:wsp-shock-cone kéo một tiếng nổ siêu thanh quét qua mặt đất. Các máy bay nghiên cứu được tạo dáng để tiếng nổ thành một tiếng thịch nhẹ.

## Đi tiếp đến đâu

Chương 12 thêm các sóng từ hai nguồn trở lên, và tìm những chỗ chúng cộng vào nhau và những chỗ chúng triệt tiêu nhau. Tập M6 (Âm học) suy ra phương trình sóng của âm từ các định luật của chất khí, đặt các cường độ ở @sec:wsp-energy-spheres lên thang đêxiben, và trình bày đầy đủ về phòng, trống và âm phản xạ ở @sec:wsp-inverse-square-limits. Tập M7 (Cơ học môi trường liên tục và đàn hồi) đưa ra phương trình của một tấm cứng, mà các mode của nó tạo nên các hình Chladni ở @fig:wsp-opening. Tập E3 (Quang học) dùng sóng phẳng và sóng cầu của ánh sáng, định luật nghịch đảo bình phương cho ánh sáng của một ngôi sao, và độ dịch Doppler của các vạch phổ. Tập R1 (Thuyết tương đối hẹp) suy ra công thức Doppler của ánh sáng, vốn không cần môi trường (@sec:wsp-medium-frame). Tập Q1 (Vật lí hiện đại) tách biến phương trình sóng của một electron trong một hộp, như @sec:wsp-rect làm, và tìm thấy các trạng thái suy biến có cùng năng lượng, giống như màng vuông có các mode suy biến. Math 3.0 trình bày phép tách biến và toán tử Laplace một cách tổng quát (math3:N9).

## Sách tham khảo khác

- Cuốn *Theory of Sound* của Rayleigh có miễn phí trên Internet Archive. Chương IX của nó trình bày màng, trống và các mode suy biến [@rayleigh1877].
- Fletcher và Rossing trình bày các loại trống của dàn nhạc giao hưởng và của khắp thế giới, và đưa ra các mode đo được của trống định âm [@fletcher1998].
- Pierce trình bày âm của một nguồn điểm, âm phản xạ trong phòng và sự hấp thụ của không khí, dành cho bạn nào muốn học lí thuyết âm học đầy đủ [@pierce2019].
- Thư viện số các hàm toán học của NIST cho các nghiệm của hàm Bessel với nhiều chữ số, và có miễn phí trên mạng [@olver2026].

## Thảo luận

1. Trống không có họa âm, nhưng người chơi trống vẫn lên dây cho nó. "Đúng giọng" có nghĩa là gì đối với một cái trống? Hãy nghe một trống tom, một trống snare và một trống tabla, và cho biết cái nào có cao độ mà bạn có thể hát theo.
2. Một người bạn nói rằng cao độ của một ô tô tăng lên khi xe đến gần. Vì sao nhiều người nghe thấy như vậy? Hãy lập kế hoạch cho một phép thử bằng điện thoại để trả lời câu hỏi này.
3. Bạn đứng yên và gió thổi từ một còi báo động tới bạn. @sec:wsp-medium-frame nói rằng không có độ dịch. Bây giờ còi ở trên một ô tô đang chạy và gió vẫn thổi. Bạn đưa những tốc độ nào vào @eq:wsp-doppler?
4. Trong một phòng hòa nhạc, âm không giảm theo $1/r^2$. Ở đó định luật nghịch đảo bình phương có sai không? Bạn sẽ đo gì để tìm nơi nó đúng?
