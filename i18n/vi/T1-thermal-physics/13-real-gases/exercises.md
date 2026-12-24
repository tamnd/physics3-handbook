---
title: Bài tập
source: content/T1-thermal-physics/13-real-gases/exercises.md
source_hash: "5a99d6c9"
translator: agent
reviewed_by: ""
---

## Lệch khỏi khí lí tưởng bao xa

::: exercise exr:rgs-z-bottle {level=1 kind=computation}
Một bình \qty{50}{L} được nạp tới \qty{200}{bar} ở \qty{300}{K}. (a) Tìm khối lượng khí trong bình nếu đó là metan, với $Z = 0{,}828$. (b) Tìm khối lượng ấy với heli, $Z = 1{,}093$. (c) Với chất nào trong hai chất, người bán tin vào phương trình khí lí tưởng sẽ cho đi quá nhiều?
:::

::: exercise exr:rgs-boyle-data {level=2 kind=data}
Nitơ có $B = -35{,}7$; $-4{,}6$ và \qty{9.1}{cm^3/mol} ở 200, 300 và \qty{400}{K} [@lemmon2026]. (a) Tìm nhiệt độ Boyle của nó bằng một đoạn thẳng nối hai trong ba điểm. (b) Chọn $a$ và $b$ sao cho @eq:rgs-b-vdw khớp với giá trị đầu và giá trị cuối. (c) Chúng cho $B$ bằng bao nhiêu ở \qty{300}{K} và ở \qty{600}{K}? Giá trị đo được ở \qty{600}{K} là \qty{21.1}{cm^3/mol}.
:::

::: exercise exr:rgs-argon-size {level=2 kind=estimation}
Argon có $b = \qty{32.2}{cm^3/mol}$. (a) Tìm bán kính của nguyên tử argon từ @eq:rgs-b. (b) Argon lỏng ở điểm sôi có \qty{34.9}{mol} trong mỗi lít. Ước lượng khoảng cách giữa tâm của hai nguyên tử láng giềng, và so sánh với đường kính tìm được ở (a). (c) So sánh thể tích của một mol chất lỏng với $b$. Vì sao kết quả này đáng ngạc nhiên, và @der:rgs-pair không còn đúng từ đâu?
:::

## Phương trình van der Waals

::: exercise exr:rgs-methane-bottle {level=1 kind=computation}
Một bình chứa 10 mol metan trong mỗi lít ở \qty{300}{K}. (a) Tìm áp suất lí tưởng. (b) Dùng các hằng số trong bảng ở @sec:rgs-van-der-waals để tìm hai số hạng của phương trình van der Waals, rồi tìm áp suất. (c) Áp suất đo được là \qty{208}{bar}. Mỗi phương trình sai bao nhiêu?
:::

::: exercise exr:rgs-size-or-pull {level=1 kind=context}
Với mỗi hiện tượng, hãy cho biết nguyên nhân là kích thước của các phân tử, là lực hút của chúng, hay là cả hai. (a) Ở \qty{100}{bar} và nhiệt độ phòng, hiđrô có $Z = 1{,}06$. (b) Một chiếc bật lửa chứa butan lỏng ở nhiệt độ phòng. (c) Nước hầu như không ép nhỏ lại được. (d) Một chất khí ùa vào một bình rỗng mà không nhận nhiệt, và nó lạnh đi. (e) Nitơ ở \qty{326}{K} và \qty{20}{bar} tuân theo phương trình khí lí tưởng.
:::

::: exercise exr:rgs-isothermal-work {level=3 kind=derivation}
Một mol khí van der Waals giãn chậm từ $V_1$ tới $V_2$ ở nhiệt độ không đổi $T$. (a) Tìm công mà nó sinh ra. (b) Tìm độ biến thiên năng lượng của nó, nhiệt lượng nó nhận vào và độ biến thiên entropy của nó. (c) Thay số cho cacbon điôxit ở \qty{310}{K}, từ \qty{0.100}{L} tới \qty{1.00}{L}, và so sánh công và nhiệt lượng với công và nhiệt lượng của khí lí tưởng.
:::

::: exercise exr:rgs-latent {level=2 kind=estimation}
Trong chất lỏng van der Waals, mỗi mol có năng lượng $-a/V_\mathrm{l}$ do lực hút. (a) Ước lượng nhiệt hoá hơi của một mol argon ở \qty{87.3}{K}, với $V_\mathrm{l} = \qty{28.6}{cm^3/mol}$. Đừng quên công đẩy không khí ra. (b) Giá trị đo được là \qty{6.4}{kJ/mol}. Ước lượng ấy có tốt không? (c) Làm như thế với nước, $V_\mathrm{l} = \qty{18.8}{cm^3/mol}$ ở \qty{373}{K}. Giá trị đo được là \qty{40.7}{kJ/mol}. Phép so sánh cho biết gì về lực hút giữa các phân tử nước?
:::

::: exercise exr:rgs-stretch {level=3 kind=derivation}
Một chất lỏng có thể bị kéo căng nếu đường đẳng nhiệt của nó xuống dưới $p = 0$ (@fig:rgs-exr-stretch). (a) Viết điều kiện $p = 0$ của phương trình van der Waals thành một phương trình bậc hai theo $V_\mathrm{m}$. (b) Chứng tỏ rằng phương trình ấy chỉ có nghiệm nếu $T \le a/(4Rb)$. (c) Biểu diễn giới hạn này theo $T_\mathrm{c}$, và tìm nó với nước. (d) Vì sao điều này không xảy ra với chất khí?
:::

::: figure fig:rgs-exr-stretch {fig=t1-13-exr-stretch width=0.85}
Ba đường đẳng nhiệt rút gọn của phương trình van der Waals, cho @exr:rgs-stretch. Đường thấp nhất xuống dưới số không. Ở đó chất lỏng bị kéo căng.
:::

## Điểm tới hạn

::: exercise exr:rgs-propane {level=1 kind=computation}
Propan có $T_\mathrm{c} = \qty{369.9}{K}$ và $p_\mathrm{c} = \qty{4.25}{MPa}$. (a) Tìm các hằng số van der Waals của nó. (b) So sánh chúng với các hằng số của metan. Hằng số nào tăng nhiều hơn? (c) Vì sao propan tới nhà bếp ở dạng lỏng trong một bình mỏng, còn metan tới qua đường ống ở dạng khí?
:::

::: exercise exr:rgs-krypton {level=2 kind=data}
@fig:rgs-exr-krypton cho biết áp suất mà ở đó argon lỏng và argon khí cân bằng với nhau, theo đơn vị rút gọn. Krypton có $T_\mathrm{c} = \qty{209.5}{K}$ và $p_\mathrm{c} = \qty{5.525}{MPa}$. (a) Dự đoán áp suất hơi của krypton ở \qty{180}{K}. (b) Dự đoán áp suất ấy ở \qty{150}{K}. (c) Các giá trị đo được là 2,24 và \qty{0.655}{MPa}. Bạn có tin vào cùng đường cong ấy cho amoniac không?
:::

::: figure fig:rgs-exr-krypton {fig=t1-13-exr-krypton width=0.85}
Áp suất hơi của argon theo đơn vị rút gọn [@lemmon2026], cho @exr:rgs-krypton. Trục đứng có thang lôgarit.
:::

::: exercise exr:rgs-sealed {level=2 kind=context}
Ba ống hàn kín chứa cacbon điôxit đứng trong một bể nước ở \qty{20}{°C}. Ở nhiệt độ này chất lỏng có khối lượng riêng \qty{773}{kg/m^3} và hơi có \qty{194}{kg/m^3}. Khối lượng riêng tới hạn là \qty{468}{kg/m^3}. (a) Một ống được nạp tới khối lượng riêng tới hạn. Bao nhiêu phần thể tích của nó là chất lỏng? (b) Ống thứ hai chứa ít hơn và ống thứ ba chứa nhiều hơn. Cả ba được làm ấm từ từ. Mặt phân cách trong mỗi ống đi về đâu? (c) Ống nào cho thấy mặt phân cách mờ dần rồi biến mất?
:::

::: exercise exr:rgs-flat {level=3 kind=derivation}
Gần điểm tới hạn, đặt $V_\mathrm{r} = 1 + v$ với $v$ nhỏ. (a) Từ @eq:rgs-reduced, chứng tỏ rằng trên đường đẳng nhiệt tới hạn $p_\mathrm{r} - 1 \approx -\tfrac32v^3$. (b) Áp suất của cacbon điôxit phải tăng bao nhiêu để ép nó nhỏ lại \qty{10}{\%} từ điểm tới hạn? Khí lí tưởng cần bao nhiêu? (c) Một ống cacbon điôxit ở điểm tới hạn cao \qty{10}{cm}. Trọng lượng của chính nó làm áp suất ở đáy cao hơn. Khối lượng riêng ở đỉnh và ở đáy chênh nhau khoảng bao nhiêu?
:::

## Hai con số từ phép đo

::: exercise exr:rgs-two-readings {level=2 kind=data}
Ba số đọc của Andrews ở \qty{35.5}{°C}, viết theo thể tích mol và áp suất, là \qty{304.5}{cm^3/mol} ở \qty{57.6}{bar}, \qty{156.2}{cm^3/mol} ở \qty{77.6}{bar} và \qty{110.5}{cm^3/mol} ở \qty{82.4}{bar}. Khí ở \qty{308.7}{K}. (a) Dùng @eq:rgs-a-of-b với $b = 42$ và \qty{44}{cm^3/mol} cho số đọc thứ hai và thứ ba. Bằng một đường thẳng, hãy tìm $b$ mà ở đó cả hai cho cùng một $a$. (b) Tìm nhiệt độ tới hạn từ cặp hằng số này. (c) Cũng cách ấy, số đọc thứ nhất và thứ hai cho $b = \qty{50.4}{cm^3/mol}$ và $a = \qty{0.403}{Pa.m^6/mol^2}$. Chúng dự đoán nhiệt độ tới hạn nào? Bạn học được gì từ sự khác nhau ấy?
:::

## Hiệu ứng Joule-Thomson

::: exercise exr:rgs-cool-or-warm {level=1 kind=computation}
Ở \qty{300}{K} và áp suất thấp, $\mu_\mathrm{JT}$ bằng 0,21 với nitơ; 1,08 với cacbon điôxit; $-0{,}063$ với heli và $-0{,}030$ với hiđrô, tính theo kelvin trên bar. (a) Mỗi chất khí đi qua một chiếc van từ 11 xuống \qty{1}{bar}. Tìm độ thay đổi nhiệt độ. (b) Hiđrô ở \qty{350}{bar} và \qty{300}{K} rò ra từ bình chứa của một chiếc ô tô. Ước tính nhiệt độ của luồng khí. (c) Hiđrô cần khoảng \qty{850}{K} để bốc cháy trong không khí mà không có tia lửa. Hiệu ứng Joule-Thomson có thể châm lửa cho chỗ rò không?
:::

::: exercise exr:rgs-valve-or-vacuum {level=2 kind=computation}
Một mol nitơ ở \qty{300}{K} và \qty{200}{bar} chiếm \qty{131.8}{cm^3}. Nó giãn nở tới khoảng \qty{1}{bar} mà không nhận nhiệt. Dùng $U = \tfrac52RT - a/V_\mathrm{m}$. (a) Nó ùa vào một bình rỗng. Tìm độ thay đổi nhiệt độ của nó. (b) Thay vào đó, nó chảy qua một chiếc van. Bây giờ tìm độ thay đổi ấy, với $p_2V_2 = RT_2$ ở phía bên kia. (c) Vì sao khí ra từ van lại ấm hơn? So sánh (b) với giá trị đo được \qty{269}{K}.
:::

::: exercise exr:rgs-precooling {level=2 kind=computation}
Một máy hoá lỏng như trong @fig:rgs-linde nhận vào nitơ \qty{200}{bar} đã được một máy khác làm lạnh xuống \qty{200}{K}. Khí chảy ngược về rời máy cũng ở \qty{200}{K} và \qty{1}{bar}. Entanpi ở \qty{200}{K} là \qty{3.65}{kJ/mol} dưới \qty{200}{bar} và \qty{5.80}{kJ/mol} dưới \qty{1}{bar}. (a) Tìm phần hoá lỏng. (b) Phải nén bao nhiêu mol để có một mol chất lỏng, ở đây và ở @ex:rgs-linde? (c) Cũng phép cân bằng ấy sẽ nói gì với một chất khí nóng hơn nhiệt độ nghịch đảo của nó?
:::

::: exercise exr:rgs-inversion-curve {level=3 kind=derivation}
Đỉnh của các đường trong @fig:rgs-isenthalps làm thành đường cong nghịch đảo. (a) Từ @eq:rgs-jt-state, chứng tỏ rằng với khí van der Waals nó thoả mãn $(1 - b/V_\mathrm{m})^2 = RTb/(2a)$. (b) Chứng tỏ rằng theo đơn vị rút gọn, đường cong là
$$ p_\mathrm{r} = 24\sqrt{3T_\mathrm{r}} - 12T_\mathrm{r} - 27 . $$
(c) Nó gặp $p = 0$ ở đâu, và điểm cao nhất của nó ở đâu? (d) Thay số cho nitơ, với $T_\mathrm{c} = \qty{126.2}{K}$ và $p_\mathrm{c} = \qty{34.0}{bar}$, và so sánh với đường cong đo được trong @fig:rgs-exr-inversion.
:::

::: figure fig:rgs-exr-inversion {fig=t1-13-exr-inversion width=0.85}
Đường cong nghịch đảo của nitơ, cho @exr:rgs-inversion-curve. Các chấm là số đo [@lemmon2026]. Đường liền là phương trình van der Waals.
:::
