---
title: Sự bảo toàn
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/02-amo-conservation.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Vận động viên nhảy cầu rời ván nhún, thân thẳng và quay chậm. Trên không, vận động viên kéo hai đầu gối lên sát ngực và quay hai, ba vòng trong chớp mắt. Rồi vận động viên duỗi người ra và lao xuống nước thẳng người, gần như không còn quay. Trên không, nếu bỏ qua không khí, ngoại lực duy nhất là trọng lượng. Trọng lượng đặt tại trọng tâm, cũng là khối tâm, @sec:cmo-balance. Vậy nó không gây ra mômen lực nào đối với trục đi qua điểm đó. Làm sao một vật đang ở trên không lại thay đổi được tốc độ quay của mình?

## Khi không có mômen lực từ bên ngoài

Xét một hệ vật, như Chương 7 đã làm với động lượng. Các phần của hệ đẩy và kéo nhau bằng nội lực, @sec:trd-systems. Theo định luật 3 Newton, hai phần tác dụng lên nhau hai lực bằng nhau, ngược chiều và cùng nằm trên một đường thẳng. Hai lực này có cùng cánh tay đòn đối với mọi trục, nên mômen của chúng bằng nhau và ngược chiều. Mọi mômen lực giữa các phần của hệ cộng lại bằng không. Vậy theo @eq:amo-torque, chỉ mômen lực từ bên ngoài mới làm thay đổi được mômen động lượng tổng của hệ.

Khi không có mômen lực tổng hợp từ bên ngoài đối với một trục, $\Delta L = 0$. Đó là sự **bảo toàn mômen động lượng** [@urone2022, Section 10.5; @ling2016, Section 11.3]. Khi không có mômen lực tổng hợp từ bên ngoài tác dụng lên hệ đối với một trục, mômen động lượng của hệ đối với trục đó giữ không đổi. Vật thay đổi mômen quán tính từ $I_1$ thành $I_2$ thì thay đổi vận tốc góc từ $\omega_1$ thành $\omega_2$, với
$$ I_1\omega_1 = I_2\omega_2 \qquad \text{(không có mômen lực tổng hợp từ bên ngoài)} . $$ {#eq:amo-conservation}
Định luật này đứng cạnh định luật bảo toàn động lượng ở Chương 7, @eq:mom-conservation. Hệ kín giữ nguyên động lượng, còn hệ không chịu mômen lực tổng hợp từ bên ngoài giữ nguyên mômen động lượng.

Định luật vẫn đúng khi vật thay đổi hình dạng. Lực kéo hai tay của vận động viên trượt băng vào trong và lực co gối của vận động viên nhảy cầu đều là nội lực. Chúng có thể làm thay đổi $I$, nhưng không thể làm thay đổi $L$. Khi $I$ giảm, $\omega$ tăng lên gấp đúng $I_1/I_2$ lần, nên tích giữ nguyên. Điều này trả lời câu hỏi của chương. Khi khép tay, khối lượng của hai tay ở gần trục hơn, nên mômen quán tính của vận động viên nhỏ hơn. Mômen động lượng giữ nguyên, nên vận tốc góc lớn hơn.

Vòng xoay cũng không cần lực đẩy để duy trì. Khi không có mômen lực từ bên ngoài, vòng xoay giữ nguyên mômen động lượng, như đĩa khúc côn cầu không chịu ngoại lực giữ nguyên động lượng. Chỉ mômen lực từ bên ngoài, như ma sát của mặt băng, mới làm vòng xoay chậm lại được.

## Vận động viên trượt băng

::: example ex:amo-skater (Vận động viên trượt băng khép tay)
Vận động viên trượt băng xoay trên một lưỡi giày với hai tay dang ra, rồi khép tay vào ngực. Nhìn từ trên xuống, vận động viên quay ngược chiều kim đồng hồ, và không có mômen lực tổng hợp từ bên ngoài đối với trục của vòng xoay. Tìm vận tốc góc khi khép tay. Các số là giá trị làm tròn cho một vận động viên, chỉ là ước lượng.

Dữ kiện: mômen quán tính \qty{3.5}{kg m^2} khi dang tay và \qty{1.0}{kg m^2} khi khép tay; lúc đầu quay 1,00 vòng mỗi giây.

Ước lượng: mômen quán tính chỉ còn 1/3,5 giá trị lúc đầu, nên vận tốc góc tăng lên gấp khoảng 3,5 lần. Vận động viên chuyển từ 1 vòng lên khoảng 3,5 vòng mỗi giây.

*Lúc đầu.* Một vòng mỗi giây là $\omega_1 = 2\pi \times 1{,}00 = \qty{6.28}{rad/s}$, @eq:rot-period. Theo @eq:amo-l,
$$ L = I_1\omega_1 = \qty{3.5}{kg m^2} \times \qty{6.28}{rad/s} = \qty{22.0}{kg m^2/s} . $$

*Khi khép tay.* Theo @eq:amo-conservation, $L$ giữ nguyên:
$$ \omega_2 = \frac{L}{I_2} = \frac{\qty{22.0}{kg m^2/s}}{\qty{1.0}{kg m^2}} = \qty{22.0}{rad/s} , $$
tức $22{,}0/(2\pi) = 3{,}50$ vòng mỗi giây.

Đơn vị: $\mathrm{kg\,m^2/s}$ chia cho $\mathrm{kg\,m^2}$ cho $\mathrm{1/s}$, tức rad/s khi góc tính bằng radian.

Kiểm tra: $\omega_2/\omega_1 = 22{,}0/6{,}28 = 3{,}50$, bằng $I_1/I_2 = 3{,}5/1{,}0$. Nếu vận động viên giữ nguyên tư thế thì $I_2 = I_1$, và tốc độ quay không đổi. Mômen quán tính không thể giảm về không, vì cơ thể có bề rộng, nên tốc độ quay không thể tăng mãi.
:::

::: figure fig:amo-skater-curve {fig=s15-12-skater-curve width=0.7}
Vận tốc góc của vận động viên ở @ex:amo-skater theo mômen quán tính, với mômen động lượng cố định ở \qty{22.0}{kg m^2/s}. Hãy nhìn điểm di chuyển dọc theo đường cong khi khép tay: $I$ giảm, $\omega$ tăng, còn tích của chúng giữ nguyên.
:::

Mọi điểm trên đường cong ở @fig:amo-skater-curve có cùng tích $I\omega$. Vận động viên dang tay ra thì đi ngược lên đường cong và lại chậm đi. Vận động viên có thể lặp lại điều này nhiều lần trong một vòng xoay.

Trên mặt băng, điều kiện này được thoả mãn tới mức nào? Ma sát của mặt băng lên lưỡi giày nhỏ, và đặt gần trục [@urone2022, Section 10.5]. Không khí cũng ép lên cơ thể khi vận động viên quay. Cả hai gây ra một mômen lực nhỏ từ bên ngoài, ngược chiều quay. Mômen lực này chỉ làm $L$ thay đổi chút ít trong lúc khép tay ngắn ngủi, nên @eq:amo-conservation dùng tốt cho lúc khép tay. Tuy vậy, qua nhiều vòng, cùng mômen lực nhỏ đó lấy dần mômen động lượng đi, và vòng xoay chậm dần rồi dừng.

## Vận động viên nhảy cầu và con mèo

Vận động viên nhảy cầu ở phần mở đầu dùng cùng định luật đó, @fig:amo-diver. Trên không, trọng lượng không gây ra mômen lực đối với khối tâm, nên mômen động lượng của vận động viên giữ nguyên. Một ước lượng thô với các giá trị làm tròn cho thấy độ lớn của hiệu ứng. Lấy vận động viên \qty{60}{kg}, cao \qty{1.7}{m}. Ở tư thế duỗi thẳng, thân thẳng, hãy coi vận động viên là một thanh mỏng quay quanh trung điểm. Gọi chiều dài thanh là $\ell$, vì giờ đây $L$ là mômen động lượng. Theo @tbl:moi-shapes, $I = \frac{1}{12} m \ell^2 = \frac{1}{12} \times \qty{60}{kg} \times (\qty{1.7}{m})^2 \approx \qty{14}{kg m^2}$. Ở tư thế bó gối, hãy coi vận động viên là một quả cầu đặc bán kính \qty{0.38}{m}, cỡ thân người khi bó gối. Khi đó $I = \frac{2}{5} m r^2 \approx \qty{3.5}{kg m^2}$. Tư thế bó gối làm $I$ chỉ còn khoảng 1/4, nên vận động viên quay nhanh gấp khoảng bốn lần. Tốc độ quay \qty{2}{rad/s} ở tư thế duỗi thẳng trở thành khoảng \qty{8}{rad/s}, hơn một vòng mỗi giây. Trước khi chạm nước, vận động viên duỗi người ra, $I$ lại tăng, và chuyển động quay chậm lại.

::: figure fig:amo-diver {fig=s15-12-diver width=0.85}
Vận động viên nhảy cầu trên không, với trục quay đi qua giữa thân. (a) Ở tư thế duỗi thẳng, phần lớn khối lượng ở xa trục quay. (b) Ở tư thế bó gối, khối lượng ở gần trục quay. Mỗi mũi tên cong cho biết góc quay được trong cùng một khoảng thời gian ngắn. Hãy nhìn xem ở tư thế bó gối, vận động viên quay được xa hơn bao nhiêu.
:::

Con mèo rơi ngửa cho thấy định luật này ở một dạng đáng ngạc nhiên. Lúc đầu mèo không quay, nên $L = 0$ đối với trục dọc theo thân mèo. Không có gì bên ngoài gây ra mômen lực đối với trục đó, nhưng mèo vẫn tiếp đất bằng bốn chân. Mèo không nhận thêm chút mômen động lượng nào: $L$ bằng không lúc đầu, trong lúc rơi và lúc cuối. Mèo uốn người ở giữa và xoay hai nửa thân theo hai chiều ngược nhau. Trước hết mèo co hai chân trước vào, làm $I$ của nửa thân trước nhỏ. Cùng lúc đó mèo duỗi hai chân sau ra, làm $I$ của nửa thân sau lớn. Nửa thân trước quay được một góc lớn, còn nửa thân sau quay một góc nhỏ theo chiều ngược lại. Hai mômen động lượng có độ lớn bằng nhau và ngược dấu, nên cộng lại bằng không. Sau đó mèo duỗi hai chân trước và co hai chân sau, và nửa thân sau quay theo. Cuối cùng, cả hai nửa thân đều quay bụng xuống dưới, và mômen động lượng tổng vẫn bằng không.

::: check chk:amo-conservation
1. Một vật có mômen quán tính \qty{2.0}{kg m^2} quay với \qty{4.0}{rad/s}. Không có mômen lực từ bên ngoài, vật thay đổi hình dạng, và mômen quán tính giảm còn \qty{0.80}{kg m^2}. Tìm vận tốc góc mới của vật.
2. Đĩa có $I = \qty{0.030}{kg m^2}$ quay với \qty{12}{rad/s} trên một trục không ma sát. Đĩa thứ hai có $I = \qty{0.010}{kg m^2}$, đang đứng yên, rơi xuống đĩa thứ nhất trên cùng trục, và hai đĩa quay cùng nhau. Tìm vận tốc góc của hai đĩa.
3. Vận động viên trượt băng xoay với hai tay khép và giữ nguyên tư thế đó. Cho biết vì sao vòng xoay vẫn chậm dần rồi dừng sau nhiều vòng.
4. Ở tư thế bó gối, vận động viên nhảy cầu làm mômen quán tính chỉ còn 1/3. Tìm xem vận tốc góc thay đổi bao nhiêu lần, và nêu điều kiện bạn dùng.
5. Con mèo rơi ngửa, lúc đầu không quay, và tiếp đất bằng bốn chân. Cho biết mômen động lượng của mèo lúc tiếp đất, và cho biết mèo đã quay người bằng cách nào.
:::
