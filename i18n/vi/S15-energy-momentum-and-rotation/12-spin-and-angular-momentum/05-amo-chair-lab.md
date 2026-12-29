---
title: "Thực hành: ghế xoay"
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/05-amo-chair-lab.md
source_hash: "62b40d0c"
translator: agent
reviewed_by: ""
---

Hãy ngồi trên một ghế xoay, mỗi tay cầm một chai nước, và nhờ một người giúp cho ghế quay chậm trong lúc bạn dang tay. Kéo hai chai vào sát ngực, và ghế quay nhanh hơn; đẩy chúng ra, và ghế lại chậm đi. Một điện thoại trên đùi bạn ghi vận tốc góc suốt thời gian đó. Vì vậy các số đọc kiểm tra @eq:amo-conservation trên chính cơ thể bạn.

## Điện thoại trên đùi

Ứng dụng miễn phí phyphox đọc các cảm biến của điện thoại [@staacks2018]. Thí nghiệm "Gyroscope (Rotation Rate)" của ứng dụng cho các số đọc của con quay hồi chuyển, tính bằng rad/s [@phyphox-gyroscope]. Trục $z$ của điện thoại hướng ra khỏi màn hình [@phyphox-sensors]. Vì vậy điện thoại nằm phẳng, màn hình hướng lên, đọc được $\omega_z$, tức vận tốc góc của ghế. Mọi phần của vật rắn đều quay với cùng một vận tốc góc (@sec:rot-angular-velocity). Vì vậy điện thoại không cần nằm trên trục quay, và đặt trên đầu gối là được. Tuy vậy, điện thoại phải nằm phẳng: khi nghiêng \qty{10}{°}, mọi số đọc đều thấp đi 1,5 phần trăm.

Ổ trục của ghế có ma sát, nên ghế luôn chậm dần một chút. Vì vậy hãy lấy mỗi số đọc ngay trước và ngay sau một lần khép tay, cách nhau chưa tới một giây. Trong \qty{0.8}{s} giữa hai số đọc như vậy, ma sát chỉ lấy đi khoảng 1 phần trăm của $L$.

## Hai cánh tay cũng chuyển động

Hai chai \qty{0.52}{kg} thêm $B = 2 m r^2$ vào $I$. Lượng này bằng \qty{0.51}{kg m^2} ở \qty{0.70}{m} và \qty{0.042}{kg m^2} ở \qty{0.20}{m}, nên hai chai làm $I$ thay đổi \qty{0.47}{kg m^2}. Tuy vậy, mỗi cánh tay có khối lượng khoảng \qty{3.5}{kg}, gần gấp bảy lần khối lượng một chai. Hãy coi mỗi cánh tay là một thanh đi từ vai, cách trục \qty{0.18}{m}, tới bàn tay. Khi đó hai cánh tay làm $I$ thay đổi khoảng \qty{1.2}{kg m^2}, hơn gấp đôi phần thay đổi do hai chai.

Vì vậy riêng hai chai trong một lần đo không cho được $I$. Gọi $k_\text{b}$ là tỉ số $\omega_\text{in}/\omega_\text{out}$ khi có chai. Cách làm bỏ qua hai cánh tay giải $I + B_\text{out} = k_\text{b}(I + B_\text{in})$ để tìm $I$. Trong một mô hình có $I$ bằng \qty{3.0}{kg m^2}, $k_\text{b}$ bằng 1,55, và cách này chỉ cho \qty{0.81}{kg m^2}.

Một cách làm đúng thêm các lần đo không có chai, với cùng động tác tay. Gọi $I$ là mômen quán tính của người và ghế khi khép tay, và $\Delta I$ là phần thêm vào khi dang tay. Khi không có chai, @eq:amo-conservation cho tỉ số $k_0 = (I + \Delta I)/I$, nên $I + \Delta I = k_0 I$. Khi có chai, $k_0 I + B_\text{out} = k_\text{b}(I + B_\text{in})$, và giải ra $I$ ta được
$$ I = \frac{B_\text{out} - k_\text{b} B_\text{in}}{k_\text{b} - k_0} . $$ {#eq:amo-chair-i}

Mẫu số của phân số này, $k_\text{b} - k_0$, nhỏ: khoảng 0,15 trong mô hình. Mỗi số đọc có sai số khoảng \qty{0.05}{rad/s}, nên mỗi tỉ số có sai số khoảng 0,06. Trung bình của ba lần đo có sai số khoảng 0,04, và hiệu của hai trung bình như vậy có sai số khoảng 0,05. Vì vậy ba lần đo mỗi loại cho $I$ với sai số khoảng 1/3 giá trị. Mười lần đo mỗi loại cho sai số khoảng 1/5 giá trị.

## Bài thực hành

::: lab lab:amo-chair (Ghế xoay) {kind=home kit=phone}
*Mục tiêu.* Đo vận tốc góc của ghế xoay ngay trước và ngay sau khi bạn khép tay, khi có chai và khi không có chai. Tìm $I$ của người và ghế từ @eq:amo-chair-i.

*Dụng cụ.* Một ghế xoay quay tự do, và hai chai nước \qty{0.5}{L} đóng nắp kín, mỗi chai khoảng \qty{0.52}{kg}. Một điện thoại có cài phyphox, một thước dây, một người giúp, và một khoảng sàn trống ít nhất \qty{2}{m} quanh ghế.

*Lắp đặt.* Ngồi thẳng trên ghế, và đặt điện thoại nằm phẳng trên đầu gối, màn hình hướng lên, như ở @fig:amo-chair. Lót một miếng vải hoặc tấm lót chống trượt dưới điện thoại, hoặc gài nó dưới một dải băng quanh chân. Như vậy điện thoại không trượt được mà vẫn nằm phẳng. Giữ yên hai chân trong mỗi lần đo, vì chân cũng làm thay đổi $I$. Đo $r$ từ trụ ghế tới giữa một chai, khi dang tay và khi hai chai ở trước ngực.

::: figure fig:amo-chair {fig=s15-12-chair width=0.9 interactive=amo-chair}
Một người ngồi trên ghế xoay, mỗi tay cầm một chai (không theo tỉ lệ). (a) Dang tay: mỗi chai cách trục quay \qty{0.70}{m}. (b) Khép tay: mỗi chai cách trục quay \qty{0.20}{m}. Hãy nhìn điện thoại: nó nằm phẳng trên một đầu gối, cách xa trục quay, với trục $z$ hướng lên.
:::

*Các bước.*

1. Ghi lại dự đoán của bạn. Khi khép tay, ghế quay nhanh gấp bao nhiêu lần, khi có chai và khi không có chai?
2. Trong phyphox, mở "Gyroscope (Rotation Rate)". Dùng tay xoay chậm ghế ngược chiều kim đồng hồ, nhìn từ trên xuống, và kiểm tra rằng $\omega_z$ dương.
3. Bắt đầu ghi, hoặc để người giúp bắt đầu ghi. Sau đó cầm hai chai và giữ chúng với hai tay dang ra. Người giúp quay ghế tới khoảng một vòng trong \qty{4}{s} rồi buông tay, và bạn nhấc hai chân lên.
4. Sau \qty{3}{s} quay, kéo hai chai vào sát ngực trong khoảng nửa giây, và giữ chúng ở đó \qty{4}{s}. Sau đó đẩy chúng ra lại và giữ \qty{4}{s}. Người giúp dừng ghế, và chỉ dừng ghi sau khi ghế đứng yên.
5. Làm các bước 3 và 4 ba lần. Sau đó làm ba lần không có chai, với cùng động tác tay và hai bàn tay nắm lại.
6. Trên mỗi đồ thị, đọc $\omega_\text{out}$ ngay trước bước nhảy và $\omega_\text{in}$ ngay sau nó, rồi tìm tỉ số $\omega_\text{in}/\omega_\text{out}$.
7. Tìm tỉ số trung bình $k_\text{b}$ khi có chai và tỉ số trung bình $k_0$ khi không có chai. Thay chúng vào @eq:amo-chair-i.

::: safety
Một người thứ hai đứng cạnh ghế để giữ vững và dừng ghế. Giữ một khoảng sàn trống ít nhất \qty{2}{m} quanh ghế, và quay chậm, không bao giờ nhanh hơn một vòng trong \qty{2}{s}. Cầm chắc hai chai, với nắp đóng kín. Chỉ nhấc chân lên khi ghế quay chậm, và dừng ngay nếu bạn thấy chóng mặt. Không ai đứng dậy khi ghế đang quay.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Người và ghế trong mô hình có $I = \qty{3.0}{kg m^2}$ khi khép tay, và hai cánh tay thêm \qty{1.2}{kg m^2} khi dang ra. Ghế trong mô hình bắt đầu ở 1,4 đến \qty{1.6}{rad/s}. Một mômen lực ma sát \qty{0.10}{N m} lấy đi \qty{0.10}{kg m^2/s} của $L$ mỗi giây. Mỗi lần khép tay mất \qty{0.6}{s}. Các số đọc được lấy \qty{0.1}{s} trước và \qty{0.1}{s} sau đó, với độ phân tán ngẫu nhiên khoảng \qty{0.04}{rad/s}. Số đọc của chính bạn sẽ khác.

| Lần đo | Chai | $\omega_\text{out}$ (rad/s) | $\omega_\text{in}$ (rad/s) | $\omega_\text{in}/\omega_\text{out}$ |
| --- | --- | --- | --- | --- |
| 1 | có | 1,56 | 2,26 | 1,45 |
| 2 | có | 1,53 | 2,26 | 1,48 |
| 3 | có | 1,38 | 2,17 | 1,57 |
| 4 | không | 1,32 | 1,83 | 1,39 |
| 5 | không | 1,39 | 1,91 | 1,37 |
| 6 | không | 1,40 | 2,03 | 1,45 |

: Các số đọc mô phỏng ngay trước và ngay sau khi khép tay, ba lần đo có chai và ba lần đo không có chai. {#tbl:amo-lab-readings}

@fig:amo-lab-plot cho toàn bộ đồ thị của lần đo 1. Các tỉ số trung bình là $k_\text{b} = 1{,}50$ và $k_0 = 1{,}40$. Khi đó @eq:amo-chair-i cho $I = (\qty{0.51}{kg m^2} - 1{,}50 \times \qty{0.042}{kg m^2})/0{,}10 = \qty{4.5}{kg m^2}$. Cách làm bỏ qua hai cánh tay sẽ cho $(\qty{0.51}{kg m^2} - 1{,}50 \times \qty{0.042}{kg m^2})/0{,}50 = \qty{0.89}{kg m^2}$.

::: figure fig:amo-lab-plot {fig=s15-12-lab-plot width=0.9}
Đồ thị mô phỏng của lần đo 1 ở @tbl:amo-lab-readings, cứ \qty{0.1}{s} một số đọc. Hãy nhìn bước nhảy lên khi hai chai được kéo vào, chỗ tụt xuống khi chúng được đẩy ra, và sự giảm chậm ở giữa. Hai chấm lớn hơn là các số đọc trong bảng.
:::

## Bài thực hành cho thấy điều gì

Mỗi lần hai chai được kéo vào, ghế quay nhanh hơn, và mỗi lần chúng được đẩy ra, ghế quay chậm hơn. Phần lớn bước nhảy đến từ hai cánh tay: khi không có chai, tỉ số đã là 1,40, và hai chai chỉ thêm 0,10 vào đó.

Hiệu 0,10 có sai số khoảng 0,05, nên nó có thể nằm ở bất kì đâu từ 0,05 đến 0,15. Tử số của phân số là \qty{0.447}{kg m^2}, nên $I$ có thể nằm ở bất kì đâu từ $0{,}447/0{,}15$ đến $0{,}447/0{,}05$, tức từ khoảng 3 đến \qty{9}{kg m^2}. Khoảng này không cân đối quanh 4,5. Khi mẫu số của một phân số tiến gần tới không, phân số tăng rất nhanh, nên đầu trên của khoảng kéo dài. Giá trị \qty{3.0}{kg m^2} của mô hình nằm ngay ở đầu dưới của khoảng này. Cách làm bỏ qua hai cánh tay cho \qty{0.89}{kg m^2}, thấp hơn khoảng này rất nhiều.

Hai cánh tay không dang hết hoặc không khép hết làm tỉ số giảm. Thân người ngả ra xa trục trong lúc khép tay cũng vậy, và hai chân chạm sàn cũng vậy. Nếu một lỗi chỉ làm giảm $k_\text{b}$, giá trị của $I$ sẽ quá lớn. Nếu lỗi làm giảm cả hai tỉ số một lượng như nhau, nó triệt tiêu trong hiệu. Điện thoại không nằm phẳng đọc thấp theo cùng một tỉ lệ trước và sau khi khép tay, nên tỉ số không thay đổi.

Năng lượng cũng tăng. Trong mô hình, ở \qty{1.50}{rad/s}, $I$ giảm từ 4,71 xuống \qty{3.04}{kg m^2}, và $L = \qty{7.06}{kg m^2/s}$. Theo @eq:amo-krot, $K_\text{rot}$ tăng từ \qty{5.3}{J} lên \qty{8.2}{J}, và hai cánh tay thực hiện công \qty{2.9}{J}, như ở @sec:amo-spin-energy.

::: check chk:amo-chair-lab
1. Vì sao điện thoại có thể nằm trên đầu gối của bạn, cách xa trục quay của ghế?
2. Một lần đo đọc được \qty{1.48}{rad/s} ngay trước khi khép tay và \qty{2.20}{rad/s} ngay sau đó. Tìm tỉ số của hai tốc độ quay, và phần $I$ còn lại sau khi khép tay.
3. Hai chai \qty{0.52}{kg} được kéo vào từ \qty{0.70}{m} tới \qty{0.20}{m}. Mômen quán tính của chúng giảm bao nhiêu?
4. Vì sao bạn lấy hai số đọc cách nhau chưa tới một giây?
5. Ghế quay với \qty{1.5}{rad/s} trước khi khép tay và \qty{2.3}{rad/s} sau đó, và $L$ không đổi. $K_\text{rot}$ tăng gấp bao nhiêu lần?
:::
