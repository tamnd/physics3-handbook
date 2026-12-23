---
title: Mạch RL
source: content/E1-electricity-and-magnetism/11-inductance-ac/02-lac-lr.md
source_hash: "755aaa9b"
translator: agent
reviewed_by: ""
---

Hãy đẩy một chiếc xe hàng siêu thị chất đầy đồ đang đứng yên. Phải mất một lúc xe mới chạy nhanh, và khi bạn thôi đẩy, xe còn lăn thêm một đoạn. Dòng điện trong cuộn dây cũng vậy, và mạch đơn giản nhất cho thấy điều đó gồm một cuộn dây và một điện trở mắc nối tiếp với một pin, gọi là **mạch RL**. @fig:lac-lr-circuit vẽ mạch đó với một khóa hai vị trí. Ở vị trí 1, pin đẩy dòng điện qua $R$ và $L$. Ở vị trí 2, pin nằm ngoài vòng mạch, và cuộn dây đẩy dòng điện đi vòng qua $R$. Trong mục này, ta tìm dòng điện trong cả hai trường hợp, và thấy vì sao ngắt dòng điện của một cuộn dây lại sinh ra tia lửa điện.

::: figure fig:lac-lr-circuit {fig=e1-11-lr-circuit width=0.55}
Một mạch RL. Một pin $\mathcal{E}$, một điện trở $R$ và một cuộn dây $L$ mắc nối tiếp, với một khóa $S$. Ở vị trí 1, pin nằm trong vòng mạch. Ở vị trí 2, pin nằm ngoài vòng mạch, và $R$ cùng $L$ tạo thành một vòng mạch riêng.
:::

## Dòng điện tăng lên

::: derivation der:lac-lr-rise (Dòng điện sau khi đóng khóa)
Trước đó khóa đã ở vị trí 2 trong một thời gian dài, và không có dòng điện. Tại $t = 0$, khóa chuyển sang vị trí 1. Đi vòng quanh mạch theo chiều của $I$. Pin nâng điện thế lên $\mathcal{E}$, điện trở hạ nó xuống $IR$ (Chương 6), và cuộn dây hạ nó xuống $L\,\mathrm{d}I/\mathrm{d}t$ (@eq:lac-inductor-voltage). Theo [quy tắc vòng mạch của Kirchhoff]{.idx key="quy tắc Kirchhoff!vòng mạch"}, tổng bằng không:
$$ L\frac{\mathrm{d}I}{\mathrm{d}t} + RI = \mathcal{E} . $$ {#eq:lac-lr-ode}
Sau một thời gian dài, dòng điện thôi thay đổi, và $I_\mathrm{f} = \mathcal{E}/R$. Viết $\Delta I = I_\mathrm{f} - I$ cho phần của dòng điện cuối còn thiếu. Khi đó $\mathrm{d}I/\mathrm{d}t = -\mathrm{d}(\Delta I)/\mathrm{d}t$, và @eq:lac-lr-ode trở thành $L\,\mathrm{d}(\Delta I)/\mathrm{d}t = -R\,\Delta I$. Một hàm có tốc độ biến thiên bằng một bội âm cố định của chính nó là một hàm mũ (math3:N4, Chương 1), nên $\Delta I$ giảm theo $e^{-t/\tau}$, với
$$ \tau = \frac{L}{R} . $$ {#eq:lac-tau}
Dòng điện của một cuộn dây không thể nhảy vọt (@sec:lac-inductance), nên $I = 0$ tại $t = 0$, và $\Delta I = I_\mathrm{f}$ tại $t = 0$. Vậy
$$ I(t) = \frac{\mathcal{E}}{R}\left(1 - e^{-t/\tau}\right) . $$ {#eq:lac-lr-rise}
:::

::: lean der:lac-lr-rise
Lean kiểm tra phép suy ra này với $R \ne 0$ và $L \ne 0$. Nó chỉ ra rằng @eq:lac-lr-rise cho $I(0) = 0$ và là nghiệm của @eq:lac-lr-ode tại mọi thời điểm. Nó cũng chỉ ra rằng đây là nghiệm duy nhất: một dòng điện có đạo hàm tại mọi thời điểm, là nghiệm của @eq:lac-lr-ode và bằng không tại $t = 0$ thì là @eq:lac-lr-rise. Việc dòng điện của cuộn dây không thể nhảy là một giả thiết trong Lean: đó là điều kiện $I(0) = 0$.
:::

Kiểm tra đơn vị của $\tau$: $\mathrm{H}/\Omega = (\mathrm{V\,s/A})/(\mathrm{V/A}) = \mathrm{s}$. Kiểm tra hai đầu của đường cong. Tại $t = 0$, dòng điện bằng không, và toàn bộ điện áp của pin nằm trên cuộn dây: dòng điện bắt đầu tăng với tốc độ $\mathcal{E}/L$. Sau một thời gian dài, hàm mũ bằng không, $I = \mathcal{E}/R$, và cuộn dây như một đoạn dây dẫn thường. @fig:lac-lr-curves (a) vẽ đường cong này. Nó có hình dạng của điện tích của tụ điện trong mạch RC ở Chương 6, với $L/R$ thay cho $RC$.

::: figure fig:lac-lr-curves {fig=e1-11-lr-curves width=1}
Dòng điện của mạch RL ở @fig:lac-lr-circuit. (a) Sau khi khóa chuyển sang vị trí 1: dòng điện tăng dần tới $I_\mathrm{f} = \mathcal{E}/R$. Nó đạt 0,632 của $I_\mathrm{f}$ tại $t = \tau$ và 0,900 tại $t = \tau\ln 10$. Tiếp tuyến nét đứt tại $t = 0$ chạm $I_\mathrm{f}$ tại $t = \tau$. (b) Sau khi khóa chuyển sang vị trí 2: dòng điện giảm từ $I_0$, xuống 0,368 của $I_0$ tại $t = \tau$.
:::

[Hằng số thời gian]{.idx key="hằng số thời gian!của mạch RL"} quyết định nhịp độ. Sau $\tau$, $2\tau$, $3\tau$ và $5\tau$, dòng điện đạt $1 - e^{-1} = 0{,}632$, $1 - e^{-2} = 0{,}865$, $1 - e^{-3} = 0{,}950$ và $1 - e^{-5} = 0{,}993$ của giá trị cuối. Tiếp tuyến của đường cong tại $t = 0$ chạm $I_\mathrm{f}$ tại $t = \tau$: nếu dòng điện giữ tốc độ ban đầu, nó sẽ tới đó sau một hằng số thời gian.

## Dòng điện tắt dần

Bây giờ để dòng điện đạt $I_0$, và tại một thời điểm $t = 0$ mới, chuyển khóa sang vị trí 2. Vòng mạch có $R$ và $L$ và không có pin, nên @eq:lac-lr-ode đúng với $\mathcal{E} = 0$. Nghiệm của nó với $I = I_0$ tại $t = 0$ là
$$ I(t) = I_0\,e^{-t/\tau} , $$ {#eq:lac-lr-fall}
với cùng $\tau = L/R$, @fig:lac-lr-curves (b). Không có pin, cuộn dây vẫn duy trì dòng điện trong một khoảng thời gian cỡ $\tau$, như chiếc xe còn lăn thêm. Năng lượng cho việc đó lấy từ từ trường của cuộn dây, @sec:lac-energy.

::: example ex:lac-lr-90 (Thời gian để đạt 90 phần trăm)
Một cuộn dây $L = \qty{0.50}{H}$ mắc nối tiếp với một pin $\mathcal{E} = \qty{9.0}{V}$. Dây quấn của cuộn dây và một điện trở có tổng điện trở $R = \qty{20}{\Omega}$. Sau khi đóng khóa, dòng điện cần bao lâu để đạt 90 phần trăm giá trị cuối của nó?

Ước lượng trước: $\tau$ bằng $0{,}5/20$ giây, tức $\qty{25}{ms}$. Chín mươi phần trăm nằm giữa $2\tau$ (86 phần trăm) và $3\tau$ (95 phần trăm), nên thời gian cỡ $\qty{55}{ms}$.

Hằng số thời gian là
$$ \tau = \frac{L}{R} = \qty{25}{ms} , $$
và dòng điện cuối là
$$ I_\mathrm{f} = \frac{\mathcal{E}}{R} = \qty{0.45}{A} . $$
Dòng điện đạt $0{,}90\,I_\mathrm{f}$ khi hàm mũ trong @eq:lac-lr-rise đã giảm xuống 0,10, tức là khi $t/\tau = \ln 10$:
$$ t_{90} = \tau\ln 10 = \qty{57.6}{ms} . $$
Lúc đầu, dòng điện tăng với tốc độ $\mathcal{E}/L = \qty{18}{A/s}$. Đơn vị: $\mathrm{V/H} = \mathrm{V}/(\mathrm{V\,s/A}) = \mathrm{A/s}$.
:::

## Hai bóng đèn của Henry

Bây giờ ta có thể trả lời câu hỏi Dự đoán ở phần mở đầu của chương.

::: example ex:lac-two-lamps (Hai bóng đèn)
Trong @fig:lac-predict, pin có $\mathcal{E} = \qty{9.0}{V}$. Cuộn dây có $L = \qty{15}{H}$ và dây quấn của nó có điện trở $\qty{10}{\Omega}$. Điện trở có $\qty{10}{\Omega}$, và mỗi bóng đèn có $\qty{20}{\Omega}$. Ta coi $L$ là hằng số, dù lõi sắt làm nó thay đổi một chút theo dòng điện, và ta bỏ qua điện trở trong của pin. Khi đó mỗi nhánh có điện trở $R = \qty{30}{\Omega}$ và chịu toàn bộ điện áp của pin.

Nhánh B không có cuộn dây, nên dòng điện của nó nhảy ngay tới
$$ I_\mathrm{f} = \frac{\mathcal{E}}{R} = \qty{0.30}{A} . $$
Nhánh A có cùng dòng điện cuối, nhưng nó tăng theo @eq:lac-lr-rise, với
$$ \tau = \frac{L}{R} = \qty{0.50}{s} . $$
Nó đạt 90 phần trăm của $I_\mathrm{f}$ sau
$$ t_{90} = \tau\ln 10 = \qty{1.15}{s} , $$
@fig:lac-lamps. Vậy bóng đèn A sáng lên sau bóng đèn B, và cần khoảng một giây để sáng hết mức.
:::

::: figure fig:lac-lamps {fig=e1-11-lamps width=0.7}
Dòng điện trong hai nhánh của @fig:lac-predict sau khi đóng khóa. Nhánh B, không có cuộn dây, nhảy ngay tới $\qty{0.30}{A}$ (nét đứt). Nhánh A, có cuộn dây, tăng với $\tau = \qty{0.50}{s}$ (nét liền) và đạt 90 phần trăm của $\qty{0.30}{A}$ tại $t = \qty{1.15}{s}$.
:::

## Tia lửa điện khi ngắt mạch

Bây giờ mở khóa của một cuộn dây đang có dòng điện, khi dòng điện không có vòng mạch thứ hai để đi. Dòng điện của cuộn dây không thể dừng ngay, nhưng đường đi của nó đã bị cắt. Vì vậy nó chạy thêm trong một thời gian ngắn và nạp điện cho điện dung nhỏ của khóa đang mở và của dây nối. Điện áp qua khe hở tăng cho đến khi không khí bị đánh thủng và một [tia lửa điện]{.idx sub="khi ngắt dòng điện của cuộn dây"} mang dòng điện đi qua, @fig:lac-flyback (a).

::: estimate est:lac-spark (Điện áp của tia lửa điện)
Lấy cuộn dây của @ex:lac-lr-90, với $L = \qty{0.50}{H}$ và $I = \qty{0.45}{A}$. Giả sử khóa đang mở và dây nối của nó có điện dung khoảng $C = \qty{100}{pF}$. Trong @sec:lac-energy, ta chứng tỏ rằng cuộn dây tích trữ năng lượng $\tfrac12 LI^2$. Nếu toàn bộ năng lượng này đi vào điện dung, $\tfrac12 LI^2 = \tfrac12 CV^2$, và
$$ V = I\sqrt{\frac{L}{C}} \approx \qty{3e4}{V} . $$
Không khí bị đánh thủng trong một điện trường khoảng $E_\mathrm{b} = \qty{3e6}{V/m}$ (Chương 4). Vậy điện áp này có thể vượt qua một khe hở khoảng $V/E_\mathrm{b} \approx \qty{1}{cm}$, rộng hơn nhiều so với khe hở ban đầu của một khóa khi nó vừa mở. Tia lửa điện xuất hiện trước khi điện áp kịp đạt giá trị lớn nhất rất nhiều.
:::

::: figure fig:lac-flyback {fig=e1-11-flyback width=1}
(a) Khóa mở trong một mạch có cuộn dây. Dòng điện của cuộn dây không thể dừng ngay, và nó vượt qua khe hở của khóa dưới dạng một tia lửa điện. (b) Một điốt mắc song song với cuộn dây và điện trở của nó. Nó chặn dòng điện của pin, nhưng khi khóa mở, nó cho dòng điện của cuộn dây một đường đi vòng, nên dòng điện tắt dần mà không có tia lửa điện.
:::

Theo cách này, một pin vài vôn có thể tạo ra một tia lửa điện hàng nghìn vôn. [Bôbin đánh lửa]{.idx key="bôbin đánh lửa"} của động cơ xăng hoạt động như vậy. Trong điện tử học, tia lửa điện là một mối nguy: khóa thường là một tranzito, và vài trăm vôn sẽ phá hỏng nó. Cách khắc phục là dùng một [điốt]{.idx sub="mắc song song với cuộn dây"} mắc song song với cuộn dây, @fig:lac-flyback (b) [@horowitz2015]. Khi khóa đóng, điốt chặn dòng điện. Khi khóa mở, dòng điện của cuộn dây đi vòng qua điốt và tắt dần như trong @eq:lac-lr-fall, và điện áp vẫn nhỏ.

::: check chk:lac-lr
1. Một cuộn dây $\qty{2.0}{mH}$ có điện trở $\qty{100}{\Omega}$ được nối với một pin. Tìm hằng số thời gian.
2. Sau bao nhiêu hằng số thời gian thì dòng điện đạt 95 phần trăm giá trị cuối của nó?
3. Khi một khóa ngắt dòng điện của một cuộn dây lớn, có tia lửa điện. Khi cũng khóa đó ngắt dòng điện bằng như thế qua một bóng đèn thì không có. Vì sao?
:::
