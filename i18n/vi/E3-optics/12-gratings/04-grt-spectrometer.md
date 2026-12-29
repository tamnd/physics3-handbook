---
title: Máy quang phổ
source: content/E3-optics/12-gratings/04-grt-spectrometer.md
source_hash: "c0b0c95e"
translator: agent
reviewed_by: ""
---

Cách tử trải các màu ra, nhưng một dải màu chưa phải là một phép đo. Máy quang phổ đặt thêm một khe trước cách tử và một camera sau cách tử. Khi đó mỗi vạch của ánh sáng thành một ảnh hẹp trên một hàng điểm ảnh. Mục này theo ánh sáng đi qua ba bộ phận đó. Ta sẽ tìm ra ba độ rộng làm nhòe một vạch, do khe, do đồng tử của camera và do các điểm ảnh. Sau đó ta đổi điểm ảnh thành bước sóng bằng cách hiệu chuẩn trên các vạch đã biết bước sóng.

## Khe, cách tử và camera

Phương trình cách tử nối một hướng tới với một hướng ra, cho mỗi bước sóng (@eq:grt-equation). Ngọn đèn phát ánh sáng theo mọi hướng, nên trước hết phải phân loại ánh sáng theo hướng. Máy quang phổ làm việc này bằng một khe hẹp, song song với các vạch của cách tử (@fig:grt-spectrometer). Khe đặt ở mặt phẳng tiêu của một thấu kính gọi là ống chuẩn trực. Khi đó mỗi điểm của khe gửi một chùm song song lên cách tử. Sau cách tử, ống kính của camera đưa mỗi hướng tới một chỗ trên cảm biến. Vậy mỗi bước sóng tạo một ảnh riêng của khe, và các ảnh này là các vạch của quang phổ.

::: figure fig:grt-spectrometer {fig=e3-12-spectrometer width=1 interactive=grt-spectrometer}
Hai máy quang phổ cách tử nhìn từ trên xuống, hình vẽ không theo tỉ lệ. (a) Một khe ở mặt phẳng tiêu của ống chuẩn trực, rồi một cách tử truyền qua. Sau đó là ống kính camera, có cảm biến ở mặt phẳng tiêu. Hai bước sóng tạo hai ảnh của khe. (b) Một camera đặt sát cách tử, nơi ánh sáng song song từ ống chuẩn trực tới vuông góc. Ánh sáng ra dưới góc $\theta_m$. Đồng tử đường kính $D$ của nó nhận ánh sáng từ một dải $W = D/\cos\theta_m$ của cách tử. Trong hình động, hãy xoay camera và mở rộng khe. Các vạch chạy ngang qua cảm biến, còn hai vạch D nhập làm một. Hình động có bốn cách tử và bốn ngọn đèn.
:::

Điện thoại có bỏ được ống chuẩn trực không? Hãy đặt khe cách cách tử một khoảng $L$, giữa chúng không có gì. Khi đó mỗi điểm của khe gửi đi một chùm phân kì, và cách tử làm thay đổi độ phân kì của chùm.

::: derivation der:grt-virtual-source (Chùm nhiễu xạ dường như đến từ đâu)
Giữ bước sóng cố định, và cho hướng tới thay đổi một góc nhỏ $\Delta\theta_\mathrm{i}$. Vế trái của @eq:grt-equation phải luôn bằng $m\lambda$, nên $d\cos\theta_m\,\Delta\theta_m = d\cos\theta_\mathrm{i}\,\Delta\theta_\mathrm{i}$. Vậy hướng ra thay đổi một góc
$$ \Delta\theta_m = \frac{\cos\theta_\mathrm{i}}{\cos\theta_m}\,\Delta\theta_\mathrm{i} . $$ {#eq:grt-slit-angle}
Giờ lấy hai tia từ cùng một điểm của khe, tới cách tử ở hai chỗ cách nhau một khoảng nhỏ $\Delta x$. Theo phương ngang chùm, chúng cách nhau $\Delta x\cos\theta_\mathrm{i}$, nên hướng của chúng lệch nhau $\Delta\theta_\mathrm{i} = \Delta x\cos\theta_\mathrm{i}/L$. Sau cách tử, chúng cách nhau $\Delta x\cos\theta_m$ theo phương ngang chùm. Kéo dài ngược lại, hai tia gặp nhau ở khoảng cách $L_\mathrm{a} = \Delta x\cos\theta_m/\Delta\theta_m$ tính từ cách tử. Thay $\Delta\theta_m$ và $\Delta\theta_\mathrm{i}$ vào:
$$ L_\mathrm{a} = L\,\frac{\cos^2\theta_m}{\cos^2\theta_\mathrm{i}} . $$ {#eq:grt-virtual-source}
:::

Vậy camera thấy mỗi màu đến từ một khoảng cách riêng. Lấy đĩa DVD được chiếu vuông góc và khe ở $L = \qty{297}{mm}$. Khi đó hai vạch D, ở $52{,}8^\circ$, dường như đến từ \qty{109}{mm}. Vạch lam của thủy ngân ở \qty{436}{nm} dường như đến từ \qty{194}{mm}, còn ánh sáng đỏ \qty{700}{nm} đến từ \qty{31}{mm}. Mỗi lần camera chỉ lấy nét được ở một khoảng cách. Với điện thoại của Chương 4, lấy nét sai một điôp làm nhòe vạch trên $\qty{2.36}{mm} \times \qty{1}{m^{-1}} = \qty{2.36e-3}{rad}$, tức 7 điểm ảnh. Đặt ống kính cách đĩa DVD \qty{1}{cm} và lấy nét vào hai vạch D. Khi đó vạch ở \qty{436}{nm} bị nhòe trên 25 điểm ảnh, còn H$\alpha$ ở \qty{656}{nm} trên 37 điểm ảnh.

Ống chuẩn trực chữa được điều này. Khi khe nằm ở mặt phẳng tiêu của nó, $L$ là vô cùng, và theo @eq:grt-virtual-source, $L_\mathrm{a}$ cũng vô cùng với mọi màu. Camera lấy nét ở vô cực khi đó vẽ mọi vạch đều sắc nét.

Kính quang phổ của A1 không có ống chuẩn trực, và nó cũng không cần (@sec:spc-dvd-lab). Ánh sáng của nó tới đĩa DVD dưới góc $45^\circ$, nên $\cos^2\theta_\mathrm{i} = 1/2$ và $L_\mathrm{a} = 2L\cos^2\theta_m$. Camera của nó nhìn gần pháp tuyến, nơi các vạch ra trong khoảng từ $-9{,}2^\circ$ tới $13{,}8^\circ$. Với $L = \qty{150}{mm}$, $L_\mathrm{a}$ nằm trong khoảng từ 283 tới \qty{300}{mm} với mọi màu. Nên chỉ một vị trí lấy nét là đủ cho tất cả.

Ở cả hai dụng cụ, chỉ một điều về khe là quan trọng. Đó là góc mà độ rộng $w$ của khe chắn khi nhìn từ cách tử. Với ống chuẩn trực tiêu cự $f_\mathrm{c}$, góc đó là $w/f_\mathrm{c}$, còn khi không có ống chuẩn trực thì là $w/L$.

## Độ rộng do khe

Sao không mở rộng khe để cho nhiều ánh sáng vào hơn? Mỗi điểm của khe gửi ánh sáng lên cách tử theo một hướng riêng. Cách tử biến mỗi hướng tới đó thành một hướng ra, nên mỗi điểm của khe tạo một ảnh riêng của vạch. Vì thế khe rộng vẽ ra vạch rộng.

::: derivation der:grt-slit-image (Ảnh của khe)
Từ mép này tới mép kia của khe, hướng tới thay đổi một góc $\Delta\theta_\mathrm{i} = w/f_\mathrm{c}$. Theo @eq:grt-slit-angle, ảnh của khe chắn góc $\Delta\theta_m = (\cos\theta_\mathrm{i}/\cos\theta_m)\,w/f_\mathrm{c}$. Giờ giữ hướng tới cố định và thay đổi bước sóng. Theo @eq:grt-dispersion, bậc quay một góc $\Delta\theta_m$ khi bước sóng thay đổi $(d\cos\theta_m/m)\,\Delta\theta_m$. Thay $\Delta\theta_m$ vào, $\cos\theta_m$ triệt tiêu. Ảnh của khe phủ khoảng bước sóng
$$ \Delta\lambda_\mathrm{s} = \frac{d\cos\theta_\mathrm{i}}{m}\,\frac{w}{f_\mathrm{c}} , $$ {#eq:grt-slit-width}
với khe có độ rộng $w$ đặt ở mặt phẳng tiêu của ống chuẩn trực tiêu cự $f_\mathrm{c}$. Khi không có ống chuẩn trực, $L$ thay cho $f_\mathrm{c}$.
:::

Hai vạch gần nhau hơn $\Delta\lambda_\mathrm{s}$ cho hai ảnh của khe chồng lên nhau, và chúng nhập làm một. Góc ra không còn trong @eq:grt-slit-width. Nên xoay camera không làm thay đổi độ rộng của vạch tính bằng nanômét. Nó chỉ thay đổi số điểm ảnh mà độ rộng đó phủ.

Kính quang phổ của A1 có khe rộng \qty{0.3}{mm} cách đĩa DVD \qty{150}{mm}, và ánh sáng tới đĩa dưới góc $\theta_\mathrm{i} = 45^\circ$ (@sec:spc-dvd-lab). Theo @eq:grt-slit-width, với $L$ thay cho $f_\mathrm{c}$, các vạch của nó rộng $\qty{740}{nm} \times 0{,}707 \times 0{,}3/150 = \qty{1.05}{nm}$. Đây chính là độ rộng khoảng \qty{1}{nm} mà A1 tìm thấy, và là lí do kính quang phổ đó không tách được hai vạch D. Một thấu kính $+3$ điôp lấy từ kính lão rẻ tiền làm được ống chuẩn trực có $f_\mathrm{c} = \qty{333}{mm}$. Khe rộng \qty{0.1}{mm} ở mặt phẳng tiêu của nó, với ánh sáng tới vuông góc, cho $\qty{740}{nm} \times 0{,}1/333 = \qty{0.222}{nm}$. Con số này nhỏ hơn nhiều so với khoảng cách \qty{0.597}{nm} giữa hai vạch D.

Khe hẹp hơn cho ít ánh sáng vào hơn, tỉ lệ với độ rộng của nó. Dưới một độ rộng nào đó, thu hẹp khe cũng không còn giúp ích, vì khi đó một độ rộng khác chiếm ưu thế. Độ rộng ấy đến từ camera.

## Đồng tử và điểm ảnh

Camera thêm vào hai độ rộng nữa. Độ rộng thứ nhất đến từ đồng tử vào của nó, tức lỗ có đường kính $D$ cho ánh sáng đi vào. Camera đặt sát cách tử. Khi đó ánh sáng rời cách tử dưới góc $\theta_m$ và đi vào đồng tử đến từ một dải cách tử rộng $W = D/\cos\theta_m$. Chỉ $N = W/d$ vạch của dải đó tham gia. Vậy theo @eq:grt-resolving, camera thấy năng suất phân giải
$$ \mathcal{R} = \frac{mD}{d\cos\theta_m} . $$ {#eq:grt-pupil-r}
Camera điện thoại của Chương 4 có $f = \qty{4.25}{mm}$ ở f/1,8, nên $D = \qty{2.36}{mm}$ (@sec:opi-camera). Trên đĩa DVD được chiếu vuông góc, hai vạch D ra ở $\theta_1 = 52{,}8^\circ$. Khi đó đồng tử thấy $W = \qty{3.90}{mm}$ của đĩa, khoảng 5270 vạch, và $\delta\lambda = \lambda/\mathcal{R} = \qty{0.112}{nm}$. Hai vạch D chỉ cần 987 vạch, tức \qty{0.73}{mm} của đĩa, và đồng tử thấy gấp năm lần như thế.

Cũng độ rộng đó suy ra được từ sự nhiễu xạ của chính đồng tử. Đồng tử đường kính $D$ làm nhòe mỗi hướng khoảng $\lambda/D$ (@sec:opi-resolution). Theo @eq:grt-dispersion, độ nhòe đó là một khoảng bước sóng $(d\cos\theta_m/m)(\lambda/D)$, chính là $\lambda/\mathcal{R}$ của @eq:grt-pupil-r. Hai cách nhìn mô tả cùng một hiệu ứng. Cách tử giới hạn ánh sáng trong một dải rộng $W$, và đồng tử là dải đó nhìn dọc theo chùm sáng.

Độ rộng thứ hai đến từ các điểm ảnh. Một điểm ảnh kích thước $p$ sau ống kính tiêu cự $f$ chắn góc $p/f$ ở gần giữa ảnh. Theo @eq:grt-dispersion, khi đó một điểm ảnh phủ
$$ \delta\lambda_\mathrm{px} = \frac{d\cos\theta_m}{m}\,\frac{p}{f} . $$ {#eq:grt-pixel}
Hai vạch chỉ hiện thành hai nếu có một điểm ảnh tối hơn nằm giữa hai đỉnh. Nên hai đỉnh phải cách nhau ít nhất hai điểm ảnh, tốt hơn là ba hay bốn. Đây là quy tắc lấy mẫu của Chương 11, hai điểm ảnh cho mỗi chu kì (@sec:fop-imaging).

Khác với độ rộng do khe, @eq:grt-pixel có chứa $\cos\theta_m$. Nên camera nhìn vào một bậc ra dưới góc lớn sẽ trải mỗi nanômét trên nhiều điểm ảnh hơn. Kính quang phổ của A1 nhìn dọc theo pháp tuyến của đĩa DVD, nơi $\cos\theta_m$ gần bằng 1. Camera xoay về bậc một của đĩa DVD được chiếu vuông góc thì được lợi thừa số $1/\cos 52{,}8^\circ = 1{,}65$.

::: example ex:grt-phone-dispersion (Máy quang phổ điện thoại, tính bằng nanômét trên điểm ảnh)
Ánh sáng tới vuông góc lên một đĩa DVD có $d = \qty{740}{nm}$. Một camera điện thoại có $f = \qty{4.25}{mm}$, f/1,8 và các điểm ảnh cách nhau \qty{1.41}{\micro m} nhìn vào bậc một của hai vạch D. Tìm bước tăng của bước sóng từ một điểm ảnh sang điểm ảnh kế tiếp, và hai vạch D cách nhau bao nhiêu điểm ảnh. So sánh với các độ rộng mà đồng tử và khe thêm vào. Khe rộng \qty{0.1}{mm}, đặt ở mặt phẳng tiêu của ống chuẩn trực \qty{333}{mm}.

*Ước lượng.* Ống kính trải khoảng 3000 điểm ảnh cho mỗi radian. Bậc nằm gần $53^\circ$, nơi độ tán sắc khoảng $1/(\qty{740}{nm} \times 0{,}6) = \qty{0.0022}{rad/nm}$. Vậy mỗi nanômét ứng với khoảng 7 điểm ảnh.

*Lời giải.* Trung bình của hai vạch D là \qty{589.29}{nm}, nên $\sin\theta_1 = 589{,}29/740 = 0{,}79634$, $\theta_1 = 52{,}78^\circ$ và $\cos\theta_1 = 0{,}6048$. Ống kính có $f/p = \qty{4.25}{mm}/\qty{1.41}{\micro m} = 3014$ điểm ảnh. Theo @eq:grt-pixel,
$$ \delta\lambda_\mathrm{px} = \frac{\qty{740}{nm} \times 0.6048}{3014} = \qty{0.1485}{nm} . $$
Hai vạch D, cách nhau \qty{0.597}{nm}, nằm cách nhau $0{,}597/0{,}1485 = 4{,}0$ điểm ảnh. Khe thêm $\qty{0.222}{nm}$, tức 1,5 điểm ảnh, còn đồng tử thêm \qty{0.112}{nm}, tức 0,75 điểm ảnh.

*Kiểm tra.* Hai vạch ra ở $\arcsin(588{,}995/740) = 52{,}7465^\circ$ và $\arcsin(589{,}592/740) = 52{,}8229^\circ$. Chúng lệch nhau $0{,}0764^\circ$, tức $\qty{1.334e-3}{rad}$, và $3014 \times \qty{1.334e-3}{rad} = 4{,}0$ điểm ảnh.
:::

Khi đó mỗi vạch trên ảnh rộng chưa tới hai điểm ảnh ở nửa chiều cao, và hai đỉnh cách nhau bốn điểm ảnh. Nên giữa chúng có một điểm ảnh tối, và hai vạch D hiện thành hai. Trong kính quang phổ của A1, chúng chỉ cách nhau khoảng 2,5 điểm ảnh, trong khi mỗi vạch rộng khoảng 4 điểm ảnh.

## Hiệu chuẩn

Ảnh cho ta điểm ảnh, nhưng ta cần bước sóng. Mối liên hệ giữa hai thứ cần bốn con số: $d$, góc của camera, tiêu cự tính bằng điểm ảnh và điểm ảnh của trục. Không con số nào được biết chính xác. Các rãnh ghi của đĩa DVD có thể lệch khỏi \qty{740}{nm} tới \qty{30}{nm} [@ecma267], và điện thoại được xoay bằng tay. Vì vậy ta xác định mối liên hệ bằng **hiệu chuẩn máy quang phổ**. Ta chụp các vạch đã biết bước sóng và khớp mối liên hệ với chúng. Đèn huỳnh quang cho năm vạch sắc nét của thủy ngân, từ \qty{404.66}{nm} tới \qty{579.07}{nm} trong không khí [@kramida2026].

A1 khớp một đường thẳng, $\lambda = \bar{\lambda} + k(x - \bar{x})$, cho camera nhìn dọc theo pháp tuyến (@eq:spc-lab-line). Với camera xoay về một bậc ra dưới góc lớn, như thế chưa đủ tốt. Gọi $\theta_\mathrm{c}$ là góc giữa trục camera và pháp tuyến của cách tử. Khi đó một điểm ảnh ở vị trí $x$, đếm dọc theo một hàng, nhìn theo hướng $\theta = \theta_\mathrm{c} + \psi$. Ở đây $\tan\psi = (x - x_0)/f$, với $x_0$ là điểm ảnh của trục và $f$ là tiêu cự tính bằng điểm ảnh. Cả thừa số $\cos\theta$ của @eq:grt-pixel lẫn độ dốc của $\tan\psi$ đều thay đổi trên khắp ảnh. Với camera ở $50^\circ$, đường thẳng qua năm vạch thủy ngân lệch khỏi chúng tới \qty{2.3}{nm}.

::: derivation der:grt-calibration (Phép hiệu chuẩn tuyến tính theo các ẩn)
Với ánh sáng tới vuông góc, bậc một của @eq:grt-equation là $\lambda = d\sin\theta$. Thay $\theta = \theta_\mathrm{c} + \psi$ và khai triển sin của một tổng:
$$ \lambda = (d\sin\theta_\mathrm{c})\cos\psi + (d\cos\theta_\mathrm{c})\sin\psi . $$ {#eq:grt-calibration}
Với mỗi vạch, $\psi$ suy ra từ điểm ảnh của nó theo $\tan\psi = (x - x_0)/f$. Lấy $x_0$ là điểm giữa của hàng, và $f$ từ tiêu cự và kích thước điểm ảnh. Khi đó hai ẩn $d\sin\theta_\mathrm{c}$ và $d\cos\theta_\mathrm{c}$ là hệ số của $\cos\psi$ và $\sin\psi$. Vậy một phép khớp bình phương tối thiểu với hai cột này tìm được chúng, giống như phép khớp một đường thẳng.
:::

Phép khớp cho ta nhiều hơn một phép hiệu chuẩn. Căn bậc hai của tổng bình phương hai hệ số là $d$, và tỉ số của chúng cho $\tan\theta_\mathrm{c}$. Nên các vạch thủy ngân cũng đo được bước rãnh của đĩa DVD, như bút laser đã làm ở @sec:grt-cd-dvd. Kết quả chính xác tới khoảng một phần trăm nếu $f$ đúng.

Các giá trị đoán cho $x_0$ và $f$ quan trọng tới đâu? Dời $x_0$ thì cộng gần như cùng một góc vào mọi $\psi$, và phép khớp hấp thụ nó thành một thay đổi của $\theta_\mathrm{c}$. Sai số của $f$ kéo giãn thang đo một chút. Phép khớp hấp thụ phần lớn sai số đó thành thay đổi của $d$ và $\theta_\mathrm{c}$. Trong mô hình của bài thực hành, $f$ sai 3 phần trăm mà năm vạch vẫn nằm trong phạm vi \qty{0.14}{nm} quanh đường khớp. Hai vạch D được đọc với sai lệch dưới \qty{0.18}{nm}. Ánh sáng lẽ ra tới vuông góc mà nghiêng $2^\circ$ cũng gây hại cỡ như vậy (@fig:grt-calibration). Nó để lại \qty{0.16}{nm} ở các vạch thủy ngân và \qty{0.20}{nm} ở hai vạch D. Ra ngoài vạch thủy ngân cuối cùng, sai số tăng lên, tới \qty{1.6}{nm} ở \qty{656}{nm}. Nên một vạch nằm xa ngoài vùng hiệu chuẩn cần thêm một vạch đã biết ở gần nó.

::: figure fig:grt-calibration {fig=e3-12-calibration width=1}
Phép hiệu chuẩn của một máy quang phổ điện thoại, tính cho đĩa DVD được chiếu vuông góc và camera xoay $50^\circ$. (a) Bước sóng theo điểm ảnh: năm vạch thủy ngân [@kramida2026], đường cong của @eq:grt-calibration, và đường thẳng khớp tốt nhất, nét đứt. (b) Phần dư của hai phép khớp tại năm vạch. Đường thẳng lệch tới \qty{2.3}{nm}. @eq:grt-calibration khớp trong phạm vi \qty{0.14}{nm}, kể cả khi $f$ sai 3 phần trăm.
:::

::: check chk:grt-spectrometer
1. Một khe rộng \qty{0.2}{mm} đặt ở mặt phẳng tiêu của ống chuẩn trực \qty{200}{mm}, trước một đĩa DVD được chiếu vuông góc. Tìm độ rộng của các vạch ở bậc một, tính bằng nanômét.
2. Góc nhìn của camera làm thay đổi độ rộng của vạch tính bằng điểm ảnh. Vì sao nó không làm thay đổi độ rộng tính bằng nanômét?
3. Một camera điện thoại ở f/2,2 có $f = \qty{4.0}{mm}$. Ở bậc một, dưới góc $52{,}8^\circ$, đồng tử của nó thấy bao nhiêu vạch của đĩa DVD?
4. Vì sao @eq:grt-calibration cần ít nhất hai vạch đã biết, và vì sao nên dùng năm vạch?
:::
