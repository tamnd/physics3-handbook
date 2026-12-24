---
title: Chu trình nén hơi
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/03-frg-vapour-compression.md
source_hash: "32b43a47"
translator: agent
reviewed_by: ""
---

Chu trình Carnot nhận toàn bộ nhiệt ở một nhiệt độ và nhả toàn bộ ở một nhiệt độ khác. Chất khí không làm được thế khi nó chuyển nhiều nhiệt, vì nhiệt độ của nó thay đổi khi nó nhận nhiệt. Chất lỏng đang sôi thì làm được. Ở áp suất cố định, chất lỏng sôi ở nhiệt độ cố định, và @sec:cal-latent-heat đã cho biết mỗi kilôgam nhận bao nhiêu nhiệt khi sôi. Gần như mọi tủ lạnh, máy điều hoà và bơm nhiệt đều dựa vào điều đó.

Chất lỏng trong phần lớn tủ lạnh gia đình ở châu Âu là isobutan, giới buôn bán gọi là R600a. Ở áp suất khí quyển, nó sôi ở \qty{-11.7}{°C}. Ở áp suất thấp hơn nó sôi ở nhiệt độ lạnh hơn, còn ở áp suất cao hơn thì ấm hơn. Bảng NIST cho \qty{0.058}{MPa} để sôi ở \qty{-25}{°C} và \qty{0.53}{MPa} cho \qty{40}{°C} [@lemmon2026]. Tủ lạnh giữ chất lỏng ở hai áp suất này, trong hai phần của một vòng kín, và chuyển nó qua lại giữa chúng.

::: definition def:frg-vapour-compression (Chu trình nén hơi)
**Chu trình nén hơi** đưa một chất lỏng đi vòng quanh một vòng kín gồm bốn phần. Trong dàn bay hơi, chất lỏng sôi ở áp suất thấp và lấy nhiệt từ không gian lạnh. Máy nén nâng hơi lên áp suất cao. Trong dàn ngưng, hơi ngưng tụ và nhả nhiệt cho không gian ấm. Sau đó chất lỏng chảy về áp suất thấp qua một ống hẹp hoặc một van, gọi là van tiết lưu.
:::

@fig:frg-cycle vẽ vòng ống của tủ lạnh và chu trình của nó trên giản đồ nhiệt độ và entropy, giản đồ của @fig:ent-ts-carnot. Các số 1 đến 4 đánh dấu chất lỏng khi nó rời mỗi phần. Bên dưới đường cong, chất lỏng là hỗn hợp lỏng và hơi. Dọc sườn trái của đường cong nó hoàn toàn là lỏng, dọc sườn phải hoàn toàn là hơi.

::: figure fig:frg-cycle {fig=t1-09-cycle width=1 interactive=frg-cycle}
Chu trình nén hơi của một tủ lạnh isobutan lí tưởng, theo bảng NIST [@lemmon2026]. (a) Vòng ống: dàn bay hơi trong khoang tủ ở \qty{-25}{°C}, máy nén, dàn ngưng phía sau tủ ở \qty{40}{°C} và van tiết lưu. (b) Cũng chu trình ấy trên giản đồ nhiệt độ và entropy. Dưới đường cong, chất lỏng là hỗn hợp lỏng và hơi. Nhiệt lấy từ khoang tủ là diện tích dưới đường từ 4 tới 1.
:::

## Năng lượng trong một dòng chảy

Các phần của vòng ống không phải là những chu trình riêng. Chất lỏng chảy vào ở một đầu và ra ở đầu kia, đều đặn, và mỗi phần làm cùng một việc với mỗi kilôgam đi qua. Khi ấy năng lượng nên theo dõi là entanpi của @def:cal-enthalpy, không phải nội năng. Ta viết $h$ cho entanpi của một kilôgam, tức entanpi riêng, và $s$ cho entropy riêng.

::: derivation der:frg-steady-flow (Nguyên lí thứ nhất cho dòng ổn định)
Theo dõi một kilôgam chất lỏng đi qua một phần. Nó vào ở áp suất $p_1$ với thể tích $v_1$ cho mỗi kilôgam, và ra ở $p_2$ và $v_2$. Chất lỏng phía sau đẩy nó vào, thực hiện công $p_1 v_1$ lên nó. Nó đẩy chất lỏng phía trước ra, thực hiện công $p_2 v_2$. Gọi $q$ là nhiệt và $w$ là công của trục quay hay pit-tông lên kilôgam ấy. Theo nguyên lí thứ nhất, nội năng của nó thay đổi một lượng
$$ u_2 - u_1 = q + w + p_1 v_1 - p_2 v_2 . $$
Chuyển các số hạng $pv$ sang vế trái và viết $h = u + pv$:
$$ q + w = h_2 - h_1 . $$ {#eq:frg-steady-flow}
Ta bỏ qua động năng của dòng chảy và độ chênh độ cao, vốn nhỏ trong tủ lạnh.
:::

::: lean der:frg-steady-flow
Lean kiểm tra phần đại số của phép suy ra này. Từ nguyên lí thứ nhất với hai công $p_1 v_1$ và $p_2 v_2$ của phần chất lưu bên cạnh, nó chỉ ra rằng $q + w = h_2 - h_1$ với $h = u + pv$. Chuyển động và độ cao của chất lưu được bỏ qua, như trong bài.
:::

Bốn phần giờ là bốn phép tính ngắn. Trong dàn bay hơi không có công, nên nhiệt lấy từ khoang tủ là $q_\mathrm{c} = h_1 - h_4$. Máy nén làm việc nhanh, ít trao đổi nhiệt, nên công của nó trên mỗi kilôgam là $w = h_2 - h_1$. Trong dàn ngưng, nhiệt nhả cho căn bếp là $q_\mathrm{h} = h_2 - h_3$. Van tiết lưu không có bộ phận chuyển động, và chất lỏng đi qua nó quá nhanh để nhận nhiều nhiệt. Với $q = 0$ và $w = 0$,
$$ h_4 = h_3 . $$ {#eq:frg-throttle}
Entanpi không đổi, dù áp suất giảm và một phần chất lỏng sôi lên.

Các bảng cho $h$ và $s$ của chất lỏng bão hoà và hơi bão hoà ở mỗi nhiệt độ. Với hỗn hợp mà tỉ lệ khối lượng hơi là $x$,
$$ h = h_\mathrm{l} + x\,(h_\mathrm{v} - h_\mathrm{l}) , \qquad s = s_\mathrm{l} + x\,(s_\mathrm{v} - s_\mathrm{l}) , $$ {#eq:frg-mix}
vì mỗi kilôgam hỗn hợp chứa $x$ kilôgam hơi và $1 - x$ kilôgam lỏng. @tbl:frg-states cho bốn trạng thái của chu trình lí tưởng, với máy nén thuận nghịch và đoạn nhiệt, nên $s_2 = s_1$.

| Trạng thái | Rời | $T$ (°C) | $p$ (MPa) | $x$ | $h$ (kJ/kg) | $s$ (kJ/(kg K)) |
|---|---|---|---|---|---|---|
| 1 | dàn bay hơi | $-25$ | 0,0584 | 1 | 520,99 | 2,3048 |
| 2 | máy nén | 40 | 0,5312 | 0,984 | 602,70 | 2,3048 |
| 3 | dàn ngưng | 40 | 0,5312 | 0 | 296,28 | 1,3263 |
| 4 | van tiết lưu | $-25$ | 0,0584 | 0,403 | 296,28 | 1,3993 |

: Bốn trạng thái của một tủ lạnh isobutan lí tưởng giữa \qty{-25}{°C} và \qty{40}{°C}, từ chất lỏng và hơi bão hoà trong bảng NIST [@lemmon2026] và @eq:frg-mix. Các bảng đặt $h = \qty{200}{kJ/kg}$ và $s = \qty{1}{kJ/(kg.K)}$ cho chất lỏng ở \qty{0}{°C}. {#tbl:frg-states}

::: example ex:frg-isobutane (Hệ số của một tủ lạnh isobutan lí tưởng)
Dùng @tbl:frg-states để tìm nhiệt, công và hệ số của chu trình lí tưởng. So sánh hệ số với giới hạn Carnot, và tìm lưu lượng isobutan lấy được \qty{60}{W} từ khoang tủ.

*Giải.* Từ khoang tủ, $q_\mathrm{c} = h_1 - h_4 = 520{,}99 - 296{,}28 = \qty{224.71}{kJ/kg}$. Máy nén thực hiện $w = h_2 - h_1 = 602{,}70 - 520{,}99 = \qty{81.71}{kJ/kg}$. Vậy
$$ K_\mathrm{fr} = \frac{224.71}{81.71} = 2.75 . $$
Giới hạn Carnot giữa \qty{248.15}{K} và \qty{313.15}{K} là $248{,}15/65 = 3{,}82$, nên chu trình lí tưởng đạt \qty{72}{\%} giới hạn ấy. Lưu lượng $60/224{,}71 = \qty{0.267}{g/s}$ lấy được \qty{60}{W} từ khoang tủ.

*Kiểm tra.* Cho căn bếp, $q_\mathrm{h} = h_2 - h_3 = \qty{306.42}{kJ/kg}$, và $224{,}71 + 81{,}71 = 306{,}42$, đúng như @eq:frg-first-law đòi hỏi. Nhiệt từ khoang tủ cũng là diện tích $T_\mathrm{c}(s_1 - s_4) = 248{,}15 \times 0{,}9055 = \qty{224.7}{kJ/kg}$ dưới đường từ 4 tới 1.
:::

## Chu trình hụt ở đâu

Vì sao một chu trình không ma sát vẫn không đạt giới hạn Carnot? Mọi bước đều thuận nghịch, chỉ trừ một bước. Đó là van tiết lưu. Ở đó chất lỏng tụt từ áp suất cao xuống áp suất thấp mà không có gì nhận công, giống sự giãn nở tự do của @sec:sdl-irreversible. Entropy của nó tăng từ $s_3 = 1{,}3263$ lên $s_4 = 1{,}3993$, thêm \qty{0.0730}{kJ/(kg.K)}. Trên @fig:frg-cycle (b), bước từ 3 tới 4 nghiêng sang phải.

Độ nghiêng ấy làm mất khả năng làm lạnh. Giá chất lỏng giãn nở ở entropy không đổi, nó sẽ tới khoang tủ với $x = 0{,}355$ và $h = 278{,}17$, và lấy $520{,}99 - 278{,}17 = \qty{242.82}{kJ/kg}$ từ khoang tủ. Van tiết lưu làm mất $T_\mathrm{c}\,\Delta s = 248{,}15 \times 0{,}0730 = \qty{18.1}{kJ/kg}$ khả năng làm lạnh. Một tuabin nhỏ đặt vào chỗ van còn trả lại \qty{18.1}{kJ/kg} công, và công thực sẽ giảm xuống \qty{63.6}{kJ/kg}. Khi ấy chu trình là một chu trình Carnot, với $K_\mathrm{fr} = 242{,}82/63{,}59 = 3{,}82$. Không tủ lạnh nào mang một tuabin như thế. Với lưu lượng một phần tư gam mỗi giây, nó chỉ cho khoảng \qty{5}{W}, và nó đắt hơn phần nó tiết kiệm.

Tủ lạnh thật còn mất mát theo những cách mà chu trình lí tưởng bỏ qua. Hơi ấm lên một chút trước khi vào máy nén, để không giọt lỏng nào lọt vào. Rồi máy nén đẩy hơi ra nóng hơn dàn ngưng. Ma sát trong máy nén và tổn hao của động cơ biến một phần điện năng thành nhiệt trong bếp. Khoang tủ cũng phải ấm hơn dàn bay hơi, và căn bếp phải lạnh hơn dàn ngưng, thì nhiệt mới truyền được. Một tủ đông ở \qty{-18}{°C} trong căn bếp ở \qty{22}{°C} cần độ nâng \qty{40}{K}. Thế nhưng chất lỏng của nó chạy giữa \qty{-25}{°C} và \qty{40}{°C}, độ nâng \qty{65}{K}. Tủ lạnh gia đình đạt dưới 2, và @lab:frg-fridge-cop tìm được khoảng 1,6.

Các kĩ sư hay vẽ chu trình trên biểu đồ áp suất theo entanpi, như @fig:frg-ph. Trên biểu đồ ấy, mỗi phần của @eq:frg-steady-flow là một đoạn dọc theo trục entanpi. Khi ấy có thể đọc nhiệt và công bằng thước kẻ. Van tiết lưu của @eq:frg-throttle là một đường thẳng đứng.

::: figure fig:frg-ph {fig=t1-09-ph width=0.8}
Chu trình của @tbl:frg-states trên biểu đồ áp suất theo entanpi riêng, áp suất theo thang logarit, từ bảng NIST [@lemmon2026]. Bề rộng của hình hộp từ 4 tới 1 là nhiệt lấy từ khoang tủ. Bề rộng từ 1 tới 2 là công của máy nén. Van tiết lưu từ 3 tới 4 là một đường thẳng đứng.
:::

::: check chk:frg-vapour-compression
1. Vì sao chất lỏng đang sôi hợp với tủ lạnh hơn chất khí luôn ở dạng khí?
2. Isobutan rời dàn ngưng dưới dạng lỏng bão hoà ở \qty{30}{°C}, với $h = \qty{271.24}{kJ/kg}$, rồi được tiết lưu xuống \qty{-10}{°C}, nơi $h_\mathrm{l} = \qty{177.40}{kJ/kg}$ và $h_\mathrm{v} = \qty{540.93}{kJ/kg}$. Tìm tỉ lệ hơi sau van tiết lưu.
3. Giải thích vì sao van tiết lưu giữ nguyên entanpi của chất lỏng, chứ không phải nội năng.
4. Bước nào của chu trình lí tưởng sinh entropy, và điều gì sẽ xoá được tổn thất ấy?
:::
