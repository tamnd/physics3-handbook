---
title: Tóm tắt
source: content/E2-electronics/05-operational-amplifiers/summary.md
source_hash: "91fe10ac"
translator: agent
reviewed_by: ""
---

- Một bộ khuếch đại thuật toán nhân hiệu của hiệu điện thế ở hai đầu vào với hệ số khuếch đại vòng hở $A_0$, và hầu như không nhận dòng điện nào ở các đầu vào. Với MCP6002, $A_0$ điển hình là $398\,000$ (112 dB) và ít nhất là $25\,100$ (88 dB), chênh nhau 16 lần giữa các chiếc.
- Không có hồi tiếp, đầu ra chạy tới một thanh ray nguồn chỉ vì một chênh lệch nhỏ nhất. Trên nguồn $\qty{5}{V}$, đầu ra có thể đi từ $\qty{0.025}{V}$ tới $\qty{4.975}{V}$, nên đầu ra chỉ nằm giữa hai thanh ray khi hai đầu vào chênh nhau dưới $\qty{12}{\mu V}$ với chiếc điển hình, hay $\qty{0.20}{mV}$ với chiếc kém nhất. Điện áp lệch tới $\qty{4.5}{mV}$ che mất vị trí của cửa sổ ấy.
- Hồi tiếp âm đưa một phần $\beta_\mathrm{f}$ của đầu ra về đầu vào đảo. Khi đó hệ số khuếch đại vòng kín là $A_0/(1 + A_0\beta_\mathrm{f})$, tiến tới $1/\beta_\mathrm{f}$ khi $A_0$ lớn dần. Với $\beta_\mathrm{f} = 1/11$, hệ số khuếch đại là 10,9997 với chiếc điển hình và 10,995 với chiếc kém nhất. Hệ số khuếch đại do hai điện trở quyết định, không phải do vi mạch. Điện áp lệch, tới $\qty{4.5}{mV}$, cộng thêm tới $\qty{50}{mV}$ vào đầu ra của bộ khuếch đại này, như nhau với mọi đầu vào, và không làm thay đổi hệ số khuếch đại.
- Khi có hồi tiếp âm, và đầu ra còn nằm trong dải của nó, hai quy tắc vàng được nghiệm đúng. Hai đầu vào ở cùng một hiệu điện thế, trong phạm vi điện áp lệch. Không có dòng điện đi vào các đầu vào. Cả hai đều sai khi đầu ra bị kẹt ở một thanh ray.
- Khi đầu vào không đảo nối đất, hồi tiếp giữ đầu vào đảo ở không vôn: một đất ảo. Các dòng điện có thể chạy vào nút đó, nhưng không dòng nào đi vào bộ khuếch đại thuật toán.
- Bộ khuếch đại đảo có hệ số khuếch đại $-R_\mathrm{f}/R_\mathrm{in}$ và điện trở vào $R_\mathrm{in}$. Bộ khuếch đại không đảo có hệ số khuếch đại $1 + R_\mathrm{f}/R_\mathrm{g}$ và điện trở vào khoảng $\qty{1e13}{Ω}$.
- Bộ lặp điện áp có hệ số khuếch đại 1. Nó hầu như không lấy dòng điện của nguồn tín hiệu và cấp dòng cho tải từ nguồn nuôi. Nó giữ một cầu chia áp $\qty{100}{kΩ}$ ở $\qty{2.50}{V}$, trong khi một tải $\qty{10}{kΩ}$ không có bộ lặp sẽ kéo cầu xuống $\qty{0.42}{V}$.
- Bộ khuếch đại cộng cộng các dòng điện của các đầu vào tại đất ảo: $v_\mathrm{out} = -R_\mathrm{f}(v_1/R_1 + v_2/R_2)$. Các đầu vào không làm tải lẫn nhau.
- Bộ khuếch đại hiệu cho $(R_2/R_1)(v_2 - v_1)$ và loại bỏ hiệu điện thế chung của hai đầu vào. Với bốn điện trở bằng nhau sai số 1 %, nó để lọt tới 0,02 của hiệu điện thế chung, tức $\qty{50}{mV}$ với một cầu ở $\qty{2.5}{V}$.
- Trên một nguồn đơn $\qty{5}{V}$, một nguồn chuẩn bằng nửa nguồn nuôi, $\qty{2.5}{V}$, thay chỗ cho đất, và các tụ ghép tách nó khỏi nguồn tín hiệu và tải. Khi đó đầu ra có thể dao động $\qty{2.475}{V}$ về mỗi phía. Một bộ khuếch đại đảo có hệ số khuếch đại $-10$ bị xén đỉnh khi đầu vào vượt quá $\qty{0.25}{V}$.
- Một điện trở đứng riêng biến dòng điện của điốt quang thành một hiệu điện thế kém. Hiệu điện thế của nó đặt lớp chuyển tiếp vào chiều thuận, và lớp này giữ lại phần lớn dòng điện. Với $\qty{1}{MΩ}$, dòng $\qty{1.0}{\mu A}$ chỉ tạo ra $\qty{0.24}{V}$.
- Bộ khuếch đại xuyên trở giữ điốt quang ở không vôn và cho toàn bộ dòng điện của nó đi qua $R_\mathrm{f}$, nên $v_\mathrm{out} = IR_\mathrm{f}$. Với $\qty{1}{MΩ}$, nó cho mỗi micrôampe một vôn, tới $\qty{66}{lx}$ ánh đèn, với bước $\qty{0.065}{lx}$ trên bộ chuyển đổi của bo Arduino. Với $\qty{62}{kΩ}$, một giá trị của dãy E24, nó đạt tới $\qty{1}{klx}$ với bước khoảng $\qty{1}{lx}$.
- Sai số của bộ khuếch đại xuyên trở là điện áp lệch $V_\mathrm{OS}$, tới $\qty{4.5}{mV}$. Trên một nguồn đơn, đầu ra không xuống được dưới khoảng $\qty{25}{mV}$, nên điện áp lệch bị che mất trong tối. Một nguồn chuẩn $\qty{0.10}{V}$ đặt ở đầu vào không đảo và anốt giữ đầu ra trong tối nằm trong dải, nơi có thể đọc nó rồi trừ đi. Một tụ mắc song song với $R_\mathrm{f}$ giữ cho vòng ổn định và đặt bề rộng dải thông: $\qty{10}{pF}$ với $\qty{1}{MΩ}$ cho $\qty{15.9}{kHz}$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_0$ | hệ số khuếch đại vòng hở của bộ khuếch đại thuật toán | @sec:opa-ideal |
| $\beta_\mathrm{f}$ | hệ số hồi tiếp, phần của đầu ra được đưa trở về đầu vào | @sec:opa-ideal |
| $G$ | hệ số khuếch đại vòng kín của một bộ khuếch đại | @sec:opa-ideal |
| $R_\mathrm{f}$ | điện trở hồi tiếp của một mạch dùng bộ khuếch đại thuật toán | @sec:opa-amplifiers |
| $V_\mathrm{OS}$ | điện áp lệch đầu vào của bộ khuếch đại thuật toán | @sec:opa-transimpedance |
