---
title: Phương pháp tốt đến đâu?
source: content/Q2-quantum-mechanics/11-perturbation-theory/04-ptb-test.md
source_hash: "fff12ce0"
translator: agent
reviewed_by: ""
---

Bậc một, bậc hai: ý tưởng đã rõ, và không gì cản bạn đi tiếp. Bậc ba cho một hiệu chỉnh nhỏ hơn, bậc bốn lại nhỏ hơn nữa. Đủ kiên nhẫn thì bạn sẽ đến gần sự thật bao nhiêu tuỳ ý. Có đúng thế không? Ta hãy thử trên một bài toán mà máy tính biết đáp số chính xác.

## Một lò xo càng kéo càng cứng

Một lò xo thật chỉ là parabol với những chuyển động nhỏ. Hãy thêm một số hạng tăng theo luỹ thừa bốn của khoảng cách:
$$ \hat{H} = \frac{\hat{p}^2}{2m} + \tfrac12m\omega^2x^2 + b\,\hbar\omega\left(\frac{x}{x_0}\right)^4 . $$ {#eq:ptb-quartic}
Ở đây $x_0$ là độ dài tự nhiên của lò xo (@eq:qho-length), và $b$ là một con số không có đơn vị. Với $b = 0$, các mức là $(n + \frac12)\hbar\omega$. Chúng dời đi thế nào?

::: example ex:ptb-quartic (Hai bậc cho mức thấp nhất)
*Bậc một.* Trung bình của $x^4$ đã biết từ Chương 4. Ở trạng thái $n$, nó là $\frac34x_0^4(2n^2 + 2n + 1)$ (@eq:qho-x4). Vậy
$$ E_n^{(1)} = \tfrac34\,b\,\hbar\omega\,(2n^2 + 2n + 1) . $$ {#eq:ptb-quartic-first}
Mức thấp nhất lên thêm $\frac34b\hbar\omega$, và mức kế tiếp lên thêm $\frac{15}{4}b\hbar\omega$. Các mức cao dời đi nhiều hơn hẳn, vì ở đó hạt văng ra xa hơn.

*Bậc hai.* Ta cần các trạng thái mà $x^4$ nối với $n = 0$. Áp dụng @eq:qho-neighbours bốn lần lên $\psi_0$. Kết quả là
$$ x^4\psi_0 = x_0^4\left(\tfrac34\,\psi_0 + \tfrac{3}{\sqrt2}\,\psi_2 + \tfrac{\sqrt6}{2}\,\psi_4\right) . $$
Trạng thái 2 nằm cao hơn $2\hbar\omega$, và trạng thái 4 nằm cao hơn $4\hbar\omega$. Vậy
$$ E_0^{(2)} = -b^2\hbar\omega\left(\frac{9/2}{2} + \frac{3/2}{4}\right) = -\tfrac{21}{8}\,b^2\hbar\omega . $$

*Ghép lại.* Mức thấp nhất là $E_0 = \hbar\omega\left(\frac12 + \frac34b - \frac{21}{8}b^2 + \dots\right)$.
:::

Tổng ở bậc hai chỉ có hai số hạng, vì $x^4$ chỉ với lên được bốn bậc thang. Muốn có đáp số chính xác, hãy đặt năng lượng vào một bảng số như ở Chương 2 (@eq:sst-grid), và để máy tính tìm giá trị thấp nhất.

::: figure fig:ptb-quartic {fig=q2-11-quartic width=1}
Hai mức thấp nhất của lò xo trong @eq:ptb-quartic theo $b$. Đen: chính xác. Đứt nét: bậc một. Đỏ: bậc hai. (a) Mức $n = 0$. (b) Mức $n = 1$.
:::

@fig:ptb-quartic cho thấy kết quả. Khi $b$ dưới khoảng 0,02, cả hai bậc đều làm tốt. Sau đó bậc một chạy lên quá cao. Bậc hai cong xuống quá nhiều và cuối cùng thì rơi, trong khi mức thật vẫn tiếp tục lên. Hãy để ý rằng thang của $b$ không giống nhau với mọi mức. Với $n = 1$, rắc rối bắt đầu sớm hơn.

## Thêm nhiều số hạng

Bây giờ hãy đi tiếp. Người ta tính được các bậc, hết bậc này đến bậc khác, bằng một quy tắc mà máy tính lặp lại. Những bậc đầu là [@bender1969]
$$ \frac{E_0}{\hbar\omega} = \frac12 + \frac34b - \frac{21}{8}b^2 + \frac{333}{16}b^3 - \frac{30\,885}{128}b^4 + \frac{916\,731}{256}b^5 - \dots $$ {#eq:ptb-bender}

| Đến hết bậc | $b = 0{,}01$ | $b = 0{,}1$ |
| --- | --- | --- |
| 0 | 0.500000 | 0.5000 |
| 1 | 0.507500 | 0.5750 |
| 2 | 0.507238 | 0.5488 |
| 3 | 0.507258 | 0.5696 |
| 4 | 0.507256 | 0.5454 |
| 5 | 0.507256 | 0.5812 |
| 6 | 0.507256 | 0.5173 |
| chính xác | 0.507256 | 0.5591 |

: Mức thấp nhất tính bằng đơn vị $\hbar\omega$, với ngày càng nhiều bậc. {#tbl:ptb-orders}

Với $b = 0{,}01$, mọi thứ đều ổn. Sau bốn bậc, sáu chữ số đã đúng. Với $b = 0{,}1$, có chuyện lạ. Các tổng nhảy lên nhảy xuống quanh giá trị thật. Bậc 2 và bậc 3 đến gần nhất, rồi các tổng lại đi ra xa. Bậc sáu còn tệ hơn bậc một. Sau mười hai bậc, sai số là 22, trong khi chính mức ấy là 0,56.

Lí do nằm ở các hệ số của @eq:ptb-bender. Chúng là 0,75, 2,6, 21, 241 và 3581, và chúng tăng ngày càng nhanh. Các luỹ thừa $b^k$ nhỏ dần, nhưng mỗi lần chỉ theo cùng một thừa số. Đến một bậc nào đó, các hệ số thắng. Với $b = 0{,}1$, điều đó xảy ra sau ba bậc. Với $b = 0{,}01$, nó xảy ra sau khoảng ba mươi bậc, @fig:ptb-divergence.

::: figure fig:ptb-divergence {fig=q2-11-divergence width=1}
Độ lớn của số hạng ở mỗi bậc trong @eq:ptb-bender, với bốn giá trị của $b$. Thang là logarit. Mỗi dãy số hạng đều đi xuống trước rồi lại đi lên. Đỏ: trường hợp $b = 0{,}1$ của bảng.
:::

Vậy chuỗi không bao giờ hội tụ, dù $b$ nhỏ đến đâu. Nghe như một tai hoạ, thế mà có một lí do chính đáng cho điều đó. Hãy hình dung một $b$ âm, nhỏ bao nhiêu cũng được. Khi ấy, ở xa bên ngoài, thế năng cong xuống, và hạt chui hầm ra ngoài được. Không có mức thấp nhất nào cả. Một chuỗi hội tụ với một $b$ dương nhỏ thì cũng hội tụ với $-b$. Nó sẽ cho một mức không tồn tại. Vậy nó phải hỏng. Năm 1952, Freeman Dyson đã dùng lập luận này cho lí thuyết về ánh sáng và electron [@dyson1952].

## Dùng một chuỗi phân kì thế nào?

Một chuỗi phân kì vẫn có thể dùng tốt. Hãy nhìn dãy các số hạng. Chừng nào chúng còn nhỏ dần, mỗi số hạng làm kết quả tốt hơn. Khi chúng bắt đầu lớn lên, hãy dừng lại. Lúc ấy sai số lớn cỡ bằng số hạng cuối cùng mà bạn đã dùng. Với $b = 0{,}01$, cách này cho bạn hơn mười chữ số, và chẳng ai cần nhiều hơn.

Trong sách này, ta lấy một hoặc hai bậc. Khi đó các quy tắc rất ngắn:

- So $\langle m\rvert\hat{H}'\lvert n\rangle$ với khoảng cách giữa hai mức $m$ và $n$. Nếu phân số ấy dưới 1 nhiều, cứ làm tiếp.
- Hãy tính bậc hai, ít nhất là tính thô. Nó cho bạn biết sai số của bậc một lớn cỡ nào.
- Đừng tin phương pháp ở các mức cao chỉ vì nó làm tốt với mức thấp nhất.
- Nếu hai mức nằm sát nhau, đừng dùng phương pháp cho từng mức một. Hãy xét chúng cùng nhau, như trong mục sau.

Còn một kiểu hỏng nữa. Có những thay đổi không để lại dấu vết ở bậc nào cả. Sự chui hầm giữa hai cái giếng là một ví dụ. Khoảng tách của hai mức giảm theo hàm mũ khi rào lớn lên (@eq:sst-splitting), và không tổng nào của các luỹ thừa của một số hạng nhỏ có dạng ấy. Với những trường hợp như thế, Chương 12 có một phương pháp khác.

::: check chk:ptb-test
1. Với $b = 0{,}001$, mức $n = 3$ lên thêm bao nhiêu ở bậc một?
2. Các số hạng của một chuỗi là 1, 0,1, 0,02, 0,006, 0,0024, 0,0012, 0,0007, 0,0005, 0,0004, 0,0004, 0,0005. Bạn dừng ở đâu, và sai số lớn khoảng bao nhiêu?
3. Bậc hai của $n = 0$ là số âm. Bạn có cần tính mới biết điều này không?
:::
