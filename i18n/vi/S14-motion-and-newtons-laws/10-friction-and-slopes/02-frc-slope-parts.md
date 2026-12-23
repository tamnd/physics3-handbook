---
title: Các thành phần của trọng lượng trên mặt dốc
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/02-frc-slope-parts.md
source_hash: "630b638e"
translator: agent
reviewed_by: ""
---

Nghiêng tấm ván có quyển sách nằm trên, và trọng lượng của quyển sách vẫn hướng thẳng xuống. Lúc này tấm ván nằm xiên, nên trọng lượng không hướng dọc theo tấm ván, cũng không hướng thẳng vào tấm ván. Một phần trọng lượng làm quyển sách trượt xuống dọc tấm ván, còn một phần ép quyển sách vào tấm ván. Mục này tìm hai thành phần ấy từ các cạnh của mặt dốc, không cần đến góc.

## Chiều dài, chiều cao và cạnh đáy

Nhìn từ bên cạnh, mặt dốc phẳng và sàn bên dưới tạo thành một tam giác vuông, @fig:frc-slope-sides. Cạnh dài nhất là chính mặt dốc, có chiều dài $L$. Chiều cao $h$ được đo thẳng đứng từ sàn tới đỉnh mặt dốc, còn cạnh đáy $d$ được đo dọc theo sàn. Theo định lí Pythagoras (math3:S12, Chương 9),
$$ L^2 = h^2 + d^2 . $$
Tỉ số $h/d$ cho biết mặt dốc dốc đến mức nào. Sàn nằm ngang có $h = 0$ và $d = L$. Mặt dốc hơn có cùng chiều dài thì có $h$ lớn hơn và $d$ nhỏ hơn.

::: figure fig:frc-slope-sides {fig=s14-10-slope-sides width=0.9}
Tấm ván làm mặt dốc, nhìn từ bên cạnh. Chiều dài $L$ nằm dọc theo tấm ván, chiều cao $h$ thẳng đứng, và cạnh đáy $d$ nằm dọc theo sàn. Hãy nhìn góc vuông giữa chiều cao và cạnh đáy: ba cạnh tạo thành một tam giác vuông.
:::

## Hai tam giác cùng hình dạng

Ở Chương 5, bạn đã tách một vectơ thành hai thành phần vuông góc dọc theo $x$ và $y$ (@sec:tdm-pythagoras). Ở đây hai phương là dọc theo mặt dốc và vuông góc với mặt dốc. Thành phần dọc theo mặt dốc, $F_\parallel$, hướng xuống dốc. Thành phần vuông góc với mặt dốc, $F_\perp$, hướng vào mặt dốc. Hai lực này hợp lại thành trọng lượng, nên chúng là **các thành phần của trọng lượng**. Khi vẽ nối đầu với đuôi, chúng tạo thành một tam giác vuông có cạnh dài nhất là trọng lượng, @fig:frc-similar.

::: figure fig:frc-similar {fig=s14-10-similar width=1}
(a) Quyển sách trên tấm ván, trọng lượng được tách thành thành phần dọc theo mặt dốc và thành phần vuông góc với mặt dốc. Các đường nét đứt hoàn thành hình chữ nhật. (b) Tam giác của trọng lượng và hai thành phần, đặt cạnh tam giác của mặt dốc. Hãy nhìn các góc được đánh dấu: góc giữa trọng lượng và thành phần vuông góc với mặt dốc bằng góc ở chân mặt dốc.
:::

Tam giác lực này có cùng hình dạng với tam giác của mặt dốc. Vì sao lực và độ dài lại tạo nên cùng một hình? Trọng lượng vuông góc với cạnh đáy $d$, và $F_\perp$ vuông góc với mặt dốc $L$. Quay tam giác của mặt dốc đi một góc vuông, thì cạnh đáy nằm dọc theo trọng lượng, còn mặt dốc nằm dọc theo $F_\perp$. Vậy góc giữa trọng lượng và $F_\perp$ bằng góc ở chân mặt dốc. Cả hai tam giác cũng có một góc vuông, nên chúng là hai tam giác đồng dạng (math3:S12, Chương 6). Tỉ số các cạnh tương ứng của chúng bằng nhau, và từ đó ta có hai thành phần.

::: derivation der:frc-slope-parts (Các thành phần của trọng lượng trên mặt dốc)
Vật có trọng lượng $F_g$ nằm trên mặt dốc phẳng có chiều dài $L > 0$, chiều cao $h$ và cạnh đáy $d$, với $L^2 = h^2 + d^2$. Tách trọng lượng thành thành phần $F_\parallel$ dọc theo mặt dốc và thành phần $F_\perp$ vuông góc với mặt dốc. Tam giác của $F_g$, $F_\parallel$ và $F_\perp$ đồng dạng với tam giác của $L$, $h$ và $d$. Ở đây $F_g$ ứng với cạnh dài nhất $L$, $F_\parallel$ ứng với $h$, và $F_\perp$ ứng với $d$. Vậy $F_\parallel / F_g = h/L$ và $F_\perp / F_g = d/L$, tức là
$$ F_\parallel = F_g \frac{h}{L} , \qquad F_\perp = F_g \frac{d}{L} . $$ {#eq:frc-parts}
:::

Quy tắc này đúng với mặt dốc phẳng, với $h$ đo thẳng đứng và $d$ đo dọc theo sàn nằm ngang. Ngọn đồi cong có độ dốc khác nhau ở mỗi điểm, nên hãy dùng $h$ và $d$ của một đoạn thẳng ngắn trên đồi. Các thành phần không phải là lực mới. Chúng chính là trọng lượng, được viết thành hai lực dễ dùng hơn trên mặt dốc. Vì vậy đừng bao giờ vẽ chúng cùng với trọng lượng trong giản đồ lực.

Hai phép kiểm tra cho thấy quy tắc này hợp lí. Trên sàn nằm ngang, $h = 0$ và $d = L$, nên $F_\parallel = 0$ và $F_\perp = F_g$: không có gì kéo vật dọc theo sàn. Hai thành phần vuông góc với nhau, nên theo định lí Pythagoras
$$ F_\parallel^2 + F_\perp^2 = F_g^2 \frac{h^2 + d^2}{L^2} = F_g^2 , $$
vì $h^2 + d^2 = L^2$. Các thành phần dựng lại được toàn bộ trọng lượng, đúng như phải thế.

## Mặt dốc đứng hơn

Điều gì thay đổi khi bạn nâng tấm ván cao hơn? Khi mặt dốc đứng hơn, $h/L$ tăng và $d/L$ giảm. Vì vậy thành phần dọc theo mặt dốc tăng, còn thành phần vuông góc với mặt dốc giảm, @fig:frc-slope-tilts. Bản thân trọng lượng vẫn như cũ. Trên mặt dốc gần như bức tường, hầu hết trọng lượng kéo vật xuống, và hầu như không phần nào ép vật vào mặt dốc.

::: figure fig:frc-slope-tilts {fig=s14-10-slope-tilts width=1 interactive=frc-slope}
Cùng một khối vật trên các mặt dốc cùng chiều dài, với ba chiều cao. Trọng lượng và hai thành phần của nó được vẽ theo cùng một tỉ lệ. (a) Mặt dốc thoải. (b) Mặt dốc hơn. (c) Mặt dốc gần như một bức tường. Hãy nhìn thành phần dọc theo mặt dốc tăng lên, còn thành phần vuông góc với mặt dốc giảm đi.
:::

::: example ex:frc-book-parts (Các thành phần của trọng lượng quyển sách)
Quyển sách khối lượng \qty{2.0}{kg} nằm trên tấm ván dài \qty{1.0}{m}, đầu trên của ván cao \qty{0.60}{m} so với sàn. Tìm hai thành phần của trọng lượng quyển sách.

Dữ kiện: $m = \qty{2.0}{kg}$; $g = \const{g}$; $L = \qty{1.0}{m}$; $h = \qty{0.60}{m}$.

Ước lượng: trọng lượng khoảng \qty{20}{N}. Chiều cao lớn hơn một nửa chiều dài một chút, nên thành phần dọc theo mặt dốc lớn hơn \qty{10}{N} một chút.

Cạnh đáy tìm từ định lí Pythagoras:
$$ d = \sqrt{L^2 - h^2} = \qty{0.80}{m} . $$
Trọng lượng là $F_g = m g = \qty{19.62}{N}$, và @eq:frc-parts cho
$$ F_\parallel = F_g \frac{h}{L} = \qty{11.8}{N} , \qquad F_\perp = F_g \frac{d}{L} = \qty{15.7}{N} . $$
Thành phần dọc theo mặt dốc hướng xuống dốc, còn thành phần vuông góc với mặt dốc hướng vào tấm ván.

Đơn vị: $h/L$ và $d/L$ là độ dài chia cho độ dài, nên không có đơn vị, và mỗi thành phần tính bằng niutơn.

Kiểm tra: với các thành phần chưa làm tròn, $\sqrt{F_\parallel^2 + F_\perp^2} = \qty{19.62}{N}$, đúng bằng trọng lượng. Thành phần dọc theo mặt dốc gần với ước lượng.
:::

Thành phần vuông góc với mặt dốc là lực ép của quyển sách vào tấm ván. Ở @sec:frc-on-a-slope, nó quyết định phản lực pháp tuyến, và do đó quyết định giới hạn của lực ma sát.

::: check chk:frc-slope-parts
1. Tấm ván dốc dài \qty{5.0}{m} và cao \qty{3.0}{m}. Tìm cạnh đáy của nó.
2. Cạnh nào của tam giác mặt dốc ứng với thành phần của trọng lượng dọc theo mặt dốc? Cạnh nào ứng với trọng lượng?
3. Cái hộp trọng lượng \qty{50}{N} nằm trên tấm ván dốc ở câu 1. Tìm hai thành phần của trọng lượng hộp.
4. Tìm hai thành phần của trọng lượng cái hộp trên sàn nằm ngang.
5. Tấm ván được nâng dốc hơn. Thành phần nào của trọng lượng tăng, thành phần nào giảm?
:::
