---
title: "Thí nghiệm: thị sai với một chiếc điện thoại"
source: content/A1-astronomy/06-distances-to-the-stars/06-dst-parallax-lab.md
source_hash: "7137ec0b"
translator: agent:m1ch12
reviewed_by: ""
---

Thí nghiệm này đo khoảng cách đến một tòa tháp ở xa bằng một chiếc điện thoại, một thước dây và vài mét mặt đất. Bạn chụp tòa tháp từ hai đầu của một đường đáy đã đo, và giữa hai bức ảnh tòa tháp dịch đi so với một ngọn đồi xa phía sau nó. Đây là thị sai của @sec:dst-parallax ở quy mô một công viên. Từ độ dịch tính bằng điểm ảnh và thang góc của máy ảnh, bạn tìm ra khoảng cách cùng độ bất định của nó, và một tấm bản đồ kiểm tra lại kết quả.

## Khoảng cách từ một độ dịch

Đứng ở một đầu A của một đường đáy dài $b$, rồi ở đầu kia B, @fig:dst-lab-setup. Các đường ngắm từ A và từ B gặp nhau tại tòa tháp dưới một góc nhỏ $\varpi$. Nếu tòa tháp ở xa so với $b$ và đường đáy vuông góc với đường ngắm, cung bán kính $d$ mà góc này chắn gần bằng $b$, nên
$$ d = \frac{b}{\varpi} , $$ {#eq:dst-lab-distance}
với $\varpi$ tính bằng radian. Thị sai của một ngôi sao là góc này khi $b = \qty{1}{au}$, @eq:dst-parallax. Ở $\varpi = \qty{1.2}{°}$, phép gần đúng góc nhỏ chỉ đặt tòa tháp xa thêm 0,004 phần trăm.

::: figure fig:dst-lab-setup {fig=a1-06-lab-setup width=0.9}
Cách bố trí. (a) Nhìn từ trên xuống, phía bắc ở trên: điện thoại trên chân máy ở hai đầu A và B của đường đáy $b$. Các đường ngắm gặp nhau tại tòa tháp dưới góc $\varpi$ rồi đi tiếp đến ngọn đồi xa, chạm nó ở hai chỗ. (b) Hai bức ảnh: từ A tòa tháp đứng bên phải một chỗ lõm của ngọn đồi $n_\mathrm{A}$ điểm ảnh, từ B chỉ $n_\mathrm{B}$. Không theo tỉ lệ.
:::

Tòa tháp không dịch so với các hướng cố định, mà so với ngọn đồi, và ngọn đồi cũng dịch, một góc $b/d_\mathrm{H}$ với một ngọn đồi ở khoảng cách $d_\mathrm{H}$. Độ dịch mà bạn đo là $\varpi - b/d_\mathrm{H}$. Gọi $d_0$ là khoảng cách mà độ dịch này cho theo @eq:dst-lab-distance, rồi cộng ngọn đồi trở lại:
$$ \frac{1}{d} = \frac{1}{d_0} + \frac{1}{d_\mathrm{H}} . $$ {#eq:dst-lab-hill}
Không hiệu chỉnh thì kết quả xa quá một phần $d_0/d_\mathrm{H}$ của $d$. Một ngọn đồi xa gấp 100 lần tòa tháp làm kết quả lệch 1 phần trăm, và một ngọn đồi xa gấp 10 lần làm lệch 10 phần trăm. Hãy hiệu chỉnh cho ngọn đồi khi phần này không nhỏ so với độ bất định của bạn.

::: example ex:dst-lab-tower (Một tòa tháp từ một đường đáy 5 m)
Từ hai đầu của một đường đáy $b = \qty{5.0}{m}$, một tòa tháp dịch $\qty{1.2}{°}$ so với một ngọn đồi ở xa phía sau nó. Độ dịch được đọc tới $\qty{0.05}{°}$ và đường đáy tới $\qty{0.02}{m}$. Tòa tháp cách bao xa? Điều gì thay đổi nếu ngọn đồi chỉ cách $\qty{3.0}{km}$?

Tính bằng radian, độ dịch là $\varpi = 1{,}2 \times \pi/180 = \qty{0.02094}{rad}$, nên theo @eq:dst-lab-distance
$$ d = \frac{b}{\varpi} = \frac{\qty{5.0}{m}}{\qty{0.02094}{rad}} = \qty{239}{m} . $$
Độ bất định tương đối của độ dịch và của đường đáy là $0{,}05/1{,}2 = 0{,}042$ và $0{,}02/5{,}0 = 0{,}004$. Cộng theo căn bậc hai của tổng bình phương, chúng cho $\sqrt{0{,}042^2 + 0{,}004^2} = 0{,}042$, tức 4,2 phần trăm, nên $d = \qty{239}{m} \pm \qty{10}{m}$.

Một ngọn đồi ở $d_\mathrm{H} = \qty{3.0}{km}$ dịch một góc $b/d_\mathrm{H} = \qty{0.00167}{rad} = \qty{0.095}{°}$, và tòa tháp dịch $\qty{1.2}{°} + \qty{0.095}{°} = \qty{1.295}{°}$ so với các hướng cố định. Theo @eq:dst-lab-hill
$$ \frac{1}{d} = \frac{1}{\qty{239}{m}} + \frac{1}{\qty{3000}{m}} , \qquad d = \qty{221}{m} . $$
Không hiệu chỉnh thì kết quả xa quá một phần $\qty{239}{m}/\qty{3000}{m} = 0{,}080$ của $d$, gấp đôi độ bất định của nó.
:::

## Từ điểm ảnh đến góc

Một chiếc điện thoại đo độ dịch bằng điểm ảnh. Chọn một điểm rõ nét của ngọn đồi, một chỗ lõm hoặc góc của một tòa nhà xa. Trong mỗi bức ảnh, đếm số điểm ảnh từ điểm đó đến mép tòa tháp: $n_\mathrm{A}$ trong ảnh chụp từ A và $n_\mathrm{B}$ trong ảnh chụp từ B, @fig:dst-lab-shift. Độ dịch là
$$ \Delta n = n_\mathrm{A} - n_\mathrm{B} . $$ {#eq:dst-lab-shift}
Một trình sửa ảnh hiển thị vị trí của con trỏ sẽ đọc được số điểm ảnh. Một cú xoay nhỏ của điện thoại giữa hai lần chụp làm ngọn đồi và tòa tháp cùng dịch, nên $\Delta n$ hầu như không đổi khi điện thoại không hướng đúng như nhau hai lần.

::: figure fig:dst-lab-shift {fig=a1-06-lab-shift width=0.9}
Ảnh mô phỏng, không phải ảnh thật: một dải của mỗi bức ảnh trong cặp đầu tiên của bản ghi mẫu, với số điểm ảnh tính từ mép trái. Điện thoại hướng khác nhau trong hai lần chụp, nên chỗ lõm của ngọn đồi nằm ở các điểm ảnh khác nhau, nhưng độ dịch của tòa tháp so với nó là $\Delta n = 155 - 108 = 47$ điểm ảnh.
:::

Nếu một điểm ảnh gần giữa bức ảnh chắn góc $\theta_\mathrm{px}$, thang góc của máy ảnh, thì độ dịch là $\theta_\mathrm{px}\Delta n$ và
$$ d_0 = \frac{b}{\theta_\mathrm{px}\,\Delta n} . $$ {#eq:dst-lab-pixels}
Nếu sai số của $b$, $\theta_\mathrm{px}$ và $\Delta n$ độc lập với nhau, độ bất định tương đối của chúng cộng theo căn bậc hai của tổng bình phương thành độ bất định tương đối của $d_0$.

## Thang góc của máy ảnh

Chụp một vật có chiều dài đã biết $\ell$ từ một khoảng cách đã biết $d_\mathrm{c}$, nhìn thẳng góc và ở giữa bức ảnh: hai vạch trên một bức tường, một cánh cửa, hoặc hai cột của một khung thành. Nếu vật trải trên $n_\mathrm{c}$ điểm ảnh thì
$$ \theta_\mathrm{px} = \frac{\ell}{d_\mathrm{c}\,n_\mathrm{c}} , $$ {#eq:dst-lab-scale}
@fig:dst-lab-scale. Dùng cùng một camera và cùng mức thu phóng như khi chụp tòa tháp. Nhiều điện thoại chuyển sang một ống kính khác khi bạn phóng to, và mỗi ống kính có thang góc riêng.

::: figure fig:dst-lab-scale {fig=a1-06-lab-scale width=0.9}
Thang góc từ một vật đã biết kích thước. (a) Nhìn từ trên xuống: hai vạch cách nhau $\ell = \qty{2.000}{m}$ trên một bức tường, cách điện thoại $d_\mathrm{c} = \qty{15.00}{m}$. (b) Một dải của bức ảnh mô phỏng, không phải ảnh thật: hai vạch ở các điểm ảnh 1801 và 2200, nên $n_\mathrm{c} = 399$. Không theo tỉ lệ.
:::

Nhà sản xuất điện thoại có thể cho trường nhìn $\theta_\mathrm{w}$ theo bề rộng $n_\mathrm{w}$ điểm ảnh. Thang góc trung bình $\theta_\mathrm{w}/n_\mathrm{w}$ không phải là thang góc gần giữa ảnh, nơi bạn đo. Máy ảnh đặt một hướng lệch góc $a$ khỏi trục của nó ở một khoảng cách từ giữa ảnh tăng theo $\tan a$, nên một điểm ảnh gần mép chắn một góc nhỏ hơn. Gần giữa ảnh
$$ \theta_\mathrm{px} = \frac{2\tan(\theta_\mathrm{w}/2)}{n_\mathrm{w}} , $$ {#eq:dst-lab-fov}
tính bằng radian, lớn hơn thang góc trung bình 13 phần trăm khi $\theta_\mathrm{w} = \qty{67}{°}$. Một số nhà sản xuất cho thay vào đó một tiêu cự "tương đương phim 35 mm", chẳng hạn $\qty{26}{mm}$. Khi đó một bức ảnh tỉ lệ 4:3 có $2\tan(\theta_\mathrm{w}/2) = \qty{34.6}{mm}/\qty{26}{mm}$, nên $\theta_\mathrm{w} = \qty{67}{°}$. Nhà sản xuất làm tròn các số này, nên trường nhìn kiểm tra phép hiệu chuẩn tới vài phần trăm nhưng không thay thế được nó.

## Thí nghiệm

::: lab lab:dst-phone-parallax (Thị sai với một chiếc điện thoại) {kind=home kit=phone}
*Mục tiêu.* Tìm khoảng cách đến một tòa tháp cách vài trăm mét từ độ dịch của nó so với một ngọn đồi xa giữa hai bức ảnh, cùng độ bất định của nó, và kiểm tra bằng một tấm bản đồ.

*Dụng cụ.* Một điện thoại có camera, một chân máy hoặc một cái kẹp giữ điện thoại cố định, một thước dây dài ít nhất $\qty{10}{m}$, phấn để đánh dấu mặt đất, một cuốn sổ và thêm một người. Một trình sửa ảnh hiển thị vị trí của con trỏ theo điểm ảnh, trên điện thoại hoặc trên máy tính. Một tấm bản đồ có tỉ lệ, hoặc một bản đồ trên mạng đo được khoảng cách.

*Chuẩn bị.* Chọn một tòa tháp, một cột ăng-ten hoặc một ống khói cao cách 200 m đến 1 km, có một ngọn đồi hoặc một tòa nhà xa phía sau, nếu được thì xa hơn ít nhất 10 lần. Tìm một chỗ bằng phẳng mà bạn có thể ở trong một giờ, như một công viên, một sân trường hay một quảng trường rộng. Đánh dấu bằng phấn hai đầu của một đường đáy dài 4 m đến 10 m, vuông góc với hướng đến tòa tháp. Dùng camera chính ở mức 1×, và tắt chế độ chân dung.

*Hiệu chuẩn.*

1. Đánh dấu hai điểm cách nhau $\qty{2}{m}$ trên một bức tường, hoặc lấy một cánh cửa hay một khung thành, và đo chiều dài $\ell$ chính xác tới 1 mm.
2. Đứng thẳng góc với nó, cách 10 m đến 20 m, và đo khoảng cách $d_\mathrm{c}$ từ điện thoại đến bức tường bằng thước dây.
3. Chụp ba bức ảnh với vật ở giữa, và đọc số điểm ảnh của hai đầu vật.

*Chụp tòa tháp.*

1. Đặt điện thoại trên chân máy ở A, với tòa tháp gần giữa bức ảnh, và chụp một ảnh. Chuyển chân máy sang B, hướng lại vào tòa tháp và chụp một ảnh. Đó là một cặp.
2. Chụp năm cặp, và đặt lại chân máy cho mỗi bức ảnh.
3. Đo đường đáy giữa hai vạch chính xác tới 1 cm. Kiểm tra bằng thước dây rằng nó vuông góc: một đường đáy lệch góc $\alpha$ có tác dụng như $b\cos\alpha$, ngắn hơn 1,5 phần trăm ở $\qty{10}{°}$.

*Xử lí số liệu.*

1. Tìm $\theta_\mathrm{px}$ từ @eq:dst-lab-scale, và độ bất định tương đối của nó từ độ bất định của $\ell$, $d_\mathrm{c}$ và $n_\mathrm{c}$. So sánh với @eq:dst-lab-fov.
2. Đọc $n_\mathrm{A}$ và $n_\mathrm{B}$ trong mỗi cặp và tìm $\Delta n$. Lấy giá trị trung bình của các cặp, và độ bất định của nó, bằng độ lệch chuẩn chia cho căn bậc hai của số cặp.
3. Tìm $d_0$ từ @eq:dst-lab-pixels với $\Delta n$ trung bình, và $d$ từ @eq:dst-lab-hill với khoảng cách đến ngọn đồi đọc trên bản đồ.
4. Thang góc và đường đáy là như nhau trong mọi cặp của một chiếc điện thoại, nên sai số của chúng là chung cho mọi cặp, không độc lập. Cộng độ bất định tương đối của chúng một lần vào độ bất định của $\Delta n$ trung bình, và đừng chia chúng cho căn bậc hai của số cặp.
5. Trên bản đồ, tìm khoảng cách từ điểm giữa đường đáy đến tòa tháp, cùng độ bất định của nó, rồi so sánh.

*Một bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải một phép đo. Một điện thoại mô hình chụp ảnh rộng 4000 điểm ảnh qua một lỗ kim với tiêu cự 3000 điểm ảnh, và nhà sản xuất cho trường nhìn $\qty{67}{°}$. Theo bản đồ, tòa tháp cách $\qty{352}{m}$, và chỗ lõm của ngọn đồi cách $\qty{3.0}{km}$. Mỗi bức ảnh có sai số ngẫu nhiên $\qty{1}{°}$ khi hướng máy và 1 điểm ảnh ở mỗi vị trí.

Phép hiệu chuẩn dùng hai vạch cách nhau $\qty{2.000}{m}$, tới 3 mm, ở $d_\mathrm{c} = \qty{15.00}{m}$, tới 5 cm. Chúng nằm ở các điểm ảnh 1801 và 2200, nên $n_\mathrm{c} = 399$, đọc tới $\sqrt{2}$ điểm ảnh. Theo @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{2.000}{m}}{\qty{15.00}{m} \times 399} = \qty{3.342e-4}{rad} = \qty{0.01915}{°} $$
mỗi điểm ảnh, với độ bất định tương đối $\sqrt{0{,}150^2 + 0{,}333^2 + 0{,}354^2} = 0{,}509$ phần trăm. Trường nhìn cho $2\tan\qty{33.5}{°}/4000 = \qty{3.309e-4}{rad}$ theo @eq:dst-lab-fov, nhỏ hơn 1,0 phần trăm. Thang góc trung bình, $\qty{67}{°}/4000 = \qty{0.01675}{°}$, nhỏ hơn 12,5 phần trăm, và sẽ đặt tòa tháp xa quá 14 phần trăm.

Năm cặp ảnh, trên một đường đáy $b = \qty{6.00}{m}$ đo tới 2 cm, với ngọn đồi ở bên trái tòa tháp:

| cặp | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $n_\mathrm{A}$ | 155 | 152 | 152 | 154 | 153 |
| $n_\mathrm{B}$ | 108 | 111 | 106 | 110 | 109 |
| $\Delta n$ | 47 | 41 | 46 | 44 | 44 |

Độ dịch trung bình là 44,4 điểm ảnh, với độ lệch chuẩn 2,30, nên độ bất định của nó là $2{,}30/\sqrt{5} = 1{,}03$ điểm ảnh, 2,32 phần trăm. Theo @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{6.00}{m}}{\qty{3.342e-4}{rad} \times 44.4} = \qty{404}{m} . $$
Đường đáy, thang góc và độ dịch trung bình góp 0,333, 0,509 và 2,32 phần trăm. Hai đại lượng đầu đi vào cả năm cặp, nên chỉ tính một lần, và tổng là $\sqrt{0{,}333^2 + 0{,}509^2 + 2{,}32^2} = 2{,}40$ phần trăm, $\qty{9.7}{m}$.

Bản đồ đặt ngọn đồi ở $\qty{3.0}{km}$, tới $\qty{0.2}{km}$. Theo @eq:dst-lab-hill
$$ \frac{1}{d} = \frac{1}{\qty{404}{m}} + \frac{1}{\qty{3000}{m}} , \qquad d = \qty{356}{m} . $$
Độ bất định của $1/d$ gồm độ bất định của $1/d_0$, bằng 2,40 phần trăm của nó, và độ bất định của $1/d_\mathrm{H}$, $\qty{0.2}{km}/(\qty{3.0}{km})^2$, cộng theo căn bậc hai của tổng bình phương. Vậy $d = \qty{356}{m} \pm \qty{8}{m}$. Bản đồ đặt tòa tháp cách điểm giữa đường đáy $\qty{352}{m}$, tới khoảng $\qty{5}{m}$, và hai kết quả phù hợp. Không hiệu chỉnh thì $d_0$ vượt quá $d$ 13 phần trăm, gấp sáu lần độ bất định của $d$.

Nếu chia thang góc và đường đáy cho $\sqrt{5}$, như thể sai số của chúng độc lập, độ bất định sẽ là 2,33 phần trăm thay vì 2,40. Với năm cặp, độ phân tán của độ dịch chiếm ưu thế. Với 100 cặp có cùng độ phân tán, độ dịch góp 0,52 phần trăm, và tổng là 0,80 phần trăm, không phải 0,52. Thang góc và đường đáy đặt ra một mức sàn 0,61 phần trăm mà thêm cặp cũng không hạ được. @fig:dst-lab-readers đặt kết quả bên cạnh chín bạn đọc khác.

::: figure fig:dst-lab-readers {fig=a1-06-lab-readers width=0.9}
Kết quả mô phỏng, không phải số đo: khoảng cách $d$ đến một tòa tháp mà mười bạn đọc tìm được, chia cho khoảng cách $d_\mathrm{map}$ trên bản đồ, với thanh độ bất định của nó. Mỗi bạn đọc có điện thoại, tòa tháp và ngọn đồi riêng. Các vòng tròn rỗng là cùng các số đọc đó khi không hiệu chỉnh cho ngọn đồi, @eq:dst-lab-hill. Trên đường nét đứt, kết quả bằng giá trị trên bản đồ.
:::

*Bản ghi của bạn.* Lập các bảng như vậy với ảnh của chính bạn. Cho thang góc từ phép hiệu chuẩn và từ trường nhìn, độ dịch của các cặp, khoảng cách cùng độ bất định của nó, và khoảng cách trên bản đồ.

*Những gì phương pháp không làm được.* Độ dịch giảm theo $1/d$. Ở $\qty{5}{km}$, một đường đáy $\qty{6}{m}$ làm tòa tháp dịch 3,6 điểm ảnh của điện thoại mẫu, và một sai số 1 điểm ảnh bằng 28 phần trăm của nó. Phương pháp cần khoảng cách đến ngọn đồi từ một tấm bản đồ, trừ khi ngọn đồi xa hơn tòa tháp 100 lần. Một ngôi sao cũng gặp khó khăn này, vì các ngôi sao xa làm nền cho nó cũng có thị sai nhỏ của riêng chúng. Ống kính làm cong bức ảnh gần mép, nên hãy giữ tòa tháp và ngọn đồi gần giữa ảnh. Không khí nóng trên mái nhà và mặt đường làm mép tòa tháp rung rinh một điểm ảnh hoặc hơn. Điện thoại cũng không với tới các ngôi sao. Một ngôi sao ở 1 pc dịch $\qty{1}{″}$ trên một đường đáy 1 au, @eq:dst-parallax, tức 0,015 điểm ảnh của điện thoại này. Việc đó cần một kính thiên văn, hoặc một vệ tinh như Gaia, @sec:dst-gaia.

::: safety
Đi trên lối đi công cộng và bãi trống, tránh xa đường xá và đất tư, và hỏi trước khi bố trí trong sân trường hay sân nhà người khác. Đừng đứng giữa dòng xe hay dưới lòng đường để chụp ảnh: hãy chọn một đường đáy mà cả hai đầu đều an toàn. Làm cùng một người khác, người này để ý xe cộ và xe đạp trong khi bạn nhìn màn hình. Đừng trèo lên tường hay mái nhà để nhìn rõ hơn, và giữ chân máy và thước dây khỏi lối của người đi bộ.
:::
:::
