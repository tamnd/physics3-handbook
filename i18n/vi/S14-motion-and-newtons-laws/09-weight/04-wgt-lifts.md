---
title: "Thang máy, rơi tự do và quỹ đạo"
source: content/S14-motion-and-newtons-laws/09-weight/04-wgt-lifts.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy bước vào thang máy ở tầng trệt và bấm nút lên tầng trên cùng. Khi thang máy bắt đầu chạy, chân bạn thấy bị ép, và trong chốc lát bạn thấy mình nặng hơn. Gần tới tầng trên cùng, bạn thấy nhẹ hơn, rồi lại bình thường. Trong chuyến đi, khối lượng của bạn không đổi, và lực hút của Trái Đất lên bạn cũng không đổi. Vậy cái gì thay đổi? Cân sức khỏe đặt trên sàn thang máy cho thấy điều đó, và định luật 2 cho biết cân chỉ bao nhiêu.

## Thang máy qua ba giai đoạn

Người khối lượng $m$ đứng trên cân sức khỏe đặt trên sàn thang máy, @fig:wgt-lift-stages. Thang máy xuất phát từ tầng trệt và đi lên qua ba giai đoạn. Đầu tiên nó nhanh dần: vận tốc hướng lên và tăng, nên gia tốc hướng lên. Sau đó nó chuyển động với tốc độ đều, và gia tốc bằng không. Cuối cùng nó chậm dần tới khi dừng: vận tốc vẫn hướng lên nhưng giảm, nên gia tốc hướng xuống (@sec:acc-changing-velocity).

Hãy làm theo năm bước của @sec:snd-method. Vật là người. Có hai lực tác dụng lên người. Trọng lượng $F_g = mg$, tức lực hút của Trái Đất, hướng xuống. Phản lực pháp tuyến của cân $F_N$ hướng lên. Người chuyển động cùng thang máy, nên người có gia tốc $a$ của thang máy. Chọn trục hướng lên. Hợp lực là $F_N - mg$, và định luật 2, @eq:snd-second-law, cho $F_N - mg = ma$, nên

$$ F_N = m(g + a). $$ {#eq:wgt-lift}

Quy tắc này đúng khi người đứng yên trên cân, chuyển động cùng thang máy, và cân nằm ngang. Trục hướng lên, nên $a$ dương khi gia tốc hướng lên và âm khi gia tốc hướng xuống. Theo định luật 3 (@law:trd-third-law), người ép cân xuống với lực cùng độ lớn $F_N$. Cân chỉ lực ép này. Vậy số chỉ là phản lực pháp tuyến, tức trọng lượng biểu kiến ở @sec:wgt-scales.

::: figure fig:wgt-lift-stages {fig=s14-09-lift-stages width=1 interactive=wgt-lift}
Người trên cân sức khỏe trong thang máy đi lên, qua ba giai đoạn. Hàng trên: thang máy với vận tốc của nó (mũi tên rỗng) và gia tốc của nó (mũi tên mảnh). Hàng dưới: các lực tác dụng lên người, vẽ theo cùng một tỉ lệ. (a) Thang máy nhanh dần. (b) Thang máy chuyển động với tốc độ đều. (c) Thang máy chậm dần tới khi dừng. Ở mỗi giai đoạn, hãy so sánh mũi tên phản lực pháp tuyến với mũi tên trọng lượng.
:::

Giờ hãy đọc @eq:wgt-lift cho từng giai đoạn. Khi thang máy nhanh dần, $a > 0$, và cân chỉ nhiều hơn $mg$. Hợp lực phải hướng lên, nên cân đẩy lên mạnh hơn lực Trái Đất kéo xuống. Khi tốc độ đều, $a = 0$, và cân chỉ $mg$, như trên sàn nhà (@law:inr-first-law). Khi thang máy chậm dần, $a < 0$, và cân chỉ ít hơn $mg$. Số chỉ phụ thuộc vào gia tốc, không phụ thuộc vào vận tốc. Thang máy đi xuống cũng có hai kiểu giai đoạn ấy, theo thứ tự ngược lại. Lúc bắt đầu, gia tốc hướng xuống, nên bạn thấy nhẹ hơn. Lúc dừng, gia tốc hướng lên, nên bạn thấy nặng hơn.

::: example ex:wgt-lift-60 (Cân trong thang máy)
Người khối lượng $m = \qty{60}{kg}$ đứng trên cân sức khỏe trong thang máy đang đi lên. Thang máy nhanh dần với \qty{1.2}{m/s^2}, rồi chuyển động với tốc độ đều, rồi chậm dần với \qty{1.2}{m/s^2}. Lấy $g = \const{g}$. Tìm số chỉ của cân ở mỗi giai đoạn, theo niutơn, và số chỉ của cân chia độ theo kilôgam.

*Ước lượng.* Với $g \approx \qty{10}{m/s^2}$, trọng lượng khoảng \qty{600}{N}. Gia tốc bằng khoảng 12 phần trăm của $g$, nên số chỉ tăng hoặc giảm khoảng $\qty{60}{kg} \times \qty{1.2}{m/s^2} = \qty{72}{N}$.

*Nhanh dần*, $a = \qty{+1.2}{m/s^2}$. Theo @eq:wgt-lift,
$$ F_N = m(g + a) = \qty{60}{kg} \times (\qty{9.81}{m/s^2} + \qty{1.2}{m/s^2}) = \qty{660.6}{N}. $$

*Tốc độ đều*, $a = 0$: $F_N = mg = \qty{588.6}{N}$.

*Chậm dần*, $a = \qty{-1.2}{m/s^2}$: $F_N = \qty{60}{kg} \times (\qty{9.81}{m/s^2} - \qty{1.2}{m/s^2}) = \qty{516.6}{N}$.

Với hai chữ số, các số chỉ là \qty{660}{N}, \qty{590}{N} và \qty{520}{N}, và chúng khác trọng lượng \qty{72}{N}, đúng như ước lượng. Cân chia độ theo kilôgam hiện $F_N / g$ (@sec:wgt-scales): \qty{67.3}{kg}, \qty{60.0}{kg} và \qty{52.7}{kg}.

Kiểm tra: đơn vị của $m(g + a)$ là $\mathrm{kg\,m/s^2} = \mathrm{N}$. Số chỉ lớn hơn trọng lượng khi gia tốc hướng lên, vì khi đó hợp lực phải hướng lên.
:::

## Trọn một chuyến đi

@fig:wgt-lift-ride theo dõi thang máy của @ex:wgt-lift-60 trong trọn một chuyến đi. Thang máy đi lên, mở cửa chờ, rồi đi xuống. Mỗi giai đoạn nhanh dần hay chậm dần kéo dài \qty{1.5}{s}, nên tốc độ đều là $\qty{1.2}{m/s^2} \times \qty{1.5}{s} = \qty{1.8}{m/s}$. Đồ thị số chỉ là các bậc phẳng, mỗi giai đoạn một bậc. Đồ thị chỉ trọng lượng, \qty{588.6}{N}, mỗi khi đồ thị vận tốc nằm ngang, dù thang máy đứng yên hay chuyển động. Đồ thị nằm trên trọng lượng ở những chỗ đồ thị vận tốc dốc lên, và nằm dưới ở những chỗ đồ thị dốc xuống. Trên đường đi xuống, bậc thấp hơn trọng lượng đến trước, và bậc cao hơn đến sau cùng. Thang máy thật thay đổi gia tốc một cách trơn tru, nên các bậc trong bản ghi thật có cạnh bo tròn, như bài thực hành ở @sec:wgt-lift-lab cho thấy.

::: figure fig:wgt-lift-ride {fig=s14-09-lift-ride width=1}
Chuyến đi lên và đi xuống của thang máy ở @ex:wgt-lift-60 (giá trị bịa ra). (a) Vận tốc của thang máy theo thời gian, chiều dương hướng lên. (b) Số chỉ của cân dưới chân người \qty{60}{kg}. Đường nét đứt đánh dấu trọng lượng. Tại mỗi thời điểm, hãy so sánh độ dốc của đồ thị (a) với bậc của đồ thị (b).
:::

## Khi số chỉ bằng không

Thang máy nhanh dần hướng xuống càng mạnh, cân chỉ càng ít. Có gia tốc nào làm cân không chỉ gì cả không?

::: example ex:wgt-zero (Gia tốc làm số chỉ bằng không)
Với gia tốc nào của thang máy thì cân dưới chân người ở @ex:wgt-lift-60 chỉ số không? Câu trả lời có phụ thuộc vào khối lượng không?

*Ước lượng.* Cứ mỗi \qty{1.2}{m/s^2} hướng xuống, số chỉ giảm \qty{72}{N}. Trọng lượng khoảng \qty{600}{N}, khoảng tám lần \qty{72}{N}, nên gia tốc khoảng $8 \times \qty{1.2}{m/s^2} \approx \qty{10}{m/s^2}$ hướng xuống.

*Kết quả.* Đặt $F_N = 0$ trong @eq:wgt-lift: $m(g + a) = 0$. Khối lượng khác không, nên $g + a = 0$, và
$$ a = -g = \qty{-9.81}{m/s^2}. $$
Dấu trừ cho biết gia tốc hướng xuống. Khối lượng bị triệt tiêu, nên câu trả lời như nhau với mọi người, và với cả túi đồ đi chợ đặt trên cân.

Kiểm tra: $a$ có đơn vị của $g$, $\mathrm{m/s^2}$. Gia tốc $g$ hướng xuống là gia tốc rơi tự do (@sec:ffa-g).
:::

## Khi cáp bị đứt

Gia tốc ở @ex:wgt-zero là gia tốc rơi tự do. Giả sử cáp thang máy bị đứt, và không khí cùng các thanh ray không làm thang máy chậm lại. Khi đó thang máy, cái cân và người đều rơi với gia tốc $g$, hướng xuống, vì mọi vật rơi như nhau (@sec:ffa-galileo). Cân rơi nhanh bằng bàn chân ở phía trên nó, nên cân không ép lên bàn chân, và cân chỉ số không, @fig:wgt-free-fall. Lực duy nhất tác dụng lên người là trọng lượng. Trọng lượng vẫn bằng $mg$, và nó cho người gia tốc $g$.

::: figure fig:wgt-free-fall {fig=s14-09-free-fall width=1}
Thang máy của @ex:wgt-lift-60 (a) khi đứng yên và (b) sau khi đứt cáp (một thí nghiệm tưởng tượng). Bên trái mỗi hình: thang máy và gia tốc của nó. Bên phải: các lực tác dụng lên người, vẽ theo cùng một tỉ lệ. Hãy so sánh trọng lượng ở hai hình, và tìm phản lực pháp tuyến ở (b).
:::

Người lơ lửng trên sàn và không cảm thấy trọng lượng. Vật ở **trạng thái không trọng lượng** khi trọng lượng biểu kiến của nó bằng không. Khi đó không bề mặt hay vật đỡ nào đẩy lên vật, và lực hấp dẫn là lực duy nhất tác dụng lên nó. Vậy vật không trọng lượng khi nó rơi tự do. Trạng thái không trọng lượng không có nghĩa là trọng lượng bằng không. Chính trọng lượng là nguyên nhân của sự rơi.

Thang máy thật không rơi tự do. Nó treo trên nhiều sợi cáp thép, và phanh an toàn kẹp chặt các thanh ray nếu nó đi xuống quá nhanh. Bạn gặp những khoảnh khắc không trọng lượng ngắn ở đỉnh của cú nhảy, trên bạt nhún, hay lúc lao xuống trên trò chơi cảm giác mạnh ở hội chợ.

## Nhà du hành vũ trụ trên quỹ đạo

Các nhà du hành vũ trụ trong Trạm Vũ trụ Quốc tế lơ lửng trong khoang, và cân dưới chân họ chỉ số không. Nhiều người nghĩ rằng trên đó không có lực hấp dẫn. Nhưng trạm ở gần Trái Đất: nó bay cách mặt đất khoảng \qty{420}{km}, còn bán kính Trái Đất hơn \qty{6000}{km}.

::: example ex:wgt-iss (Lực hấp dẫn ở độ cao của trạm vũ trụ)
Trạm vũ trụ bay ở độ cao $h = \qty{420}{km}$. Lực hấp dẫn yếu đi theo khoảng cách $r$ tới tâm Trái Đất. Cường độ trường $g$ giảm theo $1/r^2$: ở khoảng cách gấp đôi, nó nhỏ đi bốn lần (M1, Chương 11). Lấy bán kính Trái Đất $R = \const{R_E_mean}$ và $g = \const{g}$ ở mặt đất. Tìm $g$ ở trạm và trọng lượng tại đó của nhà du hành \qty{60}{kg}.

*Ước lượng.* Khoảng cách tới tâm tăng thêm $420/6400$, khoảng 7 phần trăm. Bình phương của nó tăng khoảng 14 phần trăm, và $1/1{,}14 \approx 0{,}88$, nên $g$ vào khoảng $0{,}88 \times \qty{10}{m/s^2} \approx \qty{9}{m/s^2}$.

*Kết quả.* Trạm cách tâm Trái Đất $R + h = \qty{6791}{km}$. Vậy
$$ g_\text{ISS} = g \left(\frac{R}{R + h}\right)^2 = \qty{9.81}{m/s^2} \times \left(\frac{\qty{6371}{km}}{\qty{6791}{km}}\right)^2 = \qty{9.81}{m/s^2} \times 0{,}880 = \qty{8.63}{m/s^2}. $$
Trọng lượng của nhà du hành là $\qty{60}{kg} \times \qty{8.63}{m/s^2} = \qty{518}{N}$, so với \qty{588.6}{N} ở mặt đất.

Lực hấp dẫn ở trạm bằng 88 phần trăm giá trị ở mặt đất, đúng như ước lượng.

Kiểm tra: tỉ số $R/(R + h)$ không có đơn vị, nên $g_\text{ISS}$ có đơn vị của $g$. Nó nhỏ hơn $g$ một chút, đúng như phải thế với độ cao nhỏ so với $R$.
:::

Vậy trọng lượng của nhà du hành còn xa mới bằng không. Vì sao cô lơ lửng? Trạm, các nhà du hành và mọi thứ trong khoang cùng rơi về phía Trái Đất, với cùng gia tốc $g_\text{ISS}$. Đồng thời chúng chuyển động sang ngang với khoảng \qty{7.7}{km/s}. Chúng bay một vòng quanh Trái Đất trong khoảng 93 phút (M1, Chương 12, theo số liệu quỹ đạo của [@celestrak2026]). Trong khi chúng rơi, bề mặt tròn của Trái Đất cong dần đi bên dưới chúng. Vì vậy chúng rơi vòng quanh Trái Đất, và không bao giờ tới gần mặt đất hơn, @fig:wgt-orbit. Cân rơi cùng nhà du hành, nên nó chỉ số không, như trong thang máy đang rơi. Nhà du hành không trọng lượng vì cô đang rơi tự do, chứ không phải vì không có lực hấp dẫn.

::: figure fig:wgt-orbit {fig=s14-09-orbit width=1}
Rơi vòng quanh Trái Đất. (a) Quả bóng ném ngang từ đỉnh tháp cao, mỗi lần nhanh hơn (không theo tỉ lệ). Mỗi đường đi đều cong xuống, nhưng ở một tốc độ nào đó, mặt đất cong đi nhanh đúng bằng quả bóng rơi. (b) Trạm vũ trụ trên quỹ đạo (không theo tỉ lệ): trạm và nhà du hành cùng rơi về phía tâm Trái Đất. Hãy so sánh đường đi của quả bóng nhanh nhất ở (a) với quỹ đạo ở (b).
:::

Vì cân chỉ số không trên quỹ đạo, các nhà du hành không tự cân được. Thay vào đó, họ đo khối lượng bằng định luật 2, nhờ một lực kéo đã biết và gia tốc mà lực đó gây ra, @sec:snd-mass. Vì sao đường đi của trạm là đường tròn, và vật phải chuyển động nhanh bao nhiêu để ở trên đường tròn đó? Đây là những câu hỏi về chuyển động tròn và lực hấp dẫn. Tập S17, Dao động, chuyển động tròn và hấp dẫn, trả lời các câu hỏi này, và Chương 11 và 12 của Tập M1 cũng vậy.

::: check chk:wgt-lifts
1. Thang máy đi xuống và chậm dần tới khi dừng ở tầng trệt. Cân dưới chân hành khách chỉ nhiều hơn hay ít hơn trọng lượng? Cho biết hướng của gia tốc.
2. Tìm số chỉ của cân dưới chân người ở @ex:wgt-lift-60 khi thang máy đi xuống và nhanh dần với \qty{1.2}{m/s^2}.
3. Thang máy đi lên với tốc độ đều \qty{3}{m/s}. Một bạn cùng lớp nói rằng cân phải chỉ nhiều hơn trọng lượng, vì thang máy đi lên. @eq:wgt-lift nói gì?
4. Trong thang máy đang rơi, trọng lượng của người có bằng không không? Phản lực pháp tuyến của cân bằng bao nhiêu?
5. Lực hấp dẫn ở trạm vũ trụ bằng 88 phần trăm giá trị ở mặt đất. Vì sao cân trên trạm chỉ số không?
:::
