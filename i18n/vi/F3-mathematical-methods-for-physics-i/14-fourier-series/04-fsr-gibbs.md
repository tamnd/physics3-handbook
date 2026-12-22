---
title: Độ vọt lố tại một bước nhảy
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/04-fsr-gibbs.md
source_hash: "f706f783"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại các tổng riêng của sóng vuông trong @fig:fsr-opening a. Gần mỗi bước nhảy, tổng vượt lên trên sóng rồi gợn lên xuống. Bạn có thể nghĩ rằng độ vọt lố nhỏ dần khi bạn thêm hoạ âm. Không phải vậy. Trong mục này chúng ta đo độ vọt lố, chúng ta thấy vì sao nó không mất đi, và chúng ta thấy một bộ lọc làm nó nhỏ đi như thế nào.

## Một độ vọt lố không nhỏ đi

@fig:fsr-gibbs cho thấy các tổng riêng $S_9$, $S_{49}$ và $S_{199}$ của sóng vuông gần bước nhảy tại $t = 0$. Với nhiều hoạ âm hơn, các gợn hẹp hơn và dời lại gần bước nhảy hơn. Nhưng đỉnh thứ nhất vẫn ở cùng một độ cao, khoảng $1{,}18\,A$. Với sóng vuông có các hoạ âm tới $N$, đỉnh thứ nhất nằm tại
$$ t = \frac{T}{2(N + 1)} , $$
nên nó dời về phía bước nhảy khi $N$ tăng. Độ cao của nó tiến tới một giới hạn. Tính theo phần của bước nhảy $2A$, độ vọt lố là 0,137 với $N = 1$, 0,100 với $N = 3$, 0,0899 với $N = 19$ và 0,0895 với $N = 199$. Giới hạn là
$$ \frac{\text{overshoot}}{\text{jump}} \to \frac{1}{\pi}\int_0^\pi \frac{\sin x}{x}\,\mathrm{d}x - \frac{1}{2} = 0.0895 . $$ {#eq:fsr-gibbs}
Đây là **độ vọt lố Gibbs**: gần một bước nhảy, một tổng riêng của chuỗi Fourier vượt quá khoảng 9 phần trăm của bước nhảy, và thêm hoạ âm không làm độ vọt lố nhỏ đi. Chúng làm nó hẹp lại. Độ vọt lố là như nhau cho mỗi bước nhảy của mỗi tín hiệu, vì gần một bước nhảy, mỗi tín hiệu trông như một bậc thang. Sóng răng cưa của @fig:fsr-three-waves c cũng có nó, nhưng cần nhiều hoạ âm hơn để tới gần giới hạn: 0,039 của bước nhảy tại $N = 9$ và 0,087 tại $N = 199$. Henry Wilbraham tìm ra độ vọt lố vào năm 1848 [@wilbraham1848], và J. Willard Gibbs mô tả lại nó vào năm 1899 [@gibbs1899]. M2, Chương 8 gọi nó là hiện tượng Gibbs, và math3:N8 suy ra giới hạn @eq:fsr-gibbs.

::: figure fig:fsr-gibbs {fig=f3-14-gibbs width=1 interactive=stw-fourier-partial}
Sóng vuông biên độ $A$ (màu xám) gần bước nhảy của nó tại $t = 0$, với các tổng riêng $S_9$, $S_{49}$ và $S_{199}$. Đường nét đứt ở $1{,}179\,A$, giới hạn của đỉnh thứ nhất. Với nhiều hoạ âm hơn, đỉnh dời về phía bước nhảy và hẹp lại, nhưng nó không thấp đi. Hình động cho bạn thay đổi số hoạ âm tới 40.
:::

Vậy chuỗi có hội tụ không? Tại mỗi điểm cách xa bước nhảy, có: đỉnh dời qua điểm đó, và các gợn ở đó nhỏ dần. Tổng hội tụ tại mỗi điểm, nhưng không đều: luôn có một điểm gần bước nhảy mà tại đó sai số bằng 9 phần trăm của bước nhảy. Diện tích của phần vọt lố tiến tới không, nên sai số hiệu dụng cũng tiến tới không, như @fig:fsr-decay b cho thấy.

::: example ex:fsr-step-ringing (Độ vọt lố của một máy phát sóng vuông)
Một máy phát cho một sóng vuông từ 0 tới \qty{1}{V} ở \qty{1}{kHz} vào một bộ khuếch đại. Bộ khuếch đại cho qua các hoạ âm tới \qty{20}{kHz} và chặn mọi hoạ âm cao hơn. Hiệu điện thế cao nhất sau mỗi bước nhảy lên là bao nhiêu, và nó xảy ra khi nào?

*Mô hình.* Sóng là \qty{0.5}{V} cộng một sóng vuông biên độ $A = \qty{0.5}{V}$. Các hoạ âm của nó là lẻ, nên bộ khuếch đại cho qua $n = 1, 3, \dots, 19$, và tín hiệu ra là tổng riêng $S_{19}$.

*Độ vọt lố.* Với $N = 19$, độ vọt lố là 0,0899 của bước nhảy \qty{1}{V}, tức là \qty{0.090}{V}. Hiệu điện thế cao nhất là \qty{1.090}{V}.

*Thời điểm.* Chu kì là $T = \qty{1}{ms}$, nên đỉnh ở $T/(2 \times 20) = \qty{25}{\micro s}$ sau bước nhảy.

*Kiểm tra.* Một bộ khuếch đại có dải thông \qty{200}{kHz} cho cùng \qty{1.09}{V}, nhưng tại \qty{2.5}{\micro s}. Dải thông rộng hơn cho sườn lên nhanh hơn, nhưng không cho độ vọt lố nhỏ hơn.
:::

## Làm trơn tổng

Độ vọt lố đến từ đầu cắt gắt của tổng: mọi hoạ âm tới $N$ đều có mặt, và mọi hoạ âm trên $N$ đều bị bỏ. Nếu bạn nhân các hoạ âm cao với các hệ số giảm trơn về không, độ vọt lố nhỏ đi nhiều. @fig:fsr-filter dùng các hệ số
$$ \sigma_n = \frac{\sin\left(\pi n/(N+1)\right)}{\pi n/(N+1)} , $$
giảm từ gần 1 tại $n = 1$ xuống 0,05 tại $n = 19$. Với $N = 19$, độ vọt lố giảm từ 0,090 xuống 0,012 của bước nhảy. Cái giá là sườn lên chậm hơn: đi từ 10 tới 90 phần trăm của bước nhảy mất $0{,}041\,T$ thay cho $0{,}022\,T$. Một bộ lọc trong máy hiện sóng hay trong bộ khuếch đại cũng chọn như vậy giữa một sườn sắc và một sườn sạch.

::: figure fig:fsr-filter {fig=f3-14-filter width=1}
Một bộ lọc trơn bỏ đi phần lớn độ vọt lố. (a) Sóng vuông gần bước nhảy của nó, với các hoạ âm tới 19. Tổng thường $S_{19}$ (nét đứt) vọt lố 0,090 của bước nhảy, và tổng đã lọc (màu nhấn) vọt lố 0,012, nhưng nó lên chậm hơn. (b) Hệ số của mỗi hoạ âm lẻ: 1 cho tổng thường, và $\sigma_n$ cho tổng đã lọc.
:::

::: check chk:fsr-gibbs
1. Một sóng vuông đi từ $-\qty{2}{V}$ tới $+\qty{2}{V}$. Đỉnh thứ nhất của một tổng riêng có nhiều hoạ âm cao khoảng bao nhiêu?
2. Với $S_{99}$ của một sóng vuông chu kì \qty{10}{ms}, đỉnh thứ nhất cách bước nhảy bao xa?
3. Sóng tam giác có độ vọt lố Gibbs không? Vì sao?
:::
