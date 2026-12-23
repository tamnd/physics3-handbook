---
title: Đọc một đồ thị log-log
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/01-pwl-log-log.md
source_hash: "1284d487"
translator: agent:f1
reviewed_by: ""
---

Một đường thẳng trên đồ thị log-log thường là dấu hiệu đầu tiên của một luật lũy thừa. Nhưng cũng dễ thấy một đường như thế ở chỗ không có. Mục này chỉ cách đọc số mũ trên một đồ thị như vậy, và cần bao nhiêu phần của đồ thị thì mới tin được đường thẳng.

## Độ dốc là số mũ

Một **luật lũy thừa** là một hệ thức $y = C x^{\alpha}$ giữa hai đại lượng dương, với một hằng số $C$ và một số mũ $\alpha$, trên một khoảng $x$ đã nêu rõ. Lấy logarit hai vế:
$$ \log_{10} y = \log_{10} C + \alpha \log_{10} x . $$ {#eq:pwl-log-line}
Trên đồ thị log-log đây là một đường thẳng có độ dốc $\alpha$. Vậy hai điểm của đường thẳng là đủ để tìm số mũ:
$$ \alpha = \frac{\log_{10} y_2 - \log_{10} y_1}{\log_{10} x_2 - \log_{10} x_1} = \frac{\log_{10} (y_2/y_1)}{\log_{10} (x_2/x_1)} . $$ {#eq:pwl-two-points}
Tỉ số của hai logarit không phụ thuộc vào cơ số của chúng. Logarit tự nhiên cho cùng giá trị $\alpha$ như $\log_{10}$, và logarit với mọi cơ số khác cũng vậy.

Luật lũy thừa có một tính chất mà không hàm nào khác có. Nhân $x$ với một hệ số $k$, thì $y$ thay đổi $k^{\alpha}$ lần, ở mọi $x$. Một bước gấp 10 lần của $x$ luôn làm $y$ thay đổi cùng một số lần, dù $x$ nhỏ hay lớn. Vậy luật này không có một kích thước riêng mà ở đó cách nó biến đổi thay đổi. Đó là lí do nó là một đường thẳng trên các trục logarit.

::: example ex:pwl-two-points (Số mũ từ hai hành tinh)
Trái Đất quay quanh Mặt Trời ở khoảng cách $a = \qty{1.496e8}{km}$ trong $T = 365.2$ ngày. Sao Hải Vương ở $\qty{4.515e9}{km}$ và mất 59 800 ngày [@williams2026]. Tìm số mũ của luật $T \propto a^{\alpha}$ từ hai hành tinh này.

*Độ thay đổi theo phương ngang.* $\log_{10}(4.515 \times 10^{9} / 1.496 \times 10^{8}) = \log_{10} 30.18 = 1.4797$.

*Độ thay đổi theo phương thẳng đứng.* $\log_{10}(59\,800/365.2) = \log_{10} 163.7 = 2.2142$.

*Độ dốc.* $\alpha = 2.2142/1.4797 = 1.496$.

*Ý nghĩa.* Số mũ bằng 3/2 trong vòng 0,3 %, đúng như định luật thứ ba của Kepler và Chương 4. Hai điểm của một luật lũy thừa ở xa nhau xác định số mũ tốt. Hai điểm gần nhau, hoặc có độ tản mát, xác định nó kém.
:::

@fig:pwl-planets vẽ ví dụ này. Cạnh nằm ngang của tam giác là độ thay đổi ngang và cạnh thẳng đứng là độ thay đổi dọc, cả hai tính theo lũy thừa của mười. Cạnh thứ ba nối Trái Đất với Sao Hải Vương, và độ dốc của nó là số mũ. Sáu hành tinh còn lại cũng nằm trên đường thẳng này.

::: figure fig:pwl-planets {fig=f1-09-planets width=0.8}
Chu kì của tám hành tinh theo kích thước quỹ đạo của chúng, trên các trục log-log. Tam giác màu nhấn nối Trái Đất với Sao Hải Vương. Cạnh nằm ngang và cạnh thẳng đứng của nó là độ thay đổi của các logarit, và tỉ số của chúng là độ dốc của cạnh thứ ba.
:::

Để đọc độ dốc trên một đồ thị log-log đã in, đừng đếm milimét trên trang giấy. Hãy đọc giá trị của hai điểm ở xa nhau trên đường thẳng, rồi dùng @eq:pwl-two-points. Hai trục của một đồ thị log-log thường có các bậc mười dài khác nhau, nên độ dốc 1 không phải lúc nào cũng là một đường nghiêng 45 độ.

## Một bậc mười là không đủ

Có phải mọi đường thẳng trên đồ thị log-log đều là một luật lũy thừa? @fig:pwl-three-laws trả lời bằng ba luật giả định. Cả ba đều bằng 1 ở $x = 1$. Luật thứ nhất là luật lũy thừa $y = x^{-1.1}$. Luật thứ hai là một đường log-chuẩn, tức đường hình chuông của $\ln x$. Luật thứ ba là luật lũy thừa $y = 1/x$, bị cắt bởi thừa số $e^{-(x-1)/50}$.

::: figure fig:pwl-three-laws {fig=f1-09-three-laws width=1}
Ba luật giả định: một luật lũy thừa, một đường log-chuẩn và một luật lũy thừa có ngưỡng cắt dạng mũ. Bên trái: trên một bậc mười, cả ba trông như đường thẳng. Bên phải: trên bốn bậc mười, chúng tách xa nhau.
:::

Trên bậc mười từ 1 đến 10, ba đường cong lệch nhau nhiều nhất khoảng 12 % ở mọi điểm. Trên các trục logarit, 12 % là 0,05 trong $\log_{10} y$, một phần nhỏ của một bậc mười. Vậy cả ba trông đều thẳng, với gần như cùng độ dốc. Trên bốn bậc mười thì độ lệch lớn. Ở $x = 10^{4}$ đường log-chuẩn thấp hơn luật lũy thừa 44 lần, còn đường có ngưỡng cắt đã rơi khỏi đồ thị.

*Độ dốc cục bộ* của một đường cong trên đồ thị log-log là độ dốc của tiếp tuyến của nó,
$$ \alpha_\text{loc} = \frac{\mathrm{d} \ln y}{\mathrm{d} \ln x} . $$ {#eq:pwl-local-slope}
Nó như nhau ở mọi $x$ chỉ với một luật lũy thừa. Với đường log-chuẩn của hình, nó bằng $-1 - (\ln x)/9$. Nó đổi từ $-1$ ở $x = 1$ đến $-1.26$ ở $x = 10$, và mắt không thấy chỗ cong. Clauset, Shalizi và Newman thấy rằng một đường log-chuẩn có thể trông như một luật lũy thừa trên vài bậc mười, và trong dữ liệu khó phân biệt hai luật này [@clauset2009].

Vậy một đường thẳng trên đồ thị log-log là bằng chứng của một luật lũy thừa, nhưng là bằng chứng yếu. Nó mạnh hơn khi đường thẳng đúng trên nhiều bậc mười và khi một mô hình dự đoán được số mũ. Một đường thẳng trên một bậc mười chỉ cho thấy độ dốc cục bộ ít thay đổi trên bậc mười đó.

## Phạm vi của một luật

Không có luật lũy thừa nào trong tự nhiên đúng với mọi $x$. Tốc độ của sóng trên mặt nước tăng theo $\lambda^{1/2}$ với sóng dài và giảm theo $\lambda^{-1/2}$ với sóng gợn ngắn. Hai luật gặp nhau ở 17 mm (@sec:dan-waves). Chương 8 thấy rằng số mũ của công suất các loài thú tăng từ khoảng 0,6 với chuột chù đến khoảng 1 với voi. Một luật lũy thừa là mô hình của dữ liệu trên một khoảng, và số mũ của nó thuộc về khoảng đó.

Các số đếm của @fig:pwl-opening cho thấy cả hai đầu của một khoảng. Dưới độ lớn 4,4 chúng giảm, vì danh mục bỏ sót nhiều trận động đất nhỏ, chứ không phải vì tự nhiên thay đổi. Gutenberg và Richter thấy rằng số đếm của các trận động đất lớn nhất, trên độ lớn 8,5, giảm nhanh hơn luật của họ [@gutenberg1949]. Vậy hãy viết mỗi luật lũy thừa kèm khoảng của dữ liệu của nó, và đừng dùng nó ở xa ngoài khoảng đó.

::: check chk:pwl-log-log
1. Trên đồ thị log-log, một đường thẳng đi qua $(x, y) = (2, 50)$ và $(200, 5)$. Tìm số mũ của nó.
2. Một luật lũy thừa có số mũ 3. Khi $x$ tăng 10 % thì $y$ thay đổi bao nhiêu lần?
3. Dữ liệu nằm trên một đường thẳng của đồ thị log-log với $x$ từ 3 đến 20. Đó có phải là bằng chứng tốt của một luật lũy thừa không? Nêu một lí do.
:::
