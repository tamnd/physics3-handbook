---
title: Lời giải
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/solutions.md
source_hash: "74e4c2db"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gof-ready
1. $\chi^2 = 1{,}0 + 4{,}0 + 0{,}25 = 5{,}25$ với $\nu = 2$, nên tỉ số Birge là $\sqrt{5{,}25/2} = 1{,}62$.
2. Mỗi $w_i = 1/0{,}02^2 = 2500$, nên $\sum_i w_i d_i^2 = 1{,}00 + 2{,}25 + 0{,}25 = 3{,}5$.
3. Khoảng 4,6 phần trăm, 2,3 phần trăm ở mỗi phía.
4. Mô hình sai. Các phần dư đi đều từ dấu này sang dấu kia vạch ra một đường cong mà đường thẳng bỏ lỡ.
:::

::: answer chk:gof-chi-square
1. $\chi^2 = 2{,}25 + 0{,}25 + 1{,}00 + 0 = 3{,}5$.
2. Mỗi $z_i$ tăng gấp đôi, nên mỗi bình phương và $\chi^2$ tăng gấp 4.
3. Giá trị trung bình là 50 và độ tản là $\sqrt{100} = 10$, nên vào khoảng từ 40 đến 60.
:::

::: answer chk:gof-degrees-of-freedom
1. $15 - 3 = 12$ với đường bậc hai, và $15 - 1 = 14$ với đường thẳng đi qua gốc tọa độ.
2. Với $\nu = 4$, khi bình phương rút gọn tản cỡ $\sqrt{2/4} = 0{,}71$, và xác suất của một giá trị lớn hơn là 0,23: bình thường. Với $\nu = 400$, nó chỉ tản cỡ 0,071, nên 1,4 nằm trên 1 một khoảng bằng 5,7 lần độ tản, với xác suất $2 \times 10^{-7}$: quá lớn.
3. Luôn chọn được hai tham số để đi qua hai điểm, bất kể sai số của chúng ra sao. Các phần dư bằng không, nên không còn gì để kiểm tra mô hình.
:::

::: answer chk:gof-reading
1. Quá nhỏ: $P(\chi^2 \le 2{,}0) = 0{,}0006$ với $\nu = 12$. Nguyên nhân có khả năng nhất là các $u(y_i)$ lớn gấp cỡ $\sqrt{12/2} = 2{,}4$ lần giá trị đúng. Các số đọc không độc lập, hoặc đã được chỉnh về phía đường thẳng, cũng có thể gây ra điều này.
2. Một mô hình sai, hoặc các $u(y_i)$ quá nhỏ. Mô hình sai để lại một dạng trong các phần dư, chẳng hạn một hình vòm. Các $u$ quá nhỏ để lại các phần dư tản không theo dạng nào, chỉ là tản quá rộng.
3. Khi bình phương chỉ thấy độ tản của các điểm quanh đường thẳng. Một sai số mà mọi điểm cùng chịu, chẳng hạn một thước dây có thang chia sai, dịch mọi điểm theo cùng một cách và làm đổi hệ số góc, nhưng không làm đổi các phần dư.
:::

::: answer chk:gof-residual-patterns
1. Một hình phễu: các $u(y_i)$ tăng theo $x$, nhưng phép khớp lại cho mọi điểm cùng một $u$. Hãy đo độ tản ở vài giá trị $x$, rồi khớp lại với các $u$ tăng theo $x$.
2. Năm loạt, với $n_+ = 6$ và $n_- = 4$. @eq:gof-runs cho $1 + 2 \times 6 \times 4/10 = 5{,}8$, nên 5 loạt là bình thường.
3. Không. Một bậc nhảy có nghĩa là có gì đó đã thay đổi giữa chừng, chẳng hạn thang đo của một đồng hồ đo hoặc một lần xê dịch của bố trí thí nghiệm. Hãy tìm nguyên nhân trước khi dùng phép khớp, dù $\chi^2$ có qua được phép kiểm tra.
:::

::: answer chk:gof-model-choice
1. Không. $\Delta\chi^2 = 1{,}5$, dưới 3,84, và một độ giảm ngẫu nhiên lớn như vậy xảy ra trong 22 phần trăm số trường hợp.
2. Nó đi qua cả $n$ điểm, nên $\chi^2 = 0$ và $\nu = n - n = 0$. Không giá trị nào của $\chi^2$ có thể bác bỏ nó.
3. $\Delta\chi^2 = 2{,}5^2 = 6{,}25$, với xác suất 0,012 để có một độ giảm ngẫu nhiên lớn như vậy. Số hạng này có lẽ là thật, nhưng hãy tìm một lí do trong vật lí và thêm dữ liệu trước khi giữ nó.
:::

::: answer chk:gof-pontius
1. Hai số đọc ở cùng một tải chỉ khác nhau do độ tản của cảm biến, nên hiệu của chúng đo độ tản đó mà không cần mô hình nào của đường cong. Điều này giả định cùng một độ tản ở mọi tải và không có độ trôi giữa hai lượt đo.
2. Có. Tỉ số của chúng là 0,956, trong khi $s$ với 37 bậc tự do và $s_\mathrm{pe}$ với 20 bậc tự do mỗi đại lượng bất định cỡ 12 đến 16 phần trăm. Đường bậc hai không để lại gì ngoài độ tản của cảm biến cần giải thích.
:::

## Khi bình phương và số bậc tự do của nó

::: answer exr:gof-predict-check
(a) Trung bình 8, độ lệch chuẩn 4, khoảng từ 2,2 đến 17,5. (b) 0,009; $u$ lớn gấp cỡ 2,2 lần giá trị đúng. (c) Không: $\Delta\chi^2 = 0{,}24$.
:::

::: solution exr:gof-predict-check
(a) Với $\nu = 10 - 2 = 8$, giá trị trung bình là 8 và độ lệch chuẩn là $\sqrt{16} = 4$. Các phân vị của @eq:gof-tail ở 2,5 và 97,5 phần trăm là 2,18 và 17,53. Vậy một giá trị bằng 1 sẽ nhỏ đáng ngờ, 10 là bình thường, và 100 là quá lớn. (b) $\chi^2 = 0{,}2 \times 8 = 1{,}6$, và $P(\chi^2 \le 1{,}6) = 0{,}0091$ (@ex:gof-small). Nguyên nhân có khả năng là mỗi $u$ lớn gấp $1/\sqrt{0{,}2} = 2{,}2$ lần giá trị đúng. (c) Không. Một số hạng có giá trị thật bằng không làm $\chi^2$ giảm trung bình 1, và xác suất của một độ giảm từ 0,24 trở lên là 0,62. Hệ số $C = -8 \pm 17$ mm/kg² của nó tương thích với không.
:::

::: answer exr:gof-expected-derive
(a) Trung bình 1, phương sai 2. (b) Trung bình $\nu$, độ lệch chuẩn $\sqrt{2\nu}$. (c) Hai ràng buộc tuyến tính để lại $n - 2$ phần dư tự do.
:::

::: solution exr:gof-expected-derive
(a) $\langle Z^2 \rangle = 1$ đã cho. Phương sai là $\langle Z^4 \rangle - \langle Z^2 \rangle^2 = 3 - 1 = 2$. (b) Các giá trị trung bình cộng lại, nên $\langle \sum Z_i^2 \rangle = \nu$. Các $Z_i^2$ độc lập, nên phương sai của chúng cũng cộng lại, thành $2\nu$, và độ lệch chuẩn là $\sqrt{2\nu}$. (c) Hai phương trình buộc $n$ phần dư chuẩn hóa với nhau, nên chúng không thể cùng thay đổi tự do: biết $n - 2$ phần dư bất kì thì suy ra hai phần dư còn lại. Đường thẳng khớp cũng đến gần các điểm hơn đường thẳng thật, vì nó được chọn để làm $\chi^2$ nhỏ nhất. Một cách xử lí đầy đủ, ở math3:P2, Chương 12, cho thấy tổng này hành xử đúng như $n - 2$ bình phương độc lập khi mô hình đúng và các sai số tuân theo phân bố chuẩn.
:::

::: answer exr:gof-dof
(a) 10. (b) 11. (c) 4. (d) 4. (e) 9.
:::

::: solution exr:gof-dof
(a) $12 - 2 = 10$. (b) Đường thẳng đi qua gốc tọa độ có một tham số, nên $12 - 1 = 11$. (c) Trung bình có trọng số là một tham số, nên $5 - 1 = 4$, như với tỉ số Birge của Chương 8. (d) $7 - 3 = 4$. (e) Mười hai điểm và ba tham số, một hệ số góc và hai tung độ gốc, nên $\nu = 9$.
:::

::: answer exr:gof-chart
(a) 0,09. (b) 0,07. (c) 0,98, tức 0,02 ở phía dưới. (d) 0,03. Đặt câu hỏi với (c) và (d).
:::

::: solution exr:gof-chart
Các giá trị chính xác, theo @eq:gof-tail, là 0,092, 0,070, 0,981 và 0,029. Các phép khớp (a) và (b) hơi lớn, nhưng một phép khớp đúng cũng tệ như vậy trong 7 đến 9 trường hợp trên 100. Phép khớp (d) chỉ tệ như vậy trong 3 trường hợp trên 100: hãy xem các phần dư và $u$ của nó. Phép khớp (c) quá nhỏ: xác suất của một khi bình phương bằng 3 hoặc nhỏ hơn với $\nu = 10$ chỉ là 0,019, nên $u$ của nó có thể quá lớn. Lưu ý rằng (a) và (d) có xác suất xấp xỉ nhau với các khi bình phương rút gọn khác nhau, vì với $\nu$ nhỏ độ tản rất rộng.
:::

## Đọc khi bình phương

::: answer exr:gof-ohm
(a) $\nu = 3$, xác suất 0,089: chấp nhận được, nhưng sát nút. (b) 5 loạt, so với 3,4 loạt kì vọng. (c) $\chi^2 = 6{,}18$, xác suất 0,10.
:::

::: solution exr:gof-ohm
(a) Năm điểm và hai tham số cho $\nu = 3$. $P(\chi^2 \ge 6{,}53) = 0{,}089$, nên một phép khớp đúng tệ như vậy trong khoảng một trường hợp trên mười một. Đó không phải lí do để bác bỏ đường thẳng, nhưng đáng để xem các phần dư. (b) Các dấu $- + - + -$ tạo thành 5 loạt, với $n_+ = 2$ và $n_- = 3$. @eq:gof-runs cho $1 + 2 \times 2 \times 3/5 = 3{,}4$. Năm là số loạt lớn nhất mà năm dấu có thể tạo ra, và nó xảy ra ở một trong mười thứ tự, nên sự xen kẽ này không phải bằng chứng cho một sai số tuần hoàn. Với năm điểm, không phép kiểm tra nào nói được nhiều. (c) Hệ số góc là $R = \qty{0.0472}{V/mA}$, nên $B\,u(I) = \qty{0.00236}{V}$ và $u_\mathrm{eff} = \sqrt{0{,}010^2 + 0{,}00236^2} = \qty{0.01027}{V}$. Khi đó $\chi^2 = 6{,}18$ và xác suất của nó là 0,103. Các dòng điện đóng góp ít, vì ảnh hưởng của chúng bằng một phần tư $u(V)$ và cộng theo tổng bình phương.
:::

::: answer exr:gof-small-chi
(a) $\nu = 12$, xác suất 0,005. (b) $u$ lẽ ra chỉ bằng $1/\sqrt{3}$ giá trị đã lấy; $\chi^2 = 9{,}3$. (c) Các số đọc không độc lập; các số đọc đã bị chỉnh hoặc chép lại.
:::

::: solution exr:gof-small-chi
(a) $\nu = 14 - 2 = 12$, và $P(\chi^2 \le 3{,}1) = 0{,}0052$: chỉ khoảng một trong 190 phép khớp đúng tản ít như vậy. (b) Một hình chữ nhật có nửa độ rộng $a$ có $u = a/\sqrt{3}$, không phải $a$. $u$ của nhóm lớn gấp $\sqrt{3}$ lần giá trị đúng, nên $\chi^2$ nhỏ đi 3 lần: với $u$ đúng, nó bằng $3 \times 3{,}1 = 9{,}3$, với xác suất 0,68 của một giá trị lớn hơn. (c) Một chiếc cân ổn định chậm có thể cho các số đọc nối theo nhau, nên chúng không độc lập. Các số đọc đã bị làm tròn, chỉnh hoặc chép lại về phía một đường thẳng thì tản ít hơn mức lẽ ra phải có. Mỗi nguyên nhân cũng làm $u$ của hệ số góc quá lớn.
:::

## Dạng phần dư và mô hình

::: answer exr:gof-patterns
(a) Một hình vòm: thiếu một đường cong. (b) Một sóng: một sai số tuần hoàn. (c) Quá nhỏ: $u$ quá lớn. (d) Một độ trôi theo thời gian.
:::

::: solution exr:gof-patterns
(a) Các phần dư cao ở cả hai đầu và thấp ở giữa, với 7 loạt trong khi kì vọng 10,6, và $\chi^2 = 77{,}1$ với $\nu = 18$. Định luật cong lên. Hãy tìm một đường cong mà vật lí gợi ý, và kiểm tra nó bằng $\Delta\chi^2$. (b) Các phần dư dao động ba lần trên khoảng đo, $\chi^2 = 77{,}7$. Một thứ gì đó tuần hoàn theo $x$, chẳng hạn bước ren của một con vít hoặc một phách, cộng vào mỗi số đọc. Hãy tìm và loại bỏ nó, hoặc đưa nó vào mô hình. (c) $\chi^2 = 1{,}26$ với $\nu = 18$, khi bình phương rút gọn bằng 0,07: $u$ đã nêu lớn gấp cỡ $1/\sqrt{0{,}07} = 3{,}8$ lần giá trị đúng. Hãy tìm xem $u$ đã được đặt như thế nào. (d) Theo $x$, các phần dư qua được cả hai phép kiểm tra: $\chi^2 = 23{,}1$, xác suất 0,19, và 10 loạt trong khi kì vọng 11. Theo thứ tự đọc, chúng tạo thành 2 loạt: lúc đầu toàn âm, về sau toàn dương. Dụng cụ đã trôi khi nóng lên. Thứ tự đọc ngẫu nhiên đã ngăn độ trôi giả làm một đường cong, nhưng độ trôi vẫn kéo hệ số góc xuống $0{,}649 \pm 0{,}078$, thấp hơn 1,9 lần $u$ của nó so với giá trị 0,80 dùng trong mô phỏng. Hãy đo một mẫu chuẩn lúc đầu và lúc cuối, và hiệu chính độ trôi.
:::

::: answer exr:gof-runs
(a) $n_+ = 10$, $n_- = 6$, 5 loạt. (b) 8,5. (c) Nghi có một dạng; vẽ các phần dư và tìm $\chi^2$.
:::

::: solution exr:gof-runs
(a) Các loạt là $+ + +$, $- -$, $+ + + +$, $- - - -$, $+ + +$: năm loạt, với mười dấu cộng và sáu dấu trừ. (b) @eq:gof-runs cho $1 + 2 \times 10 \times 6/16 = 8{,}5$. (c) Năm loạt hoặc ít hơn xảy ra trong 4,7 phần trăm các thứ tự ngẫu nhiên, nên các dấu gợi ý một sóng trong các phần dư. Phép kiểm tra loạt chỉ dùng các dấu, nên nó không thể nói độ lệch khớp lớn đến đâu. Hãy vẽ các phần dư theo đơn vị $u$ và tìm $\chi^2$ trước khi đánh giá mô hình.
:::

::: answer exr:gof-model
(a) $\chi^2 = 9{,}93$, $\nu = 6$, xác suất 0,13. (b) $\chi^2 = 4{,}24$, $C = -0{,}055 \pm 0{,}023$. (c) $\Delta\chi^2 = 5{,}70$, xác suất 0,017.
:::

::: solution exr:gof-model
(a) Đường thẳng là $y = 1{,}906 + 1{,}4476x$, với $u(A) = 0{,}234$ và $u(B) = 0{,}0463$. Khi đó $\chi^2 = 9{,}93$ với $\nu = 6$, với xác suất 0,13 của một giá trị lớn hơn. Xét riêng, đường thẳng qua được phép kiểm tra. (b) Đường bậc hai cho $A = 8{,}710 \pm 0{,}161$, $B = 1{,}4476 \pm 0{,}0463$ và $C = -0{,}0552 \pm 0{,}0231$, với $\chi^2 = 4{,}24$ với $\nu = 5$. (c) $\Delta\chi^2 = 5{,}70$, tức là $(C/u(C))^2 = 2{,}39^2$, với xác suất 0,017. Các phần dư của đường thẳng thấp nhất ở cả hai đầu, dấu hiệu của một đường cong. Bằng chứng nghiêng về đường bậc hai, ở mức 2 phần trăm, nhưng không áp đảo. Một lí do từ vật lí cho một độ cong xuống sẽ giải quyết dứt điểm câu hỏi, và thêm điểm ở hai đầu cũng vậy, vì ở đó đường cong khác đường thẳng nhiều nhất. Mô phỏng đã dùng độ cong $-0{,}065(x - 4{,}5)^2$.
:::

::: answer exr:gof-many-params
(a) Cực tiểu cũ là một trong các lựa chọn của phép khớp mới. (b) Đa thức đi qua $n$ điểm tồn tại và duy nhất. (c) Trung bình 1; trong 5 phần trăm số trường hợp.
:::

::: solution exr:gof-many-params
(a) Đặt tham số mới bằng không thì lấy lại được mọi phép khớp của mô hình cũ. Phép khớp mới lấy $\chi^2$ nhỏ nhất trên một tập lựa chọn lớn hơn, tập này chứa lựa chọn tốt nhất cũ, nên cực tiểu của nó chỉ có thể nhỏ hơn hoặc bằng. (b) Các điều kiện $\sum_{k=0}^{n-1} p_k x_i^k = y_i$ với $i = 1, \dots, n$ là $n$ phương trình tuyến tính với $n$ ẩn. Định thức của chúng, định thức Vandermonde, khác không khi các $x_i$ khác nhau, nên có đúng một nghiệm, với mọi phần dư bằng không. Khi đó $\chi^2 = 0$ với $\nu = n - n = 0$. (c) Khi bình phương với một bậc tự do là bình phương của một biến chuẩn tắc, nên giá trị trung bình của nó là 1, và nó vượt $1{,}96^2 = 3{,}84$ trong 5 phần trăm số trường hợp.
:::

## Cảm biến lực và chiếc ly

::: answer exr:gof-pontius-pure
(a) $s_\mathrm{pe} = 2{,}147 \times 10^{-4}$, $\nu = 20$. (b) 3885 và 33,8. (c) Tỉ số 0,956; tương thích.
:::

::: solution exr:gof-pontius-pure
(a) Tổng của 20 số hạng $(y_{k,1} - y_{k,2})^2/2$ là $9{,}22 \times 10^{-7}$, nên $s_\mathrm{pe} = \sqrt{9{,}22 \times 10^{-7}/20} = 2{,}147 \times 10^{-4}$. (b) Với các trọng số bằng nhau, đường thẳng để lại tổng bình phương $1{,}791 \times 10^{-4}$ và đường bậc hai để lại $1{,}558 \times 10^{-6}$. Chia cho $s_\mathrm{pe}^2$, chúng cho $\chi^2 = 3885$ với $\nu = 38$ và 33,8 với $\nu = 37$. (c) $s = 2{,}052 \times 10^{-4}$, nên $s/s_\mathrm{pe} = 0{,}956$. Một độ lệch chuẩn với $\nu$ bậc tự do bất định cỡ $1/\sqrt{2\nu}$, ở đây là 12 phần trăm với $s$ và 16 phần trăm với $s_\mathrm{pe}$. Tỉ số của hai đại lượng bất định cỡ 20 phần trăm, nên 0,956 nằm gọn trong khoảng đó.
:::

::: answer exr:gof-pontius-cubic
(a) $\chi^2 = 32{,}70$, $\Delta\chi^2 = 1{,}08$. (b) 1,04. (c) Không.
:::

::: solution exr:gof-pontius-cubic
(a) Đường bậc ba cho $\chi^2 = 32{,}70$ với $\nu = 36$, nên $\Delta\chi^2 = 33{,}78 - 32{,}70 = 1{,}08$ cho thêm một tham số. (b) $D = 7{,}0 \times 10^{-23}$ với $u(D) = 6{,}8 \times 10^{-23}$, nên $D/u(D) = 1{,}04$, bình phương của nó là $\Delta\chi^2$. (c) Không. Độ giảm 1,08 đúng bằng mức mà một số hạng vô ích cho trung bình, và $D$ tương thích với không. Đường bậc hai là đủ. Nếu không nhân hệ số, $x^3$ lên tới $2{,}7 \times 10^{19}$ trong khi số hạng hằng là 1, và hệ phương trình chuẩn mất phần lớn chữ số của nó.
:::

::: answer exr:gof-glass-tau
(a) $\tau = 0{,}8417$ s, $u(\tau) = 0{,}0066$ s. (b) $B = -10{,}217$ dB/s, $\chi^2 = 117{,}1$ với $\nu = 23$, $R_\mathrm{B} = 2{,}26$, $\tau = 0{,}850(21)$ s. (c) Phép khớp ngắn trải trên một số nguyên chu kì phách.
:::

::: solution exr:gof-glass-tau
(a) $\tau = 20/(10{,}320 \ln 10) = \qty{0.8417}{s}$, và $u(\tau) = 0{,}8417 \times 0{,}080/10{,}320 = \qty{0.0066}{s}$. (b) 25 số đọc cho $B = -10{,}217\ \mathrm{dB/s}$ với $u(B) = 0{,}111\ \mathrm{dB/s}$, và $\chi^2 = 117{,}1$ với $\nu = 23$. Tỉ số Birge là 2,26. Khi đó $\tau = \qty{0.8501}{s}$, với $u(\tau) = \qty{0.0092}{s}$ từ phép khớp và 0,021 s sau khi nhân hệ số. (c) Phép khớp đầy đủ nằm dưới 0,850 s một khoảng 0,0083 s, phép khớp ngắn chỉ nằm trên nó 0,0001 s. Phách cộng một sóng vào mức âm. Trên một số nguyên chu kì, sóng này không có xu hướng, nên nó thêm độ tản nhưng không làm nghiêng. Từ 0 đến 3,0 s có 3,75 chu kì, và ba phần tư chu kì dư ra làm nghiêng đường thẳng. Phép khớp ngắn có $u$ lớn hơn, nhưng độ chệch nhỏ hơn.
:::

::: answer exr:gof-knee
(a) Một hình chữ U: một đường thẳng không thể đi theo hai sự tắt dần. (b) 1,26 s. (c) 0,405 s và 1,24 s.
:::

::: solution exr:gof-knee
(a) Các phần dư đi từ $+14$ xuống khoảng $-9$ gần 1,2 s rồi lên lại $+10$, chỉ với 3 loạt. Mức âm bị cong: lúc đầu giảm nhanh, sau đó giảm chậm. Mô hình một hàm mũ là sai. (b) Các biên độ bằng nhau khi $e^{-t/0{,}40} = 0{,}10\, e^{-t/1{,}50}$, nên $t = \ln 10/(1/0{,}40 - 1/1{,}50) = \qty{1.26}{s}$, gần đáy của hình chữ U. (c) $\tau = 20/(21{,}43 \ln 10) = \qty{0.405}{s}$, với $u = \qty{0.010}{s}$, gần 0,40 s. $\tau = 20/(7{,}01 \ln 10) = \qty{1.24}{s}$, với $u = \qty{0.07}{s}$, thiếu 0,26 s so với 1,50 s. Hai nguyên nhân kéo lệch giá trị thứ hai. Mode nhanh vẫn cộng 0,27 dB vào mức âm ở 2,0 s và gần như không gì ở 3,0 s, điều này làm hệ số góc dốc thêm khoảng 0,24 dB/s. Phần còn lại, khoảng 1,0 dB/s, là độ tản của chỉ 11 số đọc trên 1 s, bằng 2,6 lần $u(B) = 0{,}38\ \mathrm{dB/s}$. Một phép khớp cả hai mode cùng lúc sẽ dùng được mọi số đọc.
:::

::: answer exr:gof-lab-own
Câu trả lời phụ thuộc vào chiếc ly của bạn.
:::

::: solution exr:gof-lab-own
(a) Báo cáo $u$, mức nền, điểm cắt, $A$, $B$ và $u$ của chúng, $\chi^2$, $\nu$, xác suất và số loạt, như ở @sec:gof-sound-decay-lab. (b) Một sóng có chu kì $T_\mathrm{b}$ trong các phần dư là một phách có tần số $1/T_\mathrm{b}$. Chọn điểm cuối của phép khớp cách điểm đầu một số nguyên chu kì, và so sánh $\tau$ với $\tau$ của phép khớp đầy đủ. (c) Với ba giá trị, độ lệch chuẩn thực nghiệm của trung bình của chúng chỉ có hai bậc tự do, nên hãy so sánh nó với $u(\tau)$ bằng phép kiểm tra của Chương 8, không phải bằng mắt. Một độ tản lớn hơn nhiều so với $u(\tau)$ có nghĩa là mỗi lần gõ làm ly ngân hơi khác nhau, chẳng hạn vì nó gõ vào ly ở một điểm khác và kích thích hai mode theo một tỉ lệ khác.
:::

::: hint exr:gof-lab-own
Chỉ khớp các số đọc cao hơn mức nền của căn phòng ít nhất 20 dB, với $u$ lấy từ độ tản của âm ổn định. Vẽ các phần dư theo thời gian trước khi đánh giá $\chi^2$. Một dạng sóng trong đó là một phách, và chu kì của nó quyết định điểm cuối của một phép khớp công bằng.
:::
