---
title: Một bậc quá cao
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/02-tnl-under-the-step.md
source_hash: "b6923f92"
translator: agent
reviewed_by: ""
---

Hãy làm cho bậc cao hơn năng lượng của các electron. Bây giờ electron nào cũng quay về, và quả bóng nào cũng thế. Nhưng hai bên không làm cùng một việc. Quả bóng quay lại ngay tại mép. Electron thì đi vào trong trước đã, rồi trở về muộn hơn một chút.

## Một cái đuôi thay cho sóng

Khi $E < U_0$, phương trình ở phía sau mép là $\psi'' = \kappa^2\psi$, với
$$ \kappa = \frac{\sqrt{2m(U_0 - E)}}{\hbar} . $$ {#eq:tnl-kappa}
Bạn đã biết các nghiệm của nó từ giếng hữu hạn (@sec:sst-finite-well). Một nghiệm tăng theo $e^{\kappa x}$, nghiệm kia giảm theo $e^{-\kappa x}$. Bậc kéo dài mãi về bên phải, nên nghiệm tăng sẽ lớn lên không giới hạn. Ta loại nó. Còn lại $\psi = Ce^{-\kappa x}$.

Ta không phải khớp lại ở mép. Sóng cũ $e^{ik_2x}$ trở thành cái đuôi $e^{-\kappa x}$ nếu ta viết $i\kappa$ thay cho $k_2$. Hai điều kiện ở mép không hỏi $k_2$ có phải là số thực hay không. Vậy @eq:tnl-step-amplitudes vẫn đúng, chỉ với một thay đổi ấy:
$$ \frac{B}{A} = \frac{k_1 - i\kappa}{k_1 + i\kappa} , \qquad \frac{C}{A} = \frac{2k_1}{k_1 + i\kappa} . $$ {#eq:tnl-under-amplitudes}

Tử số và mẫu số của $B/A$ là hai số phức có độ dài bằng nhau. Vậy $|B/A| = 1$ và $R = 1$. Mọi electron đều trở về, đúng như ta mong đợi.

## Vào sâu đến đâu

Nhưng $C$ thì khác không. Phía sau mép vẫn có mật độ, @fig:tnl-under. Tại mép nó bằng $|C|^2$, và @eq:tnl-under-amplitudes cho
$$ \frac{|C|^2}{|A|^2} = \frac{4k_1^2}{k_1^2 + \kappa^2} = \frac{4E}{U_0} . $$ {#eq:tnl-edge}
Từ đó, mật độ giảm theo $e^{-2\kappa x}$. Nó giảm $e$ lần qua độ sâu
$$ \delta = \frac{1}{2\kappa} . $$ {#eq:tnl-depth}
Với một electron ở dưới đỉnh $\qty{1.0}{eV}$, độ sâu này là $\qty{0.098}{nm}$, nhỏ hơn cỡ của một nguyên tử. Sau $\qty{0.225}{nm}$ mật độ nhỏ đi mười lần, và sau $\qty{0.45}{nm}$ thì một trăm lần. Một proton thiếu đúng ngần ấy năng lượng thì vào nông hơn 43 lần, vì $\kappa$ tỉ lệ với căn bậc hai của khối lượng.

::: figure fig:tnl-under {fig=q2-03-under width=0.8}
Các electron $\qty{1.0}{eV}$ ở một bậc $\qty{2.0}{eV}$ (phần xám), với $|A|^2 = 1$. Ở phía trước, hai sóng mạnh như nhau, và giữa các vân mật độ xuống đến không. Đường chấm chấm đánh dấu độ sâu $1/(2\kappa)$.
:::

Có dòng nào chảy vào trong bậc không? Cái đuôi là một hàm thực nhân với một hằng số. Pha của nó ở mọi chỗ đều như nhau, và khi đó dòng bằng không (@eq:wfn-current-phase). Tính trung bình, có bao nhiêu electron đi vào thì có bấy nhiêu đi ra. Ở phía trước cũng vậy. Hai sóng mang hai dòng bằng nhau theo hai chiều ngược nhau, và không còn lại gì.

Vậy là có electron ở phía sau mép, nơi động năng của chúng đáng lẽ phải âm. Không phép đo nào tìm thấy một động năng như thế. Muốn bắt được electron trong cái đuôi, bạn phải xác định vị trí của nó chính xác đến khoảng $1/\kappa$. Việc ấy làm động lượng của nó tản ra khoảng $\hbar\kappa$, và do đó động năng tản ra khoảng đúng lượng $U_0 - E$ mà nó còn thiếu. Sau phép đo, electron ở một trạng thái khác, với một năng lượng khác.

## Bức vách ở phía sau vách

Mọi electron đều quay về, nên $R$ không cho ta biết gì về cái bậc. Nhưng sóng phản xạ còn giữ một dấu vết của bậc trong pha của nó. Ta hãy tìm dấu vết ấy.

::: derivation der:tnl-hard-wall (Sóng có vẻ quay lại ở đâu)
Viết số phức $k_1 + i\kappa$ theo độ dài và góc $\theta$ của nó, với $\tan\theta = \kappa/k_1$. Khi đó $k_1 - i\kappa$ có góc $-\theta$, và @eq:tnl-under-amplitudes nói rằng $B/A = e^{-2i\theta}$. Ở phía trước bậc,
$$ \psi = Ae^{ik_1x} + Ae^{-2i\theta}e^{-ik_1x} = 2Ae^{-i\theta}\cos(k_1x + \theta) . $$
Hãy kéo dài hàm cosin này sang phải, như thể không có bậc. Nó bằng không lần đầu ở nơi $k_1x + \theta = \pi/2$. Mà $\pi/2 - \theta$ chính là góc có tang bằng $k_1/\kappa$. Vậy điểm ấy nằm tại
$$ x_0 = \frac{1}{k_1}\arctan\frac{k_1}{\kappa} . $$ {#eq:tnl-hard-wall}
:::

Sóng ở trước một bức vách cao vô hạn thì bằng không tại vách. Vậy đối với sóng ở phía trước, cái bậc của ta có tác dụng như một vách cứng đặt tại $x_0$, phía sau mép một chút, @fig:tnl-hard-wall. Với electron chậm, $x_0 \approx 1/\kappa$. Vì thế giếng hữu hạn có các mức gần giống của một chiếc hộp rộng thêm $1/\kappa$ ở mỗi bên. Bạn đã dùng điều này ở @sec:sst-finite-well, còn @exr:tnl-well-again tìm lại mọi mức của giếng từ góc $\theta$.

::: figure fig:tnl-hard-wall {fig=q2-03-hard-wall width=1}
Sóng ở một bậc $\qty{2.0}{eV}$ với ba năng lượng, tại một thời điểm. Đường đứt nét kéo dài sóng ở bên trái đến chỗ nó bằng không lần đầu (chấm). Một vách cứng đặt ở đó sẽ cho cùng kết quả. Nó nằm sau mép 0,14; 0,15 và $\qty{0.18}{nm}$. Cái đuôi thì dài $1/\kappa$: 0,15; 0,20 và $\qty{0.44}{nm}$.
:::

Dấu vết trong pha có thể đo được dưới dạng một độ trễ. Một bó sóng gặp bậc trở về muộn hơn so với khi gặp vách cứng ở ngay mép, và muộn một khoảng thời gian
$$ \tau = \frac{\hbar}{\sqrt{E(U_0 - E)}} . $$ {#eq:tnl-delay}
@exr:tnl-delay dẫn ra công thức này. Với $E = \qty{1.0}{eV}$ và $U_0 = \qty{2.0}{eV}$, nó là $\qty{0.66}{fs}$. Trong thời gian ấy electron bay được $\qty{0.39}{nm}$, đúng bằng quãng đường vào đến độ sâu $1/\kappa$ rồi trở ra.

Ánh sáng cũng làm như vậy. Thuỷ tinh có thể phản xạ toàn phần ánh sáng ở mặt trong của nó. Khi đó một cái đuôi của ánh sáng thò ra không khí (@eq:frs-evanescent), mà không có năng lượng nào chảy đi. Trong bài thực hành của chương này, bạn bắt cái đuôi ấy bằng một miếng thuỷ tinh thứ hai.

::: check chk:tnl-under-the-step
1. Các electron $\qty{3.0}{eV}$ gặp một bậc $\qty{4.0}{eV}$. Qua độ sâu nào thì mật độ giảm $e$ lần? Mật độ tại mép lớn bao nhiêu so với $|A|^2$?
2. Mật độ tại mép lớn nhất khi năng lượng còn thiếu nhỏ hay lớn? Còn độ sâu thì sao?
3. Mọi electron đều quay về, nên $R = 1$. Vậy mà bạn vẫn có thể tìm thấy electron ở phía sau mép. Hãy giải thích cho một người bạn vì sao hai điều ấy không mâu thuẫn.
:::
