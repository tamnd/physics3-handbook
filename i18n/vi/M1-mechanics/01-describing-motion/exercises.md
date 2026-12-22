---
title: Bài tập
source: content/M1-mechanics/01-describing-motion/exercises.md
source_hash: "1520c6f8"
translator: agent:m1ch01
reviewed_by: ""
---

::: exercise exr:cyclist-graph (Đạp xe đến trường) {level=1 kind=context}
@fig:exr-cyclist-graph là đồ thị $x$-$t$ của một bạn đạp xe trên con đường thẳng đến trường. Tìm vận tốc của bạn ấy trong từng phần của chuyến đi, độ dịch chuyển, quãng đường đi được và vận tốc trung bình của cả chuyến đi.
:::

::: figure fig:exr-cyclist-graph {fig=m1-01-exr-cyclist-graph width=0.75}
Vị trí của một bạn đạp xe theo thời gian. Bạn ấy đi \qty{1200}{m} trong 4 phút, dừng chờ đèn đỏ 2 phút, quay lại \qty{300}{m} trong 1 phút để lấy quyển sách, rồi đứng yên.
:::

::: exercise exr:stopping-distance-wet (Dừng xe trên đường ướt) {level=1 kind=context}
Một ô tô chạy với tốc độ \qty{50}{km/h} trên đường ướt. Người lái phản ứng sau \qty{1.2}{s} rồi phanh với gia tốc $-\qty{4.0}{m/s^2}$. Tìm quãng đường dừng xe. So sánh với đường khô, trên đó cùng chiếc xe phanh với gia tốc $-\qty{7.0}{m/s^2}$.
:::

::: exercise exr:integrate-6t (Từ gia tốc đến vị trí) {level=1 kind=derivation}
Một chất điểm có gia tốc $a = 6t$, với $a$ tính bằng $\mathrm{m/s^2}$ và $t$ tính bằng giây. Tại $t = 0$ chất điểm ở $x = 0$ với $v = -\qty{3}{m/s}$. Tìm $v(t)$ và $x(t)$. Chất điểm đổi chiều chuyển động khi nào và ở đâu?
:::

::: exercise exr:dimensions (Công thức nào có thể đúng?) {level=1 kind=derivation}
Ở đây $x$ là một độ dài, $v$ là một vận tốc, $a$ là một gia tốc và $t$ là một khoảng thời gian. Dùng thứ nguyên để chỉ ra công thức nào không thể đúng: (a) $x = v t^2$; (b) $v^2 = 2 a x$; (c) $t = \sqrt{2x/a}$; (d) $v = a x$; (e) $x = v^2 / a$. Thứ nguyên có thể chứng tỏ một công thức là đúng không?
:::

::: exercise exr:eyes-off-the-road (Mắt rời khỏi mặt đường) {level=1 kind=estimation}
Một người lái xe đang chạy \qty{100}{km/h} thì đọc một tin nhắn trên điện thoại. Hãy ước lượng quãng đường xe đi được trong lúc mắt người lái rời khỏi mặt đường. Nêu rõ các số liệu đầu vào mà bạn dùng.
:::

::: exercise exr:bolt-ends (Đầu và cuối một cuộc chạy) {level=1 kind=data}
Dùng các thời điểm của Bolt trong trận chung kết năm 2009 (@fig:bolt-positions), tính từ tiếng súng. Đó là \qty{1.88}{s} tại \qty{10}{m}, \qty{2.88}{s} tại \qty{20}{m}, \qty{7.92}{s} tại \qty{80}{m} và \qty{9.58}{s} tại \qty{100}{m}. Thời gian phản ứng của anh là \qty{0.146}{s}. Tìm vận tốc trung bình của anh trên \qty{20}{m} đầu tiên của chuyển động và trên \qty{20}{m} cuối cùng. Vì sao hai giá trị khác nhau nhiều như vậy?
:::

::: exercise exr:balcony-throw (Ném từ ban công) {level=2 kind=context}
Bạn ném một quả bóng thẳng đứng lên trên với tốc độ \qty{10}{m/s} từ một ban công cao \qty{15}{m} so với mặt đất, như trên @fig:exr-balcony-throw. Khi rơi xuống, quả bóng không chạm vào ban công. Chọn $y = 0$ tại mặt đất và trục $y$ hướng lên. Khi nào quả bóng chạm đất, và với tốc độ bao nhiêu? Vẽ phác đồ thị $y$-$t$ và $v$-$t$ của nó.
:::

::: figure fig:exr-balcony-throw {fig=m1-01-exr-balcony-throw width=0.45}
Một quả bóng được ném thẳng đứng lên trên với tốc độ \qty{10}{m/s} từ một ban công cao \qty{15}{m} so với mặt đất. Trục $y$ hướng lên, gốc tại mặt đất.
:::

::: exercise exr:two-trains (Hai đoàn tàu) {level=2 kind=context}
Hai nhà ga cách nhau \qty{10.0}{km} trên một đường thẳng, như trên @fig:exr-two-trains. Tàu A rời ga P đi về phía Q với vận tốc không đổi \qty{25}{m/s}. Tàu B rời ga Q đi về phía P với vận tốc không đổi \qty{15}{m/s}, muộn hơn \qty{60}{s}. Hai tàu gặp nhau ở đâu và khi nào? Vẽ cả hai chuyển động trên cùng một đồ thị $x$-$t$.
:::

::: figure fig:exr-two-trains {fig=m1-01-exr-two-trains width=0.8}
Hai ga P và Q cách nhau \qty{10.0}{km}, trục $x$ hướng từ P đến Q. Tàu A rời P với vận tốc \qty{25}{m/s}; tàu B rời Q với vận tốc \qty{15}{m/s}, muộn hơn \qty{60}{s}.
:::

::: exercise exr:lift-record (Thang máy qua bản ghi của nó) {level=2 kind=context}
Một điện thoại trong thang máy ghi được gia tốc như trên @fig:exr-lift-record; độ lệch của cảm biến đã được trừ đi và trục hướng lên. Lúc đầu thang máy đứng yên. Tìm tốc độ lớn nhất của nó và độ cao mà nó đi lên. Vẽ đồ thị $v$-$t$ và $y$-$t$ của thang máy.
:::

::: figure fig:exr-lift-record {fig=m1-01-exr-lift-record width=0.8}
Gia tốc theo phương thẳng đứng của một thang máy: $+\qty{0.80}{m/s^2}$ trong \qty{2.5}{s}, bằng không trong \qty{10}{s}, và $-\qty{0.80}{m/s^2}$ trong \qty{2.5}{s}.
:::

::: exercise exr:ruler-drop (Đo thời gian phản ứng bằng thước kẻ) {level=2 kind=context}
Một người bạn cầm đầu trên của một cây thước, vạch số 0 nằm giữa ngón cái và ngón trỏ đang mở của bạn, như trên @fig:exr-ruler-drop. Bạn ấy thả thước mà không báo trước, và bạn khép ngón tay nhanh nhất có thể. (a) Bạn bắt được thước ở vạch \qty{18}{cm}. Thời gian phản ứng của bạn là bao nhiêu? (b) Bạn ghi các vạch \qty{0.10}{s}, \qty{0.15}{s} và \qty{0.20}{s} ở đâu trên thước? (c) Vì sao các vạch này không cách đều nhau?
:::

::: figure fig:exr-ruler-drop {fig=m1-01-exr-ruler-drop width=0.5}
Cây thước rơi dùng để đo thời gian phản ứng. Lúc đầu vạch số 0 nằm giữa ngón cái và ngón trỏ, và thước rơi được một đoạn $d$ trước khi các ngón tay khép lại.
:::

::: exercise exr:central-difference-exact (Khi nào sai phân trung tâm cho kết quả đúng) {level=2 kind=derivation}
Cho $x(t) = x_0 + v_0 t + \tfrac12 a t^2$. Chứng tỏ rằng sai phân trung tâm $[x(t + \Delta t) - x(t - \Delta t)]/(2\,\Delta t)$ bằng $v(t)$ với mọi $\Delta t$, và sai phân tiến $[x(t + \Delta t) - x(t)]/\Delta t$ lớn hơn $v(t)$ một lượng $\tfrac12 a\,\Delta t$. Sai phân tiến cho đúng vận tốc tại thời điểm nào?
:::

::: exercise exr:galileo-odd (Các số lẻ của Galilei) {level=2 kind=data}
Trên một trang ghi chép, tờ 107v, Galilei ghi lại các quãng đường của một quả cầu lăn từ trạng thái nghỉ xuống một mặt dốc, trong tám khoảng thời gian bằng nhau. Các quãng đường tính từ điểm xuất phát, theo đơn vị riêng của ông là punto, là 33, 130, 298, 526, 824, 1192, 1620 và 2104 [@drake1978]. (a) Tìm quãng đường đi được trong từng khoảng và chia cho quãng đường của khoảng đầu tiên. Bạn được những số nào? (b) Chia mỗi quãng đường tính từ điểm xuất phát cho $n^2$, với $n$ là số khoảng thời gian. (c) Các số liệu này ủng hộ quy luật chuyển động nào?
:::

::: exercise exr:trapezoid-program (Tích phân một bản ghi bằng Go) {level=2 kind=computation}
Viết một chương trình Go tạo các mẫu của $a(t) = 2\cos(2\pi t)$, tính bằng $\mathrm{m/s^2}$, ở tần số \qty{50}{Hz} trong \qty{10}{s}, rồi lấy tích phân hai lần theo quy tắc hình thang, bắt đầu từ trạng thái nghỉ tại $x = 0$. (a) So sánh $x$ tại \qty{10}{s} với giá trị đúng $x(t) = (2/4\pi^2)(1 - \cos 2\pi t)$. (b) Cộng thêm một độ lệch $\qty{0.01}{m/s^2}$ vào mỗi mẫu và chạy lại chương trình. Sai số của $x$ tại \qty{10}{s} lớn bao nhiêu? Kết quả có khớp với $\tfrac12\,\delta a\,t^2$ không?
:::

::: exercise exr:throw-in-the-hand (Cú ném, khi bóng còn trong tay) {level=2 kind=estimation}
Khi bạn ném mạnh một quả bóng, tay bạn đưa bóng đi khoảng \qty{1}{m} và bóng rời tay với tốc độ khoảng \qty{20}{m/s}. Hãy ước lượng gia tốc trung bình của quả bóng trong tay bạn, theo $\mathrm{m/s^2}$ và theo bội số của $g$. Nêu rõ mô hình mà bạn dùng.
:::

::: exercise exr:phone-on-the-floor (Một kết quả lệch xa) {level=2 kind=context}
Một bạn đọc làm @lab:free-fall-g ở Hà Nội, nơi $g = \qty{9.787}{m/s^2}$, nhưng đặt điện thoại trên sàn cạnh tấm ván. Bảng cho thời gian trung bình của năm lần thả ở mỗi độ cao. Các thời gian này là số liệu mô phỏng.

| $H$ (m) | 0,400 | 0,700 | 1,000 | 1,250 | 1,500 |
| --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0,291 | 0,380 | 0,454 | 0,508 | 0,553 |

(a) Khớp đường thẳng $t = \beta\sqrt{H} + \tau$ của @lab:free-fall-g với số liệu, và tìm $g$ cùng độ bất định chuẩn của nó. (b) Kết quả có khớp với giá trị tại chỗ không? (c) Tìm nguyên nhân của độ chênh lệch. Hiệu chỉnh từng thời gian theo nguyên nhân đó, rồi khớp lại.
:::

::: exercise exr:mean-speed-of-a-fall (Hai giá trị trung bình của một lần rơi) {level=3 kind=derivation}
Một hòn đá rơi từ trạng thái nghỉ qua độ cao $h$ và đạt tốc độ $v_\mathrm{f}$. (a) Chứng tỏ rằng trung bình của tốc độ theo thời gian rơi là $\tfrac12 v_\mathrm{f}$. (b) Tìm trung bình của tốc độ theo độ cao, $\frac1h \int_0^h v\,\mathrm{d}y$. (c) Vì sao hai giá trị trung bình khác nhau? Giá trị nào là vận tốc trung bình của @eq:average-velocity?
:::

::: exercise exr:best-step (Bước tốt nhất cho một đạo hàm) {level=3 kind=computation}
Một xe lăn chuyển động theo $x(t) = A \sin \omega t$, với $A = \qty{0.10}{m}$ và $\omega = 2\pi\ \mathrm{rad/s}$. Một video cho vị trí của xe ở 240 khung hình mỗi giây với sai số ngẫu nhiên \qty{1}{mm}. Bạn tìm vận tốc bằng sai phân trung tâm với bước $\pm m$ khung hình. (a) Viết một chương trình Go tìm sai số căn quân phương của vận tốc với $m = 1, 2, \dots, 40$, trong một chu kì. (b) Tìm $m$ tốt nhất. (c) Giải thích kết quả: một phần của sai số tăng theo bước và một phần giảm.
:::

::: exercise exr:window (Quả bóng đi qua cửa sổ) {level=3 kind=context}
Một quả bóng được ném thẳng đứng lên trên và đi qua một cửa sổ cao \qty{1.5}{m} trong \qty{0.20}{s} trên đường đi lên, như trên @fig:exr-window. Điểm cao nhất mà quả bóng đạt tới cao hơn mép trên của cửa sổ bao nhiêu?
:::

::: figure fig:exr-window {fig=m1-01-exr-window width=0.45}
Trên đường đi lên, một quả bóng đi qua cửa sổ cao \qty{1.5}{m} trong \qty{0.20}{s}. Điểm cao nhất của nó cao hơn mép trên của cửa sổ một đoạn $H$.
:::
