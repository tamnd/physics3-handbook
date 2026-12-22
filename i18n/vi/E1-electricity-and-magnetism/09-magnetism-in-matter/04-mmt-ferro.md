---
title: Sắt từ
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/04-mmt-ferro.md
source_hash: "9af18877"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy lấy một nam châm vuốt vài lần lên một cây kim khâu bằng thép, luôn theo cùng một chiều. Bây giờ cây kim hút được một cái ghim, và nó vẫn hút được sau khi bạn đã cất nam châm đi. Một cây kim bằng đồng thì không. Sắt, niken, coban và một vài hợp kim và ôxit thuộc một loại riêng. Chỉ cần từ trường cỡ một phần nghìn tesla của một cuộn dây nhỏ, độ từ hóa của chúng đã gần bằng giá trị khi mọi nguyên tử xếp thẳng hàng, và một số chất giữ lại độ từ hóa đó khi ngắt dòng điện trong cuộn dây. Phản ứng này là **tính sắt từ**. Mục này giải thích nguồn gốc của nó, vì sao nó phụ thuộc vào những gì vật liệu đã trải qua, và các kĩ sư dùng nó như thế nào.

## Các nguyên tử lân cận xếp thẳng hàng

Trong một chất sắt từ, mômen của các nguyên tử lân cận xếp thẳng hàng với nhau ngay cả khi không có từ trường. Có phải từ trường của một nguyên tử làm quay nguyên tử bên cạnh không? Một ước lượng cho thấy là không.

::: estimate est:mmt-neighbour (Năng lượng từ của hai nguyên tử sắt lân cận)
Hai nguyên tử sắt trong kim loại cách nhau $r = \qty{0.248}{nm}$, và mỗi nguyên tử có mômen $m = 2{,}2\,\mu_\mathrm{B}$ (@est:mmt-iron-atom). Trên trục của một nguyên tử, @eq:mmt-dipole-axis cho từ trường $\mu_0 m/(2\pi r^3)$, và năng lượng của mômen kia dọc theo từ trường đó là
$$ U = \frac{\mu_0 m^2}{2\pi r^3} = \qty{5.5e-24}{J} . $$
Chia cho $k_\mathrm{B}$, giá trị này là $\qty{0.4}{K}$. Vậy chỉ cần nhiệt độ cao hơn một phần nhỏ của một kelvin, chuyển động nhiệt đã đủ làm các mômen quay ngẫu nhiên.
:::

Nhưng các mômen của sắt vẫn thẳng hàng cho đến $\qty{1043}{K}$. Vậy lực làm chúng thẳng hàng không phải là lực từ. Đó là một hiệu ứng lượng tử, gọi là tương tác trao đổi. Nó sinh ra từ lực đẩy tĩnh điện giữa các electron và từ quy tắc rằng hai electron không thể ở cùng một trạng thái. Năng lượng của nó lớn hơn năng lượng từ trong ước lượng trên hàng nghìn lần. Tập Q1 Vật lí hiện đại sẽ trình bày nó. Ở đây ta coi nó là đã biết: dưới một nhiệt độ phụ thuộc vào vật liệu, các mômen của một chất sắt từ tự xếp thẳng hàng.

::: definition def:mmt-curie-temperature (Nhiệt độ Curie)
**Nhiệt độ Curie** $T_\mathrm{C}$ của một chất sắt từ là nhiệt độ mà trên đó các mômen của nó không còn tự xếp thẳng hàng. Trên $T_\mathrm{C}$ vật liệu là thuận từ.
:::

Bảng cho các giá trị đo được [@kittel2005]. [Gadolini]{.idx key="gadolini"} có nhiệt độ Curie gần nhiệt độ phòng: vào một ngày lạnh nó là chất sắt từ, và vào một ngày ấm thì không. Curie đã thấy rằng sắt mất từ tính mạnh của nó trên một nhiệt độ xác định (@xp:mmt-curie); với sắt nhiệt độ đó là 770 °C, khi kim loại phát sáng. @fig:mmt-curie-temp cho thấy độ từ hóa bão hòa giảm về không tại $T_\mathrm{C}$ như thế nào.

| Vật liệu | $T_\mathrm{C}$ (K) |
| --- | --- |
| coban | 1388 |
| sắt | 1043 |
| niken | 627 |
| gadolini | 292 |

::: figure fig:mmt-curie-temp {fig=e1-09-curie-temp width=1 interactive=curie-temp}
(a) Độ từ hóa bão hòa, tính theo phần của giá trị ở nhiệt độ không, theo $T/T_\mathrm{C}$, trong mô hình đơn giản nhất của một chất sắt từ, mô hình trường trung bình. Lúc đầu nó giảm chậm, rồi giảm dốc, và bằng không tại $T_\mathrm{C}$ và trên đó. (b) Bốn vật liệu của bảng trên cùng một trục nhiệt độ, có đánh dấu nhiệt độ phòng. Đường cong là một mô hình, không phải một phép đo.
:::

## Các đômen

Nếu mọi mômen của một mẩu sắt đều thẳng hàng, thì mọi mẩu sắt sẽ là một nam châm mạnh. Nhưng một cây đinh lấy từ trong hộp ra không hút được các cây đinh khác. Một vật bị từ hóa theo một hướng có từ trường mạnh ở bên ngoài, và từ trường này chứa năng lượng. Một vật có năng lượng nhỏ hơn nếu nó chia thành các **đômen từ**: những vùng, mỗi vùng bị từ hóa đến bão hòa, nhưng theo các hướng khác nhau, sao cho từ trường bên ngoài của chúng gần như triệt tiêu nhau (@fig:mmt-domains). Giữa hai đômen có một vách mỏng, dày cỡ vài chục nanômét trong sắt, trong đó các mômen quay từ hướng này sang hướng kia. Một đômen thường rộng từ vài micrômét đến một milimét, nên nó chứa hàng tỉ nguyên tử.

::: figure fig:mmt-domains {fig=e1-09-domains width=1 interactive=domains}
Một tinh thể sắt trong một từ trường $\mathbf{H}$ tăng dần từ trái sang phải. (a) Không có từ trường: bốn đômen bị từ hóa theo một đường khép kín, và gần như không có từ trường bên ngoài. (b) Một từ trường yếu hướng sang phải: các vách dịch chuyển: đômen cùng hướng với từ trường lớn lên, và đômen ngược hướng với nó co lại. (c) Một từ trường mạnh: một đômen chiếm cả tinh thể, và độ từ hóa của nó quay theo hướng từ trường. Độ từ hóa của tinh thể, tổng theo các đômen của nó, tăng từ (a) đến (c).
:::

Trong một từ trường, các đômen cùng hướng với từ trường lớn lên và các đômen khác co lại: các vách của chúng dịch chuyển. Trong một từ trường yếu, các vách dịch chuyển trở lại khi bỏ từ trường. Trong một từ trường mạnh hơn, một vách nhảy qua các khuyết tật trong tinh thể và ở lại đó. Khi đó sắt giữ lại một phần độ từ hóa khi bỏ từ trường, như cây kim ở trên. Trong các từ trường mạnh nhất, độ từ hóa của các đômen cuối cùng quay theo hướng từ trường, và sắt bị bão hòa.

## Từ trễ

Một mẫu sắt trong một cuộn dây, với $H$ được đặt bởi dòng điện (@ex:mmt-iron-rod), cho thấy kết quả của sự dịch chuyển các [vách đômen]{.idx}. @fig:mmt-hysteresis là đồ thị của $B$ trong sắt theo $H$.

Bắt đầu với sắt chưa bị từ hóa, tại gốc tọa độ. Khi $H$ tăng, $B$ tăng, lúc đầu chậm, rồi dốc, rồi lại chậm khi sắt bão hòa. Đây là [đường cong từ hóa ban đầu]{.idx}. Bây giờ giảm $H$. $B$ không quay lại theo cùng đường cong: tại $H = 0$ sắt giữ lại cảm ứng từ $B_\mathrm{r}$. Để $B$ bằng không, $H$ phải đổi chiều đến $-H_\mathrm{c}$. Đi tiếp đến bão hòa âm rồi quay lại, và $B$ đi theo một chu trình khép kín. Trạng thái của sắt phụ thuộc vào những gì nó đã trải qua, không chỉ vào $H$ hiện tại. Đây là **từ trễ**.

::: definition def:mmt-remanence (Cảm ứng từ dư và lực kháng từ)
Trên chu trình của $B$ theo $H$, **cảm ứng từ dư** $B_\mathrm{r}$ là giá trị của $B$ tại $H = 0$ sau khi bão hòa. **Lực kháng từ** $H_\mathrm{c}$ là độ lớn của $H$ ngược chiều đưa $B$ về không.
:::

::: figure fig:mmt-hysteresis {fig=e1-09-hysteresis width=1}
Chu trình từ trễ của $B$ theo $H$ cho một mô hình sắt non. Đường cong từ hóa ban đầu (nét đứt) bắt đầu tại gốc tọa độ. Chu trình cắt trục $B$ tại $\pm B_\mathrm{r}$, cảm ứng từ dư, và cắt trục $H$ tại $\pm H_\mathrm{c}$, lực kháng từ. Các mũi tên cho thấy chiều đi của chu trình. Chu trình là một mô hình, vẽ để chỉ ra các phần của nó, không phải một phép đo.
:::

@fig:mmt-loop-domains theo dõi các đômen dọc theo nửa đi xuống của chu trình. Khi bão hòa (1) một đômen chiếm cả tinh thể. Tại $H = 0$ (2) các đômen theo những hướng khác quay lại, nhưng các vách bị kẹt ở các khuyết tật, nên các đômen theo hướng của từ trường cũ vẫn lớn nhất: đó là cảm ứng từ dư. Tại $-H_\mathrm{c}$ (3) từ trường ngược đã đẩy các vách đủ xa để các đômen triệt tiêu nhau và $B$ bằng không. Khi bão hòa âm (4) một đômen chỉ theo chiều ngược lại. Trên nửa đi lên của chu trình, mọi việc diễn ra như vậy với các mũi tên đảo chiều.

::: figure fig:mmt-loop-domains {fig=e1-09-loop-domains width=1}
Các đômen tại bốn điểm trên nửa đi xuống của chu trình từ trễ. (1) Bão hòa dương: một đômen theo từ trường. (2) Cảm ứng từ dư, tại $H = 0$: đômen theo từ trường cũ vẫn lớn nhất. (3) Lực kháng từ $-H_\mathrm{c}$: các đômen triệt tiêu nhau và $B = 0$. (4) Bão hòa âm: một đômen ngược với từ trường cũ. Các hình vẽ minh họa ý tưởng, không phải một mô phỏng các vách.
:::


Vậy $\mu_r = B/(\mu_0 H)$ không phải là một hằng số đối với sắt. Dọc theo đường cong ban đầu nó bắt đầu ở vài trăm, tăng đến vài nghìn ở chỗ đường cong dốc, và giảm về 1 khi bão hòa. Giá trị $\mu_r = 1000$ của @ex:mmt-iron-rod là một giá trị điển hình trên phần dốc.

Đi hết một vòng chu trình tốn năng lượng. Với định luật cảm ứng của Chương 10, ta thấy rằng cuộn dây thực hiện công $H\,\mathrm{d}B$ lên mỗi đơn vị thể tích của lõi khi $B$ thay đổi một lượng $\mathrm{d}B$. Theo cả một vòng tổng đó là
$$ \frac{W}{V} = \oint H\,\mathrm{d}B , $$ {#eq:mmt-loop-loss}
tức là diện tích của chu trình. Năng lượng này biến thành [nhiệt]{.idx key="từ trễ!tổn hao năng lượng"} trong lõi, một lần mỗi chu kì.

::: estimate est:mmt-transformer-loss (Tổn hao trong lõi một máy biến áp)
Một [lõi máy biến áp]{.idx key="máy biến áp!lõi"} bằng [thép kĩ thuật điện]{.idx} đi hết chu trình của nó 50 lần mỗi giây, đến $B = \pm\qty{1.5}{T}$. Lấy một chu trình rộng cỡ $2H_\mathrm{c}$, với $H_\mathrm{c} = \qty{50}{A/m}$. Diện tích của nó cỡ $2H_\mathrm{c} \times 2B = \qty{300}{J/m^3}$. Với 50 chu kì mỗi giây, một lõi thể tích $\qty{1e-3}{m^3}$, cỡ $\qty{8}{kg}$, khi đó tổn hao cỡ
$$ P = \qty{50}{Hz} \times \qty{300}{J/m^3} \times \qty{1e-3}{m^3} = \qty{15}{W} . $$
:::

Đó là lí do thép của lõi máy biến áp được chế tạo để có chu trình hẹp. Ước lượng trên là một cận trên cho một chu trình có độ rộng đó, vì một chu trình thật không phải là một hình chữ nhật.

## Vật liệu từ mềm và từ cứng

Độ rộng của chu trình chia các chất sắt từ thành hai loại (@fig:mmt-soft-hard). Một vật liệu từ mềm có chu trình hẹp, với lực kháng từ dưới khoảng $\qty{100}{A/m}$: một dòng điện nhỏ làm đảo độ từ hóa của nó, và nó tổn hao ít năng lượng mỗi chu kì. Sắt non và thép kĩ thuật điện được dùng làm lõi của máy biến áp, động cơ và nam châm điện. Một vật liệu từ cứng có chu trình rộng, với lực kháng từ từ $\qty{1e5}{A/m}$ trở lên: nó giữ độ từ hóa chống lại một từ trường ngược lớn. [Vật liệu từ cứng]{.idx key="vật liệu từ!cứng"} được dùng làm [nam châm vĩnh cửu]{.idx}. Trong loại tốt nhất, NdFeB, lực kháng từ cỡ $\qty{1e6}{A/m}$ [@coey2010].

::: figure fig:mmt-soft-hard {fig=e1-09-soft-hard width=1}
Các chu trình mô hình của một vật liệu từ mềm và một vật liệu từ cứng, vẽ $\mu_0 M$ theo $H$ trên cùng hệ trục. (a) Chu trình mềm hẹp đến mức ở thang này trông như một đường cong; lực kháng từ của nó nhỏ hơn của chu trình cứng mười nghìn lần. (b) Cùng chu trình mềm đó, với trục $H$ giãn ra một nghìn lần. Các chu trình là mô hình, không phải phép đo.
:::

## Nam châm vĩnh cửu

Một nam châm vĩnh cửu làm việc trên phần chu trình của nó giữa $H = 0$ và $H = -H_\mathrm{c}$. @fig:mmt-bhm cho thấy lí do: bên trong một nam châm không có dòng điện tự do, $\mathbf{H}$ ngược hướng với $\mathbf{M}$. Nam châm càng ngắn theo hướng từ hóa thì $H$ ngược này càng lớn. Một đĩa mỏng bằng [vật liệu từ mềm]{.idx key="vật liệu từ!mềm"} sẽ mất ngay độ từ hóa do từ trường ngược của chính nó. Một vật liệu từ cứng giữ được nó.

::: example ex:mmt-reverse-field (Từ trường ngược trong một nam châm đĩa)
Đĩa NdFeB của @ex:mmt-ndfeb có $M = \qty{1.02e6}{A/m}$. Bề dày $h$ của nó bằng nửa đường kính, nên từ trường ngược của nó lớn hơn trong nam châm của @fig:mmt-bhm. Tìm $H$ tại tâm của nó, và so sánh với lực kháng từ.

*Lời giải.* Dòng điện liên kết là dòng điện của một ống dây ngắn bán kính $a = d/2$ và chiều dài $h$, với dòng điện trên một đơn vị chiều dài bằng $M$. Tại tâm của một ống dây như vậy (@sec:bsv-biot-savart), $B = \mu_0 M\,(h/2)/\sqrt{(h/2)^2 + a^2} = 0{,}447\,\mu_0 M$. Khi đó @eq:mmt-h-field cho
$$ H = \frac{B}{\mu_0} - M = -0.553\,M = \qty{-5.6e5}{A/m} . $$
Lực kháng từ của NdFeB cỡ $\qty{1e6}{A/m}$, lớn gấp khoảng hai lần, nên nam châm giữ được độ từ hóa. Một đĩa sắt non, với $H_\mathrm{c}$ cỡ $\qty{100}{A/m}$, thì không thể.
:::

Từ trường có ích mà một nam châm tạo ra ở bên ngoài, tính theo thể tích của nó, lớn nhất tại một điểm của phần chu trình này, nơi tích $BH$ lớn nhất. Giá trị cực đại $(BH)_\mathrm{max}$ này là [chỉ số chất lượng]{.idx sub="của vật liệu làm nam châm"} của một vật liệu làm nam châm. Với NdFeB nó lên đến cỡ $\qty{4e5}{J/m^3}$, gấp hàng trăm lần giá trị của các nam châm thép năm 1900 [@coey2010].

## Mạch từ

Một nam châm điện, một máy biến áp và đầu từ của máy ghi băng đều dẫn từ trường theo một đường khép kín bằng sắt, thường có một khe không khí ngắn. Đó là một [mạch từ]{.idx}.

::: derivation der:mmt-circuit (Từ trường trong một vòng xuyến có khe)
Một vòng xuyến sắt có chiều dài trung bình $\ell$ và độ từ thẩm tỉ đối $\mu_r$ có một khe mỏng rộng $g$ và một cuộn dây $N$ vòng với dòng điện $I$ (@fig:mmt-circuit). Các đường sức của $\mathbf{B}$ không có đầu mút (@eq:bsv-gauss-b), và sắt dẫn chúng đi quanh vòng xuyến, nên cùng một $B$ đi qua mỗi mặt cắt của vòng xuyến và của khe, miễn là khe mỏng so với bề rộng của vòng xuyến. Trong sắt $H_\mathrm{iron} = B/(\mu_0\mu_r)$; trong khe $H_\mathrm{gap} = B/\mu_0$. Định luật Ampère cho $\mathbf{H}$, @eq:mmt-ampere-h, quanh vòng xuyến cho
$$ H_\mathrm{iron}\,\ell + H_\mathrm{gap}\,g = NI , $$
nên
$$ B = \frac{\mu_0 N I}{\ell/\mu_r + g} . $$ {#eq:mmt-circuit}
:::

::: figure fig:mmt-circuit {fig=e1-09-circuit width=1}
(a) Một vòng xuyến sắt với một cuộn dây $N$ vòng và một khe mỏng rộng $g$. Đường nét đứt có chiều dài trung bình $\ell$ chạy quanh vòng xuyến và qua khe. (b) Từ trường $B$ trong khe theo $g$, từ @eq:mmt-circuit, cho vòng xuyến của @ex:mmt-gap. Một khe $\qty{0.15}{mm}$, bằng chiều dài $\ell/\mu_r$, làm từ trường giảm một nửa.
:::

::: example ex:mmt-gap (Một nam châm điện có khe)
Vòng xuyến có $\ell = \qty{0.30}{m}$ và $\mu_r = 2000$, và một cuộn dây $N = 400$ vòng với $I = \qty{0.50}{A}$. Tìm $B$ khi không có khe và khi có khe $g = \qty{2.0}{mm}$.

*Ước lượng.* Khi không có khe, sắt nhân từ trường $\mu_0 N I/\ell$, cỡ $\qty{8e-4}{T}$, lên 2000 lần, thành cỡ $\qty{1.7}{T}$. Một khe $\qty{2}{mm}$ cản trở từ trường ngang với $2000 \times \qty{2}{mm} = \qty{4}{m}$ sắt, dài hơn vòng xuyến rất nhiều.

*Lời giải.* $NI = \qty{200}{A}$ và $\ell/\mu_r = \qty{1.5e-4}{m}$. Khi không có khe, @eq:mmt-circuit cho
$$ B = \frac{\mu_0 N I \mu_r}{\ell} = \qty{1.68}{T} . $$
Khi có khe, mẫu số là $\qty{1.5e-4}{m} + \qty{2.0e-3}{m} = \qty{2.15e-3}{m}$, và
$$ B = \frac{\mu_0 N I}{\ell/\mu_r + g} = \qty{0.117}{T} . $$

*Kiểm tra.* Khi có khe, $H_\mathrm{gap}\,g = Bg/\mu_0 = \qty{186}{A}$, bằng 93 % của $NI$. Gần như toàn bộ dòng điện được dùng cho khe. Khi không có khe, $\qty{1.68}{T}$ gần với độ bão hòa của sắt, $\qty{2.15}{T}$, nên trong một vòng xuyến thật $\mu_r$ ở đó sẽ nhỏ hơn và $B$ cũng vậy.
:::

Khe quyết định từ trường. Đó là lí do khe của một nam châm điện được giữ ngắn nhất mà công việc cho phép, và vì sao lõi máy biến áp hoàn toàn không có khe.

::: check chk:mmt-ferro
1. Niken là thuận từ trên nhiệt độ nào?
2. Một vòng xuyến sắt đã bị từ hóa đến bão hòa, rồi dòng điện trong cuộn dây của nó bị tắt. $B$ trong sắt có bằng không không? Nếu không, làm thế nào để nó bằng không?
3. Một vòng xuyến sắt có $\ell/\mu_r = \qty{0.10}{mm}$. Khe nào làm từ trường giảm một nửa so với khi vòng xuyến không có khe?
4. Vì sao một nam châm vĩnh cửu được làm bằng vật liệu từ cứng, mà không phải từ mềm?
:::
