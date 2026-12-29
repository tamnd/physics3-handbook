---
title: Mô tả nhiễu
source: content/E2-electronics/07-noise/01-nse-describing.md
source_hash: "d5408b6a"
translator: agent
reviewed_by: ""
---

Một hình sin có thể viết ra một lần cho mãi mãi: biên độ, tần số và pha của nó cho biết mọi giá trị về sau. Nhiễu thì không. Giá trị tiếp theo của hiệu điện thế trong @fig:nse-opening không do các giá trị trước nó quyết định. Cái giữ nguyên từ giây này sang giây khác là các giá trị trung bình của nó: nó lớn cỡ nào, và công suất của nó trải ra trên các tần số ra sao. Mục này cho các từ và các con số để nói về cả hai.

## Một vết nhiễu

::: figure fig:nse-trace {fig=e2-07-trace width=1}
(a) $\qty{5}{ms}$ đầu ra của @fig:nse-opening, lấy mẫu 48 000 lần mỗi giây: một nhiễu $\qty{18}{mV}$ hiệu dụng quanh giá trị trung bình bằng không. Các đường nét đứt đánh dấu $\pm\sigma$ và $\pm 3\sigma$. (b) Biểu đồ tần số của một bản ghi $\qty{2}{s}$, gồm 96 000 mẫu, cùng đường cong hình chuông có cùng giá trị hiệu dụng. Trong số các mẫu, 68 % nằm trong khoảng $\pm\sigma$ và 99,7 % nằm trong khoảng $\pm 3\sigma$.
:::

@fig:nse-trace (a) cho thấy vài mili giây của nhiễu. Hiệu điện thế dao động lên xuống không theo khuôn mẫu nào, và giá trị trung bình của nó bằng không. Tụ ghép của card âm thanh loại bỏ mọi phần không đổi (@sec:sig-sound-card). Vì vậy số đo hữu ích cho độ lớn của nó là giá trị hiệu dụng, căn bậc hai của giá trị trung bình của $v^2$:
$$ v_\mathrm{rms} = \sqrt{\overline{v^2}} = \sigma . $$ {#eq:nse-rms}
Với một hiệu điện thế có giá trị trung bình bằng không, giá trị hiệu dụng là độ lệch chuẩn $\sigma$ của các mẫu. Bình phương trung bình $\overline{v^2}$ là công suất mà hiệu điện thế ấy cấp cho một điện trở $\qty{1}{Ω}$.

Biểu đồ tần số trên @fig:nse-trace (b) có dạng một quả chuông. Nhiễu của một điện trở là tổng của rất nhiều cú đẩy nhỏ do từng electron, mỗi cú không phụ thuộc vào các cú khác. Tổng của nhiều phần nhỏ độc lập luôn cho dạng ấy, phân bố chuẩn, đường cong hình chuông của các phép đo lặp lại ở F2. Vì vậy 68 % số mẫu nằm trong khoảng $\pm\sigma$, 95 % trong khoảng $\pm 2\sigma$, và 99,7 % trong khoảng $\pm 3\sigma$.

Trên màn hình một máy hiện sóng, nhiễu như thế trông cao cỡ nào? Vết trông cao khoảng $6\sigma$ từ đỉnh tới đáy, vì các dao động lớn hơn thì hiếm. Một nhiễu $\qty{18}{mV}$ hiệu dụng trông như một dải cao khoảng $\qty{110}{mV}$. Quy tắc cũng dùng được theo chiều ngược lại: một vết nhiễu cao khoảng $\qty{60}{mV}$ có giá trị hiệu dụng gần $\qty{10}{mV}$. Đây là một quy tắc thô, vì nhìn lâu hơn sẽ thấy những đỉnh hiếm hơn và lớn hơn.

## Cộng các nhiễu

Một mạch có nhiều nguồn nhiễu: mỗi điện trở, mỗi tranzito, tiếng ù từ dây điện. Tổng của chúng là bao nhiêu? Lấy hai hiệu điện thế nhiễu $v_1$ và $v_2$ mắc nối tiếp. Tổng của chúng có bình phương trung bình
$$ \overline{(v_1 + v_2)^2} = \overline{v_1^2} + \overline{v_2^2} + 2\,\overline{v_1 v_2} . $$
Mọi thứ phụ thuộc vào số hạng cuối.

::: derivation der:nse-quadrature (Các nhiễu độc lập cộng theo căn bậc hai của tổng bình phương) {lean="none: physics3-lean does not state the variance of a sum of independent noises yet; it is asked for"}
Cho $v_1$ và $v_2$ đến từ hai nguồn riêng, để cái này không phụ thuộc vào cái kia, và mỗi cái có giá trị trung bình bằng không. Với các đại lượng độc lập, giá trị trung bình của một tích bằng tích các giá trị trung bình, ở đây là không nhân không. Vậy $\overline{v_1 v_2} = 0$, và các bình phương trung bình cộng lại:
$$ \overline{v^2} = \overline{v_1^2} + \overline{v_2^2} , \qquad v_\mathrm{rms} = \sqrt{v_{1,\mathrm{rms}}^2 + v_{2,\mathrm{rms}}^2} . $$ {#eq:nse-quadrature}
Với nhiều nguồn hơn, bình phương trung bình của tất cả các nguồn cộng lại. Các giá trị hiệu dụng cộng như các cạnh của một tam giác vuông, tức là *cộng bình phương*: tổng là căn bậc hai của tổng các bình phương.
:::

Các nhiễu $\qty{3}{\mu V}$ và $\qty{4}{\mu V}$ hiệu dụng cho $\qty{5}{\mu V}$, không phải $\qty{7}{\mu V}$. Các nhiễu $\qty{10}{\mu V}$ và $\qty{3}{\mu V}$ cho $\qty{10.4}{\mu V}$: nhiễu nhỏ hơn chỉ thêm 4 %. Vì vậy nguồn lớn nhất quyết định nhiễu của một mạch, và các nguồn nhỏ hơn hầu như không đáng kể. Giảm một nửa một nguồn bằng một phần ba nguồn lớn nhất hầu như không được gì. Hãy xử lí nguồn lớn nhất trước. Hình động ở @fig:nse-quadrature cho bạn thử điều này.

::: figure fig:nse-quadrature {fig=e2-07-quadrature width=1 interactive=nse-quadrature}
(a) Hai nhiễu độc lập, $\qty{3}{\mu V}$ và $\qty{4}{\mu V}$ hiệu dụng, và tổng của chúng, $\qty{5}{\mu V}$ hiệu dụng. (b) Các giá trị hiệu dụng là các cạnh của một tam giác vuông: tổng là cạnh huyền. Trong hình động, bạn đặt hai giá trị hiệu dụng và phần của nhiễu thứ hai là bản sao của nhiễu thứ nhất.
:::

Quy tắc này sai với các nguồn không độc lập. Tiếng ù mà hai dây thu từ cùng một cáp điện lưới làm cả hai dây cùng dao động. Khi đó $\overline{v_1 v_2}$ khác không, và hai tiếng ù bằng nhau cộng lại thành gấp đôi giá trị hiệu dụng, không phải gấp $\sqrt{2}$ lần. Một nhiễu và một bản sao y hệt của nó cộng như các hiệu điện thế thông thường. Hai nhiễu từ hai điện trở riêng thì cộng bình phương.

## Mật độ phổ

Một nhiễu chứa đồng thời các hình sin ở mọi tần số, với pha thay đổi ngẫu nhiên. Một bộ lọc cho qua một dải tần thì cho qua một phần của nhiễu. Dải rộng hơn cho qua nhiều hơn. Vì vậy độ lớn của một nhiễu phụ thuộc vào dải mà bạn đo nó, và một giá trị hiệu dụng không kèm dải tần thì ít ý nghĩa.

Lối ra là cho bình phương trung bình trên mỗi héc của dải. Lấy một dải hẹp $\Delta f$ quanh tần số $f$. Nếu nhiễu trong dải ấy có bình phương trung bình $\overline{v^2}$, thì
$$ S_V = \frac{\overline{v^2}}{\Delta f} . $$ {#eq:nse-density}

::: definition def:nse-density (Mật độ phổ nhiễu)
**Mật độ phổ nhiễu** $S_V(f)$ của một hiệu điện thế là bình phương trung bình của nó trên mỗi héc của một dải hẹp quanh tần số $f$, tính bằng $\mathrm{V^2/Hz}$. Căn bậc hai của nó, $\sqrt{S_V}$, tính bằng $\mathrm{V}/\sqrt{\mathrm{Hz}}$, là giá trị hiệu dụng trong một dải $\qty{1}{Hz}$. Với một dòng điện, đó là $S_I$, tính bằng $\mathrm{A^2/Hz}$.
:::

Bảng dữ liệu và sách này ghi căn bậc hai $\sqrt{S_V}$, và đơn vị lạ của nó đến từ phép khai căn. Bình phương trung bình của các dải riêng biệt cộng lại theo @eq:nse-quadrature, vì các hình sin trong chúng độc lập với nhau. Vì vậy bình phương trung bình tăng tỉ lệ với dải, và giá trị hiệu dụng tăng theo căn bậc hai của dải. Một bảng dữ liệu ghi $\qty{8}{nV/\sqrt{Hz}}$ có nghĩa là $\qty{8}{nV}$ hiệu dụng trong một dải $\qty{1}{Hz}$, và $\qty{800}{nV}$ trong $\qty{10}{kHz}$.

::: definition def:nse-white (Nhiễu trắng)
Một **nhiễu trắng** có cùng một mật độ phổ ở mọi tần số đáng quan tâm. Trong một dải $\Delta f$, giá trị hiệu dụng của nó là $\sqrt{S_V\,\Delta f}$.
:::

Cái tên đến từ ánh sáng, nơi mọi màu gộp lại cho màu trắng. Nhiễu của một điện trở là trắng từ những tần số thấp nhất cho tới xa hơn mọi mạch trong sách này. Lấy một mật độ $\qty{12.7}{nV/\sqrt{Hz}}$. Trong một dải $\qty{1}{Hz}$, giá trị hiệu dụng là $\qty{12.7}{nV}$. Trong dải nghe được, rộng $\qty{20}{kHz}$, nó là $\qty{1.80}{\mu V}$. Một dải rộng gấp mười nghìn lần làm nhiễu tăng một trăm lần.

## Băng thông nhiễu

Một bộ lọc thật không có bờ sắc nét. Bộ lọc thông thấp RC ở @sec:sig-frequency-response cho qua một nửa công suất ở tần số gãy, và vẫn cho qua một ít ở xa phía trên. Vậy dải nào được đưa vào $\sqrt{S_V\,\Delta f}$? Câu trả lời là độ rộng của một dải lí tưởng có cùng đỉnh và cho qua cùng một bình phương trung bình.

::: figure fig:nse-bandwidth {fig=e2-07-bandwidth width=1}
Hệ số khuếch đại công suất $|H|^2$ của một bộ lọc thông thấp RC với $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$, trên thang tần số tuyến tính. Tần số gãy của nó ở $f_\mathrm{c} = \qty{1.59}{kHz}$. Một dải lí tưởng cùng độ cao, kết thúc ở $(\pi/2)f_\mathrm{c} = \qty{2.50}{kHz}$ (nét đứt), có cùng diện tích bên dưới, nên cho qua cùng một nhiễu trắng.
:::

::: definition def:nse-bandwidth (Băng thông nhiễu)
**Băng thông nhiễu** $B_\mathrm{n}$ của một bộ lọc là độ rộng của một dải lí tưởng, có hệ số khuếch đại bằng đỉnh của bộ lọc, cho qua cùng một bình phương trung bình của nhiễu trắng:
$$ B_\mathrm{n} = \frac{1}{|H_\mathrm{max}|^2}\int_0^\infty |H(f)|^2\,\mathrm{d}f . $$ {#eq:nse-bandwidth}
:::

Với bộ lọc thông thấp RC, $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)$ và đỉnh bằng 1. Tích phân là $f_\mathrm{c}\arctan(f/f_\mathrm{c})$ lấy tới vô cùng, tức là $f_\mathrm{c}\,\pi/2$. Vậy
$$ B_\mathrm{n} = \frac{\pi}{2}\,f_\mathrm{c} = \frac{1}{4RC} . $$ {#eq:nse-rc-bandwidth}
@fig:nse-bandwidth cho thấy điều đó với $\qty{10}{kΩ}$ và $\qty{10}{nF}$: tần số gãy là $\qty{1.59}{kHz}$, và băng thông nhiễu là $\qty{2.50}{kHz}$. Phần đuôi phía trên tần số gãy cho qua lượng nhiễu bằng phần dải bị thiếu phía dưới nó. Một bộ lọc có sườn dốc hơn có băng thông nhiễu gần tần số gãy của nó hơn.

## Tín hiệu và nhiễu

Một phép đo tốt khi tín hiệu của nó nổi cao hẳn trên nhiễu. Tỉ số các công suất của chúng cho biết cao hơn bao nhiêu.

::: definition def:nse-snr (Tỉ số tín hiệu trên nhiễu)
**Tỉ số tín hiệu trên nhiễu** là bình phương trung bình của một tín hiệu chia cho bình phương trung bình của nhiễu trong cùng một dải, $\mathrm{SNR} = v_\mathrm{s,rms}^2/v_\mathrm{n,rms}^2$. Tính bằng đêxiben, nó là $10\log_{10}\mathrm{SNR}$.
:::

Một tỉ số bằng 1, hay $\qty{0}{dB}$, là khoảng mức mà một tín hiệu vẫn còn tìm thấy được. Vì vậy tín hiệu nhỏ nhất bạn đo được cỡ nhiễu trong dải của bạn. Dải tần là đòn bẩy, vì nhiễu giảm theo $\sqrt{\Delta f}$ còn một hình sin giữ nguyên độ lớn trong mọi dải chứa tần số của nó.

::: example ex:nse-snr (Một hình sin nhỏ trong nhiễu của một điện trở)
*Bài toán.* Một cảm biến có điện trở $\qty{10}{kΩ}$ cho một hình sin biên độ $\qty{1.0}{\mu V}$ ở $\qty{1}{kHz}$. Điện trở của nó có nhiễu trắng $\qty{12.7}{nV/\sqrt{Hz}}$. Tìm tỉ số tín hiệu trên nhiễu trong một dải $\qty{20}{kHz}$ và trong một dải $\qty{10}{Hz}$ quanh $\qty{1}{kHz}$.

*Lời giải.* Hình sin có giá trị hiệu dụng $\qty{1.0}{\mu V}/\sqrt{2} = \qty{0.707}{\mu V}$. Trong $\qty{20}{kHz}$, nhiễu là $\qty{12.7}{nV/\sqrt{Hz}} \times \sqrt{\qty{20000}{Hz}} = \qty{1.80}{\mu V}$, nên
$$ \mathrm{SNR} = \left(\frac{0.707}{1.80}\right)^2 = 0.154 , $$
tức $-8{,}1$ dB. Hình sin chìm trong nhiễu. Trong $\qty{10}{Hz}$, nhiễu là $\qty{40.2}{nV}$, và tỉ số là $(0{,}707/0{,}0402)^2 = 309$, tức $+24{,}9$ dB.

*Kiểm tra.* Dải hẹp đi 2000 lần, nên tỉ số các công suất tăng 2000 lần: $0{,}154 \times 2000 = 309$. Tuy vậy, một dải hẹp tốn thời gian. Một bộ lọc $\qty{10}{Hz}$ cần khoảng một phần mười giây để ổn định, và đầu ra của nó phải được lấy trung bình trong vài giây.
:::

## Phổ trên máy tính

Một card âm thanh có thể ghi nhiễu trong vài giây, và một chương trình biến bản ghi thành một mật độ phổ. Nó cắt bản ghi thành các đoạn, tìm phổ của mỗi đoạn bằng phép biến đổi Fourier nhanh ở math3:C6, và bình phương các độ lớn. Một đoạn $\qty{0.1}{s}$ chứa 4800 mẫu và cho các khoảng tần số rộng $\qty{10}{Hz}$.

::: figure fig:nse-welch {fig=e2-07-welch width=1 interactive=nse-averaging}
Mật độ phổ của một nhiễu trắng $\qty{12.7}{nV/\sqrt{Hz}}$, tìm từ một bản ghi mô phỏng theo các đoạn $\qty{0.1}{s}$, với các khoảng tần số $\qty{10}{Hz}$. (a) Một đoạn: các giá trị tản mát cỡ chính độ lớn của chúng. (b) Trung bình của 20 đoạn, một bản ghi $\qty{2}{s}$: độ tản mát giảm còn khoảng 22 %. (c) Trung bình của 400 đoạn: khoảng 5 %. Đường nét đứt là mật độ thật. Trong hình động, bạn đặt số đoạn và độ dài của chúng.
:::

Phổ của một đoạn tốt đến đâu? @fig:nse-welch (a) cho thấy nó kém: mỗi khoảng tần số của một nhiễu tản mát cỡ chính độ lớn của nó, dù đoạn dài bao nhiêu. Một đoạn dài hơn cho các khoảng tần số hẹp hơn, chứ không ổn định hơn. Điều giúp ích là lấy trung bình phổ của nhiều đoạn. Độ tản mát của trung bình $M$ đoạn giảm theo $1/\sqrt{M}$: 22 % với 20 đoạn và 5 % với 400 đoạn. Đó là phương pháp Welch, và mọi chương trình hiển thị phổ nhiễu đều dùng nó. Bài thực hành của chương này tìm hằng số Boltzmann từ một trung bình như thế.

::: check chk:nse-describing
1. Một nhiễu trông cao khoảng $\qty{30}{mV}$ trên một máy hiện sóng. Ước lượng giá trị hiệu dụng của nó.
2. Ba nhiễu độc lập $\qty{2}{\mu V}$, $\qty{3}{\mu V}$ và $\qty{6}{\mu V}$ hiệu dụng cộng lại. Tìm tổng. Nếu bỏ nguồn $\qty{6}{\mu V}$ thì tổng là bao nhiêu?
3. Một nhiễu trắng $\qty{20}{nV/\sqrt{Hz}}$ đi qua một bộ lọc thông thấp RC có tần số gãy ở $\qty{1}{kHz}$. Tìm nhiễu hiệu dụng ở đầu ra.
:::
