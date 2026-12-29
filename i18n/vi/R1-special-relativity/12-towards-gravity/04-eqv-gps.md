---
title: "Đồng hồ trên quỹ đạo: 38 µs mỗi ngày"
source: content/R1-special-relativity/12-towards-gravity/04-eqv-gps.md
source_hash: "e9531cd8"
translator: agent
reviewed_by: ""
---

Các đồng hồ của GPS bay ở độ cao \qty{20200}{km} so với mặt đất. Ở độ cao đó, hấp dẫn bằng $\qty{0.56}{m/s^2}$, tức 1/17 giá trị của nó trên mặt đất. Vì thế quy tắc $gh/c^2$ của @sec:eqv-clocks, với một giá trị duy nhất của $g$, không còn đúng. Các đồng hồ ấy cũng chuyển động với tốc độ \qty{3.9}{km/s}. Mục này mở rộng quy tắc cho những độ cao lớn, thêm vào hiệu ứng của tốc độ, và tìm nhịp của một đồng hồ trên một quỹ đạo tròn bất kì. M1 đã nêu hai nhịp mà không chứng minh (M1, @sec:gps-clocks), và Chương 6 đã dùng nhịp tổng (@ex:twn-gps). Ở đây cả hai nhịp đều suy ra từ các chương trước.

## Từ độ cao đến thế năng

Với một độ cao lớn, hãy chia quãng leo thành những lớp mỏng. Trên mỗi lớp, $g$ gần như không đổi, và @eq:eqv-clock-rate nghiệm đúng cho lớp ấy.

::: derivation der:eqv-potential (Nhịp của hai đồng hồ ở hai khoảng cách khác nhau tới Trái Đất)
Cho một đồng hồ ở khoảng cách $r$ tới tâm Trái Đất, và một đồng hồ khác ở $r + dr$. Theo định luật vạn vật hấp dẫn của Newton, hấp dẫn tại đó là $g(r) = GM_E/r^2$. Theo @eq:eqv-clock-rate, đồng hồ ở trên chạy nhanh hơn một phần $g(r)\,dr/c^2$.

Bây giờ hãy lấy một đồng hồ trên mặt đất ở $R$ và một đồng hồ ở $r$. Đặt một chuỗi đồng hồ giữa chúng, mỗi chiếc cao hơn chiếc trước một lớp mỏng. Nhịp của mỗi đồng hồ bằng nhịp của đồng hồ ngay dưới nó nhân với $1 + g\,dr/c^2$. Mỗi phần đều nhỏ xíu, nên ở bậc nhất các phần cộng lại với nhau. Đồng hồ ở $r$ chạy nhanh hơn đồng hồ ở $R$ một phần

$$
\frac{1}{c^2}\int_R^r \frac{GM_E}{r'^2}\,dr' = \frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{1}{r} \right) .
$$ {#eq:eqv-potential}
:::

Vế phải là hiệu của thế hấp dẫn $-GM_E/r$ của M1 giữa hai nơi, chia cho $c^2$. Với một độ cao nhỏ $h = r - R$, nó bằng $GM_E h/(R^2c^2) = gh/c^2$, tức quy tắc của @sec:eqv-clocks. Với một độ cao lớn, nó nhỏ hơn, vì hấp dẫn yếu dần khi đồng hồ leo lên. Ở xa Trái Đất, phần lợi thôi không tăng nữa. Một đồng hồ đứng yên ở rất xa chạy nhanh hơn đồng hồ trên mặt đất một phần $GM_E/(Rc^2) = 7{,}0 \times 10^{-10}$, tức \qty{60}{\micro s} mỗi ngày.

## Tốc độ và độ cao cùng lúc

Theo M1, một vệ tinh trên một đường tròn bán kính $r$ chuyển động với tốc độ $v$ thỏa mãn $v^2 = GM_E/r$. Hãy lấy hệ quy chiếu của tâm Trái Đất, với các trục không quay theo Trái Đất, như ở @sec:twn-clocks-flown. Trong hệ ấy, theo @eq:pst-gamma-small, đồng hồ của vệ tinh chạy chậm đi một phần $v^2/2c^2 = GM_E/(2rc^2)$. Tạm bỏ qua sự quay của Trái Đất, để đồng hồ trên mặt đất đứng yên trong hệ này. Khi đó hai hiệu ứng cộng lại, và đồng hồ của vệ tinh chạy nhanh hơn đồng hồ trên mặt đất một phần

$$
\frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{1}{r} \right) - \frac{GM_E}{2rc^2} = \frac{GM_E}{c^2}\left( \frac{1}{R} - \frac{3}{2r} \right) .
$$ {#eq:eqv-orbit}

Hai số hạng ngược chiều nhau. Trên một quỹ đạo thấp, tốc độ thắng, và đồng hồ của vệ tinh chạy chậm hơn. Trên một quỹ đạo cao, độ cao thắng, và đồng hồ chạy nhanh hơn. Chúng triệt tiêu nhau ở $r = 3R/2$, cao hơn mặt đất khoảng \qty{3200}{km}. @fig:eqv-orbit vẽ hai hiệu ứng và tổng của chúng theo độ cao của quỹ đạo.

::: figure fig:eqv-orbit {fig=r1-12-orbit width=1 interactive=eqv-orbit}
Phần nhanh hơn mỗi ngày của một đồng hồ trên quỹ đạo tròn so với một đồng hồ trên mặt đất, tính bằng micrô giây mỗi ngày. Trục ngang là độ cao của quỹ đạo so với mặt đất, tính bằng nghìn kilômét. Trái Đất là một quả cầu bán kính \qty{6371}{km} không quay. Đường cong phía trên là phần nhanh hơn do độ cao, tăng dần tới \qty{60}{\micro s} mỗi ngày ở rất xa. Đường cong phía dưới là phần chậm đi do tốc độ. Đường cong màu nhấn là tổng của chúng. Nó cắt giá trị không ở độ cao \qty{3186}{km}, với trạm vũ trụ ở phía dưới, còn các vệ tinh GPS và các vệ tinh địa tĩnh ở phía trên.
:::

::: example ex:eqv-gps-sum (38 µs mỗi ngày của GPS)
*Bài toán.* Một vệ tinh GPS bay vòng ở khoảng cách $r = \qty{26562}{km}$ tới tâm Trái Đất. Lấy $GM_E = \qty{3.986e14}{m^3/s^2}$, $R = \qty{6371}{km}$, một ngày dài \qty{86400}{s}, và bỏ qua sự quay của Trái Đất. (a) Mỗi ngày, đồng hồ của nó chạy nhanh hơn bao nhiêu do độ cao? (b) Nó chạy chậm đi bao nhiêu do tốc độ? (c) Tìm phần nhanh hơn tổng cộng, và quãng đường ánh sáng đi được trong thời gian đó. (d) Quy tắc $gh/c^2$, với $g$ trên mặt đất, cho phần nhanh hơn do độ cao bằng bao nhiêu?

*Lời giải.* Độ dài $GM_E/c^2 = 3{,}986 \times 10^{14}/(8{,}988 \times 10^{16}) = \qty{4.435e-3}{m}$ có mặt trong mỗi số hạng.

(a) Theo @eq:eqv-potential, phần ấy bằng

$$
4.435 \times 10^{-3} \left( \frac{1}{6.371 \times 10^6} - \frac{1}{2.6562 \times 10^7} \right) = 4.435 \times 10^{-3} \times 1.1931 \times 10^{-7} = 5.292 \times 10^{-10} .
$$

Trong một ngày, đồng hồ nhanh hơn $5{,}292 \times 10^{-10} \times 86\,400 = \qty{45.7}{\micro s}$.

(b) Phần ấy bằng $GM_E/(2rc^2) = 4{,}435 \times 10^{-3}/(2 \times 2{,}6562 \times 10^7) = 8{,}35 \times 10^{-11}$. Trong một ngày, đồng hồ chậm đi \qty{7.2}{\micro s}. Tốc độ là $\sqrt{GM_E/r} = \qty{3874}{m/s}$, đúng tốc độ của @ex:twn-gps.

(c) Phần nhanh hơn tổng cộng là $45{,}7 - 7{,}2 = \qty{38.5}{\micro s}$ mỗi ngày. Trong thời gian đó, ánh sáng đi được $3{,}85 \times 10^{-5} \times 2{,}998 \times 10^8 = \qty{11.5}{km}$.

(d) Trên mặt đất $g = GM_E/R^2 = \qty{9.82}{m/s^2}$, và độ cao là $r - R = \qty{20191}{km}$. Quy tắc cho $9{,}82 \times 2{,}0191 \times 10^7/(8{,}988 \times 10^{16}) = 2{,}21 \times 10^{-9}$, tức \qty{191}{\micro s} mỗi ngày, lớn gấp bốn lần giá trị đúng.

*Kiểm tra.* Theo @eq:eqv-orbit, phần tổng cộng là $4{,}435 \times 10^{-3} \times (1/(6{,}371 \times 10^6) - 1{,}5/(2{,}6562 \times 10^7)) = 4{,}457 \times 10^{-10}$, tức \qty{38.5}{\micro s} mỗi ngày, như ở (c).
:::

Con số \qty{38.5}{\micro s} khớp với M1 (@ex:gps-clocks), nơi hai nhịp được coi là đã biết. Một máy thu dùng các đồng hồ lệch chừng ấy sẽ đặt mình cách vị trí thật hàng kilômét chỉ trong một ngày.

## Mặt đất và quỹ đạo, xét kĩ hơn

Có hai hiệu ứng đã bị bỏ qua. Thứ nhất, Trái Đất quay, và một đồng hồ trên mặt đất ở xích đạo chuyển động với tốc độ \qty{465}{m/s} trong hệ quy chiếu của tâm. Trái Đất cũng phình ra ở xích đạo. Vì thế một đồng hồ ở mực nước biển tại đó xa tâm hơn một đồng hồ ở cực \qty{21}{km}. Tốc độ làm đồng hồ ở xích đạo chạy chậm đi, còn độ cao lớn hơn làm nó chạy nhanh lên. Hai hiệu ứng cân bằng nhau: mọi đồng hồ ở mực nước biển đều có cùng nhịp, ở mọi vĩ độ [@ashby2003]. Mặt biển là một mặt đẳng thế trong hệ quy chiếu quay theo Trái Đất, nơi thế năng gồm cả số hạng li tâm của M1.

Vậy nhịp của mặt đất phải lấy từ thế của mặt biển. Theo thế ấy, các đồng hồ ở mực nước biển chạy chậm hơn một đồng hồ đứng yên ở rất xa một phần $6{,}9693 \times 10^{-10}$ [@ashby2003]. Một quả cầu không quay cho $GM_E/(Rc^2) = 6{,}9613 \times 10^{-10}$. Với giá trị của mặt biển, phần nhanh hơn tổng cộng là $4{,}4647 \times 10^{-10}$, tức \qty{38.6}{\micro s} mỗi ngày, đúng con số của @ex:twn-gps. Trước khi phóng, các đồng hồ GPS được chỉnh để chạy chậm đi đúng phần này, ở \qty{10.22999999543}{MHz} thay vì \qty{10.23}{MHz}.

Thứ hai, các quỹ đạo không phải là đường tròn chính xác. Một quỹ đạo có tâm sai $e$ lần lượt đưa vệ tinh lại gần và ra xa Trái Đất, và vệ tinh chuyển động nhanh hơn khi ở gần. Cả hai hiệu ứng làm đồng hồ của nó lần lượt nhanh lên và chậm đi dọc theo quỹ đạo. Với $e = 0{,}01$, đồng hồ chạy sớm và muộn tới \qty{23}{ns}, ứng với quãng đường \qty{6.9}{m} [@ashby2003]. Hệ thống không chỉnh các đồng hồ cho hiệu ứng này. Mỗi máy thu tính số hạng ấy từ quỹ đạo và hiệu chỉnh nó.

::: check chk:eqv-gps
1. Một đồng hồ được mang lên đỉnh Everest, ở độ cao \qty{8.8}{km}. Mỗi ngày, nó chạy nhanh hơn một đồng hồ ở mực nước biển bao nhiêu?
2. Các vệ tinh Galileo bay vòng ở khoảng cách \qty{29600}{km} tới tâm. Với dữ liệu của @ex:eqv-gps-sum, hãy tìm phần nhanh hơn tổng cộng mỗi ngày của các đồng hồ của chúng.
3. Từ @eq:eqv-orbit, hãy chứng tỏ rằng đồng hồ của một vệ tinh bay sát mặt đất, ở $r = R$, chậm đi \qty{30}{\micro s} mỗi ngày.
4. Vì sao quy tắc $gh/c^2$ dùng được cho tòa tháp của @sec:eqv-clocks nhưng không dùng được cho GPS?
:::
