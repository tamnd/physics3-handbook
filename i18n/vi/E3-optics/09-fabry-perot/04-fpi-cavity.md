---
title: Hốc cộng hưởng
source: content/E3-optics/09-fabry-perot/04-fpi-cavity.md
source_hash: "5f80ca6f"
translator: agent
reviewed_by: ""
---

Laser heli-neon có ống khí phát sáng nằm giữa hai gương đặt đối diện nhau. Vậy nó chứa một giao thoa kế Fabry-Pérot, với nguồn sáng ở bên trong. Neon khuếch đại ánh sáng đỏ trên một dải rộng khoảng \qty{1.5}{GHz}. Thế nhưng ánh sáng đi ra gồm vài vạch sắc nét, mỗi vạch hẹp hơn dải này rất nhiều. Vì sao laser chỉ chọn những tần số này? Mục này coi hai gương là nơi tích trữ ánh sáng, rồi chuyển sang các nhánh của LIGO.

## Các mode của laser

Lấy hai gương cách nhau $L$ dọc theo chùm tia, với không khí hoặc chất khí ở giữa. Sóng ánh sáng phản xạ đi lại giữa hai gương cộng với chính nó sau mỗi vòng đi về. Sóng chỉ lớn dần nếu quay về cùng pha, nên vòng đi về $2L$ phải chứa một số nguyên bước sóng. Đây là @eq:fpi-peaks với $n = 1$, $d = L$ và $\theta = 0$:
$$ 2L = m\lambda , \qquad \nu_m = m\,\frac{c}{2L} , \qquad m = 1, 2, 3, \ldots $$ {#eq:fpi-modes}
Mỗi sóng được phép là một sóng dừng, có nút ở mỗi gương và $m$ nửa bước sóng giữa hai gương (@fig:fpi-cavity-modes (a)).

Hai gương tích trữ ánh sáng theo cách này tạo thành **hốc cộng hưởng quang học**. Các sóng dừng được phép của hốc là các **mode dọc** của hốc. Hai mode kề nhau cách nhau $c/(2L)$ về tần số, tức khoảng phổ tự do của @eq:fpi-fsr. Trong laser, hai gương đối diện nhau qua một ống khí hoặc một tinh thể khuếch đại ánh sáng, gọi là môi trường khuếch đại. Môi trường này chỉ khuếch đại trên một dải tần số, gọi là đường cong khuếch đại. Một mode chỉ phát ở những tần số mà độ khuếch đại lớn hơn độ hao hụt ở các gương (@fig:fpi-cavity-modes (b)).

::: figure fig:fpi-cavity-modes {fig=e3-09-cavity-modes width=1 interactive=fpi-cavity}
Các mode dọc của hốc cộng hưởng laser. (a) Sóng dừng giữa hai gương cách nhau $L$, với $m$, $m + 1$ và $m + 2$ nửa bước sóng giữa hai gương, vẽ với $m$ nhỏ. (b) Các mode của laser heli-neon dài \qty{30.0}{cm}, cách nhau \qty{500}{MHz}, dưới đường cong khuếch đại của neon, rộng \qty{1.5}{GHz} ở nửa chiều cao. Ba mode có độ khuếch đại trên mức hao hụt sẽ phát. Trong hình động, người đọc thay đổi chiều dài và dịch một gương một đoạn ngắn hơn bước sóng, và các mode trượt dưới đường cong.
:::

::: example ex:fpi-hene-modes (Các mode của laser dài 30 cm)
Laser heli-neon ở \qty{632.8}{nm} có hai gương cách nhau \qty{30.0}{cm}. Đường cong khuếch đại của nó rộng khoảng \qty{1.5}{GHz}. Tìm khoảng cách giữa các mode, số thứ tự $m$ của một mode, và số mode phát. Tìm cả độ thay đổi chiều dài làm mỗi mode dịch đi một khoảng mode.

*Ước lượng.* Vòng đi về dài \qty{60}{cm}, và ánh sáng đi hết vòng này trong \qty{2}{ns}. Vậy các mode cách nhau khoảng $1/\qty{2}{ns} = \qty{500}{MHz}$.

*Lời giải.* @eq:fpi-modes cho khoảng cách
$$ \frac{c}{2L} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{0.300}{m}} = \qty{500}{MHz} . $$
Số thứ tự của mode là $m = 2L/\lambda = \qty{0.600}{m}/\qty{632.8e-9}{m} = 948\,000$, đã làm tròn. Đường cong khuếch đại chứa $1{,}5/0{,}50 = 3$ khoảng mode, nên hai hoặc ba mode phát, tùy vị trí của dãy mode. Mode giữ nguyên số $m$ khi chiều dài thay đổi. Khi đó $\nu_m L$ không đổi, nên mode dịch một khoảng mode, tức một phần $1/m$ tần số, khi $L$ thay đổi $L/m = \lambda/2 = \qty{0.32}{\micro m}$.

*Kiểm tra.* Ống làm bằng thủy tinh borosilicat, dài thêm $3{,}3 \times 10^{-6}$ chiều dài cho mỗi kelvin. Vậy ống \qty{30}{cm} dài thêm \qty{1.0}{\micro m} cho mỗi kelvin. Nóng lên một kelvin làm mọi mode dịch ba khoảng mode.
:::

Khi laser nóng lên, các mode trôi ngang qua đường cong khuếch đại. Một mode mờ dần ở một mép, trong khi mode mới lớn lên ở mép kia. Laser cần phát trên một tần số phải có hốc ngắn, để chỉ một mode nằm vừa dưới đường cong. Hoặc nó giữ chiều dài cố định bằng bộ sưởi và vòng hồi tiếp.

## Ánh sáng tích trữ trong hốc

Cho ánh sáng đầy hốc, rồi tắt nguồn. Ánh sáng tiếp tục phản xạ đi lại giữa hai gương, và mỗi gương cho lọt ra một ít ở mỗi lần phản xạ. Gọi độ phản xạ của hai gương là $R_1$ và $R_2$. Sau một vòng đi về, năng lượng tích trữ $W$ bằng $R_1R_2$ lần giá trị trước đó. Một vòng đi về mất thời gian $2L/c$.

::: derivation der:fpi-storage (Thời gian lưu của hốc)
Viết độ hao hụt của một vòng đi về là $1 - R_1R_2$, một số nhỏ. Sau $k$ vòng đi về, năng lượng là $W_0(R_1R_2)^k$. Với độ hao hụt nhỏ, $\ln(R_1R_2) \approx -(1 - R_1R_2)$, nên $(R_1R_2)^k \approx e^{-k(1 - R_1R_2)}$. Tại thời điểm $t$, ánh sáng đã đi $k = ct/(2L)$ vòng đi về. Vậy năng lượng giảm theo
$$ W(t) = W_0\,e^{-t/\tau} , \qquad \tau = \frac{2L}{c\,(1 - R_1R_2)} . $$ {#eq:fpi-storage}
:::

Thời gian $\tau$ là thời gian lưu của hốc, còn gọi là thời gian sống của photon (@fig:fpi-cavity-decay (a)). Nó bằng thời gian của một vòng đi về nhân với số vòng đi về trung bình mà ánh sáng tồn tại được, $1/(1 - R_1R_2)$.

::: figure fig:fpi-cavity-decay {fig=e3-09-cavity-decay width=1}
Ánh sáng lọt ra khỏi hốc sau khi tắt nguồn. (a) Năng lượng tích trữ với $R_1R_2 = 0{,}90$, theo thời gian tính bằng số vòng đi về. Năng lượng giảm theo thừa số 0,90 sau mỗi vòng đi về, theo từng bậc. Đường cong trơn $e^{-t/\tau}$ với $\tau = 10$ vòng đi về, từ @eq:fpi-storage, nằm sát các bậc. (b) Một nhánh của LIGO: công suất đi ra theo thời gian tính bằng mili giây. Công suất giảm còn $1/e$ giá trị ban đầu sau $\tau = \qty{1.9}{ms}$.
:::

Thời gian lưu và độ rộng của đỉnh là hai cách nhìn cùng một sự kiện. Trường của ánh sáng lọt ra tắt dần theo $e^{-t/(2\tau)}$, vì năng lượng tỉ lệ với bình phương của trường. Sóng tắt dần theo cách này có phổ dạng Lorentz, và độ kết hợp của sóng giảm theo cùng cách. Hàng cuối của @tbl:coh-tau-c cho $\exp(-\pi\Delta\nu\lvert t\rvert)$ với phổ dạng Lorentz độ rộng $\Delta\nu$. Hai số mũ trùng nhau khi $\pi\Delta\nu = 1/(2\tau)$. Vậy độ rộng của một đỉnh của hốc là
$$ \delta\nu = \frac{1}{2\pi\tau} . $$ {#eq:fpi-width-time}

Hãy kiểm tra điều này với độ mịn. Lấy hai gương giống nhau với $R$ gần 1. Khi đó $1 - R^2 = (1 - R)(1 + R) \approx 2(1 - R)$, và @eq:fpi-storage cho $\tau = L/[c(1 - R)]$. Vậy $\delta\nu = c(1 - R)/(2\pi L)$. Đây là $c/(2L)$ nhân với $(1 - R)/\pi$, và $\pi/(1 - R)$ là độ mịn của @eq:fpi-finesse khi $\sqrt{R} \approx 1$. Vậy $\delta\nu = \Delta\nu_\mathrm{FSR}/\mathcal{F}$, đúng như @eq:fpi-peak-width. Đỉnh hẹp đi đôi với thời gian lưu dài.

Lấy laser của @ex:fpi-hene-modes với hai gương $R_1 = 0{,}999$ và $R_2 = 0{,}99$, và không có khuếch đại. Một vòng đi về mất \qty{2.00}{ns}, và $1 - R_1R_2 = 0{,}011$. Vậy $\tau = \qty{2.00}{ns}/0{,}011 = \qty{182}{ns}$. Trong thời gian đó ánh sáng đi được \qty{55}{m}. @eq:fpi-width-time cho đỉnh rộng \qty{0.87}{MHz}, và độ mịn là $500/0{,}87 = 570$. Trong laser đang chạy, độ khuếch đại bù cho độ hao hụt, và vạch còn hẹp hơn nữa.

## Các nhánh của LIGO

Mỗi nhánh của LIGO là một hốc cộng hưởng (@fig:fpi-opening (b)). Chùm tia đi vào qua một gương gần bản chia chùm, gọi là gương vào. Gương này cho đi qua $T = 1{,}4$ phần trăm ánh sáng. Ở đầu xa của nhánh là gương phản xạ gần như toàn bộ ánh sáng. Cả hai gương là chồng lớp điện môi trên khối silica nóng chảy nặng \qty{40}{kg} [@aasi2015].

Khi gương cuối có $R_2 = 1$, độ hao hụt của một vòng đi về là $T$ của gương vào. Khi đó @eq:fpi-storage cho $\tau = 2L/(cT)$, và @eq:fpi-width-time cho $\delta\nu = cT/(4\pi L)$. Tỉ số giữa $c/(2L)$ và độ rộng này là độ mịn,
$$ \mathcal{F} = \frac{2\pi}{T} . $$ {#eq:fpi-finesse-loss}

Ánh sáng trong nhánh cũng tích lũy tới công suất cao hơn nhiều so với ánh sáng đi vào. Tại đỉnh, các sóng bên trong cộng cùng pha, như trong @exr:fpi-inside. Gương vào cho đi qua trường $\sqrt{T}E_0$, và mỗi vòng đi về nhân trường bên trong với $r_1 = \sqrt{1 - T}$. Tổng của chuỗi là $\sqrt{T}E_0/(1 - r_1)$. Với $T$ nhỏ, $r_1 \approx 1 - T/2$, nên $1 - r_1 \approx T/2$. Khi đó công suất bên trong bằng $T/(T/2)^2 = 4/T$ lần công suất đi vào.

::: example ex:fpi-ligo-arm (Thời gian lưu của một nhánh LIGO)
Một nhánh của Advanced LIGO dài \qty{3994.5}{m} và có độ mịn 450 [@aasi2015]. Tìm khoảng phổ tự do, độ rộng của đỉnh, thời gian lưu, và số vòng đi về mà ánh sáng tồn tại được. So sánh với độ truyền qua của gương vào, 1,4 phần trăm, và với công suất đã công bố trong các nhánh.

*Ước lượng.* Một vòng đi về dài \qty{8}{km} mất khoảng \qty{27}{\micro s}. Độ hao hụt khoảng 1 phần trăm mỗi vòng đi về giữ ánh sáng trong khoảng một trăm vòng đi về, tức vài mili giây.

*Lời giải.* Khoảng phổ tự do là
$$ \frac{c}{2L} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{3994.5}{m}} = \qty{37.53}{kHz} . $$
Đỉnh rộng $\delta\nu = \qty{37\,530}{Hz}/450 = \qty{83.4}{Hz}$. @eq:fpi-width-time cho
$$ \tau = \frac{1}{2\pi \times \qty{83.4}{Hz}} = \qty{1.91}{ms} . $$
Một vòng đi về mất $2L/c = \qty{26.65}{\micro s}$. Vậy trung bình ánh sáng tồn tại được $\qty{1.91}{ms}/\qty{26.65}{\micro s} = 72$ vòng đi về.

*Kiểm tra.* @eq:fpi-finesse-loss với $T = 0{,}014$ cho $\mathcal{F} = 2\pi/0{,}014 = 449$, so với con số công bố 450. Công suất ở bản chia chùm là \qty{5.2}{kW}, nên mỗi nhánh nhận \qty{2.6}{kW}. Thừa số $4/T = 286$ nâng con số này lên \qty{740}{kW}, gần với \qty{750}{kW} đã công bố [@aasi2015].
:::

Vì sao phải lưu ánh sáng lâu như vậy? Sóng hấp dẫn đi qua kéo dãn một nhánh và nén nhánh kia. Ánh sáng đã đi nhiều vòng mang theo thay đổi của mọi vòng. Gần đỉnh, pha của ánh sáng quay về thay đổi theo chiều dài nhanh hơn khoảng $4/T \approx 290$ lần so với một vòng đi về (@exr:fpi-arm-phase). Vậy nhánh hoạt động như một nhánh dài hơn hàng trăm lần. Thời gian lưu cũng đặt ra giới hạn, vì tín hiệu thay đổi nhanh hơn thời gian này bị lấy trung bình mất một phần. Độ mịn 450 là sự cân bằng giữa hai điều đó [@aasi2015].

::: check chk:fpi-cavity
1. Tìm khoảng cách giữa các mode của hốc dài \qty{1.00}{m} trong không khí.
2. Laser có đường cong khuếch đại rộng \qty{1.2}{GHz}. Tìm hốc dài nhất giữ các mode cách nhau ít nhất \qty{1.2}{GHz}.
3. Hốc dài \qty{0.50}{m} có hai gương $R_1 = 0{,}99$ và $R_2 = 0{,}97$. Tìm thời gian lưu của hốc.
4. Thời gian lưu của hốc tăng gấp đôi. Độ rộng các đỉnh của hốc thay đổi thế nào?
5. Gương vào cho đi qua 0,5 phần trăm ánh sáng, và gương cuối phản xạ toàn bộ. Tìm độ mịn và thừa số mà công suất bên trong tăng lên.
:::
