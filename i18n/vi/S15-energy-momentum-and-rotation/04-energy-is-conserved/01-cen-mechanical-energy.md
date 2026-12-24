---
title: Cơ năng
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/01-cen-mechanical-energy.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy xem người trượt ván lăn xuống một bên máng trượt chữ U rồi lên bên kia. Trên đường xuống, cô ấy mất độ cao và được thêm tốc độ. Trên đường lên, cô ấy đổi tốc độ trở lại thành độ cao, và lên gần tới mức xuất phát. Có một đại lượng giữ nguyên trong suốt cuộc trao đổi đó. Mục này gọi tên đại lượng đó và nêu khi nào nó giữ nguyên.

## Năng lượng của hệ

Chương 3 đã nêu ba kho năng lượng. Vật đang chuyển động có động năng $K$. Vật được nâng lên cao có thế năng trọng trường $U_g$, còn lò xo bị kéo giãn có thế năng đàn hồi $U_s$. Mỗi năng lượng thuộc về một hệ mà bạn gọi tên. Với toa trên đường ray, hệ là toa và Trái Đất, vì $U_g$ thuộc về cả hai cùng nhau (@sec:kpe-gravity). Nếu lò xo đẩy toa, lò xo cũng thuộc về hệ.

**Cơ năng** của hệ là tổng động năng và các thế năng của hệ:
$$ E = K + U_g + U_s . $$ {#eq:cen-mechanical}

Viết $U = U_g + U_s$ cho tổng các thế năng của hệ. Mỗi số hạng tính bằng jun, nên $E$ tính bằng jun. Kho mà hệ không có được tính bằng không: toa không có lò xo thì $U_s = 0$. Giá trị của $U_g$ phụ thuộc vào mức không mà bạn chọn. Vậy giá trị của $E$ cũng phụ thuộc vào mức đó, nhưng độ biến thiên của $E$ thì không.

## Khi tổng giữ nguyên

Trọng lực thực hiện công lên người trượt ván, và công đó làm thay đổi động năng của cô ấy. Chương 3 cũng viết chính công đó dưới dạng độ biến thiên thế năng. Ghép hai điều đó lại, bạn được một quy tắc cho tổng.

::: derivation der:cen-mechanical (Cơ năng giữ nguyên)
Giả sử trọng lực và lò xo là những lực duy nhất thực hiện công lên vật giữa hai thời điểm 1 và 2. Định lí động năng, @eq:kpe-work-energy, cho $W_\text{net} = \Delta K$. Ở đây tổng công là công của trọng lực cộng công của lò xo. Theo @eq:kpe-work-gravity, $W_g = -\Delta U_g$. Lò xo trở dần về chiều dài tự nhiên thì thực hiện công dương. Thế năng đàn hồi của lò xo giảm đúng bằng lượng công đó (@sec:kpe-springs). Vậy công của lò xo là $-\Delta U_s$. Khi đó
$$ -\Delta U_g - \Delta U_s = \Delta K , \qquad \text{nên} \qquad \Delta K + \Delta U_g + \Delta U_s = 0 . $$
Độ biến thiên của $E$ bằng không, nên $E$ ở thời điểm 2 có cùng giá trị như ở thời điểm 1.
:::

::: law law:cen-mechanical (Định luật bảo toàn cơ năng) {evidence=lab:cen-track lean="none: it follows in one line from the work-energy theorem and the potential energies of Chapter 3; the evidence is the pendulum of the lab and every swing and slide with little friction"}
Khi chỉ có trọng lực và lò xo bên trong hệ thực hiện công, cơ năng của hệ giữ nguyên. Giữa hai thời điểm 1 và 2 bất kì của chuyển động,
$$ K_1 + U_1 = K_2 + U_2 . $$ {#eq:cen-conservation}
:::

Quy tắc này gọi là **bảo toàn cơ năng**. Chỉ số 1 đánh dấu thời điểm thứ nhất, còn 2 đánh dấu thời điểm thứ hai; bạn chọn cả hai. Quy tắc không nói gì về đường đi giữa hai thời điểm, nhưng hãy đọc kĩ điều kiện của nó.

- Trọng lực và lò xo được phép thực hiện công, nếu chúng ở bên trong hệ. Công của chúng đã có trong phương trình, dưới dạng độ biến thiên của $U$. Đừng tính công đó lần thứ hai.
- Các lực khác được phép tác dụng nếu chúng không thực hiện công. Phản lực pháp tuyến của đường ray nhẵn cố định vuông góc với chuyển động ở mọi điểm, nên công của nó bằng không (@sec:wrk-angle). Lực căng của sợi dây con lắc cũng như vậy, @sec:cen-pendulum.
- Lực ma sát, lực cản và lực đẩy từ bên ngoài hệ phá vỡ quy tắc. Lực ma sát trượt thực hiện công âm, và năng lượng mà nó lấy đi trở thành nhiệt năng, @sec:cen-friction. Bàn tay hay động cơ đẩy vật thì thêm năng lượng vào hệ.

@fig:cen-condition cho thấy hai trường hợp với toa trên đường ray cong.

::: figure fig:cen-condition {fig=s15-04-condition width=1}
Các lực tác dụng lên toa trên đường ray cong, với vận tốc của toa là mũi tên rỗng. (a) Trên đường ray nhẵn, phản lực pháp tuyến vuông góc với vận tốc, nên không thực hiện công. Chỉ trọng lượng thực hiện công. (b) Trên đường ray nhám, lực ma sát hướng ngược lại dọc theo đường ray và thực hiện công âm.
:::

## Cầu trượt

Em bé ở chân cầu trượt sân chơi chuyển động nhanh tới mức nào? Nếu cầu trượt đủ nhẵn, quy tắc chỉ cần độ cao là cho được đáp án.

::: example ex:cen-slide (Tốc độ ở chân cầu trượt)
Em bé \qty{25}{kg} trượt từ trạng thái đứng yên xuống cầu trượt cao \qty{3.0}{m}, @fig:cen-ex-slide. Lực ma sát và lực cản quá nhỏ, không cần tính. Tìm tốc độ của em bé ở chân cầu trượt.

Dữ kiện: $m = \qty{25}{kg}$; $h = \qty{3.0}{m}$, độ cao từ đỉnh xuống chân; $v_1 = 0$; $g = \const{g}$.

Ước lượng: với $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 3 = 60$ trong đơn vị SI. Vì $8^2 = 64$, tốc độ nhỏ hơn \qty{8}{m/s} một chút.

*Hệ và các thời điểm.* Hệ là em bé và Trái Đất, với mức không ở chân cầu trượt. Thời điểm 1 ở trên đỉnh và thời điểm 2 ở dưới chân. Chỉ trọng lực thực hiện công, nên @eq:cen-conservation đúng.

*Các năng lượng.* Trên đỉnh $K_1 = 0$ và
$$ U_1 = m g h = \qty{25}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{735.75}{J} . $$
Dưới chân $U_2 = 0$, nên $K_2 = U_1 = \qty{735.75}{J}$.

*Tốc độ.* Từ $\frac{1}{2} m v_2^2 = m g h$, khối lượng bị triệt tiêu, và
$$ v_2 = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{3.0}{m}} = \qty{7.6720}{m/s} \approx \qty{7.67}{m/s} . $$

Đơn vị: căn bậc hai của $\mathrm{m/s^2}$ nhân $\mathrm{m}$ là $\mathrm{m/s}$.

Kiểm tra: độ cao bằng không cho tốc độ bằng không. Kết quả là tốc độ sau khi rơi tự do \qty{3.0}{m}, @eq:ffa-fall-speed, và khớp với ước lượng.
:::

::: figure fig:cen-ex-slide {fig=s15-04-ex-slide width=1}
Em bé của @ex:cen-slide ngồi yên trên đỉnh cầu trượt, vẽ nét đứt, và ở dưới chân. Mức không ở chân cầu trượt. Các cột cho biết các năng lượng trên đỉnh và dưới chân. Cột $E_\text{th}$, nhiệt năng, để trống, vì không có gì cọ xát.
:::

## Hình dạng bất kì, khối lượng bất kì

Hình dạng cầu trượt không có mặt trong lời giải, vì trên mọi hình dạng nhẵn, phản lực pháp tuyến không thực hiện công. Công của trọng lực chỉ phụ thuộc vào độ cao hạ xuống, như các mặt phẳng nghiêng ở @ex:wrk-ramps đã cho thấy. Vậy mọi cầu trượt nhẵn cao \qty{3.0}{m} đều cho tốc độ \qty{7.67}{m/s} ở chân, @fig:cen-shapes.

::: figure fig:cen-shapes {fig=s15-04-shapes width=1}
Ba cầu trượt nhẵn có cùng độ cao. (a) Cầu trượt thẳng. (b) Cầu trượt dốc ở trên. (c) Cầu trượt thoải ở trên. Các mũi tên rỗng cho thấy cùng một tốc độ ở chân mỗi cầu trượt.
:::

Khối lượng cũng bị triệt tiêu. Người lớn trên cùng cầu trượt nhẵn đạt cùng tốc độ như em bé, với động năng gấp đôi nếu khối lượng gấp đôi. Các cầu trượt cần những khoảng thời gian khác nhau, và cầu trượt dốc ở trên về trước. Năng lượng cho tốc độ, nhưng không cho thời gian, như @sec:cen-choosing cho thấy.

Lò xo cũng khớp với cách ghi sổ này, như quả bóng được lò xo phóng lên không trung ở @sec:kpe-bar-charts đã cho thấy. Trong mỗi biểu đồ cột của quả bóng đó, $K + U_g + U_s$ giữ cùng một tổng.

::: check chk:cen-mechanical
1. Gọi tên các kho trong cơ năng của hệ gồm quả bóng, lò xo và Trái Đất.
2. Toa \qty{0.50}{kg} chuyển động với tốc độ \qty{2.0}{m/s}, ở độ cao \qty{0.30}{m} so với mức không. Tìm cơ năng của toa.
3. Phản lực pháp tuyến của đường ray nhẵn cố định có thực hiện công lên toa chạy dọc theo nó không? Nêu lí do.
4. Cầu trượt nhẵn cao \qty{5.0}{m}. Tìm tốc độ ở chân cầu trượt của em bé bắt đầu từ trạng thái đứng yên trên đỉnh.
5. Hai em bé \qty{20}{kg} và \qty{40}{kg} trượt từ trạng thái đứng yên xuống cùng một cầu trượt nhẵn. So sánh tốc độ và động năng của hai em ở chân cầu trượt.
:::
