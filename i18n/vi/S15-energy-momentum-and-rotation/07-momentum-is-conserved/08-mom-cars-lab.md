---
title: "Thực hành: va chạm của ô tô đồ chơi"
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/08-mom-cars-lab.md
source_hash: "47188afc"
translator: agent
reviewed_by: ""
---

Hai ô tô đồ chơi trên mặt bàn cho phép kiểm tra động lượng thô hơn so với các xe lăn của chương này. Trong bài thực hành này, bạn quay video hai xe trong một lần nảy lại và một lần va chạm mềm. Rồi bạn đánh dấu chúng trong Tracker (@sec:vel-tracker-lab). Hệ gồm hai xe, chiều dương hướng sang phải. Theo phương dọc mặt bàn, chỉ có ma sát lăn tác dụng lên hai xe. Vì vậy động lượng tổng của chúng sẽ được bảo toàn khi ma sát còn nhỏ (@eq:mom-conservation).

## Bài thực hành

::: lab lab:mom-cars (Va chạm của ô tô đồ chơi) {kind=home kit=phone}
*Mục tiêu.* So sánh động lượng tổng và động năng của hai ô tô đồ chơi trước và sau hai lần va chạm.

*Dụng cụ.* Hai ô tô đồ chơi nặng từ 100 đến \qty{200}{g}, một miếng dán Velcro và hai quyển sách làm vật chặn. Cân nhà bếp đọc được tới \qty{1}{g}, và thước mét. Điện thoại quay được 240 khung hình mỗi giây, và Tracker của dự án Open Source Physics. Cho bước 9: một quả bóng quần vợt, một quả bóng nảy bằng cao su và ứng dụng phyphox.

*Lắp đặt.* Lắp đặt như ở @fig:mom-cars-setup. Dựng một quyển sách ở mỗi đầu của đoạn bàn nhẵn dài khoảng \qty{1}{m}. Đặt thước mét cạnh đường đi, ở phía điện thoại. Dán mặt có móc của miếng dán Velcro lên đầu xe 1, và mặt có vòng lên đuôi xe 2. Vẽ một chấm trên thân bên của mỗi xe. Đặt điện thoại cách đường đi \qty{1}{m}, ngang tầm hai xe và nhìn thẳng góc vào đường đi.

::: figure fig:mom-cars-setup {fig=s15-07-lab-setup width=1}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Điện thoại nhìn thấy gì. Hai ô tô đồ chơi đứng giữa hai vật chặn, có thước mét dọc theo đường đi và một chấm trên thân bên mỗi xe. Xe 1 chuyển động về phía xe 2 đang đứng yên. (b) Cách lắp đặt nhìn từ trên xuống. Điện thoại nhìn thẳng góc vào đường đi, từ khoảng cách khoảng \qty{1}{m}.
:::

*Các bước.*

1. Ghi lại dự đoán của bạn. Những đại lượng nào sẽ giữ nguyên trong mỗi lần va chạm?
2. Cân từng xe cùng với miếng dán Velcro, tính bằng kilôgam.
3. Xoay ngược xe 2 lại, để móc của xe 1 chạm vào nhựa trơn. Đặt xe 2 đứng yên gần giữa bàn.
4. Quay video khi bạn đẩy nhẹ xe 1 về phía xe 2. Buông tay sớm, trước lúc va chạm khá lâu.
5. Xoay xe 2 trở lại để hai miếng dán Velcro chạm nhau, rồi quay video lần nữa.
6. Trong Tracker, đặt tốc độ khung hình thật là 240 khung hình mỗi giây. Hiệu chuẩn bằng thước mét.
7. Tìm khung hình cuối cùng trước khi hai xe chạm nhau. Đánh dấu cả hai chấm ở 12 và 2 khung hình trước nó, và ở 4 và 14 khung hình sau nó.
8. Tìm từng vận tốc cùng dấu của nó, rồi tìm động lượng tổng và động năng.
9. Thả mỗi quả bóng năm lần từ độ cao \qty{1.00}{m} xuống sàn cứng. Tìm $e$ từ các khoảng thời gian giữa các tiếng cộp, bằng thí nghiệm "Inelastic Collision" của phyphox [@staacks2018; @phyphox-inelastic-collision].

::: safety
Cho xe chạy trên sàn, hoặc trên bàn có vật chặn ở mỗi đầu. Đẩy xe nhẹ nhàng, và không bao giờ ném xe. Thả bóng ở chỗ không có gì có thể vỡ.
:::
:::

Hai xe chạm nhau trong khoảng hai khung hình, và các dấu ở bước 7 nằm xa lúc chạm. Nhiều điện thoại phát lại video quay chậm với 30 khung hình mỗi giây, vì thế bước 6 đặt tốc độ thật.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Máy tính lấy hai xe \qty{0.182}{kg} và \qty{0.104}{kg}, xe 2 đứng yên. Xe 1 va chạm với tốc độ \qty{0.95}{m/s} ở lần nảy lại và \qty{0.75}{m/s} ở lần va chạm mềm. Ma sát làm hai xe chậm dần với gia tốc có độ lớn 0,20 và \qty{0.25}{m/s^2}. Máy tính thêm độ phân tán khoảng \qty{0.4}{mm} vào mỗi dấu, rồi làm tròn các dấu tới \qty{1}{mm}. Số đọc của chính bạn sẽ khác.

| Lần chạy | Xe | Khung hình 108 | Khung hình 118 | Khung hình 124 | Khung hình 134 |
| --- | --- | --- | --- | --- | --- |
| nảy lại | 1 | 250 | 290 | 306 | 322 |
| nảy lại | 2 | 430 | 430 | 444 | 485 |
| va chạm mềm | 1 | 261 | 292 | 307 | 327 |
| va chạm mềm | 2 | 430 | 430 | 436 | 456 |

: Vị trí mô phỏng của các chấm, tính bằng milimét. Khung hình 120 là khung hình cuối cùng trước khi hai xe chạm nhau. {#tbl:mom-cars-marks}

Mười khung hình kéo dài $10/240$ giây, tức \qty{0.04167}{s}. Mỗi dấu có độ bất định khoảng \qty{1}{mm}, nên hiệu của hai dấu có độ bất định khoảng $\sqrt2 \times \qty{1}{mm} = \qty{1.4}{mm}$, như ở @sec:cen-track-lab. Khi đó mỗi tốc độ có độ bất định $\qty{1.4}{mm} / \qty{0.04167}{s} = \qty{0.034}{m/s}$. Cân chỉ thêm vào chưa tới 1 phần trăm.

::: example ex:mom-cars-sticky (Lần va chạm mềm)
Tìm động lượng tổng và động năng trước và sau lần va chạm mềm, cùng độ bất định của chúng.

Dữ kiện: $m_1 = \qty{0.182}{kg}$, $m_2 = \qty{0.104}{kg}$; các dấu của lần va chạm mềm trong @tbl:mom-cars-marks; mỗi tốc độ $\pm\qty{0.034}{m/s}$.

Ước lượng: trước lúc chạm, $p \approx \qty{0.18}{kg} \times \qty{0.75}{m/s} \approx \qty{0.14}{kg m/s}$.

*Các vận tốc.* Trước lúc chạm, xe 1 đi được $\qty{292}{mm} - \qty{261}{mm} = \qty{31}{mm}$ trong \qty{0.04167}{s}, nên $v_1 = \qty{0.744}{m/s}$, còn xe 2 đứng yên. Sau lúc chạm, cả hai chấm đi được \qty{20}{mm}, nên hai xe dính nhau chuyển động với $v' = \qty{0.480}{m/s}$.

*Động lượng.* Trước va chạm, $p = \qty{0.182}{kg} \times \qty{0.744}{m/s} = \qty{0.135}{kg m/s}$, với độ bất định $\qty{0.182}{kg} \times \qty{0.034}{m/s} = \qty{0.006}{kg m/s}$. Sau va chạm, $p' = \qty{0.286}{kg} \times \qty{0.480}{m/s} = \qty{0.137}{kg m/s}$, với độ bất định $\qty{0.286}{kg} \times \qty{0.034}{m/s} = \qty{0.010}{kg m/s}$.

*Năng lượng.* Trước va chạm, $K = \frac12 \times \qty{0.182}{kg} \times (\qty{0.744}{m/s})^2 = \qty{50.4}{mJ}$, và sau va chạm, $K' = \frac12 \times \qty{0.286}{kg} \times (\qty{0.480}{m/s})^2 = \qty{32.9}{mJ}$. Độ thay đổi nhỏ $\delta v$ làm $K$ thay đổi khoảng $m v\,\delta v$. Điều này cho $\qty{0.182}{kg} \times \qty{0.744}{m/s} \times \qty{0.034}{m/s} = \qty{4.6}{mJ}$ trước va chạm và $\qty{0.286}{kg} \times \qty{0.480}{m/s} \times \qty{0.034}{m/s} = \qty{4.7}{mJ}$ sau va chạm.

Đơn vị: kilôgam nhân mét trên giây cho \unit{kg m/s}, và kilôgam nhân $\mathrm{m^2/s^2}$ cho jun.

Kiểm tra: hai khoảng giá trị của động lượng, từ 0,129 đến \qty{0.141}{kg m/s} và từ 0,127 đến \qty{0.147}{kg m/s}, chồng lên nhau. Hai khoảng giá trị của năng lượng, từ 45,8 đến \qty{55.0}{mJ} và từ 28,2 đến \qty{37.6}{mJ}, thì không. Hai xe giữ lại $32{,}9 / 50{,}4 = 0{,}65$ của $K$, và @sec:mom-sticky cho $m_1 / (m_1 + m_2) = 0{,}64$.
:::

@tbl:mom-cars-results cho cả hai lần chạy. Khi cả hai xe chuyển động, độ bất định của hai động lượng cộng lại, như với hai số đọc ở Tập S14 (@sec:msr-how-sure).

| Lần chạy | | $v_1$ (m/s) | $v_2$ (m/s) | $p$ (kg m/s) | $K$ (mJ) |
| --- | --- | --- | --- | --- | --- |
| nảy lại | trước va chạm | 0,960 | 0 | $0{,}175 \pm 0{,}006$ | $84 \pm 6$ |
| nảy lại | sau va chạm | 0,384 | 0,984 | $0{,}172 \pm 0{,}010$ | $64 \pm 6$ |
| va chạm mềm | trước va chạm | 0,744 | 0 | $0{,}135 \pm 0{,}006$ | $50 \pm 5$ |
| va chạm mềm | sau va chạm | 0,480 | 0,480 | $0{,}137 \pm 0{,}010$ | $33 \pm 5$ |

: Vận tốc của hai xe, động lượng tổng và động năng của chúng, tính từ @tbl:mom-cars-marks. {#tbl:mom-cars-results}

@fig:mom-cars-plot cho thấy động lượng tổng và động năng của mỗi lần chạy, cùng với thanh sai số.

::: figure fig:mom-cars-plot {fig=s15-07-lab-plot width=1}
Hai xe trước và sau mỗi lần va chạm, theo @tbl:mom-cars-results (số đọc mô phỏng). (a) Động lượng tổng, với thanh sai số. Trong mỗi lần chạy, thanh sai số trước và sau va chạm chồng lên nhau. (b) Động năng, với thanh sai số. Trong mỗi lần chạy, động năng sau va chạm nằm dưới động năng trước va chạm.
:::

Ở lần nảy lại, hai xe mất $\qty{84}{mJ} - \qty{64}{mJ} = \qty{20}{mJ}$, khoảng một phần tư $K$. Hai khoảng giá trị chỉ cách nhau \qty{8}{mJ}, nên hãy làm lại lần chạy này trước khi tin vào phần mất đó. Theo @eq:mom-restitution, $e = (\qty{0.984}{m/s} - \qty{0.384}{m/s}) / \qty{0.960}{m/s} = 0{,}625$. Ba tốc độ có độ bất định làm $e$ có độ bất định khoảng 0,1, nên $e = 0{,}6 \pm 0{,}1$. Máy tính đã lấy 0,60.

Trong mười khung hình, ma sát làm tốc độ thay đổi nhiều nhất $\qty{0.25}{m/s^2} \times \qty{0.04167}{s} = \qty{0.010}{m/s}$. Giá trị này nhỏ hơn một phần ba độ bất định, nên bài thực hành có thể bỏ qua ma sát.

Với quả bóng quần vợt, $e$ là tỉ số của hai khoảng thời gian đầu tiên giữa các tiếng cộp. Năm lần thả cho $e = 0{,}75$; 0,74; 0,75; 0,76 và 0,74 (số đọc mô phỏng, không có lực cản của không khí). Giá trị trung bình là $3{,}74 / 5 = 0{,}748$, và nửa khoảng biến thiên là 0,01, nên $e = 0{,}75 \pm 0{,}01$. Mỗi lần nảy, quả bóng giữ lại $0{,}75^2 = 0{,}56$ động năng của nó.

## Bài thực hành cho thấy điều gì

Ở cả hai lần chạy, động lượng tổng trước và sau va chạm khớp nhau trong phạm vi độ bất định. Trong vài phần trăm giây của các dấu, ma sát làm động lượng thay đổi ít hơn mức các số đọc cho thấy được. Vậy hai xe gần là một hệ kín, và động lượng của chúng được bảo toàn.

Động năng không giữ nguyên. Hai xe dính nhau mất khoảng một phần ba, như @sec:mom-sticky dự đoán, còn hai xe nảy lại mất một phần tư. Vậy không lần va chạm nào là va chạm đàn hồi (@sec:mom-elastic). Phần năng lượng mất đi làm cong nhựa và miếng dán Velcro, rồi cuối cùng thành âm thanh và nhiệt năng. Trên cùng mặt sàn đó, quả bóng cao su trong phần tự kiểm tra dưới đây cho $e$ cao hơn hai xe. Vậy $e$ thuộc về cặp vật gặp nhau (@sec:mom-restitution).

::: check chk:mom-cars-lab
1. Với 30 khung hình mỗi giây, xe 1 của lần nảy lại đi được bao xa giữa hai khung hình? Vì sao điều đó làm hỏng bước 7?
2. Ở lần nảy lại, động lượng tổng thay đổi từ \qty{0.175}{kg m/s} thành \qty{0.172}{kg m/s}. Động lượng có được bảo toàn không? Nêu lí do.
3. Bạn đánh dấu các chấm cách nhau 20 khung hình thay vì 10. Độ bất định của tốc độ thay đổi thế nào? Độ thay đổi do ma sát thay đổi thế nào?
4. Năm lần thả quả bóng cao su cho $e = 0{,}86$; 0,85; 0,83; 0,86 và 0,85. Viết $e$ cùng độ bất định của nó.
5. Tracker bị để ở 30 khung hình mỗi giây cho video lần nảy lại. Tracker cho tốc độ nào của xe 1? Phép kiểm tra động lượng có còn đạt không?
:::
