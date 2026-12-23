---
title: Năng lượng của phân rã
source: content/Q1-modern-physics/07-radioactivity/05-dcy-energy.md
source_hash: "7ac2ebbc"
translator: agent
reviewed_by: ""
---

Hạt alpha của poloni 210 bay ra với $\qty{5.30}{MeV}$, gấp một triệu lần năng lượng mà một phân tử nhận được trong phản ứng hoá học. Năng lượng ấy từ đâu ra? Hạt nhân trả cho nó bằng khối lượng. Khối lượng của các nguyên tử trước và sau phân rã, đo chính xác tới một phần triệu của một phần trăm, cho biết trước năng lượng của phân rã. Mục này tính năng lượng ấy cho phân rã alpha và phân rã beta, và thấy rằng phân rã beta cần đến một hạt chưa ai từng thấy.

## Năng lượng toả ra Q tính từ khối lượng

Phân rã chỉ xảy ra được nếu tổng khối lượng của các sản phẩm nhỏ hơn khối lượng của hạt nhân mẹ. Phần khối lượng bị hụt đi xuất hiện dưới dạng động năng. Năng lượng này là **năng lượng toả ra Q** của phân rã. Với phân rã alpha,

$$
Q_\alpha = \left[M(Z, A) - M(Z - 2, A - 4) - M(^{4}\mathrm{He})\right]c^2,
$$ {#eq:dcy-q-alpha}

và với phân rã beta trừ,

$$
Q_{\beta^-} = \left[M(Z, A) - M(Z + 1, A)\right]c^2.
$$ {#eq:dcy-q-beta}

Ở đây $M$ là khối lượng của nguyên tử trung hoà, như trong các bảng của Atomic Mass Evaluation [@wang2021]. Trong cả hai phương trình, số electron ở hai vế bằng nhau, nên có thể dùng khối lượng nguyên tử thay cho khối lượng hạt nhân. Trong phân rã beta trừ, nguyên tử con có nhiều hơn nguyên tử mẹ một electron, và electron phát ra bù vào chỗ đó. Năng lượng liên kết của các electron nhiều nhất chỉ vài keV, và ta bỏ qua chúng. Phân rã có $Q < 0$ hoàn toàn không thể xảy ra.

Các bảng cho độ dư khối (mass excess) $\Delta = (M - A\,\mathrm{u})c^2$ tính bằng keV, nhờ đó @eq:dcy-q-alpha trở thành tổng của ba con số. Bộ dữ liệu `ame2020` chứa các giá trị này, và Chương 6 đã dùng nó để tính năng lượng liên kết (@sec:rth-protons-neutrons).

::: example ex:dcy-polonium-q (Phân rã alpha của poloni 210)
Poloni 210 phân rã thành chì 206 và hạt alpha. Theo AME2020 [@wang2021], độ dư khối của poloni 210 là $\qty{-15953.1}{keV}$, của chì 206 là $\qty{-23785.5}{keV}$ và của heli 4 là $\qty{2424.9}{keV}$. Tìm năng lượng toả ra Q và năng lượng của hạt alpha.

Theo @eq:dcy-q-alpha, $Q_\alpha = -15953{,}1 + 23785{,}5 - 2424{,}9 = \qty{5407.5}{keV}$. Hạt nhân chì giật lùi với động lượng bằng động lượng của hạt alpha, nên năng lượng được chia theo tỉ lệ nghịch với khối lượng. Hạt alpha nhận $K_\alpha = Q_\alpha\, M_{\mathrm{Pb}}/(M_{\mathrm{Pb}} + M_{\mathrm{He}}) = \qty{5407.5}{keV} \times 205{,}974/209{,}977 = \qty{5304.5}{keV}$. Chì giữ lại $\qty{103.1}{keV}$, đủ để bật nó ra khỏi bề mặt nguồn.
:::

Mọi hạt alpha của poloni 210 đều có đúng năng lượng này, vì hai vật chỉ chia một năng lượng toả ra Q cố định theo một cách duy nhất. Đó là lí do các vết alpha trên @fig:dcy-opening dừng lại ở vài độ dài nhất định, mỗi độ dài ứng với một chất phát alpha trong nguồn.

## Phân rã alpha nhanh và phân rã alpha chậm

Năm 1911, Geiger và Nuttall nhận thấy rằng các chất phát alpha có quãng chạy dài nhất thì có thời gian sống ngắn nhất [@geiger1911]. Quy luật này mạnh hơn nhiều so với những gì các quãng chạy gợi ra. Trong các đồng vị chẵn của poloni, $Q_\alpha$ tăng từ $\qty{5.22}{MeV}$ đến $\qty{8.95}{MeV}$, chưa tới hai lần. Trên cùng khoảng ấy, chu kì bán rã giảm từ 2,9 năm xuống $\qty{0.29}{\micro s}$, tức giảm $10^{14}$ lần, @fig:dcy-geiger-nuttall. Lôgarit của chu kì bán rã nằm gần như trên một đường thẳng theo $1/\sqrt{Q_\alpha}$.

::: figure fig:dcy-geiger-nuttall {fig=q1-07-geiger-nuttall width=0.8}
Quy tắc Geiger-Nuttall cho các đồng vị chẵn của poloni. Các chu kì bán rã lấy từ NUBASE2020 [@kondev2021], còn năng lượng toả ra Q tính từ các khối lượng của AME2020 [@wang2021]. Đường thẳng là đường khớp bình phương tối thiểu; chu kì bán rã trải qua 14 bậc luỹ thừa của mười.
:::

Không có bức tranh cổ điển nào giải thích được quy tắc này. Hạt alpha bị nhốt bên trong hàng rào Coulomb, tức bức tường lực đẩy Coulomb, cao khoảng $\qty{26}{MeV}$, cao hơn năng lượng của nó rất nhiều. Theo vật lí cổ điển, nó không bao giờ thoát ra được. Cơ học lượng tử cho phép nó xuyên hầm qua hàng rào, và một thay đổi nhỏ của năng lượng làm xác suất xuyên hầm thay đổi rất lớn. Gamow tìm ra cách giải thích này năm 1928 [@gamow1928], và Chương 13 sẽ tính toán nó.

## Phổ beta và neutrino

Thoạt đầu, phân rã beta trông giống phân rã alpha, chỉ khác là hạt bay ra là electron. Nếu chỉ một electron và một hạt nhân con chia nhau $Q_{\beta^-}$, mọi electron sẽ bay ra với cùng một năng lượng. Năm 1914, Chadwick đếm các electron của một nguồn beta ở từng mức năng lượng và thấy điều khác hẳn [@chadwick1914]. Năng lượng trải liên tục trên cả một khoảng, từ không lên tới một điểm cuối. Điểm cuối bằng năng lượng toả ra Q, nếu bỏ qua động năng giật lùi rất nhỏ của hạt nhân con.

Phần năng lượng còn thiếu đã mất đi dưới dạng tia gamma, hay bị mang đi theo cách nào khác? Năm 1927, Ellis và Wooster đặt một nguồn bitmut 210, khi ấy gọi là radi E, vào nhiệt lượng kế và đo nhiệt lượng toả ra từ các phân rã của nó [@ellis1927]. Một lớp chì dày chặn mọi electron. Nhiệt lượng đo được là $\qty{0.344(40)}{MeV}$ cho mỗi phân rã, gần với năng lượng trung bình của phổ. Nếu mỗi phân rã giải phóng năng lượng ở điểm cuối, nhiệt lượng phải là $\qty{1.16}{MeV}$, tức năng lượng toả ra Q tính từ các khối lượng ngày nay. Vậy sự trải rộng của năng lượng là có thật, và một phần năng lượng đã rời nhiệt lượng kế mà không để lại dấu vết.

Năm 1930, trong một bức thư gửi tới một hội nghị của các nhà vật lí, Pauli đề xuất một lối thoát [@brown1978]. Cùng với mỗi electron, một hạt trung hoà có khối lượng rất nhỏ cũng bay ra và mang theo phần năng lượng còn lại. Ba vật có thể chia một năng lượng cố định theo nhiều cách, nên năng lượng của electron trải rộng. Fermi đặt tên cho hạt này là **neutrino**, nghĩa là hạt trung hoà nhỏ, và năm 1934 xây dựng lí thuyết phân rã beta dựa trên nó. Ngày nay ta viết phân rã beta trừ với một phản neutrino:

$$
{}^{A}_{Z}\mathrm{X} \to {}^{A}_{Z+1}\mathrm{Y} + e^- + \bar{\nu}.
$$ {#eq:dcy-beta-neutrino}

Neutrino tương tác với vật chất hiếm đến mức phần lớn chúng đi xuyên qua cả Trái Đất. Năm 1956, Cowan, Reines và nhóm của họ bắt được phản neutrino từ một lò phản ứng hạt nhân [@cowan1956], 26 năm sau bức thư của Pauli.

::: figure fig:dcy-tritium-spectrum {fig=q1-07-tritium-spectrum width=0.8}
Phổ beta của triti, tính theo dạng phổ cho phép trong lí thuyết của Fermi với điểm cuối $Q_{\beta^-} = \qty{18.59}{keV}$ lấy từ AME2020 [@wang2021]. Năng lượng trung bình là $\qty{5.7}{keV}$, chưa tới một phần ba $Q_{\beta^-}$. Nếu không có neutrino, mọi electron sẽ nằm trên một vạch duy nhất ở điểm cuối.
:::

## Các vạch gamma

Sau phân rã alpha hay beta, hạt nhân con thường ở trạng thái kích thích. Nó chuyển về trạng thái cơ bản và phát phần năng lượng chênh lệch dưới dạng tia gamma, giống như nguyên tử phát ánh sáng. Năng lượng của các trạng thái hoàn toàn xác định, nên tia gamma xuất hiện thành các vạch sắc nét. Coban 60 là ví dụ tiêu biểu. Phân rã beta của nó, với $Q_{\beta^-} = \qty{2822.8}{keV}$ [@wang2021], hầu như luôn dẫn tới một trạng thái của niken 60 ở $\qty{2505.7}{keV}$. Các electron nhận nhiều nhất $\qty{317}{keV}$. Sau đó hạt nhân niken chuyển về trạng thái cơ bản qua hai bước và lần lượt phát ra hai tia gamma, $\qty{1173.2}{keV}$ và $\qty{1332.5}{keV}$ [@browne2013]. Ở khắp nơi, hai vạch của coban 60 được dùng để hiệu chuẩn máy dò gamma.

::: check chk:dcy-energy
1. Vì sao ta được dùng khối lượng của các nguyên tử trung hoà trong @eq:dcy-q-beta, dù hạt nhân không mất electron nào?
2. Hai chất phát alpha có $Q_\alpha = \qty{5}{MeV}$ và $\qty{8}{MeV}$. Theo đường thẳng trên @fig:dcy-geiger-nuttall, chất nào có chu kì bán rã ngắn hơn, và ngắn hơn khoảng bao nhiêu lần?
3. Vì sao phổ beta liên tục có nghĩa là phải có hạt thứ ba, trong khi mọi hạt alpha của poloni 210 đều có cùng một năng lượng?
:::
