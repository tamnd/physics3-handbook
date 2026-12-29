---
title: Lời giải
source: content/R1-special-relativity/12-towards-gravity/solutions.md
source_hash: "3bd83561"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eqv-ready
1. Độ nhanh là $g\tau/c = 0{,}5/0{,}9684 = 0{,}516$. Theo @der:lrt-rocket, tốc độ là $\tanh 0{,}516 = 0{,}475$, tức $0{,}475c$.
2. Theo @eq:dop-series, phần ấy là $v/c = 30/(2{,}998 \times 10^8) = 1{,}0 \times 10^{-7}$.
3. Theo @eq:pst-gamma-small, nó chạy chậm đi một phần $v^2/(2c^2) = 3900^2/(2 \times 8{,}988 \times 10^{16}) = 8{,}5 \times 10^{-11}$.
4. Trên bàn, nó chỉ $g$, khoảng \qty{9.8}{m/s^2}, hướng lên. Trong lúc rơi tự do, nó chỉ không.
:::

::: answer chk:eqv-acceleration
1. Ở $0{,}6c$, $\gamma = 1{,}25$ và $\gamma^3 = 1{,}95$. Theo @eq:eqv-proper-acceleration, gia tốc riêng là \qty{1.95e15}{m/s^2}.
2. Ở $0{,}8c$, $\gamma = 5/3$ và $\gamma^2 = 2{,}78$. Gia tốc kế chỉ \qty{2.78e17}{m/s^2}, hướng vào tâm.
3. Sau một năm của Trái Đất, $gt/c = 1/0{,}9684 = 1{,}033$. Theo @eq:eqv-speed, $v/c = 1{,}033/\sqrt{1 + 1{,}033^2} = 0{,}718$, tức $0{,}718c$.
4. Thông điệp cuối cùng rời Trái Đất ở thời điểm $c/(10g) = 0{,}09684$ năm sau lúc xuất phát, tức 35,4 ngày.
:::

::: answer chk:eqv-principle
1. Cả hai đều chỉ $g$, khoảng \qty{9.8}{m/s^2}, hướng về phía trần. Không: theo nguyên lí tương đương, không phép đo nào trong một căn phòng nhỏ phân biệt được hai trường hợp.
2. Ánh sáng cần $30/(2{,}998 \times 10^8) = \qty{1.0e-7}{s}$ để đi qua phòng. Trong thời gian đó, nó rơi $\frac{1}{2}gt^2 = 0{,}5 \times 9{,}81 \times (1{,}0 \times 10^{-7})^2 = \qty{4.9e-14}{m}$.
3. Không. Xét một hệ quy chiếu rơi cùng trạm và không quay, rồi thả cây bút đứng yên trong hệ ấy. Cách khối tâm \qty{50}{m}, lực thủy triều gây gia tốc khoảng \qty{1.3e-4}{m/s^2}, nên cây bút di chuyển \qty{0.23}{m} ngay trong phút đầu tiên. Nó trôi đi và va vào vách từ rất lâu trước khi hết một giờ. Nếu gia tốc không đổi, trong một giờ cây bút sẽ đi $\frac{1}{2} \times 1{,}3 \times 10^{-4} \times 3600^2$, khoảng \qty{840}{m}. Với thời gian dài như vậy, con số ấy chỉ là ước lượng thô, vì gia tốc thay đổi khi cây bút di chuyển. Trạm còn quay một vòng trong mỗi vòng quỹ đạo, và so với vách trạm, gia tốc kéo vật ra xa khối tâm là $3GM_E d/r^3$, khoảng \qty{1.9e-4}{m/s^2}.
4. Các hiệu ứng nhỏ lớn dần theo thời gian. Một độ trôi $\frac{1}{2}at^2$, do một gia tốc thủy triều nhỏ $a$, trở nên lớn nếu ta chờ đủ lâu, như ở câu 3.
:::

::: answer chk:eqv-clocks
1. Ánh sáng đi xuống một độ cao $h = \qty{30}{m}$. Theo @eq:eqv-rocket-shift, sàn nhận nó với tần số cao hơn một phần $gh/c^2 = 9{,}81 \times 30/(8{,}988 \times 10^{16}) = 3{,}27 \times 10^{-15}$. Tức là cao hơn $4{,}74 \times 10^{14} \times 3{,}27 \times 10^{-15} = \qty{1.55}{Hz}$.
2. Nhịp chênh nhau $9{,}81 \times 1{,}7/(8{,}988 \times 10^{16}) = 1{,}86 \times 10^{-16}$. Trong 80 năm, tức \qty{2.52e9}{s}, đồng hồ ở đầu nhanh hơn \qty{4.7e-7}{s}, khoảng nửa micrô giây.
3. Nhịp chênh nhau $9{,}81 \times 300/(8{,}988 \times 10^{16}) = 3{,}27 \times 10^{-14}$. Trong 10 ngày, tức \qty{8.64e5}{s}, đồng hồ nhanh hơn \qty{2.8e-8}{s}, hay \qty{28}{ns}.
4. Các tia leo lên tới nơi với tần số thấp hơn vạch của chất hấp thụ. Một nguồn chuyển động về phía chất hấp thụ làm tần số của chúng tăng lên nhờ hiệu ứng Doppler. Với tốc độ thích hợp, nó đưa các tia trở lại đúng vạch.
:::

::: answer chk:eqv-gps
1. Theo @eq:eqv-shift, nhịp chênh nhau $9{,}81 \times 8800/(8{,}988 \times 10^{16}) = 9{,}6 \times 10^{-13}$. Trong một ngày dài \qty{86400}{s}, đồng hồ nhanh hơn \qty{83}{ns}.
2. Độ cao cho \qty{47.2}{\micro s} và tốc độ lấy đi \qty{6.5}{\micro s}, nên phần nhanh hơn tổng cộng là \qty{40.7}{\micro s} mỗi ngày.
3. Ở $r = R$, biểu thức trong ngoặc của @eq:eqv-orbit là $1/R - 3/(2R) = -1/(2R)$. Vậy nhịp là $-GM_E/(2Rc^2) = -4{,}435 \times 10^{-3}/(2 \times 6{,}371 \times 10^6) = -3{,}48 \times 10^{-10}$. Trong một ngày, con số ấy là \qty{-30}{\micro s}.
4. Quy tắc $gh/c^2$ giả thiết $g$ như nhau ở mọi độ cao. Qua \qty{22.5}{m} của tòa tháp, $g$ thay đổi bảy phần triệu. Qua \qty{20200}{km} lên tới GPS, $g$ giảm xuống còn 0,06 lần giá trị trên mặt đất. Vì thế quy tắc cho phần nhanh hơn lớn gấp bốn lần giá trị đúng.
:::

::: answer chk:eqv-r2
1. Theo @eq:eqv-light-tilt, $\alpha = 9{,}81 \times 30/(8{,}988 \times 10^{16}) = 3{,}27 \times 10^{-15}$ radian.
2. Độ uốn tỉ lệ với $1/b$, nên nó bằng một nửa độ uốn ở mép Mặt Trời, $0{,}875/2 = 0{,}438$ giây cung. Thuyết tương đối rộng cho gấp đôi, tức 0,875 giây cung.
3. $\theta = 2 \times 1{,}327 \times 10^{20}/((8{,}988 \times 10^{16}) \times (6{,}371 \times 10^6)) = 4{,}635 \times 10^{-4}$ radian, tức 95,6 giây cung. Thuyết tương đối rộng cho 191 giây cung.
4. Mỗi quả bóng rơi về phía tâm Trái Đất, theo đường riêng của nó. Một hệ quy chiếu rơi cùng một quả bóng giữ quả ấy đứng yên. Nhưng quả kia rơi theo một đường khác và tiến lại gần nó. Không có hệ quy chiếu nào đi theo được cả hai đường.
:::

::: answer chk:eqv-fall-lab
1. $T = \sqrt{2 \times 0{,}60/9{,}81} = \qty{0.350}{s}$. Với 200 lần đọc mỗi giây, khoảng 70 số đọc nằm dưới $g/2$.
2. Bằng không. Điện thoại đứng yên trong một khoảnh khắc, nên không khí không đẩy nó, và chỉ có trọng lực tác dụng lên nó.
3. $g = 2 \times 1{,}00/0{,}445^2 = \qty{10.1}{m/s^2}$, cao hơn giá trị đúng 3 phần trăm. Một lần vượt qua $g/2$ đã bị ghi muộn ở đầu lần rơi hoặc sớm ở cuối lần rơi.
4. Không khí đẩy với lực $\tfrac{1}{2}\rho C_\mathrm{d} A v^2$, và lực này tăng khi điện thoại rơi nhanh dần. Số chỉ là lực đẩy ấy tính cho mỗi kilôgam, tức $kv^2$.
:::

## Bài tập

::: answer exr:eqv-ring-electron
(a) $\gamma = 5870$. (b) \qty{8.99e14}{m/s^2}. (c) \qty{3.10e22}{m/s^2}.
:::

::: solution exr:eqv-ring-electron
(a) $\gamma = E/(mc^2) = 3000/0{,}511 = 5870$.

(b) Electron chuyển động với tốc độ $c$, sai khác chưa tới một phần $10^7$. Gia tốc hướng tâm của nó là $v^2/r = (2{,}998 \times 10^8)^2/100 = \qty{8.99e14}{m/s^2}$.

(c) Gia tốc vuông góc với chuyển động. Theo @eq:eqv-proper-acceleration, gia tốc riêng gấp $\gamma^2 = 3{,}45 \times 10^7$ lần, tức \qty{3.10e22}{m/s^2}.
:::

::: answer exr:eqv-linac
(a) \qty{3.52e18}{m/s^2}, khoảng $3{,}6 \times 10^{17}\,g$. (b) \qty{3.5e9}{m/s^2}. (c) Khoảng \qty{12}{m/s}.
:::

::: solution exr:eqv-linac
(a) Trong hệ quy chiếu mà electron đứng yên ở một thời điểm, điện trường vẫn là \qty{20}{MV/m}. Ở đó lực là $eE$ và định luật Newton nghiệm đúng. Vậy gia tốc riêng là $eE/m = 1{,}602 \times 10^{-19} \times 2{,}0 \times 10^7/(9{,}109 \times 10^{-31}) = \qty{3.52e18}{m/s^2}$. Chia cho $g$, nó bằng $3{,}6 \times 10^{17}$.

(b) Theo @eq:eqv-proper-acceleration, gia tốc trong phòng thí nghiệm bằng gia tốc riêng chia cho $\gamma^3 = 10^9$. Kết quả là \qty{3.5e9}{m/s^2}.

(c) Electron đi qua \qty{1}{m} trong $1/c = \qty{3.34e-9}{s}$. Tốc độ của nó tăng thêm $3{,}5 \times 10^9 \times 3{,}34 \times 10^{-9}$, khoảng \qty{12}{m/s}. Năng lượng của nó tăng thêm \qty{20}{MeV} trên cùng mét ấy, gần như toàn bộ dưới dạng một $\gamma$ lớn hơn.
:::

::: answer exr:eqv-simultaneity
(a) $v = c\tanh\phi = c\,ct/X$. (b) Đường thẳng đi qua sự kiện $X = 0$, $t = 0$. (c) Khoảng cách là $c^2/g$.
:::

::: solution exr:eqv-simultaneity
(a) Theo @der:lrt-rocket, tốc độ là $c\tanh\phi$. Đường vũ trụ cho $\tanh\phi = \sinh\phi/\cosh\phi = ct/X$. Vậy $v = c\,ct/X$.

(b) Cho tên lửa ở sự kiện $(X_1, ct_1)$. Trục không gian của hệ quy chiếu của nó là đường thẳng $ct - ct_1 = \beta(X - X_1)$, với $\beta = ct_1/X_1$ theo (a). Tại $X = 0$, ta được $ct = ct_1 - (ct_1/X_1)X_1 = 0$. Vậy đường thẳng đi qua sự kiện $X = 0$, $t = 0$.

(c) Dọc theo đường thẳng này, thời gian trong hệ quy chiếu của tên lửa không đổi, nên khoảng cách trong hệ ấy là khoảng của @eq:std-interval. Từ sự kiện gốc tới tên lửa, khoảng ấy bằng $\sqrt{X_1^2 - c^2t_1^2} = c^2/g$ theo @eq:eqv-hyperbola. Điều này đúng ở mọi $\tau$.
:::

::: answer exr:eqv-andromeda
(a) $\gamma = 1{,}29 \times 10^6$. (b) 28,6 năm. (c) Khoảng 2 500 002 năm.
:::

::: solution exr:eqv-andromeda
(a) Năng lượng của tên lửa tăng thêm $mg$ trên mỗi mét, nên $\gamma = 1 + x/(c^2/g)$. Ở điểm giữa, $x = 1{,}25 \times 10^6$ năm ánh sáng, và $\gamma = 1 + 1{,}25 \times 10^6/0{,}9684 = 1{,}29 \times 10^6$.

(b) Theo @der:lrt-rocket, $\gamma = \cosh(g\tau/c)$. Với $\gamma$ lớn, $g\tau/c = \ln(2\gamma) = \ln(2{,}58 \times 10^6) = 14{,}76$. Vậy nửa chuyến đi kéo dài $0{,}9684 \times 14{,}76 = 14{,}3$ năm theo phi hành đoàn, và cả chuyến đi kéo dài 28,6 năm.

(c) Theo @eq:lrt-rocket, $t = (c/g)\sinh(g\tau/c)$, và với $\gamma$ lớn thì $\sinh$ gần bằng $\cosh$. Vậy nửa chuyến đi kéo dài $0{,}9684 \times 1{,}29 \times 10^6$ năm, tức $1{,}25 \times 10^6$ năm cộng thêm khoảng một năm. Cả chuyến đi kéo dài khoảng 2 500 002 năm. Tên lửa chuyển động với tốc độ gần bằng $c$ trong suốt thời gian, trừ năm đầu và năm cuối.
:::

::: answer exr:eqv-late-message
(b) Với $t_e = 0{,}5$ năm: $t = 0{,}767$ năm, theo phi hành đoàn là 0,703 năm. Với $t_e = 0{,}9$ năm: $t = 6{,}82$ năm, theo phi hành đoàn là 2,57 năm. (c) Thời gian tăng lên không giới hạn.
:::

::: solution exr:eqv-late-message
(a) Đặt $a = c/g$, đo khoảng cách bằng năm ánh sáng và thời gian bằng năm, để $c = 1$. Thông điệp rời $X = a$ ở thời điểm $t_e$, nên nó đi theo đường $X = a + t - t_e$. Nó gặp tên lửa ở nơi $(a + t - t_e)^2 - t^2 = a^2$. Khai triển, ta được $(a - t_e)^2 + 2t(a - t_e) = a^2$. Vậy $t = [a^2 - (a - t_e)^2]/[2(a - t_e)] = t_e(2a - t_e)/[2(a - t_e)]$.

(b) Với $t_e = 0{,}5$, $t = 0{,}5 \times 1{,}4368/(2 \times 0{,}4684) = 0{,}767$ năm. Thời gian của phi hành đoàn là $a \operatorname{arsinh}(t/a) = 0{,}9684 \times \operatorname{arsinh} 0{,}792 = 0{,}703$ năm. Với $t_e = 0{,}9$, $t = 0{,}9 \times 1{,}0368/(2 \times 0{,}0684) = 6{,}82$ năm, và thời gian của phi hành đoàn là $0{,}9684 \times \operatorname{arsinh} 7{,}04 = 2{,}57$ năm.

(c) Mẫu số $a - t_e$ tiến tới không, nên thông điệp tới càng lúc càng muộn. Một thông điệp gửi ở thời điểm $c/g$ hoặc sau đó không bao giờ tới: nó chạy dọc theo chân trời của @fig:eqv-hyperbola hoặc ở phía sau chân trời.
:::

::: answer exr:eqv-rocket-laser
(a) Thấp hơn \qty{5.46}{Hz}, tức một phần $1{,}09 \times 10^{-14}$. (b) \qty{0.34}{\micro s}.
:::

::: solution exr:eqv-rocket-laser
(a) Ánh sáng leo lên, nên máy dò thấy tần số thấp hơn. Phần ấy là $gh/c^2 = 9{,}81 \times 100/(8{,}988 \times 10^{16}) = 1{,}0915 \times 10^{-14}$. Độ dịch là $5{,}0 \times 10^{14} \times 1{,}0915 \times 10^{-14} = \qty{5.46}{Hz}$.

(b) Theo @eq:eqv-clock-rate, đồng hồ ở đỉnh chạy nhanh hơn cùng một phần như vậy. Trong một năm, tức \qty{3.156e7}{s}, nó nhanh hơn \qty{3.4e-7}{s}.
:::

::: answer exr:eqv-tower-down
(a) Cao hơn, một phần $2{,}46 \times 10^{-15}$. (b) Ra xa chất hấp thụ, với tốc độ \qty{0.74}{\micro m/s}.
:::

::: solution exr:eqv-tower-down
(a) Các tia rơi xuống. Theo @eq:eqv-shift với $-h$ thay cho $h$, chúng tới nơi với tần số cao hơn một phần $gh/c^2 = 9{,}81 \times 22{,}5/(8{,}988 \times 10^{16}) = 2{,}46 \times 10^{-15}$.

(b) Một nguồn chuyển động ra xa làm tần số giảm đi một phần $v/c$ (@eq:dop-series). Nó phải chuyển động với tốc độ $v = gh/c = 9{,}81 \times 22{,}5/(2{,}998 \times 10^8) = \qty{7.4e-7}{m/s}$.
:::

::: answer exr:eqv-sun
(a) Thấp hơn một phần $2{,}12 \times 10^{-6}$. (b) \qty{636}{m/s}. (c) Dời \qty{1.11}{pm}, về phía bước sóng dài hơn.
:::

::: solution exr:eqv-sun
(a) Ở xa Mặt Trời, $1/r$ bằng không. Vậy @eq:eqv-potential cho $GM_\odot/(Rc^2) = 1{,}327 \times 10^{20}/(6{,}957 \times 10^8 \times 8{,}988 \times 10^{16}) = 2{,}12 \times 10^{-6}$. Một đồng hồ trên Mặt Trời chạy chậm đi một phần như vậy, và ánh sáng từ đó tới nơi với tần số thấp hơn cùng một phần.

(b) Độ dịch Doppler là $v/c$, nên $v = 2{,}12 \times 10^{-6} \times 2{,}998 \times 10^8 = \qty{636}{m/s}$.

(c) Bước sóng tăng thêm cùng một phần, tức $525{,}0 \times 2{,}12 \times 10^{-6} = \qty{1.11e-3}{nm}$, hay \qty{1.11}{pm}. Chuyển động của khí ở bề mặt Mặt Trời làm các vạch dịch đi những lượng tương tự, nên phép đo rất khó.
:::

::: answer exr:eqv-long-rocket
(a) $c^2/X_0$. (b) $X_0(\phi_2 - \phi_1)/c$. (c) Tỉ số của hai đồng hồ là $(c^2/g + h)/(c^2/g) = 1 + gh/c^2$. (d) Nó nhỏ hơn $g$ một lượng \qty{1.1e-13}{m/s^2}.
:::

::: hint exr:eqv-long-rocket
Trong @eq:eqv-hyperbola, số ở vế phải là $(c^2/g)^2$; hãy đọc ra $g$ cho đường hypebol có $X_0$. Ở (b), hãy viết đường vũ trụ theo độ nhanh $\phi$ và tìm $d\tau$ từ khoảng.
:::

::: solution exr:eqv-long-rocket
(a) @eq:eqv-hyperbola là đường vũ trụ của một vật có gia tốc riêng $g$, và vế phải của nó là $(c^2/g)^2$. Đường vũ trụ có $X_0$ thì có $X_0$ thay cho $c^2/g$. Vậy gia tốc riêng của nó là $c^2/X_0$.

(b) Viết đường vũ trụ dưới dạng $X = X_0\cosh\phi$, $ct = X_0\sinh\phi$. Khi đó $dX = X_0\sinh\phi\,d\phi$ và $c\,dt = X_0\cosh\phi\,d\phi$. Thời gian của đồng hồ là $c\,d\tau = \sqrt{c^2dt^2 - dX^2} = X_0\,d\phi$. Vậy giữa hai độ nhanh $\phi_1$ và $\phi_2$, đồng hồ đếm được $X_0(\phi_2 - \phi_1)/c$.

(c) Độ nhanh của hệ quy chiếu của tên lửa ở sàn và ở đỉnh là như nhau, vì cả hai nằm trên cùng một đường đồng thời. Sàn có $X_0 = c^2/g$, còn đỉnh có $X_0 = c^2/g + h$. Theo (b), giữa cùng hai đường ấy, hai đồng hồ đếm theo tỉ số $(c^2/g + h)/(c^2/g) = 1 + gh/c^2$. Điều này đúng với mọi $h$.

(d) Theo (a), đỉnh có gia tốc riêng $c^2/(c^2/g + h) = g/(1 + gh/c^2)$. Với $h = \qty{100}{m}$, $gh/c^2 = 1{,}09 \times 10^{-14}$. Vậy gia tốc của đỉnh nhỏ hơn của sàn một lượng $1{,}09 \times 10^{-14} \times 9{,}81 = \qty{1.1e-13}{m/s^2}$.
:::

::: answer exr:eqv-geostationary
(a) \qty{51.1}{\micro s}. (b) \qty{4.5}{\micro s}. (c) \qty{46.5}{\micro s}.
:::

::: solution exr:eqv-geostationary
(a) Theo @eq:eqv-potential, phần nhanh hơn của nhịp là $4{,}435 \times 10^{-3} \times (1/(6{,}371 \times 10^6) - 1/(4{,}2164 \times 10^7)) = 5{,}91 \times 10^{-10}$. Trong một ngày, con số ấy là \qty{51.1}{\micro s}.

(b) Phần chậm đi của nhịp là $GM_E/(2rc^2) = 4{,}435 \times 10^{-3}/(2 \times 4{,}2164 \times 10^7) = 5{,}26 \times 10^{-11}$, tức \qty{4.5}{\micro s} mỗi ngày. Tốc độ là \qty{3.07}{km/s}.

(c) Phần nhanh hơn tổng cộng của nhịp là $5{,}909 \times 10^{-10} - 0{,}526 \times 10^{-10} = 5{,}383 \times 10^{-10}$. Trong một ngày, đồng hồ nhanh hơn \qty{46.5}{\micro s}.
:::

::: answer exr:eqv-orbit-far
(a) $r = 3R/2$. (b) $3GM_E/(2rc^2)$. (c) $2{,}50 \times 10^{-10}$.
:::

::: solution exr:eqv-orbit-far
(a) Biểu thức trong ngoặc của @eq:eqv-orbit, $1/R - 3/(2r)$, bằng không ở $r = 3R/2$.

(b) Theo @eq:eqv-potential, với $r$ thay cho $R$ và đồng hồ ở xa đặt ở vô cùng, một đồng hồ đứng yên ở $r$ chạy chậm hơn đồng hồ ở xa một phần $GM_E/(rc^2)$. Tốc độ trên quỹ đạo, với $v^2 = GM_E/r$, lấy đi thêm $v^2/(2c^2) = GM_E/(2rc^2)$. Tổng là $3GM_E/(2rc^2)$.

(c) Với GPS, $3 \times 4{,}435 \times 10^{-3}/(2 \times 2{,}656 \times 10^7) = 2{,}50 \times 10^{-10}$. Đồng hồ trên mặt đất chạy chậm hơn đồng hồ ở xa một phần $GM_E/(Rc^2) = 6{,}96 \times 10^{-10}$. Hiệu $6{,}96 \times 10^{-10} - 2{,}50 \times 10^{-10} = 4{,}46 \times 10^{-10}$ là nhịp của @eq:eqv-orbit, tức \qty{38.5}{\micro s} mỗi ngày.
:::

::: answer exr:eqv-thrown-clock
(b) \qty{3.8e-16}{s}. (c) Đồng hồ được ném.
:::

::: hint exr:eqv-thrown-clock
Với $h = ut - \frac{1}{2}gt^2$ và $v = u - gt$, hãy tính $\int_0^T h\,dt$ và $\int_0^T v^2\,dt$ với $T = 2u/g$.
:::

::: solution exr:eqv-thrown-clock
(a) Ở độ cao $h$, đồng hồ được ném chạy nhanh hơn một phần $gh/c^2$ (@eq:eqv-clock-rate). Ở tốc độ $v$, nó chạy chậm đi một phần $v^2/(2c^2)$ (@eq:pst-gamma-small). Cả hai đều nhỏ, nên các nhịp cộng lại. Trong cả chuyến bay, nó nhanh hơn một lượng bằng tích phân của $(gh - \frac{1}{2}v^2)/c^2$.

(b) Chuyến bay kéo dài $T = 2u/g$. Số hạng độ cao là $g\int_0^T (ut - \frac{1}{2}gt^2)\,dt = g(uT^2/2 - gT^3/6) = 2u^3/(3g)$. Số hạng tốc độ là $\frac{1}{2}\int_0^T (u - gt)^2\,dt = u^3/(3g)$. Phần nhanh hơn là $u^3/(3gc^2)$. Với $u = \qty{10}{m/s}$, nó bằng $1000/(3 \times 9{,}81 \times 8{,}988 \times 10^{16}) = \qty{3.8e-16}{s}$, trong một chuyến bay dài \qty{2.04}{s} lên cao \qty{5.10}{m}.

(c) Đồng hồ được ném rơi tự do, nên theo nguyên lí tương đương nó là đồng hồ quán tính. Đồng hồ giữ ở độ cao của cú ném luôn bị một bàn tay đẩy lên. Cũng như với cặp sinh đôi của Chương 6, giữa hai sự kiện, đồng hồ quán tính đếm được nhiều thời gian nhất.
:::

::: answer exr:eqv-earth-light
(a) $1{,}392 \times 10^{-9}$ radian. (b) $2{,}78 \times 10^{-9}$ radian.
:::

::: solution exr:eqv-earth-light
(a) Theo @eq:eqv-sun-half với $M = M_E$ và $b = R$,

$$
\theta = \frac{2 \times 3.986 \times 10^{14}}{(8.988 \times 10^{16}) \times (6.371 \times 10^6)} = 1.392 \times 10^{-9} .
$$

Độ uốn là $1{,}392 \times 10^{-9}$ radian, tức $2{,}87 \times 10^{-4}$ giây cung.

(b) Thuyết tương đối rộng cho gấp đôi, tức $2{,}78 \times 10^{-9}$ radian.
:::

::: answer exr:eqv-jupiter
(a) $3{,}943 \times 10^{-8}$ radian. (b) 16,3 mili giây cung. (c) \qty{7.49e10}{m}, tức 108 lần bán kính Mặt Trời.
:::

::: solution exr:eqv-jupiter
(a) Theo @eq:eqv-sun-half, với $b$ là bán kính của Sao Mộc,

$$
\theta = \frac{2 \times 1.26687 \times 10^{17}}{(8.988 \times 10^{16}) \times (7.1492 \times 10^7)} = 3.943 \times 10^{-8} .
$$

(b) Thuyết tương đối rộng cho gấp đôi, tức $7{,}886 \times 10^{-8}$ radian. Nhân với \num{206265}, ta được 0,0163 giây cung, hay 16,3 mili giây cung.

(c) Theo thuyết tương đối rộng, độ uốn do Mặt Trời là $4GM_\odot/(c^2 b)$. Với $GM_\odot/c^2 = \qty{1476}{m}$, độ uốn bằng $7{,}886 \times 10^{-8}$ khi $b = 4 \times 1476/(7{,}886 \times 10^{-8}) = \qty{7.49e10}{m}$. Chia cho \qty{6.957e8}{m}, ta được 108 lần bán kính Mặt Trời. Độ uốn tỉ lệ với $M/b$, và khối lượng Mặt Trời gấp 1048 lần khối lượng Sao Mộc.
:::

::: answer exr:eqv-ball-pair
(a) \qty{3.14}{\micro m}. (b) \qty{1.54e-6}{m/s^2}, và lại được \qty{3.14}{\micro m}.
:::

::: solution exr:eqv-ball-pair
(a) Đường rơi của hai quả bóng gặp nhau ở tâm Trái Đất. Vì thế khoảng cách giữa chúng tỉ lệ với khoảng cách tới tâm. Sau khi rơi một đoạn $h$, khoảng cách là $d(R - h)/R$. Nó đã giảm đi $dh/R = 1{,}00 \times 20{,}0/(6{,}371 \times 10^6) = \qty{3.14e-6}{m}$.

(b) Mỗi quả bóng cách điểm giữa một khoảng $d/2$, và lực hút $g$ của nó hướng về tâm Trái Đất. Phần lực hút hướng về điểm giữa là $g(d/2)/R$. Vậy mỗi quả bóng tiến về phía quả kia với gia tốc $gd/R = 9{,}81 \times 1{,}00/(6{,}371 \times 10^6) = \qty{1.54e-6}{m/s^2}$. Lần rơi kéo dài $t = \sqrt{2h/g} = \qty{2.02}{s}$. Trong thời gian ấy, khoảng cách giảm đi $\tfrac{1}{2}(gd/R)t^2 = 0{,}5 \times 1{,}54 \times 10^{-6} \times 4{,}08 = \qty{3.14e-6}{m}$.

(c) Với $t^2 = 2h/g$, kết quả của câu (b) là $\tfrac{1}{2}(gd/R)(2h/g) = dh/R$, đúng bằng kết quả của câu (a).
:::

::: answer exr:eqv-corpuscle
(a) $p_\perp = 2GMm/(bc)$, và độ uốn là $p_\perp/(mc) = 2GM/(c^2 b)$. (b) Không. (c) Tốc độ vượt quá $c$ một phần bằng 2,1 phần triệu, nên câu trả lời là có.
:::

::: hint exr:eqv-corpuscle
Phần lực hút theo phương ngang là $GMmb/r^3$, với $r^2 = b^2 + x^2$ và $x = ct$. Trong tích phân theo $x$, hãy đặt $x = b\tan u$.
:::

::: solution exr:eqv-corpuscle
(a) Chọn gốc thời gian ở điểm gần Mặt Trời nhất, để hạt ở vị trí $x = ct$. Phần lực hút theo phương ngang là $GMmb/(b^2 + x^2)^{3/2}$. Động lượng theo phương ngang là tích phân của lực này theo thời gian. Với $dt = dx/c$,

$$
p_\perp = \frac{GMmb}{c} \int_{-\infty}^{\infty} \frac{dx}{(b^2 + x^2)^{3/2}} .
$$

Đặt $x = b\tan u$, khi đó $dx = b\,du/\cos^2 u$ và $b^2 + x^2 = b^2/\cos^2 u$. Biểu thức dưới dấu tích phân trở thành $\cos u\,du/b^2$, và $u$ chạy từ $-\pi/2$ tới $\pi/2$. Tích phân bằng $2/b^2$, nên $p_\perp = 2GMm/(bc)$. Động lượng dọc đường đi là $mc$. Vậy độ uốn là $p_\perp/(mc) = 2GM/(c^2 b)$.

(b) Khối lượng bị triệt tiêu, như với mọi vật rơi theo định luật của Newton. Ánh sáng màu nào, hay hạt có khối lượng bao nhiêu, cũng bị uốn như nhau.

(c) Theo định luật bảo toàn năng lượng, $\tfrac{1}{2}v^2 - GM/b = \tfrac{1}{2}c^2$ tại điểm gần Mặt Trời nhất. Vậy $v^2 = c^2(1 + 2GM/(c^2 b))$, và $v$ vượt quá $c$ một phần $GM/(c^2 b) = 1476/(6{,}957 \times 10^8) = 2{,}1 \times 10^{-6}$. Sự thay đổi tốc độ chỉ làm độ uốn đổi đi một phần cỡ đó, nên gần đúng này tốt. Theo cơ học Newton, hạt sẽ chạy nhanh hơn ánh sáng khi ở gần Mặt Trời, điều mà thuyết tương đối không cho phép. Johann von Soldner đã tìm ra giá trị một nửa theo cách này, trong một bài báo công bố vào những năm đầu thế kỉ XIX [@will2014].
:::

::: answer exr:eqv-fall-time
(a) \qty{0.404}{s}. (b) Khoảng 81. (c) \qty{0.59}{m/s^2}.
:::

::: solution exr:eqv-fall-time
(a) $T = \sqrt{2h/g} = \sqrt{2 \times 0{,}80/9{,}81} = \qty{0.404}{s}$.

(b) Với 200 lần đọc mỗi giây, có $0{,}404 \times 200 = 80{,}8$ số đọc, tức 80 hoặc 81, khoảng 81.

(c) Ở cuối lần rơi, $v^2 = 2gh = \qty{15.7}{m^2/s^2}$. Số chỉ là $kv^2 = 0{,}0375 \times 15{,}7 = \qty{0.59}{m/s^2}$, bằng 6 phần trăm của $g$.
:::

::: answer exr:eqv-toss
(a) \qty{0.40}{s}. (b) \qty{1.98}{m/s}, số chỉ \qty{0.15}{m/s^2}. (c) Khi ở trên không, chỉ có không khí đẩy điện thoại. Lực đẩy nhỏ ấy hướng xuống lúc đi lên và hướng lên lúc đi xuống.
:::

::: solution exr:eqv-toss
(a) Điện thoại lên cao \qty{0.20}{m} trong $\sqrt{2 \times 0{,}20/9{,}81} = \qty{0.202}{s}$, và rơi trở lại trong cùng thời gian ấy. Nó ở trên không \qty{0.404}{s}.

(b) Nó rời tay với tốc độ $v = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 0{,}20} = \qty{1.98}{m/s}$. Khi đó nó chỉ $kv^2 = 0{,}0375 \times 1{,}98^2 = \qty{0.147}{m/s^2}$.

(c) Gia tốc kế đo lực đẩy của mọi thứ trừ trọng lực, tính cho mỗi kilôgam. Khi điện thoại đã rời tay, chỉ có không khí đẩy nó. Điện thoại chậm dần lúc đi lên vì trọng lực kéo nó, và trọng lực không hiện ra trong số chỉ. Không khí đẩy ngược chiều chuyển động, nên hướng xuống lúc đi lên và hướng lên lúc đi xuống. Ở cùng một tốc độ, độ lớn của nó gần như nhau theo cả hai chiều.
:::
