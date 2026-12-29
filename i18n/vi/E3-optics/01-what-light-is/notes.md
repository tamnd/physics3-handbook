---
title: Ghi chú
source: content/E3-optics/01-what-light-is/notes.md
source_hash: "c46d5681"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Rømer không tính ra một tốc độ ánh sáng. Vào tháng Chín năm 1676, ông báo với Viện Hàn lâm Khoa học ở Paris rằng lần thực của Io ngày 9 tháng Mười Một sẽ đến muộn khoảng mười phút so với dự đoán của các bảng. Khi đó Trái Đất đang đi ra xa Sao Mộc. Lần thực đến muộn, đúng như ông đã nói, và vào tháng Mười Hai ông giải thích sự chậm trễ bằng thời gian mà ánh sáng cần [@romer1676]. Nhiều nhà thiên văn ở Paris không chấp nhận ý tưởng này, vì các lần thực của các vệ tinh khác của Sao Mộc không cho thấy cùng sự chậm trễ trong các bảng thời đó. Huygens kết hợp con số 22 phút của Rømer với kích thước quỹ đạo của Trái Đất và tìm được một tốc độ khoảng \qty{2.2e8}{m/s} [@huygens1690]. Quang sai của ánh sáng sao do Bradley tìm ra năm 1729 cho một bằng chứng độc lập, và sau đó ít nhà thiên văn còn nghi ngờ rằng ánh sáng cần thời gian.
:::

::: note {for=history}
Thí nghiệm trong nước là một cuộc đua giữa Foucault và Fizeau, hai người từng cùng làm việc về chụp ảnh Mặt Trời. Arago đề xuất phép thử này năm 1838, nhưng các gương quay thời đó quá chậm. Năm 1850 Foucault báo cáo trước, sớm hơn vài tuần so với Fizeau và Louis Breguet, những người dùng cùng phương pháp [@foucault1850]. Cả hai đều thấy rằng ánh sáng đi chậm hơn trong nước. Foucault không đo tỉ số của các tốc độ; ông chỉ ra rằng độ dịch chuyển của ảnh khi ánh sáng đi qua nước lớn hơn.
:::

::: note {for=history}
Taylor là một sinh viên 23 tuổi khi ông làm thí nghiệm năm 1909 [@taylor1909]. J. J. Thomson đã gợi ý rằng năng lượng của ánh sáng có thể phân bố không đều trên mặt sóng của nó, thành các đốm riêng rẽ, và khi đó ánh sáng yếu nhất sẽ cho các vân theo một kiểu khác. Taylor đặt một ngọn đèn, một khe, các tấm kính hun khói, một cây kim và một tấm kính ảnh vào trong một cái hộp, và phơi sáng tới khoảng ba tháng. Các vân sắc nét như với ánh sáng mạnh. Từ photon chỉ xuất hiện năm 1926, và lí thuyết đầy đủ về ánh sáng yếu, trong đó mỗi photon giao thoa với chính nó, chỉ đến cùng cơ học lượng tử.
:::

## Đi tiếp đến đâu

Chương 2 bẻ cong các tia sáng ở một mặt phân cách bằng định luật khúc xạ ánh sáng, và tìm ra định luật này từ tốc độ $c/n$ của chương này. Các Chương 3 và 4 dựng thấu kính và dụng cụ quang học từ các tia sáng. Chương 5 quay lại với trường ngang và sự phân cực của nó, và Chương 6 tìm xem một bề mặt phản xạ bao nhiêu ánh sáng từ các trường của E1. Chương 7 cộng hai sóng và dùng quang lộ để đếm pha của chúng, và Chương 10 suy ra các vân của @fig:lit-edge-fringes và số Fresnel từ tổng của các sóng đi ra từ một lỗ. Chương 13 giải thích vì sao chiết suất phụ thuộc vào tần số (@sec:lim-lorentz), và @exr:lim-water-resonance cho thấy vì sao nước có $n^2 \ne \kappa$. Ngoài tập này, quang sai của ánh sáng sao nằm trong A1, lịch sử các phép đo $c$ nằm trong E1, các photon nằm trong Q1, Chương 4, và lí thuyết lượng tử của ánh sáng yếu nằm trong Q6.

## Dữ liệu

Hai mươi số đo của @exr:lit-michelson-data là hai mươi số đầu tiên trong một trăm số của bảng năm 1880 của Michelson [@michelson1880], tính bằng km/s trong không khí, trước các hiệu chỉnh của ông. Các con số của Fizeau trong @sec:lit-speed lấy từ báo cáo năm 1849 của ông [@fizeau1849]. Đơn vị thiên văn là giá trị chính xác \qty{149597870700}{m}. Đường kính của Mặt Trời, \qty{1.392e9}{m}, bằng hai lần bán kính danh định của nó. Quỹ đạo của Sao Mộc được lấy là một đường tròn bán kính \qty{5.203}{au}, và chu kì của Io là \qty{1.769}{d}. Tốc độ $c$ là giá trị được định nghĩa của @eq:lit-c-defined. Hàm hiệu suất sáng $V(\lambda)$ của @fig:lit-vlambda và các giá trị của nó trong bài lấy từ bộ dữ liệu `cie-vlambda` của CIE, một bản sao của bảng chính thức của CIE 018:2019 theo giấy phép CC BY-SA 4.0 [@cie2019]. Các hằng số điện môi của @fig:lit-n-kappa là các giá trị của bộ dữ liệu `maryott1951` của E1 [@maryott1951], ở \qty{25}{°C}. Chiết suất của các chất lỏng là các giá trị của CRC Handbook cho vạch D của natri ở \qty{20}{°C} [@haynes2016]; sự khác biệt về nhiệt độ làm chúng thay đổi ít hơn 0,003. Độ rọi năng lượng của Sirius và của Mặt Trăng tròn trong @fig:lit-fields được tính từ cấp sao của chúng, $-1{,}46$ và $-12{,}7$, so với $-26{,}74$ của Mặt Trời, cùng với phổ của Mặt Trời. Các số đọc của bài thực hành với đèn pin là số đọc mô phỏng.

## Các sách khác

Hecht [@hecht2017, Chapters 1 and 4] trình bày lịch sử các ý tưởng về ánh sáng và các phép đo tốc độ của nó, và bắt đầu sự truyền ánh sáng từ sự tán xạ của sóng. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapter 1] cho một lịch sử ngắn và các đơn vị của phép đo bức xạ và phép đo quang. Feynman [@feynman1963, Chapter 26] bắt đầu quang học từ nguyên lí Fermat về thời gian ngắn nhất và chỉ ra nơi mô hình tia sáng dừng lại. Các báo cáo gốc ngắn và dễ đọc: đề xuất của Galileo về các ngọn đèn lồng [@galileo1638], ghi chú của Rømer [@romer1676], ba trang của Fizeau [@fizeau1849] và báo cáo của Michelson với đầy đủ các bảng [@michelson1880]. Ghi chú của Taylor về ánh sáng yếu dài hai trang [@taylor1909].
