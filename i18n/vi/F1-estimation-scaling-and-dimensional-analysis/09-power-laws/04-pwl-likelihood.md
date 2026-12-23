---
title: Số mũ hợp lí cực đại
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/04-pwl-likelihood.md
source_hash: "676b2ac7"
translator: agent:f1
reviewed_by: ""
---

Nhiều bộ dữ liệu không phải là một luật $y(x)$ mà là một danh sách các kích thước. Ví dụ là năng lượng của các trận động đất, kích thước của các thành phố và diện tích của các vụ cháy rừng. Các giá trị lớn của một danh sách như vậy thường theo một luật lũy thừa. Mục này tìm số mũ của một danh sách như vậy. Nó cũng cho thấy vì sao đồ thị thông thường cho một số mũ sai.

## Một đuôi luật lũy thừa

Lấy các giá trị $x$ từ $x_\text{min}$ trở lên. Giả sử tỉ lệ các giá trị nằm trong một khoảng nhỏ $\mathrm{d}x$ gần $x$ là $p(x) \, \mathrm{d}x$, với mật độ xác suất
$$ p(x) = \frac{\alpha - 1}{x_\text{min}} \left( \frac{x}{x_\text{min}} \right)^{-\alpha} , \qquad x \geq x_\text{min} , \quad \alpha > 1 . $$ {#eq:pwl-tail}
Thừa số $(\alpha - 1)/x_\text{min}$ làm cho tổng các tỉ lệ bằng 1. Một danh sách giá trị có mật độ giảm như $x^{-\alpha}$ ở trên một $x_\text{min}$ nào đó có một **đuôi luật lũy thừa**. Tỉ lệ các giá trị từ $x$ trở lên là tích phân của @eq:pwl-tail từ $x$ trở lên:
$$ P(X \geq x) = \left( \frac{x}{x_\text{min}} \right)^{-(\alpha - 1)} . $$ {#eq:pwl-ccdf}
Vậy trên các trục log-log, mật độ giảm với độ dốc $-\alpha$. Tỉ lệ các giá trị từ $x$ trở lên giảm với độ dốc $-(\alpha - 1)$.

Định luật Gutenberg-Richter là một đuôi luật lũy thừa. @sec:pwl-gutenberg-richter đã thấy rằng số trận động đất có năng lượng từ $E$ trở lên giảm như $E^{-b/1.5}$. Với @eq:pwl-ccdf, $\alpha - 1 = b/1.5$, nên $\alpha = 5/3$ khi $b = 1$.

Một đuôi không có kích thước điển hình. Giá trị trung bình của nó là $x_\text{min} (\alpha - 1)/(\alpha - 2)$ khi $\alpha > 2$. Khi $\alpha \leq 2$, tích phân của giá trị trung bình không hội tụ. Khi đó giá trị trung bình của một mẫu tăng không giới hạn khi mẫu lớn lên. Các trận động đất có $\alpha = 5/3$. Vậy năng lượng trung bình của một danh sách động đất phụ thuộc chủ yếu vào trận lớn nhất.

## Cái bẫy của biểu đồ tần số

Bạn sẽ tìm $\alpha$ từ một danh sách như thế nào? Phương pháp thông thường là một biểu đồ tần số. Hãy đếm các giá trị trong các khoảng, rồi chia mỗi số đếm cho kích thước của mẫu và cho độ rộng của khoảng đó. Sau đó khớp một đường thẳng với các logarit bằng bình phương tối thiểu, như ở @sec:pwl-least-squares.

@fig:pwl-hist-bins thử cách này trên một mẫu mô phỏng gồm 1000 giá trị. Một máy tính đã rút chúng từ @eq:pwl-tail với $\alpha = 2.5$ và $x_\text{min} = 1$, nên đáp số đã được biết trước.

::: figure fig:pwl-hist-bins {fig=f1-09-hist-bins width=1 interactive=pwl-fit-traps}
Biểu đồ tần số của một mẫu mô phỏng gồm 1000 giá trị từ một đuôi có số mũ 2,5, trên các trục logarit. Bên trái: các khoảng có độ rộng 1. Bên phải: các khoảng lớn dần theo thừa số $\sqrt{2}$. Đường nét đứt là mật độ của các mẫu, còn đường màu nhấn là phép khớp bằng bình phương tối thiểu với các chấm.
:::

Với các khoảng có độ rộng 1, phép khớp cho $\alpha = 1.66$, xa so với 2,5. Nguyên nhân nằm ở bên phải của đồ thị. Ở đó phần lớn các khoảng không chứa giá trị nào hoặc chỉ chứa một giá trị. Các khoảng trống không có logarit, nên chúng bị bỏ ra. Một khoảng có một giá trị cho mật độ $1/1000$, cao hơn nhiều so với mật độ thật ở đó. Vậy đầu bên phải của đường thẳng bị nâng lên, và độ dốc của nó quá thoải.

Các khoảng lớn dần theo $x$ chứa nhiều giá trị hơn ở đuôi, và phép khớp cho 2,38. Kết quả đó gần hơn, nhưng vẫn quá thấp, và nó thay đổi theo cách chọn các khoảng. Clauset, Shalizi và Newman đã thử các phép khớp như vậy trên 10 000 giá trị mô phỏng với $\alpha = 2.5$. Bình phương tối thiểu trên hai loại biểu đồ tần số cho 1,39 và 1,19 [@clauset2009]. Trong mỗi trường hợp, độ bất định mà phép khớp cho đều nhỏ, nên nó không báo trước gì về sai số [@clauset2009].

## Phương pháp hợp lí cực đại

Một câu hỏi tốt hơn là thế này: với $\alpha$ nào thì mẫu mà bạn có là có xác suất lớn nhất? Với các giá trị độc lập, xác suất của mẫu là tích của các mật độ $p(x_i)$. Tích này là *hàm hợp lí* $\mathcal{L}$. Logarit của nó là
$$ \ln \mathcal{L} = n \ln(\alpha - 1) - n \ln x_\text{min} - \alpha \sum_{i=1}^{n} \ln \frac{x_i}{x_\text{min}} . $$
Cho đạo hàm theo $\alpha$ bằng không: $n/(\alpha - 1) - \sum \ln(x_i/x_\text{min}) = 0$. Điều này cho số mũ hợp lí cực đại
$$ \hat{\alpha} = 1 + n \left[ \sum_{i=1}^{n} \ln \frac{x_i}{x_\text{min}} \right]^{-1} , \qquad u(\hat{\alpha}) = \frac{\hat{\alpha} - 1}{\sqrt{n}} , $$ {#eq:pwl-mle}
trong đó $u(\hat{\alpha})$ là độ bất định chuẩn của nó khi $n$ lớn [@clauset2009]. Phương pháp không cần khoảng hay đồ thị nào. Nó cần tổng các logarit, và không gì khác.

Phương pháp này có các điều kiện riêng của nó. Các giá trị phải độc lập, và $x_\text{min}$ phải được biết. Luật phải đúng với mọi giá trị trên $x_\text{min}$. Clauset và các cộng sự thấy rằng khoảng 50 giá trị trở lên cho một số mũ đáng tin cậy [@clauset2009].

::: example ex:pwl-mle-fifty (Số mũ của 50 giá trị)
Một mẫu mô phỏng gồm 50 giá trị từ một đuôi với $x_\text{min} = 1$ có $\sum \ln x_i = 40.46$. Tìm $\hat{\alpha}$ và độ bất định của nó.

*Số mũ.* $\hat{\alpha} = 1 + 50/40.46 = 2.24$.

*Độ bất định.* $u(\hat{\alpha}) = (2.24 - 1)/\sqrt{50} = 0.17$.

*Ý nghĩa.* Mẫu được rút với $\alpha = 2.5$, cách kết quả 1,5 lần độ bất định. Một khoảng cách như vậy không hiếm với một mẫu. Năm mươi giá trị xác định số mũ đến khoảng $\pm 0.2$.
:::

Với mẫu của @fig:pwl-hist-bins, @eq:pwl-mle cho $\hat{\alpha} = 2.47 \pm 0.05$. @fig:pwl-mle-ccdf so sánh kết quả này với dữ liệu. Nó vẽ tỉ lệ các giá trị từ $x$ trở lên, một đại lượng không cần khoảng, và luật của @eq:pwl-ccdf với $\hat{\alpha}$. Đường thẳng không được khớp với các chấm, nhưng nó đi theo các chấm.

::: figure fig:pwl-mle-ccdf {fig=f1-09-mle-ccdf width=0.8}
Tỉ lệ các giá trị của mẫu ở @fig:pwl-hist-bins từ $x$ trở lên, trên các trục logarit. Đường màu nhấn là @eq:pwl-ccdf với số mũ hợp lí cực đại.
:::

Một mẫu có thể gặp may. @fig:pwl-hundred lặp lại phép thử trên 100 mẫu mô phỏng, mỗi mẫu gồm 1000 giá trị. Khoảng đều cho trung bình $1.51 \pm 0.27$, kèm độ lệch chuẩn của 100 kết quả. Khoảng logarit cho $2.34 \pm 0.16$. Hợp lí cực đại cho $2.51 \pm 0.05$, và độ trải 0,05 khớp với $u(\hat{\alpha}) = 1.5/\sqrt{1000} = 0.047$. Chỉ phương pháp này tìm ra số mũ của các mẫu, và chỉ độ bất định của nó là đúng.

::: figure fig:pwl-hundred {fig=f1-09-hundred width=0.8}
Số mũ của 100 mẫu mô phỏng gồm 1000 giá trị với số mũ 2,5. Chúng đến từ bình phương tối thiểu trên biểu đồ tần số với khoảng đều và khoảng logarit, và từ hợp lí cực đại. Mỗi mẫu một chấm.
:::

## Giá trị b bằng hợp lí cực đại

Độ lớn của các trận động đất cũng tạo thành một đuôi. Với $x = 10^{M}$ trong @eq:pwl-ccdf, định luật Gutenberg-Richter là một đuôi luật lũy thừa theo $x$ với $\alpha - 1 = b$. Thay điều này vào @eq:pwl-mle, với $\ln(x_i/x_\text{min}) = (M_i - M_\text{c}) \ln 10$. Ở đây $M_\text{c}$ là độ lớn thấp nhất của phép khớp. Kết quả là ước lượng của Aki cho giá trị $b$ [@weichert1980]:
$$ b = \frac{\log_{10} e}{\bar{M} - M_\text{c}} , \qquad u(b) = \frac{b}{\sqrt{n}} , $$ {#eq:pwl-b-mle}
trong đó $\bar{M}$ là độ lớn trung bình của $n$ trận động đất có độ lớn từ $M_\text{c}$ trở lên, và $\log_{10} e = 0.4343$. Danh mục cho độ lớn theo phần mười, nên độ lớn 5,5 đại diện cho khoảng từ 5,45 đến 5,55. Với dữ liệu như vậy, $M_\text{c}$ trong @eq:pwl-b-mle là cận dưới của phần mười thấp nhất. Weichert cho dạng của hợp lí cực đại với độ lớn chia theo lớp [@weichert1980]. Với dữ liệu dưới đây, nó cho giá trị $b$ lớn hơn 0,5 %.

::: example ex:pwl-b-mle (Giá trị b của thế giới bằng hợp lí cực đại)
`usgs-comcat` có $n = 2377$ trận động đất có độ lớn từ 5,5 trở lên trong năm năm, với độ lớn trung bình $\bar{M} = 5.859$. Tìm $b$ và độ bất định của nó.

*Cận dưới.* Phần mười thấp nhất là 5,5, nên $M_\text{c} = 5.45$.

*Giá trị b.* $b = 0.4343/(5.859 - 5.45) = 0.4343/0.409 = 1.06$.

*Độ bất định.* $u(b) = 1.06/\sqrt{2377} = 0.02$.

*Ý nghĩa.* Phép khớp bình phương tối thiểu của @ex:pwl-b-value cho $1.030 \pm 0.007$. Hai kết quả lệch nhau 0,03. Con số đó lớn hơn bốn lần độ bất định của bình phương tối thiểu, nhưng chỉ khoảng 1,5 lần độ bất định của @eq:pwl-b-mle.
:::

Độ bất định mới có đúng không? Hãy khớp lại riêng từng năm. Theo @eq:pwl-b-mle, năm năm cho $b$ từ 1,03 đến 1,09, mỗi giá trị có độ bất định gần 0,05. Độ lệch chuẩn của chúng là 0,03. Độ trải giữa các năm không lớn hơn độ bất định của một năm, nên có thể tin độ bất định của @eq:pwl-b-mle. Với bình phương tối thiểu, độ trải bằng năm lần độ bất định.

Cùng phương pháp này còn cho thấy phép khớp nên bắt đầu từ đâu. @fig:pwl-b-cutoff cho $b$ từ @eq:pwl-b-mle với mỗi độ lớn thấp nhất từ 4,0 đến 7,0.

::: figure fig:pwl-b-cutoff {fig=f1-09-b-cutoff width=0.8 interactive=pwl-gr-cutoff}
Giá trị $b$ theo hợp lí cực đại từ các trận động đất có độ lớn từ $M_\text{c}$ trở lên của `usgs-comcat`, theo $M_\text{c}$. Các thanh cho thấy độ bất định chuẩn. Chấm màu nhấn là điểm bắt đầu của phép khớp ở @sec:pwl-gutenberg-richter.
:::

Dưới 4,5, giá trị $b$ giảm nhanh. Ở đó danh mục bỏ sót nhiều trận động đất nhỏ, nên độ lớn trung bình quá cao và $b$ quá thấp. Từ 4,5 đến 5,0, giá trị $b$ gần 1,2. Nó thay đổi nhiều hơn độ bất định của nó từ một phần mười sang phần mười kế tiếp. Đây là các độ lớn mà ở đó số đếm nằm trên luật ở @fig:pwl-opening. Từ khoảng 5,2 trở lên, các giá trị khớp nhau trong phạm vi độ bất định của chúng. Phép khớp nên bắt đầu ở nơi $b$ thôi thay đổi, và 5,5 nằm an toàn trong vùng đó. Trên 6,7 các thanh dài, vì còn ít trận động đất.

::: check chk:pwl-likelihood
1. Năm giá trị trên $x_\text{min} = 1$ có $\sum \ln x_i = 3.0$. Tìm $\hat{\alpha}$ và $u(\hat{\alpha})$. Vì sao bạn không nên tin nhiều vào kết quả này?
2. Vì sao bình phương tối thiểu trên một biểu đồ tần số với các khoảng cùng độ rộng cho một số mũ quá nhỏ?
3. Độ lớn trung bình của 400 trận động đất có độ lớn từ 4,0 trở lên, cho theo phần mười, là 4,40. Tìm $b$ và $u(b)$.
:::
