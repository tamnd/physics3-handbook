---
title: Bài tập
source: content/E2-electronics/03-diodes/exercises.md
source_hash: "60ae5551"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương, từ đường đặc trưng của một điốt đến bên trong một bộ sạc, LED và bài thực hành. Khi bài toán cần đến điốt 1N4148, hãy dùng các số đọc ở @fig:dio-curve hoặc định luật đã khớp ở @fig:dio-log-curve.

## Chiếc van cho dòng điện

::: exercise exr:dio-two-in-series {level=1 kind=computation}
Hai điốt 1N4148 mắc nối tiếp, cả hai phân cực thuận, cùng một điện trở $\qty{1.0}{kΩ}$ được nối vào nguồn $\qty{5.0}{V}$. (a) Tìm dòng điện theo mô hình sụt áp cố định $\qty{0.7}{V}$ cho mỗi điốt. (b) Từ @fig:dio-curve, đọc hiệu điện thế trên một điốt ở dòng điện đó, rồi tìm lại dòng điện. (c) Hai điốt giống nhau mắc nối tiếp có cùng dòng điện. Chứng minh rằng cả cặp tuân theo @eq:dio-shockley, và tìm hệ số lí tưởng và dòng bão hoà của cặp.
:::

::: exercise exr:dio-backup {level=2 kind=context}
Một đồng hồ tiêu thụ $\qty{1.0}{mA}$. Nó chạy bằng nguồn USB $\qty{5.0}{V}$, có pin cúc áo $\qty{3.0}{V}$ làm nguồn dự phòng; mỗi nguồn nối qua một điốt 1N4148 riêng (@fig:dio-exr-backup). Lấy $\qty{0.62}{V}$ cho một điốt ở $\qty{1}{mA}$. (a) Khi nguồn USB được cắm, điốt nào dẫn điện, và đồng hồ nhận hiệu điện thế bao nhiêu? (b) Hiệu điện thế trên điốt của pin bằng bao nhiêu, và theo chiều nào? Dòng điện qua điốt này vào khoảng bao nhiêu? (c) Rút nguồn USB ra. Lúc này đồng hồ nhận hiệu điện thế bao nhiêu? (d) Vì sao không nối thẳng pin vào đồng hồ, song song với nguồn USB?
:::

::: figure fig:dio-exr-backup {fig=e2-03-exr-backup width=0.6}
Một đồng hồ được cấp điện từ hai nguồn. Nguồn USB $\qty{5.0}{V}$ và pin cúc áo $\qty{3.0}{V}$, mỗi nguồn cấp cho đồng hồ qua một điốt. Đồng hồ lấy $\qty{1.0}{mA}$.
:::

::: exercise exr:dio-model-error {level=2 kind=computation}
Một điốt có sụt áp thật vào khoảng $\qty{0.7}{V}$ được cấp điện từ nguồn $V_\mathrm{s}$ qua điện trở $R$. (a) Mô hình điốt lí tưởng cho dòng điện $V_\mathrm{s}/R$. Giá trị này cao hơn thực tế bao nhiêu phần, tính theo $V_\mathrm{s}$? (b) Tìm nguồn nhỏ nhất để mô hình lí tưởng sai không quá 10 %. (c) Sụt áp thật có thể là bất cứ giá trị nào giữa $\qty{0.6}{V}$ và $\qty{0.8}{V}$, còn bạn dùng sụt áp cố định $\qty{0.7}{V}$. Nguồn phải trên bao nhiêu thì dòng điện chắc chắn đúng đến 1 %?
:::

## Định luật hàm mũ

::: exercise exr:dio-fit-sheet {level=2 kind=data}
Đường đặc trưng điển hình của 1N4148 cho $\qty{0.49}{V}$ ở $\qty{0.1}{mA}$ và $\qty{0.87}{V}$ ở $\qty{100}{mA}$, tại $\qty{25}{°C}$ [@vishay2024diode]. (a) Giả sử @eq:dio-shockley đúng và không có điện trở nào khác; tìm $n$ từ hai số đọc. (b) Tìm $I_\mathrm{S}$ từ số đọc ở $\qty{0.1}{mA}$. (c) Các chân điốt và khối silic thêm vào một điện trở nối tiếp khoảng $\qty{0.2}{Ω}$. Hiệu chỉnh số đọc ở $\qty{100}{mA}$ cho điện trở này, rồi tìm lại $n$. Giá trị nào gần với đường khớp ở @fig:dio-log-curve hơn, và vì sao?
:::

::: exercise exr:dio-thermometer {level=2 kind=context}
Một điốt 1N4148 được cấp dòng không đổi $\qty{1.0}{mA}$ chỉ $\qty{0.615}{V}$ ở $\qty{25}{°C}$, và hiệu điện thế của nó giảm $\qty{1.84}{mV}$ cho mỗi kelvin. Bạn bịt kín điốt trong một ống mỏng rồi nhúng vào cốc trà; lúc đó nó chỉ $\qty{0.520}{V}$. (a) Tìm nhiệt độ của trà. (b) Nhiệt trở từ điốt ra môi trường xung quanh tối đa là $\qty{350}{K/W}$. Ở $\qty{1.0}{mA}$, điốt tự làm nóng mình thêm bao nhiêu? Điều đó có đáng kể không? (c) Con số ấy sẽ là bao nhiêu ở $\qty{10}{mA}$, khi điốt chỉ khoảng $\qty{0.73}{V}$ ở nhiệt độ phòng?
:::

::: exercise exr:dio-ptat {level=3 kind=derivation}
Một vi mạch đo nhiệt độ của chính nó bằng hai điốt giống nhau, một điốt ở dòng $I$ và một điốt ở dòng $8I$. (a) Dùng @eq:dio-voltage để chứng minh rằng độ chênh giữa hai hiệu điện thế của chúng là $nV_\mathrm{T}\ln 8$, dù $I_\mathrm{S}$ bằng bao nhiêu, miễn là hai điốt có cùng $I_\mathrm{S}$. (b) Tìm độ chênh đó ở $\qty{25}{°C}$ với $n = 1{,}00$, và nó thay đổi bao nhiêu cho mỗi kelvin. (c) Giá trị của $n$ chỉ được biết đến 1 %. Điều đó gây ra sai số bao nhiêu cho nhiệt độ, ở gần $\qty{300}{K}$? Vì sao hai điốt phải được chế tạo cạnh nhau trên cùng một vi mạch?
:::

## Mạch chỉnh lưu

::: exercise exr:dio-half-wave {level=1 kind=computation}
Một mạch chỉnh lưu nửa chu kì được cấp $\qty{6.0}{V}$ hiệu dụng, $\qty{50}{Hz}$. Điốt có sụt áp cố định $\qty{0.7}{V}$, tụ điện là $\qty{2200}{\mu F}$, và tải lấy dòng không đổi $\qty{50}{mA}$. (a) Tìm giá trị đỉnh của hiệu điện thế ra. (b) Tìm điện áp gợn sóng và hiệu điện thế thấp nhất. (c) Tìm điện áp ngược lớn nhất trên điốt, khi tụ điện đang giữ giá trị đỉnh và nguồn ở đỉnh âm.
:::

::: exercise exr:dio-supply {level=3 kind=context}
Một bộ ổn áp cho $\qty{5.0}{V}$ ổn định ở $\qty{200}{mA}$, nhưng chỉ khi đầu vào của nó luôn trên $\qty{7.0}{V}$. Đầu vào này lấy từ một mạch chỉnh lưu cầu và một tụ điện, mắc sau biến áp $\qty{9.0}{V}$ hiệu dụng, $\qty{50}{Hz}$ (@fig:dio-exr-supply). Mỗi điốt sụt áp $\qty{1.0}{V}$, và điện lưới có thể thấp hơn bình thường 10 %. (a) Tìm điện dung nhỏ nhất. (b) Tụ điện được bán theo các bậc $\qty{470}{\mu F}$, $\qty{680}{\mu F}$, $\qty{1000}{\mu F}$ và $\qty{2200}{\mu F}$. Bạn chọn tụ nào? (c) Ở điện lưới bình thường, bộ ổn áp biến phần công suất vào ứng với phần hiệu điện thế trên $\qty{5.0}{V}$ thành nhiệt. Phần đó vào khoảng bao nhiêu oát?
:::

::: figure fig:dio-exr-supply {fig=e2-03-exr-supply width=1}
Một nguồn điện lưới nhỏ gồm biến áp $\qty{9.0}{V}$ hiệu dụng, mạch chỉnh lưu cầu, tụ điện $C$ và bộ ổn áp. Bộ ổn áp cho $\qty{5.0}{V}$ ở $\qty{200}{mA}$ chừng nào đầu vào của nó còn trên $\qty{7.0}{V}$.
:::

::: exercise exr:dio-pulse-rms {level=2 kind=estimation}
Ở @fig:dio-ripple, các điốt nạp lại $\qty{1.0}{mC}$ trong một xung dài khoảng $\qty{1.2}{ms}$, cứ $\qty{10}{ms}$ một lần. (a) Coi mỗi xung là một dòng không đổi kéo dài $\qty{1.2}{ms}$. Tìm dòng điện đó, và giá trị hiệu dụng của dòng điện qua biến áp. (b) Nhiệt toả ra trong cuộn dây khi đó gấp bao nhiêu lần so với một dòng không đổi $\qty{0.10}{A}$? (c) Tụ điện được làm lớn gấp mười, nên điện áp gợn sóng giảm còn $\qty{0.10}{V}$. Gần đỉnh, tại thời điểm cách đỉnh một khoảng $t$, nguồn thấp hơn giá trị đỉnh chừng $V_\mathrm{p}(\omega t)^2/2$, với $V_\mathrm{p} = \qty{12.7}{V}$ là biên độ của nguồn. Ước lượng độ dài mới của một xung, dòng điện trong xung, và nhiệt trong cuộn dây.
:::

## Bên trong bộ sạc điện thoại

::: exercise exr:dio-holdup {level=2 kind=context}
Tụ lọc nguồn $\qty{10}{\mu F}$ của bộ sạc ở @sec:dio-charger còn giúp bộ sạc vượt qua một lần mất điện lưới ngắn. Bộ sạc lấy $\qty{12}{W}$, và tầng chuyển mạch của nó vẫn làm việc chừng nào tụ điện còn trên $\qty{100}{V}$. (a) Lần mất điện bắt đầu ở điểm thấp nhất của gợn sóng, $\qty{285}{V}$. Đầu ra giữ được ở $\qty{5.0}{V}$ trong bao lâu? (b) So sánh với chu kì của điện lưới. (c) Vì sao thời gian này không phụ thuộc vào hiệu điện thế ở đầu ra?
:::

::: exercise exr:dio-charger-losses {level=1 kind=computation}
Một bộ sạc cho $\qty{10}{W}$ và biến 88 % công suất vào thành công suất ra. (a) Tìm công suất vào và công suất hao phí. (b) Điốt ở đầu ra là một điốt Schottky tiêu hao $\qty{0.80}{W}$. Người ta thay nó bằng một tranzito chỉ tiêu hao $\qty{0.04}{W}$. Tìm hiệu suất mới, nếu mọi thứ khác không đổi. (c) Công suất hao phí đi đâu, và vì sao điều đó quan trọng với một bộ sạc nằm trong vỏ nhựa kín?
:::

## Điốt Zener, LED và điốt quang

::: exercise exr:dio-led-battery {level=1 kind=computation}
Cần cho một LED đỏ TLDR5800 sáng ở $\qty{10}{mA}$ bằng hai pin AA mắc nối tiếp, $\qty{3.0}{V}$. (a) Tìm điện trở mắc nối tiếp, lấy $\qty{1.8}{V}$ cho LED. (b) Pin yếu dần, chỉ còn $\qty{2.4}{V}$. Khi đó dòng điện bằng bao nhiêu? (c) Tìm dòng điện trên $\qty{3.0}{V}$ với một LED ở đầu trên của khoảng tản mát, $\qty{2.2}{V}$. So sánh với @ex:dio-led-resistor trên $\qty{5.0}{V}$, và giải thích vì sao nguồn lớn hơn giữ dòng điện ổn định hơn.
:::

::: exercise exr:dio-zener-design {level=2 kind=context}
Một cảm biến cần $\qty{5.1}{V}$ với dòng đến $\qty{2.0}{mA}$. Một BZX55C5V1 tạo ra điện áp này từ pin $\qty{9}{V}$; pin giảm từ $\qty{9.6}{V}$ khi mới xuống $\qty{7.0}{V}$ khi gần hết. Điốt cần giữ ít nhất $\qty{3.0}{mA}$, quá chỗ gập một khoảng xa. (a) Tìm điện trở mắc nối tiếp lớn nhất còn bảo đảm điều đó ở $\qty{7.0}{V}$ và đủ tải, rồi chọn một giá trị thông dụng. (b) Với điện trở ấy, tìm công suất lớn nhất trên điốt, và dòng điện mà pin cung cấp. (c) Điện áp ra thay đổi bao nhiêu giữa lúc không tải và lúc đủ tải, với $r_\mathrm{z} = \qty{35}{Ω}$? (d) Ở những dòng cỡ này, pin cho khoảng $\qty{600}{mA h}$ (@fig:ckt-capacity). Pin dùng được bao lâu? Vì sao nguồn chuẩn Zener là lựa chọn kém cho một cảm biến ngủ gần như suốt thời gian?
:::

::: exercise exr:dio-led-colour {level=2 kind=data}
Ba LED lấy từ các bảng thông số của chương này [@vishay2015redled; @vishay2023greenled]: LED đỏ TLDR5800 ở $\qty{648}{nm}$ với $\qty{1.8}{V}$, LED đỏ TLHR4400 ở gần $\qty{620}{nm}$ với $\qty{2.0}{V}$, và LED xanh lục TLHG4400 ở $\qty{565}{nm}$ với $\qty{2.4}{V}$, đều ở $\qty{20}{mA}$. (a) Với mỗi LED, tìm $hc/(e\lambda)$ và hiệu $V_\mathrm{F} - hc/(e\lambda)$. (b) Với ba LED này, @eq:dio-colour đúng đến mức nào? (c) Một LED vàng phát ánh sáng ở gần $\qty{590}{nm}$. Ước lượng điện áp thuận của nó.
:::

::: exercise exr:dio-photodiode-voc {level=3 kind=derivation}
(a) Một điốt quang được chiếu sáng, ánh sáng giải phóng dòng điện $I_\mathrm{ph}$, và không có gì nối vào điốt. Dùng @eq:dio-shockley với $n = 1$, chứng minh rằng hiệu điện thế của nó là $V_\mathrm{oc} = V_\mathrm{T}\ln(I_\mathrm{ph}/I_\mathrm{S} + 1)$. Chứng minh rằng khi $I_\mathrm{ph} \gg I_\mathrm{S}$, mỗi lần ánh sáng mạnh gấp mười thì hiệu điện thế tăng thêm $\qty{59}{mV}$. (b) BPW34 cho $\qty{350}{mV}$ ở $\qty{47}{\mu A}$ [@vishay2011bpw34]. Tìm $I_\mathrm{S}$, và $V_\mathrm{oc}$ ở $\qty{10}{lx}$ và ở $\qty{10}{klx}$ ánh sáng đèn, với $\qty{75}{\mu A}$ cho mỗi klx. (c) Cũng dòng $\qty{47}{\mu A}$ ấy được cho ứng với $\qty{1}{mW}$ trên mỗi xentimét vuông ở $\qty{950}{nm}$, chiếu lên cửa sổ $\qty{7.5}{mm^2}$. Tìm dòng điện ứng với mỗi oát ánh sáng, và tỉ lệ số photon tạo ra được một electron.
:::

## Thực hành: đường đặc trưng của điốt

::: exercise exr:dio-lab-resolution {level=2 kind=estimation}
Trong @lab:dio-iv, mỗi bước của một đầu vào là $\qty{4.83}{mV}$. (a) Một cặp số đọc cho $V_\mathrm{A} - V_\mathrm{D} = \qty{33}{mV}$ với $R = \qty{10}{kΩ}$. Tìm dòng điện, và sai số tỉ đối của nó nếu mỗi số đọc có thể lệch nửa bước. (b) Với $n = 2{,}0$, sai số ấy của dòng điện ứng với sai số bao nhiêu về hiệu điện thế dọc theo đường đặc trưng? (c) Giá trị trung bình của 100 số đọc chính xác đến khoảng $\qty{1.5}{mV}$. Làm lại (a) và (b). (d) Vì sao bài thực hành bỏ các dòng có $V_\mathrm{A} - V_\mathrm{D}$ dưới $\qty{20}{mV}$?
:::

::: exercise exr:dio-lab-fit {level=2 kind=data}
Bốn dòng trong bản ghi mẫu của 1N4148 ở @lab:dio-iv cho $(V_\mathrm{D}, I)$ = $(\qty{0.311}{V}, \qty{3.3}{\mu A})$, $(\qty{0.429}{V}, \qty{30.2}{\mu A})$, $(\qty{0.548}{V}, \qty{300}{\mu A})$ và $(\qty{0.650}{V}, \qty{1999}{\mu A})$. (a) Ở $\qty{25}{°C}$, tìm $n$ từ dòng thứ nhất và dòng thứ ba, rồi từ dòng thứ hai và dòng thứ tư. (b) Tìm $I_\mathrm{S}$ từ dòng thứ ba. (c) Phòng ở $\qty{30}{°C}$ chứ không phải $\qty{25}{°C}$. Tìm lại $n$. (d) Nguồn thực ra là $\qty{5.00}{V}$, không phải $\qty{4.95}{V}$ đã dùng để đổi số đọc ra vôn. Điều đó ảnh hưởng thế nào đến $n$ và đến các dòng điện?
:::
