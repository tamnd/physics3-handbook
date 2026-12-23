---
title: Sao neutron và sao xung
source: content/A1-astronomy/09-how-stars-die/05-die-neutron-stars.md
source_hash: 22ba285a
translator: agent:m1ch08
reviewed_by: ""
---

Mùa hè năm 1967, Jocelyn Bell, một nghiên cứu sinh ở Cambridge, vận hành một kính thiên văn vô tuyến mới mà chính cô đã góp tay xây dựng. Máy ghi tín hiệu thành một đường bút trên cuộn giấy, mỗi ngày nhiều mét giấy, và cô đọc từng mét bằng mắt. Ở một chỗ, giữa nhiễu, cô thấy một vết nhỏ mà cô gọi là "một chút lem nhem" [@bell1977]. Nó trở lại ở cùng một chỗ giữa các vì sao, đêm này qua đêm khác. Ngày 28 tháng 11 năm 1967, một máy ghi nhanh hơn cho thấy nó là gì: một dãy xung sắc nét, cách nhau 1,337 giây. Chu kì của chúng, 1,33730113 giây, giữ nguyên tới chữ số thập phân thứ tám [@hewish1968]. Thứ gì trên bầu trời có thể đếm nhịp đều đặn đến thế?

Câu trả lời là vật mà cú sụp đổ của @sec:die-supernovae để lại. Mục này hỏi vật đó đặc đến mức nào và quay nhanh được đến đâu. Sau đó mục theo sao xung Con Cua khi nó quay chậm dần, và kết thúc với hai sao xung quay quanh nhau.

## Một ngôi sao làm bằng neutron

Neutron được phát hiện năm 1932. Hai năm sau, Walter Baade và Fritz Zwicky đưa ra một phỏng đoán táo bạo. Họ cho rằng siêu tân tinh là lúc một ngôi sao thường biến thành một **sao neutron**, một quả cầu neutron xếp khít nhau hết mức có thể [@baade1934]. Họ cũng đặt ra chữ siêu tân tinh. Suốt ba mươi năm không ai kiểm chứng được ý này. Một quả cầu rộng chừng hai mươi kilômét, bên trong không có nhiệt hạch, quá mờ để thấy được ở khoảng cách của các vì sao.

Ép một ngôi sao xuống cỡ đó cho một khối lượng riêng vượt xa mọi thứ trên Trái Đất. Với một quả cầu khối lượng $M$ và bán kính $R$, khối lượng riêng trung bình là khối lượng chia cho thể tích,
$$
\rho = \frac{3M}{4\pi R^3}.
$$ {#eq:die-sphere-density}
Bán kính xuất hiện ở lũy thừa ba. Giảm bán kính của một ngôi sao đi một nửa, khối lượng riêng tăng tám lần.

::: example ex:die-ns-density (Khối lượng riêng của sao neutron)
Một sao neutron có khối lượng $1.4\,M_\odot$ và bán kính $\qty{10}{km}$. Hãy tìm khối lượng riêng trung bình, và khối lượng của một thìa cà phê chất đó, $\qty{5}{cm^3}$.

$M = 1.4 \times \qty{1.989e30}{kg} = \qty{2.78e30}{kg}$, và
$$
\rho = \frac{3 \times \qty{2.78e30}{kg}}{4\pi \times (\qty{1e4}{m})^3} = \qty{6.6e17}{kg/m^3}.
$$
Một thìa cà phê chứa $\qty{6.6e17}{kg/m^3} \times \qty{5e-6}{m^3} = \qty{3.3e12}{kg}$, khoảng ba tỉ tấn. Khối lượng riêng này gấp 250 triệu lần của Sirius B (@ex:die-sirius-b-density), và gấp ba lần của hạt nhân nguyên tử.
:::

@fig:die-density-ladder đặt các khối lượng riêng này trên cùng một thang. Mỗi bậc đi lên từ nước tới Mặt Trời, tới sao lùn trắng rồi sao neutron là một lần ép. Bậc cuối cùng biến cả ngôi sao thành một hạt nhân khổng lồ.

::: figure fig:die-density-ladder {fig=a1-09-density-ladder width=0.5}
Khối lượng riêng trung bình của vật chất, từ nước tới sao neutron, trên thang logarit tính bằng kilôgam trên mét khối. Các mốc là nước, Mặt Trời nói chung [@prsa2016], tâm Mặt Trời [@vinyoles2017], Sirius B [@bond2017], hạt nhân nguyên tử [@krane1988] và sao neutron $1.4\,M_\odot$ bán kính $\qty{12}{km}$. Giữa sao lùn trắng và hạt nhân là một quãng trống 140 triệu lần.
:::

## Sao xung đầu tiên

Nguồn của các xung mà Jocelyn Bell tìm thấy được đặt tên CP 1919, và những nguồn loại này về sau được gọi là **sao xung**. Hewish, Bell và các đồng nghiệp công bố nó vào tháng 2 năm 1968 [@hewish1968]. Họ nghĩ các xung có thể đến từ dao động của một sao lùn trắng hoặc một sao neutron. @fig:die-first-pulsar vẽ lại bản ghi tháng 11 năm 1967.

::: figure fig:die-first-pulsar {fig=a1-09-first-pulsar width=1}
Sơ đồ các xung của CP 1919, nay là PSR B1919+21, theo bản ghi ngày 28 tháng 11 năm 1967 trong @hewish1968. Mỗi xung chỉ kéo dài một phần nhỏ của chu kì 1,337 giây. Độ cao các xung khác nhau, nhưng thời điểm của chúng vẫn đều nhịp.
:::

Cuối năm 1968, người ta tìm thấy xung từ Tinh vân Con Cua [@staelin1968], và chẳng bao lâu đo được chu kì của chúng, chỉ $\qty{33}{ms}$ [@richards1969]. Điều đó loại bỏ sao lùn trắng. Một vật quay hay dao động ba mươi lần mỗi giây phải nhỏ, và sao lùn trắng không thể quay nhanh như vậy mà không văng ra từng mảnh. @ex:die-breakup đưa ra con số.

::: example ex:die-breakup (Một ngôi sao quay nhanh nhất được bao nhiêu)
Một ngôi sao khối lượng $M$ và bán kính $R$ quay với chu kì $P$. Ở xích đạo, lực hấp dẫn phải cung cấp lực hướng tâm (@eq:centripetal-force), nếu không bề mặt sẽ văng ra. Hãy tìm chu kì ngắn nhất của Sirius B ($M = 1.018\,M_\odot$, $R = \qty{5.63e6}{m}$) và của một sao neutron $1.4\,M_\odot$ bán kính $\qty{10}{km}$.

Một mẩu khối lượng $m$ ở xích đạo chuyển động với tốc độ $v = 2\pi R / P$. Lực hấp dẫn giữ được nó nếu $G M m / R^2 \geq m v^2 / R$, tức là nếu $P \geq 2\pi \sqrt{R^3 / (G M)}$.

Với Sirius B, $GM = \qty{6.674e-11}{N.m^2/kg^2} \times \qty{2.024e30}{kg} = \qty{1.351e20}{m^3/s^2}$, và
$$
P \geq 2\pi \sqrt{\frac{(\qty{5.63e6}{m})^3}{\qty{1.351e20}{m^3/s^2}}} = \qty{7.2}{s}.
$$
Với sao neutron, $GM = \qty{1.86e20}{m^3/s^2}$, và $P \geq 2\pi \sqrt{(\qty{1e4}{m})^3 / \qty{1.86e20}{m^3/s^2}} = \qty{0.46}{ms}$.

Sao lùn trắng không thể quay nhanh hơn khoảng một vòng mỗi bảy giây, chậm hơn xa so với ba mươi vòng mỗi giây. Sao neutron có thể quay hơn hai nghìn vòng mỗi giây. Sao xung nhanh nhất từng biết quay 716 vòng mỗi giây [@hessels2006].
:::

Năm 1968, Thomas Gold lập luận rằng sao xung là những sao neutron đang quay [@gold1968]. Ông dự đoán sao xung mất năng lượng, nên chu kì của nó phải dài ra chậm rãi. Chỉ vài tháng sau, người ta thấy chu kì của sao xung Con Cua dài thêm khoảng 36 nanô giây mỗi ngày [@richards1969]. Một ngôi sao dao động sẽ giữ nguyên chu kì. Bức tranh của Gold là bức tranh ta vẫn dùng ngày nay.

## Ngọn hải đăng

Sao neutron có từ trường mạnh, bị ép lại cùng ngôi sao trong cú sụp đổ. Từ $P$ và $\dot P$, từ trường của sao xung Con Cua tính ra cỡ $\qty{4e8}{T}$ [@lorimer2004]. Từ trường ở bề mặt Trái Đất khoảng $\qty{5e-5}{T}$, yếu hơn gần $10^{13}$ lần. Các hạt nhanh tuôn ra dọc theo hai cực từ và phát ra hai chùm sóng vô tuyến hẹp. Trục từ nghiêng so với trục quay. Vì thế các chùm tia quét quanh bầu trời, như chùm sáng của ngọn hải đăng (@fig:die-lighthouse). Mỗi lần một chùm quét qua Trái Đất, ta thấy một xung. Ánh sáng không bật tắt; ta chỉ thấy nó khi nó chĩa vào ta.

::: figure fig:die-lighthouse {fig=a1-09-lighthouse width=1 interactive=die-lighthouse}
Mô hình ngọn hải đăng của sao xung. (a) Sao neutron quay quanh trục của nó, và hai chùm tia đi ra dọc theo trục từ, trục này nghiêng. (b) Mỗi lần một chùm quét qua Trái Đất, một xung tới nơi. Nếu các chùm tia không quét qua Trái Đất, ta không thấy xung nào. Trong bản hình động, bạn đặt chu kì, độ nghiêng và hướng của Trái Đất, rồi xem dãy xung thay đổi; độ rộng của các chùm tia lấy theo @rankin1993.
:::

Vậy ta chỉ thấy những sao xung có chùm tia quét qua Trái Đất. Hiện đã biết hơn ba nghìn sao xung [@manchester2005]. @fig:die-ppdot xếp chúng theo chu kì và theo tốc độ chu kì dài ra.

::: figure fig:die-ppdot {fig=a1-09-ppdot width=0.8}
Các sao xung đã biết theo chu kì $P$ và tốc độ $\dot P$ mà chu kì dài ra, cả hai trên thang logarit, với 2898 sao xung của danh mục ATNF đã đo được $\dot P$ [@manchester2005]. Các đường nét đứt đánh dấu tuổi đặc trưng từ $10^3$ đến $10^9$ năm. Phần lớn sao xung nằm trong một đám mây với chu kì gần một giây, như CP 1919. Sao xung Con Cua còn trẻ, quay nhanh và chậm lại nhanh. Các sao xung mili giây ở góc dưới bên trái quay nhanh nhất và chậm lại ít nhất; phần lớn nằm trong hệ sao đôi.
:::

## Sao xung Con Cua quay chậm dần

Ý của Gold có thể kiểm chứng bằng con số. Một vật quay có mômen quán tính $I$ có động năng $\tfrac12 I \omega^2$ (@eq:rotational-kinetic-energy). Với $\omega = 2\pi / P$, động năng đó là
$$
E_\mathrm{rot} = \frac{2\pi^2 I}{P^2}.
$$ {#eq:die-rotational-energy}
Chu kì dài ra với tốc độ $\dot P = \mathrm{d}P / \mathrm{d}t$, một số thuần túy: số giây chu kì dài thêm sau mỗi giây thời gian. Lấy đạo hàm của $E_\mathrm{rot}$ theo thời gian. Ngôi sao mất năng lượng với tốc độ
$$
\dot E = -\frac{\mathrm{d}E_\mathrm{rot}}{\mathrm{d}t} = \frac{4\pi^2 I \dot P}{P^3}.
$$ {#eq:die-spin-down-power}
Đây là công suất hãm quay của sao xung.

::: example ex:die-crab-power (Công suất của sao xung Con Cua)
Sao xung Con Cua có $P = \qty{33.7}{ms}$ và $\dot P = 4.2 \times 10^{-13}$. Lấy $I = \qty{1e38}{kg.m^2}$, như trong @lab:crab-pulsar. Hãy tìm năng lượng quay và công suất hãm quay của nó.

$$
E_\mathrm{rot} = \frac{2\pi^2 \times \qty{1e38}{kg.m^2}}{(\qty{0.0337}{s})^2} = \qty{1.7e42}{J},
$$
$$
\dot E = \frac{4\pi^2 \times \qty{1e38}{kg.m^2} \times 4.2 \times 10^{-13}}{(\qty{0.0337}{s})^3} = \qty{4.3e31}{W}.
$$
Sao xung mất cỡ $10^5$ lần ánh sáng của Mặt Trời. M1 đã tìm ra cùng công suất này từ tần số quay.
:::

Ánh sáng của cả Tinh vân Con Cua vào khoảng $\qty{1.3e31}{W}$ [@hester2008], cỡ 30 phần trăm công suất này. Vậy sao xung đủ sức giữ cho tinh vân sáng. Gió hạt nhanh của nó chiếu sáng khí và đẩy khí ra ngoài; vì thế tinh vân lớn lên nhanh hơn lúc đầu (@ex:die-crab-age).

Bản ghi chu kì cũng cho biết tuổi của sao xung. Với một nam châm đang quay, chu kì dài ra sao cho $P \dot P$ gần như không đổi [@lorimer2004]. Khi đó $\mathrm{d}(P^2)/\mathrm{d}t = 2 P \dot P$ không đổi, và $P^2$ tăng đều theo thời gian. Nếu lúc sinh ra sao xung quay nhanh hơn nhiều so với bây giờ, tuổi của nó là $t = P^2 / (2 P \dot P)$, tức
$$
\tau_\mathrm{c} = \frac{P}{2 \dot P}.
$$ {#eq:die-characteristic-age}
Đây là tuổi đặc trưng. Nó cũng là thời gian sao xung cần để mất hết năng lượng quay với tốc độ hiện nay, $E_\mathrm{rot} / \dot E$. @sec:die-crab-lab tìm $\dot P$ của sao xung Con Cua từ bốn thập kỉ đo thời gian và đối chiếu tuổi này với 972 năm kể từ năm 1054.

## Hai sao xung quay quanh nhau

Năm 2003, người ta tìm thấy một sao xung chu kì $\qty{22.7}{ms}$ trên quỹ đạo chỉ 2,4 giờ quanh một sao neutron khác [@burgay2003]. Một năm sau, sao đồng hành cũng được thấy phát xung, với chu kì $\qty{2.8}{s}$ [@lyne2004]. Đó là cặp sao xung duy nhất từng biết, sao xung kép PSR J0737-3039.

Mỗi sao xung là một chiếc đồng hồ chuyển động nhanh trong trường hấp dẫn mạnh. Xung của nó tới sớm hay muộn một chút khi nó đi quanh quỹ đạo, nên quỹ đạo đo được tới vài mét. Quỹ đạo co lại khoảng 7 milimét mỗi ngày [@kramer2021]. Hai ngôi sao mất năng lượng vì sóng hấp dẫn, những gợn sóng của không gian mà @sec:die-black-holes sẽ gặp lại. Thuyết tương đối rộng của Einstein dự đoán quỹ đạo như vậy phải co nhanh đến đâu, và tốc độ đo được khớp với dự đoán tới cỡ một phần mười nghìn [@kramer2021]. Khoảng 85 triệu năm nữa hai ngôi sao sẽ va vào nhau [@burgay2003]. Những va chạm như vậy tạo ra một phần các nguyên tố nặng của @sec:die-supernovae.

::: check chk:die-neutron-stars
1. Theo @eq:die-sphere-density, một ngôi sao đặc lên bao nhiêu lần nếu bán kính co từ $\qty{6000}{km}$ xuống $\qty{12}{km}$ với cùng khối lượng?
2. Vì sao chu kì 33 mili giây của sao xung Con Cua loại bỏ khả năng đó là sao lùn trắng?
3. Điều gì có thể phân biệt bức tranh của Gold với một ngôi sao dao động?
4. Theo mô hình ngọn hải đăng, vì sao ta không thấy mọi sao xung trong thiên hà?
5. Một sao xung có $P = \qty{1}{s}$ và $\dot P = 1 \times 10^{-15}$. Hãy tìm tuổi đặc trưng của nó theo năm.
:::
