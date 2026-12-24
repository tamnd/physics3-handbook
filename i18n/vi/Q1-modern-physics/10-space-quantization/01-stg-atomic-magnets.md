---
title: Nguyên tử là những nam châm nhỏ
source: content/Q1-modern-physics/10-space-quantization/01-stg-atomic-magnets.md
source_hash: "ddc499cc"
translator: agent
reviewed_by: ""
---

Nguyên tử bạc không mang điện tích tổng, nên từ trường không tác dụng lực Lorentz lên nó như một khối. Vậy vì sao nam châm lại tác dụng lên nó? Vì electron quay quanh hạt nhân là một vòng dòng điện nhỏ, và E1 đã cho thấy vòng dòng điện là một nam châm. Mục này tìm xem nam châm nguyên tử như vậy mạnh đến đâu, và từ trường làm gì với nó.

## Quỹ đạo là một vòng dòng điện

Xét electron chuyển động trên đường tròn bán kính $r$ với tốc độ $v$. E1 đã tìm được mômen từ của nó, $evr/2$, và viết nó thành $(e/2m_\mathrm{e})L$ với mômen động lượng $L = m_\mathrm{e}vr$ (@eq:mag-orbit-moment). E1 kí hiệu mômen từ là $\mathbf{m}$. Trong chương này $m$ là khối lượng, nên ta theo cách viết của vật lí nguyên tử và kí hiệu mômen từ là $\boldsymbol{\mu}$. Điện tích của electron âm, nên dòng điện chạy ngược chiều chuyển động và mômen từ hướng ngược với mômen động lượng, @fig:stg-current-loop:
$$
\boldsymbol{\mu} = -\frac{e}{2m_\mathrm{e}}\,\mathbf{L}.
$$ {#eq:stg-orbital-moment}
Đây là **mômen từ quỹ đạo** của electron. Độ lớn của nó chia cho độ lớn của mômen động lượng là **tỉ số từ hồi chuyển**,
$$
\gamma = \frac{\mu}{L} = \frac{e}{2m_\mathrm{e}} = \qty{8.794e10}{C/kg}.
$$ {#eq:stg-gyromagnetic}
Tỉ số này đúng với đường tròn cỡ nào và tốc độ nào cũng vậy. Quy tắc này còn rộng hơn đường tròn, như kết quả sau cho thấy.

::: figure fig:stg-current-loop {fig=q1-10-current-loop width=0.75}
Electron trên quỹ đạo tròn, nhìn hơi từ trên xuống. Nó chuyển động với vận tốc $\mathbf{v}$, nên dòng điện $I$ chạy theo chiều ngược lại. Mômen động lượng $\mathbf{L}$ hướng lên, còn mômen từ $\boldsymbol{\mu}$ hướng xuống, @eq:stg-orbital-moment.
:::

::: theorem thm:stg-moment-orbit (Mômen từ và mômen động lượng của một quỹ đạo) {lean="none: the identity for a charge on a circle is a target of the Lean list of Q1 that is not written yet"}
Một điện tích điểm $q$ khối lượng $m$ chuyển động trên một quỹ đạo kín trong một mặt phẳng dưới tác dụng của lực xuyên tâm, chậm so với ánh sáng. Lấy trung bình trên một chu kì, mômen từ của nó là
$$
\boldsymbol{\mu} = \frac{q}{2m}\,\mathbf{L}.
$$ {#eq:stg-moment-orbit}
:::

Chứng minh dùng diện tích quét ở M1. Trong thời gian $\mathrm{d}t$, đoạn thẳng từ tâm tới điện tích quét diện tích $|\mathbf{r} \times \mathbf{v}|\,\mathrm{d}t/2 = L\,\mathrm{d}t/(2m)$. Lực xuyên tâm giữ $\mathbf{L}$ không đổi, nên trong một chu kì $T_\mathrm{p}$ đoạn thẳng quét hết quỹ đạo, có diện tích $A = LT_\mathrm{p}/(2m)$. Điện tích đi qua mỗi điểm một lần trong một chu kì, nên dòng điện trung bình là $I = q/T_\mathrm{p}$. Mômen từ của một vòng phẳng là $IA$, hướng theo pháp tuyến cho bởi quy tắc bàn tay phải (@eq:mag-dipole-moment). Với điện tích dương, pháp tuyến này hướng theo $\mathbf{L}$. Vậy $\mu = (q/T_\mathrm{p})(LT_\mathrm{p}/2m) = qL/(2m)$. Với electron, $q = -e$ cho @eq:stg-orbital-moment, với quỹ đạo elip cũng như quỹ đạo tròn.

## Magneton Bohr

Các quỹ đạo của Bohr ở Chương 8 có mômen động lượng $L = n\hbar$ (@eq:bhr-quant). Theo @eq:stg-orbital-moment, mômen từ của chúng có độ lớn $n\,e\hbar/(2m_\mathrm{e})$, tức là bội số nguyên của một đơn vị tự nhiên. Đơn vị này là **magneton Bohr**,
$$
\mu_\mathrm{B} = \frac{e\hbar}{2m_\mathrm{e}} = \qty{9.2740100657e-24}{J/T} = \qty{5.7883818060e-5}{eV/T},
$$ {#eq:stg-bohr-magneton}
với giá trị CODATA 2022 [@mohr2025]. Jun trên tesla cũng là đơn vị ampe mét vuông của E1. Các nam châm nguyên tử có độ lớn cỡ một magneton Bohr.

::: example ex:stg-bohr-orbit (Quỹ đạo thứ nhất của hiđrô coi như một vòng dòng điện)
Trên quỹ đạo thứ nhất của Bohr, electron chuyển động với tốc độ $v_1 = \qty{2.188e6}{m/s}$ trên đường tròn bán kính $a_0 = \qty{5.29177e-11}{m}$ (@eq:bhr-speed, @eq:bhr-radius). Tìm dòng điện, diện tích và mômen từ.

Mỗi vòng mất $2\pi a_0/v_1 = \qty{1.520e-16}{s}$, nên dòng điện là $I = e/(\qty{1.520e-16}{s}) = \qty{1.054}{mA}$. Diện tích là $\pi a_0^2 = \qty{8.797e-21}{m^2}$. Mômen từ là $IA = \qty{9.274e-24}{A.m^2}$, đúng một magneton Bohr, như phải thế khi $L = \hbar$. Một dòng điện cỡ miliampe chạy quanh một vòng rộng một phần mười nanomét.
:::

Từ trường một tesla giữ một nam châm như vậy chặt đến đâu? Năng lượng của mômen từ trong từ trường là $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ (@eq:mag-dipole-energy). Hiệu năng lượng giữa mômen hướng theo từ trường và mômen hướng ngược lại là $2\mu B$.

::: example ex:stg-thermal (Nam châm nguyên tử chống lại chuyển động nhiệt)
So sánh $\mu_\mathrm{B}B$ với $B = \qty{1}{T}$ và năng lượng nhiệt $k_\mathrm{B}T$ ở $\qty{300}{K}$. Làm lại như vậy ở $\qty{1323}{K}$, nhiệt độ của lò bạc ở Mục 3.

Theo @eq:stg-bohr-magneton, $\mu_\mathrm{B}B = \qty{5.788e-5}{eV}$. Ở $\qty{300}{K}$, $k_\mathrm{B}T = \qty{0.02585}{eV}$, nên tỉ số là $2{,}24 \times 10^{-3}$. Giả sử mômen chỉ có hai cách đặt, theo từ trường và ngược từ trường. Ở trạng thái cân bằng, thừa số Boltzmann $e^{2\mu_\mathrm{B}B/(k_\mathrm{B}T)} = 1{,}0045$ chỉ làm cách đặt theo từ trường trội hơn 0,45 phần trăm. Ở $\qty{1323}{K}$, $k_\mathrm{B}T = \qty{0.1140}{eV}$ và tỉ số giảm còn $5{,}08 \times 10^{-4}$. Từ trường trong phòng thí nghiệm hầu như không xếp hàng được các nam châm nguyên tử trong một chất khí nóng. Muốn phân loại nguyên tử theo hướng mômen từ, ta cần một lực chứ không phải một năng lượng.
:::

## Mômen lực và chuyển động tuế sai

Từ trường làm kim la bàn quay về phía nó với mômen lực $\boldsymbol{\tau} = \boldsymbol{\mu} \times \mathbf{B}$ (@eq:mag-torque). Kim vượt qua hướng từ trường rồi quay lại, và ma sát dập tắt dao động, để kim nằm dọc theo từ trường. Mômen từ nguyên tử thì khác, vì nó gắn với một mômen động lượng. Mômen lực làm thay đổi mômen động lượng, như với con quay ở M1 (@sec:precession):
$$
\frac{\mathrm{d}\mathbf{L}}{\mathrm{d}t} = \boldsymbol{\mu} \times \mathbf{B} = \gamma\,\mathbf{B} \times \mathbf{L}.
$$ {#eq:stg-torque-l}
Độ biến thiên của $\mathbf{L}$ luôn vuông góc với cả $\mathbf{L}$ và $\mathbf{B}$. Vì vậy $\mathbf{L}$ giữ nguyên độ lớn và góc hợp với từ trường, còn đầu mút của nó chạy trên một đường tròn quanh từ trường, @fig:stg-precession. Tốc độ của chuyển động tuế sai này là tần số góc Larmor
$$
\omega_\mathrm{L} = \gamma B = \frac{eB}{2m_\mathrm{e}}.
$$ {#eq:stg-larmor}
Trong từ trường $\qty{1}{T}$, $\omega_\mathrm{L} = \qty{8.794e10}{rad/s}$, tức là $\qty{14.0}{GHz}$. Góc giữa mômen từ và từ trường không đổi, nên năng lượng $-\mu_zB$ cũng không đổi. Ở đây $\mu_z$ là thành phần của mômen từ dọc theo từ trường, hướng mà ta gọi là trục $z$. Một từ trường không đổi không tự xếp hàng được mômen từ nguyên tử. Nó chỉ làm mômen tuế sai.

::: figure fig:stg-precession {fig=q1-10-precession width=0.7}
Chuyển động tuế sai của mômen từ quỹ đạo trong từ trường $\mathbf{B}$. Mômen lực $\boldsymbol{\mu} \times \mathbf{B}$ tiếp tuyến với đường tròn nét đứt, nên đầu mút của $\mathbf{L}$ chạy quanh nó với tốc độ $\omega_\mathrm{L}$, @eq:stg-larmor. Góc $\theta$ và thành phần $\mu_z$ giữ nguyên.
:::

::: check chk:stg-atomic-magnets
1. Một electron chuyển động trên đường tròn lớn gấp đôi, với cùng mômen động lượng. Dòng điện và mômen từ của nó thay đổi thế nào?
2. Từ trường phải mạnh đến đâu để $\mu_\mathrm{B}B$ bằng $k_\mathrm{B}T$ ở $\qty{300}{K}$?
3. Một mômen từ quỹ đạo tuế sai quanh từ trường $\qty{0.5}{T}$. Một vòng mất bao lâu?
:::
