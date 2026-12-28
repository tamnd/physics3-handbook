---
title: Hai đường đến một chỗ
source: content/Q2-quantum-mechanics/01-the-wave-function/01-wfn-two-slits.md
source_hash: "3fa68371"
translator: agent
reviewed_by: ""
---

Mở thêm khe thứ hai thì có những chỗ tối đi. Cộng hai số đếm không thể cho kết quả như vậy, vì số đếm không bao giờ âm. Vậy đằng sau các số đếm phải có một đại lượng có thể triệt tiêu. Mục này tìm đại lượng đó, rồi từ nó tính ra ba đường cong của thí nghiệm.

## Ba lần đo bằng con số

Ta đo vị trí của một chấm bằng góc $\theta$, nhìn từ hai khe, giữa chấm đó và hướng đi thẳng. Gọi $P_1(\theta)$ là số electron rơi vào một dải hẹp ở góc $\theta$ khi chỉ khe 1 mở. Gọi $P_2(\theta)$ là số electron khi chỉ khe 2 mở, và $P_{12}(\theta)$ là số electron khi cả hai mở. Cả ba ứng với cùng một chùm và cùng một thời gian đo. Ta lấy đơn vị là số đếm ở giữa màn khi một khe mở.

Bây giờ hãy thử đoán. Giả sử mỗi electron đi qua một khe, và khe kia không ảnh hưởng gì đến nó. Khi đó electron của hai khe cộng với nhau như cát chảy từ hai cái phễu, và $P_{12} = P_1 + P_2$. Đường đứt nét trên @fig:wfn-three-curves là tổng này. Hình ảnh đo được lại có dạng của đường liền nét: các chỗ sáng xen với các chỗ tối. Tổng của hai bướu rộng không thể có những chỗ tối như vậy.

::: figure fig:wfn-three-curves {fig=q2-01-three-curves width=1}
Số đếm phía sau hai khe của thí nghiệm, tính từ @eq:wfn-two-slit. Đường chấm chấm ứng với một khe mở, đường đứt nét là tổng của hai khe, và đường liền nét ứng với cả hai khe mở. Đơn vị là số đếm ở giữa màn khi một khe mở. Chấm đen đánh dấu chỗ tối đầu tiên, ở $\qty{0.092}{mrad}$.
:::

@tbl:wfn-three-places cho các con số ở ba chỗ. Ở giữa, tổng là 2 còn số đếm là 4. Ở $\qty{0.092}{mrad}$, tổng là 1,92 còn số đếm là 0. Ở khoảng giữa hai chỗ đó có một nơi mà tổng cho kết quả đúng. Vậy điều ta đoán là sai, và ta phải bỏ đi một phần của nó. Khe kia có ảnh hưởng đến từng electron.

| Góc (mrad) | Một khe, $P_1$ | Tổng, $P_1 + P_2$ | Cả hai khe, $P_{12}$ |
|---|---|---|---|
| 0 | 1,00 | 2,00 | 4,00 |
| 0,046 | 0,99 | 1,98 | 1,98 |
| 0,092 | 0,96 | 1,92 | 0,00 |

: Số đếm ở ba chỗ trên màn. Đơn vị là số đếm ở giữa màn khi một khe mở. {#tbl:wfn-three-places}

## Cộng trước, bình phương sau

Sóng có thể triệt tiêu nhau. Trong M2, hai loa phát cùng một âm, và ở một số chỗ tổng của hai sóng là im lặng. Electron cũng tuân theo phép tính ấy, như Q1 đã nói ở Chương 11. Mỗi đường đi ứng với một biên độ xác suất, và biên độ này là một số phức.

Kí hiệu $\Psi_1(\theta)$ là sóng đi tới góc $\theta$ khi chỉ khe 1 mở, và $\Psi_2(\theta)$ là sóng của khe 2. Theo quy tắc Born, số đếm tỉ lệ với bình phương môđun của sóng. Trong đơn vị của ta,
$$ P_1 = |\Psi_1|^2 , \qquad P_2 = |\Psi_2|^2 . $$ {#eq:wfn-single}

Khi cả hai khe mở, cả hai sóng đều tới màn. Phương trình Schrödinger là tuyến tính: nếu hai sóng là nghiệm thì tổng của chúng cũng là nghiệm. Vậy sóng phía sau cặp khe đang mở là $\Psi_1 + \Psi_2$, và số đếm là
$$ P_{12} = |\Psi_1 + \Psi_2|^2 . $$ {#eq:wfn-both}

Thứ tự ở đây là quan trọng. Ta cộng trước rồi mới bình phương. Các bước dưới đây cho thấy thứ tự này làm thay đổi điều gì.

::: derivation der:wfn-cross-term (Số hạng mà tổng các số đếm không có)
Bình phương môđun của một số phức bằng số đó nhân với liên hợp phức của nó:
$$ |\Psi_1 + \Psi_2|^2 = (\Psi_1 + \Psi_2)(\Psi_1^* + \Psi_2^*) = |\Psi_1|^2 + |\Psi_2|^2 + \Psi_1^*\Psi_2 + \Psi_1\Psi_2^* . $$
Hai số hạng cuối là liên hợp phức của nhau. Phần ảo của chúng triệt tiêu, còn phần thực cộng lại. Để biết tổng ấy lớn bao nhiêu, ta viết mỗi sóng theo môđun và pha:
$$ \Psi_1 = |\Psi_1|\,e^{i\alpha_1} , \qquad \Psi_2 = |\Psi_2|\,e^{i\alpha_2} . $$
Khi đó $\Psi_1^*\Psi_2 = |\Psi_1||\Psi_2|\,e^{i(\alpha_2 - \alpha_1)}$. Phần thực của tích này là $|\Psi_1||\Psi_2|\cos(\alpha_2 - \alpha_1)$, và tổng cần tìm bằng hai lần phần thực đó. Đặt $\delta = \alpha_2 - \alpha_1$, ta được
$$ P_{12} = P_1 + P_2 + 2\sqrt{P_1 P_2}\,\cos\delta . $$ {#eq:wfn-cross-term}
:::

Số hạng thứ ba chính là thứ mà cát không có. Nó dương ở nơi hai sóng tới cùng pha, và âm ở nơi hai sóng tới ngược pha. Ở nơi nó âm, đường thứ hai lấy bớt electron đi. Một dòng tính toán như vậy đã trả lời câu hỏi của chương. Phần còn lại của mục chỉ ra điều đó xảy ra ở đâu.

## Biên độ là những mũi tên

Mỗi số phức là một mũi tên trong mặt phẳng. Độ dài của mũi tên là môđun, và góc của nó là pha. Muốn cộng hai số phức, hãy đặt gốc của mũi tên thứ hai vào ngọn của mũi tên thứ nhất. Tổng là mũi tên đi từ điểm đầu đến điểm cuối. @fig:wfn-arrows làm phép cộng này ở ba chỗ trong bảng.

::: figure fig:wfn-arrows {fig=q2-01-arrows width=1 interactive=wfn-arrows}
Biên độ của hai khe vẽ thành hai mũi tên dài bằng nhau, cùng với tổng của chúng (mũi tên đậm). (a) Ở giữa màn, hai mũi tên cùng hướng, và tổng dài gấp đôi mỗi mũi tên. (b) Ở nửa đường tới chỗ tối, chúng vuông góc với nhau. (c) Ở chỗ tối, chúng ngược hướng, và tổng có độ dài bằng không. Số đếm là bình phương độ dài của tổng.
:::

Ở giữa màn, tổng dài gấp đôi một mũi tên, nên số đếm lớn gấp bốn. Ở chỗ tối, mỗi mũi tên vẫn dài như trước. Cả hai sóng đều có mặt ở đó, và khe nào cũng sẽ đưa electron tới chỗ này nếu chỉ mình nó mở. Nhưng hai mũi tên ngược hướng nhau, nên tổng bằng không.

Điều gì làm mũi tên quay? Hai đường đi dài ngắn khác nhau. Với một màn ở xa, đường từ khe này dài hơn đường từ khe kia một đoạn $d\sin\theta$, trong đó $d$ là khoảng cách giữa hai tâm khe (@eq:itf-far-delta). Các góc ở đây nhỏ hơn một phần nghìn radian, nên $\sin\theta = \theta$ đến bảy chữ số. Cứ mỗi bước sóng $\lambda$ dài thêm, mũi tên quay đúng một vòng. Vậy độ lệch pha giữa hai mũi tên là
$$ \delta = \frac{2\pi d\,\theta}{\lambda} . $$ {#eq:wfn-delta}

Hai khe rộng như nhau, nên hai mũi tên dài bằng nhau và $P_2 = P_1$. Khi đó @eq:wfn-cross-term cho $P_{12} = 2P_1(1 + \cos\delta)$. Thay $1 + \cos\delta = 2\cos^2(\delta/2)$, ta được
$$ P_{12} = 4P_1\cos^2\frac{\pi d\,\theta}{\lambda} . $$ {#eq:wfn-two-slit}

Đây chính là công thức của M2 cho hai loa, @eq:itf-two-intensity. Đường cong $P_1$ là hình ảnh của một khe rộng $a$ (@eq:itf-gap-intensity), một bướu rộng kết thúc ở góc $\lambda/a$. Cái mới nằm ở ý nghĩa. Ở M2, $I$ là cường độ của một sóng trong không khí. Ở đây, $P_{12}$ đếm những electron nguyên vẹn.

::: example ex:wfn-bach (Các vân của thí nghiệm)
Electron có động năng $E = \qty{600}{eV}$, và $d = \qty{272}{nm}$. Khối lượng electron là $m_\mathrm{e} = \const{m_e}$. Tìm góc giữa hai vân sáng cạnh nhau, và chỗ tối đầu tiên.

Động lượng của một electron là
$$ p = \sqrt{2m_\mathrm{e}E} = \qty{1.323e-23}{kg m/s} . $$
Hệ thức de Broglie cho bước sóng
$$ \lambda = \frac{h}{p} = \qty{50.07}{pm} , $$
nhỏ hơn kích thước của một nguyên tử. Theo @eq:wfn-two-slit, cứ mỗi khi $d\theta/\lambda$ là số nguyên thì có một vân sáng. Vậy góc giữa hai vân sáng cạnh nhau là
$$ \frac{\lambda}{d} = \qty{1.841e-4}{rad} . $$
Góc này bằng $\qty{0.184}{mrad}$. Trên một màn cách khe $\qty{1}{m}$, các vân sáng cách nhau $\qty{0.18}{mm}$. Chỗ tối đầu tiên ở nửa góc này, $\qty{0.092}{mrad}$.
:::

## Không electron nào mất đi

Chỉ có hai khe mà ở giữa màn có số electron gấp bốn, vậy số dư ra từ đâu tới? Hãy đi hết một khoảng vân, từ một chỗ tối tới chỗ tối kế tiếp. Trong @eq:wfn-cross-term, côsin lần lượt nhận mọi giá trị của nó, và trung bình của nó bằng không. Vậy khi lấy trung bình trên một khoảng vân, số hạng thứ ba không góp gì, và số đếm trung bình là $P_1 + P_2$. Hai khe mở cho đi qua số electron gấp đôi một khe. Số hạng thứ ba không sinh thêm electron và cũng không làm mất electron. Nó chuyển electron từ chỗ tối sang chỗ sáng.

## Pha nào có ảnh hưởng

Quay cả hai mũi tên của @fig:wfn-arrows cùng một góc $\beta$. Cả hình quay theo, và tổng giữ nguyên độ dài. Viết bằng kí hiệu, $|e^{i\beta}\Psi_1 + e^{i\beta}\Psi_2|^2 = |\Psi_1 + \Psi_2|^2$, vì $|e^{i\beta}| = 1$. Không số đếm nào trên màn thay đổi. Một pha chung cho mọi đường đi thì không có ảnh hưởng gì, và không thí nghiệm nào tìm ra nó.

Bây giờ chỉ quay mũi tên thứ hai, một góc $\varphi$. Hai mũi tên hợp với nhau một góc mới, và tổng thay đổi. Góc giữa hai biên độ cộng với nhau tại một chỗ là **pha tương đối** của chúng. Trong @eq:wfn-delta, $\delta$ được thay bằng $\delta + \varphi$, và hình ảnh trở thành
$$ P_{12} = 4P_1\cos^2\left(\frac{\pi d\,\theta}{\lambda} + \frac{\varphi}{2}\right) . $$ {#eq:wfn-shifted}

Các vân sáng dịch sang một bên, một đoạn bằng $\varphi/(2\pi)$ của khoảng vân, @fig:wfn-phase-shift. Bướu $P_1$ đứng yên. Khi $\varphi = \pi$, chỗ sáng và chỗ tối đổi vai cho nhau, và giữa màn trở nên tối.

::: figure fig:wfn-phase-shift {fig=q2-01-phase-shift width=0.8}
Hình ảnh của hai khe khi sóng của khe 2 có thêm pha $\varphi$. Từ trên xuống, $\varphi = 0$, $\pi/2$ và $\pi$. Các vân dịch chuyển bên dưới đường đứt nét $4P_1$, còn đường này đứng yên. Đường chấm chấm đánh dấu giữa màn.
:::

Làm sao để một đường có thêm pha? Một điện thế làm được điều đó. Electron đi qua một vùng có điện thế dương thì chuyển động nhanh hơn, và bước sóng của nó ngắn hơn. Vì vậy trên quãng đường ấy mũi tên của nó quay thêm một góc. Bạn sẽ tính góc này trong @exr:wfn-phase-voltage. Chỉ cần ba mươi milivôn trên một phần nghìn milimét là đủ để biến chỗ sáng thành chỗ tối.

Khi chỉ một khe mở, bạn không bao giờ nhận ra pha thêm vào, vì $|e^{i\varphi}\Psi_2|^2 = |\Psi_2|^2$. Pha chỉ lộ ra ở nơi hai đường gặp nhau. Còn một điều kiện nữa. Các biên độ chỉ cộng với nhau khi không có gì trong dụng cụ lưu lại dấu vết về đường mà electron đã đi. Nếu có thứ gì lưu lại, số hạng thứ ba biến mất, và các số đếm cộng với nhau như cát. Q1 trình bày một trường hợp như vậy ở Chương 11.

::: check chk:wfn-two-slits
1. Ở một chỗ, $P_1 = P_2 = 1$ và pha tương đối là $60^\circ$. Tìm $P_{12}$ và so sánh với $P_1 + P_2$.
2. Một người bạn nói: "Ở những chỗ tối, electron từ khe 1 đâm vào electron từ khe 2, và cả hai đều mất." Người ta giảm chùm cho tới khi mỗi giây chỉ có một electron tới. Sự kiện nào cho thấy bạn ấy sai, và các electron đi đâu?
3. Cả hai sóng cùng có thêm pha $90^\circ$. Các vân thay đổi thế nào? Nếu chỉ sóng của khe 1 có thêm pha này thì sao?
:::
