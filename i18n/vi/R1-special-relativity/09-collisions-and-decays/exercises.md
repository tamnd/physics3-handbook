---
title: Bài tập
source: content/R1-special-relativity/09-collisions-and-decays/exercises.md
source_hash: "49eeb8b6"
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
