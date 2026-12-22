---
title: Ghi chú
source: content/M2-oscillations-and-waves/10-dispersion/notes.md
source_hash: "aeaf8552"
translator: agent:m1ch13
reviewed_by: ""
---

## Lịch sử

Khái niệm vận tốc nhóm hình thành trong thế kỉ mười chín, từ việc nghiên cứu sóng trên mặt nước. George Stokes ra bài toán về tổng của hai sóng có số sóng gần nhau cho sinh viên ở Cambridge năm 1876. Trong cuốn *The Theory of Sound* năm 1877, Lord Rayleigh cho tốc độ của nhóm sóng là $\mathrm{d}\omega/\mathrm{d}k$, và cùng năm đó Osborne Reynolds chỉ ra rằng năng lượng của sóng nước sâu chuyển động với một nửa tốc độ của các đỉnh sóng.

William Thomson, sau này là Lord Kelvin, nghiên cứu cả hai đầu của hệ thức sóng nước. Năm 1871 ông tìm ra tốc độ nhỏ nhất của sóng trên mặt nước, khoảng $\qty{23}{cm/s}$, và đề xuất tên gợn sóng (ripples) cho các sóng ngắn do sức căng mặt ngoài chi phối. Năm 1887 ông giải thích vệt sóng sau tàu bằng phép dựng hình ở @fig:dsp-kelvin-construction [@kelvin1887].

Những người làm đàn piano từ lâu đã biết rằng một dây ngắn và dày nghe lệch với chính nó. Năm 1952 Robert Young đo các họa âm của các dây trơn của sáu cây đàn piano và cho độ bất điều hòa trên toàn bàn phím [@young1952]. Năm 1962 Harvey Fletcher và các đồng nghiệp đo tới 49 họa âm của từng nốt [@fletcher1962]. Họ cũng tạo ra các âm tổng hợp, và thấy rằng các họa âm bị lệch cao là một phần của âm sắc ấm của một cây đàn piano thật.

Năm 1963 Walter Munk và các đồng nghiệp ghi sóng lừng tại đảo San Clemente bằng một dãy cảm biến áp suất đặt trên đáy biển [@munk1963]. Từ độ dốc của các đường gờ trong phổ của họ, như ở @sec:dsp-swell-buoy, họ tìm ra các cơn bão đã tạo ra sóng lừng, trong đó có những cơn bão ở Ấn Độ Dương. Vài năm sau, cùng nhóm này theo dõi từng đoàn sóng lừng từ New Zealand tới Alaska, băng qua toàn bộ Thái Bình Dương.

## Ứng dụng ngày nay

- Các bản dự báo sóng cho tàu thuyền, bến cảng và người lướt sóng giải bài toán vận chuyển năng lượng sóng trên các đại dương. Mỗi dải tần số và hướng chuyển động với vận tốc nhóm riêng của nó, $gT/(4\pi)$ trên nước sâu, như ở @sec:dsp-swell-sorting. Các phao của Trung tâm Dữ liệu Phao Quốc gia Hoa Kỳ, như trạm 46086 ở @sec:dsp-swell-buoy, kiểm tra các bản dự báo mỗi nửa giờ [@ndbc2026].
- Các trung tâm cảnh báo sóng thần dùng tốc độ $\sqrt{gh}$ của nước nông ở @eq:dsp-shallow cùng với bản đồ độ sâu đại dương để tính thời điểm sóng thần tới từng bờ biển. Một sóng từ một trận động đất gần Chile cần khoảng một ngày để băng qua Thái Bình Dương tới Nhật Bản.
- Các máy lên dây điện tử cho đàn piano đo các họa âm của từng dây và tính độ bất điều hòa $B$ của nó. Sau đó chúng tính các quãng tám kéo giãn ở @sec:dsp-stretch cho chính cây đàn đó, chứ không phải cho một dây lí tưởng.
- Các kĩ sư đóng tàu tạo dáng thân tàu sao cho các sóng của vệt sóng Kelvin nhỏ ở tốc độ hành trình, vì năng lượng trong vệt sóng là năng lượng mà động cơ phải cung cấp.
- Các nhà địa chấn học đo tốc độ của các sóng mặt của động đất ở nhiều chu kì. Sóng chu kì dài đi sâu hơn vào lòng Trái Đất, nên sự tán sắc của sóng mặt cho biết tốc độ âm trong vỏ và trong lớp phủ ở từng độ sâu.

## Đi tiếp đến đâu

Chương 11 đưa sóng từ một đường thẳng lên một mặt phẳng và vào không gian, và Chương 12 thêm các sóng từ hai nguồn trở lên. Cả hai chương dùng sóng không tán sắc, nên các hình dạng trong đó không loe rộng. Tập M5 (Cơ học chất lưu) suy ra hệ thức tán sắc của sóng nước mà @sec:dsp-water phát biểu, từ dòng chảy của nước bên dưới sóng. Tập M7 (Cơ học môi trường liên tục và đàn hồi) suy ra lực uốn ở @eq:dsp-bending-force cho dầm và tấm. Tập E3 (Quang học) gặp tán sắc dưới dạng sự thay đổi chiết suất của thủy tinh theo màu ánh sáng: nó làm lăng kính tách ánh sáng trắng, và nó làm loe rộng các xung ánh sáng ngắn trong sợi quang, giống như @eq:dsp-packet-width làm loe rộng một bó sóng lừng. Tập Q1 (Vật lí hiện đại) viết một electron đang chuyển động như một bó sóng với hệ thức tán sắc $\omega = \hbar k^2/(2m)$. Đỉnh của nó chuyển động với vận tốc nhóm, chính là tốc độ của electron, và bó sóng loe rộng như ở @sec:dsp-packet-width.

## Sách tham khảo khác

- French trình bày tán sắc, vận tốc pha và vận tốc nhóm trong chương về sóng chạy, với sóng nước là ví dụ chính [@french1971waves].
- Georgi xây dựng sóng từ các mode chuẩn, và các chương của ông về sóng chạy và tín hiệu trình bày tán sắc và bó sóng. Cuốn sách được tác giả cho đọc miễn phí trên mạng [@georgi1993].
- Fletcher và Rossing trình bày dây cứng với hai đầu khớp và hai đầu ngàm, và âm thanh của đàn piano [@fletcher1998].
- Lighthill suy ra hệ thức tán sắc của sóng nước ở mọi độ sâu và trình bày sóng sau tàu, cho bạn đọc đã biết các phương trình của chất lưu [@lighthill2001].

## Thảo luận

1. Một người bạn nói rằng một tín hiệu không bao giờ đi nhanh hơn các đỉnh sóng của nó. Trên một dây cứng, vận tốc nhóm lớn hơn vận tốc pha. Ai đúng, và "tốc độ của một tín hiệu" ở đây nghĩa là gì?
2. Trên nước sâu, các đỉnh sóng chuyển động nhanh gấp đôi năng lượng. Một đỉnh sóng từ đâu tới, và nó đi đâu? Hãy quan sát một nhóm sóng từ một cầu tàu hoặc trong một đoạn video, và kiểm tra câu trả lời của bạn.
3. Một cây đàn piano được lên dây theo các quãng tám đúng, với mọi tỉ số tần số đúng bằng 2, nghe tệ hơn một cây có các quãng tám kéo giãn. Cách lên dây đúng tỉ số đó có "đúng" không? Một cách lên dây "đúng" nghĩa là gì?
4. Phao ở @sec:dsp-swell-buoy cho khoảng cách tới một cơn bão từ năm ngày đo, không cần bản đồ thời tiết. Những giả thiết nào của mô hình có thể làm khoảng cách bị sai, và bạn sẽ kiểm tra từng giả thiết như thế nào?
