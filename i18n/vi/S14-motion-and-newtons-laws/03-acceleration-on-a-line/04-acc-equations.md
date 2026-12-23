---
title: Các phương trình của chuyển động có gia tốc không đổi
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/04-acc-equations.md
source_hash: "4e1373cf"
translator: agent
reviewed_by: ""
---

Độ dốc và diện tích của một đồ thị vận tốc theo thời gian thẳng cho bốn phương trình ngắn. Với các phương trình này, bạn có thể tìm vận tốc, thời gian hoặc độ dịch chuyển của một vật có gia tốc không đổi mà không cần đồ thị.

## Bốn phương trình từ một đồ thị

Hãy xét một chuyển động trên một đường thẳng với gia tốc không đổi $a$. Hãy bắt đầu tính giờ ở đầu khoảng thời gian, như ở @sec:acc-area: $v_0$ là vận tốc tại $t = 0$, $v$ là vận tốc tại thời điểm $t$, và $\Delta x$ là độ dịch chuyển từ $t = 0$ tới $t$. Khi đó đồ thị vận tốc theo thời gian là một đường thẳng bắt đầu ở độ cao $v_0$ và có độ dốc $a$, như ở @fig:acc-derive-v2.

::: figure fig:acc-derive-v2 {fig=s14-03-derive-v2 width=1}
Đồ thị vận tốc theo thời gian thẳng của một chuyển động có gia tốc không đổi, không có số. (a) Diện tích dưới đường thẳng là một hình thang, với độ cao trung bình $\frac{1}{2}(v_0 + v)$. (b) Cùng diện tích đó được cắt thành một hình chữ nhật có độ cao $v_0$ và một tam giác có đáy $t$ và độ cao $v - v_0 = at$.
:::

::: derivation der:acc-constant-equations (Bốn phương trình của chuyển động có gia tốc không đổi)
Độ dốc của đường thẳng là gia tốc. Từ $t = 0$ tới thời điểm $t$, độ tăng theo chiều đứng của đường thẳng là $v - v_0$ và độ dài theo chiều ngang là $t$, nên $a = (v - v_0)/t$, hay
$$ v = v_0 + at. $$ {#eq:acc-v}
Độ dịch chuyển là diện tích dưới đường thẳng. Ở hình (a) của @fig:acc-derive-v2, diện tích là một hình thang, với độ cao trung bình $\frac{1}{2}(v_0 + v)$ và bề rộng $t$:
$$ \Delta x = \frac{1}{2}(v_0 + v)\,t. $$ {#eq:acc-x-mean}
Ở hình (b), cùng diện tích đó là một hình chữ nhật có độ cao $v_0$ và bề rộng $t$. Phía trên nó là một tam giác có đáy $t$ và độ cao $v - v_0 = at$. Tổng của hai diện tích là $v_0 t + \frac{1}{2}\,t \cdot at$:
$$ \Delta x = v_0 t + \frac{1}{2} a t^2. $$ {#eq:acc-x}
Phương trình cuối cùng không chứa thời gian. Khi $a \neq 0$, @eq:acc-v cho $t = (v - v_0)/a$. Hãy thay biểu thức này vào @eq:acc-x-mean:
$$ \Delta x = \frac{(v + v_0)(v - v_0)}{2a} = \frac{v^2 - v_0^2}{2a}. $$
Nhân cả hai vế với $2a$ và chuyển $v_0^2$ sang vế bên kia:
$$ v^2 = v_0^2 + 2a\,\Delta x. $$ {#eq:acc-v2}
Khi $a = 0$, @eq:acc-v cho $v = v_0$, và @eq:acc-v2 cũng đúng.
:::

Bốn phương trình dựa trên một điều kiện: gia tốc không đổi trong cả khoảng thời gian. Chúng cũng cần chuyển động nằm trên một đường thẳng, với một chiều dương chung cho $\Delta x$, $v_0$, $v$ và $a$. Ngoài ra, $t = 0$ phải là đầu khoảng thời gian. Nếu gia tốc thay đổi giữa chừng, như trong chuyến đi ở @fig:acc-trip-slopes, hãy dùng các phương trình cho từng phần với $a$ riêng của phần đó. Hoặc dùng độ dốc và diện tích của đồ thị. Nếu gia tốc thay đổi liên tục, như ở hình (b) của @fig:acc-constant-changing, thì bốn phương trình không áp dụng được.

## Dùng phương trình nào

Mỗi phương trình chứa bốn trong năm đại lượng $v_0$, $v$, $a$, $t$ và $\Delta x$, và bỏ ra một đại lượng, như @fig:acc-equation-chart cho thấy. Khi bạn biết ba trong năm đại lượng, một phương trình cho đại lượng thứ tư, rồi phương trình nào cũng cho đại lượng thứ năm. Vậy nên chọn phương trình nào? Hãy chọn phương trình bỏ ra đại lượng mà bạn không biết và không được hỏi.

::: figure fig:acc-equation-chart {fig=s14-03-equation-chart width=0.9}
Bốn phương trình của chuyển động có gia tốc không đổi. Một hình tròn tô kín cho thấy phương trình chứa đại lượng đó, và một hình tròn rỗng cho thấy đại lượng duy nhất mà phương trình bỏ ra.
:::

Hãy thay mỗi giá trị vào kèm theo dấu. Nếu vật chậm lại trong khi chuyển động theo chiều dương, $a$ âm. Nếu vật chuyển động theo chiều âm, $v_0$ hoặc $v$ cũng âm. Dấu sai không làm phép tính dừng lại, nên hãy kiểm tra kết quả với chuyển động ở cuối.

::: example ex:acc-quadratic (Mất bao lâu để đi 50 m)
Một ô tô xuất phát từ trạng thái đứng yên ở một đèn giao thông và tăng tốc với gia tốc không đổi $a = \qty{2.0}{m/s^2}$. Nó mất bao lâu để đi hết $\Delta x = \qty{50}{m}$ đầu tiên?

Ô tô xuất phát từ trạng thái đứng yên, nên $v_0 = \qty{0}{m/s}$. Đề bài hỏi thời gian và không cho vận tốc cuối, nên hãy dùng @eq:acc-x, phương trình bỏ ra $v$:
$$ \Delta x = v_0 t + \frac{1}{2} a t^2 = \frac{1}{2} a t^2. $$
Đây là một phương trình bậc hai theo $t$. Với các số, $\qty{50}{m} = \frac{1}{2} \times \qty{2.0}{m/s^2} \times t^2$, nên $t^2 = \qty{50}{s^2}$. Phương trình có hai nghiệm $t = \pm\sqrt{\qty{50}{s^2}}$. Nghiệm âm là một thời điểm trước lúc xuất phát, khi ô tô còn chưa chuyển động, nên hãy loại nó:
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{7.07}{s}. $$

Kiểm tra: @fig:acc-parabola cho thấy đồ thị vị trí theo thời gian của ô tô này, $x = \frac{1}{2} a t^2$ với $a = \qty{2.0}{m/s^2}$, và đồ thị đạt \qty{50}{m} ngay sau \qty{7}{s}. Tại \qty{7.07}{s} ô tô chuyển động với $v = at = \qty{14.1}{m/s}$, và @eq:acc-x-mean lại cho $\frac{1}{2} \times \qty{14.1}{m/s} \times \qty{7.07}{s} = \qty{50}{m}$.
:::

## Đồ thị vị trí theo thời gian là một parabol

Hãy đặt $x = 0$ ở điểm xuất phát. Khi đó $\Delta x = x$, và @eq:acc-x cho $x = v_0 t + \frac{1}{2} a t^2$. Vị trí là một hàm bậc hai của thời gian, nên đồ thị vị trí theo thời gian của một chuyển động có gia tốc không đổi là một parabol. Ô tô ở @ex:acc-quadratic có $v_0 = 0$ và $a = \qty{2.0}{m/s^2}$, nên tính theo mét và giây thì $x = t^2$ và $v = 2t$.

::: figure fig:acc-parabola {fig=s14-03-parabola width=1}
Ô tô ở @ex:acc-quadratic. (a) Đồ thị vận tốc theo thời gian của nó, một đường thẳng. (b) Đồ thị vị trí theo thời gian của nó, một parabol, với các tiếp tuyến tại \qty{2}{s}, \qty{4}{s} và \qty{6}{s} vẽ nét đứt. Độ dốc của mỗi tiếp tuyến bằng độ cao của đường thẳng ở hình (a) tại cùng thời điểm.
:::

Hai đồ thị ở @fig:acc-parabola cho thấy cùng một chuyển động. Độ dốc của tiếp tuyến với parabol là vận tốc, như ở @sec:vel-instantaneous. Tại \qty{2}{s}, \qty{4}{s} và \qty{6}{s}, tiếp tuyến có độ dốc \qty{4}{m/s}, \qty{8}{m/s} và \qty{12}{m/s}, là độ cao của đường thẳng tại các thời điểm đó. Vận tốc tăng đều, nên tiếp tuyến dốc dần lên một cách đều đặn. Một đồ thị vận tốc theo thời gian thẳng và một parabol cho vị trí là hai cách nhìn của cùng một chuyển động có gia tốc không đổi.

::: example ex:acc-speed-30m (Tốc độ sau 30 m)
Một chiếc xe đẩy xuất phát từ trạng thái đứng yên và lăn $\Delta x = \qty{30}{m}$ xuống một con dốc dài và thẳng với gia tốc không đổi $a = \qty{3.0}{m/s^2}$. Ở cuối dốc, nó chuyển động nhanh bao nhiêu?

Xe đẩy xuất phát từ trạng thái đứng yên, nên $v_0 = \qty{0}{m/s}$. Đề bài hỏi tốc độ và không cho thời gian, nên hãy dùng @eq:acc-v2, phương trình bỏ ra $t$:
$$ v^2 = v_0^2 + 2a\,\Delta x = \qty{180}{m^2/s^2}. $$
Xe đẩy chuyển động xuống dốc, theo chiều dương, nên hãy lấy nghiệm dương:
$$ v = \sqrt{2a\,\Delta x} = \qty{13.4}{m/s}. $$

Kiểm tra: theo @eq:acc-v, xe đẩy cần $t = v/a = \qty{4.47}{s}$ để đạt tốc độ này. Khi đó @eq:acc-x-mean cho $\Delta x = \frac{1}{2} \times \qty{13.4}{m/s} \times \qty{4.47}{s} = \qty{30}{m}$, đúng bằng chiều dài con dốc.
:::

::: check chk:acc-equations
1. Bạn biết $v_0$, $a$ và $\Delta x$ của một chuyển động có gia tốc không đổi, và bạn muốn tìm $v$. Phương trình nào cho $v$ trong một bước?
2. Một chiếc xe đẩy chuyển động với \qty{2.0}{m/s} rồi tăng tốc với gia tốc không đổi \qty{0.50}{m/s^2} trong \qty{4.0}{s}. Vận tốc của nó ở cuối là bao nhiêu?
3. Gia tốc của một ô tô nhỏ dần khi ô tô tăng tốc. Bạn có thể tìm độ dịch chuyển của nó bằng @eq:acc-x không? Nếu không, bạn có thể tìm nó bằng cách nào?
:::
