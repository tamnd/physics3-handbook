---
title: Bài tập
source: content/R1-special-relativity/09-collisions-and-decays/exercises.md
source_hash: "e1c99210"
translator: agent
reviewed_by: ""
---

## Khối lượng bất biến

::: exercise exr:cld-two-photons {level=1 kind=computation}
Một máy dò ghi được hai photon có năng lượng \qty{400}{MeV} và \qty{150}{MeV}. Góc giữa chúng phải bằng bao nhiêu để khối lượng bất biến của chúng bằng năng lượng nghỉ của một pion trung hòa, \qty{134.977}{MeV}?
:::

::: exercise exr:cld-jpsi-event {level=1 kind=computation}
Hàng 94 của tệp `events.csv` chứa sự kiện 75612982 của lượt chạy 165617. Hai muon của nó có năng lượng $E_1 = \qty{7.5544}{GeV}$ và $E_2 = \qty{3.8416}{GeV}$. Động lượng nhân $c$ của chúng, tính bằng GeV, là $(1{,}2913; -5{,}3588; -5{,}1646)$ và $(-0{,}9896; -3{,}4548; -1{,}3534)$. (a) Tìm khối lượng bất biến của cặp, rồi so sánh nó với giá trị \qty{3.1004}{GeV} trong cột `M`. (b) Hệ quy chiếu khối tâm chuyển động nhanh đến đâu? (c) Hạt nào đã phân rã?
:::

::: exercise exr:cld-cm-frame {level=3 kind=derivation}
Một hạt khối lượng $m_a$, năng lượng $E_a$, va vào một hạt khối lượng $m_b$ đang đứng yên. Khối lượng bất biến của chúng là $M$. (a) Chứng tỏ rằng hệ quy chiếu khối tâm chuyển động với hệ số Lorentz $\gamma_\mathrm{cm} = (E_a + m_b c^2)/Mc^2$. (b) Chứng tỏ rằng trong hệ này hạt $b$ có năng lượng $E_b^* = (M^2 + m_b^2 - m_a^2)c^2/2M$. (c) Kiểm tra cả hai kết quả với ngưỡng tạo phản proton của @ex:cld-antiproton.
:::

## Phân rã

::: exercise exr:cld-kaon-mu {level=1 kind=computation}
Một kaon dương, có năng lượng nghỉ \qty{493.677}{MeV}, phân rã khi đứng yên thành một muon và một neutrino. Tìm động lượng, năng lượng, động năng và tốc độ của muon. Năng lượng nghỉ của muon là \qty{105.658}{MeV}.
:::

::: exercise exr:cld-pion-e {level=2 kind=computation}
Một pion đứng yên cũng có thể phân rã thành một positron và một neutrino, $\pi^+ \to e^+ + \nu$, dù điều này hiếm khi xảy ra. (a) Tìm động lượng và năng lượng của positron, với $m_e c^2 = \qty{0.511}{MeV}$. (b) Tìm hệ số Lorentz của nó, và tốc độ của nó nhỏ hơn $c$ bao nhiêu. (c) So sánh động lượng này với động lượng của muon trong @ex:cld-pion-decay, và giải thích vì sao nó lớn hơn.
:::

::: exercise exr:cld-flight-range {level=2 kind=computation}
Một hạt J/ψ, có năng lượng nghỉ \qty{3096.9}{MeV}, có động lượng \qty{20}{GeV}/$c$ dọc trục $x$ và phân rã thành hai muon. (a) Tìm năng lượng và động lượng của mỗi muon trong hệ quy chiếu nghỉ của J/ψ. (b) Tìm năng lượng nhỏ nhất và lớn nhất của một muon trong phòng thí nghiệm. (c) Tổng năng lượng của hai muon trong một lần phân rã bằng bao nhiêu?
:::

::: exercise exr:cld-ellipse-focus {level=3 kind=derivation}
Động lượng của các sản phẩm của một phân rã khi đang bay kết thúc trên elip của @eq:cld-ellipse. (a) Chứng tỏ rằng với photon, $E^* = p^* c$, gốc tọa độ là một tiêu điểm của elip. (b) Với một sản phẩm có khối lượng, $E^* > p^* c$. Chứng tỏ rằng gốc nằm trong elip nếu $\beta < p^* c/E^*$, và nằm ngoài elip nếu $\beta > p^* c/E^*$. (c) Trường hợp (b) cho biết gì về các hướng mà sản phẩm có thể bay tới trong phòng thí nghiệm?
:::

## Ngưỡng

::: exercise exr:cld-pion-threshold {level=1 kind=computation}
Một proton va vào một proton đứng yên và tạo ra một pion trung hòa, $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \pi^0$. (a) Tìm năng lượng ngưỡng, với $m_\mathrm{p} c^2 = \qty{938.272}{MeV}$ và $m_\pi c^2 = \qty{134.977}{MeV}$. (b) Trong một máy va chạm gồm hai chùm proton như nhau, mỗi chùm cần động năng bằng bao nhiêu?
:::

::: exercise exr:cld-photoproduction {level=2 kind=computation}
Một photon va vào một proton đứng yên và tạo ra một pion trung hòa, $\gamma + \mathrm{p} \to \mathrm{p} + \pi^0$. (a) Dùng @eq:cld-threshold với $m_a = 0$ để tìm năng lượng ngưỡng của photon. (b) Chứng tỏ rằng nó bằng $m_\pi c^2\,(1 + m_\pi/2m_\mathrm{p})$. (c) Vì sao nó lớn hơn $m_\pi c^2$?
:::

::: exercise exr:cld-tevatron {level=1 kind=computation}
Máy Tevatron gần Chicago cho các proton và phản proton va chạm nhau, mỗi hạt mang \qty{0.98}{TeV}. (a) Tìm $E_\mathrm{cm}$. (b) Một chùm proton bắn vào các proton đứng yên cần năng lượng bằng bao nhiêu để cho cùng $E_\mathrm{cm}$ đó?
:::

::: exercise exr:cld-gzk {level=3 kind=estimation}
Không gian chứa đầy các photon của bức xạ phông vi sóng vũ trụ, với năng lượng điển hình $\qty{6.3e-4}{eV}$. Một proton có năng lượng cực lớn gặp trực diện một photon như thế có thể tạo ra một pion, $\mathrm{p} + \gamma \to \mathrm{p} + \pi^0$. (a) Tìm năng lượng nhỏ nhất của proton để phản ứng này xảy ra. (b) Điều này có ý nghĩa gì với các proton có năng lượng cao hơn đến từ những nơi rất xa?
:::

## Tán xạ Compton

::: exercise exr:cld-cobalt-back {level=1 kind=computation}
Cobalt 60 phát ra các tia gamma \qty{1173.228}{keV}. Tìm năng lượng của một photon như thế sau khi nó bị một electron tự do đứng yên tán xạ ngược thẳng trở lại.
:::

::: exercise exr:cld-compton-edge {level=2 kind=computation}
Một máy dò tia gamma ghi lại năng lượng mà mỗi photon để lại trong nó. Khi một photon \qty{661.657}{keV} tán xạ một lần rồi thoát ra ngoài, máy dò ghi lại động năng của electron. (a) Tìm năng lượng lớn nhất mà máy dò có thể ghi theo cách này. (b) Khi đó photon bay ra theo góc nào?
:::

::: exercise exr:cld-inverse-compton {level=3 kind=derivation}
Một electron có năng lượng $E$ và tốc độ $\beta c$ gặp trực diện một photon có năng lượng $\varepsilon$. (a) Dùng động lượng bốn chiều, hãy chứng tỏ rằng một photon tán xạ thẳng về phía trước, dọc theo electron, có năng lượng
$$ \varepsilon' = \frac{\varepsilon E (1 + \beta)}{E(1 - \beta) + 2\varepsilon} . $$
(b) Với $E \gg mc^2$, hãy chứng tỏ rằng $\varepsilon' \approx E x/(1 + x)$ với $x = 4\varepsilon E/(mc^2)^2$. (c) Ánh sáng laser xanh lục \qty{2.33}{eV} gặp các electron \qty{10}{GeV}. Tìm $\varepsilon'$.
:::

## Các đỉnh

::: exercise exr:cld-z-lifetime {level=1 kind=computation}
Hạt Z có độ rộng $\Gamma = \qty{2.4955}{GeV}$. (a) Tìm thời gian sống của nó. (b) Ánh sáng đi được bao xa trong thời gian đó? Hãy so với bán kính của proton, khoảng \qty{0.84}{fm}.
:::

::: exercise exr:cld-upsilon-gaps {level=2 kind=computation}
Phép khớp ở @fig:cld-peaks đặt ba trạng thái Υ tại \qty{9.447}{GeV}, \qty{10.003}{GeV} và \qty{10.343}{GeV}. (a) Tìm khoảng cách giữa 2S và 1S, giữa 3S và 1S, rồi so với giá trị của Nhóm Dữ liệu Hạt. (b) Giả sử mọi động lượng trong tệp đều nhỏ hơn giá trị thật cùng một tỉ lệ $f$. Hãy chứng tỏ rằng khi đó mọi khối lượng đều nhỏ đi khoảng $f$, và tìm $f$ từ Υ(1S). (c) Hiệu chỉnh các khoảng cách bằng $f$ này. Việc hiệu chỉnh có đáng kể không?
:::

::: exercise exr:cld-side-bands {level=2 kind=computation}
Trong `masses.csv`, cửa sổ từ \qty{9.30}{GeV} đến \qty{9.60}{GeV} quanh Υ(1S) chứa 3025 sự kiện. Dải bên từ \qty{9.00}{GeV} đến \qty{9.15}{GeV} chứa 481 sự kiện, dải bên từ \qty{9.75}{GeV} đến \qty{9.90}{GeV} chứa 725 sự kiện. Đỉnh có độ rộng $\sigma = \qty{0.102}{GeV}$. (a) Ước lượng số sự kiện $N_\mathrm{s}$ của Υ(1S) trong cửa sổ, như ở @lab:cld-dimuons. Đó là số sự kiện trong cửa sổ, không phải của cả đỉnh. (b) Tìm độ bất định của tâm. (c) Trong tệp này Υ(2S) nằm ở \qty{10.003}{GeV}, nên dải bên phía trên kết thúc ở dưới nó \qty{0.10}{GeV}. Điều đó ảnh hưởng thế nào đến câu trả lời của bạn ở (a)? (d) Cửa sổ trải ra $1{,}5\sigma$ về mỗi phía của tâm và chứa 86 phần trăm của một đường hình chuông. Hãy dùng điều này để ước lượng số sự kiện của cả đỉnh, rồi so với @sec:cld-peaks.
:::
