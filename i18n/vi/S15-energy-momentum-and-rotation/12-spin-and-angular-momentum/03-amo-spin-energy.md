---
title: Năng lượng của vòng xoay
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/03-amo-spin-energy.md
source_hash: "12868a52"
translator: agent
reviewed_by: ""
---

Ở @ex:amo-skater, vận động viên trượt băng khép tay lại, rồi quay nhanh gấp 3,5 lần, với cùng mômen động lượng. Không có gì bên ngoài đẩy vận động viên, và mặt băng hầu như không bám giữ giày. Mục này tìm động năng của vòng xoay trước và sau khi khép tay. Mục này cũng tìm xem phần năng lượng mới, nếu có, đến từ đâu.

## Động năng khi mômen động lượng không đổi

Vật quay quanh một trục cố định có động năng quay như ở @eq:moi-krot. Theo @eq:amo-l, vận tốc góc của vật là $\omega = L/I$. Thay biểu thức này vào @eq:moi-krot:
$$ K_\text{rot} = \frac{1}{2} I\omega^2 = \frac{1}{2} I \left(\frac{L}{I}\right)^2 = \frac{L^2}{2I} . $$ {#eq:amo-krot}
Ở đây $I$ và $L$ được lấy đối với cùng một trục.

Khi không có mômen lực tổng hợp từ bên ngoài, $L$ không đổi, theo @eq:amo-conservation. Khi đó tử số của phân số trong @eq:amo-krot không đổi, và chỉ có $I$ ở mẫu số thay đổi. Khi $I$ chỉ còn $1/n$ giá trị lúc đầu, $K_\text{rot}$ tăng gấp $n$ lần. Chẳng hạn, $I$ chỉ còn 1/3,5 thì $K_\text{rot}$ tăng gấp 3,5 lần. Vậy mômen động lượng được bảo toàn, nhưng động năng quay thì không. Chương 7 đã gặp một sự khác biệt cùng loại: trong va chạm mềm, động lượng không đổi, còn động năng bị mất đi, @sec:mom-sticky. Trong vòng xoay, động năng lại tăng thêm.

::: example ex:amo-skater-energy (Năng lượng của vận động viên trượt băng)
Vận động viên trượt băng ở @ex:amo-skater khép tay lại. Không có mômen lực tổng hợp từ bên ngoài đối với trục của vòng xoay. Tìm động năng quay khi dang tay và khi khép tay.

Dữ kiện: $I_1 = \qty{3.5}{kg m^2}$ và $I_2 = \qty{1.0}{kg m^2}$, các giá trị tròn ước lượng cho một vận động viên trượt băng; $L = \qty{22.0}{kg m^2/s}$, từ @ex:amo-skater.

Ước lượng: $\omega_1$ vào khoảng \qty{6}{rad/s}, nên $K_1$ vào khoảng $\frac{1}{2} \times 3{,}5 \times 6^2$, tức khoảng \qty{60}{J}. Với $L$ không đổi, $K_\text{rot}$ tăng gấp 3,5 lần, lên khoảng \qty{220}{J}.

*Khi dang tay.* Theo @eq:amo-krot,
$$ K_1 = \frac{L^2}{2 I_1} = \frac{(\qty{22.0}{kg m^2/s})^2}{2 \times \qty{3.5}{kg m^2}} = \qty{69.1}{J} . $$

*Khi khép tay.* Với cùng $L$,
$$ K_2 = \frac{L^2}{2 I_2} = \frac{(\qty{22.0}{kg m^2/s})^2}{2 \times \qty{1.0}{kg m^2}} = \qty{242}{J} . $$

*Phần tăng thêm.* Vận động viên được thêm $K_2 - K_1 = \qty{242}{J} - \qty{69.1}{J} = \qty{173}{J}$, và $K_2/K_1 = 3{,}50$.

Đơn vị: $(\mathrm{kg\,m^2/s})^2$ chia cho $\mathrm{kg\,m^2}$ cho $\mathrm{kg\,m^2/s^2}$, tức là $\mathrm{N\,m}$, hay $\mathrm{J}$, theo @eq:wrk-joule.

Kiểm tra: @eq:moi-krot với $\omega_2 = \qty{22.0}{rad/s}$ cũng cho $\frac{1}{2} \times \qty{1.0}{kg m^2} \times (\qty{22.0}{rad/s})^2 = \qty{242}{J}$. Tỉ số 3,50 bằng $I_1/I_2$. Nếu vận động viên giữ nguyên tư thế, $I$ và $K_\text{rot}$ sẽ không đổi.
:::

@fig:amo-skater đặt bốn đại lượng cạnh nhau. Hai thanh của $L$ dài bằng nhau, còn các thanh của $\omega$ và $K_\text{rot}$ dài ra gấp 3,5 lần. Trong hình động, bạn khép tay vào và dang tay ra, và $I$, $\omega$, $L$, $K_\text{rot}$ thay đổi theo.

::: figure fig:amo-skater {fig=s15-12-skater width=0.9 interactive=amo-skater}
Vận động viên trượt băng ở @ex:amo-skater-energy nhìn từ trên xuống, (a) khi dang tay và (b) khi khép tay. Dưới mỗi hình có các thanh $I$, $\omega$, $L$ và $K_\text{rot}$. Hãy nhìn các thanh của $L$: chúng như nhau. Thanh của $I$ chỉ còn 1/3,5, còn các thanh của $\omega$ và $K_\text{rot}$ dài ra gấp 3,5 lần.
:::

## Công của hai cánh tay

Phần \qty{173}{J} thêm vào đến từ đâu? Không có gì bên ngoài thực hiện công lên vận động viên, nên năng lượng phải đến từ bên trong cơ thể. Lực kéo của hai cánh tay là nội lực. Vì vậy nó không tạo ra mômen lực tổng hợp và không thể làm thay đổi $L$, @sec:amo-conservation. Tuy vậy, nội lực vẫn có thể thực hiện công, và công làm thay đổi động năng, theo @eq:kpe-work-energy.

Xét một bàn tay. Khi vận động viên xoay, bàn tay đi vòng trên một đường tròn. Cánh tay phải kéo bàn tay về phía trục để giữ nó trên đường tròn đó. Vận động viên cảm thấy lực kéo này như một sức giằng ở vai. Để khép tay vào, các cơ kéo mạnh hơn, và mỗi bàn tay vừa đi vòng vừa tiến vào trong. Đường đi của bàn tay trở thành một đường xoắn, @fig:amo-arms-work. Lúc này vận tốc của bàn tay có một thành phần hướng về trục, dọc theo lực kéo. Vì vậy góc giữa lực kéo và chuyển động nhỏ hơn 90°, và lực kéo thực hiện công dương, theo @eq:wrk-angle. Các cơ cung cấp công này từ năng lượng dự trữ trong cơ thể, và công đó trở thành phần động năng quay thêm vào.

::: figure fig:amo-arms-work {fig=s15-12-arms-work width=0.5}
Một bàn tay của vận động viên trượt băng nhìn từ trên xuống trong lúc cánh tay kéo nó vào, không theo tỉ lệ. Bàn tay đi vòng quanh trục và tiến vào trong theo một đường xoắn. Hãy nhìn góc giữa lực kéo của cánh tay, hướng về trục, và vận tốc $v$ của bàn tay: góc này nhỏ hơn 90°.
:::

Khi vận động viên dang tay ra lần nữa, mỗi bàn tay tiến ra ngoài trong lúc cánh tay vẫn kéo nó về phía trục. Lúc này góc giữa lực kéo và chuyển động lớn hơn 90°, nên lực kéo thực hiện công âm. Vận động viên giữ hai cánh tay lại khi chúng vung ra, và các cơ nhận năng lượng rồi biến nó thành nhiệt. Vòng xoay chậm lại, và $K_\text{rot}$ giảm dần về \qty{69.1}{J}.

Đây là câu trả lời cho phần Dự đoán ở phần mở đầu. Vận động viên được thêm động năng khi khép tay, \qty{173}{J} ở @ex:amo-skater-energy, nên năng lượng tăng gấp 3,5 lần. Mômen động lượng không đổi, vì lực kéo của hai cánh tay không tạo ra mômen lực từ bên ngoài. Động năng tăng, vì chính lực kéo đó thực hiện công dương, và các cơ cung cấp năng lượng này. Vậy mômen động lượng được bảo toàn không có nghĩa là động năng được bảo toàn.

::: check chk:amo-spin-energy
1. Một bánh xe có mômen động lượng \qty{2.0}{kg m^2/s} và mômen quán tính \qty{0.40}{kg m^2}. Tìm động năng quay của bánh xe.
2. Khi không có mômen lực từ bên ngoài, một vật thay đổi hình dạng, và mômen quán tính của vật giảm từ \qty{4.0}{kg m^2} xuống \qty{2.0}{kg m^2}. Động năng quay của vật thay đổi bao nhiêu lần?
3. Hai bánh xe có cùng mômen động lượng. Mômen quán tính của bánh xe A gấp đôi của bánh xe B. Bánh xe nào có động năng quay lớn hơn, và lớn gấp bao nhiêu lần?
4. Lực kéo của hai cánh tay không thể làm thay đổi mômen động lượng của vận động viên trượt băng. Nhưng lực đó làm thay đổi động năng. Giải thích vì sao.
5. Một vận động viên trượt băng đang khép tay có động năng quay \qty{100}{J}. Vận động viên dang tay ra, và mômen quán tính tăng gấp ba lần. Tìm động năng quay mới và công của lực kéo của hai cánh tay.
:::
