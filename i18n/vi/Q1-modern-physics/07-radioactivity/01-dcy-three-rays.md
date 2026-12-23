---
title: Alpha, beta và gamma
source: content/Q1-modern-physics/07-radioactivity/01-dcy-three-rays.md
source_hash: "b8d9b3d4"
translator: agent
reviewed_by: ""
---

Chiếc báo khói trên trần nhà chứa một hạt americi nhỏ xíu, và chỉ một tờ giấy là đủ chặn mọi tia của nó. Tia của những nguồn khác xuyên qua được bàn tay, hay qua cả một viên gạch. Chương 1 đã kể urani, radi và poloni được tìm ra như thế nào, và Rutherford đã phân loại tia của chúng ra sao (@sec:cri-new-rays). Mục này hỏi ba loại tia ấy thực chất là gì. Ta phân loại chúng theo quãng đường chúng đi được và theo cách nam châm làm chúng lệch. Sau đó ta viết mỗi phân rã thành một phương trình cân đối điện tích và số nucleon.

## Chúng đi được bao xa

Trước hết, các tia của một nguồn được phân biệt nhờ thứ chặn được chúng, @fig:dcy-ranges. **Tia alpha** có năng lượng vài MeV dừng lại sau khoảng $\qty{4}{cm}$ không khí. Một tờ giấy chặn được chúng, lớp da chết ngoài cùng cũng vậy. **Tia beta** cỡ $\qty{1}{MeV}$ xuyên qua giấy và đi được vài mét trong không khí, còn vài milimét nhôm thì chặn được chúng. **Tia gamma** hoàn toàn không có quãng chạy xác định. Mỗi lớp vật chất lấy đi cùng một tỉ lệ trong số tia gamma tới nó, bất kể các lớp phía trước đã làm gì.

Vì thế tia gamma giảm theo hàm mũ. Mỗi lớp mỏng $\mathrm{d}x$ lấy đi phần $\mu\,\mathrm{d}x$ của số tia tới được nó, nên $\mathrm{d}I/\mathrm{d}x = -\mu I$ và

$$
I(x) = I_0 e^{-\mu x}.
$$ {#eq:dcy-attenuation}

**Hệ số suy giảm** $\mu$ phụ thuộc vào vật liệu và năng lượng của tia. Với tia gamma của coban 60, cỡ $\qty{1.25}{MeV}$, NIST cho $\mu/\rho = \qty{0.05876}{cm^2/g}$ đối với chì [@hubbell2004]. Với $\rho = \qty{11.35}{g/cm^3}$, ta có $\mu = \qty{0.6669}{cm^{-1}}$. Khi đó một lớp chì dày $\ln 2/\mu = \qty{1.04}{cm}$ làm số tia giảm một nửa. Cũng định luật ấy, với thời gian thay cho bề dày, là chủ đề của Mục 2.

::: figure fig:dcy-ranges {fig=q1-07-ranges width=1}
Thứ chặn được ba loại tia, sơ đồ không theo tỉ lệ. Một tờ giấy chặn tia alpha vài MeV, và vài milimét nhôm chặn tia beta cỡ $\qty{1}{MeV}$. Chì làm tia gamma yếu đi cùng một hệ số sau mỗi xentimét, và không bao giờ chặn được hết chúng.
:::

::: example ex:dcy-lead-shield (Tấm chắn chì cho coban 60)
Tường chì phải dày bao nhiêu để chỉ cho 1 phần trăm tia gamma của coban 60 đi qua? Lấy $\mu = \qty{0.6669}{cm^{-1}}$.

Theo @eq:dcy-attenuation, $I/I_0 = 0{,}01$ khi $\mu x = \ln 100 = 4{,}605$, nên $x = 4{,}605/(\qty{0.6669}{cm^{-1}}) = \qty{6.91}{cm}$. Mỗi $\qty{6.91}{cm}$ thêm vào lại làm số tia giảm thêm 100 lần. Định luật này đúng với chùm hẹp, trong đó tia nào bị tán xạ thì rời khỏi chùm. Sau bức tường dày, chùm rộng nhận lại một phần tia tán xạ, nên tường thật được làm dày hơn một chút.
:::

## Nam châm làm chúng lệch ra sao

Từ trường cho biết điện tích và động lượng của tia. Điện tích $q$ có động lượng $p$ vuông góc với từ trường $B$ chuyển động trên đường tròn bán kính $r = p/(|q|B)$, @eq:mag-radius. Tia beta bị lệch mạnh, cùng chiều với tia âm cực, và Chương 1 đã nêu rằng chúng có cùng tỉ số điện tích trên khối lượng với tia âm cực. Chúng là các electron nhanh. Tia gamma hoàn toàn không bị lệch, nên chúng không mang điện. Tia alpha chỉ bị lệch trong từ trường mạnh, và lệch theo chiều ngược lại. Năm 1903, Rutherford làm lệch chúng bằng từ trường và điện trường mạnh [@rutherford1903]. Ông thấy chúng mang điện tích dương, với tỉ số điện tích trên khối lượng gần bằng tỉ số của ion hiđrô. Tỉ số này nhỏ hơn tỉ số của electron hàng nghìn lần. Vậy tia alpha là các nguyên tử mang điện, không phải electron.

::: example ex:dcy-two-radii (Hạt alpha và hạt beta trong cùng một từ trường)
Một hạt alpha $\qty{5.0}{MeV}$ và một electron $\qty{1.0}{MeV}$ bay vuông góc qua từ trường $\qty{0.10}{T}$. Tìm bán kính quỹ đạo của từng hạt. Lấy $m_\alpha c^2 = \qty{3727.38}{MeV}$ và $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$.

Theo @eq:fst-pc-from-k, $pc = \sqrt{K^2 + 2Kmc^2}$. Với hạt alpha, $pc = \sqrt{25 + 2 \times 5{,}0 \times 3727{,}38}\ \mathrm{MeV} = \qty{193.1}{MeV}$. Với $q = 2e$, bán kính là $r = pc/(2ecB) = \qty{193.1e6}{V}/(2 \times \qty{2.998e8}{m/s} \times \qty{0.10}{T}) = \qty{3.22}{m}$. Với electron, $pc = \sqrt{1 + 2 \times 0{,}511}\ \mathrm{MeV} = \qty{1.422}{MeV}$, và với $q = e$ bán kính là $\qty{4.74}{cm}$. Electron đi trên đường tròn nhỏ hơn 68 lần. Hạt alpha có năng lượng gấp năm lần, nhưng động lượng gấp 136 lần.
:::

@fig:dcy-bending vẽ cả hai quỹ đạo theo đúng tỉ lệ. Trên quãng $\qty{20}{cm}$, quỹ đạo của hạt alpha chỉ lệch khỏi đường thẳng $\qty{6}{mm}$. Hình phác @fig:cri-three-rays ở Chương 1 vẽ nó cong hơn nhiều để thấy rõ chiều lệch.

::: figure fig:dcy-bending {fig=q1-07-bending width=1}
Hạt alpha $\qty{5.0}{MeV}$, electron $\qty{1.0}{MeV}$ và tia gamma trong từ trường $\qty{0.10}{T}$ hướng vào trong trang, vẽ theo đúng tỉ lệ. Các bán kính là $\qty{3.22}{m}$ và $\qty{4.74}{cm}$, theo @ex:dcy-two-radii.
:::

## Hạt alpha là heli

Điện tích $2e$ với khối lượng của nguyên tử heli phù hợp với tỉ số của Rutherford. Nhưng điện tích $e$ với khối lượng của phân tử hiđrô cũng phù hợp. Năm 1908, Rutherford và Geiger đếm từng hạt alpha của radi và đo tổng điện tích mà chúng mang theo [@rutherford1908]. Mỗi hạt mang $2e$, nên có khối lượng cỡ bốn nguyên tử hiđrô. Phép thử năm 1909 thì trực tiếp: gom các hạt alpha vào một khoảng chân không rồi nhìn ánh sáng của chất khí mà chúng để lại ở đó.

::: experiment xp:dcy-royds (Rutherford và Royds bắt các hạt alpha, 1909)
Rutherford và Thomas Royds lấy khí phóng xạ của khoảng $\qty{140}{mg}$ radi, chất khí ngày nay gọi là radon [@rutherford1909]. Họ cho khí này vào ống thuỷ tinh mảnh A dài khoảng $\qty{1.5}{cm}$. Thành ống dày chưa tới $\qty{0.01}{mm}$, có khả năng hãm tương đương khoảng $\qty{2}{cm}$ không khí. Các hạt alpha của khí phóng xạ và của các sản phẩm của nó, với quãng chạy trong không khí là 4,3; 4,8 và $\qty{7}{cm}$, đi xuyên qua thành ống. Heli vốn có sẵn trong khí thì không qua được. Một ống rộng hơn là T, dài $\qty{7.5}{cm}$ và rộng $\qty{1.5}{cm}$, bao kín A từ bên ngoài và được hút chân không. Sau vài ngày, một cột thuỷ ngân đẩy khí trong T lên ống phổ mảnh V, và sự phóng điện làm khí phát sáng. Sau 24 giờ chưa thấy vạch nào của heli. Sau 2 ngày, vạch vàng của heli hiện lên mờ nhạt, và sau 4 ngày, vạch vàng và vạch lục đã sáng rõ. Sau 6 ngày, mọi vạch mạnh của heli đều hiện ra. Trong lần đối chứng, họ nạp heli vào A, với thể tích cỡ mười lần thể tích khí phóng xạ. Sau 8 ngày, trong T không có dấu vết nào của heli.
:::

::: figure fig:dcy-royds-tube {fig=q1-07-royds-tube width=0.4}
Thiết bị của Rutherford và Royds (1909), sơ đồ vẽ theo mô tả của họ [@rutherford1909]. Khí phóng xạ chứa đầy ống mỏng A. Các hạt alpha của nó xuyên qua thành A và dừng lại trong ống chân không T. Sau đó thuỷ ngân H đẩy khí trong T vào ống phổ V.
:::

Lần đối chứng loại trừ khả năng heli rò qua thuỷ tinh. Vậy heli trong T đã đi qua thành ống dưới dạng hạt alpha, và mỗi hạt nhận thêm hai electron khi dừng lại. Hạt alpha là hạt nhân heli, ${}^{4}_{2}\mathrm{He}$, có điện tích $2e$ và khối lượng $\qty{4.0015}{u}$.

## Phương trình phân rã

Hạt nhân phát ra một tia thì biến thành hạt nhân khác. Đó là **hiện tượng phóng xạ**: sự biến đổi của hạt nhân, không do bất kì tác nhân nào từ bên ngoài, kèm theo sự phát ra một hạt hay một photon. Viết hạt nhân dưới dạng ${}^{A}_{Z}\mathrm{X}$, với số điện tích $Z$ ở dưới và số khối $A$ ở trên (@sec:rth-protons-neutrons). Trong mọi phân rã, tổng điện tích và số nucleon ở hai vế của mũi tên đều như nhau. Khối lượng thì không: các sản phẩm nhẹ hơn, và phần chênh lệch chính là năng lượng của phân rã, chủ đề của Mục 5.

Trong **phân rã alpha**, hạt nhân phát ra một hạt nhân heli, nên $Z$ giảm 2 và $A$ giảm 4:

$$
{}^{226}_{88}\mathrm{Ra} \rightarrow {}^{222}_{86}\mathrm{Rn} + {}^{4}_{2}\mathrm{He}.
$$ {#eq:dcy-radium-alpha}

Trong **phân rã beta**, một neutron trong hạt nhân biến thành proton, và một electron bay ra. Khi đó $Z$ tăng 1 còn $A$ giữ nguyên. Một hạt trung hoà gần như không có khối lượng, phản neutrino $\bar{\nu}$, bay ra cùng electron; Mục 5 cho biết vì sao các nhà vật lí cần đến nó:

$$
{}^{14}_{6}\mathrm{C} \rightarrow {}^{14}_{7}\mathrm{N} + \mathrm{e}^- + \bar{\nu}.
$$ {#eq:dcy-carbon-beta}

Một số hạt nhân biến proton thành neutron và phát ra một pozitron, phản hạt của electron (@sec:xry-pair-production), cùng với một neutrino. Trong phân rã này $Z$ giảm 1. Hạt nhân còn lại ở trạng thái kích thích sau đó chuyển về trạng thái cơ bản và phát ra một photon. Đó là **phân rã gamma**, và cả $Z$ lẫn $A$ đều không đổi. Coban 60 cho thấy cả hai bước. Nó phân rã beta thành niken 60 ở trạng thái kích thích, kí hiệu bằng dấu sao. Sau đó niken phát ra hai tia gamma, $\qty{1.17}{MeV}$ và $\qty{1.33}{MeV}$:

$$
{}^{60}_{27}\mathrm{Co} \rightarrow {}^{60}_{28}\mathrm{Ni}^{*} + \mathrm{e}^- + \bar{\nu}, \qquad {}^{60}_{28}\mathrm{Ni}^{*} \rightarrow {}^{60}_{28}\mathrm{Ni} + \gamma.
$$ {#eq:dcy-cobalt}

Trên bảng các hạt nhân, với số neutron $N = A - Z$ theo chiều ngang và $Z$ theo chiều dọc, mỗi loại phân rã là một bước cố định, @fig:dcy-decay-moves. Urani 238 đi một bước alpha rồi hai bước beta, và tới urani 234: cùng nguyên tố, nhưng nhẹ hơn bốn nucleon. Soddy và Fajans đã nhận ra quy luật của các bước này năm 1913, trước khi có ai biết bên trong hạt nhân có gì.

::: figure fig:dcy-decay-moves {fig=q1-07-decay-moves width=0.8}
Ba phân rã đầu tiên của urani 238 trên bảng các hạt nhân. Phân rã alpha dời hạt nhân xuống hai ô và sang trái hai ô. Phân rã beta dời nó lên một ô và sang trái một ô. Sau ba bước, hạt nhân lại là urani, urani 234.
:::

::: check chk:dcy-three-rays
1. Một nguồn đặt sau tờ giấy vẫn phát tia xuyên qua giấy, và nam châm không làm các tia ấy lệch. Chúng có thể là những loại tia nào?
2. Bao nhiêu xentimét chì làm tia gamma của coban 60 giảm một nửa, và bao nhiêu xentimét thì làm chúng giảm còn một phần tám?
3. Poloni 210 phân rã alpha, còn chì 210 phân rã beta. Viết cả hai phân rã thành phương trình.
:::
