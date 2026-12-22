---
title: Máy biến áp
source: content/E1-electricity-and-magnetism/10-faraday-law/06-far-transformer.md
source_hash: "46c23aaa"
translator: agent:m1ch07
reviewed_by: ""
---

Điện thoại của bạn sạc ở \qty{5}{V}, nhưng ổ cắm trên tường cho \qty{230}{V} (\qty{220}{V} ở Việt Nam và một số nước khác; \qty{120}{V} ở Bắc Mĩ). Các đường dây tải điện đi xa có điện áp \qty{400}{kV} hoặc hơn, còn máy phát điện trong nhà máy điện cho một suất điện động cỡ \qty{20}{kV}. Giữa hai mức điện áp liền nhau có một máy biến áp, và nó hoạt động nhờ định luật Faraday.

## Hai cuộn dây trên một lõi

Một máy biến áp gồm hai cuộn dây quấn trên một lõi sắt kín, @fig:far-transformer. Cuộn sơ cấp, có $N_\text{p}$ vòng, được nối với một nguồn xoay chiều. Cuộn thứ cấp, có $N_\text{s}$ vòng, được nối với tải. Sắt dẫn gần như toàn bộ từ thông đi vòng quanh lõi (Chương 9), nên cùng một từ thông $\Phi_B$ đi qua mọi vòng của cả hai cuộn dây. Khi từ thông biến thiên, mỗi vòng của cuộn nào cũng có cùng suất điện động, $-\mathrm{d}\Phi_B/\mathrm{d}t$.

::: figure fig:far-transformer {fig=e1-10-transformer width=0.8}
Một máy biến áp. Một cuộn sơ cấp $N_\text{p}$ vòng và một cuộn thứ cấp $N_\text{s}$ vòng được quấn trên một lõi sắt kín, làm bằng những lá mỏng cách điện. Dòng điện biến thiên trong cuộn sơ cấp tạo ra một từ thông biến thiên $\Phi_B$, từ thông này đi vòng quanh lõi và qua mọi vòng của cả hai cuộn dây.
:::

::: derivation der:far-transformer (Tỉ số của các hiệu điện thế)
Coi các cuộn dây không có điện trở, và lõi không mất năng lượng. Đây là **máy biến áp** ở [dạng lí tưởng]{.idx key="máy biến áp!lí tưởng"}. Khi đó, trong cuộn sơ cấp, điện áp của nguồn phải bằng suất điện động của cuộn dây tại mỗi thời điểm, có độ lớn $V_\text{p} = N_\text{p}\,\mathrm{d}\Phi_B/\mathrm{d}t$. Trong cuộn thứ cấp, suất điện động là $N_\text{s}\,\mathrm{d}\Phi_B/\mathrm{d}t$. Vậy tỉ số các điện áp bằng tỉ số số vòng:
$$ \frac{V_\text{s}}{V_\text{p}} = \frac{N_\text{s}}{N_\text{p}} . $$ {#eq:far-transformer}
:::

::: lean der:far-transformer
Lean kiểm tra phép suy ra này với $N_\text{p} \ne 0$, $N_\text{s} \ne 0$ và tốc độ biến thiên của từ thông $\mathrm{d}\Phi_B/\mathrm{d}t \ne 0$. Với $V_\text{p} = N_\text{p}\,\mathrm{d}\Phi_B/\mathrm{d}t$ và $V_\text{s} = N_\text{s}\,\mathrm{d}\Phi_B/\mathrm{d}t$, nó chỉ ra @eq:far-transformer. Với $I_\text{p} \ne 0$ và $V_\text{p}I_\text{p} = V_\text{s}I_\text{s}$, nó chỉ ra $I_\text{s}/I_\text{p} = N_\text{p}/N_\text{s}$. Nó cũng chỉ ra rằng một từ thông không đổi không cho suất điện động nào ở cuộn thứ cấp. Hai hiệu điện thế của máy biến áp lí tưởng là các giả thiết trong Lean.
:::

Một cuộn thứ cấp có nhiều vòng hơn cuộn sơ cấp [làm tăng điện áp]{.idx key="máy biến áp!tăng áp"}, và một cuộn có ít vòng hơn [làm giảm điện áp]{.idx key="máy biến áp!hạ áp"}. Với một dòng điện không đổi trong cuộn sơ cấp, từ thông không biến thiên, và cuộn thứ cấp hoàn toàn không có suất điện động. Một máy biến áp chỉ hoạt động với dòng điện xoay chiều, hoặc với một dòng điện biến thiên theo cách khác.

Cái gì quyết định các dòng điện? Máy biến áp lí tưởng không mất năng lượng, nên công suất đi vào bằng công suất đi ra, $V_\text{p}I_\text{p} = V_\text{s}I_\text{s}$, và tỉ số các dòng điện bằng nghịch đảo tỉ số số vòng. Định luật Lenz cho biết cơ chế. Khi không có tải, một dòng điện sơ cấp nhỏ tạo ra từ thông mà điện áp nguồn đòi hỏi. Khi cuộn thứ cấp đẩy một dòng điện chạy, từ trường của dòng điện đó chống lại sự biến thiên của từ thông. Từ thông vẫn phải cho suất điện động cân bằng với nguồn, nên cuộn sơ cấp lấy thêm dòng điện, cho tới khi từ trường thêm vào của nó triệt tiêu từ trường của dòng điện thứ cấp. Công suất truyền từ nguồn tới tải qua từ trường biến thiên trong lõi, không có dây dẫn nào nối hai cuộn dây.

::: example ex:far-transformer (Một máy biến áp từ 230 V xuống 12 V)
Lõi của một máy biến áp nhỏ có diện tích mặt cắt $A = \qty{4.0}{cm^2}$, và từ trường trong sắt có thể dao động tới đỉnh $B_0 = \qty{1.2}{T}$ trước khi sắt bão hòa (Chương 9). Tìm số vòng để biến đổi $\qty{230}{V}$ thành $\qty{12}{V}$ ở tần số $\qty{50}{Hz}$. Nhãn của các thiết bị xoay chiều ghi các giá trị hiệu dụng của Chương 11, bằng các giá trị đỉnh chia cho $\sqrt2$.

Từ thông trong lõi là $B_0A\sin\omega t$, với đỉnh $B_0A = \qty{1.2}{T} \times \qty{4.0e-4}{m^2} = \qty{4.8e-4}{Wb}$. Mỗi vòng có suất điện động $\omega B_0A\cos\omega t$, với giá trị hiệu dụng
$$ \frac{\omega B_0A}{\sqrt2} = \frac{2\pi \times \qty{50}{Hz} \times \qty{4.8e-4}{Wb}}{\sqrt2} = \qty{0.1066}{V} $$
trên mỗi vòng. Vậy cuộn sơ cấp cần $230/0{,}1066 \approx 2160$ vòng, và cuộn thứ cấp cần $12/0{,}1066 \approx 113$ vòng. Ít vòng hơn ở cuộn sơ cấp sẽ đẩy sắt vượt quá từ trường đỉnh của nó. Một bóng đèn $\qty{24}{W}$ ở cuộn thứ cấp lấy $\qty{24}{W}/\qty{12}{V} = \qty{2.0}{A}$, và khi đó cuộn sơ cấp lấy $\qty{24}{W}/\qty{230}{V} = \qty{0.10}{A}$.
:::

Một máy biến áp thực mất một phần năng lượng. Từ thông biến thiên tạo ra các [dòng điện Foucault]{.idx key="dòng điện Foucault!trong lõi máy biến áp"} trong sắt, đó là lí do lõi được làm bằng những lá mỏng cách điện, như trong @sec:far-eddy. Chương 11 tính các hao phí của một máy biến áp thực và đo một máy biến áp do bạn tự quấn.

## Lưới điện

Vì sao lại tải điện ở \qty{400}{kV}? Một đường dây truyền công suất $P = VI$, và điện trở $R$ của nó tiêu hao công suất $I^2R = P^2R/V^2$. Với cùng một công suất, điện áp gấp mười lần có nghĩa là dòng điện bằng một phần mười và hao phí bằng một phần trăm, @fig:far-loss-voltage.

::: estimate est:far-grid (Đường dây tải điện ở hai điện áp)
Một đường dây có điện trở $R = \qty{10}{\ohm}$, cỡ $\qty{300}{km}$ cáp nhôm dày, tải $P = \qty{500}{MW}$, công suất của một nhà máy điện lớn. Ở $V = \qty{400}{kV}$, dòng điện là $I = P/V = \qty{1.25e3}{A}$, và đường dây tiêu hao
$$ I^2R = (\qty{1.25e3}{A})^2 \times \qty{10}{\ohm} = \qty{16}{MW} , $$
khoảng ba phần trăm công suất. Ở $\qty{20}{kV}$, điện áp của máy phát điện, dòng điện sẽ lớn gấp 20 lần và hao phí lớn gấp 400 lần, $\qty{6.3}{GW}$: lớn hơn cả công suất mà đường dây tải. Đường dây không thể hoạt động ở điện áp đó.
:::

::: figure fig:far-loss-voltage {fig=e1-10-loss-voltage width=0.8}
Hao phí trên đường dây trong @est:far-grid, với $R = \qty{10}{\ohm}$ và $P = \qty{500}{MW}$, tính theo phần trăm công suất, theo điện áp. Cả hai thang đều là thang logarit. Hao phí $PR/V^2$ giảm 100 lần khi điện áp tăng 10 lần. Nó là 3,1 phần trăm ở \qty{400}{kV}, 41 phần trăm ở \qty{110}{kV} và 1250 phần trăm ở \qty{20}{kV}. Trong dải tô màu, công thức cho một hao phí lớn hơn công suất, điều mà không đường dây nào tải được. Dải này bắt đầu tại $V = \sqrt{PR} = \qty{71}{kV}$.
:::

Vì vậy [lưới điện]{.idx} tăng điện áp ở nhà máy điện và giảm điện áp trở lại ở gần người dùng, qua nhiều bậc, @fig:far-grid. Vào những năm 1880, [Thomas Edison]{.idx key="Edison, Thomas"} xây dựng các mạng điện dùng dòng điện một chiều ở khoảng \qty{110}{V}, các mạng này phải ở gần người dùng. Các mạng điện dùng dòng điện xoay chiều và máy biến áp, do [George Westinghouse]{.idx key="Westinghouse, George"} xây dựng với các bằng sáng chế của [Nikola Tesla]{.idx key="Tesla, Nikola"} và những người khác, có thể truyền điện đi xa, và tới những năm 1890 dòng điện xoay chiều đã thắng. Ngày nay các đường dây dài nhất tải dòng điện một chiều ở điện áp tới khoảng \qty{1100}{kV}, vì nó hao phí ít hơn trên một đường cáp dài. Ở mỗi đầu của một đường dây như vậy, các bộ biến đổi điện tử đổi dòng xoay chiều thành dòng một chiều và ngược lại, và vẫn là các máy biến áp tạo ra điện áp cao.

::: figure fig:far-grid {fig=e1-10-grid width=1}
Từ nhà máy điện tới ổ cắm. Một máy phát điện cho khoảng \qty{20}{kV}. Một máy biến áp tăng nó lên \qty{400}{kV} cho các đường dây dài. Các trạm biến áp hạ nó xuống \qty{110}{kV} và \qty{20}{kV} cho một vùng và một thị trấn, và một máy biến áp trên phố cho \qty{230}{V} tới các nhà. Dòng điện trong mỗi phần tỉ lệ nghịch với điện áp.
:::

::: check chk:far-transformer
1. Một máy biến áp có 1000 vòng ở cuộn sơ cấp và 50 vòng ở cuộn thứ cấp. Cuộn sơ cấp được nối với điện xoay chiều $\qty{230}{V}$. Tìm điện áp thứ cấp. Nó cho gì nếu cuộn sơ cấp được nối với một ắc quy ô tô $\qty{12}{V}$?
2. Trong @ex:far-transformer, cuộn thứ cấp đẩy một dòng điện $\qty{5.0}{A}$. Tìm dòng điện sơ cấp, với một máy biến áp lí tưởng.
3. Trong @est:far-grid, điện áp được nâng từ $\qty{400}{kV}$ lên $\qty{800}{kV}$. Hao phí trên đường dây thay đổi bao nhiêu lần?
:::
