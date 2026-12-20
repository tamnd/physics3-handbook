---
title: Bài tập
source: content/M2-oscillations-and-waves/02-damping/exercises.md
source_hash: "7df0a474"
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
