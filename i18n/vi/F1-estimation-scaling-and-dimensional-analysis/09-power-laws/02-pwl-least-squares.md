---
title: Khớp một đường thẳng trên các thang logarit
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/02-pwl-least-squares.md
source_hash: "c54ed672"
translator: agent:f1
reviewed_by: ""
---

Hai điểm cho một số mũ, nhưng dữ liệu thật có nhiều điểm, và mỗi điểm có độ tản mát. Phép khớp bằng bình phương tối thiểu dùng tất cả các điểm và cho cả độ bất định của số mũ. Mục này trình bày phép khớp trên các thang logarit và các điều kiện để độ bất định của nó đúng với điều nó nói.

## Đường bình phương tối thiểu

Viết $X_i = \log_{10} x_i$ và $Y_i = \log_{10} y_i$ cho $n$ điểm của dữ liệu. Phép khớp tìm đường thẳng $Y = a + b X$ làm cho tổng bình phương các khoảng cách theo phương thẳng đứng
$$ S(a, b) = \sum_{i=1}^{n} \left( Y_i - a - b X_i \right)^{2} $$ {#eq:pwl-ssr}
nhỏ nhất có thể. Độ dốc $b$ của đường tốt nhất là số mũ $\alpha$ của luật lũy thừa, và $10^{a}$ là hằng số $C$ của nó.

::: derivation der:pwl-least-squares (Đường bình phương tối thiểu)
*Điều kiện.* Ở giá trị nhỏ nhất của $S$, các đạo hàm của nó theo $a$ và theo $b$ đều bằng không.

*Đạo hàm theo $a$.* $\partial S/\partial a = -2 \sum (Y_i - a - b X_i) = 0$, nên $\sum Y_i = n a + b \sum X_i$. Chia cho $n$: $a = \bar{Y} - b \bar{X}$, trong đó $\bar{X}$ và $\bar{Y}$ là các giá trị trung bình. Đường tốt nhất đi qua điểm $(\bar{X}, \bar{Y})$.

*Đạo hàm theo $b$.* $\partial S/\partial b = -2 \sum X_i (Y_i - a - b X_i) = 0$. Thay $a = \bar{Y} - b \bar{X}$ vào: $\sum X_i (Y_i - \bar{Y}) = b \sum X_i (X_i - \bar{X})$.

*Các tổng.* $\sum (Y_i - \bar{Y}) = 0$ và $\sum (X_i - \bar{X}) = 0$, nên có thể trừ $\bar{X}$ khỏi $X_i$ ở cả hai vế. Với $S_{XX} = \sum (X_i - \bar{X})^{2}$ và $S_{XY} = \sum (X_i - \bar{X})(Y_i - \bar{Y})$,
$$ b = \frac{S_{XY}}{S_{XX}} , \qquad a = \bar{Y} - b \bar{X} . $$ {#eq:pwl-lsq}
:::

Độ tản mát của các điểm quanh đường thẳng cho độ bất định. Phần dư của một điểm là $r_i = Y_i - a - b X_i$. Đường thẳng có hai con số tìm từ dữ liệu, nên các phần dư có $n - 2$ bậc tự do, và độ lệch chuẩn của chúng là $s = \sqrt{\sum r_i^{2} / (n - 2)}$. Độ bất định chuẩn của độ dốc và của tung độ gốc là
$$ u(b) = \frac{s}{\sqrt{S_{XX}}} , \qquad u(a) = s \sqrt{\frac{1}{n} + \frac{\bar{X}^{2}}{S_{XX}}} . $$ {#eq:pwl-lsq-u}
Độ dốc được xác định tốt hơn khi các điểm ít tản mát hơn và khi chúng trải trên nhiều bậc mười của $x$ hơn. Math 3.0 rút ra các độ bất định này ở math3:P2.

::: example ex:pwl-five-points (Độ dốc và độ bất định của nó từ năm loài thú)
Bộ dữ liệu `mammal-bmr` cho khối lượng và công suất lúc nghỉ của năm loài thú [@demagalhaes2024]. Hãy khớp một luật lũy thừa $P = C m^{\alpha}$ với chúng, với $m$ tính bằng kg và $P$ tính bằng W.

| Loài | $m$ (kg) | $P$ (W) | $X = \log_{10} m$ | $Y = \log_{10} P$ |
| --- | --- | --- | --- | --- |
| chuột nhắt | 0,018 | 0,271 | $-1.7447$ | $-0.5670$ |
| chuột cống | 0,2069 | 1,404 | $-0.6842$ | 0,1474 |
| thỏ | 2,1679 | 7,395 | 0,3360 | 0,8689 |
| người | 70 | 82,78 | 1,8451 | 1,9179 |
| bò | 347 | 306,77 | 2,5403 | 2,4868 |

*Các giá trị trung bình.* $\bar{X} = 0.4585$ và $\bar{Y} = 0.9708$.

*Các tổng.* $S_{XX} = 12.432$ và $S_{XY} = 8.811$.

*Đường thẳng.* $b = 8.811/12.432 = 0.70874$, và $a = 0.9708 - 0.70874 \times 0.4585 = 0.6458$, nên $C = 10^{0.6458} = \qty{4.42}{W}$.

*Độ tản mát.* Các phần dư là 0,0237, $-0.0135$, $-0.0151$, $-0.0356$ và 0,0405, nên $s = \sqrt{0.003883/3} = 0.0360$. @fig:pwl-lsq vẽ đường thẳng qua năm điểm và các phần dư ở bên dưới.

*Độ bất định.* $u(b) = 0.0360/\sqrt{12.432} = 0.0102$, nên $\alpha = 0.709 \pm 0.010$.

*Ý nghĩa.* Chương 8 đã khớp cả 422 loài thú của bộ dữ liệu và được $0.709 \pm 0.008$. Năm loài cho kết quả gần như vậy, vì khối lượng của chúng trải trên bốn bậc mười và chúng nằm sát đường thẳng. 422 loài tản mát nhiều hơn khoảng năm lần: độ lệch chuẩn của các phần dư của chúng là 0,19. Năm loài chọn ngẫu nhiên cũng sẽ tản mát nhiều như vậy, và chúng sẽ cho độ bất định gần 0,05.
:::

::: figure fig:pwl-lsq {fig=f1-09-lsq width=0.8}
Năm loài thú của @ex:pwl-five-points trên các trục log-log, với đường bình phương tối thiểu. Phía dưới: phần dư của chúng, với các đường đứt nét ở $\pm s$.
:::

## Các điều kiện của phép khớp

Các con số của @eq:pwl-lsq-u chỉ đúng khi dữ liệu thỏa mãn một số điều kiện. Bình phương tối thiểu trên các thang logarit giả thiết bốn điều:

1. Các giá trị của $x$ được biết rõ, và mọi độ tản mát nằm ở $y$.
2. Độ tản mát của một điểm không phụ thuộc vào độ tản mát của các điểm khác.
3. Độ tản mát của $\log y$ có cùng một cỡ ở mọi $x$. Vậy $y$ tản mát cùng một số lần ở mọi kích thước, ví dụ 20 % với một con chuột nhắt và 20 % với một con bò.
4. Luật là một đường thẳng trên các trục logarit trên toàn khoảng của dữ liệu.

Đồ thị phần dư theo $X$ kiểm tra hai điều kiện cuối. Khi chúng đúng, các phần dư tản mát quanh số không mà không có dạng nào, như ở khung dưới của @fig:pwl-lsq. Một đường cong trong các phần dư vi phạm điều kiện 4, và một độ trải tăng theo $X$ vi phạm điều kiện 3. Đồ thị này không kiểm tra được điều kiện 2, vì điều kiện đó phụ thuộc vào cách dữ liệu được tạo ra. @exr:pwl-residual-patterns cho ba đồ thị không đạt.

Khi điều kiện 3 sai, các điểm tản mát nhiều nhất kéo đường thẳng quá mạnh. Khi điều kiện 4 sai, độ dốc phụ thuộc vào khoảng của dữ liệu, như với các loài thú của Chương 8. Khi điều kiện 2 sai, độ tản mát của các phần dư không đo được độ bất định, và $u(b)$ có thể nhỏ hơn thực tế rất nhiều. @sec:pwl-gutenberg-richter gặp trường hợp này.

## Đường thẳng đi xa được đến đâu?

Đường khớp có độ bất định riêng, và nó tăng khi đi xa khỏi giữa dữ liệu. Ở giá trị $X$, dải 95 % của đường thẳng là
$$ Y = a + b X \pm t \, s \sqrt{\frac{1}{n} + \frac{(X - \bar{X})^{2}}{S_{XX}}} , $$ {#eq:pwl-band}
trong đó $t$ là hệ số Student với $n - 2$ bậc tự do, bằng 3,18 với năm điểm. @fig:pwl-slope-band vẽ dải này cho năm loài thú.

::: figure fig:pwl-slope-band {fig=f1-09-slope-band width=0.8}
Dải 95 % của đường thẳng khớp với năm loài thú, dưới dạng độ chênh của $\log_{10} P$ so với đường thẳng, theo khối lượng. Các chấm là năm loài thú. Đường chấm đánh dấu cá voi xanh của Chương 8.
:::

Dải hẹp nhất ở $\bar{X}$, khối lượng khoảng 3 kg, nơi nó bằng $\pm 0.05$ trong $\log_{10} P$. Ở cá voi xanh 136 t nó bằng $\pm 0.16$, tức lệch lên hay xuống 1,45 lần. Đó là độ bất định của đường thẳng, nếu luật vẫn là đường thẳng cho đến tận cá voi. Chương 8 thấy rằng không phải vậy: đường của mọi loài thú bị cong, và ba phép khớp cho các giá trị của cá voi lệch nhau 9 lần. Dải của @eq:pwl-band kiểm tra đường thẳng với chính dữ liệu của nó. Nó không cho bạn biết luật có đúng ở nơi bạn không có dữ liệu hay không.

Phép khớp cho cùng độ dốc với mọi cơ số của logarit, vì độ dốc là một tỉ số của các logarit. Tung độ gốc thì thay đổi: với logarit tự nhiên nó là $\ln C$, chứ không phải $\log_{10} C$. Hãy luôn nêu cơ số mà bạn đã dùng.

::: check chk:pwl-least-squares
1. Một phép khớp trên các thang logarit cho $b = 0.50$ với $s = 0.02$ và $S_{XX} = 4.0$. Tìm $u(b)$.
2. Cùng dữ liệu ấy trải trên số bậc mười gấp đôi, với cùng độ tản mát và cùng số điểm. $u(b)$ thay đổi bao nhiêu lần?
3. Các phần dư của một phép khớp dương ở hai đầu và âm ở giữa. Điều kiện nào không đạt?
:::
