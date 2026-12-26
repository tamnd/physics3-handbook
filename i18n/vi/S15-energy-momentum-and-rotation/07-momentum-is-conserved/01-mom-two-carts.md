---
title: Động lượng được bảo toàn
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/01-mom-two-carts.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cho xe lăn chạy trên đường ray nằm ngang, đâm vào xe lăn thứ hai đang đứng yên. Xe thứ nhất chậm lại hoặc nảy ngược lại, còn xe thứ hai bắt đầu chuyển động. Vậy động lượng đã truyền từ xe này sang xe kia. Mục này chứng tỏ rằng không chút động lượng nào bị mất đi hay sinh thêm, miễn là một điều kiện được thỏa mãn.

## Hai lực đẩy, hai xung lượng

Trong lúc hai xe chạm nhau, mỗi xe đẩy xe kia, @fig:mom-contact. Như ở @sec:trd-interactions, gọi $F_{12}$ là lực đẩy của xe 1 lên xe 2. Gọi $F_{21}$ là lực đẩy của xe 2 lên xe 1. Chiều dương hướng sang phải, nên $F_{12}$ dương và $F_{21}$ âm. Theo định luật 3 Newton, @eq:trd-third-law, tại mỗi thời điểm hai lực đẩy có cùng độ lớn và ngược chiều:
$$ F_{21} = -F_{12} . $$
Cả hai lực đẩy bắt đầu khi hai xe chạm nhau và kết thúc khi hai xe tách ra. Vậy chúng tác dụng trong cùng thời gian $\Delta t$. Xung lượng là lực trung bình nhân với $\Delta t$, @eq:imp-impulse, nên hai xung lượng cũng bằng nhau và ngược chiều. Đó là hai diện tích tô màu ở @fig:mom-contact (b).

Còn lực nào khác tác dụng lên mỗi xe? Trái Đất kéo xe xuống và đường ray đẩy xe lên, hai lực này cân bằng nhau. Lực ma sát của đường ray nhỏ, và va chạm diễn ra rất ngắn. Vậy xung lượng của lực ma sát cũng nhỏ, và ta bỏ qua lực này. Như vậy, lực đẩy của xe kia gây ra toàn bộ độ biến thiên động lượng của mỗi xe. Gọi $p_1 = m_1 v_1$ và $p_2 = m_2 v_2$ là động lượng của hai xe. Theo định lí biến thiên động lượng, @eq:imp-theorem,
$$ \Delta p_1 = F_{21}\,\Delta t , \qquad \Delta p_2 = F_{12}\,\Delta t , $$
với các lực đẩy trung bình trong lúc va chạm. Cộng lại, ta được $\Delta p_1 + \Delta p_2 = (F_{21} + F_{12})\,\Delta t = 0$. Xe này nhận được bao nhiêu thì xe kia mất bấy nhiêu.

::: figure fig:mom-contact {fig=s15-07-contact width=1}
(a) Hai xe lăn trong lúc va chạm, với chiều dương hướng sang phải. Mỗi lực đẩy bắt đầu từ mặt tiếp xúc của hai xe, và hai mũi tên dài bằng nhau. (b) Hai lực đẩy theo thời gian. Hãy nhìn các diện tích tô màu, tức các xung lượng: chúng có cùng độ lớn và trái dấu.
:::

## Động lượng tổng giữ nguyên

Lấy hai xe lăn làm hệ, bên trong khung nét đứt ở @fig:mom-contact. Các lực đẩy $F_{12}$ và $F_{21}$ tác dụng giữa hai phần của hệ, nên chúng là nội lực, @sec:trd-systems. Các trọng lượng và các lực đẩy của đường ray là ngoại lực, và tổng của chúng bằng không. Hệ có tổng các ngoại lực bằng không là **hệ kín**.

Động lượng tổng của hai xe là $p_\text{total} = m_1 v_1 + m_2 v_2$ trước va chạm và $p_\text{total}' = m_1 v_1' + m_2 v_2'$ sau va chạm. Hai độ biến thiên động lượng có tổng bằng không, nên $p_\text{total}' = p_\text{total}$:
$$ m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2' . $$ {#eq:mom-conservation}
Mỗi vận tốc được ghi kèm dấu, và dấu phẩy trên đánh dấu giá trị sau va chạm. Đó là định luật **bảo toàn động lượng**: động lượng tổng của hệ kín được giữ nguyên [@urone2022, Section 8.3]. Nội lực truyền động lượng từ vật này sang vật kia, nhưng không thể làm thay đổi động lượng tổng. Định luật đúng với mọi cách các vật đẩy nhau. Vì vậy cả xe nảy lại lẫn xe dính vào nhau đều tuân theo định luật này.

::: example ex:mom-two-carts (Xe lăn nảy ngược lại)
Xe lăn \qty{0.50}{kg} chạy trên đường ray nằm ngang với tốc độ \qty{0.60}{m/s} và đâm vào xe lăn \qty{1.0}{kg} đang đứng yên, @fig:mom-two-carts. Sau va chạm, xe thứ nhất chuyển động ngược lại với tốc độ \qty{0.20}{m/s}. Tìm vận tốc của xe thứ hai. Chiều dương hướng sang phải.

Dữ kiện: $m_1 = \qty{0.50}{kg}$; $v_1 = \qty{0.60}{m/s}$; $m_2 = \qty{1.0}{kg}$; $v_2 = 0$; $v_1' = \qty{-0.20}{m/s}$, âm vì xe 1 chuyển động ngược lại.

Ước lượng: xe 2 có khối lượng gấp đôi, nên xe này rời đi chậm hơn tốc độ xe 1 lúc tới.

*Động lượng tổng trước va chạm.* Xe 2 đứng yên, nên
$$ p_\text{total} = m_1 v_1 + m_2 v_2 = \qty{0.50}{kg} \times \qty{0.60}{m/s} + 0 = \qty{0.30}{kg m/s} . $$

*Xe thứ hai.* Sau va chạm, xe 1 có $m_1 v_1' = \qty{-0.10}{kg m/s}$. Theo @eq:mom-conservation, động lượng tổng sau va chạm vẫn như cũ, nên
$$ m_2 v_2' = p_\text{total} - m_1 v_1' = \qty{0.30}{kg m/s} - (\qty{-0.10}{kg m/s}) = \qty{0.40}{kg m/s} , $$
$$ v_2' = \frac{\qty{0.40}{kg m/s}}{\qty{1.0}{kg}} = \qty{0.40}{m/s} . $$
Xe 2 chuyển động sang phải với tốc độ \qty{0.40}{m/s}.

*Các độ biến thiên động lượng.* Động lượng của xe 1 đổi từ \qty{0.30}{kg m/s} thành \qty{-0.10}{kg m/s}, nên $\Delta p_1 = \qty{-0.40}{kg m/s}$. Động lượng của xe 2 đổi từ 0 thành \qty{0.40}{kg m/s}, nên $\Delta p_2 = \qty{0.40}{kg m/s}$. Hai độ biến thiên bằng nhau và ngược chiều, đúng như định luật 3 Newton cho biết.

Đơn vị: $\mathrm{kg\,m/s} \div \mathrm{kg} = \mathrm{m/s}$.

Kiểm tra: nếu xe 1 dừng lại khi va chạm, xe 2 sẽ nhận toàn bộ \qty{0.30}{kg m/s} và chuyển động với tốc độ \qty{0.30}{m/s}. Xe 1 nảy ngược lại, nên xe 2 phải chuyển động nhanh hơn thế, và \qty{0.40}{m/s} đúng là nhanh hơn.
:::

::: figure fig:mom-two-carts {fig=s15-07-two-carts width=1}
Hai xe lăn của @ex:mom-two-carts, với chiều dương hướng sang phải. (a) Trước va chạm, sau va chạm, và các độ biến thiên động lượng. Hãy nhìn hai mũi tên bằng nhau và ngược chiều ở hàng dưới cùng. (b) Động lượng của mỗi xe. Sau va chạm, cột của xe 1 xuống dưới trục, còn động lượng tổng vẫn ở mức đường nét đứt.
:::

## Khi hệ không kín

Nếu một bàn tay giữ xe 2 trong lúc va chạm, lực đẩy của tay là ngoại lực. Khi đó động lượng tổng của hai xe thay đổi. Quả bóng đang rơi chịu ngoại lực là trọng lượng, nên động lượng của quả bóng tăng dần khi rơi. Lấy hệ gồm quả bóng và Trái Đất, thì hệ lại là hệ kín. Trái Đất nhận động lượng hướng lên đúng bằng động lượng hướng xuống mà quả bóng nhận được. Nhưng khối lượng của Trái Đất rất lớn, nên độ biến thiên vận tốc của Trái Đất quá nhỏ để nhận ra.

Lực ma sát làm cả hai xe dừng lại sau vài giây, nên động lượng tổng của chúng giảm về không sau va chạm. Trong thời gian ngắn của va chạm, xung lượng của lực ma sát nhỏ. Vì vậy định luật so sánh động lượng ngay trước và ngay sau va chạm.

Riêng một xe cũng không phải là hệ kín, vì lực đẩy của xe kia là ngoại lực đối với xe đó. Vậy động lượng của mỗi xe thay đổi, còn động lượng tổng của hai xe thì không. Chương 8 quay lại định luật này cùng với khối tâm, điểm vẫn chuyển động với vận tốc không đổi qua mọi va chạm.

::: check chk:mom-two-carts
1. Hai xe lăn va chạm trên đường ray nằm ngang. Hãy kể tên các nội lực và các ngoại lực tác dụng lên hệ gồm hai xe.
2. Trong va chạm, động lượng của xe 1 thay đổi \qty{-0.60}{kg m/s}. Tìm độ biến thiên động lượng của xe 2.
3. Chiều dương hướng sang phải. Xe A \qty{1.0}{kg} chuyển động với vận tốc \qty{0.50}{m/s}, còn xe B \qty{2.0}{kg} với vận tốc \qty{-0.25}{m/s}. Tìm động lượng tổng của hai xe. Sau va chạm, xe A chuyển động với vận tốc \qty{-0.30}{m/s}. Tìm vận tốc của xe B.
4. Động lượng của quả bóng đang rơi có được bảo toàn không? Hãy nêu một hệ kín chứa quả bóng.
5. Tổng lực ma sát lên hai xe là \qty{0.20}{N}, và va chạm kéo dài \qty{0.010}{s}. So sánh xung lượng của lực ma sát với động lượng tổng \qty{0.30}{kg m/s}.
:::
