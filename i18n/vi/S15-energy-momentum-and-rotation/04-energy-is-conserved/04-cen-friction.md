---
title: Lực ma sát và nhiệt năng
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/04-cen-friction.md
source_hash: "e2aca9db"
translator: agent
reviewed_by: ""
---

Xoa mạnh hai lòng bàn tay vào nhau trong mười giây, và chúng ấm lên. Ở @ex:wrk-slide, cái hộp \qty{5.0}{kg} trượt \qty{2.4}{m} trên sàn nằm ngang rồi dừng lại. Lực ma sát thực hiện công \qty{-35.3}{J} lên hộp. Vậy hộp mất \qty{35.3}{J} động năng, và không kho cơ năng nào nhận được lượng đó. Năng lượng đã đi đâu? Mục này theo dõi năng lượng ấy vào độ ấm của hộp và sàn. Rồi mục phát biểu một trong những định luật rộng nhất của vật lí, định luật bảo toàn năng lượng.

## Kho mới: nhiệt năng

Phanh nóng, lưỡi cưa ấm, sợi dây làm bỏng tay khi trượt qua, tất cả đều kể cùng một câu chuyện. Ở chỗ hai bề mặt trượt lên nhau, cả hai bề mặt đều ấm lên. Vật chất gồm các nguyên tử và phân tử luôn chuyển động, mỗi hạt theo cách hỗn loạn riêng. Trong vật ấm hơn, trung bình chúng chuyển động nhanh hơn. Năng lượng của chuyển động hỗn loạn này của các hạt trong vật là **nhiệt năng** của vật, $E_\text{th}$. Vật đứng yên vẫn có thể có nhiệt năng, và cùng vật đó có nhiều nhiệt năng hơn khi ấm hơn. Tập T1 đo kho này chi tiết, nhưng ở đây ta chỉ cần các độ biến thiên của nó.

Lực ma sát trượt biến động năng thành nhiệt năng. Các chỗ mấp mô của hai bề mặt vướng vào nhau, uốn cong rồi gãy ra, và làm các nguyên tử rung động. Vậy chuyển động có trật tự của cả cái hộp trở thành chuyển động hỗn loạn của các hạt trong hộp và trong sàn.

## Chọn hệ

Có thể kể lần trượt của cái hộp theo hai cách, như @fig:cen-two-systems cho thấy. Hai cách kể chỉ khác nhau ở chỗ hệ gồm những gì.

*Chỉ có hộp.* Sàn nằm ngoài hệ, nên lực ma sát của sàn là lực từ bên ngoài. Công của lực này lên hộp là $W_f = -F_{f,k}\,d$ (@eq:wrk-friction), ở đây bằng \qty{-35.316}{J}. Theo định lí động năng (@eq:kpe-work-energy), động năng của hộp giảm \qty{35.316}{J}, về không. Cách kể này coi hộp là một vật, như Chương 3 đã làm. Cách kể này đúng, nhưng không cho biết năng lượng đã đi đâu.

*Hộp và sàn.* Giờ lực ma sát tác dụng giữa hai phần của hệ. Các lực từ bên ngoài là lực hút của Trái Đất và lực đỡ bên dưới sàn. Không lực nào thực hiện công, vì không có gì đi lên hay đi xuống, nên năng lượng ở lại trong hệ. Động năng của hộp giảm, và nhiệt năng của hộp và sàn tăng đúng bằng lượng đó:
$$ \Delta E_\text{th} = F_{f,k}\,d , $$ {#eq:cen-thermal}
với $d$ là quãng đường mà hai bề mặt trượt lên nhau. Với cái hộp, $\Delta E_\text{th} = \qty{14.715}{N} \times \qty{2.4}{m} = \qty{35.316}{J}$.

Nhiệt năng đi vào cả hai bề mặt, không chỉ vào hộp. @eq:cen-thermal cho tổng, nhưng không cho biết hai bề mặt chia nhau tổng đó thế nào. Tích $F_{f,k}\,d$ có cùng độ lớn với công của lực ma sát lên hộp, nhưng mang nghĩa khác. $W_f$ là công lên một vật, còn $F_{f,k}\,d$ là năng lượng xuất hiện trong hai vật.

::: figure fig:cen-two-systems {fig=s15-04-two-systems width=1}
Cái hộp ở @ex:wrk-slide trượt \qty{2.4}{m} tới khi dừng, kể theo hai cách chọn hệ (đường viền nét đứt). (a) Chỉ có hộp, coi là một vật: lực ma sát là lực từ bên ngoài, và công âm của nó lấy đi động năng. (b) Hộp và sàn: lực ma sát tác dụng bên trong hệ, và động năng trở thành nhiệt năng. Hãy so sánh cột công ở (a) với cột $E_\text{th}$ ở (b).
:::

## Cơ năng và nhiệt năng

Giờ cho vật trượt xuống mặt dốc, hoặc nén lò xo trong khi trượt. Lấy hệ gồm vật, Trái Đất, lò xo nếu có và bề mặt. Giả sử không lực nào từ bên ngoài thực hiện công lên hệ này. Khi đó năng lượng của hệ chia giữa cơ năng và nhiệt năng. Giữa thời điểm 1 và thời điểm 2 sau đó,
$$ K_1 + U_1 = K_2 + U_2 + \Delta E_\text{th} , $$ {#eq:cen-friction-energy}
với $U$ là $U_g + U_s$, còn $\Delta E_\text{th} = F_{f,k}\,d$ với $d$ là quãng đường trượt giữa hai thời điểm. Cơ năng giảm đúng bằng nhiệt năng nhận được. Khi không có lực ma sát trượt, $\Delta E_\text{th} = 0$, và @eq:cen-friction-energy trở thành @eq:cen-conservation, định luật bảo toàn cơ năng (@law:cen-mechanical).

Lực ma sát trượt không bao giờ làm $\Delta E_\text{th}$ âm. Vật trượt làm ấm các bề mặt, và bề mặt ấm không bao giờ tự nguội đi để đẩy vật đi tiếp. Vậy lực ma sát có thể lấy đi cơ năng, nhưng không bao giờ trả lại.

::: example ex:cen-sledge (Xe trượt tuyết trên mặt tuyết phẳng)
Xe trượt tuyết và em bé ở @ex:wrk-sledge, tổng cộng \qty{25}{kg}, tới mặt tuyết phẳng ở chân đồi với tốc độ \qty{6.0}{m/s}, @fig:cen-ex-sledge. Giờ không ai kéo dây, và hệ số ma sát trượt là $\mu_k = 0{,}10$. Tìm quãng đường xe trượt trước khi dừng, bỏ qua lực cản của không khí.

Dữ kiện: $m = \qty{25}{kg}$; $v_1 = \qty{6.0}{m/s}$; $\mu_k = 0{,}10$; $g = \const{g}$.

Ước lượng: trọng lượng khoảng \qty{250}{N}, nên lực ma sát khoảng \qty{25}{N}. Động năng khoảng $\frac{1}{2} \times 25 \times 36 \approx \qty{450}{J}$, nên xe trượt khoảng $450/25 = \qty{18}{m}$.

*Hệ.* Xe trượt tuyết, em bé và mặt tuyết. Trên mặt tuyết phẳng, $U_g$ giữ nguyên, và không có lò xo. Vậy @eq:cen-friction-energy thành $K_1 = K_2 + \Delta E_\text{th}$, với $K_2 = 0$ khi dừng.

*Năng lượng.* Ở chân đồi, động năng là
$$ K_1 = \frac{1}{2} m v_1^2 = \frac{1}{2} \times \qty{25}{kg} \times (\qty{6.0}{m/s})^2 = \qty{450}{J} . $$

*Lực ma sát.* Trên mặt tuyết phẳng, $F_N = m g = \qty{245.25}{N}$, nên theo @eq:frc-kinetic
$$ F_{f,k} = \mu_k F_N = 0.10 \times \qty{245.25}{N} = \qty{24.525}{N} . $$

*Quãng đường.* Toàn bộ $K_1$ trở thành nhiệt năng, nên $F_{f,k}\,d = K_1$ và
$$ d = \frac{K_1}{F_{f,k}} = \frac{\qty{450}{J}}{\qty{24.525}{N}} = \qty{18.349}{m} \approx \qty{18}{m} . $$

Đơn vị: jun là niutơn nhân mét, nên jun chia cho niutơn cho mét.

Kiểm tra: viết bằng kí hiệu, $d = \frac{1}{2} m v_1^2 / (\mu_k m g) = v_1^2 / (2 \mu_k g)$. Khối lượng bị triệt tiêu, nên xe nhẹ và xe nặng trượt xa như nhau. Ma sát nhỏ hơn thì xe trượt xa hơn, và nếu không có ma sát, xe sẽ không bao giờ dừng trên mặt tuyết phẳng. Với tốc độ gấp đôi, xe trượt xa gấp bốn, \qty{73}{m}.
:::

::: figure fig:cen-ex-sledge {fig=s15-04-ex-sledge width=1}
Xe trượt tuyết ở @ex:cen-sledge. (a) Xe tới mặt tuyết phẳng với tốc độ \qty{6.0}{m/s} và trượt \qty{18.3}{m} tới khi dừng. Mũi tên đặc là lực ma sát trượt của mặt tuyết lên xe. (b) Các cột năng lượng ở chân đồi, ở nửa đường và khi dừng. Khi cột $K$ ngắn lại, cột $E_\text{th}$ dài ra, và tổng của chúng giữ nguyên \qty{450}{J}.
:::

## Phanh và trượt bánh

Ô tô đang phanh mất toàn bộ động năng, vậy nhiệt năng xuất hiện ở đâu? Câu trả lời phụ thuộc vào chỗ nào đang trượt. Khi bánh xe lăn, lốp không trượt trên mặt đường, và mặt đường tác dụng lực ma sát nghỉ (@sec:frc-roads). Lực ma sát nghỉ tác dụng ở chỗ không có gì trượt, nên không làm nóng thứ gì. Sự trượt xảy ra bên trong phanh, nơi má phanh ép lên đĩa phanh quay cùng bánh xe. Vì vậy đĩa phanh và má phanh nóng lên. Trên xe đua, chúng thậm chí có thể nóng đỏ rực. Khi bánh xe bị bó cứng, lốp lại trượt trên mặt đường. Khi đó nhiệt năng đi vào lốp và mặt đường, và cao su nóng để lại vệt đen.

Trong cả hai trường hợp, hệ gồm ô tô và mặt đường mất toàn bộ động năng và nhận được đúng lượng nhiệt năng đó. Điều này đúng khi bỏ qua lực cản của không khí.

::: example ex:cen-car (Nhiệt năng của ô tô đang phanh)
Ô tô \qty{1200}{kg} ở @ex:kpe-car phanh từ \qty{50}{km/h} tới khi dừng trên mặt đường nằm ngang. Tìm nhiệt năng mà lần phanh tạo ra. Trong lần dừng thứ hai từ cùng tốc độ, người lái phanh gấp tới mức bánh xe bị bó cứng trên mặt bê tông khô. Tìm chiều dài vệt trượt, với $\mu_k = 0{,}70$ cho cao su trên bê tông khô [@ling2016, Table 6.1]. Bỏ qua lực cản của không khí trong cả hai lần dừng, @fig:cen-ex-car.

Dữ kiện: $m = \qty{1200}{kg}$; $v_1 = \qty{50}{km/h}$; $\mu_k = 0{,}70$; $g = \const{g}$.

Ước lượng: như ở @ex:kpe-car, $K \approx \frac{1}{2} \times \qty{1000}{kg} \times (\qty{14}{m/s})^2 \approx \qty{100}{kJ}$. Lực ma sát lên các lốp bị bó cứng khoảng $0{,}7 \times \qty{12}{kN} \approx \qty{8}{kN}$. Vậy vệt trượt dài khoảng $\qty{100}{kJ} / \qty{8}{kN} \approx \qty{12}{m}$.

*Nhiệt năng.* Tốc độ là $v_1 = \qty{50000}{m} / \qty{3600}{s} = \qty{13.889}{m/s}$, nên
$$ K_1 = \frac{1}{2} m v_1^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.889}{m/s})^2 = \qty{115.74}{kJ} . $$
Ô tô dừng lại ở cùng độ cao, nên theo @eq:cen-friction-energy, toàn bộ động năng này trở thành nhiệt năng: $\Delta E_\text{th} = \qty{115.74}{kJ} \approx \qty{116}{kJ}$.

*Vệt trượt.* Khi bánh xe bị bó cứng, lốp trượt trên mặt đường. Trên mặt đường nằm ngang, $F_N = m g$, nên
$$ F_{f,k} = \mu_k m g = 0.70 \times \qty{1200}{kg} \times \const{g} = \qty{8240.4}{N} . $$
Vệt trượt kết thúc khi toàn bộ $K_1$ đã thành nhiệt năng, tức khi $F_{f,k}\,d = K_1$:
$$ d = \frac{K_1}{F_{f,k}} = \frac{\qty{115740}{J}}{\qty{8240.4}{N}} = \qty{14.05}{m} \approx \qty{14}{m} . $$

Đơn vị: jun trên niutơn là mét.

Kiểm tra: viết bằng kí hiệu, $d = v_1^2 / (2 \mu_k g)$. Đó là quãng đường phanh $v^2/(2a)$ của Tập S14 với $a = \mu_k g$ (@eq:frc-braking), và khối lượng bị triệt tiêu. Ô tô nặng hơn với cùng loại lốp trượt xa như vậy, nhưng tạo ra nhiều nhiệt năng hơn, tỉ lệ với khối lượng.
:::

::: figure fig:cen-ex-car {fig=s15-04-ex-car width=1}
Ô tô ở @ex:cen-car. (a) Khi bánh xe bị bó cứng, ô tô trượt \qty{14.05}{m} tới khi dừng, và lốp để lại vệt trên mặt đường. Mũi tên đặc là lực ma sát trượt của mặt đường lên lốp. (b) Các cột năng lượng: toàn bộ động năng lúc đầu trở thành nhiệt năng của lốp và mặt đường.
:::

## Bánh xe cánh khuấy của Joule

Vào những năm 1840, James Prescott Joule muốn biết liệu một lượng công cho trước có luôn làm nóng lên như nhau hay không. Ông kiểm tra điều đó với nước, trong thí nghiệm dưới đây.

::: experiment xp:cen-joule (Bánh xe cánh khuấy của Joule)
Joule cho khoảng \qty{6}{kg} nước vào bình đồng, bên trong có bánh xe cánh khuấy bằng đồng thau, @fig:cen-joule. Các cánh cố định trên thành bình ngăn nước quay theo bánh xe, nên các cánh khuấy đảo trộn nước. Hai quả nặng bằng chì, mỗi quả khoảng \qty{13.2}{kg}, treo vào dây. Mỗi sợi dây vắt qua ròng rọc và quấn quanh tang trống trên trục của bánh xe. Khi rơi khoảng \qty{1.60}{m}, các quả nặng làm bánh xe quay. Sau đó Joule kéo chúng lên và cho rơi lại, hai mươi lần trong một lượt thí nghiệm. Nhiệt kế nhạy đọc độ tăng nhiệt độ của nước, khoảng \qty{0.31}{K} trong mỗi lượt. Ông cũng hiệu chỉnh những hao hụt nhỏ, như ma sát của ròng rọc và nhiệt từ phòng truyền vào [@joule1850].
:::

Công của các quả nặng rơi dễ tìm. Trong một lần rơi, hai quả nặng cho $2 \times \qty{13.2}{kg} \times \const{g} \times \qty{1.60}{m} = \qty{414}{J}$, nên hai mươi lần rơi cho khoảng \qty{8.3}{kJ}. Joule thấy rằng cùng một công luôn cho cùng một độ tăng nhiệt độ. Theo kết quả cuối cùng của ông, công \qty{4157}{J} làm mỗi kilôgam nước nóng thêm một kelvin. Giá trị hiện đại là \qty{4186}{J}, chỉ lớn hơn \qty{0.7}{\%}. Tập T1 theo dõi một lượt thí nghiệm của ông bằng chính số liệu của ông.

Lấy hệ gồm các quả nặng, Trái Đất, bánh xe, bình và nước. Không lực nào từ bên ngoài thực hiện công lên hệ, và rất ít nhiệt truyền vào. Các quả nặng rơi chậm, nên động năng của chúng nhỏ. Vậy thế năng trọng trường của các quả nặng và Trái Đất trở thành nhiệt năng của nước, bánh xe và bình. Các cánh khuấy tạo ra những xoáy nước, và các xoáy tắt dần thành nhiệt năng, giống như trong ma sát.

::: figure fig:cen-joule {fig=s15-04-joule width=1}
Bộ dụng cụ của Joule, vẽ đơn giản hóa theo mô tả trong bài báo của ông [@joule1850]. Mỗi quả nặng rơi kéo một sợi dây vắt qua ròng rọc và quấn quanh tang trống trên trục. Trục làm quay bánh xe cánh khuấy trong bình nước, vẽ cắt dọc để thấy các cánh quay và các cánh cố định. Hình không theo tỉ lệ.
:::

## Bảo toàn năng lượng

Công trình của Joule và rất nhiều phép đo sau này dẫn tới một định luật. Khi năng lượng rời một kho, đúng lượng đó luôn xuất hiện ở các kho khác.

::: law law:cen-energy (Định luật bảo toàn năng lượng) {evidence=xp:cen-joule lean="none: an empirical law; the evidence is Joule's paddle wheel and every energy budget that has been measured with care"}
Định luật **bảo toàn năng lượng**: tổng năng lượng của hệ cô lập luôn giữ nguyên.
:::

Hệ là cô lập khi không lực nào từ bên ngoài thực hiện công lên hệ. Đồng thời, không có gì bên ngoài làm nóng hay làm lạnh hệ. Bên trong hệ, năng lượng có thể chuyển từ kho này sang kho khác và từ phần này sang phần khác. Lực ma sát chuyển năng lượng từ $K$ sang $E_\text{th}$, còn quả nặng rơi chuyển năng lượng từ $U_g$ sang $K$. Tổng không bao giờ thay đổi, và chưa ai tìm thấy ngoại lệ nào của định luật này [@feynman1963, Chapter 4].

Hãy so sánh định luật này với @law:cen-mechanical. Cơ năng chỉ được bảo toàn khi trọng lực và lò xo bên trong hệ thực hiện toàn bộ công. Còn năng lượng thì được bảo toàn trong mọi hệ cô lập. Vậy khi cơ năng của hệ giảm, hãy tìm phần nhiệt năng đã tăng lên. @sec:cen-energy-forms gọi tên các kho khác, và hai cách năng lượng truyền giữa các hệ.

::: check chk:cen-friction
1. Quyển sách trượt \qty{0.80}{m} trên mặt bàn rồi dừng. Lực ma sát trượt lên quyển sách là \qty{3.0}{N}. Bao nhiêu nhiệt năng xuất hiện, và nhiệt năng đó đi đâu?
2. Ở @ex:cen-sledge, xe trượt tuyết sẽ trượt bao xa trên mặt tuyết có $\mu_k = 0{,}05$?
3. Khi bánh xe lăn, nhiệt năng của ô tô đang phanh chủ yếu đi vào phanh. Khi bánh bị bó cứng, nhiệt năng đi vào lốp và mặt đường. Vì sao?
4. Khi hệ chỉ gồm cái hộp, lực ma sát thực hiện công âm lên hộp. Khi hệ gồm hộp và sàn, không lực nào từ bên ngoài thực hiện công. Giải thích vì sao cả hai cách kể đều đúng.
5. Trong khi hộp trượt, cơ năng của hộp và sàn có được bảo toàn không? Năng lượng của chúng có được bảo toàn không?
:::
