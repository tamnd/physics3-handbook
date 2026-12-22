---
title: Rẽ và nghiêng
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/02-bik-turning.md
source_hash: "ab0c3951"
translator: agent
reviewed_by: ""
---

Ô tô rẽ trên đường bằng mà không nghiêng, vì bốn bánh xe đứng trên chân đế rộng. Xe đạp không có chân đế về hai bên, nên khúc rẽ nào nó cũng phải nghiêng vào trong. Phải nghiêng bao nhiêu, và được nghiêng tới đâu? Trước hết ta tìm góc nghiêng từ tốc độ và bán kính, rồi tìm giới hạn mà ma sát đặt ra. Cuối cùng là động tác đầu tiên của người muốn rẽ, và đó cũng là đáp án cho câu hỏi thứ hai của ô Dự đoán.

## Các lực trong lần rẽ đều

Người đi xe rẽ trái với tốc độ không đổi $v$, xe giữ góc nghiêng cố định $\phi$. @fig:bik-turn-fbd vẽ xe và người nhìn từ phía sau. Có ba lực tác dụng lên họ. Trọng lượng $m\const{g}$ đặt tại khối tâm. Mặt đất đẩy tại các điểm tiếp xúc, với thành phần thẳng đứng $F_\mathrm{N}$ và thành phần $F_\mathrm{f}$ dọc theo mặt đất. Thành phần dọc mặt đất là ma sát nghỉ, vì lốp không trượt. Ta gộp lực lên hai bánh lại và vẽ chúng tại một điểm trên đường tiếp xúc.

::: figure fig:bik-turn-fbd {fig=b1-05-turn-fbd width=0.6}
Giản đồ lực của xe đạp và người đi xe khi rẽ đều sang trái, nhìn từ phía sau. Tâm vòng rẽ ở bên trái. Trọng lượng $m\const{g}$ đặt tại khối tâm, cách đường tiếp xúc một khoảng $h$. Mặt đất đẩy lên bằng lực $F_\mathrm{N}$ và đẩy vào phía tâm bằng lực ma sát $F_\mathrm{f}$. Tổng hai lực, mũi tên nét đứt, chạy dọc theo xe tới khối tâm.
:::

::: derivation der:bik-lean (Góc nghiêng trong một lần rẽ đều)
Xét lần rẽ đều trên mặt đất bằng. Tốc độ $v$ và góc nghiêng $\phi$ không đổi, còn khối tâm chạy trên đường tròn nằm ngang bán kính $R$. Xe và người là một vật rắn. Lốp mỏng, nên mỗi điểm tiếp xúc nằm trong mặt phẳng bánh xe chứa nó.

Khối tâm không lên không xuống, nên các lực thẳng đứng cân bằng nhau: $F_\mathrm{N} = m\const{g}$. Theo phương bán kính, hợp lực là lực hướng tâm (@eq:centripetal-force): $F_\mathrm{f} = mv^2/R$.

Góc nghiêng không đổi, nên các mômen lực đối với khối tâm triệt tiêu nhau (@eq:sum-torques-zero). Điểm tiếp xúc cách khối tâm một khoảng $h$, dọc theo xe. Lực thẳng đứng $F_\mathrm{N}$ có cánh tay đòn $h\sin\phi$ và dựng xe lên. Lực nằm ngang $F_\mathrm{f}$ có cánh tay đòn $h\cos\phi$ và làm xe ngã thêm. Vậy $F_\mathrm{N}h\sin\phi = F_\mathrm{f}h\cos\phi$, và
$$ \tan\phi = \frac{F_\mathrm{f}}{F_\mathrm{N}} = \frac{v^2}{\const{g}R} . $$ {#eq:bik-lean}
:::

@eq:bik-lean nói gì với ta? Khối lượng và độ cao khối tâm đều mất đi. Vậy người nặng hay người nhẹ, xe cao hay xe thấp, trong cùng khúc rẽ đều nghiêng cùng một góc. Phương trình có dạng của khúc cua nghiêng trong M1, @eq:banked-curve, và vì cùng lí do. Trên đường nghiêng không ma sát, lực của mặt đường vuông góc với mặt đường. Ở đây lực của mặt đất chạy dọc theo xe, tới khối tâm. Trong cả hai trường hợp, lực đi qua khối tâm nên không có mômen đối với khối tâm.

Kết quả này đúng cho lần rẽ đều trên mặt đất bằng với lốp mỏng, và điều kiện nào cũng quan trọng. Ta còn bỏ qua các mômen lực nhỏ do bánh xe quay, vì chúng đổi hướng khi rẽ. Bán kính $R$ là bán kính quỹ đạo của khối tâm. Các điểm tiếp xúc chạy trên đường tròn lớn hơn một đoạn $h\sin\phi$, nhỏ khi $R$ lớn hơn nhiều so với $h$. Vậy $\phi$ là góc nghiêng nào? Đó là góc nghiêng của đường nối đường tiếp xúc với khối tâm chung của xe và người. Đó không phải góc nghiêng của khung xe. Vì thế người đi xe nghiêng người sâu hơn vào khúc rẽ thì có thể giữ xe đứng thẳng hơn. Một bài toán cuối chương tìm xem thẳng hơn bao nhiêu. Khi nghiêng, lốp rộng chạm đất ở phía trong mặt phẳng bánh xe. Khi đó bánh xe phải nghiêng hơn $\phi$ một chút.

::: example ex:bik-lean-20 (Góc nghiêng ở 20 km/h)
Người đi xe rẽ trên khúc rẽ bán kính $R = \qty{10}{m}$ với tốc độ $\qty{20}{km/h}$, trên đường bằng. Hãy tìm góc nghiêng.

*Ước lượng.* $v$ hơn $\qty{5}{m/s}$ một chút, nên $v^2 \approx \qty{30}{m^2/s^2}$, còn $\const{g}R \approx \qty{100}{m^2/s^2}$. Tang vào khoảng 0,3, tức góc chừng $17°$.

*Lời giải.* $v = \qty{20}{km/h} = \qty{5.5556}{m/s}$, nên $v^2 = \qty{30.86}{m^2/s^2}$. Theo @eq:bik-lean,
$$ \tan\phi = \frac{\qty{30.86}{m^2/s^2}}{\const{g} \times \qty{10}{m}} = 0.315 , $$
và $\phi = 17{,}5°$.

*Kiểm tra.* Tang không có đơn vị, đúng như phải thế. Khi tốc độ gấp đôi, $\tan\phi$ gấp bốn, thành 1,26, và $\phi = 51{,}6°$: góc nghiêng tăng nhanh theo tốc độ. @fig:bik-lean-speed vẽ góc nghiêng theo tốc độ với ba bán kính.
:::

::: figure fig:bik-lean-speed {fig=b1-05-lean-speed width=0.8 interactive=bik-lean}
Góc nghiêng khi rẽ đều theo tốc độ, từ @eq:bik-lean, với các khúc rẽ bán kính $\qty{5}{m}$, $\qty{10}{m}$ và $\qty{20}{m}$. Đường nét đứt đánh dấu góc nghiêng lớn nhất trên đường khô với $\mu_s = 0{,}8$, một giá trị mô hình. Trong hình động, bạn chọn tốc độ và bán kính, rồi góc nghiêng và các lực thay đổi theo.
:::

## Ma sát và góc nghiêng lớn nhất

Vì sao người đi xe không thể vào cua với tốc độ bất kì? Vì lực ma sát giữ lần rẽ có giới hạn. Ma sát nghỉ lớn nhất bằng $\mu_sF_\mathrm{N}$ (@eq:static-friction), với $\mu_s$ là hệ số ma sát nghỉ giữa lốp và mặt đường. Vì $F_\mathrm{f} = F_\mathrm{N}\tan\phi$, lần rẽ chỉ giữ được khi
$$ \tan\phi \le \mu_s . $$ {#eq:bik-lean-limit}
Nghiêng quá $\arctan\mu_s$ thì lốp trượt ra ngoài và xe đổ. Với tốc độ $v$ cho trước, @eq:bik-lean khi đó cho bán kính nhỏ nhất của khúc rẽ,
$$ R_\mathrm{min} = \frac{v^2}{\mu_s\const{g}} . $$ {#eq:bik-min-radius}
Đây là khúc cua phẳng của M1, @eq:flat-curve-vmax, giải ra bán kính. Nó đúng với các điều kiện của @eq:bik-lean, nếu hệ số ma sát ở hai bánh như nhau. Phanh hay đạp mạnh khi đang rẽ sẽ dùng một phần ma sát theo chiều dọc đường, nên phần còn lại cho lần rẽ ít đi.

::: example ex:bik-min-radius (Khúc rẽ gấp nhất ở 20 km/h)
Người đi xe ở $\qty{20}{km/h}$ gặp khúc cua gấp trên đường khô. Lấy $\mu_s = 0{,}8$, giá trị mô hình cho lốp trên nhựa đường khô. Hãy tìm bán kính nhỏ nhất của khúc rẽ và góc nghiêng khi đó. Trên đường ướt, hệ số chỉ còn một nửa, thì điều gì thay đổi?

*Ước lượng.* Theo đơn vị SI, $v^2 \approx 30$ và $\mu_s\const{g} \approx 8$, nên $R_\mathrm{min}$ chừng $\qty{4}{m}$.

*Lời giải.* Theo @eq:bik-min-radius,
$$ R_\mathrm{min} = \frac{\qty{30.86}{m^2/s^2}}{0.8 \times \const{g}} = \qty{3.93}{m} , $$
và theo @eq:bik-lean-limit góc nghiêng là $\arctan 0{,}8 = 38{,}7°$. Với $\mu_s = 0{,}4$, bán kính tăng gấp đôi thành $\qty{7.86}{m}$, còn góc nghiêng lớn nhất giảm xuống $\arctan 0{,}4 = 21{,}8°$.

*Kiểm tra.* Khúc rẽ này có bán kính nhỏ hơn khúc rẽ $\qty{10}{m}$ của @ex:bik-lean-20, nên cần nghiêng nhiều hơn, đúng như phải thế. Trên xe đạp thật, bàn đạp ở điểm thấp nhất, hoặc khung xe, có thể chạm mặt đường trước khi lốp trượt. Khi đó hình dạng của xe, chứ không phải ma sát, quyết định góc nghiêng lớn nhất.
:::

## Đánh lái ngược

Xe đạp phải nghiêng vào khúc rẽ rồi mới rẽ được. Vậy người đang đi đường thẳng muốn sang trái thì trước hết phải làm xe nghiêng sang trái. Bằng cách nào? @sec:bik-balance-by-steering đã trả lời: các điểm tiếp xúc phải dịch sang phải, ra khỏi chỗ dưới khối tâm. Nên trước tiên người đi xe lái sang phải. Xe bắt đầu rẽ nhẹ sang phải, các điểm tiếp xúc chạy sang phải, và xe bắt đầu nghiêng sang trái. Rồi người đi xe lái sang trái, vào khúc rẽ, và giữ góc nghiêng mà @eq:bik-lean đòi hỏi (@fig:bik-countersteer). Muốn rẽ trái, trước hết bạn lái sang phải. Cú lái đầu tiên ngược hướng rẽ này là **đánh lái ngược**, và nó trả lời câu hỏi thứ hai của ô Dự đoán: sang phải.

::: figure fig:bik-countersteer {fig=b1-05-countersteer width=1 interactive=bik-countersteer}
Lần rẽ trái có đánh lái ngược, tính từ mô hình của @eq:bik-steer-lean ở $\qty{20}{km/h}$, qua bốn khung hình. Hàng trên: xe nhìn từ trên xuống. Đường nét đứt là hướng đi ban đầu, và góc lái được vẽ lớn gấp ba so với mô hình. Hàng dưới: xe nhìn từ phía sau. (a) Xe đứng thẳng, đi thẳng. (b) Sau $\qty{0.1}{s}$: người đi xe lái sang phải, các điểm tiếp xúc chạy sang phải, và xe bắt đầu nghiêng sang trái. (c) Sau $\qty{0.6}{s}$: người đi xe lái sang trái, và góc nghiêng tăng lên. (d) Sau $\qty{2.5}{s}$: gần như đã rẽ đều sang trái, với góc nghiêng của @eq:bik-lean. Trong hình động, bạn xoay tay lái, rồi quỹ đạo và góc nghiêng thay đổi theo.
:::

Phần lớn người đi xe đánh lái ngược mà không hay biết [@fajans2000]. Bạn có thể tự cảm nhận khi đi khá nhanh trên con đường vắng, không có xe cộ. Bỏ tay trái khỏi tay lái, rồi dùng lòng bàn tay phải mở đẩy đầu phải của tay lái về phía trước. Bàn tay mở chỉ có thể xoay tay lái sang trái, thế mà xe lại đi sang phải [@fajans2000]. Đánh lái ngược cũng giải thích vì sao khó đạp xe sát một bờ vỉa hè cao. Muốn rời xa mép, trước hết bạn phải lái về phía mép [@fajans2000].

Cú lái đầu tiên lớn cỡ nào? @eq:bik-steer-lean cho ta biết. Người đi xe ở $\qty{20}{km/h}$, tức $v^2 = \qty{30.86}{m^2/s^2}$, lái sang phải $2° = \qty{0.0349}{rad}$. Lúc đầu xe đứng thẳng, nên số hạng $\const{g}\phi$ bằng không, và
$$ \ddot\phi = \frac{v^2\delta}{hw} = \frac{\qty{30.86}{m^2/s^2} \times 0.0349}{\qty{1.1}{m} \times \qty{1.0}{m}} = \qty{0.979}{rad/s^2} $$
hướng sang trái, với các giá trị mô hình $h = \qty{1.1}{m}$ và $w = \qty{1.0}{m}$. Sau $\qty{0.20}{s}$, góc nghiêng chừng $\tfrac12 \times \qty{0.979}{rad/s^2} \times (\qty{0.20}{s})^2 = \qty{0.020}{rad}$, hơn $1°$ một chút. Rồi trọng lực làm góc nghiêng lớn dần, như ở @sec:bik-balance-by-steering, và người đi xe lái vào khúc rẽ. Với khúc rẽ của @ex:bik-lean-20, góc lái ổn định là $\delta = w/R = \qty{1.0}{m}/\qty{10}{m} = \qty{0.10}{rad}$, tức $5{,}7°$, theo @eq:bik-turn-radius. Chỉ một cú lái ngắn $2°$ sai hướng đã mở đầu cho lần rẽ cần $5{,}7°$ đúng hướng.

Người đi xe cũng có thể khởi đầu cú nghiêng bằng thân người. Khi buông tay lái, bạn xoay hông và vai, xe nghiêng rồi rẽ theo [@fajans2000]. Cách nào cũng vậy, nghiêng đến trước, rẽ theo sau.

::: check chk:bik-turning
1. Hãy tìm góc nghiêng của người đi xe ở $\qty{36}{km/h}$ trên khúc rẽ bán kính $\qty{40}{m}$.
2. Người đi xe tăng gấp đôi tốc độ trên cùng khúc rẽ. Lực ma sát phải tăng bao nhiêu lần? Người đi xe có luôn làm được điều này không?
3. Người đi xe muốn rẽ phải. Hãy tả cú lái đầu tiên của tay lái, và nói nó tác động thế nào lên góc nghiêng.
:::
