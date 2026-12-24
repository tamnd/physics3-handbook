---
title: Không gian giãn nở
source: content/A1-astronomy/12-big-bang/02-bbg-expansion.md
source_hash: 158a01e4
translator: agent:m1ch08
reviewed_by: ""
---

Chương 11 cho thấy các thiên hà ở xa lùi ra xa ta, với tốc độ tỉ lệ với khoảng cách của chúng. Định luật ấy khiến ta trông như đang ngồi ở tâm của một vụ nổ lớn, nhưng không phải vậy. Có một hình ảnh giải thích được định luật mà không đặt thiên hà nào ở tâm: chính không gian lớn lên, và nó mang các thiên hà ra xa nhau.

## Hệ số tỉ lệ

Chọn hai thiên hà bất kì ở xa nhau, và gọi khoảng cách giữa chúng ngày nay là $d_0$. Nếu vũ trụ lớn lên như nhau ở khắp nơi, thì ở thời điểm $t$ khoảng cách đó là
$$ d(t) = a(t)\, d_0 . $$ {#eq:bbg-scale}
Con số $a(t)$ là **hệ số tỉ lệ**. Nó không có đơn vị, như nhau với mọi cặp thiên hà, và ngày nay $a = 1$. Khi $a$ bằng $1/2$, mọi khoảng cách giữa các thiên hà ở xa chỉ bằng một nửa ngày nay. Vậy một hàm của thời gian mô tả sự lớn lên của cả vũ trụ. @fig:bbg-scale-factor cho thấy $a(t)$ trong vài mô hình.

::: figure fig:bbg-scale-factor {fig=a1-12-scale-factor width=0.8}
Hệ số tỉ lệ $a$ theo thời gian trong bốn mô hình, mỗi mô hình được chỉnh để $a = 1$ ngày nay (các chấm). Với vật chất và năng lượng tối, vũ trụ 13,8 tỉ năm tuổi và tăng ngày càng nhanh [@planck2020]. Chỉ có vật chất thì tuổi là 9,7 tỉ năm, còn vũ trụ rỗng là 14,5 tỉ năm. Một vũ trụ đóng với $\Omega_\mathrm{m} = 2$ có tuổi 8,3 tỉ năm và co lại sau 46 tỉ năm.
:::

Các thiên hà không giãn ra theo $a$. Một thiên hà được giữ lại bởi lực hấp dẫn của chính nó, như hệ Mặt Trời, và một nguyên tử được giữ bởi lực điện. Hệ số tỉ lệ chỉ tính các khoảng cách giữa những vật không bị lực nào ràng buộc, chẳng hạn các thiên hà trong những nhóm khác nhau.

## Định luật Hubble từ hệ số tỉ lệ

Khoảng cách lớn lên nhanh đến đâu? Lấy tốc độ biến thiên của @eq:bbg-scale, với $\dot a$ là tốc độ biến thiên của $a$. Khoảng cách $d_0$ cố định, nên tốc độ lùi xa là $v = \dot a\, d_0$. Viết $d_0 = d/a$:
$$ v = \frac{\dot a}{a}\, d = H\, d , \qquad H = \frac{\dot a}{a} . $$ {#eq:bbg-hubble-parameter}
Đây là định luật Hubble, và nó suy ra từ hệ số tỉ lệ mà không cần thêm giả thiết nào. Hằng số Hubble là giá trị của $H$ ngày nay, $H_0 = \qty{67.4}{km/s/Mpc}$ [@planck2020]. Nó không đổi trong không gian ở một thời điểm, nhưng nó thay đổi theo thời gian.

Định luật trông như nhau từ mọi thiên hà. @fig:bbg-grid cho thấy một lưới thiên hà ở hai thời điểm, với hệ số tỉ lệ tăng gấp đôi giữa hai lúc, nên mọi khoảng cách đều tăng gấp đôi. Nhìn từ thiên hà A, B dời đi một bước còn C dời đi hai bước, nên C lùi xa nhanh gấp đôi. Nhìn từ C, điều đó vẫn đúng. Thiên hà nào cũng thấy mọi thiên hà khác lùi xa, càng xa càng nhanh. Không thiên hà nào ở tâm, và không có gì đánh dấu một rìa nào.

::: figure fig:bbg-grid {fig=a1-12-grid width=1}
Một lưới thiên hà phình to gấp đôi giữa lúc 1 và lúc 2. Nhìn từ A hay từ B, hình ảnh như nhau. Mọi thiên hà đều ra xa, thiên hà xa gấp đôi thì đi xa gấp đôi, $v \propto d$. Không thiên hà nào là tâm.
:::

Một hình ảnh quen thuộc là quả bóng bay có vẽ các chấm (@fig:bbg-balloon). Khi bóng phồng lên, mọi chấm rời xa mọi chấm khác, và không chấm nào là tâm. Hình ảnh này có hai chỗ sai. Bề mặt quả bóng có hai chiều, còn không gian có ba chiều. Và quả bóng có bên trong và bên ngoài, còn không gian không có gì bên ngoài để lớn vào. Chỉ bề mặt quả bóng đại diện cho không gian.

::: figure fig:bbg-balloon {fig=a1-12-balloon width=0.8}
Khi quả bóng to ra, các chấm giữ nguyên kích thước còn mọi khoảng cách giữa chúng tăng theo cùng một hệ số. Chỗ hình này sai: mặt bóng là toàn bộ không gian, và không có bên trong hay bên ngoài.
:::

## Dịch chuyển đỏ vũ trụ học

Ánh sáng từ một thiên hà ở xa đi trong một thời gian dài trước khi đến với ta. Suốt thời gian đó không gian lớn lên, và sóng cũng lớn lên theo, vì các đỉnh sóng bị mang ra xa nhau như hai thiên hà. Vậy bước sóng tăng tỉ lệ với hệ số tỉ lệ (@fig:bbg-stretch). Ánh sáng rời thiên hà với bước sóng $\lambda_\mathrm{em}$, khi hệ số tỉ lệ là $a$, đến với ta ngày nay với $\lambda_\mathrm{obs} = \lambda_\mathrm{em}/a$. Theo @eq:spc-redshift, dịch chuyển đỏ là $z = (\lambda_\mathrm{obs} - \lambda_\mathrm{em})/\lambda_\mathrm{em}$, nên
$$ 1 + z = \frac{\lambda_\mathrm{obs}}{\lambda_\mathrm{em}} = \frac{1}{a} . $$ {#eq:bbg-redshift}
Đây là **dịch chuyển đỏ vũ trụ học**. Nó không phải là một dịch chuyển Doppler ở lúc ánh sáng rời đi. Nó đếm xem vũ trụ đã lớn lên bao nhiêu trong khi ánh sáng đang trên đường.

::: figure fig:bbg-stretch {fig=a1-12-stretch width=0.8 interactive=bbg-stretch}
Ánh sáng phát ra khi hệ số tỉ lệ là 1/2 và thu được khi nó là 1. Sóng giữ nguyên 4 đỉnh trong khi không gian nó đi qua giãn gấp đôi, nên bước sóng tăng gấp đôi, và $1 + z = 1/a = 2$. Trong bản động, bạn tăng $a$ từ 1/1101 tới 1. Các photon từ bề mặt tán xạ cuối cùng giãn sang hồng ngoại rồi vi sóng. Bức xạ nguội từ $\qty{3000}{K}$ xuống $\qty{2.73}{K}$.
:::

::: example ex:bbg-half-size (Ánh sáng từ một vũ trụ nhỏ hơn)
Một thiên hà phát ra ánh sáng của nó khi vũ trụ chỉ bằng một nửa kích thước ngày nay. Ta thấy dịch chuyển đỏ bao nhiêu? Vạch hiđrô của nó có bước sóng nghỉ $\qty{121.6}{nm}$, trong vùng tử ngoại, đến với ta ở bước sóng nào?

Hệ số tỉ lệ khi đó là $a = 1/2$. Theo @eq:bbg-redshift, $1 + z = 1/a = 2$, nên $z = 1$. Mọi bước sóng đều tăng gấp đôi:
$$ \lambda_\mathrm{obs} = \frac{\lambda_\mathrm{em}}{a} = \frac{\qty{121.6}{nm}}{0.5} = \qty{243.2}{nm} . $$
Vạch vẫn nằm trong vùng tử ngoại. Với $z = 1$, công thức $v = cz$ sẽ cho một tốc độ bằng tốc độ ánh sáng. Nó không áp dụng được, vì dịch chuyển đỏ đo sự lớn lên của $a$, không phải một tốc độ.
:::

Dịch chuyển đỏ biến thiên theo $1/a$ không có giới hạn. Kính thiên văn không gian James Webb thấy những thiên hà có $z$ trên 10. Ánh sáng của chúng rời đi khi vũ trụ còn nhỏ hơn một phần mười kích thước ngày nay.

## Khoảng cách trong một vũ trụ giãn nở

Một thiên hà ở $z = 1$ cách ta bao xa? Trong một vũ trụ đang lớn lên, câu hỏi có nhiều hơn một câu trả lời, vì khoảng cách thay đổi trong khi ánh sáng đi. @ex:bbg-z1 so sánh ba trong số đó. Để tính chúng, ta cần $a(t)$, mà $a(t)$ phụ thuộc vào những gì vũ trụ chứa. Các con số ở đây lấy từ mô hình khớp với dữ liệu của vệ tinh Planck [@planck2020]. Đó là mô hình có vật chất và năng lượng tối ở @fig:bbg-scale-factor, và nó trở lại ở phần sau của chương.

::: example ex:bbg-z1 (Ba khoảng cách đến một thiên hà)
Một thiên hà có $z = 1$. Trong mô hình Planck, ánh sáng của nó rời đi cách đây 7,95 tỉ năm, khi vũ trụ 5,84 tỉ năm tuổi. Ánh sáng đã đi bao xa, thiên hà khi đó cách ta bao xa, và bây giờ nó cách ta bao xa?

Ánh sáng đã đi trong 7,95 tỉ năm, nên nó đã vượt qua $\qty{7.95e9}{ly}$. Mô hình cho khoảng cách của thiên hà ngày nay là $\qty{11.1e9}{ly}$. Ở $z = 1$ hệ số tỉ lệ là $1/2$, nên theo @eq:bbg-scale thiên hà khi đó cách ta $\qty{11.1e9}{ly}/2 = \qty{5.55e9}{ly}$. Ánh sáng lên đường qua $\qty{5.55e9}{ly}$, và không gian phía trước nó lớn lên trong khi nó đi. Vì vậy chuyến đi kéo dài hơn 5,55 tỉ năm. Trong lúc đó thiên hà đã dời ra đến $\qty{11.1e9}{ly}$.
:::

Các nhà thiên văn thường nêu dịch chuyển đỏ $z$, đại lượng họ đo được, và để khoảng cách cho mô hình. @fig:bbg-distances cho thấy ba khoảng cách theo $z$. Với $z$ nhỏ chúng trùng nhau, và định luật Hubble cho $d = cz/H_0$, nhưng với $z$ lớn chúng tách ra.

::: figure fig:bbg-distances {fig=a1-12-distances width=0.8}
Ba khoảng cách tới một nguồn có dịch chuyển đỏ $z$ trong mô hình Planck. Đó là khoảng cách bây giờ, quãng đường ánh sáng đi ($c$ nhân thời gian nhìn lại) và khoảng cách khi ánh sáng phát ra. Ở $z = 1$ chúng là 11,1; 7,95 và 5,55 tỉ năm ánh sáng. Khoảng cách bây giờ tiến tới 46 tỉ năm ánh sáng, rìa của vũ trụ quan sát được. Quãng đường ánh sáng đi tiến tới 13,8 tỉ năm ánh sáng.
:::

Theo @eq:bbg-hubble-parameter, một thiên hà ở khoảng cách $c/H_0 = \qty{14.5e9}{ly}$ ngày nay lùi xa với tốc độ ánh sáng. Các thiên hà xa hơn lùi xa nhanh hơn ánh sáng, và điều này không vi phạm định luật vật lí nào. Thuyết tương đối cấm mọi vật vượt qua một vật ở gần nhanh hơn ánh sáng, nhưng nó không nói gì về sự lớn lên của không gian giữa các vật ở xa. Trong mô hình Planck, một thiên hà có $z$ trên khoảng 1,5 ngày nay lùi xa nhanh hơn ánh sáng, và ta vẫn thấy nó [@davis2004].

## Vũ trụ quan sát được

Ánh sáng đã có 13,8 tỉ năm để đến với ta. Vậy có phải ta nhìn xa đến $\qty{13.8e9}{ly}$? Không, vì không gian đã lớn lên trong khi ánh sáng đi. Những vật xa nhất mà ánh sáng của chúng có thể đã đến với ta ngày nay ở cách $\qty{46e9}{ly}$. Chúng tạo thành một mặt cầu quanh ta, **vũ trụ quan sát được** (@fig:bbg-observable), với rìa là một chân trời, không phải một bức tường. Một sinh vật trong một thiên hà ở xa có vũ trụ quan sát được của riêng nó, lấy chính nó làm tâm.

::: figure fig:bbg-observable {fig=a1-12-observable width=0.5}
Vũ trụ quan sát được, một khối cầu quanh chúng ta mà rìa bây giờ cách 46 tỉ năm ánh sáng. Ánh sáng từ gần rìa đã rời đi 13,8 tỉ năm trước, khi vật chất ấy còn ở gần ta hơn nhiều.
:::

Ta không thấy được những gì nằm sau chân trời, nhưng không có gì cho thấy vũ trụ kết thúc ở đó. Các thiên hà gần rìa trông giống những thiên hà gần ta, và ánh sáng của vũ trụ sơ khai như nhau theo mọi hướng. Theo những gì ta biết, vũ trụ phía bên kia trông cũng như vậy.

::: check chk:bbg-expansion
1. Giữa hai thời điểm, hệ số tỉ lệ tăng từ 0,5 lên 1. Khoảng cách giữa các thiên hà ở xa thay đổi thế nào? Còn kích thước của Ngân Hà?
2. Tìm $H$ cho một vũ trụ trong đó $a$ tăng 1 phần trăm trong 140 triệu năm.
3. Một chuẩn tinh có $z = 3$. Hệ số tỉ lệ là bao nhiêu khi ánh sáng của nó rời đi?
4. Vì sao bán kính của vũ trụ quan sát được lớn hơn 13,8 tỉ năm ánh sáng?
:::
