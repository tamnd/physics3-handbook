---
title: Giải phương trình chuyển động
source: content/M1-mechanics/03-newtons-laws/06-equations-of-motion.md
source_hash: "0920af7b"
translator: agent:m1ch03
reviewed_by: ""
---

Khi vận động viên lao khỏi bàn đạp xuất phát, mặt đất đẩy người đó mạnh đến đâu? Dưới đường chạy không có chiếc cân nào, nhưng ta biết thời gian tại từng mốc \qty{10}{m}, và trong mục này bạn sẽ tìm ra lực từ các thời gian đó. Giản đồ lực và định luật 2 cho ta phương trình chuyển động @eq:equation-of-motion, $m\ddot{x} = F(t, x, v)$. Muốn dự đoán chuyển động, ta phải giải phương trình này. Có ba loại lực cho một phương trình giải được bằng tay: lực chỉ phụ thuộc thời gian, chỉ phụ thuộc vận tốc, hoặc chỉ phụ thuộc vị trí. Với phần lớn các lực khác, ta để máy tính đi từng bước nhỏ theo thời gian. Mục này giải ba trường hợp đó bằng tay, khớp một mô hình [vận động viên chạy nước rút]{.idx key="mô hình vận động viên chạy nước rút"} với một cuộc đua thật, rồi đi những bước đầu tiên của một phương pháp số.

## Lực phụ thuộc thời gian

Khi lực là một hàm đã biết $F(t)$, định luật 2 là $\mathrm{d}v/\mathrm{d}t = F(t)/m$. Lấy tích phân một lần để có vận tốc, và thêm một lần nữa để có vị trí:
$$ v(t) = v_0 + \frac{1}{m}\int_0^t F(t')\,\mathrm{d}t', \qquad x(t) = x_0 + \int_0^t v(t')\,\mathrm{d}t'. $$ {#eq:force-of-t}
Tích phân của lực theo thời gian là xung lượng của lực. Chương 5 dùng nó để xét các va chạm.

::: example ex:kick (Một cú đẩy tắt dần)
Một bàn chân đá một quả bóng khối lượng \qty{0.45}{kg} đang đứng yên. Mô hình hoá lực của bàn chân là $F(t) = F_0 e^{-t/\tau}$, với $F_0 = \qty{2000}{N}$ và $\tau = \qty{5.0}{ms}$. Tìm vận tốc của quả bóng theo thời gian và vận tốc cuối của nó.

Giản đồ lực nằm trong @fig:force-of-t. Trong lúc đá, trọng lượng của quả bóng, \qty{4.4}{N}, nhỏ hơn $F_0$ khoảng 450 lần, và ta bỏ qua nó. Với $v_0 = 0$, @eq:force-of-t cho
$$ v(t) = \frac{F_0}{m}\int_0^t e^{-t'/\tau}\,\mathrm{d}t' = \frac{F_0\tau}{m}\left(1 - e^{-t/\tau}\right). $$
Vận tốc cuối là $F_0\tau/m = \qty{2000}{N} \times \qty{0.0050}{s} / \qty{0.45}{kg} = \qty{22.2}{m/s}$. Sau một khoảng thời gian $\tau$, quả bóng có 63 phần trăm vận tốc đó, tức \qty{14.0}{m/s}, và sau $3\tau$ nó có 95 phần trăm. Kiểm tra đơn vị: N s/kg = m/s.
:::

::: figure fig:force-of-t {fig=m1-03-force-of-t width=1 alt="Bên trái: giản đồ lực của quả bóng với một mũi tên lực từ bàn chân. Ở giữa: lực theo thời gian tính bằng mili giây, giảm từ 2000 niutơn. Bên phải: vận tốc theo thời gian, tăng tiến tới 22,2 mét trên giây."}
Một cú đẩy tắt dần. (a) Giản đồ lực của quả bóng trong lúc đá: lực $\mathbf{F}$ của bàn chân. Trọng lượng quá nhỏ để vẽ ở tỉ lệ này. (b) Lực $F = F_0 e^{-t/\tau}$ với $F_0$ = \qty{2000}{N} và $\tau$ = \qty{5.0}{ms}. (c) Vận tốc của quả bóng.
:::

Trong một cú đá thật, lực lúc đầu tăng rồi giảm, tất cả trong khoảng \qty{10}{ms}. Vận tốc cuối chỉ phụ thuộc diện tích dưới đường $F(t)$, ở đây là $F_0\tau = \qty{10}{N s}$. Hai cú đá có cùng diện tích này thì cho quả bóng cùng một vận tốc.

## Lực phụ thuộc vận tốc

Đạp xe càng nhanh, bạn càng thấy không khí đẩy lại mạnh. [Lực cản]{.idx key="lực cản"} của không khí hay của nước phụ thuộc vận tốc. Khi lực là $F(v)$, định luật 2 là $m\,\mathrm{d}v/\mathrm{d}t = F(v)$. Đưa mọi $v$ về một vế và $t$ về vế kia, rồi lấy tích phân hai vế. Đây là phương pháp tách biến (math3:N1, Chương 17).

::: derivation der:linear-drag-velocity (Vận tốc dưới một lực không đổi và một lực cản tuyến tính)
Một vật khối lượng $m$ bắt đầu chuyển động từ trạng thái nghỉ. Một lực không đổi $F_0$ đẩy nó, và một lực cản $bv$ giữ nó lại. Đặt $\tau = m/b$, để lực cản là $mv/\tau$. Định luật 2 là
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = F_0 - \frac{mv}{\tau}, \qquad \text{hay} \qquad \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{v_t - v}{\tau}, \quad v_t = \frac{F_0\tau}{m}. $$
Với $v < v_t$, tách biến và lấy tích phân từ $0$ đến $t$:
$$ \int_0^v \frac{\mathrm{d}v'}{v_t - v'} = \int_0^t \frac{\mathrm{d}t'}{\tau}, \qquad -\ln\frac{v_t - v}{v_t} = \frac{t}{\tau}. $$
Vậy
$$ v(t) = v_t\left(1 - e^{-t/\tau}\right), \qquad x(t) = v_t\left(t - \tau\left(1 - e^{-t/\tau}\right)\right), $$ {#eq:linear-drag-v}
trong đó $x(t)$ là tích phân của $v$ với $x(0) = 0$. Đơn vị khớp nhau: $F_0\tau/m$ có đơn vị N s/kg = m/s.
:::

Tốc độ tăng dần về phía tốc độ giới hạn $v_t$, tại đó lực cản bằng lực đẩy và hợp lực bằng không. Tốc độ không bao giờ đạt $v_t$, nhưng sau $3\tau$ nó cách $v_t$ không quá 5 phần trăm và sau $5\tau$ không quá 1 phần trăm. @fig:force-of-v cho thấy tốc độ tiến dần đến $v_t$ như thế nào với ba giá trị của $\tau$ và cùng một lực đẩy. $\tau$ lớn hơn nghĩa là lực cản nhỏ hơn: vật mất nhiều thời gian hơn để đạt tốc độ giới hạn, và tốc độ giới hạn cao hơn. Chương 2 đã dùng cùng phương trình này cho vật ném với lực cản tuyến tính, và Chương 4 cho lực cản của không khí.

::: figure fig:force-of-v {fig=m1-03-force-of-v interactive=force-of-v width=0.9 alt="Ba đường cong tốc độ theo thời gian với một lực đẩy không đổi trên mỗi kilôgam bằng 10 niutơn và các thời gian cản 0,5; 1 và 2 giây. Mỗi đường đi lên rồi thoải dần, tiến tới đường nét đứt của riêng nó ở 5, 10 và 20 mét trên giây."}
Tốc độ dưới một lực đẩy không đổi $F_0/m$ = \qty{10}{N/kg} và một lực cản tuyến tính, từ trạng thái nghỉ, với $\tau$ = \qty{0.5}{s}, \qty{1.0}{s} và \qty{2.0}{s}. Mỗi đường tiến tới tốc độ giới hạn của nó $v_t = F_0\tau/m$ (đường nét đứt màu xám). Tiếp tuyến tại $t = 0$ (chấm chấm) có hệ số góc $F_0/m$ với cả ba đường. Tiếp tuyến này đạt $v_t$ tại $t = \tau$. Trong hình động, bạn chọn $F_0/m$ và $\tau$.
:::

## Lực phụ thuộc vị trí

Lò xo càng bị kéo giãn thì kéo lại càng mạnh: lực của nó phụ thuộc vị trí. Khi lực là $F(x)$, ta không tách được $v$ khỏi $t$, vì $x$ cản đường. Nhân hai vế của $m\,\mathrm{d}v/\mathrm{d}t = F(x)$ với $v = \mathrm{d}x/\mathrm{d}t$. Vế trái là đạo hàm theo thời gian của $\tfrac{1}{2}mv^2$. Lấy tích phân theo thời gian:
$$ \tfrac{1}{2}mv^2 - \tfrac{1}{2}mv_0^2 = \int_{x_0}^{x} F(x')\,\mathrm{d}x'. $$ {#eq:force-of-x}
Phương trình này cho tốc độ tại mỗi vị trí, và lấy tích phân một lần nữa thì được thời gian. Vế trái là độ biến thiên động năng, và vế phải là công của lực. Chương 6 bắt đầu từ phương trình này.

## Mô hình vận động viên chạy nước rút

Lúc xuất phát trong cuộc đua \qty{100}{m}, vận động viên tăng tốc rất nhanh. Sau đó gia tốc giảm, và sau khoảng \qty{50}{m} tốc độ gần như không đổi. Mô hình đơn giản nhất cho chuyển động này là phương trình lực cản tuyến tính của @der:linear-drag-velocity, với một thời gian $\tau$ mà ta khớp theo số liệu.

::: model mod:sprinter (Mô hình vận động viên chạy nước rút)
Một vận động viên khối lượng $m$ chạy trên một đường thẳng, xuất phát từ trạng thái nghỉ tại $t = 0$. Lực nằm ngang trung bình tác dụng lên người chạy trong mỗi bước chạy là
$$ F = F_0 - \frac{mv}{\tau}, $$
nên $v(t)$ và $x(t)$ là các hàm của @eq:linear-drag-v với tốc độ cực đại $v_\text{max} = F_0\tau/m$. Các giả thiết là:

- lực lấy trung bình trên một bước chạy là một hàm trơn chỉ của tốc độ, và sự thay đổi tốc độ bên trong mỗi bước không đáng kể;
- lực giảm theo đường thẳng từ $F_0$ khi đứng yên đến không tại $v_\text{max}$;
- $t = 0$ là lúc bắt đầu chuyển động, tức thời điểm tiếng súng cộng thời gian phản xạ;
- người chạy không chậm lại ở gần cuối cuộc đua.
:::

Các lực nằm ngang duy nhất tác dụng lên người chạy là lực đẩy của mặt đất lên bàn chân và lực cản của không khí. Vì vậy mô hình không nói rằng có một lực $F_0$ đẩy và một lực cản $mv/\tau$ giữ lại. Nó nói rằng người chạy càng nhanh thì đôi chân càng nhận được ít lực đẩy về phía trước từ mặt đất. Cơ bắp co càng nhanh thì sinh lực càng nhỏ, và thời gian tiếp đất của mỗi bàn chân ngắn đi.

@fig:sprinter-model khớp mô hình với thời gian tại từng mốc \qty{10}{m} của Usain Bolt trong lượt chạy chung kết \qty{100}{m} của Giải vô địch thế giới tại Berlin năm 2009 [@graubner2011]. Nguồn này cho các thời gian chính xác đến \qty{0.01}{s}, với độ bất định \qty{0.02}{s} cho mỗi giá trị. Ta trừ thời gian phản xạ \qty{0.146}{s} khỏi mỗi thời gian. Hai tham số là $v_\text{max}$ và $\tau$. Phép khớp bình phương tối thiểu cho $v_\text{max} = \qty{12.21}{m/s} \pm \qty{0.05}{m/s}$ và $\tau = \qty{1.24}{s} \pm \qty{0.02}{s}$. Tổng bình phương các phần dư, mỗi phần dư chia cho \qty{0.02}{s}, bằng 3,4 với 8 bậc tự do. Mọi phần dư đều nhỏ hơn \qty{0.025}{s}, nên mô hình khớp với cuộc đua trong phạm vi sai số của các thời gian. Theo mô hình, \qty{100}{m} mất \qty{9.57}{s}, còn trong cuộc đua thật là \qty{9.58}{s}. Hai độ bất định ở trên không độc lập: $v_\text{max}$ lớn hơn thì $\tau$ cũng lớn hơn (hệ số tương quan 0,94).

::: figure fig:sprinter-model {fig=m1-03-sprinter-model width=1 alt="Ở trên: thời gian tại mỗi mốc 10 mét trong trận chung kết năm 2009 của Bolt, sau khi trừ thời gian phản xạ, với thanh sai số 0,02 giây, và đường cong khớp của mô hình chạy nước rút đi qua chúng. Ở dưới: các phần dư, tất cả đều cách không chưa đến 0,025 giây, với các thanh sai số."}
Mô hình vận động viên chạy nước rút khớp với thời gian tại từng mốc \qty{10}{m} của Bolt, Berlin 2009 [@graubner2011], sau khi trừ thời gian phản xạ \qty{0.146}{s}. (a) Vị trí theo thời gian. Thanh sai số \qty{0.02}{s} của mỗi thời gian ngắn hơn bề rộng của các chấm. Đường cong là @eq:linear-drag-v với các tham số khớp được. (b) Các phần dư, tức thời gian đo được trừ thời gian của mô hình tại mỗi mốc.
:::

::: example ex:sprinter (Tốc độ cực đại và lực của một vận động viên chạy nước rút)
Từ phép khớp, tìm tốc độ cực đại của Bolt theo mô hình và gia tốc của anh lúc xuất phát. Sau đó tìm lực hướng về phía trước tác dụng lên một người chạy \qty{90}{kg} lúc xuất phát, sau \qty{1}{s} và tại \qty{3}{s}.

Phép khớp cho $\tau = \qty{1.24}{s}$, và tốc độ cực đại của mô hình là $v_\text{max} = \qty{12.21}{m/s}$, tức \qty{44.0}{km/h}. Tại $t = 0$ tốc độ bằng không, nên lực là $F_0$ và gia tốc là $F_0/m = v_\text{max}/\tau$. Với các giá trị của phép khớp trước khi làm tròn, gia tốc này bằng $\qty{9.9}{m/s^2} \pm \qty{0.1}{m/s^2}$. Giá trị này xấp xỉ $g$. Với người chạy có khối lượng $m = \qty{90}{kg}$, $F_0 = \qty{90}{kg} \times \qty{9.9}{m/s^2} = \qty{890}{N}$, xấp xỉ trọng lượng của người chạy. Hợp lực là $m\,\mathrm{d}v/\mathrm{d}t = F_0 e^{-t/\tau}$, như @fig:sprinter-force cho thấy. Sau \qty{1}{s} nó bằng $\qty{890}{N} \times e^{-1/1{,}24} = \qty{400}{N}$, và tại \qty{3}{s} nó bằng \qty{79}{N}. Mô hình đạt 95 phần trăm tốc độ cực đại tại $t = \tau\ln 20 = \qty{3.7}{s}$, sau khoảng \qty{31}{m}.

Bản ghi laser của cùng cuộc đua cho tốc độ cực đại \qty{12.34}{m/s} tại mốc \qty{68}{m} [@graubner2011]. Mô hình thấp hơn 1 phần trăm. Đường cong của mô hình không thể có đỉnh, vì mô hình không tính đến việc người chạy chậm lại ở cuối cuộc đua.
:::

::: figure fig:sprinter-force {fig=m1-03-sprinter-force width=1 alt="Bên trái: giản đồ lực của một vận động viên chạy nước rút với trọng lượng hướng xuống, lực đẩy của mặt đất hướng lên và về phía trước, và một lực cản nhỏ của không khí hướng về phía sau. Bên phải: hợp lực hướng về phía trước trên mỗi kilôgam theo thời gian, giảm từ 9,9 niutơn trên kilôgam lúc xuất phát, tiến tới không sau 5 giây."}
Lực tác dụng lên vận động viên chạy nước rút. (a) Giản đồ lực, lấy trung bình trên một bước chạy: trọng lượng $\mathbf{F}_g$, lực đẩy $\mathbf{F}_\text{ground}$ của mặt đất và lực cản $\mathbf{F}_D$ của không khí. (b) Hợp lực nằm ngang trên mỗi kilôgam của mô hình, $(F_0/m)e^{-t/\tau}$. Nó giảm còn một nửa giá trị ban đầu sau $\tau\ln 2$ = \qty{0.86}{s}.
:::

Không khí có đẩy người chạy về phía sau, nên một phần của số hạng $mv/\tau$ là lực cản thật. Một phép ước lượng cho thấy phần này nhỏ đến đâu.

::: estimate est:sprinter-air-drag (Lực cản của không khí lên vận động viên chạy nước rút)
Lực cản của không khí là $\tfrac{1}{2}C_\mathrm{D}\rho Av^2$ (Chương 4). Lấy khối lượng riêng của không khí $\rho = \qty{1.2}{kg/m^3}$ và, với một người chạy đứng thẳng, một diện tích cản $C_\mathrm{D}A$ khoảng \qty{0.4}{m^2}, một giá trị mà ta giả định. Tại \qty{12.2}{m/s} lực cản là $\tfrac{1}{2} \times \qty{0.4}{m^2} \times \qty{1.2}{kg/m^3} \times (\qty{12.2}{m/s})^2 \approx \qty{36}{N}$. Với người chạy \qty{90}{kg}, số hạng $mv/\tau$ của mô hình tại cùng tốc độ bằng $F_0 = \qty{890}{N}$. Không khí chiếm khoảng 4 phần trăm của nó. Hợp lực giảm chủ yếu là do đôi chân, không phải do không khí.
:::

## Phương pháp Euler

Nhiều lực phụ thuộc đồng thời vào $t$, $x$ và $v$, và khi đó thường không có công thức nào giải được phương trình. Máy tính bèn đi từng bước nhỏ theo thời gian. Kí hiệu $x_n$ và $v_n$ là vị trí và vận tốc tại $t_n = n\,\Delta t$, với bước $\Delta t$. Trong một bước ngắn, coi gia tốc và vận tốc là không đổi và bằng giá trị của chúng ở đầu bước:
$$ v_{n+1} = v_n + a_n\,\Delta t, \qquad x_{n+1} = x_n + v_n\,\Delta t, \qquad a_n = \frac{F(t_n, x_n, v_n)}{m}. $$ {#eq:euler}
Đây là [phương pháp Euler]{.idx} (math3:N1, Chương 17). Mỗi bước chỉ dùng những gì ta biết ở đầu bước.

::: example ex:euler-step (Một bước Euler bằng tay)
Lấy một mô hình chạy nước rút đã làm tròn với $F/m = (\qty{10}{m/s^2}) - v/(\qty{1.0}{s})$, từ trạng thái nghỉ, và bước $\Delta t = \qty{0.1}{s}$. Thực hiện ba bước Euler và so sánh với @eq:linear-drag-v.

Tại $t_0 = 0$: $v_0 = 0$, nên $a_0 = \qty{10}{m/s^2}$. Bước thứ nhất cho $v_1 = 0 + \qty{10}{m/s^2} \times \qty{0.1}{s} = \qty{1.0}{m/s}$ và $x_1 = 0 + 0 \times \qty{0.1}{s} = 0$. Sau đó $a_1 = \qty{10}{m/s^2} - \qty{1.0}{m/s^2} = \qty{9.0}{m/s^2}$, nên $v_2 = \qty{1.0}{m/s} + \qty{0.90}{m/s} = \qty{1.9}{m/s}$ và $x_2 = 0 + \qty{1.0}{m/s} \times \qty{0.1}{s} = \qty{0.10}{m}$. Bước thứ ba cho $a_2 = \qty{8.1}{m/s^2}$, $v_3 = \qty{2.71}{m/s}$ và $x_3 = \qty{0.29}{m}$. Các giá trị chính xác tại $t = \qty{0.3}{s}$ là $v = \qty{10}{m/s} \times (1 - e^{-0{,}3}) = \qty{2.59}{m/s}$ và $x = \qty{0.41}{m}$. Tốc độ theo Euler cao hơn 5 phần trăm, vì nó dùng gia tốc lớn nhất của mỗi bước cho cả bước. Vị trí theo Euler thấp hơn 29 phần trăm, vì nó dùng tốc độ nhỏ nhất của mỗi bước cho cả bước.
:::

Chương trình `examples/M1/newton1d` thực hiện các bước này. Bước Euler của nó là đoạn mã dưới đây.

```go file=examples/M1/newton1d/newton1d.go region=euler
a := f(s.T, s.X, s.V) / m // acceleration at the start of the step
return State{
    T: s.T + h,
    X: s.X + s.V*h,
    V: s.V + a*h,
}
```

[Phương pháp điểm giữa]{.idx key="phương pháp điểm giữa"} đi mỗi bước với gia tốc và vận tốc ở giữa bước. Trước hết nó đi nửa bước bằng phương pháp Euler, rồi dùng các giá trị ở đó cho cả bước:

```go file=examples/M1/newton1d/newton1d.go region=midpoint
a := f(s.T, s.X, s.V) / m
tm := s.T + h/2 // the middle of the step
xm := s.X + s.V*h/2
vm := s.V + a*h/2
am := f(tm, xm, vm) / m // acceleration at the middle
return State{
    T: s.T + h,
    X: s.X + vm*h,
    V: s.V + am*h,
}
```

Các phép thử của chương trình so sánh cả hai phương pháp với nghiệm chính xác cho một lực không đổi và cho lực cản tuyến tính. Với lực không đổi, phương pháp điểm giữa cho kết quả chính xác, còn vị trí theo Euler nhỏ hơn một lượng $F_0 t\,\Delta t/(2m)$.

@fig:euler-steps so sánh các bước Euler với nghiệm chính xác, và @fig:euler-error cho thấy sai số phụ thuộc vào bước như thế nào. Khi giảm bước một nửa, sai số của phương pháp Euler tại một thời điểm cố định giảm 2 lần, còn sai số của phương pháp điểm giữa giảm 4 lần. Phương pháp Euler là phương pháp bậc một và phương pháp điểm giữa là phương pháp bậc hai (math3:N1, Chương 13). Với $\Delta t = \qty{0.1}{s}$, sai số của tốc độ tại $t = \qty{2}{s}$ là \qty{0.14}{m/s} với Euler và \qty{0.0049}{m/s} với phương pháp điểm giữa. Phương pháp điểm giữa cần tính lực hai lần cho mỗi bước thay vì một lần, nhưng với cùng sai số nó cần ít bước hơn nhiều.

::: figure fig:euler-steps {fig=m1-03-euler-steps width=0.9 alt="Tốc độ theo thời gian từ 0 đến 3 giây cho mô hình chạy nước rút đã làm tròn. Đường cong chính xác tăng tiến tới 10 mét trên giây. Các điểm Euler với bước 0,5 giây nằm phía trên đường cong, và các điểm với bước 0,1 giây nằm gần nó. Các điểm của phương pháp điểm giữa với bước 0,5 giây nằm gần như trên đường cong."}
Phương pháp Euler cho mô hình chạy nước rút đã làm tròn, $F/m = \qty{10}{m/s^2} - v/(\qty{1.0}{s})$, từ trạng thái nghỉ. Đường liền là tốc độ chính xác. Các bước Euler với $\Delta t$ = \qty{0.5}{s} vượt lên trên đường cong, và các bước \qty{0.1}{s} nằm gần nó. Các bước điểm giữa \qty{0.5}{s} nằm gần đường cong xấp xỉ như các bước Euler \qty{0.1}{s}, với số lần tính lực ít hơn một nửa.
:::

::: figure fig:euler-error {fig=m1-03-euler-error width=0.8 alt="Đồ thị log-log của sai số của tốc độ tại 2 giây theo bước, từ 0,0125 đến 0,4 giây. Các điểm Euler nằm trên một đường có hệ số góc 1, và các điểm của phương pháp điểm giữa nằm trên một đường dốc hơn có hệ số góc 2, bên dưới đường Euler."}
Sai số của tốc độ tại $t$ = \qty{2}{s} theo bước $\Delta t$, với mô hình của @fig:euler-steps, tính bằng `newton1d`. Sai số Euler giảm theo $\Delta t$ (hệ số góc 1) và sai số điểm giữa giảm theo $(\Delta t)^2$ (hệ số góc 2).
:::

::: check chk:equations-of-motion
1. Một lực không đổi \qty{6.0}{N} tác dụng lên một vật \qty{2.0}{kg} đứng yên, bắt đầu từ $t = 0$. Tìm vận tốc và vị trí của vật tại $t = \qty{3.0}{s}$.
2. Trong mô hình vận động viên chạy nước rút, tốc độ tại $t = \tau$ bằng bao nhiêu phần của $v_\text{max}$?
3. Một bước Euler với $\Delta t = \qty{0.2}{s}$ bắt đầu với $x = \qty{1.0}{m}$, $v = \qty{2.0}{m/s}$ và $a = \qty{-3.0}{m/s^2}$. Sau bước đó $x$ và $v$ bằng bao nhiêu?
:::
