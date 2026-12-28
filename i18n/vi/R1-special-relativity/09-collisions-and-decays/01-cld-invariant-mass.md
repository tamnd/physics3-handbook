---
title: Khối lượng bất biến của một hệ
source: content/R1-special-relativity/09-collisions-and-decays/01-cld-invariant-mass.md
source_hash: "19af5b16"
translator: agent
reviewed_by: ""
---

Một hạt có động lượng bốn chiều $P$, và chuẩn của nó là $m^2 c^2$ (@eq:fvc-p-norm). Một nhóm hạt cũng có động lượng bốn chiều: tổng các động lượng bốn chiều của chúng. Chuẩn của tổng này gán cho cả nhóm một khối lượng. Mục này tìm hiểu khối lượng đó có nghĩa gì và tính nó như thế nào.

## Khối lượng của một nhóm hạt

Cho các hạt $1, 2, \dots, n$ có năng lượng $E_i$ và động lượng $\mathbf{p}_i$. Động lượng bốn chiều toàn phần của chúng là $P = P_1 + P_2 + \dots + P_n$. Thành phần thời gian của nó là $E/c$, với $E = \sum E_i$, và phần không gian là $\mathbf{p} = \sum \mathbf{p}_i$. Chuẩn của $P$ xác định một khối lượng $M$ cho cả nhóm:

$$
(Mc^2)^2 = \left( \sum_i E_i \right)^2 - \left| \sum_i \mathbf{p}_i \right|^2 c^2 .
$$ {#eq:cld-invariant-mass}

$M$ này là **khối lượng bất biến** của hệ. Với một hạt, nó là khối lượng $m$ của hạt. Hai tính chất làm cho nó hữu ích.

Thứ nhất, mọi hệ quy chiếu đều tìm được cùng một $M$. Một phép biến đổi Lorentz làm thay đổi năng lượng và động lượng, nhưng $P \cdot P$ là một tích vô hướng, và tích vô hướng như nhau trong mọi hệ quy chiếu (@der:fvc-invariant). Hai người quan sát bất đồng về mọi $E_i$ và mọi $\mathbf{p}_i$ vẫn tính ra cùng một giá trị của $M$.

Thứ hai, $M$ không thay đổi khi các hạt va chạm hay phân rã. Động lượng bốn chiều toàn phần được bảo toàn (@der:fvc-conservation), nên chuẩn của nó cũng được bảo toàn. Nếu một hạt có khối lượng $M_0$ phân rã, khối lượng bất biến của các sản phẩm là $M_0$, bất kể số lượng và khối lượng của chúng. Đó là cách các đỉnh của @fig:cld-opening tìm ra khối lượng của những hạt mà không ai nhìn thấy.

## Hệ quy chiếu có động lượng bằng không

Trong phần lớn các hệ quy chiếu, nhóm hạt có một động lượng toàn phần. Có một hệ quy chiếu trong đó nó không có động lượng. Theo @eq:emc-velocity, một hạt chuyển động với vận tốc $\mathbf{p}c^2/E$. Ta áp dụng cùng quy tắc ấy cho cả nhóm:

$$
\mathbf{v}_\mathrm{cm} = \frac{\sum_i \mathbf{p}_i\,c^2}{\sum_i E_i} .
$$ {#eq:cld-v-cm}

Xoay các trục sao cho $\mathbf{v}_\mathrm{cm}$ hướng theo $x$, rồi chuyển sang hệ quy chiếu chuyển động với vận tốc $\mathbf{v}_\mathrm{cm}$. Theo @eq:fvc-boost, động lượng toàn phần trong hệ đó là $p'_x = \gamma(p_x - v_\mathrm{cm} E/c^2)$, và theo @eq:cld-v-cm biểu thức trong ngoặc bằng không. Các thành phần khác của $\mathbf{p}$ vốn đã bằng không. Hệ quy chiếu này là hệ quy chiếu khối tâm của nhóm. Các đại lượng đo trong hệ này mang dấu sao.

Trong hệ quy chiếu này, số hạng thứ hai của @eq:cld-invariant-mass bằng không, và năng lượng toàn phần là $E^* = Mc^2$. Vậy khối lượng bất biến là năng lượng toàn phần của nhóm trong hệ quy chiếu mà nhóm không có động lượng, chia cho $c^2$. Với một hạt, hệ quy chiếu đó là hệ quy chiếu nghỉ của nó, và $E^* = mc^2$ là năng lượng nghỉ của nó.

## Không phải tổng các khối lượng

Trong hệ quy chiếu khối tâm, mỗi hạt vẫn chuyển động, và năng lượng của mỗi hạt ít nhất bằng năng lượng nghỉ của nó. Điều đó cho $M$ một cận dưới.

::: derivation der:cld-not-sum (Khối lượng bất biến ít nhất bằng tổng các khối lượng)
Trong hệ quy chiếu khối tâm, năng lượng toàn phần là $Mc^2$, nên

$$
Mc^2 = \sum_i E_i^* .
$$

Theo @eq:emc-relation, mỗi năng lượng là $E_i^* = \sqrt{(p_i^* c)^2 + (m_i c^2)^2}$. Căn bậc hai nhỏ nhất khi $p_i^* = 0$, nên $E_i^* \ge m_i c^2$. Cộng $n$ bất đẳng thức lại rồi chia cho $c^2$:

$$
M \ge m_1 + m_2 + \dots + m_n .
$$ {#eq:cld-mass-bound}

Hai vế chỉ bằng nhau khi mọi $p_i^*$ đều bằng không, tức là khi mọi hạt cùng đứng yên trong một hệ quy chiếu và chuyển động cùng nhau.
:::

Phần dư $M - \sum m_i$, nhân với $c^2$, là động năng của các hạt trong hệ quy chiếu khối tâm. Khối vật ấm của @sec:emc-energy là một trường hợp như thế: khối lượng của nó lớn hơn khối lượng của hai khối nguội một lượng bằng động năng của chúng chia cho $c^2$. Nguyên tử hiđrô thì ngược lại. Nó nhẹ hơn một proton tự do và một electron tự do một lượng bằng năng lượng liên kết của nó chia cho $c^2$. @eq:cld-mass-bound đúng cho các hạt tự do, mỗi hạt có năng lượng $E_i^*$ của riêng nó.

Hai photon cho trường hợp đơn giản nhất. Mỗi photon có $m = 0$, nên @eq:cld-mass-bound chỉ nói rằng $M \ge 0$. Thay $m_1 = m_2 = 0$ và $p_i c = E_i$ vào @eq:fvc-pair-mass, trong đó $\theta$ là góc giữa hai động lượng:

$$
(Mc^2)^2 = 2 E_1 E_2 (1 - \cos\theta) .
$$ {#eq:cld-two-photons}

Hai photon bay cùng một hướng có $\theta = 0$ và $M = 0$. Mọi góc khác đều cho $M > 0$: một cặp hạt không có khối lượng vẫn có thể có khối lượng. Hai photon, mỗi photon \qty{1}{MeV}, bay ra xa nhau theo hai chiều ngược nhau có $\cos\theta = -1$, nên $Mc^2 = \sqrt{2 \times 1 \times 1 \times 2} = \qty{2}{MeV}$. Trong hệ quy chiếu của hai photon, động lượng toàn phần vốn đã bằng không, và $Mc^2$ là tổng năng lượng của chúng, đúng như phải thế.

Công thức này cũng đúng, với độ gần đúng tốt, cho mọi cặp hạt có năng lượng lớn hơn nhiều so với năng lượng nghỉ của chúng. Muon có năng lượng nghỉ \qty{105.66}{MeV} [@navas2024], nhỏ so với hàng chục GeV của các muon trong một phân rã của hạt Z.

::: example ex:cld-z-event (Khối lượng của hạt Z từ một sự kiện)
*Bài toán.* Sự kiện 109883144 của lượt chạy 165617 là hàng 3762 của tệp `events.csv`. Hai muon của nó có năng lượng $E_1 = \qty{48.3107}{GeV}$ và $E_2 = \qty{46.5572}{GeV}$. Động lượng của chúng, nhân với $c$ và tính bằng GeV, là $(-42{,}9009; -21{,}8397; -4{,}0567)$ và $(45{,}2490; -3{,}2727; 10{,}4583)$. Tìm khối lượng bất biến của cặp và tốc độ của hệ quy chiếu khối tâm của nó.

*Lời giải.* Tổng năng lượng là $E = 48{,}3107 + 46{,}5572 = \qty{94.8679}{GeV}$. Cộng các động lượng theo từng thành phần:

$$
\mathbf{p}c = (2.3481, -25.1124, 6.4016)\ \mathrm{GeV} .
$$

Bình phương các thành phần là 5,5136; 630,6326 và 40,9805, và tổng của chúng là $|\mathbf{p}c|^2 = 677{,}1267$ GeV². Bình phương năng lượng là $E^2 = 8999{,}9185$ GeV². Theo @eq:cld-invariant-mass,

$$
(Mc^2)^2 = 8999.9185 - 677.1267 = 8322.792\ \mathrm{GeV}^2 ,
$$

và $Mc^2 = \qty{91.229}{GeV}$. Theo @eq:cld-v-cm, hệ quy chiếu khối tâm chuyển động với $v_\mathrm{cm}/c = |\mathbf{p}c|/E = 26{,}0216/94{,}8679 = 0{,}2743$.

*Kiểm tra.* Dùng @eq:cld-two-photons, công thức bỏ qua khối lượng của các muon. Tích vô hướng của hai động lượng cho $\cos\theta = -0{,}85016$, ứng với góc $148{,}2°$. Khi đó $2 \times 48{,}3107 \times 46{,}5572 \times 1{,}85016 = 8322{,}79$ GeV², trùng với kết quả trên tới năm chữ số. Nhóm Dữ liệu Hạt (Particle Data Group) cho khối lượng của hạt Z là \qty{91.188}{GeV} [@navas2024]. Một sự kiện duy nhất đã rơi vào trong khoảng 0,05 phần trăm quanh giá trị ấy.
:::

Hạt Z có độ rộng \qty{2.5}{GeV} [@navas2024], nên các sự kiện của nó trải ra trên vài GeV quanh \qty{91.2}{GeV}. Một sự kiện khác trong tệp có thể cho \qty{89}{GeV} hay \qty{93}{GeV}. Sự kiện này rơi gần là nhờ may mắn, và đỉnh của nhiều sự kiện xác định khối lượng tốt hơn bất kì sự kiện riêng lẻ nào.

::: check chk:cld-invariant-mass
1. Hai photon \qty{100}{MeV} và \qty{50}{MeV} bay hợp với nhau một góc $60°$. Tìm khối lượng bất biến của chúng. Nếu chúng bay ra xa nhau theo hai chiều ngược nhau, ở góc $180°$, thì khối lượng ấy bằng bao nhiêu?
2. Một positron có động năng \qty{1}{MeV} đập vào một electron đứng yên. Mỗi hạt có năng lượng nghỉ \qty{0.511}{MeV}. Tìm khối lượng bất biến của cặp và tốc độ của hệ quy chiếu khối tâm của nó.
3. Một người bạn nói rằng hai photon không có khối lượng, nên không hạt nào có thể phân rã thành hai photon. Bạn trả lời thế nào?
:::
