---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/solutions.md
source_hash: "938fed33"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:san-ready
1. $150\ \mathrm{lb} \times \qty{0.4536}{kg}/(1\ \mathrm{lb}) = \qty{68.0}{kg}$.
2. $\dim(v^{2}/g) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}) = \mathsf{L}$, một độ dài.
3. $t = \qty{7.30e5}{m}/\const{c} = \qty{2.4e-3}{s}$, tức 2,4 ms.
:::

::: answer chk:san-units
1. $50\ \mathrm{lbf\,s} \times \qty{4.448}{N.s}/(1\ \mathrm{lbf\,s}) = \qty{222}{N.s}$.
2. Con số là $\qty{0.070}{L/km}$. Một người đọc muốn có số kilômét cho mỗi lít mà coi con số là $\qty{0.070}{km/L}$ thì sai một hệ số khoảng 200, vì ô tô đi được $100/7.0 = \qty{14.3}{km}$ với một lít.
3. Một pound-lực giây và một niutơn giây đều là xung lượng, với thứ nguyên $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. Mỗi phương trình đều thuần nhất với đơn vị nào cũng vậy. Hai đơn vị khác nhau một số thuần túy 4,45, và phép kiểm tra thứ nguyên không thấy được một số thuần túy.
:::

::: answer chk:san-limits
1. Khi $\theta_0 \to 0$ nó cho $2\pi\sqrt{L/g}$, chu kì của dao động nhỏ, nên nó qua được. Nhưng với $\theta_0$ lớn hơn nó cho một chu kì ngắn hơn, nên nó có dấu sai và không qua được phép kiểm tra thứ hai. Công thức đúng có $1 + \theta_0^{2}/16$.
2. Tại $\theta = 90°$ vật rơi tự do và $v = \sqrt{2gh}$, đúng như công thức cho. Khi $\theta \to 0$ công thức cho $v \to 0$. Nhưng không có ma sát, vật vẫn hạ xuống độ cao $h$, nên năng lượng của nó cho $v = \sqrt{2gh}$ ở mọi góc. Công thức không qua được, và công thức đúng không có $\sin\theta$.
3. Công thức sai bằng một nửa công thức đúng ở mọi góc. Một giới hạn tại đó công thức đúng bằng không cũng thấy công thức sai bằng không, và tính đối xứng quanh 45° đúng với cả hai. Một giới hạn thử cách một công thức thay đổi, không thử một hệ số giống nhau ở mọi nơi.
:::

::: answer chk:san-size
1. Tính nhẩm, $70 \times 10 \times 3 \approx \qty{2000}{J}$. Kết quả lớn gấp 100 lần, như thể độ cao được đặt vào là 300, tính bằng xentimét. Giá trị đúng là $70 \times 9.8 \times 3\ \unit{J} = \qty{2.1e3}{J}$.
2. $\qty{500}{s} \times 10^{-5} = \qty{5e-3}{s}$, tức 5 ms.
3. Các định luật như thuyết tương đối đã qua rất nhiều phép thử, và một kết quả khác xa tất cả chúng thường là một sơ suất hay một hỏng hóc, như với OPERA, hơn nhiều so với một định luật mới. Tìm lỗi tốn ít, còn một tuyên bố sai tốn nhiều.
:::

## Bài tập

::: answer exr:san-impulse-file
(a) 0,89, 1,56 và 4,00 N s. (b) Nó đọc 1,45 N s thay vì 6,45 N s, nên thấp đi 5,00 N s, một hệ số 4,45. (c) Chẳng hạn, `unit: N s` ở đầu tệp, với các con số đã đổi ra niutơn giây.
:::

::: solution exr:san-impulse-file
(a) Nhân với $\qty{4.448}{N.s}$ cho mỗi pound-lực giây: $0.20 \times 4.448 = 0.89$, $0.35 \times 4.448 = 1.56$ và $0.90 \times 4.448 = 4.00$ N s.

(b) Tổng thật là $\qty{6.45}{N.s}$. Đọc theo niutơn giây thì tổng là $0.20 + 0.35 + 0.90 = \qty{1.45}{N.s}$. Chương trình thấp đi $\qty{5.00}{N.s}$, và tổng thật bằng 4,45 lần con số nó đọc.

(c) Một dòng gọi tên đơn vị, như `unit: N s`, cho phép chương trình đọc tệp thử đơn vị trước khi dùng các con số. Giao diện của tàu Mars Climate Orbiter đòi niutơn giây, nhưng bản thân tệp không nói nó chứa đơn vị nào [@mcomib1999].
:::

::: answer exr:san-gimli-litres
(a) Khoảng 20 190 L. (b) 4,1 lần. (c) Xem lời giải.
:::

::: solution exr:san-gimli-litres
(a) Trong bình: $7682\ \mathrm{L} \times \qty{0.80}{kg/L} = \qty{6146}{kg}$. Cần đổ thêm: $22\,300\ \mathrm{kg} - 6146\ \mathrm{kg} = \qty{16154}{kg}$, tức $\qty{16154}{kg}/(\qty{0.80}{kg/L}) = 20\,190$ L. Báo cáo, với 0,805 kg/L, cho 20 036 L [@lockwood1985].

(b) $20\,190/4916 = 4.1$.

(c) Tổ bay nhân $7682\ \mathrm{L} \times 1.77\ \mathrm{lb/L} = 13\,597\ \mathrm{lb}$ rồi lấy 22 300 kg trừ đi số này. Khi viết đơn vị ra, dòng $22\,300\ \mathrm{kg} - 13\,597\ \mathrm{lb}$ không thể làm được, và phép tính dừng lại cho tới khi pound được đổi ra kilôgam.
:::

::: answer exr:san-dose
(a) Liều là 5 mg/kg và khối lượng là 44 lb, nên tích có đơn vị mg·lb/kg, không phải mg. (b) 100 mg. (c) Đổi đơn vị ngay từ đầu.
:::

::: solution exr:san-dose
(a) $5\ \mathrm{mg/kg} \times 44\ \mathrm{lb} = 220\ \mathrm{mg\,lb/kg}$. Đơn vị này không phải một khối lượng, nên kết quả không thể là một liều tính bằng miligam.

(b) $44\ \mathrm{lb} \times \qty{0.4536}{kg}/(1\ \mathrm{lb}) = \qty{20.0}{kg}$, nên liều là $\qty{5}{mg/kg} \times \qty{20.0}{kg} = \qty{100}{mg}$. Liều của y tá lớn gấp 2,2 lần, tỉ số của hai đơn vị.

(c) Thói quen đổi đơn vị ngay từ đầu: khi khối lượng của đứa trẻ được viết bằng kilôgam trước, tích sẽ có đơn vị miligam. Viết đơn vị trong mọi dòng cũng đã cho thấy lỗi.
:::

::: answer exr:san-springs
(a) Công thức đổi dấu, nên không qua được. (b) Nó cho một độ cứng vô hạn, điều này sai. (c) $k \to k_1$ khi $k_2 \to \infty$, và $k = k_1/2$ với hai lò xo giống nhau; cả hai đều đúng.
:::

::: solution exr:san-springs
(a) Khi đổi chỗ hai lò xo, $k_2 k_1/(k_2 - k_1) = -k$. Cặp lò xo vẫn như cũ, nên độ cứng không thể thay đổi, và nó không thể âm. Công thức không qua được phép kiểm tra đối xứng.

(b) Với $k_1 = k_2$ mẫu số bằng không và $k$ vô hạn: hai lò xo sẽ tạo thành một cặp hoàn toàn không giãn. Điều này sai.

(c) Khi $k_2 \to \infty$, $k = k_1/(k_1/k_2 + 1) \to k_1$. Một lò xo không giãn không thêm gì, và cặp lò xo cứng bằng lò xo thứ nhất. Với $k_1 = k_2$, $k = k_1^{2}/(2k_1) = k_1/2$. Mỗi lò xo chịu cùng một lực và giãn cùng một đoạn, nên cặp lò xo giãn gấp đôi và cứng bằng một nửa. Công thức đúng đối xứng theo $k_1$ và $k_2$, và nó qua được cả ba phép kiểm tra.
:::

::: answer exr:san-incline
(a) $a = g\sin\theta$ tại $\mu = 0$, và $a = g$ tại $\theta = 90°$. (b) 16,7°. (c) Công thức chỉ đúng khi vật đang trượt xuống.
:::

::: solution exr:san-incline
(a) Tại $\mu = 0$, $a = g\sin\theta$, gia tốc xuống một mặt dốc không ma sát. Tại $\theta = 90°$, $\cos\theta = 0$, nên ma sát bằng không, và $a = g$: vật rơi tự do bên cạnh một bức tường không ép lên nó.

(b) $a = 0$ khi $\tan\theta = \mu = 0.30$, tại $\theta = 16.7°$.

(c) $a = 9.8 \times (\sin 10° - 0.30\cos 10°)\ \unit{m/s^2} = \qty{-1.19}{m/s^2}$. Ma sát chống lại chuyển động và không thể làm một vật bắt đầu chuyển động lên dốc. Công thức coi lực ma sát bằng $\mu$ lần phản lực, hướng lên dốc, và điều đó chỉ đúng khi vật đang trượt xuống. Dưới 16,7° một vật đứng yên vẫn đứng yên, và ma sát nhỏ hơn $\mu$ lần phản lực. Phép kiểm tra dấu cho thấy công thức kết thúc ở đâu.
:::

::: answer exr:san-pendulum
(a) Cả ba cho 1. (b) $1 + \theta_0^{2}/16$ và $1/\sqrt{\cos(\theta_0/2)}$ tăng; $1 - \theta_0^{2}/16$ giảm và không qua được. (c) Chỉ $1/\sqrt{\cos(\theta_0/2)}$, công thức tăng không giới hạn. (d) Tới khoảng 74° với $1 + \theta_0^{2}/16$, và khoảng 96° với $1/\sqrt{\cos(\theta_0/2)}$.
:::

::: solution exr:san-pendulum
(a) Tại $\theta_0 = 0$ mỗi công thức cho $T/T_0 = 1$, chu kì của dao động nhỏ.

(b) Một dao động lớn hơn mất nhiều thời gian hơn, như các điểm cho thấy. $1 + \theta_0^{2}/16$ tăng theo $\theta_0$, và $1/\sqrt{\cos(\theta_0/2)}$ cũng vậy, vì cosin giảm. $1 - \theta_0^{2}/16$ giảm, nên nó có dấu sai.

(c) Một con lắc ở 180° giữ thăng bằng lộn ngược và mất vô hạn thời gian để dao động, nên chu kì phải tăng không giới hạn. $1/\sqrt{\cos(\theta_0/2)}$ làm được điều đó, vì $\cos 90° = 0$. $1 + \theta_0^{2}/16$ ở đó chỉ cho $1 + \pi^{2}/16 = 1.62$.

(d) Các giá trị chính xác là 1,073 ở 60° và 1,180 ở 90°. $1 + \theta_0^{2}/16$ cho 1,069 và 1,154, thấp đi 0,4 % và 2,2 %, nên nó ra khỏi dải 1 % gần 74°. $1/\sqrt{\cos(\theta_0/2)}$ cho 1,075 và 1,189, cao hơn 0,2 % và 0,8 %, và ra khỏi dải gần 96°. Cả hai qua được các phép kiểm tra của (a) và (b). Chỉ công thức thứ hai qua được (c), và nó ở gần chu kì chính xác lâu hơn.
:::

::: answer exr:san-drag
(a) Cả hai cho $v \approx gt$ với $t$ nhỏ và $v \to v_\mathrm{t}$ với $t$ lớn. (b) Định luật Newton đòi $3g/4$. Hàm tanh cho $3g/4$, còn hàm mũ cho $g/2$. (c) Hàm tanh đúng. Hàm mũ đúng với một lực cản tỉ lệ với $v$.
:::

::: solution exr:san-drag
(a) Với $x$ nhỏ, $\tanh x \approx x$ và $1 - \mathrm{e}^{-x} \approx x$, nên cả hai cho $v \approx v_\mathrm{t} \cdot gt/v_\mathrm{t} = gt$, rơi tự do. Với $x$ lớn, $\tanh x \to 1$ và $\mathrm{e}^{-x} \to 0$, nên cả hai tiến tới $v_\mathrm{t}$.

(b) Định luật Newton cho $g(1 - 1/4) = 3g/4$. Với hàm tanh, $\mathrm{d}v/\mathrm{d}t = g(1 - \tanh^{2}(gt/v_\mathrm{t})) = g(1 - v^{2}/v_\mathrm{t}^{2})$, bằng $3g/4$ tại $v = v_\mathrm{t}/2$. Với hàm mũ, $\mathrm{d}v/\mathrm{d}t = g\mathrm{e}^{-gt/v_\mathrm{t}} = g(1 - v/v_\mathrm{t})$, bằng $g/2$.

(c) Hàm tanh thỏa mãn phương trình ở mọi tốc độ, nên nó đúng. Hàm mũ thỏa mãn $\mathrm{d}v/\mathrm{d}t = g(1 - v/v_\mathrm{t})$, định luật của một lực cản tỉ lệ với $v$, như với một hạt nhỏ rơi chậm trong dầu. Cả hai công thức qua được hai giới hạn. Chỉ một phép kiểm tra ở giữa, so với chính phương trình, mới phân biệt được chúng.
:::

::: hint exr:san-drag
Lấy đạo hàm mỗi công thức theo $t$, và viết kết quả chỉ theo $v$.
:::

::: answer exr:san-estimate-first
(a) Khoảng 300 kg, khoảng 150 kg và khoảng 2 kW. (b) Bồn tắm, lớn gấp 10 lần.
:::

::: solution exr:san-estimate-first
(a) Không khí: $\qty{1.2}{kg/m^3} \times \qty{240}{m^3} \approx \qty{300}{kg}$. Bồn tắm: khoảng 1,5 m nhân 0,7 m, đổ nước sâu 0,15 m, chứa khoảng $\qty{0.16}{m^3}$, tức 160 kg nước. Ấm đun: $\qty{4200}{J/(kg.K)} \times \qty{1}{kg} \times \qty{80}{K}/\qty{180}{s} \approx \qty{1900}{W}$.

(b) Bồn tắm sai một hệ số khoảng 10. Có lẽ một thể tích $\qty{0.15}{m^3}$ đã bị viết thành 1,5, hoặc bị đổi ra lít hai lần. Hai kết quả kia khớp với các ước lượng.
:::

::: answer exr:san-opera-numbers
(a) $3.0 \times 10^{-5}$. (b) $2.67 \times 10^{-6}$, giá trị của bài báo. (c) 11,1 ns, và 6,5 ns bằng 0,6 của nó, nên có.
:::

::: solution exr:san-opera-numbers
(a) $t_c = \qty{2.4368}{ms}$, nên $\qty{73.2e-9}{s}/\qty{2.4368e-3}{s} = 3.0 \times 10^{-5}$. Riêng sợi cáp lỏng đã lớn hơn hiệu ứng được tuyên bố.

(b) $\qty{6.5e-9}{s}/\qty{2.4368e-3}{s} = 2.67 \times 10^{-6}$, làm tròn thành $2.7 \times 10^{-6}$ của bài báo [@opera2012].

(c) $\sqrt{7.4^{2} + 8.3^{2}}\ \unit{ns} = \qty{11.1}{ns}$. Độ lệch bằng 0,6 độ bất định của nó, nằm gọn bên trong, nên nó phù hợp với không, tức là với neutrino đi bằng tốc độ ánh sáng.
:::

::: answer exr:san-far-sources
(a) 12,4 ms. (b) 0,248 năm, tức khoảng 91 ngày. (c) Siêu tân tinh.
:::

::: solution exr:san-far-sources
(a) $\qty{500}{s} \times 2.48 \times 10^{-5} = \qty{0.0124}{s}$.

(b) $10\,000\ \text{năm} \times 2.48 \times 10^{-5} = 0.248$ năm, tức 91 ngày.

(c) Mặt Trời chiếu sáng và gửi neutrino không ngừng, nên không có thời điểm nào trong ánh sáng của nó để so với một thời điểm trong neutrino của nó. Một siêu tân tinh gửi một loạt neutrino ngắn rồi mới tới ánh sáng, và có thể đo khoảng thời gian giữa chúng. Neutrino tới trước ánh sáng ba tháng sẽ dễ thấy.
:::

::: answer exr:san-neutrino-mass
(a) $\Delta t = T\, \frac{m^{2}c^{4}}{2}\left(\frac{1}{E_1^{2}} - \frac{1}{E_2^{2}}\right)$, với $T = \qty{5.10e12}{s}$. (b) Khoảng 17 eV. (c) Bản thân loạt neutrino ở ngôi sao đã kéo dài vài giây.
:::

::: solution exr:san-neutrino-mass
(a) Trong thời gian $T$, một neutrino chậm hơn ánh sáng một phần $\epsilon$ tới sau ánh sáng $\epsilon T$. Neutrino 7,5 MeV tới muộn hơn neutrino 36 MeV một khoảng
$$ \Delta t = T\, \frac{m^{2}c^{4}}{2}\left(\frac{1}{E_1^{2}} - \frac{1}{E_2^{2}}\right) , $$
với $T = 162\,000\ \text{năm} = \qty{5.10e12}{s}$.

(b) $1/7.5^{2} - 1/36^{2} = \qty{0.01701}{MeV^{-2}}$. Với $\Delta t \le \qty{13}{s}$,
$$ m^{2}c^{4} \le \frac{2 \times \qty{13}{s}}{\qty{5.10e12}{s} \times \qty{0.01701}{MeV^{-2}}} = \qty{3.0e-10}{MeV^2} , $$
nên $mc^{2} \le \qty{1.7e-5}{MeV}$, tức khoảng 17 eV.

(c) Các neutrino không rời ngôi sao cùng một lúc. Sự sụp đổ gửi chúng ra trong vài giây, nên một phần của 13 s đến từ ngôi sao, và khối lượng có thể nhỏ hơn. Dữ liệu cho một giá trị lớn nhất, không cho một giá trị.
:::

::: hint exr:san-neutrino-mass
Viết độ trễ của mỗi neutrino là $\epsilon T$ với $\epsilon = m^{2}c^{4}/(2E^{2})$, và lấy hiệu của hai độ trễ.
:::
