---
title: Bài tập
source: content/E2-electronics/05-operational-amplifiers/exercises.md
source_hash: "6c8054dd"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương. Khi bài toán cần đến MCP6002 hoặc BPW34, hãy dùng các con số trong bài, vốn lấy từ bảng thông số của chúng. MCP6002 chạy bằng nguồn $\qty{5.0}{V}$ từ USB, và đầu ra của nó tới được cách mỗi nguồn $\qty{25}{mV}$. BPW34 cho $\qty{75}{\mu A}$ dưới $\qty{1}{klx}$ ánh đèn, tỉ lệ với ánh sáng.

## Hệ số khuếch đại vòng hở và hồi tiếp

::: exercise exr:opa-window {level=1 kind=computation}
Một bộ khuếch đại thuật toán có hệ số khuếch đại vòng hở 100 dB và chạy bằng nguồn $\qty{3.3}{V}$. Đầu ra của nó tới được cách mỗi nguồn $\qty{50}{mV}$. (a) Viết $A_0$ dưới dạng một con số. (b) Cửa sổ hiệu điện thế giữa hai đầu vào, trong đó đầu ra không nằm kẹt ở một trong hai nguồn, rộng bao nhiêu? (c) Bảng thông số cho phép điện áp lệch $\qty{2}{mV}$. Điện áp lệch ấy rộng bằng bao nhiêu cửa sổ?
:::

::: exercise exr:opa-a0-needed {level=2 kind=derivation}
(a) Từ @eq:opa-loop, chứng minh rằng sai số tương đối của hệ số khuếch đại, $1 - G\beta_\mathrm{f}$, đúng bằng $1/(1 + A_0\beta_\mathrm{f})$. (b) Một bộ khuếch đại không đảo phải có hệ số khuếch đại 100, sai khác không quá 0,1 % so với $1/\beta_\mathrm{f}$. Nó cần hệ số khuếch đại vòng hở bao nhiêu dB? Chiếc MCP6002 điển hình có đáp ứng không? Chiếc kém nhất thì sao? (c) Lấy vi phân @eq:opa-loop để chứng minh rằng một thay đổi tương đối nhỏ của $A_0$ làm $G$ thay đổi $(\mathrm{d}A_0/A_0)/(1 + A_0\beta_\mathrm{f})$. Với chiếc điển hình, khi $A_0$ thay đổi 10 % thì hệ số khuếch đại của @ex:opa-sixteen thay đổi bao nhiêu?
:::

## Các bộ khuếch đại

::: exercise exr:opa-inverting-design {level=2 kind=computation}
Một bộ khuếch đại đảo theo mạch của @fig:opa-single-supply phải có hệ số khuếch đại $-22$ và điện trở vào ít nhất $\qty{4.7}{kΩ}$. (a) Chọn $R_\mathrm{in}$ và $R_\mathrm{f}$ trong dãy E12: 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 nhân với một luỹ thừa của mười. (b) Nguồn tín hiệu có điện trở Thévenin $\qty{600}{Ω}$. Hệ số khuếch đại tính từ hiệu điện thế hở mạch của nó là bao nhiêu? (c) Với các điện trở sai số 1 %, hệ số khuếch đại nằm trong giới hạn nào, khi nguồn là lí tưởng? (d) Biên độ vào bằng bao nhiêu thì đầu ra bị xén đỉnh?
:::

::: exercise exr:opa-mixer {level=2 kind=context}
Một bộ khuếch đại cộng như ở @fig:opa-summing, nhưng có ba đầu vào, trộn tín hiệu của một đàn phím biên độ $\qty{0.50}{V}$, một tầng micrô $\qty{0.10}{V}$ và một điện thoại $\qty{1.0}{V}$. Mỗi tín hiệu nên cho khoảng $\qty{1.0}{V}$ ở đầu ra. (a) Với $R_\mathrm{f} = \qty{47}{kΩ}$, chọn ba điện trở vào trong dãy E12 của @exr:opa-inverting-design. (b) Mỗi nguồn tín hiệu thấy một điện trở bằng bao nhiêu? (c) Bộ trộn chạy bằng nguồn $\qty{5.0}{V}$ với $V_\mathrm{ref} = \qty{2.5}{V}$. Ba đỉnh có thể tới cùng lúc mà không bị xén không? Nếu không, giá trị E12 nào của $R_\mathrm{f}$ giữ tổng ba đỉnh trong dải? (d) Rút điện thoại ra. Mức của đàn phím có thay đổi không? Giải thích bằng đất ảo.
:::

::: exercise exr:opa-ph-meter {level=2 kind=data}
Một điện cực thuỷ tinh đo pH cho $\qty{59.2}{mV}$ trên mỗi đơn vị pH ở $\qty{25}{°C}$, theo phương trình Nernst, và có điện trở Thévenin khoảng $\qty{200}{MΩ}$. (a) Một đồng hồ vạn năng $\qty{10}{MΩ}$ đọc được bao nhiêu phần hiệu điện thế của nó? (b) Thay vào đó, một bộ lặp điện áp dùng MCP6002 đọc điện cực. Dòng phân cực của nó là $\qty{1}{pA}$ ở $\qty{25}{°C}$ và $\qty{19}{pA}$ ở $\qty{85}{°C}$, còn điện áp lệch tối đa là $\qty{4.5}{mV}$ [@microchip2020mcp6002]. Tìm sai số do mỗi yếu tố, tính bằng đơn vị pH ở $\qty{25}{°C}$. (c) Việc hiệu chuẩn trong một dung dịch đệm có pH đã biết loại bỏ được sai số nào? (d) Trên pH 7, điện cực cho hiệu điện thế âm. Phải nối nó thế nào để đọc được trên một nguồn đơn $\qty{5}{V}$?
:::

::: exercise exr:opa-difference-cmrr {level=3 kind=derivation}
Trong @fig:opa-difference, cho bốn điện trở khác nhau. $R_1$ và $R_2$ nằm ở phía đảo, $R_3$ nối từ $v_2$ tới đầu vào không đảo, và $R_4$ nối từ đó xuống đất. (a) Dùng hai quy tắc vàng, chứng minh rằng
$$ v_\mathrm{out} = \frac{R_4}{R_3 + R_4}\left(1 + \frac{R_2}{R_1}\right)v_2 - \frac{R_2}{R_1}\,v_1 . $$
(b) Đặt $v_1 = v_2 = v_\mathrm{cm}$ và tìm hệ số khuếch đại đồng pha $v_\mathrm{out}/v_\mathrm{cm}$. Khi nào nó bằng không? (c) Các giá trị danh định là $R_3 = R_1$ và $R_4 = R_2$, với $G = R_2/R_1$, và mỗi điện trở có thể lệch khỏi giá trị của nó một phần nhỏ $\pm\varepsilon$. Chứng minh rằng hệ số khuếch đại đồng pha không vượt quá khoảng $4\varepsilon G/(1 + G)$. (d) Một điện trở sun $\qty{0.10}{Ω}$ trên dây dương của một nguồn $\qty{5.0}{V}$ mang dòng $\qty{0.50}{A}$. Một bộ khuếch đại hiệu với $G = 10$ đọc hiệu điện thế trên nó, dùng các điện trở $\qty{10}{kΩ}$ và $\qty{100}{kΩ}$. Tìm đầu ra và sai số lớn nhất do hiệu điện thế chung, với điện trở sai số 1 % và 0,1 %.
:::

::: exercise exr:opa-psrr {level=2 kind=data}
Nguồn $\qty{5.0}{V}$ từ USB mang một gợn sóng biên độ $\qty{50}{mV}$ ở $\qty{1}{kHz}$. Bảng thông số cho MCP6002 hệ số nén nguồn nuôi 86 dB ở tần số thấp, và đồ thị theo tần số của nó giảm xuống khoảng 66 dB ở $\qty{1}{kHz}$ [@microchip2020mcp6002]. Ở $\qty{1}{kHz}$, một thay đổi của nguồn nuôi khi đó tác dụng như một thay đổi ở đầu vào nhỏ hơn $10^{66/20}$ lần. (a) Tìm gợn sóng ở đầu vào, và ở đầu ra của bộ khuếch đại trong @ex:opa-sixteen, có hệ số khuếch đại 11. (b) Trong @fig:opa-single-supply, bỏ tụ mắc song song với điện trở dưới của cầu chia áp tạo mức chuẩn. Gợn sóng nào tới $V_\mathrm{ref}$, và gợn sóng nào tới đầu ra, với hệ số khuếch đại $1 + R_\mathrm{f}/R_\mathrm{in}$ mà mức chuẩn thấy? (c) Tìm gợn sóng ở đầu ra khi có tụ $\qty{10}{\mu F}$. So sánh mỗi đáp số với một bước của bộ chuyển đổi trên bo Arduino, $\qty{4.9}{mV}$.
:::

## Từ dòng điện sang hiệu điện thế

::: exercise exr:opa-tia-daylight {level=1 kind=computation}
Một bộ khuếch đại xuyên trở với điốt BPW34 phải đọc được tới $\qty{10}{klx}$, lấy con số của ánh đèn. (a) Tìm dòng điện ở $\qty{10}{klx}$, và chọn $R_\mathrm{f}$ trong dãy E12. Đầu ra ở $\qty{10}{klx}$ là bao nhiêu? (b) Bộ chuyển đổi trên bo Arduino phân giải được bước bao nhiêu lux, và sai số do điện áp lệch có thể lớn tới đâu? (c) Chọn $C_\mathrm{f}$ cho bề rộng dải thông khoảng $\qty{1}{kHz}$. (d) Khi đó số đọc dưới ánh sáng ban ngày cao quá hay thấp quá? Vì sao?
:::

::: exercise exr:opa-tia-flicker {level=2 kind=estimation}
Một bóng đèn trần $\qty{800}{lm}$ treo cao $\qty{2.0}{m}$ trên mặt bàn và chiếu sáng gần đều theo mọi hướng. (a) Ước lượng độ rọi trên mặt bàn theo lux, từ quang thông trải đều trên một mặt cầu. (b) Ước lượng đầu ra của máy đo ánh sáng trong @ex:opa-tia, lấy con số của ánh đèn. (c) Với lưới điện $\qty{50}{Hz}$, ánh sáng giảm khoảng 10 % một trăm lần mỗi giây. Ước lượng gợn sóng ở đầu ra với $C_\mathrm{f} = \qty{10}{pF}$ và với $C_\mathrm{f} = \qty{1}{\mu F}$. (d) Bạn sẽ chọn tụ nào để ghi ánh sáng trung bình, và tụ nào để nghiên cứu sự nhấp nháy?
:::

::: exercise exr:opa-inverting-finite {level=3 kind=derivation}
Một bộ khuếch đại đảo có hệ số khuếch đại vòng hở hữu hạn $A_0$. (a) Viết định luật Kirchhoff về dòng điện tại đầu vào đảo, với $v_\mathrm{out} = -A_0v_-$, và chứng minh rằng
$$ G = -\frac{R_\mathrm{f}/R_\mathrm{in}}{1 + (1 + R_\mathrm{f}/R_\mathrm{in})/A_0} . $$
(b) Chứng minh rằng biểu thức này bằng @eq:opa-loop nhân với $-R_\mathrm{f}/(R_\mathrm{f} + R_\mathrm{in})$, trong đó $\beta_\mathrm{f}$ là của cầu chia áp từ đầu ra tới đầu vào. (c) Chứng minh rằng, đối với dòng điện từ $R_\mathrm{in}$, nút ở đầu vào đảo hoạt động như một điện trở $R_\mathrm{f}/(1 + A_0)$ nối xuống đất. (d) Với $R_\mathrm{in} = \qty{10}{kΩ}$, $R_\mathrm{f} = \qty{100}{kΩ}$ và chiếc MCP6002 kém nhất, tìm $G$ và điện trở đó. Đầu vào đảo cách mức chuẩn bao xa khi đầu ra cách mức chuẩn $\qty{2.0}{V}$?
:::
