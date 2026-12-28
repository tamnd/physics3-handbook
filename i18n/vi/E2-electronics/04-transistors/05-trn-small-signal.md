---
title: Hệ số khuếch đại với tín hiệu nhỏ
source: content/E2-electronics/04-transistors/05-trn-small-signal.md
source_hash: "a476b423"
translator: agent
reviewed_by: ""
---

Tầng đã phân cực trên @fig:trn-bias mang $\qty{0.88}{mA}$, và cực góp của nó ở $\qty{4.9}{V}$. Một tín hiệu vài milivôn ở cực gốc đẩy dòng điện lên xuống một chút quanh điểm ấy. Định luật của tranzito là một hàm mũ, không phải một đường thẳng. Thế nhưng với những bước đủ nhỏ, đường cong trơn nào trông cũng thẳng, như với điốt ở @sec:dio-shockley. Mục này thay tranzito bằng đường thẳng ấy, một mô hình nhỏ gồm hai phần. Từ mô hình này ta tìm được hệ số khuếch đại của tầng, điện trở vào và điện trở ra của nó, và các tụ điện cho tín hiệu đi vào và đi ra.

## Hỗ dẫn

Dòng điện cực góp tuân theo @eq:trn-ic, $I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}}$. Độ dốc của nó theo $V_\mathrm{BE}$ bằng chính dòng điện chia cho $V_\mathrm{T}$:
$$ g_\mathrm{m} = \frac{\mathrm{d}I_\mathrm{C}}{\mathrm{d}V_\mathrm{BE}} = \frac{I_\mathrm{C}}{V_\mathrm{T}} . $$ {#eq:trn-gm}

::: definition def:trn-gm (Hỗ dẫn)
**Hỗ dẫn** $g_\mathrm{m}$ của một tranzito tại điểm làm việc là độ thay đổi của dòng điện ra ứng với mỗi đơn vị thay đổi của hiệu điện thế vào, khi các thay đổi là nhỏ. Với tranzito lưỡng cực trong vùng tích cực, $g_\mathrm{m} = I_\mathrm{C}/V_\mathrm{T}$. Đơn vị của nó là simen, tức ampe trên vôn.
:::

Ở $\qty{0.88}{mA}$ và $\qty{25}{°C}$, $g_\mathrm{m} = \qty{0.88}{mA}/\qty{25.7}{mV} = \qty{34}{mS}$. Cực gốc tăng thêm một milivôn thì cực góp có thêm $\qty{34}{\mu A}$. Kết quả này đúng với mọi tranzito lưỡng cực, lớn hay nhỏ, của bất kì hãng nào. Nó chỉ phụ thuộc vào dòng điện và nhiệt độ, không phụ thuộc vào $I_\mathrm{S}$ hay $\beta$. Một tranzito ở $\qty{1}{mA}$ luôn có $g_\mathrm{m} = \qty{39}{mS}$ ở $\qty{25}{°C}$.

Cực gốc thấy gì? Một thay đổi $i_\mathrm{c}$ của dòng điện cực góp đi kèm một thay đổi $i_\mathrm{b} = i_\mathrm{c}/\beta$ của dòng điện cực gốc. Nhìn từ cực gốc, lớp chuyển tiếp khi đó là một điện trở $r_\pi = v_\mathrm{be}/i_\mathrm{b} = \beta/g_\mathrm{m}$. Với $\beta = 150$, điện trở ấy bằng $\qty{4.4}{kΩ}$. Phía cực góp cũng có một điện trở. Hiệu ứng Early trên @fig:trn-output làm các đường đặc trưng nghiêng, và độ nghiêng ấy là một điện trở $r_\mathrm{o} \approx (V_\mathrm{A} + V_\mathrm{CE})/I_\mathrm{C}$. Với hiệu điện thế Early $\qty{120}{V}$, nó bằng $\qty{140}{kΩ}$, lớn so với các điện trở khác của tầng.

::: figure fig:trn-model {fig=e2-04-model width=0.7}
Mô hình tín hiệu nhỏ của tranzito lưỡng cực tại điểm làm việc. Giữa cực gốc và cực phát là một điện trở $r_\pi = \beta/g_\mathrm{m}$. Từ cực góp tới cực phát là một nguồn dòng $g_\mathrm{m}v_\mathrm{be}$ do hiệu điện thế của cực gốc điều khiển, với điện trở ra $r_\mathrm{o}$ mắc song song. Với tầng trên @fig:trn-bias, $g_\mathrm{m} = \qty{34}{mS}$, $r_\pi = \qty{4.4}{kΩ}$ và $r_\mathrm{o} = \qty{140}{kΩ}$.
:::

@fig:trn-model ghép ba phần lại với nhau. Chữ thường chỉ các thay đổi nhỏ quanh điểm làm việc, như $v_\mathrm{be}$ và $i_\mathrm{c}$. Mô hình là tuyến tính, nên các công cụ của Chương 1 đều dùng được: các định luật Kirchhoff, định lí Thévenin, nguyên lí chồng chất. Mô hình đúng khi $v_\mathrm{be}$ còn nhỏ so với $V_\mathrm{T}$. Mục sau tìm xem "nhỏ" nghĩa là bao nhiêu, tính bằng con số.

## Hệ số khuếch đại của tầng

::: figure fig:trn-amp {fig=e2-04-amp width=0.8}
Tầng trên @fig:trn-bias được biến thành bộ khuếch đại. Một tụ điện $\qty{10}{\mu F}$ ghép nguồn vào cực gốc, và một tụ $\qty{10}{\mu F}$ khác ghép cực góp ra tải. Một tụ điện $\qty{470}{\mu F}$ mắc song song với điện trở cực phát nối cực phát xuống đất đối với tín hiệu. Các hiệu điện thế không đổi vẫn như trên @fig:trn-bias.
:::

@fig:trn-amp thêm ba tụ điện vào tầng đã phân cực. Tụ ghép cho tín hiệu đi qua nhưng chặn các hiệu điện thế không đổi. Nhờ vậy nguồn không làm lệch phân cực, và tải không thấy $\qty{4.9}{V}$ của cực góp. Tụ thoát mắc song song với $R_\mathrm{E}$ nối cực phát xuống đất đối với tín hiệu, và để dòng điện không đổi như cũ.

Đối với tín hiệu, mỗi tụ điện là một dây nối tắt, và cục pin cũng vậy, vì hiệu điện thế của nó không đổi. Khi đó cực gốc thấy $R_1$ và $R_2$ mắc song song, cả hai xuống đất. Cực góp thấy $R_\mathrm{C}$ xuống đất. Mô hình trên @fig:trn-model cho $i_\mathrm{c} = g_\mathrm{m}v_\mathrm{in}$, và tranzito hút dòng điện này qua $R_\mathrm{C}$ mắc song song với $r_\mathrm{o}$. Hiệu điện thế cực góp khi đó giảm một lượng $i_\mathrm{c}(R_\mathrm{C} \parallel r_\mathrm{o})$, nên hệ số khuếch đại của tầng là
$$ A = \frac{v_\mathrm{out}}{v_\mathrm{in}} = -g_\mathrm{m}(R_\mathrm{C} \parallel r_\mathrm{o}) \approx -g_\mathrm{m}R_\mathrm{C} . $$ {#eq:trn-gain}
Dấu trừ cho biết đầu ra bị lộn ngược: dòng điện lớn hơn thì cực góp thấp hơn. Với tầng trên @fig:trn-amp, $A = -\qty{34.1}{mS} \times \qty{4.55}{kΩ} = -155$, tức $\qty{43.8}{dB}$. Một tín hiệu $\qty{5}{mV}$ từ micrô trở thành $\qty{0.78}{V}$.

Hệ số khuếch đại 155 từ đâu mà có? $g_\mathrm{m}R_\mathrm{C} = I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T}$ là sụt áp không đổi trên điện trở cực góp, tính theo đơn vị $V_\mathrm{T}$. Ở đây nó bằng $\qty{4.1}{V}/\qty{25.7}{mV} = 160$. Muốn hệ số khuếch đại lớn hơn thì cần sụt áp lớn hơn, và nguồn $\qty{9}{V}$ giới hạn nó ở vài trăm.

Nguồn và tải thấy hai điện trở. Điện trở vào là $R_1 \parallel R_2 \parallel r_\pi = \qty{2.9}{kΩ}$, và một nguồn có điện trở Thévenin riêng sẽ mất một phần tín hiệu trên điện trở ấy. Đầu ra là một nguồn Thévenin có điện trở $R_\mathrm{C} \parallel r_\mathrm{o} = \qty{4.5}{kΩ}$. Một tải $\qty{10}{kΩ}$ mắc song song hạ hệ số khuếch đại xuống $-g_\mathrm{m}(R_\mathrm{C} \parallel r_\mathrm{o} \parallel R_\mathrm{L}) = -107$.

::: example ex:trn-corners (Các tần số gãy thấp của bộ khuếch đại)
*Bài toán.* Mỗi tụ điện trên @fig:trn-amp tạo một bộ lọc thông cao. Tìm ba tần số gãy, với nguồn có điện trở không đáng kể và tải $\qty{10}{kΩ}$.

*Lời giải.* Tụ vào làm việc với điện trở vào $\qty{2.87}{kΩ}$, cho tần số gãy $1/(2\pi \times \qty{2.87}{kΩ} \times \qty{10}{\mu F}) = \qty{5.5}{Hz}$. Tụ ra làm việc với $\qty{4.5}{kΩ}$ và $\qty{10}{kΩ}$ mắc nối tiếp, cho tần số gãy $\qty{1.1}{Hz}$. Tụ thoát thấy cực phát, và đó là một điện trở nhỏ. Khi cực gốc được giữ cố định, một thay đổi $v_\mathrm{e}$ ở cực phát làm dòng điện đổi $g_\mathrm{m}v_\mathrm{e}$, nên cực phát trông như một điện trở $1/g_\mathrm{m} = \qty{29}{Ω}$. Mắc song song với $R_\mathrm{E}$, nó bằng $\qty{28.5}{Ω}$, và tần số gãy là $1/(2\pi \times \qty{28.5}{Ω} \times \qty{470}{\mu F}) = \qty{12}{Hz}$.

*Kiểm tra.* Tụ thoát quyết định nốt trầm nhất mà bộ khuếch đại còn cho qua với hệ số khuếch đại đầy đủ. Nếu thay bằng $\qty{100}{\mu F}$, tần số gãy sẽ là $\qty{56}{Hz}$, và các nốt trầm của giọng nói sẽ bị giảm hệ số khuếch đại. Vì thế tụ thoát là tụ lớn nhất trong ba tụ.
:::

## Hệ số khuếch đại từ hai điện trở

Bỏ tụ thoát đi. Cực phát khi đó đi theo tín hiệu, và chỉ một phần tín hiệu vào tới được lớp chuyển tiếp. Dòng điện qua $R_\mathrm{E}$ xấp xỉ $i_\mathrm{c}$, nên $v_\mathrm{in} = v_\mathrm{be} + i_\mathrm{c}R_\mathrm{E} = i_\mathrm{c}(1/g_\mathrm{m} + R_\mathrm{E})$. Hệ số khuếch đại trở thành
$$ A = -\frac{R_\mathrm{C}}{R_\mathrm{E} + 1/g_\mathrm{m}} . $$ {#eq:trn-degen}
Với tầng trên @fig:trn-amp khi bỏ tụ thoát, $A = -\qty{4.7}{kΩ}/(\qty{1.0}{kΩ} + \qty{29}{Ω}) = -4{,}6$.

::: definition def:trn-degeneration (Hồi tiếp âm ở cực phát)
**Hồi tiếp âm ở cực phát** là một điện trở ở cực phát của tranzito mà tín hiệu cũng thấy. Khi điện trở ấy lớn so với $1/g_\mathrm{m}$, hệ số khuếch đại của tầng tiến tới $-R_\mathrm{C}/R_\mathrm{E}$, một tỉ số của hai điện trở, không còn phụ thuộc vào $\beta$, vào dòng điện hay vào nhiệt độ.
:::

Vì sao lại bỏ đi phần lớn hệ số khuếch đại? Hệ số khuếch đại 4,6 là nhỏ, nhưng đáng tin cậy. Khi $R_\mathrm{E}$ lớn so với $1/g_\mathrm{m}$, hệ số khuếch đại hầu như không phụ thuộc vào $g_\mathrm{m}$, nên cũng hầu như không phụ thuộc vào dòng điện hay nhiệt độ. Điện trở vào cũng tăng lên. Lúc này cực gốc thấy $r_\pi + (\beta + 1)R_\mathrm{E} = \qty{155}{kΩ}$, và khi mắc song song với cầu chia áp, điện trở vào bằng $\qty{7.8}{kΩ}$. Người thiết kế cần hệ số khuếch đại lớn hơn thì chia điện trở cực phát làm hai. Chỉ một phần được nối thoát, còn phần kia quyết định hệ số khuếch đại. Một điện trở $\qty{100}{Ω}$ không nối thoát nằm trên một điện trở $\qty{820}{Ω}$ có nối thoát cho khoảng $-\qty{4.7}{kΩ}/\qty{127}{Ω} = -37$, và bài thực hành của chương lắp đúng tầng ấy. Hệ số khuếch đại do các điện trở quyết định thay cho tranzito chính là ý tưởng của bộ khuếch đại thuật toán ở Chương 5, được thực hiện bằng hồi tiếp.

::: check chk:trn-small-signal
1. Tìm $g_\mathrm{m}$ và $r_\pi$ của một 2N3904 có $\beta = 200$ ở $\qty{0.10}{mA}$ và ở $\qty{10}{mA}$, tại $\qty{25}{°C}$.
2. Tăng gấp đôi $R_\mathrm{C}$ trên @fig:trn-amp mà giữ nguyên dòng điện. Hệ số khuếch đại và hiệu điện thế không đổi của cực góp sẽ ra sao? Vì sao không thể tăng mãi như thế?
3. Trên @fig:trn-amp, cục pin là một dây nối tắt đối với tín hiệu. Vì sao? Điều đó cho biết gì về một cục pin có điện trở trong lớn?
4. Bỏ tụ thoát đi. Khi $\beta$ đổi từ 100 lên 300, hệ số khuếch đại đổi bao nhiêu lần?
:::
