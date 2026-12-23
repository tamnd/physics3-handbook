---
title: Diện tích dưới đồ thị vận tốc theo thời gian
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/03-acc-area.md
source_hash: "75b314a1"
translator: agent
reviewed_by: ""
---

Độ dốc của đồ thị vận tốc theo thời gian cho gia tốc. Còn diện tích dưới đồ thị cho gì? Mục này cho thấy nó cho độ dịch chuyển, và dùng điều đó để tìm một vật có gia tốc đi được bao xa.

## Vận tốc không đổi: một hình chữ nhật

Một ô tô chạy đều với \qty{12}{m/s} trong \qty{10}{s}. Đồ thị vận tốc theo thời gian của xe ở @fig:acc-rectangle là một đường nằm ngang, và vùng giữa đường đó và trục thời gian là một hình chữ nhật. Chiều cao của hình chữ nhật là vận tốc và chiều rộng là khoảng thời gian. Vậy diện tích hình là $v\,\Delta t = \qty{12}{m/s} \times \qty{10}{s} = \qty{120}{m}$, chính là độ dịch chuyển của ô tô theo @sec:vel-average.

::: figure fig:acc-rectangle {fig=s14-03-rectangle width=0.9}
Đồ thị vận tốc theo thời gian của một ô tô chạy đều với \qty{12}{m/s}. Hình chữ nhật tô màu có chiều cao \qty{12}{m/s} và chiều rộng \qty{10}{s}, nên diện tích của nó là độ dịch chuyển, \qty{120}{m}.
:::

Các đơn vị khớp với nhau, vì trên các trục này một đơn vị diện tích là một mét trên giây nhân với một giây, tức là một mét. Diện tích dưới đồ thị vận tốc theo thời gian là một độ dài.

## Vận tốc thay đổi: các dải mỏng

Khi vận tốc thay đổi, hãy cắt thời gian thành những khoảng ngắn, như ở @fig:acc-strips. Trong mỗi khoảng ngắn, vận tốc chỉ thay đổi một chút, nên chuyển động gần như đều. Độ dịch chuyển trong khoảng đó gần bằng $v\,\Delta t$, là diện tích của một dải mỏng. Độ dịch chuyển trong cả thời gian là tổng của các dải.

::: figure fig:acc-strips {fig=s14-03-strips width=0.9}
Một đồ thị vận tốc theo thời gian cong được cắt thành các dải rộng \qty{1}{s}. Mỗi dải có diện tích $v\,\Delta t$, gần bằng độ dịch chuyển trong giây của nó. Dải sẫm màu là giây từ \qty{7}{s} tới \qty{8}{s}.
:::

Các dải không khớp đúng với đường cong. Một số góc nhô lên trên đường cong, và một số khe hở còn lại dưới nó. Với các dải mỏng hơn, các góc và các khe hở nhỏ đi. Khi đó tổng các dải tiến gần hơn tới diện tích dưới đường cong. Từ đó có một quy tắc cho mọi chuyển động trên một đường thẳng, có gia tốc không đổi hay không. Độ dịch chuyển trong một khoảng thời gian là diện tích giữa đồ thị vận tốc theo thời gian và trục thời gian trong khoảng đó.

## Gia tốc không đổi: một hình chữ nhật và một tam giác

Từ đây trở đi, hãy bấm đồng hồ khi chuyển động bắt đầu. Khi đó $t$ là thời gian tính từ lúc bắt đầu, $v_0$ là vận tốc lúc $t = 0$, và $v$ là vận tốc lúc $t$. Một xe đẩy chuyển động với $v_0 = \qty{4}{m/s}$ rồi nhanh lên với một gia tốc không đổi $a = \qty{2}{m/s^2}$ trong \qty{6}{s}. Trong \qty{6}{s} đó vận tốc của nó tăng thêm $\qty{2}{m/s^2} \times \qty{6}{s} = \qty{12}{m/s}$, nên lúc cuối $v = \qty{16}{m/s}$, và @fig:acc-trapezoid cho thấy hai đồ thị của xe.

::: figure fig:acc-trapezoid {fig=s14-03-trapezoid width=1 interactive=acc-area}
(a) Đồ thị vận tốc theo thời gian của xe đẩy, với diện tích dưới nó được cắt thành một hình chữ nhật \qty{24}{m} và một tam giác \qty{36}{m}. (b) Đồ thị vị trí theo thời gian của cùng xe đẩy đó, với $x = 0$ lúc bắt đầu. Nó đạt \qty{60}{m} lúc \qty{6}{s}.
:::

Ô (a) của @fig:acc-trapezoid cắt diện tích dưới đường thẳng làm hai. Hình chữ nhật dưới độ cao $v_0$ có diện tích $\qty{4}{m/s} \times \qty{6}{s} = \qty{24}{m}$. Đây là độ dịch chuyển mà xe đẩy sẽ có nếu không có gia tốc. Tam giác phía trên nó có đáy \qty{6}{s} và chiều cao \qty{12}{m/s}, nên diện tích tam giác là $\frac{1}{2} \times \qty{6}{s} \times \qty{12}{m/s} = \qty{36}{m}$. Đây là độ dịch chuyển thêm mà gia tốc mang lại. Độ dịch chuyển của xe đẩy là $\qty{24}{m} + \qty{36}{m} = \qty{60}{m}$.

Ô (b) cho thấy cùng chuyển động đó dưới dạng một đồ thị vị trí theo thời gian. Độ dốc của nó là vận tốc, như ở @sec:vel-instantaneous. Vận tốc tăng, nên đồ thị dốc dần và cong lên trên. Một đồ thị vận tốc theo thời gian thẳng đi cùng với một đồ thị vị trí theo thời gian cong, và @sec:acc-equations cho đường cong này dưới dạng một phương trình.

Hình dưới đường thẳng ở ô (a) là một hình thang. Diện tích của nó cũng bằng chiều cao trung bình nhân với chiều rộng. Chiều cao trung bình là $\frac{1}{2}(v_0 + v) = \qty{10}{m/s}$, và $\qty{10}{m/s} \times \qty{6}{s} = \qty{60}{m}$, lại cùng kết quả. Vậy với một gia tốc không đổi, vận tốc trung bình nằm ở giữa vận tốc đầu và vận tốc cuối:
$$ \bar v = \frac{v_0 + v}{2}. $$
Đây là lí do @ex:acc-car có thể dùng giá trị trung bình \qty{10}{m/s}. Quy tắc này chỉ đúng khi đồ thị thẳng. Với đường cong của @fig:acc-strips, vận tốc trung bình không nằm ở giữa hai đầu.

## Diện tích dưới trục thời gian

Một ô tô đồ chơi lăn lên một tấm dốc với \qty{3}{m/s}, chậm lại, dừng sau \qty{3}{s} rồi lăn trở xuống. Với chiều lên dốc là chiều dương, @fig:acc-area-below cho thấy vận tốc của nó trong \qty{5}{s}. Sau \qty{3}{s}, vận tốc là âm và đồ thị đi xuống dưới trục thời gian.

::: figure fig:acc-area-below {fig=s14-03-area-below width=0.9}
Một ô tô đồ chơi lăn lên một tấm dốc, dừng lúc \qty{3}{s} rồi lăn trở xuống. Diện tích phía trên trục thời gian được tính là độ dịch chuyển dương, và diện tích phía dưới trục được tính là độ dịch chuyển âm.
:::

Diện tích dưới trục thời gian được tính thế nào? Nó được tính là âm, vì ở đó mỗi dải có $v$ âm và $v\,\Delta t < 0$. Tam giác phía trên trục có diện tích $\frac{1}{2} \times \qty{3}{s} \times \qty{3}{m/s} = \qty{4.5}{m}$. Tam giác phía dưới có $\frac{1}{2} \times \qty{2}{s} \times \qty{2}{m/s} = \qty{2}{m}$, nên nó được tính là $\qty{-2}{m}$. Độ dịch chuyển sau \qty{5}{s} là $\qty{4.5}{m} - \qty{2}{m} = \qty{2.5}{m}$ theo chiều lên dốc. Quãng đường đi được là tổng các độ lớn, $\qty{4.5}{m} + \qty{2}{m} = \qty{6.5}{m}$, như ở @sec:vel-displacement.

::: example ex:acc-trip-areas (Chuyến đi đi được bao xa)
Tìm độ dịch chuyển của ô tô trong chuyến đi của @fig:acc-trip-slopes, từ \qty{0}{s} tới \qty{20}{s}.

Hãy cắt diện tích dưới đồ thị thành ba phần, như ở @fig:acc-trip-areas. Phần thứ nhất là một tam giác có đáy \qty{6}{s} và chiều cao \qty{12}{m/s}. Phần giữa là một hình chữ nhật rộng \qty{10}{s}, và phần cuối là một tam giác có đáy \qty{4}{s}:
$$ \frac{1}{2} \times \qty{6}{s} \times \qty{12}{m/s} = \qty{36}{m}, \qquad \qty{12}{m/s} \times \qty{10}{s} = \qty{120}{m}, \qquad \frac{1}{2} \times \qty{4}{s} \times \qty{12}{m/s} = \qty{24}{m}. $$
Độ dịch chuyển là tổng, $\Delta x = \qty{36}{m} + \qty{120}{m} + \qty{24}{m} = \qty{180}{m}$. Đồ thị không bao giờ đi xuống dưới trục, nên quãng đường đi được cũng là \qty{180}{m}.

Kiểm tra: vận tốc trung bình là $\qty{180}{m} / \qty{20}{s} = \qty{9}{m/s}$. Giá trị này nhỏ hơn tốc độ cao nhất \qty{12}{m/s} và lớn hơn một nửa tốc độ đó. Điều này hợp với một ô tô dành nửa chuyến đi ở tốc độ cao nhất.
:::

::: figure fig:acc-trip-areas {fig=s14-03-trip-areas width=0.9}
Diện tích dưới đồ thị của chuyến đi, được cắt thành một tam giác, một hình chữ nhật và một tam giác. Trên mỗi phần có ghi độ dịch chuyển của phần đó.
:::

::: check chk:acc-area
1. Một người chạy giữ đều \qty{5}{m/s} trong \qty{6}{s}. Diện tích nào dưới đồ thị vận tốc theo thời gian cho độ dịch chuyển, và nó lớn bao nhiêu?
2. Một chiếc xe tay ga nhanh lên từ trạng thái đứng yên tới \qty{10}{m/s} trong \qty{4}{s} với một gia tốc không đổi. Nó đi được bao xa trong \qty{4}{s} đó?
3. Một phần của một đồ thị vận tốc theo thời gian nằm dưới trục thời gian, và diện tích giữa phần đó và trục là \qty{6}{m}. Phần này thêm gì vào độ dịch chuyển?
:::
