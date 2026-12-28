---
title: Một mạch, hai bức tranh
source: content/E2-electronics/02-signals-in-time-and-frequency/05-sig-time-and-frequency.md
source_hash: "f7a6ba1f"
translator: agent
reviewed_by: ""
---

Có hai cách mô tả một bộ lọc. Đáp ứng tần số của nó cho biết nó làm gì với mỗi hàm sin, và đồ thị Bode vẽ ra điều đó. Đáp ứng bậc thang của nó cho biết nó làm gì khi tín hiệu vào nhảy đột ngột, và máy hiện sóng cho ta thấy điều đó. Đây không phải là hai sự thật riêng rẽ về mạch. Một bước nhảy là một tổng các hàm sin, cũng như một sóng vuông, nên khi đã biết đáp ứng với mọi hàm sin thì đáp ứng với bước nhảy cũng hoàn toàn xác định. @sec:sig-second-order đã thấy điều này ở mạch RLC: một đỉnh cao đi kèm với một dao động ngân kéo dài. Mục này làm cho mối liên hệ đó trở nên chính xác đối với bộ lọc thông thấp RC, rồi dùng nó theo cả hai chiều, cho các sườn của một sóng vuông và cho các đoạn đỉnh phẳng của nó.

## Thời gian tăng

Cho tín hiệu vào của bộ lọc thông thấp RC ở @fig:sig-rc-filters(a) nhảy từ $0$ lên $V_0$ tại $t = 0$, khi tụ điện chưa tích điện. Tín hiệu ra là hiệu điện thế của tụ điện trong lúc nó được nạp qua $R$, mà E1 đã tìm ra ở @eq:cur-rc-charge:
$$ V_\mathrm{out}(t) = V_0\left(1 - \mathrm{e}^{-t/RC}\right) . $$
Nó bắt đầu tăng ngay, với độ dốc $V_0/RC$, và không bao giờ đạt tới $V_0$ trong một thời gian hữu hạn. Hằng số thời gian $RC$ là thời gian để đạt $1 - \mathrm{e}^{-1} = 63$ phần trăm của bước nhảy. Trên máy hiện sóng, người ta dùng một con số không cần đến phần cuối của đường cong, và dùng được cho sườn có dạng bất kì.

::: definition def:sig-rise-time (Thời gian tăng)
**Thời gian tăng** $t_\mathrm{r}$ của một đáp ứng bậc thang là thời gian để tín hiệu ra đi từ 10 phần trăm đến 90 phần trăm độ thay đổi cuối cùng của nó.
:::

Hai mốc 10 phần trăm và 90 phần trăm loại khỏi con số này phần khởi đầu chậm và phần kết thúc chậm của một sườn thực. Với bộ lọc thông thấp RC, thời gian tăng suy ra được từ hàm mũ, và nó gắn chặt với tần số gãy.

::: derivation der:sig-rise-time (Thời gian tăng và tần số gãy)
Tín hiệu ra đạt phần $p$ của bước nhảy khi $1 - \mathrm{e}^{-t/RC} = p$, tức là tại $t = -RC\ln(1 - p)$. Vậy nó đạt 10 phần trăm tại $t_{10} = RC\ln(10/9)$ và 90 phần trăm tại $t_{90} = RC\ln 10$, và thời gian tăng là
$$ t_\mathrm{r} = t_{90} - t_{10} = RC\ln 9 = 2.20\,RC . $$
Theo @eq:sig-corner, tần số gãy là $f_\mathrm{c} = 1/(2\pi RC)$, nên $RC = 1/(2\pi f_\mathrm{c})$, và
$$ t_\mathrm{r}\,f_\mathrm{c} = \frac{\ln 9}{2\pi} = 0.350 . $$ {#eq:sig-rise-time}
:::

Dải thông hẹp nghĩa là sườn chậm, dải thông rộng nghĩa là sườn nhanh (@fig:sig-two-pictures). Tích của hai đại lượng là một con số thuần tuý, không phụ thuộc vào $R$ hay $C$. Với các bộ lọc khác không có đỉnh, con số này cũng gần $0{,}35$, trong khoảng từ $0{,}33$ đến $0{,}35$, nên @eq:sig-rise-time dùng được như một quy tắc thô cho mọi bộ khuếch đại, sợi cáp hay dụng cụ đo: biết bề rộng dải thông là biết sườn nhanh nhất có thể đi qua, và ngược lại. Một bộ lọc có đỉnh tăng nhanh hơn quy tắc này dự đoán, nhưng nó vọt lố và dao động ngân, như @fig:sig-rlc-step đã cho thấy.

::: figure fig:sig-two-pictures {fig=e2-02-two-pictures width=1}
Bộ lọc thông thấp RC ở @ex:sig-corner, $\qty{10}{kΩ}$ và $\qty{10}{nF}$, trong hai bức tranh. (a) Đáp ứng bậc thang: tín hiệu ra tăng từ 10 phần trăm đến 90 phần trăm của bước nhảy trong $t_\mathrm{r} = \qty{220}{\mu s}$, tức $2{,}20$ hằng số thời gian. (b) Đáp ứng tần số: hệ số khuếch đại bằng $-3$ dB tại $f_\mathrm{c} = \qty{1.59}{kHz}$. Tích $t_\mathrm{r}f_\mathrm{c}$ bằng $0{,}350$.
:::

::: example ex:sig-rise-time (Thời gian tăng suy ra từ bề rộng dải thông)
*Bài toán.* (a) Tìm thời gian tăng của bộ lọc thông thấp RC ở @ex:sig-corner. (b) Một máy hiện sóng được bán với nhãn "$\qty{100}{MHz}$", đó là tần số $-3$ dB của đầu vào của nó. Thời gian tăng ngắn nhất mà nó có thể hiển thị là bao nhiêu? (c) Một sườn có thời gian tăng thật là $\qty{10}{ns}$ được xem trên máy hiện sóng này. Màn hình hiển thị thời gian tăng khoảng bao nhiêu?

*Lời giải.* (a) $RC = \qty{100}{\mu s}$, nên $t_\mathrm{r} = 2{,}20 \times \qty{100}{\mu s} = \qty{220}{\mu s}$, cũng bằng $0{,}350/\qty{1592}{Hz}$. (b) Một bước nhảy hoàn hảo ở đầu vào đi ra với thời gian tăng của chính dụng cụ, $0{,}35/\qty{100}{MHz} = \qty{3.5}{ns}$. Không thể thấy được gì nhanh hơn thế. (c) Một sườn đi qua hai tầng, tầng nào cũng chậm, thì bị cả hai làm chậm. Một quy tắc thô cho các tầng không có đỉnh là cộng các bình phương: $\sqrt{(10)^2 + (3{,}5)^2}\ \mathrm{ns} = \qty{10.6}{ns}$.

*Kiểm tra.* Theo quy tắc ở (c), số đọc cao hơn thực tế 6 phần trăm. Muốn đọc một thời gian tăng với sai số cỡ 2 phần trăm, dụng cụ phải nhanh hơn sườn khoảng năm lần, tức bề rộng dải thông của nó phải lớn gấp năm lần $0{,}35/t_\mathrm{r}$. Đó là lí do một máy hiện sóng nhanh đắt hơn nhiều so với một máy chậm.
:::

## Sóng vuông qua bộ lọc thông thấp

Một sóng vuông là một bước nhảy lên rồi một bước nhảy xuống, lặp đi lặp lại. Qua bộ lọc thông thấp RC, mỗi nửa chu kì là một đoạn hàm mũ với hằng số thời gian $RC$, tăng dần về mức trên hoặc giảm dần về mức dưới. Khi nửa chu kì $T/2$ dài so với $RC$, mỗi đoạn gần như tới đích trước bước nhảy tiếp theo, và tín hiệu ra là một sóng vuông bị bo tròn các góc. Khi nửa chu kì ngắn, tín hiệu ra phải quay đầu từ lâu trước khi tới đích.

Khoảng dao động ở trạng thái dừng suy ra được từ các đoạn đó. Cho tín hiệu vào đi từ $0$ đến $V_0$, và tín hiệu ra đi từ $V_\text{min}$ đến $V_\text{max}$. Trong một nửa chu kì, khoảng cách còn lại tới đích co lại theo thừa số $a = \mathrm{e}^{-T/(2RC)}$, nên $V_0 - V_\text{max} = a(V_0 - V_\text{min})$ khi đi lên và $V_\text{min} = aV_\text{max}$ khi đi xuống. Từ đó
$$ V_\text{max} = \frac{V_0}{1 + a} , \qquad V_\text{min} = \frac{aV_0}{1 + a} , \qquad a = \mathrm{e}^{-T/(2RC)} = \mathrm{e}^{-\pi f_\mathrm{c}/f} . $$ {#eq:sig-square-levels}
Khi $f_\mathrm{c} = f$, $a = \mathrm{e}^{-\pi} = 0{,}043$, và với bước nhảy $\qty{1}{V}$, tín hiệu ra dao động từ $\qty{0.041}{V}$ đến $\qty{0.959}{V}$: đó chính là đáp số của @ex:sig-predict-square, mà ở đó ta tìm được từ các hàm sin.

::: figure fig:sig-square-filters {fig=e2-02-square-filters width=1}
Sóng vuông qua các bộ lọc RC. (a) Một sóng vuông $\qty{1}{kHz}$ từ $\qty{0}{V}$ đến $\qty{1}{V}$ (nét mảnh màu xám) qua một bộ lọc thông thấp có tần số gãy $\qty{0.3}{kHz}$ (nét đứt), $\qty{1}{kHz}$ (nét màu) và $\qty{10}{kHz}$ (nét liền). Khoảng dao động lần lượt là từ $\qty{0.28}{V}$ đến $\qty{0.72}{V}$, từ $\qty{0.04}{V}$ đến $\qty{0.96}{V}$, và trọn vẹn từ $\qty{0}{V}$ đến $\qty{1}{V}$ với các sườn tăng trong $\qty{35}{\mu s}$. (b) Một sóng vuông $\qty{100}{Hz}$ giữa $\qty{-1}{V}$ và $\qty{1}{V}$ qua một bộ lọc thông cao có tần số gãy $\qty{8}{Hz}$: các sườn giữ nguyên độ cao $\qty{2}{V}$, nhưng mỗi đoạn đỉnh phẳng bị sụt đi một phần tư biên độ.
:::

@fig:sig-square-filters(a) cho thấy ba tần số gãy. Với tần số gãy $\qty{10}{kHz}$, gấp mười lần tần số của sóng, thời gian tăng là $0{,}35/\qty{10}{kHz} = \qty{35}{\mu s}$, bằng một phần mười bốn nửa chu kì, và sóng vẫn trông vuông. Với tần số gãy bằng tần số của sóng, các góc bị bo tròn, nhưng khoảng dao động gần như trọn vẹn. Với tần số gãy $\qty{0.3}{kHz}$, thấp hơn thành phần cơ bản, tín hiệu ra không bao giờ đến gần mức nào trong hai mức: nó là một sóng nhỏ gồm những đường cong lên xuống quanh giá trị trung bình $\qty{0.5}{V}$, gần như một sóng tam giác. Giá trị trung bình luôn đi qua, vì hệ số khuếch đại ở $0$ Hz bằng 1.

Như vậy các hàm sin và các sườn nói cùng một điều bằng hai ngôn ngữ. Muốn một sóng vuông vẫn giữ được dạng vuông, bộ lọc phải cho qua các hoạ âm của nó đến khoảng hoạ âm thứ mười; xét theo thời gian, thời gian tăng của bộ lọc chỉ được chiếm một phần nhỏ của nửa chu kì. Cả hai cách đều dẫn tới một tần số gãy cỡ mười lần tần số của sóng.

## Sóng vuông qua bộ lọc thông cao: độ sụt

Bộ lọc thông cao ở @fig:sig-rc-filters(b) có đáp ứng bậc thang ngược lại. Khi tín hiệu vào nhảy một lượng $V_0$, tụ điện không thể đổi hiệu điện thế ngay lập tức, nên toàn bộ bước nhảy xuất hiện trên điện trở. Sau đó tụ điện được nạp, và tín hiệu ra giảm dần theo $V_0\,\mathrm{e}^{-t/RC}$. Các sườn đi qua trọn vẹn; thứ mà bộ lọc làm mất là phần phẳng ngay sau chúng.

Một sóng vuông giữa $-A$ và $+A$ đi qua một bộ lọc thông cao có tần số gãy $f_\mathrm{L} = 1/(2\pi RC)$ thấp hơn rất nhiều so với tần số $f$ của sóng thì giữ được các sườn, nhưng bị sụt dọc theo mỗi đoạn đỉnh phẳng. Trong một nửa chu kì, tín hiệu ra giảm theo thừa số $\mathrm{e}^{-T/(2RC)}$, gần bằng 1. Mỗi đoạn đỉnh bắt đầu ở gần $+A$, cao hơn $+A$ một nửa độ giảm, nên nó giảm khoảng $A\,T/(2RC)$, và tính theo phần của biên độ, độ sụt là
$$ \frac{\Delta V}{A} \approx \frac{T}{2RC} = \frac{\pi f_\mathrm{L}}{f} \qquad (f_\mathrm{L} \ll f) . $$ {#eq:sig-tilt}
Một bộ lọc thông cao có tần số gãy $\qty{8}{Hz}$ làm một sóng vuông $\qty{100}{Hz}$ sụt đi $\pi \times 8/100 = 0{,}25$ biên độ của nó, như ở @fig:sig-square-filters(b), và làm một sóng vuông $\qty{1}{kHz}$ sụt đi $0{,}025$. Các hàm sin cũng nói đúng như vậy. Độ sụt là chỗ mất mát ở những hàm sin thấp nhất, vốn nằm gần tần số gãy nhất: ở $\qty{100}{Hz}$, bộ lọc thông cao $\qty{8}{Hz}$ chỉ làm biên độ của thành phần cơ bản giảm $0{,}3$ phần trăm, nhưng nó xoay pha của thành phần cơ bản đi $\arctan(8/100) = 4{,}6^\circ$, và một thành phần cơ bản đã lệch nhịp với các hoạ âm cao hơn thì không còn cộng với chúng thành một đoạn đỉnh phẳng nữa.

Hai kết quả này tạo thành một cặp đúng cho mọi bộ lọc. Tần số gãy trên của một mạch lộ ra ở các sườn của sóng vuông, còn tần số gãy dưới lộ ra ở các đoạn đỉnh phẳng. Một máy hiện sóng đặt ở chế độ ghép AC sẽ đặt một bộ lọc thông cao trước đầu vào của nó, với tần số gãy vài héc, và một sóng vuông chậm xem trên đó bị sụt đúng theo cách này. Card âm thanh ở @sec:sig-sound-card cũng có một bộ lọc thông cao như vậy ở đầu vào, và chính độ sụt cho bạn tìm ra tần số gãy của nó.

::: check chk:sig-time-frequency
1. Một bộ khuếch đại cho qua từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$ mà không có đỉnh. Hãy ước lượng thời gian tăng của tín hiệu ra khi tín hiệu vào nhảy bậc.
2. Người ta đo được một đáp ứng bậc thang tăng từ 10 phần trăm đến 90 phần trăm trong $\qty{2.0}{\mu s}$. Hãy ước lượng tần số gãy trên của mạch.
3. Một sóng vuông $\qty{2}{kHz}$ từ $\qty{0}{V}$ đến $\qty{1}{V}$ đi vào một bộ lọc thông thấp RC có $RC = \qty{0.25}{ms}$. Tìm hiệu điện thế cao nhất và thấp nhất của tín hiệu ra ở trạng thái dừng.
4. Một sóng vuông $\qty{50}{Hz}$ đi qua một tụ ghép phải bị sụt ít hơn 2 phần trăm. Tần số gãy của bộ lọc thông cao phải nằm ở đâu?
:::
