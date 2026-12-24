---
title: Lực hay năng lượng?
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/06-cen-choosing.md
source_hash: "4c06ae7b"
translator: agent
reviewed_by: ""
---

Nhiều bài toán chuyển động có thể giải theo hai cách. Định luật 2 Newton cho gia tốc, rồi các phương trình chuyển động của Tập S14 cho tốc độ và thời gian. Năng lượng của hệ cho tốc độ chỉ trong một bước, hoàn toàn không cần gia tốc. Bạn nên chọn cách nào? Mục này giải một lần trượt theo cả hai cách và so sánh chúng.

## Cùng một lần trượt, hai cách

@ex:cen-two-ways xét khối vật trên mặt phẳng nghiêng nhám. Cách thứ nhất dùng các lực của Chương 1 và định luật 2 Newton của Tập S14, còn cách thứ hai dùng @eq:cen-friction-energy.

::: example ex:cen-two-ways (Khối vật trên mặt phẳng nghiêng nhám, hai cách)
Khối vật \qty{2.0}{kg} bắt đầu từ trạng thái đứng yên và trượt \qty{2.0}{m} xuống mặt phẳng nghiêng $30^\circ$, hệ số ma sát trượt $\mu_k = 0{,}20$, @fig:cen-two-ways. Tìm tốc độ của khối ở chân dốc, trước tiên bằng lực, rồi bằng năng lượng. Bỏ qua lực cản của không khí.

Dữ kiện: $m = \qty{2.0}{kg}$; $d = \qty{2.0}{m}$; $\theta = 30^\circ$; $\mu_k = 0{,}20$; $g = \const{g}$.

Ước lượng: mặt phẳng nghiêng cao $d \sin 30^\circ = \qty{1.0}{m}$, nên khi không có ma sát $v = \sqrt{2 g h} \approx \sqrt{20} \approx \qty{4.5}{m/s}$. Lực ma sát bằng $\mu_k$ nhân phản lực pháp tuyến. Phản lực pháp tuyến gấp $\cos 30^\circ / \sin 30^\circ \approx 1{,}7$ lần thành phần kéo vật xuống dọc theo mặt dốc. Vậy lực ma sát lấy đi khoảng $0{,}2 \times 1{,}7 \approx 35$ phần trăm năng lượng. Còn lại 65 phần trăm năng lượng, nên tốc độ khoảng $\sqrt{0{,}65} \times \qty{4.5}{m/s} \approx \qty{3.6}{m/s}$.

*Bằng lực.* Các thành phần của trọng lượng dọc theo mặt dốc và vuông góc với mặt dốc lấy từ @eq:fan-slope-parts và @eq:fan-normal:
$$ F_\parallel = m g \sin\theta = \qty{2.0}{kg} \times \const{g} \times \sin 30^\circ = \qty{9.81}{N} , $$
$$ F_N = m g \cos\theta = \qty{2.0}{kg} \times \const{g} \times \cos 30^\circ = \qty{16.9914}{N} . $$
Lực ma sát trượt hướng lên dọc theo mặt dốc, với $F_{f,k} = \mu_k F_N = 0{,}20 \times \qty{16.9914}{N} = \qty{3.3983}{N}$ theo @eq:frc-kinetic. Hợp lực hướng xuống dọc theo mặt dốc là $\qty{9.81}{N} - \qty{3.3983}{N} = \qty{6.4117}{N}$, nên theo định luật 2 Newton (@law:snd-second-law)
$$ a = \frac{F_\text{net}}{m} = \frac{\qty{6.4117}{N}}{\qty{2.0}{kg}} = \qty{3.2059}{m/s^2} . $$
Gia tốc không đổi, nên @eq:acc-v2 với $v_0 = 0$ cho
$$ v = \sqrt{2 a d} = \sqrt{2 \times \qty{3.2059}{m/s^2} \times \qty{2.0}{m}} = \qty{3.5810}{m/s} \approx \qty{3.6}{m/s} . $$

*Bằng năng lượng.* Hệ gồm khối vật, Trái Đất và mặt phẳng nghiêng, mức không ở chân dốc. Độ cao điểm xuất phát là $h = d \sin\theta = \qty{1.0}{m}$, nên ở đỉnh dốc
$$ U_1 = m g h = \qty{2.0}{kg} \times \const{g} \times \qty{1.0}{m} = \qty{19.62}{J} . $$
Nhiệt năng lấy từ @eq:cen-thermal, với $F_{f,k} = \qty{3.3983}{N}$ như trên:
$$ \Delta E_\text{th} = F_{f,k}\,d = \qty{3.3983}{N} \times \qty{2.0}{m} = \qty{6.7966}{J} . $$
@eq:cen-friction-energy với $K_1 = 0$ và $U_2 = 0$ cho $K_2 = U_1 - \Delta E_\text{th} = \qty{19.62}{J} - \qty{6.7966}{J} = \qty{12.8234}{J}$, nên
$$ v = \sqrt{\frac{2 K_2}{m}} = \sqrt{\frac{2 \times \qty{12.8234}{J}}{\qty{2.0}{kg}}} = \qty{3.5810}{m/s} \approx \qty{3.6}{m/s} . $$

Đơn vị: niutơn trên kilôgam là $\mathrm{m/s^2}$, và jun trên kilôgam là $\mathrm{m^2/s^2}$, có căn bậc hai là $\mathrm{m/s}$.

Kiểm tra: hai cách cho kết quả trùng nhau tới chữ số cuối, đúng như phải thế, và cũng khớp với ước lượng \qty{3.6}{m/s}. Với $\mu_k = 0$, cả hai cách đều cho $v = \sqrt{2 g h} = \qty{4.4294}{m/s}$. Với $\mu_k = \tan 30^\circ = 0{,}577$, lực ma sát bằng thành phần kéo vật xuống dọc theo mặt dốc. Khi đó khối vật hoàn toàn không tăng tốc.
:::

::: figure fig:cen-two-ways {fig=s15-04-two-ways width=1}
Khối vật ở @ex:cen-two-ways. (a) Các lực tác dụng lên khối: trọng lượng, phản lực pháp tuyến và lực ma sát trượt hướng lên dọc theo mặt dốc. Cách dùng lực cộng các lực này lại. (b) Các cột năng lượng ở đỉnh dốc và ở chân dốc, mức không ở chân dốc. Cách dùng năng lượng chia \qty{19.6}{J} của $U_g$ cho $K$ và $E_\text{th}$.
:::

## Khi nào năng lượng nhanh hơn

So sánh hai cách. Cách dùng lực cần các thành phần của trọng lượng, hợp lực, gia tốc và một phương trình chuyển động. Cách dùng năng lượng chỉ cần các độ cao, nhiệt năng và $K = \frac{1}{2} m v^2$. Khi có ma sát, hai cách dài gần như nhau, vì cả hai đều cần $F_N$ để tìm lực ma sát. Khi không có ma sát, cách dùng năng lượng chỉ mất một dòng, $v = \sqrt{2 g h}$.

Năng lượng nhanh hơn nhiều khi đường đi cong, như trên cầu trượt cong, tàu lượn siêu tốc hay con lắc. Ở đó phản lực pháp tuyến đổi hướng tại mỗi điểm, nên gia tốc cũng thay đổi. Khi đó các phương trình cho gia tốc không đổi không áp dụng được. Cách dùng năng lượng không quan tâm đến hình dạng đường đi. Cách này chỉ cần độ cao ở hai thời điểm, như ở @sec:cen-roller-coaster và @sec:cen-pendulum. Năng lượng không có hướng, nên không có thành phần nào phải tìm.

Chọn năng lượng khi bài toán hỏi tốc độ ở độ cao cho trước hay sau quãng đường cho trước. Chọn lực khi bài toán hỏi gia tốc, lực ở một thời điểm, hay thời gian.

## Điều năng lượng không cho được

Năng lượng cho tốc độ, nhưng không cho thời gian, như @fig:cen-same-height cho thấy với hai mặt phẳng nghiêng nhẵn cùng cao \qty{1.0}{m}. Theo năng lượng, khối vật tới chân mỗi mặt phẳng nghiêng với cùng tốc độ, $\sqrt{2 g h} = \qty{4.43}{m/s}$, nhưng không cùng thời gian. Trên mặt phẳng nghiêng dốc, gia tốc $g \sin\theta$ (@eq:fan-smooth) lớn hơn, và đường đi ngắn hơn.

Để tìm thời gian, bạn cần gia tốc. Trên mặt phẳng nghiêng thẳng, xuất phát từ trạng thái đứng yên, tốc độ trung bình bằng nửa tốc độ cuối (@eq:acc-x-mean). Vậy thời gian là $t = 2d/v$. Mặt phẳng nghiêng thoải $30^\circ$ dài \qty{2.0}{m}, nên lần trượt mất $2 \times \qty{2.0}{m} / \qty{4.4294}{m/s} = \qty{0.90}{s}$. Mặt phẳng nghiêng dốc $60^\circ$ dài \qty{1.1547}{m}, nên lần trượt trên đó mất \qty{0.52}{s}. Năng lượng cũng không cho hướng chuyển động. Vì vậy năng lượng không cho biết quả bóng rơi xuống chỗ nào, chỉ cho biết quả bóng nhanh thế nào khi tới đó.

::: figure fig:cen-same-height {fig=s15-04-same-height width=1}
Hai mặt phẳng nghiêng nhẵn cùng cao \qty{1.0}{m}, vẽ cùng tỉ lệ. Khối vật trượt từ đỉnh của mặt phẳng nghiêng nào cũng tới chân dốc với cùng tốc độ \qty{4.43}{m/s}, đúng như năng lượng cho biết. Thời gian thì khác nhau: \qty{0.90}{s} trên mặt phẳng nghiêng thoải và \qty{0.52}{s} trên mặt phẳng nghiêng dốc.
:::

::: check chk:cen-choosing
1. Người trượt tuyết bắt đầu từ trạng thái đứng yên ở đỉnh ngọn đồi băng cong, cao \qty{12}{m}. Cách nào cho tốc độ của chị ở chân đồi nhanh hơn? Tìm tốc độ đó, khi không có ma sát và lực cản.
2. Ở @ex:cen-two-ways, khối vật mất \qty{1.1170}{s} để trượt xuống. Nếu không có ma sát, khối sẽ mất bao lâu?
3. Vì sao năng lượng của con lắc không cho biết một lần dao động kéo dài bao lâu?
4. Thùng hàng trượt xuống mặt phẳng nghiêng nhám. Giải thích vì sao cách dùng năng lượng vẫn cần phản lực pháp tuyến.
5. Hai quả bóng trượt không ma sát từ cùng độ cao, một quả trên mặt phẳng nghiêng thoải, một quả trên mặt phẳng nghiêng dốc. Quả nào tới chân dốc trước, và quả nào nhanh hơn ở đó?
:::
