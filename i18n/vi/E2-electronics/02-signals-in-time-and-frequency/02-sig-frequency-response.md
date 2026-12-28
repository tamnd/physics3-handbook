---
title: Đáp ứng ở mỗi tần số
source: content/E2-electronics/02-signals-in-time-and-frequency/02-sig-frequency-response.md
source_hash: "f2f7fe4f"
translator: agent
reviewed_by: ""
---

Một mạch gồm điện trở, tụ điện và cuộn cảm được kích thích bằng một hàm sin có những hàm sin cùng tần số ở mọi chỗ trong mạch. Vì vậy toàn bộ tác dụng của mạch lên một hàm sin ở một tần số chỉ gồm hai con số: tín hiệu ra lớn hơn hay nhỏ hơn tín hiệu vào bao nhiêu lần, và nó bị dịch đi bao xa. Mục này tìm hai con số đó bằng [[phasor|phasor]] và [[impedance|tổng trở]] của E1, cho hai bộ lọc đơn giản nhất, và đặt cho chúng một cái tên.

## Nhắc lại phasor và tổng trở

E1 viết một hàm sin thành phần thực của một số phức quay, $V_0\cos(\omega t + \varphi) = \mathrm{Re}[\hat{V}\mathrm{e}^{\mathrm{i}\omega t}]$, với phasor $\hat{V} = V_0\mathrm{e}^{\mathrm{i}\varphi}$ (@eq:lac-phasor). Phasor chứa biên độ ở độ lớn và pha ở góc của nó. Với mỗi linh kiện, phasor hiệu điện thế bằng phasor dòng điện nhân với tổng trở (@eq:lac-impedances):
$$ Z_R = R , \qquad Z_C = \frac{1}{\mathrm{i}\omega C} , \qquad Z_L = \mathrm{i}\omega L . $$
Các quy tắc Kirchhoff là những tổng của dòng điện và của hiệu điện thế, và phần thực của một tổng bằng tổng các phần thực. Vì thế các quy tắc đó đúng cho phasor, và mọi công cụ của Chương 1 dùng được với tổng trở thay cho điện trở: các tổng trở mắc nối tiếp thì cộng lại, mạch chia điện áp cho một tỉ số của các tổng trở, các phương trình nút có các điện dẫn phức $1/Z$, và một mạng nhìn từ hai cực có một mạch tương đương Thévenin với một hiệu điện thế phức và một tổng trở phức. Điều mới duy nhất là mọi tổng trở có tụ điện hay cuộn cảm trong đó đều phụ thuộc vào $\omega$.

## Tỉ số giữa tín hiệu ra và tín hiệu vào

::: definition def:sig-frequency-response (Đáp ứng tần số)
Một mạng có một đầu vào và một đầu ra. Khi tín hiệu vào là một hàm sin tần số góc $\omega$ với phasor $\hat{V}_\mathrm{in}$, tín hiệu ra là một hàm sin cùng tần số với phasor $\hat{V}_\mathrm{out}$. Tỉ số
$$ H(\omega) = \frac{\hat{V}_\mathrm{out}}{\hat{V}_\mathrm{in}} $$ {#eq:sig-h}
là **đáp ứng tần số** của mạng. Độ lớn $\lvert H\rvert$ của nó là *hệ số khuếch đại*, tỉ số giữa hai biên độ, và góc $\arg H$ của nó là *độ lệch pha* của tín hiệu ra so với tín hiệu vào.
:::

Nếu tín hiệu vào là $V_0\cos(\omega t)$ thì tín hiệu ra là $\lvert H(\omega)\rvert V_0\cos(\omega t + \arg H(\omega))$. Các kĩ sư gọi $H$ là hàm truyền của mạng, một tên mà F4 dùng cho một ý tưởng rộng hơn; ở đây nó chỉ là tỉ số của hai phasor ở mỗi tần số. Hệ số khuếch đại nhỏ hơn 1 vẫn được gọi là hệ số khuếch đại. $H$ cũng có thể là tỉ số của một hiệu điện thế với một dòng điện, hoặc ngược lại, nhưng trong chương này nó là tỉ số của hai hiệu điện thế, không có đơn vị.

## Bộ lọc thông thấp RC

::: figure fig:sig-rc-filters {fig=e2-02-rc-filters width=0.9}
Hai bộ lọc gồm một điện trở và một tụ điện, mỗi bộ được một nguồn $\hat{V}_\mathrm{in}$ kích thích và đọc ở $\hat{V}_\mathrm{out}$ khi không nối gì vào. (a) Bộ lọc thông thấp: tín hiệu ra lấy trên hai bản tụ. (b) Bộ lọc thông cao: cũng hai linh kiện đó đổi chỗ cho nhau, với tín hiệu ra lấy trên hai đầu điện trở.
:::

E1 đã gặp [[low-pass-filter|bộ lọc thông thấp]] ở @sec:cur-rc: một mạch RC cho qua những thay đổi chậm và làm trơn những thay đổi nhanh. Bây giờ ta tìm đáp ứng tần số của nó. Mạch là một mạch chia điện áp (@fig:sig-rc-filters (a)): một điện trở ở trên, một tụ điện ở dưới, tín hiệu ra lấy trên tụ, và không có tải.

::: derivation der:sig-rc-lowpass (Đáp ứng tần số của bộ lọc thông thấp RC)
Cùng một dòng điện chạy qua $R$ và $C$, nên mạch chia điện áp cho tín hiệu ra bằng tín hiệu vào nhân với tỉ số giữa tổng trở ở dưới và tổng trở của cả mạch:
$$ H = \frac{Z_C}{R + Z_C} = \frac{1/(\mathrm{i}\omega C)}{R + 1/(\mathrm{i}\omega C)} = \frac{1}{1 + \mathrm{i}\omega RC} . $$
Đặt $\omega_\mathrm{c} = 1/(RC)$. Khi đó
$$ H(\omega) = \frac{1}{1 + \mathrm{i}\omega/\omega_\mathrm{c}} . $$ {#eq:sig-lowpass}
Độ lớn của $1 + \mathrm{i}x$ là $\sqrt{1 + x^2}$ và góc của nó là $\arctan x$, nên chia cho nó ta được
$$ \lvert H\rvert = \frac{1}{\sqrt{1 + (\omega/\omega_\mathrm{c})^2}} , \qquad \arg H = -\arctan\frac{\omega}{\omega_\mathrm{c}} . $$ {#eq:sig-lowpass-gain}
:::

Ở tần số thấp, tụ điện có tổng trở lớn, hầu như không cho dòng đi qua, và tín hiệu ra bằng tín hiệu vào: $\lvert H\rvert \to 1$ và độ lệch pha tiến về không. Ở tần số cao, tụ điện gần như là một sợi dây, và tín hiệu ra giảm: khi $\omega \gg \omega_\mathrm{c}$, hệ số khuếch đại là $\lvert H\rvert \approx \omega_\mathrm{c}/\omega$, giảm mười lần mỗi khi tần số tăng mười lần, và độ lệch pha tiến về $-90^\circ$. Giữa hai vùng đó là tần số
$$ \omega_\mathrm{c} = \frac{1}{RC} , \qquad f_\mathrm{c} = \frac{1}{2\pi RC} , $$ {#eq:sig-corner}
gọi là **tần số gãy** của bộ lọc. Ở đó điện kháng của tụ điện bằng điện trở, hệ số khuếch đại là $1/\sqrt{2} = 0{,}707$, và độ lệch pha là $-45^\circ$. Hệ số khuếch đại $1/\sqrt{2}$ làm công suất mà tín hiệu ra cấp cho tải giảm một nửa, nên tần số gãy còn được gọi là điểm nửa công suất. Tần số gãy là nơi bộ lọc bắt đầu cắt, chứ không phải một bức tường: tại tần số gãy nó vẫn cho qua 71 phần trăm biên độ, và ở hai lần tần số gãy là 45 phần trăm.

::: figure fig:sig-rc-gain-phase {fig=e2-02-rc-gain-phase width=1}
Hệ số khuếch đại (a) và độ lệch pha (b) của bộ lọc thông thấp RC, nét liền, và của bộ lọc thông cao, nét đứt, theo tần số tính bằng đơn vị tần số gãy $f_\mathrm{c}$, trên các trục tuyến tính thông thường. Tại $f = f_\mathrm{c}$, cả hai hệ số khuếch đại đều là $0{,}707$, và độ lệch pha là $-45^\circ$ và $+45^\circ$. Trên các trục này, phần đuôi của mỗi đường bị ép sát vào một trục, và mục sau vẽ chúng trên các trục logarit.
:::

::: example ex:sig-corner (Một bộ lọc 10 kΩ và 10 nF)
*Bài toán.* Một bộ lọc thông thấp RC có $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$. Tìm tần số gãy của nó, cùng hệ số khuếch đại và độ lệch pha ở một phần mười tần số gãy và ở mười lần tần số gãy.

*Lời giải.* Hằng số thời gian là $RC = \qty{10e3}{Ω} \times \qty{10e-9}{F} = \qty{1.0e-4}{s}$, nên
$$ f_\mathrm{c} = \frac{1}{2\pi \times \qty{1.0e-4}{s}} = \qty{1.59}{kHz} . $$
Ở $f = f_\mathrm{c}/10$, $\omega/\omega_\mathrm{c} = 0{,}1$, hệ số khuếch đại là $1/\sqrt{1{,}01} = 0{,}995$ và độ lệch pha là $-\arctan 0{,}1 = -5{,}7^\circ$. Ở $f = 10f_\mathrm{c} = \qty{15.9}{kHz}$, hệ số khuếch đại là $1/\sqrt{101} = 0{,}0995$ và độ lệch pha là $-\arctan 10 = -84{,}3^\circ$.

*Kiểm tra.* Hai tần số cách nhau 100 lần, và hệ số khuếch đại giảm từ gần 1 xuống gần $1/10$: dưới tần số gãy bộ lọc cho qua, trên tần số gãy hệ số khuếch đại gần bằng $\omega_\mathrm{c}/\omega = 0{,}1$. Hai độ lệch pha $-5{,}7^\circ$ và $-84{,}3^\circ$ cộng lại bằng $-90^\circ$, đúng như phải thế, vì $\arctan x + \arctan(1/x) = 90^\circ$.
:::

## Giản đồ phasor của mạch chia điện áp

::: figure fig:sig-phasor-divider {fig=e2-02-phasor-divider width=0.8}
Giản đồ phasor của bộ lọc thông thấp RC tại tần số gãy. Dòng điện $\hat{I}$ được vẽ dọc theo trục thực. Hiệu điện thế của điện trở $\hat{V}_R$ cùng phương với $\hat{I}$, hiệu điện thế của tụ điện $\hat{V}_C$ chậm pha $90^\circ$ so với nó, và hai cái cộng lại thành $\hat{V}_\mathrm{in}$. Tại tần số gãy, $\hat{V}_R$ và $\hat{V}_C$ có cùng độ lớn, bằng $0{,}707$ tín hiệu vào, và tín hiệu ra $\hat{V}_C$ chậm pha $45^\circ$ so với tín hiệu vào.
:::

Giản đồ phasor cho thấy vì sao độ lớn của tín hiệu ra không bằng độ lớn của tín hiệu vào trừ đi độ lớn của hiệu điện thế trên điện trở. Dòng điện qua hai linh kiện là như nhau. Hiệu điện thế trên điện trở cùng pha với nó, còn hiệu điện thế trên tụ điện chậm hơn nó một phần tư chu kì. Vì vậy hai hiệu điện thế vuông góc với nhau, và chúng cộng lại thành tín hiệu vào như hai cạnh góc vuông của một tam giác vuông (@fig:sig-phasor-divider). Tại tần số gãy, hai cạnh bằng nhau, mỗi cạnh bằng $1/\sqrt{2}$ tín hiệu vào. Một đồng hồ ở thang vôn xoay chiều chỉ $\qty{0.71}{V}$ trên điện trở và $\qty{0.71}{V}$ trên tụ điện khi trên cả hai là $\qty{1.0}{V}$, và các số chỉ không cộng lại thành toàn bộ. Dưới tần số gãy, cạnh của tụ điện là cạnh dài, và tín hiệu ra gần bằng tín hiệu vào; trên tần số gãy, cạnh của điện trở là cạnh dài, và tín hiệu ra nhỏ, chậm pha gần $90^\circ$.

Độ lệch pha không phải lúc nào cũng là một độ trễ. Khi $\omega \ll \omega_\mathrm{c}$, độ lệch pha trong @eq:sig-lowpass-gain gần bằng $-\omega/\omega_\mathrm{c} = -\omega RC$, và theo @fig:sig-sine-terms, đó là một độ trễ $RC$ cho mọi hàm sin chậm: một tín hiệu chậm đi ra muộn một hằng số thời gian và giữ nguyên hình dạng. Ở tần số cao, độ lệch pha dừng ở $-90^\circ$ và không tăng theo $\omega$ nữa, nên các hàm sin của một tín hiệu nhanh bị dịch đi những độ trễ khác nhau, và hình dạng của nó thay đổi.

## Bộ lọc thông cao RC

Đổi chỗ hai linh kiện, và lấy tín hiệu ra trên hai đầu điện trở (@fig:sig-rc-filters (b)). Cũng mạch chia điện áp đó cho
$$ H(\omega) = \frac{R}{R + 1/(\mathrm{i}\omega C)} = \frac{\mathrm{i}\omega/\omega_\mathrm{c}}{1 + \mathrm{i}\omega/\omega_\mathrm{c}} , \qquad \lvert H\rvert = \frac{\omega/\omega_\mathrm{c}}{\sqrt{1 + (\omega/\omega_\mathrm{c})^2}} , \qquad \arg H = 90^\circ - \arctan\frac{\omega}{\omega_\mathrm{c}} , $$ {#eq:sig-highpass}
với cùng tần số gãy $\omega_\mathrm{c} = 1/(RC)$. Đây là một **bộ lọc thông cao**: ở tần số thấp tụ điện chặn dòng điện, và tín hiệu ra nhỏ; ở tần số cao tụ điện gần như là một sợi dây, và tín hiệu ra bằng tín hiệu vào. Hệ số khuếch đại lại bằng $0{,}707$ tại tần số gãy, nơi độ lệch pha là $+45^\circ$: tín hiệu ra của bộ lọc thông cao sớm pha hơn tín hiệu vào (@fig:sig-rc-gain-phase).

Ở tần số không, bộ lọc thông cao hoàn toàn không có tín hiệu ra: nó loại bỏ phần không đổi của tín hiệu và giữ phần biến thiên. Đó là cách một tụ điện mắc nối tiếp ở đầu vào của bộ khuếch đại cho tiếng nhạc đi vào và giữ hiệu điện thế không đổi ở ngoài. Tụ điện và điện trở vào của bộ khuếch đại tạo thành bộ lọc thông cao, và tần số gãy phải nằm dưới tần số thấp nhất của tín hiệu.

::: example ex:sig-coupling (Một tụ điện ở đầu vào của bộ khuếch đại)
*Bài toán.* Một bộ khuếch đại có điện trở vào $\qty{10}{kΩ}$, và đầu vào của nó có một tụ điện $\qty{1.0}{\mu F}$ mắc nối tiếp, để chặn hiệu điện thế không đổi. Tìm tần số gãy của bộ lọc thông cao mà chúng tạo thành, cùng hệ số khuếch đại và độ lệch pha ở $\qty{20}{Hz}$, nốt thấp nhất của âm nhạc, và ở $\qty{50}{Hz}$.

*Lời giải.* Tụ điện mắc nối tiếp và điện trở vào nhận tín hiệu ra, nên đây là mạch của @fig:sig-rc-filters (b) với $R = R_\mathrm{in}$. Tần số gãy là
$$ f_\mathrm{c} = \frac{1}{2\pi \times \qty{10e3}{Ω} \times \qty{1.0e-6}{F}} = \qty{15.9}{Hz} . $$
Ở $\qty{20}{Hz}$, $\omega/\omega_\mathrm{c} = \omega RC = 2\pi \times 20 \times 0{,}010 = 1{,}2566$, và theo @eq:sig-highpass hệ số khuếch đại là $1{,}2566/\sqrt{1 + 1{,}5791} = 0{,}782$ và độ lệch pha là $90^\circ - \arctan 1{,}2566 = 38{,}5^\circ$. Ở $\qty{50}{Hz}$, $\omega/\omega_\mathrm{c} = 3{,}1416$, hệ số khuếch đại là $3{,}1416/\sqrt{1 + 9{,}8696} = 0{,}953$ và độ lệch pha là $17{,}7^\circ$.

*Kiểm tra.* Những nốt thấp nhất mất một phần năm biên độ, còn một nốt ở ba lần tần số gãy chỉ mất 5 phần trăm. Người thiết kế muốn giữ trọn tiếng trầm sẽ chọn một tụ điện lớn hơn, để dời tần số gãy xuống thấp; @exr:sig-coupling hỏi tụ phải lớn đến đâu.
:::

Chương 1 còn để lại một lời cảnh báo. Mọi kết quả trên chỉ đúng khi không nối gì vào đầu ra. Một tải mắc vào đầu ra thì song song với linh kiện ở dưới, và nó làm thay đổi cả hệ số khuếch đại lẫn tần số gãy, như vôn kế đã làm thay đổi mạch chia điện áp ở @sec:ckt-multimeter. Đầu ra của một bộ lọc là một nguồn Thévenin có tổng trở riêng, và tầng sau phải có tổng trở vào lớn hơn nó nhiều. @exr:sig-loaded-filter tính xem điều gì xảy ra khi không được như vậy.

::: check chk:sig-response
1. Một bộ lọc thông thấp có $R = \qty{4.7}{kΩ}$ và $C = \qty{22}{nF}$. Tìm tần số gãy của nó.
2. Cho hệ số khuếch đại và độ lệch pha của một bộ lọc thông thấp RC ở hai lần tần số gãy của nó, và của một bộ lọc thông cao RC ở một nửa tần số gãy của nó.
3. Một tín hiệu biên độ $\qty{1.0}{V}$ ở tần số gãy đi vào một bộ lọc thông thấp RC. Một đồng hồ đo và một máy hiện sóng chỉ biên độ bao nhiêu trên điện trở và trên tụ điện? Vì sao chúng không cộng lại thành $\qty{1.0}{V}$?
4. Một bộ lọc thông thấp RC có tần số gãy $\qty{1.0}{kHz}$. Một hàm sin chậm $\qty{10}{Hz}$ bị trễ bao nhiêu khi đi qua nó?
:::
