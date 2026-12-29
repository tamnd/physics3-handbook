---
title: Ghi chú
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/notes.md
source_hash: "0195ecf7"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một cỗ máy để sưởi hay làm mát một ngôi nhà.** Năm 1852, William Thomson, sau này là Lord Kelvin, đọc một bài báo về việc sưởi hay làm mát các tòa nhà bằng các dòng không khí [@thomson1852]. Từ động cơ thuận nghịch, ông chứng tỏ rằng một cỗ máy do một động cơ chạy có thể bơm nhiệt vào nhà từ không khí lạnh hơn bên ngoài. Nó cho nhiều nhiệt hơn lượng nhiệt mà nhiên liệu của động cơ cho khi đốt trong lửa. Ông cũng thấy rằng cùng cỗ máy ấy, chạy theo chiều ngược lại, sẽ làm mát. Cả hai việc của chương này đều bắt đầu từ đó.

**Một nhãn cho mọi máy.** Việt Nam bắt buộc dán nhãn năng lượng cho máy điều hòa từ ngày 1 tháng 7 năm 2013, và từ năm 2016, máy dưới mức thấp nhất bị cấm bán [@nguyen2026, pp. 21, 23]. Lúc đầu các nhãn dùng EER của một phép thử, và từ bản năm 2012 của TCVN 7830, chúng dùng CSPF theo mùa. Bản năm 2021, có hiệu lực từ ngày 1 tháng 1 năm 2025, nâng mức năm sao cho một máy hai cụm thông dụng từ 4,2 lên 5,2 [@nguyen2026, p. 24].
:::

## Nguồn và tài liệu đọc thêm

- **Vật lí.** T1, Chương 9, xây dựng tủ lạnh và bơm nhiệt, các hệ số của chúng và chu trình nén hơi; Chương 7 cho các giới hạn Carnot và Chương 5 cho nhiệt trở của tường. MacKay tính nhiệt của một ngôi nhà và lượng mà một bơm nhiệt tiết kiệm được trong một chương ngắn và rõ ràng [@mackay2009, Chapter 21].
- **Năng lượng và công trình.** Andrews và Jelley trình bày bơm nhiệt và nhu cầu năng lượng của công trình trong một giáo trình đại học [@andrews2017, Chapters 5 and 11].
- **Cỗ máy.** Dữ liệu kĩ thuật của nhà sản xuất cho công suất lạnh, phần hiển nhiệt và công suất điện ở mọi cặp nhiệt độ trong nhà và ngoài trời [@daikin2024]. Những bảng như vậy có cho hầu hết các máy, và đáng đọc trước khi mua một máy.
- **Hệ số theo mùa.** ISO 16358-1 định nghĩa CSPF, mùa chuẩn và hệ số non tải [@iso2013cspf]. TCVN 7830:2021 đặt ra các sao, và TCVN 10273-1:2013 là bản tiếng Việt của phương pháp ISO [@tcvn2021ac]. Các quy định của châu Âu về nhãn, với SEER, SCOP và các hạng của chúng, nằm trong Quy định 626/2011 [@eu2011ac].
- **Thị trường.** Một báo cáo năm 2026 cho Sáng kiến Làm lạnh Xanh khảo sát các máy điều hòa ở Việt Nam, nhãn của chúng và lượng điện chúng dùng [@nguyen2026].
- **Tường.** ISO 6946 cho phương pháp của @eq:bld-u và các nhiệt trở bề mặt [@iso1996]. QCVN 09:2017/BXD cho các hệ số dẫn nhiệt, các hệ số hấp thụ và các giới hạn cho vỏ của các công trình lớn ở Việt Nam [@bxd2017].
- **Thời tiết.** Số giờ của Nội Bài trong @fig:bld-bins lấy từ Integrated Surface Database, qua bộ dữ liệu data/B1/hanoi-weather [@smith2011].

## Giới hạn của mô hình

- **Các dàn.** Các nhiệt độ $\qty{10}{°C}$ và $\qty{45}{°C}$ trong @fig:bld-ladder và các khoảng chênh của @fig:bld-cop là các giá trị điển hình, không phải dữ liệu của nhà sản xuất. Tỉ lệ 0,45 của giới hạn của các dàn phụ thuộc vào chúng.
- **Một tốc độ.** @ex:bld-cspf coi một máy biến tần như một máy một tốc độ, với các hàng đầy tải trong bảng của nó. CSPF thật của nó theo TCVN 7830 sẽ đến từ các phép thử khi non tải và sẽ cao hơn.
- **Tải.** Đường tải thẳng của ISO 16358-1 là một quy ước. Tải của một căn phòng thật phụ thuộc vào mặt trời, con người và giờ trong ngày cũng như vào nhiệt độ ngoài trời. Vì thế hệ số cho các giờ của Hà Nội chỉ cho thấy các khoảng làm kết quả dịch chuyển thế nào.
- **Dòng ổn định.** Các hệ số truyền nhiệt U giả thiết một dòng ổn định qua các lớp phẳng và đồng đều. Các mạch vữa, khung cửa sổ và bê tông của dầm và cột cho nhiều nhiệt đi qua hơn. Khối lượng của một bức tường làm dòng nhiệt chậm lại và êm hơn trong một ngày.
- **Mặt trời.** Cường độ $\qty{900}{W/m^2}$, $\varepsilon \Delta R$ bằng $\qty{60}{W/m^2}$ và $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$ là các giá trị tròn. Gió làm $h_\mathrm{o}$ tăng và làm nhiệt độ không khí-mặt trời giảm. Mái bị bẩn dần và hấp thụ nhiều hơn theo thời gian.
- **Bảng của quy chuẩn.** Với mỗi tường xây trong Phụ lục 6 của QCVN 09, nhiệt trở được liệt kê lớn hơn tổng các lớp của chính nó theo công thức của chính quy chuẩn khoảng $\qty{0.145}{m^2 K/W}$. Với gạch đặc $\qty{220}{mm}$, bảng ghi 0,62 trong khi tổng cho 0,47. Với tấm có xốp, hai giá trị khớp nhau. Chúng tôi chưa tìm ra lí do, và chương này dùng các tổng.

## Ứng dụng ngày nay

- **Nhãn.** Mọi máy điều hòa bán ở Việt Nam đều mang CSPF và các sao của @tbl:bld-tcvn, và nhà sản xuất của nó công bố một bảng giống @tbl:bld-daikin.
- **Quy chuẩn.** Người thiết kế văn phòng, khách sạn, trường học và chung cư rộng hơn $\qty{2500}{m^2}$ phải chứng tỏ rằng tường, mái và cửa sổ của chúng đạt QCVN 09 [@bxd2017].
- **Lưới điện.** Đơn vị vận hành lưới điện đề nghị các hộ gia đình đặt máy ở $\qty{26}{°C}$ trở lên vào những ngày nóng nhất, vì độ nâng nhỏ hơn tiết kiệm công suất vào giờ cao điểm [@thao2026].
