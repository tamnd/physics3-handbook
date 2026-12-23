---
title: Chọn hệ
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/04-trd-systems.md
source_hash: "d417e63c"
translator: agent
reviewed_by: ""
---

Lực đẩy xuất phát từ đâu có thể quan trọng không kém độ lớn của nó. Hãy đứng trong một xe đẩy có bánh rồi đẩy mạnh vào thành trước của xe: xe không lăn đi. Giờ hãy bước ra, đứng trên sàn và đẩy xe với cùng lực đó: xe lăn đi. Lực đẩy của tay bạn ở hai lần là như nhau. Cái khác là lực đẩy đến từ đâu: từ trong xe, hay từ ngoài xe.

## Hệ và môi trường xung quanh

Cho tới giờ, ta chọn một vật và vẽ các lực tác dụng lên vật đó. Ta cũng có thể chọn một nhóm vật và coi cả nhóm như một vật. Vật hay các vật được chọn để nghiên cứu là **hệ**, còn mọi thứ khác là môi trường xung quanh hệ. Trên hình vẽ, đường nét đứt bao quanh hệ đánh dấu biên của hệ, như ở @fig:trd-internal.

Mỗi lực tác dụng lên một phần của hệ thuộc một trong hai loại.

- **Nội lực** là lực của phần này của hệ lên phần khác của cùng hệ đó.
- **Ngoại lực** là lực của một vật trong môi trường xung quanh lên một phần của hệ. Trọng lượng của mỗi phần là ngoại lực, vì Trái Đất nằm ngoài hệ.

::: figure fig:trd-internal {fig=s14-08-internal width=1}
Một lực đẩy, hai hệ (H là hai tay, W là thành xe, C là xe đẩy). (a) Hệ gồm cô bé và xe đẩy. Lực đẩy của hai tay cô lên thành xe, $\mathbf{F}_\text{HW}$, và lực đẩy của thành xe lên hai tay cô, $\mathbf{F}_\text{WH}$, đều nằm trong biên. Vậy chúng là nội lực. (b) Hệ là xe đẩy. Cô bé đứng ngoài xe, nên lực đẩy của hai tay cô lên xe, $\mathbf{F}_\text{HC}$, là ngoại lực, và xe tăng tốc.
:::

Nội lực luôn đi thành cặp: theo định luật 3, mỗi nội lực có lực cùng cặp cùng độ lớn và ngược chiều. Lực cùng cặp tác dụng lên phần khác của cùng hệ, nên cũng là nội lực. Vì vậy các nội lực của hệ có tổng bằng không, và trong tổng chỉ còn lại ngoại lực.

Ở @fig:trd-internal (a), hai tay cô bé đẩy thành xe về phía trước, và thành xe đẩy hai tay cô về phía sau. Bàn chân cô đẩy sàn xe về phía sau, và sàn xe đẩy bàn chân cô về phía trước. Cả hai cặp đều là nội lực của hệ gồm cô bé và xe đẩy. Không có ngoại lực nào đẩy hệ này dọc theo sàn nhà, nên cả hệ không tăng tốc. Ở (b), lực đẩy của hai tay cô là ngoại lực tác dụng lên xe. Bỏ qua ma sát ở bánh xe: khi đó lực đẩy là lực duy nhất lên xe dọc theo sàn, nên xe tăng tốc.

Ở @sec:trd-third-law, hai lực trong một cặp không triệt tiêu nhau, vì chúng tác dụng lên hai vật khác nhau. Ở đây chúng triệt tiêu nhau, vì cả hai vật nằm trong một hệ, và cả hai ý đều đúng: lực nào triệt tiêu tùy vào hệ bạn chọn.

## Định luật 2 cho hệ

Vì sao lại coi cả nhóm như một vật? Vì các nội lực biến mất khỏi tổng, nên bạn không cần biết chúng. Định luật 2 đúng cho hệ cũng như cho một vật, nếu mọi phần của hệ chuyển động cùng nhau với cùng gia tốc $a$. Dọc theo một trục, hợp lực giờ chỉ là tổng các ngoại lực, và khối lượng là tổng khối lượng của hệ:

$$ F_\text{net} = (m_1 + m_2 + \dots)\,a. $$ {#eq:trd-system}

Giản đồ lực của hệ vẽ cả hệ thành một dấu chấm, hay một hình hộp nhỏ, chỉ cùng các ngoại lực tác dụng lên hệ. Trong chương này, các phần của mỗi hệ đều chuyển động cùng nhau.

Chọn hệ nào là tùy bạn. Hệ tốt chứa các vật mà bạn đã biết chuyển động, và giữ bên trong những lực bạn không cần. Muốn tìm lực giữa hai vật, hãy dời biên vào giữa chúng. Khi đó lực ấy trở thành ngoại lực của một trong hai hệ, và định luật 2 cho ta lực đó.

## Hai khối được đẩy cùng nhau

::: example ex:trd-blocks (Hai khối được đẩy cùng nhau)
Hai khối đặt sát nhau trên sàn nhẵn. Khối A có khối lượng $m_\text{A} = \qty{2.0}{kg}$ ở bên trái, khối B có khối lượng $m_\text{B} = \qty{3.0}{kg}$ ở bên phải A. Bàn tay đẩy A sang phải với \qty{10}{N}. Bỏ qua ma sát và không khí. Tìm gia tốc của hai khối và lực đẩy của A lên B.

*Hệ gồm A và B*, @fig:trd-two-blocks (a). Biên bao quanh cả hai khối. Dọc theo sàn, ngoại lực duy nhất là lực đẩy của tay, \qty{10}{N} sang phải. Lực đẩy của A lên B và lực đẩy của B lên A là nội lực, nên triệt tiêu nhau. Theo phương thẳng đứng, các trọng lượng và lực đẩy của sàn cân bằng nhau. Lấy trục dọc theo sàn, chiều dương sang phải. Hai khối chuyển động cùng nhau, nên theo @eq:trd-system
$$ a = \frac{F_\text{net}}{m_\text{A} + m_\text{B}} = \frac{\qty{10}{N}}{\qty{2.0}{kg} + \qty{3.0}{kg}} = \qty{2.0}{m/s^2}. $$

*Hệ là B* (b). Giờ biên chỉ bao quanh B. Lực đẩy của A lên B đi qua biên, nên là ngoại lực, và đó là lực duy nhất lên B dọc theo sàn. Theo định luật 2, $F_\text{AB} = m_\text{B}\, a = \qty{3.0}{kg} \times \qty{2.0}{m/s^2} = \qty{6.0}{N}$, sang phải.

Kiểm tra bằng hệ là A (c). Các lực lên A dọc theo sàn là lực đẩy của tay, \qty{10}{N} sang phải, và lực đẩy của B lên A. Theo định luật 3, lực đẩy của B lên A là \qty{6.0}{N} sang trái. Hợp lực lên A là $\qty{10}{N} - \qty{6.0}{N} = \qty{4.0}{N}$, và $m_\text{A}\, a = \qty{2.0}{kg} \times \qty{2.0}{m/s^2} = \qty{4.0}{N}$. Hai kết quả khớp nhau.
:::

::: figure fig:trd-two-blocks {fig=s14-08-two-blocks width=1 interactive=trd-systems}
Hai khối của @ex:trd-blocks với ba cách chọn hệ. Bên trái: biên nét đứt. Bên phải: các lực lên hệ dọc theo sàn, vẽ theo cùng một tỉ lệ. (a) Cả hai khối: lực đẩy giữa hai khối là nội lực và không được vẽ. (b) Khối B: lực đẩy của A là ngoại lực. (c) Khối A: lực đẩy của B là ngoại lực. Hai mũi tên có một vạch là một cặp lực tương tác.
:::

Lực đẩy giữa hai khối, \qty{6.0}{N}, nhỏ hơn lực đẩy của tay. Bàn tay làm cả hai khối tăng tốc, còn lực đẩy của A chỉ làm B tăng tốc. Giờ hãy đẩy B sang trái, từ phía bên kia, cũng với \qty{10}{N}. Gia tốc vẫn có độ lớn như cũ, nhưng lực đẩy giữa hai khối là $m_\text{A}\, a = \qty{4.0}{N}$, vì giờ nó chỉ làm A tăng tốc.

## Ô tô kéo rơ-moóc

::: example ex:trd-trailer (Ô tô kéo rơ-moóc)
Ô tô khối lượng \qty{1200}{kg} kéo rơ-moóc khối lượng \qty{400}{kg} trên đường nằm ngang. Mặt đường đẩy các bánh chủ động của ô tô về phía trước với \qty{2200}{N}. Đây là lực ma sát (Chương 10), cùng kiểu với lực đẩy của mặt đất lên bàn chân người đi bộ (@sec:trd-walking). Lực cản của không khí cộng với lực cản lăn là \qty{400}{N} lên ô tô và \qty{200}{N} lên rơ-moóc (các số liệu giả định). Coi thanh nối là một phần của ô tô. Tìm gia tốc và lực kéo của thanh nối lên rơ-moóc.

*Hệ gồm ô tô và rơ-moóc*, @fig:trd-car-trailer (b). Lực kéo của thanh nối lên rơ-moóc và lực kéo của rơ-moóc lên ô tô là nội lực. Dọc theo đường, các ngoại lực là lực đẩy của mặt đường và hai lực cản, còn theo phương thẳng đứng, các lực cân bằng nhau. Lấy trục hướng về phía trước,
$$ F_\text{net} = \qty{2200}{N} - \qty{400}{N} - \qty{200}{N} = \qty{1600}{N}, \qquad a = \frac{\qty{1600}{N}}{\qty{1200}{kg} + \qty{400}{kg}} = \qty{1.00}{m/s^2}. $$

*Hệ là rơ-moóc* (c). Các lực lên rơ-moóc dọc theo đường là lực kéo của thanh nối, hướng về phía trước, và lực cản \qty{200}{N}, hướng về phía sau. Theo định luật 2, lực kéo của thanh nối trừ \qty{200}{N} bằng $\qty{400}{kg} \times \qty{1.00}{m/s^2} = \qty{400}{N}$. Vậy thanh nối kéo rơ-moóc về phía trước với \qty{600}{N}.

Kiểm tra bằng hệ là ô tô (d): theo định luật 3, rơ-moóc kéo ô tô về phía sau với \qty{600}{N}. Hợp lực lên ô tô là $\qty{2200}{N} - \qty{400}{N} - \qty{600}{N} = \qty{1200}{N}$, và $\qty{1200}{kg} \times \qty{1.00}{m/s^2} = \qty{1200}{N}$. Hai kết quả khớp nhau.
:::

::: figure fig:trd-car-trailer {fig=s14-08-car-trailer width=1}
Ô tô và rơ-moóc của @ex:trd-trailer. (a) Ô tô kéo rơ-moóc bằng thanh nối, và cả hai tăng tốc về phía trước. (b) tới (d) Các lực dọc theo đường lên ba hệ, vẽ theo cùng một tỉ lệ. Các lực theo phương thẳng đứng cân bằng nhau và không được vẽ. Hai mũi tên có một vạch là một cặp lực tương tác. Đó là lực kéo của thanh nối lên rơ-moóc và lực kéo của rơ-moóc lên ô tô.
:::

Mặt đường đẩy cả đoàn xe, nên lực đẩy của mặt đường là lực lớn nhất. Thanh nối chỉ kéo rơ-moóc, nên lực kéo của nó nhỏ hơn nhiều. Chương 13 giải thêm các bài toán về những vật chuyển động cùng nhau, có dây và ròng rọc.

::: check chk:trd-systems
1. Nội lực là gì? Ngoại lực là gì? Vì sao các nội lực của hệ có tổng bằng không?
2. Cô bé đứng trong xe đẩy và đẩy thành trước của xe với \qty{50}{N}. Bỏ qua ma sát ở bánh xe. Với hệ gồm cô bé và xe đẩy, lực đẩy của hai tay cô là nội lực hay ngoại lực? Hợp lực của các ngoại lực lên hệ này dọc theo sàn bằng bao nhiêu?
3. Hai xe đẩy \qty{1.0}{kg} và \qty{4.0}{kg} đặt sát nhau trên đường ray nhẵn. Bàn tay đẩy xe \qty{1.0}{kg} về phía xe kia với \qty{15}{N}. Tìm gia tốc và lực đẩy giữa hai xe.
4. Đầu máy xe lửa kéo hai toa giống nhau trên đường ray nằm ngang và tăng tốc. Bỏ qua ma sát và không khí. Khớp nối nào kéo mạnh hơn: khớp nối giữa đầu máy và toa thứ nhất, hay khớp nối giữa hai toa? Hãy giải thích bằng một cách chọn hệ.
5. Bạn có thể tự nhấc mình khỏi mặt đất bằng cách kéo tóc mình lên không? Hãy giải thích bằng hệ là cơ thể bạn.
:::
