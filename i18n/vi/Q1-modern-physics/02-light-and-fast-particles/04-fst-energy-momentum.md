---
title: Hệ thức giữa năng lượng và động lượng
source: content/Q1-modern-physics/02-light-and-fast-particles/04-fst-energy-momentum.md
source_hash: "2121801c"
translator: agent
reviewed_by: ""
---

Máy dò hạt thường đo động lượng của hạt, từ độ cong của vết hạt trong nam châm, chứ không đo tốc độ. Vì thế ta muốn có một hệ thức giữa năng lượng và động lượng mà không có tốc độ. Năng lượng và động lượng của mục trước đều chứa $\gamma$. Loại $\gamma$ đi, ta còn lại một hệ thức giữa $E$, $p$ và $m$. Hệ thức này đúng ở mọi tốc độ. Ta suy ra nó, vẽ nó thành một tam giác, và tìm tốc độ từ $E$ và $p$. Sau đó ta cho khối lượng tiến về không. Khi khối lượng bằng không, hệ thức cho lại động lượng của ánh sáng ở @sec:fst-momentum-of-light.

## Hệ thức

::: derivation der:fst-energy-momentum (Năng lượng, động lượng và khối lượng)
Xét một vật tự do có khối lượng $m$ với tốc độ $v$, và dùng @eq:fst-momentum và @eq:fst-energy, $p = \gamma mv$ và $E = \gamma mc^2$. Khi đó

$$
E^2 - (pc)^2 = \gamma^2m^2c^4 - \gamma^2m^2v^2c^2 = \gamma^2m^2c^4\left(1 - \frac{v^2}{c^2}\right) = m^2c^4,
$$

vì $\gamma^2(1 - v^2/c^2) = 1$ theo @eq:fst-gamma. Vậy

$$
E^2 = (pc)^2 + (mc^2)^2.
$$ {#eq:fst-energy-momentum}
:::

Đây là **hệ thức giữa năng lượng và động lượng**. Nó đúng cho vật tự do, ở mọi tốc độ, trong mọi hệ quy chiếu quán tính. Trong một hệ quy chiếu chuyển động, $E$ và $p$ của vật khác đi, nhưng $E^2 - (pc)^2$ vẫn giữ nguyên, bằng $(mc^2)^2$. Cuốn R1 cho thấy đây là độ dài của một vectơ trong không-thời gian. Ở đây nó là một công cụ: biết hai trong ba đại lượng thì tìm được đại lượng thứ ba.

Hệ thức có dạng định lí Pythagoras. Vẽ một tam giác vuông với hai cạnh góc vuông $pc$ và $mc^2$; cạnh thứ ba là $E$, @fig:fst-triangle. Với vật đứng yên, $p = 0$ và tam giác dẹt lại, với $E = mc^2$. Khi vật tăng tốc, $pc$ tăng, và $E$ tăng theo. Với vật nhanh, $pc$ dài hơn $mc^2$ rất nhiều, và $E$ gần bằng $pc$.

::: figure fig:fst-triangle {fig=q1-02-triangle width=0.8 interactive=energy-triangle}
Hệ thức giữa năng lượng và động lượng dưới dạng một tam giác vuông, cho một electron ở ba giá trị động lượng. Cạnh $mc^2 = \qty{0.511}{MeV}$ giữ nguyên; $pc$ tăng theo tốc độ; $E$ là cạnh dài nhất. Trong bản động, bạn đặt $pc$ và tam giác thay đổi; thanh trượt thứ hai đặt $m = 0$, và tam giác trở thành một đoạn thẳng với $E = pc$.
:::

## Tốc độ từ năng lượng và động lượng

Ta thường biết năng lượng và động lượng và muốn tìm tốc độ. Chia $p = \gamma mv$ cho $E = \gamma mc^2$:

::: derivation der:fst-velocity (Tốc độ từ năng lượng và động lượng)
$$
\frac{pc}{E} = \frac{\gamma mvc}{\gamma mc^2} = \frac{v}{c}.
$$ {#eq:fst-velocity}

Hệ số $\gamma$ và khối lượng đều triệt tiêu.
:::

Trong tam giác, $v/c$ là tỉ số của cạnh $pc$ với cạnh $E$. Nó nhỏ hơn 1, vì $pc < E$ khi $m > 0$, và nó tiến gần đến 1 khi $pc$ tăng. Đây là giới hạn của tốc độ của @law:fst-speed-limit dưới một dạng mới.

Từ động năng, $E = K + mc^2$, và @eq:fst-energy-momentum cho động lượng,

$$
pc = \sqrt{E^2 - (mc^2)^2} = \sqrt{K^2 + 2Kmc^2}.
$$ {#eq:fst-pc-from-k}

Với $K \ll mc^2$ số hạng đầu dưới dấu căn nhỏ, và $pc = \sqrt{2Kmc^2}$, tức là $p = \sqrt{2mK}$ của M1.

Các nhà vật lí hạt cho động lượng bằng giá trị của $pc$ tính theo MeV, và viết nó là bấy nhiêu $\mathrm{MeV}/c$. Electron có động lượng $\qty{1}{MeV}/c$ thì có $pc = \qty{1}{MeV}$. @sec:fst-units cho giá trị này theo đơn vị SI.

::: example ex:fst-five-mev (Một electron 5 MeV)
Một electron có động năng $K = \qty{5.00}{MeV}$. Tìm năng lượng của nó, động lượng của nó theo $\mathrm{MeV}/c$, và tốc độ của nó.

$E = K + m_\mathrm{e}c^2 = \qty{5.00}{MeV} + \qty{0.511}{MeV} = \qty{5.511}{MeV}$. Theo @eq:fst-pc-from-k, $pc = \sqrt{5{,}511^2 - 0{,}511^2}\ \mathrm{MeV} = \qty{5.487}{MeV}$, nên $p = 5{,}487\ \mathrm{MeV}/c$. Theo @eq:fst-velocity, $v/c = 5{,}487/5{,}511 = 0{,}9957$. Động lượng chỉ nhỏ hơn $E/c$ 0,4 phần trăm.
:::

## Khối lượng bằng không

Đặt $m = 0$ trong @eq:fst-energy-momentum và trong @eq:fst-velocity:

$$
E = pc, \qquad v = c.
$$ {#eq:fst-massless}

Hạt có $m = 0$ là **hạt không có khối lượng**. Nó mang năng lượng và động lượng, với $E = pc$, và chuyển động với tốc độ $c$, dù năng lượng của nó là bao nhiêu. Không có hệ quy chiếu nào trong đó nó đứng yên, và trong chân không nó không thể bị làm chậm lại; nó chỉ có thể bị hấp thụ. Các công thức $p = \gamma mv$ và $E = \gamma mc^2$ không áp dụng được cho nó, vì $\gamma$ vô hạn và $m$ bằng không. Còn @eq:fst-energy-momentum và @eq:fst-velocity vẫn áp dụng được.

Đây chính là động lượng của ánh sáng ở @eq:fst-light-momentum, mà E1 tìm ra từ các phương trình Maxwell, không cần đến thuyết tương đối. Hai lí thuyết khác nhau cho cùng một kết quả. Chương 4 cho thấy ánh sáng đến thành từng hạt, gọi là photon, mỗi photon có năng lượng $h\nu$ với tần số $\nu$. Khi đó theo @eq:fst-massless mỗi photon có động lượng $h\nu/c$, và thí nghiệm Compton ở Chương 5 đo được động lượng này.

::: example ex:fst-photon-momentum (Một photon có động lượng của electron)
Tìm năng lượng của một photon có động lượng của electron của @ex:fst-five-mev.

Với photon $E = pc = \qty{5.487}{MeV}$. Electron có cùng động lượng thì có năng lượng $\qty{5.511}{MeV}$, lớn hơn của photon $\qty{0.024}{MeV}$. Động năng của nó, $\qty{5.00}{MeV}$, lại nhỏ hơn năng lượng của photon. Ở động lượng này, năng lượng nghỉ của electron chỉ làm năng lượng của nó khác đi một chút.
:::

## Các vật gần tốc độ ánh sáng

Khi $E \gg mc^2$, vật hành xử gần như một hạt không có khối lượng: $E \approx pc$, và $v$ gần bằng $c$. Gần đến mức nào? Từ @eq:fst-velocity và @eq:fst-energy-momentum, $v/c = \sqrt{1 - (mc^2/E)^2}$. Với $x$ nhỏ, $\sqrt{1 - x} \approx 1 - \frac{1}{2}x$, nên

$$
1 - \frac{v}{c} \approx \frac{1}{2}\left(\frac{mc^2}{E}\right)^2 \qquad (E \gg mc^2).
$$ {#eq:fst-near-c}

::: example ex:fst-fifteen-mev (Electron 15 MeV)
Một electron có $K = \qty{15}{MeV}$, lần chạy cuối của Bertozzi, chậm hơn ánh sáng bao nhiêu? Năng lượng của nó đi đâu?

$E = \qty{15}{MeV} + \qty{0.511}{MeV} = \qty{15.511}{MeV}$, và theo @eq:fst-near-c, $1 - v/c = \frac{1}{2}(0{,}511/15{,}511)^2 = 5{,}43 \times 10^{-4}$, 0,054 phần trăm. Trên quãng đường $\qty{8.4}{m}$ electron đến sau ánh sáng $\qty{1.5e-11}{s}$, quá ít để dao động kí của năm 1964 thấy được. Năng lượng của nó gấp 30 lần năng lượng nghỉ, $\gamma = 30{,}4$, và động lượng của nó là $p = \gamma m_\mathrm{e}v = 30{,}4\,m_\mathrm{e}v$. Năng lượng đi vào $\gamma$: vào động lượng và năng lượng, vốn không có giới hạn, chứ không vào tốc độ, vốn có giới hạn.
:::

Đây là câu trả lời cho câu hỏi của chương. @fig:fst-hyperbola cho thấy điều đó với mọi động lượng. Với vật có khối lượng, đồ thị $E$ theo $pc$ là một hyperbol bắt đầu ở $mc^2$ và tiến dần đến đường thẳng $E = pc$ của ánh sáng. Ở xa, $E$ và $p$ thay đổi nhiều mà độ dốc $\mathrm{d}E/\mathrm{d}p$ chỉ thay đổi ít, và độ dốc đó chính là tốc độ.

::: figure fig:fst-hyperbola {fig=q1-02-hyperbola width=0.8}
Năng lượng $E$ theo $pc$ cho một electron (nét liền) và cho ánh sáng (nét đứt). Đường cong bắt đầu ở $E = m_\mathrm{e}c^2$ khi $p = 0$ và tiến dần đến đường thẳng $E = pc$. Điểm đánh dấu là electron của @ex:fst-five-mev. Độ dốc của đường cong, $\mathrm{d}E/\mathrm{d}p$, là tốc độ $v$; nó gần bằng $c$ trên phần lớn đường cong.
:::

Việc độ dốc là tốc độ được suy ra từ @eq:fst-energy-momentum: $2E\,\mathrm{d}E = 2pc^2\,\mathrm{d}p$, nên $\mathrm{d}E/\mathrm{d}p = pc^2/E = v$ theo @eq:fst-velocity.

::: check chk:fst-energy-momentum
1. Một proton có $E = 2m_\mathrm{p}c^2$. Tìm $pc$ theo đơn vị $m_\mathrm{p}c^2$, và $v/c$.
2. Một hạt có $E = \qty{10}{MeV}$ và $pc = \qty{6}{MeV}$. Năng lượng nghỉ của nó bằng bao nhiêu?
3. Vì sao một hạt không có khối lượng không thể chuyển động chậm hơn $c$ trong chân không?
:::
