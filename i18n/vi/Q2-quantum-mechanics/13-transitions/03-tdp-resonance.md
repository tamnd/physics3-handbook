---
title: Hình dạng của một cộng hưởng
source: content/Q2-quantum-mechanics/13-transitions/03-tdp-resonance.md
source_hash: "a3ff3a45"
translator: agent
reviewed_by: ""
---

Tần số của cú đẩy là một cái núm mà bạn vặn được. Hãy vặn nó thật chậm, và nhìn xác suất của trạng thái 2 ở cuối mỗi cú đẩy. Hầu như lúc nào cũng không có gì xảy ra. Rồi một đỉnh nhô lên, và nó lại hạ xuống. Đỉnh ấy rộng bao nhiêu, và cái gì quyết định độ rộng của nó?

## Bản đồ của mọi cú đẩy

Công thức Rabi @eq:tdp-rabi có hai con số mà bạn được chọn: độ lệch tần số $\delta$ và thời gian $t$. Vậy bạn vẽ được xác suất thành một tấm bản đồ, @fig:tdp-map. Hãy đi thẳng lên ở giữa bản đồ. Ở đó $\delta = 0$, và trạng thái qua lại giữa 0 và 1. Ở bên trái và bên phải của đường giữa, nó qua lại nhanh hơn, nhưng với biên độ nhỏ hơn.

::: figure fig:tdp-map {fig=q2-13-map width=1}
Xác suất của trạng thái 2 với một cú đẩy có độ mạnh cố định. Sang phải là độ lệch tần số, lên trên là thời gian. Trắng nghĩa là 0, và đậm nghĩa là 1. Đường đứt nét là thời gian của cú đẩy làm lật trạng thái tại cộng hưởng.
:::

Một thí nghiệm vặn cái núm là đi dọc theo một đường nằm ngang trên bản đồ này. Các phân tử của Rabi đều ở trong vòng dây một thời gian xấp xỉ nhau. Vậy đường cong của ông là một lát cắt ngang qua bản đồ.

## Lâu và nhẹ

Hãy chọn cú đẩy sao cho nó lật trạng thái đúng một lần tại cộng hưởng, $\Omega t = \pi$. Khi ấy đỉnh cao bằng 1. @fig:tdp-peaks (a) vẽ nó cho ba khoảng thời gian. Nửa chiều cao đạt được tại nơi
$$ \Delta f \cdot t = 0.80 , $$ {#eq:tdp-width}
trong đó $\Delta f$ là độ rộng toàn phần ở nửa chiều cao, tính bằng héc. Con số 0,80 có được nhờ giải $P_2 = \frac12$ bằng máy tính. Quy tắc thì đơn giản: *thời gian gấp đôi, độ rộng còn một nửa*.

Đây không phải chuyện tình cờ của riêng spin. Một cú đẩy kéo dài trong thời gian $t$ là một đoạn sóng, và một đoạn sóng ngắn không có tần số rõ ràng. Bạn đã gặp điều này trong @sec:cmt-energy-time. Giả sử cú đẩy kéo dài 1000 chu kì. Khi ấy đỉnh rộng chừng một phần nghìn, dù hạt nhân là loại nào. Còn bạn tìm được *điểm giữa* của đỉnh chính xác đến đâu lại là chuyện khác. Các đồng hồ của @sec:tdp-pulses tìm nó tốt hơn thế nhiều.

::: figure fig:tdp-peaks {fig=q2-13-peaks width=1}
Xác suất của trạng thái 2 theo độ lệch tần số. (a) Ba cú đẩy lật trạng thái đúng một lần. Mỗi cú kéo dài gấp đôi cú trước và có độ mạnh bằng một nửa. (b) Hai cú đẩy kéo dài như nhau. Cú màu đỏ mạnh gấp ba và lật trạng thái ba lần.
:::

Đẩy mạnh hơn có tốt hơn không? Không. Hãy nhìn @fig:tdp-peaks (b). Cú đẩy mạnh có đỉnh không hề cao hơn, vì 1 là xác suất lớn nhất. Nhưng nó còn với tới những trạng thái ở xa điểm giữa. Phân số $\Omega^2/(\Omega^2 + \delta^2)$ vẫn còn là $\frac12$ tại $\delta = \Omega$. Vậy cả hình ít nhất cũng rộng ngang với độ mạnh của cú đẩy. Nếu bạn muốn biết rõ một tần số, hãy đẩy *nhẹ và lâu*. Đó là câu hỏi thứ tư ở đầu chương.

::: example ex:tdp-width (Đỉnh hẹp đến đâu?)
Các proton ở trong từ trường $\qty{1.00}{T}$, nơi cộng hưởng nằm ở $\qty{42.58}{MHz}$. Cú đẩy kéo dài $\qty{1.00}{ms}$ và lật chúng một lần. (a) Đỉnh rộng bao nhiêu? (b) Từ trường quay mạnh bao nhiêu? (c) Cú đẩy kéo dài một giây. Điều gì thay đổi?

*(a)* $\Delta f = 0{,}80/\qty{1.00}{ms} = \qty{0.80}{kHz}$. So với tần số, đó là 2 phần trong 100 000.

*(b)* Cú đẩy quay được nửa vòng trong $\qty{1.00}{ms}$, nên $\Omega/2\pi = \qty{500}{Hz}$. Từ trường là $\qty{500}{Hz}/(\qty{42.58}{MHz/T}) = \qty{11.7}{\micro T}$.

*(c)* Đỉnh rộng $\qty{0.80}{Hz}$, và từ trường quay chỉ được phép là $\qty{11.7}{nT}$. Nhưng bây giờ từ trường mạnh phải như nhau ở mọi nơi, tới 1 phần trong 50 triệu. Nếu không, các proton ở những chỗ khác nhau có cộng hưởng khác nhau, và đỉnh lại rộng ra.
:::

## Hạt nhân của liti

Bây giờ bạn đọc được đường cong ở đầu chương. Một cặp trạng thái spin trong từ trường, và một cú đẩy khớp với khoảng cách của chúng: đó là **cộng hưởng từ**. Nhóm của Rabi giữ tần số của cú đẩy cố định ở $\qty{5.585}{MHz}$ và thay đổi từ trường tĩnh. Chỉ có độ lệch tần số là đáng kể, nên làm thế cũng tốt như làm ngược lại. Trong thí nghiệm của họ, hạt nhân đã lật thì bị mất, và cộng hưởng là một chỗ lõm.

::: figure fig:tdp-measured {fig=q2-13-measured width=1}
Chùm liti clorua gần cộng hưởng của liti 7. Các điểm: đọc từ Hình 4 của bài báo [@rabi1939]. Đường nối chỉ để dẫn mắt. Mũi tên là độ rộng toàn phần ở nửa độ sâu.
:::

*Vị trí.* Điểm thấp nhất trong @fig:tdp-measured nằm ở $\qty{0.3383}{T}$. Vậy hạt nhân này có
$$ \frac{|\gamma|}{2\pi} = \frac{\qty{5.585}{MHz}}{\qty{0.3383}{T}} = \qty{16.5}{MHz/T} . $$
Proton có $\qty{42.6}{MHz/T}$. Mỗi loại hạt nhân có một con số riêng, như mỗi người có một dấu vân tay. Hạt nhân liti 7 có spin $\frac32$ và có bốn mức trong từ trường, chứ không phải hai. Nhưng các khoảng cách đều bằng nhau, nên một tần số khớp với cả ba bước.

*Độ rộng.* Chỗ lõm rộng $\qty{3.1}{mT}$, tức là $\qty{51}{kHz}$. Vòng dây dài $\qty{4}{cm}$ [@rabi1939]. Tốc độ của các phân tử là ước lượng của chúng tôi: trong một chùm bay ra từ lò ở gần $\qty{1050}{K}$, liti clorua có tốc độ trung bình khoảng $\qty{850}{m/s}$. Đi qua vòng dây mất $\qty{47}{\micro s}$, và @eq:tdp-width hứa hẹn $\qty{17}{kHz}$. Chỗ lõm thật rộng gấp ba. Công thức đúng cho một tốc độ, một từ trường và một cú đẩy lật đúng một lần. Trong chùm thật, các phân tử có nhiều tốc độ, từ trường tĩnh không như nhau ở mọi nơi, và cú đẩy có lẽ mạnh hơn mức cần thiết. Mỗi điều này làm chỗ lõm rộng thêm, và không điều nào làm nó hẹp lại.

*Phần còn lại.* Ở xa chỗ lõm, mọi điểm đều nằm gần 100 phần trăm. Một cú đẩy có nhịp sai chẳng làm gì được các hạt nhân, dù nó kéo dài hàng trăm chu kì.

Năm 1939, nhóm ấy đo liti 6, liti 7 và flo 19 theo cách này. Cũng phương pháp ấy cho bạn tần số của hai mức bất kì, miễn là chúng được một trường liên kết với nhau. Mục sau cho thấy nó trở thành một chiếc đồng hồ ra sao.

::: check chk:tdp-resonance
1. Một cú đẩy kéo dài $\qty{20}{\micro s}$ và lật trạng thái một lần. Cộng hưởng rộng bao nhiêu?
2. Bạn làm cú đẩy ở câu 1 mạnh gấp đôi. Xác suất của trạng thái 2 ở giữa hình là bao nhiêu?
3. Một nhóm giữ tần số cố định và thay đổi từ trường. Một nhóm khác giữ từ trường cố định và thay đổi tần số. Vì sao họ thấy cùng một cộng hưởng?
:::
