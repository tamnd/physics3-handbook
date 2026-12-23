---
title: Các vạch trong Mặt Trời và trong ngọn lửa
source: content/Q1-modern-physics/08-bohr-model/07-bhr-sun-and-flames.md
source_hash: "147675ab"
translator: agent
reviewed_by: ""
---

Một nhúm muối làm ngọn nến ngả vàng, và ánh vàng ấy nằm ở $\qty{589}{nm}$. Mặt Trời có hai vạch tối đúng chỗ đó, chính là các vạch D của Tập A1 (@sec:spc-sun-lines). Năm 1814 Fraunhofer thấy một vạch sáng kép của ánh đèn nằm đúng ở vạch tối D của ông [@fraunhofer1817]. Các mức ở Mục 2 giải thích sự trùng khớp này, cũng như vì sao một chất khí chỉ hấp thụ vài vạch của chính nó và ngọn lửa chỉ cho thấy rất ít vạch.

## Một cặp mức, hai loại vạch

Theo quy tắc @eq:bhr-frequency của Bohr, nguyên tử rơi từ mức $E_\mathrm{u}$ xuống mức thấp hơn $E_\mathrm{l}$ sẽ phát ra một photon có năng lượng $h\nu = E_\mathrm{u} - E_\mathrm{l}$. Bước nhảy cũng có thể đi lên: nguyên tử ở mức $E_\mathrm{l}$ nhận một photon cùng năng lượng và lên mức $E_\mathrm{u}$. Photon có năng lượng khác thì đi qua, @fig:bhr-absorption. Vì thế, dưới năng lượng ion hoá, chất khí chỉ hấp thụ ánh sáng ở bước sóng của chính các vạch của nó.

::: figure fig:bhr-absorption {fig=q1-08-absorption width=1}
Một cặp mức cho cả hai loại vạch. (a) Nguyên tử rơi từ $E_\mathrm{u}$ xuống $E_\mathrm{l}$ và phát ra một photon: một vạch sáng trên nền tối. (b) Nguyên tử ở $E_\mathrm{l}$ nhận một photon cùng năng lượng: một vạch tối ở cùng bước sóng trong một quang phổ liên tục.
:::

Kirchhoff kiểm tra điều này năm 1859 với ngọn lửa natri của đèn Bunsen [@kirchhoff1859]. Khi ánh nắng yếu đi qua ngọn lửa, các vạch D sáng lấp đầy các vạch tối, nhưng ánh nắng mạnh lại làm chúng tối hơn so với khi không có ngọn lửa. Rồi ông đặt một đèn vôi nung sáng sau ngọn lửa. Ánh sáng của đèn này không có vạch tối nào, vậy mà qua ngọn lửa nó cho thấy cả hai vạch D tối. Loại vạch bạn thấy tuỳ thuộc vào thứ nằm sau chất khí, như các định luật Kirchhoff phát biểu (@sec:spc-lines). Trước một nguồn nóng hơn, chất khí lấy đi nhiều ánh sáng hơn lượng nó thêm vào, nên vạch tối. Trên nền tối thì chỉ còn lại ánh sáng của riêng nó.

## Những nguyên tử nào có thể hấp thụ

Nguyên tử chỉ hấp thụ một vạch khi nó đang ở mức dưới của vạch đó. Trong chất khí ở nhiệt độ $T$, các va chạm chia các nguyên tử ra giữa các mức. Khi đó thừa số Boltzmann của Chương 1, @eq:cri-boltzmann, quyết định tỉ số giữa số nguyên tử ở hai mức:
$$
\frac{N_\mathrm{u}}{N_\mathrm{l}} = \frac{g_\mathrm{u}}{g_\mathrm{l}}\,e^{-(E_\mathrm{u} - E_\mathrm{l})/k_\mathrm{B}T}.
$$ {#eq:bhr-populations}
Ở đây $g$ là số trạng thái của một mức có chung năng lượng của mức đó. Mức $n$ của hiđrô có $g_n = 2n^2$ trạng thái, con số mà Tập Q2 sẽ suy ra. @eq:bhr-populations đúng khi va chạm đủ thường xuyên để định ra các tỉ lệ, như trong ngọn lửa hay trong lớp khí ở bề mặt Mặt Trời.

::: example ex:bhr-who-absorbs (Ai hấp thụ H$\alpha$ trong Mặt Trời)
Mục 2 đã cho thấy hiđrô lạnh hầu như không có nguyên tử nào ở mức $n = 2$, mức dưới của H$\alpha$ (@sec:bhr-bohr-model). Hãy tìm tỉ lệ nguyên tử hiđrô ở mức $n = 2$ tại bề mặt Mặt Trời, $\qty{5772}{K}$ [@prsa2016].

Mức $n = 2$ nằm cao hơn mức cơ bản $\qty{10.20}{eV}$ (@eq:bhr-energy), và $g_2/g_1 = 8/2 = 4$. Ở $\qty{5772}{K}$ thì $k_\mathrm{B}T = \qty{0.4974}{eV}$, nên số mũ trong @eq:bhr-populations là $-20{,}50$. Vậy $N_2/N_1 = 4e^{-20{,}50} = 5{,}0 \times 10^{-9}$.

Chỉ 5 trong $10^9$ nguyên tử ở mức $n = 2$. Nhưng Mặt Trời chứa nhiều hiđrô tới mức chừng ấy nguyên tử vẫn làm H$\alpha$ thành một trong những vạch tối mạnh nhất của nó. Ở nhiệt độ phòng, cùng công thức đó cho khoảng $10^{-175}$, nên khí lạnh chỉ hấp thụ các vạch Lyman, trong vùng tử ngoại.
:::

Với natri trong ngọn nến, hãy lấy $\qty{1700}{K}$ làm giá trị tròn cho vùng nóng. Mức 3p nằm trên mức cơ bản 3s một khoảng $\qty{2.104}{eV}$ và có 6 trạng thái, so với 2 trạng thái của 3s. Khi đó @eq:bhr-populations cho $N_\mathrm{3p}/N_\mathrm{3s} = 3e^{-14{,}36} = 1{,}7 \times 10^{-6}$. Gần như mọi nguyên tử natri trong ngọn lửa đều ở mức cơ bản. Số ít ở 3p phát ra ánh vàng, còn số đông ở 3s có thể hấp thụ nó. Vạch có mức dưới là mức cơ bản gọi là **vạch cộng hưởng**. Trong khí nguội, đó là vạch mạnh nhất, cả khi phát xạ lẫn khi hấp thụ.

## Natri: một electron bên ngoài một lõi

Vì sao natri lại phát ánh vàng, khi bước lên đầu tiên ở hiđrô tốn tới $\qty{10.2}{eV}$? Trong 11 electron của natri, mười electron tạo thành một lõi nhỏ và chặt quanh hạt nhân, và hạt nhân cùng lõi mang điện tích tổng $+e$. Electron thứ mười một phần lớn thời gian chuyển động bên ngoài lõi, nơi nó chịu điện tích $e$, giống electron của hiđrô. Vì vậy các mức của nó giống các mức của hiđrô, nhưng nằm thấp hơn. Năm 1890 Rydberg khớp chúng bằng một số $n^*$ thay cho $n$ [@rydberg1890]:
$$
E_\infty - E = \frac{hcR_\mathrm{Na}}{n^{*2}}, \qquad n^* = n - \delta.
$$ {#eq:bhr-quantum-defect}
Ở đây $E_\infty$ là giới hạn ion hoá, và $R_\mathrm{Na}$ là hằng số của @eq:bhr-rm ứng với khối lượng của lõi natri. Số $\delta$ là **độ hụt lượng tử**; với hiđrô nó bằng không.

NIST liệt kê các mức của natri, với giới hạn ion hoá cao hơn mức cơ bản $\qty{41449.451}{cm^{-1}}$ [@kramida2026]. Với $R_\mathrm{Na} = \qty{109734.70}{cm^{-1}}$ lấy từ khối lượng của AME2020 [@wang2021], @eq:bhr-quantum-defect cho các giá trị trong @tbl:bhr-sodium-defects. Các chữ s, p và d gọi tên những loại mức có mômen động lượng tăng dần, mà Tập Q2 sẽ giải thích. Với mức có hai giá trị $J$, như 3p, bảng dùng năng lượng trung bình có trọng số là số trạng thái.

| Mức | $n$ | $E_\infty - E$ (eV) | $n^*$ | $\delta$ |
| --- | --- | --- | --- | --- |
| 3s | 3 | 5,139 | 1,627 | 1,373 |
| 4s | 4 | 1,948 | 2,643 | 1,357 |
| 5s | 5 | 1,023 | 3,647 | 1,353 |
| 3p | 3 | 3,035 | 2,117 | 0,883 |
| 4p | 4 | 1,386 | 3,133 | 0,867 |
| 5p | 5 | 0,794 | 4,138 | 0,862 |
| 3d | 3 | 1,522 | 2,990 | 0,010 |
| 4d | 4 | 0,856 | 3,988 | 0,012 |
| 5d | 5 | 0,547 | 4,987 | 0,013 |

: Năng lượng liên kết của natri theo các mức của NIST [@kramida2026], cùng $n^*$ và độ hụt lượng tử $\delta$ tính từ @eq:bhr-quantum-defect. {#tbl:bhr-sodium-defects}

Với mỗi loại mức, độ hụt hầu như không đổi theo $n$: khoảng 1,36 với s; 0,87 với p và 0,01 với d. Electron s có mômen động lượng nhỏ nhất, nên quỹ đạo của nó đi sâu vào trong lõi. Ở đó mười electron bên trong che bớt ít hơn điện tích $11e$ của hạt nhân, và electron bị liên kết chặt hơn. Electron d ở ngoài lõi, và các mức của nó lệch khỏi các mức của hiđrô chưa tới một phần trăm, @fig:bhr-sodium-levels.

::: figure fig:bhr-sodium-levels {fig=q1-08-sodium-levels width=1}
Các mức của natri với $n = 3$ đến 5 [@kramida2026], tính từ giới hạn ion hoá, bên cạnh các mức $n = 3$ đến 5 của hiđrô. Các mức s và p nằm thấp hơn hẳn các mức của hiđrô, còn các mức d gần như trùng với chúng. Mũi tên là ánh sáng D, từ 3p xuống 3s.
:::

Nếu không có độ hụt, mọi mức $n = 3$ sẽ nằm dưới giới hạn $\qty{1.51}{eV}$, và natri sẽ không có vạch vàng. Lõi kéo 3s xuống dưới giới hạn $\qty{5.139}{eV}$ và 3p xuống dưới giới hạn $\qty{3.035}{eV}$, và bước giữa chúng, $\qty{2.104}{eV}$, chính là ánh vàng D. Bản thân mức 3p tách làm hai, cách nhau $\qty{0.0021}{eV}$, do từ tính của spin electron (Chương 10). Phần trên cho D2 tại $\qty{588.995}{nm}$ và có 4 trạng thái; phần dưới cho D1 tại $\qty{589.592}{nm}$ và có 2 trạng thái. Vì thế trong ngọn lửa mỏng, D2 sáng gấp đôi D1.

## Màu của ngọn lửa

Ngọn lửa quá nguội để nâng nguyên tử lên cao. Ở $\qty{1700}{K}$, năng lượng $k_\mathrm{B}T$ chỉ là $\qty{0.15}{eV}$, nên chỉ các mức kích thích thấp nhất mới giữ được một phần đáng kể nguyên tử. Do đó một kim loại trong ngọn lửa chủ yếu cho thấy các vạch cộng hưởng của nó, @fig:bhr-flames. Năm 1860 Bunsen và Kirchhoff dùng chúng để phân biệt các kim loại qua ngọn lửa [@kirchhoff1860b].

::: figure fig:bhr-flames {fig=q1-08-flames width=1}
Các vạch của năm kim loại trong ngọn lửa: các vạch cộng hưởng của nguyên tử [@kramida2026], và với kali thì thêm cặp vạch tím yếu hơn. Các ô đánh dấu các dải rộng của phân tử CaOH và SrOH quanh tâm của chúng [@gaydon1974]. Quá $\qty{700}{nm}$ mắt khó thấy.
:::

Liti phát ánh đỏ tại $\qty{670.8}{nm}$, còn natri phát ánh vàng. Cặp vạch cộng hưởng của kali, tại $\qty{766.5}{nm}$ và $\qty{769.9}{nm}$, nằm ở rìa đỏ của vùng nhìn thấy. Cùng với nó mắt thấy cặp vạch tím yếu tại $\qty{404.4}{nm}$ và $\qty{404.7}{nm}$, nên ngọn lửa có màu tím hoa cà. Canxi và stronti có vạch cộng hưởng trong vùng tím và lam, tại $\qty{422.7}{nm}$ và $\qty{460.7}{nm}$, vậy mà ngọn lửa của chúng lại màu cam và đỏ thẫm. Trong ngọn lửa, nhiều nguyên tử của chúng kết hợp với OH thành các phân tử CaOH và SrOH. Phân tử có nhiều mức dao động và quay nằm sát nhau, nên nó cho các dải rộng thay vì các vạch. CaOH có dải gần $\qty{554}{nm}$ và $\qty{622}{nm}$, còn SrOH gần $\qty{606}{nm}$ và $\qty{682}{nm}$ [@gaydon1974]. Pháo hoa màu đỏ cũng có màu nhờ các phân tử stronti theo cách đó.

## Bề rộng của một vạch tối

Một vạch của Mặt Trời có bề rộng, và bề rộng ấy mang thông tin. Các nguyên tử của lớp khí nóng chuyển động lại gần hay ra xa chúng ta, và mỗi nguyên tử thấy ánh sáng bị dịch đi do hiệu ứng Doppler (@eq:spc-radial-velocity). Các nguyên tử khối lượng $m_\mathrm{a}$ ở nhiệt độ $T$ có tốc độ điển hình $v = \sqrt{2k_\mathrm{B}T/m_\mathrm{a}}$ dọc theo đường ngắm. Các độ dịch của chúng làm một vạch hẹp trải rộng thành một đường hình chuông, có bề rộng toàn phần tại nửa độ sâu là
$$
\Delta\lambda_\mathrm{D} = 2\sqrt{\ln 2}\;\frac{v}{c}\,\lambda.
$$ {#eq:bhr-doppler-width}
Điều này đúng khi tốc độ tuân theo phân bố Maxwell và vạch của từng nguyên tử hẹp hơn nhiều.

Với hiđrô ở $\qty{5772}{K}$ thì $v = \qty{9.76}{km/s}$, và @eq:bhr-doppler-width cho $\Delta\lambda_\mathrm{D} = \qty{0.0356}{nm}$ tại H$\alpha$. Nguyên tử natri nặng gấp 23 lần, nên $v = \qty{2.04}{km/s}$ và $\Delta\lambda_\mathrm{D} = \qty{0.0067}{nm}$ tại D2. Các vạch trong bản đồ phổ Kitt Peak rộng hơn nhiều, @fig:bhr-solar-lines [@kurucz2005]. H$\alpha$ rộng khoảng $\qty{0.14}{nm}$ tại nửa độ sâu, gấp 3,9 lần bề rộng Doppler, còn D2 rộng $\qty{0.0549}{nm}$, gấp 8,2 lần.

::: figure fig:bhr-solar-lines {fig=q1-08-solar-lines width=1}
H$\alpha$ (a) và D2 của natri (b) trong quang phổ Mặt Trời, theo bản đồ phổ Kitt Peak [@kurucz2005], với bước sóng trong không khí. Các đường mảnh là các profin Doppler của @eq:bhr-doppler-width ở $\qty{5772}{K}$ với cùng độ sâu. Cả hai vạch đều rộng hơn vài lần so với mức mà chuyển động nhiệt của nguyên tử gây ra.
:::

Có hai nguyên nhân làm các vạch rộng thêm. Thứ nhất, cả hai vạch mạnh tới mức lõi của chúng lấy đi gần hết ánh sáng, nên chúng vẫn tối ở xa trên hai sườn. Thứ hai, va chạm làm rộng vạch của từng nguyên tử, và với hiđrô thì điện trường của các ion và electron ở gần làm rộng nhiều nhất. Quang phổ kế điện thoại không thấy được điều nào trong số này, vì độ phân giải của nó khoảng $\qty{1}{nm}$ (@lab:cri-phone-spectrometer). Trong bài thực hành ở Mục 8, mọi vạch đều có bề rộng của dụng cụ.

::: check chk:bhr-sun-and-flames
1. Một đèn natri chiếu qua một bình thuỷ tinh chứa hơi natri ở nhiệt độ phòng. Hơi natri có hấp thụ ánh sáng D không? Nó có hấp thụ các vạch natri tại $\qty{330.2}{nm}$, vốn kết thúc ở 3s, không?
2. Dùng $\delta = 1{,}35$ để ước tính năng lượng liên kết của mức 7s của natri, rồi so với giá trị của NIST là $\qty{0.4262}{eV}$.
3. Vì sao ngọn lửa stronti trông màu đỏ, dù vạch cộng hưởng của nguyên tử stronti màu lam?
:::
