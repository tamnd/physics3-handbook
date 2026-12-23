---
title: Năng lượng của hệ
source: content/M1-mechanics/06-work-and-energy/07-energy-of-systems.md
source_hash: "c852ddde"
translator: agent:m1ch06
reviewed_by: ""
---

Cho đến giờ, mỗi vật là một điểm, và công của một lực lên vật bằng lực nhân với độ dịch chuyển của vật. Một con người, một chiếc ô tô hay một khối trượt không phải là một điểm. Các phần của nó chuyển động so với nhau, và năng lượng có thể ẩn bên trong nó. Mục này chia năng lượng của một hệ thành hai phần: phần thể hiện qua chuyển động của khối tâm và phần còn lại.

## Động năng của hệ

Một hệ chất điểm có khối lượng $m_i$ và vận tốc $\mathbf{v}_i$ có tổng khối lượng $M$ và khối tâm $\mathbf{R}_\mathrm{cm}$. Khối tâm chuyển động với vận tốc $\mathbf{v}_\mathrm{cm}$ (Chương 5).

::: derivation der:k-cm-rel (Động năng của hệ)
Viết vận tốc của mỗi chất điểm dưới dạng $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$, trong đó $\mathbf{v}_i'$ là vận tốc của nó so với khối tâm. Các vận tốc tương đối thỏa mãn $\sum_i m_i\mathbf{v}_i' = \mathbf{0}$, vì khối tâm không chuyển động so với chính nó. Khi đó
$$ K = \sum_i \tfrac12 m_i \lvert\mathbf{v}_\mathrm{cm} + \mathbf{v}_i'\rvert^2 = \tfrac12 M v_\mathrm{cm}^2 + \mathbf{v}_\mathrm{cm}\cdot\sum_i m_i\mathbf{v}_i' + \sum_i \tfrac12 m_i v_i'^2 . $$
Số hạng ở giữa bằng không. Vậy
$$ K = K_\mathrm{cm} + K_\text{rel} , \qquad K_\mathrm{cm} = \tfrac12 M v_\mathrm{cm}^2 , \qquad K_\text{rel} = \sum_i \tfrac12 m_i v_i'^2 . $$ {#eq:k-cm-rel}
:::

[Động năng của một hệ]{.idx key="động năng!của một hệ"} bằng động năng của toàn bộ khối lượng chuyển động cùng khối tâm, cộng với động năng của chuyển động so với khối tâm. @fig:km-and-krel minh họa cách chia này cho hai xe.

::: figure fig:km-and-krel {fig=m1-06-km-and-krel width=1}
(a) Một xe \qty{1.0}{kg} chuyển động với tốc độ \qty{4.0}{m/s} về phía một xe \qty{3.0}{kg} đang đứng yên. Khối tâm chuyển động với tốc độ \qty{1.0}{m/s}. (b) Cũng hai xe đó nhìn từ khối tâm: chúng chuyển động về phía nhau với tốc độ \qty{3.0}{m/s} và \qty{1.0}{m/s}. (c) Các cột năng lượng: tổng $K = \qty{8.0}{J}$ được chia thành $K_\mathrm{cm} = \qty{2.0}{J}$ và $K_\text{rel} = \qty{6.0}{J}$.
:::

::: example ex:k-cm-rel (Hai xe)
Một xe \qty{1.0}{kg} chuyển động với tốc độ \qty{4.0}{m/s} trên một đường ray thẳng về phía một xe \qty{3.0}{kg} đang đứng yên, như trên @fig:km-and-krel. Tìm $K$, $K_\mathrm{cm}$ và $K_\text{rel}$.

*Lời giải.* $K = \tfrac12 \times 1{,}0 \times 4{,}0^2\,\mathrm{J} = \qty{8.0}{J}$. Khối tâm chuyển động với $v_\mathrm{cm} = (1{,}0 \times 4{,}0/4{,}0)\,\mathrm{m/s} = \qty{1.0}{m/s}$, nên $K_\mathrm{cm} = \tfrac12 \times 4{,}0 \times 1{,}0^2\,\mathrm{J} = \qty{2.0}{J}$. So với khối tâm, hai xe chuyển động với vận tốc $+\qty{3.0}{m/s}$ và $-\qty{1.0}{m/s}$, nên $K_\text{rel} = \tfrac12 \times 1{,}0 \times \qty{9.0}{J} + \tfrac12 \times 3{,}0 \times \qty{1.0}{J} = \qty{6.0}{J}$.

*Kiểm tra.* $2{,}0 + 6{,}0 = 8{,}0$. Không có ngoại lực nào tác dụng dọc theo đường ray, nên động lượng và $v_\mathrm{cm}$ giữ nguyên trong mọi va chạm của hai xe, và $K_\mathrm{cm}$ cũng vậy. Một va chạm chỉ có thể biến nhiều nhất là $K_\text{rel}$, ở đây là \qty{6.0}{J}, thành nội năng. Chương 7 sẽ dùng kết quả này.
:::

## Phương trình khối tâm

Chương 5 cho chuyển động của khối tâm: $M\,\mathrm{d}\mathbf{v}_\mathrm{cm}/\mathrm{d}t = \mathbf{F}_\text{ext}$, tổng các ngoại lực. Nhân vô hướng hai vế với $\mathbf{v}_\mathrm{cm}$ rồi lấy tích phân theo thời gian, như trong @der:work-energy:

::: derivation der:cm-energy (Phương trình khối tâm)
$$ \Delta\left(\tfrac12 M v_\mathrm{cm}^2\right) = \int \mathbf{F}_\text{ext}\cdot\mathrm{d}\mathbf{R}_\mathrm{cm} . $$ {#eq:cm-energy}
:::

@eq:cm-energy trông giống định lí động năng, nhưng vế phải của nó không phải là công của các ngoại lực. Công của một lực dùng độ dịch chuyển của điểm đặt lực. @eq:cm-energy dùng độ dịch chuyển của khối tâm cho mọi lực. Hai cách tính trùng nhau với một vật coi như một điểm và với một vật rắn không quay. Với một con người, một ô tô có bánh xe đang quay hay một khối cọ xát trên sàn, chúng khác nhau.

## Người nhảy lên

Một người ngồi xổm rồi nhảy thẳng lên, như trên @fig:jumper-forces. Các lực tác dụng lên người là trọng lượng và phản lực pháp tuyến của sàn. Trong khi người đạp, phản lực pháp tuyến lớn hơn trọng lượng, và khối tâm tăng tốc. Thế nhưng sàn không thực hiện công lên người. Lực của sàn đặt vào lòng bàn chân, và lòng bàn chân không chuyển động khi còn chạm sàn. Vậy động năng đến từ đâu? Từ bên trong. Cơ bắp biến năng lượng hóa học thành động năng của cơ thể và thành thế năng của nó.

::: figure fig:jumper-forces {fig=m1-06-jumper-forces width=1}
(a) Giản đồ lực của một người đang đạp chân rời khỏi sàn: trọng lượng $\mathbf{F}_g$ đặt tại khối tâm và phản lực pháp tuyến $\mathbf{F}_N$ đặt vào bàn chân. Bàn chân không chuyển động, nên $\mathbf{F}_N$ không thực hiện công. (b) Một mô hình của cú nhảy trong @ex:jumper với lực đạp không đổi kéo dài \qty{0.26}{s}: phản lực pháp tuyến theo thời gian (trên) và tốc độ của khối tâm (dưới). Bàn đo lực thật cho một đường cong trơn, nhô lên rồi hạ xuống, thay cho dạng bậc, với cùng diện tích nằm trên đường $mg$.
:::

::: example ex:jumper (Nhảy lên từ tư thế ngồi xổm)
Một người \qty{70}{kg} ngồi xổm, rồi đạp chân bật lên. Khối tâm đi lên \qty{0.40}{m} trong khi bàn chân đạp, rồi lên thêm \qty{0.50}{m} trong không khí. Tìm tốc độ lúc rời sàn, phản lực pháp tuyến trung bình trong lúc đạp và năng lượng mà cơ bắp cung cấp.

*Lời giải.* Sau khi rời sàn, chỉ có trọng lượng tác dụng, nên $\tfrac12 v^2 = g \times \qty{0.50}{m}$ và $v = \qty{3.1}{m/s}$. Khi đó $K_\mathrm{cm} = \tfrac12 \times 70 \times 3{,}13^2\,\mathrm{J} = \qty{343}{J}$. Trong lúc đạp, các ngoại lực là $F_N$ hướng lên và $mg$ hướng xuống. Áp dụng @eq:cm-energy cho đoạn \qty{0.40}{m} của lúc đạp, ta có $(\bar F_N - mg) \times \qty{0.40}{m} = \qty{343}{J}$, trong đó $\bar F_N$ là giá trị trung bình của $F_N$ trên quãng đường đó. Vậy
$$ \bar F_N = mg + \frac{\qty{343}{J}}{\qty{0.40}{m}} = (687 + 858)\,\mathrm{N} = \qty{1.5}{kN} , $$
tức 2,25 lần trọng lượng. Sàn không thực hiện công, nên cơ bắp cung cấp toàn bộ năng lượng mà cơ thể nhận được cho đến đỉnh của cú nhảy: $mg \times \qty{0.90}{m} = \qty{618}{J}$, tức \qty{0.62}{kJ}.

*Kiểm tra.* Kết quả không phụ thuộc vào dạng của lực đạp theo thời gian. Một bàn đo lực đặt dưới bàn chân cho $F_N(t)$, và diện tích của $F_N - mg$ theo thời gian bằng động lượng lúc rời sàn, $mv = \qty{219}{N s}$ (Chương 5).
:::

## Năng lượng của hệ

Cú nhảy cho thấy một hệ có thể có năng lượng mà khối tâm của nó không thể hiện ra. Ta gom năng lượng đó vào một số hạng.

::: definition def:internal-energy-of-a-system (Nội năng của hệ)
**Nội năng của hệ** là năng lượng của chuyển động hỗn loạn của các nguyên tử trong hệ, của các lực giữa chúng và của các liên kết hóa học trong các phân tử. Ta kí hiệu nó là $E_\text{int}$.
:::

::: definition def:energy (Năng lượng)
**Năng lượng** của một hệ là tổng của động năng các phần của hệ, thế năng của các lực thế giữa các phần đó, và nội năng của hệ:
$$ E_\text{sys} = K + U + E_\text{int} . $$ {#eq:energy-of-system}
:::

Hết thí nghiệm này đến thí nghiệm khác, từ [bánh xe cánh khuấy của Joule]{.idx} đến thử nghiệm va chạm trong @lab:crash-pulse, đều cho cùng một kết quả. Năng lượng của một hệ chỉ thay đổi do công của các ngoại lực tác dụng lên hệ, và do [nhiệt lượng]{.idx} truyền vào hệ, phần mà tập T1 sẽ bổ sung:
$$ \Delta E_\text{sys} = W_\text{ext} . $$ {#eq:energy-system-balance}
Đó là sự [bảo toàn năng lượng]{.idx}. Chọn người và Trái Đất làm hệ trong một cú nhảy. Khi đó $W_\text{ext}$ bằng không trong lúc đạp, nên $\Delta K + \Delta U = -\Delta E_\text{int}$. Năng lượng hóa học của cơ bắp giảm \qty{618}{J} và còn hơn thế nữa, vì cơ bắp cũng nóng lên.

## Năng lượng của lực ma sát đi đâu

Một khối có khối lượng $M$ trượt trên sàn và dừng lại sau quãng đường $s$, như trên @fig:friction-internal-energy. @eq:cm-energy cho chính xác độ giảm động năng của khối: $\Delta(\tfrac12 Mv_\mathrm{cm}^2) = -F_{f,k} s$. Bây giờ xét hệ gồm khối và sàn. Không có ngoại lực nào thực hiện công lên hệ này, vì sàn đứng yên, còn trọng lượng và phản lực pháp tuyến vuông góc với chuyển động. Vậy theo @eq:energy-system-balance, nội năng của khối và sàn cộng lại tăng thêm $F_{f,k} s$, đúng như @eq:energy-with-friction đã nêu.

::: figure fig:friction-internal-energy {fig=m1-06-friction-internal-energy width=1}
(a) Một khối trượt trên một mặt sàn nhám và dừng lại sau quãng đường $s$. Lực ma sát $\mathbf{F}_{f,k}$ của sàn lên khối và lực bằng và ngược chiều của khối lên sàn tác dụng tại chỗ tiếp xúc nhám. (b) Các cột năng lượng trước và sau: động năng $K$ của khối trở thành nội năng của khối và sàn cộng lại. Cơ học không cho biết nội năng này chia giữa chúng như thế nào (đường nét đứt).
:::

Phương trình khối tâm không cho bạn biết năng lượng $F_{f,k} s$ chia giữa khối và sàn như thế nào. Điều đó phụ thuộc vào sự tiếp xúc của hai bề mặt nhám, vào tốc độ truyền nhiệt trong mỗi vật liệu, và vào thời gian. Tập T1 sẽ bàn đến vấn đề này. Một ô tô đang phanh cũng vậy. Phanh biến động năng của ô tô thành nội năng của đĩa phanh và má phanh. Mặt đường hầu như không nhận được phần nào, vì lực của nó lên các lốp đang lăn không thực hiện công.

::: check chk:energy-of-systems
1. Một vận động viên trượt băng đẩy vào tường rồi lướt ra xa. Bức tường có thực hiện công lên cô ấy không? Động năng của cô ấy đến từ đâu?
2. Hai quả bóng \qty{2.0}{kg} chuyển động về phía nhau, mỗi quả với tốc độ \qty{3.0}{m/s}. $K_\mathrm{cm}$ và $K_\text{rel}$ bằng bao nhiêu? Một va chạm giữa hai quả bóng có thể biến nhiều nhất bao nhiêu năng lượng thành nội năng?
3. Một người đứng dậy khỏi ghế. Những ngoại lực nào tác dụng lên người đó? Lực nào trong số đó thực hiện công?
4. Một khối trượt xuống một mặt dốc nhám. Chọn khối, mặt dốc và Trái Đất làm hệ. $W_\text{ext}$ bằng bao nhiêu, và những dạng năng lượng nào thay đổi?
:::
