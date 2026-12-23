---
title: Vật chất tối
source: content/A1-astronomy/10-milky-way/05-mwy-dark-matter.md
source_hash: 9d2b32d5
translator: agent:m1ch08
reviewed_by: ""
---

Một hành tinh cho ta biết khối lượng của Mặt Trời từ năm của nó và kích thước quỹ đạo. Cũng như vậy, Mặt Trời cho ta biết khối lượng của thiên hà ở bên trong quỹ đạo của nó. Đường cong quay ở @sec:mwy-rotation cho tốc độ ở mọi bán kính, ra tới 25 kpc. Vậy nó cân thiên hà theo từng lớp vỏ, từ tâm ra ngoài. Ta tìm thấy gì khi so khối lượng đó với các ngôi sao và khí mà ta nhìn thấy?

## Cân một thiên hà

Với một vật đi trên đường tròn, lực hút hấp dẫn tạo ra gia tốc $v^2/R$ hướng vào tâm. M1 đã tìm tốc độ trên một quỹ đạo như thế, $v_\mathrm{c} = \sqrt{GM/R}$ (@eq:circular-speed). Giải ra khối lượng:
$$ M(R) = \frac{v_\mathrm{c}^2 R}{G} . $$ {#eq:mwy-mass}
Ở đây $M(R)$ là khối lượng ở bên trong bán kính $R$. Newton đã chỉ ra rằng một lớp vỏ khối lượng hình cầu không tác dụng lực tổng hợp nào lên một vật ở bên trong nó. Vậy khối lượng ở ngoài quỹ đạo không có phần, chỉ khối lượng ở bên trong mới có.

Thiên hà không tròn, và một đĩa phẳng hút mạnh hơn một chút so với một quả cầu cùng khối lượng. Với đĩa Ngân Hà, @eq:mwy-mass sai chưa tới khoảng một phần năm. Như vậy đủ tốt để so các khối lượng chênh nhau từ hai lần trở lên.

::: example ex:mwy-mass-sun (Khối lượng bên trong quỹ đạo của Mặt Trời)
Mặt Trời đi quanh với tốc độ $v_0 = \qty{230}{km/s}$ ở $R_0 = \qty{8.2}{kpc} = \qty{2.53e20}{m}$. Tìm khối lượng bên trong quỹ đạo của nó.

Theo @eq:mwy-mass,
$$ M = \frac{(\qty{2.30e5}{m/s})^2 \times \qty{2.53e20}{m}}{\qty{6.674e-11}{N.m^2/kg^2}} = \qty{2.0e41}{kg} = 1.0 \times 10^{11}\,M_\odot . $$
Khối lượng bên trong quỹ đạo của Mặt Trời vào khoảng một trăm tỉ mặt trời.
:::

Tất cả các ngôi sao của thiên hà, ở trong và ở ngoài quỹ đạo của Mặt Trời, cộng lại được khoảng $5 \times 10^{10}$ khối lượng Mặt Trời [@blandhawthorn2016]. Vậy ở bên trong quỹ đạo, các ngôi sao và khí có lẽ cho một nửa khối lượng mà Mặt Trời cảm nhận. Khoảng chênh đó đủ nhỏ để lẫn vào sai số, nhưng khoảng chênh ở xa hơn thì không.

## Một đường cong vẫn phẳng

@fig:mwy-mass-curve(a) lại cho thấy đường cong quay, cùng với tốc độ mà một khối lượng điểm sẽ tạo ra. Nếu toàn bộ khối lượng nằm ở tâm, tốc độ sẽ giảm theo $1/\sqrt{R}$, theo @eq:circular-speed, nhưng nó không giảm. Hình (b) đổi mỗi điểm của đường cong thành khối lượng bên trong bán kính của nó, theo @eq:mwy-mass.

::: figure fig:mwy-mass-curve {fig=a1-10-mass-curve width=1}
(a) Đường cong quay của Ngân Hà, từ các sao khổng lồ đỏ của Gaia và APOGEE (đen) [@eilers2019] và từ vạch 21 cm (xám) [@mccluregriffiths2016]. Đường nét đứt là tốc độ quanh một khối lượng điểm cho $\qty{230}{km/s}$ ở Mặt Trời (vòng tròn rỗng). (b) Khối lượng bên trong mỗi bán kính, theo @eq:mwy-mass. Nó tăng gần như tỉ lệ với $R$, tới $2.3 \times 10^{11}\,M_\odot$ ở $\qty{25}{kpc}$, gấp 4,5 lần khối lượng của tất cả các ngôi sao (đường xám). Các điểm ngoài cùng tản mát, trong phạm vi sai số của chúng.
:::

Nếu tốc độ như nhau ở mọi bán kính, @eq:mwy-mass cho
$$ M(R) = \frac{v^2}{G}\,R \propto R . $$ {#eq:mwy-flat-mass}
Khối lượng bên trong một đường cong phẳng tăng tỉ lệ với bán kính, nên bán kính gấp đôi chứa khối lượng gấp đôi. Thế nhưng ánh sáng của đĩa giảm nhanh, giảm $e$ lần sau mỗi $\qty{2.6}{kpc}$ [@blandhawthorn2016], và ở $\qty{25}{kpc}$ hầu như không còn ngôi sao nào. Khối lượng vẫn tiếp tục tăng ở nơi ánh sáng đã hết.

::: example ex:mwy-mass-50 (Khối lượng bên trong 50 kpc)
Giả sử đường cong quay vẫn phẳng ở $\qty{230}{km/s}$ ra tới $\qty{50}{kpc}$. Tìm khối lượng bên trong bán kính đó, và so nó với các ngôi sao.

Theo @eq:mwy-flat-mass khối lượng tăng tỉ lệ với $R$, nên nó bằng $50/8.2 = 6.1$ lần khối lượng bên trong quỹ đạo của Mặt Trời:
$$ M = 6.1 \times 1.0 \times 10^{11}\,M_\odot = 6.1 \times 10^{11}\,M_\odot . $$
Con số này gấp mười hai lần khối lượng của tất cả các ngôi sao. Đường cong giảm một chút, xuống khoảng $\qty{200}{km/s}$ ở $\qty{25}{kpc}$, nên khối lượng thật nhỏ hơn đôi chút. Nhưng nó vẫn gấp nhiều lần khối lượng của các ngôi sao.
:::

Ngân Hà còn được cân theo cách thứ ba, nhờ quỹ đạo của các thiên hà nhỏ và các cụm sao cầu đi quanh nó ở rất xa. Chúng cho khoảng $1.3 \times 10^{12}$ khối lượng Mặt Trời cho toàn thiên hà [@blandhawthorn2016]. Con số đó gấp 26 lần khối lượng các ngôi sao của nó.

## Các thiên hà khác

Các thiên hà xoắn ốc khác cũng cho thấy như vậy, và chúng dễ đo hơn, vì ta nhìn chúng từ bên ngoài. Năm 1970 Vera Rubin và Kent Ford đo tốc độ của 67 đám khí phát sáng trong thiên hà Tiên Nữ, M31. Tốc độ lên tới $\qty{270}{km/s}$ và không giảm ở rìa ngoài của dữ liệu [@rubin1970]. Năm năm sau, Morton Roberts và Robert Whitehurst theo dõi khí hiđrô của nó bằng vạch 21 cm. Họ thấy tốc độ gần như không đổi từ 20 tới $\qty{30}{kpc}$, ra ngoài phần lớn ánh sáng [@roberts1975]. Năm 1980 Rubin, Ford và Norbert Thonnard đo thêm 21 thiên hà xoắn ốc, và không đường cong nào giảm ở bán kính lớn [@rubin1980].

Khảo sát SPARC thu thập các đường cong như thế cho 175 thiên hà, cùng với ánh sáng hồng ngoại của các ngôi sao của chúng từ kính thiên văn Spitzer [@lelli2016]. @fig:mwy-sparc cho thấy bảy thiên hà trong số đó. Lớn hay nhỏ, tất cả đều đi lên gần tâm rồi giữ phẳng.

::: figure fig:mwy-sparc {fig=a1-10-sparc width=1}
Đường cong quay của bảy thiên hà trong SPARC, từ thiên hà nhỏ DDO 154 tới thiên hà khổng lồ UGC 2885 [@lelli2016]. Mỗi đường đi lên gần tâm rồi giữ gần như phẳng, ra ngoài phần lớn ánh sáng. NGC 3198, có màu, là thiên hà ở @fig:mwy-ngc3198.
:::

SPARC cũng cho, ở mỗi bán kính, tốc độ mà riêng các ngôi sao và khí sẽ tạo ra. Khí được đo bằng vạch 21 cm của nó. Các ngôi sao được cân từ ánh sáng của chúng, với khoảng nửa khối lượng Mặt Trời cho mỗi độ trưng Mặt Trời trong hồng ngoại [@lelli2016]. Hai phần cộng theo bình phương, vì theo @eq:mwy-mass bình phương tốc độ tăng theo khối lượng:
$$ v_\mathrm{bar}^2 = v_\mathrm{gas}^2 + v_\mathrm{stars}^2 . $$
Ở đây "bar" là baryon, tức các proton và neutron của vật chất thường; "gas" là khí và "stars" là các ngôi sao. @fig:mwy-ngc3198 cho thấy kết quả cho thiên hà NGC 3198.

::: figure fig:mwy-ngc3198 {fig=a1-10-ngc3198 width=1 interactive=mwy-halo}
Thiên hà NGC 3198 [@lelli2016]. Các chấm đen là tốc độ đo được. Các đường cong cho tốc độ mà các ngôi sao, khí và cả hai cộng lại sẽ tạo ra, còn các chấm có màu là tốc độ mà một quầng tối phải thêm vào. Ở điểm cuối, cách tâm $\qty{44}{kpc}$, khí và các ngôi sao cho $\qty{65}{km/s}$ trong số $\qty{149}{km/s}$. Trong bản động, bạn đặt tốc độ và lõi của quầng, rồi tự khớp với các điểm đo.
:::

Ở $\qty{10}{kpc}$ các ngôi sao và khí của NGC 3198 cho $\qty{94}{km/s}$ trong số $\qty{152}{km/s}$ đo được. Ở điểm cuối cùng, cách tâm $\qty{44}{kpc}$, chúng cho $\qty{65}{km/s}$ trong số $\qty{149}{km/s}$. Theo @eq:mwy-mass khối lượng tỉ lệ với $v^2$, nên vật chất thường chiếm $(65/149)^2 = 0.19$ khối lượng ở đó. Trong cả bảy thiên hà, tỉ số $v_\mathrm{bar}/v$ ở điểm cuối nằm trong khoảng từ 0,36 tới 0,57 [@lelli2016]. Vậy vật chất thường cho từ một phần tám tới một phần ba khối lượng.

## Khối lượng không phát sáng

Khối lượng còn thiếu được gọi là **vật chất tối**: vật chất có lực hút nhưng không phát ra ánh sáng nào mà ta phát hiện được. Kapteyn đã dùng cái tên này từ năm 1922, cho phần khối lượng mà các phép đếm sao bỏ sót [@kapteyn1922]. Năm 1933, Fritz Zwicky tìm thấy một lượng lớn hơn nhiều. Các thiên hà của cụm Coma, trong chòm Hậu Phát, chuyển động nhanh tới mức cụm cần ít nhất 400 lần khối lượng ứng với ánh sáng của nó để giữ chúng lại [@zwicky1933]. Các đường cong quay xác lập điều này cho từng thiên hà một. Mỗi thiên hà xoắn ốc nằm trong một quầng tối hình cầu, trải ra xa hơn nhiều so với các ngôi sao của nó.

Đường cong phẳng cũng cho khối lượng riêng của quầng ở gần Mặt Trời. Lấy một quầng hình cầu tự nó làm cho đường cong phẳng. Theo @eq:mwy-flat-mass, một lớp vỏ bán kính $r$ và bề dày $\mathrm{d}r$ chứa khối lượng $\mathrm{d}M = (v^2/G)\,\mathrm{d}r$. Thể tích của nó là $4\pi r^2\,\mathrm{d}r$, nên khối lượng riêng là
$$ \rho(r) = \frac{v^2}{4\pi G r^2} . $$ {#eq:mwy-halo-density}

::: example ex:mwy-halo-density (Vật chất tối gần Mặt Trời)
Tìm khối lượng riêng của quầng ở $r = R_0$, với $v = \qty{230}{km/s}$.

Theo @eq:mwy-halo-density,
$$ \rho = \frac{(\qty{2.30e5}{m/s})^2}{4\pi \times \qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.53e20}{m})^2} = \qty{9.9e-22}{kg/m^3} . $$
Theo đơn vị của các nhà thiên văn, đó là $0.015$ khối lượng Mặt Trời trong mỗi parsec khối. Nó bằng khối lượng của khoảng một proton trong mỗi hai xentimét khối. Các ngôi sao và khí cũng góp một phần tốc độ, nên khối lượng riêng thật thấp hơn đôi chút.
:::

@fig:mwy-halo-density so quầng với đĩa. Gần Mặt Trời các ngôi sao của đĩa đặc hơn, nhưng chỉ trong một lớp mỏng. Quầng lấp đầy một hình cầu, và khối lượng riêng của nó chỉ giảm theo $1/r^2$. Vậy ở xa nó nặng hơn đĩa, và trên toàn thiên hà nó chứa phần lớn khối lượng.

::: figure fig:mwy-halo-density {fig=a1-10-halo-density width=0.8}
Trên thang lôgarit, khối lượng riêng của một quầng giữ cho đường cong phẳng ở $\qty{230}{km/s}$, theo @eq:mwy-halo-density, và một mô hình các ngôi sao trong mặt phẳng của đĩa. Gần Mặt Trời các ngôi sao đặc hơn, nhưng chúng nằm trong một lớp mỏng. Đĩa giảm nhanh, và ra ngoài khoảng $\qty{13}{kpc}$ thì quầng đặc hơn.
:::

Vật chất tối là gì, chưa ai biết. Nó không phải bụi hay khí, vì những thứ đó sẽ phát sáng trong hồng ngoại, vô tuyến hay tia X. Lực hút của nó là tất cả những gì ta đo được, và bản chất của nó là một trong những câu hỏi còn mở của vật lí.

::: check chk:mwy-dark-matter
1. Vì sao khối lượng ở ngoài quỹ đạo của Mặt Trời không làm đổi tốc độ của nó?
2. Tìm khối lượng bên trong $\qty{16.4}{kpc}$ cho một đường cong phẳng ở $\qty{230}{km/s}$, từ đáp số của @ex:mwy-mass-sun.
3. Một thiên hà có $v = \qty{200}{km/s}$ ở điểm cuối, và các ngôi sao cùng khí của nó cho $\qty{100}{km/s}$ ở đó. Vật chất thường chiếm phần nào trong khối lượng bên trong bán kính đó?
4. Theo @eq:mwy-halo-density, quầng ở $\qty{4.1}{kpc}$ đặc hơn bao nhiêu lần so với ở $\qty{8.2}{kpc}$?
:::
