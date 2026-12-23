---
title: Thiên hà quay
source: content/A1-astronomy/10-milky-way/04-mwy-rotation.md
source_hash: 0e9899e8
translator: agent:m1ch08
reviewed_by: ""
---

Các hành tinh đi quanh Mặt Trời, được giữ bởi lực hút của nó. Các ngôi sao của đĩa chịu lực hút của toàn bộ thiên hà, chủ yếu hướng về tâm. Nếu chúng đứng yên, chúng sẽ rơi vào trong. Vậy Mặt Trời cũng phải đi quanh tâm, và đi nhanh. Làm sao đo được tốc độ của Mặt Trời, khi mọi thứ ta có thể dùng để so lại chuyển động cùng với nó?

## Tốc độ của Mặt Trời

Nguồn vô tuyến Sgr A* đánh dấu tâm Ngân Hà, và @sec:mwy-centre cho thấy vì sao. Các chuẩn tinh ở xa, ở rìa của vũ trụ nhìn thấy được, hoàn toàn không cho thấy chuyển động nào trên bầu trời. So với chúng, Sgr A* trôi dọc theo mặt phẳng Ngân Hà $6.411\ \mathrm{mas}$ mỗi năm [@reid2020]. Bản thân Sgr A* nằm yên ở tâm, nên sự trôi này là chuyển động của Mặt Trời, nhìn theo chiều ngược lại. Theo @eq:dst-tangential, ở khoảng cách $\qty{8.15}{kpc}$ mà Reid và Brunthaler dùng, sự trôi ứng với tốc độ
$$ v = 4.74\,\mu d = 4.74 \times 0.006411 \times 8150 = \qty{247.7}{km/s} , $$
với $\mu$ tính bằng giây cung mỗi năm và $d$ tính bằng parsec.

Mặt Trời cũng chuyển động một chút so với các ngôi sao quanh nó, khoảng $\qty{12}{km/s}$ theo chiều quay [@schoenrich2010]. Trừ phần đó đi, các ngôi sao gần Mặt Trời đi quanh tâm với tốc độ khoảng $\qty{235}{km/s}$. Đây là tốc độ tròn $v_0$ ở bán kính của Mặt Trời.

Gaia tìm ra cùng tốc độ đó theo một cách thứ hai. Một vật chuyển động trên đường tròn với tốc độ $v$ có gia tốc $v^2/R$ hướng vào tâm. Trong gần ba năm, Gaia thấy các chuẩn tinh ở xa dịch đi theo một kiểu mẫu mà gia tốc của hệ Mặt Trời tạo ra. Gia tốc là $\qty{2.32e-10}{m/s^2}$, hướng về một điểm gần tâm Ngân Hà [@gaia2021]. Với $R_0 = \qty{8.2}{kpc} = \qty{2.53e20}{m}$,
$$ v = \sqrt{a R_0} = \sqrt{\qty{2.32e-10}{m/s^2} \times \qty{2.53e20}{m}} = \qty{242}{km/s} , $$
gần với giá trị thứ nhất. Các phương pháp khác cho các giá trị từ 229 đến $\qty{238}{km/s}$ [@eilers2019; @blandhawthorn2016]. Trong chương này ta lấy $v_0 = \qty{230}{km/s}$ ở $R_0 = \qty{8.2}{kpc}$, gần với đường cong ở @fig:mwy-rotation-curve phía dưới.

::: example ex:mwy-sun-orbit (Năm của thiên hà)
Mặt Trời mất bao lâu để đi hết một vòng quanh tâm?

Quỹ đạo là một đường tròn bán kính $R_0 = \qty{8.2}{kpc} = \qty{2.53e17}{km}$. Với $v_0 = \qty{230}{km/s}$,
$$ T = \frac{2\pi R_0}{v_0} = \frac{2\pi \times \qty{2.53e17}{km}}{\qty{230}{km/s}} = \qty{6.9e15}{s} = \qty{2.2e8}{yr} . $$
Trong 4,6 tỉ năm kể từ khi hình thành, Mặt Trời đã đi khoảng 21 vòng.
:::

@fig:mwy-orbit cho thấy thiên hà nhìn từ trên xuống, cùng với quỹ đạo của Mặt Trời.

::: figure fig:mwy-orbit {fig=a1-10-orbit width=1 interactive=mwy-galaxy}
Hình phác thiên hà nhìn từ trên xuống, theo tỉ lệ: thanh, bốn nhánh xoắn ốc và một nhánh ngắn gần Mặt Trời. Các nhánh được vẽ thành những đường xoắn ốc đơn giản, không phải một bản đồ. Trong hình này đĩa quay theo chiều kim đồng hồ, và Mặt Trời đi một vòng trong khoảng 220 triệu năm. Trong bản động, bạn cho đồng hồ chạy và theo một ngôi sao ở bán kính khác, và các ngôi sao của một nhánh cuộn lại khi đĩa quay.
:::

## Bánh xe hay xoáy nước?

Có phải cả đĩa quay cùng một nhịp, như một bánh xe? Khi đó tốc độ sẽ tăng tỉ lệ với $R$, và một ngôi sao ở bán kính gấp đôi bán kính của Mặt Trời sẽ đi nhanh gấp đôi. Hay nó quay như các hành tinh quanh Mặt Trời, với phần lớn khối lượng ở tâm? Khi đó theo @eq:circular-speed tốc độ sẽ giảm theo $1/\sqrt{R}$. Để biết, ta cần tốc độ của đĩa ở các bán kính khác. Nhưng bụi che các ngôi sao của đĩa ở xa hơn vài kiloparsec. Ta cần một thứ phát ra tín hiệu xuyên qua được bụi và cho thấy tốc độ của nó. Khí của đĩa làm được cả hai điều.

## Vạch 21 cm

Phần lớn khí giữa các sao là hiđrô, và phần lớn nguyên tử của nó ở trạng thái thấp nhất. Electron và proton đều có spin, và mỗi hạt là một nam châm nhỏ xíu. Spin của chúng hoặc cùng chiều hoặc ngược chiều, và trạng thái có spin cùng chiều có năng lượng lớn hơn một chút, $\qty{5.87e-6}{eV}$. Khi một nguyên tử lật từ trạng thái này sang trạng thái kia, nó phát ra một photon có năng lượng đó, ở tần số $\qty{1420.406}{MHz}$ và bước sóng $\qty{21.1}{cm}$ [@gould1994]. Đây là **vạch 21 cm** của hiđrô. @fig:mwy-21cm cho thấy sự lật spin.

Một nguyên tử tự lật chỉ khoảng một lần trong 11 triệu năm [@gould1994]. Nhưng một đường ngắm xuyên qua đĩa đi qua nhiều nguyên tử đến mức vạch này mạnh. Hendrik van de Hulst tiên đoán nó năm 1944 [@vandehulst1945]. Harold Ewen và Edward Purcell lần đầu thấy nó ngày 25 tháng 3 năm 1951 [@ewen1951; @camras2021]. Lex Muller và Jan Oort thấy nó ở Hà Lan vài tuần sau đó [@muller1951]. Sóng vô tuyến 21 cm đi qua bụi như thể bụi không có ở đó, nên vạch này đến với ta từ toàn bộ đĩa.

::: figure fig:mwy-21cm {fig=a1-10-21cm width=1}
(a) Sự lật spin của hiđrô, không theo tỉ lệ. Khi spin của electron và proton cùng chiều, nguyên tử có năng lượng lớn hơn một chút so với khi chúng ngược chiều. Sự lật phát ra một photon $\qty{21}{cm}$. (b) Một phổ mô hình của vạch theo hướng $l = \qty{30}{°}$, cho khí đi theo một đường cong quay phẳng, với nhiều khí hơn trong các nhánh. Các đỉnh đến từ các nhánh trên đường ngắm và từ điểm tiếp tuyến. Vạch kết thúc gần $v_\mathrm{t}$.
:::

Khí chuyển động, nên vạch bị dịch đi theo @eq:spc-radial-velocity. Một kính thiên văn vô tuyến hướng dọc theo mặt phẳng nhận vạch từ mọi khối khí trên đường ngắm, mỗi đám mây ở vận tốc xuyên tâm riêng của nó. Phổ mô hình ở @fig:mwy-21cm(b) có vài đỉnh. Một số đỉnh đến từ các nhánh mà đường ngắm cắt qua, nơi khí đặc. Đỉnh cuối cùng đến từ gần điểm tiếp tuyến, nơi nhiều khí có vận tốc gần như nhau.

## Các điểm tiếp tuyến

Đỉnh nào thuộc về bán kính nào? @fig:mwy-tangent cho thấy hình học. Ta nhìn dọc theo mặt phẳng ở kinh độ thiên hà $l$, góc tính từ hướng tới tâm. Khí ở bán kính $R$ chuyển động trên đường tròn với tốc độ $v_\mathrm{c}(R)$. Ta lấy các tốc độ so với các ngôi sao quanh Mặt Trời, vốn đi quanh tâm với tốc độ $v_0$.

::: figure fig:mwy-tangent {fig=a1-10-tangent width=0.8}
Hình học của điểm tiếp tuyến, theo tỉ lệ với $l = \qty{30}{°}$. Đường ngắm từ Mặt Trời S đi qua điểm P ở bán kính $R$, nơi khí chuyển động vuông góc với CP, hợp với đường ngắm một góc $\alpha$. Tại điểm tiếp tuyến T, ở $R = R_0 \sin l$, khí chuyển động dọc theo đường ngắm, và vận tốc xuyên tâm của nó lớn nhất trên đường ngắm đó.
:::

::: derivation der:mwy-radial-velocity (Vận tốc xuyên tâm của khí)
Cho đường ngắm ở kinh độ $l$ cắt đường tròn bán kính $R$ tại điểm P. Vận tốc của khí tại P vuông góc với bán kính CP, và vận tốc của Mặt Trời vuông góc với bán kính CS. Gọi $\alpha$ là góc giữa đường ngắm và vận tốc tại P. Thành phần của $v_\mathrm{c}(R)$ dọc theo đường ngắm là $v_\mathrm{c}(R)\cos\alpha$, và thành phần của Mặt Trời là $v_0 \sin l$. Khoảng cách từ C đến đường ngắm là $R_0 \sin l$, và cũng là $R \cos\alpha$, nên $\cos\alpha = R_0 \sin l / R$. Vận tốc xuyên tâm là hiệu của chúng:
$$ v_\mathrm{r} = v_\mathrm{c}(R)\,\frac{R_0 \sin l}{R} - v_0 \sin l = R_0 \sin l \left( \frac{v_\mathrm{c}(R)}{R} - \frac{v_0}{R_0} \right) . $$ {#eq:mwy-radial-velocity}
:::

Với $l$ giữa $0°$ và $90°$, đường ngắm đi qua bên trong quỹ đạo của Mặt Trời. Khí ở phía trong đi hết một vòng trong thời gian ngắn hơn, nên $v_\mathrm{c}/R$ tăng dần vào trong, và $v_\mathrm{r}$ lớn nhất ở chỗ $R$ nhỏ nhất. Đó là điểm tiếp tuyến, nơi đường ngắm vừa chạm một đường tròn, ở $R = R_0 \sin l$. Tại đó khí chuyển động thẳng dọc theo đường ngắm, và @eq:mwy-radial-velocity cho
$$ v_\mathrm{c}(R_0 \sin l) = v_\mathrm{t} + v_0 \sin l , $$ {#eq:mwy-tangent}
trong đó $v_\mathrm{t}$ là vận tốc xuyên tâm lớn nhất trong phổ, ở mép cao của vạch. Mỗi kinh độ cho một điểm của đường cong. Điều này cũng đúng giữa $270°$ và $360°$, với các dấu đảo ngược.

::: example ex:mwy-tangent (Một điểm của đường cong)
Theo hướng $l = 30°$, vạch 21 cm kết thúc ở $v_\mathrm{t} = \qty{112}{km/s}$ [@mccluregriffiths2016]. Tìm bán kính của điểm tiếp tuyến và tốc độ tròn ở đó.

Điểm tiếp tuyến ở $R = R_0 \sin l = \qty{8.2}{kpc} \times 0.5 = \qty{4.1}{kpc}$. Theo @eq:mwy-tangent,
$$ v_\mathrm{c} = \qty{112}{km/s} + \qty{230}{km/s} \times 0.5 = \qty{227}{km/s} . $$
Ở nửa bán kính của Mặt Trời, khí đi quanh tâm với tốc độ gần bằng tốc độ của Mặt Trời.
:::

## Đường cong quay

Tốc độ theo bán kính là **đường cong quay**. @fig:mwy-rotation-curve cho thấy nó. Bên trong quỹ đạo của Mặt Trời, nó đến từ các điểm tiếp tuyến, và bên ngoài thì từ chuyển động của khoảng 23 000 sao khổng lồ đỏ mà Gaia và cuộc khảo sát APOGEE đã đo [@eilers2019]. Cả hai phỏng đoán đều không đúng. Từ 5 kpc đến 25 kpc, tốc độ chỉ giảm từ khoảng 230 xuống khoảng $\qty{200}{km/s}$, tức $\qty{1.7}{km/s}$ cho mỗi kiloparsec [@eilers2019]. Đường cong gần như phẳng.

::: figure fig:mwy-rotation-curve {fig=a1-10-rotation-curve width=1}
Đường cong quay của Ngân Hà. Chấm xám: tốc độ tròn tại các điểm tiếp tuyến của vạch 21 cm, từ $l = \qty{19}{°}$ đến $\qty{67}{°}$ [@mccluregriffiths2016], với $R_0 = \qty{8.2}{kpc}$ và $v_0 = \qty{230}{km/s}$. Chấm đen: tốc độ từ các sao khổng lồ đỏ của Gaia và APOGEE, cùng sai số của chúng [@eilers2019]. Nét đứt: tốc độ nếu toàn bộ khối lượng nằm bên trong quỹ đạo của Mặt Trời, theo @eq:circular-speed. Ở $\qty{25}{kpc}$, tốc độ đo được gấp 1,5 lần tốc độ đó, nên khối lượng bên trong $\qty{25}{kpc}$ gấp 2,3 lần khối lượng bên trong quỹ đạo của Mặt Trời.
:::

Một đường cong phẳng nghĩa là đĩa không quay như một bánh xe. Một ngôi sao ở bán kính gấp đôi bán kính của Mặt Trời đi với cùng tốc độ trên một đường dài gấp đôi. Vì thế nó cần thời gian gấp đôi để đi hết một vòng. Đĩa phía trong vượt vòng đĩa phía ngoài, và các nhánh cuộn lại rồi được tạo lại. Nhưng đường cong cũng không giảm như đường cong của các hành tinh. Nếu phần lớn khối lượng nằm ở tâm, tốc độ ở 25 kpc sẽ bằng $\sqrt{8.2/25} = 0.57$ lần tốc độ ở chỗ Mặt Trời. Tức là khoảng $\qty{130}{km/s}$, chứ không phải $\qty{200}{km/s}$ như đo được. Đường cong phẳng cho biết khối lượng tiếp tục tăng theo bán kính, vượt xa các ngôi sao mà ta thấy. @sec:mwy-dark-matter sẽ cân khối lượng đó.

::: check chk:mwy-rotation
1. Vì sao vạch 21 cm đến được với ta từ phía bên kia của đĩa, còn ánh sáng nhìn thấy thì không?
2. Tìm chu kì của một ngôi sao trên đường tròn bán kính 16,4 kpc với tốc độ 230 km/s, và so với chu kì của Mặt Trời.
3. Theo hướng $l = 60°$, vạch kết thúc ở $v_\mathrm{t} = \qty{40}{km/s}$. Tìm bán kính của điểm tiếp tuyến và $v_\mathrm{c}$ ở đó.
4. Một thiên hà quay như một bánh xe. Chu kì của một ngôi sao phụ thuộc vào bán kính của nó thế nào?
:::
