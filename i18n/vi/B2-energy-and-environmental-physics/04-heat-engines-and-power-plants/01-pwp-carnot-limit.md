---
title: Giới hạn của một nhà máy điện
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/01-pwp-carnot-limit.md
source_hash: "69ef4add"
translator: agent
reviewed_by: ""
---

Một nhà máy điện là một động cơ nhiệt cỡ lớn. Nó lấy nhiệt từ một vật nóng, biến một phần thành công và nhả phần còn lại cho một vật lạnh. Chương 6 của T1 đã đặt ra giới hạn cho mọi động cơ như thế, $\eta \le 1 - T_\mathrm{c}/T_\mathrm{h}$ (T1, @eq:eng-limit). Mục này đưa các nhiệt độ của một nhà máy thật vào giới hạn ấy. Sau đó nó hỏi nhiệt độ nào mới là nhiệt độ đúng, và vì sao các nhà máy thật chỉ đạt khoảng 60 phần trăm của giới hạn.

## Ba nhiệt độ

::: figure fig:pwp-plant {fig=b2-04-plant width=0.9}
Một nhà máy nhiệt điện hơi nước vẽ thành các khối, với các nhiệt độ của một tổ máy than trong nghiên cứu thiết kế [@netl2019, pp. 25, 376]. Nếu không mất nhiệt, ngọn lửa trong lò sẽ đạt khoảng $\qty{1890}{°C}$. Hơi nước rời lò hơi ở $\qty{566}{°C}$ và $\qty{16.5}{MPa}$. Nó ngưng tụ ở khoảng $\qty{38}{°C}$, và nước làm mát đi vào ở $\qty{15.6}{°C}$. Các mũi tên chỉ nhiệt vào, công ra và nhiệt cho nước làm mát.
:::

@fig:pwp-plant vẽ nhà máy thành các khối. Nhiên liệu cháy trong lò. Khí nóng đun sôi nước trong các ống của lò hơi và nung hơi nước nóng thêm. Hơi nước làm quay tuabin và rời tuabin ở áp suất thấp. Trong bình ngưng, hơi trở lại thành nước trên các ống dẫn nước làm mát. Một máy bơm đẩy nước trở lại lò hơi, và vòng tuần hoàn bắt đầu lại.

Có ba nhiệt độ quan trọng. Ngọn lửa nóng nhất. Hơi nước là thứ nóng nhất sinh công, và nhiệt độ của nó do thép của các ống và các cánh tuabin quyết định. Nước làm mát là vật lạnh. Ở một nước nóng, nước sông mùa hè có thể gần $\qty{30}{°C}$.

::: example ex:pwp-carnot (Giới hạn cho hơi nước và một dòng sông)
Một nhà máy tạo hơi nước ở $\qty{565}{°C}$ và làm mát nó bằng nước sông ở $\qty{30}{°C}$. Tìm phần lớn nhất của nhiệt trong hơi nước mà một động cơ bất kì chạy giữa hai nhiệt độ này có thể biến thành công.

*Ước lượng.* Tính theo kelvin, hai nhiệt độ vào khoảng 840 và 300. Tỉ số của chúng lớn hơn một phần ba một chút, nên giới hạn nhỏ hơn hai phần ba một chút.

*Lời giải.* Các nhiệt độ là $T_\mathrm{h} = \qty{838.15}{K}$ và $T_\mathrm{c} = \qty{303.15}{K}$. Theo T1, @eq:eng-carnot,
$$ \eta_\mathrm{C} = 1 - \frac{\qty{303.15}{K}}{\qty{838.15}{K}} = 1 - 0.362 = 0.638 . $$
Không động cơ nào chạy giữa hai nhiệt độ này có thể biến quá 63,8 phần trăm nhiệt của nó thành công.

*Kiểm tra.* Ví dụ T1, @ex:eng-steam-limit tìm được 0,646 cho hơi nước ở $\qty{820}{K}$ và nước sông ở $\qty{290}{K}$. Dòng sông của ta ấm hơn, và cái giá của nó lớn hơn cái lợi do hơi nước nóng hơn.
:::

Nhà máy của @fig:pwp-opening chỉ biến 38,6 phần trăm nhiệt của than thành điện. Con số đó chỉ bằng khoảng 60 phần trăm của một giới hạn như trong @ex:pwp-carnot. Phần còn lại đi đâu? Một phần câu trả lời là giới hạn đã dùng sai nhiệt độ nóng. Nhiệt không bắt đầu từ hơi nước.

## Giới hạn của ngọn lửa

Nhiệt bắt đầu từ ngọn lửa. Than chủ yếu là cacbon. Đốt cacbon trong lượng không khí vừa đủ và, nếu không có nhiệt thoát ra, khí sẽ đạt khoảng $\qty{2460}{K}$. Con số này lấy từ entanpi của cacbon điôxit và nitơ trong các bảng JANAF [@chase1998], như @exr:pwp-flame cho thấy. Một lò đốt dùng nhiều hơn mức cần khoảng 20 phần trăm không khí, để toàn bộ nhiên liệu cháy hết [@netl2019, p. 376]. Lượng không khí dư cũng phải được nung nóng, và khi đó ngọn lửa đạt khoảng $\qty{2160}{K}$, gần $\qty{1890}{°C}$.

Một động cơ nhận nhiệt ở $\qty{2160}{K}$ và nhả nhiệt cho nước sông ở $\qty{303.15}{K}$ có thể đạt $1 - 303{,}15/2160 = 0{,}86$. Giới hạn đó chỉ đúng cho jun đầu tiên. Khí nguội đi khi nhả nhiệt, nên các jun sau rời nó ở nhiệt độ thấp hơn. Xét một khí có nhiệt dung không đổi, nguội từ $\qty{2160}{K}$ xuống tận nhiệt độ của nước sông. Nó nhả nhiệt ở nhiệt độ trung bình
$$ \bar T = \frac{\qty{2160}{K} - \qty{303.15}{K}}{\ln(2160/303.15)} = \qty{946}{K} , $$
nên nhiều nhất $1 - 303{,}15/946 = 0{,}68$ lượng nhiệt đó có thể thành công. @exr:pwp-flame suy ra giá trị trung bình này. Chính sự cháy là tổn thất đầu tiên. Khi năng lượng của nhiên liệu đã thành nhiệt trong một chất khí, không động cơ nào có thể biến quá 0,68 phần của nó thành công.

Hơi nước còn lấy được ít hơn nữa. Hơi nước ở $\qty{838}{K}$ cho phép nhiều nhất 0,638, ngay cả khi nó nhận toàn bộ nhiệt ở nhiệt độ đó. Mục 2 cho thấy một chu trình hơi nước đơn giản chỉ nhận nhiệt ở nhiệt độ trung bình khoảng $\qty{533}{K}$ (@eq:pwp-mean-temp). Vậy lò hơi làm mất thêm một phần những gì khí nóng có thể làm được. Khí của nó truyền nhiệt cho hơi nước lạnh hơn nhiều.

Chương 8 của T1 đã đo tổn thất đó. Nhiệt $Q$ truyền từ một vật ở $T_1$ sang một vật lạnh hơn ở $T_2$ tạo ra entropy
$$ S_\mathrm{made} = \frac{Q}{T_2} - \frac{Q}{T_1} . $$
Khi có một vật lạnh ở $T_0$ gần đó, công bị mất là $W_\mathrm{lost} = T_0 S_\mathrm{made}$ (T1, @eq:ent-lost-work). Xét một jun rời khí khi khí vẫn còn ở $\qty{2160}{K}$ và truyền sang hơi nước ở $\qty{838}{K}$. Nó tạo ra
$$ S_\mathrm{made} = \frac{\qty{1}{J}}{\qty{838.15}{K}} - \frac{\qty{1}{J}}{\qty{2160}{K}} = \qty{7.30e-4}{J/K} , $$
và với nước sông ở $\qty{303.15}{K}$, công bị mất là $\qty{0.221}{J}$. Một jun rời khí muộn hơn, khi khí đã nguội hơn, mất ít hơn. Không bộ phận nào phía sau của nhà máy có thể lấy lại những gì đã mất ở đây.

## Giới hạn của kim loại

Sao không làm hơi nước nóng bằng ngọn lửa? Thép ở nhiệt độ và áp suất cao sẽ chảy dão rồi nứt dần. Các ống của lò hơi và các cánh của tuabin phải bền hàng chục năm, nên hơi nước phải lạnh hơn ngọn lửa nhiều.

Cơ quan Năng lượng Quốc tế phân loại các nhà máy than theo hơi nước của chúng [@iea2012hele, p. 14]. Các nhà máy cận tới hạn cũ đạt tới 38 phần trăm. Các nhà máy siêu siêu tới hạn dùng hơi nước tới $\qty{620}{°C}$ ở 25 đến 29 MPa và có thể đạt 45 phần trăm. Với hơi nước từ 700 đến $\qty{760}{°C}$, thép được thay bằng hợp kim niken, đắt hơn nhiều. Các nhà máy như thế nhắm tới trên 50 phần trăm. Các tỉ lệ này tính nhiệt của than không kể nhiệt của nước trong khói.

Hơi nước nóng hơn nâng giới hạn của @eq:eng-carnot lên, và các nhà máy thật cũng đi lên theo. Nhưng ngay cả ở $\qty{620}{°C}$, hơi nước vẫn lạnh hơn ngọn lửa $\qty{1270}{K}$. Kim loại, chứ không phải nhiên liệu, quyết định nhiệt độ nóng của một nhà máy hơi nước.

## Một động cơ phải cho công suất

Nhà máy hơi nước vẫn còn thấp hơn nhiều so với giới hạn Carnot của chính hơi nước của nó. T1 đã nêu một lí do. Một động cơ đạt giới hạn Carnot nhận nhiệt khi không có chênh lệch nhiệt độ nào, nên nó không cho công suất.

::: definition def:pwp-endoreversible (Động cơ thuận nghịch trong)
Một động cơ thuận nghịch trong chạy một chu trình thuận nghịch ở bên trong. Nó nhận nhiệt từ vật nóng và nhả nhiệt cho vật lạnh qua các chênh lệch nhiệt độ hữu hạn. Tốc độ của các dòng nhiệt này tỉ lệ với các chênh lệch đó. Hiệu suất của nó khi công suất lớn nhất là **hiệu suất thuận nghịch trong**, tức hiệu suất Curzon-Ahlborn của T1, @eq:eng-ca:
$$ \eta_\mathrm{CA} = 1 - \sqrt{\frac{T_\mathrm{c}}{T_\mathrm{h}}} . $$
:::

Căn bậc hai này không phải là một giới hạn như hiệu suất Carnot. Một động cơ có thể chạy chậm hơn và đạt hiệu suất cao hơn. Nhưng nhà máy điện được xây để bán công suất, và nó rơi vào gần giá trị này.

::: example ex:pwp-endoreversible (Động cơ bên trong)
Xét một động cơ thuận nghịch trong chạy giữa hơi nước ở $\qty{838.15}{K}$ và nước sông ở $\qty{303.15}{K}$. Cả hai đầu cho cùng một dòng nhiệt ứng với mỗi kelvin chênh lệch. Khi công suất lớn nhất, chu trình bên trong làm việc giữa $T_\mathrm{h}' = (T_\mathrm{h} + \sqrt{T_\mathrm{h} T_\mathrm{c}})/2$ và $T_\mathrm{c}' = (T_\mathrm{c} + \sqrt{T_\mathrm{h} T_\mathrm{c}})/2$. Tìm hiệu suất của nó và hai nhiệt độ bên trong.

*Ước lượng.* Căn bậc hai của $303/838$ vào khoảng 0,6, nên hiệu suất vào khoảng 0,4.

*Lời giải.* Theo @def:pwp-endoreversible, $\eta_\mathrm{CA} = 1 - \sqrt{0{,}3617} = 1 - 0{,}6014 = 0{,}399$. Trung bình nhân $\sqrt{T_\mathrm{h} T_\mathrm{c}} = \qty{504.07}{K}$, nên
$$ T_\mathrm{h}' = \frac{\qty{838.15}{K} + \qty{504.07}{K}}{2} = \qty{671}{K} , \qquad T_\mathrm{c}' = \frac{\qty{303.15}{K} + \qty{504.07}{K}}{2} = \qty{404}{K} . $$

*Kiểm tra.* Một chu trình Carnot giữa hai nhiệt độ bên trong cho $1 - 403{,}6/671{,}1 = 0{,}399$, đúng như trên. Chu trình là thuận nghịch, và các tổn thất nằm ở hai dòng nhiệt qua các chênh lệch $\qty{167}{K}$ và $\qty{100}{K}$.
:::

## Các nhà máy thật so với các giới hạn

| Nhà máy | Hơi nước | Phía lạnh | $\eta_\mathrm{C}$ | $\eta_\mathrm{CA}$ | Hiệu suất tịnh |
| --- | --- | --- | --- | --- | --- |
| West Thurrock, Anh (thập kỉ 1970) | $\qty{565}{°C}$ | $\qty{25}{°C}$ | 0,644 | 0,404 | 0,36 |
| Thiết kế cận tới hạn, 16,5 MPa | $\qty{566}{°C}$ | $\qty{15.6}{°C}$ | 0,656 | 0,413 | 0,386 (0,401) |
| Thiết kế siêu tới hạn, 24,1 MPa | $\qty{593}{°C}$ | $\qty{15.6}{°C}$ | 0,667 | 0,423 | 0,403 (0,418) |

: Ba nhà máy than so với các giới hạn của T1, @eq:eng-carnot và @eq:eng-ca. Số liệu của West Thurrock lấy từ T1, @tbl:eng-ca [@curzon1975]. Hai thiết kế là các trường hợp B11A và B12A của Phòng thí nghiệm Công nghệ Năng lượng Quốc gia Hoa Kỳ, với nước làm mát ở $\qty{15.6}{°C}$ [@netl2019, pp. 25, 369, 376, 419, 426]. Hiệu suất tịnh của chúng tính nhiệt của than kể cả khi nước trong khói đã ngưng tụ; trong ngoặc là giá trị không kể phần đó. {#tbl:pwp-plants}

::: figure fig:pwp-limits {fig=b2-04-limits width=0.8}
Hiệu suất Carnot và hiệu suất thuận nghịch trong theo nhiệt độ của hơi nước, với phía lạnh ở $\qty{15.6}{°C}$. Các chấm là ba nhà máy của @tbl:pwp-plants; phía lạnh của West Thurrock ở $\qty{25}{°C}$. Hình vuông đánh dấu các nhà máy siêu siêu tới hạn của Cơ quan Năng lượng Quốc tế, tới 45 phần trăm với hơi nước tới $\qty{620}{°C}$. Vạch đánh dấu mục tiêu của cơ quan này, trên 50 phần trăm với hơi nước từ 700 đến $\qty{760}{°C}$. Cả hai tính nhiệt của than không kể nhiệt của nước trong khói [@iea2012hele, p. 14].
:::

@tbl:pwp-plants và @fig:pwp-limits so sánh ba nhà máy than với hai giới hạn. Mỗi nhà máy nằm thấp hơn nhiều so với giới hạn Carnot của nó và thấp hơn một chút so với hiệu suất thuận nghịch trong. Các thiết kế năm 2019 chỉ tốt hơn nhà máy của thập kỉ 1970 một chút. Hơi nước của chúng không nóng hơn bao nhiêu, mà hơi nước quyết định giới hạn.

Bảng cho mỗi thiết kế hai hiệu suất. Khói của một nhà máy than mang theo nước từ nhiên liệu ở thể hơi. Nếu lượng nước đó ngưng tụ, nó sẽ nhả ra nhiệt ẩn. Nhiệt trị cao tính nhiệt đó vào nhiên liệu, còn nhiệt trị thấp thì không. Nhà máy dùng cùng một lượng than trong cả hai cách tính, nhưng tỉ lệ trông lớn hơn khi so với nhiệt trị thấp. Nghiên cứu thiết kế của Hoa Kỳ dùng nhiệt trị cao. Cơ quan Năng lượng Quốc tế ghi chú rằng các số liệu của châu Âu và của chính cơ quan này thường dùng nhiệt trị thấp [@iea2012hele, p. 9]. Bạn luôn phải hỏi một hiệu suất được trích dẫn dùng nhiệt trị nào.

Mô hình của Curzon và Ahlborn còn thô. Các nhà máy thật mất công ở nhiều chỗ, và mục sau sẽ tìm từng chỗ một. Tuy vậy, hai giới hạn này đóng khung mọi nhà máy hơi nước. Hiệu suất Carnot của hơi nước là trần, còn căn bậc hai là một dự đoán khá tốt về chỗ mà một nhà máy xây để cho công suất rơi vào.

::: check chk:pwp-carnot-limit
1. Tìm hiệu suất Carnot của một động cơ chạy giữa hơi nước ở $\qty{600}{°C}$ và nước sông ở $\qty{30}{°C}$.
2. Vì sao ngọn lửa của một nhà máy than không được dùng làm nhiệt độ nóng của chu trình hơi nước?
3. Tìm hiệu suất Curzon-Ahlborn cho các nhiệt độ của câu 1.
4. Một nhà máy công bố hiệu suất 40 phần trăm so với nhiệt trị thấp của than. So với nhiệt trị cao thì tỉ lệ đó lớn hơn hay nhỏ hơn?
:::
