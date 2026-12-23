---
title: Quãng đường phanh
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/02-kpe-braking.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Tập S14 đã dùng bảng của Bộ luật Giao thông Đường bộ Anh (@sec:acc-stopping). Ở tốc độ gấp đôi, ô tô cần quãng đường phanh khoảng gấp bốn. Các phương trình chuyển động đã cho lí do: quãng đường phanh là $v^2/(2a)$. Năng lượng cho cùng quy tắc đó chỉ trong một dòng. Năng lượng còn cho biết phanh phải làm gì: lấy đi toàn bộ động năng của ô tô.

## Công làm ô tô dừng lại

Người lái phanh gấp trên đường nằm ngang. Mặt đường đẩy ngược lại lốp xe, và lực hãm phanh này làm ô tô chậm lại. Ở tốc độ trong phố, lực cản của không khí nhỏ, nên coi lực hãm phanh là hợp lực tác dụng lên ô tô. Độ lớn $F$ của lực này không đổi. Lực hướng ngược chiều chuyển động, nên trên quãng đường phanh $d$, công của lực là $-F d$. Ô tô bắt đầu với tốc độ $v$ rồi dừng lại, nên động năng giảm từ $\frac{1}{2} m v^2$ xuống không. Định lí động năng, @eq:kpe-work-energy, cho
$$ -F d = 0 - \frac{1}{2} m v^2 , \qquad \text{nên} \qquad d = \frac{m v^2}{2 F} . $$ {#eq:kpe-braking}

Với $a = F/m$, đây là quãng đường phanh $v^2/(2a)$ ở Tập S14. Ở đây ô tô chuyển động như một khối, và năng lượng của các bánh xe đang quay bị bỏ qua. Dạng mới cho thấy quãng đường phụ thuộc vào những gì. Với cùng lực hãm phanh, quãng đường phanh tăng theo bình phương tốc độ. Cùng lực hãm phanh đòi hỏi cùng mặt đường, cùng lốp xe và cùng phanh. Xe cũng không được trượt bánh ở lần này mà không trượt ở lần kia. Ô tô nặng hơn với cùng lực hãm phanh cũng cần quãng đường dài hơn, tỉ lệ thuận với khối lượng.

## Tốc độ gấp đôi, quãng đường gấp bốn

@eq:kpe-braking dự đoán từng quãng đường phanh của Bộ luật từ một hàng của bảng.

::: example ex:kpe-hc-double (Từ 30 mph lên 60 mph)
Bộ luật cho quãng đường phanh \qty{14}{m} ở 30 mph (\qty{48}{km/h}) [@dft-highway-code]. Dùng @eq:kpe-braking để dự đoán quãng đường phanh ở 60 mph (\qty{96}{km/h}). So sánh dự đoán với \qty{55}{m} của Bộ luật.

Dữ kiện: quãng đường phanh ở \qty{48}{km/h} là \qty{14}{m}; tốc độ thứ hai là \qty{96}{km/h}; cùng ô tô trên cùng mặt đường.

Ước lượng: Tập S14 đã đọc từ bảng được quãng đường khoảng gấp bốn.

*Tỉ số.* Với cùng ô tô và cùng lực hãm phanh, theo @eq:kpe-braking, $d$ tăng theo $v^2$. Tốc độ tăng $96/48 = 2$ lần, nên quãng đường phanh tăng $2^2 = 4$ lần.

*Quãng đường.* Ở \qty{96}{km/h}, quãng đường phanh là
$$ d = 4 \times \qty{14}{m} = \qty{56}{m} . $$

Đơn vị: tỉ số của hai tốc độ không có đơn vị, nên kết quả tính bằng mét.

Kiểm tra: Bộ luật cho \qty{55}{m}, ít hơn \qty{1}{m}. Bảng làm tròn tới mét, nên \qty{14}{m} có thể là bất kì giá trị nào từ \qty{13.5}{m} tới \qty{14.5}{m}. Bốn lần các giá trị đó nằm trong khoảng từ \qty{54}{m} tới \qty{58}{m}.
:::

@fig:kpe-braking vẽ cả sáu quãng đường phanh của Bộ luật, cùng đường cong tăng theo $v^2$ đi qua điểm ở \qty{48}{km/h}. Mọi điểm đều nằm cách đường cong không quá \qty{1.3}{m}, hơi thấp hơn đường cong. Trong hình động, thanh trượt đặt tốc độ của ô tô, và quãng đường phanh cùng động năng thay đổi theo.

::: figure fig:kpe-braking {fig=s15-03-braking width=1 interactive=kpe-braking}
Quãng đường phanh của Bộ luật Giao thông Đường bộ Anh ở sáu tốc độ (các chấm) [@dft-highway-code]. Đường cong tăng theo bình phương tốc độ và đi qua điểm ở \qty{48}{km/h}. Hãy nhìn xem khoảng cách giữa hai điểm liền nhau tăng thế nào từ tốc độ này sang tốc độ kế tiếp.
:::

## Lực hãm phanh

Động năng và quãng đường phanh cùng nhau cho lực hãm phanh, đại lượng mà không bảng nào ghi.

::: example ex:kpe-brake-force (Lực hãm phanh tác dụng lên ô tô)
Ô tô \qty{1200}{kg} của @ex:kpe-car phanh từ \qty{48}{km/h} và dừng trong \qty{14}{m} của Bộ luật, @fig:kpe-ex-brake. Tìm lực hãm phanh tác dụng lên ô tô. Coi mặt đường nằm ngang, lực hãm phanh không đổi và không có lực cản của không khí. Bỏ qua chuyển động quay của bánh xe.

Dữ kiện: $m = \qty{1200}{kg}$; $v = \qty{48}{km/h}$; $d = \qty{14}{m}$.

Ước lượng: $v \approx \qty{13}{m/s}$, nên $K \approx \frac{1}{2} \times \qty{1200}{kg} \times \qty{170}{m^2/s^2} \approx \qty{100}{kJ}$, và $F \approx \qty{100}{kJ} / \qty{14}{m} \approx \qty{7}{kN}$.

*Động năng.* Tốc độ là $v = \qty{48000}{m} / \qty{3600}{s} = \qty{13.333}{m/s}$, nên
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.333}{m/s})^2 = \qty{106.7}{kJ} . $$

*Lực.* Lực hãm phanh lấy đi toàn bộ động năng này trên \qty{14}{m}, nên theo @eq:kpe-braking
$$ F = \frac{\frac{1}{2} m v^2}{d} = \frac{\qty{106.7}{kJ}}{\qty{14}{m}} = \qty{7.62}{kN} \approx \qty{7.6}{kN} . $$

Đơn vị: jun trên mét là niutơn, nên kilôjun trên mét là kilôniutơn.

Kiểm tra: gia tốc hãm là $F/m = \qty{7.62}{kN} / \qty{1200}{kg} = \qty{6.35}{m/s^2}$, gần với \qty{6.52}{m/s^2} mà Tập S14 đã khớp với cả bảng. Lực này khoảng hai phần ba trọng lượng của ô tô, \qty{11.8}{kN}.
:::

::: figure fig:kpe-ex-brake {fig=s15-03-ex-brake width=1}
Ô tô của @ex:kpe-brake-force. (a) Ô tô phanh từ \qty{48}{km/h} tới khi dừng trên quãng đường \qty{14}{m}: mũi tên đặc là lực hãm phanh của mặt đường tác dụng lên ô tô. (b) Biểu đồ cột năng lượng: động năng trước, tổng công âm, và sau đó không còn động năng.
:::

Động năng đã đi đâu? Đĩa phanh và lốp xe nóng lên. Chương 4 theo dấu năng lượng vào đó và đặt tên cho kho năng lượng ấy.

::: check chk:kpe-braking
1. Ô tô tăng tốc từ \qty{40}{km/h} lên \qty{60}{km/h}. Trên cùng mặt đường, quãng đường phanh tăng bao nhiêu lần?
2. Ô tô \qty{1000}{kg} chạy với tốc độ \qty{20}{m/s} dừng lại trong \qty{40}{m}. Tìm động năng của ô tô và lực hãm phanh tác dụng lên ô tô.
3. Hai ô tô cùng tốc độ chịu cùng lực hãm phanh. Một ô tô có khối lượng gấp đôi ô tô kia. So sánh quãng đường phanh của hai ô tô.
4. Bộ luật cho \qty{24}{m} ở 40 mph. Dự đoán quãng đường phanh ở 20 mph, và so sánh với \qty{6}{m} của bảng.
5. Người đi xe đạp cùng chiếc xe, tổng cộng \qty{80}{kg}, phanh từ \qty{8.0}{m/s} với lực hãm phanh \qty{400}{N}. Tìm quãng đường phanh.
:::
