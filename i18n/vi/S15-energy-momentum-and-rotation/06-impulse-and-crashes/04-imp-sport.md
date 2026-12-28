---
title: Bắt và đánh bóng
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/04-imp-sport.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy tung một quả trứng sống cho bạn. Bạn nào giữ tay cứng đờ sẽ nhận về một quả trứng vỡ. Bạn nào kéo tay lùi lại cùng quả trứng thì có thể giữ trứng nguyên vẹn. Thể thao có rất nhiều động tác kiểu này. Trong mục này, định lí biến thiên động lượng giải thích ba động tác: bắt, tiếp đất và đánh bóng.

## Lùi tay khi bắt

Khi bàn tay bắt quả bóng hay quả trứng, độ biến thiên động lượng là cố định. Vật tới với động lượng $m v_\text{initial}$ và kết thúc ở trạng thái đứng yên. Vậy theo @eq:imp-theorem, xung lượng của bàn tay cũng cố định. Người bắt chỉ chọn được thời gian, và qua thời gian mà chọn được lực.

Bàn tay chọn thời gian bằng cách lùi lại cùng với vật. Giả sử bàn tay lùi một quãng $d$ trong khi vật chậm dần đều từ $v_\text{initial}$ về không. Khi đó đồ thị tốc độ theo thời gian là một tam giác, và diện tích tam giác là quãng đường, $d = \tfrac12 v_\text{initial} \Delta t$ (@sec:acc-area). Vậy thời gian dừng là
$$ \Delta t = \frac{2d}{v_\text{initial}} . $$ {#eq:imp-give}
Bàn tay lùi xa gấp mười lần thì lần dừng kéo dài gấp mười lần. Xung lượng giữ nguyên, nên lực trung bình nhỏ đi mười lần.

::: example ex:imp-egg (Bắt quả trứng)
Quả trứng \qty{0.060}{kg} bay ngang với tốc độ \qty{5.0}{m/s} vào bàn tay. Tìm thời gian dừng và lực trung bình của bàn tay lên quả trứng. Làm với hai trường hợp: tay lùi \qty{2}{cm} và tay lùi \qty{20}{cm}.

Dữ kiện: $m = \qty{0.060}{kg}$; $v_\text{initial} = \qty{5.0}{m/s}$, với chiều bay của quả trứng là chiều dương; $v_\text{final} = 0$; $d = \qty{0.02}{m}$ và \qty{0.20}{m}.

Ước lượng: động lượng là $0{,}06 \times 5 = \qty{0.3}{kg m/s}$. Khi đó dừng lại trong khoảng \qty{0.01}{s} cần lực khoảng \qty{30}{N}.

*Độ biến thiên động lượng.* $\Delta p = 0 - \qty{0.060}{kg} \times \qty{5.0}{m/s} = \qty{-0.30}{kg m/s}$.

*Tay lùi 2 cm.* Theo @eq:imp-give, $\Delta t = 2 \times \qty{0.02}{m} / \qty{5.0}{m/s} = \qty{0.0080}{s}$. Khi đó $F_\text{avg} = \Delta p / \Delta t = \qty{-0.30}{kg m/s} / \qty{0.0080}{s} = \qty{-37.5}{N}$, khoảng \qty{-38}{N}.

*Tay lùi 20 cm.* $\Delta t = 2 \times \qty{0.20}{m} / \qty{5.0}{m/s} = \qty{0.080}{s}$, và $F_\text{avg} = \qty{-3.75}{N}$, khoảng \qty{-3.8}{N}.

Đơn vị: kilôgam mét trên giây chia cho giây là kilôgam mét trên giây bình phương, tức niutơn.

Kiểm tra: trọng lượng của quả trứng là $\qty{0.060}{kg} \times \const{g} = \qty{0.589}{N}$. Bàn tay cứng đẩy với lực gấp khoảng 64 lần trọng lượng này, còn bàn tay mềm chỉ gấp khoảng 6 lần. Dấu trừ cho biết bàn tay đẩy ngược chiều chuyển động. Trọng lượng vuông góc với đường bay của quả trứng, nên không làm thay đổi động lượng dọc theo đường bay.
:::

::: figure fig:imp-catch {fig=s15-06-catch width=0.9 interactive=imp-catch}
Cú bắt, với chiều bay của quả trứng là chiều dương. (a) Quả trứng gặp bàn tay khum, và bàn tay lùi một quãng $d$ cùng quả trứng, tới vị trí bàn tay nét đứt. Lực đẩy của bàn tay lên quả trứng ngược chiều chuyển động. (b) Tốc độ của quả trứng theo thời gian, khi tay lùi \qty{2}{cm} và khi tay lùi \qty{20}{cm}. Diện tích mỗi tam giác bằng quãng tay lùi tương ứng.
:::

Trong hình động của @fig:imp-catch, bạn đặt quãng $d$ mà bàn tay lùi lại, và thời gian cùng lực thay đổi theo.

## Gập gối khi tiếp đất

Cú nhảy từ trên tường xuống kết thúc bằng một lần dừng trên mặt đất. Người \qty{60}{kg} rơi từ độ cao $h = \qty{1.0}{m}$ chạm đất với tốc độ $v = \sqrt{2 g h} = \qty{4.43}{m/s}$ (@eq:cen-conservation). Lấy chiều hướng lên làm chiều dương. Khi đó động lượng trước lần dừng là $\qty{60}{kg} \times (\qty{-4.43}{m/s}) = \qty{-266}{kg m/s}$.

Đôi chân quyết định quãng đường dừng, @fig:imp-landing. Với chân thẳng, cơ thể dừng lại trong khoảng \qty{1}{cm}, còn khi gập gối thì trong khoảng \qty{0.3}{m}. Đây là các giá trị điển hình, và lần tiếp đất thật khác nhau ở mỗi người. Theo @eq:imp-give, lần dừng kéo dài \qty{4.5}{ms} khi chân thẳng và \qty{0.135}{s} khi gập gối. Hợp lực trung bình là $\Delta p / \Delta t$, nên bằng \qty{58.9}{kN} khi chân thẳng và \qty{1.96}{kN} khi gập gối, cả hai đều hướng lên.

::: figure fig:imp-landing {fig=s15-06-landing width=1}
Người tiếp đất sau cú nhảy, với chiều dương hướng lên. (a) Với chân thẳng, hông dừng lại trong khoảng \qty{1}{cm}. (b) Khi gập gối, hông hạ xuống một quãng $d$ khoảng \qty{0.3}{m} so với đường nét đứt. Mũi tên ở gót chân là lực đẩy của mặt đất lên người, không theo tỉ lệ.
:::

Hợp lực không phải là lực của mặt đất. Mặt đất đẩy bàn chân lên, còn trọng lượng \qty{589}{N} kéo xuống. Vậy lực đẩy của mặt đất bằng hợp lực cộng với trọng lượng. Lực đó là \qty{59.4}{kN} khi chân thẳng và \qty{2.55}{kN} khi gập gối, tức khoảng 100 lần trọng lượng cơ thể so với khoảng 4 lần. Gập gối làm lực đẩy của mặt đất nhỏ đi hơn 20 lần.

## Đánh bóng

Cây gậy hay cây vợt dùng cùng định luật đó theo chiều ngược lại. Nó phải cho quả bóng độ biến thiên động lượng lớn, trong khi thời gian tiếp xúc rất ngắn. Thời gian tiếp xúc chủ yếu do độ cứng của quả bóng và cây gậy quyết định, không phải do cú vung. Trong một thí nghiệm của Rod Cross, quả bóng chày nằm trên gậy khoảng \qty{1.5}{ms} [@cross1998]. Quả bóng quần vợt nằm lâu hơn trên lưới vợt mềm, khoảng \qty{4.0}{ms} như ở @ex:imp-racket.

Trong \qty{1.5}{ms}, cây gậy chuyển động với tốc độ điển hình \qty{30}{m/s} chỉ đi được \qty{4.5}{cm}. Chấn động của cú đánh mất khoảng \qty{1}{ms} để truyền dọc cây gậy tới bàn tay [@cross1998]. Vậy phần lớn thời gian tiếp xúc đã qua trước khi bàn tay cảm thấy quả bóng.

Vậy vì sao huấn luyện viên lại yêu cầu vung theo (đánh theo đà) thật dài? Người chơi định dừng gậy ngay ở quả bóng sẽ bắt đầu làm gậy chậm lại trước cú đánh. Cú vung theo trọn vẹn giữ gậy ở tốc độ tối đa trong suốt thời gian tiếp xúc. Nó không làm thời gian tiếp xúc dài hơn bao nhiêu. Nó làm gậy nhanh hơn ngay lúc đánh, nên quả bóng nhận độ biến thiên động lượng lớn hơn.

::: check chk:imp-sport
1. Bàn tay bắt quả bóng \qty{0.40}{kg} đang chuyển động với tốc độ \qty{10}{m/s}. Bàn tay lùi \qty{0.25}{m} trong khi quả bóng chậm dần đều. Tìm thời gian dừng.
2. Tìm lực trung bình của bàn tay lên quả bóng ở câu 1. Lấy chiều chuyển động của quả bóng làm chiều dương.
3. Thủ môn để tay lùi theo quả bóng. Dùng xung lượng để giải thích vì sao quả bóng làm tay đau ít hơn.
4. Học sinh \qty{50}{kg} tiếp đất với tốc độ \qty{4.0}{m/s} và dừng lại trong \qty{0.20}{s}. Lấy chiều hướng lên làm chiều dương. Tìm hợp lực trung bình lên học sinh và lực đẩy của mặt đất.
5. Động tác vung theo dài có làm thời gian tiếp xúc giữa gậy và bóng dài hơn nhiều không? Nêu lí do.
:::
