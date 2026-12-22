---
title: Năm môn thể thao
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/05-kck-sports.md
source_hash: "53261dc5"
translator: agent
reviewed_by: ""
---

Mỗi môn chơi bóng dùng lực cản và lực Magnus theo cách riêng của nó. Trong mục này chúng ta xét năm môn: cú sút phạt trong bóng đá, cú đánh xoáy lên trong quần vợt, độ lượn của một quả bóng cricket, cú phát bóng golf và môn đẩy tạ. Với bốn môn đầu, chúng ta tính các đường đi bằng các phương trình chuyển động của @sec:kck-spinning-paths. Với quả tạ, không khí không đáng kể, và câu hỏi là góc ném tốt nhất.

## Cú sút phạt

Hàng rào đứng cách quả bóng $\qty{9.15}{m}$ [@ifab2026], và xà ngang cao $\qty{2.44}{m}$ so với mặt đất [@ifab2026]. Một cú sút phạt từ $\qty{25}{m}$ phải bay lên qua hàng rào và đi xuống dưới xà ngang. Chúng ta lấy một hàng rào gồm các cầu thủ đang nhảy cao $\qty{2.0}{m}$, một giá trị mô hình. Khi đó tâm của quả bóng, cách bề mặt của nó $\qty{0.11}{m}$, phải đi qua hàng rào ở độ cao $\qty{2.11}{m}$ hoặc hơn và qua vạch cầu môn ở độ cao $\qty{2.33}{m}$ hoặc thấp hơn.

Chúng ta sút quả bóng đá của @sec:kck-magnus ở $\qty{25}{m/s}$ với $C_\mathrm{D} = C_\mathrm{L} = 0{,}25$ và xoáy quanh một trục thẳng đứng, và chúng ta giải @eq:kck-motion bằng RK4 cho mỗi góc nâng. Cú sút vào lưới với các góc nâng từ $\qty{16.9}{°}$ đến $\qty{20.8}{°}$, một cửa sổ rộng $\qty{3.9}{°}$. Khi không có không khí, cùng cú sút đó chỉ vào lưới từ $\qty{16.5}{°}$ đến $\qty{16.9}{°}$, một cửa sổ rộng $\qty{0.33}{°}$. Lực cản làm cửa sổ rộng gấp 12 lần.

Lí do nằm trong @fig:kck-free-kick. Khi không có không khí, đường đi là một parabol, đối xứng qua đỉnh của nó. Một parabol đi lên $\qty{2}{m}$ trên $\qty{9.15}{m}$ đầu tiên thì tới $\qty{25}{m}$ đi xuống quá ít, trừ trong một dải góc hẹp. Lực cản làm quả bóng chậm lại, 28 phần trăm trên $\qty{25}{m}$ của một đường nằm ngang (@sec:kck-drag), nên nửa sau của đường bay kéo dài hơn và quả bóng có nhiều thời gian hơn để rơi. Đường đi chúc xuống. Ở $\qty{19}{°}$, quả bóng có không khí đi qua vạch cầu môn ở độ cao $\qty{1.6}{m}$, còn quả bóng không có không khí đi qua ở độ cao $\qty{3.2}{m}$, trên xà ngang. Hình nhìn từ trên xuống cũng cho thấy lực ngang đang tác dụng: quả bóng cong $\qty{4.4}{m}$ sang bên khi tới vạch cầu môn, gần với $\qty{4.26}{m}$ của đường tròn trong @ex:kck-curve-radius.

::: figure fig:kck-free-kick {fig=b1-01-free-kick width=1 interactive=kck-free-kick}
Một cú sút phạt ở $\qty{25}{m/s}$ và $\qty{19}{°}$, được tính với lực cản và xoáy (đường liền) và không có không khí (đường đứt nét). (a) Hình nhìn từ bên cạnh, với hàng rào $\qty{2.0}{m}$ ở $\qty{9.15}{m}$ và xà ngang $\qty{2.44}{m}$ ở $\qty{25}{m}$. (b) Hình nhìn từ trên xuống: độ dịch ngang. Trong hình động, các thanh trượt đặt tốc độ, góc nâng và độ xoáy.
:::

## Xoáy lên trong quần vợt

Một cú đánh quần vợt phải đi qua lưới, cao $\qty{0.914}{m}$ ở giữa và cách vạch cuối sân $\qty{11.89}{m}$, và chạm đất bên trong sân, dài $\qty{23.77}{m}$ [@itf2024court]. Với một cú đánh ở $\qty{30}{m/s}$, chỗ giữa hai giới hạn này rất hẹp. Xoáy lên giúp ích. Mặt trên của quả bóng chuyển động về phía trước, nên theo @eq:kck-magnus lực Magnus hướng xuống. Với $C_\mathrm{L} = 0{,}2$, một giá trị mô hình, lực ở $\qty{30}{m/s}$ bằng 0,66 lần trọng lượng của quả bóng. Quả bóng rơi nhanh hơn một quả bóng không xoáy, và một cú đánh nhắm cao hơn vẫn chạm đất trong sân.

Chúng ta đánh quả bóng của @sec:kck-drag ở $\qty{30}{m/s}$ từ độ cao $\qty{1.0}{m}$ trên vạch cuối sân, với $C_\mathrm{D} = 0{,}5$, và giải để tìm các góc nâng qua được lưới và chạm đất trong sân. Một cú đánh phẳng không xoáy vào sân từ $\qty{4.1}{°}$ đến $\qty{7.8}{°}$. Một cú đánh xoáy lên vào sân từ $\qty{6.5}{°}$ đến $\qty{12.9}{°}$. Cửa sổ tăng từ $\qty{3.8}{°}$ lên $\qty{6.4}{°}$, nên người chơi có nhiều chỗ hơn cho sai sót. @fig:kck-tennis cho thấy một cú đánh mỗi loại. Hai cú chạm đất ở gần cùng một điểm, nhưng cú đánh xoáy lên đi qua lưới ở độ cao $\qty{1.46}{m}$, so với $\qty{1.14}{m}$ của cú đánh phẳng.

::: figure fig:kck-tennis {fig=b1-01-tennis width=0.9}
Một cú đánh phẳng ở $\qty{5}{°}$ (đường đứt nét) và một cú đánh xoáy lên ở $\qty{9}{°}$ (đường liền), cả hai được đánh ở $\qty{30}{m/s}$ từ độ cao $\qty{1.0}{m}$ trên vạch cuối sân, nhìn từ bên cạnh. Lưới cao $\qty{0.914}{m}$ ở $\qty{11.89}{m}$ và sân kết thúc ở $\qty{23.77}{m}$.
:::

## Độ lượn trong cricket

Một quả bóng cricket có thể cong trên không mà không cần lực Magnus. Người ném bóng thả quả bóng với đường may dựng đứng và nghiêng một góc nhỏ so với hướng bay, và cho nó xoáy quanh một trục vuông góc với đường may. Khi đó hai bên của quả bóng gặp không khí theo những cách khác nhau. @fig:kck-cricket vẽ dòng chảy, theo bài tổng quan của Grimshaw và các đồng nghiệp [@grimshaw2024]. Ở phía nhẵn, lớp biên vẫn là dòng tầng và rời quả bóng ở khoảng $\qty{80}{°}$ tính từ phía trước. Ở phía đường may, nó rời muộn hơn, ở khoảng $\qty{120}{°}$. Vùng xoáy phía sau bị lệch về phía nhẵn, và quả bóng bị đẩy về phía đường may. Đây là **lượn thuận**.

::: figure fig:kck-cricket {fig=b1-01-cricket width=0.65}
Hình vẽ của lượn thuận, nhìn từ trên xuống, với không khí đi tới từ bên trái. Dòng chảy rời phía nhẵn ở khoảng $\qty{80}{°}$ tính từ phía trước và rời phía đường may ở khoảng $\qty{120}{°}$. Vùng xoáy lệch về phía nhẵn và lực lượn hướng về phía đường may.
:::

Lực ngang có dạng của @eq:kck-magnus, $F_\mathrm{S} = \tfrac12 \rho C_\mathrm{S} A v^2$, với một **hệ số lượn** $C_\mathrm{S}$ thay cho $C_\mathrm{L}$. Khi đó độ dịch ngang suy ra từ @eq:kck-shift với $R = 2m/(\rho C_\mathrm{S} A)$. Trên một độ dài $l$,
$$ y = \frac{\rho A}{4m}\, C_\mathrm{S}\, l^2 . $$ {#eq:kck-swing}
Tốc độ bị triệt tiêu: một quả bóng nhanh hơn chịu một lực lớn hơn, nhưng trong thời gian ngắn hơn. Lực cản làm quả bóng chậm lại và chỉ thay đổi kết quả này một chút, vì độ dịch phụ thuộc vào độ dài của đường đi chứ không phụ thuộc vào thời gian.

Với các quả bóng mới, Grimshaw và các đồng nghiệp cho $C_\mathrm{S}$ trong khoảng từ 0,25 đến 0,35 dưới một số Reynolds tới hạn, và một giá trị âm nhỏ hơn, trong khoảng từ $-0{,}05$ đến $-0{,}12$, trên số đó [@grimshaw2024]. Các giá trị âm là **lượn ngược**: quả bóng đi về phía nhẵn. Một quả bóng có $m = \qty{0.156}{kg}$ [@grimshaw2024] và $d = \qty{0.072}{m}$ [@texier2016], nên $A = \qty{4.07e-3}{m^2}$ và $\rho A/(4m) = \qty{7.83e-3}{m^{-1}}$. Với $C_\mathrm{S} = 0{,}3$ và một quả bóng nảy ở cách điểm thả $\qty{15}{m}$, @eq:kck-swing cho $y = \qty{0.53}{m}$, gần với $\qty{0.52}{m}$ mà Grimshaw và các đồng nghiệp đưa ra [@grimshaw2024].

## Cú phát bóng golf

Một quả bóng golf có các vết lõm. Chúng làm lớp biên trở nên rối ở một số Reynolds thấp, nên khủng hoảng lực cản của một quả bóng golf xảy ra gần $\mathrm{Re} = 5 \times 10^4$ đến $8 \times 10^4$ [@crabill2018], tức là từ 17,6 đến $\qty{28.1}{m/s}$ trong không khí của chúng ta. Một cú phát bóng ở $\qty{70}{m/s}$ ở trên khủng hoảng trong suốt đường bay của nó, và hệ số cản của nó giữ ở gần 0,25. Gậy phát bóng cũng cho quả bóng xoáy ngược, và khi đó lực Magnus nâng quả bóng lên.

::: example ex:kck-golf-lift (Lực nâng lên một cú phát bóng golf)
Một quả bóng golf có $m = \qty{45.9}{g}$ và $d = \qty{42.67}{mm}$. Crabill và các đồng nghiệp đã tính dòng chảy quanh một quả bóng xoáy ở tham số quay $S = 0{,}15$ và tìm được $C_\mathrm{L} = 0{,}164$ và $C_\mathrm{D} = 0{,}256$ ở $\mathrm{Re} = 1{,}5 \times 10^5$ [@crabill2018]. Hãy tìm độ xoáy và lực nâng của một cú phát bóng ở $\qty{70}{m/s}$, và so sánh lực nâng với trọng lượng.

Diện tích là $A = \pi (\qty{0.04267}{m})^2/4 = \qty{1.430e-3}{m^2}$. Theo @eq:kck-spin-parameter, độ xoáy là $\omega = S v/(d/2) = 0{,}15 \times \qty{70}{m/s}/\qty{0.02134}{m} = \qty{492}{rad/s}$, tức là 78,3 vòng mỗi giây. Theo @eq:kck-magnus, lực nâng là
$$ F_\mathrm{L} = \tfrac12 \times \qty{1.2}{kg/m^3} \times 0.164 \times \qty{1.430e-3}{m^2} \times (\qty{70}{m/s})^2 = \qty{0.689}{N} . $$
Trọng lượng là $m\const{g} = \qty{0.0459}{kg} \times \const{g} = \qty{0.450}{N}$. Lực nâng bằng 1,53 lần trọng lượng. Ở đầu cú phát bóng, quả bóng không chỉ chống lại trọng lực: nó bị đẩy lên, và đường đi của nó cong lên. Số Reynolds của cú phát bóng là $\mathrm{Re} = 1{,}99 \times 10^5$, lớn hơn của phép tính, nên các giá trị này là một mô hình.
:::

@fig:kck-golf cho thấy tác dụng lên tầm xa. Với các hệ số giữ cố định, một cú phát bóng ở $\qty{10}{°}$ có xoáy ngược lên tới $\qty{20.5}{m}$ và bay xa $\qty{206}{m}$. Cùng cú phát bóng đó không xoáy, với $C_\mathrm{D} = 0{,}247$, lên tới $\qty{6.1}{m}$ và bay xa $\qty{116}{m}$. Xoáy làm quãng bay gần gấp đôi. Một cú phát bóng thật chậm lại, tham số quay của nó tăng và các hệ số của nó thay đổi dọc theo đường đi, nên các số này cho thấy cỡ của hiệu ứng, không phải một quãng bay đo được.

::: figure fig:kck-golf {fig=b1-01-golf width=0.9}
Một cú phát bóng golf ở $\qty{70}{m/s}$ và $\qty{10}{°}$, được tính với xoáy ngược ($C_\mathrm{L} = 0{,}164$, đường liền) và không xoáy (đường đứt nét), với các hệ số của @ex:kck-golf-lift giữ cố định.
:::

## Góc tốt nhất của môn đẩy tạ

Với quả tạ, tỉ số $(v_0/v_t)^2$ của @sec:kck-flight-without-air là $0{,}008$, và chúng ta bỏ qua không khí. Quả tạ rời tay ở độ cao $h$ trên điểm mà nó chạm đất. Một quả bóng phóng từ mặt đất bay xa nhất ở $\qty{45}{°}$, nhưng một quả tạ phóng từ một độ cao bay xa nhất ở một góc thấp hơn.

::: derivation der:kck-best-angle (Góc tốt nhất từ một độ cao)
Một quả tạ rời tay với tốc độ $v$ và góc $\theta$, và chạm đất ở khoảng cách $R$ và độ cao $-h$ dưới điểm thả. Khi không có không khí, $x = v t \cos\theta$ và $z = v t \sin\theta - \tfrac12 g t^2$. Thay $t = x/(v\cos\theta)$ vào $z$, dùng $1/\cos^2\theta = 1 + \tan^2\theta$, và đặt $x = R$, $z = -h$:
$$ -h = R \tan\theta - \frac{g R^2}{2v^2}\,(1 + \tan^2\theta) . $$
Đây là một phương trình bậc hai theo $T = \tan\theta$: $a T^2 - R T + (a - h) = 0$, với $a = g R^2/(2v^2)$. Một góc chỉ tồn tại nếu biệt thức không âm, $R^2 - 4a(a - h) \ge 0$, điều này cho
$$ R^2 \le \frac{v^2}{g^2}\,(v^2 + 2gh) . $$
Ở khoảng cách lớn nhất, biệt thức bằng không, và phương trình bậc hai có nghiệm kép $T = R/(2a) = v^2/(gR)$. Với $R = R_\mathrm{max}$,
$$ R_\mathrm{max} = \frac{v}{g}\sqrt{v^2 + 2gh} , \qquad \tan\theta^* = \frac{v}{\sqrt{v^2 + 2gh}} . $$ {#eq:kck-best-angle}
:::

Với $h = 0$, @eq:kck-best-angle cho $\tan\theta^* = 1$ và $\theta^* = \qty{45}{°}$. Với $h > 0$, $\tan\theta^* < 1$ và góc tốt nhất nhỏ hơn $\qty{45}{°}$. Điểm thả càng cao và cú ném càng chậm thì góc tốt nhất càng thấp.

::: example ex:kck-shot-best (Góc tốt nhất ở một tốc độ cố định)
Một quả tạ rời tay ở $\qty{13}{m/s}$ từ độ cao $\qty{2.1}{m}$ trên độ cao chạm đất của nó. Hãy tìm góc tốt nhất và khoảng cách lớn nhất, và so sánh với một cú ném ở $\qty{45}{°}$.

Ở đây $v^2 + 2gh = \qty{169}{m^2/s^2} + 2 \times \const{g} \times \qty{2.1}{m} = \qty{210.2}{m^2/s^2}$, và căn bậc hai của nó là $\qty{14.498}{m/s}$. Theo @eq:kck-best-angle, $\tan\theta^* = 13/14{,}498 = 0{,}8967$, nên $\theta^* = \qty{41.9}{°}$, và $R_\mathrm{max} = (\qty{13}{m/s}/\const{g}) \times \qty{14.498}{m/s} = \qty{19.21}{m}$. Ở $\qty{45}{°}$, khoảng cách là $\qty{19.12}{m}$, chỉ ít hơn $\qty{9}{cm}$. Gần góc tốt nhất, khoảng cách thay đổi chậm theo góc.
:::

Năm vận động viên đẩy tạ đại học trong nghiên cứu của Linthorne đã thả quả tạ ở góc trung bình từ 31 đến $\qty{36}{°}$, thấp hơn nhiều so với $\qty{42}{°}$ [@linthorne2001]. Linthorne đã giải thích vì sao: một vận động viên không thể ném nhanh ở góc cao như ở góc thấp [@linthorne2001]. Ở góc cao, phần lớn hơn của lực đẩy của cánh tay dùng để nâng quả tạ chống lại trọng lượng của nó, và lực mà vận động viên tác dụng lên quả tạ nhỏ hơn [@linthorne2001]. Ông đã khớp một mô hình của tốc độ thả với các cú ném của năm vận động viên. Với Vận động viên 1 của ông, mô hình cho $\qty{14.6}{m/s}$ ở $\qty{0}{°}$ và $\qty{10.0}{m/s}$ ở $\qty{60}{°}$. Độ cao thả cũng tăng theo góc, vì cánh tay hướng lên cao hơn [@linthorne2001].

@fig:kck-shot đưa tốc độ và độ cao của Vận động viên 1 vào khoảng cách bay. Khi đó góc tốt nhất là $\qty{31.2}{°}$, với $\qty{16.54}{m}$, gần với $\qty{31.3}{°}$ mà Linthorne tìm được bằng phương pháp này [@linthorne2001]. Vận động viên 1 đã ném ở $\qty{34.1}{°}$ [@linthorne2001], nơi mô hình cho $\qty{16.46}{m}$, chỉ ít hơn $\qty{8}{cm}$. Một cú ném ở $\qty{41.9}{°}$ của tốc độ cố định sẽ cho $\qty{15.47}{m}$. Góc tốt nhất của một người ném thật đến từ vận động viên, không đến từ quả tạ.

::: figure fig:kck-shot {fig=b1-01-shot width=1 interactive=kck-shot-put}
(a) Tốc độ thả theo góc thả của Vận động viên 1 của Linthorne [@linthorne2001], từ mô hình của ông. (b) Khoảng cách bay theo góc, cho vận động viên này với tốc độ và độ cao thả của anh ấy (đường liền), và cho một tốc độ cố định $\qty{13}{m/s}$ từ độ cao $\qty{2.1}{m}$ (đường đứt nét). Các chấm đánh dấu các góc tốt nhất. Trong hình động, các thanh trượt đặt tốc độ thả, độ cao và mức giảm của tốc độ theo góc.
:::

::: check chk:kck-sports
1. Vì sao một cú sút phạt có lực cản có cửa sổ góc nâng rộng hơn cùng cú sút đó khi không có không khí?
2. Một quả bóng cricket lượn $\qty{0.5}{m}$ trên $\qty{15}{m}$. Theo @eq:kck-swing, nó lượn bao xa trên $\qty{20}{m}$ với cùng $C_\mathrm{S}$?
3. Theo @eq:kck-best-angle, góc tốt nhất của một cú ném ở $\qty{10}{m/s}$ từ độ cao $\qty{2.0}{m}$ là bao nhiêu?
:::
