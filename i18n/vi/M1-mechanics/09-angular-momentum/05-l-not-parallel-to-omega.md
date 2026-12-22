---
title: Khi L và ω khác phương
source: content/M1-mechanics/09-angular-momentum/05-l-not-parallel-to-omega.md
source_hash: "78420278"
translator: agent:m1ch09
reviewed_by: ""
---

Ngồi trong một chiếc ô tô có bánh xe cân bằng kém, bạn thấy vô lăng rung trong tay khi chạy nhanh. Một nguyên nhân có thể là mômen động lượng của bánh xe không nằm dọc theo trục. Mục 9.2 đã tìm được $\mathbf{L} = I\boldsymbol{\omega}$ cho một vật đối xứng quanh trục của nó, và vật đơn giản nhất không đối xứng như vậy là một quả tạ nghiêng. Lấy một thanh nhẹ có một vật nhỏ khối lượng $m$ ở mỗi đầu. Gắn thanh vào một trục quay đi qua tâm của nó, sao cho thanh hợp với trục một góc $\theta$. Mỗi vật cách tâm một khoảng $r$. Hai ổ trục giữ trục quay, và vật quay với vận tốc góc không đổi $\boldsymbol{\omega}$, như @fig:dumbbell-tilted cho thấy.

## L quay cùng với vật

Mỗi vật nhỏ chuyển động trên một đường tròn quanh trục với tốc độ $\omega r\sin\theta$. Vận tốc của nó vuông góc với mặt phẳng chứa thanh và trục, còn vị trí của nó tính từ tâm thì nằm dọc theo thanh. Vì vậy theo @eq:angular-momentum, mômen động lượng của nó đối với tâm nằm trong mặt phẳng chứa thanh và trục, và vuông góc với thanh. Hai vật cho cùng một vectơ, và vectơ tổng có độ lớn $L = 2mr^2\omega\sin\theta$. Thành phần của nó dọc theo trục là $2mr^2\omega\sin^2\theta = I\omega$, đúng như @eq:l-i-omega. Nhưng nó còn có một thành phần vuông góc với trục:
$$ L_\perp = 2mr^2\omega\sin\theta\cos\theta . $$
Vậy $\mathbf{L}$ không cùng phương với $\boldsymbol{\omega}$. Thành phần $L_\perp$ gắn cố định với vật, và nó quay cùng với vật với tốc độ $\omega$. Một vectơ có độ lớn không đổi $L_\perp$ quay với tốc độ $\omega$ thì thay đổi với tốc độ
$$ \left|\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t}\right| = \omega L_\perp . $$ {#eq:dl-dt-tilted}
Theo @eq:torque-angular-momentum-system, phải có một mômen ngoại lực có độ lớn này tác dụng lên vật. Chỉ có các ổ trục mới tạo ra được nó. Chúng đẩy vào trục quay bằng hai lực ngang bằng nhau và ngược chiều, và hai lực này quay cùng với vật. Trục quay đẩy ngược lại các ổ trục, và các ổ trục bị rung. Đây là tuế sai của Mục 9.4 theo chiều ngược lại. Ở đó một mômen lực làm $\mathbf{L}$ quay; ở đây vật làm $\mathbf{L}$ quay, và các ổ trục phải tạo ra mômen lực. Khi thanh vuông góc với trục, $\cos\theta = 0$, và các ổ trục không chịu mômen nào.

::: figure fig:dumbbell-tilted {fig=m1-09-dumbbell-tilted width=1}
Một thanh có hai vật nhỏ quay trên một trục và hợp với trục một góc $\theta$. Mômen động lượng $\mathbf{L}$ của nó vuông góc với thanh, không cùng phương với $\boldsymbol{\omega}$. Thành phần $\mathbf{L}_\perp$ quay cùng với vật, nên hai ổ trục phải đẩy vào trục quay bằng các lực $\mathbf{F}$ và $-\mathbf{F}$. Ở thời điểm này ổ trục bên trái đẩy lên và ổ trục bên phải đẩy xuống. Nửa vòng sau, các lực đổi chiều.
:::

::: example ex:tilted-dumbbell (Các ổ trục của một quả tạ nghiêng)
Hai vật khối lượng $m = \qty{0.50}{kg}$ ở cách tâm một thanh nhẹ $r = \qty{0.20}{m}$, và thanh hợp với trục một góc $\theta = \qty{60}{°}$. Trục quay với $\omega = \qty{20}{rad/s}$, và hai ổ trục của nó cách nhau $b = \qty{0.30}{m}$. Tìm mômen lực mà các ổ trục tạo ra và lực ngang tác dụng lên mỗi ổ trục.

*Ước lượng.* $L \approx 2\times\qty{0.5}{kg}\times(\qty{0.2}{m})^2\times\qty{20}{rad/s} \approx \qty{0.8}{kg m^2/s}$, và khoảng một nửa của nó vuông góc với trục. Mômen lực vào khoảng $\qty{20}{rad/s}\times\qty{0.4}{kg m^2/s} = \qty{8}{N m}$, và lực vào khoảng $\qty{8}{N m}/\qty{0.3}{m} \approx \qty{27}{N}$.

*Lời giải.* Thành phần của $\mathbf{L}$ vuông góc với trục là
$$ L_\perp = 2mr^2\omega\sin\theta\cos\theta = 2\times\qty{0.50}{kg}\times(\qty{0.20}{m})^2\times\qty{20}{rad/s}\times0.866\times0.500 = \qty{0.346}{kg m^2/s} . $$
Theo @eq:dl-dt-tilted, mômen lực là $\omega L_\perp = \qty{6.93}{N m}$. Hai lực của các ổ trục tạo thành một [ngẫu lực]{.idx} có cánh tay đòn $b$, nên mỗi lực là $F = \omega L_\perp/b = \qty{23.1}{N}$.

*Kiểm tra.* Lực này lớn hơn hai lần trọng lượng của quả tạ, $2mg = 2\times\qty{0.50}{kg}\times\const[3]{g_n} = \qty{9.81}{N}$. Nó tăng theo $\omega^2$: ở $\qty{100}{rad/s}$ nó lớn hơn $25$ lần, vào khoảng $\qty{580}{N}$.
:::

## Tại sao phải cân bằng bánh xe

Một bánh xe có thể mất cân bằng theo hai cách, như @fig:wheel-balance cho thấy. Khi [mất cân bằng tĩnh]{.idx}, khối tâm không nằm trên trục. Đặt một bánh xe như vậy đứng yên trên một trục quay tự do rồi thả ra, nó tự quay cho đến khi phía nặng hơn nằm ở dưới. Khi bánh xe quay, khối tâm của nó chuyển động trên một đường tròn nhỏ, và các ổ trục phải kéo nó vào trong bằng một lực quay cùng với bánh xe. Một khối lượng thừa $\qty{20}{g}$ ở cách trục $\qty{0.20}{m}$ của một bánh xe ô tô bán kính $\qty{0.31}{m}$ chạy với tốc độ $\qty{100}{km/h}$ cần một lực khoảng $\qty{32}{N}$, lực này quay 14 vòng mỗi giây. Người lái cảm thấy nó qua sự rung của vô lăng.

Khi [mất cân bằng động]{.idx}, khối tâm nằm trên trục, nhưng khối lượng không đối xứng qua mặt phẳng của bánh xe. Hai chỗ nặng ở hai phía đối diện của trục, một chỗ gần mặt ngoài và một chỗ gần mặt trong, tác dụng như quả tạ nghiêng. Khi đứng yên, bánh xe nằm yên ở mọi vị trí, nên một phép thử khi đứng yên không cho thấy gì. Khi bánh xe quay, $\mathbf{L}$ không cùng phương với $\boldsymbol{\omega}$, và các ổ trục phải tạo ra mômen lực của @eq:dl-dt-tilted. Một cửa hàng lốp quay từng bánh xe trên một máy đo các lực tác dụng lên ổ trục của nó. Sau đó họ gắn các khối nhỏ từ $\qty{5}{g}$ đến $\qty{60}{g}$ vào mép trong và mép ngoài của vành. Cần hai mặt phẳng: một khối có thể đưa khối tâm về trục, nhưng không thể đồng thời làm $\mathbf{L}$ song song với $\boldsymbol{\omega}$.

::: figure fig:wheel-balance {fig=m1-09-wheel-balance width=1}
Hai kiểu mất cân bằng của một bánh xe. Khi mất cân bằng tĩnh (a), một khối lượng thêm trên vành làm khối tâm lệch khỏi trục. Khi đó các ổ trục phải kéo bánh xe bằng một lực $\mathbf{F}$ quay cùng với nó, và một khối lượng cân bằng ở phía đối diện làm mất lực này. Khi mất cân bằng động (b), hai khối lượng thêm gần hai mặt đối diện giữ khối tâm trên trục nhưng tác dụng như một quả tạ nghiêng. Hai khối lượng cân bằng, mỗi khối ở một mặt phẳng, làm mất mômen lực.
:::

Với một vật có hình dạng bất kì, mối liên hệ giữa $\mathbf{L}$ và $\boldsymbol{\omega}$ là một bảng chín số, gọi là [tenxơ quán tính]{.idx}. Mỗi vật có ba trục vuông góc với nhau, gọi là các [trục quán tính chính]{.idx}, mà đối với chúng $\mathbf{L}$ cùng phương với $\boldsymbol{\omega}$. Một bánh xe đã cân bằng quay quanh một trong các trục đó. Tập M3 trình bày tenxơ quán tính và chuyển động quay tự do của các vật có hình dạng bất kì.
