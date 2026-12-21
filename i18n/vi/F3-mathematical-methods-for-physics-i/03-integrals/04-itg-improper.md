---
title: Tích phân suy rộng
source: content/F3-mathematical-methods-for-physics-i/03-integrals/04-itg-improper.md
source_hash: "d9295b5d"
translator: agent
reviewed_by: ""
---

Một tên lửa đưa một vật ra xa Trái Đất. Lực hút của Trái Đất giảm theo $1/r^2$ với khoảng cách $r$ đến tâm của nó, nhưng không bao giờ mất hẳn: ở mọi khoảng cách vẫn còn một lực nào đó phải thắng. Khoảng lấy tích phân của công là vô hạn. Công có vô hạn không?

## Công để thoát ra

Cho vật có khối lượng $m$, và cho Trái Đất có khối lượng $M$ và bán kính $R$. Lực hấp dẫn lên vật ở khoảng cách $r$ là $GMm/r^2$, hướng về tâm. Động cơ phải thực hiện công chống lại nó. Để nâng vật từ mặt đất đến khoảng cách $r_1$, theo @eq:itg-ftc với nguyên hàm $-1/r$ của $1/r^2$,
$$ W(r_1) = \int_R^{r_1} \frac{GMm}{r^2}\,\mathrm{d}r = GMm \Bigl[ -\frac{1}{r} \Bigr]_R^{r_1} = GMm \Bigl( \frac{1}{R} - \frac{1}{r_1} \Bigr) . $$
Khi $r_1$ tăng, số hạng $1/r_1$ co về không, và $W(r_1)$ tiến tới $GMm/R$. Công vẫn hữu hạn, dù đường đi không có điểm cuối. Phần lớn công được thực hiện gần mặt đất: một nửa trong bán kính Trái Đất đầu tiên, từ $R$ đến $2R$, và chín phần mười dưới $10R$.

Một tích phân trên một khoảng vô hạn là một tích phân suy rộng. Nó có nghĩa là giới hạn của các tích phân trên các khoảng hữu hạn:
$$ \int_a^\infty f(x)\,\mathrm{d}x = \lim_{X \to \infty} \int_a^X f(x)\,\mathrm{d}x . $$ {#eq:itg-improper}
Nếu giới hạn là một số hữu hạn, tích phân hội tụ. Nếu các tích phân từ $a$ đến $X$ tăng không giới hạn, hay cứ thay đổi mãi, tích phân phân kì. Cùng thuật ngữ đó dùng cho một hàm dưới dấu tích phân tăng không giới hạn tại một điểm, như hàm dưới dấu tích phân của @ex:itg-quarter-period tại $x = A$: cắt bỏ một mẩu nhỏ của khoảng tại điểm đó, và cho mẩu đó co về không.

::: figure fig:itg-escape {fig=f3-03-escape width=0.8}
Lực hút của Trái Đất lên một vật \qty{1000}{kg}, theo khoảng cách đến tâm Trái Đất tính bằng đơn vị bán kính của nó. Diện tích được tô từ mặt đất trở đi là công để thoát ra. Đường cong giảm theo $1/r^2$, nên diện tích bên ngoài $r_1$ co lại theo $1/r_1$.
:::

::: example ex:itg-escape (Công để thoát khỏi Trái Đất)
Tìm công để đưa một vật \qty{1000}{kg} từ mặt đất ra xa Trái Đất mãi mãi, chống lại lực hấp dẫn và không gì khác, với $GM = \const{GM_E}$ và $R = \const{R_E_mean}$. Vật phải có tốc độ bao nhiêu ở mặt đất để thoát ra mà không cần động cơ?

*Ước lượng.* Gần mặt đất lực là $mg$, khoảng \qty{9.8e3}{N}. Nó giảm dần trên một khoảng cách cỡ $R$, nên công vào khoảng $mgR$, gần \qty{6e10}{J}.

*Tích phân.* Theo @eq:itg-improper và tích phân ở trên,
$$ W = \int_R^\infty \frac{GMm}{r^2}\,\mathrm{d}r = \frac{GMm}{R} , $$ {#eq:itg-escape-work}
và
$$ \frac{GM}{R} = \frac{\const{GM_E}}{\const{R_E_mean}} = \qty{6.25647e7}{J/kg} , \qquad W = m\frac{GM}{R} = \qty{6.256e10}{J} . $$
*Tốc độ.* Không có động cơ, động năng ở mặt đất phải trả cho công này: $\tfrac12 mv^2 = GMm/R$, nên
$$ v_\text{esc} = \sqrt{\frac{2GM}{R}} = \sqrt{2 \times \qty{6.25647e7}{J/kg}} = \qty{11186}{m/s} . $$
*Kiểm tra.* $GM/R^2$ là lực hút trên một đơn vị khối lượng ở mặt đất, $g$, nên $GMm/R = mgR$, như ước lượng đã nói. Khối lượng của vật triệt tiêu trong tốc độ: một hòn sỏi và một con tàu cần cùng \qty{11.19}{km/s}. Đơn vị của $GM/R$ là $\mathrm{m^3\,s^{-2}}/\mathrm{m} = \mathrm{m^2/s^2} = \mathrm{J/kg}$.
:::

## Khi nào tổng là hữu hạn?

Lực hấp dẫn giảm theo $1/r^2$, và tích phân của nó hội tụ. Một lực giảm chậm hơn có cho một công hữu hạn không? Hãy lấy các luỹ thừa $x^{-p}$ từ $x = 1$ trở đi, như trong @fig:itg-power-tails. Với $p \ne 1$, nguyên hàm của $x^{-p}$ là $x^{1-p}/(1 - p)$, và
$$ \int_1^X x^{-p}\,\mathrm{d}x = \frac{X^{1-p} - 1}{1 - p} , \qquad \int_1^X \frac{\mathrm{d}x}{x} = \ln X . $$ {#eq:itg-power}
Với $p > 1$, luỹ thừa $X^{1-p}$ co về không khi $X$ tăng, và tích phân tiến tới $1/(p - 1)$. Với $p < 1$, luỹ thừa tăng không giới hạn, và tích phân cũng vậy. Trường hợp $p = 1$ nằm ở ranh giới, và nó cũng phân kì, vì hàm lôgarit tăng không giới hạn, dù chậm. Vậy
$$ \int_1^\infty x^{-p}\,\mathrm{d}x = \frac{1}{p - 1} \quad \text{for } p > 1 , \qquad \text{and it diverges for } p \le 1 . $$ {#eq:itg-p-test}

| Cận trên $X$ | 10 | 100 | 1000 | $\infty$ |
| --- | --- | --- | --- | --- |
| $p = 0{,}5$: $2(\sqrt{X} - 1)$ | 4,32 | 18,0 | 61,2 | phân kì |
| $p = 1$: $\ln X$ | 2,30 | 4,61 | 6,91 | phân kì |
| $p = 2$: $1 - 1/X$ | 0,900 | 0,990 | 0,999 | 1 |

Bảng cho thấy vì sao một máy tính không thể quyết định điều này từ các con số. Hàm lôgarit tăng thêm 2,30 với mỗi lần $X$ tăng 10 lần, và tại $X = 1000$ nó vẫn nhỏ hơn 7. Bạn không thể biết từ một vài giá trị rằng nó không bao giờ dừng. Công thức quyết định.

::: figure fig:itg-power-tails {fig=f3-03-power-tails width=1 interactive=improper-limit}
Các hàm $x^{-1/2}$, $x^{-1}$ và $x^{-2}$ từ $x = 1$ đến cận trên $X = 10$, với diện tích dưới mỗi hàm. (a) Các đường cong trên các trục tuyến tính: cả ba đều giảm về không. (b) Diện tích từ 1 đến $X$ theo $X$, đến $X = 1000$. Chỉ diện tích dưới $x^{-2}$ chững lại.
:::

Nhiều tích phân của vật lí không phải là luỹ thừa, nhưng ở xa chúng xử sự như một luỹ thừa. Hãy so sánh hàm dưới dấu tích phân với $x^{-p}$ khi $x$ lớn: nếu nó giảm ít nhất nhanh bằng $x^{-p}$ với một $p > 1$ nào đó, tích phân hội tụ. Một hàm mũ $e^{-x}$ giảm nhanh hơn mọi luỹ thừa, và các tích phân của nó ra vô cùng đều hội tụ. Lực hấp dẫn với $p = 2$ hội tụ, nên một vật có thể thoát ra. Một lực giảm theo $1/r$ sẽ giữ lại mọi vật, dù nhanh đến đâu.

Cùng phép thử đó dùng được gần một điểm mà hàm dưới dấu tích phân tăng không giới hạn. Gần $x = 0$, diện tích dưới $x^{-p}$ từ 0 đến 1 là $1/(1 - p)$ với $p < 1$, và nó phân kì với $p \ge 1$: bây giờ các luỹ thừa chậm lại hội tụ. Thời gian của @ex:itg-quarter-period có hàm dưới dấu tích phân giống $(A - x)^{-1/2}$ gần biên, với $p = \tfrac12$, nên thời gian là hữu hạn, và vật tới được biên.

## Trường của một sợi dây dài

Một sợi dây thẳng mang điện tích $\lambda$ trên một đơn vị chiều dài, và dài đến mức các đầu của nó ở rất xa. Tìm điện trường ở khoảng cách $d$ đến nó. Đặt sợi dây trên trục $x$, và điểm $P$ ở khoảng cách $d$ đến gốc (@fig:itg-infinite-line a). Phần tử tại $x$ có điện tích $\lambda\,\mathrm{d}x$, và khoảng cách từ nó đến $P$ là $\sqrt{x^2 + d^2}$. Trường của nó tại $P$ có độ lớn $\lambda\,\mathrm{d}x/(4\pi\varepsilon_0(x^2 + d^2))$. Thành phần dọc theo dây triệt tiêu với thành phần của phần tử tại $-x$, và thành phần hướng về $P$ bằng độ lớn nhân $d/\sqrt{x^2 + d^2}$. Vậy
$$ E = \frac{\lambda d}{4\pi\varepsilon_0} \int_{-\infty}^{\infty} \frac{\mathrm{d}x}{(x^2 + d^2)^{3/2}} = \frac{\lambda d}{4\pi\varepsilon_0} \Bigl[ \frac{x}{d^2\sqrt{x^2 + d^2}} \Bigr]_{-\infty}^{\infty} = \frac{\lambda d}{4\pi\varepsilon_0} \cdot \frac{2}{d^2} = \frac{\lambda}{2\pi\varepsilon_0 d} , $$ {#eq:itg-line-field}
với nguyên hàm lấy từ bảng của @sec:itg-techniques. Ở cả hai đầu, $x/\sqrt{x^2 + d^2}$ tiến tới $\pm 1$. Hàm dưới dấu tích phân giảm theo $\lvert x \rvert^{-3}$, với $p = 3$, nên tích phân hội tụ, và các phần xa của sợi dây đóng góp ít.

::: figure fig:itg-infinite-line {fig=f3-03-infinite-line width=1}
(a) Một sợi dây dài tích điện, một phần tử $\lambda\,\mathrm{d}x$ tại $x$, và trường của nó tại điểm $P$ ở khoảng cách $d$. Thành phần của trường dọc theo dây triệt tiêu với thành phần của phần tử tại $-x$. (b) Hàm dưới dấu tích phân của @eq:itg-line-field theo $x/d$. Diện tích được tô giữa $-5d$ và $5d$ bằng 98 phần trăm của toàn bộ.
:::

::: example ex:itg-line-field (Trường của một sợi dây tích điện)
Một sợi dây dài mang \qty{5.0}{nC/m}. Tìm trường ở cách nó \qty{0.20}{m}. Một sợi dây thật phải dài bao nhiêu để công thức đúng trong phạm vi 2 phần trăm?

*Trường.* Theo @eq:itg-line-field với $\varepsilon_0 = \const{epsilon_0}$,
$$ E = \frac{\qty{5.0e-9}{C/m}}{2\pi \times \const{epsilon_0} \times \qty{0.20}{m}} = \qty{449.4}{N/C} . $$
*Chiều dài.* Một sợi dây từ $-L$ đến $L$ cho biểu thức trong ngoặc của @eq:itg-line-field giữa $-L$ và $L$, tức là $2L/(d^2\sqrt{L^2 + d^2})$ thay cho $2/d^2$. Tỉ số là $L/\sqrt{L^2 + d^2}$. Với $L = 5d$, nó bằng $5/\sqrt{26} = 0{,}981$. Vậy một sợi dây dài \qty{2.0}{m}, với điểm đối diện điểm giữa của nó ở cách \qty{0.20}{m}, cho 98 phần trăm trường của một sợi dây dài vô tận.

*Kiểm tra.* Trường giảm theo $1/d$, chậm hơn $1/d^2$ của một điện tích điểm, vì một điểm ở xa hơn nhìn thấy nhiều phần của sợi dây hơn. Định luật Gauss trong E1 cho cùng trường đó từ một hình trụ bao quanh sợi dây. Đơn vị: C/m chia F/m nhân m là C/(F m) = V/m = N/C.
:::

## Khi đáp số là vô hạn

Bây giờ hãy thử điện thế của cùng sợi dây đó, công trên một đơn vị điện tích để đưa một điện tích thử từ rất xa đến $P$. Phần tử tại $x$ cho $\lambda\,\mathrm{d}x/(4\pi\varepsilon_0\sqrt{x^2 + d^2})$. Ở xa, hàm dưới dấu tích phân giảm theo $1/\lvert x \rvert$, với $p = 1$, và tích phân phân kì. Điện thế của một sợi dây dài vô tận, đo từ vô cùng, là vô hạn.

Sự vô hạn không có nghĩa là vật lí thất bại. Một sợi dây dài vô tận chứa một điện tích vô tận, và không sợi dây thật nào như vậy. Điều bạn đo được là hiệu điện thế giữa hai điểm, ở các khoảng cách $d_1$ và $d_2$ đến sợi dây. Hiệu của hai hàm dưới dấu tích phân giảm theo $\lvert x \rvert^{-3}$ ở xa, nên tích phân của nó hội tụ (@fig:itg-log-potential), và cho
$$ V(d_1) - V(d_2) = \frac{\lambda}{2\pi\varepsilon_0} \ln\frac{d_2}{d_1} , $$ {#eq:itg-line-potential}
đúng là tích phân của trường của @eq:itg-line-field từ $d_1$ đến $d_2$. Một tích phân phân kì trong vật lí thường nói rằng mô hình đã bỏ sót một điều gì đó: các đầu của sợi dây, kích thước của một điện tích, hay điểm mà từ đó bạn đo. Hãy tìm điều bị bỏ sót, và đặt một câu hỏi không phụ thuộc vào nó.

::: figure fig:itg-log-potential {fig=f3-03-log-potential width=0.8}
Các hàm dưới dấu tích phân của điện thế của một sợi dây dài ở các khoảng cách $d_1$ và $d_2 = 2d_1$, theo $x/d_1$. Mỗi hàm giảm theo $1/x$, và diện tích của nó phân kì. Hiệu của chúng giảm theo $1/x^3$, và diện tích của hiệu là hữu hạn.
:::

::: check chk:itg-improper
1. Tìm $\int_0^\infty e^{-t/\tau}\,\mathrm{d}t$, và giải thích đáp số bằng ngôn ngữ của phân rã phóng xạ.
2. Tìm $\int_1^\infty x^{-3}\,\mathrm{d}x$. Tích phân $\int_1^\infty x^{-0{,}9}\,\mathrm{d}x$ có hội tụ không?
3. Tìm công để nâng \qty{1.0}{kg} từ mặt đất lên độ cao $R$ so với mặt đất, với các con số của @ex:itg-escape. Nó bằng bao nhiêu phần của công để thoát ra?
:::
