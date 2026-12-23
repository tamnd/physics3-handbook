---
title: Nóng chảy, sôi, bay hơi
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/02-bol-phase-changes.md
source_hash: "24174bed"
translator: agent
reviewed_by: ""
---

Một ấm điện đun sôi một lít nước trong chưa đầy ba phút. Nếu cứ để đun tiếp, nó cần gần hai mươi phút nữa để nước sôi cạn. Một vũng nước trên đường khô hết trong một buổi chiều ở $\qty{30}{°C}$, mà không hề sôi. Cả ba việc đều cần năng lượng, và lượng năng lượng ấy lớn. Trong mục này ta theo dõi năng lượng đó, bằng nhiệt ẩn của T1 và dữ liệu của nước.

## Đường đun nóng của ấm điện

Đặt một nồi nước có nhiệt kế lên bếp. Số đọc tăng lên trong vài phút rồi dừng lại ở nhiệt độ sôi. Lửa vẫn cháy, nhưng nhiệt độ không tăng nữa. T1 theo dõi nhiệt đi vào nước trong đoạn nằm ngang này (@sec:cal-latent-heat). Nhiệt ấy biến nước thành hơi mà không làm nước nóng thêm. Để làm sôi cạn khối lượng $m$ cần nhiệt $Q = mL_\mathrm{v}$ (@eq:cal-latent), với nhiệt hóa hơi riêng $L_\mathrm{v} = \qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$. Để làm tan nước đá cần $L_\mathrm{f} = \qty{334}{kJ/kg}$ ở $\qty{0}{°C}$.

::: example ex:bol-boil-away (Đun sôi cạn một lít nước)
Một ấm điện $\qty{2.0}{kW}$ chứa $\qty{1.00}{kg}$ nước ở $\qty{20}{°C}$. Cần bao nhiêu năng lượng để đun nước tới sôi, và bao nhiêu để nước sôi cạn hết? Mỗi phần kéo dài bao lâu, nếu toàn bộ công suất đi vào nước?

*Ước lượng.* Làm nóng cần khoảng $4 \times 80 = \qty{320}{kJ}$, còn làm sôi cạn cần khoảng $\qty{2300}{kJ}$, gấp bảy lần.

*Lời giải.* Với $c = \qty{4184}{J/(kg K)}$ và @eq:cok-heat, nước cần $Q_1 = mc\,\Delta T = \qty{1.00}{kg} \times \qty{4184}{J/(kg K)} \times \qty{80}{K} = \qty{335}{kJ}$ để đạt $\qty{100}{°C}$. Theo @eq:cal-latent, nó cần $Q_2 = mL_\mathrm{v} = \qty{1.00}{kg} \times \qty{2256}{kJ/kg} = \qty{2256}{kJ}$ để sôi cạn. Với $\qty{2000}{J}$ mỗi giây, phần thứ nhất mất $\qty{167}{s}$ và phần thứ hai mất $\qty{1128}{s}$. Tổng cộng mất $\qty{1295}{s}$, tức $\qty{21.6}{min}$.

*Kiểm tra.* Đun sôi cạn lâu gấp $2256/335 = 6{,}7$ lần làm nóng. Ấm thật mất nhiệt ra phòng và làm nóng cả thân ấm, nên cả hai thời gian đều dài hơn một chút. Ấm thật cũng tự ngắt khi nước sôi, nên không bao giờ sôi cạn.
:::

@fig:bol-heating-curve vẽ kết quả này. Nhiệt độ tăng theo một đường thẳng trong $\qty{167}{s}$. Sau đó nó đứng yên ở nhiệt độ sôi cho tới khi giọt cuối cùng bay đi. Lửa to hơn không làm nước đang sôi nóng hơn. Nó tạo hơi nhanh hơn, và nước sôi cạn sớm hơn. Điều này trả lời câu hỏi thứ nhất của phần Dự đoán.

::: figure fig:bol-heating-curve {fig=b1-07-heating-curve width=0.8}
Nhiệt độ của $\qty{1.00}{kg}$ nước, bắt đầu từ $\qty{20}{°C}$, trong một ấm điện $\qty{2.0}{kW}$, theo thời gian, nếu toàn bộ công suất đi vào nước (@ex:bol-boil-away). Nước nóng lên trong $\qty{167}{s}$, rồi sôi ở $\qty{100}{°C}$ trong $\qty{1128}{s}$. Đường nét đứt cho thấy nhiệt độ sẽ đi tới đâu nếu nước cứ nóng lên với cùng tốc độ.
:::

## Nhiệt ẩn từ dữ liệu

Con số $\qty{2256}{kJ/kg}$ từ đâu ra, và nó có như nhau ở mọi nhiệt độ không? Nhiệt nhận vào ở áp suất cố định là độ biến thiên của entanpi (T1, @eq:cal-enthalpy). Vậy nhiệt ẩn là entanpi của một kilôgam hơi trừ entanpi của một kilôgam chất lỏng, $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$. Tập dữ liệu `water-properties` cho cả hai dọc theo đường cong bão hòa, từ $\qty{0.01}{°C}$ tới $\qty{150}{°C}$ [@lemmon2026]. Ở $\qty{99.726}{°C}$, hơi có $h_\mathrm{v} = \qty{2675.1}{kJ/kg}$ và chất lỏng có $h_\mathrm{l} = \qty{418.01}{kJ/kg}$. Hiệu của chúng là $\qty{2257.1}{kJ/kg}$, và ở $\qty{100}{°C}$ đường cong đi qua $\qty{2256}{kJ/kg}$.

@fig:bol-latent vẽ $L_\mathrm{v}$ theo nhiệt độ. Nó giảm theo một đường gần thẳng, từ $\qty{2501}{kJ/kg}$ ở $\qty{0.01}{°C}$ xuống $\qty{2115}{kJ/kg}$ ở $\qty{149.6}{°C}$. Trong khoảng nhiệt độ của nhà bếp, từ $\qty{70}{°C}$ tới $\qty{120}{°C}$, nó chỉ lệch không quá 4 phần trăm so với giá trị ở $\qty{100}{°C}$. Trong nước nóng, các phân tử đã chuyển động nhanh hơn, nên mỗi phân tử cần ít năng lượng thêm hơn để thoát ra. @sec:bol-boiling-point coi $L_\mathrm{v}$ là hằng số, và đồ thị này cho thấy cái giá của bước đó.

::: figure fig:bol-latent {fig=b1-07-latent width=0.8}
Nhiệt hóa hơi riêng của nước, $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$, theo nhiệt độ dọc theo đường cong bão hòa, từ tập dữ liệu `water-properties` [@lemmon2026]. Đường nét đứt là giá trị không đổi $\qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$. Dải tô màu, từ $\qty{70}{°C}$ tới $\qty{120}{°C}$, là khoảng các nhiệt độ sôi trong chương này.
:::

## Bay hơi dưới nhiệt độ sôi

Vũng nước khô mà không sôi, và quần áo ướt phơi trong bóng râm vẫn khô. Vậy nước biến thành hơi ở nhiệt độ thấp hơn nhiều so với $\qty{100}{°C}$. Để thấy vì sao, hãy nhìn các phân tử gần mặt nước (@fig:bol-evaporation a). Chúng chuyển động theo mọi hướng, với năng lượng trải rộng. Một phân tử trong chất lỏng bị các phân tử bên cạnh giữ lại. Để thoát ra, nó cần năng lượng $L_\mathrm{v}M/N_\mathrm{A}$, với $M = \qty{0.018015}{kg/mol}$ cho nước. Ở $\qty{25}{°C}$, nơi $L_\mathrm{v} = \qty{2442}{kJ/kg}$, năng lượng này là $\qty{7.30e-20}{J}$, hay $\qty{0.456}{eV}$. Năng lượng nhiệt $k_\mathrm{B}T$ chỉ là $\qty{0.0257}{eV}$, khoảng một phần mười tám của nó.

Vì vậy chỉ một số ít phân tử nhanh nhất ở mặt nước thoát ra được, và chúng mang đi nhiều năng lượng hơn phần của mình. Đó là *sự bay hơi*: các phân tử thoát khỏi bề mặt chất lỏng ở bất kì nhiệt độ nào. Các phân tử ở lại trung bình chậm hơn, nên chất lỏng nguội đi. Mồ hôi làm mát da theo cách này (T1, @sec:cal-latent-heat). Khi có gió, các phân tử đã thoát bị thổi đi, và luôn có phân tử mới thoát ra. Vũng nước nhỏ dần cho tới khi hết hẳn.

::: figure fig:bol-evaporation {fig=b1-07-evaporation width=0.9}
Các phân tử ở mặt nước, không theo tỉ lệ. (a) Ngoài không khí, một vài phân tử nhanh rời khỏi mặt nước, và gió thổi chúng đi. (b) Trong một lọ kín, hơi tích lại dần. Cuối cùng, mỗi giây số phân tử đập vào mặt nước và ở lại bằng số phân tử rời đi. Khi đó áp suất của hơi chỉ phụ thuộc vào nhiệt độ.
:::

Bây giờ hãy đóng nước trong một cái lọ (@fig:bol-evaporation b). Các phân tử rời đi ở lại trong khoảng trống phía trên mặt nước. Một số đập lại vào mặt nước và bị giữ lại. Càng nhiều hơi thì mỗi giây càng nhiều phân tử quay về. Sau một lúc, số quay về bằng số rời đi, và lượng hơi ngừng tăng. Khi đó áp suất của hơi chỉ phụ thuộc vào nhiệt độ, dù lọ to hay nhỏ. @sec:bol-boiling-point đặt tên cho nó và tìm xem nó tăng theo nhiệt độ ra sao.

## Ấm điện và công tơ điện cắm

Một công tơ điện cắm giữa ổ điện và ấm đếm năng lượng điện mà ấm lấy. T1 dùng một công tơ như vậy để đo nhiệt dung của nước (@lab:cal-kettle). Cũng công tơ ấy có thể cho thấy nhiệt ẩn. Cân ấm, để ấm sôi với nắp mở trong vài phút, rồi cân lại. Năng lượng lấy vào trong lúc sôi, chia cho khối lượng đã mất, gần bằng $L_\mathrm{v}$. Nó lớn hơn một chút, vì ấm cũng mất nhiệt ra phòng. @exr:bol-meter tính một lần đọc như vậy.

::: check chk:bol-phase-changes
1. Một nồi nước sôi trên bếp ở $\qty{100}{°C}$, và bếp cấp cho nó $\qty{1.5}{kW}$. Trong $\qty{10}{min}$ có bao nhiêu nước sôi cạn?
2. Một chiếc áo ướt trên dây phơi thấy lạnh khi có gió, kể cả vào ngày ấm. Vì sao?
3. Theo @fig:bol-latent, một kilôgam nước cần nhiều năng lượng hơn khi bay hơi khỏi da ở $\qty{34}{°C}$ hay khi sôi cạn ở $\qty{100}{°C}$? Nhiều hơn bao nhiêu phần trăm?
:::
