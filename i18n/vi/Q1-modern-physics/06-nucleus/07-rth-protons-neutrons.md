---
title: Proton, neutron và khối lượng hạt nhân
source: content/Q1-modern-physics/06-nucleus/07-rth-protons-neutrons.md
source_hash: "849e8d51"
translator: agent
reviewed_by: ""
---

Hạt nhân vàng có điện tích $79e$, nhưng khối lượng của nó gấp 197 lần khối lượng nguyên tử hiđrô. Nếu hạt nhân chỉ chứa các hạt của hiđrô, nó sẽ mang điện tích 197. Vậy cái gì mang 118 đơn vị khối lượng còn lại? Mục này lần theo câu trả lời, từ khối lượng của từng nguyên tử riêng lẻ năm 1919 tới neutron năm 1932. Sau đó nó cân các hạt nhân bằng số liệu khối lượng ngày nay, và thấy hạt nhân nhẹ hơn tổng các phần tạo nên nó.

## Đồng vị

Khối lượng nguyên tử trong hoá học là giá trị trung bình trên rất nhiều nguyên tử, nên nó không cho biết một nguyên tử nặng bao nhiêu. Năm 1919, Francis Aston chế tạo một khối phổ kế phân loại từng ion theo khối lượng. Điện trường và từ trường làm các ion đi cong, và mỗi khối lượng rơi vào một vạch riêng trên kính ảnh. Aston thấy khối lượng các nguyên tử gần với số nguyên, theo thang trong đó oxi bằng 16 [@aston1920]. Hiđrô, với 1,008, là ngoại lệ rõ ràng. Neon có khối lượng nguyên tử 20,2 nhưng cho hai vạch, ở 20 và 22. Clo, với 35,5, là hỗn hợp các nguyên tử khối lượng 35 và 37.

Những nguyên tử có cùng điện tích hạt nhân nhưng khác khối lượng là các **đồng vị** của một nguyên tố. Chúng có cùng các electron, nên cùng tính chất hoá học, và nằm ở cùng một ô trong bảng tuần hoàn. Số nguyên gần nhất với khối lượng nguyên tử tính theo đơn vị $m_\mathrm{u}$ là **số khối** $A$ của nguyên tử đó. Hạt nhân có điện tích $Ze$ và khối lượng gần bằng $A$ lần khối lượng nguyên tử hiđrô.

## Neutron

Trước năm 1932, giả thuyết đơn giản nhất là hạt nhân chứa $A$ proton và $A - Z$ electron. Các electron sẽ trung hoà một phần điện tích mà hầu như không thêm khối lượng. Giả thuyết này gặp khó khăn, và một thí nghiệm đã thay thế nó.

Năm 1930, Bothe và Becker thấy berili bị hạt alpha của poloni bắn phá phát ra một bức xạ xuyên qua được lớp chì dày. Đầu năm 1932, Irène Curie và Frédéric Joliot thấy bức xạ này làm bật proton ra khỏi sáp parafin, với tốc độ gần tới $\qty{3e7}{m/s}$. Họ cho rằng bức xạ đó là tia gamma. James Chadwick làm lại thí nghiệm ở Cambridge và đo được tốc độ tới khoảng $\qty{3.2e7}{m/s}$ [@chadwick1932]. Muốn truyền cho proton năng lượng lớn như vậy, tia gamma phải có khoảng $\qty{52}{MeV}$. Khi đó cùng tia gamma ấy chỉ truyền được cho hạt nhân nitơ tối đa khoảng $\qty{0.4}{MeV}$. Nhưng một số hạt nhân nitơ mà Chadwick quan sát tạo ra số ion ít nhất gấp ba lần mức mà hạt nhân như thế có thể tạo ra.

Chadwick chứng tỏ rằng một hạt trung hoà có khối lượng xấp xỉ khối lượng proton giải thích được cả hai loại giật lùi. Vật khối lượng $m$ va chạm trực diện với vật khối lượng $M$ đang đứng yên sẽ truyền cho vật này phần $4mM/(m + M)^2$ năng lượng của mình. Với $M = m$ phần này bằng 1, nên hạt nặng bằng proton truyền toàn bộ năng lượng cho proton. Ông đặt tên hạt này là **neutron**, và viết phản ứng là

$$
{}^{9}_{4}\mathrm{Be} + {}^{4}_{2}\mathrm{He} \to {}^{12}_{6}\mathrm{C} + {}^{1}_{0}\mathrm{n}.
$$ {#eq:rth-chadwick}

Neutron không mang điện, và khối lượng của nó là $\qty{1.008665}{u}$, lớn hơn khối lượng proton một chút, @sec:fst-units.

Hạt nhân chứa $Z$ proton và $N$ neutron, gọi chung là các nucleon. Số khối là tổng số nucleon, $A = Z + N$. Hạt nhân được kí hiệu là ${}^{A}_{Z}\mathrm{X}$, hoặc ${}^{A}\mathrm{X}$, vì kí hiệu X của nguyên tố đã xác định $Z$. Vàng 197 có 79 proton và 118 neutron. Các đồng vị có cùng $Z$ và khác $N$. @fig:rth-nuclide-chart đặt mọi hạt nhân đã biết khối lượng lên một biểu đồ $N$ theo $Z$. Các hạt nhân nhẹ nằm gần đường $N = Z$, còn hạt nhân nặng chứa nhiều neutron hơn proton: chì 208 có $N/Z = 1{,}54$.

::: figure fig:rth-nuclide-chart {fig=q1-06-nuclide-chart width=1}
Bảng các hạt nhân: 2550 hạt nhân mà AME2020 cho khối lượng từ phép đo, không phải từ ước lượng [@wang2021; @huang2021]. Mỗi chấm là một hạt nhân có $Z$ proton và $N$ neutron. Bộ dữ liệu là `data/Q1/ame2020`.
:::

## Khối lượng hạt nhân

Hạt nhân được giữ gắn kết, nên muốn tách nó ra phải tốn năng lượng. Theo $E = mc^2$, @eq:fst-rest-energy, các phần khi đó phải nặng hơn toàn thể. Ngày nay khối lượng của phần lớn nguyên tử bền đã được biết với độ chính xác vài keV hoặc tốt hơn. Bảng đánh giá khối lượng nguyên tử năm 2020, AME2020, tập hợp các khối lượng này [@wang2021]. Khối lượng được cho đối với nguyên tử trung hoà, kể cả các electron, theo đơn vị $m_\mathrm{u}$ ở @eq:fst-mass-unit.

Xét nguyên tử có $Z$ proton và $N$ neutron, khối lượng $m(A, Z)$. Các phần của nó là $Z$ nguyên tử hiđrô 1 và $N$ neutron. **Độ hụt khối** là khối lượng bị mất đi khi các phần này kết hợp lại:

$$
\Delta m = Zm(^{1}\mathrm{H}) + Nm_\mathrm{n} - m(A, Z).
$$ {#eq:rth-mass-defect}

$Z$ electron của các nguyên tử hiđrô bù trừ cho $Z$ electron của nguyên tử. Năng lượng liên kết các electron được bỏ qua, vì chúng nhỏ hơn $\qty{1}{MeV}$ ngay cả với urani. Năng lượng $\Delta m\,c^2$ là năng lượng liên kết $B$ của hạt nhân, tức năng lượng cần để tách hạt nhân thành các proton và neutron tự do.

::: example ex:rth-helium-binding (Năng lượng liên kết của heli 4)
AME2020 cho $m(^{1}\mathrm{H}) = \qty{1.007825031898}{u}$, $m_\mathrm{n} = \qty{1.00866491590}{u}$ và $m(^{4}\mathrm{He}) = \qty{4.00260325413}{u}$ [@wang2021]. Tìm năng lượng liên kết của heli 4 và phần năng lượng ứng với mỗi nucleon.

*Lời giải.* Theo @eq:rth-mass-defect, $\Delta m = 2 \times \qty{1.007825031898}{u} + 2 \times \qty{1.00866491590}{u} - \qty{4.00260325413}{u} = \qty{0.0303766}{u}$. Con số này bằng 0,76 phần trăm khối lượng. Với $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$, $B = \qty{28.296}{MeV}$, và $B/A = \qty{7.074}{MeV}$ cho mỗi nucleon. Năng lượng liên kết của electron trong hiđrô là $\qty{13.6}{eV}$, nên nucleon bị liên kết chặt hơn electron khoảng nửa triệu lần.
:::

@fig:rth-binding vẽ $B/A$ cho mọi hạt nhân trong AME2020. Nó tăng vọt từ $\qty{1.112}{MeV}$ ở hiđrô 2 lên $\qty{7.074}{MeV}$ ở heli 4. Giá trị cao nhất là $\qty{8.7946}{MeV}$ ở niken 62, nhỉnh hơn sắt 56 với $\qty{8.7904}{MeV}$. Từ đó nó giảm chậm: urani 238 có $\qty{7.570}{MeV}$. Với các hạt nhân có trong tự nhiên nặng hơn cacbon 12, $B/A$ nằm giữa 7,4 và $\qty{8.8}{MeV}$.

::: figure fig:rth-binding {fig=q1-06-binding width=1}
Năng lượng liên kết trên mỗi nucleon, $B/A$, của 2548 hạt nhân có $A \ge 2$ mà AME2020 cho khối lượng từ phép đo [@wang2021]. Các hạt nhân ở xa phần giữa của dải trên @fig:rth-nuclide-chart nằm dưới đỉnh đường cong.
:::

Việc $B/A$ gần như bằng nhau ở mọi hạt nhân cho thấy mỗi nucleon chỉ liên kết với các nucleon lân cận. Nếu mỗi nucleon hút tất cả các nucleon khác, $B$ sẽ tăng theo $A^2$. Lực giữa các nucleon có tầm tác dụng ngắn, vài femtômét, như @sec:rth-size đã tìm ra. Đường cong còn cho biết năng lượng hạt nhân đến từ đâu. Các hạt nhân nhẹ hợp lại thành hạt nhân nặng hơn thì đi lên trên đường cong, và các hạt nhân nặng tách ra cũng vậy. Trong cả hai trường hợp, năng lượng được giải phóng. H1 trình bày các quá trình này.

## Khối lượng riêng của vật chất hạt nhân

Theo @eq:rth-radius-law, thể tích hạt nhân tỉ lệ với $A$, và theo @fig:rth-binding, khối lượng của nó gần bằng $A\,m_\mathrm{u}$. Vậy mọi hạt nhân có khối lượng riêng xấp xỉ như nhau.

::: example ex:rth-density (Khối lượng riêng của hạt nhân)
Tìm khối lượng riêng của vật chất hạt nhân với $r_0 = \qty{1.2248}{fm}$ ở @sec:rth-size.

*Lời giải.* Mỗi nucleon chiếm thể tích $\frac{4}{3}\pi r_0^3 = \qty{7.697}{fm^3}$, nên có 0,130 nucleon trong mỗi $\mathrm{fm^3}$. Khối lượng riêng là
$$
\rho = \frac{m_\mathrm{u}}{\frac{4}{3}\pi r_0^3} = \frac{\qty{1.6605e-27}{kg}}{\qty{7.697e-45}{m^3}} = \qty{2.16e17}{kg/m^3}.
$$
Khối lượng riêng này lớn gấp $2{,}2 \times 10^{14}$ lần khối lượng riêng của nước. Một thìa cà phê $\qty{5}{cm^3}$ vật chất hạt nhân sẽ có khối lượng $\qty{1.1e12}{kg}$. Những vật thể lớn duy nhất có khối lượng riêng này là sao neutron.
:::

Nguyên tử vàng có đường kính khoảng $\qty{0.32}{nm}$, còn hạt nhân của nó khoảng $\qty{14}{fm}$, tỉ số cỡ 23 000. Hạt nhân chứa 99,98 phần trăm khối lượng trong $10^{-13}$ thể tích. Đó là nguyên tử mà các hạt alpha của Rutherford đã tìm thấy.

::: check chk:rth-protons-neutrons
1. Urani 238 chứa bao nhiêu proton và bao nhiêu neutron?
2. Vì sao khối lượng các electron triệt tiêu nhau trong @eq:rth-mass-defect?
3. Sắt 56 có $B/A = \qty{8.79}{MeV}$. Tìm năng lượng liên kết của nó.
:::
