---
title: Electronvôn và các thang của hạt
source: content/Q1-modern-physics/02-light-and-fast-particles/05-fst-units.md
source_hash: "94f2cf6f"
translator: agent
reviewed_by: ""
---

Jun quá lớn đối với một hạt. Electron trong lần chạy cuối của Bertozzi có $K = \qty{2.4e-12}{J}$, và electron $\qty{5}{MeV}$ có động lượng $\qty{2.9e-21}{kg.m/s}$. Các nhà vật lí nguyên tử, hạt nhân và hạt dùng những đơn vị giúp các con số như vậy dễ dùng. Electronvôn là đơn vị năng lượng của họ, và từ nó họ dựng các đơn vị cho động lượng và khối lượng. Ở đây ta cho giá trị của các đơn vị này theo đơn vị SI, cùng năng lượng nghỉ của các hạt trong cuốn sách. Sau đó ta đưa ra quy tắc cho biết khi nào cần đến các công thức của thuyết tương đối.

## Năng lượng, động lượng và khối lượng theo electronvôn

Electronvôn của E1 là năng lượng mà điện tích $e$ nhận được khi đi qua hiệu điện thế $\qty{1}{V}$, $\qty{1}{eV} = \const{e} \times \qty{1}{V}$ (@eq:pot-electronvolt). Các bội của nó là keV ($10^3$ eV), MeV ($10^6$ eV), GeV ($10^9$ eV) và TeV ($10^{12}$ eV). Electron đi qua hiệu điện thế $V$ vôn thì nhận được $V$ electronvôn. Vì thế hiệu điện thế của máy gia tốc cho ngay năng lượng của các electron.

@eq:fst-energy-momentum có ba số hạng $E$, $pc$ và $mc^2$, tất cả đều là năng lượng. Vì vậy đo cả ba bằng MeV là điều tự nhiên. Động lượng $p$ với $pc = \qty{1}{MeV}$ được viết là $\qty{1}{MeV}/c$, và khối lượng $m$ với $mc^2 = \qty{1}{MeV}$ được viết là $\qty{1}{MeV}/c^2$. Theo đơn vị SI,

$$
1\ \mathrm{MeV}/c = \frac{\qty{1.602e-13}{J}}{\const{c}} = \qty{5.344e-22}{kg.m/s}, \qquad 1\ \mathrm{MeV}/c^2 = \qty{1.783e-30}{kg}.
$$ {#eq:fst-mev-units}

Với các đơn vị này, các thừa số $c$ tự nó được xử lí. Electron của @ex:fst-five-mev có $pc = \qty{5.487}{MeV}$, nên $p = 5{,}487\ \mathrm{MeV}/c = 5{,}487 \times \qty{5.344e-22}{kg.m/s} = \qty{2.93e-21}{kg.m/s}$.

## Năng lượng nghỉ

Năng lượng nghỉ của electron là $m_\mathrm{e}c^2 = \const{m_e} \times (\const{c})^2 = \qty{8.187e-14}{J}$, hay $\qty{0.511}{MeV}$. Với proton và neutron, các giá trị là $m_\mathrm{p}c^2 = \qty{938.272}{MeV}$ và $m_\mathrm{n}c^2 = \qty{939.565}{MeV}$ [@mohr2025]. Như vậy proton nặng hơn electron 1836 lần. Neutron nặng hơn proton $\qty{1.293}{MeV}/c^2$, một khác biệt quan trọng cho phân rã beta ở Chương 7.

Để đo khối lượng của nguyên tử và hạt nhân, hoá học và vật lí hạt nhân dùng thêm một đơn vị. **Đơn vị khối lượng nguyên tử**, kí hiệu u, bằng một phần mười hai khối lượng nguyên tử cacbon-12 đứng yên ở trạng thái thấp nhất:

$$
\qty{1}{u} = \frac{m(^{12}\mathrm{C})}{12} = \const{m_u} = \qty{931.494}{MeV}/c^2.
$$ {#eq:fst-mass-unit}

Theo đơn vị này proton có khối lượng $\qty{1.007276}{u}$, neutron $\qty{1.008665}{u}$ và electron $\qty{0.000549}{u}$. Đơn vị này tiện lợi nhờ mol. Khối lượng mol của một chất tính theo gam trên mol bằng khối lượng một phân tử của chất đó tính theo u. Điều này đúng vì $N_A$ được cố định để $N_A \times \qty{1}{u}$ bằng $\qty{1}{g}$, với sai khác nhỏ hơn một phần $10^9$. Chương 6 dùng u để tìm năng lượng giữ các hạt nhân lại với nhau.

@fig:fst-masses cho thấy năng lượng nghỉ của các hạt trong cuốn sách này và của một số hạt nặng hơn, trên thang lôga. Các giá trị lấy từ Nhóm Dữ liệu Hạt [@navas2024]. Chúng trải qua sáu bậc mười, từ electron đến quark top. Các neutrino có khối lượng nhỏ hơn $\qty{1}{eV}/c^2$, quá nhỏ so với thang của hình. Khối lượng của photon bằng không.

::: figure fig:fst-masses {fig=q1-02-masses width=1}
Năng lượng nghỉ $mc^2$ của một số hạt, theo MeV, trên một thang lôga, từ các bảng của Nhóm Dữ liệu Hạt [@navas2024]. Electron, proton, neutron và hạt alpha xuất hiện trong hầu hết các chương của cuốn sách này, và muon trong Chương 8.
:::

## Các thang năng lượng

@fig:fst-energy-scales đặt các năng lượng của cuốn sách này trên cùng một trục lôga. Năng lượng nhiệt $k_\mathrm{B}T$ ở nhiệt độ phòng là $\qty{0.026}{eV}$. Ánh sáng nhìn thấy, ở Chương 4, mang $\qty{1.65}{eV}$ đến $\qty{3.26}{eV}$ mỗi photon, và liên kết trong phân tử cỡ vài eV. Electron trong nguyên tử hiđrô bị liên kết với năng lượng $\qty{13.6}{eV}$ (Chương 8). Tia X (Chương 5) có năng lượng hàng chục keV. Hạt nhân phát tia gamma khoảng $\qty{1}{MeV}$ và giữ mỗi proton và neutron bằng khoảng $\qty{8}{MeV}$ (Chương 6). Máy gia tốc lớn nhất, Máy va chạm Hadron Lớn, cho mỗi proton $\qty{6.8}{TeV}$.

::: figure fig:fst-energy-scales {fig=q1-02-energy-scales width=1}
Các thang năng lượng của cuốn sách này trên một trục lôga, từ năng lượng nhiệt ở nhiệt độ phòng đến các proton của Máy va chạm Hadron Lớn. Bên dưới trục: năng lượng nghỉ của electron và của proton. Một hạt cần thuyết tương đối khi động năng của nó không nhỏ so với năng lượng nghỉ của nó.
:::

## Khi nào thuyết tương đối là cần thiết?

Câu trả lời phụ thuộc vào tỉ số $K/(mc^2)$, không phụ thuộc vào riêng giá trị của $K$. Với một vật chậm, @eq:fst-k-series và $v^2/c^2 \approx 2K/(mc^2)$ cho sai số của $\frac{1}{2}mv^2$ khi dùng làm động năng ở một tốc độ cho trước:

$$
\frac{K}{\frac{1}{2}mv^2} - 1 \approx \frac{3}{4}\frac{v^2}{c^2} \approx \frac{3}{2}\frac{K}{mc^2} \qquad (K \ll mc^2).
$$ {#eq:fst-newton-error}

Sai số là 1 phần trăm ở $K/(mc^2) = 0{,}0067$, ứng với tốc độ $v = 0{,}115c$. Với một electron đó là $K = \qty{3.4}{keV}$, và với một proton là $\qty{6.3}{MeV}$. Vậy có ba miền.

- $K/(mc^2) < 0{,}0067$: các công thức của Newton chính xác đến 1 phần trăm. Các electron trong nguyên tử, với năng lượng vài eV, nằm trong miền này. Các hạt alpha của rađi cũng vậy, với khoảng $\qty{5}{MeV}$ và $K/(mc^2) = 0{,}0013$.
- $K$ so sánh được với $mc^2$: dùng các công thức của thuyết tương đối. Các electron trong ống tivi cũ, với $\qty{25}{keV}$, lệch 7,4 phần trăm về $K$ ở một tốc độ cho trước. Các electron của Bertozzi và của phân rã beta, với khoảng $\qty{1}{MeV}$, đã ở rất xa Newton.
- $K \gg mc^2$: $E \approx pc$ và $v \approx c$, @eq:fst-near-c. Electron $\qty{15}{MeV}$ và các proton của Máy va chạm Hadron Lớn nằm trong miền này.

::: example ex:fst-which-formula (Công thức nào?)
Một electron và một proton đều có động năng $\qty{10}{keV}$. Tìm $K/(mc^2)$ cho mỗi hạt, và quyết định hạt nào cần thuyết tương đối ở mức 1 phần trăm.

Với electron, $K/(m_\mathrm{e}c^2) = \qty{0.010}{MeV}/\qty{0.511}{MeV} = 0{,}0196$, và @eq:fst-newton-error cho sai số $1{,}5 \times 0{,}0196 = 2{,}9$ phần trăm: dùng thuyết tương đối. Với proton, $K/(m_\mathrm{p}c^2) = \qty{0.010}{MeV}/\qty{938.3}{MeV} = 1{,}07 \times 10^{-5}$, sai số $1{,}6 \times 10^{-5}$: Newton là đủ. Cùng một năng lượng, hạt nhẹ thì nhanh còn hạt nặng thì chậm.
:::

::: check chk:fst-units
1. Tìm khối lượng của muon, $\qty{105.7}{MeV}/c^2$, theo kilôgam và theo đơn vị $m_\mathrm{e}$.
2. Một proton có động lượng $\qty{100}{MeV}/c$. Tìm $pc$ và $p$ theo đơn vị SI.
3. Trên động năng bao nhiêu thì một hạt alpha, $mc^2 = \qty{3727}{MeV}$, cần thuyết tương đối ở mức 1 phần trăm?
:::
