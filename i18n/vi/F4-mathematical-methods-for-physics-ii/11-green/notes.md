---
title: Ghi chú
source: content/F4-mathematical-methods-for-physics-ii/11-green/notes.md
source_hash: "b9f18f8b"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
George Green là một người xay bột ở Nottingham, tự học toán. Năm 1828 ông in một tiểu luận về điện và từ cho khoảng năm mươi người đặt mua [@green1828]. Tiểu luận đặt tên cho hàm thế, chứng minh đồng nhất thức mang tên ông, và dùng thế của một điện tích điểm đặt trước một vật dẫn nối đất, tức hàm triệt tiêu trên vật dẫn. Đó chính là hàm Green của @sec:grn-poisson. Green vào Cambridge làm sinh viên năm bốn mươi tuổi và mất năm 1841, khi tiểu luận của ông hầu như chưa ai biết đến.
:::

::: note {for=history}
William Thomson tìm thấy một bản của tiểu luận năm 1845, lúc ông vừa học xong ở Cambridge, và mang nó sang Paris cho Liouville và Sturm xem. Cũng năm ấy ông viết thư cho Liouville trình bày phương pháp ảnh: trường của một điện tích gần một mặt cầu hay một mặt phẳng nối đất là trường của điện tích ấy và của một điện tích thứ hai đặt sau mặt [@thomson1845]. Sau đó ông cho in lại tiểu luận của Green trên tạp chí Crelle, và nhờ vậy nó đến được với các nhà toán học ở châu Âu lục địa.
:::

::: note {for=history}
Maxwell tìm ra tính thuận nghịch trong các khung giàn của kĩ sư. Năm 1864 ông đưa ra cách tính lực trong các thanh của một khung giàn từ độ giãn của từng thanh, và nhận thấy rằng một tải đặt ở một mắt làm mắt thứ hai dịch chuyển đúng bằng mức mà cùng tải ấy đặt ở mắt thứ hai làm mắt thứ nhất dịch chuyển [@maxwell1864]. Năm 1872 Betti mở rộng quy tắc cho mọi vật đàn hồi, và Rayleigh đưa nó vào âm học và vào dao động của mọi hệ tuyến tính.
:::

## Đi tiếp đến đâu

Trong điện động lực học, hàm Green trễ @eq:grn-retarded cho các thế trễ, tức trường của các điện tích chuyển động, và bức xạ của một ăng-ten. Trong cơ học lượng tử, hàm Green của phương trình Schrödinger là hàm truyền (propagator), và sự tán xạ của một hạt là tổng theo các tương tác điểm của nó. Kĩ sư gặp cùng ý ấy dưới tên đường ảnh hưởng của một cây cầu, tức dáng mà một tải di động tạo ra tại một điểm, và dưới tên đáp ứng xung của một bộ lọc.

## Dữ liệu

Sợi dây đàn hồi ở phần mở đầu là loại dây thun tròn bán ở hàng may mặc, dày chừng \qty{3}{mm}, nặng \qty{6.0}{g} mỗi mét. Trọng lượng riêng làm nó võng \qty{1.8}{mm} ở giữa, phần mà bài thí nghiệm trừ đi. Lực căng \qty{6.0}{N} kéo một sợi dây như thế dài thêm vài chục xentimét, nên độ cứng chừng \qty{30}{N/m} là một ước đoán hợp lí; hãy đo sợi dây của chính bạn. Đường dây điện của @ex:grn-power-line dùng loại dây nhôm lõi thép có tên Drake, \qty{1.628}{kg/m}, một cỡ phổ biến cho đường dây cao thế; lực căng của nó lấy chừng một phần năm lực kéo đứt. Sợi dây của @ex:grn-wire dùng độ dẫn nhiệt của đồng, \qty{400}{W/(m K)}. Hệ số tỏa nhiệt ra không khí đứng yên, $h = \qty{20}{W/(m^2 K)}$, là một giá trị vừa phải: một sợi dây mảnh tỏa nhiệt ra không khí nhanh hơn một tấm rộng, và bức xạ thêm vào một chút. Góc xe của @ex:grn-car có dao động nhún của thân xe gần \qty{1.2}{Hz} và độ cản bằng $0{,}3$ giá trị tới hạn, cả hai đều trong khoảng thường gặp ở ô tô [@gillespie1992]. Thanh đồng của @ex:grn-iron dùng $k = \qty{401}{W/(m.K)}$, $\rho = \qty{8960}{kg/m^3}$ và $c_p = \qty{385}{J/(kg.K)}$ ở gần nhiệt độ phòng [@haynes2016]. Một cú chạm ngắn của mỏ hàn đưa vào một sợi dây to từ vài jun tới vài chục jun. Tốc độ âm \qty{343}{m/s} là tốc độ trong không khí khô ở \qty{20}{°C}. Mực \qty{8}{\micro m} mang \qty{20}{\micro C/g} là điển hình cho máy in dùng mực khô; các hạt mực thật có kích cỡ và điện tích trải trong một khoảng [@schein1992].

## Các sách khác

Boas [@boas2006, Chương 8 và 13] dựng hàm Green cho phương trình vi phân thường từ bước nhảy và dùng chúng cho phương trình Poisson. Riley, Hobson và Bence [@riley2006, Chương 15 và 21] trình bày cách dựng từ hai nghiệm và hàm Green của các phương trình chính của vật lí. Arfken, Weber và Harris [@arfken2013, Chương 10] xét hàm Green trong một chiều và ba chiều, cùng tính đối xứng của chúng. Jackson [@jackson1999, Chương 1 và 2] dùng định lí Green và phương pháp ảnh cho thế gần các vật dẫn, và [@jackson1999, Chương 6] dựng hàm Green trễ của phương trình sóng. Pierce [@pierce2019] xét âm thanh của một nguồn điểm và các tiếng vọng của nó từ tường của một căn phòng. math3:N4 và math3:N9 cho các chứng minh.
