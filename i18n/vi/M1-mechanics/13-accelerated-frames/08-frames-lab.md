---
title: Thực hành
source: content/M1-mechanics/13-accelerated-frames/08-frames-lab.md
source_hash: "79e9fff8"
translator: agent:m1ch13
reviewed_by: ""
---

Chương này có hai bài thực hành. Trong bài thứ nhất, bạn lăn một viên bi qua trục của một bàn xoay và quay phim nó từ mặt đất và từ bàn xoay. Đường đi của nó thẳng trong hệ quy chiếu này và cong trong hệ quy chiếu kia, và bạn đo độ cong để so với lực Coriolis. Trong bài thứ hai, bạn đọc các phép thử nguyên lí tương đương đã công bố và tìm xem chúng đã tiến bộ nhanh đến đâu.

::: lab lab:rotating-marble (Một viên bi nhìn từ bàn xoay) {kind=home kit=phone}
*Mục tiêu.* Quay phim một chuyển động trong hai hệ quy chiếu: hệ quy chiếu của căn phòng và hệ quy chiếu của một bàn xoay. Đo độ cong của đường đi trong hệ quy chiếu quay và so sánh nó với $2\Omega/v$, giá trị mà lực Coriolis cho ở gần trục. Sau đó đo gia tốc li tâm $\Omega^2 r$ bằng các cảm biến của một điện thoại.

*Dụng cụ.* Một bàn xoay đặt trên bàn ăn, loại mâm xoay, rộng khoảng 30 cm. Một tấm nhựa acrylic trong suốt, dày ít nhất 4 mm và rộng hơn bàn xoay khoảng 20 cm: tấm vuông 50 cm cho một bàn xoay 30 cm. Hai chồng sách cao bằng nhau, 20 đến 25 cm, để đỡ tấm nhựa. Một viên bi thủy tinh. Hai điện thoại: điện thoại A quay được 120 hình mỗi giây trở lên, và điện thoại B có thể là bất kì điện thoại nào, đặt trên một giá hoặc một chồng sách. Băng dính, một bút dạ và một cái thước. Phần mềm miễn phí Tracker, hoặc bất kì phần mềm nào cho vị trí của một điểm trong từng hình của video. Ứng dụng miễn phí phyphox cho phần thứ hai.

*Bố trí.* @fig:marble-turntable-setup vẽ cách bố trí.

1. Đặt bàn xoay trên một mặt bàn nằm ngang. Đặt hai chồng sách ở hai bên của nó, và đặt tấm nhựa lên trên chúng, phía trên bàn xoay. Tấm nhựa không chạm vào bàn xoay và không quay. Kiểm tra bằng một viên bi rằng tấm nhựa nằm ngang: viên bi phải nằm yên ở chỗ bạn đặt nó.
2. Dán các mép của tấm nhựa vào các chồng sách.
3. Đặt điện thoại A lên bàn xoay, úp màn hình xuống, với camera chính ở gần tâm và nhìn lên qua tấm nhựa. Dán chặt nó.
4. Vẽ một dấu chữ thập nhỏ trên tấm nhựa, phía trên trục của bàn xoay. Bắt đầu quay video trên điện thoại A và xoay bàn xoay bằng tay. Dời dấu chữ thập cho đến khi nó đứng yên trong video, trong khi căn phòng quay quanh nó. Khi đó dấu chữ thập nằm trên trục.
5. Vẽ hai chấm cách nhau 10,0 cm trên tấm nhựa, gần dấu chữ thập, để đặt thang đo.
6. Dán một mẩu băng dính lên mép bàn xoay, ở chỗ điện thoại B nhìn thấy được. Đặt điện thoại B lên giá của nó, cao khoảng 60 cm phía trên tấm nhựa, nhìn xuống dấu chữ thập.

::: figure fig:marble-turntable-setup {fig=m1-13-marble-turntable-setup width=1.0}
Cách bố trí bài thực hành, nhìn từ bên cạnh. Một tấm nhựa trong suốt nằm trên hai chồng sách phía trên một bàn xoay, và nó không quay. Điện thoại A nằm trên bàn xoay, úp màn hình xuống, và quay phim lên qua tấm nhựa: nó thấy chuyển động trong hệ quy chiếu của bàn xoay. Điện thoại B trên một giá nhìn xuống: nó thấy chuyển động trong hệ quy chiếu của căn phòng. Một viên bi lăn trên tấm nhựa qua dấu chữ thập phía trên trục.
:::

*Cách làm.*

1. Bắt đầu quay video trên cả hai điện thoại. Xoay bàn xoay ngược chiều kim đồng hồ khi nhìn từ trên xuống, bằng một cú đẩy của bàn tay, khoảng một vòng trong 2,5 đến 6 s. Để nó tự quay.
2. Lăn viên bi qua tấm nhựa với khoảng 0,3 m/s, nhắm vào dấu chữ thập. Giữ lại những lần lăn mà nó đi qua cách dấu chữ thập không quá 3 mm.
3. Dừng quay video. Ghi lại lần lăn nào của điện thoại A đi với lần lăn nào của điện thoại B.
4. Làm lại năm lần trở lên, với những tốc độ quay khác nhau và những tốc độ khác nhau của viên bi.

*Xử lí số liệu.*

1. Trong video của điện thoại B, tìm thời gian của 3 vòng quay của dấu băng dính từ số thứ tự của các hình. Tốc độ quay là $\Omega = 3 \times 2\pi$ chia cho thời gian đó. Theo dõi viên bi trên 20 cm có tâm ở dấu chữ thập, và khớp một đường thẳng với $x(t)$ để có tốc độ $v$ của nó.
2. Camera của điện thoại A nhìn lên, nên video của nó là một ảnh qua gương. Lật nó trái sang phải trong Tracker trước khi bạn theo dõi viên bi. Khi đó bàn xoay cũng quay ngược chiều kim đồng hồ trong video.
3. Trong video của điện thoại A, đặt thang đo theo hai chấm và đặt tốc độ ghi hình là 120 hình mỗi giây. Theo dõi viên bi khi nó ở cách dấu chữ thập không quá 4 cm.
4. Đưa các điểm vào một bảng tính. Xoay các trục sao cho đường nối từ điểm đầu tới điểm cuối nằm dọc theo $x'$, và khớp parabol $y' = c_0 + c_1x' + c_2x'^2$, bằng hàm LINEST hoặc phép khớp của phần mềm của bạn. Độ cong của đường đi là $\kappa = 2|c_2|$, và phần mềm cho độ bất định của nó.
5. So sánh $\kappa$ với $2\Omega/v$ cho mỗi lần lăn. Tìm tỉ số và độ bất định của nó.

Ở gần trục, lực quán tính li tâm nhỏ, vì nó tăng theo khoảng cách tới trục. Lực Coriolis có độ lớn $2\Omega v$, vuông góc với đường đi. Một đường đi có độ cong $\kappa$ với tốc độ $v$ có gia tốc $\kappa v^2$ theo phương ngang qua nó. Vì thế ở gần trục

$$ \kappa = \frac{2\Omega}{v}. $$ {#eq:marble-curvature}

@fig:marble-turntable-paths vẽ lần lăn 4 của bộ số liệu mẫu mô phỏng dưới đây trong hai hệ quy chiếu. @fig:marble-coriolis-balance vẽ hai lực quán tính ở gần trục cho lần lăn này.

::: figure fig:marble-turntable-paths {fig=m1-13-marble-turntable-paths width=1.0}
Lần lăn 4 của bộ số liệu mẫu mô phỏng: bàn xoay quay ngược chiều kim đồng hồ với 1,92 rad/s, và viên bi lăn với 0,28 m/s. (a) Trong hệ quy chiếu của căn phòng, từ điện thoại B, viên bi chuyển động trên một đường thẳng, mỗi 1/30 s một chấm. (b) Trong hệ quy chiếu của bàn xoay, từ điện thoại A, sau khi lật ảnh, cùng các chấm đó nằm trên một đường cong rẽ sang phải. Đĩa xám là cửa sổ, trong phạm vi 4 cm quanh trục, và đường cong nét đứt là parabol đã khớp.
:::

::: figure fig:marble-coriolis-balance {fig=m1-13-marble-coriolis-balance width=1.0 alt="Một lần lăn mô phỏng, không phải một phép đo. Hai hình. Bên trái: hệ quy chiếu của bàn xoay nhìn từ trên xuống, với một dấu chữ thập ở trục, một đĩa xám bán kính 4 xentimét quanh trục và một mũi tên cong Omega, ngược chiều kim đồng hồ. Đường đi của viên bi đi qua trục từ trái sang phải và rẽ sang phải, theo chiều kim đồng hồ. Ở trục, vận tốc v hướng sang phải, gia tốc Coriolis 2 Omega v hướng xuống, vuông góc với nó, về phía tâm của đường tròn của đường đi, và một đường nét đứt dài 1 chia cho kappa, bằng v chia cho 2 Omega, 7,3 xentimét, nối chúng. Bên phải: đồ thị các gia tốc theo khoảng cách đến trục, từ 0 đến 4 xentimét. Gia tốc Coriolis là một đường nằm ngang ở 1,08 mét trên giây bình phương; gia tốc li tâm, Omega bình phương r, tăng từ 0 đến 0,15."}
Lần lăn 4 của bộ số liệu mẫu mô phỏng, với $\Omega = \qty{1.92}{rad/s}$ và $v = \qty{0.28}{m/s}$, trong hệ quy chiếu của bàn xoay. (a) Gia tốc Coriolis $2\Omega v$ vuông góc với vận tốc. Nó chỉ về tâm của đường tròn của đường đi, ở khoảng cách $1/\kappa = v/2\Omega = \qty{7.3}{cm}$. (b) Trong cửa sổ, gia tốc Coriolis bằng \qty{1.08}{m/s^2}. Gia tốc li tâm $\Omega^2 r$ tăng từ 0 ở trục đến \qty{0.15}{m/s^2} ở \qty{4}{cm}. Vì thế ở gần trục, lực Coriolis làm cong đường đi.
:::

*Một bộ số liệu mẫu.* Bảng cho năm lần lăn. Số liệu được tính từ một mô hình của những lần lăn như vậy; nó không phải là một phép đo. Trong mô hình, viên bi lăn trên một đường thẳng và chậm dần với $\qty{0.02}{m/s^2}$. Máy quay phim với 120 hình mỗi giây, với sai số 1 mm ở mỗi vị trí. Mỗi độ bất định là một độ bất định chuẩn. Tỉ số được tính trước khi làm tròn, nên nó có thể khác tỉ số của các giá trị in trong bảng 0,01.

| Lần | $\Omega$ (rad/s) | $v$ (m/s) | $\kappa$ (1/m) | $2\Omega/v$ (1/m) | Tỉ số |
| --- | --- | --- | --- | --- | --- |
| 1 | 1,07 | 0,26 | $8{,}2 \pm 0{,}8$ | 8,2 | 0,99 |
| 2 | 1,38 | 0,31 | $9{,}6 \pm 0{,}9$ | 8,9 | 1,07 |
| 3 | 1,62 | 0,36 | $8{,}3 \pm 0{,}7$ | 9,0 | 0,93 |
| 4 | 1,92 | 0,28 | $14{,}4 \pm 0{,}7$ | 13,7 | 1,05 |
| 5 | 2,17 | 0,39 | $11{,}8 \pm 0{,}9$ | 11,1 | 1,06 |

Các tỉ số phân tán quanh 1 cỡ bằng độ bất định của chúng, gần 0,08. Trung bình của chúng, với trọng số của mỗi lần lăn bằng nghịch đảo bình phương độ bất định của nó, là $1{,}02 \pm 0{,}03$. @fig:marble-curvature-results (a) vẽ $\kappa$ theo $2\Omega/v$. Các điểm nằm trên đường thẳng có hệ số góc 1, nên số liệu mô phỏng phù hợp với lực Coriolis: độ cong tăng theo tốc độ quay và giảm theo tốc độ của viên bi, đúng như @eq:marble-curvature nói.

Phép khớp một parabol trong phạm vi 4 cm quanh trục không chính xác. Đường đi không phải là một parabol, và lực quán tính li tâm và sự chậm dần của viên bi làm nó cong thêm một chút. Mô hình cho độ lệch hệ thống từ $+2$ đến $+5$ phần trăm với những lần lăn này, trung bình 3 phần trăm. Khi khử độ lệch đó, tỉ số trung bình là $0{,}99 \pm 0{,}03$.

::: figure fig:marble-curvature-results {fig=m1-13-marble-curvature-results width=1.0}
(a) Độ cong $\kappa$ của đường đi trong hệ quy chiếu của bàn xoay theo $2\Omega/v$, cho năm lần lăn của bộ số liệu mẫu mô phỏng, với các thanh sai số bằng một độ bất định chuẩn. Đường thẳng có hệ số góc 1. (b) Gia tốc li tâm từ phyphox theo $\Omega^2$, với điện thoại A cách trục 0,12 m. Đường thẳng khớp qua gốc tọa độ có hệ số góc $r = 0{,}122 \pm 0{,}001$ m.
:::

*Gia tốc li tâm.* Điện thoại A không thể vừa quay phim vừa chạy phyphox, nên hãy đo gia tốc li tâm trong những lần quay riêng. Đặt điện thoại A ngửa mặt lên trên bàn xoay với điểm giữa của nó cách trục 0,12 m, và dán chặt nó. @fig:phone-turntable-tilt vẽ cách bố trí này. Bắt đầu thí nghiệm "Centripetal acceleration" (gia tốc hướng tâm) của phyphox. Nó lấy tốc độ quay từ con quay hồi chuyển và gia tốc hướng về trục từ gia tốc kế. Xoay bàn xoay với năm tốc độ đều, mỗi tốc độ vài vòng. Một độ nghiêng nhỏ của bàn xoay làm số chỉ dao động một lần mỗi vòng, nên hãy lấy trung bình trên những vòng trọn vẹn. Vẽ gia tốc theo $\Omega^2$, như trong @fig:marble-curvature-results (b), và khớp một đường thẳng qua gốc tọa độ. Hệ số góc của nó là khoảng cách $r$ từ cảm biến tới trục. Trong bộ số liệu mẫu mô phỏng, các tốc độ quay từ 0,80 đến 2,40 rad/s, các gia tốc từ 0,074 đến 0,698 m/s², và hệ số góc là $r = 0{,}122 \pm 0{,}001$ m. Giá trị này phù hợp với 0,12 m đo bằng thước: gia tốc kế không nhất thiết nằm ở giữa điện thoại.

::: figure fig:phone-turntable-tilt {fig=m1-13-phone-turntable-tilt width=1.0 alt="Hai hình. Bên trái: một bàn xoay nhìn từ trên xuống, với một dấu chữ thập ở trục và một mũi tên cong Omega, ngược chiều kim đồng hồ. Điện thoại A nằm trên đó với điểm giữa của nó ở r bằng 0,12 mét tính từ trục; một mũi tên từ điểm giữa của điện thoại chỉ về trục, Omega bình phương r. Bên phải: một mặt cắt qua trục của một bàn xoay bị nghiêng, với độ nghiêng alpha vẽ lớn hơn thực tế rất nhiều, thấp xuống về bên phải. Điện thoại ở phía thấp cho một mũi tên dài hướng về trục, Omega bình phương r cộng g sin alpha; cũng điện thoại đó nửa vòng sau, vẽ nét đứt ở phía cao, cho một mũi tên ngắn, Omega bình phương r trừ g sin alpha."}
Điện thoại A trên bàn xoay. (a) Nhìn từ trên xuống, đúng tỉ lệ. Điểm giữa của điện thoại cách trục 0,12 m. Con quay hồi chuyển cho $\Omega$, và gia tốc kế cho $\Omega^2 r$ hướng về trục. (b) Mặt cắt qua trục của một bàn xoay bị nghiêng. Độ nghiêng $\alpha$ được vẽ lớn hơn rất nhiều so với thực tế. Ở phía thấp, điện thoại chỉ $\Omega^2 r + g\sin\alpha$ hướng về trục. Nửa vòng sau, ở phía cao, nó chỉ $\Omega^2 r - g\sin\alpha$. Trung bình trên những vòng trọn vẹn là $\Omega^2 r$.
:::

*Số liệu của bạn.* Lập bảng các lần lăn của bạn. Các tỉ số của bạn có phân tán quanh 1 trong phạm vi độ bất định của chúng không? Nếu mọi tỉ số của bạn đều lớn hơn 1, hãy xem lại cửa sổ: một cửa sổ lớn hơn cho độ lệch hệ thống lớn hơn. Nếu các đường đi của bạn hoàn toàn không cong, hãy kiểm tra xem tấm nhựa có chạm vào bàn xoay không. Lưu ý rằng viên bi phải lăn trên tấm nhựa chứ không phải trên chính bàn xoay. Một quả cầu lăn trên một mặt bàn đang quay bị ma sát của mặt bàn đẩy, và nó chuyển động trên những đường tròn với tốc độ góc chỉ $2\Omega/7$ trong hệ quy chiếu của căn phòng. Đó là một chuyển động khác, và không phải chuyển động của bài thực hành này.

::: safety
Xoay bàn xoay chậm, một vòng trong 2,5 s hoặc chậm hơn, và không bao giờ dùng động cơ. Dán chặt cả hai điện thoại, để chúng không thể văng ra. Dán các mép của tấm nhựa, và kiểm tra rằng các chồng sách đứng vững và không thể trượt. Để viên bi xa tầm tay trẻ nhỏ, vì các em có thể nuốt nó.
:::
:::

::: lab lab:equivalence-tests (Các phép thử nguyên lí tương đương) {kind=data data=equivalence-tests}
*Mục tiêu.* Đọc các phép thử nguyên lí tương đương yếu đã công bố, từ Newton đến MICROSCOPE. Tìm xem giới hạn của $\eta$ đã được cải thiện nhanh đến đâu, và có phép thử nào tìm thấy một sự khác biệt trong sự rơi tự do của hai chất hay không.

*Số liệu.* Bộ số liệu `equivalence-tests` có một hàng cho mỗi phép thử trong tám phép thử. Một hàng cho biết năm, nguồn, phương pháp, hai vật, và hoặc giá trị $\eta$ đo được với độ bất định chuẩn $\sigma$ của nó, hoặc chỉ một giới hạn. Các giá trị lấy từ chính các bài báo và từ bài tổng quan của Will [@will2014]. Chúng là các dữ kiện, và bộ số liệu trích dẫn từng nguồn. Như trong @fig:equivalence-tests, giới hạn của một phép thử có đo $\eta$ là $|\eta| + 2\sigma$.

| Năm | Phép thử | $\eta$ | $\sigma$ | Giới hạn |
| --- | --- | --- | --- | --- |
| 1687 | Newton, các con lắc | | | $1 \times 10^{-3}$ |
| 1922 | Eötvös, Pekár và Fekete | | | $5 \times 10^{-9}$ |
| 1964 | Roll, Krotkov và Dicke | $1{,}3 \times 10^{-11}$ | $1{,}0 \times 10^{-11}$ | $3{,}3 \times 10^{-11}$ |
| 1972 | Braginsky và Panov | | | $9 \times 10^{-13}$ |
| 2008 | Eöt-Wash | $3 \times 10^{-14}$ | $1{,}8 \times 10^{-13}$ | $3{,}9 \times 10^{-13}$ |
| 2012 | Đo khoảng cách Mặt Trăng bằng laser | $-8 \times 10^{-14}$ | $1{,}3 \times 10^{-13}$ | $3{,}4 \times 10^{-13}$ |
| 2017 | MICROSCOPE, kết quả đầu tiên | $-1 \times 10^{-15}$ | $1{,}3 \times 10^{-14}$ | $2{,}7 \times 10^{-14}$ |
| 2022 | MICROSCOPE, kết quả cuối cùng | $-1{,}5 \times 10^{-15}$ | $2{,}7 \times 10^{-15}$ | $6{,}9 \times 10^{-15}$ |

*Xử lí số liệu.*

1. Với năm phép thử có đo $\eta$, tính độ lệch chuẩn hóa $\eta/\sigma$. Một phép thử tìm thấy một sự khác biệt thật sẽ cho độ lệch chuẩn hóa xa không, quá 2 hoặc 3.
2. Lấy lôgarit $\log_{10}$ của mỗi giới hạn. Khớp một đường thẳng với nó theo năm, từ 1922 đến 2022. Phép thử của Newton thuộc loại khác, nên hãy bỏ nó ra.
3. Từ độ dốc, tìm xem giới hạn đã giảm bao nhiêu bậc độ lớn mỗi thập kỉ, kèm độ bất định của phép khớp.
4. Xem các phần dư của phép khớp. Những phép thử nào nằm xa đường thẳng?

*Kết quả.* Các độ lệch chuẩn hóa là 1,3 cho Roll, Krotkov và Dicke, 0,17 cho Eöt-Wash, $-0{,}62$ cho phép đo khoảng cách Mặt Trăng bằng laser, và $-0{,}08$ và $-0{,}56$ cho hai kết quả của MICROSCOPE. Không có giá trị nào quá 2, nên không phép thử nào tìm thấy sự khác biệt. @fig:equivalence-pulls (b) vẽ chúng. Phép khớp cho hệ số góc $-0{,}051 \pm 0{,}007$ theo $\log_{10}$ mỗi năm: giới hạn đã giảm $0{,}51 \pm 0{,}07$ bậc độ lớn mỗi thập kỉ, khoảng 3 lần mỗi thập kỉ trong suốt một thế kỉ. Các phần dư phân tán khoảng nửa bậc độ lớn. Braginsky và Panov nằm thấp hơn đường thẳng một bậc độ lớn, còn Eöt-Wash năm 2008 và phép đo khoảng cách Mặt Trăng bằng laser năm 2012 nằm phía trên nó. @fig:equivalence-pulls (a) vẽ phép khớp. Một giới hạn không có thanh sai số, nên phép khớp cho mỗi phép thử cùng một trọng số, và độ bất định của hệ số góc là do độ phân tán của các phần dư.

::: figure fig:equivalence-pulls {fig=m1-13-equivalence-pulls width=1.0}
(a) Giới hạn của $|\eta|$ theo năm, trên thang logarit, từ 1922 đến 2022, với đường thẳng đã khớp. Hệ số góc của nó là $-0{,}51 \pm 0{,}07$ bậc độ lớn mỗi thập kỉ. (b) Độ lệch chuẩn hóa $\eta/\sigma$ của năm phép thử có đo $\eta$, với dải từ $-2$ đến $2$ được tô. Cả năm đều nằm trong dải.
:::

*Điều còn ngờ.* Các giới hạn không cùng một loại. Một số bài báo cho một giới hạn ở khoảng 95 phần trăm, còn các bài khác cho $\eta$ và $\sigma$, và giới hạn $|\eta| + 2\sigma$ của chúng ta chỉ gần đúng với loại thứ nhất. Các phép thử năm 1922 và năm 1972 chỉ cho một giới hạn, không có độ bất định được nêu. Các phép thử so sánh những cặp chất khác nhau, và một lí thuyết vi phạm nguyên lí tương đương có thể tác dụng lên cặp này mà không tác dụng lên cặp khác. Phép đo khoảng cách Mặt Trăng bằng laser thử sự rơi của Trái Đất và Mặt Trăng, hai vật khác nhau cả về năng lượng hấp dẫn của chúng. Một đường thẳng qua bảy phép thử trong một thế kỉ là một sự mô tả, không phải một định luật: bước tiếp theo phụ thuộc vào các vệ tinh mới, và không ai nói được khi nào chúng sẽ bay.
:::
