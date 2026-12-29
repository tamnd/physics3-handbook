---
title: Bài tập
source: content/E2-electronics/06-feedback-and-stability/exercises.md
source_hash: "454ad8ca"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương. Khi bài toán cần đến MCP6002 hoặc BPW34, hãy dùng các con số trong bài. Bộ khuếch đại thuật toán có tích hệ số khuếch đại với dải thông $\qty{1}{MHz}$ và tốc độ biến thiên $\qty{0.6}{V/\mu s}$, còn điốt quang có điện dung $\qty{70}{pF}$. Với tiếng rú, hãy dùng @eq:fbk-howl với $f_\mathrm{s} = \qty{2.5}{kHz}$, $Q = 1{,}5$, $K = 1{,}05$ và $c = \qty{343}{m/s}$.

## Vòng hồi tiếp

::: exercise exr:fbk-spread {level=1 kind=computation}
Một khối thuận có $A = 2000$, nhưng từ linh kiện này sang linh kiện khác hệ số khuếch đại có thể cao hơn hoặc thấp hơn giá trị ấy 20 %. Khối hồi tiếp có $\beta_\mathrm{f} = 0{,}05$. (a) Tìm $L$ và $G$ với linh kiện danh định. (b) Tìm $G$ ở hai đầu của khoảng sai lệch. (c) $G$ dịch đi bao nhiêu phần về mỗi phía? Hãy so với @eq:fbk-desens, và giải thích vì sao phần giảm lớn hơn phần tăng.
:::

::: exercise exr:fbk-distortion {level=2 kind=computation}
Một tầng gây méo 5 % khi cho đầu ra lớn nhất. (a) Một vòng với $L = 99$ được khép quanh nó, và đầu vào được nâng lên để đầu ra như trước. Tìm độ méo. (b) Hệ số khuếch đại vòng bằng bao nhiêu thì độ méo giảm còn 0,01 %? (c) Vòng là một bộ khuếch đại có hệ số khuếch đại 10 làm từ MCP6002, có hệ số khuếch đại giảm theo $f_\mathrm{GBW}/f$. Vòng giữ được hệ số khuếch đại của câu (b) tới tần số nào? Điều đó nói gì về độ méo ở các âm cao của một bản nhạc?
:::

::: exercise exr:fbk-crossover-treble {level=2 kind=computation}
Cặp đẩy kéo trên @fig:fbk-crossover nhận một hàm sin biên độ $\qty{1.0}{V}$ ở $\qty{10}{kHz}$ thay cho $\qty{1}{kHz}$. Mỗi tranzito cần $\qty{0.6}{V}$ giữa cực gốc và cực phát. (a) Không có vòng, đầu ra chết trong bao lâu ở mỗi lần đi qua mức giữa? (b) Hệ số khuếch đại vòng ở $\qty{10}{kHz}$ là bao nhiêu? (c) Có vòng, bộ khuếch đại thuật toán cần ít nhất $\qty{2}{\mu s}$ để đưa đầu ra nhảy qua khoảng hở. Trong thời gian đó đầu vào dịch đi bao nhiêu, ở $\qty{1}{kHz}$ và ở $\qty{10}{kHz}$? Mô hình của @fig:fbk-crossover (b) cho thấy cú nhảy mất $\qty{7.6}{\mu s}$ ở $\qty{1}{kHz}$ và $\qty{2.6}{\mu s}$ ở $\qty{10}{kHz}$. Sai số ở mỗi tần số lớn bao nhiêu, và vì sao ở $\qty{10}{kHz}$ nó không lớn gấp mười? (d) Hai điốt đặt giữa hai cực gốc giữ mỗi tranzito ở ngưỡng dẫn. Vì sao điều đó giúp ích cho vòng?
:::

## Ổn định

::: exercise exr:fbk-margin-table {level=3 kind=derivation}
Hệ số khuếch đại vòng $L = (f_\mathrm{u}/\mathrm{i}f)/(1 + \mathrm{i}f/f_2)$ có hai cực. (a) Chứng minh rằng $\lvert L\rvert = 1$ tại $f^2 = \tfrac{1}{2}f_2^2\left(\sqrt{1 + 4f_\mathrm{u}^2/f_2^2} - 1\right)$. (b) Chứng minh rằng độ dự trữ pha là $\varphi_\mathrm{m} = 90^\circ - \arctan(f_\mathrm{x}/f_2)$. (c) Tìm $f_\mathrm{x}$ và $\varphi_\mathrm{m}$ với $f_2 = 4f_\mathrm{u}$ và $f_2 = f_\mathrm{u}$, rồi so với bảng ở @sec:fbk-stability. (d) Chứng minh rằng $f_\mathrm{x} \approx \sqrt{f_\mathrm{u}f_2}$ khi $f_2 \ll f_\mathrm{u}$, và $f_\mathrm{x} \approx f_\mathrm{u}$ khi $f_2 \gg f_\mathrm{u}$.
:::

::: exercise exr:fbk-peak {level=2 kind=derivation}
(a) Tại $f_\mathrm{x}$, hệ số khuếch đại vòng là $L = \mathrm{e}^{\mathrm{i}(\varphi_\mathrm{m} - 180^\circ)}$. Chứng minh rằng $\lvert 1 + L\rvert = 2\sin(\varphi_\mathrm{m}/2)$, và suy ra @eq:fbk-peak từ $G = (1/\beta_\mathrm{f})\,L/(1 + L)$. (b) Tìm độ lớn của hệ số khuếch đại vòng kín tại $f_\mathrm{x}$, tính theo bội số của $1/\beta_\mathrm{f}$, với độ dự trữ $30^\circ$. (c) Độ dự trữ bằng bao nhiêu thì hệ số khuếch đại tại $f_\mathrm{x}$ vượt $1/\beta_\mathrm{f}$ nhiều nhất 10 %?
:::

::: exercise exr:fbk-tia-bright {level=2 kind=computation}
Với ánh sáng mạnh, Chương 5 đề xuất $R_\mathrm{f} = \qty{62}{kΩ}$ trong bộ khuếch đại điốt quang, vẫn với BPW34 đó. (a) Khi không có tụ điện mắc song song với $R_\mathrm{f}$, hãy tìm cực thứ hai $f_\mathrm{p}$, tần số cắt, độ dự trữ pha, $Q$ và độ vọt lố của một bước nhảy. Vòng này tốt hơn hay kém hơn vòng của @ex:fbk-tia? (b) Tìm $C_\mathrm{f}$ theo @eq:fbk-cf, và dải thông tín hiệu mà nó cho. (c) Giá trị E12 gần nhất ở phía trên là $\qty{15}{pF}$. Một mô hình của vòng cho nó độ dự trữ $60^\circ$. Dải thông của nó là bao nhiêu?
:::

## Mạch dao động

::: exercise exr:fbk-wien-a {level=1 kind=computation}
Một mạch dao động cầu Wien phải cho nốt La chuẩn, $\qty{440}{Hz}$, với hai tụ điện $\qty{10}{nF}$. (a) Tìm $R$. (b) Các giá trị E12 gần đó là $\qty{33}{kΩ}$ và $\qty{39}{kΩ}$, và dãy E24 có thêm $\qty{36}{kΩ}$. Tìm tần số với mỗi giá trị. (c) Bộ khuếch đại có $R_\mathrm{g} = \qty{10}{kΩ}$. $R_\mathrm{f}$ nào cho $K = 3{,}1$?
:::

::: exercise exr:fbk-wien-start {level=2 kind=computation}
Mạch dao động trên @fig:fbk-wien khởi động từ $\qty{1}{\mu V}$ nhiễu. (a) Với $K = 3{,}1$, tìm $\sigma$ và thời gian để đạt $\qty{1}{V}$. (b) Cũng vậy với $K = 3{,}01$. (c) $R_\mathrm{f} = \qty{20}{kΩ}$ và $R_\mathrm{g} = \qty{10}{kΩ}$ là các điện trở sai số 1 %. $K$ nằm giữa những giới hạn nào? Mọi mạch dao động như thế có khởi động được không? Vì sao một bóng đèn hay một cặp điốt giải quyết được cả hai vấn đề cùng lúc?
:::

::: exercise exr:fbk-ladder {level=3 kind=derivation}
Hãy dẫn ra tỉ số của @ex:fbk-phase-shift. Đánh số các nút của thang là 1, 2 và 3 kể từ bộ khuếch đại thuật toán, sao cho $v_3$ là hiệu điện thế trên điện trở thứ ba. Viết $Z = 1/(\mathrm{i}\omega C) = -\mathrm{i}xR$ với $x = 1/(\omega RC)$. (a) Bắt đầu từ cuối: điện trở thứ ba mang dòng $i_3 = v_3/R$. Chứng minh rằng $v_2 = v_3(1 - \mathrm{i}x)$, và điện trở thứ hai thêm vào dòng $v_2/R$. (b) Tiếp tục như thế tới đầu ra của bộ khuếch đại thuật toán, và chứng minh rằng $v_\mathrm{out}/v_3 = 1 - 5x^2 - \mathrm{i}(6x - x^3)$. (c) Kiểm tra kết quả tại $x = 0$, và giải thích vì sao nó phải đúng ở đó. (d) Pha bằng $-180^\circ$ ở tần số nào, và phần đầu ra tới được điện trở thứ ba ở đó là bao nhiêu?
:::

::: exercise exr:fbk-howl-closer {level=2 kind=context}
Micrô ở phần mở đầu đứng cách loa $\qty{0.80}{m}$. Gần đỉnh của dải thông, pha của @eq:fbk-howl là một số nguyên vòng ở 2171, 2567 và $\qty{2969}{Hz}$. (a) Tìm thời gian trễ của vòng, và so khoảng cách giữa các cao độ này với $1/\tau$. (b) Tìm $\lvert L\rvert$ ở mỗi cao độ. Cao độ nào rú, và nó cần bao nhiêu lượt để lớn lên $\mathrm{e}$ lần? (c) Một kĩ sư âm thanh đặt một bộ lọc chặn hẹp ở cao độ đó. Cao độ nào thế chỗ, và nó cần thời gian gấp bao nhiêu lần để lớn lên $\mathrm{e}$ lần? (d) $K$ phải giảm tới giá trị nào để chặn mọi tiếng rú ở khoảng cách này?
:::

## Hai ngưỡng

::: exercise exr:fbk-schmitt-design {level=1 kind=computation}
Một cảm biến ánh sáng cho một hiệu điện thế biến đổi chậm quanh $\qty{2.5}{V}$, với nhiễu $\qty{30}{mV}$ hiệu dụng. Nó cấp cho một trigơ Schmitt như trên @fig:fbk-schmitt, dùng MCP6002 ở $\qty{5.0}{V}$ với $V_\mathrm{ref} = \qty{2.5}{V}$. Khoảng hở cần bằng $\qty{0.30}{V}$, gấp mười lần nhiễu. (a) Tìm $\beta_\mathrm{f}$. (b) Với $R_1 = \qty{10}{kΩ}$, tìm $R_2$, rồi chọn giá trị gần nhất của dãy E12. (c) Tìm hai ngưỡng và khoảng hở với giá trị đó.
:::

::: exercise exr:fbk-relaxation-duty {level=2 kind=computation}
Mạch dao động tích thoát của @ex:fbk-relaxation bị lắp nhầm với mức tham chiếu ở $\qty{2.0}{V}$ thay vì $\qty{2.5}{V}$. (a) Tìm hai ngưỡng. (b) Tìm thời gian đầu ra ở mức cao và thời gian đầu ra ở mức thấp, tính theo bội số của $RC$. (c) Tìm tần số, và phần của mỗi chu kì mà đầu ra ở mức cao. Vì sao @eq:fbk-relaxation không còn đúng?
:::

::: exercise exr:fbk-hc14-spread {level=2 kind=computation}
Một cổng của 74HC14 ở $\qty{4.5}{V}$ làm thành một mạch dao động với $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$. (a) Tìm tần số của nó với các ngưỡng điển hình. (b) Tìm tần số cao nhất và thấp nhất mà các giới hạn trong @sec:fbk-schmitt cho phép. (c) Một người thiết kế muốn có $\qty{12}{kHz}$ với sai lệch dưới 5 % từ mọi vi mạch. Một biến trở tinh chỉnh có làm được không? Một mạch 555 cho gì thay vào đó?
:::

## Mạch định thời 555

::: exercise exr:fbk-555-blink {level=1 kind=computation}
Một mạch 555 ở $\qty{9}{V}$ cần làm một đèn LED nhấp nháy, sáng khoảng $\qty{0.3}{s}$ và tắt khoảng $\qty{0.2}{s}$, với một tụ hóa $\qty{10}{\mu F}$. (a) Tìm $R_\mathrm{B}$ và $R_\mathrm{A}$, rồi chọn các giá trị gần nhất của dãy E12. (b) Tìm các thời gian và tần số với những giá trị đó. (c) Tụ điện chính xác tới $\pm 20$ %. Tần số có thể nằm trong khoảng nào?
:::

::: exercise exr:fbk-555-diode {level=2 kind=derivation}
Một điốt, chẳng hạn 1N4148, được mắc ngang $R_\mathrm{B}$ trên @fig:fbk-555-blocks, anôt ở chân 7 và catôt ở chân 2 và chân 6. (a) Giải thích vì sao giờ đây tụ điện nạp qua $R_\mathrm{A}$ và điốt, còn chỉ phóng qua $R_\mathrm{B}$. Bỏ qua sụt áp trên điốt, chứng minh rằng $R_\mathrm{A} = R_\mathrm{B}$ làm đầu ra cao trong một nửa mỗi chu kì. (b) Điốt sụt $\qty{0.6}{V}$, và nguồn là $\qty{9}{V}$. Tìm $t_\mathrm{H}$ theo bội số của $R_\mathrm{A}C$. (c) Với $R_\mathrm{B} = \qty{6.8}{kΩ}$, giá trị $R_\mathrm{A}$ nào làm hai thời gian bằng nhau? Bỏ qua khóa xả.
:::

::: exercise exr:fbk-555-control {level=3 kind=derivation}
Một hiệu điện thế $V_\mathrm{c}$ đặt vào chân điều khiển của 555 thay cho ngưỡng trên, và ngưỡng dưới trở thành $V_\mathrm{c}/2$. (a) Chứng minh rằng $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln[(V_\mathrm{CC} - V_\mathrm{c}/2)/(V_\mathrm{CC} - V_\mathrm{c})]$, và $t_\mathrm{L}$ không đổi. (b) Tìm $f$ cho mạch dao động của @ex:fbk-555 ở $\qty{9}{V}$ với $V_\mathrm{c} = \qty{4}{V}$, $\qty{6}{V}$ và $\qty{7}{V}$. (c) Một sóng tam giác chậm đặt vào chân điều khiển làm cao độ lên xuống. Cách này được dùng ở đâu? Vì sao tần số không còn giữ nguyên khi nguồn thay đổi?
:::

## Bài thực hành

::: exercise exr:fbk-lab-electrolytic {level=2 kind=context}
Trong @lab:fbk-555, một bạn đọc nhận được $\qty{81.5}{Hz}$ với tụ hóa, và đồng hồ đọc tụ đó là $\qty{1.21}{\mu F}$. Lấy $R_\mathrm{A} + R_\mathrm{B} = \qty{7.786}{kΩ}$ và $t_\mathrm{L}/t_\mathrm{H} = 0{,}904$ từ bản ghi mẫu. (a) $\qty{81.5}{Hz}$ có nằm trong khoảng mà dung sai của tụ cho phép không? (b) Tìm $C$ từ tần số. Nó có khớp với đồng hồ không? (c) Các đoạn phẳng của bản ghi nghiêng 26 % trong $t_\mathrm{H}$. Vì sao điều đó không làm thay đổi các thời gian đọc ở các sườn?
:::
