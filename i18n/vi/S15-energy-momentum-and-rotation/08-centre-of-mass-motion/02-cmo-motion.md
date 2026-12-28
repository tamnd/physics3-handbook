---
title: Chuyển động của khối tâm
source: content/S15-energy-momentum-and-rotation/08-centre-of-mass-motion/02-cmo-motion.md
source_hash: "97f7921c"
translator: agent
reviewed_by: ""
---

Hãy quan sát vận động viên thể dục dụng cụ thực hiện cú lộn nhào. Tay cô vung lên, đầu gối co sát ngực, và đầu cô quay một vòng. Thế nhưng có một điểm chuyển động theo một cung trơn, như quả bóng được ném. Điểm đó là khối tâm của cô, và mục này cho thấy vì sao chuyển động của nó đơn giản như vậy.

## Các nội lực triệt tiêu nhau

Xét một hệ gồm nhiều vật, chẳng hạn hai người trượt băng trên mặt băng. Lực do một phần khác của hệ tác dụng là nội lực, còn lực từ bên ngoài là ngoại lực, như ở @sec:mom-two-carts. Theo định luật 3 Newton, @sec:trd-third-law, mỗi nội lực có lực cùng cặp nằm trong hệ, cùng độ lớn và ngược chiều. Vì vậy, khi cộng các lực tác dụng lên mọi phần của hệ, các nội lực triệt tiêu nhau từng cặp, như ở @sec:trd-systems.

Bây giờ viết định luật 2 Newton, @eq:snd-second-law, cho từng phần rồi cộng lại: $m_1 a_1 + m_2 a_2 + \dots$ bằng tổng các ngoại lực. Khối tâm là trung bình có trọng số của các vị trí, @eq:cmo-line. Trung bình này thay đổi với cùng các trọng số như các vị trí, nên vế trái bằng $M a_\text{cm}$, với $M$ là tổng khối lượng:
$$ M a_\text{cm} = F_\text{net} , $$ {#eq:cmo-motion}
trong đó $F_\text{net}$ là tổng các ngoại lực tác dụng lên hệ. Đây là quy tắc cho **chuyển động của khối tâm**. Khối tâm chuyển động như một vật khối lượng $M$ chỉ chịu tác dụng của các ngoại lực. Các phần của hệ thì có thể chuyển động theo bất kì cách nào. Trong mặt phẳng, quy tắc này đúng cho từng phương, @eq:cmo-plane.

Các vận tốc cũng theo cùng trung bình có trọng số đó, $v_\text{cm} = (m_1 v_1 + m_2 v_2 + \dots)/M$. Nhân với $M$, tử số chính là động lượng tổng:
$$ p_\text{total} = M v_\text{cm} . $$ {#eq:cmo-momentum}
Trong hệ kín, tổng các ngoại lực bằng không, nên $v_\text{cm}$ giữ nguyên. Đó chính là định luật bảo toàn động lượng, @eq:mom-conservation, nhìn từ một điểm.

::: example ex:cmo-skaters (Hai người trượt băng đẩy nhau)
Hai người trượt băng đứng yên trên mặt băng trơn, áp lòng bàn tay vào nhau, @fig:cmo-skaters. Họ đẩy nhau, và người thứ hai chuyển động ra xa với tốc độ \qty{1.1}{m/s}. Tìm vận tốc của người thứ nhất và của khối tâm. Chiều dương hướng sang phải.

Dữ kiện: $m_1 = \qty{55}{kg}$; $m_2 = \qty{45}{kg}$; $v_2' = \qty{1.1}{m/s}$; lúc đầu cả hai đứng yên.

Ước lượng: người thứ nhất nặng hơn, nên cô chuyển động sang trái với tốc độ nhỏ hơn \qty{1.1}{m/s}.

*Người thứ nhất.* Lực đẩy là nội lực, và mặt băng trơn không có ma sát dọc theo mặt băng, nên hệ là hệ kín. Theo @eq:mom-recoil,
$$ v_1' = -\frac{m_2}{m_1} v_2' = \qty{-0.90}{m/s} . $$

*Khối tâm.* Với $M = m_1 + m_2 = \qty{100}{kg}$, @eq:cmo-momentum cho
$$ v_\text{cm} = \frac{m_1 v_1' + m_2 v_2'}{M} = \frac{\qty{-49.5}{kg m/s} + \qty{49.5}{kg m/s}}{\qty{100}{kg}} = 0 , $$
bằng giá trị trước khi đẩy.

Đơn vị: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$.

Kiểm tra: sau \qty{2.0}{s}, hai người đã đi được \qty{1.80}{m} sang trái và \qty{2.20}{m} sang phải. Cả $\qty{55}{kg} \times \qty{1.80}{m}$ và $\qty{45}{kg} \times \qty{2.20}{m}$ đều bằng \qty{99}{kg m}, nên khối tâm vẫn đứng yên tại chỗ. Nếu khối lượng bằng nhau, hai người sẽ có tốc độ bằng nhau.
:::

::: figure fig:cmo-skaters {fig=s15-08-skaters width=1}
Hai người trượt băng của @ex:cmo-skaters (a) trước khi đẩy và (b) \qty{2.0}{s} sau khi đẩy, vẽ cùng tỉ lệ. Hãy nhìn khối tâm, vẫn nằm trên đường nét đứt, và hai mũi tên động lượng dài bằng nhau.
:::

## Vật rơi tự do

Khi vận động viên rời sàn, trọng lượng là ngoại lực duy nhất tác dụng lên cô, nếu bỏ qua lực cản của không khí. Trọng lượng của cả cơ thể là $M g$, @eq:wgt-weight, nên @eq:cmo-motion cho $a_\text{cm} = g$, hướng thẳng xuống. Đó là gia tốc của một quả bóng được ném. Vậy khối tâm của cô đi theo parabol của vật ném, @sec:tdm-independent, do cú bật nhảy quyết định, @eq:fan-launch-xy. Tư thế bó gối, cú xoay người và cú vung tay là các chuyển động bên trong. Chúng làm thay đổi cách cơ thể quay quanh khối tâm, nhưng không làm thay đổi parabol, @fig:cmo-gymnast. Khối tâm của vận động viên thể dục dụng cụ hay nhảy cầu giữ nguyên parabol đó. Chỉ một lực đẩy từ bên ngoài mới làm parabol thay đổi, chẳng hạn lực đẩy của sàn lúc tiếp đất.

::: figure fig:cmo-gymnast {fig=s15-08-gymnast width=0.9}
Cú lộn nhào về phía trước ở tư thế bó gối, không có không khí. Cơ thể được vẽ đúng tỉ lệ tại bốn thời điểm cách đều nhau. Hãy nhìn khối tâm của mỗi hình: cả bốn điểm nằm trên một parabol trong lúc cơ thể quay và co lại.
:::

## Quả pháo nổ

Vụ nổ tác động thế nào đến khối tâm? Khi quả pháo hoa nổ, những lực rất lớn xé quả pháo ra, nhưng đó là nội lực. Chúng không thể làm thay đổi động lượng tổng, nên khối tâm của các mảnh vẫn đi tiếp theo parabol cũ. Điều này đúng cho đến khi mảnh đầu tiên chạm đất và mặt đất đẩy lên mảnh đó.

::: example ex:cmo-shell (Quả pháo nổ ở đỉnh quỹ đạo)
Quả pháo được bắn từ mặt đất nằm ngang với tốc độ \qty{20}{m/s} và góc \qty{60}{°}, là góc ném còn lại tìm được ở @ex:fan-kick. Tại đỉnh, quả pháo nổ thành hai mảnh bằng nhau, @fig:cmo-firework. Một mảnh dừng lại và rơi thẳng xuống. Tìm điểm rơi của mảnh kia, bỏ qua không khí.

Dữ kiện: $v_0 = \qty{20}{m/s}$; $\theta = \qty{60}{°}$; $g = \const{g}$.

Ước lượng: mảnh thứ nhất rơi trước tầm xa của cả quả pháo, nên mảnh thứ hai rơi xa hơn tầm xa đó.

*Cả quả pháo.* Theo @eq:fan-range,
$$ R = \frac{v_0^2 \sin 2\theta}{g} = \qty{35.31}{m} \approx \qty{35.3}{m} . $$
Mảnh thứ nhất rơi xuống ngay dưới đỉnh, tại $x_1 = R/2$.

*Mảnh thứ hai.* Cả hai mảnh rời đỉnh mà không có vận tốc theo phương thẳng đứng, nên chúng chạm đất cùng lúc. Khi đó khối tâm chạm đất đúng chỗ cả quả pháo lẽ ra sẽ rơi, tại $x_\text{cm} = R$. Với hai mảnh bằng nhau, $x_\text{cm} = (x_1 + x_2)/2$, theo @eq:cmo-line, nên
$$ x_2 = 2R - \frac{R}{2} = \frac{3R}{2} = \qty{53}{m} . $$

Đơn vị: $(\mathrm{m/s})^2 \div \mathrm{m/s^2} = \mathrm{m}$.

Kiểm tra: giờ một nửa mang toàn bộ động lượng theo phương ngang, nên nó chuyển động nhanh gấp đôi quả pháo. Trong thời gian rơi, nó đi được $R$ chứ không phải $R/2$, và chạm đất tại $3R/2$. Nếu vụ nổ cho hai mảnh cùng vận tốc, cả hai sẽ cùng rơi tại $R$.
:::

::: figure fig:cmo-firework {fig=s15-08-firework width=1 interactive=cmo-firework}
Quả pháo của @ex:cmo-shell, không có không khí. Parabol của khối tâm vẽ bằng màu nhấn, còn đường đi của các mảnh vẽ nét đứt. Hãy nhìn khối tâm tại ba thời điểm sau khi nổ: nó vẫn nằm trên parabol, ở chính giữa hai mảnh.
:::

Tập M1 Cơ học, Chương 5, trình bày khối tâm của hệ nhiều vật ở trình độ đại học, dùng vectơ và giải tích.

::: check chk:cmo-motion
1. Hai xe lăn \qty{2.0}{kg} và \qty{1.0}{kg} đứng yên trên đường ray nằm ngang, giữa chúng là một lò xo bị nén. Thả lò xo ra, xe \qty{1.0}{kg} chuyển động với tốc độ \qty{0.60}{m/s}. Tìm $v_\text{cm}$ và vận tốc của xe kia.
2. Xe lăn \qty{3.0}{kg} chuyển động với tốc độ \qty{2.0}{m/s} đâm vào xe lăn \qty{1.0}{kg} đang đứng yên, và hai xe dính vào nhau. Tìm $v_\text{cm}$ trước và sau va chạm.
3. Đúng hay sai: vận động viên nhảy cầu có thể lên cao hơn nhờ co đầu gối lại sau khi rời ván. Hãy giải thích.
4. Quả pháo lẽ ra sẽ rơi cách điểm bắn \qty{60}{m}. Tại đỉnh, nó nổ thành hai mảnh bằng nhau, và một mảnh rơi thẳng xuống. Mảnh kia rơi ở đâu?
5. Hệ có tổng khối lượng \qty{4.0}{kg}, và khối tâm chuyển động với tốc độ \qty{0.50}{m/s}. Tìm động lượng tổng của hệ. Tìm tổng các ngoại lực làm khối tâm có gia tốc \qty{2.0}{m/s^2}.
:::
