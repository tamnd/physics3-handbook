---
title: "Sự tạo cặp và sự huỷ cặp"
source: content/Q1-modern-physics/05-compton-effect/06-xry-pair-production.md
source_hash: "2314e398"
translator: agent
reviewed_by: ""
---

Photon $\qty{1.022}{MeV}$ mang đúng năng lượng nghỉ của hai electron, nên năng lượng không cấm ánh sáng biến thành vật chất. Nhưng điện tích cũng phải bảo toàn, nên photon chỉ có thể tạo ra electron cùng với một hạt mang điện tích ngược dấu. Ta sẽ kể hạt ấy được tìm thấy năm 1932 ra sao, và vì sao photon cần có hạt nhân ở gần. Sau đó ta xét quá trình ngược lại, mà các bệnh viện ngày nay vẫn dùng.

## Positron của Anderson

Hạt này hiện ra trong ảnh chụp tia vũ trụ, nơi không ai tìm nó. Nam châm của buồng mây uốn vết hạt dương và vết hạt âm theo hai chiều ngược nhau. Nhưng chiều uốn chỉ cho biết dấu điện tích khi ta biết hạt đi theo hướng nào.

::: experiment xp:xry-anderson1932 (Electron dương, 1932)
Carl Anderson ở Viện Công nghệ California chụp ảnh tia vũ trụ trong buồng mây đặt thẳng đứng. Từ trường trong buồng là $15\,000$ gauss, tức $\qty{1.5}{T}$ [@anderson1933]. Tấm chì dày $\qty{6}{mm}$ chắn ngang buồng. Ngày 2 tháng 8 năm 1932, có vết hạt đi xuyên qua tấm chì, @fig:xry-anderson. Tích của từ trường và bán kính vết là $\qty{0.21}{T.m}$ ở dưới tấm chì và $\qty{0.075}{T.m}$ ở trên. Với hạt có khối lượng bằng electron, Anderson tính ra $\qty{63}{MeV}$ và $\qty{23}{MeV}$. Hạt mất năng lượng khi đi qua chì, nên nó đã xuyên tấm chì từ dưới lên. Khi đó chiều uốn trong từ trường đã biết cho dấu điện tích: dương. Proton có độ cong như phần vết trên tấm chì sẽ dừng lại sau khoảng $\qty{5}{mm}$ không khí, nhưng vết này kéo dài hơn $\qty{5}{cm}$. Trong 1300 bức ảnh, Anderson tìm được 15 hạt dương xuyên qua tấm chì, và không hạt nào có thể là proton. Ông đặt giới hạn điện tích dưới hai lần $e$, khối lượng dưới 20 lần khối lượng electron, và gọi hạt này là **positron**. Bản báo cáo ngắn đầu tiên của ông đã ra năm 1932 [@anderson1932].
:::

::: figure fig:xry-anderson {fig=q1-05-anderson width=0.8}
Sơ đồ bức ảnh năm 1932 của Anderson, không phải bản sao [@anderson1933]. Bán kính hai phần vết được vẽ theo tỉ số các giá trị $Br$ của Anderson, 14 cm và 5 cm ở $\qty{1.5}{T}$. Từ trường hướng vào trang giấy, và vết cong sang trái, đúng như điện tích dương khi đi lên.
:::

Bán kính $r$ của vết cho động lượng, $p = |q|Br$, rồi từ đó cho năng lượng theo @eq:fst-energy-momentum. Tấm chì cho biết hạt đi theo hướng nào. Không có nó, hạt dương đi lên và hạt âm đi xuống để lại cùng một vết cong.

::: example ex:xry-anderson-proton (Vết này có thể là proton không?)
Ở trên tấm chì, vết của Anderson có $Br = \qty{0.075}{T.m}$. Tìm động năng mà proton có vết như vậy phải có, và năng lượng của electron hay positron.

Với điện tích $e$ thì $pc = ecBr$, và $pc$ tính bằng MeV bằng $299{,}79$ lần $Br$ tính bằng tesla mét, nên $pc = \qty{22.48}{MeV}$. Với proton, $m_\mathrm{p}c^2 = \qty{938.27}{MeV}$, và @eq:fst-energy-momentum cho động năng
$$
K = \sqrt{(pc)^2 + (m_\mathrm{p}c^2)^2} - m_\mathrm{p}c^2 = \qty{0.269}{MeV}.
$$
Đây là con số khoảng $\qty{0.3}{MeV}$ của Anderson, và proton chậm như vậy dừng lại trong vài milimét không khí. Với hạt có khối lượng bằng electron, $pc$ gấp 44 lần $m_\mathrm{e}c^2$, nên năng lượng của nó gần bằng $pc = \qty{22.5}{MeV}$. Anderson làm tròn thành $\qty{23}{MeV}$. Ở dưới tấm chì, $Br = \qty{0.21}{T.m}$ cho $pc = \qty{62.96}{MeV}$, và bán kính $r = Br/B$ là $\qty{14.0}{cm}$; ở trên tấm chì bán kính là $\qty{5.0}{cm}$.
:::

## Ánh sáng thành vật chất

Tia gamma không để lại vết trong buồng mây. Nên khi nó biến thành electron và positron, ta thấy hai vết xuất phát từ cùng một điểm rồi cong tách xa nhau. Sự biến đổi photon thành cặp hạt như vậy gọi là **sự tạo cặp**.

Photon không thể tự làm việc này trong không gian trống. Năng lượng và động lượng của nó thoả mãn $E = pc$, và cặp hạt phải mang cùng động lượng $p$. Theo @eq:fst-energy-momentum, hai vật có tổng khối lượng $2m_\mathrm{e}$ và động lượng $p$ có năng lượng ít nhất là $\sqrt{(pc)^2 + (2m_\mathrm{e}c^2)^2}$, lớn hơn $pc$. Vậy năng lượng và động lượng không thể cùng được bảo toàn. Hạt nhân ở gần đường đi nhận phần động lượng chênh lệch, @fig:xry-pair.

::: figure fig:xry-pair {fig=q1-05-pair width=0.8}
Sự tạo cặp gần hạt nhân. Photon không để lại vết; electron và positron cong theo hai chiều ngược nhau trong từ trường $B$ hướng vào trang giấy.
:::

::: derivation der:xry-pair-threshold (Năng lượng nhỏ nhất để tạo cặp gần hạt nhân)
Photon năng lượng $E_\gamma$ gặp hạt nhân khối lượng $M$ đang đứng yên. Ở năng lượng nhỏ nhất còn tạo được cặp, electron, positron và hạt nhân cùng chuyển động như nhau. Mọi chuyển động tương đối giữa chúng đều tốn thêm năng lượng. Khi đó ba hạt chuyển động như một vật khối lượng $2m_\mathrm{e} + M$, mang động lượng $E_\gamma/c$ của photon. Năng lượng được bảo toàn, và @eq:fst-energy-momentum cho năng lượng của vật này:
$$
E_\gamma + Mc^2 = \sqrt{E_\gamma^2 + (2m_\mathrm{e} + M)^2c^4}.
$$
Bình phương hai vế. Số hạng $E_\gamma^2$ triệt tiêu, và $2E_\gamma Mc^2 + M^2c^4 = (4m_\mathrm{e}^2 + 4m_\mathrm{e}M + M^2)c^4$. Vậy
$$
E_\gamma = 2m_\mathrm{e}c^2\left(1 + \frac{m_\mathrm{e}}{M}\right).
$$ {#eq:xry-pair-threshold}
:::

Thừa số $m_\mathrm{e}/M$ là phần năng lượng mà hạt nhân lấy đi khi giật lùi. Với hạt nhân nặng, phần này rất nhỏ, và ngưỡng là $2m_\mathrm{e}c^2 = \qty{1.022}{MeV}$ tới bốn chữ số. Gần electron tự do thì $M = m_\mathrm{e}$, và ngưỡng tăng gấp đôi, thành $4m_\mathrm{e}c^2 = \qty{2.044}{MeV}$.

::: example ex:xry-pair-lead (Ngưỡng tạo cặp gần hạt nhân chì)
Tìm năng lượng nhỏ nhất của photon tạo được cặp gần hạt nhân chì 208 đứng yên, với $Mc^2 = \qty{1.937e5}{MeV}$ và $m_\mathrm{e}c^2 = \qty{0.51099895}{MeV}$.

Ở đây $m_\mathrm{e}/M = 0{,}51099895/193700 = 2{,}638 \times 10^{-6}$. Khi đó @eq:xry-pair-threshold cho $E_\gamma = \qty{1.0219979}{MeV} \times (1 + 2{,}638 \times 10^{-6}) = \qty{1.0220006}{MeV}$. Sự giật lùi của hạt nhân chỉ tốn $\qty{2.70}{eV}$.
:::

## Vật chất thành ánh sáng

Quá trình ngược lại là **sự huỷ cặp**: electron và positron biến mất, và các photon mang năng lượng của chúng đi. Trong vật chất, positron chậm dần rồi gặp electron. Nếu cả hai gần như đứng yên thì tổng động lượng bằng không. Một photon không thể vừa có động lượng bằng không vừa có năng lượng $2m_\mathrm{e}c^2$, vì năng lượng của nó là $pc$. Vậy ít nhất phải có hai photon, bay ra theo hai hướng ngược nhau với động lượng bằng nhau.

Mỗi photon có năng lượng $m_\mathrm{e}c^2 = \qty{511}{keV}$. Bước sóng của nó là $hc/(m_\mathrm{e}c^2) = h/(m_\mathrm{e}c)$, chính là bước sóng Compton $\qty{2.426}{pm}$ của @sec:xry-compton-shift. Vậy $\lambda_\mathrm{C}$ là bước sóng của photon có năng lượng bằng năng lượng nghỉ của electron.

## Cặp hạt trong bệnh viện

Máy chụp cắt lớp phát xạ positron, gọi tắt là PET, dùng cặp photon bay ngược chiều này. Người bệnh được tiêm chất đường có gắn flo 18, hạt nhân phát ra positron. Mỗi positron huỷ cặp gần nơi nó sinh ra. Vòng đầu dò ghi hai photon $\qty{511}{keV}$ đến cùng lúc, @fig:xry-pet. Điểm huỷ cặp nằm trên đoạn thẳng nối hai đầu dò, gọi là đường đáp ứng. Nhiều đường như vậy cắt nhau ở nơi chất đường tập trung.

::: figure fig:xry-pet {fig=q1-05-pet width=0.8}
Máy PET nhìn dọc theo trục của vòng đầu dò. Hai photon của một lần huỷ cặp đến hai đầu dò đối diện; đường nét đứt giữa chúng là đường đáp ứng. Hiệu thời điểm đến của chúng đặt điểm huỷ cặp cách trung điểm của đường một khoảng $\Delta x$.
:::

Máy hiện đại còn đo thời điểm đến của hai photon. Nếu điểm huỷ cặp cách trung điểm của đường một khoảng $\Delta x$, thì một photon đi xa hơn photon kia $2\Delta x$. Vì thế nó đến muộn hơn $\Delta t = 2\Delta x/c$. Khi đó
$$
\Delta x = \frac{c\,\Delta t}{2}.
$$ {#eq:xry-pet}
Với sai số thời gian $\qty{0.4}{ns}$, điểm huỷ cặp được xác định tới $\qty{6.0}{cm}$ dọc theo đường. Riêng điều này chưa cho ảnh sắc nét, nhưng nó cho máy tính biết nên tin phần nào của mỗi đường.

::: check chk:xry-pair
1. Vì sao photon $\qty{1.5}{MeV}$ không thể tạo cặp trong không gian trống?
2. Photon $\qty{5}{MeV}$ tạo cặp gần hạt nhân chì. Bỏ qua sự giật lùi của hạt nhân. Tổng động năng của electron và positron là bao nhiêu?
3. Trong máy PET, một photon đến sớm hơn photon kia $\qty{0.2}{ns}$. Điểm huỷ cặp cách trung điểm của đường bao xa?
:::
