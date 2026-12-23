---
title: Lá trà
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/05-srf-tea-leaves.md
source_hash: "b905c1c0"
translator: agent
reviewed_by: ""
---

Khuấy mạnh một cốc trà lá rồi rút thìa ra. Nước xoay tròn, và những lá trà dưới đáy cuốn theo nó. Khi vòng xoay yếu dần, lá trà không văng ra thành cốc. Chúng trôi vào trong và gom thành một đống nhỏ ở giữa đáy cốc. Một hòn đá trên một cái đĩa quay thì trượt ra ngoài, nên lá trà dường như phá một quy luật. Vì sao chúng đi ngược chiều? Sức căng mặt ngoài không có phần nào trong câu trả lời. Lực cản chậm của độ nhớt ở đáy cốc mới là câu trả lời.

## Áp suất trong một cốc đang xoay

Nhìn mặt trà đã khuấy từ bên cạnh. Nó không phẳng. Nó trũng xuống ở giữa và dâng lên ở thành cốc. Mỗi phần nước chuyển động trên một đường tròn, và phải có gì đó kéo nó về phía tâm. Chỉ áp suất của nước xung quanh làm được việc đó. Vậy ở cùng một độ cao, áp suất phải tăng từ tâm ra thành cốc.

Coi nước quay như một vật rắn với tốc độ góc $\Omega$, để một phần nước ở bán kính $r$ chuyển động với tốc độ $\Omega r$. Khi đó mặt nước có hình một cái bát. Ở thành cốc nó đứng cao hơn ở tâm một khoảng
$$ \Delta z = \frac{\Omega^2 R^2}{2g} , $$ {#eq:srf-dip}
trong đó $R$ là bán kính của cốc. Ở mọi độ sâu, áp suất ở thành cốc cao hơn ở tâm một lượng $\rho g\,\Delta z$, là trọng lượng của phần nước dư phía trên.

Lấy một cốc bán kính $\qty{4.0}{cm}$, được khuấy tới một vòng mỗi giây, nên $\Omega = \qty{6.28}{rad/s}$ và nước ở thành cốc chuyển động với $\qty{0.251}{m/s}$. Khi đó @eq:srf-dip cho độ trũng $\qty{3.22}{mm}$. Áp suất ở thành cốc cao hơn ở tâm $\qty{31.5}{Pa}$, ở mọi độ sâu. Bậc áp suất này ở đáy cốc cũng bằng ở gần mặt, vì chỗ trũng nằm phía trên cả hai.

## Lớp chậm ở đáy

Đáy cốc không quay. Nước chạm vào nó đứng yên, và độ nhớt làm chậm một lớp nước mỏng bên trên. Độ nhớt lan sự chậm lại lên trên, nhưng chỉ xa cỡ mức nó lan được trong thời gian $1/\Omega$. Sau đó dòng chảy mang phần nước bị chậm đi chỗ khác. Độ dày của lớp này vào khoảng
$$ \delta = \sqrt{\frac{\nu}{\Omega}} , $$ {#eq:srf-layer}
trong đó $\nu = \eta/\rho$ là *độ nhớt động học*, bằng $\qty{1.00e-6}{m^2/s}$ với nước ở $\qty{20}{°C}$. Trong cốc đã khuấy, $\delta$ bằng $\qty{0.40}{mm}$, cỡ độ dày của một lá trà.

Bây giờ hãy so nước trong lớp này với nước phía trên nó. Cả hai chịu cùng một bậc áp suất $\qty{31.5}{Pa}$ từ thành cốc vào tâm, vì bậc ấy như nhau ở mọi độ sâu. Nước nhanh phía trên cần toàn bộ lực đẩy ấy để uốn đường đi của nó thành một vòng tròn. Nước chậm gần đáy cần ít hơn nhiều. Vậy lực đẩy thắng, và nước chậm chảy vào trong dọc theo đáy, về phía tâm.

Ở tâm, phần nước này không còn đường nào khác ngoài đi lên. Nó dâng lên ở giữa, chảy ra ngoài gần mặt và chìm xuống lại dọc theo thành cốc (@fig:srf-tea-cup). Vòng chảy này quay trong mặt phẳng chứa trục, còn dòng chính quay quanh trục.

::: definition def:srf-secondary-flow (Dòng thứ cấp)
Một **dòng thứ cấp** là một dòng chảy chậm cắt ngang hướng chính của một dòng chảy. Nó sinh ra ở nơi một bức thành làm chậm chất lưu, khiến một bậc áp suất do dòng nhanh tạo ra không còn được cân bằng. Trong một cốc đã khuấy, nó chạy vào trong dọc theo đáy, lên ở tâm, ra ngoài gần mặt và xuống dọc theo thành cốc.
:::

::: figure fig:srf-tea-cup {fig=b1-08-tea-cup width=0.85 interactive=srf-tea-cup}
Một cốc đã khuấy, bị cắt qua trục. Nước quay quanh trục, và mặt nước trũng xuống ở tâm một khoảng $\Delta z$. Lớp chậm dày $\delta$ ở đáy chảy vào trong, dâng lên ở tâm, chảy ra ngoài gần mặt và chìm xuống dọc theo thành cốc. Lá trà gom lại ở giữa đáy. Độ trũng và lớp chậm không vẽ theo tỉ lệ. Hình động vẽ độ trũng theo tỉ lệ và bỏ qua lớp chậm. Nó cho vòng quay yếu đi $e$ lần sau mỗi khoảng thời gian $\tau$ của @ex:srf-spin-down, một phỏng đoán đơn giản.
:::

Lá trà nặng hơn nước một chút và nằm dưới đáy. Dòng chảy vào trong dọc theo đáy quét chúng về tâm. Ở đó nước quay lên trên, nhưng nó dâng quá chậm để nhấc được chúng. Vì thế chúng nằm lại thành một đống ở giữa, như Einstein đã giải thích năm 1926 [@einstein1926]. Một hòn đá trên đĩa quay không được gì đẩy ngoài cái đĩa, và nó trượt ra ngoài. Một lá trà trong cốc được nước đẩy, và nước gần đáy chuyển động vào trong.

## Mất bao lâu

Một cốc trà đã khuấy ngừng xoay trong chưa tới một phút. Riêng độ nhớt thì sẽ cần lâu hơn nhiều. Lớp chậm ở đáy lớn dần lên qua nước bằng cách lan ra, như nhiệt lan qua một cái nồi. Với độ sâu $H$, nó cần thời gian khoảng $H^2/\nu$. Với $\qty{6.0}{cm}$ trà, thời gian ấy là $\qty{3600}{s}$, một giờ.

Dòng thứ cấp làm việc này nhanh hơn. Nó đưa nước của cả cốc, từng chút một, qua lớp chậm ở đáy. Mỗi lần nước đi qua, nó mất đi vòng xoay của mình. Vòng chảy ấy là lí do cốc trà ngừng xoay chỉ sau vài chục giây.

::: example ex:srf-spin-down (Trà xoay được bao lâu?)
Một cốc chứa trà sâu $\qty{6.0}{cm}$, được khuấy tới một vòng mỗi giây. Hãy ước lượng thời gian để nó mất phần lớn vòng xoay.

*Ước lượng.* Lớp ở đáy dày $\delta$ và quét vào trong với tốc độ gần bằng tốc độ xoay. Vậy trong thời gian cỡ $1/\Omega$ nó cho một lát trà dày khoảng $\delta$ đi qua mình, và lát ấy mất vòng xoay. Để quay vòng hết độ sâu $H$ cần khoảng $H/\delta$ lát như thế. Vậy thời gian ngừng xoay là
$$ \tau = \frac{H}{\Omega\delta} = \frac{H}{\sqrt{\nu\Omega}} . $$
Đây là một thang đo, không phải một đáp án chính xác.

*Lời giải.* Với $H = \qty{0.060}{m}$, $\nu = \qty{1.00e-6}{m^2/s}$ và $\Omega = \qty{6.28}{rad/s}$, lớp chậm dày $\delta = \sqrt{\qty{1.00e-6}{m^2/s}/\qty{6.28}{rad/s}} = \qty{3.99e-4}{m}$, và
$$ \tau = \frac{\qty{0.060}{m}}{\qty{6.28}{rad/s} \times \qty{3.99e-4}{m}} = \qty{23.9}{s} . $$

*Kiểm tra.* Khoảng nửa phút, gần với điều một cốc trà thật làm. Riêng độ nhớt sẽ cần $H^2/\nu = \qty{3600}{s}$, lâu hơn 150 lần.
:::

Khi vòng xoay chậm lại, $\Omega$ giảm và lớp ở đáy dày lên. Vì thế những vòng chậm cuối cùng tắt dần êm hơn những vòng nhanh đầu tiên. Lá trà còn trôi vào chừng nào nước còn quay.

## Sông

Một con sông chảy qua một khúc quanh cư xử giống như cốc trà. Nước phải chuyển động trên một đường cong, nên mặt nước nghiêng lên về phía bờ ngoài. Lấy một con sông rộng $w$ chảy với tốc độ $v$ qua một khúc quanh bán kính $R$. Bờ ngoài của nó cao hơn khoảng $v^2 w/(gR)$. Một con sông rộng $\qty{10}{m}$ chảy với $\qty{1}{m/s}$ qua một khúc quanh bán kính $\qty{20}{m}$ nghiêng $\qty{5.1}{cm}$.

Gần lòng sông nước bị chậm lại, như ở đáy cốc. Độ nghiêng đẩy phần nước chậm này ngang qua lòng sông về phía bờ trong (@fig:srf-river-bend). Nó mang cát và sỏi theo và thả chúng ở đó, thành một doi cát gọi là bãi bồi. Ở mặt sông, nước nhanh chuyển về phía bờ ngoài và lặn xuống dọc theo bờ ấy. Ở đó nó khoét vào bờ và làm bờ lở dần.

::: figure fig:srf-river-bend {fig=b1-08-river-bend width=1}
Bên trái: một khúc quanh của sông nhìn từ trên xuống. Dòng chính chạy quanh khúc quanh, qua bờ ngoài bị lở và bãi bồi cát ở bờ trong. Bên phải: một mặt cắt ngang sông. Mặt nước nghiêng lên về phía bờ ngoài. Gần lòng sông nước chậm chảy về phía bờ trong, và gần mặt nước chảy về phía bờ ngoài.
:::

Vậy mỗi khúc quanh khoét bờ ngoài và bồi đắp bờ trong của nó, và nó cong thêm năm này qua năm khác. Một con sông cong nhẹ dần biến thành một chuỗi vòng uốn khúc. Einstein viết bài báo về lá trà để giải thích điều này [@einstein1926]. Ông cũng giải thích định luật Baer: các con sông ở nửa phía bắc Trái Đất bào mòn bờ phải của chúng nhiều hơn. Ở đó sự quay của Trái Đất tạo ra một dòng thứ cấp yếu, và qua nhiều thế kỉ nó định hình hai bờ.

::: check chk:srf-tea-leaves
1. Cốc của @ex:srf-spin-down được khuấy tới hai vòng mỗi giây. Mặt nước trũng xuống ở tâm bao nhiêu?
2. Vì sao nước chậm ở đáy chảy vào trong, trong khi nước phía trên vẫn tiếp tục quay?
3. Lớp chậm ở đáy một cốc mật ong quay một vòng mỗi giây dày bao nhiêu, với $\nu = \qty{7e-3}{m^2/s}$? Đáp số cho bạn biết điều gì?
:::
