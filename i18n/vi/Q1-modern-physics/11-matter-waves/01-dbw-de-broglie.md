---
title: Ý tưởng của de Broglie
source: content/Q1-modern-physics/11-matter-waves/01-dbw-de-broglie.md
source_hash: "bd1f901f"
translator: agent
reviewed_by: ""
---

Đến năm 1923, ánh sáng có hai bộ mặt. Nó tạo ra vân như một sóng, và nó trao năng lượng cùng động lượng cho electron thành từng phần, như một hạt (Chương 4 và 5). Louis de Broglie, một nghiên cứu sinh ở Paris, lật ngược lập luận. Nếu sóng ánh sáng xử sự như hạt, thì các hạt vật chất cũng phải xử sự như sóng. Mục này phát biểu hệ thức của ông và tính các bước sóng mà hệ thức ấy cho.

## Mỗi hạt một bước sóng

Một photon có bước sóng $\lambda$ mang động lượng $p = h/\lambda$ (@eq:pho-momentum). Trong luận án năm 1924, de Broglie đề xuất rằng hệ thức ấy cũng đúng cho electron và cho mọi hạt khác [@debroglie1925]. Một hạt có động lượng $p$ và năng lượng $E$ đi kèm một sóng có bước sóng và tần số
$$
\lambda = \frac{h}{p}, \qquad \nu = \frac{E}{h}.
$$ {#eq:dbw-de-broglie}
Sóng như vậy gọi là **sóng vật chất**, và $\lambda$ là **bước sóng de Broglie** của hạt. Các hệ thức đúng cho hạt tự do ở mọi tốc độ, với động lượng và năng lượng của thuyết tương đối (@eq:fst-momentum, @eq:fst-energy). Năm 1924, chưa có gì cho biết sóng ấy làm bằng gì. De Broglie không có thí nghiệm nào, chỉ có phép tương tự với ánh sáng và một gợi ý từ các quỹ đạo của Bohr, mà Mục 6 sẽ theo tiếp.

Hằng số Planck rất nhỏ, nên bước sóng chỉ lớn khi động lượng cực nhỏ. Một quả bóng chày $\qty{0.145}{kg}$ bay với tốc độ $\qty{40}{m/s}$ có $p = \qty{5.8}{kg.m/s}$ và $\lambda = \qty{1.1e-34}{m}$. Con số ấy bằng $10^{-19}$ lần kích thước của proton. Không ai làm được khe hay tinh thể có khoảng cách nhỏ như thế, nên sóng của quả bóng không bao giờ lộ ra. Electron có khối lượng nhỏ hơn $10^{29}$ lần, và bước sóng của nó có thể lớn bằng khoảng cách giữa các nguyên tử. @fig:dbw-wavelength-momentum đặt electron, neutron, một phân tử và quả bóng trên cùng một đường thẳng.

::: figure fig:dbw-wavelength-momentum {fig=q1-11-wavelength-momentum width=1 interactive=wavelength-ruler}
Hệ thức de Broglie, @eq:dbw-de-broglie, trên các trục logarit: mọi hạt nằm trên một đường thẳng. Electron của Davisson và Germer và một neutron ở nhiệt độ phòng có bước sóng cỡ khoảng cách giữa các nguyên tử trong tinh thể (dải xám), nên tinh thể có thể làm chúng nhiễu xạ. Bước sóng của quả bóng nhỏ hơn rất xa mọi thứ đo được.
:::

## Electron được tăng tốc qua một hiệu điện thế

Một electron xuất phát từ trạng thái nghỉ và đi qua hiệu điện thế $V$ thì nhận động năng $K = eV$. Khi $K$ còn nhỏ so với $m_\mathrm{e}c^2 = \qty{511}{keV}$, động lượng của nó là $p = \sqrt{2m_\mathrm{e}K}$ (@eq:fst-pc-from-k). Từ đó ta có định lí sau.

::: theorem thm:dbw-electron-wavelength (Bước sóng của electron được tăng tốc) {lean="none: the algebra from K = eV and p = sqrt(2mK) is a target of the Lean list of Q1 that is not written yet"}
Một electron xuất phát từ trạng thái nghỉ và được tăng tốc qua hiệu điện thế $V$, với $eV \ll m_\mathrm{e}c^2$. Bước sóng de Broglie của nó là
$$
\lambda = \frac{h}{\sqrt{2m_\mathrm{e}eV}} = \frac{\qty{1.226}{nm}}{\sqrt{V/(\qty{1}{V})}}.
$$ {#eq:dbw-electron-wavelength}
:::

Con số ở tử số là $h/\sqrt{2m_\mathrm{e}e \times \qty{1}{V}}$. Vậy electron $\qty{150}{V}$ có bước sóng $\qty{0.100}{nm}$, và bước sóng giảm một nửa khi hiệu điện thế tăng bốn lần. Davisson và Germer viết cùng quy tắc ấy dưới dạng $\lambda = (150/V)^{1/2}$ theo đơn vị ångström, mỗi ångström bằng $\qty{0.1}{nm}$ [@davisson1927b].

::: example ex:dbw-electron-54 (Electron 54 eV)
Tìm tốc độ, động lượng và bước sóng của một electron được tăng tốc qua $\qty{54}{V}$.

Động năng là $K = \qty{54}{eV} = \qty{8.652e-18}{J}$, nhỏ hơn rất nhiều so với $m_\mathrm{e}c^2$. Tốc độ là $v = \sqrt{2K/m_\mathrm{e}} = \qty{4.36e6}{m/s}$, bằng 1,5 phần trăm tốc độ ánh sáng. Động lượng là $p = m_\mathrm{e}v = \qty{3.97e-24}{kg.m/s}$. Khi đó
$$
\lambda = \frac{h}{p} = \frac{\qty{6.626e-34}{J.s}}{\qty{3.970e-24}{kg.m/s}} = \qty{0.167}{nm}.
$$
@eq:dbw-electron-wavelength cho cùng kết quả, $\qty{1.226}{nm}/\sqrt{54} = \qty{0.167}{nm}$. Giá trị này gần khoảng cách giữa các nguyên tử trong niken, cỡ $\qty{0.25}{nm}$, nên một tinh thể niken phải đóng vai một cách tử đối với các electron như vậy.
:::

Neutron ở nhiệt độ phòng là trường hợp còn lại của @fig:dbw-wavelength-momentum. Lấy động năng bằng $k_\mathrm{B}T$ ở $\qty{293}{K}$. Neutron có năng lượng ấy chuyển động với tốc độ $\qty{2.20}{km/s}$ và có $\lambda = h/\sqrt{2m_\mathrm{n}k_\mathrm{B}T} = \qty{0.180}{nm}$. Mục 5 cho thấy tinh thể làm nhiễu xạ những neutron như vậy ra sao.

## Electron nhanh

Kính hiển vi điện tử tăng tốc electron qua hiệu điện thế từ 100 đến $\qty{300}{kV}$. Khi đó $eV$ không còn nhỏ so với $m_\mathrm{e}c^2$, và động lượng suy ra từ @eq:fst-pc-from-k với $K = eV$:
$$
\lambda = \frac{hc}{\sqrt{K^2 + 2Km_\mathrm{e}c^2}} = \frac{h}{\sqrt{2m_\mathrm{e}eV\left(1 + \dfrac{eV}{2m_\mathrm{e}c^2}\right)}}.
$$ {#eq:dbw-relativistic}
Biểu thức trong ngoặc là hiệu chỉnh tương đối tính. Nó làm bước sóng ngắn lại, vì electron nhanh có động lượng lớn hơn $\sqrt{2m_\mathrm{e}K}$.

::: example ex:dbw-300kv (Electron 300 kV)
Tìm bước sóng của một electron được tăng tốc qua $\qty{300}{kV}$, khi có và khi không có hiệu chỉnh.

Khi không hiệu chỉnh, @eq:dbw-electron-wavelength cho $\qty{1.226}{nm}/\sqrt{300000} = \qty{2.239}{pm}$. Biểu thức trong ngoặc của @eq:dbw-relativistic là $1 + \qty{300}{keV}/(2 \times \qty{511.0}{keV}) = 1{,}2935$. Căn bậc hai của nó là 1,1373, nên
$$
\lambda = \frac{\qty{2.239}{pm}}{1.1373} = \qty{1.969}{pm}.
$$
Quy tắc đơn giản cho bước sóng dài hơn 14 phần trăm. Ở $\qty{54}{V}$, cùng hiệu chỉnh ấy chỉ làm bước sóng thay đổi 3 phần $10^5$.
:::

## Vận tốc pha và vận tốc nhóm

Sóng điều hoà có vận tốc pha $v_\mathrm{p} = \omega/k = \nu\lambda$ (@eq:dsp-phase-velocity). Với sóng vật chất, @eq:dbw-de-broglie cho $v_\mathrm{p} = (E/h)(h/p) = E/p$. Với $E = \gamma m c^2$ và $p = \gamma m v$,
$$
v_\mathrm{p} = \frac{E}{p} = \frac{c^2}{v}.
$$ {#eq:dbw-phase-velocity}
Vận tốc này lớn hơn $c$ đối với mọi hạt có khối lượng. Các đỉnh sóng chạy vượt lên trước hạt. Chúng không mang năng lượng hay tín hiệu nào, nên thuyết tương đối không bị vi phạm.

Một hạt mà ta định vị được là một bó sóng có các bước sóng trải trong một khoảng hẹp, và bó sóng chuyển động với vận tốc nhóm $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity). Với $\omega = 2\pi E/h$ và $k = 2\pi p/h$, vận tốc ấy bằng $\mathrm{d}E/\mathrm{d}p$. Lấy vi phân $E^2 = (pc)^2 + (mc^2)^2$ (@eq:fst-energy-momentum): $2E\,\mathrm{d}E = 2pc^2\,\mathrm{d}p$. Vậy
$$
v_\mathrm{g} = \frac{\mathrm{d}E}{\mathrm{d}p} = \frac{pc^2}{E} = v,
$$ {#eq:dbw-group-velocity}
tức là tốc độ của hạt, theo @eq:fst-velocity. Bó sóng đi đến đâu thì hạt đi đến đó, @fig:dbw-phase-group. Tích $v_\mathrm{p}v_\mathrm{g}$ bằng $c^2$ ở mọi tốc độ. Chương 12 sẽ dựng những bó sóng như vậy.

::: figure fig:dbw-phase-group {fig=q1-11-phase-group width=0.9}
Vận tốc pha $c^2/v$ và vận tốc nhóm $v$ của sóng vật chất, @eq:dbw-phase-velocity và @eq:dbw-group-velocity. Các đỉnh sóng chạy nhanh hơn ánh sáng, còn bó sóng đi cùng hạt. Hai đường gặp nhau tại $c$, giới hạn mà hạt có khối lượng không bao giờ đạt tới.
:::

::: check chk:dbw-de-broglie
1. Một proton và một electron có cùng tốc độ $\qty{1e6}{m/s}$. Hạt nào có bước sóng dài hơn, và dài hơn bao nhiêu lần?
2. Electron phải đi qua hiệu điện thế bao nhiêu để có bước sóng $\qty{0.100}{nm}$?
3. Electron $\qty{54}{eV}$ có vận tốc pha $c^2/v$. Vận tốc ấy gấp bao nhiêu lần tốc độ ánh sáng?
:::
