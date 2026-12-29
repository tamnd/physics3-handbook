---
title: Phân rã khi đứng yên và khi đang bay
source: content/R1-special-relativity/09-collisions-and-decays/02-cld-decays.md
source_hash: "1ddff833"
translator: agent
reviewed_by: ""
---

Một hạt phân rã thành hai hạt khác truyền cho chúng những năng lượng mà các định luật bảo toàn xác định hoàn toàn. Mục này tìm các năng lượng đó trong hệ quy chiếu nghỉ của hạt mẹ, rồi chuyển chúng sang một hệ quy chiếu trong đó hạt mẹ chuyển động.

## Hai sản phẩm khi hạt mẹ đứng yên

Một hạt có khối lượng $M$ đứng yên và phân rã thành hai hạt có khối lượng $m_1$ và $m_2$. Động lượng của nó bằng không, nên hai sản phẩm bay ra xa nhau với hai động lượng ngược chiều có cùng độ lớn $p^*$. Năng lượng của nó là $Mc^2$, nên $E_1 + E_2 = Mc^2$. Hai phương trình này cùng với hệ thức giữa năng lượng và động lượng của mỗi sản phẩm xác định cả hai năng lượng.

::: derivation der:cld-two-body (Năng lượng và động lượng trong một phân rã khi đứng yên)
Viết $E_2 = Mc^2 - E_1$ rồi bình phương hai vế:

$$
E_2^2 = (Mc^2)^2 - 2Mc^2 E_1 + E_1^2 .
$$

Theo @eq:emc-relation, $E_1^2 = (p^* c)^2 + (m_1 c^2)^2$ và $E_2^2 = (p^* c)^2 + (m_2 c^2)^2$. Hai sản phẩm có cùng $p^*$, nên hiệu của hai biểu thức này là $E_2^2 - E_1^2 = (m_2^2 - m_1^2)\,c^4$. Chuyển $E_1^2$ sang vế trái của phương trình đã bình phương rồi thay hiệu này vào:

$$
(m_2^2 - m_1^2)\,c^4 = (Mc^2)^2 - 2Mc^2 E_1 .
$$

Giải ra $E_1$:

$$
E_1 = \frac{M^2 + m_1^2 - m_2^2}{2M}\,c^2 .
$$ {#eq:cld-e1}

Động lượng suy ra từ $(p^* c)^2 = E_1^2 - (m_1 c^2)^2$. Quy đồng hai số hạng về mẫu số $4M^2$:

$$
(p^* c)^2 = \frac{(M^2 + m_1^2 - m_2^2)^2 - 4M^2 m_1^2}{4M^2}\,c^4 .
$$

Tử số là một hiệu hai bình phương. Nó phân tích thành $(M^2 + m_1^2 - m_2^2 - 2Mm_1)(M^2 + m_1^2 - m_2^2 + 2Mm_1)$, và mỗi ngoặc lại là một hiệu hai bình phương: $(M - m_1)^2 - m_2^2$ và $(M + m_1)^2 - m_2^2$. Phân tích cả hai rồi lấy căn bậc hai:

$$
p^* c = \frac{c^2}{2M} \sqrt{(M - m_1 - m_2)(M - m_1 + m_2)(M + m_1 - m_2)(M + m_1 + m_2)} .
$$ {#eq:cld-p-star}
:::

Đổi chỗ hai chỉ số 1 và 2 trong @eq:cld-e1 để được $E_2$. Hai năng lượng cộng lại bằng $Mc^2$, đúng như phải thế. Thừa số đầu tiên dưới dấu căn trong @eq:cld-p-star chỉ dương khi $M > m_1 + m_2$. Một hạt chỉ có thể phân rã thành hai hạt khác khi nó nặng hơn cả hai hạt ấy gộp lại, và đó lại chính là @eq:cld-mass-bound.

Một phân rã thành đúng hai hạt là một **phân rã hai hạt**. Trong hệ quy chiếu nghỉ của hạt mẹ, các sản phẩm của nó có năng lượng xác định, dù chúng bay theo hướng nào. Phân rã thành ba hạt thì khác: ba hạt có thể chia nhau năng lượng theo nhiều cách, và năng lượng của mỗi hạt nằm trong một khoảng. Trong phân rã beta, electron bay ra với năng lượng trải rộng. Sự trải rộng ấy cho thấy có một hạt thứ ba, neutrino, bay đi mà không ai thấy.

::: example ex:cld-pion-decay (Một pion phân rã khi đứng yên)
*Bài toán.* Một pion dương đứng yên phân rã thành một muon dương và một neutrino, $\pi^+ \to \mu^+ + \nu$. Các năng lượng nghỉ là $m_\pi c^2 = \qty{139.570}{MeV}$ và $m_\mu c^2 = \qty{105.658}{MeV}$ [@navas2024], và khối lượng của neutrino đủ nhỏ để bỏ qua. Tìm động lượng, năng lượng, động năng và tốc độ của muon.

*Lời giải.* Thay $m_1 = m_\mu$ và $m_2 = 0$ vào @eq:cld-p-star. Bốn thừa số trở thành $(M - m_1)^2 (M + m_1)^2$, nên $p^* c = (M^2 - m_1^2)c^2/2M$. Với các năng lượng nghỉ tính bằng MeV, $M^2 c^4 = 19479{,}78$ và $m_1^2 c^4 = 11163{,}61$, nên

$$
p^* c = \frac{19479.78 - 11163.61}{2 \times 139.570}\ \mathrm{MeV} = \frac{8316.17}{279.140}\ \mathrm{MeV} = \qty{29.792}{MeV} .
$$

Theo @eq:cld-e1, năng lượng của muon là $E_\mu = (19479{,}78 + 11163{,}61)/279{,}140 = \qty{109.778}{MeV}$. Động năng của nó là $109{,}778 - 105{,}658 = \qty{4.120}{MeV}$. Theo @eq:emc-velocity, tốc độ của nó là $p^* c/E_\mu = 29{,}792/109{,}778 = 0{,}2714$ lần $c$.

*Kiểm tra.* Neutrino có $E = p^* c = \qty{29.792}{MeV}$. Hai năng lượng cộng lại bằng $109{,}778 + 29{,}792 = \qty{139.570}{MeV}$, đúng năng lượng nghỉ của pion.
:::

Mọi muon sinh ra từ một pion đứng yên đều có động năng \qty{4.120}{MeV}. Trong nhũ tương ảnh, tất cả các muon này dừng lại sau cùng một chiều dài vết. Chiều dài duy nhất ấy là một trong những manh mối cho thấy pion phân rã thành hai hạt chứ không phải ba.

## Photon không phân rã

Photon có $M = 0$. Khối lượng bất biến của các sản phẩm, nếu có, cũng sẽ bằng không, nên theo @eq:cld-mass-bound tổng khối lượng của chúng phải bằng không. Một photon không thể biến thành một electron và một positron, dù năng lượng của nó lớn đến đâu. Vấn đề không nằm ở năng lượng: trong hệ quy chiếu của cặp, động lượng toàn phần bằng không, trong khi không hệ quy chiếu nào cho photon động lượng bằng không. Một photon năng lượng cao chỉ tạo ra một cặp khi ở gần một hạt nhân hay một electron, hạt này nhận lấy một phần động lượng. Chương 5 của Q1 trình bày sự tạo cặp này.

## Phân rã khi đang bay

Phần lớn các hạt phân rã khi đang chuyển động. Cho hạt mẹ chuyển động với tốc độ $\beta c$ dọc trục $x$ trong phòng thí nghiệm. Trong hệ quy chiếu nghỉ của nó, một sản phẩm có năng lượng $E^*$ và động lượng $p^*$, hợp với trục $x$ một góc $\theta^*$. Phép biến đổi từ hệ quy chiếu nghỉ sang phòng thí nghiệm là @eq:fvc-boost với $-\beta$ thay cho $\beta$, nên

$$
E = \gamma\left( E^* + \beta\,p^* c \cos\theta^* \right) , \qquad p_x c = \gamma\left( p^* c \cos\theta^* + \beta E^* \right) , \qquad p_y = p^* \sin\theta^* .
$$ {#eq:cld-flight}

Một sản phẩm bay về phía trước trong hệ quy chiếu nghỉ, $\theta^* = 0$, được thêm năng lượng. Một sản phẩm bay về phía sau thì mất năng lượng. Năng lượng trong phòng thí nghiệm nằm trong khoảng từ $\gamma(E^* - \beta p^* c)$ tới $\gamma(E^* + \beta p^* c)$.

Một hạt mẹ không có spin gửi các sản phẩm đi theo mọi hướng với cùng một xác suất. Khi đó những diện tích bằng nhau trên một mặt cầu nhận số sản phẩm bằng nhau. Dải của mặt cầu giữa $\theta^*$ và $\theta^* + d\theta^*$ có diện tích $2\pi \sin\theta^*\,d\theta^* = -2\pi\,d(\cos\theta^*)$. Vậy $\cos\theta^*$ phân bố đều từ $-1$ tới 1. Theo @eq:cld-flight, năng lượng $E$ là một hàm bậc nhất của $\cos\theta^*$, nên nó cũng phân bố đều giữa hai giới hạn của nó. Một chùm pion trung hòa có cùng một năng lượng cho các photon có năng lượng tạo thành một hình hộp phẳng.

Khi $\theta^*$ quay, các động lượng của @eq:cld-flight vạch ra một đường cong. Thay $\cos\theta^* = (p_x - \gamma\beta E^*/c)/\gamma p^*$ và $\sin\theta^* = p_y/p^*$ vào $\cos^2\theta^* + \sin^2\theta^* = 1$:

$$
\frac{\left( p_x - \gamma\beta E^*/c \right)^2}{\gamma^2 p^{*2}} + \frac{p_y^2}{p^{*2}} = 1 .
$$ {#eq:cld-ellipse}

Trong hệ quy chiếu nghỉ, đầu mút của các động lượng nằm trên một đường tròn bán kính $p^*$. Trong phòng thí nghiệm, chúng nằm trên một elip, bị kéo dài $\gamma$ lần theo phương chuyển động và bị đẩy về phía trước một đoạn $\gamma\beta E^*/c$. @fig:cld-decay vẽ cả hai cho một pion trung hòa phân rã thành hai photon.

::: figure fig:cld-decay {fig=r1-09-decay width=1 interactive=cld-decay}
Một pion trung hòa phân rã thành hai photon, vẽ dưới dạng động lượng nhân với $c$, tính bằng MeV. (a) Trong hệ quy chiếu nghỉ của pion, hai photon bay ra xa nhau, mỗi photon mang \qty{67.49}{MeV}, ở đây tại $\theta^* = 45°$ và $225°$. Mọi hướng đều kết thúc trên đường tròn. (b) Trong phòng thí nghiệm, pion chuyển động với tốc độ $0{,}8c$ dọc trục $x$. Cũng hai photon ấy có \qty{176.11}{MeV} và \qty{48.85}{MeV}, lần lượt ở $15{,}7°$ phía trên và $77{,}6°$ phía dưới phương chuyển động. Giờ đây các động lượng kết thúc trên một elip, và gốc tọa độ là một tiêu điểm của elip.
:::

Với photon, $E^* = p^* c$, và khi đó khoảng cách từ tâm elip tới một tiêu điểm là $\gamma\beta p^*$, đúng bằng độ dịch của tâm. Vậy gốc của các động lượng trong phòng thí nghiệm là một tiêu điểm của elip (@exr:cld-ellipse-focus). Hai động lượng của cùng một phân rã cộng lại bằng động lượng của pion, $2\gamma\beta p^*$ dọc trục $x$. Do đó đầu mút của chúng là hai đầu của một dây cung đi qua tâm elip.

::: example ex:cld-pi0-flight (Các photon từ một pion trung hòa nhanh)
*Bài toán.* Một pion trung hòa, có năng lượng nghỉ \qty{134.977}{MeV} [@navas2024], có năng lượng \qty{1}{GeV} trong phòng thí nghiệm. Nó phân rã thành hai photon. Tìm khoảng năng lượng của các photon, và góc giữa hai photon khi chúng có năng lượng bằng nhau.

*Lời giải.* Hệ số Lorentz của pion là $\gamma = 1000/134{,}977 = 7{,}4087$, và tốc độ của nó là $\beta = \sqrt{1 - 1/\gamma^2} = 0{,}99085$. Trong hệ quy chiếu nghỉ của nó, mỗi photon có $E^* = p^* c = \qty{67.488}{MeV}$, nên $\gamma E^* = \qty{500.00}{MeV}$, bằng một nửa năng lượng của pion. Theo @eq:cld-flight, năng lượng nhỏ nhất và lớn nhất là

$$
500.00 \times (1 - 0.99085) = \qty{4.58}{MeV} , \qquad 500.00 \times (1 + 0.99085) = \qty{995.42}{MeV} .
$$

Khi hai photon chia đều năng lượng, mỗi photon có \qty{500}{MeV}. Theo @eq:cld-two-photons, $(134{,}977)^2 = 2 \times 500^2 \times (1 - \cos\theta)$, nên $1 - \cos\theta = 0{,}036437$ và $\theta = 15{,}51°$.

*Kiểm tra.* Với $E_1 = E_2 = E/2$, @eq:cld-two-photons trở thành $(Mc^2)^2 = E^2 \sin^2(\theta/2)$, vì $1 - \cos\theta = 2\sin^2(\theta/2)$. Vậy $\sin(\theta/2) = 134{,}977/1000 = 0{,}13498$, $\theta/2 = 7{,}757°$ và $\theta = 15{,}51°$.
:::

Khi hai photon có năng lượng bằng nhau, góc giữa chúng là nhỏ nhất. Mọi cách chia khác của $E_1 + E_2 = E$ đều làm $E_1E_2$ nhỏ đi, nên theo @eq:cld-two-photons, $1 - \cos\theta$ phải lớn hơn. Pion càng nhanh, góc nhỏ nhất này càng hẹp. Ở \qty{100}{GeV}, $\sin(\theta/2) = 134{,}977/100000$ và góc nhỏ nhất là $0{,}15°$, nên máy dò có thể thấy hai photon như một photon.

::: check chk:cld-decays
1. Một hạt có năng lượng nghỉ \qty{548}{MeV} phân rã khi đứng yên thành hai photon. Tìm năng lượng của mỗi photon.
2. Một hạt mẹ chuyển động với tốc độ $0{,}6c$. Trong hệ quy chiếu nghỉ của nó, nó phát ra các photon \qty{50}{MeV}. Tìm năng lượng nhỏ nhất và lớn nhất của các photon này trong phòng thí nghiệm.
3. Vì sao một photon \qty{10}{MeV} không thể biến thành một electron và một positron trong chân không?
:::
