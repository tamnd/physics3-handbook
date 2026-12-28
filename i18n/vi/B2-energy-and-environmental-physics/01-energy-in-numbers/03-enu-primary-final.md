---
title: Năng lượng sơ cấp, cuối cùng và hữu ích
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/03-enu-primary-final.md
source_hash: "4de784f4"
translator: agent
reviewed_by: ""
---

Có thể đếm năng lượng ở ba chỗ: nơi nó rời khỏi tự nhiên, nơi nó tới tay người dùng và nơi nó làm việc. Các con số ở ba chỗ khác nhau nhiều lần, vì mỗi khâu biến đổi trên đường đi đều làm mất một phần. Mục này gọi tên ba chỗ ấy và lần theo than tới một ấm nước nóng. Sau đó mục này gặp một vấn đề của phép đếm làm thay đổi tỉ trọng của từng nguồn.

## Ba chỗ để đếm

Một cục than chứa năng lượng hoá học. Nhà máy điện đốt nó và phát ra điện. Lưới điện đưa điện tới nhà, và ấm đun biến điện năng thành nội năng của nước nóng. Mỗi bước có một hiệu suất, bằng năng lượng hữu ích ra chia cho năng lượng vào (S15, @eq:pwr-efficiency).

::: definition def:enu-primary (Năng lượng sơ cấp, cuối cùng và hữu ích)
**Năng lượng sơ cấp** của một nguồn là năng lượng của nó khi được lấy ra từ tự nhiên, trước mọi khâu biến đổi. Ví dụ là năng lượng hoá học của than, dầu, khí và củi, và năng lượng được tính cho thuỷ điện, điện gió, điện mặt trời và điện hạt nhân. **Năng lượng cuối cùng** là năng lượng tới tay người dùng: điện ở ổ cắm, xăng ở cây xăng, khí ở bếp. **Năng lượng hữu ích** là phần năng lượng cuối cùng làm được việc: nhiệt trong nước, chuyển động của ô tô, ánh sáng của bóng đèn.
:::

Năng lượng bình quân đầu người ở @sec:enu-one-person là năng lượng sơ cấp. Nó gồm toàn bộ than mà nhà máy điện đốt, dù phần lớn năng lượng ấy thoát đi dưới dạng nhiệt trước khi tới bất kì người dùng nào. Năng lượng cuối cùng không tính các mất mát đó, còn năng lượng hữu ích không tính cả mất mát ở máy móc của chính người dùng. Các hiệu suất nhân với nhau dọc theo chuỗi (S15, @eq:pwr-chain).

::: example ex:enu-chain (Từ than tới nước nóng)
Một nhà máy nhiệt điện than kiểu cũ biến $\eta_1 = 0{,}38$ năng lượng hoá học của than thành điện. Lưới điện làm mất 6 phần trăm số điện đó dưới dạng nhiệt trên dây dẫn và máy biến áp, nên $\eta_2 = 0{,}94$. Ấm đun đưa $\eta_3 = 0{,}87$ điện năng của nó vào nước. Đây là các giá trị mô hình; các nhà máy than tốt nhất đạt khoảng $42\,\%$ (S15, @tbl:pwr-efficiencies). Hãy lần theo 100 đơn vị năng lượng của than tới nước, và tìm lượng than cho $\qty{1}{kW h}$ nước nóng.

*Ước lượng.* Khoảng $0{,}4$ năng lượng của than thành điện, và phần lớn số điện đó tới được nước. Vậy khoảng $0{,}3$ năng lượng của than nằm lại trong nước, và mỗi đơn vị nước nóng cần khoảng ba đơn vị than.

*Lời giải.* Từng bước một, 100 đơn vị than cho $100 \times 0{,}38 = 38{,}0$ đơn vị điện, trong đó $38{,}0 \times 0{,}94 = 35{,}7$ tới ổ cắm và $35{,}7 \times 0{,}87 = 31{,}1$ nằm lại trong nước. Phần mất mát là $62{,}0$ ở nhà máy điện, $2{,}3$ trên lưới và $4{,}6$ ở ấm đun. Theo @eq:pwr-chain,
$$ \eta = \eta_1 \eta_2 \eta_3 = 0.38 \times 0.94 \times 0.87 = 0.311 . $$
Để có $\qty{1}{kW h}$ nước nóng, than phải chứa $\qty{1}{kW h}/0{,}311 = \qty{3.22}{kW h}$.

*Kiểm tra.* Các phần cộng lại đủ: $31{,}1 + 62{,}0 + 2{,}3 + 4{,}6 = 100{,}0$. Với ấm đun của S15 (@ex:pwr-kettle), $\qty{0.10}{kW h} \times 0{,}87 = \qty{0.087}{kW h} = \qty{313}{kJ}$. Với $c = \qty{4.19}{kJ/(kg.K)}$, lượng đó làm $\qty{1.0}{kg}$ nước nóng thêm $\qty{74.7}{K}$ (T1, @eq:cal-specific), từ $\qty{25}{°C}$ tới gần sôi. Tính theo năng lượng sơ cấp, cũng ấm nước ấy tốn $\qty{0.10}{kW h}/0{,}94/0{,}38 = \qty{0.28}{kW h}$ than.
:::

@fig:enu-chain vẽ chuỗi này đúng tỉ lệ. Dải than rộng, và phần lớn của nó rẽ đi ở nhà máy điện. Năng lượng sơ cấp nằm bên trái, năng lượng cuối cùng ở trước ấm đun và năng lượng hữu ích bên phải.

::: figure fig:enu-chain {fig=b2-01-chain width=1}
Chuỗi của @ex:enu-chain, vẽ đúng tỉ lệ, cho 100 đơn vị năng lượng hoá học của than. Nhà máy điện hiệu suất $38\,\%$ làm mất $62{,}0$, lưới điện $2{,}3$ và ấm đun $4{,}6$, còn $31{,}1$ nằm lại trong nước. Các hiệu suất là giá trị mô hình.
:::

Khi một báo cáo cho năng lượng của một nước, hãy đọc xem nó đếm loại nào trong ba loại. Số liệu của chương này đếm năng lượng sơ cấp, loại lớn nhất trong ba loại.

## Đếm điện năng không có nhiên liệu

Một nhà máy nhiệt điện than có nhiên liệu, và năng lượng sơ cấp của nó là than. Một trang trại gió, một con đập hay một trang trại điện mặt trời phát điện mà không có nhiên liệu nào để cân. Thống kê vẫn cần một năng lượng sơ cấp cho chúng, và có hai cách để gán giá trị ấy.

::: definition def:enu-methods (Hai cách đếm điện năng từ các nguồn không có nhiên liệu)
**Phương pháp thay thế** tính điện năng $E_\text{el}$ của một nguồn không có nhiên liệu bằng lượng nhiên liệu mà một nhà máy nhiệt điện hiệu suất $\eta_\text{s}$ phải đốt để làm ra nó,
$$ E_\text{p} = \frac{E_\text{el}}{\eta_\text{s}} . $$ {#eq:enu-substitution}
**Phương pháp hàm lượng năng lượng vật lí** tính chính điện năng, $E_\text{p} = E_\text{el}$, cho thuỷ điện, điện gió và điện mặt trời. Với điện hạt nhân và địa nhiệt, nó tính nhiệt lượng của nguồn.
:::

Báo cáo Thống kê Năng lượng Thế giới (Statistical Review of World Energy) dùng phương pháp thay thế trong nhiều năm, với một hệ số $\eta_\text{s}$ tăng chậm theo từng năm. Cơ quan Năng lượng Quốc tế dùng phương pháp hàm lượng năng lượng vật lí, và từ ấn bản năm 2025 báo cáo này cũng chuyển sang phương pháp đó [@ei2025]. Our World in Data làm theo vào năm 2026 [@owid2026method]. Lần đếm cuối cùng của họ theo phương pháp thay thế, cho năm 2024, có $\eta_\text{s} = 0{,}410$. Lò phản ứng tạo ra nhiệt trước, và tua bin hơi biến khoảng một phần ba nhiệt lượng đó thành điện. Trong số liệu thế giới năm 2024, nhiệt lượng là $\qty{8531}{TW h}$ cho $\qty{2777}{TW h}$ điện, tỉ số $3{,}07$, tức hiệu suất $32{,}6\,\%$.

@fig:enu-methods cho thấy $\qty{1}{TW h}$ điện được tính bằng bao nhiêu năng lượng sơ cấp theo mỗi phương pháp. Với than, cả hai phương pháp đều tính lượng than, $1/0{,}38 = 2{,}63$ TW h. Với gió, phương pháp thay thế tính $1/0{,}410 = 2{,}44$ TW h, còn phương pháp kia tính $\qty{1.00}{TW h}$. Với điện hạt nhân, thứ tự đảo ngược: $2{,}44$ so với $3{,}07$.

::: figure fig:enu-methods {fig=b2-01-methods width=0.85 interactive=enu-methods}
Năng lượng sơ cấp được tính cho $\qty{1}{TW h}$ điện theo phương pháp thay thế, với $\eta_\text{s} = 0{,}410$, và theo phương pháp hàm lượng năng lượng vật lí. Nhà máy điện than là mô hình của @ex:enu-chain. Tỉ số của điện hạt nhân là tỉ số của thế giới năm 2024 [@owid2026energy]. Trong hình động, một thanh trượt chọn $\eta_\text{s}$. Khi $\eta_\text{s}$ nhỏ hơn $1/3{,}07 = 0{,}326$, phương pháp thay thế tính điện hạt nhân lớn hơn cả nhiệt của các lò phản ứng.
:::

Không phương pháp nào sai. Phương pháp thay thế hỏi một nguồn tiết kiệm được bao nhiêu nhiên liệu, nên hợp với một nước mà lựa chọn kia là một nhà máy nhiệt điện than. Phương pháp hàm lượng năng lượng vật lí đếm năng lượng thực sự chảy qua. Nó hợp với một lưới điện chạy bằng gió và nắng, nơi đằng nào cũng không đốt nhiên liệu. Hai phương pháp cho tỉ trọng khác nhau với mỗi nguồn, và chênh lệch lớn với một nước có nhiều thuỷ điện.

::: example ex:enu-shares-vn (Tỉ trọng thuỷ điện ở Việt Nam)
Năm 2024 các đập thuỷ điện của Việt Nam phát $\qty{88.72}{TW h}$ điện. Năng lượng sơ cấp của cả nước là $\qty{1258.6}{TW h}$ theo phương pháp hàm lượng năng lượng vật lí, và $\qty{1476.3}{TW h}$ theo phương pháp thay thế với $\eta_\text{s} = 0{,}410$ [@owid2026energy]. Tìm tỉ trọng của thuỷ điện theo mỗi cách đếm.

*Ước lượng.* Tính theo điện năng, 89 trên gần 1260 là khoảng 7 phần trăm. Tính như nhiên liệu, thuỷ điện lớn gần gấp $2{,}4$ lần, và tỉ trọng của nó cũng vậy, gần 15 phần trăm.

*Lời giải.* Theo phương pháp hàm lượng năng lượng vật lí,
$$ s_\text{phys} = \frac{88.72}{1258.6} = 0.070 = 7.0\,\% . $$
Theo phương pháp thay thế, @eq:enu-substitution tính $\qty{88.72}{TW h}/0{,}410 = \qty{216.4}{TW h}$ năng lượng sơ cấp, và
$$ s_\text{sub} = \frac{216.4}{1476.3} = 0.147 = 14.7\,\% . $$

*Kiểm tra.* Cách đếm thay thế cho thuỷ điện lớn hơn, và tổng cũng lớn hơn, riêng phần thuỷ điện đã thêm $\qty{216.4}{TW h} - \qty{88.72}{TW h} = \qty{127.7}{TW h}$. Tỉ trọng tăng theo thừa số $14{,}7/7{,}0 = 2{,}1$, nhỏ hơn $1/0{,}410 = 2{,}44$, vì tổng cũng tăng.
:::

@fig:enu-shares đặt hai cách đếm cạnh nhau cho mỗi nguồn. Than chiếm gần một nửa theo cả hai phương pháp. Tỉ trọng của thuỷ điện và điện gió theo phương pháp thay thế lớn khoảng gấp đôi theo phương pháp hàm lượng năng lượng vật lí, còn của điện mặt trời gấp $1{,}6$ lần.

::: figure fig:enu-shares {fig=b2-01-shares width=0.9}
Tỉ trọng của mỗi nguồn trong năng lượng sơ cấp của Việt Nam năm 2024 [@owid2026energy]. Một thanh là lần đếm cuối cùng của Our World in Data theo phương pháp thay thế, với tổng cộng $\qty{1476.3}{TW h}$. Thanh kia là lần đếm mới của họ theo phương pháp hàm lượng năng lượng vật lí, với tổng cộng $\qty{1258.6}{TW h}$. Hai lần đếm còn khác nhau ở một số số liệu; chẳng hạn dầu là $\qty{389.0}{TW h}$ trong lần thứ nhất và $\qty{366.4}{TW h}$ trong lần thứ hai.
:::

Như vậy, tỉ trọng thuỷ điện của Việt Nam là 7 phần trăm hay 15 phần trăm đều có thể đúng. Trước khi so sánh hai báo cáo, hãy tìm xem mỗi báo cáo dùng phương pháp nào. Cuốn sách này dùng phương pháp hàm lượng năng lượng vật lí, phương pháp của Báo cáo Thống kê từ năm 2025, trừ khi có nói khác.

::: check chk:enu-primary-final
1. Nói xem mỗi thứ sau là năng lượng sơ cấp, cuối cùng hay hữu ích: than ở mỏ; điện ở ổ cắm; xăng trong bình của ô tô; nhiệt trong nồi nước trên bếp ga.
2. Một nhà máy nhiệt điện khí hiệu suất $55\,\%$ đưa điện qua một lưới điện làm mất 6 phần trăm. Tìm năng lượng cuối cùng cho 100 đơn vị khí.
3. Một trang trại điện mặt trời phát $\qty{10}{TW h}$ trong một năm. Tìm năng lượng sơ cấp của nó theo cả hai phương pháp, với $\eta_\text{s} = 0{,}410$.
4. Giải thích vì sao tỉ trọng của điện hạt nhân theo phương pháp hàm lượng năng lượng vật lí lớn hơn theo phương pháp thay thế, còn tỉ trọng của thuỷ điện thì nhỏ hơn.
:::
