---
title: Ghi chú
source: content/E3-optics/09-fabry-perot/notes.md
source_hash: "dffc3235"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
George Airy tính ra tổng của nhiều chùm trong bản mỏng vào những năm 1830, khi ông nghiên cứu các vân tròn của bản mỏng. Hàm mang tên ông ra đời rất lâu trước khi có gương nào làm các đỉnh của hàm sắc nét được. Ở Marseille, Charles Fabry và Alfred Pérot tráng bạc hai tấm kính và giữ chúng song song bằng một miếng đệm. Bài báo năm 1899 của họ trình bày lí thuyết và nhiều ứng dụng của dụng cụ mới [@fabry1899]. Với dụng cụ này, họ đo bước sóng của nhiều vạch chính xác hơn các cách tử thời đó.
:::

::: note {for=history}
Kính lọc và gương nhiều lớp ra đời vào những năm 1940, khi người ta phủ được màng trong chân không với độ dày biết trước. Laser hồng ngọc năm 1960 có hai đầu tráng bạc. Laser heli-neon cùng năm đó đã dùng gương điện môi. Các chồng lớp tốt nhất ngày nay chỉ hấp thụ vài phần triệu, và chúng tạo nên các gương của LIGO.
:::

::: note {for=history}
Năm 1958, Arthur Schawlow và Charles Townes đề xuất một maser cho ánh sáng, dựng giữa hai gương song song. Đó là giao thoa kế Fabry-Pérot có môi trường khuếch đại bên trong, và các mode của nó trở thành các vạch của laser. Năm 1972, Rainer Weiss tính ra thiết kế của giao thoa kế laser dò sóng hấp dẫn. Về sau các nhánh của LIGO trở thành các hốc cộng hưởng tích trữ ánh sáng. Advanced LIGO bắt được sóng đầu tiên ngày 14 tháng 9 năm 2015, vài ngày trước khi đợt quan sát đầu tiên dự kiến bắt đầu [@abbott2016].
:::

## Đi tiếp đến đâu

Chương 12 đo phổ bằng cách tử. Nhiều khe của cách tử cộng nhiều chùm như etalon, với năng suất phân giải $mN$ thay cho $m\mathcal{F}$. Chương 13 giải thích chiết suất của vật liệu (@sec:lim-lorentz), đại lượng quyết định độ chênh chiết suất của chồng lớp. Chồng lớp một phần tư bước sóng là tinh thể quang tử đơn giản nhất. Đó là vật liệu có chiết suất lặp lại với chu kì gần bằng bước sóng. Q6 xét laser và các mode của nó bằng photon.

## Dữ liệu

Chiết suất của titan điôxit, 2,35, và của silica, 1,46, là các giá trị điển hình của màng gần \qty{550}{nm}. Màng thật thay đổi theo cách chế tạo. Các đường cong ở @fig:fpi-stack, @fig:fpi-mirror, @fig:fpi-filter và @fig:fpi-opening được tính bằng ma trận của mỗi màng. Các màng không có mất mát, và ánh sáng tới vuông góc hoặc theo góc đã cho. Mô hình cánh cứng ở @fig:fpi-beetle dùng chiết suất 1,7 và 1,5, tức mô hình đơn giản của các lớp trong vỏ [@seago2009]. Đó không phải số đo của một loài cụ thể. Độ tách của vạch đỏ của cadmi, \qty{14.0}{GHz} cho mỗi tesla, suy ra từ điện tích và khối lượng của electron trong CODATA 2022. Các vân tròn ở @fig:fpi-rings được tính từ @eq:fpi-airy. Các số liệu của LIGO lấy từ bài báo thiết kế của Advanced LIGO [@aasi2015]. Đó là các nhánh dài \qty{3994.5}{m} với độ mịn 450 và gương vào 1,4 phần trăm. Chúng cũng gồm \qty{5.2}{kW} ở bản chia chùm, \qty{750}{kW} trong mỗi nhánh, và hốc lọc mode đầu vào. Thời gian lưu \qty{1.91}{ms} được tính từ độ mịn và chiều dài. Độ mịn $2\pi/T = 449$ và công suất \qty{740}{kW} được tính từ độ truyền qua, so với các con số công bố 450 và \qty{750}{kW}. Độ rộng \qty{1.5}{GHz} của vùng khuếch đại của laser heli-neon và độ giãn nở của thủy tinh borosilicat là các giá trị điển hình. Các số đọc của bài thực hành được mô phỏng từ @eq:fpi-plate-rings, như @sec:fpi-plate-lab đã nêu.

## Các sách khác

Hecht [@hecht2017, Chapter 9] trình bày giao thoa kế Fabry-Pérot và màng nhiều lớp bằng cùng hàm truyền qua Airy. Pedrotti, Pedrotti và Pedrotti [@pedrotti2017, Chapters 8 and 22] đưa ra etalon và phương pháp ma trận cho màng. Saleh và Teich [@saleh2019, Chapters 7 and 11] xét chồng lớp như tinh thể quang tử và etalon như bộ cộng hưởng. Hariharan [@hariharan2007] mô tả nhiều giao thoa kế nhiều chùm như cách chúng được dùng trong phòng thí nghiệm. Bài tổng quan của Seago và cộng sự [@seago2009] cho thấy các lớp của nhiều loài cánh cứng dưới kính hiển vi điện tử, cùng màu của chúng.
