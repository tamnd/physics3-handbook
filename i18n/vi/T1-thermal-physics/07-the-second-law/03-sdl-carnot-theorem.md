---
title: Định lí Carnot
source: content/T1-thermal-physics/07-the-second-law/03-sdl-carnot-theorem.md
source_hash: "df53ee8d"
translator: agent
reviewed_by: ""
---

Chương 6 tìm được hiệu suất $1 - T_\mathrm{c}/T_\mathrm{h}$ cho chu trình Carnot của khí lí tưởng, rồi thừa nhận rằng không động cơ nào làm tốt hơn. Một chu trình khéo hơn, hay hơi nước thay cho không khí, có vượt được nó không? Nguyên lí thứ hai trả lời là không, và cách chứng minh vẫn là mẹo ghép máy như trên.

## Động cơ chạy ngược được

Chứng minh cần một tính chất của động cơ thuận nghịch: mọi bước trong chu trình của nó đều thuận nghịch, nên cả chu trình chạy ngược được. Khi chạy ngược, động cơ nhận công $W_\mathrm{out}$ và nhiệt lượng $Q_\mathrm{c}$ từ nguồn lạnh, rồi nhả $Q_\mathrm{h}$ cho nguồn nóng. Lúc ấy nó là một tủ lạnh, với đúng ba năng lượng của động cơ và cả ba mũi tên quay ngược. Chu trình Carnot ở @sec:eng-carnot là động cơ như thế. Trên các đường đẳng nhiệt của nó, nhiệt đi qua một độ chênh tiến tới không, còn các đường đoạn nhiệt không có nhiệt nào cả.

Động cơ không thuận nghịch có làm được như thế không? Cho động cơ xăng chạy ngược, nó không hút khí cháy vào qua ống xả rồi trả lại xăng.

## Định lí và chứng minh

::: theorem thm:sdl-carnot (Định lí Carnot) {lean="none: an argument about machines that rests on the second law, with no statement in Lean"}
**Định lí Carnot** có hai phần. (a) Không động cơ nào chạy giữa hai nguồn nhiệt có hiệu suất cao hơn động cơ thuận nghịch chạy giữa đúng hai nguồn ấy. (b) Mọi động cơ thuận nghịch chạy giữa cùng hai nguồn nhiệt có cùng hiệu suất.
:::

::: proof
*Phần (a).* Gọi R là một động cơ thuận nghịch có hiệu suất $\eta_\mathrm{R}$, và X là một động cơ bất kì có hiệu suất $\eta_\mathrm{X}$, cả hai chạy giữa cùng hai nguồn nhiệt. Giả sử $\eta_\mathrm{X} > \eta_\mathrm{R}$. Mỗi chu trình, cho X lấy nhiệt lượng $Q_\mathrm{h}$ từ nguồn nóng. Nó sinh công $W = \eta_\mathrm{X} Q_\mathrm{h}$ và nhả $Q_\mathrm{h} - W$ cho nguồn lạnh.

Dùng toàn bộ công này cho R chạy ngược. Như một tủ lạnh, R nhận $W$ và nhả nhiệt lượng $W/\eta_\mathrm{R}$ cho nguồn nóng. Vì $\eta_\mathrm{X} > \eta_\mathrm{R}$, lượng này lớn hơn $Q_\mathrm{h}$. Mỗi chu trình của cặp máy, nguồn nóng nhận được
$$ \frac{W}{\eta_\mathrm{R}} - Q_\mathrm{h} = Q_\mathrm{h}\left(\frac{\eta_\mathrm{X}}{\eta_\mathrm{R}} - 1\right) > 0 . $$
Không có công đi vào hay đi ra, nên theo nguyên lí thứ nhất nguồn lạnh mất đúng nhiệt lượng ấy. Cặp máy chuyển nhiệt từ lạnh sang nóng mà không có kết quả nào khác. Điều đó vi phạm phát biểu Clausius, nên giả thiết là sai, và $\eta_\mathrm{X} \le \eta_\mathrm{R}$.

*Phần (b).* Gọi R và R' là hai động cơ đều thuận nghịch. Phần (a) với X = R' cho $\eta_\mathrm{R'} \le \eta_\mathrm{R}$. Vì R' cũng chạy ngược được, phần (a) với hai vai đổi chỗ cho $\eta_\mathrm{R} \le \eta_\mathrm{R'}$. Vậy $\eta_\mathrm{R} = \eta_\mathrm{R'}$.
:::

@fig:sdl-theorem trình bày chứng minh bằng con số, và trong hình động bạn chọn hiệu suất của X. Khi nó cao hơn hiệu suất Carnot, cặp máy tự bơm nhiệt từ lạnh sang nóng. Khi nó thấp hơn, nhiệt chảy từ nóng sang lạnh, điều mà nguyên lí thứ hai cho phép.

::: figure fig:sdl-theorem {fig=t1-07-theorem width=1 interactive=sdl-carnot-theorem}
Định lí Carnot giữa \qty{400}{K} và \qty{300}{K}, nơi động cơ thuận nghịch có $\eta_\mathrm{R} = 0{,}25$. (a) Động cơ X được cho là có $\eta_\mathrm{X} = 0{,}30$: nó lấy \qty{100}{J}, sinh công \qty{30}{J} và nhả \qty{70}{J} nhiệt. Công của nó cho R chạy ngược, R lấy \qty{90}{J} từ nguồn lạnh và nhả \qty{120}{J} cho nguồn nóng. (b) Cặp máy chuyển \qty{20}{J} từ lạnh sang nóng mà không cần công, trái với Clausius.
:::

## Hiệu suất của mọi động cơ thuận nghịch

Phần (b) nói một điều mạnh: hiệu suất của động cơ thuận nghịch không thể phụ thuộc vào chất khí, kích thước hay hình dạng chu trình của nó. Nó chỉ có thể phụ thuộc vào hai nguồn nhiệt, tức chỉ vào nhiệt độ của chúng. Chương 6 đã tính hiệu suất ấy cho một động cơ thuận nghịch, chu trình Carnot của khí lí tưởng, và được $1 - T_\mathrm{c}/T_\mathrm{h}$. Vậy mọi động cơ thuận nghịch giữa $T_\mathrm{h}$ và $T_\mathrm{c}$ có hiệu suất này, và phần (a) biến @eq:eng-limit thành một định lí:
$$ \eta \le \eta_\mathrm{C} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} , $$ {#eq:sdl-limit}
dấu bằng chỉ xảy ra với động cơ thuận nghịch. Ở đây $T$ vẫn là nhiệt độ đo bằng nhiệt kế khí lí tưởng. @sec:sdl-thermodynamic-temperature sẽ giải phóng nó khỏi chất khí.

::: simulation sim:sdl-cycle (Định lí Carnot với một chất khí khác) {sim=cycle}
Chất khí có quan trọng không? Chương trình `sims/T1/cycle` của Chương 6 (@sim:eng-cycle) cho bạn đổi nó bằng cờ `-gamma`. Hãy thay không khí có $\gamma = 1{,}4$ trong chu trình Carnot ở @fig:eng-carnot-pv bằng heli có $\gamma = 1{,}667$. Các đường đoạn nhiệt dốc hơn, nên khí nguội tới \qty{300}{K} sau một quãng ngắn hơn: C dời từ \qty{7.17}{L} về \qty{4.30}{L}. Hiệu suất vẫn là 0,400 tới chữ số cuối cùng, đúng như phần (b) của định lí. Chu trình Stirling có bộ hồi nhiệt hoàn hảo mang hình dạng khác, mà cũng đạt $1 - T_\mathrm{c}/T_\mathrm{h}$. Chu trình Otto thì nhận nhiệt ở nhiều nhiệt độ. Chạy giữa hai nguồn, nó không thuận nghịch, và với nó chất khí lại quan trọng: hiệu suất đi từ 0,602 lên 0,785. Cả hai giá trị đều nằm dưới giới hạn 0,880, đúng như phần (a). Những lần chạy này là ví dụ của định lí, không phải chứng minh.
:::

Lập luận ấy cũng giới hạn tủ lạnh. Giả sử có tủ lạnh lấy $Q_\mathrm{c}$ từ nguồn lạnh với ít công hơn tủ lạnh thuận nghịch. Ghép với động cơ thuận nghịch, nó sẽ vi phạm phát biểu Kelvin. Tủ lạnh tốt nhất là một động cơ thuận nghịch chạy ngược. Với nó, $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$ vẫn đúng, và công nó nhận vào là $W_\mathrm{in} = Q_\mathrm{h} - Q_\mathrm{c}$. Vậy nhiệt lượng lớn nhất mà một tủ lạnh bất kì chuyển được cho mỗi jun công là
$$ \frac{Q_\mathrm{c}}{W_\mathrm{in}} \le \frac{T_\mathrm{c}}{T_\mathrm{h} - T_\mathrm{c}} . $$ {#eq:sdl-fridge-limit}
Chương 9 gọi tỉ số này là *hệ số hiệu năng* và áp dụng nó cho tủ lạnh và bơm nhiệt. Độ chênh nhiệt độ nhỏ làm giới hạn này lớn, nên tủ lạnh làm việc tốt khi nhiệt độ hai phía gần nhau.

## Công lớn nhất lấy từ một vật đang nguội

Cốc nước nóng trong phòng là một vật nóng đang nguội đi, không phải một nguồn nhiệt có nhiệt độ không đổi. Một động cơ bất kì lấy được tối đa bao nhiêu công từ nó? Cho một động cơ thuận nghịch lấy một nhiệt lượng nhỏ từ nước ở nhiệt độ hiện thời $T$, và nhả phần còn lại cho căn phòng ở $T_0$. Mỗi bước nhỏ là một động cơ Carnot có hiệu suất $1 - T_0/T$. Nước càng nguội, mỗi bước càng cho ít công.

::: example ex:sdl-max-work (Công lớn nhất lấy từ một cốc nước nóng)
Một cốc chứa \qty{0.25}{kg} nước ở \qty{90}{°C} trong căn phòng ở \qty{20}{°C}. Lấy $c = \qty{4186}{J/(kg.K)}$. Tìm nhiệt lượng nước nhả ra khi nguội tới nhiệt độ phòng, và công lớn nhất mà một động cơ bất kì lấy được từ nó.

*Giải.* Khi nước nguội đi $\mathrm{d}T$, nó nhả nhiệt lượng $\delta Q = -mc\,\mathrm{d}T$. Động cơ thuận nghịch biến phần $1 - T_0/T$ của nhiệt lượng ấy thành công. Từ $T_1 = \qty{363.15}{K}$ xuống $T_0 = \qty{293.15}{K}$,
$$ W_\mathrm{max} = \int_{T_0}^{T_1} mc\left(1 - \frac{T_0}{T}\right)\mathrm{d}T = mc\left[(T_1 - T_0) - T_0\ln\frac{T_1}{T_0}\right] . $$ {#eq:sdl-max-work}
Nhiệt lượng là $mc\,(T_1 - T_0) = 0{,}25 \times 4186 \times 70 = \qty{73.3}{kJ}$. Biểu thức trong ngoặc là $70 - 293{,}15 \times 0{,}21413 = \qty{7.227}{K}$, nên $W_\mathrm{max} = 0{,}25 \times 4186 \times 7{,}227 = \qty{7.56}{kJ}$.

*Kiểm tra.* Tỉ lệ ấy là $7{,}56/73{,}3 = 0{,}103$, khoảng một phần mười nhiệt lượng. Hiệu suất Carnot bắt đầu từ $1 - 293{,}15/363{,}15 = 0{,}193$ và giảm về không khi nước đạt nhiệt độ phòng. Tỉ lệ ấy gần bằng một nửa giá trị ban đầu, như khi hiệu suất giảm theo đường thẳng về không.
:::

@fig:sdl-max-work vẽ tích phân này. Công là diện tích dưới đường cong của hiệu suất theo nhiệt lượng đã nhả ra.

::: figure fig:sdl-max-work {fig=t1-07-max-work width=0.8}
Cốc nước của @ex:sdl-max-work. Hiệu suất của động cơ thuận nghịch, $1 - T_0/T$, theo nhiệt lượng mà nước đã nhả ra khi nguội từ \qty{90}{°C} xuống \qty{20}{°C}. Diện tích tô màu dưới đường cong là công lớn nhất, \qty{7.56}{kJ} trên \qty{73.3}{kJ}.
:::

::: check chk:sdl-carnot-theorem
1. Một nhà phát minh nói rằng động cơ của mình chạy giữa \qty{500}{K} và \qty{300}{K} với $\eta = 0{,}45$. Tìm hiệu suất Carnot. Lời nói ấy có thể đúng không?
2. Hai động cơ thuận nghịch chạy giữa cùng hai nguồn nhiệt. Một động cơ dùng heli, động cơ kia dùng hơi nước. So sánh hiệu suất của chúng.
3. Tìm nhiệt lượng lớn nhất mà tủ lạnh chuyển được từ \qty{270}{K} lên \qty{300}{K} với \qty{1.0}{J} công.
4. Trong @fig:sdl-theorem, giả sử X có $\eta_\mathrm{X} = 0{,}20$. Tìm nhiệt lượng thực truyền giữa hai nguồn, và chiều của nó.
:::
