---
title: Lời giải
source: content/T1-thermal-physics/14-statistics/solutions.md
source_hash: "3040bdd5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stt-ready
1. $\ln(ab) = \ln a + \ln b$ và $\ln(a^N) = N\ln a$.
2. Động năng trung bình của chuyển động bay của chúng, $\tfrac32k_\mathrm{B}T$ cho mỗi phân tử.
3. Tăng $R\ln 2 = \qty{5.76}{J/K}$.
4. Entropy của nó đã tăng khi nó tản ra. Trên đường quay về, entropy của một hệ cô lập sẽ phải giảm, và nguyên lí thứ hai cấm điều đó.
5. Độ dốc là $2x(1 - x^2)e^{-x^2}$, nên đỉnh ở $x = 1$.
:::

::: answer chk:stt-microstates
1. Mặt ngửa có thể ở đồng thứ nhất, thứ hai hoặc thứ ba. Vậy có ba trạng thái.
2. $10!/(3!\,7!) = 120$, và xác suất là $120/1024 = 0{,}117$.
3. Ở đây $s = 10$, nên thừa số là $e^{-2 \times 100/100} = e^{-2} = 0{,}135$. Nó hiếm hơn khoảng bảy lần.
4. Nó nhỏ đi mười lần, vì $\sqrt{100} = 10$.
5. Không. Mỗi vé là một trạng thái vi mô duy nhất, và tất cả có cùng xác suất. Chỉ là ta có sẵn một cái tên cho vé này.
:::

::: answer chk:stt-boltzmann-entropy
1. $5 \times 8 = 40$, và $k_\mathrm{B}\ln 40 = k_\mathrm{B}\ln 5 + k_\mathrm{B}\ln 8$.
2. $\Omega = 5!/(4!\,1!) = 5$. Dao động tử thứ nhất giữ 0, 1, 2, 3 hoặc 4 lượng tử, còn dao động tử thứ hai giữ phần còn lại.
3. $3^N$ lần, với $N$ là số phân tử của nó.
4. Độ dốc $1/T$ của A lớn hơn, nên A lạnh hơn, và nhiệt truyền từ B sang A. Bằng số, $1/T = k_\mathrm{B} \times \qty{5e20}{J^{-1}}$ cho \qty{145}{K} với A, còn B có \qty{362}{K}.
5. Ở $q_\mathrm{A} = 120$. Khi đó mỗi dao động tử có trung bình hai lượng tử, trong cả hai chất rắn.
:::

::: answer chk:stt-maxwell-boltzmann
1. $v_\mathrm{p} = \sqrt{2 \times 8{,}314 \times 300/0{,}03200} = \qty{395}{m/s}$ và $\bar{v} = 1{,}128 \times 395 = \qty{446}{m/s}$.
2. Gần như không có chỗ cho các vận tốc chậm. Vỏ cầu bán kính $v$ có thể tích $4\pi v^2\,\mathrm{d}v$, và nó co lại thành không ở $v = 0$.
3. Đỉnh dời tới tốc độ gấp đôi và thấp đi một nửa. Diện tích vẫn bằng 1.
4. \qty{844}{m/s} là $2v_\mathrm{p}$, nên 4,6 % nhanh hơn. \qty{211}{m/s} là $0{,}5v_\mathrm{p}$, và $1 - 0{,}919 = 0{,}081$, tức 8,1 %, chậm hơn.
5. Nitơ. Phân tử của nó nặng hơn và chậm hơn, nên các tốc độ của chúng nằm trong một khoảng hẹp hơn. Diện tích như nhau, vậy đường cong phải cao hơn.
:::

::: answer chk:stt-miller-kusch
1. Tốc độ lọt qua tỉ lệ với tốc độ quay, nên nó bằng $400 \times 3000/1667 = \qty{720}{m/s}$.
2. Nguyên tử bay thẳng, còn rãnh thì xoắn. Chưa tới đầu kia, nguyên tử đã đụng vào thành rãnh.
3. Các tốc độ tăng như $\sqrt T$, nên thừa số là $\sqrt{500/450} = 1{,}054$.
4. Nguyên tử nhanh tới khe thường xuyên hơn, điều này cho một thừa số $v$. Dải tốc độ mà một rãnh cho lọt qua rộng hơn với nguyên tử nhanh, điều này cho thêm một thừa số nữa.
5. $v_\mathrm{m} = \sqrt{4 \times 8{,}314 \times 900/0{,}2044} = \qty{383}{m/s}$.
:::

::: answer chk:stt-beads-lab
1. Định luật dự đoán $240\,e^{-(20/11{,}7)^2} = 13$ hạt, và đếm được $6 + 3 + 1 = 10$ hạt. Độ thăng giáng khoảng $\sqrt{13} = 3{,}6$, nên hai con số khớp nhau.
2. $0{,}90/0{,}0667 = \qty{13.5}{cm/s}$.
3. Không thay đổi. Cả hai tốc độ đều tăng gấp đôi, và tỉ số của chúng vẫn là 1,128.
4. Không có bàn tay, các hạt không nhận thêm năng lượng. Chúng mất dần năng lượng khi lăn và khi va chạm, nên các khung hình về sau cho những hạt chậm hơn.
:::

## Bài tập

::: answer exr:stt-six-coins
(a) 64. (b) 20 và 0,31. (c) 0,11.
:::

::: solution exr:stt-six-coins
(a) $2^6 = 64$.

(b) $\Omega = 6!/(3!\,3!) = 720/36 = 20$, và $P = 20/64 = 0{,}31$.

(c) Năm mặt ngửa có 6 cách và sáu mặt ngửa có 1 cách. Xác suất là $7/64 = 0{,}11$.
:::

::: answer exr:stt-dice
(a) 36. (b) 1, 6 và 4. Tổng dễ gặp nhất là 7. (c) 25 trạng thái vi mô cho tổng 9, và 27 cho tổng 10.
:::

::: hint exr:stt-dice
Ở (c), hãy cho ba con xúc xắc ba màu khác nhau. Các số 1, 2, 6 có thể nằm trên chúng theo bao nhiêu cách? Còn 3, 3, 3 thì sao?
:::

::: solution exr:stt-dice
(a) $6 \times 6 = 36$.

(b) Tổng 2 cần hai mặt một, nên $\Omega = 1$. Tổng 7 có thể là 1 + 6, 2 + 5, 3 + 4 và ba tổng ấy viết ngược lại, nên $\Omega = 6$. Tổng 9 có thể là 3 + 6, 4 + 5, 5 + 4 và 6 + 3, nên $\Omega = 4$. Tổng 7 có nhiều cách nhất, và xác suất của nó là $6/36$, một trong sáu lần tung.

(c) Ba số khác nhau có thể nằm trên ba con xúc xắc theo 6 cách. Nếu hai số bằng nhau thì có 3 cách, và nếu cả ba bằng nhau thì có 1 cách.

Tổng 9 tạo bởi 126, 135 và 234 với 6 cách mỗi bộ, 144 và 225 với 3 cách mỗi bộ, và 333 với 1 cách. Cộng lại là $18 + 6 + 1 = 25$. Tổng 10 tạo bởi 136, 145 và 235 với 6 cách mỗi bộ, cùng 226, 244 và 334 với 3 cách mỗi bộ. Cộng lại là $18 + 9 = 27$. Dân cờ bạc đếm các bộ số, nhưng thứ có xác suất như nhau là các trạng thái vi mô. Bộ 333 làm nên sự khác nhau.
:::

::: answer exr:stt-deck
(a) $8{,}1 \times 10^{67}$. (b) Khoảng $4 \times 10^{-41}$. (c) Nhiều nhất là \qty{2.2e-21}{J/K}. Nhiệt cho \qty{3.3e-3}{J/K}, nhiều hơn $10^{18}$ lần.
:::

::: solution exr:stt-deck
(a) $52 \ln 52 = 205{,}46$ và $\tfrac12\ln(2\pi \times 52) = 2{,}89$, nên $\ln 52! \approx 205{,}46 - 52 + 2{,}89 = 156{,}36$. Tức là $52! \approx e^{156{,}36} = 8{,}1 \times 10^{67}$.

(b) Họ đã xáo $8 \times 10^9 \times 4{,}4 \times 10^{17} = 3{,}5 \times 10^{27}$ lần. Dù mọi lần đều khác nhau, đó cũng chỉ là $3{,}5 \times 10^{27}/(8{,}1 \times 10^{67}) = 4 \times 10^{-41}$ của tất cả các thứ tự. Khi bạn xáo kĩ, chưa ai từng cầm cỗ bài của bạn trước đó.

(c) Một cỗ bài mới nằm theo một thứ tự, còn một cỗ bài đã xáo thì theo thứ tự bất kì trong $52!$ thứ tự. Vậy $\Delta S = k_\mathrm{B}\ln 52! = 1{,}381 \times 10^{-23} \times 156{,}4 = \qty{2.2e-21}{J/K}$. Một jun kia mang tới $1/300 = \qty{3.3e-3}{J/K}$. Sự lộn xộn mà bạn thấy trong các lá bài chẳng là gì so với sự lộn xộn của các nguyên tử trong tấm bìa.
:::

::: answer exr:stt-fluctuation
(a) $2{,}5 \times 10^7$ và 0,02 %. (b) 25 và 20 %. (c) Ở khoảng \qty{0.34}{µm}. (d) Đen, ngay cả ban ngày.
:::

::: hint exr:stt-fluctuation
@eq:stt-width cho độ lệch chuẩn $\tfrac12\sqrt N$. So sánh nó với $N/2$, số phân tử trung bình trong một nửa.
:::

::: solution exr:stt-fluctuation
(a) $N = 2{,}5 \times 10^{25} \times (10^{-6})^3 = 2{,}5 \times 10^7$. Một nửa chứa trung bình $N/2$, với độ lệch chuẩn $\tfrac12\sqrt N$. Tỉ số là $1/\sqrt N = 2{,}0 \times 10^{-4}$, tức 0,02 %.

(b) $N = 2{,}5 \times 10^{25} \times 10^{-24} = 25$, và $1/\sqrt{25} = 0{,}20$, tức 20 %. Trong một khối cỡ này, mật độ không khí không bao giờ yên.

(c) $1/\sqrt N = 10^{-3}$ cần $N = 10^6$. Thể tích là $10^6/(2{,}5 \times 10^{25}) = \qty{4e-20}{m^3}$, và cạnh là \qty{0.34}{µm}.

(d) Trên chiều dài một bước sóng của ánh sáng xanh lam, mật độ không khí thay đổi khoảng một phần nghìn. Chừng ấy đủ để tán xạ một ít ánh sáng ra khỏi đường đi của nó, và vì thế bầu trời sáng và xanh. Trong không khí đều tuyệt đối, ánh sáng sẽ đi thẳng. Bạn sẽ thấy Mặt Trời trên một bầu trời đen.
:::

::: answer exr:stt-mixing
(a) $(2N)!/(N!)^2$. (c) \qty{5.76}{J/K}. (d) Bằng không.
:::

::: hint exr:stt-mixing
Đây là một bài toán về đồng xu: mỗi chỗ có một nguyên tử đồng hoặc một nguyên tử kẽm. Ở (b), $\ln(2N)! \approx 2N\ln(2N) - 2N$ là đủ tốt.
:::

::: solution exr:stt-mixing
(a) Chọn $N$ chỗ cho đồng trong $2N$ chỗ. Kẽm lấy các chỗ còn lại. Theo @eq:stt-binomial, $\Omega = (2N)!/(N!\,N!)$.

(b) Với công thức Stirling, bỏ số hạng cuối của nó vì số hạng ấy nhỏ khi $N$ lớn,
$$ \ln\Omega \approx 2N\ln(2N) - 2N - 2(N\ln N - N) = 2N\ln(2N) - 2N\ln N = 2N\ln 2 . $$
Vậy $S = 2Nk_\mathrm{B}\ln 2$.

(c) Bây giờ $2N = N_\mathrm{A}$, và $S = R\ln 2 = \qty{5.76}{J/K}$.

(d) Nếu mọi nguyên tử giống hệt nhau, chỉ có một cách lấp đầy các chỗ. $\Omega = 1$ và entropy trộn bằng không. Không khí ở hai phòng thuộc cùng một loại. Khi cửa mở, các phân tử đi qua theo cả hai chiều. Nhưng đổi chỗ hai phân tử giống nhau không cho trạng thái vi mô mới, nên entropy vẫn như cũ.
:::

::: answer exr:stt-two-small-solids
(a) Các tích là 5, 8, 9, 8, 5. (b) Cả hai cho 35. (c) 0,26 và 0,14. (d) Không.
:::

::: solution exr:stt-two-small-solids
(a) Một chất rắn có hai dao động tử và $q$ lượng tử có $\Omega = q + 1$.

| $q_\mathrm{A}$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $\Omega_\mathrm{A}$ | 1 | 2 | 3 | 4 | 5 |
| $\Omega_\mathrm{B}$ | 5 | 4 | 3 | 2 | 1 |
| tích | 5 | 8 | 9 | 8 | 5 |

(b) Tổng là 35. Một chất rắn có bốn dao động tử và bốn lượng tử có $7!/(4!\,3!) = 5040/144 = 35$.

(c) Phép chia đều có $9/35 = 0{,}26$, còn trường hợp A không có gì có $5/35 = 0{,}14$.

(d) Không. A có một ít năng lượng trong phần lớn thời gian, nhưng cứ bảy lần nhìn thì một lần nó lại trống không. Với ít lượng tử như thế thì không có chiều nào cả. Nguyên lí thứ hai cần nhiều phần tử.
:::

::: answer exr:stt-solid-heat
(b) 15,8 và \qty{22.2}{J/(mol.K)}. (c) 0,82 và $3{,}4 \times 10^{-4}$. (d) Lớn hơn, nên nhiệt dung của nó nhỏ.
:::

::: hint exr:stt-solid-heat
Ở (a), một mol có $U = 3N_\mathrm{A}\varepsilon/(e^x - 1)$. Lấy đạo hàm theo $T$, với $\mathrm{d}x/\mathrm{d}T = -x/T$.
:::

::: solution exr:stt-solid-heat
(a) Năng lượng là $U = 3N_\mathrm{A}\varepsilon/(e^x - 1)$. Với $\mathrm{d}x/\mathrm{d}T = -x/T$,
$$ C = \frac{\mathrm{d}U}{\mathrm{d}T} = 3N_\mathrm{A}\varepsilon\,\frac{e^x}{(e^x - 1)^2}\,\frac{x}{T} . $$
Mà $\varepsilon/T = k_\mathrm{B}x$ và $N_\mathrm{A}k_\mathrm{B} = R$, và ta có công thức.

(b) Ở \qty{100}{K}, $x = 2{,}4$ và $e^x = 11{,}02$. Vậy $C = 24{,}94 \times 5{,}76 \times 11{,}02/10{,}02^2 = \qty{15.8}{J/(mol.K)}$. Ở \qty{200}{K}, $x = 1{,}2$ và $C = \qty{22.2}{J/(mol.K)}$. Cả hai lệch bảng số không quá 2 %. Một con số 240 là đủ cho cả đoạn tụt xuống.

(c) Ở \qty{300}{K}, $q/N = 1/(e^{0{,}8} - 1) = 0{,}82$. Ở \qty{30}{K}, nó là $1/(e^8 - 1) = 3{,}4 \times 10^{-4}$. Khi lạnh, chỉ một trong 3000 dao động tử giữ một lượng tử.

(d) Liên kết cứng và nguyên tử nhẹ làm nên một dao động tử nhanh, và lượng tử của nó lớn. Với kim cương, $x$ vẫn lớn hơn 1 khá nhiều ở \qty{300}{K}, nên phần lớn dao động tử của nó trống. Vì thế Weber chỉ tìm được một phần tư $3R$.
:::

::: answer exr:stt-magnets
(a) $\Omega = N!/(n!\,(N - n)!)$ và $U = n\varepsilon$. (c) $n/N = 1/(e^{\varepsilon/(k_\mathrm{B}T)} + 1)$, đi từ 0 tới một nửa. (d) $T$ âm, và nhiệt truyền ra khỏi tinh thể.
:::

::: hint exr:stt-magnets
Chia $\Omega$ ứng với $n + 1$ cho $\Omega$ ứng với $n$, như ở @der:stt-solid. Ở (d), hãy nghĩ tới độ dốc của $S$ theo $U$. Tinh thể được gì hay mất gì khi nó cho đi năng lượng?
:::

::: solution exr:stt-magnets
(a) Chọn $n$ nam châm chỉ ngược chiều từ trường: $\Omega = N!/(n!\,(N - n)!)$. Mỗi nam châm ấy có năng lượng $\varepsilon$, nên $U = n\varepsilon$.

(b) Lật thêm một nam châm thì số trạng thái vi mô được nhân với
$$ \frac{\Omega(N, n + 1)}{\Omega(N, n)} = \frac{N - n}{n + 1} \approx \frac{N - n}{n} . $$
Entropy tăng $k_\mathrm{B}\ln((N - n)/n)$ trong khi năng lượng tăng $\varepsilon$. Theo @eq:stt-temperature, tỉ số của chúng là $1/T$.

(c) $(N - n)/n = e^{\varepsilon/(k_\mathrm{B}T)}$ cho $n/N = 1/(e^{\varepsilon/(k_\mathrm{B}T)} + 1)$. Gần không độ tuyệt đối, nó bằng 0, và mọi nam châm đi theo từ trường. Khi $k_\mathrm{B}T$ lớn hơn $\varepsilon$ rất nhiều, số mũ tiến về 0, và tỉ lệ tiến tới một nửa. Nhiệt không bao giờ lật được hơn một nửa số nam châm.

(d) Với $n > N/2$, lôgarit âm, và $T$ cũng âm. Lúc này nhiều năng lượng hơn nghĩa là ít cách hơn. Nếu tinh thể cho một vật bình thường năng lượng thì entropy của chính nó tăng, và entropy của vật kia cũng tăng. Vậy nhiệt truyền từ tinh thể sang bất kì vật nào có nhiệt độ dương. Nhiệt độ âm không lạnh hơn không độ tuyệt đối. Nó nóng hơn mọi nhiệt độ dương.
:::

::: answer exr:stt-helium
(a) \qty{1116}{m/s}, \qty{1260}{m/s} và \qty{1367}{m/s}. (b) \qty{43}{K}. (c) 4,6 %.
:::

::: solution exr:stt-helium
(a) $v_\mathrm{p} = \sqrt{2 \times 8{,}314 \times 300/0{,}004003} = \qty{1116}{m/s}$. Hai tốc độ kia lớn gấp $1{,}128$ và $1{,}225$ lần, tức \qty{1260}{m/s} và \qty{1367}{m/s}.

(b) Các tốc độ chỉ phụ thuộc vào $T/M$. Vậy $T = 300 \times 4{,}003/28{,}01 = \qty{43}{K}$.

(c) $2230/1116 = 2{,}00$, và bảng cho 0,046, tức 4,6 %.
:::

::: answer exr:stt-name-the-gas
(a) Khoảng 1120, 500, 350 và \qty{195}{m/s}, cho 4,0; 20; 41 và \qty{131}{g/mol}. (b) D là heli, C là neon, B là argon và A là xenon. (c) A, chất khí nặng nhất.
:::

::: hint exr:stt-name-the-gas
Giải $v_\mathrm{p} = \sqrt{2RT/M}$ theo $M$.
:::

::: solution exr:stt-name-the-gas
(a) $M = 2RT/v_\mathrm{p}^2$, với $2RT = \qty{4988}{J/mol}$. Các đỉnh nằm gần 195, 350, 500 và \qty{1120}{m/s} với A, B, C và D. Khối lượng mol là 0,131; 0,041; 0,020 và \qty{0.0040}{kg/mol}.

(b) A là xenon (\qty{131.3}{g/mol}), B là argon (\qty{39.9}{g/mol}), C là neon (\qty{20.2}{g/mol}) và D là heli (\qty{4.0}{g/mol}).

(c) A. Ở cùng một nhiệt độ, mọi nguyên tử có cùng động năng trung bình, nên nguyên tử nặng thì chậm. Tốc độ của chúng nằm trong một khoảng hẹp, mà số nguyên tử phải xếp vào đó cũng nhiều như ở các khí khác.
:::

::: answer exr:stt-tail-derive
(c) $F \approx \dfrac{2u}{\sqrt\pi}\,e^{-u^2}\left(1 + \dfrac{1}{2u^2}\right)$, cho $5{,}24 \times 10^{-7}$ ở $u = 4$.
:::

::: hint exr:stt-tail-derive
Ở (b), viết $u^2e^{-u^2}$ thành $u$ nhân với $ue^{-u^2}$. Thừa số thứ hai là đạo hàm của $-\tfrac12e^{-u^2}$.
:::

::: solution exr:stt-tail-derive
(a) Theo $v_\mathrm{p}$, phân bố là $f(v) = 4\pi\,(\pi v_\mathrm{p}^2)^{-3/2}\,v^2e^{-v^2/v_\mathrm{p}^2}$. Với $v = uv_\mathrm{p}$ và $\mathrm{d}v = v_\mathrm{p}\,\mathrm{d}u$,
$$ f(v)\,\mathrm{d}v = \frac{4}{\sqrt\pi}\,u^2e^{-u^2}\,\mathrm{d}u . $$
Mọi luỹ thừa của $v_\mathrm{p}$ triệt tiêu. Trong các đơn vị này, mọi chất khí có cùng một đường cong.

(b) Gọi biến của tích phân là $w$. Tính từng phần,
$$ \int_u^\infty w \cdot we^{-w^2}\,\mathrm{d}w = \left[-\tfrac12we^{-w^2}\right]_u^\infty + \tfrac12\int_u^\infty e^{-w^2}\,\mathrm{d}w = \tfrac12ue^{-u^2} + \tfrac{\sqrt\pi}{4}\operatorname{erfc}(u) , $$
vì $\operatorname{erfc}(u) = \frac{2}{\sqrt\pi}\int_u^\infty e^{-w^2}\,\mathrm{d}w$. Nhân với $4/\sqrt\pi$, ta được @eq:stt-tail.

(c) Thay phép gần đúng vào và đưa thừa số chung ra ngoài:
$$ F \approx \frac{2u}{\sqrt\pi}\,e^{-u^2}\left(1 + \frac{1}{2u^2}\right) . $$
Ở $u = 4$, nó cho $5{,}24 \times 10^{-7}$. Giá trị chính xác là $5{,}23 \times 10^{-7}$.
:::

::: answer exr:stt-reaction
(a) \qty{0.56}{eV}, khoảng 21 lần $k_\mathrm{B}T$. (b) Khoảng $5 \times 10^{-10}$. (c) Khoảng năm ngày.
:::

::: solution exr:stt-reaction
(a) Tỉ số của hai thừa số là $\exp\left[\frac{E}{k_\mathrm{B}}\left(\frac{1}{300} - \frac{1}{310}\right)\right] = 2$. Vậy
$$ \frac{E}{k_\mathrm{B}} = \frac{\ln 2}{1/300 - 1/310} = \qty{6446}{K} . $$
Tức là $E = \qty{8.9e-20}{J} = \qty{0.56}{eV}$, hay $6446/300 = 21$ lần $k_\mathrm{B}T$.

(b) $e^{-21{,}5} = 5 \times 10^{-10}$. Trong hai tỉ va chạm chỉ có một cú đủ mạnh. Nhưng mỗi phân tử của một chất khí bị va hàng tỉ lần trong một giây.

(c) Từ 298 xuống \qty{277}{K}, tốc độ phản ứng giảm theo thừa số
$$ \exp\left[6446\left(\frac{1}{277} - \frac{1}{298}\right)\right] = e^{1.64} = 5.2 . $$
Sữa giữ được khoảng năm ngày. Vi khuẩn trong sữa là vật sống và phức tạp hơn một phản ứng duy nhất, nhưng ước lượng này gần với những gì tủ lạnh của bạn làm được.
:::

::: answer exr:stt-drum
(a) \qty{1580}{m/s}. (b) 6300. (c) Từ khoảng 1500 tới \qty{1660}{m/s}. (d) 3160.
:::

::: solution exr:stt-drum
(a) $v_\mathrm{m} = \sqrt{4 \times 8{,}314 \times 300/0{,}004003} = \qty{1579}{m/s}$.

(b) Tính theo radian, $\varphi = 6{,}0° = 0{,}1047$. @eq:stt-selector cho $\omega = 1579 \times 0{,}1047/0{,}25 = \qty{661}{rad/s}$. Chia cho $2\pi$ rồi nhân với 60, ta được 6300 vòng trong một phút.

(c) Góc có thể từ $5{,}7°$ tới $6{,}3°$. Các tốc độ lọt qua nằm từ $1579 \times 6{,}0/6{,}3 = \qty{1504}{m/s}$ tới $1579 \times 6{,}0/5{,}7 = \qty{1662}{m/s}$. Đó là một dải rộng 10 %.

(d) Ở một phần tư nhiệt độ, mọi tốc độ giảm còn một nửa. Vậy 3160 vòng trong một phút là đủ.
:::

::: answer exr:stt-stern
(a) \qty{534}{m/s}. Kết quả của ông lớn hơn 22 %. (c) \qty{617}{m/s}, và kết quả của ông lớn hơn 5 %. (d) Nó lạnh đi.
:::

::: hint exr:stt-stern
Ở (b), dùng các tích phân $\int_0^\infty u^3e^{-u^2}\,\mathrm{d}u = \tfrac12$ và $\int_0^\infty u^5e^{-u^2}\,\mathrm{d}u = 1$.
:::

::: solution exr:stt-stern
(a) Với $T = \qty{1234}{K}$, $v_\mathrm{rms} = \sqrt{3 \times 8{,}314 \times 1234/0{,}1079} = \qty{534}{m/s}$. Tỉ số là $650/534 = 1{,}22$.

(b) Với $u = v/v_\mathrm{p}$, giá trị trung bình của $u^2$ trong chùm là
$$ \frac{\int_0^\infty u^5e^{-u^2}\,\mathrm{d}u}{\int_0^\infty u^3e^{-u^2}\,\mathrm{d}u} = \frac{1}{1/2} = 2 . $$
Vậy trung bình của $v^2$ là $2v_\mathrm{p}^2 = 4k_\mathrm{B}T/m$, và động năng trung bình là $2k_\mathrm{B}T$.

(c) $\sqrt{4 \times 8{,}314 \times 1234/0{,}1079} = \qty{617}{m/s}$, và $650/617 = 1{,}05$. Thừa số $v$ giải thích phần lớn khoảng cách. Phần còn lại có thể do nhiệt độ, vì Stern không đo nó được tốt. Bạc ở \qty{1370}{K} sẽ cho \qty{650}{m/s}.

(d) Trung bình mỗi nguyên tử ra đi mang theo $2k_\mathrm{B}T$, trong khi chất khí chỉ có $\tfrac32k_\mathrm{B}T$ cho mỗi nguyên tử. Vậy năng lượng trung bình của những nguyên tử ở lại giảm xuống, và chất khí lạnh đi.
:::

::: answer exr:stt-exponent
(b) Cả hai điểm cho $n = 4{,}05$. (c) 6,9 và 3,4.
:::

::: hint exr:stt-exponent
Ở (a), tìm chỗ độ dốc bằng không. Nó cho $v_\mathrm{m}^2 = \tfrac12nv_\mathrm{p}^2$. Ở (b), lấy lôgarit hai vế.
:::

::: solution exr:stt-exponent
(a) Độ dốc của $v^ne^{-v^2/v_\mathrm{p}^2}$ bằng không khi $n/v = 2v/v_\mathrm{p}^2$, nên $v_\mathrm{m}^2 = \tfrac12nv_\mathrm{p}^2$. Khi đó $v^2/v_\mathrm{p}^2 = \tfrac12ny^2$. Chia cho giá trị ở đỉnh:
$$ \frac{I}{I_\mathrm{m}} = y^n e^{-\frac12ny^2 + \frac12n} = \left(y^2e^{1 - y^2}\right)^{n/2} . $$

(b) Lôgarit cho $n = 2\ln(I/I_\mathrm{m})/(\ln y^2 + 1 - y^2)$. Ở $y = 0{,}477$, nó bằng $2 \times (-1{,}433)/(-0{,}708) = 4{,}05$. Ở $y = 1{,}514$, nó bằng $2 \times (-0{,}936)/(-0{,}463) = 4{,}05$. Hai điểm ở hai phía của đỉnh cho cùng một số mũ.

(c) Với $n = 3$, nó bằng $20 \times e^{-0{,}708 \times 1{,}5} = 6{,}9$, và với $n = 5$, nó bằng 3,4. Giá trị đo được 4,77 cách xa cả hai.

(d) Ở $y = 1$, dấu ngoặc bằng $e^0 = 1$, và mọi luỹ thừa của 1 đều bằng 1. Tất cả các đường cong chạm nhau ở đỉnh, nên chỉ hai sườn mới phân biệt được chúng.
:::

::: answer exr:stt-tray
(a) 1,8 % và 0,74 %. (b) Khoảng \qty{27}{cm/s}. (c) $5 \times 10^{16}$ K.
:::

::: hint exr:stt-tray
Ở (b), định luật dự đoán có một trong 240 hạt nhanh hơn tốc độ nào? Ở (c), trung bình của $\tfrac12mv^2$ trong một mặt phẳng là $k_\mathrm{B}T$, mỗi phương một nửa.
:::

::: solution exr:stt-tray
(a) Trong mặt phẳng, tỉ lệ nhanh hơn $v$ là $e^{-v^2/v_\mathrm{p}^2}$, và $v_\mathrm{p} = v_\mathrm{rms}$. Gấp đôi tốc độ này cho $e^{-4} = 0{,}018$. Trong không gian, $2v_\mathrm{rms} = 2{,}45\,v_\mathrm{p}$, và @eq:stt-tail cho $F(2{,}45) = 0{,}0074$.

(b) $240\,e^{-u^2} = 1$ cho $u = \sqrt{\ln 240} = 2{,}34$, nên tốc độ ấy là $2{,}34 \times 11{,}7 = \qty{27}{cm/s}$. Trong @tbl:stt-lab, hạt nhanh nhất có tốc độ từ 28 tới \qty{32}{cm/s}.

(c) Năng lượng trung bình là $\tfrac12 \times 1{,}0 \times 10^{-4} \times 0{,}117^2 = \qty{6.8e-7}{J}$. Nó bằng $k_\mathrm{B}T$, nên $T = 6{,}8 \times 10^{-7}/(1{,}381 \times 10^{-23}) = \qty{5e16}{K}$.

(d) Con số ấy chỉ mô tả các hạt chạy quanh như thế nào, như thể mỗi hạt là một phân tử. Các nguyên tử bên trong hạt có nhiệt độ của căn phòng bạn. Nếu toàn bộ năng lượng chuyển động của một hạt đi vào nó dưới dạng nhiệt, hạt chỉ ấm lên vài phần triệu kelvin.
:::

::: answer exr:stt-neon-leak
(a) Loại nhẹ, theo thừa số 1,049. (b) 49. (c) Không.
:::

::: hint exr:stt-neon-leak
Một nguyên tử tới lỗ thường xuyên bao nhiêu là tuỳ vào tốc độ trung bình của nó. Qua mỗi vách, tỉ số của hai loại được nhân với cùng một thừa số.
:::

::: solution exr:stt-neon-leak
(a) Số nguyên tử tới một lỗ trong một giây tỉ lệ với $vf(v)$ cộng trên mọi tốc độ, và tổng này là $\bar{v}$. Ở cùng một nhiệt độ, $\bar{v}$ thay đổi như $1/\sqrt M$. Vậy nguyên tử nhẹ rò nhanh hơn $\sqrt{22{,}0/20{,}0} = 1{,}049$ lần.

(b) Tỉ lệ 99 % nghĩa là có 99 nguyên tử nhẹ cho mỗi nguyên tử nặng. Sau $j$ vách, tỉ số là $9{,}8 \times 1{,}049^j$. Vậy $j = \ln(99/9{,}8)/\ln 1{,}0488 = 48{,}5$, và cần 49 vách.

(c) Không. Nhiệt làm cả hai loại nhanh lên theo cùng một thừa số, và tỉ số vẫn là $\sqrt{22{,}0/20{,}0}$. Trong một giây sẽ có nhiều khí rò qua hơn, nhưng hỗn hợp vẫn như cũ.
:::
