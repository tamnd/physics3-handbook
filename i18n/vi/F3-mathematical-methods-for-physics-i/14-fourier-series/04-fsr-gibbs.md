---
title: Độ vọt lố tại một bước nhảy
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/04-fsr-gibbs.md
source_hash: "7269b11d"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại các tổng riêng của sóng vuông trong @fig:fsr-opening a. Gần mỗi bước nhảy, tổng vượt lên trên sóng rồi dao động lên xuống. Có lẽ bạn nghĩ rằng thêm hoạ âm thì độ vọt lố sẽ nhỏ dần. Không phải vậy, và điều này đáng chú ý mỗi khi một mạch điện cắt bỏ các hoạ âm cao của tín hiệu. Ta sẽ đo độ vọt lố, tìm hiểu vì sao nó không mất đi, rồi dùng một bộ lọc để làm nó nhỏ lại.

## Một độ vọt lố không nhỏ đi

@fig:fsr-gibbs cho thấy các tổng riêng $S_9$, $S_{49}$ và $S_{199}$ của sóng vuông gần bước nhảy tại $t = 0$. Càng nhiều hoạ âm, các gợn càng hẹp và càng dời lại gần bước nhảy. Nhưng đỉnh thứ nhất vẫn ở nguyên một độ cao, khoảng $1{,}18\,A$. Với các hoạ âm của sóng vuông tới $N$, đỉnh thứ nhất nằm tại
$$ t = \frac{T}{2(N + 1)} , $$
nên nó dời về phía bước nhảy khi $N$ tăng. Độ cao của đỉnh tiến tới một giới hạn. So với bước nhảy $2A$, độ vọt lố bằng 0,137 khi $N = 1$; 0,100 khi $N = 3$; 0,0899 khi $N = 19$ và 0,0895 khi $N = 199$. Giới hạn là
$$ \frac{\text{độ vọt lố}}{\text{bước nhảy}} \to \frac{1}{\pi}\int_0^\pi \frac{\sin x}{x}\,\mathrm{d}x - \frac{1}{2} = 0.0895 . $$ {#eq:fsr-gibbs}
Đây là **độ vọt lố Gibbs**: gần một bước nhảy, tổng riêng của chuỗi Fourier vượt quá một lượng bằng khoảng 9 phần trăm bước nhảy, và thêm hoạ âm không làm lượng này nhỏ đi. Thêm hoạ âm chỉ làm phần vọt lố hẹp lại. Giới hạn này là cùng một tỉ lệ với mọi bước nhảy của mọi tín hiệu, vì ở sát bước nhảy, tín hiệu nào trông cũng như một bậc thang. Sóng răng cưa ở @fig:fsr-three-waves c cũng vọt lố, nhưng cần nhiều hoạ âm hơn mới tới gần giới hạn: 0,039 bước nhảy khi $N = 9$ và 0,087 bước nhảy khi $N = 199$. Henry Wilbraham tìm ra độ vọt lố vào năm 1848 [@wilbraham1848], và J. Willard Gibbs lại mô tả nó vào năm 1899 [@gibbs1899]. M2, Chương 8 gọi nó là hiện tượng Gibbs, và math3:N8 suy ra giới hạn @eq:fsr-gibbs.

::: figure fig:fsr-gibbs {fig=f3-14-gibbs width=1 interactive=stw-fourier-partial}
Sóng vuông biên độ $A$ (màu xám) gần bước nhảy của nó tại $t = 0$, với các tổng riêng $S_9$, $S_{49}$ và $S_{199}$. Đường nét đứt ở $1{,}179\,A$, giới hạn của đỉnh thứ nhất. Càng nhiều hoạ âm, đỉnh càng dời về phía bước nhảy và càng hẹp, nhưng không thấp đi. Trong hình động bạn có thể tăng số hoạ âm tới 40.
:::

Vậy chuỗi có hội tụ không? Hãy lấy một điểm cố định bất kì ngoài bước nhảy. Khi $N$ tăng, đỉnh dời qua điểm đó, và các gợn ở đó nhỏ dần. Như vậy tổng hội tụ tại mỗi điểm, nhưng không hội tụ đều: luôn có một điểm gần bước nhảy mà tại đó sai số bằng 9 phần trăm bước nhảy. Diện tích của phần vọt lố tiến tới không, nên sai số hiệu dụng cũng tiến tới không, như @fig:fsr-decay b cho thấy.

::: example ex:fsr-step-ringing (Độ vọt lố của một máy phát sóng vuông)
Một máy phát đưa một sóng vuông từ 0 tới \qty{1}{V}, tần số \qty{1}{kHz}, vào một bộ khuếch đại. Bộ khuếch đại cho qua các hoạ âm tới \qty{20}{kHz} và chặn mọi hoạ âm cao hơn. Điện áp cao nhất sau mỗi bước nhảy lên là bao nhiêu, và đạt được vào lúc nào?

*Mô hình.* Sóng là \qty{0.5}{V} cộng một sóng vuông biên độ $A = \qty{0.5}{V}$. Các hoạ âm của nó là lẻ, nên bộ khuếch đại cho qua $n = 1, 3, \dots, 19$, và tín hiệu ra là tổng riêng $S_{19}$.

*Độ vọt lố.* Với $N = 19$, độ vọt lố bằng 0,0899 bước nhảy \qty{1}{V}, tức là \qty{0.090}{V}. Điện áp cao nhất là \qty{1.090}{V}.

*Thời điểm.* Chu kì là $T = \qty{1}{ms}$, nên đỉnh ở $T/(2 \times 20) = \qty{25}{\micro s}$ sau bước nhảy.

*Kiểm tra.* Với một bộ khuếch đại có dải thông \qty{200}{kHz}, đỉnh vẫn là \qty{1.09}{V}, nhưng đạt được sau \qty{2.5}{\micro s}. Dải thông rộng hơn làm sườn lên nhanh hơn, chứ không làm độ vọt lố nhỏ đi.
:::

## Làm trơn tổng

Tổng vọt lố vì nó bị cắt đột ngột: mọi hoạ âm tới $N$ đều có mặt, và mọi hoạ âm trên $N$ đều bị bỏ. Nếu bạn nhân các hoạ âm cao với những hệ số giảm dần về không, độ vọt lố nhỏ đi nhiều. @fig:fsr-filter dùng các hệ số
$$ \sigma_n = \frac{\sin\left(\pi n/(N+1)\right)}{\pi n/(N+1)} , $$
giảm từ gần 1 tại $n = 1$ xuống 0,05 tại $n = 19$. Với $N = 19$, độ vọt lố giảm từ 0,090 xuống 0,012 bước nhảy. Cái giá phải trả là sườn lên chậm hơn: để đi từ 10 tới 90 phần trăm bước nhảy, tín hiệu mất $0{,}041\,T$ thay vì $0{,}022\,T$. Người thiết kế bộ lọc cho máy hiện sóng hay bộ khuếch đại cũng phải lựa chọn như vậy, giữa một sườn dốc và một sườn không gợn.

::: figure fig:fsr-filter {fig=f3-14-filter width=1}
Một bộ lọc trơn bỏ đi phần lớn độ vọt lố. (a) Sóng vuông gần bước nhảy của nó, với các hoạ âm tới 19. Tổng thường $S_{19}$ (nét đứt) vọt lố 0,090 bước nhảy, còn tổng đã lọc (màu nhấn) chỉ vọt lố 0,012, nhưng lên chậm hơn. (b) Hệ số nhân của mỗi hoạ âm lẻ: 1 với tổng thường, và $\sigma_n$ với tổng đã lọc.
:::

::: check chk:fsr-gibbs
1. Một sóng vuông đi từ $-\qty{2}{V}$ tới $+\qty{2}{V}$. Đỉnh thứ nhất của một tổng riêng có nhiều hoạ âm cao khoảng bao nhiêu?
2. Với $S_{99}$ của một sóng vuông chu kì \qty{10}{ms}, đỉnh thứ nhất cách bước nhảy bao xa?
3. Sóng tam giác có độ vọt lố Gibbs không? Vì sao?
:::
