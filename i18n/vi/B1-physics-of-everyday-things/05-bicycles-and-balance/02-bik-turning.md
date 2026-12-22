---
title: Rẽ và nghiêng
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/02-bik-turning.md
source_hash: "b1a04958"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô rẽ trên một con đường bằng phẳng mà không nghiêng, vì bốn bánh của nó đứng trên một chân đế rộng. Một chiếc xe đạp không có chân đế về hai bên, nên nó phải nghiêng vào trong mỗi khúc rẽ. Trong mục này chúng ta tìm góc nghiêng từ tốc độ và bán kính, giới hạn mà ma sát đặt lên nó, và động tác đầu tiên của một người đi xe muốn rẽ. Động tác đầu tiên đó trả lời câu hỏi thứ hai của ô Dự đoán.

## Các lực trong một lần rẽ đều

Một người đi xe rẽ sang trái với tốc độ không đổi $v$, với xe đạp ở một góc nghiêng cố định $\phi$. @fig:bik-turn-fbd cho thấy xe đạp và người đi xe nhìn từ phía sau. Có ba lực tác dụng lên chúng: trọng lượng $m\const{g}$ tại khối tâm, và lực của mặt đất tại các điểm tiếp xúc, với một thành phần thẳng đứng $F_\mathrm{N}$ và một thành phần $F_\mathrm{f}$ dọc theo mặt đất. Thành phần dọc theo mặt đất là lực ma sát nghỉ, vì các lốp không trượt. Chúng ta cộng các lực lên hai bánh lại với nhau và vẽ chúng tại một điểm của đường tiếp xúc.

::: figure fig:bik-turn-fbd {fig=b1-05-turn-fbd width=0.6}
Giản đồ lực của một chiếc xe đạp và người đi xe trong một lần rẽ đều sang trái, nhìn từ phía sau. Tâm của đường rẽ ở bên trái. Trọng lượng $m\const{g}$ tác dụng tại khối tâm, ở khoảng cách $h$ tính từ đường tiếp xúc. Mặt đất đẩy lên với $F_\mathrm{N}$ và đẩy về phía tâm với lực ma sát $F_\mathrm{f}$. Tổng của chúng, mũi tên nét đứt, chỉ dọc theo xe đạp tới khối tâm.
:::

::: derivation der:bik-lean (Góc nghiêng trong một lần rẽ đều)
Hãy xét một lần rẽ đều trên mặt đất bằng phẳng: tốc độ $v$ và góc nghiêng $\phi$ không đổi, và khối tâm chuyển động trên một đường tròn nằm ngang bán kính $R$. Xe đạp và người đi xe là một vật rắn. Các lốp mỏng, nên mỗi điểm tiếp xúc nằm trong mặt phẳng của bánh xe của nó.

Khối tâm không lên cao hay hạ thấp, nên các lực thẳng đứng triệt tiêu nhau: $F_\mathrm{N} = m\const{g}$. Theo phương bán kính, hợp lực là lực hướng tâm (@eq:centripetal-force): $F_\mathrm{f} = mv^2/R$.

Góc nghiêng không thay đổi, nên các mômen lực đối với khối tâm triệt tiêu nhau (@eq:sum-torques-zero). Điểm tiếp xúc ở khoảng cách $h$ tính từ khối tâm, dọc theo xe đạp. Lực thẳng đứng $F_\mathrm{N}$ có cánh tay đòn $h\sin\phi$, và nó làm xe đạp dựng lên. Lực nằm ngang $F_\mathrm{f}$ có cánh tay đòn $h\cos\phi$, và nó làm xe đạp nghiêng thêm. Vậy $F_\mathrm{N}h\sin\phi = F_\mathrm{f}h\cos\phi$, và
$$ \tan\phi = \frac{F_\mathrm{f}}{F_\mathrm{N}} = \frac{v^2}{\const{g}R} . $$ {#eq:bik-lean}
:::

Khối lượng và độ cao của khối tâm bị triệt tiêu. Một người đi xe nặng và một người nhẹ, trên một chiếc xe đạp cao hay một chiếc thấp, nghiêng cùng một góc trong cùng một khúc rẽ. @eq:bik-lean có dạng của khúc cua nghiêng của M1, @eq:banked-curve. Lí do cũng giống nhau. Trên một con đường nghiêng không có ma sát, lực của mặt đường vuông góc với mặt đường, và ở đây lực của mặt đất chỉ dọc theo xe đạp, tới khối tâm. Một lực đi qua khối tâm không có mômen lực đối với khối tâm.

Phép suy ra có các điều kiện của nó, và mỗi điều kiện đều có ý nghĩa. Lần rẽ là đều và mặt đất bằng phẳng. Các lốp mỏng. Chúng ta bỏ qua các mômen lực nhỏ từ chuyển động quay của các bánh, vốn đổi hướng trong khi rẽ. Bán kính $R$ là bán kính của quỹ đạo khối tâm. Các điểm tiếp xúc chuyển động trên một đường tròn lớn hơn một chút, thêm $h\sin\phi$, một lượng nhỏ khi $R$ lớn hơn nhiều so với $h$. Và $\phi$ là góc nghiêng của đường thẳng từ đường tiếp xúc tới khối tâm của xe đạp và người đi xe gộp lại, không phải góc nghiêng của khung. Một người đi xe nghiêng người vào trong khúc rẽ nhiều hơn xe đạp có thể giữ xe đạp đứng thẳng hơn; một bài toán ở cuối chương tìm xem thẳng hơn bao nhiêu. Khi nghiêng, một lốp rộng chạm đất ở phía trong mặt phẳng của bánh xe, nên bánh xe phải nghiêng nhiều hơn $\phi$ một chút.

::: example ex:bik-lean-20 (Góc nghiêng ở 20 km/h)
Một người đi xe rẽ trên một khúc rẽ bán kính $R = \qty{10}{m}$ ở $\qty{20}{km/h}$ trên một con đường bằng phẳng. Hãy tìm góc nghiêng.

*Ước lượng.* $v$ lớn hơn $\qty{5}{m/s}$ một chút, nên $v^2 \approx \qty{30}{m^2/s^2}$, và $\const{g}R \approx \qty{100}{m^2/s^2}$. Tang vào khoảng 0,3, ứng với một góc khoảng $17°$.

*Lời giải.* $v = \qty{20}{km/h} = \qty{5.56}{m/s}$, nên $v^2 = \qty{30.86}{m^2/s^2}$. Theo @eq:bik-lean,
$$ \tan\phi = \frac{\qty{30.86}{m^2/s^2}}{\const{g} \times \qty{10}{m}} = 0.315 , $$
và $\phi = 17{,}5°$.

*Kiểm tra.* Tang không có đơn vị, đúng như phải thế. Ở tốc độ gấp đôi, $\tan\phi$ lớn gấp bốn lần, 1,26, và $\phi = 51{,}6°$: góc nghiêng tăng nhanh theo tốc độ. @fig:bik-lean-speed cho thấy góc nghiêng theo tốc độ với ba bán kính.
:::

::: figure fig:bik-lean-speed {fig=b1-05-lean-speed width=0.8 interactive=bik-lean}
Góc nghiêng trong một lần rẽ đều theo tốc độ, từ @eq:bik-lean, với các khúc rẽ bán kính $\qty{5}{m}$, $\qty{10}{m}$ và $\qty{20}{m}$. Đường nét đứt đánh dấu góc nghiêng lớn nhất trên một con đường khô với $\mu_s = 0{,}8$, một giá trị mô hình. Trong hình động bạn chọn tốc độ và bán kính, và góc nghiêng cùng các lực thay đổi theo.
:::

## Ma sát và góc nghiêng lớn nhất

Lực ma sát giữ cho lần rẽ có một giới hạn. Lực ma sát nghỉ lớn nhất là $\mu_sF_\mathrm{N}$ (@eq:static-friction), trong đó $\mu_s$ là hệ số ma sát nghỉ giữa các lốp và mặt đường. Với $F_\mathrm{f} = F_\mathrm{N}\tan\phi$, lần rẽ chỉ giữ được khi
$$ \tan\phi \le \mu_s . $$ {#eq:bik-lean-limit}
Ở một góc nghiêng lớn hơn $\arctan\mu_s$ các lốp trượt ra ngoài và xe đạp đổ. Với một tốc độ $v$, khi đó @eq:bik-lean cho bán kính nhỏ nhất của một khúc rẽ,
$$ R_\mathrm{min} = \frac{v^2}{\mu_s\const{g}} . $$ {#eq:bik-min-radius}
Đây là khúc cua phẳng của M1, @eq:flat-curve-vmax, giải theo bán kính. Các điều kiện là các điều kiện của @eq:bik-lean, và thêm vào đó hệ số phải như nhau ở cả hai bánh. Một chiếc xe đạp phanh hay đạp mạnh trong khi rẽ dùng một phần lực ma sát theo chiều dọc con đường, và phần còn lại cho lần rẽ ít hơn.

::: example ex:bik-min-radius (Khúc rẽ gấp nhất ở 20 km/h)
Một người đi xe ở $\qty{20}{km/h}$ gặp một khúc cua gấp trên một con đường khô. Hãy lấy $\mu_s = 0{,}8$, một giá trị mô hình cho lốp trên mặt nhựa đường khô. Hãy tìm bán kính nhỏ nhất của khúc rẽ và góc nghiêng trong đó. Điều gì thay đổi trên một con đường ướt với hệ số bằng một nửa?

*Ước lượng.* $v^2 \approx 30$ và $\mu_s\const{g} \approx 8$ theo đơn vị SI, nên $R_\mathrm{min}$ vào khoảng $\qty{4}{m}$.

*Lời giải.* Theo @eq:bik-min-radius,
$$ R_\mathrm{min} = \frac{\qty{30.86}{m^2/s^2}}{0.8 \times \const{g}} = \qty{3.93}{m} , $$
và theo @eq:bik-lean-limit góc nghiêng là $\arctan 0{,}8 = 38{,}7°$. Với $\mu_s = 0{,}4$ bán kính tăng gấp đôi lên $\qty{7.86}{m}$, và góc nghiêng lớn nhất giảm xuống $\arctan 0{,}4 = 21{,}8°$.

*Kiểm tra.* Khúc rẽ này có bán kính nhỏ hơn khúc rẽ $\qty{10}{m}$ của @ex:bik-lean-20, và nó cần một góc nghiêng lớn hơn, đúng như phải thế. Trên một chiếc xe đạp thật, một bàn đạp ở điểm thấp nhất của vòng quay, hoặc khung xe, có thể chạm mặt đường trước khi các lốp trượt. Khi đó hình học của xe đạp, không phải ma sát, quyết định góc nghiêng lớn nhất.
:::

## Đánh lái ngược

Một chiếc xe đạp phải nghiêng vào trong khúc rẽ trước khi nó có thể rẽ. Một người đi xe trên một con đường thẳng muốn đi sang trái trước hết phải làm cho xe đạp nghiêng sang trái. Bằng cách nào? @sec:bik-balance-by-steering cho câu trả lời. Các điểm tiếp xúc phải dịch sang phải, ra khỏi chỗ dưới khối tâm. Vậy người đi xe trước hết lái sang phải. Xe đạp bắt đầu một lần rẽ nhỏ sang phải, các điểm tiếp xúc chạy sang phải, và xe đạp bắt đầu nghiêng sang trái. Sau đó người đi xe lái sang trái, vào khúc rẽ, và giữ góc nghiêng mà @eq:bik-lean yêu cầu. Để rẽ trái, trước hết bạn lái sang phải. Lần lái đầu tiên ngược hướng rẽ này là **đánh lái ngược**. Vậy đáp án cho câu hỏi thứ hai của ô Dự đoán là: sang phải.

::: figure fig:bik-countersteer {fig=b1-05-countersteer width=1 interactive=bik-countersteer}
Một lần rẽ sang trái có đánh lái ngược, tính từ mô hình của @eq:bik-steer-lean ở $\qty{20}{km/h}$, trong bốn khung hình. Trên: xe đạp nhìn từ trên xuống; đường nét đứt là hướng chuyển động ban đầu, và các góc lái được vẽ lớn gấp ba lần trong mô hình. Dưới: xe đạp nhìn từ phía sau. (a) Đứng thẳng, đi thẳng. (b) Sau $\qty{0.1}{s}$: người đi xe lái sang phải, các điểm tiếp xúc chạy sang phải, và xe đạp bắt đầu nghiêng sang trái. (c) Sau $\qty{0.6}{s}$: người đi xe lái sang trái, và góc nghiêng tăng lên. (d) Sau $\qty{2.5}{s}$: gần như lần rẽ đều sang trái, với góc nghiêng của @eq:bik-lean. Trong hình động bạn xoay tay lái, và quỹ đạo cùng góc nghiêng thay đổi theo.
:::

Phần lớn người đi xe đánh lái ngược mà không biết [@fajans2000]. Bạn có thể cảm nhận điều đó ở một tốc độ khá nhanh trên một con đường vắng không có xe cộ. Hãy bỏ tay trái khỏi tay lái và đẩy đầu bên phải của tay lái về phía trước bằng lòng bàn tay phải mở. Bàn tay mở chỉ có thể xoay tay lái sang trái, thế nhưng xe đạp đi sang phải [@fajans2000]. Đánh lái ngược cũng giải thích vì sao khó đạp xe dọc theo mép của một bờ vỉa hè cao. Để đi ra xa mép, trước hết bạn phải lái về phía nó [@fajans2000].

@eq:bik-steer-lean cho độ lớn của động tác đầu tiên. Một người đi xe ở $\qty{20}{km/h}$, $v^2 = \qty{30.86}{m^2/s^2}$, lái sang phải một góc $2° = \qty{0.0349}{rad}$. Lúc bắt đầu xe đạp đứng thẳng, nên số hạng $\const{g}\phi$ bằng không, và
$$ \ddot\phi = \frac{v^2\delta}{hw} = \frac{\qty{30.86}{m^2/s^2} \times 0.0349}{\qty{1.1}{m} \times \qty{1.0}{m}} = \qty{0.979}{rad/s^2} $$
hướng sang trái, với các giá trị mô hình $h = \qty{1.1}{m}$ và $w = \qty{1.0}{m}$. Sau $\qty{0.20}{s}$ góc nghiêng vào khoảng $\tfrac12 \times \qty{0.979}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.020}{rad}$, lớn hơn $1°$ một chút. Sau đó trọng lực làm góc nghiêng tăng lên, như trong @sec:bik-balance-by-steering, và người đi xe lái vào khúc rẽ. Với khúc rẽ của @ex:bik-lean-20, góc lái ổn định là $\delta = w/R = \qty{1.0}{m}/\qty{10}{m} = \qty{0.10}{rad}$, tức $5{,}7°$, theo @eq:bik-turn-radius. Một lần lái ngắn $2°$ theo hướng sai bắt đầu một lần rẽ cần $5{,}7°$ theo hướng đúng.

Người đi xe cũng có thể bắt đầu góc nghiêng bằng cơ thể. Khi đạp xe không cầm tay lái, bạn di chuyển hông và vai, và xe đạp nghiêng rồi rẽ [@fajans2000]. Dù bằng cách nào, góc nghiêng đến trước và lần rẽ theo sau.

::: check chk:bik-turning
1. Hãy tìm góc nghiêng của một người đi xe ở $\qty{36}{km/h}$ trên một khúc rẽ bán kính $\qty{40}{m}$.
2. Một người đi xe tăng gấp đôi tốc độ trong cùng một khúc rẽ. Lực ma sát phải tăng lên bao nhiêu lần? Người đi xe có luôn làm được điều này không?
3. Một người đi xe muốn rẽ sang phải. Hãy mô tả động tác đầu tiên của tay lái, và nói nó làm gì với góc nghiêng.
:::
