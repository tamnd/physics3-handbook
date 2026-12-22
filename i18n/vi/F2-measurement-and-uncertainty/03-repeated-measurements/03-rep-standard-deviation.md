---
title: Độ lệch chuẩn thực nghiệm
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/03-rep-standard-deviation.md
source_hash: "39683b7f"
translator: agent
reviewed_by: ""
---

Độ trải của các số đọc cần một con số thứ hai. Con số tự nhiên là độ lớn điển hình của một độ lệch $q_k - \bar{q}$, nhưng các độ lệch có tổng bằng không, nên trung bình của chúng vô dụng. Hãy bình phương chúng trước, lấy trung bình, rồi lấy căn bậc hai. Với một thay đổi, số chia $n - 1$ thay cho $n$, ta được **độ lệch chuẩn thực nghiệm** [@jcgm2008gum; @jcgm2012vim]:
$$ s(q_k) = \sqrt{ \frac{1}{n - 1} \sum_{k=1}^{n} (q_k - \bar{q})^2 } . $$ {#eq:rep-s}
Bình phương của nó, $s^2(q_k)$, là phương sai thực nghiệm. Đối số $q_k$ nhắc rằng $s$ mô tả các số đọc đơn lẻ, không phải giá trị trung bình.

::: example ex:rep-ten-timings (Mười lần bấm giờ một dao động)
Mười lần bấm giờ mô phỏng đầu tiên của @fig:rep-opening là 1,76, 1,74, 1,75, 1,81, 1,59, 1,88, 1,78, 1,86, 1,77 và 1,80 s. Tìm độ lệch chuẩn thực nghiệm của chúng.

*Ước lượng.* Phần lớn các lần bấm nằm trong khoảng 0,05 s quanh tâm, và một lần nằm thấp hơn tâm 0,18 s, nên $s$ lớn hơn 0,05 s một chút.

*Các độ lệch.* Với $\bar{q} = 1{,}774$ s (@sec:rep-mean), các độ lệch tính bằng giây là $-0{,}014$, $-0{,}034$, $-0{,}024$, $0{,}036$, $-0{,}184$, $0{,}106$, $0{,}006$, $0{,}086$, $-0{,}004$ và $0{,}026$. Chúng có tổng bằng không, như phải thế.

*Tổng bình phương.* Các bình phương cộng lại thành $S(\bar{q}) = 0{,}056\,44\ \mathrm{s}^2$. Lần bấm 1,59 s góp 0,033 86 trong đó, hơn một nửa.

*Độ lệch chuẩn.* Theo @eq:rep-s,
$$ s(q_k) = \sqrt{ \frac{\qty{0.05644}{s^2}}{9} } = \qty{0.0792}{s} . $$

*Kiểm tra.* Giá trị này gần với 0,07 s dự kiến từ hai cú bấm, mỗi cú có độ tản 0,05 s (@sec:rep-scatter). Với số chia 10, nó sẽ là 0,0751 s, nhỏ hơn 5 phần trăm.
:::

## Tại sao là $n - 1$

Các độ lệch được lấy từ giá trị trung bình $\bar{q}$, không phải từ tâm thực $\mu$ của các số đọc, mà bạn không biết. Theo @eq:rep-squares, tổng bình phương quanh $\mu$ là
$$ S(\mu) = S(\bar{q}) + n (\bar{q} - \mu)^2 , $$
nên tổng quanh giá trị trung bình luôn là tổng nhỏ hơn trong hai tổng. Lấy kì vọng trên nhiều tập $n$ số đọc. Mỗi số đọc có phương sai $\sigma^2$, nên $S(\mu)$ có kì vọng $n\sigma^2$. Giá trị trung bình có phương sai $\sigma^2/n$ nếu các số đọc độc lập (@eq:rep-var-mean trong @sec:rep-standard-error), nên $n(\bar{q} - \mu)^2$ có kì vọng $\sigma^2$. Phần còn lại cho $S(\bar{q})$ là
$$ \langle S(\bar{q}) \rangle = n\sigma^2 - \sigma^2 = (n - 1)\sigma^2 . $$
Chia cho $n - 1$ làm $s^2$ đúng tính trung bình: kì vọng của nó là $\sigma^2$. Chia cho $n$ sẽ làm nó nhỏ quá, theo hệ số $(n - 1)/n$.

Một cách nói khác: $n$ độ lệch không tự do. Chúng phải có tổng bằng không, nên khi bạn biết $n - 1$ độ lệch, độ lệch cuối cùng đã cố định. Giá trị trung bình đã dùng hết một trong $n$ phần thông tin, và còn lại $\nu = n - 1$ phần để cho biết độ trải. Đó là số bậc tự do của $s$. Với một số đọc thì không còn bậc nào, và $s$ không xác định: một số đọc không nói gì về độ tản.

Hệ số này quan trọng khi $n$ nhỏ. Với $n = 2$, hai số chia khác nhau 2 lần ở $s^2$ và $\sqrt{2}$ lần ở $s$. Với $n = 20$, chúng khác nhau 2,6 phần trăm ở $s$, nhỏ hơn nhiều so với độ tản của chính $s$.

## $s$ ước lượng điều gì

Các số đọc đến từ một quá trình, ở đây là ngón tay cái của bạn bấm giờ một dao động, và quá trình có một độ lệch chuẩn $\sigma$ mà bạn không biết. Độ lệch chuẩn thực nghiệm là một ước lượng của $\sigma$. Lấy thêm số đọc thì $s$ không co lại; nó ổn định gần $\sigma$.

Gần đến đâu? @fig:rep-s-spread cho thấy các giá trị của $s$ từ nhiều tập số đọc mô phỏng với $\sigma = 0{,}0707$ s, cho $n = 3$, 10 và 30. Với $n = 3$, các giá trị của $s$ trải từ gần không đến hai lần $\sigma$. Với $n = 30$, khoảng hai phần ba trong số chúng nằm trong phạm vi 13 phần trăm quanh nó. Nếu các sai số theo một phân bố chuẩn, độ lệch chuẩn tương đối của $s$ vào khoảng
$$ \frac{\sigma(s)}{\sigma} \approx \frac{1}{\sqrt{2(n - 1)}} , $$ {#eq:rep-rel-s}
tức là 0,50 với $n = 3$, 0,24 với $n = 10$ và 0,13 với $n = 30$. Công thức gần đúng tốt khi $n$ từ khoảng 10 trở lên; với $n$ nhỏ hơn, nó chỉ là một chỉ dẫn. Đó là quy tắc $\nu \approx \tfrac12 (\Delta u/u)^{-2}$ của @sec:ins-type-b đọc theo chiều ngược lại.

::: figure fig:rep-s-spread {fig=f2-03-s-spread width=1}
Độ lệch chuẩn thực nghiệm từ các tập số đọc mô phỏng với $\sigma = 0{,}0707$ s. Mỗi hình là một biểu đồ tần số của $s$ từ 10 000 tập $n$ số đọc theo phân bố chuẩn: (a) $n = 3$, (b) $n = 10$, (c) $n = 30$. Một đường thẳng đứng đánh dấu $\sigma$. Độ trải của $s$ hẹp lại khi $n$ tăng, và tâm của nó vẫn ở gần $\sigma$.
:::

Hai hệ quả quan trọng trong thực hành. Thứ nhất, một $s$ từ năm số đọc bất định khoảng $1/\sqrt{8} = 35$ phần trăm, nên đừng nêu nó đến ba chữ số. Thứ hai, $s$ chỉ đúng tính trung bình ở bình phương của nó: trung bình của chính $s$ hơi nhỏ hơn $\sigma$, 11 phần trăm với $n = 3$ và 3 phần trăm với $n = 10$. GUM dùng $s$ như nó vốn là, và Chương 13 tính đến $n$ nhỏ qua số bậc tự do.

::: check chk:rep-s
1. Ba số đọc là 4, 6 và 8. Tìm $s$ với số chia $n - 1$ và với $n$.
2. Bạn bấm giờ một dao động 100 lần thay vì 10 lần. Điều gì xảy ra với $s$?
3. Khoảng bao nhiêu số đọc cho một $s$ đáng tin đến 10 phần trăm?
:::
