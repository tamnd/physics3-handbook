---
title: Chọn hệ
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/04-trd-systems.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy đứng trong một chiếc xe đẩy nhỏ có bánh xe và đẩy mạnh vào thành phía trước của nó. Xe đẩy không lăn đi. Bây giờ hãy bước ra, đứng trên sàn nhà và đẩy xe đẩy với cùng một lực. Nó lăn đi. Lực đẩy của tay bạn như nhau trong cả hai trường hợp. Điều đã thay đổi là lực đẩy đến từ đâu: từ bên trong xe đẩy, hay từ bên ngoài nó.

## Hệ và môi trường xung quanh

Cho tới giờ, ta đã chọn một vật và vẽ các lực tác dụng lên nó. Ta cũng có thể chọn một nhóm vật và coi cả nhóm như một vật. Vật hoặc các vật mà ta chọn để nghiên cứu là **hệ**. Mọi thứ khác là môi trường xung quanh của hệ. Trên một hình vẽ, một đường nét đứt bao quanh hệ đánh dấu biên của nó, như ở @fig:trd-internal.

Mỗi lực tác dụng lên một phần của hệ thuộc một trong hai loại.

- Một **nội lực** là một lực của một phần của hệ lên một phần khác của cùng hệ đó.
- Một **ngoại lực** là một lực của một vật trong môi trường xung quanh lên một phần của hệ. Trọng lượng của mỗi phần là ngoại lực, vì Trái Đất ở bên ngoài hệ.

::: figure fig:trd-internal {fig=s14-08-internal width=1}
Một lực đẩy, hai hệ (H chỉ hai tay, W chỉ thành xe, C chỉ xe đẩy). (a) Hệ là cô bé và xe đẩy. Lực đẩy của hai tay cô lên thành xe, $\mathbf{F}_\text{HW}$, và lực đẩy của thành xe lên hai tay cô, $\mathbf{F}_\text{WH}$, đều ở bên trong biên, nên chúng là nội lực. (b) Hệ là xe đẩy. Cô bé đứng bên ngoài nó, nên lực đẩy của hai tay cô lên xe đẩy, $\mathbf{F}_\text{HC}$, là ngoại lực, và xe đẩy tăng tốc.
:::

Các nội lực đi thành cặp. Theo định luật 3, mỗi nội lực có một lực cùng cặp có cùng độ lớn và ngược chiều. Lực cùng cặp tác dụng lên một phần khác của cùng hệ đó, nên nó cũng là nội lực. Vì vậy các nội lực của một hệ có tổng bằng không, và chỉ các ngoại lực còn lại trong tổng.

Hãy nhìn cô bé trong xe đẩy, @fig:trd-internal (a). Hai tay cô đẩy thành xe về phía trước, và thành xe đẩy hai tay cô về phía sau. Bàn chân cô đẩy sàn xe về phía sau, và sàn xe đẩy bàn chân cô về phía trước. Cả hai cặp đều là nội lực của hệ gồm cô bé và xe đẩy. Không có ngoại lực nào đẩy hệ này dọc theo sàn nhà, nên toàn bộ hệ không tăng tốc. Ở (b), lực đẩy của hai tay cô là một ngoại lực tác dụng lên xe đẩy. Hãy bỏ qua lực ma sát của các bánh xe: khi đó lực đẩy là lực duy nhất tác dụng lên xe đẩy dọc theo sàn nhà, nên xe đẩy tăng tốc.

Ở @sec:trd-third-law, hai lực của một cặp không triệt tiêu nhau, vì chúng tác dụng lên hai vật khác nhau. Ở đây chúng triệt tiêu nhau, vì cả hai vật ở trong một hệ. Cả hai ý đều đúng: cái gì triệt tiêu phụ thuộc vào hệ mà bạn chọn.

## Định luật 2 cho một hệ

Định luật 2 đúng cho một hệ như cho một vật, nếu mọi phần của hệ chuyển động cùng nhau với cùng một gia tốc $a$. Dọc theo một trục, hợp lực bây giờ chỉ là tổng của các ngoại lực, và khối lượng là tổng khối lượng của hệ:

$$ F_\text{net} = (m_1 + m_2 + \dots)\,a. $$ {#eq:trd-system}

Giản đồ lực của hệ cho thấy hệ như một dấu chấm, hoặc một hình hộp nhỏ, với các ngoại lực của nó. Các nội lực không có mặt trong đó, nên ta không cần biết chúng. Trong chương này, các phần của mỗi hệ chuyển động cùng nhau.

Việc chọn hệ là tùy bạn. Một cách chọn tốt chứa các vật mà bạn biết chuyển động của chúng, và để ở bên trong các lực mà bạn không cần. Để tìm một lực giữa hai vật, hãy dời biên tới giữa chúng. Khi đó lực trở thành ngoại lực đối với một trong hai hệ, và định luật 2 cho lực đó.

## Hai khối được đẩy cùng nhau

::: example ex:trd-blocks (Hai khối được đẩy cùng nhau)
Hai khối đặt cạnh nhau trên một sàn nhà nhẵn: khối A có khối lượng $m_\text{A} = \qty{2.0}{kg}$ ở bên trái, và khối B có khối lượng $m_\text{B} = \qty{3.0}{kg}$ ở bên phải nó. Một bàn tay đẩy A sang phải với \qty{10}{N}. Bỏ qua lực ma sát và không khí. Tìm gia tốc của các khối và lực đẩy của A lên B.

*Hệ gồm A và B*, @fig:trd-two-blocks (a). Biên bao quanh cả hai khối. Dọc theo sàn nhà, ngoại lực duy nhất là lực đẩy của tay, \qty{10}{N} sang phải. Lực đẩy của A lên B và lực đẩy của B lên A là nội lực, nên chúng triệt tiêu nhau. Theo phương thẳng đứng, các trọng lượng và các lực đẩy của sàn nhà cân bằng nhau. Hãy lấy trục dọc theo sàn nhà, chiều dương hướng sang phải. Các khối chuyển động cùng nhau, nên theo @eq:trd-system
$$ a = \frac{F_\text{net}}{m_\text{A} + m_\text{B}} = \frac{\qty{10}{N}}{\qty{2.0}{kg} + \qty{3.0}{kg}} = \qty{2.0}{m/s^2}. $$

*Hệ gồm B* (b). Bây giờ biên chỉ bao quanh B. Lực đẩy của A lên B đi qua biên, nên nó là ngoại lực. Nó là lực duy nhất tác dụng lên B dọc theo sàn nhà. Theo định luật 2, $F_\text{AB} = m_\text{B}\, a = \qty{3.0}{kg} \times \qty{2.0}{m/s^2} = \qty{6.0}{N}$, sang phải.

Kiểm tra với hệ gồm A (c). Các lực tác dụng lên nó dọc theo sàn nhà là lực đẩy của tay, \qty{10}{N} sang phải, và lực đẩy của B lên A. Theo định luật 3, lực đẩy của B lên A là \qty{6.0}{N} sang trái. Hợp lực tác dụng lên A là $\qty{10}{N} - \qty{6.0}{N} = \qty{4.0}{N}$, và $m_\text{A}\, a = \qty{2.0}{kg} \times \qty{2.0}{m/s^2} = \qty{4.0}{N}$. Hai kết quả khớp nhau.
:::

::: figure fig:trd-two-blocks {fig=s14-08-two-blocks width=1 interactive=trd-systems}
Các khối của @ex:trd-blocks với ba cách chọn hệ. Bên trái: biên nét đứt. Bên phải: các lực dọc theo sàn nhà tác dụng lên hệ, theo cùng một tỉ lệ. (a) Cả hai khối: lực đẩy giữa chúng là nội lực và không được vẽ. (b) Khối B: lực đẩy của A là ngoại lực. (c) Khối A: lực đẩy của B là ngoại lực. Hai mũi tên có một vạch là một cặp lực tương tác.
:::

Lực đẩy giữa hai khối, \qty{6.0}{N}, nhỏ hơn lực đẩy của tay. Bàn tay làm cả hai khối tăng tốc, nhưng lực đẩy của A chỉ làm B tăng tốc. Bây giờ hãy đẩy B sang trái với cùng \qty{10}{N}, từ phía bên kia. Gia tốc có cùng độ lớn, nhưng lực đẩy giữa hai khối là $m_\text{A}\, a = \qty{4.0}{N}$, vì bây giờ nó chỉ làm A tăng tốc.

## Một ô tô kéo một rơ-moóc

::: example ex:trd-trailer (Một ô tô kéo một rơ-moóc)
Một ô tô có khối lượng \qty{1200}{kg} kéo một rơ-moóc có khối lượng \qty{400}{kg} dọc theo một con đường nằm ngang. Mặt đường đẩy các bánh xe chủ động của ô tô về phía trước với \qty{2200}{N}. Đây là một lực ma sát (Chương 10), cùng loại lực đẩy như lực đẩy của mặt đất lên bàn chân của một người đi bộ (@sec:trd-walking). Lực cản của không khí và lực cản lăn cộng lại là \qty{400}{N} tác dụng lên ô tô và \qty{200}{N} tác dụng lên rơ-moóc (các giá trị bịa ra). Hãy coi thanh nối là một phần của ô tô. Tìm gia tốc và lực kéo của thanh nối lên rơ-moóc.

*Hệ gồm ô tô và rơ-moóc*, @fig:trd-car-trailer (b). Lực kéo của thanh nối lên rơ-moóc và lực kéo của rơ-moóc lên ô tô là nội lực. Dọc theo con đường, các ngoại lực là lực đẩy của mặt đường và hai lực cản. Theo phương thẳng đứng, các lực cân bằng nhau. Với trục hướng về phía trước,
$$ F_\text{net} = \qty{2200}{N} - \qty{400}{N} - \qty{200}{N} = \qty{1600}{N}, \qquad a = \frac{\qty{1600}{N}}{\qty{1200}{kg} + \qty{400}{kg}} = \qty{1.00}{m/s^2}. $$

*Hệ gồm rơ-moóc* (c). Các lực tác dụng lên nó dọc theo con đường là lực kéo của thanh nối, hướng về phía trước, và lực cản \qty{200}{N}, hướng về phía sau. Theo định luật 2, lực kéo của thanh nối trừ đi \qty{200}{N} bằng $\qty{400}{kg} \times \qty{1.00}{m/s^2} = \qty{400}{N}$. Vậy thanh nối kéo rơ-moóc về phía trước với \qty{600}{N}.

Kiểm tra với hệ gồm ô tô (d). Theo định luật 3, rơ-moóc kéo ô tô về phía sau với \qty{600}{N}. Hợp lực tác dụng lên ô tô là $\qty{2200}{N} - \qty{400}{N} - \qty{600}{N} = \qty{1200}{N}$, và $\qty{1200}{kg} \times \qty{1.00}{m/s^2} = \qty{1200}{N}$. Hai kết quả khớp nhau.
:::

::: figure fig:trd-car-trailer {fig=s14-08-car-trailer width=1}
Ô tô và rơ-moóc của @ex:trd-trailer. (a) Ô tô kéo rơ-moóc bằng một thanh nối, và cả hai tăng tốc về phía trước. (b) tới (d) Các lực dọc theo con đường tác dụng lên ba hệ, theo cùng một tỉ lệ. Các lực theo phương thẳng đứng cân bằng nhau và không được vẽ. Hai mũi tên có một vạch là một cặp lực tương tác: lực kéo của thanh nối lên rơ-moóc và lực kéo của rơ-moóc lên ô tô.
:::

Mặt đường đẩy cả đoàn xe, nên lực đẩy của nó là lực lớn nhất. Thanh nối chỉ kéo rơ-moóc, nên lực kéo của nó nhỏ hơn nhiều. Chương 13 giải thêm các bài toán về những vật chuyển động cùng nhau, với dây và ròng rọc.

::: check chk:trd-systems
1. Nội lực là gì? Ngoại lực là gì? Vì sao các nội lực của một hệ có tổng bằng không?
2. Một cô bé đứng trong một xe đẩy và đẩy thành phía trước của nó với \qty{50}{N}. Bỏ qua lực ma sát của các bánh xe. Lực đẩy của hai tay cô là nội lực hay ngoại lực đối với hệ gồm cô bé và xe đẩy? Hợp lực của các ngoại lực tác dụng lên hệ này dọc theo sàn nhà là bao nhiêu?
3. Hai xe đẩy \qty{1.0}{kg} và \qty{4.0}{kg} đặt cạnh nhau trên một đường ray nhẵn. Một bàn tay đẩy xe đẩy \qty{1.0}{kg} về phía xe kia với \qty{15}{N}. Tìm gia tốc và lực đẩy của xe đẩy này lên xe đẩy kia.
4. Một đầu máy xe lửa kéo hai toa giống nhau dọc theo một đường ray nằm ngang và tăng tốc. Bỏ qua lực ma sát và không khí. Khớp nối nào kéo mạnh hơn: khớp nối giữa đầu máy và toa thứ nhất, hay khớp nối giữa hai toa? Hãy giải thích bằng một cách chọn hệ.
5. Bạn có thể tự nhấc mình lên khỏi mặt đất bằng cách kéo tóc của chính mình lên không? Hãy giải thích bằng hệ là cơ thể của bạn.
:::
