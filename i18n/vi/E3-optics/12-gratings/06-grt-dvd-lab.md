---
title: "Thực hành: máy quang phổ bằng đĩa DVD"
source: content/E3-optics/12-gratings/06-grt-dvd-lab.md
source_hash: "d954af26"
translator: agent
reviewed_by: ""
---

Rốt cuộc, một mảnh đĩa DVD và một chiếc điện thoại có tách được hai vạch D không? @sec:grt-spectrometer trả lời là có, nếu khe hẹp, ánh sáng được làm cho song song, và camera nhìn vào một bậc ra dưới góc lớn. Bài thực hành này dựng một máy quang phổ như thế. Nó khác kính quang phổ của A1 ở bốn điểm (@sec:spc-dvd-lab). Một mắt kính lão làm cho ánh sáng song song, để mọi màu cùng nét một lúc. Khe chỉ rộng bằng một phần ba. Ánh sáng tới đĩa DVD theo phương vuông góc, và điện thoại xoay đi để bắt bậc một. Phép hiệu chuẩn dùng @eq:grt-calibration thay cho một đường thẳng.

## Thiết kế

Các con số của @ex:grt-phone-dispersion quyết định thiết kế. Ống chuẩn trực là một mắt của chiếc kính lão rẻ tiền $+3$ điôp, có $f_\mathrm{c} = \qty{333}{mm}$. Nó đặt ngay trước đĩa DVD, còn khe nằm ở mặt phẳng tiêu của nó. Khi đó, theo @eq:grt-slit-width, một khe rộng \qty{0.1}{mm} cho các vạch rộng $\qty{740}{nm} \times 0{,}1/333 = \qty{0.222}{nm}$. Kính ghi từ $+2{,}75$ tới $+3{,}25$ điôp cho 0,20 tới \qty{0.24}{nm}, tốt không kém. Không cần biết tiêu cự, vì ta đặt khe bằng cách trượt nó cho tới khi các vạch nét.

Khe nằm ở đầu một ống bìa đen, ống này trượt bên trong một ống thứ hai. Mỗi ống được cuộn theo cạnh dài của một tờ A4, nên dài \qty{297}{mm}. Ghép lại, chúng cho phép đặt khe ở bất kì đâu, cách thấu kính từ khoảng 300 tới \qty{550}{mm}. Khe phải nằm chính xác tới mức nào? Nếu khe lệch khỏi mặt phẳng tiêu \qty{5}{mm}, các chùm tia dường như đến từ, hoặc hội tụ về, một điểm cách $f_\mathrm{c}^2/\qty{5}{mm} = \qty{22}{m}$. Theo @eq:grt-virtual-source, với hai vạch D điểm đó cách \qty{8}{m}. Camera đã lấy nét ở vô cực nên làm nhòe chúng chưa tới một điểm ảnh. Thấu kính đơn còn một nhược điểm nữa: tiêu cự của nó phụ thuộc vào màu. Với thấu kính nhựa, khi khe đặt đúng cho hai vạch D, mặt phẳng tiêu của \qty{405}{nm} gần hơn khoảng \qty{9}{mm}. Mặt phẳng tiêu của \qty{656}{nm} thì xa hơn \qty{2}{mm}. Tính theo cách trên, các vạch này nhòe 0,9 và 0,5 điểm ảnh. Vậy mọi vạch vẫn nét trong phạm vi một điểm ảnh.

Camera nhìn lệch $\theta_\mathrm{c} = 50^\circ$ so với pháp tuyến của đĩa DVD. Điện thoại của Chương 4 thu ánh sáng trong $33{,}8^\circ$ ở mỗi bên trục của nó, nên ảnh phủ các hướng từ $16^\circ$ tới $84^\circ$. Bậc một của đĩa DVD trải từ $32{,}7^\circ$ ở \qty{400}{nm} tới $71{,}1^\circ$ ở \qty{700}{nm}. Vậy cả quang phổ nhìn thấy nằm gọn trong một bức ảnh. Hai vạch D rơi vào $52{,}8^\circ$, gần giữa ảnh.

Không bậc nào khác làm hỏng bức ảnh. Với ánh sáng tới vuông góc, bậc hai cần $\lambda \le d/2 = \qty{370}{nm}$, tức là trong vùng tử ngoại. Bậc không đi thẳng dọc theo ống, lệch $50^\circ$ so với trục camera và nằm ngoài trường nhìn của nó. Gần hai vạch D, mỗi điểm ảnh phủ \qty{0.15}{nm}, và hai vạch cách nhau 4 điểm ảnh.

::: figure fig:grt-lab-setup {fig=e3-12-lab-setup width=1}
Máy quang phổ bằng đĩa DVD của bài thực hành nhìn từ trên xuống, vẽ theo tỉ lệ trừ khe. Khe rộng \qty{0.1}{mm} đóng đầu xa của ống trong, ống này trượt trong ống ngoài. Mắt kính lão và mảnh đĩa DVD đóng đầu gần của ống ngoài. Khe nằm ở mặt phẳng tiêu của thấu kính, cách nó \qty{333}{mm}. Điện thoại tựa lên đầu ống, xoay $50^\circ$ so với trục của hai ống. Ống kính của nó cách đĩa DVD từ 1 tới \qty{1.5}{cm}. Hình nhỏ vẽ đầu này phóng to bốn lần. Bậc một xòe ra từ $32{,}7^\circ$ ở \qty{400}{nm} tới $71{,}1^\circ$ ở \qty{700}{nm}, nằm trong trường nhìn tô đậm của camera.
:::

Ống chuẩn trực chiếu sáng đĩa DVD qua một tấm chắn có lỗ đường kính \qty{2.5}{cm}. Đồng tử có đường kính \qty{2.36}{mm} thấy \qty{3.9}{mm} của đĩa DVD ở bậc một (@sec:grt-spectrometer). Như vậy là khoảng 5300 vạch, gấp hơn năm lần 987 vạch mà hai vạch D cần. Vậy cách tử không phải là giới hạn, khe mới là giới hạn. Mỗi màu tới đồng tử từ một dải riêng của đĩa DVD. Hãy đặt ống kính điện thoại cách đĩa DVD từ 1 tới \qty{1.5}{cm}. Khi đó các dải của mọi màu từ \qty{405}{nm} tới \qty{656}{nm} cách điểm camera nhắm tới không quá khoảng \qty{10}{mm}. Nên chúng đều lọt qua lỗ. Ngay cả ở \qty{1.5}{cm}, lỗ vẫn cho mọi màu tới khoảng \qty{670}{nm} đi qua.

## Nguồn sáng natri nào?

Bài thực hành cần ánh sáng có hai vạch D. Ở nhà có ba nguồn an toàn. Nguồn thứ nhất là ánh sáng Mặt Trời, tán xạ trên một tờ giấy trắng dưới nắng. Các vạch D tối của nó nằm ở đúng bước sóng của các vạch sáng của đèn (@sec:grt-lines). Qua máy quang phổ này, chúng lõm xuống tới khoảng 0,71 và 0,76 của dải sáng xung quanh. Nguồn thứ hai là đèn đường natri áp suất thấp, nếu gần bạn còn một ngọn đang sáng. Đèn này có màu vàng đậm, gần như không có màu nào khác. Đèn áp suất cao có màu trắng ánh vàng, cho một dải rộng và không có cặp vạch đôi. Nguồn thứ ba là một nhúm muối ăn trong ngọn lửa ga. Chỉ người lớn được làm việc này, và chỉ để biểu diễn, với muối dính trên một que gỗ ướt hơ trong lửa.

## Bài thực hành

::: lab lab:grt-dvd-spectrometer (Máy quang phổ bằng đĩa DVD tách được hai vạch D) {kind=home kit=phone}
*Mục tiêu.* Dựng một máy quang phổ từ một đĩa DVD, một mắt kính lão, hai ống bìa đen và một chiếc điện thoại. Hiệu chuẩn nó trên năm vạch thủy ngân và đo bước rãnh của đĩa DVD. Rồi tách hai vạch D của natri trong ánh sáng Mặt Trời.

*Dụng cụ.* Một điện thoại có ứng dụng ảnh hiển thị tiêu cự của ống kính. Một đĩa DVD ghi được mà bạn không còn cần. Một chiếc kính lão rẻ tiền $+3$ điôp, nhưng kính từ $+2{,}75$ tới $+3{,}25$ điôp cũng được. Hai tờ bìa đen khổ A4, một mẩu bìa, băng dính đen và kéo. Hai lưỡi dao cạo mới, loại chỉ có một cạnh sắc và có sống kim loại, cùng một dải giấy in. Một thước đo góc. Một đèn huỳnh quang compact hoặc một bóng đèn tuýp huỳnh quang trong máng đèn của nó. Một tờ giấy trắng dưới nắng. Một trình sửa ảnh cho thấy vị trí của con trỏ theo điểm ảnh, và một bảng tính.

*Lắp đặt.*

1. Làm một cách tử trong suốt rộng khoảng \qty{4}{cm} từ đĩa DVD, như ở A1. Tách hai lớp nhựa và bóc màng chất nhuộm hoặc kim loại ra bằng băng dính (@lab:spc-dvd-spectroscope). Đánh dấu trên nó hướng của các rãnh ghi, chạy dọc theo các vòng tròn của đĩa.
2. Tháo một mắt ra khỏi kính. Cuộn một tờ bìa theo cạnh dài thành một ống vừa khít mắt kính, và dán lại. Đẩy mắt kính vào một đầu của ống ngoài này và dán cố định. Bịt đầu phía trước mắt kính bằng bìa có một lỗ tròn đường kính \qty{2.5}{cm} ở giữa.
3. Cuộn tờ bìa thứ hai theo cạnh dài thành một ống trượt khít bên trong ống thứ nhất. Bịt một đầu của ống trong này bằng bìa có một lỗ đường kính \qty{1}{cm}.
4. Làm khe ngang qua lỗ này. Chỉ cầm lưỡi dao cạo ở sống kim loại. Đặt một lưỡi dao lên lỗ, mép sắc hướng vào giữa, và dán chặt. Đặt dải giấy in áp vào mép của nó, rồi đặt lưỡi thứ hai áp vào giấy, sao cho hai mép song song. Dán lưỡi thứ hai, rồi rút giấy ra. Giấy in dày khoảng \qty{0.1}{mm}, nên khe hở cũng rộng chừng ấy.
5. Dán cách tử lên lỗ ở đầu có mắt kính, với các rãnh ghi song song với khe. Lồng đầu hở của ống trong vào ống ngoài, sao cho khe cách mắt kính khoảng \qty{330}{mm}.
6. Đọc tiêu cự của ống kính trong phần thông tin của ảnh, và chiều rộng của ảnh tính bằng điểm ảnh. Tìm kích thước một điểm ảnh từ thông số kĩ thuật của điện thoại, hoặc như ở Chương 3 (@sec:lns-torch-lab). Chia tiêu cự cho kích thước điểm ảnh để được $f$, tức tiêu cự tính bằng điểm ảnh. Với điện thoại của Chương 4, $f$ bằng 3014. Điểm ảnh của trục $x_0$ là điểm giữa của hàng.
7. Tắt đèn flash và HDR, và đặt mức thu phóng 1×. Hướng camera vào một vật ở xa, chẳng hạn một tòa nhà bên kia đường, và khóa tiêu điểm ở đó. Nếu ứng dụng có chế độ chỉnh tay, bạn có thể đặt tiêu điểm ở vô cực thay cho cách này. Từ giờ trở đi, giữ nguyên tiêu điểm đã khóa.
8. Dùng thước đo góc đặt trục camera lệch $50^\circ$ so với trục của hai ống, nhắm vào giữa lỗ. Tựa cạnh điện thoại lên đầu ống ngoài, ở phía các màu tỏa ra. Khi đó ống kính của nó cách cách tử từ 1 tới \qty{1.5}{cm}. Ảnh phải cho thấy quang phổ từ tím tới đỏ. Dán điện thoại vào ống để nó không xê dịch giữa các lần chụp.

*Các bước.*

1. Hướng thẳng hai ống về phía đèn huỳnh quang, với khe cách đèn khoảng \qty{0.3}{m}. Quang phổ chạy ngang qua ảnh, với các vạch trên những dải rộng (@fig:grt-lab-mercury). Xoay ống trong quanh trục của nó cho tới khi các vạch vuông góc với cạnh dài của ảnh. Rồi trượt nó ra hoặc vào cho tới khi các vạch nét nhất, và dán cố định. Giảm độ phơi sáng cho tới khi vạch lục sáng nhưng chưa trắng xóa. Chụp ba ảnh.
2. Trước hết, kiểm tra độ phân giải. Hai vạch vàng của thủy ngân cách nhau \qty{2.11}{nm} phải nằm cách nhau khoảng 14 điểm ảnh, với một khe tối ở giữa. Nếu chúng nhập làm một, hãy trượt ống trong ra hoặc vào, mỗi lần vài milimét, cho tới khi khoảng giữa hai vạch tối nhất. Nếu chúng vẫn nhập làm một, khe quá rộng.
3. Chọn một hàng điểm ảnh đi qua giữa các vạch, và dùng cùng hàng đó trong mọi ảnh. Với mỗi vạch, đọc độ sáng $y$ của điểm ảnh sáng nhất $x_k$ và của hai điểm ảnh bên cạnh. Đỉnh của vạch nằm ở
$$ x = x_k + \frac{y_{k-1} - y_{k+1}}{2\,(y_{k-1} - 2y_k + y_{k+1})} . $$ {#eq:grt-lab-top}
Đây là đỉnh của parabol đi qua ba điểm, và nó chính xác tới vài phần mười điểm ảnh. Với vạch tối, dùng điểm ảnh tối nhất và hai điểm ảnh bên cạnh.
4. Hướng khe về một tờ giấy trắng dưới nắng gắt, từ khoảng cách chừng \qty{0.5}{m}, với Mặt Trời ở sau lưng bạn. Chụp ba ảnh. Hai vạch D tối nằm xa hơn hai vạch vàng của thủy ngân khoảng 70 điểm ảnh.
5. Nếu có đèn natri áp suất thấp, hãy hướng thẳng hai ống về nó và chụp cả nó. Cuối cùng, chụp lại đèn huỳnh quang. Nếu các vạch của nó dịch đi quá nửa điểm ảnh, điện thoại đã bị xê dịch, và bạn phải làm lại từ đầu.

*Xử lí số liệu.*

1. Với mỗi vạch thủy ngân, tìm $\psi$ từ $\tan\psi = (x - x_0)/f$, rồi tìm $\cos\psi$ và $\sin\psi$.
2. Khớp @eq:grt-calibration bằng phương pháp bình phương tối thiểu, với hai cột $\cos\psi$ và $\sin\psi$ và không có số hạng tự do. Trong phần lớn các bảng tính, hàm LINEST làm được việc này. Phần dư là bước sóng của thủy ngân trừ đi giá trị khớp. Độ lệch chuẩn $s$ của chúng là căn bậc hai của tổng bình phương phần dư chia cho $5 - 2 = 3$.
3. Từ hai hệ số, tìm $d$ và $\theta_\mathrm{c}$, rồi so sánh $d$ với \qty{740}{nm} [@ecma267].
4. Đọc bước sóng của hai vạch D. Gọi $k$ là bước tăng của bước sóng từ một điểm ảnh sang điểm ảnh kế tiếp ở gần chúng. Đó là độ thay đổi của giá trị khớp qua một điểm ảnh. Lấy độ bất định của một vạch bằng căn bậc hai của $s^2 + (k\sigma_x)^2$. Ở đây $\sigma_x$ là sai số khi bạn đọc vị trí theo điểm ảnh. Hiệu của hai vạch gần nhau không cần hiệu chuẩn điểm không. Hiệu đó bằng $k$ nhân khoảng cách của chúng tính bằng điểm ảnh, với sai số $\sqrt{2}\,k\sigma_x$.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng đến từ một đĩa DVD mô hình có $d = \qty{741}{nm}$, đặt trước điện thoại của Chương 4 xoay $50{,}4^\circ$. Ánh sáng tới đĩa DVD lệch phương vuông góc $0{,}5^\circ$, như khi khe nằm lệch trục thấu kính \qty{3}{mm}. Trục camera cách điểm giữa của hàng 12 điểm ảnh. Mỗi hàng của ảnh được tính với dạng vạch của máy quang phổ, rồi thêm nhiễu vào. Sau đó mỗi đỉnh được đọc bằng @eq:grt-lab-top, và kết quả lệch khỏi đỉnh thật tới 0,16 điểm ảnh. Phép khớp lấy $f = 3014$ và $x_0 = 2016$. Điện thoại và các ống của bạn khác, nên các số của bạn cũng sẽ khác.

| vạch của thủy ngân, trong không khí (nm) | 404,6565 | 435,8335 | 546,0750 | 576,9610 | 579,0670 |
| --- | --- | --- | --- | --- | --- |
| điểm ảnh $x$ | 1123,7 | 1290,2 | 1913,0 | 2109,1 | 2122,8 |
| $\psi$ | $-16{,}491^\circ$ | $-13{,}540^\circ$ | $-1{,}957^\circ$ | $1{,}769^\circ$ | $2{,}029^\circ$ |
| phần dư (nm) | $-0{,}023$ | 0,023 | 0,020 | $-0{,}028$ | 0,008 |

Phép khớp cho các hệ số $d\sin\theta_\mathrm{c} = \qty{562.60}{nm}$ và $d\cos\theta_\mathrm{c} = \qty{474.77}{nm}$. Vậy $d = \sqrt{562{,}60^2 + 474{,}77^2}\ \mathrm{nm} = \qty{736.2}{nm}$ và $\theta_\mathrm{c} = 49{,}84^\circ$. Bước rãnh thấp hơn giá trị mô hình \qty{741}{nm} là 0,7 phần trăm, và nằm gọn trong dung sai của tiêu chuẩn. Phép khớp đã hấp thụ độ nghiêng của ánh sáng và độ dời của trục vào $d$ và $\theta_\mathrm{c}$. Các phần dư cho $s = \qty{0.028}{nm}$. Gần hai vạch D, mỗi điểm ảnh phủ $k = \qty{0.146}{nm}$. Ảnh thật được đọc kém chính xác hơn mô hình, nên ta lấy $\sigma_x = 0{,}3$ điểm ảnh, và nó thêm vào \qty{0.044}{nm}. Gộp lại, độ bất định của một vạch là \qty{0.05}{nm}.

::: figure fig:grt-lab-mercury {fig=e3-12-lab-mercury width=1}
Một hàng mô phỏng của ảnh chụp đèn huỳnh quang cho bản ghi mẫu, không phải số đo. Độ sáng theo điểm ảnh $x$, với hàng điểm ảnh vẽ thành một dải màu phía trên. Năm vạch thủy ngân có ghi bước sóng trong không khí [@kramida2026]. Hình nhỏ vẽ cặp vạch vàng, cách nhau 14 điểm ảnh. Các dải rộng đến từ bột huỳnh quang của đèn.
:::

Hai vạch D trong bản ghi mẫu:

| nguồn sáng | vạch | điểm ảnh $x$ | $\lambda$ (nm) | NIST (nm) | hiệu (nm) |
| --- | --- | --- | --- | --- | --- |
| nắng trên giấy | D2 | 2190,0 | $589{,}03 \pm 0{,}05$ | 588,995 | $+0{,}03$ |
| nắng trên giấy | D1 | 2194,2 | $589{,}64 \pm 0{,}05$ | 589,592 | $+0{,}05$ |
| đèn áp suất thấp | D2 | 2189,9 | $589{,}01 \pm 0{,}05$ | 588,995 | $+0{,}02$ |
| đèn áp suất thấp | D1 | 2194,0 | $589{,}61 \pm 0{,}05$ | 589,592 | $+0{,}02$ |

Cả bốn giá trị khớp với NIST [@kramida2026] trong phạm vi độ bất định của chúng. Trong ánh sáng Mặt Trời, hai vạch D cách nhau 4,2 điểm ảnh, nên chúng chênh nhau $4{,}2 \times \qty{0.146}{nm} = \qty{0.61}{nm} \pm \qty{0.06}{nm}$. Với đèn, chúng cách nhau 4,1 điểm ảnh, tức $\qty{0.60}{nm} \pm \qty{0.06}{nm}$. Cả hai khớp với giá trị thật \qty{0.597}{nm}, sai lệch nhỏ hơn hẳn một độ lệch chuẩn. Vậy hai vạch đã được tách, và khoảng cách của chúng đo được chính xác tới 10 phần trăm (@fig:grt-lab-sodium).

::: figure fig:grt-lab-sodium {fig=e3-12-lab-sodium width=1}
Hai vạch D trong bản ghi mẫu, mô phỏng, không phải số đo. (a) Ánh sáng Mặt Trời trên giấy trắng: dải sáng gần \qty{589}{nm}, với hai vạch tối lõm xuống tới khoảng 0,71 và 0,76. (b) Đèn natri áp suất thấp: hai vạch sáng, D2 sáng gấp đôi D1. Ở cả hai hình, các chấm là điểm ảnh, còn đường cong là ánh sáng tính cho máy quang phổ của @ex:grt-phone-dispersion.
:::

*Bản ghi của bạn.* Ghi tiêu cự và kích thước điểm ảnh bạn đã dùng, cùng $f$ và $x_0$. Ghi điểm ảnh của năm vạch thủy ngân, hai hệ số của phép khớp, $s$, $d$ và $\theta_\mathrm{c}$. Rồi ghi hai vạch D với độ bất định của chúng, khoảng cách giữa chúng, và các giá trị NIST bạn đem so sánh.

*Những gì phương pháp không làm được.* Ra ngoài các vạch thủy ngân, phép khớp là một phép ngoại suy. Trong bản ghi mẫu, H$\alpha$ ở \qty{656.28}{nm} được đọc cao hơn \qty{0.14}{nm}. Một đèn heli, với vạch đỏ ở \qty{667.82}{nm}, sẽ mở rộng được vùng hiệu chuẩn. Khe đặt bằng một dải giấy chỉ rộng xấp xỉ \qty{0.1}{mm} và chỉ gần song song. Khe hình nêm cho vạch ở phần này của ảnh rộng hơn ở phần khác, nên hãy đọc mọi vạch trên cùng một hàng. Camera điện thoại có xử lí ảnh, và các bộ lọc màu của nó khiến các điểm ảnh cạnh nhau thấy những màu khác nhau. Một vạch màu vàng rơi trên cả điểm ảnh đỏ lẫn điểm ảnh lục. Nên nó có thể trông rộng hơn tính toán một chút. Nếu điện thoại lưu được ảnh thô, hãy dùng ảnh thô để tránh bớt điều này.

::: safety
Đừng bao giờ hướng máy quang phổ, điện thoại hay mắt bạn về phía Mặt Trời. Hướng khe về tờ giấy trắng dưới nắng, với Mặt Trời ở sau lưng bạn. Mắt kính lão có thể gây cháy dưới nắng. Đừng bao giờ để thấu kính hay hai ống nằm dưới nắng, và đừng bao giờ hướng đầu có thấu kính về phía Mặt Trời. Lưỡi dao cạo cắt rất sâu. Chỉ cầm chúng ở sống kim loại, và dán băng dính lên các góc của chúng khi đã cố định xong. Cắt đĩa DVD trên một tấm ván, xa tay bạn. Chỉ dùng đèn huỳnh quang trong máng đèn của nó, và đừng làm vỡ nó, vì nó chứa một lượng nhỏ thủy ngân. Ngọn lửa muối chỉ để người lớn biểu diễn, trên một que gỗ ướt, xa mọi thứ dễ cháy. Vào ban đêm, đọc đèn đường từ vỉa hè, xa dòng xe, và đi cùng một người khác.
:::
:::

::: check chk:grt-dvd-lab
1. Kính quang phổ của A1 để điện thoại nhìn dọc theo pháp tuyến của đĩa DVD. Vì sao máy quang phổ này lại xoay điện thoại $50^\circ$?
2. Trong bản ghi mẫu, một vạch nằm ở điểm ảnh 1564,9. Dùng các hệ số của phép khớp để tìm bước sóng của nó. Đó là vạch nào của Mặt Trời?
3. Khe được mở rộng tới \qty{0.3}{mm}. Hai vạch D có còn tách được không?
:::
