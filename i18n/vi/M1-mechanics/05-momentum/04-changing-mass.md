---
title: Hệ có khối lượng thay đổi
source: content/M1-mechanics/05-momentum/04-changing-mass.md
source_hash: "163ca64c"
translator: agent:m1ch05
reviewed_by: ""
---

Một tên lửa vứt bỏ phần lớn khối lượng của nó chỉ trong vài phút. [Băng tải]{.idx key="băng tải"} nhận thêm cát, còn một chiếc xe hở hứng đầy nước mưa. Cho đến nay mỗi vật ta xét đều giữ nguyên khối lượng, còn những vật này thì không. Định luật 2 Newton $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}_\text{net}$ đúng cho một tập hợp hạt cố định. Vì thế khi có hạt nhập vào vật hay rời khỏi vật, ta phải chọn tập hợp ấy thật cẩn thận. Một vật nhận thêm hay mất bớt khối lượng trong khi chuyển động là một **hệ có khối lượng thay đổi**. Mục này đưa ra một phương pháp chung cho mọi trường hợp như thế.

## Cát rơi lên băng tải

Cát rơi thẳng đứng từ một phễu xuống băng tải, như trên @fig:conveyor-belt. Một động cơ giữ cho băng chạy với tốc độ không đổi $v$. Băng không hề nhanh lên, vậy tại sao động cơ vẫn phải đẩy?

::: figure fig:conveyor-belt {fig=m1-05-conveyor-belt width=1}
Cát rơi từ phễu xuống một băng tải chạy với tốc độ $v$. Mỗi hạt cát chạm băng mà không có vận tốc theo phương ngang, và băng phải đưa nó lên tốc độ $v$. Trong thời gian $\mathrm{d}t$ có một khối lượng $\dot{m}\,\mathrm{d}t$ rơi xuống, và động lượng theo phương ngang của hệ tăng thêm $\dot{m} v\,\mathrm{d}t$. Lực $F$ của động cơ cung cấp phần động lượng đó.
:::

Băng không nhanh lên, nhưng cát mới rơi xuống thì có. Vì thế ta chọn hệ gồm băng, cát nằm trên băng, và lượng cát sẽ rơi xuống băng trong khoảng thời gian ngắn $\mathrm{d}t$ tiếp theo. Đây là một [tập hợp hạt cố định]{.idx}, nên @eq:system-momentum áp dụng được cho nó. Giả sử mỗi giây có $\dot{m}$ kilôgam cát rơi xuống băng. Trong thời gian $\mathrm{d}t$, một khối lượng $\dot{m}\,\mathrm{d}t$ chuyển từ vận tốc ngang bằng không lên $v$. Phần còn lại của hệ giữ nguyên vận tốc. Vậy động lượng ngang của hệ tăng thêm $\dot{m} v\,\mathrm{d}t$. Ngoại lực duy nhất theo phương ngang là lực đẩy $F$ của động cơ qua các con lăn, nên $F\,\mathrm{d}t = \dot{m} v\,\mathrm{d}t$, và
$$ F = \dot{m} v. $$ {#eq:belt-force}

::: example ex:conveyor-belt (Lực tác dụng lên băng tải)
Cát rơi lên băng với lưu lượng $\dot{m} = \qty{20}{kg/s}$, và băng chạy với tốc độ $v = \qty{1.5}{m/s}$. Theo @eq:belt-force, động cơ phải đẩy thêm một lực $F = (\qty{20}{kg/s})(\qty{1.5}{m/s}) = \qty{30}{N}$, ngoài lực cần để chạy băng rỗng. Lực này không phụ thuộc vào lượng cát đang nằm trên băng, mà chỉ phụ thuộc vào lượng cát mới rơi xuống mỗi giây. Động cơ sinh công với công suất $F v = \qty{45}{W}$. Động năng của cát chỉ tăng với tốc độ $\tfrac12\dot{m} v^2 = \qty{22.5}{W}$. Nửa còn lại làm nóng cát và băng, vì mỗi hạt cát trượt trên băng trong một khoảnh khắc trước khi chuyển động cùng băng.
:::

## Mưa rơi vào xe hở

Một chiếc xe hở lăn trên một đường ray nằm ngang, nhẵn, giữa cơn mưa, như trên @fig:rain-cart. Mưa rơi thẳng đứng. Xe sẽ nhanh lên, chậm lại, hay giữ nguyên tốc độ?

::: figure fig:rain-cart {fig=m1-05-rain-cart width=1}
Bên trái: một xe hở khối lượng $\qty{2.0}{kg}$ lăn với tốc độ $\qty{0.50}{m/s}$ trong mưa rơi thẳng đứng, và mỗi giây hứng thêm $\qty{10}{g}$ nước. Bên phải: tốc độ của xe theo thời gian. Động lượng ngang $m v$ của xe và nước trong xe không đổi, nên tốc độ giảm khi khối lượng tăng: còn một nửa khi lượng nước bằng khối lượng của xe.
:::

Ta chọn hệ gồm xe, nước trong xe, và lượng mưa sẽ rơi vào xe trong $\mathrm{d}t$ tiếp theo. Mưa không mang theo động lượng ngang, và đường ray nhẵn không tác dụng lực ngang nào. Vậy động lượng ngang của hệ không đổi: $m v = m_0 v_0$, trong đó $m$ là khối lượng của xe và nước trong xe. Xe chậm lại. Mỗi giọt nước mới phải được kéo lên tốc độ của xe, và xe phải mất bớt tốc độ của chính nó cho việc đó. Một xe $\qty{2.0}{kg}$ đang chạy $\qty{0.50}{m/s}$ sẽ chỉ còn $\qty{0.25}{m/s}$ khi chứa $\qty{2.0}{kg}$ nước.

Bây giờ mưa tạnh, và nước chảy ra qua một lỗ ở đáy xe. Xe nhẹ dần, nên bạn có thể chờ đợi nó nhanh trở lại. Nhưng không. Mỗi giọt rời xe với vận tốc của xe, và mang đi đúng phần động lượng của nó. Không có gì đẩy xe theo phương ngang, nên không có gì làm thay đổi vận tốc của phần còn lại. Xe giữ nguyên tốc độ $\qty{0.25}{m/s}$, trong khi khối lượng của nó giảm dần.

## Một công thức sai

Ta dễ nghĩ rằng có thể xử lí khối lượng thay đổi bằng quy tắc đạo hàm của tích: $\mathbf{F} = \mathrm{d}(m\mathbf{v})/\mathrm{d}t = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t + \mathbf{v}\,\mathrm{d}m/\mathrm{d}t$. Hãy thử với chiếc xe đang chảy nước. Lực ngang bằng không và tốc độ không đổi, nhưng $v\,\mathrm{d}m/\mathrm{d}t$ lại khác không. Công thức cho kết quả sai.

Công thức này còn cho những kết quả khác nhau trong những hệ quy chiếu khác nhau. Trong hệ quy chiếu chuyển động cùng chiếc xe đang chảy nước, số hạng $\mathbf{v}\,\mathrm{d}m/\mathrm{d}t$ bằng không. Trong hệ quy chiếu gắn với đường ray thì không. Một định luật chuyển động phải cho cùng một lực trong mọi hệ quy chiếu quán tính, nên công thức trên không thể là một định luật. Lỗi nằm ở cách chọn hệ. Định luật $\mathrm{d}\mathbf{p}/\mathrm{d}t = \mathbf{F}$ là định luật cho một tập hợp hạt cố định, còn chiếc xe thì không phải là một tập hợp cố định.

## Hệ tại $t$ và tại $t + \mathrm{d}t$

Cách làm đúng là phương pháp ta đã dùng cho cát và cho mưa. Hãy theo dõi một tập hợp hạt cố định từ $t$ đến $t + \mathrm{d}t$, như trên @fig:system-t-and-t-dt.

::: figure fig:system-t-and-t-dt {fig=m1-05-system-t-and-t-dt width=1}
Phương pháp hệ cố định. Tại thời điểm $t$ (phía trên), đường biên nét đứt chứa vật, có khối lượng $m$ và vận tốc $\mathbf{v}$, cùng khối lượng nhỏ $\mathrm{d}m$ sắp nhập vào vật, có vận tốc $\mathbf{w}$. Tại thời điểm $t + \mathrm{d}t$ (phía dưới), chính các hạt ấy tạo thành một vật có khối lượng $m + \mathrm{d}m$ và vận tốc $\mathbf{v} + \mathrm{d}\mathbf{v}$. Xung lượng của ngoại lực $\mathbf{F}_\text{ext}\,\mathrm{d}t$ bằng độ biến thiên động lượng bên trong đường biên.
:::

::: derivation der:changing-mass (Chuyển động của hệ có khối lượng thay đổi)
Một vật có khối lượng $m(t)$ chuyển động với vận tốc $\mathbf{v}(t)$, và chịu ngoại lực $\mathbf{F}_\text{ext}$. Khối lượng nhập vào vật với tốc độ $\mathrm{d}m/\mathrm{d}t$, và ngay trước khi nhập vào nó có vận tốc $\mathbf{w}$. Khi đó
$$ m\frac{\mathrm{d}\mathbf{v}}{\mathrm{d}t} = \mathbf{F}_\text{ext} + (\mathbf{w} - \mathbf{v})\frac{\mathrm{d}m}{\mathrm{d}t}. $$ {#eq:changing-mass}
Kết quả vẫn đúng khi khối lượng rời khỏi vật: khi đó $\mathrm{d}m/\mathrm{d}t < 0$, và $\mathbf{w}$ là vận tốc của khối lượng ấy ngay sau khi nó rời vật.
:::

::: proof
Tại thời điểm $t$, tập hợp cố định gồm vật và khối lượng nhỏ $\mathrm{d}m$, nên động lượng của nó là $m\mathbf{v} + \mathrm{d}m\,\mathbf{w}$. Tại thời điểm $t + \mathrm{d}t$, các hạt ấy tạo thành một vật, với động lượng $(m + \mathrm{d}m)(\mathbf{v} + \mathrm{d}\mathbf{v})$. Theo @eq:system-momentum, độ biến thiên bằng $\mathbf{F}_\text{ext}\,\mathrm{d}t$:
$$ (m + \mathrm{d}m)(\mathbf{v} + \mathrm{d}\mathbf{v}) - m\mathbf{v} - \mathrm{d}m\,\mathbf{w} = \mathbf{F}_\text{ext}\,\mathrm{d}t. $$
Khai triển tích. Tích $\mathrm{d}m\,\mathrm{d}\mathbf{v}$ là vô cùng bé bậc hai, và nó biến mất khi $\mathrm{d}t \to 0$. Phần còn lại là $m\,\mathrm{d}\mathbf{v} + (\mathbf{v} - \mathbf{w})\,\mathrm{d}m = \mathbf{F}_\text{ext}\,\mathrm{d}t$. Chia cho $\mathrm{d}t$. Khi khối lượng rời vật, tập hợp cố định tại $t$ là vật có khối lượng $m$, còn tại $t + \mathrm{d}t$ là vật có khối lượng $m + \mathrm{d}m$ cùng mẩu có khối lượng $-\mathrm{d}m$ và vận tốc $\mathbf{w}$. Các phép biến đổi y hệt cho cùng kết quả.
:::

Chỉ có hiệu $\mathbf{w} - \mathbf{v}$ xuất hiện trong @eq:changing-mass. Đó là vận tốc của khối lượng mới so với vật, và nó như nhau trong mọi hệ quy chiếu quán tính. Vậy @eq:changing-mass cho cùng một lực trong mọi hệ quy chiếu ấy, đúng như một định luật phải làm. Công thức ở phần trước là trường hợp riêng $\mathbf{w} = \mathbf{0}$: nó chỉ đúng khi khối lượng nhập vào hay rời đi ở trạng thái đứng yên trong hệ quy chiếu ta dùng.

Hãy kiểm tra lại ba ví dụ. Với băng tải, $\mathbf{v}$ không đổi và $w = 0$, nên $0 = F - v\dot{m}$, chính là @eq:belt-force. Với mưa, $F_\text{ext} = 0$ và $w = 0$ theo phương đường ray, nên $m\,\mathrm{d}v/\mathrm{d}t = -v\,\mathrm{d}m/\mathrm{d}t$, nghĩa là $m v$ không đổi. Với chiếc xe chảy nước, $\mathbf{w} = \mathbf{v}$, nên $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{0}$. Mục tiếp theo áp dụng @eq:changing-mass cho trường hợp quan trọng nhất: tên lửa, vật ném khối lượng của nó về phía sau với tốc độ lớn.
