---
title: "Thí nghiệm: điện thoại trên tấm ván nghiêng và tờ lọc cà phê rơi"
source: content/M1-mechanics/04-everyday-forces/08-friction-and-drag-labs.md
source_hash: "09bb28f7"
translator: agent:m1ch04
reviewed_by: ""
---

Hai bài thí nghiệm ở nhà kiểm tra các mô hình của chương này. Trong bài thứ nhất, bạn nghiêng một tấm ván dưới một chiếc điện thoại và đo hệ số ma sát nghỉ và hệ số ma sát trượt của @mod:dry-friction. Trong bài thứ hai, bạn thả các chồng tờ lọc cà phê và so sánh định luật lực cản bậc hai, @eq:drag-quadratic, với định luật lực cản bậc nhất, @eq:drag-linear.

::: lab lab:friction-tilt (Điện thoại trên tấm ván nghiêng) {kind=home kit=phone}
*Mục tiêu.* Đo hệ số ma sát nghỉ $\mu_s$ của một chiếc điện thoại có vỏ trên một tấm ván, cùng với độ bất định của nó, từ góc mà điện thoại bắt đầu trượt. Sau đó đo hệ số ma sát trượt $\mu_k$ từ video quay cú trượt, và so sánh hai hệ số.

*Dụng cụ.* Một điện thoại có vỏ, cài ứng dụng miễn phí [phyphox]{.idx}. Một tấm ván cứng và nhẵn dài khoảng $\qty{60}{cm}$, chẳng hạn một tấm kệ, và một tấm dài hơn, khoảng $\qty{1}{m}$. Một chồng sách, một thước dây và băng dính giấy. Một cái gối hoặc một chiếc khăn gấp lại. Một điện thoại thứ hai quay được 60 khung hình mỗi giây.

::: safety
Điện thoại trượt khỏi đầu dưới của tấm ván. Đặt một cái gối hoặc một chiếc khăn gấp lại sát đầu đó, để điện thoại dừng trên một vật mềm, và làm thí nghiệm phía trên giường hoặc thảm. Nâng tấm ván chậm bằng cả hai tay. Không dùng tấm ván bị cong hoặc có dằm.
:::

*Phương pháp, ma sát nghỉ.*

1. Mở thí nghiệm "Inclination" của phyphox. Đặt tấm ván nằm ngang trên bàn và đặt điện thoại lên nó, màn hình hướng lên, cạnh dài dọc theo tấm ván. Ghi số đọc $\theta_0$. Trừ nó khỏi mỗi số đọc sau đó.
2. Bắt đầu ghi. Nâng đầu trên của tấm ván chậm và đều, khoảng 1 đến 2 độ mỗi giây.
3. Khi điện thoại bắt đầu trượt, ngừng nâng và giữ yên tấm ván. Điện thoại trượt xuống gối. Dừng ghi.
4. Trên đồ thị góc theo thời gian, đọc góc cuối cùng trước khi số đọc giảm xuống. Đó là góc trượt $\theta_s$ của lần đo. @fig:tilt-angle-record cho thấy một đồ thị như vậy.
5. Lau tấm ván và vỏ điện thoại bằng khăn khô. Đặt điện thoại lại đúng chỗ cũ và làm mười lần đo.

*Một bản ghi mẫu.* Các số của thí nghiệm này lấy từ một lần chạy mô phỏng, tính từ mô hình ma sát khô với sai số ngẫu nhiên. Chúng không phải là số đo. Hãy tự làm các lần đo và dùng số của bạn.

::: figure fig:tilt-angle-record {fig=m1-04-tilt-angle-record width=1}
Một lần chạy mô phỏng của thí nghiệm, không phải số đo. (a) Góc mà phyphox chỉ trong một lần đo. Tấm ván nằm ngang trong 1 s, rồi nâng lên khoảng 1,5° mỗi giây. Ở 25,1° điện thoại trượt. Trong 0,89 s trượt, số đọc giảm xuống khoảng 19,5°, rồi nhảy vọt khi điện thoại chạm gối. (b) Góc trượt của mười lần đo, mỗi góc có sai số đọc 0,3°. Đường nét đứt là giá trị trung bình của chúng, 24,6°.
:::

*Phân tích, ma sát nghỉ.* Lúc trượt, tấm ván nằm ở góc nghỉ của điện thoại, nên $\mu_s = \tan\theta_s$ theo @eq:repose. Mười lần đo phân tán nhiều hơn sai số của một lần đọc. Trong bản ghi mô phỏng ở @fig:tilt-angle-record (b), các góc trượt đi từ 22,5° đến 26,3°, với độ lệch chuẩn 1,2°. Bụi, một thay đổi nhỏ của chỗ đặt trên tấm ván và tốc độ nâng đều làm góc trượt thay đổi. Vì thế hãy lấy giá trị trung bình của mười lần đo và sai số chuẩn của nó, tức là độ lệch chuẩn chia cho $\sqrt{10}$:
$$ \bar\theta_s = 24.6° \pm 0.4°, \qquad \mu_s = \tan\bar\theta_s = 0.46 \pm 0.01 . $$
Độ bất định của $\mu_s$ là $\sigma_\theta/\cos^2\bar\theta_s$, với $\sigma_\theta$ tính bằng radian: $0{,}0066/0{,}826 = 0{,}008$. Riêng một lần đo thường cho một giá trị $\mu_s$ trong khoảng từ 0,43 đến 0,48. Đó là lí do bạn làm mười lần.

*Phương pháp, ma sát trượt.*

1. Đặt tấm ván dài lên chồng sách, nghiêng một góc lớn hơn $\bar\theta_s$, chẳng hạn 30°. Giữ điện thoại đứng yên trên tấm ván, và đo góc bằng phyphox.
2. Dán hai vạch băng dính lên tấm ván, cách nhau $d = \qty{0.80}{m}$ dọc theo mặt nghiêng. Đặt gối bên dưới vạch thấp hơn.
3. Đặt điện thoại thứ hai ở bên cạnh tấm ván, sao cho video thấy cả hai vạch. Quay ở 60 khung hình mỗi giây.
4. Giữ điện thoại với mép trước của nó ở vạch trên, rồi thả ra mà không đẩy. Làm năm lần đo.
5. Trong mỗi video, đếm số khung hình từ lúc thả đến khung hình mà mép trước đi qua vạch dưới. Điều này cho thời gian trượt $t$.

*Phân tích, ma sát trượt.* Điện thoại xuất phát từ trạng thái nghỉ và có gia tốc không đổi, nên $d = \tfrac12 a t^2$ và $a = 2d/t^2$. Dọc theo mặt nghiêng, như ở Mục 4.3, $ma = mg\sin\theta - \mu_k\,mg\cos\theta$. Vậy
$$ \mu_k = \tan\theta - \frac{a}{g\cos\theta} . $$
Trong bản ghi mô phỏng, $\theta = 30{,}0°$ và $t = \qty{0.92}{s}$. Khi đó $a = \qty{1.89}{m/s^2}$ và $\mu_k = 0{,}577 - 0{,}222 = 0{,}355$. Sai số một khung hình ở lúc đầu và ở lúc cuối cho khoảng $\qty{0.03}{s}$ trong $t$, $\qty{0.12}{m/s^2}$ trong $a$ và $0{,}015$ trong $\mu_k$. Sai số 0,3° của $\theta$ thêm 0,006. Hai sai số này cộng theo căn bậc hai của tổng bình phương, nên $\mu_k = 0{,}355 \pm 0{,}016$.

Riêng chiếc điện thoại cũng cho một giá trị thứ hai của $\mu_k$. Gia tốc kế của nó đo lực của tấm ván lên điện thoại chia cho khối lượng của nó, chứ không đo trọng lượng, như trong @lab:lift-height. Trong lúc điện thoại trượt, lực trên một đơn vị khối lượng này có thành phần $g\cos\theta$ hướng ra khỏi tấm ván và thành phần ma sát $\mu_k g\cos\theta$ hướng lên dọc tấm ván. Ứng dụng coi lực này hướng thẳng lên, ngược với trọng lượng. Vì thế nó cho góc $\arctan\mu_k$ giữa lực và pháp tuyến của tấm ván, chứ không phải $\theta$. Trên @fig:tilt-angle-record (a), số đọc giảm xuống 19,5° trong lúc trượt, và $\tan 19{,}5° = 0{,}354$. Giá trị này không phụ thuộc vào góc nghiêng của tấm ván.

*So sánh.* Mô hình ma sát khô, @mod:dry-friction, đưa ra ba khẳng định mà bạn có thể kiểm tra. Thứ nhất, $\mu_k < \mu_s$. Bản ghi mô phỏng cho $0{,}355 \pm 0{,}016$ so với $0{,}46 \pm 0{,}01$, chênh nhau khoảng sáu lần độ bất định tổng hợp. Thứ hai, góc trượt không phụ thuộc vào khối lượng, vì $m$ triệt tiêu trong @eq:repose. Dán vài đồng xu vào mặt sau của vỏ và làm thêm mười lần đo. Hai giá trị trung bình phải khớp nhau trong khoảng $0{,}5°$, sai số chuẩn tổng hợp. Thứ ba, $\mu_k$ không phụ thuộc vào tốc độ. Lặp lại cú trượt ở 35°, nơi điện thoại trượt nhanh hơn, và so sánh hai giá trị của $\mu_k$. Nếu các giá trị của bạn không khớp, hãy xem lại tấm ván: một bề mặt bụi hay ẩm làm $\mu_s$ thay đổi giữa các lần đo.
:::

::: lab lab:coffee-filters (Tờ lọc cà phê rơi) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ giới hạn $v_t$ của các chồng từ 1 đến 5 tờ lọc cà phê lồng vào nhau. Lực cản bậc hai, @eq:terminal-speed, dự đoán $v_t \propto \sqrt{m}$, còn lực cản bậc nhất dự đoán $v_t \propto m$. Tìm xem bản ghi tuân theo định luật nào, và tìm tích $C_\mathrm{D}A$ của một tờ lọc.

*Dụng cụ.* Năm tờ lọc cà phê bằng giấy giống nhau, loại hình giỏ, đáy phẳng và thành gấp nếp. Một điện thoại quay được từ 30 khung hình mỗi giây trở lên, đặt trên giá hoặc trên chồng sách. Một thước dây, băng dính giấy và một cái cân nhà bếp. Chương trình miễn phí Tracker, hoặc chương trình bất kì cho vị trí của một điểm trong mỗi khung hình của video.

::: safety
Bạn thả các tờ lọc từ độ cao 2 m. Hãy đứng trên một chiếc ghế bậc vững chắc hoặc trên một bậc cầu thang có tay vịn, không bao giờ đứng trên ghế có bánh xe hay trên bàn. Nhờ một người thứ hai giữ ghế. Dọn trống sàn bên dưới, và bước xuống cẩn thận giữa các lần thả.
:::

*Phương pháp.*

1. Dán các vạch băng dính lên tường, cứ $\qty{0.5}{m}$ một vạch, từ sàn lên đến $\qty{2.0}{m}$. Đóng cửa sổ và tắt quạt, vì gió lùa làm thay đổi tốc độ.
2. Đặt điện thoại trên giá, cách tường khoảng $\qty{3}{m}$, với camera ở độ cao khoảng $\qty{1.5}{m}$. Khi đó camera nhìn gần như thẳng vào mét rơi cuối cùng, nơi phép phân tích lấy số liệu.
3. Cầm một tờ lọc, miệng hướng lên, đáy ở vạch 2,0 m, cách tường khoảng 10 cm. Bắt đầu quay video và thả tờ lọc ra mà không đẩy. Làm năm lần thả.
4. Lồng các tờ lọc thành chồng 2, 3, 4 và 5 tờ, và thả mỗi chồng năm lần.

Các tờ lọc giống nhau, nên một chồng $n$ tờ có khối lượng gấp $n$ lần một tờ. Phép kiểm tra hệ số góc chỉ dùng các tỉ số này. @fig:filter-fall-tracks cho thấy các quỹ đạo rơi của một lần đo mẫu.

::: figure fig:filter-fall-tracks {fig=m1-04-filter-fall-tracks width=1}
Một lần chạy mô phỏng của thí nghiệm, không phải số đo. Quỹ đạo của lần thả đầu tiên của mỗi chồng: quãng đường rơi $y$ theo thời gian, mỗi khung hình một chấm, ở 30 khung hình mỗi giây. Lúc đầu mỗi quỹ đạo cong, rồi trở thành thẳng khi chồng tờ lọc đạt tốc độ giới hạn. Các đường thẳng là đường khớp trên mét cuối cùng, bên dưới đường nét đứt. Chồng 5 tờ chạm sàn sau 0,97 s, một tờ sau 1,87 s.
:::

*Phân tích.*

1. Trong Tracker, đặt tỉ lệ theo các vạch trên tường. Đặt gốc tọa độ ở điểm thả, trục $y$ hướng xuống.
2. Theo dõi đáy của chồng tờ lọc trong mỗi khung hình, như trên @fig:filter-fall-tracks.
3. Khớp một đường thẳng với $y(t)$ trên mét cuối cùng, $y > \qty{1}{m}$. Hệ số góc của nó là tốc độ của lần thả.
4. Với mỗi chồng, lấy giá trị trung bình của năm tốc độ và sai số chuẩn của nó, tức là độ lệch chuẩn chia cho $\sqrt{5}$.

Phép khớp trên mét cuối cùng giả thiết rằng ở đó chồng tờ lọc đã đạt tốc độ giới hạn. Theo @eq:fall-tanh, tốc độ của một tờ lọc chỉ còn cách $v_t$ dưới 0,1 phần trăm từ lâu trước khi nó rơi được 1 m. Với 5 tờ, tốc độ ở 1 m bằng 98 phần trăm $v_t$, nên phép khớp cho tốc độ thấp hơn khoảng nửa phần trăm. Sai lệch này nhỏ hơn các vạch sai số, nhưng nó kéo hệ số góc của phép khớp tiếp theo xuống một chút. Để loại bỏ nó, hãy khớp toàn bộ quỹ đạo với $y = (v_t^2/g)\ln\cosh(gt/v_t)$, với $v_t$ là tham số tự do.

*Một bản ghi mẫu.* Bảng dưới đây cho bản ghi của một lần chạy mô phỏng, tính từ mô hình lực cản bậc hai với sai số ngẫu nhiên 3 phần trăm trong mỗi lần thả và 3 mm trong mỗi vị trí. Hai cột cuối cho dự đoán của hai định luật, tính từ tốc độ trung bình của một tờ lọc, $v_1$. Các tốc độ được làm tròn tới 0,01 m/s; các giá trị trung bình và sai số của chúng được tính từ các giá trị chưa làm tròn.

| $n$ | Năm tốc độ (m/s) | $v_t$ (m/s) | $\sqrt{n}\,v_1$ | $n\,v_1$ |
| --- | --- | --- | --- | --- |
| 1 | 1,12; 1,12; 1,08; 1,06; 1,12 | $1{,}097 \pm 0{,}013$ | 1,097 | 1,10 |
| 2 | 1,54; 1,54; 1,55; 1,55; 1,66 | $1{,}568 \pm 0{,}022$ | 1,551 | 2,19 |
| 3 | 1,88; 1,84; 1,88; 1,93; 1,84 | $1{,}874 \pm 0{,}016$ | 1,900 | 3,29 |
| 4 | 2,24; 2,16; 2,26; 2,11; 2,17 | $2{,}188 \pm 0{,}026$ | 2,194 | 4,39 |
| 5 | 2,50; 2,40; 2,39; 2,48; 2,43 | $2{,}441 \pm 0{,}021$ | 2,453 | 5,49 |

Nếu $v_t = K m^p$, thì $\ln v_t = p\ln m + \ln K$, một đường thẳng có hệ số góc $p$ trên trục logarit. Lực cản bậc hai cho $p = \tfrac12$, còn lực cản bậc nhất cho $p = 1$. Độ bất định của $\ln v_t$ là $\sigma_v/v_t$, khoảng 1 phần trăm. Phép khớp đường thẳng có trọng số với năm điểm, như trên @fig:filter-vt-vs-mass, cho
$$ p = 0.495 \pm 0.009, \qquad \chi^2 = 2.1 \text{ for 3 degrees of freedom}. $$

::: figure fig:filter-vt-vs-mass {fig=m1-04-filter-vt-vs-mass width=1}
Một lần chạy mô phỏng của thí nghiệm, không phải số đo. (a) Tốc độ giới hạn theo khối lượng của chồng tờ lọc trên trục logarit, từ bản ghi mẫu. Các vạch sai số, tức là sai số chuẩn của các giá trị trung bình, vào khoảng 1 phần trăm và nhỏ hơn các chấm. Đường liền là đường khớp có trọng số, với hệ số góc $0{,}495 \pm 0{,}009$. Đường nét đứt có hệ số góc 1, dự đoán của lực cản bậc nhất, đi qua điểm của một tờ lọc. (b) Phần dư: số phần trăm mà mỗi giá trị trung bình lệch khỏi đường khớp, với cùng các vạch sai số.
:::

*So sánh.* Hệ số góc $0{,}495 \pm 0{,}009$ cách $\tfrac12$ 0,6 độ bất định chuẩn và cách 1 tới 57 độ bất định chuẩn. Bản ghi mô phỏng khớp với lực cản bậc hai và loại bỏ lực cản bậc nhất. Giá trị $\chi^2 = 2{,}1$ với 3 bậc tự do cho thấy các điểm phân tán quanh đường thẳng đúng như các vạch sai số dự đoán, không hơn. Số Reynolds của một tờ lọc ở $\qty{1}{m/s}$ vào khoảng 8000, nằm trong vùng lực cản bậc hai trên @fig:reynolds-scale.

Ở bước này bạn cần khối lượng của một tờ lọc: cân mười tờ lọc cùng một gói bằng cân nhà bếp rồi chia cho mười. Trong lần chạy mô phỏng, nó là 1,0 g. Bây giờ cố định $p = \tfrac12$. Theo @eq:terminal-speed, $v_t = K\sqrt{m}$ với $K^2 = 2g/(C_\mathrm{D}\rho A)$. Giá trị trung bình có trọng số của $v_t/\sqrt{m}$, với $m$ tính bằng kilôgam, cho $K = 34{,}5 \pm 0{,}2$. Với $\rho = \qty{1.20}{kg/m^3}$, điều này cho $C_\mathrm{D}A = 2g/(\rho K^2) = 0{,}0137 \pm 0{,}0001\ \mathrm{m^2}$. Một tờ lọc có đường kính 12 cm có diện tích $A = \qty{0.0113}{m^2}$, nên $C_\mathrm{D} \approx 1{,}2$, như một cái cốc hở miệng rơi với miệng hướng lên. Cuối cùng, đếm số khung hình từ lúc thả đến lúc chạm sàn với một tờ và với bốn tờ. So sánh các thời gian này với dự đoán của Mục 4.6, 1,90 s và 1,07 s.
:::
