---
title: "Ngưỡng phản ứng: phản proton, bia cố định và máy va chạm"
source: content/R1-special-relativity/09-collisions-and-decays/03-cld-thresholds.md
source_hash: "8ed6ed1a"
translator: agent
reviewed_by: ""
---

Một phân rã biến khối lượng thành chuyển động. Một va chạm có thể làm điều ngược lại và tạo ra các hạt mới từ năng lượng của chuyển động. Không phải toàn bộ năng lượng ấy đều dùng được vào việc này, và khối lượng bất biến của @sec:cld-invariant-mass cho biết dùng được bao nhiêu.

## Ngưỡng của một phản ứng

Một hạt $a$ có khối lượng $m_a$ và động năng $K$ đập vào một hạt $b$ có khối lượng $m_b$ đang đứng yên. Chúng tạo ra một tập hợp các hạt có tổng khối lượng $\sum m_f$. Khối lượng bất biến của hệ trước và sau va chạm là như nhau. Sau va chạm, theo @eq:cld-mass-bound, nó ít nhất bằng $\sum m_f$. Vậy phản ứng chỉ có thể xảy ra khi khối lượng bất biến trước va chạm đạt tới $\sum m_f$.

::: derivation der:cld-threshold (Ngưỡng trên bia cố định)
Trước va chạm, tổng năng lượng là $E_a + m_b c^2$, và tổng động lượng là $\mathbf{p}_a$, động lượng của $a$. Theo @eq:cld-invariant-mass,

$$
(Mc^2)^2 = (E_a + m_b c^2)^2 - (p_a c)^2 = E_a^2 - (p_a c)^2 + 2E_a m_b c^2 + (m_b c^2)^2 .
$$

Theo @eq:emc-relation, $E_a^2 - (p_a c)^2 = (m_a c^2)^2$, nên

$$
(Mc^2)^2 = (m_a c^2)^2 + (m_b c^2)^2 + 2E_a m_b c^2 .
$$

Phản ứng cần $M \ge \sum m_f$. Đưa điều kiện này vào phương trình cuối rồi giải ra $E_a$:

$$
E_a \ge \frac{(\sum m_f)^2 - m_a^2 - m_b^2}{2 m_b}\,c^2 .
$$

Động năng là $K = E_a - m_a c^2$. Trừ hai vế cho $m_a c^2 = 2m_a m_b c^2/2m_b$. Tử số trở thành $(\sum m_f)^2 - (m_a + m_b)^2$, và

$$
K_\mathrm{th} = \frac{(\sum m_f)^2 - (m_a + m_b)^2}{2 m_b}\,c^2 .
$$ {#eq:cld-threshold}
:::

$K_\mathrm{th}$ là **năng lượng ngưỡng** của phản ứng: động năng nhỏ nhất của hạt chuyển động để phản ứng có thể xảy ra. Tại ngưỡng, $M = \sum m_f$, và theo @der:cld-not-sum các sản phẩm đứng yên trong hệ quy chiếu khối tâm. Trong phòng thí nghiệm, chúng cùng nhau bay đi với động lượng của $a$. Động năng của chúng là cái giá phải trả để động lượng được bảo toàn.

::: example ex:cld-antiproton (Ngưỡng tạo phản proton)
*Bài toán.* Một proton đập vào một proton đứng yên và tạo ra một phản proton theo phản ứng $\mathrm{p} + \mathrm{p} \to \mathrm{p} + \mathrm{p} + \mathrm{p} + \bar{\mathrm{p}}$. Năng lượng nghỉ của proton hay phản proton là $m_\mathrm{p} c^2 = \qty{938.272}{MeV}$. Tìm năng lượng ngưỡng.

*Lời giải.* Hai proton có $m_a = m_b = m_\mathrm{p}$, và các sản phẩm có $\sum m_f = 4m_\mathrm{p}$. Theo @eq:cld-threshold,

$$
K_\mathrm{th} = \frac{16 m_\mathrm{p}^2 - 4 m_\mathrm{p}^2}{2 m_\mathrm{p}}\,c^2 = 6 m_\mathrm{p} c^2 = 6 \times \qty{938.272}{MeV} = \qty{5.630}{GeV} .
$$

*Kiểm tra.* Tại ngưỡng, proton chuyển động có $E_a = 7 m_\mathrm{p} c^2$, nên $p_a c = \sqrt{49 - 1}\,m_\mathrm{p} c^2 = \qty{6500.5}{MeV}$. Theo @eq:cld-v-cm, hệ quy chiếu khối tâm chuyển động với tốc độ bằng $\sqrt{48}/8 = 0{,}866$ lần $c$, ứng với $\gamma = 2$. Bốn sản phẩm cùng đi với tốc độ này, mỗi hạt có năng lượng $2 m_\mathrm{p} c^2$. Tổng năng lượng của chúng là $8 m_\mathrm{p} c^2$, bằng tổng năng lượng trước va chạm, $7 m_\mathrm{p} c^2 + m_\mathrm{p} c^2$.
:::

Câu trả lời cho phần Dự đoán là phương án thứ ba: sáu lần năng lượng nghỉ của proton, chứ không phải hai. Trong \qty{5.630}{GeV}, chỉ \qty{1.877}{GeV} trở thành khối lượng của cặp hạt mới. Phần \qty{3.753}{GeV} còn lại là động năng của bốn hạt cùng nhau bay đi.

## Phản proton ở máy Bevatron

Đại học California xây một máy gia tốc proton ở Berkeley với mục tiêu vượt qua ngưỡng này. Máy Bevatron tăng tốc proton tới \qty{6.2}{GeV} [@chamberlain1955]. Trên một bia đứng yên, năng lượng đó cho $Mc^2 = \qty{3.893}{GeV}$, lớn hơn một chút so với $4 m_\mathrm{p} c^2 = \qty{3.753}{GeV}$ mà phản ứng cần.

Năm 1955, Owen Chamberlain, Emilio Segrè, Clyde Wiegand và Thomas Ypsilantis cho chùm tia đập vào một bia đồng [@chamberlain1955]. Các nucleon của đồng chuyển động bên trong hạt nhân, và một nucleon chuyển động ngược chiều chùm tia làm ngưỡng thấp hơn \qty{5.63}{GeV} một chút. Các nam châm lọc ra những hạt mang điện âm có cùng một động lượng, \qty{1.19}{GeV}/$c$. Gần như tất cả chúng là pion âm. Ở cùng một động lượng, các hạt có khối lượng khác nhau có tốc độ khác nhau. Theo @eq:emc-velocity, một pion có động lượng đó chuyển động với tốc độ $0{,}9932c$, còn một phản proton với tốc độ $0{,}7853c$. Trên quãng đường 12 m, pion mất 40,3 ns, còn phản proton mất 51,0 ns. Các ống đếm đo thời gian bay của mỗi hạt trên một quãng đường đã biết, và một ống đếm Cherenkov chỉ đáp ứng với một dải tốc độ hẹp đã xác nhận kết quả ấy. Những hạt vượt qua mọi phép thử đều có khối lượng của proton, trong phạm vi sai số của phép đo.

## Máy va chạm

Trên bia cố định, phần lớn năng lượng bị dùng để đẩy các sản phẩm đi theo. Hai chùm tia gặp nhau trực diện thì tránh được điều này. Nếu chúng có năng lượng $E$ bằng nhau và động lượng ngược chiều nhau, phòng thí nghiệm chính là hệ quy chiếu khối tâm. Ta gọi khối lượng bất biến của cặp va chạm, nhân với $c^2$, là năng lượng $E_\mathrm{cm}$ trong hệ quy chiếu khối tâm. Với hai chùm tia bằng nhau, và với một chùm tia năng lượng $E_a$ đập vào bia đứng yên,

$$
E_\mathrm{cm} = 2E , \qquad E_\mathrm{cm} = \sqrt{(m_a c^2)^2 + (m_b c^2)^2 + 2E_a m_b c^2} .
$$ {#eq:cld-ecm}

Dạng thứ hai suy ra từ @der:cld-threshold. Ở năng lượng cao, số hạng $2E_a m_b c^2$ chiếm ưu thế, và $E_\mathrm{cm}$ chỉ tăng theo căn bậc hai của $E_a$. Trong máy va chạm, nó tăng tỉ lệ thuận với $E$.

Máy va chạm tạo ra phản proton với năng lượng ít hơn nhiều. Bốn sản phẩm có thể đứng yên trong phòng thí nghiệm, nên mỗi chùm tia chỉ cần $E = 2 m_\mathrm{p} c^2$: động năng \qty{938}{MeV} cho mỗi chùm, so với \qty{5.630}{GeV} trên bia cố định.

Ở năng lượng cao, khoảng cách này trở nên khổng lồ. Năm 2011, Máy va chạm Hadron Lớn truyền cho mỗi proton \qty{3.5}{TeV}, nên $E_\mathrm{cm} = \qty{7}{TeV}$ [@mccauley2017]. Một chùm tia \qty{3.5}{TeV} đập vào các proton đứng yên chỉ đạt $E_\mathrm{cm} = \qty{81}{GeV}$, nhỏ hơn khối lượng của hạt Z. Để đạt \qty{7}{TeV} trên bia cố định, @eq:cld-ecm đòi hỏi $E_a = \qty{2.6e7}{GeV}$. Không máy nào trên Trái Đất cho được năng lượng đó. Tia vũ trụ có năng lượng như thế có tồn tại, nhưng rất hiếm.

Hạt Z cho thấy điều tương tự với electron. Năng lượng nghỉ của nó là \qty{91.188}{GeV} [@navas2024]. Một máy va chạm electron tạo ra nó với các chùm tia \qty{45.594}{GeV}. Một chùm positron đập vào các electron đứng yên sẽ cần $E_a = \qty{8.1e6}{GeV}$, vì electron làm bia quá nhẹ. @fig:cld-threshold so sánh hai loại máy.

::: figure fig:cld-threshold {fig=r1-09-threshold width=1 interactive=cld-threshold}
Năng lượng $E_\mathrm{cm}$ trong hệ quy chiếu khối tâm theo động năng của mỗi chùm proton, cả hai trục theo thang logarit. Đường phía trên là máy va chạm có hai chùm tia bằng nhau. Đường phía dưới là một chùm tia đập vào các proton đứng yên. Đường đứt nét đánh dấu $4 m_\mathrm{p} c^2 = \qty{3.753}{GeV}$, ngưỡng tạo phản proton: máy va chạm cắt nó tại \qty{0.938}{GeV}, bia cố định tại \qty{5.63}{GeV}. Các chấm đánh dấu máy Bevatron ở \qty{6.2}{GeV} và Máy va chạm Hadron Lớn năm 2011 ở \qty{3.5}{TeV}.
:::

Bia cố định vẫn còn được dùng. Một khối kim loại đặt nhiều hạt nhân trên đường đi của chùm tia hơn hẳn một chùm tia thứ hai, nên số va chạm nhiều hơn rất nhiều. Các chùm phản proton, kaon, muon và neutrino được tạo ra bằng cách cho proton đập vào bia. Lựa chọn tùy thuộc vào điều thí nghiệm cần: $E_\mathrm{cm}$ cao nhất, hay nhiều va chạm nhất.

::: check chk:cld-thresholds
1. Một electron và một positron va chạm trực diện, mỗi hạt có năng lượng \qty{1}{GeV}. $E_\mathrm{cm}$ bằng bao nhiêu? Khối lượng bất biến dành cho các hạt mới là bao nhiêu?
2. Một proton có động năng \qty{10}{GeV} đập vào một proton đứng yên. Tìm $E_\mathrm{cm}$.
3. Vì sao một chùm tia đập vào bia cố định phải mang động năng lớn hơn năng lượng nghỉ của các hạt mới, trong khi hai chùm tia bằng nhau trong máy va chạm chỉ cần đúng chừng ấy?
:::
