---
title: Các giới hạn Carnot
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/02-frg-carnot-limits.md
source_hash: "42161484"
translator: agent
reviewed_by: ""
---

Với mỗi jun công, bơm nhiệt có thể cấp nhiều nhất bao nhiêu nhiệt? Chương 7 đã trả lời câu hỏi ấy cho tủ lạnh. Tủ lạnh tốt nhất là một động cơ thuận nghịch chạy ngược, và @eq:sdl-fridge-limit cho hệ số của nó: $K_\mathrm{fr} \le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$. Với cùng cỗ máy, @eq:frg-plus-one cộng thêm một. Vậy giới hạn của bơm nhiệt là
$$ K_\mathrm{hp} \le \frac{T_\mathrm{c}}{T_\mathrm{h} - T_\mathrm{c}} + 1 = \frac{T_\mathrm{h}}{T_\mathrm{h} - T_\mathrm{c}} , $$ {#eq:frg-hp-limit}
dấu bằng chỉ xảy ra với máy thuận nghịch. Cả hai giới hạn đều là hệ số Carnot, và cả hai đều có hiệu $T_\mathrm{h} - T_\mathrm{c}$ ở mẫu số. Giới kĩ thuật gọi hiệu ấy là độ nâng.

::: example ex:frg-winter-limit (Giới hạn Carnot của bơm nhiệt về mùa đông)
Một ngôi nhà được giữ ở \qty{21}{°C} trong khi không khí ngoài trời ở \qty{-5}{°C}. Tìm nhiệt lượng lớn nhất mà một bơm nhiệt bất kì có thể cấp cho ngôi nhà với mỗi jun công. Tìm cả nhiệt lượng lớn nhất mà nó có thể lấy từ không khí.

*Giải.* Tính theo kelvin, $T_\mathrm{h} = \qty{294.15}{K}$ và $T_\mathrm{c} = \qty{268.15}{K}$, nên độ nâng là \qty{26}{K}. Theo @eq:frg-hp-limit,
$$ K_\mathrm{hp} \le \frac{294.15}{26} = 11.3 . $$
Trong mỗi \qty{11.3}{J} tới ngôi nhà, \qty{1}{J} là công và \qty{10.3}{J} đến từ không khí.

*Kiểm tra.* Lò sưởi điện cho \qty{1}{J} với mỗi jun. Giới hạn này gấp mười một lần con số ấy, dù không khí đang dưới điểm đóng băng.
:::

@fig:frg-carnot-cop vẽ cả hai giới hạn theo độ nâng, với phía ấm giữ ở \qty{21}{°C}. Độ nâng nhỏ làm các giới hạn rất lớn, còn độ nâng lớn kéo chúng xuống nhanh. Ở độ nâng \qty{10}{K}, một bơm nhiệt thuận nghịch sẽ cho \qty{29}{J} với mỗi jun, còn ở \qty{60}{K} chỉ còn \qty{4.9}{J}. Dù không khí lạnh đến đâu, giới hạn của bơm nhiệt không bao giờ xuống tới 1, vì $T_\mathrm{h}$ luôn lớn hơn $T_\mathrm{h} - T_\mathrm{c}$ khi $T_\mathrm{c} > 0$.

::: figure fig:frg-carnot-cop {fig=t1-09-carnot-cop width=0.8 interactive=frg-carnot-cop}
Các giới hạn Carnot của @eq:sdl-fridge-limit và @eq:frg-hp-limit theo độ nâng $T_\mathrm{h} - T_\mathrm{c}$, với $T_\mathrm{h} = \qty{294.15}{K}$. Hai đường cong luôn cách nhau 1. Các chấm đánh dấu ngôi nhà của @ex:frg-winter-limit, với độ nâng \qty{26}{K}: 11,3 cho bơm nhiệt và 10,3 cho tủ lạnh.
:::

::: simulation sim:frg-cycle (Chu trình Carnot chạy ngược) {sim=cycle}
Chương trình `sims/T1/cycle` của Chương 6 (@sim:eng-cycle) còn cho chu trình Carnot của khí lí tưởng chạy ngược. Nó giữ phía ấm ở \qty{293}{K} và đưa phía lạnh từ \qty{250}{K} lên \qty{290}{K}. Với mỗi nhiệt độ, nó cộng công và nhiệt lượng của bốn quá trình rồi làm phép chia. Khi phía lạnh ở \qty{250}{K}, mỗi jun công giúp khí nhận vào \qty{5.81}{J} nhiệt và nhả ra \qty{6.81}{J}. Ở \qty{280}{K}, hai con số là 21,5 và 22,5, còn ở \qty{290}{K} là 96,7 và 97,7. Chúng luôn hơn kém nhau 1, và khớp với @eq:sdl-fridge-limit và @eq:frg-hp-limit. Chương trình ghi chúng vào tệp `carnot.csv`.
:::

## Độ nâng mà cỗ máy phải chịu

Bơm nhiệt thật phải chịu độ nâng lớn hơn độ chênh giữa ngôi nhà và không khí. Nhiệt chỉ truyền từ chỗ ấm hơn sang chỗ lạnh hơn, nên chất lỏng phải lạnh hơn không khí ngoài trời mới lấy được nhiệt từ nó. Nó cũng phải ấm hơn dòng nước mà nó đun. Ở bơm nhiệt nguồn không khí thông thường, dàn lạnh chạy thấp hơn không khí khoảng \qty{6}{K}. Phía nóng chạy cao hơn khoảng \qty{5}{K} so với dòng nước chảy tới sàn hoặc bộ tản nhiệt của ngôi nhà. @fig:frg-lifts cho thấy bậc thang nhiệt độ vào một ngày \qty{-5}{°C}.

::: figure fig:frg-lifts {fig=t1-09-lifts width=1}
Các nhiệt độ của một bơm nhiệt vào một ngày \qty{-5}{°C}, ngôi nhà ở \qty{21}{°C}. Dàn lạnh chạy ở \qty{-11}{°C}. (a) Với sưởi dưới sàn, nước chảy ra ở \qty{35}{°C} và phía nóng chạy ở \qty{40}{°C}, độ nâng \qty{51}{K}. (b) Với các bộ tản nhiệt nhỏ, nước phải chảy ra ở \qty{55}{°C}, phía nóng chạy ở \qty{60}{°C}, độ nâng \qty{71}{K}.
:::

Với sưởi dưới sàn, giới hạn của @eq:frg-hp-limit là $313{,}15/51 = 6{,}14$. Với bộ tản nhiệt, nó là $333{,}15/71 = 4{,}69$. Ma sát trong máy nén và dòng chảy qua các van của nó còn làm mất thêm, và máy thật đạt khoảng một nửa giới hạn. Vậy cùng bơm nhiệt ấy cho khoảng 3 jun với mỗi jun khi sưởi sàn, và khoảng 2,3 khi dùng bộ tản nhiệt. Vì thế những người lắp bơm nhiệt đề nghị dùng bộ tản nhiệt lớn hoặc sàn ấm, và nhà cách nhiệt tốt. Dòng nước mát hơn là cách rẻ nhất để giảm độ nâng.

Nguồn ấm hơn cũng có lợi như thế. Đất ở độ sâu một hai mét giữ gần \qty{10}{°C} suốt mùa đông, trong khi không khí có thể xuống \qty{-5}{°C}. Bơm nhiệt nguồn đất có độ nâng nhỏ hơn, và @sec:frg-real cho thấy số liệu của nó tốt hơn.

::: check chk:frg-carnot-limits
1. Tìm giới hạn Carnot của một bơm nhiệt sưởi ngôi nhà ở \qty{20}{°C} từ không khí ở \qty{0}{°C}, và ở \qty{-20}{°C}.
2. Một tủ đông ở \qty{-20}{°C} đặt trong căn bếp ở \qty{20}{°C}. Tìm giới hạn Carnot $K_\mathrm{fr}$ của nó.
3. Vì sao dàn lạnh của bơm nhiệt phải lạnh hơn không khí ngoài trời?
4. Chứng tỏ rằng giới hạn Carnot của bơm nhiệt lớn hơn 1 với mọi $T_\mathrm{c} > 0$.
:::
