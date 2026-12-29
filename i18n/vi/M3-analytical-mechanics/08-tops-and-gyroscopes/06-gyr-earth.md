---
title: Trái Đất như một con quay
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/06-gyr-earth.md
source_hash: "49b791bd"
translator: agent:m1ch12
reviewed_by: ""
---

Trục của Trái Đất đi một vòng quanh cực hoàng đạo trong khoảng 25 800 năm, như A1 tìm được từ các vì sao (@fig:sky-pole-path), và M1 đã tìm mômen lực cần cho chuyển động ấy, \qty{1.8e22}{N m}. Cả hai đều xuất phát từ tốc độ đo được. Mục này đi theo chiều ngược lại. Nó tìm tốc độ từ hình dạng của Trái Đất và quỹ đạo của Mặt Trời và Mặt Trăng, rồi tìm một sự gật của trục với chu kì 18,6 năm. Số liệu của IERS cho thấy cả hai, và cho thấy lí thuyết ngày nay khớp với chúng tốt đến đâu.

## Lực hút lên chỗ phình

Trái Đất là một con quay đối xứng dẹt, với $C > A$ là các mômen quán tính quanh trục và quanh phương vuông góc với trục (@sec:rgd-free-top). Mặt Trời và Mặt Trăng hút phía gần của chỗ phình mạnh hơn phía xa (@fig:gyr-bulge). Một vật khối lượng $M$ ở khoảng cách $r$, theo một hướng hợp với trục góc $\chi$, có thế năng

$$ U = \mathrm{const} + \frac{3GM}{2r^3}\,(C - A)\cos^2\chi $$

với Trái Đất, đến bậc một theo tỉ số giữa kích thước Trái Đất và $r$ [@goldstein2002classical]. Năng lượng nhỏ nhất khi $\chi = 90^\circ$, lúc vật ở trên xích đạo, nên lực hút có xu hướng quay chỗ phình về phía vật.

Mặt Trời và Mặt Trăng đi vòng nhanh hơn nhiều so với chuyển động của trục, nên trục chỉ cảm nhận giá trị trung bình trên một quỹ đạo. Với quỹ đạo nằm trong mặt phẳng hoàng đạo, trung bình của $\cos^2\chi$ trên một vòng là $\tfrac12\sin^2\varepsilon$, trong đó $\varepsilon$ là độ nghiêng của trục so với cực hoàng đạo. Vậy

$$ \langle U\rangle = \mathrm{const} - \frac{3GM}{4r^3}\,(C - A)\cos^2\varepsilon . $$ {#eq:gyr-earth-potential}

Khi đó Trái Đất là một con quay có độ nghiêng $\theta = \varepsilon$ trong thế năng này. Sự tự quay của nó nhanh, với $p_\psi = C\omega$, nên trục của nó đi theo tốc độ chậm của @eq:gyr-fast-top. Với con quay trong thế năng $U(\theta)$, tốc độ này là $\dot\phi = -U'(\theta)/(p_\psi\sin\theta)$, cho $mgl/(I_3\omega_3)$ với trọng lượng. Ở đây $U'(\varepsilon) = (3GM/2r^3)(C - A)\sin\varepsilon\cos\varepsilon$, và

$$ \dot\phi = -\Omega , \qquad \Omega = \frac{3GM}{2r^3\omega}\,H\cos\varepsilon , \qquad H = \frac{C - A}{C} . $$ {#eq:gyr-earth-rate}

Điều mới là dấu. Trọng lượng kéo con quay xuống, ra xa phương thẳng đứng, và con quay đi vòng cùng chiều tự quay. Mặt Trời và Mặt Trăng kéo trục về phía cực hoàng đạo, và trục đi vòng ngược chiều tự quay, đó là sự trượt về phía tây của các điểm phân trong A1.

::: figure fig:gyr-bulge {fig=m3-08-bulge width=1}
Lực hút lên chỗ phình của Trái Đất, không theo tỉ lệ. (a) Mặt Trăng hút nửa gần của chỗ phình với lực $F_1$ mạnh hơn nửa xa với lực $F_2$, nên lực hút có một mômen lực có xu hướng quay xích đạo vào mặt phẳng quỹ đạo. Mômen lực $\tau$ hướng ra khỏi trang giấy, vuông góc với $\mathbf{L}$ dọc theo trục. (b) Bầu trời quanh cực $K$ của hoàng đạo, nhìn từ phía bắc. Cực $P$ của Trái Đất đi vòng quanh $K$ ở $\varepsilon = 23{,}44^\circ$ trong khoảng 25 700 năm, theo chiều kim đồng hồ, ngược chiều tự quay. Cực $K_\mathrm{M}$ của quỹ đạo Mặt Trăng cách $K$ một góc $5{,}145^\circ$ và đi một vòng quanh nó trong 18,6 năm, còn $P$ gật trên một elip nhỏ quanh vị trí trung bình của nó, ở đây được phóng to nhiều.
:::

Với một vật trên quỹ đạo tròn, $GM/r^3$ là bình phương tốc độ của nó quanh Trái Đất. Với Mặt Trời, đó là $n_\odot^2$, với $n_\odot$ là tốc độ của Mặt Trời. Với Mặt Trăng, $GM/r^3$ chứa khối lượng của nó, với $n_\mathrm{m}^2 = G(M_\oplus + M_\mathrm{m})/r^3$, nên $GM_\mathrm{m}/r^3 = n_\mathrm{m}^2\,\mu/(1 + \mu)$ với $\mu = M_\mathrm{m}/M_\oplus$. Như vậy chỉ có các chu kì và các tỉ số tham gia, và tất cả đều được biết chính xác.

::: example ex:gyr-earth-rate (Tuế sai của Trái Đất từ hình dạng của nó)
*Bài toán.* Tìm tuế sai của Trái Đất theo giây cung mỗi năm. Dùng $H = 3{,}273795\times10^{-3}$, $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010], $\varepsilon = 23{,}4393^\circ$, năm \qty{365.256}{d} và tháng \qty{27.3217}{d} so với các vì sao, và $\mu = 0{,}0123000$. Tìm phần đóng góp của Mặt Trời và của Mặt Trăng, và chu kì của một vòng.

*Ước lượng.* @eq:gyr-earth-rate cho xấp xỉ $n_\odot^2H/\omega$. Với Mặt Trời, $n_\odot = 2\pi/\mathrm{yr} = \qty{2.0e-7}{rad/s}$, và $n_\odot^2H/\omega \approx \qty{1.8e-12}{rad/s}$, tức khoảng \qty{6e-5}{rad/yr}, cỡ mười giây cung mỗi năm. Mặt Trăng đi vòng nhanh gấp 13,4 lần, nên bình phương tốc độ của nó gấp 178 lần của Mặt Trời, nhưng $\mu$ chỉ khoảng $1/81$. Phần của nó hẳn vào khoảng gấp đôi phần của Mặt Trời.

*Lời giải.* Với Mặt Trời, $n_\odot = \qty{1.9910e-7}{rad/s}$, và
$$ \Omega_\odot = \frac{3n_\odot^2}{2\omega}H\cos\varepsilon = \qty{2.449e-12}{rad/s} = \qty{15.94}{″/yr} . $$
Với Mặt Trăng, $n_\mathrm{m} = \qty{2.6617e-6}{rad/s}$, và $n_\mathrm{m}^2\mu/(1 + \mu)$ gấp 2,172 lần $n_\odot^2$, nên $\Omega_\mathrm{m} = \qty{34.62}{″/yr}$. Tổng là $\Omega = \qty{50.56}{″/yr}$, và một vòng đầy đủ $\qty{1296000}{″}$ mất 25 630 năm. Các quỹ đạo không hoàn toàn là đường tròn trong mặt phẳng hoàng đạo. Tâm sai 0,055 của quỹ đạo Mặt Trăng làm trung bình của $1/r^3$ tăng $0{,}45\%$. Độ nghiêng $5{,}145^\circ$ của nó so với mặt phẳng hoàng đạo làm lực hút trung bình giảm theo thừa số $1 - \tfrac32\sin^2 i = 0{,}988$. Với các hiệu chỉnh này, $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$, $\Omega_\odot = \qty{15.95}{″/yr}$, và
$$ \Omega = \qty{50.31}{″/yr} , $$
tức một vòng trong 25 760 năm. Mặt Trăng đóng góp $68\%$ trong đó.

*Kiểm tra.* Mô hình của IAU cho xích đạo quay trên mặt phẳng hoàng đạo cố định của năm 2000 với tốc độ $\qty{5038.48}{″}$ mỗi thế kỉ, tức \qty{50.385}{″/yr} [@capitaine2003]. Kết quả của ta thấp hơn $0{,}15\%$. Tốc độ của A1, \qty{50.288}{″/yr}, còn thấp hơn nữa, vì chính mặt phẳng hoàng đạo cũng chuyển động dưới lực hút của các hành tinh. Điều đó làm các điểm phân dịch đi $\qty{0.10}{″/yr}$ theo chiều ngược lại, và @eq:gyr-earth-rate bỏ qua nó.
:::

Phép thử này tốt đến đâu? Không tốt như vẻ ngoài. Độ dẹt động lực $H$ không thể tìm chỉ từ hình dạng của Trái Đất, vì nó cần $C$ chứ không chỉ $C - A$. Giá trị của IERS được khớp với tuế sai đo được, nên ví dụ cho thấy lí thuyết và các con số của nó phù hợp với nhau, chứ không cho thấy nó tiên đoán được tốc độ. Điều nó thật sự cho biết là bên trong Trái Đất. Quỹ đạo của các vệ tinh cho $J_2 = (C - A)/(M_\oplus R_\mathrm{e}^2) = 1{,}0826\times10^{-3}$, với $R_\mathrm{e}$ là bán kính ở xích đạo [@petit2010], và $J_2/H = C/(M_\oplus R_\mathrm{e}^2) = 0{,}3307$. Một quả cầu có mật độ đều cho $0{,}4$, nên Trái Đất đặc hơn về phía tâm. Từ rất lâu trước khi có vệ tinh, trọng lực đo bằng con lắc đã cho $J_2$ gần như vậy, nên tuế sai đã cho biết điều này trước khi sóng địa chấn cho thấy lõi.

## Sự gật 18,6 năm

Quỹ đạo Mặt Trăng nghiêng một góc $i = 5{,}145^\circ$ so với mặt phẳng hoàng đạo. Mặt Trời cũng hút quỹ đạo ấy, và nút của nó đi lùi dọc hoàng đạo, mỗi vòng 18,6 năm. Mặt Trăng kéo trục Trái Đất về phía cực của quỹ đạo của chính nó, và cực ấy đi vòng quanh cực hoàng đạo trên một đường tròn nhỏ bán kính $i$ (@fig:gyr-bulge). Vậy lực hút của Mặt Trăng đổi hướng với chu kì 18,6 năm, và trục gật với chu kì ấy.

Đặt cực của quỹ đạo Mặt Trăng cách cực hoàng đạo một góc $i$, ở góc $N$ đo dọc hoàng đạo, với $N$ quay với tốc độ $-\nu$, $\nu = 2\pi/(\qty{18.61}{yr})$. Đến bậc một theo $i$, lực hút của Mặt Trăng thêm vào tuế sai trung bình hai tốc độ

$$ \dot\varepsilon = -\Omega_\mathrm{m}\,i\cos N , \qquad \dot\phi = -2\Omega_\mathrm{m}\,i\cot 2\varepsilon\,\sin N , $$

như @exr:gyr-moon-nod tính chi tiết. Vì $N$ quay với tốc độ $-\nu$, lấy tích phân cả hai cho các dao động với chu kì 18,6 năm:

$$ \Delta\varepsilon = \frac{\Omega_\mathrm{m}\sin i}{\nu} , \qquad \Delta\phi = 2\Delta\varepsilon\cot2\varepsilon . $$ {#eq:gyr-earth-nod}

Với $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$ và $\nu = \qty{0.3376}{rad/yr}$, độ nghiêng dao động $\Delta\varepsilon = \qty{9.13}{″}$ về mỗi phía, và góc quay quanh cực dao động $\Delta\phi = \qty{17.09}{″}$. Đây là chương động mà Bradley công bố năm 1748, sau khi quan sát các vì sao suốt một vòng của nút quỹ đạo Mặt Trăng [@bradley1748]. Mô hình của IAU có $\qty{9.205}{″}$ và $\qty{17.206}{″}$ cho số hạng lớn nhất trong chuỗi của nó [@petit2010]. Kết quả của ta thấp hơn $0{,}9\%$ và $0{,}7\%$, phần do các số hạng bậc cao và hình dạng quỹ đạo Mặt Trăng để lại.

Khác với tuế sai, sự gật là một phép thử. Biên độ của nó cần cùng $H$ như tuế sai và không cần thêm số nào, nên khi $H$ đã được khớp với tuế sai, sự gật được tiên đoán. Trên bầu trời, cực nằm cách cực hoàng đạo một góc $\varepsilon$, nên một góc quay $\Delta\phi$ dời nó đi $\Delta\phi\sin\varepsilon$. Trong 18,6 năm, nó vẽ một elip nhỏ quanh vị trí trung bình, với các bán trục $\Delta\varepsilon = \qty{9.13}{″}$ hướng về cực hoàng đạo và $\Delta\phi\sin\varepsilon = \qty{6.80}{″}$ dọc theo đường đi của nó.

## Điều IERS thấy

Mô hình IAU cho vị trí của thiên cực bằng hai góc $X$ và $Y$, là độ lệch của nó về phía điểm phân và theo phương vuông góc với hướng ấy, từ các bảng ở Chương 5 của Quy ước IERS [@petit2010] (bộ dữ liệu `iau-precession`). Tuế sai làm $X$ tăng $\qty{2004.19}{″}$ mỗi thế kỉ, bằng $\qty{5038.48}{″}$ nhân với $\sin\varepsilon$. Trên nền đó, sự gật lớn nhất thêm $\qty{-6.844}{″}\sin\Omega_\mathrm{n}$ vào $X$ và $\qty{9.205}{″}\cos\Omega_\mathrm{n}$ vào $Y$, trong đó $\Omega_\mathrm{n}$ là kinh độ của nút quỹ đạo Mặt Trăng. Đó là hai bán trục của elip, $6{,}80$ và $9{,}13$ theo các số của ta. Chuỗi còn hơn một nghìn số hạng khác. Các số hạng lớn tiếp theo có chu kì nửa năm, \qty{0.52}{″} theo $X$ và \qty{0.57}{″} theo $Y$, và nửa tháng, \qty{0.10}{″}. Lực hút của Mặt Trời lên chỗ phình bằng không khi Mặt Trời đi qua xích đạo và lớn nhất ở các điểm chí, nên nó mạnh lên rồi yếu đi hai lần mỗi năm, còn lực hút của Mặt Trăng thì hai lần mỗi tháng. Các giá trị trung bình của @eq:gyr-earth-potential làm nhẵn mất những nhịp này.

Các kính thiên văn vô tuyến khắp thế giới quan sát các quasar cách xa hàng tỉ năm ánh sáng, và từ thời điểm tín hiệu của chúng đến, IERS tìm ra vị trí thật của cực. Chuỗi số liệu của nó cho vị trí này trong mỗi ngày kể từ năm 1984. Nó cho độ lệch so với mô hình, $\mathrm{d}X$ và $\mathrm{d}Y$ [@iers-eop20c04] (bộ dữ liệu `iers-eop`). @fig:gyr-nod vẽ mô hình và độ lệch.

::: figure fig:gyr-nod {fig=m3-08-nod width=1}
Sự gật của trục Trái Đất. (a) Các độ lệch $X$ và $Y$ của thiên cực trong mô hình IAU, cứ 5 ngày một điểm từ năm 2000 đến 2018,6, sau khi bỏ đi phần tăng đều của $X$ do tuế sai, tính bằng giây cung. Đường liền là tổng các số hạng chính của Mặt Trời và Mặt Trăng; elip nét đứt là riêng số hạng 18,6 năm, $\qty{9.2}{″}$ theo $Y$ và $\qty{6.8}{″}$ theo $X$. Cực đi vòng trên nó theo chiều kim đồng hồ, và số hạng nửa năm thêm các vòng nhỏ. Các chấm đánh dấu các năm 2000, 2005, 2010 và 2015. (b) Độ lệch đo được của cực so với mô hình, $\mathrm{d}X$ và $\mathrm{d}Y$ của IERS từ năm 2000 đến 2026, tính bằng mili giây cung. Nó nằm trong khoảng 1,3 mili giây cung, cỡ một phần năm nghìn của elip.
:::

Từ năm 2000, cực đo được luôn nằm trong khoảng 1,3 mili giây cung quanh mô hình, với căn quân phương 0,23 mili giây cung theo $\mathrm{d}X$ và 0,19 mili giây cung theo $\mathrm{d}Y$. Một mili giây cung là bề rộng của một đồng xu nhìn từ khoảng cách 4000 kilômét. Phần độ lệch còn lại có một thành phần rõ ràng. Đó là một đường tròn cỡ 0,14 mili giây cung, được đi ngược chiều, mỗi vòng khoảng 437 ngày. Đây là chương động tự do của lõi [@petit2010], một dao động lắc tự do của lõi lỏng bên trong lớp manti, giống như dao động lắc Chandler của @sec:rgd-free-top là một dao động lắc tự do của toàn bộ Trái Đất. Biên độ của nó thay đổi theo thời gian và không thể tiên đoán, nên mô hình IAU bỏ qua nó, và IERS đo nó.

::: check chk:gyr-earth
1. Vì sao trục Trái Đất đi vòng ngược chiều tự quay, trong khi con quay trên mặt bàn đi vòng cùng chiều tự quay?
2. Mặt Trời ở xa gấp khoảng 390 lần Mặt Trăng, nhưng phần của Mặt Trăng trong tuế sai chỉ gấp khoảng đôi phần của Mặt Trời. Vì sao?
3. Nếu quỹ đạo Mặt Trăng nằm trong mặt phẳng hoàng đạo, sự gật 18,6 năm sẽ còn lại gì?
:::
