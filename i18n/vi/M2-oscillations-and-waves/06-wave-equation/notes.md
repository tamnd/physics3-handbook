---
title: Ghi chú
source: content/M2-oscillations-and-waves/06-wave-equation/notes.md
source_hash: "32a7f227"
translator: agent:m1ch10
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Brook Taylor tìm ra tần số của mode thấp nhất của một sợi dây năm 1713, bằng cách giả thiết dạng chuyển động của nó. Năm 1747 d'Alembert viết chuyển động của một sợi dây thành một phương trình đạo hàm riêng, một trong những phương trình đầu tiên như vậy trong vật lí, và giải nó thành tổng của hai hình dạng chuyển động ngược chiều nhau [@dalembert1747]. Ông cho rằng các hình dạng đó phải là những đường cong trơn cho bởi một công thức. Năm 1748 Euler đáp lại rằng sợi dây có thể bắt đầu từ bất kì hình dạng nào mà bàn tay vẽ được, kể cả một tam giác có góc nhọn, như trong @fig:weq-pluck-split. Năm 1753 Daniel Bernoulli khẳng định rằng mọi chuyển động của một sợi dây là một tổng của các mode của nó. Ba người tranh luận hàng chục năm về việc một hàm là gì. Fourier giải quyết phần lớn cuộc tranh luận ở thế kỉ sau, và Chương 9 bắt đầu từ câu trả lời của ông.
:::

## Đi tiếp về đâu

Chương này coi sợi dây dài đến mức các đầu của nó không có vai trò gì. Chương 7 thêm các đầu vào. Một xung tới một đầu cố định thì quay lại và bị lộn ngược. Một xung tới chỗ nối với một sợi dây khác thì một phần đi tiếp và một phần quay lại, theo những lượng do trở kháng $Z = \sqrt{F_\mathrm{T}\mu}$ quyết định. Chương 7 cũng tìm năng lượng và công suất mà một sóng mang theo. Chương 8 đặt hai đầu cho sợi dây và tìm các sóng dừng của nó, các mode $\omega_n = n\pi v/L$ của @sim:weq-chain, và âm thanh của một ống. Chương 9 viết mọi hình dạng của một sợi dây thành một tổng của các sóng điều hòa của @sec:weq-harmonic. Chương 10 bỏ điều kiện mọi bước sóng chuyển động với cùng một tốc độ: chuỗi của @sec:weq-continuum, một sợi dây kim loại cứng và sóng trên mặt nước có tán sắc, và một xung trên chúng trải rộng ra. Ngoài tập này, Chương 13 của E1 đã giải cùng phương trình đó cho ánh sáng, và M6 dẫn ra tốc độ âm thanh từ các định luật chất khí. Các tập về cơ học lượng tử gặp một phương trình sóng bậc nhất theo thời gian.

## Một chuỗi trên máy tính

Để giải phương trình sóng trên máy tính, ta đi ngược từ sợi dây về chuỗi. Đặt các điểm cách nhau $\Delta x$, cho thời gian tăng từng bước $\Delta t$, và thay cả hai đạo hàm bậc hai bằng các sai phân bậc hai. Quy tắc cho bước tiếp theo là
$$ y_j^{n+1} = 2y_j^n - y_j^{n-1} + \left(\frac{v\,\Delta t}{\Delta x}\right)^2\left(y_{j+1}^n - 2y_j^n + y_{j-1}^n\right) , $$
trong đó $y_j^n$ là độ dịch chuyển của điểm $j$ ở bước $n$. Courant, Friedrichs và Lewy chỉ ra năm 1928 rằng quy tắc này chỉ ổn định khi $v\,\Delta t \le \Delta x$. Trong một bước, không tín hiệu nào được đi xa hơn một khoảng cách giữa hai điểm, là khoảng mà quy tắc nhìn thấy. Với $v\,\Delta t = \Delta x$ quy tắc cho chính xác nghiệm d'Alembert tại các điểm, vì khi đó các đường đặc trưng đi qua các điểm của lưới. Các hình của chương này theo dõi một xung trên chuỗi dùng phương trình của các hạt (@eq:weq-chain), với một bước thời gian nhỏ hơn nhiều so với chu kì của mode nhanh nhất.

::: simulation sim:weq-string (Phương trình sóng trên một lưới) {sim=string}
Chương trình `sims/M2/string` dùng quy tắc này trên một sợi dây dài $L$ với 200 ô, trong hệ đơn vị có $L = 1$ và $v = 1$. Nó bắt đầu với một xung đứng yên và so sánh lưới tại $t = 0{,}3$ với @eq:weq-dalembert. Với $v\,\Delta t/\Delta x = 1$, hai kết quả trùng nhau đến $1{,}1 \times 10^{-15}$ của độ cao xung, là sai số làm tròn của máy tính. Với $v\,\Delta t/\Delta x = 0{,}8$ và $0{,}5$, sai số lớn nhất là $1{,}2 \times 10^{-3}$ và $2{,}5 \times 10^{-3}$, và nó giảm theo $(\Delta x)^2$ trên các lưới mịn hơn. Năng lượng giữ không đổi đến $5 \times 10^{-15}$ khi $v\,\Delta t \le \Delta x$. Với $v\,\Delta t/\Delta x = 1{,}02$, sóng ngắn nhất của lưới tăng theo hệ số 1,4884 ở mỗi bước, và sau 400 bước độ dịch chuyển lớn nhất là $9 \times 10^{51}$.
:::

Vậy một bước thời gian nhỏ hơn không phải lúc nào cũng tốt hơn. Khi $v\,\Delta t < \Delta x$, các sóng ngắn của lưới chuyển động quá chậm, như trên chuỗi của @sec:weq-continuum, và chỉ $v\,\Delta t = \Delta x$ loại bỏ được sai số này. @exr:weq-grid-exact cho thấy vì sao.

## Khối lượng chính xác của một lò xo

Ghi chú của Chương 1 đã hứa điều kiện chính xác cho mode thấp nhất của một lò xo mang tải. @exr:weq-spring-mass dẫn ra nó từ phương trình sóng của lò xo: $\beta\tan\beta = M/m$, với $\beta = \omega\sqrt{M/k_\mathrm{s}}$. Với một lò xo nhẹ nó cho lại khối lượng hiệu dụng $M/3$ của @eq:sho-spring-mass. Phép dẫn ra không giả thiết gì về dạng của chuyển động. Dạng đó là kết quả của phương trình: một phần tư sóng sin hoặc ít hơn, gần với một đường thẳng khi lò xo nhẹ.

## Các sách khác

French [@french1971waves] dẫn ra phương trình sóng của một sợi dây và của một thanh, và giải nó bằng phương pháp d'Alembert, ở trình độ của tập này. Georgi [@georgi1993] xây dựng sóng trên một sợi dây như giới hạn của các mode chuẩn của một chuỗi hạt, như chương này làm, và dùng ngôn ngữ của các mode trong suốt cuốn sách. Ling, Sanny và Moebs [@ling2016, Chương 16] trình bày sóng trên một sợi dây, tốc độ truyền sóng và phương trình sóng ở trình độ năm thứ nhất, với nhiều ví dụ bằng số.
