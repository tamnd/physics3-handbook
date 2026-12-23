---
title: Bài tập
source: content/M2-oscillations-and-waves/02-damping/exercises.md
source_hash: "0e83f3e4"
translator: agent
reviewed_by: ""
---

Lấy $g = \const{g}$. Cho mỗi đáp số với số chữ số có nghĩa của dữ kiện.

## Sự tắt dần và phương trình

::: exercise exr:dmp-swing-count {level=1 kind=computation}
Một chiếc xích đu mất 5,0 % biên độ trong mỗi lần đưa, lần nào cũng cùng một tỉ lệ. (a) Tìm giảm lượng lôga $\Lambda$ và hệ số phẩm chất $Q$ của nó. (b) Sau bao nhiêu lần đưa thì biên độ của nó giảm một nửa? (c) Nó mất bao nhiêu phần năng lượng trong mỗi lần đưa?
:::

::: exercise exr:dmp-units {level=1 kind=derivation}
(a) Từ @eq:dmp-equation, chứng tỏ rằng hệ số cản $b$ có đơn vị kg/s, và $\gamma = b/m$ có đơn vị $\unit{1/s}$. (b) Chứng tỏ rằng $Q = \omega_0/\gamma$ không có đơn vị. (c) Chứng tỏ rằng $b_\mathrm{c} = 2\sqrt{km}$ có đơn vị của $b$.
:::

::: exercise exr:dmp-trace {level=1 kind=computation}
@fig:dmp-exr-trace là bản ghi của một vật gắn lò xo được thả không vận tốc đầu. (a) Đọc độ dời ban đầu $x_0$, cực đại thứ tư sau lúc bắt đầu và thời điểm của nó, rồi tìm chu kì $T_\mathrm{d}$. (b) Tìm giảm lượng lôga $\Lambda$ và $Q$. (c) Tìm hệ số tắt dần $\gamma$.
:::

::: figure fig:dmp-exr-trace {fig=m2-02-exr-trace width=1}
Bản ghi sự tắt dần của một vật gắn lò xo, được thả không vận tốc đầu. Các chấm đánh dấu các cực đại (@exr:dmp-trace).
:::

::: exercise exr:dmp-roots {level=2 kind=computation}
@fig:dmp-exr-roots cho thấy các nghiệm của phương trình đặc trưng của ba dao động tử A, B và C, theo đơn vị $\unit{1/s}$. Với mỗi dao động tử, tìm $\gamma$ và $\omega_0$ từ các nghiệm, gọi tên chế độ của nó, và tìm $Q$. Gợi ý: các nghiệm của $s^2 + \gamma s + \omega_0^2 = 0$ có tổng là $-\gamma$ và tích là $\omega_0^2$.
:::

::: figure fig:dmp-exr-roots {fig=m2-02-exr-roots width=0.85}
Các nghiệm của ba dao động tử tắt dần trong mặt phẳng phức, theo đơn vị $\unit{1/s}$: một cặp A, một nghiệm kép B và hai nghiệm thực C (@exr:dmp-roots).
:::

::: exercise exr:dmp-shift {level=1 kind=computation}
Với hệ số phẩm chất nào thì chu kì của một dao động tử tắt dần dài hơn 1,0 % so với khi không có tắt dần? Dùng @eq:dmp-omega-d, và so sánh với phép gần đúng @eq:dmp-shift.
:::

## Các chế độ

::: exercise exr:dmp-critical-check {level=2 kind=derivation}
Khi tắt dần tới hạn, chuyển động là $x = (C + Dt)e^{-\omega_0t}$, @eq:dmp-critical. (a) Tìm $C$ và $D$ khi bắt đầu tại $x_0$ với vận tốc $v_0$. (b) Với $x_0 > 0$, chứng tỏ rằng chuyển động đi qua số không tại một thời điểm $t > 0$ chỉ khi $v_0 < -\omega_0x_0$. (c) Một cánh cửa ở $x_0 = 90^\circ$ được đẩy về phía khung với $v_0 = -2\omega_0x_0$. Khi nào nó tới khung?
:::

::: exercise exr:dmp-bounce {level=2 kind=context}
Một người thợ ấn một góc của chiếc ô tô xuống rồi thả ra. @fig:dmp-exr-bounce là bản ghi. Góc xe đó mang $m = \qty{350}{kg}$. (a) Đọc lần vọt lố đầu tiên và chu kì $T_\mathrm{d}$. (b) Tìm $\gamma$, $\omega_0$ và tỉ số tắt dần $b/b_\mathrm{c}$. (c) Tìm độ cứng lò xo $k$ và hệ số cản $b$ của góc xe đó. (d) Bộ giảm xóc có bị mòn không?
:::

::: figure fig:dmp-exr-bounce {fig=m2-02-exr-bounce width=1}
Phép thử nảy ở một góc của chiếc ô tô: độ dời của thân xe sau khi nó bị ấn xuống một đoạn $x_0$ rồi được thả ra (@exr:dmp-bounce).
:::

::: exercise exr:dmp-meter {level=3 kind=context}
Kim của một đồng hồ đo kim có $f_0 = \qty{2.0}{Hz}$ khi không có tắt dần. Số chỉ của nó được coi là ổn định khi kim ở trong phạm vi 2 % của độ thay đổi quanh giá trị mới. (a) Khi tắt dần tới hạn, kim cần bao lâu để ổn định? (b) Người thiết kế chấp nhận một lần vọt lố 2 %. Chị nên chọn hệ số tắt dần $\gamma$ nào, và nó tiết kiệm được bao nhiêu thời gian? (c) Vì sao một nhà sản xuất đồng hồ đo vẫn có thể chọn một độ tắt dần lớn hơn giá trị này một chút?
:::

::: exercise exr:dmp-cross {level=3 kind=derivation}
Một dao động tử tắt dần mạnh, $\gamma > 2\omega_0$, bắt đầu tại $x_0 > 0$ với vận tốc $v_0$. (a) Chứng tỏ rằng nó đi qua số không nhiều nhất một lần. (b) Chứng tỏ rằng nó đi qua số không đúng khi $v_0 < s_-x_0$, với $s_-$ là nghiệm âm hơn. (c) @fig:dmp-exr-cross cho thấy bốn cách bắt đầu với $\gamma = 3\omega_0$. Cách nào đi qua số không, và khi nào?
:::

::: figure fig:dmp-exr-cross {fig=m2-02-exr-cross width=1}
Tắt dần mạnh, $\gamma = 3\omega_0$, từ cùng một vị trí $x_0$ với bốn vận tốc đầu $v_0/\omega_0x_0 = +1$, 0, $-1$ và $-3$ (@exr:dmp-cross).
:::

## Năng lượng và Q

::: exercise exr:dmp-energy-rate {level=2 kind=derivation}
(a) Chứng tỏ rằng công suất của lực cản lên một dao động tử tắt dần là $-b\dot{x}^2$. (b) Khi tắt dần yếu, viết $x \approx A\cos(\omega_0t - \varphi)$ trong một chu kì, và chứng tỏ rằng trung bình của $b\dot{x}^2$ trong chu kì đó là $\gamma E$, với $E = \tfrac12 kA^2$. (c) Chứng tỏ rằng năng lượng mất đi trong một chu kì vào khoảng $2\pi E/Q$.
:::

::: exercise exr:dmp-tuning-fork {level=1 kind=computation}
Một âm thoa $\qty{440}{Hz}$ được gõ. Năng lượng âm của nó giảm 60 dB, tức là $10^6$ lần, trong $\qty{20}{s}$. (a) Tìm $\gamma$, $\tau$ và $Q$. (b) Biên độ của nó đã giảm bao nhiêu lần trong thời gian đó?
:::

::: exercise exr:dmp-ligo {level=2 kind=context}
Các sợi silica treo gương của LIGO dao động như các dây đàn vĩ cầm. Lấy một mode ở $\qty{500}{Hz}$ với $Q = 2 \times 10^9$, giá trị cao nhất đo được cho các mode này [@cumming2020]. (a) Tìm thời gian tắt dần năng lượng $\tau$ của nó theo ngày. (b) Nó cần bao lâu để mất một nửa năng lượng, và nó thực hiện bao nhiêu chu kì trong thời gian đó? (c) Sợi bị làm cho ngân lên bởi một trận động đất nhỏ. Vì sao nó tiếp tục ngân rất lâu sau khi sự rung lắc đã dừng?
:::

## Những định luật ma sát khác

::: exercise exr:dmp-coulomb-record {level=1 kind=computation}
Một khối $\qty{0.20}{kg}$ gắn trên một lò xo $k = \qty{8.0}{N/m}$ trượt trên mặt bàn và được thả không vận tốc đầu tại $x = \qty{8.0}{cm}$. @fig:dmp-exr-coulomb là bản ghi chuyển động của nó. (a) Đọc các điểm quay lui, và chứng tỏ rằng chúng giảm một lượng như nhau sau mỗi nửa lần dao động. (b) Tìm $x_\mathrm{f}$ và hệ số ma sát trượt $\mu_k$. (c) Khối dừng lại ở đâu và khi nào? (d) Chu kì dao động của nó là bao nhiêu?
:::

::: figure fig:dmp-exr-coulomb {fig=m2-02-exr-coulomb width=1}
Bản ghi của một khối gắn lò xo trượt trên mặt bàn có ma sát khô, được thả không vận tốc đầu tại \qty{8.0}{cm}. Các chấm đánh dấu các điểm quay lui (@exr:dmp-coulomb-record).
:::

::: exercise exr:dmp-which-law {level=2 kind=computation}
Ba dao động tử, mỗi cái được thả tại $\qty{100}{mm}$, cho các biên độ sau, cứ \qty{10}{s} một lần. @fig:dmp-exr-which-law vẽ chúng.

| $t$ (s) | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| bản ghi 1, $A$ (mm) | 100 | 80 | 60 | 40 | 20 |
| bản ghi 2, $A$ (mm) | 100 | 66,7 | 50,0 | 40,0 | 33,3 |
| bản ghi 3, $A$ (mm) | 100 | 70,0 | 49,0 | 34,3 | 24,0 |

(a) Mỗi bản ghi tuân theo định luật ma sát nào? (b) Với mỗi bản ghi, tìm hằng số của đường bao: độ giảm của $A$ trong mỗi giây, hệ số tắt dần $\gamma$, hoặc $\kappa$. (c) Trong ba dao động tử, cái nào dừng hẳn trong vòng một phút?
:::

::: figure fig:dmp-exr-which-law {fig=m2-02-exr-which-law width=0.85}
Biên độ của ba sự tắt dần, cứ \qty{10}{s} một lần (@exr:dmp-which-law).
:::

::: exercise exr:dmp-quadratic-halving {level=2 kind=derivation}
(a) Từ @eq:dmp-quadratic-envelope, chứng tỏ rằng với lực cản bậc hai, biên độ cần thời gian $1/(\kappa A)$ để giảm từ $A$ xuống $A/2$. Chứng tỏ rằng các lần giảm một nửa kể từ $A_0$ kéo dài $t_1$, $2t_1$, $4t_1$, và cứ thế, với $t_1 = 1/(\kappa A_0)$. (b) Con lắc của @sec:dmp-decay-lab trong không khí có $\kappa = \qty{0.013}{1/(m s)}$. Nếu chỉ có sự mất mát này, biên độ của nó cần bao lâu để giảm từ 15 xuống \qty{7.5}{cm}, rồi xuống \qty{3.75}{cm}? (c) Nếu chỉ có sự mất mát tuyến tính, $\gamma/2 = \qty{0.0011}{1/s}$, mỗi lần giảm một nửa kéo dài bao lâu? Sự mất mát nào thắng ở biên độ lớn, và sự mất mát nào thắng ở biên độ nhỏ?
:::

::: exercise exr:dmp-coulomb-period {level=2 kind=derivation}
Một vật gắn lò xo trượt với lực ma sát khô $F_\mathrm{f}$. (a) Dùng @eq:dmp-coulomb-force để chứng tỏ rằng mỗi nửa lần dao động kéo dài đúng $\pi/\omega_0$, bất kể biên độ. (b) Chứng tỏ rằng các điểm quay lui nằm trên hai đường thẳng có hệ số góc $\pm 2F_\mathrm{f}\omega_0/\pi k$. (c) Chứng tỏ rằng năng lượng mất đi trong một chu kì vào khoảng $4F_\mathrm{f}A$ khi $A \gg x_\mathrm{f}$, và $Q$ của chu kì đó, $2\pi E/\Delta E$, bằng $\pi A/4x_\mathrm{f}$.
:::

::: exercise exr:dmp-heavy-light {level=1 kind=estimation}
Hai chai nhựa cùng hình dạng treo trên hai sợi dây dài \qty{1}{m}. Một chai đầy cát, \qty{0.95}{kg}; chai kia rỗng, \qty{25}{g}. Không khí cản cả hai như nhau. Chai đầy có $Q \approx 620$ trong không khí. Ước lượng $Q$ của chai rỗng, và nó dao động trong khoảng bao lâu trước khi biên độ giảm còn 4 phần trăm.
:::

## Bài thực hành

::: exercise exr:dmp-lab-q {level=1 kind=data}
Dùng các số đọc mô phỏng của lần chạy trong không khí, tệp `extract/air.csv` của bộ dữ liệu `dmp-pendulum-decay`. (a) Chỉ từ lần đưa 0 và lần đưa 100, tìm giảm lượng lôga và $Q$. Sai số của mỗi biên độ là \qty{0.8}{mm}; sai số của $Q$ bạn tìm được là bao nhiêu? (b) Làm lại với lần đưa 0 và 50, rồi với lần đưa 50 và 100. (c) So sánh với phép khớp của cả 101 lần đưa trong @sec:dmp-decay-lab, $Q \approx 620$, và với hai nửa của nó. Các giá trị từ hai điểm cho thấy điều gì, và che giấu điều gì?
:::

::: exercise exr:dmp-lab-water-period {level=3 kind=context}
Một bạn đọc làm một lần chạy thật của @lab:dmp-pendulum-decay với một chai có $m = \qty{0.950}{kg}$ và $V = \qty{0.50}{L}$. Chị đo được $T = \qty{2.01}{s}$ trong không khí và $T_\mathrm{w} = \qty{3.40}{s}$ trong nước. (a) Tìm khối lượng kèm theo $m_\mathrm{a}$ và tỉ số $m_\mathrm{a}/\rho V$. So sánh nó với các giá trị của một quả cầu và của một hình trụ dài. (b) Chị đổ đầy cùng chiếc chai đó bằng bi chì tới $\qty{3.0}{kg}$. Chị chờ đợi chu kì trong nước là bao nhiêu? (c) Vì sao nước ít ảnh hưởng hơn tới một quả nặng nặng hơn? Điều đó có ý nghĩa gì với một đồng hồ quả lắc, có quả nặng dao động trong không khí?
:::

::: exercise exr:dmp-lab-mixed {level=3 kind=data}
@fig:dmp-exr-lab-mixed cho thấy giảm lượng lôga của mỗi khối 20 lần đưa của lần chạy mô phỏng trong không khí, theo biên độ trung bình $\bar{A}$ của khối, cùng với sai số chuẩn của nó. (a) Từ tổng trong @sec:dmp-friction-laws, khi không có ma sát khô, chứng tỏ rằng $\Lambda = (\gamma/2 + \kappa\bar{A})\,T$ phải là một đường thẳng. (b) Vẽ đường thẳng khớp nhất, và tìm $\gamma/2$ và $\kappa$ từ tung độ gốc và hệ số góc của nó, với $T = \qty{2.006}{s}$. (c) Tìm $C_\mathrm{D}$ như trong @sec:dmp-decay-lab, và so sánh với kết quả của hai nửa. Vì sao các sai số lớn như vậy?
:::

::: figure fig:dmp-exr-lab-mixed {fig=m2-02-exr-lab-mixed width=0.85}
Số đọc mô phỏng, không phải một phép đo. Giảm lượng lôga $\Lambda$ của mỗi khối 20 lần đưa của lần chạy trong không khí theo biên độ trung bình của khối, cùng với sai số chuẩn của mỗi khối (@exr:dmp-lab-mixed).
:::
