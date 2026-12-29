---
title: Kim loại và plasma
source: content/E3-optics/13-light-in-matter/06-lim-metals.md
source_hash: "e45eb6da"
translator: agent
reviewed_by: ""
---

Kim loại thì sáng bóng. Một tấm bạc hay nhôm đánh bóng phản xạ phần lớn ánh sáng nhìn thấy chiếu vào nó, và ngay cả một màng dày vài chục nanômét cũng là một gương tốt. Vì sao kim loại phản xạ tốt đến vậy, và có ánh sáng nào đi xuyên qua được kim loại không?

## Electron tự do

Trong kim loại, một số electron không gắn với nguyên tử nào. E1 đã coi chúng là một chất khí gồm các điện tích tự do, tức mẫu Drude (@der:cur-drude). Với ánh sáng, điều này có nghĩa là lò xo của @mod:lim-lorentz không còn nữa, nên $\omega_0 = 0$. Hệ số tắt dần là $\gamma = 1/\tau$, với $\tau$ là thời gian trung bình giữa hai lần va chạm. Với đồng, $\tau = \qty{2.5e-14}{s}$ (@est:cur-drude-time), nên $\gamma = \qty{4e13}{s^{-1}}$. Ánh sáng nhìn thấy có $\omega \approx \qty{3.4e15}{rad/s}$, lớn hơn gần một trăm lần. Vì vậy trong vùng nhìn thấy, sự tắt dần hầu như không đáng kể, và @eq:lim-chi với $\omega_0 = 0$ và $\gamma = 0$ cho
$$ n^2 = 1 - \frac{\omega_\mathrm{p}^2}{\omega^2} , \qquad \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} , $$ {#eq:lim-free}
với $N_\mathrm{e}$ bây giờ là số electron tự do trong một đơn vị thể tích.

Dưới $\omega_\mathrm{p}$, bình phương $n^2$ âm, và $n$ là số thuần ảo. Đây là dải phản xạ của @sec:lim-dense, nay trải từ $\omega_0 = 0$ lên tới $\omega_\mathrm{p}$. Sóng không thể truyền vào trong kim loại. Trường của nó tắt đi trong một độ sâu nhỏ, và toàn bộ ánh sáng bị phản xạ. Trên $\omega_\mathrm{p}$, $n$ là số thực và nhỏ hơn 1, và kim loại trở nên trong suốt.

## Tần số plasma

Vì sao $\omega_\mathrm{p}$ mang tên **tần số plasma**? Đó là tần số mà các electron tự do tự dao động.

::: derivation der:lim-plasma (Dao động của các electron tự do)
Lấy một tấm kim loại, và dời mọi electron tự do của nó đi một khoảng nhỏ $x$ theo pháp tuyến, trong khi giữ các ion đứng yên. Khi đó một lớp electron dày $x$ nhô ra khỏi một mặt. Nó mang điện tích $-N_\mathrm{e}ex$ trên một đơn vị diện tích. Ở mặt kia, một lớp cùng bề dày đã mất các electron của nó, và các ion ở đó mang $+N_\mathrm{e}ex$ trên một đơn vị diện tích. Hai lớp điện tích trái dấu với mật độ $\sigma_\mathrm{q} = N_\mathrm{e}ex$ tạo ra trường $E = \sigma_\mathrm{q}/\varepsilon_0$ giữa chúng, như trong một tụ điện. Vậy mỗi electron chịu lực
$$ m_\mathrm{e}\ddot{x} = -eE = -\frac{N_\mathrm{e}e^2}{\varepsilon_0}\,x . $$
Đây là phương trình của một dao động tử điều hoà, với $\omega^2 = N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e}) = \omega_\mathrm{p}^2$.
:::

Các electron dao động quanh các ion với tần số $\omega_\mathrm{p}$, không cần lò xo nào ngoài chính điện tích của chúng. Tonks và Langmuir đã tìm thấy những dao động như vậy của electron trong chất khí phát sáng của một ống phóng điện, chất khí mà Langmuir gọi là plasma [@tonks1929]. Kim loại cũng là một plasma của electron, được các ion giữ lại với nhau. Ánh sáng dưới $\omega_\mathrm{p}$ đủ chậm để các electron đi theo và che chắn nó. Ánh sáng trên $\omega_\mathrm{p}$ quá nhanh đối với chúng.

::: example ex:lim-copper-plasma (Tần số plasma của đồng)
Đồng có một electron tự do trên mỗi nguyên tử, $N_\mathrm{e} = \qty{8.47e28}{m^{-3}}$ [@ashcroft1976]. Tìm $\omega_\mathrm{p}$, năng lượng photon $\hbar\omega_\mathrm{p}$ và bước sóng $\lambda_\mathrm{p} = 2\pi c/\omega_\mathrm{p}$. Theo mẫu electron tự do, ánh sáng lục \qty{550}{nm} đi vào đồng sâu bao nhiêu?

*Ước lượng.* Thủy tinh có $\omega_\mathrm{p} \approx \qty{2e16}{rad/s}$ với khoảng $1{,}5 \times 10^{29}$ electron trong một mét khối (@sec:lim-resonance-glass). Đồng có hơn một nửa số đó một chút. Tần số tỉ lệ với căn bậc hai của số electron, nên $\omega_\mathrm{p}$ bằng khoảng ba phần tư giá trị đó.

*Lời giải.* Theo @eq:lim-free,
$$ \omega_\mathrm{p} = \sqrt{\frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}}} = \qty{1.64e16}{rad/s} , $$
nên $\hbar\omega_\mathrm{p} = \qty{10.8}{eV}$ và $\lambda_\mathrm{p} = \qty{115}{nm}$, trong vùng tử ngoại xa. Ở \qty{550}{nm}, $\omega_\mathrm{p}/\omega = 550/114{,}7 = 4{,}80$. Vậy $n^2 = 1 - 4{,}80^2 = -22{,}0$, và $n = -\mathrm{i}\kappa$ với $\kappa = 4{,}69$. Theo @eq:lim-alpha, độ rọi năng lượng giảm còn $1/\mathrm{e}$ sau độ sâu $\lambda/(4\pi\kappa) = \qty{9.3}{nm}$.

*Kiểm tra.* Ở xa phía dưới $\omega_\mathrm{p}$, độ sâu của biên độ tiến tới $c/\omega_\mathrm{p} = \qty{18.3}{nm}$, gần với \qty{18.7}{nm} tìm được ở đây, gấp đôi độ sâu của độ rọi năng lượng. Một màng đồng dày \qty{50}{nm} chỉ cho đi qua $\mathrm{e}^{-50/9{,}3}$, khoảng nửa phần trăm, độ rọi năng lượng ngay bên trong mặt của nó.
:::

Vậy mẫu electron tự do nói rằng mọi kim loại phản xạ toàn bộ ánh sáng nhìn thấy, với $R = 1$ (@fig:lim-metal). Kim loại thật gần đạt được điều đó. Khi thêm lại sự tắt dần, một ít ánh sáng bị hấp thụ trong lớp mỏng nơi nó đi vào. Tuy vậy, mẫu này không nói gì về màu sắc. Đồng và vàng có màu vì các electron liên kết của chúng cũng hấp thụ, trong vùng lam và vùng lục. Mẫu electron tự do bỏ qua các electron liên kết, cũng như một cộng hưởng duy nhất đã bỏ qua số hạng hồng ngoại của thủy tinh.

::: figure fig:lim-metal {fig=e3-13-metal width=1}
Kim loại như một chất khí gồm các electron tự do, theo @eq:lim-free với một sự tắt dần nhỏ, $\gamma = 0{,}01\,\omega_\mathrm{p}$. (a) Chiết suất $n$ (nét liền) và hệ số tắt $\kappa$ (nét đứt) theo $\omega/\omega_\mathrm{p}$. Dưới $\omega_\mathrm{p}$, chiết suất gần bằng không và $\kappa$ lớn; trên đó $\kappa$ gần bằng không và $n$ tăng dần về 1. (b) Độ phản xạ khi ánh sáng tới vuông góc. Nó gần bằng 1 cho tới $\omega_\mathrm{p}$, giảm còn 0,17 ở $1{,}1\,\omega_\mathrm{p}$ và còn 0,005 ở $2\,\omega_\mathrm{p}$. Các vạch đánh dấu cho $\omega$ của ánh sáng nhìn thấy đối với natri, kim loại có $\lambda_\mathrm{p}$ bằng \qty{205}{nm}.
:::

## Natri trong vùng tử ngoại

Kim loại có ít electron tự do hơn thì có tần số plasma thấp hơn. Năm 1933, Wood chiếu ánh sáng tử ngoại lên các màng mỏng của kim loại kiềm và thấy rằng chúng đột ngột trở nên trong suốt dưới một bước sóng nhất định [@wood1933].

| Kim loại | $N_\mathrm{e}$ ($10^{28}\ \mathrm{m^{-3}}$) | $\lambda_\mathrm{p}$ theo @eq:lim-free | mép Wood quan sát được |
| --- | --- | --- | --- |
| natri | 2,65 | \qty{205}{nm} | \qty{210}{nm} |
| kali | 1,40 | \qty{282}{nm} | \qty{315}{nm} |

: Mép mà tại đó một kim loại kiềm trở nên trong suốt. Số electron tự do, một trên mỗi nguyên tử, lấy từ Ashcroft và Mermin [@ashcroft1976], và các mép lấy từ Wood [@wood1933]. {#tbl:lim-alkali}

Với natri, mẫu này sai lệch trong phạm vi \qty{3}{\%}. Với kali nó thiếu \qty{10}{\%}, vì các electron liên kết của các ion góp thêm vào độ cảm điện và hạ mép xuống theo tần số. Natri là một gương đối với ánh sáng nhìn thấy và là một cửa sổ đối với ánh sáng tử ngoại \qty{200}{nm}, loại ánh sáng mà thủy tinh chặn lại.

## Tầng điện li

Ở trên cao, ánh sáng tử ngoại của Mặt Trời bứt electron khỏi các phân tử không khí. Lớp electron tự do này, tầng điện li, là một plasma loãng. Thay số vào @eq:lim-free, với $f_\mathrm{p} = \omega_\mathrm{p}/(2\pi)$:
$$ f_\mathrm{p} = \frac{1}{2\pi}\sqrt{\frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}}} = \qty{8.98}{Hz} \times \sqrt{N_\mathrm{e}/\mathrm{m^{-3}}} . $$ {#eq:lim-fp}
Nếu lớp dày đặc nhất chứa $10^{12}$ electron trong một mét khối thì $f_\mathrm{p} = \qty{9.0}{MHz}$. Với $10^{11}$, nó bằng \qty{2.8}{MHz}.

Một sóng vô tuyến phát thẳng lên với tần số dưới $f_\mathrm{p}$ lớn nhất của lớp sẽ bị phản xạ trở lại mặt đất. ITU gọi giá trị lớn nhất này là tần số xuyên thủng [@itu2019p531]. Sóng ngắn phát xiên có thể trở về ở rất xa, và vì vậy sóng vô tuyến vài megahéc đi vòng quanh Trái Đất qua nhiều bước nảy. Sóng có tần số cao hơn nhiều thì đi xuyên qua. Các vệ tinh dẫn đường phát ở \qty{1575.42}{MHz} và \qty{1227.60}{MHz}, cao hơn rất xa mọi $f_\mathrm{p}$ của tầng điện li.

Các sóng này vẫn chịu tác động của plasma. Với $f \gg f_\mathrm{p}$, @eq:lim-free cho $n \approx 1 - f_\mathrm{p}^2/(2f^2)$, một chiết suất pha nhỏ hơn 1. Chiết suất nhóm suy ra từ @eq:lim-group-index. Với electron tự do $n_\mathrm{g} = 1/n$, nên $n_\mathrm{g} \approx 1 + f_\mathrm{p}^2/(2f^2)$, lớn hơn 1 đúng bằng lượng đó.

::: derivation der:lim-tec (Độ trễ do tầng điện li)
Một tín hiệu đi lên xuyên qua tầng điện li theo độ cao $z$. Độ trễ nhóm của nó, tính bằng mét đường đi, là $\int (n_\mathrm{g} - 1)\,\mathrm{d}z = \int f_\mathrm{p}^2\,\mathrm{d}z/(2f^2)$. Theo @eq:lim-fp, $f_\mathrm{p}^2 = N_\mathrm{e}e^2/(4\pi^2\varepsilon_0m_\mathrm{e})$. Vậy quãng đường thêm là
$$ \Delta L = \frac{e^2}{8\pi^2\varepsilon_0m_\mathrm{e}}\,\frac{\mathrm{TEC}}{f^2} = \qty{40.3}{m^3/s^2} \times \frac{\mathrm{TEC}}{f^2} , $$ {#eq:lim-tec}
với $\mathrm{TEC} = \int N_\mathrm{e}\,\mathrm{d}z$ là tổng hàm lượng electron, tức số electron trong một cột có tiết diện $\qty{1}{m^2}$. Chiết suất pha cho cùng lượng đó nhưng ngược dấu, nên pha bị sớm lên đúng bằng lượng mà nhóm bị trễ.
:::

ITU cho cùng định luật này, với độ trễ $1{,}345 \times 10^{-7}\,\mathrm{TEC}/f^2$ tính bằng giây [@itu2019p531]. Nhân với $c$, đó là $40{,}3\,\mathrm{TEC}/f^2$ tính bằng mét. ITU cũng cho độ lớn của TEC: từ $10^{16}$ đến $10^{18}$ electron trên một mét vuông, lớn nhất vào ban ngày. Với $\mathrm{TEC} = 10^{17}\ \mathrm{m^{-2}}$, tín hiệu ở \qty{1575.42}{MHz} đến trễ \qty{1.62}{m}, và tín hiệu ở \qty{1227.60}{MHz} trễ \qty{2.67}{m} (@fig:lim-ionosphere). Một máy thu nghe được cả hai tần số có thể giải ra TEC và loại bỏ sai số. Một máy thu chỉ có một tần số phải dùng một mô hình của tầng điện li.

::: figure fig:lim-ionosphere {fig=e3-13-ionosphere width=1}
Sóng vô tuyến và tầng điện li. (a) Một lớp electron tự do mẫu, với nhiều nhất $10^{12}$ electron trong một mét khối ở độ cao \qty{300}{km}, và tần số plasma ở mỗi độ cao trên trục phía trên. Một sóng \qty{5}{MHz} phát thẳng lên quay lại ở nơi $f_\mathrm{p} = \qty{5}{MHz}$; một sóng trên \qty{9.0}{MHz} đi xuyên qua. (b) Quãng đường thêm của một tín hiệu theo @eq:lim-tec, theo tần số của nó, với TEC từ $10^{16}$ đến $10^{18}\ \mathrm{m^{-2}}$. Hai tần số của vệ tinh dẫn đường được đánh dấu.
:::

::: check chk:lim-metals
1. Nhôm có ba electron tự do trên mỗi nguyên tử, $N_\mathrm{e} = \qty{1.81e29}{m^{-3}}$. Tìm $\lambda_\mathrm{p}$.
2. Vì sao mẫu electron tự do cho $R = 1$ dưới $\omega_\mathrm{p}$?
3. Một lớp của tầng điện li phản xạ các sóng phát thẳng lên với tần số tới \qty{6.0}{MHz}. Ở chỗ dày đặc nhất, nó chứa bao nhiêu electron tự do trong một mét khối?
4. Quãng đường thêm của @eq:lim-tec thay đổi bao nhiêu khi tần số tăng gấp đôi?
:::
