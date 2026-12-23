---
title: Kích thước và cú nhảy
source: content/B1-physics-of-everyday-things/02-running-and-jumping/05-jmp-scaling.md
source_hash: "96073f98"
translator: agent
reviewed_by: ""
---

Một con bọ chét ngắn hơn một người một nghìn lần, nhưng nó không nhảy thấp hơn một nghìn lần. Một con châu chấu và một người đều nâng khối tâm của mình lên khoảng nửa mét. Trong mục này chúng ta tìm hiểu vì sao những người nhảy và con vật nhảy có kích thước khác nhau như vậy lại đạt tới các độ cao gần nhau, và vì sao những con nhỏ nhất phải dùng một lò xo để làm điều đó. Cuối mục, chúng ta xem các kỉ lục nhảy cao và nhảy xa. Chúng ta cũng thấy một vận động viên nhảy cao có thể vượt qua một xà cao hơn khối tâm như thế nào.

## Cùng một độ cao ở mọi kích thước

Trong @sec:jmp-standing-jump, hai chân thực hiện công lên cơ thể trong pha đẩy, và cơ thể nâng lên sau khi rời đất. Hill đã hỏi điều này có nghĩa gì với các con vật có kích thước khác nhau [@hill1950]. Câu trả lời của ông đến từ một mô hình ngắn.

::: model mod:jmp-same-muscle (Những cơ thể nhảy có cùng cấu tạo)
Những cơ thể nhảy có khối lượng $m$ khác nhau về kích thước nhưng có cùng cấu tạo. Mô hình giả thiết rằng:

- các cơ nhảy chiếm cùng một tỉ lệ $\phi$ của khối lượng ở mọi kích thước;
- mỗi kilôgam cơ nhảy thực hiện cùng một công $w$ trong một pha đẩy, ở mọi kích thước;
- toàn bộ công này chuyển thành chuyển động và độ cao của cơ thể, không có mất mát;
- pha đẩy nâng khối tâm lên một quãng đường đẩy $d$, và không khí không thực hiện công.
:::

Giả thiết thứ hai là trung tâm của mô hình. Một cơ kéo với lực trên mỗi đơn vị diện tích tiết diện gần như nhau ở một con bọ chét và ở một người, và nó co ngắn một tỉ lệ cố định của chiều dài của nó. Vì vậy công của nó, lực nhân với quãng đường, tỉ lệ với thể tích của nó, và công trên mỗi kilôgam không phụ thuộc vào kích thước. Một giá trị ước chừng là $w \approx \qty{50}{J/kg}$: một lực kéo khoảng $\qty{200}{kN}$ trên mỗi mét vuông, trên một phần tư chiều dài, trong một cơ có khối lượng riêng khoảng $\qty{1060}{kg/m^3}$.

::: derivation der:jmp-height-size (Độ cao không phụ thuộc vào kích thước)
Các cơ của cơ thể nhảy có khối lượng $\phi m$, nên chúng thực hiện công $w\phi m$ trong pha đẩy. Trong pha đẩy khối tâm nâng lên một đoạn $d$, và sau khi rời đất một đoạn $h$. Ở đỉnh của pha bay cơ thể đứng yên, nên toàn bộ công đã chuyển thành độ cao:
$$ w\phi m = m\const{g}(d + h) . $$
Khối lượng triệt tiêu:
$$ d + h = \frac{w\phi}{\const{g}} . $$ {#eq:jmp-height-size}
:::

Vế phải hoàn toàn không chứa kích thước. Vì vậy tổng độ nâng, pha đẩy và pha bay cộng lại, là như nhau với một cơ thể nhảy nhỏ và một cơ thể nhảy lớn. Với một cơ thể nhảy nhỏ, quãng đường đẩy nhỏ so với pha bay, và khi đó $h \approx w\phi/\const{g}$: mọi cơ thể nhảy nhỏ có cùng cấu tạo đạt tới cùng một độ cao. Với một cơ thể nhảy lớn, một phần của cùng tổng đó dành cho pha đẩy. McMahon và Bonner bàn về quy luật này và các quy luật kích thước khác [@mcmahon1983].

::: example ex:jmp-locust-person (Một con châu chấu và một người)
Lấy $w = \qty{50}{J/kg}$ và $\phi = 0{,}10$, các giá trị mô hình. So sánh mô hình với một con châu chấu và với người nhảy của M1.

Theo @eq:jmp-height-size, $d + h = \qty{5.0}{J/kg}/\const{g} = \qty{0.51}{m}$. Một con châu chấu sa mạc đực rời đất với $v_0 = \qty{3.2}{m/s}$ sau một pha đẩy từ 25 tới $\qty{30}{ms}$ [@bennetclark1975]. Độ nâng của nó sau khi rời đất là $v_0^2/(2\const{g}) = \qty{0.522}{m}$. Với một lực không đổi trong $t_\mathrm{p} = \qty{27.5}{ms}$, quãng đường đẩy là $d = v_0 t_\mathrm{p}/2 = \qty{0.044}{m}$, và tổng độ nâng là $\qty{0.522}{m} + \qty{0.044}{m} = \qty{0.566}{m}$, sai khác dưới 11 phần trăm so với mô hình.

<!-- phb:allow N004 d and h are the push distance and the rise of the person of M1 here, not of the locust -->
Người nhảy của M1 (@ex:jumper) đẩy trên quãng đường $d = \qty{0.40}{m}$ và nâng lên $h = \qty{0.50}{m}$, nên $d + h = \qty{0.90}{m}$. Điều này cần $\qty{0.90}{m} \times \const{g} = \qty{8.8}{J/kg}$ công trên mỗi kilôgam cơ thể, tức là $\phi = 0{,}18$ với cùng $w$. Hoặc các cơ nhảy của một người chiếm một phần lớn hơn của cơ thể, hoặc mỗi kilôgam của chúng thực hiện nhiều công hơn. Nhưng độ nâng sau khi rời đất, $\qty{0.50}{m}$, gần bằng độ nâng của con châu chấu.
:::

@fig:jmp-animals đặt bốn cơ thể nhảy trên một đồ thị. Khối lượng đi từ dưới một miligam tới $\qty{70}{kg}$, một hệ số hơn $10^8$, nhưng độ cao thay đổi một hệ số khoảng mười. Con rầy bọt, một loài côn trùng $\qty{12.3}{mg}$, rời đất trung bình với $\qty{2.8}{m/s}$ và đạt tới $\qty{0.40}{m}$; trong những cú nhảy tốt nhất, nó rời đất với $\qty{4}{m/s}$ và nâng lên tới $\qty{0.70}{m}$ [@burrows2003].

::: figure fig:jmp-animals {fig=b1-02-animals width=0.9 interactive=jmp-scaling}
Độ cao nhảy $v_0^2/(2\const{g})$ theo khối lượng cơ thể, trên một trục khối lượng logarit, từ các tốc độ rời đất đo được. Các cơ thể nhảy là một con bọ chét thỏ $\qty{0.45}{mg}$ với $\qty{1.0}{m/s}$ [@bennetclark1967; @burrows2009], một con rầy bọt $\qty{12.3}{mg}$ với $\qty{2.8}{m/s}$ [@burrows2003] và một con châu chấu đực với $\qty{3.2}{m/s}$. Khối lượng của con châu chấu, $\qty{1.76}{g}$, không phải là số đo: chúng ta tìm nó bằng $2E/v_0^2$ từ năng lượng nhảy $E = \qty{9}{mJ}$ và tốc độ rời đất của một con đực [@bennetclark1975]. Người, $\qty{0.45}{m}$, là một giá trị mô hình cho một cú bật nhảy tại chỗ tốt. Đường nét đứt là mô hình của @eq:jmp-height-size cho một cơ thể nhảy nhỏ, $w\phi/\const{g} = \qty{0.51}{m}$, với các giá trị mô hình của $w$ và $\phi$. Trong hình động, các thanh trượt đặt $\phi$ và khối lượng của một cơ thể nhảy trong mô hình. Công của cơ và trọng lượng thay đổi theo khối lượng, nhưng tổng độ cao thì không.
:::

Con bọ chét ở rất xa phía dưới đường này. Tốc độ rời đất $\qty{1.0}{m/s}$ của nó cho $\qty{0.051}{m}$ khi không có không khí, và Bennet-Clark và Lucey đã đo được các độ nâng khoảng $\qty{35}{mm}$ [@bennetclark1967]. Cú nhảy của nó chỉ cần $v_0^2/2 = \qty{0.5}{J/kg}$ cơ thể, một phần mười giá trị mô hình của $w\phi$. Mô hình của @mod:jmp-same-muscle không phù hợp với một con vật có cấu tạo khác xa như vậy. Không khí cũng làm chậm các cơ thể nhảy nhỏ nhiều hơn, vì tốc độ giới hạn của @eq:terminal-speed và độ dài cản của @eq:kck-drag-length-vt giảm theo kích thước của một vật.

## Công suất: vì sao các cơ thể nhảy nhỏ dùng một máy phóng

Công trên mỗi kilôgam như nhau ở mọi kích thước, nhưng thời gian của pha đẩy thì không. Một cái chân ngắn cho một pha đẩy ngắn, và cùng một công trong một thời gian ngắn hơn cần nhiều công suất hơn.

Xét một pha đẩy với một lực không đổi trên quãng đường $d$, từ trạng thái đứng yên tới $v_0$. Tốc độ trung bình trong pha đẩy là $v_0/2$, nên pha đẩy kéo dài $t_\mathrm{p} = 2d/v_0$. Động năng trên mỗi kilôgam lúc rời đất là $v_0^2/2$. Công suất trung bình trên mỗi kilôgam cơ thể để cung cấp năng lượng này là
$$ \frac{P}{m} = \frac{v_0^2/2}{t_\mathrm{p}} = \frac{v_0^3}{4d} . $$ {#eq:jmp-push-power}
Với cùng một tốc độ rời đất, công suất trên mỗi kilôgam tỉ lệ nghịch với quãng đường đẩy, nên nó tăng khi cơ thể nhảy nhỏ đi. Việc nâng cơ thể trong pha đẩy cần thêm công suất ngoài phần này, $\const{g}d/t_\mathrm{p}$ trên mỗi kilôgam.

::: example ex:jmp-catapult (Công suất của một người, một con châu chấu và một con bọ chét)
Tìm công suất trung bình trên mỗi kilôgam cơ thể của người của @ex:jmp-locust-person, của con châu chấu và của con bọ chét.

Người rời đất với $\sqrt{2\const{g} \times \qty{0.50}{m}} = \qty{3.132}{m/s}$ sau một pha đẩy $\qty{0.40}{m}$. Pha đẩy kéo dài $2 \times \qty{0.40}{m}/\qty{3.132}{m/s} = \qty{0.255}{s}$, và @eq:jmp-push-power cho $\qty{19}{W/kg}$. Tính cả việc nâng cơ thể trong pha đẩy, tổng là $\qty{35}{W/kg}$.

Con châu chấu rời đất với $\qty{3.2}{m/s}$ sau một pha đẩy $\qty{0.044}{m}$, nên
$$ \frac{P}{m} = \frac{(\qty{3.2}{m/s})^3}{4 \times \qty{0.044}{m}} = \qty{186}{W/kg} . $$
Nếu một phần mười cơ thể là cơ nhảy, mỗi kilôgam cơ phải cung cấp $\qty{1.9}{kW}$. Bennet-Clark đã đo được rằng cơ nhảy của châu chấu cung cấp nhiều nhất khoảng $\qty{0.45}{W}$ trên mỗi gam, tức là $\qty{450}{W/kg}$ [@bennetclark1975]. Cơ quá yếu, kém bốn lần, để thực hiện cú nhảy một cách trực tiếp.

Con bọ chét đạt tới $\qty{1.0}{m/s}$ trong 0,75 tới $\qty{1}{ms}$ [@bennetclark1967]. Khi đó quãng đường đẩy là 0,38 tới $\qty{0.50}{mm}$, và @eq:jmp-push-power cho 500 tới $\qty{670}{W/kg}$ cơ thể, 5 tới $\qty{7}{kW}$ trên mỗi kilôgam cơ với $\phi = 0{,}10$. Con số đó lớn hơn mười lần mức mà cơ của châu chấu có thể cung cấp.
:::

Con châu chấu và con bọ chét giải quyết vấn đề theo cùng một cách. Cơ làm việc chậm và nạp năng lượng vào một lò xo, rồi lò xo trả lại công trong vài mili giây, như một cây cung bắn một mũi tên. Ở châu chấu, cơ nhảy tăng dần lực của nó trong vài phần mười giây, và phần lớn năng lượng được tích trữ trong các bộ phận đàn hồi của chân sau trước cú nhảy [@bennetclark1975]. Công suất đỉnh của cú nhảy, $\qty{0.75}{W}$, gấp khoảng 20 lần mức $\qty{36}{mW}$ mà các cơ có thể cung cấp [@bennetclark1975]. Con bọ chét tích trữ năng lượng của nó trong một miếng đệm resilin, một loại protein đàn hồi như cao su [@bennetclark1967]. Một máy phóng chỉ thay đổi thời gian mà công được cung cấp, nên @eq:jmp-height-size vẫn đúng.

Một người không cần máy phóng: một pha đẩy $\qty{0.26}{s}$ đủ dài để các cơ cung cấp công một cách trực tiếp.

## Những cơ thể nhảy lớn

@eq:jmp-height-size không nói gì về lực. Trong pha đẩy, hai chân ép lên mặt đất với lực bằng vài lần trọng lượng, và trọng lượng tăng theo lập phương của chiều dài cơ thể. Tiết diện của một cái xương chỉ tăng theo bình phương, nếu hình dạng giữ nguyên. Vì vậy ứng suất trong xương, lực trên diện tích, tăng tỉ lệ với chiều dài. Ước lượng thô này gợi ý vì sao các con vật lớn có xương dày hơn so với kích thước của chúng, và vì sao các con vật lớn nhất trên cạn hoàn toàn không nhảy.

## Các kỉ lục nhảy

@fig:jmp-records cho thấy các kỉ lục thế giới của nam ở nội dung nhảy cao và nhảy xa từ năm 1912 và 1901 [@hymans2015]. Kỉ lục nhảy cao tăng từ $\qty{2.00}{m}$ năm 1912 lên $\qty{2.45}{m}$ năm 1993 (Javier Sotomayor). Đó là $\qty{0.45}{m}$, tức là 22 phần trăm, trong 81 năm. Kỉ lục nhảy xa tăng từ $\qty{7.61}{m}$ năm 1901 lên $\qty{8.35}{m}$ năm 1965. Năm 1968, trong không khí loãng của Thành phố Mexico ở độ cao khoảng $\qty{2240}{m}$, Bob Beamon nhảy được $\qty{8.90}{m}$, hơn kỉ lục cũ $\qty{0.55}{m}$. Mike Powell vượt qua thành tích đó $\qty{5}{cm}$ năm 1991, với $\qty{8.95}{m}$. Từ đó tới nay chưa kỉ lục nào bị phá.

::: figure fig:jmp-records {fig=b1-02-records width=1}
Các kỉ lục thế giới của nam ở nội dung nhảy cao (trái) và nhảy xa (phải) theo năm, từ tiến trình của các kỉ lục được công nhận [@hymans2015]. Mỗi chấm là một kỉ lục mới, và đường nằm ngang giữ giá trị đó tới kỉ lục tiếp theo; chỉ kỉ lục đầu tiên của mỗi năm được vẽ. Kỉ lục nhảy cao đứng ở $\qty{2.45}{m}$ từ năm 1993, và kỉ lục nhảy xa ở $\qty{8.95}{m}$ từ năm 1991.
:::

Một phần của sự tăng ở nhảy cao đến từ cách cơ thể vượt qua xà. Trong thế kỉ đó, các vận động viên chuyển từ kiểu bước qua sang kiểu lăn và kiểu nằm nghiêng. Sau đó là kiểu nhảy Fosbury, mà Dick Fosbury làm cho nổi tiếng khi ông thắng nội dung nhảy cao của Thế vận hội năm 1968 ở Thành phố Mexico. Trong kiểu nhảy Fosbury, vận động viên vượt qua xà với đầu đi trước và lưng hướng xuống, và uốn cơ thể thành một hình cung qua xà.

## Kiểu nhảy Fosbury: khối tâm ở dưới xà

Một cơ thể uốn cong có khối tâm ở ngoài cơ thể, phía dưới hình cung. Nếu đỉnh của hình cung vượt qua xà, khối tâm có thể đi qua phía dưới xà.

::: derivation der:jmp-arc-gap (Khối tâm của một cơ thể uốn cong)
Mô hình hoá cơ thể như một cung mảnh đồng chất có chiều dài $\ell$, uốn thành một phần của một đường tròn bán kính $R$ chắn góc $2\alpha$, nên $\ell = 2\alpha R$. Đo góc $\theta$ từ trục đối xứng. Một đoạn cung có chiều dài $R\,\mathrm{d}\theta$ ở độ cao $R\cos\theta$ phía trên tâm đường tròn. Khối tâm ở độ cao trung bình
$$ y_\mathrm{cm} = \frac{1}{2\alpha} \int_{-\alpha}^{\alpha} R\cos\theta\,\mathrm{d}\theta = R\,\frac{\sin\alpha}{\alpha} . $$
Đỉnh của cung ở độ cao $R$. Vì vậy khối tâm ở dưới đỉnh một đoạn
$$ \delta = \frac{\ell}{2\alpha} \left( 1 - \frac{\sin\alpha}{\alpha} \right) . $$ {#eq:jmp-arc-gap}
:::

Với một góc nhỏ, $\sin\alpha/\alpha \approx 1 - \alpha^2/6$, và $\delta \approx \ell\alpha/12$. Khoảng cách này tăng theo độ uốn và theo chiều dài của cơ thể.

::: example ex:jmp-fosbury (Thấp hơn xà bao nhiêu)
Một vận động viên nhảy cao có chiều dài $\ell = \qty{1.8}{m}$ uốn cơ thể thành một cung với $\alpha = \qty{1.0}{rad}$, khoảng $\qty{57}{°}$ ở mỗi bên đỉnh. Khối tâm ở dưới đỉnh của cung bao nhiêu?

Bán kính là $R = \qty{1.8}{m}/2 = \qty{0.90}{m}$. Với $\sin(1{,}0) = 0{,}841$, @eq:jmp-arc-gap cho
$$ \delta = \qty{0.90}{m} \times (1 - 0.841) = \qty{0.143}{m} . $$
Nếu lưng đi qua phía trên xà $\qty{8}{cm}$, để chừa chỗ cho độ dày của cơ thể, khối tâm đi qua phía dưới xà $\qty{0.063}{m}$. Trong mô hình đồng chất, xà có thể cao hơn điểm cao nhất của khối tâm tới $\qty{14}{cm}$, trừ đi độ dày của cơ thể. @fig:jmp-fosbury vẽ trường hợp này.
:::

::: figure fig:jmp-fosbury {fig=b1-02-fosbury width=1 interactive=jmp-fosbury}
Kiểu nhảy Fosbury trong mô hình cung đồng chất của @eq:jmp-arc-gap, một mô hình, không phải một phép đo. Trái: một cơ thể $\ell = \qty{1.8}{m}$ uốn với $\alpha = \qty{1.0}{rad}$, lưng cao hơn xà $\qty{8}{cm}$; khối tâm ở dưới đỉnh của cung một đoạn $\delta = \qty{0.143}{m}$ và ở dưới xà. Phải: $\delta$ theo $\alpha$ với $\ell = \qty{1.8}{m}$. Trong hình động, các thanh trượt đặt $\alpha$ và độ cao của lưng trên xà. Khoảng cách $\delta$ và độ cao của khối tâm thay đổi theo.
:::

Mô hình cho một giới hạn trên. Một cơ thể thật nặng ở thân hơn ở chân, và thân ở gần đỉnh của hình cung, nên khoảng cách thật nhỏ hơn. Dù vậy, mô hình cho thấy vì sao kiểu nhảy Fosbury có ích. Trong kiểu nằm nghiêng, cơ thể nằm úp dọc theo xà, và khối tâm đi qua sát xà. Trong kiểu nhảy Fosbury, khối tâm có thể đi qua phía dưới xà, và cùng một độ nâng của khối tâm vượt qua được một xà cao hơn.

::: check chk:jmp-scaling
1. Trong @mod:jmp-same-muscle, một cơ thể nhảy có tỉ lệ cơ nhảy gấp đôi một cơ thể khác. Theo @eq:jmp-height-size, tổng độ nâng $d + h$ của nó thay đổi thế nào?
2. Hai cơ thể nhảy rời đất với cùng một tốc độ. Một cơ thể có quãng đường đẩy bằng một nửa của cơ thể kia. Theo @eq:jmp-push-power, tỉ số công suất trung bình trên mỗi kilôgam của chúng là bao nhiêu?
3. Trong những cú nhảy tốt nhất, một con rầy bọt rời đất với $\qty{4}{m/s}$. $v_0^2/(2\const{g})$ cho độ nâng bao nhiêu? So sánh với giá trị đo được $\qty{0.70}{m}$.
4. Một vận động viên có $\ell = \qty{1.8}{m}$ uốn cơ thể ít hơn, với $\alpha = \qty{0.6}{rad}$. Tìm $\delta$ từ @eq:jmp-arc-gap và so sánh với @ex:jmp-fosbury.
:::
