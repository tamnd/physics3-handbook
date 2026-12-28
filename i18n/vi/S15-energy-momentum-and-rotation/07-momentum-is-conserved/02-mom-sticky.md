---
title: Va chạm mềm
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/02-mom-sticky.md
source_hash: "8d2f13d1"
translator: agent
reviewed_by: ""
---

Gắn một cục đất nặn hoặc một miếng dán Velcro lên đầu xe lăn, rồi cho xe chạy vào xe lăn thứ hai. Hai xe gặp nhau, dính lại và lăn tiếp như một vật. Đây là va chạm dễ tính nhất, vì sau va chạm chỉ còn một vận tốc cần tìm.

## Một vận tốc chung

Hai xe lăn trên đường ray nằm ngang tạo thành hệ kín, như ở @sec:mom-two-carts, nên @eq:mom-conservation đúng. Sau va chạm, cả hai xe chuyển động với cùng vận tốc $v'$. Vậy $v_1' = v_2' = v'$, và vế phải của định luật trở thành $(m_1 + m_2)\,v'$. Giải ra $v'$:
$$ v' = \frac{m_1 v_1 + m_2 v_2}{m_1 + m_2} . $$ {#eq:mom-sticky}
Tử số là động lượng tổng trước va chạm, còn mẫu số là tổng khối lượng cùng chuyển động tiếp. Va chạm mà sau đó các vật dính vào nhau và cùng chuyển động là **va chạm mềm**. Va chạm này còn gọi là va chạm hoàn toàn không đàn hồi. Trong sách này, hai vật va chạm rồi dính vào nhau luôn được hiểu là va chạm mềm.

::: example ex:mom-sticky (Hai xe lăn dính vào nhau)
Xe lăn \qty{2.0}{kg} chạy với tốc độ \qty{3.0}{m/s} vào xe lăn \qty{1.0}{kg} đang đứng yên, và miếng dán Velcro gắn hai xe lại, @fig:mom-sticky. Tìm vận tốc của hai xe sau khi dính, và động năng trước và sau va chạm. Chiều dương hướng sang phải.

Dữ kiện: $m_1 = \qty{2.0}{kg}$; $v_1 = \qty{3.0}{m/s}$; $m_2 = \qty{1.0}{kg}$; $v_2 = 0$.

Ước lượng: cùng động lượng đó giờ chia cho khối lượng lớn hơn, nên hai xe lăn tiếp chậm hơn \qty{3.0}{m/s}.

*Vận tốc chung.* Động lượng tổng là $m_1 v_1 = \qty{6.0}{kg m/s}$, và tổng khối lượng là \qty{3.0}{kg}. Theo @eq:mom-sticky,
$$ v' = \frac{\qty{6.0}{kg m/s}}{\qty{3.0}{kg}} = \qty{2.0}{m/s} . $$

*Động năng.* Theo @eq:kpe-kinetic, trước va chạm chỉ có xe 1 chuyển động:
$$ K = \tfrac12 m_1 v_1^2 = \tfrac12 \times \qty{2.0}{kg} \times (\qty{3.0}{m/s})^2 = \qty{9.0}{J} . $$
Sau va chạm, hai xe chuyển động cùng nhau:
$$ K' = \tfrac12 (m_1 + m_2)\, v'^2 = \tfrac12 \times \qty{3.0}{kg} \times (\qty{2.0}{m/s})^2 = \qty{6.0}{J} . $$
Vậy $\Delta K = K' - K = \qty{-3.0}{J}$: một phần ba động năng đã mất.

Đơn vị: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$, và $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$.

Kiểm tra: động lượng sau va chạm là $\qty{3.0}{kg} \times \qty{2.0}{m/s} = \qty{6.0}{kg m/s}$, bằng động lượng trước va chạm. Nếu xe 2 gần như không có khối lượng, xe 1 sẽ lăn tiếp với tốc độ gần \qty{3.0}{m/s}. Khi đó xe 1 giữ gần như toàn bộ động năng.
:::

::: figure fig:mom-sticky {fig=s15-07-sticky width=1}
Hai xe lăn của @ex:mom-sticky, với chiều dương hướng sang phải. (a) Trước và sau va chạm: hãy nhìn hai mũi tên động lượng tổng, chúng dài bằng nhau. (b) Động năng trước và sau va chạm. Phần nét đứt của cột thứ hai là động năng mà va chạm lấy đi.
:::

## Động năng đi đâu

Động năng bị mất không biến mất. Các móc của miếng dán Velcro bị uốn cong, đất nặn bị bẹp, và sự biến dạng này làm chúng ấm lên một chút. Một phần nhỏ thoát đi thành tiếng động của va chạm. Lực ma sát cũng làm như vậy với khối vật trượt, @sec:cen-friction: động năng trở thành nội năng, và tổng năng lượng giữ nguyên. Va chạm trong đó động năng sau va chạm nhỏ hơn trước va chạm là **va chạm không đàn hồi**. Va chạm mềm làm mất nhiều động năng nhất mà định luật bảo toàn động lượng cho phép.

Vậy hai định luật này khác nhau. Trong va chạm của hệ kín, động lượng luôn được bảo toàn, còn động năng chỉ đôi khi được bảo toàn. Một sai lầm thường gặp là giữ $K$ không đổi trong va chạm mềm. Nếu hai xe dính nhau, tổng cộng \qty{3.0}{kg}, vẫn giữ nguyên \qty{9.0}{J}, chúng sẽ chuyển động với tốc độ \qty{2.4}{m/s}. Khi đó động lượng của chúng là \qty{7.3}{kg m/s}, lớn hơn \qty{6.0}{kg m/s} lúc đầu. Mà không có gì bên ngoài hai xe đẩy chúng để cung cấp phần chênh lệch đó.

## Phần động năng còn lại

Bao nhiêu động năng còn lại sau va chạm? Xét trường hợp vật bị đâm đang đứng yên, $v_2 = 0$. Thay $v' = m_1 v_1/(m_1 + m_2)$ vào $K' = \tfrac12 (m_1 + m_2)\,v'^2$, rồi chia cho $K = \tfrac12 m_1 v_1^2$:
$$ \frac{K'}{K} = \frac{m_1}{m_1 + m_2} = \frac{1}{1 + m_2/m_1} . $$
Kết quả chỉ phụ thuộc vào tỉ số khối lượng, không phụ thuộc vào tốc độ. Với hai xe lăn của @ex:mom-sticky, $m_2/m_1 = 0{,}5$ cho $K'/K = \frac{2}{3}$, đúng như ta đã tìm được. Hai xe bằng nhau giữ lại một nửa, còn xe nhẹ dính vào xe nặng chỉ giữ lại rất ít, @fig:mom-k-lost. Quy tắc này chỉ đúng khi vật thứ hai đứng yên trước va chạm.

::: figure fig:mom-k-lost {fig=s15-07-k-lost width=0.6}
Phần động năng còn lại sau va chạm mềm với vật đứng yên, theo tỉ số khối lượng. Hãy nhìn phần này giảm thế nào khi vật bị đâm nặng dần lên.
:::

## Ô tô đâm vào ô tô đang đỗ

Định luật này cũng đúng với ô tô. Trong nhiều vụ đâm xe, hai ô tô móc vào nhau và cùng chuyển động như một vật. Vì vậy có thể coi vụ đâm xe là va chạm mềm.

::: example ex:mom-parked (Ô tô đâm vào ô tô đang đỗ)
Ô tô \qty{1500}{kg} chạy trong phố với tốc độ \qty{50}{km/h} và đâm vào ô tô \qty{1000}{kg} đang đỗ. Hai ô tô móc vào nhau, @fig:mom-parked. Tìm vận tốc của hai xe sau va chạm, và phần động năng mà vụ va chạm lấy đi. Khối lượng và tốc độ là các giá trị điển hình, không phải số liệu của một vụ tai nạn thật. Chiều dương là chiều chuyển động của ô tô đang chạy.

Dữ kiện: $m_1 = \qty{1500}{kg}$; $v_1 = \qty{50}{km/h} = \qty{13.9}{m/s}$; $m_2 = \qty{1000}{kg}$; $v_2 = 0$.

Ước lượng: ô tô đang chạy chiếm hơn một nửa tổng khối lượng, nên hai xe giữ lại hơn một nửa tốc độ ban đầu.

*Vận tốc chung.* Theo @eq:mom-sticky,
$$ v' = \frac{\qty{1500}{kg} \times \qty{13.9}{m/s}}{\qty{2500}{kg}} = \qty{8.34}{m/s} , $$
tức khoảng \qty{8.3}{m/s}, hay \qty{30}{km/h}.

*Động năng.* Trước va chạm,
$$ K = \tfrac12 \times \qty{1500}{kg} \times (\qty{13.9}{m/s})^2 = \qty{145}{kJ} , $$
và sau va chạm
$$ K' = \tfrac12 \times \qty{2500}{kg} \times (\qty{8.34}{m/s})^2 = \qty{87}{kJ} . $$
Vụ va chạm lấy đi \qty{58}{kJ}, tức 40 phần trăm động năng. Phần còn lại, 0,60, bằng $m_1/(m_1 + m_2)$, đúng như quy tắc cho trường hợp vật bị đâm đứng yên.

Đơn vị: $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$, và \qty{1}{kJ} là \qty{1000}{J}.

Kiểm tra: ô tô đang đỗ nhẹ hơn, nên hai xe giữ lại hơn một nửa cả tốc độ lẫn động năng. Nếu ô tô đang đỗ nặng hơn nhiều, ô tô đang chạy sẽ gần như dừng lại.
:::

::: figure fig:mom-parked {fig=s15-07-parked width=0.9}
Vụ va chạm của @ex:mom-parked, với chiều dương hướng sang phải. Trước va chạm, ô tô đang đỗ đứng yên. Sau va chạm, hai ô tô cùng chuyển động như một vật. Hãy nhìn các đầu xe bị bẹp, nơi nhận phần động năng bị mất.
:::

Phần lớn \qty{58}{kJ} bị mất chuyển vào phần kim loại bị uốn cong ở đầu hai xe. Vùng biến dạng được thiết kế để hấp thụ năng lượng đó, đủ chậm để lực lên người trong xe nhỏ hơn, @sec:imp-crashes. Mặt đường đẩy lốp của ô tô đang đỗ bằng lực ma sát, một ngoại lực. Trong một phần mười giây của vụ va chạm, xung lượng của lực này nhỏ so với \qty{21000}{kg m/s} của ô tô đang chạy. Vậy trong thời gian ngắn của vụ va chạm, hai ô tô tạo thành hệ kín, như hai xe lăn. Tập M1 Cơ học, Chương 7, trình bày va chạm ở trình độ đại học.

::: check chk:mom-sticky
1. Xe lăn \qty{1.0}{kg} chuyển động với tốc độ \qty{2.0}{m/s} dính vào xe lăn \qty{1.0}{kg} đang đứng yên. Tìm $v'$, $K$ và $K'$.
2. Hai xe lăn \qty{1.0}{kg} lăn về phía nhau, mỗi xe với tốc độ \qty{1.0}{m/s}, rồi dính vào nhau. Tìm $v'$ và phần động năng bị mất. Phần động năng đó đi đâu?
3. Cục đất nặn \qty{0.020}{kg} bay với tốc độ \qty{5.0}{m/s} vào xe lăn \qty{0.48}{kg} đang đứng yên và dính lại. Tìm $v'$ và phần động năng còn lại.
4. Đúng hay sai: trong va chạm mềm, một phần động lượng bị mất đi dưới dạng nhiệt. Hãy giải thích.
5. Xe lăn \qty{1.5}{kg} chạy với tốc độ \qty{0.40}{m/s} đuổi kịp xe lăn \qty{0.50}{kg} đang chạy với tốc độ \qty{0.20}{m/s}, rồi dính vào xe đó. Tìm $v'$.
:::
