---
title: Sai số hệ thống là gì
source: content/F2-measurement-and-uncertainty/12-systematic-errors/01-sys-what.md
source_hash: "a304d1bd"
translator: agent
reviewed_by: ""
---

Chương 3 cho thấy giá trị trung bình của $n$ số đọc tản ít hơn một số đọc $\sqrt{n}$ lần (@sec:rep-standard-error). Quy tắc đó có một điều kiện: sai số của các số đọc phải có trung bình bằng không. Có những sai số không như thế. Chúng đẩy mọi số đọc về cùng một phía, và trung bình của một nghìn số đọc vẫn giữ nguyên chúng.

## Một sai số không mất đi khi lấy trung bình

Viết mỗi số đọc thành giá trị của đại lượng đo cộng với hai sai số:
$$ x_k = \mu + b + e_k , \qquad k = 1, \dots, n . $$ {#eq:sys-model}
Ở đây $\mu$ là giá trị của đại lượng đo và $b$ là một sai số như nhau trong mọi số đọc. Các $e_k$ là những sai số độc lập có trung bình bằng không và độ lệch chuẩn $\sigma$. VIM gọi $b$ là **sai số hệ thống** [@jcgm2012vim]. Đó là phần sai số giữ không đổi trong các số đọc lặp lại, hoặc thay đổi theo một cách có thể đoán trước. Các $e_k$ là các sai số ngẫu nhiên. Một ước lượng của $b$ được gọi là độ chệch.

Lấy trung bình các số đọc. Giá trị trung bình là $\bar{x} = \mu + b + \bar{e}$, và vì mỗi $e_k$ có trung bình bằng không,
$$ \langle \bar{x} \rangle = \mu + b , \qquad \sigma(\bar{x}) = \frac{\sigma}{\sqrt{n}} . $$ {#eq:sys-mean}
Kết quả thứ nhất đúng với mọi $n$, nên giá trị trung bình tiến tới $\mu + b$ chứ không tới $\mu$. Kết quả thứ hai cho biết nó tiến tới nhanh đến đâu. Sai số của giá trị trung bình, $\bar{x} - \mu = b + \bar{e}$, có trung bình bình phương
$$ \langle (\bar{x} - \mu)^2 \rangle = b^2 + \frac{\sigma^2}{n} . $$ {#eq:sys-mse}
Thêm số đọc làm số hạng thứ hai nhỏ lại và để nguyên số hạng thứ nhất. Khi $\sigma/\sqrt{n}$ đã xuống dưới $\lvert b \rvert$, các số đọc thêm hầu như không đem lại gì.

Độ tản của các số đọc cho thấy $\sigma$ và không nói gì về $b$. Mọi số đọc của @fig:sys-dots (b) đều dời đi cùng một lượng, và các chấm trông gọn gàng y như các chấm của (a). Vì vậy đánh giá loại A của Chương 3 không thể tìm ra một sai số hệ thống. Chỉ một thay đổi điều kiện, một phương pháp thứ hai hoặc một giá trị đã biết mới làm được việc đó (@sec:sys-finding).

::: figure fig:sys-dots {fig=f2-12-dots width=1}
Mười số đọc mô phỏng của một chiều dài bằng thước dây thép, vẽ thành các chấm trên một trục tính bằng milimét, đo từ chiều dài thật. (a) Thước ở 20 °C: các chấm tản quanh không với $s = 1{,}5$ mm. (b) Mười số đọc của @ex:sys-tape, cũng thước đó phơi nắng ở 35 °C: các chấm tản nhiều như thế, quanh $-4{,}9$ mm. Một đường nét đứt tại không đánh dấu chiều dài thật, và một thanh phía trên mỗi hàng đánh dấu giá trị trung bình với $\pm 2$ độ bất định chuẩn của trung bình.
:::

@fig:sys-offset cho thấy @eq:sys-mean khi áp dụng. Giá trị trung bình của các số đọc mô phỏng ổn định dần khi $n$ tăng, và nó ổn định ở một giá trị sai. Dải $\pm 2\sigma/\sqrt{n}$ của nó hẹp lại quanh $\mu + b$, và không bao giờ phủ $\mu$.

::: figure fig:sys-offset {fig=f2-12-offset width=1 interactive=sys-offset}
Giá trị trung bình tích lũy của tối đa 1000 số đọc mô phỏng bằng thước ở 35 °C, với $\sigma = 1{,}5$ mm và $b = -4{,}91$ mm. Nó được vẽ theo số lần đọc $n$ trên một trục logarit từ 1 đến 1000. Lúc đầu giá trị trung bình dao động rồi ổn định gần $b$. Một dải tô màu $\pm 2\sigma/\sqrt{n}$ quanh $b$ hẹp lại khi $n$ tăng. Một đường nét đứt tại không đánh dấu chiều dài thật, và dải không bao giờ chạm tới nó.
:::

## Hiệu chính và độ bất định của nó

Một hiệu ứng hệ thống mà bạn biết thì nhận một hiệu chính, giá trị cộng vào kết quả để bù cho hiệu ứng đó (@sec:ins-calibration). GUM yêu cầu hiệu chính kết quả cho mọi hiệu ứng hệ thống đã biết và đáng kể [@jcgm2008gum]. Hiệu chính không bao giờ được biết chính xác, vì nó đến từ một mô hình và từ các đầu vào có độ bất định riêng. Vì vậy nó đi vào mô hình đo như một đầu vào, có một ước lượng và một độ bất định chuẩn. Hiệu chính loại bỏ phần đã biết của $b$, còn độ bất định của nó ở lại trong bảng ngân sách.

::: example ex:sys-tape (Thước dây thép ngoài nắng)
Một thước dây thép được hiệu chuẩn ở 20 °C. Ngoài nắng, nó đọc một chiều dài mười lần, với giá trị trung bình $\bar{x} = \qty{28.4500}{m}$ và $s = \qty{1.5}{mm}$. Một nhiệt kế cho nhiệt độ của thước là $t = 35{,}0$ °C, với $u(t) = 1{,}0$ °C. Thép giãn nở với $\alpha = 11{,}5 \times 10^{-6}$ trên một kelvin, với $u(\alpha) = 1{,}0 \times 10^{-6}$ trên một kelvin. Tìm chiều dài đã hiệu chính và độ bất định chuẩn của nó.

*Ước lượng.* Thước nóng dài hơn, nên các vạch của nó cách xa nhau hơn, và nó đọc thiếu. Nó đọc thiếu khoảng $28 \text{ m} \times 10^{-5} \times 15$, gần 5 mm.

*Mô hình.* Chiều dài là $L = \bar{x}\,(1 + \alpha\,\Delta t)$ với $\Delta t = t - 20$ °C. Vậy hiệu chính là $c = \bar{x}\,\alpha\,\Delta t = 28{,}4500 \times 11{,}5 \times 10^{-6} \times 15{,}0\ \mathrm{m} = \qty{4.908}{mm}$, và $L = \qty{28.4549}{m}$.

*Độ bất định của hiệu chính.* Nhiệt độ cho $\bar{x}\,\alpha\,u(t) = \qty{0.327}{mm}$. Hệ số giãn nở cho $\bar{x}\,u(\alpha)\,\Delta t = \qty{0.427}{mm}$. Cộng theo cầu phương, $u(c) = \qty{0.538}{mm}$.

*Kết hợp.* Giá trị trung bình của mười số đọc có $u = 1{,}5/\sqrt{10}\ \mathrm{mm} = \qty{0.474}{mm}$. Vậy $u_\mathrm{c}(L) = \sqrt{0{,}474^2 + 0{,}538^2}\ \mathrm{mm} = \qty{0.717}{mm}$.

*Ý nghĩa.* Hiệu chính lớn gấp mười lần độ bất định chuẩn của giá trị trung bình. Bỏ nó đi thì kết quả sai 4,9 mm, với độ bất định công bố là 0,47 mm. Đưa nó vào thì độ bất định tăng lên 0,72 mm, và giờ nó phủ được sai số. Một hiệu chính có thể làm tăng độ bất định mà vẫn cho kết quả tốt hơn.
:::

::: figure fig:sys-correction {fig=f2-12-correction width=1}
Thước dây của @ex:sys-tape trên một trục số tính bằng mét, từ 28,448 m đến 28,458 m. Giá trị trung bình của các số đọc, 28,4500 m, có một thanh ngắn $\pm 1$ độ bất định chuẩn, 0,47 mm. Một mũi tên dài 4,91 mm đi từ đó tới chiều dài đã hiệu chính, 28,4549 m, có một thanh dài hơn, $\pm 0{,}72$ mm.
:::

Nhiệt độ trong ví dụ đặt ra thêm một câu hỏi. Một nhiệt kế trong không khí đọc nhiệt độ của không khí, còn một thước phơi nắng có thể nóng hơn. Khoảng chênh đó sẽ là một hiệu ứng hệ thống thứ hai, nằm bên trong hiệu ứng thứ nhất. Không gì trong các số đọc cho thấy nó, nên bạn chỉ tìm ra nó khi tự hỏi thước có thể khác mô hình ở chỗ nào.

## Hiệu ứng đã biết và chưa biết

Sai số có hai loại, ngẫu nhiên và hệ thống, nhưng độ bất định thì không. GUM chia các cách đánh giá độ bất định theo phương pháp, loại A và loại B, chứ không theo loại sai số đứng sau chúng. Hiệu chính của thước có một độ bất định loại B. Giá trị trung bình của các số đọc có một độ bất định loại A. Hai độ bất định kết hợp theo cùng một cách.

Các hiệu ứng hệ thống bạn đã nghĩ tới thì được hiệu chính, và các hiệu chính mang theo độ bất định. Các hiệu ứng chưa ai nghĩ tới là chuyện khác. Chúng không có hiệu chính và không có dòng nào trong bảng ngân sách, nên độ bất định công bố bỏ sót chúng. Đó là các **hiệu ứng hệ thống chưa biết**, và không gì bên trong một phép đo có thể làm lộ ra chúng. Phần còn lại của chương cho thấy về sau người ta đã tìm ra chúng như thế nào, bằng cách so sánh các phép đo với nhau.

::: check chk:sys-what
1. Mỗi số đọc của một cái cân cao hơn 2,0 g, và các sai số ngẫu nhiên của nó có $\sigma = \qty{0.5}{g}$. Giá trị trung bình của 4 số đọc và của 400 số đọc tiến tới đâu, và mỗi giá trị tản bao nhiêu?
2. Trong @ex:sys-tape, đầu vào nào cho phần lớn hơn của $u(c)$? Điều gì sẽ làm nó giảm một nửa?
3. Vì sao độ tản của các số đọc trong @fig:sys-dots (b) không báo hiệu gì về sự dời?
:::
