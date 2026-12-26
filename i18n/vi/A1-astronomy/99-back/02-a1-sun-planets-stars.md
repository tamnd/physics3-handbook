---
title: Mặt Trời, các hành tinh và các ngôi sao
source: content/A1-astronomy/99-back/02-a1-sun-planets-stars.md
source_hash: "385f31f2"
translator: agent:m1ch08
reviewed_by: ""
---

Các bảng này gom lại những con số mà các chương dùng đi dùng lại. Hãy tra ở đây khi một bài toán cần bán kính của Sao Hỏa hay khoảng cách của Sirius. Mỗi bảng ghi rõ nguồn của nó. Các giá trị khớp với các giá trị trong các chương, vì các chương trích cùng những nguồn đó.

## Mặt Trời

Bán kính, độ trưng và nhiệt độ là các giá trị danh định của Nghị quyết B3 IAU 2015 [@prsa2016]. Chúng chính xác theo định nghĩa, và gần với các giá trị đo được. Khối lượng suy ra từ $(GM)_\odot$ danh định và $G$ đo được, nên nó mang độ bất định của $G$, 22 phần triệu.

| Đại lượng | Giá trị |
| --- | --- |
| khối lượng | $M_\odot = (GM)_\odot/G = \qty{1.98841e30}{kg}$ |
| bán kính | $R_\odot = \const[full]{R_sun}$ |
| độ trưng | $L_\odot = \qty{3.828e26}{W}$ |
| nhiệt độ hiệu dụng | $T_\odot = \qty{5772}{K}$ |
| khối lượng riêng trung bình | $\qty{1410}{kg/m^3}$ |
| gia tốc trọng trường ở bề mặt | $(GM)_\odot/R_\odot^2 = \qty{274}{m/s^2}$ |
| đường kính góc ở $\qty{1}{au}$ | $2R_\odot/\qty{1}{au} = \qty{0.533}{°}$ |
| thời gian ánh sáng đi hết $\qty{1}{au}$ | $\qty{499.0}{s}$ |
| thông lượng ở $\qty{1}{au}$ | $L_\odot/(4\pi \cdot \qty{1}{au}^2) = \qty{1361}{W/m^2}$ |

## Các hành tinh

Khối lượng, bán kính và khối lượng riêng lấy từ bảng số liệu hành tinh của NASA [@williams2026], trong bộ dữ liệu `nasa-planets`. Bán kính là bán kính ở xích đạo. Bán trục lớn $a$ và tâm sai $e$ là các yếu tố trung bình của J2000 [@standish2026], trong bộ dữ liệu `planet-orbits`. Chu kì là chu kì thiên văn, suy từ tốc độ tăng của kinh độ trung bình trong cùng bảng đó.

| Hành tinh | Khối lượng ($M_\oplus$) | Bán kính (km) | Khối lượng riêng ($\mathrm{kg/m^3}$) | $a$ (au) | $e$ | Chu kì (năm) |
| --- | --- | --- | --- | --- | --- | --- |
| Sao Thủy | 0,0553 | 2440 | 5429 | 0,387 | 0,206 | 0,2409 |
| Sao Kim | 0,816 | 6052 | 5243 | 0,723 | 0,007 | 0,6152 |
| Trái Đất | 1 | 6378 | 5514 | 1,000 | 0,017 | 1,0000 |
| Sao Hỏa | 0,108 | 3396 | 3934 | 1,524 | 0,093 | 1,881 |
| Sao Mộc | 318 | 71 492 | 1326 | 5,203 | 0,048 | 11,86 |
| Sao Thổ | 95,1 | 60 268 | 687 | 9,537 | 0,054 | 29,45 |
| Sao Thiên Vương | 14,5 | 25 559 | 1270 | 19,19 | 0,047 | 84,02 |
| Sao Hải Vương | 17,1 | 24 764 | 1638 | 30,07 | 0,009 | 164,8 |

Khối lượng của Trái Đất là $M_\oplus = (GM)_\oplus/G = \qty{5.9722e24}{kg}$. Bốn hành tinh trong có khối lượng riêng từ 3900 đến 5500 kilôgam trên mét khối, khối lượng riêng của đá và sắt. Các hành tinh khổng lồ đặc kém hơn đá, và Sao Thổ còn đặc kém hơn nước.

## Các ngôi sao gần nhất

Bảng liệt kê các ngôi sao trong phạm vi $\qty{3.3}{pc}$ quanh Mặt Trời. Chúng lấy từ mẫu 10 parsec của Reylé và các cộng sự [@reyle2021], trong bộ dữ liệu `nearby-stars`. Phần lớn các thị sai đến từ Gaia. Các ngôi sao cùng một hệ có chung một số thứ tự. Hai khoảng cách của Sirius đến từ hai vệ tinh, Hipparcos cho A và Gaia cho B. Chúng chênh nhau 1 phần trăm, dù hai ngôi sao ở sát nhau. Ô $V$ để trống nghĩa là danh mục không cho cấp sao nhìn thấy. Ở cột cuối, M là một sao lùn đỏ, và DA là một sao lùn trắng. L, T và Y là các sao lùn nâu, quá nhẹ để đốt hiđrô.

| STT | Ngôi sao | Khoảng cách (pc) | Khoảng cách (năm ánh sáng) | $V$ | Loại |
| --- | --- | --- | --- | --- | --- |
| 1 | Proxima Centauri | 1,302 | 4,25 | 11,13 | M5,5 |
| 1 | Alpha Centauri A (Rigil Kentaurus) | 1,346 | 4,39 | 0,01 | G2 |
| 1 | Alpha Centauri B (Toliman) | 1,346 | 4,39 | 1,33 | K1 |
| 2 | Sao Barnard | 1,828 | 5,96 | 9,51 | M3,5 |
| 3 | Luhman 16 A và B | 1,994 | 6,50 | 16,2 | L7,5; T0,5 |
| 4 | WISE J0855-0714 | 2,28 | 7,43 | | Y |
| 5 | Wolf 359 | 2,409 | 7,86 | 13,51 | M6 |
| 6 | Lalande 21185 | 2,546 | 8,30 | 7,52 | M1,5 |
| 7 | Sirius A | 2,637 | 8,60 | $-1.46$ | A1 |
| 7 | Sirius B | 2,670 | 8,71 | 8,44 | DA |
| 8 | UV Ceti và BL Ceti | 2,675; 2,720 | 8,72; 8,87 | | M6, M5 |
| 9 | Ross 154 | 2,976 | 9,71 | 10,43 | M3,5 |
| 10 | Ross 248 | 3,160 | 10,31 | | M5 |
| 11 | Epsilon Eridani (Ran) | 3,220 | 10,50 | 3,73 | K2 |
| 12 | Lacaille 9352 | 3,288 | 10,72 | 7,34 | M2 |

Trong 17 thiên thể của bảng, chỉ bốn đủ sáng để nhìn bằng mắt thường. Đó là Alpha Centauri A và B, Sirius A và Epsilon Eridani. Phần lớn láng giềng của Mặt Trời là những sao lùn đỏ quá mờ, không có kính thiên văn thì không thấy được (Chương 6).

## Các ngôi sao sáng nhất

Bảng liệt kê 15 ngôi sao sáng nhất của bầu trời đêm, lấy từ Danh mục Sao sáng [@hoffleit1991], trong bộ dữ liệu `bright-stars`. Khoảng cách lấy từ thị sai của bản xử lí mới của Hipparcos [@vanleeuwen2007], trong bộ dữ liệu `nearby-stars`. Alpha Centauri lấy khoảng cách của bảng trên. Cột cuối cho độ bất định của khoảng cách.

| Ngôi sao | $V$ | Khoảng cách (pc) | Khoảng cách (năm ánh sáng) | Độ bất định |
| --- | --- | --- | --- | --- |
| Sirius | $-1.46$ | 2,64 | 8,6 | 0,4 % |
| Canopus | $-0.72$ | 95 | 310 | 5 % |
| Alpha Centauri, A và B | $-0.29$ | 1,35 | 4,4 | 0,2 % |
| Arcturus | $-0.04$ | 11,3 | 36,7 | 0,6 % |
| Vega | 0,03 | 7,68 | 25,0 | 0,3 % |
| Capella | 0,08 | 13,1 | 42,8 | 0,6 % |
| Rigel | 0,12 | 260 | 860 | 9 % |
| Procyon | 0,38 | 3,51 | 11,5 | 0,4 % |
| Achernar | 0,46 | 42,8 | 139 | 2 % |
| Betelgeuse | 0,50 | 150 | 500 | 13 % |
| Hadar | 0,61 | 120 | 390 | 6 % |
| Acrux | 0,76 | 99 | 320 | 5 % |
| Altair | 0,77 | 5,13 | 16,7 | 0,3 % |
| Aldebaran | 0,85 | 20,4 | 66,6 | 1,6 % |
| Antares | 0,96 | 170 | 550 | 17 % |

Betelgeuse và Antares là những sao siêu khổng lồ đỏ có độ sáng thay đổi, và đĩa lớn của chúng làm thị sai khó đo. Trong 15 ngôi sao, 7 ngôi nằm trong phạm vi $\qty{15}{pc}$. Phần lớn các ngôi còn lại là sao khổng lồ và sao siêu khổng lồ, xa đến hàng trăm parsec. Ta thấy được chúng vì chúng sáng hơn Mặt Trời hàng trăm hay hàng nghìn lần (Chương 8).
