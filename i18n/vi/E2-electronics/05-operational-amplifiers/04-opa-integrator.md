---
title: Mạch tích phân và mạch vi phân
source: content/E2-electronics/05-operational-amplifiers/04-opa-integrator.md
source_hash: "6387b311"
translator: agent
reviewed_by: ""
---

Đặt một tụ điện vào chỗ của điện trở hồi tiếp, và bộ khuếch đại thuật toán bắt đầu tính toán. Dòng điện đi vào tụ cộng dồn điện tích của nó, nên đầu ra giữ một tổng luỹ kế của đầu vào. Mục này dựng mạch tích phân ấy, tìm hiểu vì sao một mạch thật cứ trôi dần đi, và chặn sự trôi bằng thêm một điện trở. Sau đó mục này đảo mạch lại để lấy đạo hàm, và tìm hiểu vì sao việc ấy khó hơn.

Trong mục này, cũng như ở @fig:opa-single-supply, bộ khuếch đại thuật toán chạy bằng một nguồn $\qty{5}{V}$. Đầu vào không đảo của nó nằm ở mức chuẩn $V_\mathrm{ref} = \qty{2.5}{V}$, và mọi hiệu điện thế đều đo từ mức chuẩn ấy. Với hai nguồn, mức chuẩn sẽ là đất, và không có gì khác thay đổi.

## Tụ điện trong mạch hồi tiếp

::: figure fig:opa-integrator {fig=e2-05-integrator width=0.8}
Mạch tích phân đảo. Dòng điện vào $v_\mathrm{in}/R$ đi tiếp vào tụ $C$, vì đầu vào đảo không nhận dòng nào. Đầu vào không đảo nằm ở $V_\mathrm{ref}$. Điện trở $R_\mathrm{p}$ mắc song song với tụ, vẽ màu xám, chặn sự trôi của một bộ khuếch đại thuật toán thật. Với $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ và $R_\mathrm{p} = \qty{1}{MΩ}$, mạch tích phân được ở các tần số trên khoảng $\qty{16}{Hz}$.
:::

Tạm bỏ $R_\mathrm{p}$ trên @fig:opa-integrator. Hồi tiếp giữ đầu vào đảo ở $V_\mathrm{ref}$, như ở bộ khuếch đại đảo. Khi đó hiệu điện thế vào nằm trọn trên $R$, và dòng điện $v_\mathrm{in}/R$ chạy về phía đầu vào đảo. Đầu vào không nhận dòng điện, nên toàn bộ dòng này đi tiếp vào tụ.

::: derivation der:opa-integrator (Đầu ra của mạch tích phân) {lean="none: physics3-lean does not state the circuits of an op-amp yet; the integrator is asked for with the algebra of the ideal op-amp configurations"}
Một bản của tụ nối với đất ảo, bản kia nối với đầu ra, nên hiệu điện thế trên tụ là $-v_\mathrm{out}$. Điện tích của tụ tăng với tốc độ bằng dòng điện: $C\,\mathrm{d}(-v_\mathrm{out})/\mathrm{d}t = v_\mathrm{in}/R$. Lấy tích phân từ thời điểm $0$ tới $t$:
$$ v_\mathrm{out}(t) = v_\mathrm{out}(0) - \frac{1}{RC}\int_0^t v_\mathrm{in}(t')\,\mathrm{d}t' . $$ {#eq:opa-integrator}
Một đầu vào không đổi $V$ cho một đường dốc thẳng có độ dốc $-V/(RC)$.
:::

::: definition def:opa-integrator (Mạch tích phân)
**Mạch tích phân** là một bộ khuếch đại đảo có tụ $C$ ở chỗ của điện trở hồi tiếp. Đầu ra của nó thay đổi với tốc độ $-v_\mathrm{in}/(RC)$, trong đó $R$ là điện trở vào. Vậy đầu ra bằng trừ tích phân của đầu vào chia cho $RC$, cộng với giá trị ban đầu của nó.
:::

Tích $RC$ là một khoảng thời gian, và nó đặt thang đo. Với $R = \qty{10}{kΩ}$ và $C = \qty{100}{nF}$, $RC = \qty{1.0}{ms}$. Khi đó một đầu vào $\qty{1}{V}$ làm đầu ra dịch đi $\qty{1}{V}$ sau mỗi mili giây.

::: example ex:opa-slope (Một sóng vuông đi vào mạch tích phân)
*Bài toán.* Mạch tích phân ở @fig:opa-integrator có $R = \qty{10}{kΩ}$ và $C = \qty{100}{nF}$. Đầu vào của nó là một sóng vuông $\pm\qty{0.20}{V}$ quanh $V_\mathrm{ref}$, tần số $\qty{100}{Hz}$. Tìm độ dốc của đầu ra, và quãng mà đầu ra đi được trong mỗi nửa chu kì.

*Lời giải.* Theo @eq:opa-integrator, độ dốc là $\mp\qty{0.20}{V}/\qty{1.0}{ms} = \mp\qty{200}{V/s}$. Một nửa chu kì dài $\qty{5.0}{ms}$, nên đầu ra đi xuống $\qty{1.0}{V}$, rồi đi lên $\qty{1.0}{V}$. Đầu ra là một sóng tam giác $\qty{1.0}{V}$ từ đỉnh tới đỉnh.

*Kiểm tra.* Dòng điện là $\qty{0.20}{V}/\qty{10}{kΩ} = \qty{20}{\mu A}$. Trong $\qty{5.0}{ms}$ nó mang tới $\qty{100}{nC}$, và $\qty{100}{nC}/\qty{100}{nF} = \qty{1.0}{V}$. Với một nguồn, sóng tam giác đi từ $\qty{2.0}{V}$ tới $\qty{3.0}{V}$ khi nó nằm giữa quanh $V_\mathrm{ref}$, trong dải của MCP6002 với khoảng cách rộng.
:::

Với một hàm sin, cùng mạch ấy được hiểu theo cách khác. Tụ điện có tổng trở $1/(\mathrm{i}\omega C)$, thay chỗ cho $R_\mathrm{f}$ trong @eq:opa-inverting. Hệ số khuếch đại là $-1/(\mathrm{i}\omega RC)$. Độ lớn của nó, $1/(\omega RC)$, giảm mười lần sau mỗi đêcac của tần số, như bộ lọc thông thấp ở @sec:sig-bode trên tần số gãy. Nó bằng 1 tại $f = 1/(2\pi RC) = \qty{159}{Hz}$. Một hàm sin đi ra bị lệch một phần tư chu kì, vì tích phân của hàm sin là hàm côsin.

Điều này cũng giải thích sóng tam giác của @ex:opa-slope. Một sóng vuông chứa các hoạ âm bậc lẻ của @sec:sig-signals, với biên độ giảm theo $1/n$. Mạch tích phân chia mỗi hoạ âm cho tần số của nó, nên sóng tam giác có biên độ giảm theo $1/n^2$. Vì thế các góc của nó mềm hơn nhiều so với các góc của sóng vuông.

## Sự trôi

Một bộ khuếch đại thuật toán thật chỉ giữ hai đầu vào bằng nhau trong phạm vi điện áp lệch của nó. Điện áp lệch của @sec:opa-ideal giống như một hiệu điện thế nhỏ mắc nối tiếp với đầu vào không đảo, tới $\pm\qty{4.5}{mV}$ với MCP6002. Với mạch tích phân, đó là một đầu vào không đổi, và @eq:opa-integrator cộng dồn một đầu vào không đổi mãi mãi.

Với $RC = \qty{1.0}{ms}$, điện áp lệch $\qty{4.5}{mV}$ đẩy đầu ra đi với tốc độ $\qty{4.5}{V/s}$. Xuất phát từ $V_\mathrm{ref}$, đầu ra tới giới hạn cách nguồn $\qty{25}{mV}$ sau $\qty{2.475}{V}/(\qty{4.5}{V/s}) = \qty{0.55}{s}$. Nó nằm lại ở đó, và mạch tích phân hết hoạt động. Dòng phân cực của các đầu vào cũng gây ra điều tương tự, nhưng nó rất nhỏ: $\qty{1}{pA}$ nạp tụ $\qty{100}{nF}$ với tốc độ chỉ $\qty{10}{\mu V/s}$. Một nguồn tín hiệu có một phần không đổi nhỏ, chẳng hạn một sóng vuông lệch tâm một milivôn, cũng làm đầu ra trôi.

::: figure fig:opa-integrator-wave {fig=e2-05-integrator-wave width=1 interactive=opa-integrator}
Mạch tích phân của @ex:opa-slope. (a) Hai chu kì ở trạng thái ổn định, không có điện áp lệch: sóng vuông vào (ở trên, $\pm\qty{0.20}{V}$) và sóng tam giác ra (ở dưới, $\qty{1.0}{V}$ từ đỉnh tới đỉnh quanh $V_\mathrm{ref}$). Đầu ra giảm khi đầu vào dương. (b) Phần mà điện áp lệch xấu nhất của MCP6002, $\qty{4.5}{mV}$, thêm vào đầu ra trong $\qty{1}{s}$. Không có $R_\mathrm{p}$ (nét đứt), đầu ra dốc lên với tốc độ $\qty{4.5}{V/s}$ và dừng ở nguồn sau $\qty{0.55}{s}$. Với $R_\mathrm{p} = \qty{1}{MΩ}$ (nét liền), nó ổn định ở $\qty{0.45}{V}$, với hằng số thời gian $R_\mathrm{p}C = \qty{0.10}{s}$.
:::

Cách chữa là điện trở $R_\mathrm{p}$ mắc song song với tụ. Với một hiệu điện thế không đổi, tụ điện là một mạch hở, nên mạch trở thành một bộ khuếch đại đảo có hệ số khuếch đại $-R_\mathrm{p}/R$. Với điện áp lệch, nó là một bộ khuếch đại không đảo có hệ số khuếch đại $1 + R_\mathrm{p}/R$. Với $R_\mathrm{p} = \qty{1}{MΩ}$, con số ấy là 101, và $\qty{4.5}{mV}$ dịch đầu ra đi nhiều nhất $\qty{0.45}{V}$. Sóng tam giác của @ex:opa-slope vẫn nằm vừa, từ $\qty{2.45}{V}$ tới $\qty{3.45}{V}$ trong trường hợp xấu nhất.

Cái giá là một sai số nhỏ trong tích phân. Trên tần số gãy $f_\mathrm{p} = 1/(2\pi R_\mathrm{p}C) = \qty{1.6}{Hz}$, tụ mang phần lớn dòng điện, và mạch tích phân. Dưới tần số ấy điện trở chiếm ưu thế, và mạch là một bộ khuếch đại bình thường có hệ số khuếch đại $-100$. Xét theo thời gian, một phần dòng điện vào rò qua $R_\mathrm{p}$ thay vì nạp cho $C$. Ở các đỉnh của sóng tam giác trong @ex:opa-slope, đầu ra cách mức giữa của nó $\qty{0.50}{V}$, nên có $\qty{0.5}{\mu A}$ rò đi. Ở đó, đường dốc bị uốn đi $\qty{0.5}{\mu A}/\qty{20}{\mu A} = 2{,}5$ %.

Một lựa chọn tốt đặt $f_\mathrm{p}$ thấp hơn tần số thấp nhất cần tích phân từ mười lần trở lên. Một $R_\mathrm{p}$ lớn hơn tích phân tốt hơn, nhưng để điện áp lệch đẩy đầu ra đi xa hơn. Đôi khi chính tích phân của một đầu vào không đổi mới là điều cần đo. Khi đó một công tắc mắc song song với tụ xả hết điện tích lúc bắt đầu, và phép đo kết thúc trước khi sự trôi kịp lớn lên.

## Mạch vi phân

Đổi chỗ điện trở và tụ điện, và mạch lấy đạo hàm. Dòng điện vào giờ là $C\,\mathrm{d}v_\mathrm{in}/\mathrm{d}t$, và nó đi tiếp qua điện trở hồi tiếp $R$:
$$ v_\mathrm{out} = -RC\,\frac{\mathrm{d}v_\mathrm{in}}{\mathrm{d}t} . $$ {#eq:opa-differentiator}
Đưa vào sóng tam giác của @ex:opa-slope, với độ dốc $\pm\qty{200}{V/s}$, thì $RC = \qty{1.0}{ms}$ trả lại một sóng vuông $\mp\qty{0.20}{V}$.

::: definition def:opa-differentiator (Mạch vi phân)
**Mạch vi phân** là một bộ khuếch đại đảo có tụ $C$ ở chỗ của điện trở vào. Đầu ra của nó bằng $-RC$ nhân với tốc độ thay đổi của đầu vào, trong đó $R$ là điện trở hồi tiếp.
:::

Với một hàm sin, hệ số khuếch đại là $-\mathrm{i}\omega RC$, và độ lớn của nó tăng mười lần sau mỗi đêcac của tần số. Rắc rối nằm ở đó. Nhiễu và tiếng ù ở tần số cao đi ra còn lớn hơn tín hiệu. Với một bộ khuếch đại thuật toán lí tưởng, tiếng xì của một card âm thanh ở $\qty{20}{kHz}$ sẽ nhận hệ số khuếch đại $2\pi \times \qty{20}{kHz} \times \qty{1.0}{ms} = 126$. Tệ hơn, tụ điện ở đầu vào làm vòng hồi tiếp dao động ngân, thậm chí tự dao động, vì những lí do mà Chương 6 sẽ trình bày.

::: figure fig:opa-differentiator {fig=e2-05-differentiator width=1}
(a) Mạch vi phân, có một điện trở $R_\mathrm{s}$ mắc nối tiếp với tụ để chặn hệ số khuếch đại tăng mãi. (b) Độ lớn của hệ số khuếch đại theo tần số, trên thang logarit, với $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ và một bộ khuếch đại thuật toán lí tưởng. Mạch tích phân có $R_\mathrm{p} = \qty{1}{MΩ}$ (đường đi xuống) nằm phẳng ở 100 dưới $\qty{1.6}{Hz}$. Mạch vi phân có $R_\mathrm{s} = \qty{100}{Ω}$ (đường đi lên) nằm phẳng ở 100 trên $\qty{16}{kHz}$. Cả hai đi qua hệ số khuếch đại 1 tại $\qty{159}{Hz}$. Một MCP6002 thật hết hệ số khuếch đại trước, gần $\qty{12.6}{kHz}$ (@sec:opa-real).
:::

Cách chữa lại là một điện trở. Một điện trở $R_\mathrm{s}$ mắc nối tiếp với tụ, như trên @fig:opa-differentiator, chặn hệ số khuếch đại ở $R/R_\mathrm{s}$. Với $R_\mathrm{s} = \qty{100}{Ω}$, con số ấy là 100, đạt được trên $1/(2\pi R_\mathrm{s}C) = \qty{16}{kHz}$, nếu bộ khuếch đại thuật toán là lí tưởng. Một MCP6002 thật hết hệ số khuếch đại trước: hệ số khuếch đại vòng hở của nó chỉ còn 50 ở $\qty{20}{kHz}$, và đường đi lên gặp nó gần $\qty{12.6}{kHz}$, ở khoảng 80 (@sec:opa-real). Dưới khoảng $\qty{1.6}{kHz}$, mạch vẫn lấy đạo hàm với sai số trong vòng 1 %. Trên đồ thị Bode của @fig:opa-differentiator, hai mạch là ảnh gương của nhau. Trong thực tế, mạch tích phân phổ biến hơn nhiều. Tích phân làm nhiễu mờ đi, còn đạo hàm làm nhiễu lớn thêm.

::: check chk:opa-integrator
1. Một mạch tích phân có $R = \qty{47}{kΩ}$ và $C = \qty{1.0}{\mu F}$, không có $R_\mathrm{p}$. Một hiệu điện thế không đổi, cao hơn $V_\mathrm{ref}$ một lượng $\qty{0.50}{V}$, được đặt vào đầu vào. Tìm độ dốc của đầu ra, và thời gian để nó đi từ $V_\mathrm{ref}$ xuống tới mức cao hơn đất một lượng $\qty{25}{mV}$.
2. Tìm độ lớn hệ số khuếch đại của mạch tích phân ở @ex:opa-slope với một sóng sin $\qty{1}{kHz}$. Ở tần số nào nó bằng 1?
3. Cũng mạch tích phân ấy có $R_\mathrm{p} = \qty{1}{MΩ}$, và vi mạch của nó có điện áp lệch $\qty{2.0}{mV}$. Mức giữa của đầu ra dịch đi bao nhiêu?
4. Một mạch vi phân có $R = \qty{10}{kΩ}$, $C = \qty{100}{nF}$ và $R_\mathrm{s} = \qty{1.0}{kΩ}$. Hệ số khuếch đại lớn nhất của nó là bao nhiêu, và đạt được trên tần số nào?
:::
