---
title: Những electron rời kim loại
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/07-tnl-microscope.md
source_hash: "4a530e7b"
translator: agent
reviewed_by: ""
---

Muốn ra khỏi kim loại, electron cần thêm một phần năng lượng. Đó là công thoát $\phi$ của Q1, vào cỡ vài electronvôn. Vì vậy bên ngoài một kim loại nguội không có electron tự do. Nhưng mỗi electron ở gần bề mặt đều có một cái đuôi thò ra khoảng trống, sâu chưa đến một phần mười nanômét. Bạn đã tính nó trong @exr:tnl-metal-tail. Đưa một kim loại thứ hai vào cái đuôi ấy, và một dòng điện chạy qua chỗ không có gì cả.

## Dòng điện qua khe hở

Hai mẩu kim loại đặt cách nhau một khoảng $s$. Khe trống giữa chúng là một rào, cao hơn các electron có năng lượng lớn nhất một lượng $\phi$, @fig:tnl-tip. Electron chui hầm theo cả hai chiều, nhiều như nhau, nên không có dòng điện nào. Bây giờ hãy đặt một điện áp nhỏ $V$ giữa hai mẩu. Nó nâng các electron ở một bên lên $eV$, và chúng tìm được chỗ trống ở bên kia. Nếu $eV$ nhỏ hơn $\phi$ nhiều thì rào giữ nguyên hình dạng, và dòng điện là
$$ I \propto V\,e^{-2\kappa s} , \qquad \kappa = \frac{\sqrt{2m\phi}}{\hbar} . $$ {#eq:tnl-gap-current}

::: figure fig:tnl-tip {fig=q2-03-tip width=1}
(a) Thế năng của electron khi đi qua khe giữa hai kim loại, với một điện áp nhỏ. Phần tô xám là các mức đã có electron. (b) Đầu mút của một mũi kim ở phía trên một bề mặt. Các con số cho biết mỗi nguyên tử của mũi kim mang bao nhiêu dòng điện, nếu nguyên tử cuối cùng mang 1.
:::

::: example ex:tnl-gap (Khe rộng thêm một phần mười nanômét)
Với $\phi = \qty{4.5}{eV}$, dòng điện thay đổi thế nào khi khe rộng thêm $\qty{0.10}{nm}$? Còn khi rộng thêm $\qty{0.01}{nm}$?

$\kappa = 5{,}123 \times \sqrt{4{,}5} = \qty{10.87}{nm^{-1}}$. Với $\qty{0.10}{nm}$, dòng điện giảm $e^{2 \times 10{,}87 \times 0{,}10} = e^{2{,}17} = 8{,}8$ lần. Với $\qty{0.01}{nm}$, nó giảm $e^{0{,}217} = 1{,}24$ lần.
:::

Một nguyên tử rộng khoảng $\qty{0.3}{nm}$. Chỉ cần xa thêm một phần mười nanômét, tức một phần ba nguyên tử, dòng điện đã mất gần 90 %. Không cây thước nào, không thấu kính nào nhạy đến thế. Nếu bạn giữ được dòng điện không đổi đến 2 %, bạn giữ được khe hở không đổi đến một phần nghìn nanômét.

Gerd Binnig, Heinrich Rohrer, Christoph Gerber và Edmund Weibel ở Zurich là những người đầu tiên cho thấy quy luật này với một khe hở thay đổi được. Họ giữ một mũi kim vonfam ở phía trên một tấm bạch kim. Mũi kim gắn vào một tinh thể dài ra hay ngắn lại một chút khi có điện áp. Điện trở của khe tăng theo hàm mũ của khoảng cách, trên bốn bậc độ lớn [@binnig1982]. Độ dốc của một đường như thế cho ta công thoát, @fig:tnl-gap-current. Lúc đầu, độ dốc chỉ ứng với 0,6 đến $\qty{0.7}{eV}$. Sau nhiều lần làm sạch các bề mặt, nó ứng với $\qty{3.2}{eV}$. Với kim loại sạch, họ chờ đợi khoảng $\qty{5}{eV}$. Nguyên tử lạ bám trên kim loại làm rào thay đổi, và độ dốc cho bạn biết điều đó.

::: figure fig:tnl-gap-current {fig=q2-03-gap-current width=0.8}
Dòng điện theo quãng mà khe đã rộng thêm, tính bằng @eq:tnl-gap-current. Các đường ứng với công thoát 0,6; 3,2 và $\qty{4.5}{eV}$. Dòng điện được tính theo giá trị ban đầu của nó.
:::

## Bức tranh vẽ bằng độ cao

Một sợi dây mảnh được cắt hay ăn mòn cho nhọn không bao giờ có mũi hoàn hảo. Nhưng thế nào cũng có một nguyên tử nằm ngoài cùng. Giả sử các nguyên tử bên cạnh nó ở xa bề mặt hơn $\qty{0.2}{nm}$. Khi đó mỗi nguyên tử ấy mang dòng điện nhỏ hơn $e^{4{,}35} = 77$ lần. Vậy gần như toàn bộ dòng điện chạy qua một nguyên tử. Thiên nhiên đã vót nhọn mũi kim giúp bạn.

Kính hiển vi đường hầm đưa một đầu dò như thế quét trên bề mặt, từng dòng một. Một mạch điều khiển so sánh dòng điện với một giá trị định trước. Dòng điện tăng thì mạch kéo đầu dò lùi lại. Dòng điện giảm thì mạch đưa đầu dò đến gần hơn. Nhờ thế đầu dò men theo bề mặt ở một khoảng cách không đổi, và điện áp trên tinh thể của nó vẽ thành bản đồ độ cao. Bậc thang giữa hai lớp nguyên tử hiện ra ngay, và trên nhiều bề mặt, từng nguyên tử cũng hiện ra.

Cái bạn thấy không phải là hình dạng của những viên bi nhỏ. Dòng điện đếm các electron có năng lượng bằng của đầu dò, ở đúng chỗ của đầu dò. Hai loại nguyên tử cao bằng nhau vẫn có thể trông khác nhau. Với một điện áp khác, cũng chỗ ấy có thể trông cao hơn hay thấp hơn.

## Kéo mạnh hơn thì tường mỏng đi

Bây giờ hãy đưa kim loại thứ hai ra xa và đặt một điện áp lớn. Khi đó điện trường $\mathcal{E}$ ở bề mặt kéo electron ra ngoài. Bên ngoài kim loại, thế năng giảm với độ dốc $e\mathcal{E}$, @fig:tnl-field. Rào đã thành hình tam giác. Nó vẫn cao $\phi$, nhưng ở mức năng lượng của electron, nó chỉ còn rộng $\phi/(e\mathcal{E})$. Sang đến bên kia thì electron được tự do.

::: figure fig:tnl-field {fig=q2-03-field width=1}
(a) Rào $\qty{4.5}{eV}$ ở mặt kim loại trong điện trường 2 và $\qty{4}{V/nm}$. (b) Hệ số Gamow $e^{-G}$ của @eq:tnl-field theo cường độ điện trường.
:::

Dùng quy tắc @eq:tnl-gamow, ta tìm được ngay số mũ. Tính $x$ từ bề mặt thì $\kappa(x) = \kappa\sqrt{1 - x/w}$, trong đó $w = \phi/(e\mathcal{E})$ là bề rộng của rào. Tích phân của căn thức từ 0 đến $w$ bằng $\frac23w$. Vậy
$$ G = \frac43\,\kappa\,\frac{\phi}{e\mathcal{E}} , \qquad \kappa = \frac{\sqrt{2m\phi}}{\hbar} . $$ {#eq:tnl-field}

::: definition def:tnl-field-emission (Phát xạ trường)
**Phát xạ trường** là hiện tượng electron chui hầm ra khỏi một vật dẫn nguội, qua một rào đã bị điện trường mạnh làm cho mỏng đi.
:::

Với $\phi = \qty{4.5}{eV}$ và điện trường $\qty{4}{V/nm}$, rào rộng $\qty{1.1}{nm}$, $G = 16{,}3$, và $e^{-G} = 8 \times 10^{-8}$. Trong điện trường $\qty{2}{V/nm}$, số mũ lớn gấp đôi, và $e^{-G}$ chỉ còn $7 \times 10^{-15}$. Điện trường gấp đôi cho dòng điện gấp mười triệu lần. Dòng điện thật còn lớn hơn nữa. Electron ở ngoài kim loại hút điện tích của bề mặt về phía mình, và điều này làm đỉnh tam giác tròn đi và thấp xuống.

Bốn vôn trên một nanômét tức là 40 triệu vôn trên một xentimét. Không tấm phẳng nào đạt tới mức đó. Một mũi nhọn thì làm được dễ dàng, vì điện trường mạnh nhất ở chỗ bề mặt cong nhất. Với mũi kim có bán kính $\qty{100}{nm}$, khoảng $\qty{2}{kV}$ là đủ. Những mũi kim nguội như thế là các nguồn electron sáng nhất, và các kính hiển vi điện tử tốt đều có một mũi kim như vậy ở trên cùng.

::: check chk:tnl-microscope
1. Dòng điện của kính hiển vi đường hầm giảm còn một nửa. Khe đã rộng thêm bao nhiêu, nếu $\phi = \qty{4.0}{eV}$?
2. Bạn tăng gấp đôi điện áp nhỏ. Dòng điện thay đổi thế nào? Nếu thay vào đó bạn mở khe rộng gấp đôi, từ 0,5 lên $\qty{1.0}{nm}$, thì chuyện gì xảy ra, với $\phi = \qty{4.5}{eV}$?
3. Một sợi dây nóng cũng phát ra electron. Phát xạ trường khác ở điểm nào?
:::
