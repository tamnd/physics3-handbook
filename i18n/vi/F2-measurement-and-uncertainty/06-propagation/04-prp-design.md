---
title: Thiết kế bằng lan truyền
source: content/F2-measurement-and-uncertainty/06-propagation/04-prp-design.md
source_hash: "d9488796"
translator: agent
reviewed_by: ""
---

Định luật lan truyền là một công cụ để lập kế hoạch cũng như để báo cáo. Trước khi đo, bạn có thể viết mô hình, đoán độ bất định của mỗi đầu vào, và xem thành phần nào chiếm ưu thế. Sau đó bạn thay đổi phương pháp để thành phần chiếm ưu thế nhỏ đi. Mục này làm điều đó ba lần.

## Bấm giờ bao nhiêu chu kì

Chương 3 bấm giờ một con lắc bằng tay. Một lần bấm đồng hồ bấm giờ có một sai số với độ lệch chuẩn khoảng 0,05 s, và một lượt có hai lần bấm. Vì vậy một lượt có độ dài bất kì được bấm giờ với $u_\mathrm{run} = \sqrt{2} \times \qty{0.05}{s} = \qty{0.0707}{s}$ (@ex:rep-ten-swings). Nếu bạn bấm giờ $n$ chu kì trong một lượt, chu kì là $T = t/n$. Theo @eq:prp-one-input với độ dốc $1/n$,
$$ u(T) = \frac{u_\mathrm{run}}{n} . $$
Điều này đúng nếu bạn đếm đúng số chu kì và nếu sai số của các lần bấm không tăng theo độ dài của lượt.

::: example ex:prp-n-periods (Bấm giờ bao nhiêu chu kì)
Một con lắc có $L = \qty{0.800}{m}$ với $u(L) = \qty{0.002}{m}$, và một chu kì gần 1,794 s. Bạn bấm giờ $n$ chu kì bằng tay, với $u_\mathrm{run} = \qty{0.0707}{s}$. Tìm $n$ nhỏ nhất sao cho chu kì đóng góp vào $u_\mathrm{r}(g)$ không nhiều hơn chiều dài.

*Ước lượng.* Chiều dài cho 0,25 phần trăm của $g$. Chu kì đi vào dưới dạng bình phương, nên nó phải biết tới 0,125 phần trăm, khoảng 2,2 ms. Đó là $0{,}07/0{,}0022$, khoảng 30 chu kì.

*Giải.* Theo @eq:prp-power, thành phần của chu kì là $2u_\mathrm{r}(T) = 2u_\mathrm{run}/(nT)$. Cho nó không lớn hơn $u_\mathrm{r}(L)$:
$$ n \ge \frac{2 u_\mathrm{run}}{T\, u_\mathrm{r}(L)} = \frac{2 \times 0.07071}{1.794 \times 0.0025} = 31.53 . $$
Vậy hãy bấm giờ ít nhất 32 chu kì, khoảng một phút. Khi đó $u(T) = \qty{2.210}{ms}$, và chu kì đóng góp 0,246 phần trăm bên cạnh 0,250 phần trăm từ chiều dài. Tổng hợp lại, $u_\mathrm{r}(g) = 0{,}351$ phần trăm.

*Kiểm tra.* Với 100 chu kì, chu kì đóng góp 0,079 phần trăm, và $u_\mathrm{r}(g) = 0{,}262$ phần trăm. Gấp ba lần công sức chỉ làm $u_\mathrm{r}(g)$ giảm một phần tư, vì bây giờ chiều dài chiếm ưu thế. @fig:prp-n-periods cho thấy nơi hai thành phần cắt nhau.
:::

::: figure fig:prp-n-periods {fig=f2-06-n-periods width=0.9}
Các thành phần của $u_\mathrm{r}(g)$ theo số chu kì bấm giờ bằng tay (@ex:prp-n-periods), với $u(L) = \qty{2}{mm}$ trên $L = \qty{0.800}{m}$ và $u_\mathrm{run} = \qty{0.0707}{s}$. Cả hai trục theo thang lôgarit, với $n$ từ 1 đến 300. Chiều dài cho một đường nằm ngang ở 0,25 phần trăm. Chu kì cho một đường đi xuống, $2u_\mathrm{run}/(nT)$. Giá trị tổng hợp, vẽ nét đậm, đi theo chu kì khi $n$ nhỏ và theo chiều dài khi $n$ lớn. Hai đường cắt nhau tại $n = 31{,}5$.
:::

## Góc tốt nhất để ngắm một cái cây

Cái cây của @fig:prp-opening có mô hình $H = d \tan\theta$, chiều cao của ngọn cây so với điện thoại. Các hệ số độ nhạy là $c_d = \tan\theta$ và $c_\theta = d/\cos^2\theta$. Chia thành phần của góc cho $H$:
$$ \frac{c_\theta\, u(\theta)}{H} = \frac{d}{\cos^2\theta} \cdot \frac{u(\theta)}{d \tan\theta} = \frac{u(\theta)}{\sin\theta \cos\theta} = \frac{2\, u(\theta)}{\sin 2\theta} , $$ {#eq:prp-best-angle}
với $u(\theta)$ tính bằng radian. Khoảng cách đóng góp $u_\mathrm{r}(d)$, dù góc là bao nhiêu. Vì vậy với một $u(\theta)$ cố định, góc đóng góp ít nhất ở nơi $\sin 2\theta$ lớn nhất, tại $2\theta = 90$ độ. Góc tốt nhất là $\theta = 45$ độ, nơi thành phần là $2u(\theta)$, và chỗ đứng tốt nhất ở một khoảng cách bằng chiều cao.

Cực tiểu này phẳng. Từ 30 đến 60 độ, $\sin 2\theta \geq 0{,}866$, nên góc đóng góp nhiều hơn ở 45 độ không quá 15 phần trăm. Dưới 10 độ và trên 80 độ, nó đóng góp gấp ba lần trở lên. @fig:prp-best-angle vẽ đường cong này.

::: example ex:prp-tree (Chiều cao của một cái cây)
Từ $d = \qty{20.00}{m}$, đo với $u(d) = \qty{0.02}{m}$, ngọn của một cái cây ở $\theta = 40^\circ$ với $u(\theta) = 0{,}5^\circ$. Tìm $H$ và $u_\mathrm{c}(H)$, và lợi ích của việc đứng ở 45 độ.

*Ước lượng.* $\tan 40^\circ$ gần 0,84, nên $H$ gần 17 m. Khoảng cách biết tới 0,1 phần trăm. Góc đóng góp $2 \times 0{,}0087/\sin 80^\circ$, khoảng 1,8 phần trăm. Vậy $u_\mathrm{c}(H)$ gần 0,3 m, gần như toàn bộ từ góc.

*Giải.* $H = \qty{20.00}{m} \times \tan 40^\circ = \qty{16.7820}{m}$. Các hệ số là $c_d = \tan 40^\circ = 0{,}83910$ và $c_\theta = \qty{20.00}{m}/\cos^2 40^\circ = \qty{34.0818}{m/rad}$. Với $u(\theta) = 0{,}5 \times \pi/180 = \qty{0.0087266}{rad}$, các thành phần là
$$ u_d(H) = 0.83910 \times \qty{0.02}{m} = \qty{0.016782}{m} , \qquad u_\theta(H) = \qty{34.0818}{m/rad} \times \qty{0.0087266}{rad} = \qty{0.29742}{m} . $$
Theo @eq:prp-law, $u_\mathrm{c}(H) = \qty{0.29789}{m}$, tức 1,78 phần trăm. Ngọn cây ở cao hơn điện thoại $H = \qty{16.78}{m}$, với $u_\mathrm{c}(H) = \qty{0.30}{m}$.

*Kiểm tra.* Ở 45 độ, bạn đứng tại $d = \qty{16.782}{m}$, nơi $c_d = 1$ và $c_\theta = 2d$. Khi đó $u_\mathrm{c}(H) = \qty{0.29358}{m}$, chỉ tốt hơn 1,4 phần trăm. Ở 40 độ bạn đã ở gần đáy phẳng của @fig:prp-best-angle.
:::

::: figure fig:prp-best-angle {fig=f2-06-best-angle width=0.9 interactive=tree-height}
Độ bất định chuẩn tương đối của chiều cao một cái cây theo góc ngắm, với $u(\theta) = 0{,}5$ độ và $u_\mathrm{r}(d) = 0{,}1$ phần trăm (@ex:prp-tree). Thành phần của góc, $2u(\theta)/\sin 2\theta$, là một chữ U với cực tiểu 1,75 phần trăm ở 45 độ. Khoảng cách cho một đường nằm ngang ở 0,1 phần trăm. Giá trị tổng hợp nằm cao hơn chữ U một chút. Các dấu đánh dấu cái cây của @ex:prp-tree ở 40 độ, 1,78 phần trăm, và dải tô màu từ 30 đến 60 độ, nơi góc đóng góp nhiều nhất 2,02 phần trăm.
:::

## Chiều dài tốt nhất của một con lắc

Một con lắc chiều dài $L$ có chu kì $T = 2\pi \sqrt{L/g}$. Với một thước dây có $u(L) = \qty{2}{mm}$ và một lần bấm giờ bằng tay 20 chu kì, cả hai thành phần đều giảm khi $L$ tăng. Chiều dài cho $u(L)/L$, giảm theo $1/L$. Chu kì cho $2u_\mathrm{run}/(20\,T)$, giảm theo $1/\sqrt{L}$ vì $T$ tăng theo $\sqrt{L}$. @fig:prp-best-length vẽ chúng.

| $L$ (m) | Chiều dài (%) | Chu kì (%) | $u_\mathrm{r}(g)$ (%) |
| --- | --- | --- | --- |
| 0,25 | 0,800 | 0,705 | 1,066 |
| 0,5 | 0,400 | 0,498 | 0,639 |
| 0,8 | 0,250 | 0,394 | 0,467 |
| 1,5 | 0,133 | 0,288 | 0,317 |
| 2,5 | 0,080 | 0,223 | 0,237 |

Ở đây một con lắc dài hơn luôn tốt hơn, nhưng lợi ích chậm dần. Quá khoảng 0,3 m, chu kì chiếm ưu thế, và nó chỉ giảm theo $1/\sqrt{L}$. Đi từ 1,5 m lên 2,5 m cần một điểm treo cao hơn nhiều và chỉ lợi được một phần tư. Bấm giờ 40 chu kì thay vì 20 làm thành phần của chu kì giảm một nửa ở mọi chiều dài. Câu hỏi thiết kế không phải là "đầu vào nào tệ nhất" mà là "thay đổi nào rẻ nhất so với lợi ích của nó".

::: figure fig:prp-best-length {fig=f2-06-best-length width=0.9}
Các thành phần của $u_\mathrm{r}(g)$ theo chiều dài của một con lắc, từ 0,2 đến 3 m, với $u(L) = \qty{2}{mm}$ và một lần bấm giờ bằng tay 20 chu kì. Cả hai trục theo thang lôgarit. Chiều dài cho một đường có độ dốc $-1$, chu kì một đường có độ dốc $-1/2$, và giá trị tổng hợp, vẽ nét đậm, nằm trên cả hai. Hai thành phần bằng nhau tại $L = \qty{0.32}{m}$. Năm chiều dài của bảng được đánh dấu trên đường tổng hợp.
:::

::: check chk:prp-design
1. Với $u_\mathrm{run} = \qty{0.0707}{s}$, bạn phải bấm giờ bao nhiêu chu kì 2,0 s để biết $T$ tới 1 ms?
2. Một tòa nhà cao 30 m. Bạn nên đứng ở đâu để ngắm nóc của nó, và góc đóng góp bao nhiêu vào $u_\mathrm{r}(H)$ với $u(\theta) = 1$ độ?
3. Từ bảng, cách nào làm $u_\mathrm{r}(g)$ giảm nhiều hơn tại $L = \qty{0.5}{m}$: một thước dây với $u(L) = \qty{1}{mm}$ hay bấm giờ 40 chu kì?
:::
