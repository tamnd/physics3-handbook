---
title: Từ biểu đồ tần số đến mật độ
source: content/F2-measurement-and-uncertainty/04-distributions/01-dis-histograms.md
source_hash: "dd81dda4"
translator: agent
reviewed_by: ""
---

Mỗi số đọc của @fig:dis-opening khác gia tốc thực một lượng bằng sai số của nó. VIM chia một sai số thành hai phần [@jcgm2012vim]. Một **sai số ngẫu nhiên** là phần thay đổi theo một cách không dự đoán được khi lặp lại phép đo. TCVN 6165:2009 cũng gọi nó là *sai số ngẫu nhiên*. Một sai số hệ thống là phần giữ nguyên hoặc thay đổi theo một cách dự đoán được. Các số đọc lặp lại chỉ cho thấy phần ngẫu nhiên: độ lớn của nó là độ trải của một biểu đồ tần số, và quy luật của nó là hình dạng. Mục này biến hình dạng thành một con số mà bạn có thể tính toán với nó.

## Các khoảng và các số đếm

Chia trục thành các khoảng có độ rộng $\Delta$ và đếm các số đọc trong mỗi khoảng. Chiều cao các cột phụ thuộc vào những lựa chọn không liên quan gì đến chiếc điện thoại. Lấy gấp đôi số số đọc thì mọi cột cao lên khoảng gấp đôi. Làm các khoảng rộng gấp đôi thì mọi cột lại cao lên khoảng gấp đôi. Để so sánh các biểu đồ tần số, hãy chia cho cả hai đại lượng này. Với khoảng $j$ chứa $n_j$ trong $N$ số đọc, chiều cao
$$ \hat{f}_j = \frac{n_j}{N\Delta} $$ {#eq:dis-density-estimate}
là tỉ lệ số đọc trên một đơn vị của trục. Nó có đơn vị là một chia cho đơn vị của số đọc, ở đây là 1/(m/s²). Tổng diện tích các cột, $\sum_j \hat{f}_j \Delta$, bằng 1.

@fig:dis-bin-widths cho thấy 10 000 số đọc của điện thoại trong các khoảng có ba độ rộng. Các khoảng hẹp chỉ chứa ít số đọc, và chiều cao nhảy từ khoảng này sang khoảng khác chừng $\sqrt{n_j}$ (@sec:dis-poisson cho thấy vì sao). Các khoảng rộng làm phẳng các bước nhảy, nhưng chúng cũng làm phẳng cả hình dạng: một khoảng rộng bằng độ trải không cho thấy gì. Giữa hai trường hợp đó có một độ rộng cho thấy hình dạng. Một quy tắc thường dùng lấy khoảng $\sqrt{N}$ khoảng trên toàn miền của các số đọc. Nó giả thiết một cái bướu trơn duy nhất, và nó chỉ là điểm khởi đầu.

::: figure fig:dis-bin-widths {fig=f2-04-bin-widths width=1 interactive=histogram-density}
10 000 số đọc mô phỏng của @fig:dis-opening dưới dạng mật độ, tức số đếm trên một số đọc trên một đơn vị gia tốc, trong các khoảng có ba độ rộng. Mật độ chuẩn của nhiễu được vẽ chồng lên mỗi hình. (a) Các khoảng rộng 0,0005 m/s²: chiều cao nhảy từ khoảng này sang khoảng khác. (b) Các khoảng rộng 0,002 m/s²: các cột bám theo đường cong. (c) Các khoảng rộng 0,01 m/s²: các cột che mất hình dạng.
:::

## Mật độ

Khi $N$ tăng, các bước nhảy co lại, và khi đó nếu $\Delta$ co lại, các cột tiến tới một đường cong trơn $f(x)$, *mật độ xác suất* của các số đọc. Một biểu đồ tần số là một ước lượng của $f$, không phải bản thân $f$. Mật độ trả lời câu hỏi mà một phép đo đặt ra: một số đọc nằm trong một khoảng cho trước có khả năng đến đâu? Xác suất để một số đọc rơi vào giữa $a$ và $b$ là diện tích dưới mật độ,
$$ P(a < x < b) = \int_a^b f(x) \, \mathrm{d}x , \qquad \int_{-\infty}^{\infty} f(x) \, \mathrm{d}x = 1 . $$ {#eq:dis-probability-area}
Tích phân thứ hai nói rằng mọi số đọc đều rơi vào đâu đó. Một mật độ có thể lớn hơn 1, vì nó là xác suất trên một đơn vị của trục: nhiễu của điện thoại có mật độ đỉnh khoảng 31 trên m/s². Chỉ các diện tích của nó mới là xác suất. @fig:dis-area cho thấy một diện tích, và tỉ lệ số đọc rơi vào cùng khoảng đó.

::: figure fig:dis-area {fig=f2-04-area width=0.8}
Xác suất dưới dạng diện tích. Mật độ chuẩn của các số đọc mô phỏng của điện thoại có tâm 9,806 m/s² và độ lệch chuẩn 0,0127 m/s². Biểu đồ tần số cho thấy 10 000 số đọc trong các khoảng rộng 0,002 m/s². Diện tích dưới đường cong giữa 9,800 m/s² và 9,820 m/s² được tô màu; nó bằng 0,547, và tỉ lệ số đọc rơi vào khoảng đó là 0,545.
:::

## Giá trị trung bình và phương sai của một mật độ

Một mật độ có một tâm và một độ rộng, như một tập số đọc. Giá trị trung bình và phương sai của nó là
$$ \mu = \int x f(x) \, \mathrm{d}x , \qquad \sigma^2 = \int (x - \mu)^2 f(x) \, \mathrm{d}x , $$ {#eq:dis-mean-variance}
với cả hai tích phân lấy trên toàn trục. Căn bậc hai $\sigma$ là độ lệch chuẩn của phân bố. Đây chính là $\mu$ và $\sigma$ mà giá trị trung bình $\bar{q}$ và độ lệch chuẩn thực nghiệm $s$ của Chương 3 ước lượng (@sec:rep-standard-deviation). Giá trị trung bình của một biểu đồ tần số, $\sum_j x_j \hat{f}_j \Delta$ với $x_j$ là tâm của khoảng $j$, gần với $\bar{q}$ nhưng không bằng: mọi số đọc trong một khoảng bị dời về tâm của khoảng đó.

Hai phân bố có thể có cùng $\mu$ và $\sigma$ mà vẫn khác nhau về hình dạng. Một số đọc được làm tròn và một sai số theo phân bố Gauss có cùng $\sigma$ có các đuôi khác nhau. Số đọc thứ nhất không bao giờ đi xa quá $\sqrt{3}\sigma$, còn sai số thứ hai thỉnh thoảng có. Hình dạng quan trọng mỗi khi bạn hỏi một số đọc nằm xa thường đến đâu, và @sec:dis-gaussian hỏi điều đó.

::: example ex:dis-density (Một mật độ từ các số đếm)
Trong $N = 10\,000$ số đọc của điện thoại, 630 số rơi vào một khoảng rộng 0,002 m/s² ở giữa biểu đồ tần số. Tìm mật độ ở đó, và xác suất để một số đọc rơi vào khoảng đó.

*Ước lượng.* Khoảng 6 phần trăm số đọc nằm trong một khoảng rộng một phần sáu $\sigma$, nên mật độ vào khoảng 0,06 trên 0,002 m/s², tức 30 trên m/s².

*Giải.* Theo @eq:dis-density-estimate, $\hat{f} = 630/(10\,000 \times \qty{0.002}{m/s^2}) = \qty{31.5}{(m/s^2)^{-1}}$. Xác suất của khoảng là $\hat{f}\Delta = 630/10\,000 = 0{,}063$.

*Kiểm tra.* Một mật độ chuẩn với $\sigma = \qty{0.0127}{m/s^2}$ có chiều cao đỉnh $1/(\sigma\sqrt{2\pi}) = \qty{31.4}{(m/s^2)^{-1}}$ (@sec:dis-gaussian). Vậy ước lượng phù hợp trong phạm vi độ tản của nó, khoảng $\sqrt{630} = 25$ số đếm, tức 4 phần trăm.
:::
