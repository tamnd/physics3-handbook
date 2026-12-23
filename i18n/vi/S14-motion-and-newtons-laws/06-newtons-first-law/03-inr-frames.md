---
title: Các hệ quy chiếu trong đó định luật đúng
source: content/S14-motion-and-newtons-laws/06-newtons-first-law/03-inr-frames.md
source_hash: "3abbb4df"
translator: agent
reviewed_by: ""
---

Định luật 1 Newton ở @sec:inr-inertia có một điều kiện: nó đúng trong một hệ quy chiếu quán tính. Mục này cho biết hệ quy chiếu quán tính là gì. Mục này dùng chiếc xe buýt ở đầu chương, nhìn từ mặt đường và từ một chỗ ngồi, và kết thúc bằng câu trả lời cho câu hỏi của chương.

## Xe buýt nhìn từ mặt đường và từ một chỗ ngồi

Một chiếc xe buýt chạy dọc một con đường thẳng, bằng phẳng với \qty{12}{m/s}. Một chiếc xe đẩy đồ chơi đứng trên sàn xe, có thể lăn tự do dọc theo xe buýt. Các bánh của nó nhẹ và quay tự do, nên sàn xe hầu như không đẩy hay kéo chiếc xe đẩy dọc theo con đường. Sau đó người lái xe phanh, và xe buýt chậm đi \qty{3.0}{m/s} trong mỗi giây (số liệu giả định).

Trước hết hãy quan sát từ mặt đường, @fig:inr-bus-frames (a). Trước khi phanh có tác dụng, xe buýt và xe đẩy đều chuyển động với \qty{12}{m/s}. Khi xe buýt phanh, hợp lực tác dụng lên xe đẩy dọc theo con đường vẫn bằng không. Vì vậy xe đẩy giữ nguyên vận tốc \qty{12}{m/s} của nó, như định luật 1 Newton nói. Xe buýt chậm lại còn \qty{10.5}{m/s} sau \qty{0.5}{s} và còn \qty{9.0}{m/s} sau \qty{1.0}{s}. Xe buýt tụt lại phía sau xe đẩy, và xe đẩy chuyển động về phía đầu xe buýt.

Bây giờ hãy quan sát từ một chỗ ngồi, @fig:inr-bus-frames (b). Trong hệ quy chiếu gắn với xe buýt, xe đẩy bắt đầu từ trạng thái đứng yên. Sau đó nó lăn về phía đầu xe, ngày càng nhanh hơn. Không có gì đẩy nó về phía trước, và không có vật nào tác dụng lên nó một lực hướng về phía trước. Thế nhưng vận tốc của nó thay đổi. Trong hệ quy chiếu gắn với xe buýt đang phanh, định luật 1 Newton không đúng.

::: figure fig:inr-bus-frames {fig=s14-06-bus-frames width=1 interactive=inr-bus-frames}
Một chiếc xe đẩy đồ chơi trên sàn của một chiếc xe buýt đang phanh, được vẽ sau những khoảng thời gian bằng nhau. (a) Nhìn từ mặt đường: xe đẩy giữ nguyên vận tốc của nó, và xe buýt chậm lại. (b) Nhìn từ một chỗ ngồi: xe đẩy bắt đầu từ trạng thái đứng yên và lăn về phía trước, ngày càng nhanh hơn, mà không có lực nào hướng về phía trước tác dụng lên nó. Trong hình động, một công tắc chuyển đổi hệ quy chiếu.
:::

::: example ex:inr-cart-bus (Xe đẩy vượt lên trước bao xa)
Dùng xe buýt và xe đẩy ở trên. Xe đẩy chuyển động về phía đầu xe buýt được bao xa trong \qty{1.0}{s} đầu tiên của lần phanh?

Làm việc trong hệ quy chiếu gắn với mặt đường, với chiều dương hướng về phía trước. Xe buýt bắt đầu với $v_0 = \qty{12}{m/s}$ và có $a = \qty{-3.0}{m/s^2}$. Theo @eq:acc-x, trong $t = \qty{1.0}{s}$ nó đi được
$$ \Delta x_\text{bus} = v_0 t + \tfrac12 a t^2 = \qty{12}{m/s} \times \qty{1.0}{s} + \tfrac12 \times (\qty{-3.0}{m/s^2}) \times (\qty{1.0}{s})^2 = \qty{10.5}{m} . $$
Xe đẩy giữ nguyên vận tốc của nó, nên nó đi được
$$ \Delta x_\text{cart} = v_0 t = \qty{12}{m/s} \times \qty{1.0}{s} = \qty{12}{m} . $$
Xe đẩy chuyển động $\qty{12}{m} - \qty{10.5}{m} = \qty{1.5}{m}$ về phía đầu xe buýt.

Kiểm tra: nhìn từ một chỗ ngồi, xe đẩy bắt đầu từ trạng thái đứng yên và có vẻ nhanh thêm \qty{3.0}{m/s} trong mỗi giây. Khi đó $\tfrac12 \times \qty{3.0}{m/s^2} \times (\qty{1.0}{s})^2 = \qty{1.5}{m}$, lại cùng kết quả.
:::

## Hệ quy chiếu quán tính

@sec:vel-position đã chọn một hệ quy chiếu trước khi đo một vị trí hay một vận tốc. Chiếc xe buýt cho thấy định luật 1 Newton đúng trong một số hệ quy chiếu và không đúng trong những hệ quy chiếu khác. Một **hệ quy chiếu quán tính** là một hệ quy chiếu trong đó định luật 1 Newton đúng: một vật có hợp lực tác dụng lên nó bằng không thì giữ nguyên vận tốc của nó. Để kiểm tra một hệ quy chiếu, hãy quan sát một vật có hợp lực tác dụng lên nó bằng không, như một cái đĩa trên mặt băng nhẵn. Nếu vận tốc của nó không đổi, hệ quy chiếu đó là hệ quy chiếu quán tính.

Lấy một hệ quy chiếu quán tính, và một hệ quy chiếu thứ hai chuyển động so với nó với một vận tốc không đổi. Theo quy tắc ở @sec:vel-relative, một vận tốc so với hệ quy chiếu thứ nhất bằng vận tốc so với hệ quy chiếu thứ hai cộng với vận tốc của hệ quy chiếu thứ hai. Khi vận tốc của hệ quy chiếu thứ hai không thay đổi, một vận tốc không đổi trong hệ quy chiếu này cũng không đổi trong hệ quy chiếu kia. Vì vậy hệ quy chiếu thứ hai cũng là hệ quy chiếu quán tính. Trong một đoàn tàu chuyển động với vận tốc không đổi trên một đường ray thẳng, một chiếc xe đẩy đồ chơi trên sàn đứng yên tại chỗ, và một cây bút bị đánh rơi rơi thẳng xuống.

Một hệ quy chiếu có gia tốc so với một hệ quy chiếu quán tính thì không phải là hệ quy chiếu quán tính. Một chiếc xe buýt đang phanh hay đang khởi hành, một ô tô ở khúc cua và một thang máy bắt đầu chuyển động không phải là các hệ quy chiếu quán tính. Trong mỗi hệ quy chiếu đó, một vật có hợp lực tác dụng lên nó bằng không có vẻ tự nhanh lên, chậm lại hoặc rẽ hướng.

## Mặt đất như một hệ quy chiếu quán tính

Mặt đất có phải là một hệ quy chiếu quán tính không? Trái Đất quay một vòng quanh trục của nó trong \qty{86164}{s}, ít hơn một ngày một chút. Vì vậy một điểm trên mặt đất chuyển động trên một đường tròn, và vận tốc của nó luôn luôn đổi hướng. Mặt đất có gia tốc. Câu hỏi là gia tốc đó lớn bao nhiêu.

::: example ex:inr-earth-spin (Gia tốc của mặt đất ở xích đạo)
Ước lượng gia tốc của một điểm trên xích đạo khi Trái Đất quay.

Trong một vòng quay, điểm đó đi một vòng quanh xích đạo, một quãng đường $2\pi \times \const{R_E} = \qty{4.01e7}{m}$. Tốc độ của nó là
$$ v = \frac{\qty{4.01e7}{m}}{\qty{86164}{s}} = \qty{465}{m/s} . $$
Trong một phần tư vòng quay, vận tốc quay đi một góc vuông và giữ nguyên độ lớn. Sự thay đổi của vận tốc đi từ đầu của vận tốc thứ nhất tới đầu của vận tốc thứ hai, như ở @sec:tdm-vectors. Hai vận tốc vuông góc với nhau, nên theo @eq:tdm-pythagoras
$$ \Delta v = \sqrt{(\qty{465}{m/s})^2 + (\qty{465}{m/s})^2} = \qty{658}{m/s} . $$
Một phần tư vòng quay mất $\Delta t = \qty{86164}{s} / 4 = \qty{21541}{s}$. Gia tốc trung bình trong khoảng thời gian này là
$$ a = \frac{\Delta v}{\Delta t} = \frac{\qty{658}{m/s}}{\qty{21541}{s}} = \qty{0.031}{m/s^2} . $$

Kiểm tra: tốc độ lớn, nhưng nó đổi hướng chậm. Phải mất sáu giờ để nó quay đi một góc vuông.
:::

Gia tốc của mặt đất vào khoảng \qty{0.03}{m/s^2}, @fig:inr-frame-sizes. Xe buýt đang phanh có gia tốc \qty{3.0}{m/s^2}, lớn hơn khoảng 100 lần. Sự rơi tự do có $g = \const{g}$, lớn hơn khoảng 300 lần. Trái Đất cũng chuyển động quanh Mặt Trời, với một gia tốc nhỏ hơn gia tốc này khoảng 5 lần. Ở đây tốc độ của mặt đất không quan trọng, chỉ gia tốc của nó mới quan trọng.

::: figure fig:inr-frame-sizes {fig=s14-06-frame-sizes width=1}
Gia tốc của một số hệ quy chiếu, trên một thang đo mà mỗi bậc gấp mười lần bậc trước. Sự quay của Trái Đất và chuyển động trên quỹ đạo quanh Mặt Trời của nó là nhỏ so với một chiếc xe buýt đang phanh và so với sự rơi tự do.
:::

Vì vậy mặt đất là một hệ quy chiếu quán tính với một độ gần đúng tốt. Điều này đúng với những chuyển động kéo dài vài giây hoặc vài phút và đi qua vài mét hoặc vài kilômét, như trong tập này. Trong nhiều giờ và qua hàng trăm kilômét, sự quay của Trái Đất lộ ra. Nó làm lệch đường đi của các viên đạn pháo tầm xa và của gió quanh các cơn bão lớn. Nó cũng làm cho mặt phẳng dao động của một con lắc dài quay chậm trong suốt ngày, như [Léon Foucault]{.idx key="Foucault, Léon"} đã chỉ ra ở Paris năm 1851.

## Giải thích sự chúi người

Bây giờ là câu hỏi của chương: vì sao hành khách bị chúi về phía trước khi xe buýt phanh? Hãy trả lời nó từ mặt đường, một hệ quy chiếu quán tính, nơi định luật 1 Newton đúng.

Trước khi phanh có tác dụng, một hành khách đang đứng chuyển động cùng xe buýt với một vận tốc không đổi. Khi xe buýt phanh, sàn xe chậm lại. Lực ma sát của sàn xe lên đế giày kéo bàn chân về phía sau, nên bàn chân chậm lại cùng với xe buýt, @fig:inr-lurch. Lúc đầu không có gì kéo phần thân trên về phía sau. Vì vậy phần thân trên giữ nguyên vận tốc của nó và chuyển động vượt lên trước bàn chân. Hành khách chúi người về phía trước. Sau đó một bàn tay bám vào thanh vịn, hoặc lưng của ghế phía trước, cho lực hướng về phía sau làm chậm phần còn lại của cơ thể.

Không có lực nào hướng về phía trước tác dụng lên hành khách. Nhìn từ một chỗ ngồi, hành khách có vẻ bị đẩy về phía trước. Nhưng hãy thử gọi tên vật đẩy, như ở @sec:inr-force. Không có vật nào cả. Sự chúi người đến từ quán tính của hành khách trong một hệ quy chiếu không phải là hệ quy chiếu quán tính.

::: figure fig:inr-lurch {fig=s14-06-lurch width=1}
Một hành khách đang đứng trong một chiếc xe buýt đang phanh, nhìn từ mặt đường. Sàn xe kéo bàn chân về phía sau, và bàn chân chậm lại cùng với xe buýt. Phần thân trên giữ nguyên vận tốc của nó, nên hành khách chúi người về phía trước. Không có lực nào hướng về phía trước tác dụng lên hành khách.
:::

::: check chk:inr-frames
1. Những hệ quy chiếu nào sau đây là hệ quy chiếu quán tính, với một độ gần đúng tốt? (a) Một đoàn tàu chạy với tốc độ đều trên một đường ray thẳng. (b) Một ô tô đang rẽ qua một góc phố. (c) Một thang máy bắt đầu đi lên. (d) Một lớp học.
2. Một máy bay bay ngang với vận tốc không đổi. Một hành khách đánh rơi một cây bút. Nó rơi xuống đâu, so với điểm nằm ngay dưới bàn tay?
3. Một chiếc xe buýt khởi hành đột ngột. Những hành khách đang đứng ngả người về phía nào? Hãy giải thích từ hệ quy chiếu gắn với mặt đường.
4. Trong xe buýt của @ex:inr-cart-bus, xe đẩy bắt đầu ở vị trí cách thành xe phía trước \qty{6.0}{m} về phía sau. Nhìn từ một chỗ ngồi, nó có vẻ nhanh thêm \qty{3.0}{m/s} trong mỗi giây. Khi nào nó chạm tới thành xe? Lúc đó xe buýt vẫn đang chuyển động.
5. Một người bạn nói: "Mặt đất chuyển động với \qty{465}{m/s} ở xích đạo, nên nó không thể là một hệ quy chiếu quán tính." Lập luận này sai ở đâu?
:::
