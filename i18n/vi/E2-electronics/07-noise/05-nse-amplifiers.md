---
title: Nhiễu của một bộ khuếch đại
source: content/E2-electronics/07-noise/05-nse-amplifiers.md
source_hash: "725ff2dd"
translator: agent
reviewed_by: ""
---

Một điện trở ở đầu vào của một bộ khuếch đại tạo ra nhiễu của @sec:nse-johnson. Bộ khuếch đại còn thêm nhiễu của chính nó, từ các tranzito của tầng vào. Một bảng dữ liệu mô tả nhiễu ấy bằng hai con số. Mục này chỉ ra cách dùng chúng. Chúng cho biết một bộ khuếch đại hợp với nguồn nào, và nó làm hỏng tỉ số tín hiệu trên nhiễu của nguồn ấy bao nhiêu. Con số sau cùng có tên riêng, hệ số nhiễu.

## Hai nguồn ở đầu vào

::: figure fig:nse-amp-model {fig=e2-07-amp-model width=1}
(a) Mô hình nhiễu của một bộ khuếch đại: một bộ khuếch đại không nhiễu với một nhiễu hiệu điện thế $e_\mathrm{n}$ nối tiếp với đầu vào và một nhiễu dòng điện $i_\mathrm{n}$ từ đầu vào xuống đất. Một nguồn có điện trở $R_\mathrm{s}$ cấp tín hiệu cho nó, kèm nhiễu Johnson của chính nguồn. (b) Một tầng không đảo với $R_\mathrm{f} = \qty{100}{kΩ}$ và $R_\mathrm{g} = \qty{1}{kΩ}$. Về nhiễu, hai điện trở tác dụng như một điện trở $\qty{990}{Ω}$ nối tiếp với đầu vào.
:::

Một bộ khuếch đại thật được vẽ như một bộ khuếch đại lí tưởng có hai nguồn nhiễu ở đầu vào, như trên @fig:nse-amp-model (a). Nguồn hiệu điện thế $e_\mathrm{n}$ nằm nối tiếp với đầu vào. Nguồn dòng $i_\mathrm{n}$ chạy từ đầu vào xuống đất, qua điện trở mà nguồn có. Cả hai đều trắng trên phần lớn dải. Bảng dữ liệu cho căn của chúng, bằng $\mathrm{nV/Hz^{1/2}}$ với hiệu điện thế và bằng $\mathrm{pA/Hz^{1/2}}$ hoặc $\mathrm{fA/Hz^{1/2}}$ với dòng điện.

Với một nguồn có điện trở $R_\mathrm{s}$ ở đầu vào, ba nhiễu độc lập cộng theo căn bậc hai của tổng bình phương:
$$ S_V = e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 + 4k_\mathrm{B}TR_\mathrm{s} . $$ {#eq:nse-amp-total}
Số hạng thứ nhất không phụ thuộc vào nguồn. Số hạng thứ hai tăng theo $R_\mathrm{s}^2$, còn nhiễu Johnson của nguồn tăng theo $R_\mathrm{s}$. Đây là tổng của @exr:nse-budget, nay với các con số của những vi mạch thật.

OPA2134 của @sec:opa-real có $e_\mathrm{n} = \qty{8}{nV/Hz^{1/2}}$ và $i_\mathrm{n} = \qty{3}{fA/Hz^{1/2}}$ ở $\qty{1}{kHz}$ [@ti2024opa2134]. Các đầu vào của nó là tranzito hiệu ứng trường, gần như không lấy dòng điện, nên nhiễu dòng điện của nó rất nhỏ. NE5534A là một bộ khuếch đại thuật toán cũ hơn cho âm thanh, có tranzito lưỡng cực ở các đầu vào. Nó có $e_\mathrm{n} = \qty{3.5}{nV/Hz^{1/2}}$ và $i_\mathrm{n} = \qty{0.4}{pA/Hz^{1/2}}$ [@ti2014ne5534]. Nhiễu dòng ấy từ đâu ra? Mỗi đầu vào lấy một dòng bazơ cỡ $\qty{500}{nA}$, một dòng điện tích đi qua một lớp chuyển tiếp. Nhiễu bắn của nó là $\sqrt{2e \times \qty{500}{nA}} = \qty{0.40}{pA/Hz^{1/2}}$, đúng con số của bảng dữ liệu.

::: figure fig:nse-amp-density {fig=e2-07-amp-density width=0.8}
Nhiễu hiệu điện thế $e_\mathrm{n}$ của OPA2134 theo tần số, trên thang logarit. Các chấm được đọc bằng mắt từ đường cong của bảng dữ liệu [@ti2024opa2134]. Đường liền là @eq:nse-flicker với nền trắng $\qty{8}{nV/Hz^{1/2}}$ và tần số gãy $\qty{90}{Hz}$. Dải tô đậm, từ $\qty{400}{Hz}$ tới $\qty{1.6}{kHz}$, là dải của các bài thực hành của chương này.
:::

Các tranzito của một bộ khuếch đại thuật toán cũng có nhiễu $1/f$. @fig:nse-amp-density cho thấy nhiễu hiệu điện thế của OPA2134 theo tần số. Nó phẳng ở khoảng $\qty{8}{nV/Hz^{1/2}}$ trên $\qty{1}{kHz}$, và đi lên dưới khoảng $\qty{100}{Hz}$. Một tần số gãy $\qty{90}{Hz}$ trong @eq:nse-flicker khớp với đường cong của bảng dữ liệu. Các bài thực hành của chương này đo từ $\qty{400}{Hz}$ trở lên, cao hơn hẳn tần số gãy ấy.

## Điện trở nguồn tốt nhất

::: figure fig:nse-amp-rs {fig=e2-07-amp-rs width=1}
Nhiễu ở đầu vào theo điện trở nguồn, trên thang logarit, ở $\qty{20}{°C}$ và $\qty{1}{kHz}$. (a) OPA2134. (b) NE5534A. Mỗi hình cho thấy nhiễu hiệu điện thế $e_\mathrm{n}$ (phẳng), nhiễu dòng điện $i_\mathrm{n}R_\mathrm{s}$ (độ dốc 1), nhiễu Johnson của nguồn (độ dốc một nửa, nét đứt) và tổng của chúng (nét đậm). Ở chỗ tổng nằm trên đường nét đứt, bộ khuếch đại thêm rất ít vào nguồn của nó.
:::

@fig:nse-amp-rs vẽ ba số hạng của @eq:nse-amp-total theo $R_\mathrm{s}$. Ở $R_\mathrm{s}$ nhỏ, nhiễu hiệu điện thế thắng, và ở $R_\mathrm{s}$ lớn, nhiễu dòng điện thắng. Ở giữa, nhiễu Johnson của nguồn có thể lớn nhất trong ba số hạng. Với OPA2134, điều đó đúng từ $\qty{4}{kΩ}$ tới $\qty{1.8}{GΩ}$. Với NE5534A, nó chỉ đúng từ $\qty{760}{Ω}$ tới $\qty{100}{kΩ}$.

Vi mạch nào ít nhiễu hơn? Điều đó tùy vào nguồn. Dưới $\qty{18}{kΩ}$, NE5534A cho tổng nhiễu nhỏ hơn, và trên mức ấy thì OPA2134 cho nhiễu nhỏ hơn. Một micrô điện động $\qty{200}{Ω}$ cần vi mạch có đầu vào lưỡng cực. Một nguồn cỡ megaôm, như một đầu thu áp điện, cần vi mạch có đầu vào hiệu ứng trường.

Tỉ số $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$ là điện trở nguồn mà ở đó hai nhiễu của bộ khuếch đại bằng nhau. Nó bằng $\qty{2.7}{MΩ}$ với OPA2134 và $\qty{8.75}{kΩ}$ với NE5534A. Hệ số nhiễu cho thấy đó là nguồn tốt nhất cho mỗi vi mạch.

## Hệ số nhiễu

Bộ khuếch đại làm tỉ số tín hiệu trên nhiễu của nguồn kém đi bao nhiêu? Nguồn mang theo nhiễu Johnson của chính nó, và một bộ khuếch đại lí tưởng sẽ không thêm gì vào đó. Hệ số nhiễu so sánh nhiễu đi ra với nhiễu đã đi vào.

::: definition def:nse-noise-figure (Hệ số nhiễu)
*Thừa số nhiễu* $F$ của một bộ khuếch đại được cấp tín hiệu bởi một nguồn $R_\mathrm{s}$ là tỉ số của tổng nhiễu ở đầu vào của nó với nhiễu Johnson của riêng nguồn, cả hai tính theo bình phương trung bình, khi nguồn ở nhiệt độ chuẩn $T_0 = \qty{290}{K}$:
$$ F = 1 + \frac{e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2}{4k_\mathrm{B}T_0R_\mathrm{s}} . $$ {#eq:nse-noise-figure}
**Hệ số nhiễu** là thừa số nhiễu tính bằng đêxiben, $\mathrm{NF} = 10\log_{10}F$.
:::

Tín hiệu và nhiễu của nguồn cùng đi qua bộ khuếch đại. Vậy $F$ cũng là tỉ số của tỉ số tín hiệu trên nhiễu của nguồn với tỉ số ấy ở đầu ra, theo bình phương trung bình. Một bộ khuếch đại lí tưởng có $F = 1$, tức 0 dB. Một hệ số nhiễu 3 dB nghĩa là bộ khuếch đại thêm vào lượng nhiễu bằng lượng nhiễu nguồn có. Nhiệt độ $\qty{290}{K}$ là một quy ước của các kĩ sư vô tuyến, để hệ số nhiễu của các hãng khác nhau so sánh được với nhau.

Với một vi mạch cho trước, $F$ phụ thuộc vào nguồn qua $e_\mathrm{n}^2/R_\mathrm{s} + i_\mathrm{n}^2R_\mathrm{s}$. Phần thứ nhất giảm khi $R_\mathrm{s}$ tăng, còn phần thứ hai tăng. Tổng của chúng nhỏ nhất ở chỗ hai phần bằng nhau, tại $R_\mathrm{s} = e_\mathrm{n}/i_\mathrm{n}$. Ở đó
$$ F_\mathrm{min} = 1 + \frac{e_\mathrm{n}i_\mathrm{n}}{2k_\mathrm{B}T_0} \quad \text{tại} \quad R_\mathrm{opt} = \frac{e_\mathrm{n}}{i_\mathrm{n}} . $$ {#eq:nse-ropt}
Với OPA2134, $F_\mathrm{min} = 1{,}003$, tức 0,013 dB, ở $\qty{2.7}{MΩ}$. Với NE5534A, $F_\mathrm{min} = 1{,}175$, tức 0,70 dB, ở $\qty{8.75}{kΩ}$. Tích $e_\mathrm{n}i_\mathrm{n}$ cho biết một vi mạch có thể ít nhiễu tới mức nào khi ở điều kiện tốt nhất. Tỉ số $e_\mathrm{n}/i_\mathrm{n}$ cho biết nó hợp với nguồn nào.

::: figure fig:nse-amp-nf {fig=e2-07-amp-nf width=1}
Hệ số nhiễu của OPA2134 và của NE5534A theo điện trở nguồn, ở $\qty{1}{kHz}$, từ @eq:nse-noise-figure. Mỗi đường cong có giá trị nhỏ nhất tại $R_\mathrm{opt} = e_\mathrm{n}/i_\mathrm{n}$: 0,70 dB ở $\qty{8.75}{kΩ}$ với NE5534A, và 0,013 dB ở $\qty{2.7}{MΩ}$ với OPA2134. Chấm tròn đánh dấu OPA2134 với $\qty{10}{kΩ}$, ở 1,46 dB, trường hợp của @ex:nse-noise-figure.
:::

::: example ex:nse-noise-figure (Hệ số nhiễu của OPA2134 với một nguồn 10 kΩ)
*Bài toán.* Một OPA2134 khuếch đại tín hiệu của một nguồn $\qty{10}{kΩ}$. Tìm hệ số nhiễu của nó ở $\qty{1}{kHz}$, và so sánh với hệ số nhiễu của NE5534A.

*Lời giải.* Nhiễu Johnson của nguồn ở $T_0$ là
$$ 4k_\mathrm{B}T_0R_\mathrm{s} = 4 \times \qty{1.381e-23}{J/K} \times \qty{290}{K} \times \qty{10}{kΩ} = \qty{1.602e-16}{V^2/Hz} , $$
có căn là $\qty{12.66}{nV/Hz^{1/2}}$. Nhiễu dòng cho $i_\mathrm{n}R_\mathrm{s} = \qty{3}{fA/Hz^{1/2}} \times \qty{10}{kΩ} = \qty{0.03}{nV/Hz^{1/2}}$, quá nhỏ để tính đến. Vậy @eq:nse-noise-figure cho
$$ F = 1 + \frac{8^2}{12.66^2} = 1 + \frac{64}{160.2} = 1.40 , $$
và $\mathrm{NF} = 10\log_{10}1{,}40 = 1{,}46$ dB. Với NE5534A, $e_\mathrm{n}^2 + i_\mathrm{n}^2R_\mathrm{s}^2 = 12{,}25 + 16{,}0 = 28{,}3$ theo đơn vị $\mathrm{nV^2/Hz}$. Vậy $F = 1{,}18$ và $\mathrm{NF} = 0{,}71$ dB. Với một nguồn $\qty{10}{kΩ}$, vi mạch lưỡng cực là vi mạch ít nhiễu hơn, như @fig:nse-amp-nf cho thấy.

*Kiểm tra.* Bảng dữ liệu của NE5534A cho hệ số nhiễu trung bình 0,9 dB với một nguồn $\qty{5}{kΩ}$, trên dải từ $\qty{10}{Hz}$ tới $\qty{20}{kHz}$ [@ti2014ne5534]. @eq:nse-noise-figure cho 0,80 dB ở $\qty{1}{kHz}$ với $\qty{5}{kΩ}$. Giá trị trung bình trên cả dải cao hơn một chút, vì nhiễu của vi mạch tăng ở tần số thấp.
:::

## Các điện trở quanh bộ khuếch đại

Nguồn không phải là điện trở duy nhất ở đầu vào. Trong tầng không đảo của @fig:nse-amp-model (b), mạch chia của $R_\mathrm{f}$ và $R_\mathrm{g}$ cũng tạo ra nhiễu. Hãy quy nhiễu của mỗi điện trở về đầu vào, bằng cách chia cho hệ số khuếch đại. Khi đó hai điện trở cùng cho nhiễu Johnson của $R_\mathrm{g}$ và $R_\mathrm{f}$ mắc song song, như thể một điện trở $R_\mathrm{f}R_\mathrm{g}/(R_\mathrm{f} + R_\mathrm{g})$ nằm nối tiếp với đầu vào (@exr:nse-feedback-noise).

Với $R_\mathrm{f} = \qty{100}{kΩ}$ và $R_\mathrm{g} = \qty{1}{kΩ}$, giá trị song song là $\qty{990}{Ω}$. Nó thêm $\qty{4.0}{nV/Hz^{1/2}}$, và tầng tác dụng như một bộ khuếch đại có $\qty{8.9}{nV/Hz^{1/2}}$ ở đầu vào. Với $\qty{1}{MΩ}$ và $\qty{10}{kΩ}$, hệ số khuếch đại vẫn như cũ, 101. Nhưng khi đó các điện trở thêm $\qty{12.7}{nV/Hz^{1/2}}$, và tầng cho $\qty{15.0}{nV/Hz^{1/2}}$. Quy tắc là giữ giá trị song song nhỏ hơn hẳn $e_\mathrm{n}^2/(4k_\mathrm{B}T)$, cỡ $\qty{4}{kΩ}$ với OPA2134.

## Các tầng nối tiếp nhau

Một hệ số khuếch đại 1000 thường được dựng từ hai tầng. Tầng nào quyết định nhiễu? Quy nhiễu của tầng thứ hai về đầu vào, và nó bị chia cho hệ số khuếch đại của tầng thứ nhất. Với tầng thứ nhất có hệ số khuếch đại 101, một OPA2134 thứ hai thêm $\qty{8}{nV/Hz^{1/2}}/101 = \qty{0.08}{nV/Hz^{1/2}}$ ở đầu vào. Con số ấy làm $\qty{8.9}{nV/Hz^{1/2}}$ của tầng thứ nhất thay đổi chưa tới một phần vạn.

Năm 1944, Harald Friis phát biểu điều này theo thừa số nhiễu [@friis1944]. Với hai tầng, $F = F_1 + (F_2 - 1)/G_1$, trong đó $G_1$ là hệ số khuếch đại công suất của tầng thứ nhất. Vậy tầng thứ nhất nên mang hệ số khuếch đại, và nó nên là tầng ít nhiễu. Bộ khuếch đại của mục sau theo quy tắc ấy.

::: check chk:nse-amplifiers
1. Một OPA2134 có một nguồn $\qty{100}{kΩ}$ ở $\qty{20}{°C}$. Tìm tổng mật độ nhiễu ở đầu vào của nó, và phần của bộ khuếch đại trong bình phương trung bình.
2. Điện trở nguồn nào hợp nhất với NE5534A, và ở đó nó cho hệ số nhiễu bao nhiêu?
3. Một bộ khuếch đại có hệ số nhiễu 3 dB với nguồn của nó. Tỉ số tín hiệu trên nhiễu ở đầu ra của nó so với tỉ số ấy của nguồn thế nào, theo bình phương trung bình?
:::
