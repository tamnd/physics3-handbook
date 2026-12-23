---
title: Bài tập
source: content/A1-astronomy/08-hr-diagram/exercises.md
source_hash: "54c649ea"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $T_\mathrm{eff} = \qty{5772}{K}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \const{R_sun}$ và $M_{\mathrm{bol},\odot} = 4{,}74$ cho Mặt Trời, $k_\mathrm{B} = \const{k_B}$ và $\qty{1}{pc} = \qty{3.0857e16}{m}$, trừ khi bài tập cho giá trị khác.

## Màu và nhiệt độ

::: exercise exr:hrd-two-colours (Hai lần đọc nhiệt kế) {level=1 kind=computation}
Hai sao dãy chính có $B - V = 0{,}30$ và $B - V = 0{,}80$, không có bụi phía trước. (a) Sao nào nóng hơn? (b) Tìm nhiệt độ của mỗi sao từ @eq:hrd-ballesteros. (c) Chúng rơi vào những loại quang phổ nào trong bảng của @sec:hrd-spectral-classes?
:::

::: exercise exr:hrd-bv-limit (Vì sao B - V thất bại với các sao nóng nhất) {level=2 kind=data}
@fig:hrd-exr-bv cho $B - V$ của một vật đen theo nhiệt độ của nó. (a) Đọc $B - V$ ở $\qty{5772}{K}$, $\qty{30000}{K}$ và $\qty{100000}{K}$. (b) $B - V$ thay đổi bao nhiêu từ $\qty{30000}{K}$ đến $\qty{100000}{K}$? Bao nhiêu từ $\qty{5000}{K}$ đến $\qty{6000}{K}$? So sánh hai độ thay đổi với tỉ số nhiệt độ. (c) Dùng định luật Wien, @eq:spc-wien, giải thích vì sao đường cong thoải ra ở nhiệt độ cao.
:::

::: figure fig:hrd-exr-bv {fig=a1-08-exr-bv width=0.8}
Chỉ số màu $B - V$ của một vật đen qua các dải của @fig:tel-passbands theo nhiệt độ của nó, trên thang lôgarit tăng về bên phải (@exr:hrd-bv-limit). Đường nét đứt là giới hạn khi nhiệt độ tăng không giới hạn.
:::

::: exercise exr:hrd-bolometric (Toàn bộ ánh sáng của hai ngôi sao) {level=2 kind=computation}
Sao P là một sao nóng với $M_V = -2{,}0$ và $BC_V = -2{,}5$. Sao Q là một sao lùn lạnh với $M_V = 9{,}0$ và $BC_V = -1{,}2$. (a) Tìm $M_\mathrm{bol}$ và $L/L_\odot$ của mỗi sao từ @eq:hrd-bc và @eq:hrd-bol-luminosity. (b) Nếu dùng $M_V$ thay cho $M_\mathrm{bol}$, bạn sẽ tính sai $L$ của mỗi sao bao nhiêu lần?
:::

## Các loại quang phổ

::: exercise exr:hrd-four-spectra (Xếp bốn phổ) {level=1 kind=data}
@fig:hrd-exr-spectra cho phổ của bốn sao dãy chính, vẽ theo cùng cách với @fig:hrd-class-spectra. (a) Xếp bốn ngôi sao theo thứ tự từ nóng nhất đến lạnh nhất. (b) Cho mỗi sao một loại quang phổ, và nói bạn đã dùng những vạch nào.
:::

::: figure fig:hrd-exr-spectra {fig=a1-08-exr-spectra width=1}
Phổ nhìn thấy của bốn sao dãy chính, đánh số từ 1 đến 4, với cùng mô hình vạch như @fig:hrd-class-spectra (@exr:hrd-four-spectra). Nét vẽ càng rộng thì vạch càng mạnh. Các vạch không ghi tên.
:::

::: exercise exr:hrd-hot-hydrogen (Hiđrô trong một sao B) {level=2 kind=computation}
(a) Tìm thừa số $e^{-\Delta E / k_\mathrm{B} T}$ cho mức $n = 2$ của hiđrô, với $\Delta E = \qty{10.2}{eV}$, ở $\qty{20000}{K}$ và ở $\qty{9700}{K}$. (b) Theo đáp số của bạn, một sao B ở $\qty{20000}{K}$ phải có vạch Balmer mạnh hơn nhiều so với một sao A0. Vậy mà vạch của nó lại yếu hơn. Hãy giải thích vì sao.
:::

::: exercise exr:hrd-two-k0 (Một sao khổng lồ và một sao lùn loại K0) {level=2 kind=computation}
Hai ngôi sao đều thuộc loại K0, nên chúng có nhiệt độ gần như nhau và cùng hiệu chỉnh toàn phần. Sao khổng lồ có $M_V = 0{,}7$ và sao lùn có $M_V = 5{,}9$. (a) Độ trưng của sao khổng lồ lớn hơn bao nhiêu lần? (b) Bán kính của nó lớn hơn bao nhiêu lần? (c) Sao nào trong hai sao có vạch hẹp hơn, và vì sao?
:::

## Biểu đồ

::: exercise exr:hrd-five-stars (Năm ngôi sao trên biểu đồ) {level=2 kind=data}
@fig:hrd-exr-stars đánh dấu năm ngôi sao từ A đến E trên một biểu đồ HR. Nhiệt độ và độ trưng của chúng là: A $\qty{20000}{K}$ và $0{,}001\,L_\odot$, B $\qty{4000}{K}$ và $300\,L_\odot$, C $\qty{3500}{K}$ và $2 \times 10^5\,L_\odot$, D $\qty{6000}{K}$ và $1{,}2\,L_\odot$, E $\qty{3200}{K}$ và $0{,}005\,L_\odot$. (a) Gọi tên nhóm của biểu đồ mà mỗi sao thuộc về. (b) Tìm bán kính của mỗi sao từ @eq:hrd-radius. (c) Sao nào có bán kính gần bằng bán kính Mặt Trời? Sao nào sẽ vươn quá quỹ đạo của Trái Đất?
:::

::: figure fig:hrd-exr-stars {fig=a1-08-exr-stars width=0.8}
Một biểu đồ HR với năm ngôi sao đánh dấu từ A đến E và dãy chính của các sao lùn trung bình [@pecaut2013] (@exr:hrd-five-stars). Các trục là các trục của @fig:hrd-radius-lines, không có các đường cùng bán kính.
:::

::: exercise exr:hrd-how-far (Mắt nhìn thấy một ngôi sao xa đến đâu?) {level=2 kind=estimation}
Ở nơi trời tối, mắt thấy các sao tới khoảng $m_V = 6$. Bỏ qua bụi. (a) Mắt thấy được một sao lùn K5 với $M_V = 7{,}3$, Mặt Trời với $M_V = 4{,}81$, và Rigel với $M_V = -6{,}9$ tới khoảng cách nào? (b) Thể tích trong đó mắt thấy Rigel lớn hơn thể tích ứng với sao lùn K5 bao nhiêu lần? (c) Dùng (b) để giải thích hai nhóm của @fig:hrd-russell.
:::

::: exercise exr:hrd-equal-radius (Dọc một đường cùng bán kính) {level=2 kind=computation}
(a) Hai ngôi sao có cùng bán kính. Một sao có $T_\mathrm{eff} = \qty{3000}{K}$ và sao kia $\qty{12000}{K}$. Tìm tỉ số độ trưng của chúng. (b) Trên một biểu đồ $\log_{10} L$ theo $\log_{10} T_\mathrm{eff}$, hãy chứng tỏ từ @eq:str-luminosity-radius rằng mọi đường cùng bán kính có hệ số góc bằng 4. (c) Trong $\log_{10} L$, các đường $1\,R_\odot$ và $100\,R_\odot$ cách nhau bao xa?
:::

::: exercise exr:hrd-betelgeuse-angle (Góc nhìn của Betelgeuse) {level=3 kind=computation}
Betelgeuse có bán kính $764\,R_\odot$ và ở cách $\qty{168}{pc}$ [@joyce2020]. (a) Tìm góc mà đường kính của nó chắn trên bầu trời, theo giây cung. (b) Ở một nơi quan sát tốt, không khí làm các sao lấp lánh và nhoè ra cỡ 1 giây cung. Đĩa của Betelgeuse nhỏ hơn bao nhiêu lần? (c) Mặt Trời ở cùng khoảng cách sẽ chắn bao nhiêu giây cung?
:::
