---
title: Kiểm tra cột mốc
source: content/S15-energy-momentum-and-rotation/99-back/04-s15-milestone-check.md
source_hash: "0a331ebf"
translator: agent
reviewed_by: ""
---

Cột mốc của cuốn sách này là một lựa chọn. Trước khi giải một bài toán cơ học, bạn chọn giữa lực, năng lượng, động lượng và mômen lực, và nói rõ vì sao. @sec:cen-choosing đã đặt câu hỏi này lần đầu, cho lực và năng lượng. Trang này cho ba bài toán, một bài về năng lượng, một bài về động lượng và một bài về mômen động lượng. Mỗi lời giải bắt đầu bằng lựa chọn và lí do của nó, và kết thúc bằng phép kiểm tra xem lựa chọn kia sẽ cho kết quả gì. Hãy tự chọn trên giấy trước khi đọc lựa chọn trong lời giải. Nếu một bước khó, hãy đọc lại mục ghi trong ngoặc.

Ba câu hỏi quyết định lựa chọn. Bài toán hỏi một khoảng thời gian, hay chỉ hỏi tốc độ ở một vị trí? Bạn biết các lực ở mọi thời điểm, hay chỉ lúc đầu và lúc cuối? Và với hệ mà bạn chọn, đại lượng nào giữ nguyên, với điều kiện nào?

## Tốc độ sau một máng trượt cong

::: example ex:s15-ms-slide (Máng trượt nước cong)
Một bạn nhỏ có khối lượng \qty{25}{kg} bắt đầu trượt xuống một máng trượt nước cong với tốc độ \qty{1.0}{m/s}. Chân máng trượt thấp hơn đỉnh \qty{3.2}{m}. Nước làm ma sát nhỏ đến mức có thể bỏ qua. Tìm tốc độ của bạn nhỏ ở chân máng trượt.

*Lựa chọn.* Năng lượng. Máng trượt cong, nên phản lực pháp tuyến thay đổi cả độ lớn lẫn hướng trên suốt đường trượt. Nếu dùng lực, bạn sẽ cần hình dạng của máng trượt ở mọi điểm, mà bài toán không cho. Năng lượng chỉ cần độ biến thiên độ cao. Phản lực pháp tuyến không sinh công, vì nó luôn vuông góc với chuyển động. Vậy với hệ gồm bạn nhỏ và Trái Đất, khi không có ma sát, cơ năng giữ nguyên (@sec:cen-mechanical-energy).

Dữ kiện: $m = \qty{25}{kg}$; $v_0 = \qty{1.0}{m/s}$; $h = \qty{3.2}{m}$; $g = \const{g}$.

Ước lượng: lấy \qty{10}{m/s^2} cho gia tốc trọng trường và \qty{3}{m} cho độ cao hạ xuống. Hai lần tích của chúng là \qty{60}{m^2/s^2}, và tốc độ ban đầu thêm vào rất ít, nên tốc độ ở chân máng trượt khoảng \qty{8}{m/s}.

*Năng lượng.* Động năng ở chân máng trượt bằng động năng ở đỉnh cộng với phần thế năng trọng trường bị giảm: $\tfrac12 m v^2 = \tfrac12 m v_0^2 + m g h$. Khối lượng bị triệt tiêu, nên
$$ v = \sqrt{v_0^2 + 2 g h} = \sqrt{(\qty{1.0}{m/s})^2 + 2 \times \const{g} \times \qty{3.2}{m}} = \sqrt{\qty{63.784}{m^2/s^2}} = \qty{7.9865}{m/s} \approx \qty{8.0}{m/s} . $$

Đơn vị: $\mathrm{m/s^2}$ nhân với mét là $\mathrm{m^2/s^2}$, và căn bậc hai của nó là tốc độ tính bằng m/s.

Kiểm tra: kết quả gần với ước lượng. Trên máng trượt khô, cũng bạn nhỏ đó chỉ đạt \qty{6.0}{m/s}. Khi đó năng lượng ở đỉnh, $\qty{12.5}{J} + \qty{784.8}{J} = \qty{797.3}{J}$, lớn hơn động năng ở chân máng trượt, \qty{450}{J}. Ma sát đã biến phần chênh lệch, \qty{347.3}{J} hay khoảng \qty{350}{J}, thành nhiệt năng $E_\text{th}$ (@sec:cen-friction). Nếu dùng lực, bạn không tìm được tốc độ nào trong hai tốc độ đó khi không biết hình dạng của máng trượt.
:::

## Tốc độ sau một va chạm

::: example ex:s15-ms-carts (Hai xe lăn dính vào nhau)
Một xe lăn \qty{3.0}{kg} chạy với tốc độ \qty{4.0}{m/s} trên đường ray nằm ngang và đâm vào một xe lăn \qty{2.0}{kg} đang đứng yên. Hai xe dính vào nhau. Ma sát nhỏ đến mức có thể bỏ qua. Tìm tốc độ của hai xe ngay sau va chạm, và phần động năng mà va chạm biến thành các dạng khác.

*Lựa chọn.* Động lượng. Lực giữa hai xe chỉ kéo dài vài mili giây, thay đổi liên tục, và không ai biết nó. Động lượng không cần đến lực này. Lấy hai xe làm hệ. Theo định luật 3 Newton, các lực mà hai xe tác dụng lên nhau bằng nhau và ngược chiều, nên chúng triệt tiêu trong tổng. Trọng lượng và phản lực pháp tuyến cân bằng, còn ma sát nhỏ đến mức có thể bỏ qua. Khi tổng các ngoại lực bằng không, động lượng tổng giữ nguyên (@sec:mom-sticky). Năng lượng là lựa chọn sai để tìm tốc độ: khi các vật dính vào nhau, động năng không giữ nguyên.

Dữ kiện: $m_1 = \qty{3.0}{kg}$; $v_1 = \qty{4.0}{m/s}$; $m_2 = \qty{2.0}{kg}$; $v_2 = 0$. Lấy chiều chuyển động ban đầu làm chiều dương.

Ước lượng: cùng một động lượng được chia cho \qty{5}{kg} thay vì \qty{3}{kg}, nên tốc độ bằng ba phần năm của \qty{4}{m/s}, tức hơn \qty{2}{m/s} một chút.

*Động lượng.* Trước va chạm, $p = m_1 v_1 = \qty{3.0}{kg} \times \qty{4.0}{m/s} = \qty{12}{kg m/s}$. Sau va chạm, hai xe chuyển động cùng nhau, nên
$$ v = \frac{m_1 v_1}{m_1 + m_2} = \frac{\qty{12}{kg m/s}}{\qty{5.0}{kg}} = \qty{2.4}{m/s} . $$

*Năng lượng.* Trước va chạm, $K = \tfrac12 \times \qty{3.0}{kg} \times (\qty{4.0}{m/s})^2 = \qty{24}{J}$. Sau va chạm, $K = \tfrac12 \times \qty{5.0}{kg} \times (\qty{2.4}{m/s})^2 = \qty{14.4}{J}$. Vậy va chạm biến \qty{9.6}{J}, tức hai phần năm động năng, thành nhiệt năng, âm thanh và công làm bẹp các miếng dính.

Đơn vị: kg m/s chia cho kg là m/s, và kg nhân với $\mathrm{m^2/s^2}$ là J.

Kiểm tra: tốc độ sau va chạm nằm giữa không và \qty{4.0}{m/s}, và hai xe tiếp tục đi theo chiều ban đầu. Bây giờ hãy thử dùng năng lượng để tìm tốc độ. Nếu động năng vẫn là \qty{24}{J}, hai xe sẽ chuyển động với tốc độ $\sqrt{2 \times \qty{24}{J}/\qty{5.0}{kg}} = \qty{3.10}{m/s}$. Khi đó động lượng của chúng sẽ là \qty{15.5}{kg m/s}, lớn hơn \qty{12}{kg m/s} mà chúng đã có. Không có ngoại lực nào cho chúng phần thêm đó, nên đáp số theo năng lượng là sai.
:::

## Vòng xoay nhanh dần

::: example ex:s15-ms-chair (Khép tay trên ghế xoay)
Một học sinh ngồi trên ghế xoay, mỗi tay cầm một chai nước, hai tay dang ra. Một người giúp làm ghế quay với \qty{2.0}{rad/s}, tức khoảng \qty{3.1}{s} một vòng, rồi lùi ra. Mômen quán tính của học sinh, hai chai và ghế đối với trục là \qty{3.6}{kg m^2}. Học sinh khép tay vào, và mômen quán tính giảm xuống \qty{2.4}{kg m^2}. Tìm vận tốc góc mới.

*Lựa chọn.* Mômen động lượng. Hai cánh tay kéo hai chai vào bằng những lực thay đổi trong khi chai chuyển động, và không ai biết các lực đó. Các lực này nằm bên trong hệ gồm học sinh, hai chai và ghế, nên chúng không thể làm thay đổi mômen động lượng của hệ. Ổ trục của ghế quay tự do, nên các ngoại lực không có mômen đối với trục. Khi mômen lực tổng hợp từ bên ngoài bằng không, mômen động lượng đối với trục giữ nguyên (@sec:amo-conservation). Năng lượng là lựa chọn sai: cơ bắp của hai cánh tay sinh công, nên động năng tăng.

Dữ kiện: $I_1 = \qty{3.6}{kg m^2}$; $\omega_1 = \qty{2.0}{rad/s}$; $I_2 = \qty{2.4}{kg m^2}$. Lấy chiều quay làm chiều dương.

Ước lượng: mômen quán tính chỉ còn hai phần ba, nên vận tốc góc tăng thêm một nửa, lên khoảng \qty{3}{rad/s}.

*Mômen động lượng.* Lúc đầu, $L = I_1 \omega_1 = \qty{3.6}{kg m^2} \times \qty{2.0}{rad/s} = \qty{7.2}{kg m^2/s}$. Lúc sau, $I_2 \omega_2 = L$, nên
$$ \omega_2 = \frac{I_1 \omega_1}{I_2} = \frac{\qty{7.2}{kg m^2/s}}{\qty{2.4}{kg m^2}} = \qty{3.0}{rad/s} . $$
Tức là một vòng trong $2\pi/\qty{3.0}{rad/s} = \qty{2.09}{s}$, chậm hơn một chút so với giới hạn một vòng trong \qty{2}{s} của các quy tắc an toàn.

Đơn vị: $\mathrm{kg\,m^2/s}$ chia cho $\mathrm{kg\,m^2}$ là $\mathrm{s^{-1}}$, đơn vị của rad/s.

Kiểm tra: kết quả đúng bằng ước lượng. Động năng tăng từ $\tfrac12 \times \qty{3.6}{kg m^2} \times (\qty{2.0}{rad/s})^2 = \qty{7.2}{J}$ lên $\tfrac12 \times \qty{2.4}{kg m^2} \times (\qty{3.0}{rad/s})^2 = \qty{10.8}{J}$. Hai cánh tay cung cấp \qty{3.6}{J} này khi kéo hai chai vào, ngược với xu hướng tiếp tục chuyển động thẳng của chai (@sec:amo-spin-energy). Nếu bạn giữ động năng ở \qty{7.2}{J}, bạn chỉ được \qty{2.45}{rad/s}, và mômen động lượng sẽ giảm khi không có mômen lực nào từ bên ngoài.
:::

## Tự kiểm tra

Với mỗi bài toán, hãy chọn lực, năng lượng, động lượng hay mômen lực, và nói vì sao. Đừng giải bài toán.

1. Một hòn đá được ném từ vách đá với tốc độ \qty{12}{m/s}, theo một góc chếch lên trên phương ngang, và rơi xuống mặt biển thấp hơn \qty{20}{m}. Tìm tốc độ của hòn đá khi chạm mặt nước.
2. Một vận động viên trượt băng đẩy vào tường rồi lướt trên mặt băng. Tìm thời gian cho đến khi người đó dừng lại.
3. Một bạn gái đi giày trượt băng ném một quả bóng nặng về phía trước khi đang đứng yên trên mặt băng. Tìm tốc độ của bạn ấy sau cú ném.
4. Một người thợ sơn đứng trên tấm ván đặt trên hai giá đỡ. Tìm lực của mỗi giá đỡ lên tấm ván.

Đáp án. 1. Năng lượng: bài toán hỏi tốc độ ở một độ cao, góc ném không ảnh hưởng, và lực cản nhỏ. 2. Lực: bài toán hỏi thời gian, nên bạn cần gia tốc từ lực ma sát và định luật 2 Newton. Năng lượng cho quãng đường đến khi dừng, nhưng không cho thời gian. 3. Động lượng: lực đẩy giữa bạn gái và quả bóng không biết được, nhưng nó nằm bên trong hệ, và mặt băng nhẵn. 4. Mômen lực và lực: tấm ván đứng yên, nên các mômen lực đối với một trục bất kì cân bằng, và các lực cũng vậy. Lấy mômen lực đối với một giá đỡ, khi đó lực của giá đỡ kia là ẩn số duy nhất.
