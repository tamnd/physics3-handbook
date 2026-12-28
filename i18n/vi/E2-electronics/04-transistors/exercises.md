---
title: Bài tập
source: content/E2-electronics/04-transistors/exercises.md
source_hash: "26ec8eaf"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương. Khi bài toán cần đến 2N3904 hoặc 2N7000, hãy dùng các con số trong bài, vốn lấy từ bảng thông số của chúng. Lấy $V_\mathrm{T} = \qty{25.69}{mV}$ ở $\qty{25}{°C}$.

## Tranzito lưỡng cực

::: exercise exr:trn-law {level=1 kind=computation}
Một tranzito 2N3904 tuân theo @eq:trn-ic với $I_\mathrm{S} = \qty{10}{fA}$. (a) Tìm $V_\mathrm{BE}$ ở $I_\mathrm{C} = \qty{2.0}{mA}$. (b) $V_\mathrm{BE}$ phải tăng bao nhiêu để dòng điện cực góp tăng gấp đôi? (c) Khi $V_\mathrm{BE}$ tăng $\qty{5}{mV}$, dòng điện cực góp tăng bao nhiêu phần trăm?
:::

::: exercise exr:trn-early-data {level=2 kind=data}
Đường đặc trưng điển hình trong bảng thông số của 2N3904 cho dẫn nạp ra khoảng $\qty{8}{\mu S}$ ở $I_\mathrm{C} = \qty{1.0}{mA}$ và $V_\mathrm{CE} = \qty{10}{V}$ [@onsemi2021bjt]. Đó là độ dốc $\mathrm{d}I_\mathrm{C}/\mathrm{d}V_\mathrm{CE}$ khi dòng điện cực gốc không đổi. (a) Dùng @eq:trn-early để viết độ dốc theo $I_\mathrm{C}$, $V_\mathrm{CE}$ và $V_\mathrm{A}$. Tìm $V_\mathrm{A}$. (b) Dòng điện cực gốc được giữ không đổi trong khi $V_\mathrm{CE}$ đi từ $\qty{2}{V}$ đến $\qty{12}{V}$. Dòng điện cực góp tăng bao nhiêu phần trăm? (c) Điện trở nào mắc song song với một nguồn dòng lí tưởng sẽ cho cùng độ dốc đó?
:::

::: exercise exr:trn-gain-spread {level=2 kind=context}
Một người mới học phân cực một tranzito 2N3904 từ nguồn $\qty{9.0}{V}$. Một điện trở $\qty{200}{kΩ}$ nối nguồn với cực gốc, và một điện trở $\qty{1.0}{kΩ}$ nối nguồn với cực góp. Cực phát nối đất. (a) Tìm dòng điện cực gốc, với $V_\mathrm{BE} = \qty{0.65}{V}$. (b) Tìm $I_\mathrm{C}$ và $V_\mathrm{CE}$ với $\beta = 100$. (c) Làm lại với $\beta = 300$. Tranzito nằm ở vùng nào? (d) Giá trị nào của $\beta$ đặt $V_\mathrm{CE}$ ở giữa hiệu điện thế nguồn? Điều đó nói gì về thiết kế này?
:::

::: exercise exr:trn-crossing {level=2 kind=estimation}
Một tranzito 2N3904 đóng ngắt đèn của @ex:trn-lamp, $\qty{12}{V}$ và $\qty{60}{mA}$, có thể coi như một điện trở $\qty{200}{Ω}$. Mỗi lần tranzito mở hoặc tắt, điểm làm việc của nó đi hết đường tải trong khoảng $\qty{1}{\mu s}$. (a) Giả sử $V_\mathrm{CE}$ giảm đều từ $\qty{12}{V}$ về không. Tìm công suất trung bình của tranzito trong một lần chuyển. (b) Ước lượng năng lượng của một lần chuyển. (c) Đèn được làm mờ bằng cách bật tắt nó $f$ lần mỗi giây, mỗi lần bật trong nửa thời gian. Khi mở, tranzito nhận nhiều nhất $\qty{18}{mW}$. Với $f$ trên khoảng bao nhiêu thì nhiệt của các lần chuyển vượt nhiệt của trạng thái mở?
:::

## Tranzito làm khoá

::: exercise exr:trn-led-string {level=1 kind=computation}
Một tranzito 2N3904 đóng ngắt một dãy LED lấy $\qty{40}{mA}$ từ nguồn $\qty{9}{V}$, theo một chân của Arduino Uno. Chân cho ít nhất $\qty{4.1}{V}$ và nhiều nhất $\qty{5.0}{V}$. (a) Chọn điện trở cực gốc cho hệ số khuếch đại cưỡng bức bằng 10, với $V_\mathrm{BE}$ nhiều nhất là $\qty{0.95}{V}$. Lấy giá trị chuẩn ngay dưới, trong dãy 470, 560, 680 và $\qty{820}{Ω}$. (b) Tìm dòng điện cực gốc nhỏ nhất và lớn nhất, với $V_\mathrm{BE}$ trong khoảng từ $\qty{0.65}{V}$ đến $\qty{0.95}{V}$. (c) Tìm công suất lớn nhất của tranzito, với $V_\mathrm{CE}$ nhiều nhất là $\qty{0.3}{V}$.
:::

::: exercise exr:trn-gain-table {level=2 kind=data}
Bảng thông số của 2N3904 cho hệ số khuếch đại dòng điện nhỏ nhất ở $V_\mathrm{CE} = \qty{1}{V}$ [@onsemi2021bjt]. Nó bằng 40 ở $\qty{0.1}{mA}$, 70 ở $\qty{1}{mA}$, 100 ở $\qty{10}{mA}$, 60 ở $\qty{50}{mA}$ và 30 ở $\qty{100}{mA}$. (a) Với mỗi dòng điện, tìm dòng điện cực gốc lớn nhất mà một linh kiện có thể cần trong vùng tích cực. (b) Một khoá $\qty{100}{mA}$ dùng hệ số khuếch đại cưỡng bức bằng 10. Dòng điện cực gốc của nó lớn hơn nhu cầu lớn nhất bao nhiêu lần? (c) Khi dòng điện nhỏ, một phần dòng điện cực gốc đến từ các hạt tải biến mất trong lớp chuyển tiếp của cực phát. Giống dòng điện của 1N4148 ở Chương 3, phần này tăng theo $\mathrm{e}^{V_\mathrm{BE}/(2V_\mathrm{T})}$. Chứng minh rằng tỉ số của nó với $I_\mathrm{C}$ tăng theo $1/\sqrt{I_\mathrm{C}}$ khi dòng điện giảm. Điều đó giải thích hệ số khuếch đại ở $\qty{0.1}{mA}$ ra sao?
:::

::: exercise exr:trn-relay {level=2 kind=context}
Rơle trên @fig:trn-opening có cuộn dây $\qty{70}{Ω}$ dùng cho $\qty{5}{V}$. Bảng thông số của nó nói rằng rơle chắc chắn đóng khi trên $\qty{3.75}{V}$ và chắc chắn nhả khi dưới $\qty{0.5}{V}$. (a) Do nhầm lẫn, cực gốc chỉ nhận $\qty{0.30}{mA}$. Với $\beta = 150$, tìm $I_\mathrm{C}$, $V_\mathrm{CE}$ và hiệu điện thế trên cuộn dây. Rơle có chắc chắn đóng không? Tranzito nhận công suất bao nhiêu? (b) Với điện trở cực gốc đúng, cuộn dây mang $\qty{69}{mA}$, và có một điốt dập $\qty{0.8}{V}$ mắc song song với nó. Sau khi ngắt bao lâu thì rơle chắc chắn nhả? Lấy $L = \qty{0.10}{H}$.
:::

::: exercise exr:trn-zener-release {level=3 kind=derivation}
Để rơle nhả nhanh hơn, một điốt Zener có $V_\mathrm{Z} = \qty{24}{V}$ được mắc nối tiếp với điốt dập, ngược chiều với nó. Khi tranzito tắt, dòng điện của cuộn dây chạy qua cả hai, và vòng mạch có sụt áp $V_\mathrm{D} + V_\mathrm{Z}$. (a) Chứng minh rằng dòng điện về không ở $t_0 = \tau\ln\bigl(1 + RI_0/(V_\mathrm{D} + V_\mathrm{Z})\bigr)$, với $\tau = L/R$. (b) Tìm $t_0$ cho cuộn dây của @ex:trn-flyback, với $V_\mathrm{D} = \qty{0.8}{V}$. So sánh với $\qty{2.8}{ms}$ khi không có điốt Zener. (c) Chứng minh rằng khi sụt áp lớn, dòng điện giảm gần như theo một đường thẳng, và tìm thời gian từ $LI_0/(V_\mathrm{D} + V_\mathrm{Z})$. (d) Tìm hiệu điện thế của cực góp trong khi dòng điện giảm, với nguồn $\qty{5}{V}$. Điện áp Zener lớn nhất mà 2N3904 cho phép là bao nhiêu?
:::

## MOSFET

::: exercise exr:trn-gate-charge {level=2 kind=computation}
Một chân của ESP32 điều khiển cực cổng của một 2N7000 qua $\qty{220}{Ω}$, như trên @fig:trn-esp32. Lấy điện dung vào lớn nhất, $\qty{50}{pF}$, và bỏ qua điện trở $\qty{100}{kΩ}$. (a) Chân nhảy từ 0 lên $\qty{3.3}{V}$. Cực cổng mất bao lâu để đạt $\qty{3.0}{V}$, tức ngưỡng lớn nhất? (b) Chân cấp bao nhiêu năng lượng cho một lần nạp cực cổng? (c) Chân bật và tắt MOSFET $\num{20000}$ lần mỗi giây. Tìm dòng điện trung bình mà nó cấp để nạp cực cổng, và so sánh với dòng điện qua điện trở $\qty{100}{kΩ}$.
:::

::: exercise exr:trn-square-law {level=3 kind=derivation}
Một mô hình đơn giản của MOSFET kênh n cho $I_\mathrm{D} = K(V_\mathrm{GS} - V_\mathrm{th})^2$ khi $V_\mathrm{DS} > V_\mathrm{GS} - V_\mathrm{th}$, và $I_\mathrm{D} = K\bigl(2(V_\mathrm{GS} - V_\mathrm{th})V_\mathrm{DS} - V_\mathrm{DS}^2\bigr)$ khi thấp hơn, với $K$ là một hằng số. (a) Chứng minh rằng hai phần gặp nhau ở $V_\mathrm{DS} = V_\mathrm{GS} - V_\mathrm{th}$, và gần $V_\mathrm{DS} = 0$ kênh dẫn có điện trở $R_\mathrm{on} = 1/\bigl(2K(V_\mathrm{GS} - V_\mathrm{th})\bigr)$. (b) Một 2N7000 điển hình có $V_\mathrm{th} = \qty{2.1}{V}$ và $R_\mathrm{on} = \qty{1.8}{Ω}$ ở $V_\mathrm{GS} = \qty{4.5}{V}$. Tìm $K$, và dòng điện của phần nằm ngang ở $\qty{4.5}{V}$. So sánh với @fig:trn-mosfet-curves (b). (c) Với cùng $K$, tìm $R_\mathrm{on}$ ở $V_\mathrm{GS} = \qty{3.3}{V}$ cho một linh kiện có $V_\mathrm{th} = \qty{3.0}{V}$. LED trên @fig:trn-esp32 có còn nhận đủ dòng điện không?
:::
