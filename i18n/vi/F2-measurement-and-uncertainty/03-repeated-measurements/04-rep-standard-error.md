---
title: Độ lệch chuẩn của giá trị trung bình
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/04-rep-standard-error.md
source_hash: "460715fe"
translator: agent
reviewed_by: ""
---

Độ trải của các số đọc đơn lẻ không co lại khi bạn lấy thêm số đọc. Nhưng giá trị trung bình của nhiều số đọc rơi gần tâm hơn, vì các sai số triệt tiêu nhau một phần. Gần hơn bao nhiêu, và trong những điều kiện nào?

## Quy luật $1/\sqrt{n}$

Giá trị trung bình là tổng các số đọc chia cho $n$. Phương sai của một tổng là tổng của mọi phương sai và hiệp phương sai của các số hạng của nó (math3:P1, Chương 4), nên
$$ \sigma^2(\bar{q}) = \frac{1}{n^2} \sum_{j=1}^{n} \sum_{k=1}^{n} \operatorname{cov}(q_j, q_k) . $$ {#eq:rep-var-mean-general}
$n$ số hạng với $j = k$ là các phương sai, mỗi số hạng bằng $\sigma^2$. Nếu các số đọc độc lập, mọi hiệp phương sai với $j \neq k$ bằng không, và
$$ \sigma^2(\bar{q}) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} , \qquad \sigma(\bar{q}) = \frac{\sigma}{\sqrt{n}} . $$ {#eq:rep-var-mean}
Bạn không biết $\sigma$, nên hãy đặt ước lượng $s(q_k)$ của nó vào chỗ của nó. Kết quả là độ lệch chuẩn thực nghiệm của giá trị trung bình, còn gọi là **sai số chuẩn** [@jcgm2008gum]:
$$ s(\bar{q}) = \frac{s(q_k)}{\sqrt{n}} . $$ {#eq:rep-standard-error}
Với mười lần bấm giờ của @ex:rep-ten-timings, $s(\bar{q}) = \qty{0.0792}{s}/\sqrt{10} = \qty{0.0250}{s}$. Một lần bấm giờ đơn lẻ tản 0,079 s; giá trị trung bình của mười lần, 0,025 s.

@eq:rep-standard-error đúng với ba điều kiện, và mỗi điều kiện có cách sai riêng của nó:

- Các số đọc độc lập: sai số của số này không cho bạn biết gì về sai số của số tiếp theo.
- Chúng đến từ một phân bố: cùng một tâm và cùng một độ trải cho mọi số đọc, như trong điều kiện lặp lại.
- Độ tản lớn so với độ phân giải của màn hiển thị, để các số đọc khác nhau.

Khi đó độ trải của giá trị trung bình giảm theo $1/\sqrt{n}$. @fig:rep-root-n kiểm tra điều này trên các lần bấm giờ mô phỏng. Để giảm $s(\bar{q})$ đi một nửa, hãy lấy gấp bốn lần số số đọc; để được lợi 10 lần, gấp một trăm lần.

::: figure fig:rep-root-n {fig=f2-03-root-n width=1 interactive=mean-of-n}
Quy luật $1/\sqrt{n}$ trong các lần bấm giờ mô phỏng với $\sigma = 0{,}0707$ s. (a) Các biểu đồ tần số của 10 000 giá trị trung bình của $n$ lần bấm giờ với $n = 1$, 4 và 16, trên cùng một thang. Mỗi lần $n$ tăng gấp bốn, độ rộng giảm một nửa. (b) Độ lệch chuẩn của các giá trị trung bình theo $n$ trên các trục logarit, dưới dạng các chấm, và đường $\sigma/\sqrt{n}$ có độ dốc $-1/2$.
:::

::: example ex:rep-how-many (Bao nhiêu lần bấm giờ)
Các lần bấm giờ một dao động của bạn có $s(q_k) = 0{,}0727$ s, từ hai mươi lần bấm của @fig:rep-opening. Bạn phải lấy trung bình bao nhiêu lần bấm để đưa $s(\bar{q})$ xuống dưới 0,01 s, độ phân giải của đồng hồ bấm giây?

*Ước lượng.* Tỉ số của 0,07 s và 0,01 s là 7, nên bạn cần khoảng $7^2 \approx 50$ lần bấm.

*Giải.* Theo @eq:rep-standard-error, $s/\sqrt{n} < \qty{0.01}{s}$ đòi hỏi
$$ n > \left( \frac{\qty{0.0727}{s}}{\qty{0.01}{s}} \right)^2 = 52.9 , $$
nên ít nhất 53 lần bấm. (Giá trị chưa làm tròn $s = 0{,}072\,712$ s cho cùng kết quả.)

*Kiểm tra.* Điều này giả thiết rằng $s$ không đổi, ngón tay cái của bạn không mỏi, và các lần bấm vẫn độc lập. Từ lâu trước 53 lần bấm, một sai số chung cho mọi lần bấm có thể quan trọng hơn (@sec:rep-pendulum-timing-lab).
:::

## Nơi quy luật dừng lại

Mỗi điều kiện đều có lúc sai trong thực tế, và mỗi trường hợp sai có một hình (@fig:rep-law-fails).

*Độ phân giải.* Nếu độ tản nhỏ hơn nhiều so với độ phân giải, mọi số đọc hiện cùng một con số. Khi đó $s = 0$, và @eq:rep-standard-error cho một giá trị trung bình không có độ bất định. Nhưng sai số làm tròn là như nhau trong mọi số đọc, nên nó không bị trung bình hóa đi. Độ bất định của giá trị trung bình không thể giảm dưới thành phần loại B $\delta x/\sqrt{12}$ (@sec:ins-rectangular). Hình (a) cho thấy mức sàn này. Chỉ khi độ tản vượt quá khoảng nửa bước thì các sai số làm tròn mới gần như độc lập. Khi còn nghi ngờ, hãy giữ cả hai thành phần.

*Độ trôi.* Nếu tâm dịch chuyển trong khi bạn lặp lại, các số đọc không đến từ một phân bố. Một sợi dây giãn ra hay một ngón tay cái mỏi dần đều gây trôi. Khi đó giá trị trung bình của nhiều số đọc hơn ước lượng giá trị trung bình trên một thời gian dài hơn. Trong hình (b), giá trị trung bình của $n$ số đọc của một đại lượng bị trôi đi xa dần giá trị lúc bắt đầu, và sai số của nó thôi giảm.

*Các số đọc tương quan.* Giả sử mỗi số đọc bắt đầu từ số trước, để một phần sai số của nó được mang sang. Khi đó các hiệp phương sai trong @eq:rep-var-mean-general khác không. Nếu mọi cặp số đọc có cùng hệ số tương quan $\rho$,
$$ \sigma^2(\bar{q}) = \frac{\sigma^2}{n} \bigl[ 1 + (n - 1)\rho \bigr] , $$ {#eq:rep-var-mean-rho}
biểu thức này tiến tới $\rho\sigma^2$ khi $n$ lớn, không tới không. Một phần sai số mà mọi số đọc cùng chịu thì không bị trung bình hóa đi. Hình (c) cho thấy một mô phỏng trong đó mỗi sai số giữ lại 80 phần trăm sai số trước. Với $n = 100$, độ trải của giá trị trung bình lớn gấp ba lần $\sigma/\sqrt{n}$, và giá trị $s/\sqrt{n}$ từ một tập số đọc không báo cho bạn biết.

::: figure fig:rep-law-fails {fig=f2-03-law-fails width=1 interactive=law-fails}
Ba cách quy luật $1/\sqrt{n}$ sai. Mỗi hình cho thấy sai số căn quân phương của 2000 giá trị trung bình của $n$ số đọc mô phỏng theo $n$ trên các trục logarit, với đường $\sigma/\sqrt{n}$ để so sánh. Trong hình động, cùng sai số này được tính từ các công thức, không từ các giá trị trung bình mô phỏng. (a) Một màn hiển thị có bước $4\sigma$, và các giá trị thực trải trên một bước: đường cong chững lại ở một mức sàn. (b) Một tâm trôi $\sigma/10$ từ số đọc này sang số đọc tiếp theo, với sai số tính từ giá trị lúc bắt đầu: đường cong ngóc lên. (c) Các sai số trong đó mỗi sai số giữ lại 80 phần trăm sai số trước: đường cong nằm trên đường thẳng một hệ số gần 3.
:::

Tương quan cũng có thể có lợi. Nếu tương quan âm, như khi sai số của một số đọc được bù lại một phần ở số tiếp theo, @eq:rep-var-mean-general cho một phương sai nhỏ hơn $\sigma^2/n$. Ví dụ tiếp theo là trường hợp thường gặp nhất.

::: example ex:rep-ten-swings (Mười dao động hay một dao động mười lần)
Mỗi cú bấm của ngón tay cái bạn có một sai số độc lập với độ lệch chuẩn $\sigma_\mathrm{c} = 0{,}05$ s. So sánh ba cách tìm chu kì $T$. (a) Giá trị trung bình của mười lần bấm giờ riêng rẽ một dao động. (b) Một lần bấm giờ mười dao động, chia cho 10. (c) Một lượt mười dao động với nút ghi vòng được bấm ở cuối mỗi dao động, và giá trị trung bình của mười thời gian vòng.

*Ước lượng.* Mỗi lần bấm giờ đều có hai cú bấm, nhưng (b) chia sai số của chúng cho 10.

*(a).* Mỗi lần bấm giờ có sai số $e_\mathrm{stop} - e_\mathrm{start}$, với độ lệch chuẩn $\sqrt{2}\,\sigma_\mathrm{c} = 0{,}0707$ s. Mười lần bấm độc lập, nên theo @eq:rep-var-mean giá trị trung bình có $\sigma(\bar{T}) = \qty{0.0707}{s}/\sqrt{10} = \qty{0.0224}{s}$.

*(b).* Lần bấm giờ mười dao động có cùng sai số hai cú bấm, 0,0707 s, nhưng chu kì là một phần mười của nó: $\sigma(T) = \qty{0.0707}{s}/10 = \qty{0.00707}{s}$. Kết quả này tốt hơn (a) $\sqrt{10} = 3{,}16$ lần, với cùng công sức.

*(c).* Vòng thứ $k$ là $T + e_k - e_{k-1}$, trong đó $e_k$ là sai số của cú bấm $k$. Hai vòng kề nhau có chung một cú bấm với dấu ngược nhau, nên hiệp phương sai của chúng là $-\sigma_\mathrm{c}^2$ và hệ số tương quan của chúng là $-1/2$. Trong giá trị trung bình của mười vòng, các cú bấm ở giữa triệt tiêu:
$$ \bar{T} = T + \frac{e_{10} - e_0}{10} , $$
giống như (b). Nhưng @eq:rep-standard-error áp dụng cho mười vòng sẽ cho $\qty{0.0707}{s}/\sqrt{10} = \qty{0.0224}{s}$, lớn quá $\sqrt{10}$ lần, vì nó bỏ qua các hiệp phương sai.

*Kiểm tra.* Cách (b) thắng nếu chu kì giữ nguyên qua mười dao động, các dao động được đếm đúng, và sai số bấm không phụ thuộc vào độ dài của lần bấm giờ. Đếm nhầm cho một sai số 10 phần trăm, mà một lần lặp lại sẽ làm lộ ra.
:::

::: check chk:rep-standard-error
1. Hai mươi lăm số đọc có $s = 0{,}30$ mm. Tìm $s(\bar{q})$.
2. Bao nhiêu số đọc đưa $s(\bar{q})$ xuống một phần ba của $s$?
3. Mọi cặp trong 100 số đọc có hệ số tương quan 0,1. $\sigma(\bar{q})$ lớn hơn $\sigma/\sqrt{100}$ bao nhiêu lần?
:::
