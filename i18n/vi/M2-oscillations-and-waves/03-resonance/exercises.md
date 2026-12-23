---
title: Bài tập
source: content/M2-oscillations-and-waves/03-resonance/exercises.md
source_hash: "e4e41bd0"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số với số chữ số có nghĩa của dữ kiện. Trừ khi bài toán nói khác, lực cản là bậc nhất và lực cưỡng bức là $F_0\cos\omega t$.

## Dao động tử cưỡng bức

::: exercise exr:rsn-units {level=1 kind=derivation}
(a) Từ @eq:rsn-complex-amplitude, chứng tỏ rằng biên độ phức $\tilde{x}$ có đơn vị độ dài. (b) Chứng tỏ rằng công suất trung bình của @eq:rsn-power có đơn vị W. (c) Chứng tỏ rằng $F_0^2/2b$ có đơn vị W.
:::

::: exercise exr:rsn-speaker {level=1 kind=computation}
Màng của một chiếc loa có khối lượng $\qty{12}{g}$ và tựa trên một hệ treo cho nó $f_0 = \qty{40}{Hz}$ và $Q = 1{,}5$. Cuộn dây đẩy nó với $F_0 = \qty{0.50}{N}$. (a) Tìm độ cứng của hệ treo và độ giãn tĩnh $F_0/k$. (b) Tìm biên độ và độ trễ của màng loa ở $\qty{20}{Hz}$, $\qty{40}{Hz}$ và $\qty{400}{Hz}$. (c) Ở $\qty{400}{Hz}$, màng loa làm việc trong vùng nào của @fig:rsn-regions?
:::

::: exercise exr:rsn-read-phasor {level=2 kind=computation}
@fig:rsn-exr-phasor cho thấy ba số hạng của phương trình chuyển động của một dao động tử ở trạng thái ổn định, tính trên một đơn vị biên độ, như trong @fig:rsn-phasor, theo đơn vị $\omega_0^2$. (a) Đọc độ dài của các mũi tên, và tìm $\omega/\omega_0$ và $Q$. (b) Tìm độ trễ $\delta$. (c) Tìm biên độ theo đơn vị $F_0/k$ từ độ dài của mũi tên lực.
:::

::: figure fig:rsn-exr-phasor {fig=m2-03-exr-phasor width=0.85}
Các số hạng lò xo, quán tính và lực cản của một dao động tử ở trạng thái ổn định, nối đuôi nhau, và lực khép kín tam giác, vẽ đúng tỉ lệ trên một lưới $0{,}1\,\omega_0^2$ (@exr:rsn-read-phasor).
:::

## Đường cong đáp ứng

::: exercise exr:rsn-peak-height {level=2 kind=computation}
(a) Với $Q$ bằng bao nhiêu thì đỉnh của đường cong biên độ cao hơn độ giãn tĩnh $F_0/k$ 10 %? (b) Khi đó đỉnh ở tần số nào? (c) Chứng tỏ rằng đường cong biên độ hoàn toàn không có đỉnh khi $Q \le 1/\sqrt{2}$.
:::

::: exercise exr:rsn-velocity-peak {level=2 kind=derivation}
(a) Chứng tỏ rằng biên độ vận tốc $\omega A$ của trạng thái ổn định lớn nhất đúng tại $\omega_0$ với mọi $Q$, và giá trị lớn nhất của nó là $F_0/b$. (b) Chứng tỏ rằng biên độ vận tốc bằng $1/\sqrt{2}$ giá trị đỉnh của nó đúng tại các điểm nửa công suất của @eq:rsn-half-power. Vậy độ rộng của đường cong vận tốc bằng độ rộng của đường cong công suất.
:::

::: exercise exr:rsn-amplitude-only {level=2 kind=computation}
Một cảm biến trên một cỗ máy chỉ báo biên độ dao động của nó. Với lực cưỡng bức ở $\omega_0$, nó đọc được $\qty{12}{mm}$, và với lực cưỡng bức ở $1{,}02\,\omega_0$, nó đọc được $\qty{8.5}{mm}$. Ước lượng $Q$ bằng đường Lorentz của @eq:rsn-lorentzian. Nhớ rằng công suất tỉ lệ với $\omega^2A^2$.
:::

## Công suất và độ rộng

::: exercise exr:rsn-read-curve {level=1 kind=computation}
@fig:rsn-exr-curve cho thấy công suất trung bình mà một lực cưỡng bức truyền cho một dao động tử, đo ở 21 tần số. (a) Đọc tần số và độ cao của đỉnh. (b) Vẽ mức nửa đỉnh, và đọc hai tần số mà tại đó các điểm cắt mức này. (c) Tìm độ rộng $\Delta f$ và $Q$. (d) Tìm hệ số tắt dần $\gamma$.
:::

::: figure fig:rsn-exr-curve {fig=m2-03-exr-curve width=1}
Công suất trung bình đo được mà một lực cưỡng bức truyền cho một dao động tử, theo tần số cưỡng bức. Đường nét đứt là một mô hình đi qua các điểm (@exr:rsn-read-curve).
:::

::: exercise exr:rsn-half-power-roots {level=2 kind=derivation}
(a) Chứng tỏ rằng công suất trung bình của @eq:rsn-power bằng một nửa giá trị đỉnh khi $\omega^2 \pm \gamma\omega - \omega_0^2 = 0$, và tìm nghiệm dương của mỗi phương trình bậc hai. (b) Chứng tỏ rằng hai nghiệm khác nhau đúng bằng $\gamma$. (c) Chứng tỏ rằng tích của chúng đúng bằng $\omega_0^2$, nên $\omega_0$ là trung bình nhân của hai điểm nửa công suất. (d) Kiểm tra (b) và (c) với các điểm nửa công suất $0{,}905\,\omega_0$ và $1{,}105\,\omega_0$ của @fig:rsn-power.
:::

::: exercise exr:rsn-stored-energy {level=3 kind=derivation}
(a) Ở trạng thái ổn định với tần số cưỡng bức $\omega$, chứng tỏ rằng tỉ số giữa động năng trung bình và thế năng trung bình là $\omega^2/\omega_0^2$. (b) Tại $\omega_0$, chứng tỏ rằng năng lượng tích trữ $E = \tfrac12kA^2$ và năng lượng $\Delta E$ mà lực cưỡng bức cung cấp trong một chu kì thỏa mãn $2\pi E/\Delta E = Q$. Đây là dạng năng lượng của $Q$, @eq:dmp-q-energy, nay áp dụng cho một dao động tử cưỡng bức.
:::

## Sự bắt đầu của chuyển động

::: exercise exr:rsn-buildup-count {level=1 kind=computation}
Một dao động tử có $f_0 = \qty{2.0}{Hz}$ và $Q = 50$ đang đứng yên. Một lực cưỡng bức ở $f_0$ với $F_0/k = \qty{1.0}{mm}$ được bật lên. (a) Biên độ ổn định là bao nhiêu? (b) Biên độ cần bao lâu để đạt 63 % giá trị đó, và đó là bao nhiêu chu kì? (c) Biên độ tăng thêm bao nhiêu trong chu kì đầu tiên?
:::

::: exercise exr:rsn-read-beats {level=2 kind=computation}
@fig:rsn-exr-beats là bản ghi của một dao động tử có $f_0 = \qty{1.00}{Hz}$ và $Q = 25$, đứng yên cho tới khi một lực cưỡng bức được bật lên tại $t = 0$. (a) Đọc chu kì phách, và tìm tần số cưỡng bức cách $f_0$ bao xa. (b) Đọc biên độ ổn định ở cuối bản ghi. Lực cưỡng bức ở $\qty{0.80}{Hz}$ hoặc ở $\qty{1.20}{Hz}$. Đó là tần số nào? (c) Đếm số chu kì trong $\qty{10}{s}$ cuối của bản ghi để kiểm tra (b).
:::

::: figure fig:rsn-exr-beats {fig=m2-03-exr-beats width=1}
Sự bắt đầu của một dao động tử cưỡng bức có $f_0 = \qty{1.00}{Hz}$ và $Q = 25$, đứng yên cho tới $t = 0$ (@exr:rsn-read-beats).
:::

::: exercise exr:rsn-sweep {level=3 kind=estimation}
Để ghi một đường cong cộng hưởng, bạn quét chậm tần số của một âm qua cộng hưởng và ghi lại biên độ. Nếu quét quá nhanh, dao động tử không có thời gian để đạt trạng thái ổn định, và đường cong thu được thấp hơn và rộng hơn đáng lẽ phải có. (a) Ước lượng tốc độ quét nhanh nhất, theo Hz/s, vẫn cho đường cong ổn định, chỉ theo $\Delta f$. (b) Áp dụng cho một chiếc li rượu có $f_0 = \qty{800}{Hz}$ và $Q = 1000$. Một lần quét từ $\qty{790}{Hz}$ tới $\qty{810}{Hz}$ với tốc độ an toàn mất bao lâu?
:::

## Cộng hưởng được dùng và cộng hưởng gây hỏng

::: exercise exr:rsn-seismometer {level=1 kind=computation}
Một máy thu địa chấn (geophone), một máy đo địa chấn nhỏ dùng trong khảo sát, có $f_0 = \qty{4.5}{Hz}$ và $Q = 0{,}70$. Mặt đất chuyển động với biên độ $X_\mathrm{g} = \qty{1.0}{\mu m}$. (a) Tìm biên độ $Z$ của chuyển động trong vỏ ở $\qty{20}{Hz}$. (b) Tìm $Z$ ở $\qty{2.0}{Hz}$. (c) Ở $\qty{2.0}{Hz}$, tìm biên độ gia tốc của mặt đất, và so sánh $Z$ với $a/\omega_0^2$.
:::

::: exercise exr:rsn-quartz-drift {level=1 kind=computation}
Mạch điện của một chiếc đồng hồ thạch anh có sai số pha $\qty{0.005}{rad}$. (a) Với âm thoa trong vỏ kín của nó, có $Q = 2{,}7\times10^4$, tần số lệch đi một phần bằng bao nhiêu, và đồng hồ chạy nhanh hay chậm bao nhiêu giây trong 30 ngày? (b) Làm lại với âm thoa trong không khí của phòng, có $Q = 7600$.
:::

::: exercise exr:rsn-mount {level=2 kind=computation}
Một cái quạt khối lượng $m = \qty{12}{kg}$ chạy 1500 vòng mỗi phút và đứng trên bốn chân cao su giống nhau. Nhiều nhất 5 % lực rung của nó được truyền tới sàn. (a) Các chân có $Q = 10$. Tần số riêng $f_0$ cao nhất mà cái quạt trên các chân của nó được phép có là bao nhiêu? (b) Tìm độ cứng của mỗi chân và độ lún của cái quạt dưới trọng lượng của nó. (c) Khi không có tắt dần, $f_0$ nào là đủ? (d) Khi khởi động, cái quạt đi qua $f_0$. Khi đó phần nào của lực của nó truyền tới sàn?
:::

::: exercise exr:rsn-read-split {level=2 kind=computation}
@fig:rsn-exr-split cho thấy đáp ứng của một sàn nhà có $f_\mathrm{s} = \qty{2.00}{Hz}$ đối với một máy rung, khi đứng một mình và khi có một bộ giảm chấn khối lượng điều hưởng không có bộ giảm chấn nhớt. (a) Đọc tần số $f_-$ và $f_+$ của hai đỉnh, và kiểm tra rằng $f_-f_+ = f_\mathrm{s}^2$. (b) Dùng @eq:rsn-tmd-split để tìm tỉ số khối lượng $r$ từ $(f_+^2 - f_-^2)/f_\mathrm{s}^2$. (c) Khối lượng mode của sàn là $\qty{20}{t}$. Khối lượng của bộ giảm chấn khối lượng là bao nhiêu?
:::

::: figure fig:rsn-exr-split {fig=m2-03-exr-split width=1}
Biên độ của một sàn nhà chịu lực cưỡng bức của một máy rung, theo đơn vị $F_0/K$, theo tần số của máy rung: khi đứng một mình (nét đứt) và khi có một bộ giảm chấn khối lượng điều hưởng không có bộ giảm chấn nhớt (nét liền) (@exr:rsn-read-split).
:::

::: exercise exr:rsn-footbridge {level=2 kind=computation}
Một cầu đi bộ mới có một mode ngang ở $f = \qty{0.9}{Hz}$ với khối lượng mode $M = \qty{60}{t}$ và tỉ số tắt dần $b/b_\mathrm{c} = 0{,}005$. Lấy $b_\mathrm{w} = \qty{300}{N\,s/m}$ cho mỗi người đi bộ. (a) Bao nhiêu người đi bộ có thể cùng lúc đi qua cầu trước khi mode trở nên không ổn định? (b) Cây cầu phải chở được 600 người đi bộ. Các bộ giảm chấn phải cho nó tỉ số tắt dần bằng bao nhiêu? (c) Khi đó $Q$ bằng bao nhiêu?
:::

::: exercise exr:rsn-flutter {level=3 kind=estimation}
Ngày 7 tháng 11 năm 1940, chuyển động xoắn của cầu Tacoma Narrows, ở $\qty{0.20}{Hz}$, lớn lên tới $35^\circ$ mỗi phía trong vòng vài phút. Giả sử nó lớn lên đều từ $1^\circ$ tới $35^\circ$ trong khoảng $\qty{5}{min}$. (a) Ước lượng tốc độ lớn lên của biên độ, và phần mà nó lớn thêm trong mỗi chu kì. (b) Ước lượng hệ số tắt dần hiệu dụng $\gamma_\mathrm{eff}$ của mode xoắn. (c) Các câu trả lời thay đổi thế nào nếu sự lớn lên mất $\qty{2}{min}$?
:::

## Thực hành: cộng hưởng của một chiếc li rượu

::: exercise exr:rsn-glass-data {level=2 kind=data}
Bộ dữ liệu `rsn-glass-resonance` cũng có tiếng ngân của một chiếc li thứ hai sau một cú gõ, trong `second.csv`. Giống như phần còn lại của bộ dữ liệu, đây là các số đọc mô phỏng, không phải một phép đo. Cú gõ cho phổ có đỉnh ở $\qty{1240}{Hz}$. Bảng dưới đây cho biên độ cứ mỗi $\qty{0.1}{s}$.

| $t$ (s) | 0,0 | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $a$ | 0,9754 | 0,5685 | 0,3310 | 0,1806 | 0,1064 | 0,0620 | 0,0352 |

(a) Vẽ $\ln a$ theo $t$, và tìm hệ số góc của đường thẳng khớp tốt nhất. (b) Tìm $Q$ và độ rộng toàn phần $\Delta f$ của cộng hưởng của chiếc li này. (c) Một lần quét liên tục qua cộng hưởng của nó có thể nhanh tới mức nào?
:::
