---
title: "Thực hành: máy quang phổ bằng đĩa DVD"
source: content/E3-optics/12-gratings/06-grt-dvd-lab.md
source_hash: "527fd3a7"
translator: agent
reviewed_by: ""
---

Rốt cuộc, một mảnh đĩa DVD và một chiếc điện thoại có tách được hai vạch D không? @sec:grt-spectrometer trả lời là có, nếu khe hẹp, khe ở xa cách tử và camera nhìn vào một bậc ra dưới góc lớn. Bài thực hành này dựng một máy quang phổ như thế. Nó khác kính quang phổ của A1 ở ba điểm (@sec:spc-dvd-lab). Khe hẹp hơn ba lần và xa gấp đôi. Ánh sáng tới đĩa DVD theo phương vuông góc, và điện thoại xoay đi để bắt bậc một. Phép hiệu chuẩn dùng @eq:grt-calibration thay cho một đường thẳng.

## Thiết kế

Các con số của @ex:grt-phone-dispersion quyết định thiết kế. Cuộn một tờ bìa đen khổ A4 theo cạnh dài, ta được một cái ống dài \qty{297}{mm}. Theo @eq:grt-slit-width, một khe rộng \qty{0.1}{mm} ở đầu ống cho các vạch rộng $\qty{740}{nm} \times 0{,}1/297 = \qty{0.25}{nm}$. Camera nhìn lệch $\theta_\mathrm{c} = 50^\circ$ so với pháp tuyến của đĩa DVD. Điện thoại của Chương 4 thu ánh sáng trong $33{,}8^\circ$ ở mỗi bên trục của nó, nên ảnh phủ các hướng từ $16^\circ$ tới $84^\circ$. Bậc một của đĩa DVD trải từ $32{,}7^\circ$ ở \qty{400}{nm} tới $71{,}1^\circ$ ở \qty{700}{nm}. Vậy cả quang phổ nhìn thấy nằm gọn trong một bức ảnh. Hai vạch D rơi vào $52{,}8^\circ$, gần giữa ảnh.

Không bậc nào khác làm hỏng bức ảnh. Với ánh sáng tới vuông góc, bậc hai cần $\lambda \le d/2 = \qty{370}{nm}$, tức là trong vùng tử ngoại. Bậc không đi thẳng dọc theo ống, lệch $50^\circ$ so với trục camera và nằm ngoài trường nhìn của nó. Gần hai vạch D, mỗi điểm ảnh phủ \qty{0.15}{nm}, và hai vạch cách nhau 4 điểm ảnh.

::: figure fig:grt-lab-setup {fig=e3-12-lab-setup width=1}
Máy quang phổ bằng đĩa DVD của bài thực hành nhìn từ trên xuống, vẽ theo tỉ lệ trừ khe. Khe rộng \qty{0.1}{mm} đóng đầu xa của một cái ống dài \qty{297}{mm}. Mảnh đĩa DVD đóng đầu gần, vuông góc với ống. Điện thoại đặt trước đĩa DVD, ống kính cách đĩa khoảng \qty{1}{cm}. Camera của nó xoay $50^\circ$ so với trục của ống. Hình nhỏ vẽ đầu này phóng to bốn lần. Bậc một xòe ra từ $32{,}7^\circ$ ở \qty{400}{nm} tới $71{,}1^\circ$ ở \qty{700}{nm}, nằm trong trường nhìn tô đậm của camera.
:::

Ánh sáng từ khe tỏa ra khắp đầu ống, nên đĩa DVD được chiếu sáng trên một dải rộng hơn đồng tử rất nhiều. Đồng tử có đường kính \qty{2.36}{mm} thấy \qty{3.9}{mm} của đĩa DVD ở bậc một (@sec:grt-spectrometer). Như vậy là khoảng 5300 vạch, gấp hơn năm lần 987 vạch mà hai vạch D cần. Vậy cách tử không phải là giới hạn, khe mới là giới hạn.

## Nguồn sáng natri nào?

Bài thực hành cần ánh sáng có hai vạch D. Ở nhà có ba nguồn an toàn. Nguồn thứ nhất là ánh sáng Mặt Trời, tán xạ trên một tờ giấy trắng dưới nắng. Các vạch D tối của nó nằm ở đúng bước sóng của các vạch sáng của đèn (@sec:grt-lines). Qua máy quang phổ này, chúng lõm xuống tới khoảng 0,72 và 0,78 của dải sáng xung quanh. Nguồn thứ hai là đèn đường natri áp suất thấp, nếu gần bạn còn một ngọn đang sáng. Đèn này có màu vàng đậm, gần như không có màu nào khác. Đèn áp suất cao có màu trắng ánh vàng, cho một dải rộng và không có cặp vạch đôi. Nguồn thứ ba là một nhúm muối ăn trong ngọn lửa ga. Chỉ người lớn được làm việc này, và chỉ để biểu diễn, với muối dính trên một que gỗ ướt hơ trong lửa.

## Bài thực hành

::: lab lab:grt-dvd-spectrometer (Máy quang phổ bằng đĩa DVD tách được hai vạch D) {kind=home kit=phone}
*Mục tiêu.* Dựng một máy quang phổ từ một đĩa DVD, một ống bìa đen và một chiếc điện thoại. Hiệu chuẩn nó trên năm vạch thủy ngân và đo bước rãnh của đĩa DVD. Rồi tách hai vạch D của natri trong ánh sáng Mặt Trời.

*Dụng cụ.* Một điện thoại có ứng dụng ảnh hiển thị tiêu cự của ống kính. Một đĩa DVD ghi được mà bạn không còn cần. Một tờ bìa đen khổ A4, băng dính đen và kéo. Hai lưỡi dao cạo mới, loại chỉ có một cạnh sắc và có sống kim loại, cùng một dải giấy in. Một thước đo góc. Một đèn huỳnh quang compact hoặc một bóng đèn tuýp huỳnh quang trong máng đèn của nó. Một tờ giấy trắng dưới nắng. Một trình sửa ảnh cho thấy vị trí của con trỏ theo điểm ảnh, và một bảng tính.

*Lắp đặt.*

1. Làm một cách tử trong suốt rộng khoảng \qty{4}{cm} từ đĩa DVD, như ở A1. Tách hai lớp nhựa và bóc màng chất nhuộm hoặc kim loại ra bằng băng dính (@lab:spc-dvd-spectroscope). Đánh dấu trên nó hướng của các rãnh ghi, chạy dọc theo các vòng tròn của đĩa.
2. Cuộn tờ bìa theo cạnh dài thành một cái ống đường kính khoảng \qty{3}{cm}, dài \qty{297}{mm}, và dán lại. Bịt một đầu ống bằng bìa có một lỗ đường kính \qty{1}{cm}.
3. Làm khe ngang qua lỗ này. Chỉ cầm lưỡi dao cạo ở sống kim loại. Đặt một lưỡi dao lên lỗ, mép sắc hướng vào giữa, và dán chặt. Đặt dải giấy in áp vào mép của nó, rồi đặt lưỡi thứ hai áp vào giấy, sao cho hai mép song song. Dán lưỡi thứ hai, rồi rút giấy ra. Giấy in dày khoảng \qty{0.1}{mm}, nên khe hở cũng rộng chừng ấy.
4. Dán cách tử lên đầu kia của ống, với các rãnh ghi song song với khe.
5. Đọc tiêu cự của ống kính trong phần thông tin của ảnh, và chiều rộng của ảnh tính bằng điểm ảnh. Tìm kích thước một điểm ảnh từ thông số kĩ thuật của điện thoại, hoặc như ở Chương 3 (@sec:lns-torch-lab). Chia tiêu cự cho kích thước điểm ảnh để được $f$, tức tiêu cự tính bằng điểm ảnh. Với điện thoại của Chương 4, $f$ bằng 3014. Điểm ảnh của trục $x_0$ là điểm giữa của hàng.
6. Dùng thước đo góc đặt trục camera lệch $50^\circ$ so với trục của ống. Đặt ống kính cách cách tử khoảng \qty{1}{cm}, gần mép ống ở phía các màu tỏa ra. Ảnh phải cho thấy quang phổ từ tím tới đỏ. Nếu đầu đỏ bị cắt mất, hãy đưa ống kính lại gần cách tử hơn. Dán điện thoại vào ống để nó không xê dịch giữa các lần chụp. Tắt đèn flash và HDR, đặt mức thu phóng 1×, và khóa tiêu điểm và độ phơi sáng.

*Các bước.*

1. Hướng khe về phía đèn huỳnh quang từ khoảng cách chừng \qty{0.3}{m}. Quang phổ chạy ngang qua ảnh, với các vạch sắc nét trên những dải rộng (@fig:grt-lab-mercury). Xoay ống quanh trục của nó cho tới khi các vạch vuông góc với cạnh dài của ảnh. Chụp ba ảnh.
2. Trước hết, kiểm tra độ phân giải. Hai vạch vàng của thủy ngân cách nhau \qty{2.11}{nm} phải nằm cách nhau khoảng 14 điểm ảnh, với một khe tối ở giữa. Nếu chúng nhập làm một, khe quá rộng hoặc chưa được lấy nét.
3. Chọn một hàng điểm ảnh đi qua giữa các vạch, và dùng cùng hàng đó trong mọi ảnh. Với mỗi vạch, đọc độ sáng $y$ của điểm ảnh sáng nhất $x_k$ và của hai điểm ảnh bên cạnh. Đỉnh của vạch nằm ở
$$ x = x_k + \frac{y_{k-1} - y_{k+1}}{2\,(y_{k-1} - 2y_k + y_{k+1})} . $$ {#eq:grt-lab-top}
Đây là đỉnh của parabol đi qua ba điểm, và nó chính xác tới vài phần mười điểm ảnh. Với vạch tối, dùng điểm ảnh tối nhất và hai điểm ảnh bên cạnh.
4. Hướng khe về một tờ giấy trắng dưới nắng gắt, từ khoảng cách chừng \qty{0.5}{m}, với Mặt Trời ở sau lưng bạn. Chụp ba ảnh. Hai vạch D tối nằm xa hơn hai vạch vàng của thủy ngân khoảng 70 điểm ảnh.
5. Nếu có đèn natri áp suất thấp, hãy chụp cả nó. Cuối cùng, chụp lại đèn huỳnh quang. Nếu các vạch của nó dịch đi quá nửa điểm ảnh, điện thoại đã bị xê dịch, và bạn phải làm lại từ đầu.

*Xử lí số liệu.*

1. Với mỗi vạch thủy ngân, tìm $\psi$ từ $\tan\psi = (x - x_0)/f$, rồi tìm $\cos\psi$ và $\sin\psi$.
2. Khớp @eq:grt-calibration bằng phương pháp bình phương tối thiểu, với hai cột $\cos\psi$ và $\sin\psi$ và không có số hạng tự do. Trong phần lớn các bảng tính, hàm LINEST làm được việc này. Phần dư là bước sóng của thủy ngân trừ đi giá trị khớp. Độ lệch chuẩn $s$ của chúng là căn bậc hai của tổng bình phương phần dư chia cho $5 - 2 = 3$.
3. Từ hai hệ số, tìm $d$ và $\theta_\mathrm{c}$, rồi so sánh $d$ với \qty{740}{nm} [@ecma267].
4. Đọc bước sóng của hai vạch D. Gọi $k$ là bước tăng của bước sóng từ một điểm ảnh sang điểm ảnh kế tiếp ở gần chúng. Đó là độ thay đổi của giá trị khớp qua một điểm ảnh. Lấy độ bất định của một vạch bằng căn bậc hai của $s^2 + (k\sigma_x)^2$. Ở đây $\sigma_x$ là sai số khi bạn đọc vị trí theo điểm ảnh. Hiệu của hai vạch gần nhau không cần hiệu chuẩn điểm không. Hiệu đó bằng $k$ nhân khoảng cách của chúng tính bằng điểm ảnh, với sai số $\sqrt{2}\,k\sigma_x$.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng đến từ một đĩa DVD mô hình có $d = \qty{741}{nm}$, chiếu lệch phương vuông góc $0{,}5^\circ$. Đĩa đặt trước điện thoại của Chương 4, xoay $50{,}4^\circ$. Trục camera cách điểm giữa của hàng 12 điểm ảnh, và mỗi số đọc có sai số tới 0,3 điểm ảnh. Phép khớp lấy $f = 3014$ và $x_0 = 2016$. Điện thoại và cái ống của bạn khác, nên các số của bạn cũng sẽ khác.

| vạch của thủy ngân, trong không khí (nm) | 404,6565 | 435,8335 | 546,0750 | 576,9610 | 579,0670 |
| --- | --- | --- | --- | --- | --- |
| điểm ảnh $x$ | 1123,8 | 1290,0 | 1913,2 | 2108,8 | 2123,2 |
| $\psi$ | $-16{,}489^\circ$ | $-13{,}542^\circ$ | $-1{,}953^\circ$ | $1{,}764^\circ$ | $2{,}037^\circ$ |
| phần dư (nm) | $-0{,}048$ | 0,057 | $-0{,}003$ | 0,031 | $-0{,}038$ |

Phép khớp cho các hệ số $d\sin\theta_\mathrm{c} = \qty{562.59}{nm}$ và $d\cos\theta_\mathrm{c} = \qty{474.75}{nm}$. Vậy $d = \sqrt{562{,}59^2 + 474{,}75^2}\ \mathrm{nm} = \qty{736.1}{nm}$ và $\theta_\mathrm{c} = 49{,}84^\circ$. Bước rãnh thấp hơn giá trị mô hình \qty{741}{nm} là 0,7 phần trăm, và nằm gọn trong dung sai của tiêu chuẩn. Phép khớp đã hấp thụ độ nghiêng của ánh sáng và độ dời của trục vào $d$ và $\theta_\mathrm{c}$. Các phần dư cho $s = \qty{0.052}{nm}$. Gần hai vạch D, mỗi điểm ảnh phủ $k = \qty{0.146}{nm}$, nên sai số đọc 0,3 điểm ảnh thêm vào \qty{0.044}{nm}. Gộp lại, độ bất định của một vạch là \qty{0.07}{nm}.

::: figure fig:grt-lab-mercury {fig=e3-12-lab-mercury width=1}
Một hàng mô phỏng của ảnh chụp đèn huỳnh quang cho bản ghi mẫu, không phải số đo. Độ sáng theo điểm ảnh $x$, với hàng điểm ảnh vẽ thành một dải màu phía trên. Năm vạch thủy ngân có ghi bước sóng trong không khí [@kramida2026]. Hình nhỏ vẽ cặp vạch vàng, cách nhau 14 điểm ảnh. Các dải rộng đến từ bột huỳnh quang của đèn.
:::

Hai vạch D trong bản ghi mẫu:

| nguồn sáng | vạch | điểm ảnh $x$ | $\lambda$ (nm) | NIST (nm) | hiệu (nm) |
| --- | --- | --- | --- | --- | --- |
| nắng trên giấy | D2 | 2190,1 | $589{,}03 \pm 0{,}07$ | 588,995 | $+0{,}03$ |
| nắng trên giấy | D1 | 2193,7 | $589{,}56 \pm 0{,}07$ | 589,592 | $-0{,}04$ |
| đèn áp suất thấp | D2 | 2189,8 | $588{,}99 \pm 0{,}07$ | 588,995 | $-0{,}01$ |
| đèn áp suất thấp | D1 | 2194,2 | $589{,}63 \pm 0{,}07$ | 589,592 | $+0{,}04$ |

Cả bốn giá trị khớp với NIST [@kramida2026] trong phạm vi độ bất định của chúng. Trong ánh sáng Mặt Trời, hai vạch D cách nhau 3,6 điểm ảnh, nên chúng chênh nhau $3{,}6 \times \qty{0.146}{nm} = \qty{0.53}{nm} \pm \qty{0.06}{nm}$. Với đèn, chúng cách nhau 4,4 điểm ảnh, tức $\qty{0.64}{nm} \pm \qty{0.06}{nm}$. Cả hai khớp với giá trị thật \qty{0.597}{nm} trong khoảng một độ lệch chuẩn. Vậy hai vạch đã được tách, và khoảng cách của chúng đo được chính xác tới 10 phần trăm (@fig:grt-lab-sodium).

::: figure fig:grt-lab-sodium {fig=e3-12-lab-sodium width=1}
Hai vạch D trong bản ghi mẫu, mô phỏng, không phải số đo. (a) Ánh sáng Mặt Trời trên giấy trắng: dải sáng gần \qty{589}{nm}, với hai vạch tối lõm xuống tới khoảng 0,72 và 0,78. (b) Đèn natri áp suất thấp: hai vạch sáng, D2 sáng gấp đôi D1. Ở cả hai hình, các chấm là điểm ảnh, còn đường cong là ánh sáng tính cho máy quang phổ của @ex:grt-phone-dispersion.
:::

*Bản ghi của bạn.* Ghi tiêu cự và kích thước điểm ảnh bạn đã dùng, cùng $f$ và $x_0$. Ghi điểm ảnh của năm vạch thủy ngân, hai hệ số của phép khớp, $s$, $d$ và $\theta_\mathrm{c}$. Rồi ghi hai vạch D với độ bất định của chúng, khoảng cách giữa chúng, và các giá trị NIST bạn đem so sánh.

*Những gì phương pháp không làm được.* Ra ngoài các vạch thủy ngân, phép khớp là một phép ngoại suy. Trong bản ghi mẫu, H$\alpha$ ở \qty{656.28}{nm} được đọc cao hơn \qty{0.15}{nm}. Một đèn heli, với vạch đỏ ở \qty{667.82}{nm}, sẽ mở rộng được vùng hiệu chuẩn. Khe đặt bằng một dải giấy chỉ rộng xấp xỉ \qty{0.1}{mm} và chỉ gần song song. Khe hình nêm cho vạch ở phần này của ảnh rộng hơn ở phần khác, nên hãy đọc mọi vạch trên cùng một hàng. Camera điện thoại có xử lí ảnh, và các bộ lọc màu của nó khiến các điểm ảnh cạnh nhau thấy những màu khác nhau. Một vạch màu vàng rơi trên cả điểm ảnh đỏ lẫn điểm ảnh lục. Nên nó có thể trông rộng hơn tính toán một chút. Nếu điện thoại lưu được ảnh thô, hãy dùng ảnh thô để tránh bớt điều này.

::: safety
Đừng bao giờ hướng máy quang phổ, điện thoại hay mắt bạn về phía Mặt Trời. Hướng khe về tờ giấy trắng dưới nắng, với Mặt Trời ở sau lưng bạn. Lưỡi dao cạo cắt rất sâu. Chỉ cầm chúng ở sống kim loại, và dán băng dính lên các góc của chúng khi đã cố định xong. Cắt đĩa DVD trên một tấm ván, xa tay bạn. Chỉ dùng đèn huỳnh quang trong máng đèn của nó, và đừng làm vỡ nó, vì nó chứa một lượng nhỏ thủy ngân. Ngọn lửa muối chỉ để người lớn biểu diễn, trên một que gỗ ướt, xa mọi thứ dễ cháy. Vào ban đêm, đọc đèn đường từ vỉa hè, xa dòng xe, và đi cùng một người khác.
:::
:::

::: check chk:grt-dvd-lab
1. Kính quang phổ của A1 để điện thoại nhìn dọc theo pháp tuyến của đĩa DVD. Vì sao máy quang phổ này lại xoay điện thoại $50^\circ$?
2. Trong bản ghi mẫu, một vạch nằm ở điểm ảnh 1564,7. Dùng các hệ số của phép khớp để tìm bước sóng của nó. Đó là vạch nào của Mặt Trời?
3. Khe được mở rộng tới \qty{0.3}{mm}. Hai vạch D có còn tách được không?
:::
