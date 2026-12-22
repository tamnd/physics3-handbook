---
title: Vận tốc pha và vận tốc nhóm
source: content/M2-oscillations-and-waves/10-dispersion/01-dsp-phase-group.md
source_hash: "d89d96e9"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy giật nhẹ một đầu sợi dây, như ở Chương 6: xung tới đầu kia mà hình dạng không đổi. Bây giờ làm như vậy với chuỗi hạt của Chương 5. Lần này, theo sau xung là một dãy gợn nhỏ, và dãy gợn ấy dài dần ra khi xung chạy đi. Để hiểu các gợn đó do đâu mà có, ta xét những sóng mà mỗi môi trường truyền được. Một sóng điều hòa $y = A\cos(\omega t - kx)$ có biên độ $A$, số sóng $k = 2\pi/\lambda$, với $\lambda$ là bước sóng, và tần số góc $\omega$. Không phải cặp $k$ và $\omega$ nào cũng truyền được trong một môi trường. Với mỗi số sóng, môi trường chỉ cho phép một tần số góc, và quy tắc $\omega(k)$ là [hệ thức tán sắc]{.idx} của môi trường (Chương 5). Trên một sợi dây có lực căng $F_\mathrm{T}$ và khối lượng trên một đơn vị chiều dài $\mu$, Chương 6 đã tìm được $\omega = vk$ với $v = \sqrt{F_\mathrm{T}/\mu}$: đồ thị của $\omega(k)$ là một đường thẳng đi qua gốc tọa độ. Trên [chuỗi hạt]{.idx key="chuỗi hạt!tán sắc của"} của Chương 5, đồ thị bị uốn cong. Mục này cho thấy đồ thị cong như vậy thì sóng thay đổi ra sao.

## Tốc độ của một đỉnh sóng {#sec:dsp-phase-velocity}

Hãy theo dõi một đỉnh của sóng $y = A\cos(\omega t - kx)$. Tại một đỉnh sóng, pha $\omega t - kx$ có một giá trị cố định, chẳng hạn bằng không. Vậy đỉnh sóng ở vị trí $x = (\omega/k)\,t$, và nó chuyển động với tốc độ $\omega/k$.

::: definition def:dsp-phase-velocity (Vận tốc pha và tán sắc)
**Vận tốc pha** của một sóng điều hòa là tốc độ của các đỉnh sóng,
$$ v_\mathrm{p} = \frac{\omega}{k}. $$ {#eq:dsp-phase-velocity}
Một môi trường có **tán sắc** khi vận tốc pha phụ thuộc vào số sóng.
:::

Trên sợi dây, $v_\mathrm{p} = vk/k = v$ với mọi số sóng: sợi dây không có tán sắc. Một sóng có hình dạng bất kì là tổng của các sóng điều hòa (Chương 8 và Chương 9), và trên sợi dây tất cả các sóng đó chạy cùng một tốc độ. Vậy tổng của chúng cũng chạy với tốc độ đó, và một xung giữ nguyên hình dạng. Khi các sóng điều hòa chạy với tốc độ khác nhau, tổng của chúng thay đổi hình dạng trong khi chạy. Ta xem điều đó xảy ra thế nào ở tổng đơn giản nhất.

## Hai sóng có số sóng gần nhau {#sec:dsp-two-waves}

Cộng hai sóng điều hòa có cùng biên độ $A$ và các số sóng gần nhau $k_1$ và $k_2$. Mỗi sóng có tần số góc riêng, $\omega_1 = \omega(k_1)$ và $\omega_2 = \omega(k_2)$, cho bởi hệ thức tán sắc. @fig:dsp-two-waves (a) vẽ hai sóng tại một thời điểm. Ở một số chỗ, các đỉnh của chúng trùng nhau và hai sóng tăng cường nhau. Cách đó vài bước sóng, một đỉnh của sóng này gặp một hõm của sóng kia và hai sóng triệt tiêu nhau. Tổng của chúng, ở @fig:dsp-two-waves (b), là một chuỗi các nhóm sóng.

::: figure fig:dsp-two-waves {fig=m2-10-two-waves width=1 interactive=dsp-two-waves}
(a) Hai sóng có số sóng $k_1$ và $k_2$ gần nhau. (b) Tổng của chúng tại $t = 0$ (xám) và tại một thời điểm sau $t_1$ (đỏ), cùng với đường bao của tổng lúc sau (nét đứt). Ví dụ này có $v_\mathrm{g} = v_\mathrm{p}/2$, như trên nước sâu. Hãy theo dõi đỉnh sóng lúc đầu nằm ở chỗ cao nhất của nhóm giữa: tại $t_1$ nó không còn ở chỗ cao nhất nữa. Trên trang web, bạn thay đổi hệ thức tán sắc, và các đỉnh sóng cùng đường bao chạy với hai tốc độ của chúng.
:::

Đây là hình ảnh của hiện tượng [phách]{.idx key="phách!trong không gian"} ở Chương 4, nay theo không gian thay vì theo thời gian. Các nhóm sóng chuyển động, và phép suy luận sau đây tìm tốc độ của chúng.

::: derivation der:dsp-group-velocity (Tốc độ của các nhóm sóng)
Hai sóng là $y_1 = A\cos(\omega_1t - k_1x)$ và $y_2 = A\cos(\omega_2t - k_2x)$. Viết các giá trị trung bình và các hiệu của chúng là
$$ \bar{k} = \frac{k_1 + k_2}{2}, \quad \bar{\omega} = \frac{\omega_1 + \omega_2}{2}, \quad \Delta k = k_2 - k_1, \quad \Delta\omega = \omega_2 - \omega_1. $$
Chương 4 đã dùng đẳng thức biến tổng của hai côsin thành tích: $\cos\theta_1 + \cos\theta_2$ bằng hai lần côsin của nửa hiệu nhân với côsin của nửa tổng. Ở đây $\theta_1 = \omega_1t - k_1x$ và $\theta_2 = \omega_2t - k_2x$. Nửa tổng của chúng là $\bar{\omega}t - \bar{k}x$, và nửa hiệu là $(\Delta k\,x - \Delta\omega\,t)/2$. Hàm côsin là hàm chẵn nên dấu không quan trọng, và
$$ y_1 + y_2 = 2A\cos\left(\frac{\Delta k\,x - \Delta\omega\,t}{2}\right)\cos(\bar{\omega}t - \bar{k}x). $$ {#eq:dsp-two-wave-sum}
Thừa số thứ hai là [sóng mang]{.idx key="bó sóng!sóng mang"}: một sóng điều hòa có số sóng trung bình. Các đỉnh của nó chạy với tốc độ $\bar{\omega}/\bar{k}$, chính là vận tốc pha tại $\bar{k}$ khi $\Delta k$ nhỏ. Thừa số thứ nhất thay đổi chậm theo $x$ vì $\Delta k$ nhỏ. Đó là [đường bao]{.idx key="bó sóng!đường bao"}, và nó quyết định độ cao của sóng mang tại mỗi chỗ. Đường bao chỉ phụ thuộc vào $x$ và $t$ qua tổ hợp $\Delta k\,x - \Delta\omega\,t$. Vậy một điểm có độ cao cố định trên đường bao, chẳng hạn một nút, giữ $\Delta k\,x - \Delta\omega\,t$ không đổi, và nó chuyển động với tốc độ $\Delta\omega/\Delta k$.

Bây giờ cho $k_2$ tiến gần tới $k_1$. Tỉ số $\Delta\omega/\Delta k$ là độ dốc của dây cung nối hai điểm trên đồ thị của $\omega(k)$. Khi $\Delta k \to 0$, dây cung trở thành tiếp tuyến, và theo định nghĩa của đạo hàm, tốc độ của đường bao trở thành
$$ v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k}. $$ {#eq:dsp-group-velocity}
:::

@fig:dsp-group-xt vẽ tổng trong mặt phẳng $x$ và $t$. Mỗi đỉnh sóng chuyển động dọc theo một đường $x - v_\mathrm{p}t = \text{const}$, và mỗi nút của đường bao dọc theo một đường $x - v_\mathrm{g}t = \text{const}$. Các đường của đỉnh sóng cắt các đường của nút, nên các đỉnh sóng đi xuyên qua các nhóm sóng.

::: figure fig:dsp-group-xt {fig=m2-10-group-xt width=1}
Tổng ở @eq:dsp-two-wave-sum trong mặt phẳng vị trí và thời gian, với $v_\mathrm{p} = 2v_\mathrm{g}$. Màu đậm ở chỗ đường bao lớn. Mỗi đường mảnh là đường đi của một đỉnh sóng; mỗi đường nét đứt là đường đi của một nút của đường bao. Một đỉnh sóng đi vào một nhóm ở mép sau và rời nhóm ở mép trước.
:::

::: definition def:dsp-group-velocity (Vận tốc nhóm)
**Vận tốc nhóm** của một sóng có hệ thức tán sắc $\omega(k)$ là $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$, tốc độ của đường bao của một nhóm sóng có số sóng gần $k$.
:::

Năng lượng của sóng nằm ở chỗ đường bao lớn, nên năng lượng chuyển động cùng các nhóm sóng, với tốc độ $v_\mathrm{g}$. Một tín hiệu, chẳng hạn một thông điệp gửi đi bằng cách bật và tắt một sóng, cũng chạy với tốc độ $v_\mathrm{g}$. Không một đỉnh sóng riêng lẻ nào mang năng lượng từ đầu này đến đầu kia của môi trường.

Bây giờ là câu trả lời cho câu hỏi ở @fig:dsp-predict. Trên nước sâu, hệ thức tán sắc là $\omega = \sqrt{gk}$, mà @sec:dsp-water phát biểu và kiểm tra. Khi đó $v_\mathrm{p} = \omega/k = \sqrt{g/k}$, và
$$ v_\mathrm{g} = \frac{\mathrm{d}}{\mathrm{d}k}\sqrt{gk} = \frac{1}{2}\sqrt{\frac{g}{k}} = \frac{v_\mathrm{p}}{2}. $$
Vậy đỉnh sóng chạy nhanh gấp đôi nhóm sóng. Nó không ở lại giữa nhóm: nó chạy lên phía trước của nhóm và tắt dần ở đó, trong khi các đỉnh sóng mới lớn lên ở phía sau. Với sóng lừng có chu kì $T = \qty{10}{s}$, $\omega = 2\pi/T = \qty{0.628}{rad/s}$ và $k = \omega^2/g = \qty{0.0402}{rad/m}$, nên bước sóng là \qty{156}{m}, các đỉnh sóng chạy với $v_\mathrm{p} = \qty{15.6}{m/s}$ và các nhóm sóng với $v_\mathrm{g} = \qty{7.8}{m/s}$. Đứng trên cầu tàu nhìn một nhóm sóng, bạn có thể thấy các đỉnh sóng chạy xuyên qua nó.

## Dây cung và tiếp tuyến {#sec:dsp-chord-tangent}

Đồ thị của $\omega(k)$ cho thấy cả hai tốc độ cùng lúc, như @fig:dsp-chord-tangent. Lấy một điểm $(k_0, \omega(k_0))$ trên đồ thị. Vận tốc pha $\omega(k_0)/k_0$ là độ dốc của dây cung nối gốc tọa độ với điểm đó. Vận tốc nhóm là độ dốc của tiếp tuyến tại điểm đó.

::: figure fig:dsp-chord-tangent {fig=m2-10-chord-tangent width=0.62}
Hệ thức tán sắc của chuỗi hạt ở Chương 5. Tại số sóng $k_0$, dây cung từ gốc tọa độ (nét liền) dốc hơn tiếp tuyến (nét đứt), nên tại đó $v_\mathrm{g} < v_\mathrm{p}$.
:::

Từ hình dạng của đồ thị có ba trường hợp:

- một đường thẳng qua gốc tọa độ, $\omega = vk$: dây cung và tiếp tuyến là cùng một đường, và $v_\mathrm{g} = v_\mathrm{p} = v$ với mọi $k$;
- một đồ thị uốn cong xuống, như với chuỗi hạt và với nước sâu: tiếp tuyến ít dốc hơn dây cung, nên $v_\mathrm{g} < v_\mathrm{p}$, và các đỉnh sóng chạy lên phía trước xuyên qua các nhóm;
- một đồ thị uốn cong lên, như với một dây cứng (@sec:dsp-stiff-string) và với các gợn sóng ngắn trên mặt nước (@sec:dsp-water): $v_\mathrm{g} > v_\mathrm{p}$, và các đỉnh sóng tụt về phía sau xuyên qua các nhóm.

## Trở lại chuỗi hạt {#sec:dsp-chain}

Chương 5 đã tìm được hệ thức tán sắc của một chuỗi dài gồm các hạt khối lượng $m$, cách nhau $a$, nối với nhau bằng các mối nối có độ cứng $\kappa$:
$$ \omega = 2\sqrt{\frac{\kappa}{m}}\,\left|\sin\frac{ka}{2}\right|. $$ {#eq:dsp-chain}
@fig:dsp-chain-model vẽ chuỗi hạt và hai sóng của nó. Một sợi dây căng với lực căng $F_\mathrm{T}$, có buộc các hạt, hoạt động giống như vậy với các dao động ngang nhỏ. Lực ngang mà một đoạn dây tác dụng lên một hạt bằng $F_\mathrm{T}$ nhân với độ dốc của đoạn dây đó, và độ dốc bằng hiệu các vị trí ngang của hai hạt chia cho $a$. Vậy mỗi đoạn dây đóng vai trò một lò xo có $\kappa = F_\mathrm{T}/a$.

::: figure fig:dsp-chain-model {fig=m2-10-chain-model width=1}
(a) Chuỗi hạt: các khối lượng $m$ cách nhau $a$, nối với nhau bằng các mối nối có độ cứng $\kappa$. (b) Một sóng có bước sóng $4a$ trên một sợi dây xâu hạt, tại một thời điểm. Các hạt chuyển động ngang so với sợi dây, và đường sin nét đứt đi qua chúng là sóng. (c) Sóng ngắn nhất, $\lambda = 2a$: mỗi hạt chuyển động ngược chiều với hai hạt bên cạnh.
:::

Với $0 < k \le \pi/a$, hai vận tốc là
$$ v_\mathrm{p} = \frac{\omega}{k} = a\sqrt{\frac{\kappa}{m}}\;\frac{\sin(ka/2)}{ka/2}, \qquad v_\mathrm{g} = \frac{\mathrm{d}\omega}{\mathrm{d}k} = a\sqrt{\frac{\kappa}{m}}\,\cos\frac{ka}{2}. $$ {#eq:dsp-chain-velocities}
Vận tốc nhóm suy ra từ quy tắc đạo hàm hàm hợp: đạo hàm của $\sin(ka/2)$ theo $k$ là $(a/2)\cos(ka/2)$. @fig:dsp-chain-velocities vẽ cả hai vận tốc.

::: figure fig:dsp-chain-velocities {fig=m2-10-chain-velocities width=1}
(a) Hệ thức tán sắc của chuỗi hạt từ $-\pi/a$ đến $\pi/a$. Gần $k = 0$, nó bám theo các đường thẳng chấm chấm của sóng dài. (b) Vận tốc pha và vận tốc nhóm, tính theo tốc độ $a\sqrt{\kappa/m}$ của sóng dài. Tại $k = \pi/a$, vận tốc nhóm bằng không, nhưng vận tốc pha thì không.
:::

Hãy đọc ba vùng của đồ thị.

- Sóng dài, $ka \ll 1$. Khi đó $\sin(ka/2) \approx ka/2$ và $\cos(ka/2) \approx 1$, nên $v_\mathrm{p} \approx v_\mathrm{g} \approx a\sqrt{\kappa/m}$. Khi bước sóng gấp nhiều lần khoảng cách giữa các hạt, những khoảng trống giữa các hạt không còn ảnh hưởng gì. Sóng chạy như trên một sợi dây đồng chất có $\mu = m/a$ và $F_\mathrm{T} = \kappa a$, và $\sqrt{F_\mathrm{T}/\mu} = a\sqrt{\kappa/m}$ là cùng một tốc độ.
- Sóng ngắn hơn. Hàm sin tăng chậm hơn đối số của nó, nên đồ thị uốn cong xuống và $v_\mathrm{g} < v_\mathrm{p}$. Sóng ngắn chạy chậm hơn sóng dài.
- Sóng ngắn nhất, $k = \pi/a$ và $\lambda = 2a$. Mỗi hạt chuyển động ngược chiều với hai hạt bên cạnh, như ở @fig:dsp-chain-model (c). Vận tốc pha là $2a\sqrt{\kappa/m}/\pi$, nhưng vận tốc nhóm là $a\sqrt{\kappa/m}\cos(\pi/2) = 0$. Hình ảnh đó là một sóng dừng, và không có năng lượng nào truyền dọc theo chuỗi.

Tần số góc lớn nhất là $2\sqrt{\kappa/m}$. Kích thích một đầu chuỗi với tần số cao hơn thế thì không có sóng nào truyền đi: các hạt gần nguồn kích thích rung lên, và chuyển động tắt dần dọc theo chuỗi.

Mô phỏng `chain` (sims/M2/chain) kích thích một đầu của một chuỗi 400 hạt theo cách đó. Trong hệ đơn vị với $m = \kappa = a = 1$, tần số cắt là $\qty{2}{rad/s}$. Ở $\qty{1}{rad/s}$, mặt đầu của sóng chuyển động với 0,835 khoảng cách hạt mỗi giây, gần với vận tốc nhóm 0,866 từ @eq:dsp-chain-velocities. Ở $\qty{2.5}{rad/s}$, không có mặt đầu nào chuyển động dọc theo chuỗi: biên độ giảm theo hệ số 0,25 từ mỗi hạt sang hạt kế tiếp, và mỗi hạt chuyển động ngược chiều với các hạt bên cạnh.

::: example ex:dsp-beads (Sóng trên một sợi dây xâu đai ốc)
Một sợi dây mang các đai ốc khối lượng $m = \qty{10}{g}$, cứ $a = \qty{10}{cm}$ một cái, và được căng với lực căng $F_\mathrm{T} = \qty{20}{N}$, như ở Chương 5. (a) Tìm tần số cao nhất có thể truyền dọc theo sợi dây. (b) Tìm vận tốc pha và vận tốc nhóm của sóng có bước sóng $\lambda = \qty{40}{cm}$. (c) So sánh chúng với tốc độ trên một sợi dây có cùng khối lượng trên một đơn vị chiều dài nhưng không có hạt. @fig:dsp-beads-example vẽ hệ thức tán sắc.

*Ước lượng.* Một sợi dây không có hạt với khối lượng trên một đơn vị chiều dài $\mu = m/a = \qty{0.10}{kg/m}$ truyền sóng với tốc độ $\sqrt{F_\mathrm{T}/\mu} \approx \qty{14}{m/s}$. Một sóng dài \qty{40}{cm} chỉ trải trên bốn hạt, nên các hạt phải có ảnh hưởng, và sóng sẽ chạy chậm hơn một chút.

*Lời giải.* Mỗi đoạn dây đóng vai trò một lò xo có $\kappa = F_\mathrm{T}/a = \qty{200}{N/m}$, nên $\sqrt{\kappa/m} = \qty{141.4}{rad/s}$.

(a) Tần số góc lớn nhất là $2\sqrt{\kappa/m} = \qty{283}{rad/s}$, và tần số cao nhất là $f = \qty{283}{rad/s}/(2\pi) = \qty{45.0}{Hz}$.

(b) Số sóng là $k = 2\pi/\lambda = \qty{15.71}{rad/m}$, nên $ka = \pi/2$. Khi đó $\omega = \qty{283}{rad/s} \times \sin(\pi/4) = \qty{200}{rad/s}$, và theo @eq:dsp-chain-velocities
$$ v_\mathrm{p} = \frac{\omega}{k} = \frac{\qty{200}{rad/s}}{\qty{15.71}{rad/m}} = \qty{12.7}{m/s}, \qquad v_\mathrm{g} = a\sqrt{\frac{\kappa}{m}}\cos\frac{\pi}{4} = \qty{14.14}{m/s} \times 0.7071 = \qty{10.0}{m/s}. $$
(c) Không có hạt, cả hai tốc độ đều bằng $\sqrt{F_\mathrm{T}/\mu} = \qty{14.1}{m/s}$. Trên sợi dây xâu hạt, các đỉnh của sóng này chậm hơn 10 phần trăm, và các nhóm sóng chậm hơn 29 phần trăm.
:::

::: figure fig:dsp-beads-example {fig=m2-10-beads-example width=0.8}
Hệ thức tán sắc của sợi dây xâu đai ốc ở @ex:dsp-beads với ba lực căng, đến $k = \pi/a = \qty{31.4}{rad/m}$. Trên đường cong ứng với \qty{20}{N}, chấm tròn đánh dấu sóng dài \qty{40}{cm}, cùng dây cung và tiếp tuyến. Đường chấm chấm là một sợi dây không có hạt với lực căng \qty{20}{N}. Lực căng lớn hơn nâng cả đường cong lên nhưng không dời điểm cuối của nó theo $k$.
:::

::: check chk:dsp-phase-group
1. Hệ thức tán sắc của một môi trường là đường thẳng $\omega = \qty{50}{rad/s} + (\qty{2.0}{m/s})\,k$. Tìm $v_\mathrm{g}$, và $v_\mathrm{p}$ tại $k = \qty{10}{rad/m}$ và tại $k = \qty{100}{rad/m}$. Môi trường có tán sắc không?
2. Hai sóng có $k_1 = \qty{10.0}{rad/m}$ với $\omega_1 = \qty{20.0}{rad/s}$, và $k_2 = \qty{10.5}{rad/m}$ với $\omega_2 = \qty{20.6}{rad/s}$. Tìm tốc độ của các đỉnh sóng và tốc độ của đường bao của tổng hai sóng.
3. Sợi dây ở @ex:dsp-beads được kích thích với tần số \qty{45.0}{Hz}. Năng lượng truyền dọc theo sợi dây với tốc độ bao nhiêu?
:::
