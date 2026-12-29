---
title: Công thức Compton từ động lượng bốn chiều
source: content/R1-special-relativity/09-collisions-and-decays/04-cld-compton.md
source_hash: "4eab0d20"
translator: agent
reviewed_by: ""
---

Chương 5 của Q1 đã tìm ra độ dịch Compton từ sự bảo toàn năng lượng và động lượng, với một tam giác động lượng và một trang biến đổi đại số (@der:xry-compton). Động lượng bốn chiều cho cùng kết quả ấy chỉ trong vài dòng, và chúng cho thấy ngay độ dịch trở thành gì ở năng lượng cao và với các bia khác.

## Độ dịch mà không cần electron

Một photon có năng lượng $E$ gặp một electron khối lượng $m$ đứng yên. Sau va chạm, photon có năng lượng $E'$ và bay theo góc $\theta$ so với hướng ban đầu, còn electron bị giật lùi. Ta không cần sự giật lùi của electron, chỉ cần năng lượng của photon. Mẹo ở đây là đưa riêng electron sau va chạm sang một vế của định luật bảo toàn rồi bình phương nó.

::: derivation der:cld-compton (Công thức Compton từ động lượng bốn chiều)
Gọi $P$ và $P'$ là động lượng bốn chiều của photon trước và sau va chạm, $P_\mathrm{e}$ và $P'_\mathrm{e}$ là động lượng bốn chiều của electron. Theo @der:fvc-conservation, $P + P_\mathrm{e} = P' + P'_\mathrm{e}$. Giải ra electron sau va chạm:

$$
P'_\mathrm{e} = P + P_\mathrm{e} - P' .
$$

Lấy chuẩn của hai vế. Vế trái bằng $m^2c^2$ theo @eq:fvc-p-norm. Ở vế phải, chuẩn của mỗi photon bằng không, chuẩn của $P_\mathrm{e}$ bằng $m^2c^2$, và còn lại ba tích vô hướng:

$$
m^2c^2 = m^2c^2 + 2\,P \cdot P_\mathrm{e} - 2\,P \cdot P' - 2\,P_\mathrm{e} \cdot P' .
$$

Các số hạng $m^2c^2$ triệt tiêu nhau. Bây giờ tính các tích vô hướng trong phòng thí nghiệm bằng @eq:fvc-scalar. Electron đứng yên có $P_\mathrm{e} = (mc, \mathbf{0})$, nên $P \cdot P_\mathrm{e} = Em$ và $P_\mathrm{e} \cdot P' = E'm$. Hai photon có động lượng với độ lớn $E/c$ và $E'/c$, hợp với nhau góc $\theta$, nên $P \cdot P' = EE'(1 - \cos\theta)/c^2$. Chia phương trình cho 2 rồi thay các giá trị này vào:

$$
Em - E'm = \frac{EE'}{c^2}\,(1 - \cos\theta) .
$$

Chia cho $EE'm$:

$$
\frac{1}{E'} - \frac{1}{E} = \frac{1 - \cos\theta}{mc^2} .
$$ {#eq:cld-compton}

Với $E = hc/\lambda$, đây là công thức Compton của Q1, $\lambda' - \lambda = (h/mc)(1 - \cos\theta)$ (@eq:xry-compton).
:::

Động lượng giật lùi của electron không hề xuất hiện. Động lượng bốn chiều của nó chỉ đi vào qua chuẩn, mà chuẩn thì như nhau trước và sau va chạm. Giải ra $E'$, @eq:cld-compton thành

$$
E' = \frac{E}{1 + (E/mc^2)(1 - \cos\theta)} .
$$ {#eq:cld-compton-energy}

Tỉ số $E/mc^2$ giữa năng lượng của photon và năng lượng nghỉ của bia quyết định tất cả. Với tia X của Compton, tỉ số này vào khoảng 0,03, và photon giữ lại gần hết năng lượng. Với tia gamma của hạt nhân, tỉ số gần bằng 1, và photon có thể mất phần lớn năng lượng.

::: example ex:cld-compton-90 (Độ dịch Compton ở $90°$)
*Bài toán.* Một tia gamma của caesium 137, năng lượng \qty{661.657}{keV}, bị một electron tự do đứng yên tán xạ dưới góc $90°$. Tìm năng lượng của photon tán xạ, độ dịch bước sóng, năng lượng và hướng bay của electron.

*Lời giải.* Tỉ số là $E/mc^2 = 661{,}657/510{,}999 = 1{,}29483$, và $1 - \cos 90° = 1$. Theo @eq:cld-compton-energy, $E' = 661{,}657/2{,}29483 = \qty{288.33}{keV}$. Các bước sóng là $hc/E = \qty{1.8738}{pm}$ và $hc/E' = \qty{4.3001}{pm}$, nên độ dịch bằng \qty{2.4263}{pm}, đúng bằng bước sóng Compton $h/mc$, như phải thế ở góc $90°$.

Electron nhận động năng $661{,}657 - 288{,}33 = \qty{373.33}{keV}$. Động lượng của nó là hiệu $\mathbf{p} - \mathbf{p}'$, có thành phần $E/c$ dọc theo chùm tia và $E'/c$ vuông góc với chùm tia. Vậy $p_\mathrm{e} c = \sqrt{661{,}657^2 + 288{,}33^2} = \qty{721.75}{keV}$, theo góc $\arctan(288{,}33/661{,}657) = 23{,}55°$ ở phía bên kia của chùm tia.

*Kiểm tra.* Theo @eq:emc-relation, electron có $E_\mathrm{e} = \sqrt{721{,}75^2 + 510{,}999^2} = \qty{884.33}{keV}$, tức là năng lượng nghỉ của nó cộng thêm \qty{373.33}{keV}.
:::

## Năng lượng cao và các bia khác

Ở năng lượng cao, photon bật ngược trở lại giữ một năng lượng cố định. Ở $\theta = 180°$, @eq:cld-compton-energy cho $E' = E/(1 + 2E/mc^2)$. Khi $E$ lớn hơn nhiều so với $mc^2$, số 1 ở mẫu số không còn đáng kể, và $E' \to mc^2/2 = \qty{255.5}{keV}$. Một photon \qty{10}{MeV} bật ngược lại với \qty{249.1}{keV}, và một photon \qty{1}{GeV} với \qty{255.4}{keV}. @fig:cld-compton vẽ phần $E'/E$ theo góc cho ba năng lượng.

::: figure fig:cld-compton {fig=r1-09-compton width=1 interactive=cld-compton}
Phần $E'/E$ của năng lượng mà photon giữ lại sau tán xạ Compton trên một electron tự do đứng yên, theo góc $\theta$, tính bằng @eq:cld-compton-energy. Ba đường cong ứng với tia X K-alpha \qty{17.4}{keV} của molypden, tia gamma \qty{662}{keV} của caesium 137 và photon \qty{10}{MeV}; đường chấm chấm đánh dấu góc $90°$. Ở năng lượng cao, photon trao phần lớn năng lượng cho electron ở mọi góc trừ các góc nhỏ.
:::

Cùng một công thức đúng cho mọi bia đứng yên. Khi đó khối lượng electron $m$ được thay bằng khối lượng của bia. Một proton có $h/m_\mathrm{p} c = \qty{1.3214}{fm}$, bằng 1/1836 giá trị của electron. Một tia gamma \qty{661.657}{keV} bị một proton tự do tán xạ dưới góc $90°$ chỉ mất \qty{0.47}{keV}.

Độ dịch có một ý nghĩa đơn giản trong hệ quy chiếu khối tâm. Ở đó, photon và electron có cùng khối lượng và cùng năng lượng toàn phần trước và sau va chạm. Theo @eq:cld-e1, mỗi hạt giữ nguyên năng lượng của nó, và va chạm chỉ làm quay hai động lượng. Photon chỉ đổi năng lượng trong phòng thí nghiệm, vì hệ quy chiếu khối tâm chuyển động dọc theo chùm tia và photon rời nó theo một hướng mới. Chương 10 xét sự thay đổi năng lượng theo hướng này như hiệu ứng Doppler.

::: check chk:cld-compton
1. Tìm năng lượng của một photon \qty{511}{keV} sau khi bị một electron tự do tán xạ dưới góc $90°$ và dưới góc $180°$.
2. Vì sao chuẩn của $P'_\mathrm{e}$ không phụ thuộc vào góc mà electron giật lùi?
3. Một electron tự do đứng yên có thể hấp thụ hoàn toàn một photon không? Hãy dùng khối lượng bất biến của photon và electron.
:::
