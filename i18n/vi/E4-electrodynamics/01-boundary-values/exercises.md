---
title: Bài tập
source: content/E4-electrodynamics/01-boundary-values/exercises.md
source_hash: "70209d27"
translator: agent
reviewed_by: ""
---

## Hai định lí duy nhất

::: exercise exr:bnd-two-faces {level=1 kind=derivation}
Hình lập phương rỗng của @ex:bnd-cube có sáu tấm cách điện với nhau. Không dùng chuỗi, hãy tìm thế ở tâm của nó trong ba trường hợp. (a) Hai tấm đối diện ở thế $V_0$, bốn tấm còn lại nối đất. (b) Hai tấm chung một cạnh ở thế $V_0$, các tấm còn lại nối đất. (c) Ba tấm gặp nhau tại một đỉnh ở thế $V_0$, các tấm còn lại nối đất. (d) Tấm 1 ở thế $V_0$, tấm 2 đối diện với nó ở thế $-V_0$, bốn tấm kia nối đất. Thế trên toàn bộ mặt phẳng nằm giữa tấm 1 và tấm 2 bằng bao nhiêu?
:::

::: exercise exr:bnd-neumann-flux {level=2 kind=derivation}
Giả sử đạo hàm pháp tuyến $\partial V/\partial n$ được cho trên toàn bộ mặt kín $S$ của một miền $\mathcal{V}$ có mật độ điện tích $\rho$. (a) Chứng minh rằng không thể chọn dữ kiện tuỳ ý: chúng phải thoả mãn $\oint_S \partial V/\partial n\,\mathrm{d}A = -Q/\varepsilon_0$, trong đó $Q$ là điện tích trong $\mathcal{V}$. (b) Từ @eq:bnd-energy-identity, chứng minh rằng hai nghiệm sai khác nhau một hằng số. (c) Trong khay nước, giả sử ta cố định dòng điện đi vào mỗi lá nhôm thay cho thế của nó. Hai dòng điện phải thoả mãn điều gì, và đồng hồ đo đặt trên mặt nước không còn cho bạn biết được điều gì nữa?
:::

::: exercise exr:bnd-ring-balance {level=2 kind=computation}
Một vòng mảnh bán kính $R$ mang điện tích $Q$ phân bố đều. Một điện tích nhỏ $q$ có khối lượng $m$ nằm ở tâm vòng, nơi lực tác dụng lên nó bằng không (@fig:bnd-exr-ring). (a) Thế trên trục bằng $Q/(4\pi\varepsilon_0\sqrt{R^2 + z^2})$. Tìm $\partial^2V/\partial z^2$ tại tâm. (b) Dùng phương trình Laplace và tính đối xứng của vòng để tìm $\partial^2V/\partial x^2$ tại đó. (c) Cho $q$ cùng dấu với $Q$. Cân bằng bền theo những phương nào, và mất bền theo phương nào? Điều gì thay đổi nếu hai điện tích trái dấu? (d) Lấy $Q = \qty{10}{nC}$, $R = \qty{5.0}{cm}$, $q = \qty{1.0}{nC}$ và $m = \qty{1.0}{mg}$. Tìm tần số của dao động nhỏ theo các phương bền, và thời gian để một cú đẩy nhỏ lớn lên $e$ lần theo phương còn lại.
:::

::: figure fig:bnd-exr-ring {fig=e4-01-exr-ring width=0.9}
Một vòng bán kính $R$ mang điện tích $Q$, nhìn nghiêng từ cạnh. (a) Các đường đẳng thế trong một mặt phẳng chứa trục. Gần tâm chúng tạo thành hình yên ngựa. Lực tác dụng lên một điện tích dương ở đó hướng vào tâm dọc theo mặt phẳng của vòng và hướng ra xa dọc theo trục. (b) Thế dọc theo trục (màu mực) và dọc theo một đường kính trong mặt phẳng của vòng (nét đứt), theo khoảng cách $s$ tới tâm. Thế tính theo đơn vị là giá trị $V_0$ của nó tại tâm.
:::

::: exercise exr:bnd-paul-masses {level=2 kind=computation}
Dùng bẫy của @ex:bnd-paul, với $r_0 = \qty{1.00}{mm}$, $V_0 = \qty{300}{V}$ và $\Omega/2\pi = \qty{10.0}{MHz}$. (a) Chứng minh rằng với các ion cùng điện tích, $q_\mathrm{M}$ tỉ lệ với $1/m$. Các ion có $q_\mathrm{M} > 0{,}908$ bị văng ra. Tìm ion mang một điện tích nguyên tố nhẹ nhất mà bẫy giữ được, tính theo đơn vị khối lượng nguyên tử. (b) Tìm $q_\mathrm{M}$, tần số thế kỉ và độ sâu của bẫy đối với ion $^{171}\mathrm{Yb}^+$, có khối lượng \qty{170.94}{u}. (c) Tần số điện áp nuôi bằng bao nhiêu thì giữ được một electron với $q_\mathrm{M} = 0{,}367$, cùng $V_0$ và $r_0$? (d) Giải thích vì sao một bẫy loại này, với $V_0$ cố định và $\Omega$ được quét, có thể phân loại các ion theo khối lượng.
:::

## Ảnh điện

::: exercise exr:bnd-corner-sixty {level=2 kind=computation}
Một điện tích $q$ nằm trên đường phân giác của một góc $60°$ nối đất, cách cạnh góc một khoảng $r$ (@fig:bnd-corner (b)). (a) Cho biết vị trí và dấu của từng ảnh trong năm ảnh. (b) Một ảnh $-q$ nằm trên đường tròn bán kính $r$ quanh cạnh góc, lệch góc $\phi$ so với $q$, hút $q$ về phía cạnh góc với lực $q^2/(4\pi\varepsilon_0\,4r^2\sin(\phi/2))$. Hãy chứng minh điều này, và chứng minh rằng một ảnh $+q$ đẩy nó ra xa với cùng biểu thức đó. Vì sao các thành phần vuông góc với bán kính triệt tiêu nhau? (c) Chứng minh rằng lực tác dụng lên $q$ bằng $0{,}673\,q^2/(4\pi\varepsilon_0r^2)$, hướng về cạnh góc. (d) So sánh lực này với lực hút của một tấm duy nhất ở cùng khoảng cách $r/2$, và tìm lực với $q = \qty{1}{nC}$ ở $r = \qty{1}{cm}$.
:::

::: exercise exr:bnd-sphere-work {level=2 kind=derivation}
(a) Một quả cầu nối đất có bán kính $a$. Lấy tích phân @eq:bnd-sphere-force để tìm công cần thiết đưa một điện tích $q$ từ rất xa tới khoảng cách $d$ tính từ tâm quả cầu. (b) Chứng minh rằng công đó bằng $\tfrac12 qV_\mathrm{i}$, trong đó $V_\mathrm{i}$ là thế của ảnh tại vị trí của $q$. Vì sao lại là một nửa, mà không phải $qV_\mathrm{i}$? (c) Tính công đó với các số liệu của @ex:bnd-sphere: $q = \qty{1.0}{nC}$, $a = \qty{2.0}{cm}$ và $d = \qty{5.0}{cm}$.
:::

::: exercise exr:bnd-inside-sphere {level=2 kind=computation}
Một điện tích $q$ nằm bên trong một quả cầu kim loại rỗng nối đất bán kính $a$, cách tâm một khoảng $d < a$ (@fig:bnd-exr-shell). (a) Chứng minh rằng @eq:bnd-sphere-image vẫn làm cho mặt cầu là một mặt đẳng thế, với ảnh $-qa/d$ bây giờ nằm bên ngoài, tại $a^2/d$. (b) Tổng điện tích trên mặt trong của quả cầu bằng bao nhiêu, và vì sao nó khác với ảnh? (c) Tìm lực tác dụng lên $q$ với $a = \qty{10}{cm}$, $d = \qty{5.0}{cm}$ và $q = \qty{1.0}{nC}$. Lực hướng về phía nào? (d) Ở đâu bên trong quả cầu thì một điện tích không chịu lực nào, và cân bằng đó có bền không?
:::

::: figure fig:bnd-exr-shell {fig=e4-01-exr-shell width=0.55}
Một điện tích $q$ bên trong một quả cầu rỗng nối đất bán kính $a$, tại $d = a/2$. Các đường đẳng thế bên trong là của $q$ và của ảnh $-2q$ của nó tại $2a$ (vòng tròn rỗng), bên ngoài quả cầu. Lực $F$ tác dụng lên $q$ hướng về phía thành gần.
:::

## Điện tích dây và hình trụ

::: exercise exr:bnd-apollonius {level=1 kind=derivation}
(a) Đặt $+\lambda$ tại $(c, 0)$ và $-\lambda$ tại $(-c, 0)$. Viết $r_-^2 = k^2r_+^2$ theo $x$ và $y$, và chứng minh rằng đó là một đường tròn. Tìm tâm và bán kính của nó, rồi kiểm tra @eq:bnd-apollonius. (b) Chứng minh rằng hai điện tích dây là ảnh của nhau qua đường tròn: khoảng cách $h - c$ và $h + c$ của chúng tới tâm đường tròn có tích bằng $a^2$. (c) Hai dây dẫn bán kính \qty{1.0}{mm} có trục cách nhau \qty{4.0}{mm}. Các điện tích dây cho điện trường của chúng nằm ở đâu?
:::

::: exercise exr:bnd-twin-spark {level=2 kind=computation}
Hai dây dẫn song song bán kính $a$, trục cách nhau $D = 2h$, mang điện tích $\pm\lambda$, và hiệu điện thế giữa chúng là $U$. (a) Dùng hai điện tích dây để tìm điện trường trên mặt dây bên phải, tại điểm gần dây bên trái nhất và tại điểm xa nhất. (b) Với $a = \qty{1.0}{mm}$ và $D = \qty{10}{cm}$, tìm điện trường lớn nhất ứng với mỗi vôn của $U$, và so sánh với ước lượng dây mảnh $U/(2a\ln(D/a))$. (c) Giữa hai điện cực phẳng, không khí bị đánh thủng ở gần $E_\mathrm{b} = \qty{3}{MV/m}$. Ở mặt một dây mảnh, không khí chịu được trường mạnh hơn, và quy tắc Peek cho ngưỡng bắt đầu là $E_\mathrm{c} = E_\mathrm{b}(1 + 0{,}301\sqrt{\qty{1}{cm}/a})$ [@peek1929]. Ước lượng hiệu điện thế mà tại đó không khí ở sát các dây bắt đầu bị đánh thủng. Hiện tượng gì bắt đầu ở đó? (d) Làm lại (b) và (c) với $D = \qty{2.5}{mm}$, khi khe hở là \qty{0.5}{mm} và không khí cần trường gần \qty{5}{MV/m}. Dựa vào @fig:bnd-exr-spark, giải thích vì sao ước lượng dây mảnh sai ở đây.
:::

::: figure fig:bnd-exr-spark {fig=e4-01-exr-spark width=1}
Điện tích trên hai dây dẫn song song. (a) Hai dây với $h = 1{,}25\,a$. Điện tích được vẽ thành một dải có bề rộng tỉ lệ với mật độ điện tích mặt $\sigma$: dương trên dây bên phải (màu nhấn), âm trên dây bên trái (màu mực). (b) Mật độ điện tích mặt tính theo đơn vị là giá trị trung bình $\sigma_\mathrm{m} = \lambda/(2\pi a)$, với $h/a = 50$ (nét đứt), $2$ (màu mực) và $1{,}25$ (màu nhấn). Góc $\varphi$ được tính quanh dây từ điểm quay về phía dây kia. Điện trường ở mặt dây bằng $\sigma/\varepsilon_0$, nên có cùng dạng.
:::

::: exercise exr:bnd-ground-conductor {level=2 kind=estimation}
@sec:bnd-lines coi mặt đất dưới đường dây tải điện như một mặt phẳng kim loại nối đất. Đất khô có độ dẫn điện gần \qty{1e-3}{S/m} và hằng số điện môi gần 10; đất ẩm dẫn điện tốt gấp mười lần. (a) Một lượng điện tích đặt vào trong một vật dẫn có độ dẫn điện $\sigma_\mathrm{s}$ và độ điện thẩm $\varepsilon$ tắt dần theo $e^{-t/\tau}$ với $\tau = \varepsilon/\sigma_\mathrm{s}$. Hãy chứng minh điều này từ phương trình liên tục, và so sánh $\tau$ với chu kì ở \qty{50}{Hz}. (b) Điện trường ở mặt đất dưới một pha bằng \qty{8.1}{kV/m}. Tìm mật độ điện tích mặt ở đó, và mật độ dòng điện phải chảy vào mỗi mét vuông để thay đổi nó với tần số \qty{50}{Hz}. (c) Lượng điện tích này đến từ một dải rộng khoảng \qty{20}{m} và chảy ngang qua lớp đất dày \qty{10}{m} trên cùng. Ước lượng điện trường trong đất đẩy dòng điện đó, và so sánh với điện trường trong không khí.
:::

::: exercise exr:bnd-person-under-line {level=3 kind=estimation}
Một người cao $h = \qty{1.75}{m}$ đứng trên mặt đất trong một điện trường thẳng đứng $E_0$ tần số \qty{50}{Hz}. Mô hình hoá cơ thể như một thanh mảnh nối đất bán kính $b = \qty{15}{cm}$. (a) Khi không có thanh, thế ở độ cao $z$ cao hơn thế của mặt đất một lượng $E_0z$. Giải thích vì sao thanh phải mang một điện tích trên mỗi đơn vị dài tăng theo $z$, và vì sao phải kể cả điện tích ảnh của nó trong lòng đất. (b) Một thanh mảnh có điện tích $\lambda$ trên mỗi đơn vị dài có thế ở mặt thanh vào cỡ $\lambda\ln(2h/b)/(2\pi\varepsilon_0)$, do chính nó và ảnh của nó gây ra. Dùng điều này để đặt $\lambda(z) = 2\pi\varepsilon_0E_0z/\ln(2h/b)$, và tìm tổng điện tích trên cơ thể với $E_0 = \qty{1}{kV/m}$. (c) Điện tích dao động với tần số \qty{50}{Hz}. Tìm dòng điện chạy qua bàn chân xuống đất. (d) Tìm dòng điện ở chỗ điện trường lớn nhất dưới đường dây của @fig:bnd-power-line, \qty{5.47}{kV/m}. Bạn ít tin vào những phần nào của mô hình nhất?
:::

## Trường trong hộp, khe và ống

::: exercise exr:bnd-box-coefficients {level=2 kind=derivation}
(a) Chứng minh rằng trên hình chữ nhật $0 < x < a$, $0 < y < b$, hằng số 1 có chuỗi sin kép $\sum 16/(\pi^2nm)\,\sin(n\pi x/a)\sin(m\pi y/b)$, lấy tổng theo $n$ lẻ và $m$ lẻ. (b) Kiểm tra rằng @eq:bnd-box thoả mãn phương trình Laplace và bằng không trên năm mặt nối đất. (c) Với hình lập phương, chứng minh rằng số hạng đầu cho $0{,}1738\,V_0$ tại tâm. (d) Dùng một chương trình, tìm xem cần bao nhiêu giá trị lẻ của $n$ và $m$ để tổng tại tâm sai khác $V_0/6$ không quá $10^{-5}$. Vì sao ở đó chỉ cần ít số hạng như vậy, còn gần mặt nóng lại cần nhiều hơn hẳn?
:::

::: exercise exr:bnd-slot-closed {level=2 kind=derivation}
(a) Chứng minh rằng $V = (2V_0/\pi)\arctan[\sin(\pi x/w)/\sinh(\pi z/w)]$ là phần ảo của $(4V_0/\pi)\operatorname{artanh}e^{-\pi(z - \mathrm{i}x)/w}$, nên nó thoả mãn phương trình Laplace. (b) Chứng minh rằng nó bằng không trên các thành $x = 0$ và $x = w$, và tiến tới $V_0$ ở miệng khe. (c) Khai triển artanh theo luỹ thừa của $e^{-\pi(z - \mathrm{i}x)/w}$, và chứng minh rằng tổng @eq:bnd-slot có $A_n = 4V_0/(n\pi)$ với $n$ lẻ và bằng không với $n$ chẵn. (d) Tìm thế trên đường giữa khe tại $z = w$, từ dạng đóng và từ số hạng đầu. Hai giá trị gần nhau đến mức nào?
:::

::: exercise exr:bnd-oven-door {level=2 kind=computation}
Cửa của một lò vi sóng chạy ở \qty{2.45}{GHz} có các lỗ tròn đường kính \qty{3.0}{mm} trên một tấm kim loại. Với sóng trong ống tròn, số hạng tắt chậm nhất dùng nghiệm đầu tiên của $J_1'$, $j'_{11} = 1{,}841$, thay cho $j_{01}$. (a) Tìm tốc độ tắt $\sqrt{(j'_{11}/a)^2 - k^2}$ trong các lỗ, và nó khác tốc độ tắt ở tần số không bao nhiêu. (b) Phần nào của điện trường ở một đầu lỗ còn lại sau \qty{1}{mm} và sau \qty{3}{mm} dọc theo lỗ? (c) Tìm bước sóng ngưỡng cắt của một ống đường kính \qty{1.0}{cm}, và tần số mà dưới đó ống còn che chắn được. (d) Một lỗ tròn được phép lớn đến đâu trước khi sóng của lò truyền qua được?
:::

## Quả cầu trong điện trường đều

::: exercise exr:bnd-charged-ball-force {level=2 kind=derivation}
Điện trường kéo mỗi mét vuông mặt một vật dẫn với lực $\sigma^2/(2\varepsilon_0)$, theo pháp tuyến hướng ra ngoài; Chương 5 suy ra điều này từ ứng suất của trường. (a) Với quả cầu tích điện của @eq:bnd-charged-ball, viết thành phần $z$ của lực kéo lên một vành nằm giữa $\theta$ và $\theta + \mathrm{d}\theta$, rồi lấy tích phân trên cả quả cầu. Chứng minh rằng hợp lực bằng $QE_0$. (b) Với quả cầu trung hoà, tìm lực kéo lên nửa trên, $0 < \theta < 90°$. Vì sao cả quả cầu không chịu lực nào? (c) Một giọt nước bán kính \qty{1}{mm} lơ lửng trong điện trường \qty{100}{kV/m} dưới một đám mây dông. So sánh lực kéo ở (b) với lực $2\pi a\gamma$ mà sức căng mặt ngoài $\gamma = \qty{0.072}{N/m}$ dùng để giữ hai nửa giọt nước dính vào nhau.
:::

::: exercise exr:bnd-carnegie-current {level=2 kind=data}
Bộ dữ liệu `carnegie-curve` (@fig:bnd-carnegie) cho điện trường khi trời quang của chuyến đi VII theo từng giờ. Lúc 19,5; 20,5; 21,5 và 22,5 giờ UT, các giá trị là 156,1; 152,2; 144,3 và \qty{134.4}{V/m} [@harrison2020]. (a) Tìm điện tích của Trái Đất ở mỗi giờ, biết $4\pi\varepsilon_0R^2 = \qty{4516}{C}$ cho mỗi vôn trên mét. (b) Tìm tốc độ biến thiên lớn nhất của điện tích từ giờ này sang giờ sau, tính bằng ampe. (c) Điện tích rò qua không khí với thời gian $\tau = \qty{580}{s}$ của @sec:bnd-spheres, nên dòng rò bằng $Q/\tau$. Tìm dòng rò lúc 19,5 và lúc 22,5 giờ UT. Dùng tốc độ ở (b) gần mỗi giờ đó, tìm dòng điện $I_\mathrm{s} = Q/\tau + \mathrm{d}Q/\mathrm{d}t$ mà các cơn dông phải mang. (d) $I_\mathrm{s}$ khác dòng rò bao nhiêu? Điều đó cho biết gì về mức độ điện trường bám theo các cơn dông? (e) Làm như vậy cho cả 24 giờ trong tệp, với tốc độ lấy từ giờ trước đến giờ sau, rồi tìm dòng điện dông nhỏ nhất và lớn nhất trong ngày.
:::

::: exercise exr:bnd-lightning-rod {level=3 kind=estimation}
Một cột thu lôi cao \qty{10}{m}, bán kính \qty{1}{cm}, đứng trên mặt đất phẳng trong một điện trường thẳng đứng $E_0$. (a) Mô hình hoá cột cùng với ảnh của nó như một khối phỏng cầu thuôn bằng kim loại có các bán trục $c = \qty{10}{m}$ và $b = \qty{1}{cm}$. Với một khối phỏng cầu dài, $n_z \approx (b/c)^2[\ln(2c/b) - 1]$. Tìm thừa số ở đỉnh. (b) Tìm bán kính cong $b^2/c$ ở đỉnh khối phỏng cầu này, và giải thích vì sao một cột thật có đầu tròn bán kính $b$ có thừa số nhỏ hơn nhiều. (c) Với điện tích trên mỗi đơn vị dài của @exr:bnd-person-under-line, một cột có đầu tròn có thừa số vào cỡ $(h/b)/\ln(2h/b)$. Tìm thừa số đó. (d) Phóng điện vầng quang bắt đầu ở gần \qty{3}{MV/m}. Với mỗi mô hình, tìm điện trường $E_0$ tại đó nó bắt đầu, rồi so sánh với điện trường khi trời quang và với điện trường \qty{10}{kV/m} dưới một cơn dông.
:::

## Hình trụ trong điện trường đều

::: exercise exr:bnd-ellipse {level=3 kind=derivation}
Ánh xạ $z = \zeta + k/\zeta$, với $k$ thực, biến đường tròn $|\zeta| = R$ trong mặt phẳng $\zeta$ thành một elip trong mặt phẳng $z$ (@fig:bnd-exr-ellipse). (a) Chứng minh rằng elip có các bán trục $a_x = R + k/R$ và $a_y = R - k/R$, nên $R = (a_x + a_y)/2$. (b) Chứng minh rằng thế phức $F = -E_0(\zeta - R^2/\zeta)$ có $\operatorname{Re}F = 0$ trên elip, và $\operatorname{Re}F \to -E_0x$ ở xa. Vậy đó là thế của một hình trụ elip dẫn điện trong điện trường $E_0$ dọc theo $x$. (c) Điện trường bằng $|\mathrm{d}F/\mathrm{d}z| = |\mathrm{d}F/\mathrm{d}\zeta|/|\mathrm{d}z/\mathrm{d}\zeta|$. Tìm nó tại đỉnh $\zeta = R$, và chứng minh rằng nó bằng $(1 + a_x/a_y)E_0$, @eq:bnd-ellipse. (d) Làm như vậy với $F = -E_0(\zeta + R^2/\zeta)$, một hình trụ không cho dòng điện đi qua, và tìm điện trường ở hai bên sườn của nó.
:::

::: figure fig:bnd-exr-ellipse {fig=e4-01-exr-ellipse width=1}
Ánh xạ của @exr:bnd-ellipse. (a) Mặt phẳng $\zeta$: đường tròn $|\zeta| = R$ (màu mực) và các đường đẳng thế của $-E_0(\zeta - R^2/\zeta)$ quanh nó (màu xám). (b) Mặt phẳng $z$ sau ánh xạ $z = \zeta + k/\zeta$ với $k = R^2/2$: đường tròn đã thành một elip với $a_x/a_y = 3$, và cũng những đường cong ấy là các đường đẳng thế quanh elip. Các điểm $\zeta = \pm R$ đi tới hai đỉnh $z = \pm a_x$ (các chấm).
:::

::: exercise exr:bnd-tin-frequency {level=2 kind=computation}
Coi lớp kép của một lon để trần là một điện dung thuần $C$ trên mỗi mét vuông, sao cho $\ell = -\mathrm{i}\ell_0$ trong @eq:bnd-surface-layer với $\ell_0 = \sigma/(\omega C)$. (a) Chứng minh rằng điện trường ở mặt trước bằng $|1 + K|E_0 = 2E_0/\sqrt{1 + (\ell_0/a)^2}$, và tìm điện trường ở bên sườn. (b) Với $\sigma = \qty{0.05}{S/m}$ và $C = \qty{0.1}{F/m^2}$, tìm tần số tại đó thừa số ở mặt trước của lon \qty{10}{mm} đã giảm còn 1,9, và tần số tại đó nó bằng 1. (c) Một đồng hồ đo chỉ được nhà sản xuất cam kết từ 40 đến \qty{400}{Hz}. Tần số \qty{300}{Hz} có đủ tốt cho bài thực hành với lon \qty{73}{mm} không? (d) Đồng hồ chỉ bao nhiêu ở mặt trước lon \qty{10}{mm} ở \qty{10}{Hz}, và một card âm thanh thấy được điều gì mà đồng hồ không thấy?
:::

## Khay thật trên lưới

::: exercise exr:bnd-tray-length {level=2 kind=computation}
@fig:bnd-exr-length cho độ thay đổi của điện trường ở mặt trước lon để trần \qty{73}{mm}, tính từ chuỗi của @sec:bnd-relaxation, trong các khay rộng \qty{30}{cm} và dài $L$ từ 36 đến \qty{90}{cm}. Tại $L$ bằng 0,36; 0,45; 0,54; 0,72 và \qty{0.90}{m}, độ thay đổi lần lượt là $+3{,}20$; $+1{,}50$; $+0{,}44$; $-0{,}85$ và $-1{,}60$ %. (a) Vẽ độ thay đổi theo $1/L$, khớp một đường thẳng, và tìm chỗ nó cắt $1/L = 0$. So sánh với $-4{,}5$ % khi chỉ có các thành khay. (b) Trong một lớp mỏng, một đĩa nhỏ dẫn điện có diện tích $A$ làm điện dẫn của một dải dài $L$, rộng $W$ tăng thêm một phần $2A/(LW)$. Giải thích vì sao điện trường gần lon tăng thêm cùng phần đó khi hiệu điện thế giữa hai lá nhôm được giữ cố định. (c) So sánh hệ số góc của đường thẳng với $2\pi a^2/W$. (d) Khay phải dài bao nhiêu để điện trường ở mặt trước sai khác giá trị khi chỉ có các thành không quá 1 %?
:::

::: figure fig:bnd-exr-length {fig=e4-01-exr-length width=0.8}
Độ thay đổi của điện trường ở mặt trước một lon để trần \qty{73}{mm}, tính bằng phần trăm so với giá trị $2E_0$ khi nước trải rộng. Khay rộng \qty{30}{cm}, và độ thay đổi được vẽ theo chiều dài $L$ của khay (các chấm, tính từ chuỗi). Đường nét đứt ứng với trường hợp chỉ có các thành, $-4{,}5$ %, giá trị mà một khay dài vô hạn đạt tới.
:::

## Bài thực hành

::: exercise exr:bnd-probe-length {level=2 kind=derivation}
Đầu dò của @lab:bnd-can-in-tray có hai ghim cách nhau $2\delta$, và nó đọc hiệu thế giữa hai ghim chia cho $2\delta$ (@fig:bnd-exr-probe). (a) Dùng @eq:bnd-cyl-conductor để chứng minh rằng trên trục, phía trước một lon để trần trong nước trải rộng, khi tâm đầu dò cách trục lon một khoảng $s$, đầu dò đọc được $E_0[1 + a^2/(s^2 - \delta^2)]$. (b) Dùng @eq:bnd-cyl-insulator để chứng minh rằng ở ngay bên sườn một lon quấn băng dính, với hai ghim nằm dọc theo điện trường, đầu dò đọc được $E_0[1 + a^2/(s^2 + \delta^2)]$. (c) Với $a = \qty{36.5}{mm}$, $\delta = \qty{2.5}{mm}$ và tâm đầu dò cách mặt lon \qty{5}{mm}, tìm xem mỗi số đọc sai khác điện trường tại tâm đầu dò bao nhiêu. (d) Tâm đầu dò phải cách mặt lon bao xa để sai khác dưới 0,1 %?
:::

::: figure fig:bnd-exr-probe {fig=e4-01-exr-probe width=0.8}
Đầu dò gồm hai ghim cách nhau $2\delta$ đặt gần một lon bán kính $a$, nhìn từ trên xuống, trong điện trường $E_0$ hướng từ trái sang phải. Trên trục, phía trước lon để trần, hai ghim nằm dọc theo đường sức (các chấm màu mực). Ở bên sườn lon quấn băng dính, chúng cũng nằm dọc theo điện trường, vắt ngang qua đường thẳng kẻ từ tâm lon (các chấm màu nhấn). Khoảng cách $s$ tính từ trục lon đến tâm đầu dò.
:::
