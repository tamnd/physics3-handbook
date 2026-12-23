---
title: Động cơ Stirling
source: content/T1-thermal-physics/06-engines/03-eng-stirling.md
source_hash: "19be1102"
translator: agent
reviewed_by: ""
---

Động cơ có chạy được khi lửa nằm bên ngoài xilanh không? Năm 1816, Robert Stirling, một mục sư người Scotland, được cấp bằng sáng chế cho một loại động cơ mới. Trong động cơ ấy, cùng một lượng không khí luôn bị nhốt bên trong, được nung nóng và làm nguội qua thành bình [@walker1980]. Máy hơi nước thời ấy có thể nổ nồi hơi, còn động cơ của ông không cần nồi hơi. Ngày nay, phiên bản đồ chơi của nó chạy trên một cốc nước nóng, và đó là động cơ trong bài thực hành của chương này.

## Chu trình Stirling

**Chu trình Stirling** lí tưởng đưa $n$ mol khí lí tưởng đi giữa hai thể tích $V_\mathrm{min}$ và $V_\mathrm{max}$, và giữa hai nhiệt độ $T_\mathrm{c}$ và $T_\mathrm{h}$. Nó có bốn bước (@fig:eng-stirling b).

- 1 sang 2: khí bị nén từ $V_\mathrm{max}$ xuống $V_\mathrm{min}$ ở nhiệt độ không đổi $T_\mathrm{c}$, và nhả nhiệt cho nguồn lạnh.
- 2 sang 3: khí được nung nóng từ $T_\mathrm{c}$ lên $T_\mathrm{h}$ ở thể tích không đổi $V_\mathrm{min}$.
- 3 sang 4: khí nở từ $V_\mathrm{min}$ tới $V_\mathrm{max}$ ở nhiệt độ không đổi $T_\mathrm{h}$, và nhận nhiệt từ nguồn nóng.
- 4 sang 1: khí được làm nguội từ $T_\mathrm{h}$ xuống $T_\mathrm{c}$ ở thể tích không đổi $V_\mathrm{max}$.

Các bước có thể tích không đổi không sinh công. Trên hai đường đẳng nhiệt, công tính theo @eq:hwk-isothermal-work. Khí sinh công $nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})$ trên đường đẳng nhiệt nóng, và nhận công $nRT_\mathrm{c}\ln(V_\mathrm{max}/V_\mathrm{min})$ trên đường đẳng nhiệt lạnh. Vậy trong một vòng
$$ W_\mathrm{out} = nR\,(T_\mathrm{h} - T_\mathrm{c}) \ln\frac{V_\mathrm{max}}{V_\mathrm{min}} . $$ {#eq:eng-stirling-work}
Công tỉ lệ với độ chênh nhiệt độ. Trên đường đẳng nhiệt $\Delta U = 0$, nên nhiệt lượng lấy từ nguồn nóng ở bước 3 sang 4 bằng công của bước ấy, $nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})$.

## Bộ hồi nhiệt

Hai bước có thể tích không đổi cũng chuyển nhiệt. Ở bước 4 sang 1, khí nhả ra $C_V(T_\mathrm{h} - T_\mathrm{c})$, và ở bước 2 sang 3, nó nhận vào đúng lượng ấy. Nếu nhiệt lượng này lấy từ ngọn lửa rồi đi sang phía lạnh, nó chỉ đi xuyên qua động cơ mà không sinh công.

Lời giải của Stirling là *bộ hồi nhiệt*, một nút lưới kim loại mịn đặt trên đường đi của khí giữa phía nóng và phía lạnh. Khi khí nóng chảy qua lưới về phía lạnh, nó để lại nhiệt trong lưới. Trên đường quay về, khí lạnh lấy lại nhiệt ấy. Với bộ hồi nhiệt hoàn hảo, ngọn lửa chỉ cấp nhiệt cho đường đẳng nhiệt nóng, và hiệu suất là
$$ \eta = \frac{nR\,(T_\mathrm{h} - T_\mathrm{c})\ln(V_\mathrm{max}/V_\mathrm{min})}{nRT_\mathrm{h}\ln(V_\mathrm{max}/V_\mathrm{min})} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}} . $$
Tỉ số thể tích bị giản ước, $n$ và loại khí cũng vậy. Chỉ còn lại hai nhiệt độ. @sec:eng-carnot sẽ chỉ ra rằng không động cơ nào chạy giữa hai nguồn nhiệt làm được tốt hơn.

## Động cơ đồ chơi trên cốc nước

Động cơ Stirling đồ chơi là một hộp thấp và rộng, đậy bằng một tấm kim loại ở đáy và một tấm ở trên (@fig:eng-stirling a). Khi đặt trên cốc nước nóng, tấm dưới là phía nóng, còn tấm trên, nằm trong không khí của phòng, là phía lạnh. Bên trong, một đĩa xốp nhẹ gọi là *pit-tông dời khí* gần như lấp đầy hộp. Khi đĩa đi lên, nó đẩy không khí xuống tấm nóng, và khi đĩa đi xuống, nó đẩy không khí lên tấm lạnh. Một *pit-tông công tác* nhỏ nằm trong ống trên nắp. Không khí nóng thì đẩy nó ra, không khí nguội thì kéo nó vào. Tay quay làm bánh đà quay, và nó cho pit-tông dời khí đi trước pit-tông công tác một phần tư vòng.

::: figure fig:eng-stirling {fig=t1-06-stirling width=1 interactive=eng-stirling}
(a) Động cơ Stirling đồ chơi trên cốc nước nóng, vẽ theo mặt cắt và không theo tỉ lệ. Pit-tông dời khí bằng xốp đưa không khí qua lại giữa tấm nóng ở dưới và tấm lạnh ở trên. Pit-tông công tác ở trên làm bánh đà quay. (b) Chu trình Stirling lí tưởng của động cơ đồ chơi ở @ex:eng-toy trên giản đồ $p$-$V$. Phần tô màu là công trong một vòng, khoảng \qty{32}{mJ}.
:::

Pit-tông công tác chỉ quét một thể tích nhỏ, vài xentimét khối so với \qty{80}{cm^3} không khí trong hộp. Vì thế tỉ số thể tích gần bằng 1. Khe hở quanh pit-tông dời khí là một bộ hồi nhiệt kém, vì không khí chảy vòng qua xốp chứ không chảy xuyên qua lưới.

::: example ex:eng-toy (Công của động cơ đồ chơi trong một vòng)
Một động cơ đồ chơi chứa không khí có thể tích thay đổi giữa \qty{80}{cm^3} và \qty{82}{cm^3}, ở khoảng \qty{101}{kPa}. Tấm nóng của nó ở \qty{70}{°C}, tấm lạnh ở \qty{20}{°C}. Coi nó như một chu trình Stirling lí tưởng, tìm công trong một vòng. Tìm hiệu suất khi có bộ hồi nhiệt hoàn hảo và khi không có bộ hồi nhiệt.

*Giải.* Các nhiệt độ là $T_\mathrm{h} = \qty{343}{K}$ và $T_\mathrm{c} = \qty{293}{K}$. Tính lượng không khí ở nhiệt độ trung bình \qty{318}{K}:
$$ n = \frac{pV}{RT} = \frac{\qty{101e3}{Pa} \times \qty{82e-6}{m^3}}{\qty{8.314}{J/(mol.K)} \times \qty{318}{K}} = \qty{3.133e-3}{mol} . $$
Theo @eq:eng-stirling-work, với $\ln(82/80) = 0{,}02469$,
$$ W_\mathrm{out} = \qty{3.133e-3}{mol} \times \qty{8.314}{J/(mol.K)} \times \qty{50}{K} \times 0.02469 = \qty{0.0322}{J} . $$
Đường đẳng nhiệt nóng nhận vào $nRT_\mathrm{h}\ln(82/80) = \qty{0.2206}{J}$, nên với bộ hồi nhiệt hoàn hảo, $\eta = 0{,}0322/0{,}2206 = 0{,}146$, đúng bằng $1 - 293/343$. Khi không có bộ hồi nhiệt, ngọn lửa còn phải làm không khí nóng thêm \qty{50}{K} ở thể tích không đổi, tốn $C_V\,\Delta T = \tfrac52 nR \times \qty{50}{K} = \qty{3.26}{J}$. Khi đó $\eta = 0{,}0322/(0{,}2206 + 3{,}26) = 0{,}0093$.

*Kiểm tra.* Ở hai vòng mỗi giây, động cơ lí tưởng cho \qty{64}{mW}, cỡ công suất của một đèn LED nhỏ. Đồ chơi thật cho ít hơn nhiều, vì ma sát ở tay quay và ở chỗ kín khít của pit-tông lấy đi phần lớn công. Vì thế nó dừng ngay khi bạn chạm vào bánh đà.
:::

Động cơ đồ chơi phí gần hết nhiệt lượng, và với đồ chơi thì điều đó không quan trọng. Ở động cơ Stirling thật, chính bộ hồi nhiệt tốt mới làm cho nó đáng chế tạo.

::: check chk:eng-stirling
1. Một chu trình Stirling lí tưởng đưa \qty{0.010}{mol} khí đi giữa \qty{400}{K} và \qty{300}{K}, và giữa hai thể tích có tỉ số bằng 2. Tìm công trong một vòng.
2. Tìm hiệu suất của nó khi có bộ hồi nhiệt hoàn hảo.
3. Khí là không khí, với $C_V = \tfrac52 nR$. Tìm hiệu suất khi không có bộ hồi nhiệt.
4. Vì sao động cơ đồ chơi quay chậm dần khi cốc nước nguội đi?
:::
