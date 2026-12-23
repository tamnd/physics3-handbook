---
title: Lời giải
source: content/T1-thermal-physics/14-statistics/solutions.md
source_hash: "238245d7"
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
