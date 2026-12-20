---
title: Công suất trong mạch điện xoay chiều
source: content/E1-electricity-and-magnetism/11-inductance-ac/06-lac-power.md
source_hash: "621112f6"
translator: agent
reviewed_by: ""
---

Một bóng đèn và động cơ của một cái quạt đều lấy năng lượng từ lưới điện, nhưng dòng điện của động cơ không cùng nhịp với điện áp. Trong mục này, ta tìm công suất trung bình của một mạch điện xoay chiều. Ta cũng thấy vì sao một phần của dòng điện có thể chạy qua chạy lại mà không chuyển năng lượng. Sau đó ta trở lại với máy biến áp và thấy vì sao lưới điện truyền công suất ở điện áp cao.

## Công suất trung bình và giá trị hiệu dụng

Công suất mà một phần của mạch nhận tại mỗi thời điểm là $p = VI$, như với dòng điện không đổi (Chương 6). Trong một điện trở, với $I = I_0\cos(\omega t)$ và $V = RI$,
$$ p = RI_0^2\cos^2(\omega t) = \frac{RI_0^2}{2}\left(1 + \cos 2\omega t\right) . $$
Công suất dao động giữa không và $RI_0^2$ với tần số gấp đôi tần số của nguồn, và nó không bao giờ âm, @fig:lac-power-curves (a). Trung bình của $\cos 2\omega t$ trong một chu kì bằng không, nên trung bình của $\cos^2$ bằng một nửa (math3:N1, Chương 10), và công suất trung bình là
$$ P = \frac12 RI_0^2 . $$
Một dòng điện không đổi $I$ cho công suất $RI^2$. Vậy một dòng điện xoay chiều làm nóng một điện trở giống như một dòng điện không đổi $I_0/\sqrt{2}$. Đó là **giá trị hiệu dụng** của dòng điện, căn bậc hai của trung bình bình phương của nó:
$$ I_\mathrm{rms} = \sqrt{\overline{I^2}} = \frac{I_0}{\sqrt{2}} , \qquad V_\mathrm{rms} = \frac{V_0}{\sqrt{2}} . $$ {#eq:lac-rms}
Dấu gạch ngang phía trên chỉ trung bình trong một chu kì. Thừa số $\sqrt{2}$ chỉ đúng cho một sóng hình sin. @fig:lac-rms vẽ quy tắc này. Với các giá trị hiệu dụng, công suất của một điện trở có cùng dạng như với dòng điện không đổi: $P = V_\mathrm{rms}I_\mathrm{rms} = RI_\mathrm{rms}^2$.

::: figure fig:lac-rms {fig=e1-11-rms width=0.8}
Giá trị hiệu dụng của một sóng hình sin, vẽ theo ba bước. Điện áp $V/V_0 = \cos(\omega t)$ (nét màu) được bình phương thành $\cos^2(\omega t)$ (nét liền), không bao giờ âm. Trung bình của nó trong một chu kì là $1/2$ (nét chấm). Căn bậc hai của trung bình đó là $1/\sqrt{2} = 0{,}707$ (nét đứt).
:::

Điện áp và dòng điện của lưới điện được cho bằng giá trị hiệu dụng. Một đồng hồ vạn năng ở thang đo xoay chiều chỉ giá trị hiệu dụng của một sóng hình sin. Lưới điện $\qty{230}{V}$ có biên độ $\sqrt{2}\times\qty{230}{V} = \qty{325}{V}$, và điện áp của nó đi qua không một trăm lần mỗi giây.

## Cuộn dây và tụ điện không nhận công suất trung bình

Trong một cuộn dây, điện áp sớm hơn dòng điện một phần tư chu kì: với $I = I_0\cos(\omega t)$, ta có $V = -\omega LI_0\sin(\omega t)$. Khi đó
$$ p = VI = -\omega LI_0^2\sin(\omega t)\cos(\omega t) = -\frac{\omega LI_0^2}{2}\sin 2\omega t . $$
Đại lượng này dương trong một phần tư chu kì và âm trong phần tư tiếp theo, và trung bình của nó bằng không, @fig:lac-power-curves (b). Khi độ lớn của dòng điện tăng, cuộn dây nhận năng lượng và tích trữ nó trong từ trường của mình, $\tfrac12 LI^2$ (@sec:lac-energy). Khi dòng điện giảm, cuộn dây trả năng lượng lại cho nguồn. Một tụ điện làm điều tương tự với năng lượng của điện trường của nó. Một cuộn dây hay tụ điện lí tưởng không nhận công suất trung bình, dù có dòng điện chạy qua nó.

::: figure fig:lac-power-curves {fig=e1-11-power-curves width=1}
Công suất $p = VI$ của một phần tử tại mỗi thời điểm (nét màu), chia cho $V_0I_0$, theo $t/T$, cùng với điện áp (nét liền) và dòng điện (nét đứt). Đường nét chấm là công suất trung bình. (a) Một điện trở: công suất không bao giờ âm, và trung bình của nó là $1/2$. (b) Một cuộn dây: công suất lần lượt dương rồi âm, và trung bình của nó bằng không. (c) Một dòng điện trễ pha so với điện áp một góc $\varphi = 60^\circ$: trung bình là $\tfrac12\cos\varphi = 1/4$.
:::

## Hệ số công suất

::: derivation der:lac-power (Công suất trung bình của một mạch điện xoay chiều)
Cho nguồn có $V = V_0\cos(\omega t)$ và đẩy dòng điện $I = I_0\cos(\omega t - \varphi)$. Với $\cos\alpha\cos\beta = \tfrac12[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$,
$$ p = V_0I_0\cos(\omega t)\cos(\omega t - \varphi) = \frac{V_0I_0}{2}\left[\cos\varphi + \cos(2\omega t - \varphi)\right] . $$
Số hạng thứ hai có trung bình bằng không. Vậy công suất trung bình là
$$ P = \frac{V_0I_0}{2}\cos\varphi = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi . $$ {#eq:lac-power}
:::

Thừa số $\cos\varphi$ là **hệ số công suất** của mạch. Nó bằng 1 với một điện trở và bằng 0 với một cuộn dây hay tụ điện lí tưởng. Với mạch RLC nối tiếp, @eq:lac-z-size cho $\cos\varphi = R/|Z|$. Với $V_\mathrm{rms} = |Z|I_\mathrm{rms}$, @eq:lac-power trở thành $P = RI_\mathrm{rms}^2$: toàn bộ công suất trung bình đi vào điện trở.

Xét mạch của @ex:lac-driven. Khi cộng hưởng, $I_\mathrm{rms} = \qty{0.10}{A}/\sqrt{2}$ và $P = RI_\mathrm{rms}^2 = \qty{50}{mW}$. Ở $\qty{2.00}{kHz}$, hệ số công suất là $R/|Z| = 0{,}212$ và biên độ dòng điện là $\qty{21.2}{mA}$, nên $P = \tfrac12 R I_0^2 = \qty{2.25}{mW}$. Một nửa công suất cực đại, $\qty{25}{mW}$, đạt được tại các điểm nửa công suất của @eq:lac-half-power, đúng như tên gọi của chúng.

Các kĩ sư vẽ hệ số công suất thành một tam giác vuông, @fig:lac-power-triangle. Cạnh dài nhất là $V_\mathrm{rms}I_\mathrm{rms}$, công suất biểu kiến, tính bằng vôn ampe. Cạnh hợp với nó góc $\varphi$ là công suất trung bình $P$, tính bằng oát. Cạnh thứ ba, $V_\mathrm{rms}I_\mathrm{rms}\sin\varphi$, là công suất phản kháng. Nó đo năng lượng chạy qua chạy lại giữa nguồn với các cuộn dây và tụ điện. Công ty điện lực phải tải toàn bộ dòng điện, nên họ thường tính thêm tiền với những khách hàng lớn có hệ số công suất thấp.

::: figure fig:lac-power-triangle {fig=e1-11-power-triangle width=0.7}
Tam giác công suất của động cơ trong @ex:lac-motor. Cạnh dài nhất là công suất biểu kiến $V_\mathrm{rms}I_\mathrm{rms} = \qty{1875}{V.A}$. Cạnh hợp với nó góc $\varphi = 36{,}9^\circ$ là công suất trung bình, $\qty{1500}{W}$. Cạnh thứ ba là công suất phản kháng, $\qty{1125}{V.A}$. Một tụ điện mắc song song nhận một công suất phản kháng trái dấu, và triệt tiêu nó.
:::

::: example ex:lac-motor (Hệ số công suất của một động cơ)
Một động cơ nhận công suất trung bình $\qty{1.50}{kW}$ từ lưới điện $\qty{230}{V}$, $\qty{50}{Hz}$. Hệ số công suất của nó là 0,80, với dòng điện trễ pha so với điện áp. Tìm dòng điện, và so sánh nó với dòng điện của một lò sưởi điện cùng công suất. Tụ điện nào mắc song song với động cơ đưa hệ số công suất lên 1?

Ước lượng trước: một lò sưởi $\qty{1.5}{kW}$ nhận khoảng $\qty{1500}{W}/\qty{230}{V}$, gần $\qty{6.5}{A}$, và động cơ nhận nhiều hơn $1/0{,}80$ lần.

@eq:lac-power cho
$$ I_\mathrm{rms} = \frac{P}{V_\mathrm{rms}\cos\varphi} = \frac{\qty{1500}{W}}{\qty{230}{V}\times0.80} = \qty{8.15}{A} . $$
Lò sưởi nhận $\qty{1500}{W}/\qty{230}{V} = \qty{6.52}{A}$. Với động cơ, dây dẫn tải dòng điện lớn hơn 25 phần trăm, và mất công suất thành nhiệt gấp $1{,}25^2 = 1{,}56$ lần.

Tách phasor dòng điện của động cơ thành một phần cùng pha với điện áp và một phần trễ hơn điện áp một phần tư chu kì. Với $\cos\varphi = 0{,}80$, ta có $\sin\varphi = 0{,}60$, nên hai phần là $\qty{8.15}{A}\times0{,}80 = \qty{6.52}{A}$ và $\qty{8.15}{A}\times0{,}60 = \qty{4.89}{A}$. Một tụ điện nhận một dòng điện sớm hơn điện áp một phần tư chu kì. Nếu dòng điện của nó cũng là $\qty{4.89}{A}$, nó triệt tiêu phần thứ hai, và lưới điện chỉ phải tải $\qty{6.52}{A}$. Vậy tụ điện cần có
$$ X_C = \frac{\qty{230}{V}}{\qty{4.89}{A}} = \qty{47.0}{\Omega} , $$
$$ C = \frac{1}{2\pi fX_C} = \frac{1}{2\pi\times\qty{50}{Hz}\times\qty{47.0}{\Omega}} = \qty{67.7}{\mu F} . $$
Động cơ vẫn nhận $\qty{8.15}{A}$, nhưng bây giờ $\qty{4.89}{A}$ trong đó chạy qua lại giữa động cơ và tụ điện, chứ không chạy trên dây dẫn từ lưới điện.
:::

## Trở lại máy biến áp

Máy biến áp lí tưởng của @eq:lac-transformer cho $V_2/V_1 = N_2/N_1$. Nó không mất năng lượng, nên công suất trung bình đi vào cuộn sơ cấp đi ra từ cuộn thứ cấp, $V_1I_1 = V_2I_2$ tính theo giá trị hiệu dụng. Vậy các dòng điện biến đổi theo chiều ngược lại:
$$ \frac{I_2}{I_1} = \frac{N_1}{N_2} . $$ {#eq:lac-transformer-current}
Một máy biến áp tăng điện áp lên mười lần thì giảm dòng điện đi mười lần. Một máy biến áp thật mất một ít công suất theo bốn cách. Dòng điện làm nóng đồng của các cuộn dây, $RI^2$ ở mỗi cuộn. Từ thông biến thiên tạo ra các dòng điện xoáy chạy vòng trong lõi sắt (Chương 10), và chúng làm nóng lõi. Lõi là một chồng lá thép mỏng có lớp phủ cách điện, để các dòng điện xoáy phải đi một đường dài có điện trở lớn. Sự từ hoá của sắt trễ so với từ trường (Chương 9), và mỗi chu kì của từ trường biến một ít năng lượng thành nhiệt trong sắt. Cuối cùng, một phần từ thông của cuộn sơ cấp không đi qua cuộn thứ cấp. Từ thông tản này làm tỉ số $V_2/V_1$ nhỏ hơn $N_2/N_1$, như bài thực hành ở @sec:lac-transformer-lab cho thấy.

Lưới điện dùng máy biến áp để truyền công suất ở điện áp cao, @fig:lac-transmission (a).

::: example ex:lac-line (Vì sao lưới điện dùng điện áp cao)
Một nhà máy điện đưa $\qty{10}{MW}$ vào một đường dây có điện trở tổng cộng $\qty{5.0}{\Omega}$, với dòng điện cùng pha với điện áp. Tìm công suất mất trên đường dây khi điện áp hiệu dụng là $\qty{10}{kV}$, và khi nó là $\qty{400}{kV}$.

Ở $\qty{10}{kV}$, dòng điện là $P/V = \qty{10}{MW}/\qty{10}{kV} = \qty{1000}{A}$, và đường dây mất
$$ RI^2 = \qty{5.0}{\Omega}\times(\qty{1000}{A})^2 = \qty{5.0}{MW} , $$
tức là một nửa công suất. Ở $\qty{400}{kV}$, dòng điện là $\qty{25}{A}$, và đường dây mất
$$ RI^2 = \qty{5.0}{\Omega}\times(\qty{25}{A})^2 = \qty{3.1}{kW} , $$
tức là ba phần mười nghìn. Với một công suất cho trước, dòng điện tỉ lệ nghịch với điện áp, và hao phí tỉ lệ nghịch với bình phương điện áp.
:::

::: figure fig:lac-transmission {fig=e1-11-transmission width=1}
(a) Lưới điện. Một máy biến áp nâng điện áp của máy phát lên $\qty{400}{kV}$ cho đường dây dài. Các máy biến áp gần thị trấn hạ nó xuống theo từng bậc tới điện áp của các hộ gia đình. (b) Phần công suất mất trên một đường dây $\qty{5.0}{\Omega}$ tải $\qty{10}{MW}$, theo điện áp hiệu dụng của đường dây, trên thang logarit. Đường thẳng có hệ số góc $-2$. Các chấm là hai điện áp của @ex:lac-line.
:::

Một máy biến áp chỉ hoạt động với một dòng điện biến thiên, và đây là một lí do khiến lưới điện dùng dòng điện xoay chiều.

::: check chk:lac-power
1. Một lò sưởi điện nhận $\qty{2.0}{kW}$ từ lưới điện $\qty{230}{V}$. Tìm giá trị hiệu dụng và biên độ của dòng điện qua nó.
2. Một cuộn dây lí tưởng được nối với một nguồn xoay chiều, và một dòng điện hiệu dụng $\qty{1.0}{A}$ chạy qua. Vì sao cuộn dây không nhận công suất trung bình?
3. Một mạch nhận dòng điện hiệu dụng $\qty{2.0}{A}$ ở điện áp hiệu dụng $\qty{120}{V}$, với hệ số công suất 0,50. Tìm công suất trung bình và công suất phản kháng.
:::
