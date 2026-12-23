---
title: Vì sao kim loại cho cảm giác lạnh
source: content/T1-thermal-physics/05-heat-transfer/02-htr-contact.md
source_hash: "303591f7"
translator: agent
reviewed_by: ""
---

Hãy lấy lại hai chiếc thìa trong ngăn kéo ra. Nhiệt kế áp vào mỗi chiếc đều chỉ \qty{20}{°C}, và Chương 1 đã giải thích vì sao: chúng nằm cạnh nhau cả ngày, nên đã cân bằng nhiệt. Vậy mà thìa kim loại lạnh còn thìa gỗ thì không. Các dây thần kinh trong da báo nhiệt độ của chính lớp da nơi chúng nằm. Thế thì hai chiếc thìa phải đưa da tới hai nhiệt độ khác nhau, dù bản thân chúng có cùng nhiệt độ. Bây giờ ta tìm nhiệt độ ở chỗ da gặp thìa.

## Da chạm vào thìa

Đầu ngón tay bạn ở khoảng \qty{33}{°C} khi chạm vào một vật ở \qty{20}{°C}. Tại mặt tiếp xúc, hai phía lập tức có chung một nhiệt độ, *nhiệt độ tiếp xúc* $T_\mathrm{c}$. Nó nằm giữa hai nhiệt độ kia. Nhiệt rời ngón tay đi vào thìa, và lúc đầu mỗi bên chỉ có một lớp mỏng tham gia. Trong ngón tay, lớp có nhiệt độ thấp hơn $T_1$ dày dần vào trong, còn trong thìa, lớp có nhiệt độ cao hơn $T_2$ dày dần ra xa (@fig:htr-contact).

::: figure fig:htr-contact {fig=t1-05-contact width=1 interactive=htr-contact}
Nhiệt độ ở hai bên mặt tiếp xúc, sau một phần mười giây, một giây và ba giây kể từ khi ngón tay ở \qty{33}{°C} chạm vào một vật dày ở \qty{20}{°C}. (a) Thép không gỉ. (b) Gỗ sồi. Da nằm bên trái mặt tiếp xúc, và nhiệt độ tiếp xúc được đánh dấu. Trong hình động bạn chọn hai vật liệu và nhiệt độ của chúng.
:::

Hai tính chất của vật liệu quyết định nó nhận nhiệt mau đến đâu. Một là độ dẫn nhiệt $k$, đưa nhiệt đi khỏi bề mặt. Hai là nhiệt lượng cần để làm một mét khối ấm lên một kelvin, $\rho c$, với khối lượng riêng $\rho$ và nhiệt dung riêng $c$. Vật chứa được nhiều nhiệt trong một chỗ nhỏ thì ấm lên chậm, nên bề mặt của nó giữ gần nhiệt độ cũ.

Hai tính chất này phối hợp ra sao, ta tìm bằng một ước lượng từ định luật dẫn nhiệt. Giả sử bề mặt của một vật dày đột ngột được giữ ở nhiệt độ cao hơn phần còn lại một lượng $\Delta T$. Sau thời gian $t$, hơi ấm đã vào tới độ sâu $\delta$. Có hai điều đúng, mỗi điều chỉ sai một thừa số gần bằng một.

- Nhiệt đã đi qua một mét vuông được chứa trong lớp ấm. Lớp này có thể tích $\delta$ trên mỗi mét vuông và đã ấm lên khoảng $\Delta T$, nên nhiệt lượng vào khoảng $\rho c\,\delta\,\Delta T$.
- Nhiệt ấy đi vào bằng dẫn nhiệt qua một lớp dày chừng đó. Theo @eq:htr-fourier, mật độ dòng nhiệt vào khoảng $k\,\Delta T/\delta$, nên trong thời gian $t$ nhiệt lượng vào khoảng $k\,\Delta T\,t/\delta$.

Cho hai lượng bằng nhau thì $\Delta T$ triệt tiêu:
$$ \delta \approx \sqrt{\frac{k t}{\rho c}} . $$ {#eq:htr-depth}
Thương $k/(\rho c)$ dưới dấu căn là *hệ số khuếch tán nhiệt*, mà B1 dùng để tính thời gian nấu thức ăn (@sec:cok-diffusion). Hơi ấm lúc đầu vào nhanh rồi ngày càng chậm: muốn vào sâu gấp đôi, nó cần thời gian gấp bốn. Nhiệt lượng mà một mét vuông đã nhận là
$$ \frac{Q}{A} \approx \rho c\,\delta\,\Delta T = \sqrt{k\rho c}\;\Delta T\,\sqrt{t} . $$ {#eq:htr-uptake}
Vật liệu chỉ góp vào nhiệt lượng này qua tích nằm dưới dấu căn. Ta viết $b = \sqrt{k\rho c}$. Trong sách, nó có tên là *hệ số thâm nhập nhiệt*. Vật có $b$ lớn thì nuốt nhiệt ở bề mặt, còn vật có $b$ nhỏ thì hầu như không nhận.

::: derivation der:htr-contact (Nhiệt độ tiếp xúc)
Vật dày 1 ở $T_1$ chạm vào vật dày 2 ở nhiệt độ thấp hơn $T_2$. Ngay từ đầu cả hai bề mặt đều ở $T_\mathrm{c}$, nên bề mặt vật 1 đã nguội đi $T_1 - T_\mathrm{c}$, còn bề mặt vật 2 đã ấm lên $T_\mathrm{c} - T_2$. Theo @eq:htr-uptake, nhiệt lượng rời mỗi mét vuông của vật 1 vào khoảng $b_1 (T_1 - T_\mathrm{c})\sqrt{t}$. Nhiệt lượng đi vào vật 2 vào khoảng $b_2 (T_\mathrm{c} - T_2)\sqrt{t}$. Thừa số ta đã bỏ qua giống nhau ở hai bên, vì cả hai vật cùng theo một định luật. Mặt tiếp xúc giữa chúng không chứa nhiệt, nên hai lượng này bằng nhau, và $\sqrt{t}$ triệt tiêu:
$$ b_1 (T_1 - T_\mathrm{c}) = b_2 (T_\mathrm{c} - T_2) . $$
Giải ra $T_\mathrm{c}$:
$$ T_\mathrm{c} = \frac{b_1 T_1 + b_2 T_2}{b_1 + b_2} , \qquad b = \sqrt{k \rho c} . $$ {#eq:htr-contact}
:::

Thời gian đã biến mất. Vậy $T_\mathrm{c}$ đạt được ngay lập tức rồi giữ nguyên, nhờ thế ta mới nói được về một nhiệt độ tiếp xúc duy nhất. Nó là trung bình của hai nhiệt độ, với trọng số $b$. Vật có $b$ lớn hơn kéo mặt tiếp xúc về phía nhiệt độ của mình. Nếu $b_1 = b_2$, nhiệt độ tiếp xúc nằm đúng giữa.

::: example ex:htr-spoons (Ngón tay chạm thép và chạm gỗ sồi)
Ngón tay ở \qty{33}{°C} chạm vào thép không gỉ ở \qty{20}{°C}, rồi vào gỗ sồi ở \qty{20}{°C}. Tìm nhiệt độ tiếp xúc trong mỗi trường hợp. Các giá trị cho trong bảng; giá trị của da lấy từ một nghiên cứu về việc làm nóng mô [@carluccio2013], còn lại lấy từ Bergman và các đồng tác giả [@bergman2011].

| Vật liệu | $k$ theo \unit{W/(m.K)} | $\rho$ theo \unit{kg/m^3} | $c$ theo \unit{J/(kg.K)} | $b$ theo \unit{J/(m^2.K.s^{0.5})} |
| --- | --- | --- | --- | --- |
| da | 0,37 | 1109 | 3391 | 1180 |
| thép không gỉ | 14,9 | 7900 | 477 | 7490 |
| gỗ sồi | 0,17 | 545 | 2385 | 470 |

*Giải.* Theo @eq:htr-contact, chỗ chạm thép ở
$$ T_\mathrm{c} = \frac{1180 \times \qty{33}{°C} + 7490 \times \qty{20}{°C}}{1180 + 7490} = \qty{21.8}{°C} , $$
còn chỗ chạm gỗ sồi ở
$$ T_\mathrm{c} = \frac{1180 \times \qty{33}{°C} + 470 \times \qty{20}{°C}}{1180 + 470} = \qty{29.3}{°C} . $$

*Kiểm tra.* Thép kéo da xuống \qty{11.2}{K}, gần tới nhiệt độ của chính nó. Gỗ sồi làm da nguội đi chưa tới \qty{4}{K}. Độ dẫn nhiệt của thép gấp 88 lần gỗ sồi, nhưng chỉ căn bậc hai của nó có mặt trong công thức, nên hai hệ số thâm nhập nhiệt chỉ hơn kém nhau 16 lần.
:::

Câu đố trong ngăn kéo đã được giải. Bàn tay so sánh hai nhiệt độ của chính làn da mình, \qty{21.8}{°C} và \qty{29.3}{°C}, và gọi chỗ đầu là lạnh hơn thì hoàn toàn đúng. Điều nó không cho biết được là nhiệt độ của chiếc thìa.

## Từ xốp đến đồng

@fig:htr-contact-curve vẽ nhiệt độ tiếp xúc của ngón tay với một vật liệu bất kì ở \qty{20}{°C}. Xốp và bần để da gần như ở nguyên nhiệt độ của nó, nên chúng cho cảm giác không nóng không lạnh, thậm chí hơi ấm. Gạch và thủy tinh nằm ở giữa. Với kim loại, đường cong nằm ngang dần gần \qty{20}{°C}. Đồng nhận nhiệt nhanh gấp năm lần thép không gỉ, nhưng ngón tay khó phân biệt được hai thứ, vì cả hai đều đưa da về cách nhiệt độ của chúng không quá \qty{2}{K}.

::: figure fig:htr-contact-curve {fig=t1-05-contact-curve width=0.85}
Nhiệt độ tiếp xúc của ngón tay ở \qty{33}{°C} với một vật dày ở \qty{20}{°C}, theo hệ số thâm nhập nhiệt $b$ của vật trên trục lôgarit, tính từ @eq:htr-contact. Mỗi chấm là một vật liệu [@bergman2011].
:::

Công thức ấy cũng dùng được cho vật nóng. Vào ngày mọi thứ trong vườn đều ở \qty{33}{°C}, ghế kim loại và ghế gỗ cho cảm giác như nhau, vì nhiệt không đi theo chiều nào cả. Dưới nắng gắt hơn, kim loại lại nóng hơn gỗ. Trong phòng xông hơi ở \qty{90}{°C}, bạn ngồi được trên ghế gỗ, nhưng đầu đinh trên ghế làm bạn bỏng. Vậy kim loại không lạnh từ trong bản chất. Nó đưa da bạn về gần nhiệt độ của nó, dù nhiệt độ ấy là bao nhiêu.

Công thức có giới hạn. Nó đúng cho vật dày, và chỉ đúng chừng nào hơi ấm chưa tới mặt bên kia. Theo @eq:htr-depth, nhiệt đi xuyên chiếc thìa thép dày \qty{1.5}{mm} trong khoảng
$$ t \approx \frac{\rho c\,\delta^2}{k} = \frac{\qty{7900}{kg/m^3} \times \qty{477}{J/(kg.K)} \times (\qty{0.0015}{m})^2}{\qty{14.9}{W/(m.K)}} = \qty{0.57}{s} . $$
Sau đó chiếc thìa chỉ còn khối lượng nhỏ bé của nó để nhận nhiệt, và nó ấm lên trong tay. Nhiệt đi xuyên lá nhôm trong vài micrô giây, nên lá nhôm vừa lấy khỏi lò nóng hầu như không gây hại, còn cái khay bên dưới thì có. Trong ngón tay, sau vài giây máu cũng đưa nhiệt mới tới. Công thức này mô tả cảm giác đầu tiên.

## Viên đá trên chảo

Giờ đến hai viên đá của @fig:htr-predict. Nhiều người đoán viên đá trên chảo lâu tan hơn, vì chảo cho cảm giác lạnh hơn. Nhưng chảo lạnh chính vì nó lấy nhiệt của bàn tay rất nhanh, và nó cũng trao nhiệt cho đá nhanh như thế. Nhôm có $b = 24000$ theo đơn vị trong bảng, gấp 51 lần gỗ sồi. Bề mặt viên đá giữ ở \qty{0}{°C} trong khi tan, còn chảo và thớt đều bắt đầu ở \qty{20}{°C}. Vậy theo @eq:htr-uptake, trong những giây đầu chiếc chảo dày trao nhiều nhiệt gấp tới 51 lần. Viên đá trên chảo chẳng mấy chốc đứng giữa vũng nước, còn viên trên thớt hầu như chưa thay đổi. Về sau, một màng nước làm chảo chậm lại, nhưng nó vẫn thắng xa. Thực phẩm đông lạnh rã đông nhanh nhất trên khay kim loại cũng vì vậy.

::: check chk:htr-contact
1. Hai khối cùng loại thép, ở \qty{80}{°C} và \qty{20}{°C}, được ép vào nhau. Tìm nhiệt độ tiếp xúc.
2. Bàn chân trần ở \qty{33}{°C} bước từ tấm thảm sang nền gạch men. Cả hai đều ở \qty{20}{°C}. Vì sao gạch men lạnh hơn, và nhiệt kế sẽ chỉ bao nhiêu?
3. Một vật liệu có $k = \qty{1.4}{W/(m.K)}$, $\rho = \qty{2300}{kg/m^3}$ và $c = \qty{880}{J/(kg.K)}$, như bê tông. Tìm hệ số thâm nhập nhiệt của nó, và nhiệt độ tiếp xúc với ngón tay ở \qty{33}{°C} nếu bê tông ở \qty{20}{°C}.
4. Nhiệt đã vào sâu \qty{1}{mm} trong một cán gỗ sau thời gian $t$. Phải bao lâu nó mới vào sâu \qty{3}{mm}?
5. Ở nhiệt độ phòng nào thì thìa kim loại và thìa gỗ cho cảm giác như nhau?
:::
