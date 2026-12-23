---
title: "Thí nghiệm: bầu trời của bạn tối đến mức nào?"
source: content/A1-astronomy/04-light-and-telescopes/06-tel-dark-sky-lab.md
source_hash: "3929ffc2"
translator: agent:m1ch12
reviewed_by: ""
---

Từ nơi bạn ở, bạn thấy được bao nhiêu ngôi sao? Thí nghiệm này đo độ tối của bầu trời nơi bạn ở bằng mắt, một bản đồ sao và một chiếc điện thoại. Bạn đếm các ngôi sao trong một vùng trời gồm những ngôi sao đã biết, và số đếm cho ra cấp sao giới hạn của @sec:tel-magnitudes. Theo @eq:tel-magnitude-difference, một giới hạn mờ hơn một cấp sao nghĩa là bạn thấy những ngôi sao gửi đến thông lượng nhỏ hơn 2,5 lần (@sec:tel-magnitudes). Một chiếc điện thoại ghi lại ánh sáng hoàng hôn cho đến khi cảm biến của nó chỉ 0. Cuối cùng bạn gửi số đếm của mình cho Globe at Night, một bản đồ bầu trời đêm của thế giới dựng nên từ những báo cáo như của bạn.

## Không khí trên đường đi

Một ngôi sao thấp trên bầu trời trông mờ hơn, vì ánh sáng của nó đi qua nhiều không khí hơn ánh sáng của một ngôi sao ở thiên đỉnh. Hãy coi không khí là những lớp phẳng. Khi đó đường đi theo góc $z$ tính từ thiên đỉnh dài hơn đường đi thẳng lên trên một hệ số
$$ X = \frac{1}{\cos z} , $$ {#eq:tel-airmass}
gọi là khối khí quyển. Mô hình phẳng này khớp với khối khí quyển của Rozenberg, vốn tính đến độ cong của Trái Đất. Hai cách tính lệch nhau dưới 1 phần trăm khi độ cao trên $\qty{15}{°}$, và 3 phần trăm ở $\qty{9}{°}$ [@green1992].

Mỗi khối khí quyển làm một ngôi sao mờ đi cùng một số cấp sao $k$, thay đổi từ đêm này sang đêm khác. Một ngôi sao có cấp sao $m_{V,0}$ phía trên không khí khi đó có cấp sao
$$ m_V = m_{V,0} + kX $$ {#eq:tel-extinction}
trên mặt đất, trong dải V, và trông mờ hơn ở thiên đỉnh một lượng $\Delta m_V = k(X - 1)$. Quy tắc này đúng cho một bầu trời quang như nhau theo mọi hướng.

Green cộng các phần của độ mờ đi ở mực nước biển trong dải V. Các phân tử không khí góp 0,145, hơi mù, bụi và khói góp khoảng 0,120, và ôzôn góp 0,016, nên $k = 0{,}28$ [@green1992]. Ở gần độ cao $\qty{1100}{m}$ mô hình của ông cho 0,20, và một đêm có hơi mù cho nhiều hơn.

Độ mờ đi lớn nhất ở gần đường chân trời. Ở độ cao $\qty{20}{°}$ khối khí quyển là 2,92, nên một ngôi sao ở đó trông mờ hơn ở thiên đỉnh $0{,}28 \times 1{,}92 = 0{,}54$ cấp sao, @fig:tel-lab-airmass. Trên $\qty{60}{°}$ độ mờ đi nhỏ hơn 0,05. Sao Bắc Cực đứng cao xấp xỉ bằng vĩ độ của bạn, theo @eq:sky-pole-altitude. Độ cao đó đi từ $\qty{9}{°}$ ở Cà Mau, nơi nó mờ đi 1,5 cấp sao, đến $\qty{23}{°}$ ở Hà Giang, nơi nó mờ đi 0,44 cấp sao.

::: figure fig:tel-lab-airmass {fig=a1-04-lab-airmass width=0.9}
Độ mờ đi theo mô hình $k(X - 1)$ theo độ cao của một ngôi sao, với $k = 0{,}20$ (nét đứt, gần $\qty{1100}{m}$), 0,28 (nét liền, mực nước biển) và 0,40 (nét chấm, một đêm có hơi mù). Dấu chấm đánh dấu 0,54 cấp sao ở $\qty{20}{°}$; dải tô là độ cao của sao Bắc Cực nhìn từ Việt Nam.
:::

## Các vùng trời

Một số đếm chỉ cho ra cấp sao khi vùng trời gồm những ngôi sao có cấp sao đã biết. Chòm Lạp Hộ nằm trên xích đạo trời, nên cả hai bán cầu đều thấy nó, vào các buổi tối từ tháng 12 đến tháng 3. Vùng trời là cái hộp có bốn góc là Betelgeuse, Bellatrix, Rigel và Saiph, @fig:tel-lab-orion-field. Bên trong hộp, danh mục Bright Star Catalogue [@hoffleit1991] có 68 ngôi sao đến cấp 6,5. Con số này không kể bốn góc, và coi hai ngôi sao gần nhau hơn 1 phút cung là một. Bảng đếm cho số $N$ những ngôi sao này có cấp sao $m_V$ hoặc sáng hơn:

| $m_V$ | 2,0 | 2,5 | 3,0 | 3,5 | 4,0 | 4,5 | 5,0 | 5,5 | 6,0 | 6,5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $N$ | 2 | 3 | 4 | 5 | 7 | 10 | 21 | 30 | 44 | 68 |

Giữa hai hàng, hãy đọc giới hạn của bạn theo tỉ lệ. Số đếm 18 nằm giữa 10 ở 4,5 và 21 ở 5,0, nên giới hạn là $4{,}5 + 0{,}5 \times 8/11 = 4{,}86$.

::: figure fig:tel-lab-orion-field {fig=a1-04-lab-orion-field width=0.9}
(a) Chòm Lạp Hộ, phía bắc ở trên và phía đông ở bên trái, với các ngôi sao của danh mục Bright Star Catalogue đến cấp 6,5. Ngôi sao càng sáng có chấm càng lớn. Các ngôi sao bên trong hộp nét đứt có màu đen, cũng như bốn sao ở góc, mà phép đếm bỏ qua. (b) Bảng đếm.
:::

Chòm Lạp Hộ không phải lúc nào cũng mọc, nên hai vùng trời khác làm bậc thang: bạn ghi lại ngôi sao mờ nhất của bậc thang mà bạn thấy. Chòm Tiểu Hùng đi từ sao Bắc Cực và Kochab (2,02 và 2,08) qua Pherkad (3,05). Tiếp đến là $\varepsilon$, $\zeta$, $\delta$ UMi (4,23; 4,32 và 4,36), và cuối cùng là $\eta$ UMi (4,95). Nhìn từ Việt Nam chòm Tiểu Hùng đứng thấp, vào các buổi tối từ tháng 4 đến tháng 8. Chòm Nam Thập Tự đi từ Acrux (0,76; hai ngôi sao trông như một) qua Mimosa (1,25) và Gacrux (1,63). Nó kết thúc ở $\delta$ Cru (2,80) rồi $\varepsilon$ Cru (3,59). Nhìn từ Thành phố Hồ Chí Minh, nó qua kinh tuyến trời ở độ cao từ $\qty{16}{°}$ đến $\qty{22}{°}$, theo @eq:sky-meridian-altitude. Trên cả hai bậc thang, mỗi ngôi sao cần một hiệu chỉnh riêng cho không khí. @fig:tel-lab-setup cho thấy cách bố trí dưới bầu trời Hà Nội.

::: figure fig:tel-lab-setup {fig=a1-04-lab-setup width=0.9}
Cách bố trí, nhìn từ bên cạnh với phía bắc ở bên trái. Hình cho thấy chiếc điện thoại ngửa mặt trên một cái ghế, người quan sát với một đèn pin đỏ và một cuốn sổ, và một người giúp. Bầu trời là bầu trời Hà Nội lúc 20:00 ngày 7 tháng 1 năm 2027. Chòm Lạp Hộ đứng cao ở phía đông nam và sao Bắc Cực cao khoảng $\qty{22}{°}$ ở phía bắc. Không theo tỉ lệ.
:::

## Thí nghiệm

::: lab lab:tel-dark-sky (Bầu trời của bạn tối đến mức nào?) {kind=home kit=phone}
*Mục tiêu.* Tìm cấp sao giới hạn ở thiên đỉnh của bầu trời nơi bạn ở từ một phép đếm sao, cùng độ bất định của nó. Ghi thêm ánh sáng hoàng hôn cho đến khi một chiếc điện thoại không còn đọc được nó.

*Dụng cụ.* Một điện thoại có phyphox [@staacks2018], ứng dụng đọc cảm biến ánh sáng của nhiều điện thoại Android theo đơn vị lux. Trên iPhone nó không đọc được, nên chỉ làm phần đếm. Một cái ghế, một đèn pin đỏ, một cuốn sổ, một bút chì, thêm một người, và một bản sao của @fig:tel-lab-orion-field (a).

*Chuẩn bị.* Chọn một đêm quang trong vòng ba ngày quanh ngày trăng non, ở một chỗ xa đèn đường và cửa sổ sáng đèn. Tìm giờ Mặt Trời lặn. Trong một phòng tối, mở cảm biến ánh sáng của phyphox và ghi số đọc nhỏ nhất lớn hơn 0: đó là ngưỡng dưới của điện thoại.

*Phần hoàng hôn.*

1. Sau khi Mặt Trời đã lặn, đặt điện thoại ngửa mặt trên ghế ở chỗ thoáng. Bật cảm biến ánh sáng và đừng chạm vào điện thoại.
2. Dừng ghi khoảng 50 phút sau khi Mặt Trời lặn và xuất số liệu.

*Phần đếm sao.*

1. Ở trong bóng tối 20 phút để mắt thích nghi, và chỉ dùng đèn pin đỏ.
2. Đếm các ngôi sao mà bạn thấy bên trong hộp, trong khi người giúp đánh dấu từng ngôi sao trên bản đồ.
3. Đếm lại sau 10 phút, và thêm hai đêm nữa nếu có thể. Ghi lại giờ, thời tiết và mọi ngọn đèn ở gần.

*Lựa chọn phía bắc: chòm Tiểu Hùng.* Ghi lại ngôi sao mờ nhất của bậc thang mà bạn thấy. Tìm độ cao của nó và của ngôi sao mờ hơn kế tiếp bằng @eq:sky-sin-h hoặc một chương trình mô phỏng bầu trời.

*Lựa chọn phía nam: chòm Nam Thập Tự.* Làm như vậy với chòm Nam Thập Tự. Nếu bạn thấy $\varepsilon$ Cru thì bậc thang đã hết: hãy đếm cả trong chòm Lạp Hộ.

*Xử lí số liệu.*

1. Vẽ bản ghi hoàng hôn trên một trục lôga theo số phút sau khi Mặt Trời lặn, và ghi lại số 0 đầu tiên.
2. Khớp một đường thẳng với $\log_{10} E_\mathrm{v}$ cho các số đọc từ 3 đến 500 lx. Từ đường đó, tìm số phút để ánh sáng giảm đi 10 lần.
3. Đọc giới hạn của mỗi lần đếm từ bảng, và cộng thêm $k(X - 1)$ với $k = 0{,}28$ ở độ cao của điểm giữa hộp. Đó là giới hạn ở thiên đỉnh.
4. Cho giá trị trung bình của các lần đếm cùng độ bất định của nó. Với một bậc thang, cho khoảng từ cấp sao đã hiệu chỉnh của ngôi sao mờ nhất mà bạn thấy đến cấp sao của ngôi sao kế tiếp.

*Một bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải một phép đo. Hoàng hôn là một mô hình của ánh sáng Mặt Trời ở mỗi độ cao dưới bầu trời quang [@schlyter2023]. Mô hình cộng thêm 0,002 lx từ các ngôi sao và khí quang. Một điện thoại mô hình đọc nó theo bước 1 lx với sai số ngẫu nhiên 5 phần trăm. Các số đếm đến từ một giới hạn mô hình với một sai số ngẫu nhiên.

Hoàng hôn ở Hà Nội ngày 7 tháng 1 năm 2027, Mặt Trời lặn lúc 17:30, cứ năm số đọc lấy một:

| số phút sau khi Mặt Trời lặn | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 427 | 215 | 73 | 28 | 10 | 3 | 1 | 0 | 0 | 0 | 0 |

Đường thẳng khớp với 26 số đọc từ 3 đến 500 lx giảm 10 lần trong 11,0 phút, @fig:tel-lab-dusk. Số 0 đầu tiên đến ở phút thứ 32, khi Mặt Trời ở dưới đường chân trời $\qty{7.7}{°}$. Chạng vạng dân sự, chạng vạng hàng hải và chạng vạng thiên văn kết thúc khi Mặt Trời xuống dưới $\qty{6}{°}$, $\qty{12}{°}$ và $\qty{18}{°}$, ở các phút 24, 52 và 79. Điện thoại dừng lại 47 phút trước khi đêm bắt đầu.

::: figure fig:tel-lab-dusk {fig=a1-04-lab-dusk width=0.9}
Số đọc mô phỏng, không phải số đo: một điện thoại mô hình ngửa mặt ở Hà Nội ngày 7 tháng 1 năm 2027, mỗi phút từ lúc Mặt Trời lặn (17:30), trên một trục lôga. Đường liền là đường khớp; các vòng tròn rỗng là các số đọc 0, dưới ngưỡng dưới 0,5 lx (nét chấm). Đường nét đứt là mô hình của hoàng hôn [@schlyter2023]; các vạch chỉ Mặt Trời ở dưới đường chân trời $\qty{6}{°}$, $\qty{12}{°}$ và $\qty{18}{°}$.
:::

Dưới đây là các số đếm của một bạn đọc ở Sóc Sơn, phía bắc Hà Nội, lúc 21:00. Giới hạn mô hình là 4,6 ở thiên đỉnh, với sai số ngẫu nhiên 0,25 cấp sao mỗi đêm:

| đêm | 7 tháng 1 | 8 tháng 1 | 9 tháng 1 |
| --- | --- | --- | --- |
| độ cao của Alnilam | $\qty{59.2}{°}$ | $\qty{59.8}{°}$ | $\qty{60.4}{°}$ |
| số sao trong hộp | 7 | 18 | 10 |
| giới hạn từ bảng | 4,00 | 4,86 | 4,50 |
| độ mờ đi $k(X - 1)$ | 0,046 | 0,044 | 0,042 |
| giới hạn ở thiên đỉnh | 4,05 | 4,91 | 4,54 |

Alnilam, ngôi sao giữa của vành đai, nằm gần giữa hộp. Giá trị trung bình là 4,50 và độ lệch chuẩn là 0,43, nên độ bất định của giá trị trung bình là $0{,}43/\sqrt{3} = 0{,}25$. Kết quả $4{,}50 \pm 0{,}25$ phù hợp với 4,6 của mô hình, và @fig:tel-lab-readers đặt nó bên cạnh chín bạn đọc khác. Các vạch của hình cho độ phân tán của các số đếm, không phải độ bất định của giá trị trung bình.

::: figure fig:tel-lab-readers {fig=a1-04-lab-readers width=0.9}
Kết quả mô phỏng, không phải số đo: giới hạn ở thiên đỉnh của mười bạn đọc ở Việt Nam. Mỗi kết quả là trung bình của các lần đếm trong chòm Lạp Hộ trong ba đêm tháng 1 năm 2027. Thanh sai số là độ phân tán của chúng, hoặc 0,25 nếu số đó lớn hơn. Các vòng tròn rỗng là các giá trị mô hình, được chọn để trải khắp các báo cáo của Globe at Night.
:::

*Bản ghi của bạn.* Lập các bảng như vậy với các số đọc của chính bạn, và gửi số đếm của bạn cho Globe at Night [@globeatnight2025]. Trang web của chương trình cho tám bản đồ của chòm sao: hãy chọn bản đồ giống bầu trời của bạn nhất, và cho biết nơi chốn, thời gian và mây. Năm 2025 chương trình có 6301 báo cáo dưới bầu trời quang từ 70 quốc gia, 2280 báo cáo ở chòm Lạp Hộ và chỉ 4 báo cáo từ Việt Nam, @fig:tel-lab-gan-map.

::: figure fig:tel-lab-gan-map {fig=a1-04-lab-gan-map width=1}
Các báo cáo của Globe at Night năm 2025 dưới bầu trời quang [@globeatnight2025] (CC BY 4.0). (a) Một chấm cho mỗi ô 2 độ nhân 2 độ có báo cáo, tô theo bản đồ trung vị. Các sắc độ ứng với cấp sao giới hạn 1 đến 2, 3 đến 4, hoặc 5 đến 7. (b) Số báo cáo của mỗi bản đồ; trung vị là 3.
:::

*Những điều đáng ngờ.* Cảm biến không đọc được ban đêm. Ngưỡng dưới 0,5 lx của nó gấp 250 lần ánh sáng của một bầu trời không trăng, và gấp $5 \times 10^7$ lần ánh sáng của một ngôi sao cấp 6 [@schlyter2023]. Hai người ở cùng một chỗ đếm khác nhau, và một báo cáo của Globe at Night phân tán 1,2 cấp sao quanh giá trị trung bình của nơi đó [@kyba2013]. Bầu trời sáng hơn ở gần đường chân trời, nhất là về phía một thành phố, nên một vùng trời thấp cho kết quả kém hơn mức mà khối khí quyển gây ra. Mặt Trăng, hơi mù và một ngọn đèn ở rìa tầm nhìn làm số đếm thấp đi. Ở 5 ngôi sao, thêm hay bớt một ngôi sao làm giới hạn dịch đi tới nửa cấp sao, ở 40 ngôi sao thì ít hơn 0,1.

::: safety
Bắt đầu phần hoàng hôn sau khi Mặt Trời lặn, và không bao giờ hướng điện thoại hay mắt của bạn về phía Mặt Trời. Ra ngoài cùng một người khác, đến một chỗ trống an toàn mà bạn đã biết vào ban ngày, và đừng trèo lên mái nhà hay bờ tường. Tránh xa đường xá và mép nước. Dùng đèn pin đỏ, để ý bước chân, và đừng để cái ghế ở chỗ người khác có thể vấp phải.
:::
:::
