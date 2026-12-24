---
title: "Dùng các hệ thức"
source: content/T1-thermal-physics/11-maxwell-relations/03-mxr-uses.md
source_hash: "fa7ee542"
translator: agent
reviewed_by: ""
---

Các hệ thức phát huy giá trị khi ta cần một độ dốc của entropy. Mục này dùng chúng bốn lần. Chúng cho entropy và sự nóng lên của chất lỏng bị nén, hiệu số giữa hai nhiệt dung và năng lượng của chất lỏng khi giãn nở.

## Entropy theo áp suất

Nén một vật ở nhiệt độ không đổi thì entropy của nó thay đổi thế nào? Hệ thức cuối của @eq:mxr-maxwell-ft cùng định nghĩa @eq:mxr-alpha-kappa trả lời ngay:
$$ \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p = -V\alpha_V . $$ {#eq:mxr-ds-dp}
Vật nào nở ra khi ấm lên thì mất entropy khi bị nén. Muốn giữ nhiệt độ, nó phải nhả nhiệt, mỗi bước một lượng $T\,\mathrm{d}S$.

::: example ex:mxr-squeeze (Entropy của nước bị nén)
Một kilôgam nước ở \qty{25}{°C} được nén chậm từ \qty{1}{bar} lên \qty{101}{bar} ở nhiệt độ không đổi. Tìm độ biến thiên entropy và nhiệt lượng nước nhả ra. So sánh với số liệu NIST.

*Giải.* Với một kilôgam, $V = 1/\rho = 1/997{,}05 = \qty{1.0030e-3}{m^3}$. Với $\alpha_V = \qty{2.573e-4}{K^{-1}}$, ta có $V\alpha_V = \qty{2.580e-7}{m^3/K}$. Nếu giá trị này giữ nguyên suốt bước nén \qty{1.00e7}{Pa}, thì @eq:mxr-ds-dp cho
$$ \Delta S = -V\alpha_V\,\Delta p = -2.580 \times 10^{-7} \times 1.00 \times 10^{7} = \qty{-2.58}{J/K} . $$
Nước nhả ra nhiệt lượng $T\,|\Delta S| = 298{,}15 \times 2{,}58 = \qty{769}{J}$.

*Kiểm tra.* Đường đẳng nhiệt NIST ở \qty{298.15}{K} cho chính entropy tại từng áp suất [@lemmon2026]. Từ \qty{0.1}{MPa} tới \qty{10.1}{MPa}, nó giảm \qty{2.630}{J/(kg.K)}, nhiều hơn đường thẳng của ta \qty{1.9}{\%}, nên nhiệt lượng thật là \qty{784}{J}. Độ dốc ở đầu áp suất cao lớn hơn ở đầu áp suất thấp \qty{3.6}{\%}, vì $V\alpha_V$ của nước tăng nhẹ theo áp suất.
:::

@fig:mxr-squeeze vẽ số liệu và đường thẳng lấy độ dốc tại \qty{1}{bar}. Độ biến thiên nhỏ, nhưng không có dụng cụ đo entropy nào cho ra nó. Nhiệt kế và cân đã làm việc ấy, qua $\alpha_V$.

::: figure fig:mxr-squeeze {fig=t1-11-squeeze width=0.8}
Entropy riêng của nước ở \qty{298.15}{K} theo áp suất, theo NIST WebBook [@lemmon2026]. Các chấm là số liệu, từ \qty{0.1}{MPa} tới \qty{10.1}{MPa}. Đường đứt có độ dốc $-V\alpha_V = \qty{-0.258}{J/(kg.K)}$ cho mỗi megapascal, lấy từ sự nở ở \qty{0.1}{MPa}.
:::

Nước dưới \qty{3.98}{°C} làm điều ngược lại. Ở đó $\alpha_V$ âm, nên nén nước làm entropy tăng, và nước nhận nhiệt từ bể.

## Nén nhanh thì nóng lên

Giờ nén vật thật nhanh, trong một thành cách nhiệt, để entropy giữ nguyên. Nhiệt độ của nó thay đổi theo $(\partial T/\partial p)_S$. Quy tắc vòng @eq:mxr-cyclic với $x = T$, $y = p$ và $z = S$ cho
$$ \left(\frac{\partial T}{\partial p}\right)_S = -\frac{(\partial S/\partial p)_T}{(\partial S/\partial T)_p} = \frac{TV\alpha_V}{C_p} , $$ {#eq:mxr-dt-dp}
vì nhiệt cấp ở áp suất không đổi cho $T\,\mathrm{d}S = C_p\,\mathrm{d}T$, như trong @sec:ent-changes. Với một kilôgam nước ở \qty{25}{°C} và $c_p = \qty{4181}{J/(kg.K)}$, độ dốc này là $298{,}15 \times 2{,}580 \times 10^{-7}/4181 = \qty{1.84e-8}{K/Pa}$. Một bước nén đột ngột \qty{100}{bar} chỉ làm nước nóng thêm \qty{0.18}{K}. Nước gần \qty{2}{°C} thì lại hơi lạnh đi.

## Hai nhiệt dung

@sec:cal-cp-cv cho thấy làm ấm chất khí ở áp suất không đổi tốn nhiều nhiệt hơn ở thể tích không đổi. Với khí lí tưởng, $C_p - C_V = nR$. Chất lỏng và chất rắn khó giữ ở thể tích không đổi, như @ex:mxr-vessel đã cho thấy, nên $C_V$ khó đo. Các hệ thức cho ta $C_V$ từ $C_p$.

::: derivation der:mxr-cp-cv (Hiệu số giữa hai nhiệt dung)
Viết entropy thành hàm của $T$ và $V$. Theo @eq:mxr-dz,
$$ \mathrm{d}S = \left(\frac{\partial S}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial S}{\partial V}\right)_T \mathrm{d}V . $$
Lấy một bước ở áp suất không đổi rồi chia cho $\mathrm{d}T$:
$$ \left(\frac{\partial S}{\partial T}\right)_p = \left(\frac{\partial S}{\partial T}\right)_V + \left(\frac{\partial S}{\partial V}\right)_T \left(\frac{\partial V}{\partial T}\right)_p . $$
Nhân với $T$. Vế trái là $C_p$, số hạng đầu ở vế phải là $C_V$. Trong số hạng cuối, hệ thức Maxwell từ $F$ đổi $(\partial S/\partial V)_T$ thành $(\partial p/\partial T)_V$. Đó là $\alpha_V/\kappa_T$, như trong @ex:mxr-vessel, còn $(\partial V/\partial T)_p = V\alpha_V$. Vậy
$$ C_p - C_V = T \cdot \frac{\alpha_V}{\kappa_T} \cdot V\alpha_V = \frac{TV\alpha_V^2}{\kappa_T} . $$ {#eq:mxr-cp-cv}
:::

::: lean der:mxr-cp-cv
Lean kiểm tra phép suy ra này chỉ từ năng lượng Helmholtz, tại một trạng thái có $V \ne 0$ và $(\partial p/\partial V)_T \ne 0$. Theo giả thiết, năng lượng này khả vi liên tục hai lần ở lân cận trạng thái đó. Với cùng các giả thiết, Lean cũng kiểm tra phương trình năng lượng của @der:mxr-energy.
:::

Với khí lí tưởng, $\alpha_V = 1/T$ và $\kappa_T = 1/p$, nên vế phải là $TV p/T^2 = pV/T = nR$, đúng kết quả của @sec:cal-cp-cv. Công thức còn nói nhiều hơn thế. Mọi vật bền đều có $\kappa_T > 0$, và $\alpha_V$ có mặt dưới dạng bình phương, nên $C_p$ không bao giờ nhỏ hơn $C_V$. Hai nhiệt dung bằng nhau khi $\alpha_V = 0$, như với nước ở \qty{3.98}{°C}.

Với một kilôgam nước ở \qty{25}{°C}, dùng các số của @ex:mxr-squeeze,
$$ c_p - c_V = \frac{T\alpha_V^2}{\rho\kappa_T} = \frac{298.15 \times (2.573 \times 10^{-4})^2}{997.05 \times 4.523 \times 10^{-10}} = \qty{43.75}{J/(kg.K)} . $$
WebBook liệt kê riêng hai nhiệt dung, \qty{4181.32}{J/(kg.K)} và \qty{4137.56}{J/(kg.K)}, hiệu số là \qty{43.75}{J/(kg.K)}. Công thức tính từ hệ số nở và hệ số nén khớp với số liệu tới bốn chữ số. @fig:mxr-water-cp-cv cho thấy sự khớp ấy đúng từ \qty{2}{°C} tới \qty{98}{°C}.

::: figure fig:mxr-water-cp-cv {fig=t1-11-water-cp-cv width=1}
Nước ở \qty{0.101325}{MPa}, theo NIST WebBook [@lemmon2026]. (a) Các nhiệt dung riêng $c_p$ và $c_V$ theo nhiệt độ. Chúng gặp nhau tại \qty{277.13}{K} và tách xa nhau phía trên. (b) Hiệu số $c_p - c_V$ của số liệu, vẽ bằng chấm, và $T\alpha_V^2/(\rho\kappa_T)$ của @eq:mxr-cp-cv chỉ tính từ khối lượng riêng, vẽ bằng đường liền.
:::

::: example ex:mxr-copper (Hai nhiệt dung của đồng)
Đồng ở \qty{25}{°C} có hệ số nở dài \qty{16.5e-6}{K^{-1}} và khối lượng riêng \qty{8960}{kg/m^3} [@haynes2016]. Hệ số nén của nó là \qty{7.30e-12}{Pa^{-1}} [@kittel2005], và $c_p = \qty{385}{J/(kg.K)}$, như trong @ex:cal-copper. Tìm $c_p - c_V$ rồi so với $c_p$.

*Giải.* Một khối lập phương dài ra cùng một tỉ lệ theo mỗi cạnh, nên thể tích tăng nhanh gấp ba: $\alpha_V = 3 \times 16{,}5 \times 10^{-6} = \qty{4.95e-5}{K^{-1}}$. Theo @eq:mxr-cp-cv cho một kilôgam,
$$ c_p - c_V = \frac{298.15 \times (4.95 \times 10^{-5})^2}{8960 \times 7.30 \times 10^{-12}} = \qty{11.2}{J/(kg.K)} . $$
Đó là \qty{2.9}{\%} của $c_p$. Với một mol nặng \qty{63.546}{g}, hiệu số là \qty{0.71}{J/(mol.K)}.

*Kiểm tra.* Quy tắc Dulong và Petit trong @sec:cal-heat-capacity cho chất rắn khoảng $3R = \qty{24.9}{J/(mol.K)}$. Hiệu số \qty{0.71}{J/(mol.K)} chìm trong độ tản mát của quy tắc ấy, nên với chất rắn, "nhiệt dung" có thể hiểu là nhiệt dung nào cũng được.
:::

## Phương trình năng lượng

Ở nhiệt độ không đổi, năng lượng của một vật có phụ thuộc vào thể tích không? Joule không thấy sự phụ thuộc nào với chất khí giãn nở vào chân không, và @sec:ent-changes đã dùng điều đó. Một hệ thức Maxwell giải thích vì sao, và tìm ra câu trả lời cho mọi vật.

::: derivation der:mxr-energy (Phương trình năng lượng)
Chia @eq:ent-fundamental cho $\mathrm{d}V$ ở nhiệt độ không đổi:
$$ \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - p . $$
Hệ thức Maxwell từ $F$ thay độ dốc của entropy:
$$ \left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial p}{\partial T}\right)_V - p . $$ {#eq:mxr-energy}
:::

Vế phải chỉ cần phương trình trạng thái. Với khí lí tưởng, $T(\partial p/\partial T)_V = TnR/V = p$, nên vế phải bằng không. Năng lượng của khí lí tưởng không thể phụ thuộc vào thể tích, và chẳng ai phải đo điều đó. Với nước ở \qty{25}{°C} và \qty{1}{bar}, lấy $(\partial p/\partial T)_V = \qty{5.69e5}{Pa/K}$ từ @ex:mxr-vessel,
$$ \left(\frac{\partial U}{\partial V}\right)_T = 298.15 \times 5.69 \times 10^5 - 1.0 \times 10^5 = \qty{1.70e8}{Pa} . $$
Năng lượng của nước tăng \qty{170}{J} cho mỗi xentimét khối nó nở thêm ở nhiệt độ không đổi. Các phân tử hút nhau, và kéo chúng ra xa nhau thì tốn năng lượng. Áp suất trong này, cỡ \qty{1700}{bar}, lấn át hẳn áp suất không khí bên ngoài. Chương 13 tìm lại nó trong khí van der Waals.

::: check chk:mxr-uses
1. Một khối kim loại có $\alpha_V = \qty{3.6e-5}{K^{-1}}$ và thể tích \qty{1.0e-4}{m^3}. Tìm $(\partial S/\partial p)_T$.
2. Vì sao nước ở \qty{2}{°C} nhận nhiệt khi bị nén ở nhiệt độ không đổi?
3. Dùng @eq:mxr-cp-cv để chứng tỏ $C_p - C_V = nR$ với khí lí tưởng.
4. Dùng @eq:mxr-energy để chứng tỏ $(\partial U/\partial V)_T = 0$ với mọi chất khí có $p = Tg(V)$, trong đó $g$ chỉ là hàm của $V$.
:::
