---
title: Năng lượng và hệ số phẩm chất
source: content/M2-oscillations-and-waves/02-damping/04-dmp-energy-q.md
source_hash: "9e6f3644"
translator: agent
reviewed_by: ""
---

Lấy một con lắc và một dây đàn guitar có cùng hệ số tắt dần $\gamma$. Cả hai mất năng lượng trong cùng một thời gian, nhưng trong thời gian đó con lắc chỉ đưa vài lần, còn dây đàn rung hàng trăm lần. Hệ số tắt dần không cho thấy sự khác nhau này, vì nó tính theo giây. Một con số có ích hơn tính theo số lần dao động: dao động tử thực hiện bao nhiêu lần dao động trước khi hết năng lượng? Con số này là câu trả lời cho câu hỏi của chương.

## Năng lượng giảm theo hàm mũ

Năng lượng của khối là $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$, như trong Chương 1. Khi không có tắt dần, nó không đổi. Khi có tắt dần, nó giảm, và lực cản quyết định nó giảm nhanh đến đâu.

::: derivation der:dmp-energy-loss (Sự mất năng lượng của một dao động tử tắt dần)
Lấy đạo hàm của $E$ theo thời gian:
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = m\dot{x}\ddot{x} + kx\dot{x} = \dot{x}\,(m\ddot{x} + kx) . $$
Theo @eq:dmp-equation, $m\ddot{x} + kx = -b\dot{x}$, nên
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = -b\dot{x}^2 \le 0 . $$ {#eq:dmp-energy-rate}
Năng lượng không bao giờ tăng. Nó giảm đúng với tốc độ mà lực cản lấy nó đi, vì công suất của lực cản là $Fv = -bv^2$. Khi tắt dần yếu, lấy trung bình qua một chu kì. Động năng trung bình bằng một nửa $E$, như trong Chương 1, nên trung bình của $\tfrac12 m\dot{x}^2$ là $E/2$ và trung bình của $b\dot{x}^2$ là $(b/m)E = \gamma E$. Khi đó $\mathrm{d}E/\mathrm{d}t \approx -\gamma E$, và
$$ E \approx E_0\,e^{-\gamma t} . $$ {#eq:dmp-energy-decay}
:::

::: lean der:dmp-energy-loss
Lean kiểm tra phần chính xác của phép suy ra này cho mọi chuyển động trên một đường thẳng tuân theo định luật 2 với lực $-kx - b\dot{x}$. Nó chỉ ra rằng $E$ có đạo hàm $-b\dot{x}^2$ tại mọi thời điểm, và với $b \ge 0$ năng lượng không bao giờ tăng: $E(t_2) \le E(t_1)$ khi $t_1 \le t_2$. Trung bình trong một chu kì và @eq:dmp-energy-decay là các phép gần đúng cho tắt dần yếu, và Lean không kiểm tra chúng.
:::

Năng lượng giảm với tốc độ $\gamma$, gấp đôi tốc độ $\gamma/2$ của biên độ, vì $E$ tỉ lệ với bình phương biên độ. Thời gian
$$ \tau = \frac{1}{\gamma} $$ {#eq:dmp-tau}
là [thời gian tắt dần]{.idx key="thời gian tắt dần!của năng lượng"} của năng lượng: trong thời gian $\tau$, năng lượng giảm đi $e$ lần. @fig:dmp-energy-log cho thấy năng lượng chính xác trên thang logarit. Nó giảm theo từng bậc, nhanh ở chỗ khối chuyển động nhanh và không giảm chút nào tại các điểm quay lui, nơi $\dot{x} = 0$. Lấy trung bình qua các bậc, nó đi theo đường thẳng của @eq:dmp-energy-decay.

::: figure fig:dmp-energy-log {fig=m2-02-energy-log width=1}
Năng lượng của một dao động tử tắt dần với $\gamma = \omega_0/10$, được thả không vận tốc đầu, trên thang logarit theo $t/T_0$, với $T_0 = 2\pi/\omega_0$. Đường liền là năng lượng chính xác $E = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$. Đường nét đứt là $E_0e^{-\gamma t}$. Tại $t = \tau = 1/\gamma = 1{,}59\,T_0$, năng lượng đã giảm còn $E_0/e$.
:::

## Hệ số phẩm chất

::: definition def:dmp-quality-factor (Hệ số phẩm chất)
**Hệ số phẩm chất** của một dao động tử tắt dần là
$$ Q = \frac{\omega_0}{\gamma} = \omega_0\tau . $$ {#eq:dmp-q}
Nó không có đơn vị.
:::

$Q$ là thời gian tắt dần của năng lượng đo bằng radian của dao động. Có ba cách đọc $Q$ đều có ích.

Thứ nhất, đếm chu kì. $Q$ chu kì kéo dài $t = Q \times 2\pi/\omega_0 = 2\pi/\gamma$, và sau thời gian đó biên độ $e^{-\gamma t/2}$ đã giảm còn $e^{-\pi} = 0{,}043$. Vậy $Q$ là số chu kì mà trong đó biên độ giảm còn khoảng 4 % giá trị ban đầu, @fig:dmp-q-family. Với $Q = 2$, việc đó chỉ cần hai chu kì, còn với $Q = 100$, biên độ vẫn còn 69 % giá trị ban đầu sau 12 chu kì.

::: figure fig:dmp-q-family {fig=m2-02-q-family width=1}
Chuyển động khi thả không vận tốc đầu từ $x_0$, trong 12 chu kì, với $Q = 2$, 5, 20 và 100, đường bao vẽ nét đứt. Trong khoảng $Q$ chu kì, biên độ giảm còn $e^{-\pi} = 4{,}3\,\%$ giá trị ban đầu.
:::

Thứ hai, đo năng lượng mất đi trong một chu kì. Tại các điểm quay lui, $\dot{x} = 0$, và năng lượng ở đó là $\tfrac12 kx^2$. Từ một cực đại tới cực đại tiếp theo, sau một chu kì $T_\mathrm{d}$, năng lượng được nhân đúng với $e^{-\gamma T_\mathrm{d}}$, nên phần mất đi trong một chu kì là
$$ \frac{\Delta E}{E} = 1 - e^{-\gamma T_\mathrm{d}} \approx \gamma T_\mathrm{d} \approx \frac{2\pi\gamma}{\omega_0} = \frac{2\pi}{Q} . $$
Vậy khi tắt dần yếu
$$ Q \approx 2\pi\,\frac{E}{\Delta E} , $$ {#eq:dmp-q-energy}
tức là $2\pi$ nhân với tỉ số giữa năng lượng tích trữ và năng lượng mất đi trong một chu kì, @fig:dmp-q-slice. Dạng này không cần hệ số cản. Nó cho $Q$ của mọi dao động tử mất ít năng lượng trong mỗi chu kì, dù năng lượng mất theo cách nào. Đó có thể là [nội ma sát]{.idx} của một dây đàn, âm thanh mà một cái chuông phát vào không khí, hay điện trở của một mạch điện. Phép gần đúng giữ số hạng đầu của $e^{-u} \approx 1 - u$. Số hạng tiếp theo làm $2\pi E/\Delta E$ lớn hơn $Q$ khoảng $\pi$, nên quy tắc này có sai số tương đối khoảng $\pi/Q$.

::: figure fig:dmp-q-slice {fig=m2-02-q-slice width=1 interactive=dmp-energy-loss}
Năng lượng ở đầu mỗi chu kì trong tám chu kì của một dao động tử có $Q = 50$. Phần đỉnh sẫm màu của mỗi cột là năng lượng mất đi trong chu kì đó. Tỉ lệ này như nhau ở mọi chu kì, $\Delta E/E = 0{,}118$, gần với $2\pi/Q = 0{,}126$.
:::

Thứ ba, lấy logarit của các cực đại, như trong phần tiếp theo.

## Giảm lượng lôga

Một bản ghi tắt dần cho các cực đại $x_1, x_2, x_3, \dots$, cách nhau một chu kì. Mỗi cực đại bằng $e^{-\gamma T_\mathrm{d}/2}$ lần cực đại trước nó.

::: definition def:dmp-log-decrement (Giảm lượng lôga)
**Giảm lượng lôga** của một dao động tắt dần là logarit của tỉ số giữa hai cực đại liên tiếp,
$$ \Lambda = \ln\frac{x_n}{x_{n+1}} = \frac{\gamma T_\mathrm{d}}{2} \approx \frac{\pi}{Q} . $$ {#eq:dmp-log-decrement}
:::

Phép gần đúng dùng $T_\mathrm{d} \approx T_0 = 2\pi/\omega_0$. Trên đồ thị $\ln x_n$ theo $n$, các cực đại nằm trên một đường thẳng hệ số góc $-\Lambda$, @fig:dmp-log-decrement. Một phép khớp với mọi cực đại dùng cả bản ghi, và nó chính xác hơn tỉ số của hai cực đại.

::: figure fig:dmp-log-decrement {fig=m2-02-log-decrement width=1}
(a) Một sự tắt dần với $Q = 8$, có một chấm trên mỗi cực đại $x_n$. (b) $\ln x_n$ theo $n$ nằm trên một đường thẳng hệ số góc $-\Lambda$, với $\Lambda = 0{,}3935$, gần với $\pi/Q = 0{,}3927$.
:::

::: example ex:dmp-swing (Hệ số phẩm chất của một chiếc xích đu)
Một chiếc xích đu giảm một nửa biên độ sau 10 lần đưa. Tìm $\Lambda$, $Q$ và phần năng lượng mà nó mất trong mỗi lần đưa, nếu lần nào nó cũng mất cùng một tỉ lệ biên độ.

Sau 10 lần đưa, biên độ được nhân với $e^{-10\Lambda} = 1/2$, nên
$$ \Lambda = \frac{\ln 2}{10} = 0.0693 , \qquad Q \approx \frac{\pi}{\Lambda} = 45.3 . $$
Mỗi lần đưa giữ lại $e^{-\Lambda} = 0{,}933$ biên độ của lần trước, và $0{,}933^2 = 0{,}871$ năng lượng. Vậy nó mất 12,9 % năng lượng trong mỗi lần đưa, trong khi @eq:dmp-q-energy cho $2\pi/Q = 13{,}9\,\%$. Phần chênh lệch là $\pi/Q$ của phép gần đúng. Một chiếc xích đu dài $L = \qty{2.5}{m}$ có chu kì $T = 2\pi\sqrt{L/\const{g}} = \qty{3.17}{s}$, nên thời gian tắt dần năng lượng của nó là $\tau = Q/\omega_0 = QT/2\pi = \qty{22.9}{s}$.
:::

::: example ex:dmp-guitar (Một nốt đàn guitar kéo dài bao lâu)
Dây G buông của đàn guitar phát âm ở $\qty{196}{Hz}$. Lấy $Q = 1000$. Năng lượng của nó cần bao lâu để giảm $10^6$ lần?

Hệ số tắt dần là $\gamma = \omega_0/Q = 2\pi \times \qty{196}{Hz}/1000 = \qty{1.23}{1/s}$, nên $\tau = \qty{0.812}{s}$, và biên độ giảm đi $e$ lần trong $2\tau = \qty{1.62}{s}$. Năng lượng giảm $10^6$ lần khi $e^{-\gamma t} = 10^{-6}$:
$$ t = \frac{\ln 10^6}{\gamma} = \frac{13.8}{\qty{1.23}{1/s}} = \qty{11.2}{s} , $$
khoảng 2200 chu kì. Năng lượng giảm $10^6$ lần là giảm 60 đềxiben, @fig:dmp-guitar-decay. [Đềxiben]{.idx key="đềxiben"}, mười lần logarit cơ số 10 của một tỉ số công suất, được trình bày ở Tập M6. Trên thang đềxiben, một sự tắt dần theo hàm mũ là một đường thẳng, ở đây giảm 5,35 đềxiben mỗi giây.
:::

::: figure fig:dmp-guitar-decay {fig=m2-02-guitar-decay width=1}
Một nốt ở $\qty{196}{Hz}$ với $Q = 1000$. (a) Dải nằm giữa các đường bao của dây đàn trong 4 s; 196 chu kì trong mỗi giây quá sát nhau để vẽ. (b) Năng lượng tính bằng đềxiben, $10\log_{10}(E/E_0)$, một đường thẳng đạt $-60$ dB tại $\qty{11.2}{s}$.
:::

::: example ex:dmp-quartz (Một âm thoa thạch anh)
Tinh thể của một [đồng hồ thạch anh]{.idx key="âm thoa thạch anh"} là một âm thoa nhỏ dao động ở $\qty{32768}{Hz}$, tức là $2^{15}$ chu kì mỗi giây. Trong vỏ kín, không có không khí, [Friedt]{.idx key="Friedt, J.-M."} và [Carry]{.idx key="Carry, É."} đo được $Q \approx 10^4$; khi mở vỏ, khoảng $10^3$ [@friedt2007]. Tìm thời gian tắt dần của năng lượng trong chân không, và độ dịch tần số do sự tắt dần trong không khí.

Trong chân không, $\gamma = \omega_0/Q = 2\pi \times \qty{32768}{Hz}/10^4 = \qty{20.6}{1/s}$, nên $\tau = \qty{48.6}{ms}$. Biên độ giảm còn $e^{-\pi}$ sau $Q$ chu kì, tức là $10^4/\qty{32768}{Hz} = \qty{0.305}{s}$. Trong không khí, với $f_0 = \qty{32768}{Hz}$ và $Q = 10^3$, @eq:dmp-shift cho độ dịch $f_0/8Q^2 = \qty{0.0041}{Hz}$. Tần số đo được giảm $\qty{13}{Hz}$, còn $\qty{32755}{Hz}$, khi mở vỏ [@friedt2007]. Mức giảm này gấp ba nghìn lần mức mà sự tắt dần giải thích được. Friedt và Carry cho rằng cả hai thay đổi đều do tương tác nhớt của các nhánh âm thoa với không khí [@friedt2007]. Không khí chuyển động cùng các nhánh cộng thêm vào khối lượng của chúng, và một dao động tử nặng hơn có tần số thấp hơn.
:::

## Hệ số phẩm chất của các dao động tử thật

@fig:dmp-q-scale và bảng đặt một số dao động tử trên một thang $Q$.

| Dao động tử | $Q$ | Nguồn |
| --- | --- | --- |
| bộ đóng cửa, chỉnh ở tắt dần tới hạn | 0,5 | @sec:dmp-regimes |
| ô tô con trên các bộ giảm xóc, $b/b_\mathrm{c} \approx 0{,}3$ | 1,7 | [@slaski2011] |
| xích đu giảm một nửa biên độ sau 10 lần đưa | 45 | @ex:dmp-swing |
| âm thoa thạch anh ở $\qty{32768}{Hz}$, trong không khí | $10^3$ | [@friedt2007] |
| cùng âm thoa đó trong chân không | $10^4$ | [@friedt2007] |
| sợi silica treo gương của LIGO, các mode dây đàn vĩ cầm từ $\qty{500}{Hz}$ | tới $2 \times 10^9$ | [@cumming2020] |
| hốc cộng hưởng niobi siêu dẫn ở $\qty{1.3}{GHz}$ | ít nhất $5 \times 10^9$ | [@aune2000] |

::: figure fig:dmp-q-scale {fig=m2-02-q-scale width=1}
Hệ số phẩm chất của các dao động tử thật trên thang logarit, từ một bộ đóng cửa ở tắt dần tới hạn tới một hốc cộng hưởng siêu dẫn.
:::

Từ hàng đầu đến hàng cuối, $Q$ tăng lên mười bậc độ lớn. Một chiếc ô tô được chỉnh gần $Q = 1$ để nó chỉ nảy một lần. Các gương của các máy dò sóng hấp dẫn [Advanced LIGO]{.idx key="LIGO"} treo trên các sợi [silica nóng chảy]{.idx}, và mỗi sợi dao động như một dây đàn vĩ cầm. [Cumming]{.idx key="Cumming, A. V."} và các cộng sự đo được $Q$ tới $2 \times 10^9$ cho các mode này [@cumming2020]. Ở $\qty{500}{Hz}$, một giá trị $Q$ như vậy có nghĩa là thời gian tắt dần năng lượng $\tau = Q/\omega_0 = \qty{6.4e5}{s}$, hơn một tuần. Một $Q$ cao dồn chuyển động nhiệt của mỗi sợi vào một dải tần hẹp quanh các mode của nó, và làm cho các tần số khác ít nhiễu hơn. Chương 3 cho thấy vì sao. Các [hốc cộng hưởng siêu dẫn]{.idx key="hốc cộng hưởng siêu dẫn"} chế tạo cho [máy gia tốc TESLA]{.idx} giữ một trường vi ba ở $\qty{1.3}{GHz}$ với $Q$ ít nhất $5 \times 10^9$ [@aune2000]. Khi không được cấp năng lượng, một trường trong hốc như vậy sẽ ngân trong $\tau = \qty{0.61}{s}$, gần một tỉ chu kì.

$Q$ thuộc về cả dao động tử, không chỉ thuộc về vật liệu của nó. Âm thoa có một giá trị $Q$ trong vỏ và một giá trị khác trong không khí, và một dây đàn có một giá trị $Q$ trên cây đàn guitar và một giá trị khác trên một thanh thép.

::: estimate est:dmp-clock (Năng lượng giữ cho một chiếc đồng hồ chạy)
Một chiếc [đồng hồ quả lắc đứng]{.idx key="đồng hồ quả lắc"} chạy trong 8 ngày trong khi một quả tạ $\qty{4}{kg}$ hạ xuống, chẳng hạn, $\qty{1.2}{m}$. Con lắc của nó gõ nhịp từng giây, nên chu kì của nó là $T = \qty{2}{s}$ và chiều dài của nó là $L = \const{g}T^2/4\pi^2 = \qty{0.994}{m}$. Lấy một quả nặng $\qty{1}{kg}$ dao động $3^\circ$ về mỗi phía. Con lắc phải có $Q$ ít nhất bằng bao nhiêu?

Quả tạ cung cấp công suất $P = mgh/t = (\qty{4}{kg})\const{g}(\qty{1.2}{m})/(8 \times \qty{86400}{s}) = \qty{6.8e-5}{W}$, tức là $\qty{1.36e-4}{J}$ trong mỗi chu kì 2 s. Với $m = \qty{1}{kg}$ và $L = \qty{0.994}{m}$, con lắc chứa $E = m\const{g}L(1 - \cos 3^\circ) = \qty{0.0134}{J}$. Một phần công suất dùng cho ma sát của các bánh răng, nên bản thân con lắc mất nhiều nhất $\Delta E = \qty{1.36e-4}{J}$ mỗi chu kì, và theo @eq:dmp-q-energy
$$ Q \ge 2\pi\,\frac{\qty{0.0134}{J}}{\qty{1.36e-4}{J}} = 620 . $$
Một con lắc cọ xát ở trục quay hay kéo một quả nặng lớn trong không khí không thể giữ cho đồng hồ chạy với công suất nhỏ như vậy.
:::

::: check chk:dmp-energy-q
1. Một dao động tử có $\omega_0 = \qty{100}{rad/s}$ và $\gamma = \qty{0.50}{1/s}$. Tìm $Q$ và $\tau$.
2. Một dao động tử mất 1 % năng lượng trong mỗi chu kì. Tìm $Q$ của nó.
3. Hai cực đại liên tiếp của một bản ghi là $\qty{5.0}{mm}$ và $\qty{4.0}{mm}$. Tìm $\Lambda$ và $Q$.
:::
