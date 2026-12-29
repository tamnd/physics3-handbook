---
title: Một bộ khuếch đại thuật toán thật
source: content/E2-electronics/05-operational-amplifiers/06-opa-real.md
source_hash: "a3aaa9e6"
translator: agent
reviewed_by: ""
---

Hai quy tắc vàng đến từ một con số, hệ số khuếch đại vòng hở $A_0$, và từ hi vọng rằng nó lớn. Một bộ khuếch đại thuật toán thật có một bảng thông số dài nhiều trang, và phần lớn các trang ấy cho biết hi vọng đó không còn đúng ở đâu. Mục này đọc bốn giới hạn trong đó. Hệ số khuếch đại giảm theo tần số, đầu ra có một tốc độ tối đa, các đầu vào không cân bằng, và các hiệu điện thế có một dải. Mục này đọc chúng cho hai vi mạch: MCP6002 của chương này [@microchip2020mcp6002] và OPA2134, một bộ khuếch đại thuật toán dùng cho âm thanh [@ti2024opa2134].

## Hệ số khuếch đại giảm theo tần số

Hệ số khuếch đại vòng hở $A_0 = 398\,000$ của MCP6002 chỉ đúng với tín hiệu chậm. Bên trong vi mạch, một tụ điện nhỏ được cố ý đặt vào để hệ số khuếch đại giảm khi tần số vượt quá vài héc, nhờ đó vòng hồi tiếp được ổn định. Chương 6 giải thích vì sao. Trên tần số gãy ấy, hệ số khuếch đại giảm theo $1/f$, như bộ lọc thông thấp RC của @sec:sig-frequency-response. Khi đó tích của hệ số khuếch đại và tần số là một hằng số.

::: definition def:opa-gbw (Tích hệ số khuếch đại và dải thông)
**Tích hệ số khuếch đại và dải thông** $f_\mathrm{GBW}$ của một bộ khuếch đại thuật toán là tích của hệ số khuếch đại vòng hở và tần số, trong khoảng tần số mà hệ số khuếch đại giảm theo $1/f$. Đó cũng là tần số mà tại đó hệ số khuếch đại vòng hở đã giảm còn 1.
:::

Với MCP6002, $f_\mathrm{GBW} = \qty{1.0}{MHz}$, nên hệ số khuếch đại vòng hở là $1000$ ở $\qty{1}{kHz}$ và $10$ ở $\qty{100}{kHz}$. Tần số gãy của vòng hở là $f_\mathrm{a} = f_\mathrm{GBW}/A_0 = \qty{2.5}{Hz}$. Khi tần số tăng, vòng của @eq:opa-loop càng ít dư hệ số khuếch đại.

::: derivation der:opa-bandwidth (Dải thông của một vòng kín)
Trên vài héc, hệ số khuếch đại vòng hở là $A(f) = A_0/(1 + \mathrm{i}f/f_\mathrm{a})$, đáp ứng của một bộ lọc thông thấp RC. Thay nó vào chỗ của $A_0$ trong @eq:opa-loop:
$$ G = \frac{A}{1 + A\beta_\mathrm{f}} = \frac{A_0}{1 + A_0\beta_\mathrm{f} + \mathrm{i}f/f_\mathrm{a}} . $$
Khi $A_0\beta_\mathrm{f} \gg 1$, bỏ số 1 đứng cạnh nó, rồi chia cả tử lẫn mẫu cho $A_0\beta_\mathrm{f}$. Với $A_0f_\mathrm{a} = f_\mathrm{GBW}$,
$$ G = \frac{1/\beta_\mathrm{f}}{1 + \mathrm{i}f/f_\mathrm{c}} , \qquad f_\mathrm{c} = \beta_\mathrm{f}f_\mathrm{GBW} = \frac{f_\mathrm{GBW}}{1/\beta_\mathrm{f}} . $$ {#eq:opa-bandwidth}
Vòng kín cũng là một bộ lọc thông thấp RC, có hệ số khuếch đại $1/\beta_\mathrm{f}$ và tần số gãy $f_\mathrm{c}$.
:::

Hệ số khuếch đại nhân với dải thông là như nhau với mọi vòng. Hệ số khuếch đại 1 vươn tới $\qty{1}{MHz}$, hệ số khuếch đại 10 vươn tới $\qty{100}{kHz}$, và hệ số khuếch đại 100 vươn tới $\qty{10}{kHz}$. Hồi tiếp đổi hệ số khuếch đại lấy dải thông, theo tỉ lệ một đổi một. @fig:opa-gbw vẽ phép đổi ấy trên đồ thị Bode. Mỗi hệ số khuếch đại vòng kín chạy phẳng cho tới khi gặp đường dốc xuống của vòng hở, rồi đi xuống theo nó.

::: figure fig:opa-gbw {fig=e2-05-gbw width=0.8 interactive=opa-gbw}
Các hệ số khuếch đại của MCP6002 theo tần số, cả hai trên thang logarit. Hệ số khuếch đại vòng hở (nét đậm) bằng $398\,000$ cho tới $\qty{2.5}{Hz}$, rồi giảm mười lần sau mỗi đêcac, xuống 1 tại $f_\mathrm{GBW} = \qty{1}{MHz}$. Các vòng kín có $1/\beta_\mathrm{f} = 1$, $10$ và $100$ nằm phẳng cho tới $\qty{1}{MHz}$, $\qty{100}{kHz}$ và $\qty{10}{kHz}$, nơi chúng gặp vòng hở. Các chấm đánh dấu tần số gãy, nơi mỗi hệ số khuếch đại bằng $1/\sqrt{2}$ giá trị phẳng của nó.
:::

Đại lượng $\beta_\mathrm{f}$ trong @eq:opa-bandwidth là phần được đưa trở về, không phải hệ số khuếch đại. Bộ khuếch đại đảo ở @fig:opa-inverting với $R_\mathrm{f} = \qty{100}{kΩ}$ và $R_\mathrm{in} = \qty{10}{kΩ}$ có hệ số khuếch đại $-10$, nhưng cầu chia áp của nó đưa về $\beta_\mathrm{f} = 1/11$. Tần số gãy của nó là $\qty{1}{MHz}/11 = \qty{91}{kHz}$.

Trong dải thông của nó, hệ số khuếch đại chỉ gần bằng $1/\beta_\mathrm{f}$ ở xa phía dưới tần số gãy. Ở một phần mười $f_\mathrm{c}$, nó thấp hơn $0{,}5$ %. Muốn hệ số khuếch đại đúng tới $1$ %, hãy giữ tần số dưới một phần bảy tần số gãy.

::: example ex:opa-gbw (Hệ số khuếch đại 100 cho âm thanh)
*Bài toán.* Một micrô cần hệ số khuếch đại 100 trên toàn dải nghe được, tới $\qty{20}{kHz}$. Tìm hệ số khuếch đại ở $\qty{20}{kHz}$ của một tầng khuếch đại không đảo dùng MCP6002 với $1/\beta_\mathrm{f} = 100$. Sau đó tìm nó cho hai tầng có hệ số khuếch đại 10 nối thành chuỗi.

*Lời giải.* Một tầng có tần số gãy ở $\qty{1}{MHz}/100 = \qty{10}{kHz}$. Ở $\qty{20}{kHz}$, @eq:opa-bandwidth cho $100/\sqrt{1 + 2^2} = 44{,}7$, chưa tới một nửa hệ số khuếch đại cần có. Mỗi tầng có hệ số khuếch đại 10 có tần số gãy ở $\qty{100}{kHz}$. Ở $\qty{20}{kHz}$, mỗi tầng cho $10/\sqrt{1 + 0{,}2^2} = 9{,}81$, và cả chuỗi cho $9{,}81^2 = 96{,}2$.

*Kiểm tra.* Ở đầu trên của dải, chuỗi thấp hơn $3{,}8$ %, tức $-0{,}34$ dB, mức tai không nghe ra. OPA2134, với $f_\mathrm{GBW} = \qty{8}{MHz}$, sẽ đặt tần số gãy của một tầng 100 ở $\qty{80}{kHz}$, và cho $97{,}0$ ở $\qty{20}{kHz}$.
:::

## Tốc độ tối đa của đầu ra

Đầu ra của một bộ khuếch đại thuật toán không thể thay đổi nhanh hơn một tốc độ nhất định, dù vòng hồi tiếp đòi hỏi đến đâu. Bên trong vi mạch, một dòng điện có hạn nạp cho tụ điện đặt ra $f_\mathrm{GBW}$, nên hiệu điện thế ra thay đổi với một tốc độ có hạn.

::: definition def:opa-slew-rate (Tốc độ biến thiên)
**Tốc độ biến thiên** (slew rate) $S$ của một bộ khuếch đại thuật toán là tốc độ lớn nhất mà hiệu điện thế ra của nó có thể thay đổi, tính bằng vôn trên micrô giây. Khi vòng hồi tiếp đòi một thay đổi nhanh hơn, đầu ra đi theo một đường thẳng với tốc độ $S$. Hai quy tắc vàng không còn đúng cho tới khi đầu ra đuổi kịp.
:::

Với MCP6002, $S = \qty{0.6}{V/µs}$. Khi đó một bước nhảy $\qty{1}{V}$ ở đầu ra mất ít nhất $\qty{1.7}{µs}$. Một hàm sin $V_\mathrm{p}\sin\omega t$ thay đổi nhanh nhất khi đi qua mức giữa, với tốc độ $\omega V_\mathrm{p}$. Nó đi ra nguyên vẹn chỉ khi $2\pi fV_\mathrm{p} < S$. Với hàm sin lớn nhất nằm vừa trong $\qty{5}{V}$, $V_\mathrm{p} = \qty{2.475}{V}$, điều này đặt ra giới hạn
$$ f_\mathrm{max} = \frac{S}{2\pi V_\mathrm{p}} = \frac{\qty{0.6}{V/µs}}{2\pi \times \qty{2.475}{V}} = \qty{38.6}{kHz} . $$ {#eq:opa-slew}

Trên $f_\mathrm{max}$, hàm sin biến thành một sóng tam giác, và biên độ của nó co lại. @fig:opa-slew vẽ một bộ lặp được yêu cầu cho ra $\pm\qty{2.0}{V}$ ở $\qty{100}{kHz}$. Đầu ra của nó là một sóng tam giác $\pm\qty{1.46}{V}$, hơi chậm. Một tín hiệu nhỏ cùng tần số, $\pm\qty{0.1}{V}$, sẽ đi qua, vì bộ lặp vươn tới $\qty{1}{MHz}$. Dải thông giới hạn tín hiệu nhỏ, còn tốc độ biến thiên giới hạn tín hiệu lớn. Giới hạn nào có tác dụng tuỳ vào độ lớn của tín hiệu.

::: figure fig:opa-slew {fig=e2-05-slew width=0.8}
Một bộ lặp dùng MCP6002 được yêu cầu cho ra một hàm sin $\pm\qty{2.0}{V}$ quanh $V_\mathrm{ref}$ ở $\qty{100}{kHz}$ (nét đứt). Hàm sin cần $\qty{1.26}{V/µs}$ khi đi qua mức giữa. Đầu ra (nét liền) chỉ thay đổi được $\qty{0.6}{V/µs}$, nên nó chạy theo các đường thẳng, thành một sóng tam giác $\pm\qty{1.46}{V}$ chậm sau hàm sin. Mô phỏng với $f_\mathrm{GBW} = \qty{1}{MHz}$ và $S = \qty{0.6}{V/µs}$.
:::

OPA2134 có tốc độ biến thiên $\qty{20}{V/µs}$, nhanh gấp ba mươi lần. Trên $\pm\qty{15}{V}$, một hàm sin biên độ $\qty{10}{V}$ đi qua được tới $\qty{318}{kHz}$. MCP6002 tiêu thụ $\qty{100}{µA}$ cho mỗi bộ khuếch đại, còn OPA2134 tiêu thụ $\qty{4}{mA}$. Tốc độ phải trả bằng dòng điện.

## Điện áp lệch và dòng phân cực, qua hệ số khuếch đại

@sec:opa-transimpedance đã gặp điện áp lệch đầu vào $V_\mathrm{OS}$, tới $\pm\qty{4.5}{mV}$ ở MCP6002. Điện áp lệch giống như một nguồn nhỏ mắc nối tiếp với đầu vào không đảo. Mạch khuếch đại nó như khuếch đại một tín hiệu đặt ở đó, với hệ số $1/\beta_\mathrm{f}$. Trong tầng 100 của @ex:opa-gbw, đầu ra có thể lệch tới $\qty{0.45}{V}$ khỏi chỗ đáng lẽ của nó, trước khi có tín hiệu nào tới.

Có ba cách chữa thường gặp. Cách thứ nhất là một tụ điện mắc nối tiếp với điện trở vào, như $C_\mathrm{in}$ ở @fig:opa-active-filters(a). Ở tần số không, tụ biến mạch thành một bộ lặp, nên điện áp lệch đi qua với hệ số khuếch đại 1. Một biến trở tinh chỉnh có thể triệt tiêu điện áp lệch, dù nó lại trôi theo nhiệt độ. Hoặc có thể dùng một vi mạch có điện áp lệch nhỏ hơn, với giá cao hơn.

Dòng phân cực chạy vào mỗi đầu vào, và chạy qua các điện trở quanh chúng. MCP6002 và OPA2134 có một tranzito hiệu ứng trường ở mỗi đầu vào, và dòng phân cực của chúng chỉ vài picôampe. Qua $\qty{1}{MΩ}$, dòng ấy tạo ra vài micrôvôn, nhỏ hơn nhiều so với điện áp lệch. Dòng phân cực của những đầu vào như thế tăng nhanh theo nhiệt độ. OPA2134 cho phép tới $\pm\qty{100}{pA}$ ở $\qty{25}{°C}$, nhưng tới $\pm\qty{5}{nA}$ trên cả dải nhiệt độ của nó, lên tới $\qty{85}{°C}$ [@ti2024opa2134]. Một mạch có điện trở cỡ megaôm đặt trong một hộp nóng phải tính tới điều này.

## Dải của các hiệu điện thế

Đầu ra của MCP6002 dao động tới cách mỗi nguồn $\qty{25}{mV}$. Các đầu vào của nó hoạt động từ dưới nguồn thấp một lượng $\qty{0.3}{V}$ tới trên nguồn cao một lượng $\qty{0.3}{V}$. Một vi mạch như thế được gọi là *rail-to-rail*, nghĩa là từ nguồn này tới nguồn kia; trong tiếng Anh, "rail" là dây mang nguồn. Nhiều bộ khuếch đại thuật toán không như vậy, và OPA2134 là một trong số đó. @tbl:opa-two-chips đặt hai vi mạch cạnh nhau, theo bảng thông số của chúng ở $\qty{25}{°C}$.

| | MCP6002 | OPA2134 |
| --- | --- | --- |
| nguồn nuôi | $\qty{1.8}{V}$ tới $\qty{6.0}{V}$ | $\qty{5}{V}$ tới $\qty{36}{V}$ |
| điện áp lệch đầu vào, lớn nhất | $\pm\qty{4.5}{mV}$ | $\pm\qty{3.5}{mV}$ |
| dòng phân cực, điển hình | $\qty{1}{pA}$ | $\qty{5}{pA}$ |
| hệ số khuếch đại vòng hở, điển hình | $112$ dB | $120$ dB |
| tích hệ số khuếch đại và dải thông | $\qty{1}{MHz}$ | $\qty{8}{MHz}$ |
| tốc độ biến thiên | $\qty{0.6}{V/µs}$ | $\qty{20}{V/µs}$ |
| đầu vào hoạt động từ | $V_- - \qty{0.3}{V}$ tới $V_+ + \qty{0.3}{V}$ | $V_- + \qty{2.5}{V}$ tới $V_+ - \qty{3.5}{V}$ |
| đầu ra, với $\qty{10}{kΩ}$ | $V_- + \qty{25}{mV}$ tới $V_+ - \qty{25}{mV}$ | $V_- + \qty{0.5}{V}$ tới $V_+ - \qty{1.2}{V}$ |
| dòng điện cho mỗi bộ khuếch đại | $\qty{100}{µA}$ | $\qty{4}{mA}$ |

: MCP6002 và OPA2134 đặt cạnh nhau, theo bảng thông số của chúng ở $\qty{25}{°C}$ [@microchip2020mcp6002; @ti2024opa2134]. $V_-$ và $V_+$ là nguồn thấp và nguồn cao. {#tbl:opa-two-chips}

OPA2134 hơn ở tốc độ và hệ số khuếch đại, nhưng kém ở dải hiệu điện thế và dòng điện tiêu thụ. Trên nguồn $\qty{5}{V}$ của USB, các đầu vào của nó sẽ phải nằm cùng lúc trên $\qty{2.5}{V}$ và dưới $\qty{1.5}{V}$. Không hiệu điện thế nào làm được như vậy, nên vi mạch hoàn toàn không hoạt động. Trên một pin $\qty{9}{V}$, các đầu vào của nó hoạt động từ $\qty{2.5}{V}$ tới $\qty{5.5}{V}$, và đầu ra từ $\qty{0.5}{V}$ tới $\qty{7.8}{V}$. Một mức chuẩn ở giữa, $\qty{4.5}{V}$, nằm trong cả hai dải, như @fig:opa-ranges cho thấy.

::: figure fig:opa-ranges {fig=e2-05-ranges width=1.0}
Dải hiệu điện thế của hai vi mạch, theo bảng thông số, với tải $\qty{10}{kΩ}$. Mỗi thanh là dải mà trong đó các đầu vào hoạt động (màu nhạt) hoặc đầu ra dao động được (màu đậm), giữa hai nguồn. (a) Trên $\qty{5}{V}$, MCP6002 dùng gần hết dải, còn OPA2134 không có dải đầu vào nào. (b) Trên $\qty{9}{V}$, OPA2134 hoạt động với đầu vào từ $\qty{2.5}{V}$ tới $\qty{5.5}{V}$, quanh một mức chuẩn ở $\qty{4.5}{V}$ (nét đứt).
:::

Chọn vi mạch nào tuỳ vào công việc. Với máy đo ánh sáng và bài thí nghiệm của chương này, chạy bằng USB, MCP6002 là lựa chọn đúng. Nó chạy bằng $\qty{5}{V}$, dùng hết dải của mình, và tiêu thụ ít. Với một bộ tiền khuếch đại hi-fi chạy bằng $\pm\qty{15}{V}$, OPA2134 là lựa chọn tốt hơn. Tốc độ biến thiên của nó cho mọi âm thanh đi qua ở biên độ đầy đủ, và dải thông của nó còn dư hệ số khuếch đại ở $\qty{20}{kHz}$.

::: check chk:opa-real
1. Một bộ khuếch đại đảo dùng MCP6002 có $R_\mathrm{f} = \qty{47}{kΩ}$ và $R_\mathrm{in} = \qty{10}{kΩ}$. Tìm $\beta_\mathrm{f}$ và tần số gãy của vòng kín.
2. Một tầng không đảo dùng MCP6002 có $1/\beta_\mathrm{f} = 50$. Tìm hệ số khuếch đại của nó ở $\qty{15}{kHz}$.
3. Nếu chỉ có tốc độ biến thiên giới hạn, MCP6002 cho được một sóng sin có biên độ lớn nhất là bao nhiêu ở $\qty{20}{kHz}$? Ở $\qty{100}{kHz}$ thì sao?
4. OPA2134 có làm việc được trên nguồn $\qty{12}{V}$ với mức chuẩn $\qty{6}{V}$ không? Đầu ra có thể dao động trong khoảng nào quanh mức chuẩn?
:::
