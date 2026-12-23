---
title: "Độ dịch Compton"
source: content/Q1-modern-physics/05-compton-effect/04-xry-compton-shift.md
source_hash: "dd6173c1"
translator: agent
reviewed_by: ""
---

Vì sao sóng lại đổi bước sóng khi bị electron tán xạ? Theo bức tranh cổ điển thì không thể. Điện trường của tia X làm electron dao động với tần số của sóng, nên electron bức xạ đúng ở tần số ấy. Bức tranh này cho tia tán xạ có bước sóng bằng bước sóng tia tới, ở mọi góc. Thế nhưng phổ của Compton năm 1923 có thêm đỉnh thứ hai ở bước sóng dài hơn, @fig:xry-opening. Mục này cho thấy va chạm giữa một photon và một electron giải thích được đỉnh ấy, và cả đỉnh không dịch chuyển.

## Hai đỉnh thay cho một

Để tìm sự thay đổi bước sóng, Compton cần phổ của các tia tán xạ theo một góc đã biết, @fig:xry-compton-setup. Tia K-alpha từ bia molypđen chiếu vào khối than chì, và một phần nhỏ năng lượng rời khối theo mọi hướng. Hai khe hẹp chọn ra các tia đi lệch khỏi chùm tới một góc $\theta$, gọi là [[scattering-angle]]. Sau đó máy quang phổ Bragg với tinh thể canxit đo bước sóng của chúng, như ở @sec:xry-bragg [@compton1923].

::: figure fig:xry-compton-setup {fig=q1-05-compton-setup width=1}
Sơ đồ thí nghiệm của Compton, không theo tỉ lệ [@compton1923]. Các tia do than chì tán xạ theo góc $\theta$ đi qua hai khe rồi phản xạ trên tinh thể canxit của máy quang phổ Bragg. Tinh thể và buồng ion hoá quay để đo tia tán xạ ở từng bước sóng.
:::

Ở mỗi góc tán xạ, máy quang phổ thấy hai đỉnh. Một đỉnh nằm yên ở bước sóng của vạch tới, và Compton gọi nó là tia không biến đổi. Đỉnh kia, tia biến đổi, có bước sóng dài hơn. Độ chênh tăng theo góc, từ dưới một picômét ở $45°$ đến khoảng $\qty{4}{pm}$ ở $135°$. Mục sau sẽ đọc các con số từ hình vẽ của ông. Sự dài ra của bước sóng khi tán xạ là **hiệu ứng Compton**. Độ dịch nhỏ, cỡ 3 phần trăm bước sóng ở $90°$, nhưng Compton xác định được vị trí đỉnh tới khoảng $\qty{0.1}{pm}$ [@compton1923].

## Va chạm giữa photon và electron

Ý tưởng của Compton là coi tia X như dòng photon, mỗi photon có năng lượng và động lượng như ở Chương 4. Photon có bước sóng $\lambda$ thì có

$$
E = \frac{hc}{\lambda}, \qquad p = \frac{h}{\lambda}
$$ {#eq:xry-photon}

theo @eq:pho-momentum. Một photon gặp một electron. Sau va chạm, photon bay theo góc $\theta$ với bước sóng mới $\lambda'$, còn electron giật lùi, @fig:xry-compton-collision. Electron mang đi một phần năng lượng nên photon còn ít hơn, và năng lượng nhỏ hơn nghĩa là bước sóng dài hơn.

::: figure fig:xry-compton-collision {fig=q1-05-compton-collision width=1 interactive=compton-collision}
Photon có động lượng $\mathbf{p}$ gặp electron đứng yên (trái). Sau va chạm, photon có động lượng $\mathbf{p}'$ theo góc $\theta$. Electron có $\mathbf{p}_\mathrm{e}$ theo góc $\varphi$ ở phía bên kia (phải). Các mũi tên vẽ cho $\theta = 60°$ và photon $\qty{17.4}{keV}$; độ dài của $\mathbf{p}$ và $\mathbf{p}'$ chênh nhau chưa tới 2 phần trăm. Trong bản động, bạn chọn $\theta$ và năng lượng của photon, rồi đọc $\lambda'$ và $\varphi$.
:::

Hai điều kiện làm phép tính đơn giản. Electron được coi là tự do, nghĩa là trong lúc va chạm không có lực nào của nguyên tử tác dụng lên nó. Điều này đúng khi năng lượng electron nhận được lớn hơn nhiều so với năng lượng liên kết. Electron cũng được coi là đứng yên, điều này đúng khi động lượng sẵn có trong nguyên tử nhỏ so với động lượng nó nhận. Với các electron ngoài của cacbon, cả hai điều kiện đều thoả mãn tốt. Nguyên tử cacbon mất electron đầu tiên ở $\qty{11.26}{eV}$ [@kramida2026], còn ở $90°$ electron nhận khoảng $\qty{580}{eV}$, như ví dụ dưới đây cho thấy. Hai electron trong cùng của cacbon là trường hợp khác, phần cuối mục này sẽ bàn đến.

::: derivation der:xry-compton (Độ dịch Compton từ năng lượng và động lượng)
Trước va chạm, photon có năng lượng $pc$ và động lượng $\mathbf{p}$. Electron có năng lượng $m_\mathrm{e}c^2$ và không có động lượng. Sau va chạm, photon có $p'c$ và $\mathbf{p}'$, còn electron có năng lượng $E_\mathrm{e}$ và động lượng $\mathbf{p}_\mathrm{e}$.

Năng lượng được bảo toàn:

$$
pc + m_\mathrm{e}c^2 = p'c + E_\mathrm{e}.
$$ {#eq:xry-c-energy}

Động lượng được bảo toàn dưới dạng vectơ, $\mathbf{p} = \mathbf{p}' + \mathbf{p}_\mathrm{e}$. Vậy ba động lượng tạo thành tam giác, @fig:xry-momentum-triangle, với góc $\theta$ giữa $\mathbf{p}$ và $\mathbf{p}'$. Định lí côsin cho cạnh thứ ba:

$$
p_\mathrm{e}^2 = p^2 + p'^2 - 2pp'\cos\theta.
$$ {#eq:xry-c-momentum}

Electron tuân theo @eq:fst-energy-momentum, $E_\mathrm{e}^2 = (p_\mathrm{e}c)^2 + (m_\mathrm{e}c^2)^2$. Lấy $E_\mathrm{e}$ từ @eq:xry-c-energy rồi bình phương:

$$
E_\mathrm{e}^2 = \bigl((p - p')c + m_\mathrm{e}c^2\bigr)^2 = (p - p')^2c^2 + 2(p - p')m_\mathrm{e}c^3 + (m_\mathrm{e}c^2)^2.
$$

Cho biểu thức này bằng $(p_\mathrm{e}c)^2 + (m_\mathrm{e}c^2)^2$ với @eq:xry-c-momentum. Số hạng $(m_\mathrm{e}c^2)^2$ triệt tiêu, và sau khi chia cho $c^2$,

$$
p^2 - 2pp' + p'^2 + 2(p - p')m_\mathrm{e}c = p^2 + p'^2 - 2pp'\cos\theta.
$$

Các bình phương $p^2$ và $p'^2$ cũng triệt tiêu, còn lại

$$
(p - p')\,m_\mathrm{e}c = pp'(1 - \cos\theta).
$$

Chia cho $pp'm_\mathrm{e}c$. Khi đó $1/p' - 1/p = (1 - \cos\theta)/(m_\mathrm{e}c)$, và với $1/p = \lambda/h$ từ @eq:xry-photon,

$$
\lambda' - \lambda = \frac{h}{m_\mathrm{e}c}(1 - \cos\theta).
$$ {#eq:xry-compton}
:::

::: figure fig:xry-momentum-triangle {fig=q1-05-momentum-triangle width=0.8}
Bảo toàn động lượng dưới dạng tam giác, $\mathbf{p} = \mathbf{p}' + \mathbf{p}_\mathrm{e}$, vẽ cho $\theta = 60°$. Định lí côsin trong tam giác này cho @eq:xry-c-momentum. Cạnh $\mathbf{p}_\mathrm{e}$ là động lượng của electron giật lùi.
:::

::: theorem thm:xry-compton (Độ dịch Compton) {lean="none: the algebra of der:xry-compton is a target of the Lean list of Q1 that is not written yet"}
Photon bước sóng $\lambda$ bị electron tự do đứng yên tán xạ theo góc $\theta$ thì bay đi với bước sóng $\lambda'$, trong đó
$$
\lambda' - \lambda = \lambda_\mathrm{C}(1 - \cos\theta), \qquad \lambda_\mathrm{C} = \frac{h}{m_\mathrm{e}c} = \qty{2.42631}{pm}.
$$
Kết quả dùng bảo toàn năng lượng và động lượng, $E = pc$ cho photon và @eq:fst-energy-momentum cho electron. Nó không đúng với electron bị nguyên tử giữ chặt trong lúc va chạm.
:::

## Độ lớn của độ dịch

Hằng số $\lambda_\mathrm{C} = h/(m_\mathrm{e}c)$ là **bước sóng Compton** của electron. Theo đơn vị của Chương 2, nó bằng $hc/(m_\mathrm{e}c^2) = \qty{1239.842}{keV.pm}/\qty{510.999}{keV} = \qty{2.42631}{pm}$. Độ dịch tăng từ không ở $\theta = 0$ lên $\lambda_\mathrm{C}$ ở $90°$ và lên $2\lambda_\mathrm{C} = \qty{4.853}{pm}$ khi photon bật thẳng trở lại, @fig:xry-shift-angle.

::: figure fig:xry-shift-angle {fig=q1-05-shift-angle width=0.8}
Độ dịch Compton $\lambda_\mathrm{C}(1 - \cos\theta)$ theo góc tán xạ, từ @thm:xry-compton. Các chấm đánh dấu ba góc trong thí nghiệm của Compton.
:::

Bước sóng tới không có mặt trong @eq:xry-compton: ở cùng một góc, mọi bước sóng đều dịch một lượng như nhau. Vậy sao không ai thấy hiệu ứng này với ánh sáng nhìn thấy? Độ dịch tính theo phần của bước sóng lại phụ thuộc $\lambda$. Với vạch K-alpha của molypđen ở $\qty{71.07}{pm}$, nó bằng 3,4 phần trăm ở $90°$. Với ánh sáng lục $\qty{500}{nm}$, nó là $\qty{2.43}{pm}$ trên $\qty{500000}{pm}$, năm phần triệu, quá nhỏ với mọi máy quang phổ thời đó. Hiệu ứng này cần đến tia X.

::: example ex:xry-shift-90 (Độ dịch ở $90°$)
Tia K-alpha của molypđen, $\lambda = \qty{71.07}{pm}$, bị electron tự do đứng yên tán xạ ở $90°$. Tìm bước sóng mới, năng lượng photon trước và sau, và năng lượng của electron.

Ở $90°$ thì $\cos\theta = 0$, nên $\lambda' = \lambda + \lambda_\mathrm{C} = 71{,}07 + 2{,}4263 = \qty{73.496}{pm}$. Năng lượng photon là $E = hc/\lambda = \qty{1239.842}{keV.pm}/\qty{71.07}{pm} = \qty{17.445}{keV}$ và $E' = \qty{1239.842}{keV.pm}/\qty{73.496}{pm} = \qty{16.869}{keV}$. Electron nhận phần chênh, $K = E - E' = \qty{0.576}{keV}$, tức 3,3 phần trăm năng lượng photon.

Electron chuyển động theo góc $\varphi$ phía dưới hướng ban đầu. Động lượng của nó có thành phần $p$ dọc chùm tia và $-p'$ theo phương ngang, vì photon bay đi vuông góc. Vậy $\tan\varphi = p'/p = \lambda/\lambda' = 0{,}9670$, và $\varphi = \qty{44.04}{°}$.
:::

## Electron giật lùi

Năng lượng của electron suy ra từ độ dịch. Đặt $\varepsilon = E/(m_\mathrm{e}c^2)$ là năng lượng photon tính theo năng lượng nghỉ của electron. Vì $\lambda_\mathrm{C}/\lambda = E/(m_\mathrm{e}c^2)$, @eq:xry-compton trở thành $\lambda'/\lambda = 1 + \varepsilon(1 - \cos\theta)$, và $E' = E\lambda/\lambda'$. Electron nhận phần còn lại:

$$
K = E - E' = E\,\frac{\varepsilon(1 - \cos\theta)}{1 + \varepsilon(1 - \cos\theta)}.
$$ {#eq:xry-recoil}

Với tia X, $\varepsilon$ nhỏ: $0{,}034$ với vạch K-alpha của molypđen. Khi đó electron nhận nhiều nhất 6,4 phần trăm năng lượng, ở $180°$. Với tia gamma của hạt nhân phóng xạ, $\varepsilon$ gần bằng 1, và electron có thể lấy phần lớn năng lượng, @fig:xry-recoil.

::: figure fig:xry-recoil {fig=q1-05-recoil width=0.8}
Phần năng lượng photon $K/E$ truyền cho electron giật lùi, theo @eq:xry-recoil, với vạch K-alpha của molypđen ($\qty{17.4}{keV}$) và tia gamma $\qty{662}{keV}$.
:::

::: example ex:xry-recoil-662 (Electron giật lùi ở $180°$)
Photon $\qty{662}{keV}$ bị electron tự do tán xạ bật thẳng trở lại. Tìm năng lượng của photon tán xạ và của electron.

Ở đây $\varepsilon = 662/510{,}999 = 1{,}2955$ và $1 - \cos 180° = 2$. Vậy $E' = E/(1 + 2\varepsilon) = \qty{662}{keV}/3{,}5910 = \qty{184.35}{keV}$, và electron nhận $K = 662 - 184{,}35 = \qty{477.65}{keV}$, tức 72 phần trăm năng lượng.

Không góc nào cho electron nhiều hơn thế. Trong máy dò tia gamma, các electron giật lùi dừng lại và nhả hết năng lượng. Phổ của chúng kết thúc ở giá trị lớn nhất này, gọi là mép Compton, nằm dưới đỉnh toàn phần [@knoll2000].
:::

## Vạch không dịch

Còn đỉnh không dịch chuyển thì sao? @eq:xry-compton giả thiết electron tự do. Electron bị nguyên tử giữ chặt thì không thể bay đi với độ giật nhỏ. Khi đó photon tán xạ trên cả nguyên tử, và khối lượng $m_\mathrm{e}$ trong công thức thành khối lượng $M$ của nguyên tử. Với cacbon, $M = \qty{12.000}{u}$, và $h/(Mc) = \qty{1.1e-4}{pm}$. Không máy quang phổ nào năm 1923 thấy được độ dịch ấy, nên tia trông như không biến đổi.

Compton đưa ra quy tắc gần đúng để biết electron nào coi là bị giữ chặt. Tia không biến đổi xuất hiện khi năng lượng truyền cho electron không đủ tách nó khỏi nguyên tử [@woo1926]. Bốn electron ngoài của cacbon liên kết với năng lượng nhiều nhất vài chục electronvôn. Hai electron trong liên kết cỡ vài trăm: ion $\mathrm{C}^{4+}$, chỉ còn hai electron này, cần $\qty{392}{eV}$ để mất một [@kramida2026]. Electron tự do sẽ nhận $\qty{173}{eV}$ ở $45°$, $\qty{576}{eV}$ ở $90°$ và $\qty{961}{eV}$ ở $135°$. Vậy ở góc nhỏ, các electron trong tán xạ cùng cả nguyên tử, và đỉnh không biến đổi mạnh.

Số liệu phù hợp với quy tắc này. Compton thấy tia biến đổi yếu ở góc nhỏ và mạnh hơn ở góc lớn [@compton1923]. Woo đo tỉ số hai đỉnh với năm chất tán xạ, từ parafin đến lưu huỳnh. Tỉ số tăng theo góc, và ở mỗi góc nó lớn hơn với nguyên tố nhẹ hơn. Với liti ở $110°$, đỉnh không biến đổi gần như biến mất [@woo1926]. Nguyên tử nặng có nhiều electron trong các lớp liên kết chặt, nên đỉnh không biến đổi lớn dần theo nguyên tử số. Độ dịch của đỉnh biến đổi thì không đổi. Compton và Woo thấy đỉnh này đúng chỗ công thức dự đoán với bảy chất tán xạ nhẹ, từ liti đến nhôm [@compton1924].

Một phần tia không biến đổi có nguyên nhân khác. Than chì gồm nhiều tinh thể nhỏ, và một số tinh thể phản xạ tia tới theo định luật Bragg. Chính Compton đã nêu phần này, và ông lưu ý rằng nó không giải thích được toàn bộ tia không biến đổi [@compton1923].

::: check chk:xry-shift
1. Tìm độ dịch Compton ở $60°$ và ở $180°$.
2. Photon $\qty{100}{keV}$ bị electron tự do tán xạ ở $90°$. Tìm năng lượng của electron.
3. Vì sao độ dịch không phụ thuộc bước sóng của photon tới, còn độ dịch tính theo phần của bước sóng thì có?
:::
