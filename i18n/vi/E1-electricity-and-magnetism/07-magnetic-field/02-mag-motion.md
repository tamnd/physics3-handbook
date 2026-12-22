---
title: Điện tích trong từ trường
source: content/E1-electricity-and-magnetism/07-magnetic-field/02-mag-motion.md
source_hash: "556f9747"
translator: agent
reviewed_by: ""
---

Hãy buộc một hòn đá vào sợi dây rồi quay nó theo một đường tròn nằm ngang. Sợi dây kéo vuông góc với chuyển động, nên nó làm vận tốc đổi hướng mà không làm thay đổi tốc độ. Từ trường cũng làm như vậy với một điện tích chuyển động, không cần sợi dây nào (@der:mag-no-work). Trong một từ trường đều, vận tốc đổi hướng như nhau tại mọi điểm của quỹ đạo, và quỹ đạo là một đường tròn hoặc một đường xoắn ốc. Mục này tìm kích thước của đường tròn và thời gian để đi hết một vòng. Sau đó ta dùng chúng cho ba cỗ máy là bộ lọc vận tốc, khối phổ kế và máy gia tốc cyclotron, và cho cái bẫy từ của Trái Đất, nơi sinh ra cực quang.

## Đường tròn

Một điện tích $q$ có khối lượng $m$ chuyển động với tốc độ $v$ vuông góc với một từ trường đều $\mathbf{B}$. Lực $q\mathbf{v}\times\mathbf{B}$ có độ lớn không đổi $|q|vB$, và nó luôn vuông góc với vận tốc. Lực không có phần nào dọc theo $\mathbf{B}$, nên vận tốc luôn nằm trong mặt phẳng vuông góc với $\mathbf{B}$, và lực cũng vậy. Một lực có độ lớn không đổi, luôn vuông góc với vận tốc, trong một mặt phẳng, là lực của chuyển động tròn đều (M1, Chương 2). Điện tích chuyển động trên một đường tròn (@fig:mag-circle). Lực từ đóng vai trò lực hướng tâm:
$$ |q|vB = \frac{mv^2}{r} . $$
Giải ra bán kính:
$$ r = \frac{mv}{|q|B} = \frac{p}{|q|B} , $$ {#eq:mag-radius}
trong đó $p = mv$ là độ lớn của động lượng. Một hạt nhanh hoặc nặng chuyển động trên một đường tròn lớn. Một từ trường mạnh làm cho đường tròn nhỏ lại.

::: figure fig:mag-circle {fig=e1-07-circle width=0.75 interactive=charge-motion}
Một điện tích dương trong một từ trường đều hướng vào trong trang giấy chuyển động trên một đường tròn bán kính $r = mv/(qB)$, ngược chiều kim đồng hồ. Lực $q\mathbf{v}\times\mathbf{B}$ hướng vào tâm tại mỗi điểm, và vận tốc tiếp tuyến với đường tròn. Một điện tích âm sẽ quay theo chiều ngược lại.
:::

Thời gian đi hết một vòng bằng chu vi của đường tròn chia cho tốc độ, $T = 2\pi r/v$. Với @eq:mag-radius, tốc độ bị triệt tiêu:
$$ T = \frac{2\pi m}{|q|B} . $$ {#eq:mag-period}
Có thể bạn nghĩ một điện tích nhanh sẽ đi hết vòng sớm hơn. Nhưng nó chuyển động trên một đường tròn lớn hơn, và quãng đường của nó dài hơn theo đúng tỉ lệ đó. Vì vậy mọi điện tích có cùng $q/m$ đều mất cùng một thời gian để đi hết một vòng, ở mọi tốc độ nhỏ so với tốc độ ánh sáng (@fig:mag-radius-speed). Nhờ kết quả này mà cyclotron hoạt động được.

::: definition def:mag-cyclotron-frequency (Tần số cyclotron)
**Tần số cyclotron** của một điện tích $q$ có khối lượng $m$ trong một từ trường đều $B$ là số vòng quay trong một giây, $f_\mathrm{c} = 1/T$. Ở dạng tần số góc,
$$ \omega_\mathrm{c} = 2\pi f_\mathrm{c} = \frac{|q|B}{m} . $$ {#eq:mag-cyclotron}
Nó không phụ thuộc vào tốc độ hay vào bán kính, miễn là tốc độ nhỏ so với tốc độ ánh sáng.
:::

::: figure fig:mag-radius-speed {fig=e1-07-radius-speed width=0.75}
Ba proton rời điểm P theo cùng một hướng, với các tốc độ $v$, $2v$ và $3v$, trong một từ trường đều hướng vào trong trang giấy. Các bán kính tỉ lệ với 1, 2 và 3. Các chấm đánh dấu vị trí của mỗi proton sau những khoảng thời gian bằng nhau: cả ba quay được cùng một góc trong cùng một thời gian, nên chúng cùng trở về P sau một chu kì.
:::

Các kết quả này trả lời các câu hỏi của @fig:mag-predict. Tốc độ của proton không thay đổi. Quỹ đạo của nó cong về phía trên trang giấy, như quy tắc bàn tay phải cho với $\mathbf{v}$ hướng sang phải và $\mathbf{B}$ hướng vào trong trang giấy. Proton có tốc độ gấp đôi chuyển động trên một đường tròn có bán kính gấp đôi, nên quỹ đạo của nó ít cong hơn. Cả hai đều mất cùng một thời gian để đi nửa đường tròn, $\pi m/(eB)$.

::: derivation der:mag-circle (Đường tròn là nghiệm của phương trình chuyển động)
Lấy $\mathbf{B} = B\hat{\mathbf{z}}$ và một vận tốc trong mặt phẳng $xy$. Định luật 2 Newton $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = q\mathbf{v}\times\mathbf{B}$ có các thành phần
$$ \frac{\mathrm{d}v_x}{\mathrm{d}t} = \omega v_y , \qquad \frac{\mathrm{d}v_y}{\mathrm{d}t} = -\omega v_x , \qquad \frac{\mathrm{d}v_z}{\mathrm{d}t} = 0 , $$ {#eq:mag-motion-components}
với $\omega = qB/m$. Thử $v_x = v\cos\omega t$ và $v_y = -v\sin\omega t$. Khi đó $\mathrm{d}v_x/\mathrm{d}t = -\omega v\sin\omega t = \omega v_y$ và $\mathrm{d}v_y/\mathrm{d}t = -\omega v\cos\omega t = -\omega v_x$, nên cả hai phương trình đều được thỏa mãn. Đây là nghiệm có $\mathbf{v} = (v, 0, 0)$ tại $t = 0$, và một hệ phương trình tuyến tính loại này chỉ có một nghiệm với một điều kiện ban đầu cho trước (math3:N4, Chương 2). Lấy tích phân thêm một lần nữa, với điểm xuất phát tại $(0, r, 0)$:
$$ x = r\sin\omega t , \qquad y = r\cos\omega t , \qquad r = \frac{v}{\omega} = \frac{mv}{qB} . $$
Điện tích chuyển động trên một đường tròn bán kính $mv/(qB)$ với tốc độ góc $\omega$. Với $q > 0$, nó quay từ $+y$ về phía $+x$, theo chiều kim đồng hồ khi bạn nhìn xuống từ đầu mũi tên của $\mathbf{B}$. Với $q < 0$, $\omega$ âm và nó quay theo chiều ngược lại.
:::

::: example ex:mag-proton-orbit (Một proton trong từ trường của Trái Đất)
Một proton có động năng $K = \qty{1.0}{MeV}$ chuyển động vuông góc với từ trường của Trái Đất, $B = \qty{30}{\mu T}$. Tìm bán kính đường tròn của nó và thời gian đi hết một vòng.

Proton chuyển động chậm so với ánh sáng ($K$ vào khoảng một phần nghìn năng lượng nghỉ của nó), nên
$$ v = \sqrt{\frac{2K}{m_\mathrm{p}}} = \qty{1.38e7}{m/s} . $$
Khi đó
$$ r = \frac{m_\mathrm{p}v}{eB} = \qty{4.8}{km} , \qquad T = \frac{2\pi m_\mathrm{p}}{eB} = \qty{2.19}{ms} . $$
Đường tròn có đường kính khoảng mười kilômét, nhỏ so với bán kính của Trái Đất, $\const[2]{R_E}$. Vậy từ trường của Trái Đất giữ một proton có năng lượng này ở gần đường sức từ mà nó xuất phát. Proton quay khoảng 460 vòng mỗi giây.
:::

::: example ex:mag-electron-cyclotron (Tần số cyclotron của một electron)
Tìm tần số cyclotron của một electron trong một từ trường $B = \qty{1.0}{T}$. Từ trường nào cho tần số $f = \qty{2.45}{GHz}$ của một lò vi sóng?

Theo @eq:mag-cyclotron,
$$ f_\mathrm{c} = \frac{eB}{2\pi m_\mathrm{e}} = \qty{28.0}{GHz} . $$
Đây là một tần số vi sóng. Tần số tỉ lệ với $B$, nên từ trường ứng với $f$ là
$$ B = \frac{2\pi m_\mathrm{e}f}{e} = \qty{87.5}{mT} . $$
Một chất khí gồm các electron trong từ trường này hấp thụ năng lượng từ một vi sóng $\qty{2.45}{GHz}$ khi hai tần số trùng nhau. Một số nguồn ion cho các máy gia tốc dùng sự cộng hưởng này để tạo ra một plasma nóng.
:::

## Đường xoắn ốc

Khi vận tốc không vuông góc với $\mathbf{B}$, ta tách nó thành phần $v_\parallel$ dọc theo từ trường và phần $v_\perp$ vuông góc với từ trường. Lực $q\mathbf{v}\times\mathbf{B}$ không phụ thuộc vào $v_\parallel$, vì tích có hướng của $\mathbf{B}$ với chính nó bằng không. Vậy $v_\parallel$ không đổi, như phương trình thứ ba của @eq:mag-motion-components cho biết, còn phần $v_\perp$ quay trên một đường tròn bán kính $mv_\perp/(|q|B)$, với chu kì của @eq:mag-period. Hai chuyển động hợp lại thành một đường xoắn ốc (đường đinh ốc) quấn quanh một đường sức từ (@fig:mag-helix). Trong một chu kì, điện tích đi dọc theo từ trường một đoạn bằng bước xoắn
$$ d = v_\parallel T = \frac{2\pi m v_\parallel}{|q|B} . $$ {#eq:mag-pitch}

::: figure fig:mag-helix {fig=e1-07-helix width=0.8}
Một điện tích có vận tốc hợp một góc với một từ trường đều $\mathbf{B}$ chuyển động trên một đường xoắn ốc quanh một đường sức từ. Phần $v_\perp$ của vận tốc quay trên một đường tròn bán kính $r$, còn phần $v_\parallel$ đưa điện tích đi dọc theo từ trường một đoạn bằng bước xoắn $d$ trong mỗi vòng.
:::

Vậy một hạt mang điện trong một từ trường có thể chuyển động tự do dọc theo các đường sức từ, nhưng không thể đi ngang qua chúng. Nó bị buộc vào đường sức của nó, và đường sức đi tới đâu thì nó đi theo tới đó. Trong vành nhật hoa của Mặt Trời, đây là lí do khí nóng tạo thành những vòng cung và những sợi dọc theo từ trường. Ở gần Trái Đất, đây là cách từ trường dẫn các hạt về phía hai cực.

::: example ex:mag-aurora-helix (Một electron của cực quang)
Một electron có động năng $K = \qty{5.0}{keV}$ chuyển động hợp một góc $\alpha = 45^\circ$ với từ trường $B = \qty{50}{\mu T}$ ở trên cao phía trên các vùng cực. Tìm bán kính và bước xoắn của đường xoắn ốc của nó.

Động năng vào khoảng một phần trăm năng lượng nghỉ $m_\mathrm{e}c^2 = \qty{511}{keV}$, nên các công thức bỏ qua thuyết tương đối đúng tới sai số dưới một phần trăm. Tốc độ là $v = \sqrt{2K/m_\mathrm{e}} = \qty{4.194e7}{m/s}$, và hai phần của vận tốc bằng nhau: $v_\perp = v\sin\alpha = \qty{2.97e7}{m/s}$ và $v_\parallel = v\cos\alpha = \qty{2.97e7}{m/s}$. Khi đó
$$ r = \frac{m_\mathrm{e}v_\perp}{eB} = \qty{3.37}{m} , \qquad d = \frac{2\pi m_\mathrm{e}v_\parallel}{eB} = \qty{21.2}{m} . $$
Electron quay trên một đường tròn có đường kính vài mét, và nó quay khoảng 1,4 triệu vòng mỗi giây. Đường tròn của nó rất nhỏ so với hàng trăm kilômét mà nó đi dọc theo đường sức từ. Vậy electron đi theo đường sức của nó xuống tới không khí, và các tia của cực quang nằm dọc theo các đường sức từ.
:::

## Chai từ và cực quang

Từ trường của Trái Đất không đều: các đường sức của nó chụm lại gần hai cực, nơi từ trường mạnh hơn. Một điện tích chuyển động xoắn ốc đi vào một vùng mà các đường sức chụm lại sẽ gặp một từ trường hơi nghiêng về phía trục của đường xoắn ốc của nó. Khi đó lực $q\mathbf{v}\times\mathbf{B}$ có một phần nhỏ hướng ngược lại, về phía từ trường yếu hơn. Phần này làm chậm chuyển động dọc theo đường sức. Nếu từ trường tăng đủ mạnh, điện tích ngừng chuyển động dọc theo đường sức và quay trở lại, như một quả bóng lăn lên dốc. Nơi từ trường mạnh đóng vai trò một tấm gương. Giữa hai tấm gương như vậy, một điện tích nảy qua nảy lại, và nó bị bắt giữ trong một [chai từ]{.idx}.

Từ trường của Trái Đất là một cái chai loại này, với một tấm gương gần mỗi cực. Các hạt mang điện từ Mặt Trời và từ các tia vũ trụ bị bắt giữ trong đó. Chúng chuyển động xoắn ốc dọc theo các đường sức từ và nảy qua lại giữa hai bán cầu trong một khoảng thời gian cỡ một giây (@fig:mag-dipole-trap). Vệ tinh đầu tiên của Mỹ, Explorer 1, đã tìm thấy những hạt bị bắt giữ này năm 1958, và hai vùng nơi chúng dày đặc là các [vành đai Van Allen]{.idx}. Những hạt có điểm gương đủ thấp, khoảng $\qty{100}{km}$ trên mặt đất, va vào các nguyên tử của không khí và mất năng lượng. Khi đó oxy và nitơ của không khí phát ra ánh sáng: màu lục và màu đỏ từ oxy, màu lam và màu tím từ nitơ. Đó là [cực quang]{.idx}. Người ta thấy nó trong một vành quanh mỗi cực từ, nơi các đường sức từ đi xuống không khí. Tập E8 tính lực gương và chuyển động nảy một cách chi tiết.

::: figure fig:mag-dipole-trap {fig=e1-07-dipole-trap width=0.9}
Một proton bị bắt giữ trong từ trường của một lưỡng cực giống như Trái Đất, được tính toán và vẽ trong mặt phẳng của một đường sức từ (không theo tỉ lệ). Các đường sức từ được vẽ bằng màu nhấn. Proton chuyển động xoắn ốc dọc theo một đường sức, tới một điểm gương nơi các đường sức chụm lại gần nhau, rồi quay trở lại. Những hạt phản xạ ở đủ thấp đi vào không khí và tạo ra cực quang gần hai cực.
:::

## Các trường vuông góc nhau: bộ lọc vận tốc

Bây giờ thêm một điện trường đều vuông góc với $\mathbf{B}$. Một điện tích dương chuyển động vuông góc với cả hai trường, như trong @fig:mag-velocity-selector, với $\mathbf{E}$ hướng về phía dưới trang giấy và $\mathbf{B}$ hướng vào trong trang giấy. Lực điện $q\mathbf{E}$ hướng về phía dưới, còn lực từ $q\mathbf{v}\times\mathbf{B}$ hướng về phía trên. Theo lực Lorentz @eq:mag-lorentz, hai lực triệt tiêu nhau khi $qE = qvB$, tức là khi
$$ v = \frac{E}{B} . $$ {#eq:mag-selector}
Một điện tích có tốc độ này đi thẳng qua. Một điện tích nhanh hơn chịu một lực từ lớn hơn và cong về phía trên, còn một điện tích chậm hơn cong về phía dưới. Một khe ở đầu xa chỉ cho các điện tích có tốc độ $E/B$ đi qua. Tốc độ này không phụ thuộc vào điện tích hay khối lượng, nên cùng các trường đó chọn ra cùng một tốc độ cho mọi hạt.

::: definition def:mag-velocity-selector (Bộ lọc vận tốc)
Một **bộ lọc vận tốc** là một vùng có điện trường đều và từ trường đều vuông góc với nhau và vuông góc với một chùm điện tích. Chỉ những điện tích có tốc độ $v = E/B$ mới đi qua nó theo một đường thẳng.
:::

::: figure fig:mag-velocity-selector {fig=e1-07-velocity-selector width=0.85}
Một bộ lọc vận tốc. Giữa hai bản, điện trường $\mathbf{E}$ hướng về phía dưới trang giấy, và từ trường $\mathbf{B}$ hướng vào trong trang giấy. Trên một điện tích dương, các lực $q\mathbf{E}$ và $q\mathbf{v}\times\mathbf{B}$ ngược chiều nhau. Chúng triệt tiêu nhau khi $v = E/B$, và điện tích đi thẳng tới khe. Các điện tích nhanh hơn cong lên, các điện tích chậm hơn cong xuống.
:::

Đây là trường thứ hai mà [Thomson]{.idx key="Thomson, J. J."} đã dùng để tìm tốc độ của các tia âm cực, và nhờ đó có được @eq:efl-thomson. Một điện tích trong các trường vuông góc nhau với tốc độ khác $E/B$ thì không đi thẳng. Cho một điện tích dương bắt đầu từ trạng thái đứng yên. Điện trường làm nó chạy nhanh lên, từ trường làm nó quay, và nó lại dừng lại ở một chỗ cách đó không xa. Quỹ đạo của nó là một đường cycloid, đường cong do một điểm trên vành một bánh xe đang lăn vạch ra. Tính trung bình, nó chuyển động với tốc độ $E/B$ dọc theo $\mathbf{E}\times\mathbf{B}$, vuông góc với cả hai trường (@fig:mag-crossed-fields). Một điện tích âm trôi theo cùng chiều đó. Sự trôi này làm dịch chuyển plasma trong từ trường của Trái Đất và trong các máy nhiệt hạch. @exr:mag-boris tính sự trôi này.

::: figure fig:mag-crossed-fields {fig=e1-07-crossed-fields width=0.9}
Các quỹ đạo trong các trường vuông góc nhau, được tính toán: $\mathbf{E}$ hướng về phía trên trang giấy, $\mathbf{B}$ hướng ra khỏi trang giấy. Một điện tích dương và một điện tích âm bắt đầu từ trạng thái đứng yên tại các chấm đen. Mỗi điện tích chuyển động trên một đường cycloid. Cả hai đều trôi sang phải, dọc theo $\mathbf{E}\times\mathbf{B}$, với tốc độ trung bình $E/B$. Ở đây điện tích âm có khối lượng nhỏ hơn, nên các vòm của nó nhỏ hơn.
:::

Tốc độ ban đầu làm thay đổi hình dạng của quỹ đạo nhưng không làm thay đổi sự trôi. Chương trình `sims/E1/cyclotron` theo dõi một proton trong $E = \qty{1e5}{V/m}$ và $B = \qty{1}{T}$, sao cho $E/B = \qty{1e5}{m/s}$, với bốn tốc độ ban đầu $v_0$ dọc theo $\mathbf{E}\times\mathbf{B}$ (@fig:mag-crossed-starts). Viết vận tốc dưới dạng $\mathbf{u} + \mathbf{w}$, trong đó $\mathbf{u}$ là vận tốc trôi, có độ lớn $E/B$ dọc theo $\mathbf{E}\times\mathbf{B}$. Khi đó $q\mathbf{E} + q\mathbf{u}\times\mathbf{B} = 0$, như trong bộ lọc vận tốc, và lực là $q\mathbf{w}\times\mathbf{B}$. Vì vậy $\mathbf{w}$ quay với tốc độ không đổi $|v_0 - E/B|$, và proton đi vòng quanh một đường tròn có tâm chuyển động với tốc độ $E/B$. Độ cao của mỗi quỹ đạo là đường kính của đường tròn đó, $2m|v_0 - E/B|/(qB)$. Từ trạng thái đứng yên, quỹ đạo là một đường cycloid có độ cao $2mE/(qB^2) = \qty{2.088}{mm}$. Với $v_0 = E/(2B)$, các vòm cao bằng một nửa, $\qty{1.044}{mm}$. Với $v_0 = E/B$, hai lực triệt tiêu nhau ngay từ đầu và tiếp tục triệt tiêu nhau, và quỹ đạo là một đường thẳng: đây là bộ lọc vận tốc. Với $v_0 = -E/B$, quỹ đạo tạo thành các vòng xoắn có độ cao $\qty{4.176}{mm}$. Đường tròn có cùng chu kì $T$ với mọi điều kiện ban đầu, nên cả bốn quỹ đạo gặp lại nhau sau mỗi chu kì, tại $x = (E/B)T = \qty{6.559}{mm}$.

::: figure fig:mag-crossed-starts {fig=e1-07-crossed-starts width=0.9}
Một proton trong các trường vuông góc nhau, được tính bằng `sims/E1/cyclotron`: $E = \qty{1e5}{V/m}$ hướng về phía trên trang giấy và $B = \qty{1}{T}$ hướng ra khỏi trang giấy. Nó bắt đầu tại gốc tọa độ với tốc độ $v_0$ dọc theo $x$. Mỗi quỹ đạo trôi sang phải với tốc độ $E/B = \qty{1e5}{m/s}$, và các chấm đánh dấu nơi cả bốn quỹ đạo gặp nhau sau mỗi chu kì $T = \qty{65.59}{ns}$.
:::

::: simulation sim:mag-cyclotron (Một điện tích trong các trường đều, bằng phương pháp Boris) {sim=cyclotron}
Chương trình `sims/E1/cyclotron` di chuyển một điện tích trong các trường đều $\mathbf{E}$ và $\mathbf{B}$ bằng phương pháp Boris, phương pháp chuẩn của các chương trình mô phỏng plasma. Mỗi bước cho một nửa cú hích điện, quay vận tốc quanh $\mathbf{B}$, cho nửa còn lại của cú hích, rồi di chuyển điện tích. Phép quay không làm thay đổi tốc độ, nên khi không có điện trường, tốc độ không đổi đến sai số làm tròn với mọi bước. Với một proton có tốc độ $\qty{1e6}{m/s}$ vuông góc với $B = \qty{1}{T}$, tốc độ thay đổi ít hơn $3 \times 10^{-15}$ lần chính nó, và chương trình đo được bán kính $r = mv/(qB) = \qty{10.44}{mm}$ của @eq:mag-radius và chu kì $T = \qty{65.59}{ns}$ của @eq:mag-period, nên $f_\mathrm{c} = \qty{15.25}{MHz}$. Với $\qty{2e5}{m/s}$ dọc theo $\mathbf{B}$, quỹ đạo là một đường xoắn ốc có bước xoắn $d = \qty{13.12}{mm}$ (@eq:mag-pitch). Một electron trong $\qty{1}{T}$ có $f_\mathrm{c} = \qty{27.99}{GHz}$. Bước thời gian $\Delta t$ làm đường tròn lớn hơn theo thừa số $\sqrt{1 + (\omega_\mathrm{c}\,\Delta t/2)^2}$: với 1000 bước trong mỗi vòng, bán kính lớn hơn $5 \times 10^{-6}$ lần chính nó và chu kì dài hơn $3 \times 10^{-6}$ lần. Trong các trường vuông góc nhau, sự trôi $E/B$ không có sai số. Thay đổi từ trường bằng cờ `-b`, điện trường bằng `-e`, tốc độ bằng `-v`, và hạt bằng `-electron`. @exr:mag-boris yêu cầu bạn viết một chương trình loại này.
:::

## Khối phổ kế

Một [khối phổ kế]{.idx} đo khối lượng của nguyên tử và phân tử. Ở dạng trong @fig:mag-mass-spectrometer, các ion mang một điện tích $e$ đi qua một bộ lọc vận tốc, nên tất cả có tốc độ $v = E/B$. Rồi chúng đi vào một vùng chỉ có từ trường $B$. Mỗi ion chuyển động trên nửa đường tròn và đập vào một đầu dò ở khoảng cách $2r$ tính từ khe vào. Theo @eq:mag-radius, $2r = 2mv/(eB)$ tỉ lệ với khối lượng. Các ion có khối lượng khác nhau rơi xuống những chỗ khác nhau.

::: figure fig:mag-mass-spectrometer {fig=e1-07-mass-spectrometer width=0.9}
Một khối phổ kế, vẽ theo tỉ lệ cho @ex:mag-isotope. Các ion neon đi qua một bộ lọc vận tốc (E và B vuông góc nhau) và đi vào một vùng có từ trường đều $\mathbf{B}$ hướng vào trong trang giấy. Chúng chuyển động trên các nửa đường tròn. Các ion neon-20 rơi tại $2r = \qty{8.29}{cm}$, các ion neon-22 tại $\qty{9.12}{cm}$.
:::

::: example ex:mag-isotope (Các đồng vị của neon)
Trong một khối phổ kế, bộ lọc vận tốc có $E = \qty{5.0e4}{V/m}$ và $B = \qty{0.50}{T}$, và cùng từ trường $B$ đó lấp đầy vùng phía sau nó. Các ion [neon]{.idx sub="các đồng vị của"} mang một điện tích $e$ tạo ra hai vạch trên đầu dò. Vạch thứ nhất cách khe $s_1 = \qty{8.29}{cm}$, vạch thứ hai cách khe $s_2 = \qty{9.12}{cm}$. Tìm hai khối lượng.

Các ion rời bộ lọc với tốc độ $v = E/B = \qty{1.0e5}{m/s}$. Khoảng cách $s = 2r = 2mv/(eB)$ cho $m = eBs/(2v)$:
$$ m_1 = \frac{eBs_1}{2v} = \qty{3.32e-26}{kg} , \qquad m_2 = \frac{eBs_2}{2v} = \qty{3.65e-26}{kg} . $$
Tính theo đơn vị khối lượng nguyên tử, $m_1/m_\mathrm{u} = \qty{20.0}{}$ và $m_2/m_\mathrm{u} = \qty{22.0}{}$. Đây là neon-20 và neon-22: cùng một nguyên tố với hai khối lượng, tức là hai đồng vị. Hai vạch cách nhau $\qty{8.3}{mm}$.
:::

Năm 1913, Thomson, với một dạng sơ khai của dụng cụ này, đã tìm thấy rằng neon có các nguyên tử với hai khối lượng, gần 20 và 22 đơn vị khối lượng nguyên tử. Đây là những đồng vị đầu tiên được tìm thấy cho một nguyên tố không phóng xạ. Các khối phổ kế hiện đại xác định khối lượng của một phân tử chính xác tới vài phần triệu. Chúng tìm ra thuốc trong máu, xác định tuổi của đá, và đo tỉ số các đồng vị của hiđrô và oxy trong băng ở Nam Cực, tỉ số này cho biết nhiệt độ trong quá khứ.

## Máy gia tốc cyclotron

Các nhà vật lí của những năm 1920 muốn có những proton có năng lượng vài triệu electronvôn để phá vỡ hạt nhân. Một hiệu điện thế một triệu vôn rất khó tạo ra và khó giữ được. Năm 1932, [Ernest Lawrence]{.idx key="Lawrence, Ernest O."} và [Stanley Livingston]{.idx key="Livingston, M. Stanley"} đã dùng chu kì @eq:mag-period thay cho cách đó [@lawrence1932]. [Cyclotron]{.idx key="cyclotron"} của họ có hai điện cực kim loại rỗng hình chữ D, đặt giữa hai cực của một nam châm lớn (@fig:mag-cyclotron). Một proton chuyển động trên một nửa đường tròn bên trong một chữ D, nơi không có điện trường. Khi nó đi qua khe giữa hai chữ D, một điện áp xoay chiều đẩy nó qua khe và thêm cho nó năng lượng $e\Delta V$. Rồi nó chuyển động trên một nửa đường tròn lớn hơn trong chữ D kia. Các nửa đường tròn đều mất cùng một thời gian, nên một điện áp đổi chiều với tần số cyclotron luôn đồng bộ với proton. Mỗi vòng thêm $2e\Delta V$. Bán kính tăng theo tốc độ cho tới khi proton tới mép, ở bán kính $R$, và đi ra ngoài. Ở đó, theo @eq:mag-radius, tốc độ của nó là $eBR/m$ và động năng của nó là
$$ K = \frac{e^2B^2R^2}{2m} . $$ {#eq:mag-cyclotron-energy}

::: figure fig:mag-cyclotron {fig=e1-07-cyclotron width=0.85}
Một máy gia tốc cyclotron nhìn từ trên xuống (không theo tỉ lệ). Từ trường $\mathbf{B}$ của một nam châm lớn hướng vào trong trang giấy. Một proton bắt đầu gần tâm, tại S. Nó nhận thêm năng lượng mỗi lần đi qua khe giữa hai chữ D, nơi điện áp xoay chiều $\Delta V$ tác dụng, và chuyển động trên những nửa đường tròn ngày càng lớn cho tới khi nó đi ra ở mép.
:::

Với proton, $B = \qty{1.5}{T}$ và $R = \qty{0.50}{m}$, ta có $f_\mathrm{c} = eB/(2\pi m_\mathrm{p}) = \qty{22.9}{MHz}$, một tần số vô tuyến, và @eq:mag-cyclotron-energy cho $K = e^2B^2R^2/(2m_\mathrm{p}) = \qty{26.9}{MeV}$. Với $\Delta V = \qty{50}{kV}$ trên khe, proton cần khoảng 270 vòng. Tốc độ cuối của nó, $eBR/m_\mathrm{p} = \qty{7.18e7}{m/s}$, bằng một phần tư tốc độ ánh sáng. Ở đó cyclotron đạt tới giới hạn của nó. Ở những tốc độ như vậy, chu kì bắt đầu tăng theo năng lượng (Tập R1), và proton mất đồng bộ với điện áp. Các máy về sau thay đổi tần số hoặc từ trường trong quá trình tăng tốc để giữ đồng bộ. Ngày nay các cyclotron tạo ra các đồng vị phóng xạ cho y học và các chùm proton để điều trị ung thư.

::: check chk:mag-motion
1. Một electron và một proton chuyển động với cùng một tốc độ, vuông góc với cùng một từ trường. Hạt nào có đường tròn lớn hơn, và lớn hơn bao nhiêu lần? Hạt nào quay hết một vòng trong thời gian ngắn hơn?
2. Một điện tích chuyển động trên một đường tròn trong một từ trường đều. Bạn tăng từ trường lên gấp đôi. Bán kính và chu kì thay đổi thế nào?
3. Trong một bộ lọc vận tốc, điện trường $E$ được tăng gấp đôi. Bạn phải làm gì với $B$ để chọn ra cùng một tốc độ?
4. Vì sao một cyclotron không cần một điện áp hàng triệu vôn để cho các proton năng lượng hàng triệu electronvôn?
:::
