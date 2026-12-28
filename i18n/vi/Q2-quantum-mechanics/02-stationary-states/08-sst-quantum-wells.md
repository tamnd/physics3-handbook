---
title: Những cái giếng làm bằng tinh thể
source: content/Q2-quantum-mechanics/02-stationary-states/08-sst-quantum-wells.md
source_hash: "9f5d2c4e"
translator: agent
reviewed_by: ""
---

Chương này mở đầu bằng ánh sáng mà những lớp mỏng gali arsenua hấp thụ. Bây giờ bạn đã có đủ công cụ để tính các vạch của nó. Đây là một phép thử khó, vì trong phép tính không có con số nào được chỉnh cho khớp với các vạch.

## Một chiếc bánh kẹp với hai cái giếng

Một lớp gali arsenua, GaAs, nằm giữa hai lớp của một tinh thể khác, trong đó một phần gali được thay bằng nhôm. Các nguyên tử của hai tinh thể nằm trên hai mạng gần như giống hệt nhau, nên tinh thể này mọc tiếp trên tinh thể kia mà không có chỗ đứt.

Trong một tinh thể lạnh và ở trong tối, mọi electron đều nằm trong các liên kết. Muốn bứt một electron ra khỏi liên kết để nó đi lại được, ta phải tốn một năng lượng nhất định $E_\mathrm{g}$. Với GaAs ở $\qty{2}{K}$, năng lượng ấy là $\qty{1.519}{eV}$. Trong tinh thể có nhôm, nó lớn hơn khoảng $\qty{0.25}{eV}$. Vậy một electron tự do có năng lượng thấp hơn khi ở trong lớp mỏng. Với nó, lớp mỏng là một cái giếng sâu $\qty{0.155}{eV}$ (@fig:sst-sandwich). Một lớp như thế gọi là **giếng lượng tử**.

Electron để lại một chỗ trống phía sau, gọi là lỗ trống. Các electron khác lần lượt chuyển vào chỗ ấy, nên lỗ trống cũng đi lại được, như một hạt mang điện dương. Với lỗ trống, lớp mỏng là một cái giếng thứ hai, với phần độ sâu còn lại là $\qty{0.095}{eV}$.

Còn một điều nữa thay đổi. Các nguyên tử của tinh thể tác dụng lên electron ở mỗi bước đi của nó. Với độ gần đúng tốt, có thể gói tất cả vào một con số: electron đáp lại một lực như thể nó có khối lượng khác. Trong GaAs, *khối lượng hiệu dụng* này là $0{,}067\,m_\mathrm{e}$ với electron và khoảng $0{,}38\,m_\mathrm{e}$ với lỗ trống, theo phương vuông góc với lớp. Các tập về chất rắn giải thích vì sao. Ở đây ta lấy hai khối lượng ấy từ những phép đo khác.

::: figure fig:sst-sandwich {fig=q2-02-sandwich width=1}
Các năng lượng theo phương vuông góc với một lớp $\qty{14}{nm}$. Đường trên là năng lượng thấp nhất của một electron tự do, đường dưới là năng lượng cao nhất của một electron trong liên kết. Ánh sáng đưa electron từ một mức của giếng dưới lên mức cùng số thứ tự trong giếng trên. Giếng dưới lộn ngược: chỗ trống càng nằm sâu, việc tạo ra nó càng tốn năng lượng.
:::

## Từ các mức đến ánh sáng

Một photon bị hấp thụ phải trả cho ba thứ: cho liên kết, cho mức của electron và cho mức của lỗ trống. Vậy
$$ hf = E_\mathrm{g} + E_n^\mathrm{e} + E_n^\mathrm{h} . $$ {#eq:sst-photon}
Số $n$ của hai bên giống nhau. Ánh sáng chỉ nâng electron lên, nó không đẩy electron dọc theo $x$. Vì thế hình dạng mới phải chồng phủ lên hình dạng cũ. Hai trạng thái của một hộp có số khác nhau thì không chồng phủ, như bạn đã thấy trong @eq:sst-orthonormal. Với các giếng hữu hạn ở đây, điều đó gần đúng.

::: example ex:sst-gaas (Một lớp dày mười nanômét)
Một lớp GaAs dày $\qty{10}{nm}$. Hãy tìm năng lượng thấp nhất của một electron trong đó, và so sánh với một hộp có vách cứng.

Khối lượng là $m = 0{,}067\,m_\mathrm{e} = \qty{6.10e-32}{kg}$ và độ sâu là $U_0 = \qty{0.155}{eV}$. Theo @eq:sst-circle, bán kính của đường tròn là $z_0 = 2{,}61$. Vòng lặp của @eq:sst-iterate cho trạng thái thứ nhất $z_1 = 1{,}125$. Vậy
$$ E_1 = U_0\left(\frac{z_1}{z_0}\right)^2 = \qty{28.8}{meV} . $$
Với vách cứng, ta được $\qty{56.1}{meV}$, gần gấp đôi. Các đuôi vươn $\qty{2.1}{nm}$ vào hai bên vách, nên chỗ của electron rộng hơn nhiều so với bề dày của lớp. Với một giếng như vậy, cái hộp cứng là một mô hình kém.
:::

@tbl:sst-dingle và @fig:sst-dingle-model so sánh các vạch của hai lớp mỏng với @eq:sst-photon.

| Lớp | $n$ | Tính | Đo | Tính, kể từ vạch 1 | Đo, kể từ vạch 1 |
| --- | --- | --- | --- | --- | --- |
| $\qty{14}{nm}$ | 1 | 1540 | 1529 | 0 | 0 |
| | 2 | 1602 | 1588 | 62 | 59 |
| | 3 | 1692 | 1679 | 152 | 150 |
| $\qty{21}{nm}$ | 1 | 1530 | 1517 | 0 | 0 |
| | 2 | 1562 | 1546 | 32 | 29 |
| | 3 | 1615 | 1592 | 85 | 75 |
| | 4 | 1682 | 1651 | 152 | 134 |

: Các vạch của hai lớp, tính bằng meV: tính theo @eq:sst-photon và đo bởi Dingle và các cộng sự [@dingle1974]. Các giá trị đo được đọc từ một bản vẽ lại của hình, chính xác đến khoảng $\qty{2}{meV}$. {#tbl:sst-dingle}

::: figure fig:sst-dingle-model {fig=q2-02-dingle-model width=1}
Các vạch đo được (chấm) và các vạch tính được (gạch ngắn) của hai lớp, kể từ vạch thứ nhất của mỗi lớp.
:::

## Mô hình bỏ qua điều gì

Các vạch tính được đều cao hơn, từ 11 đến $\qty{31}{meV}$. Trước hết hãy nhìn các vạch thứ nhất. Ở hai lớp, chúng cao hơn 11 và $\qty{13}{meV}$. Mô hình coi electron và lỗ trống như hai kẻ xa lạ. Nhưng điện tích của chúng trái dấu, và chúng hút nhau. Cặp ấy có năng lượng thấp hơn hai hạt ở xa nhau. Trong các lớp mỏng GaAs, những thí nghiệm khác tìm được khoảng $\qty{10}{meV}$ cho phần này. Đó là phần lớn chỗ chênh lệch, và nó gần như nhau với mọi vạch.

Khi bạn tính kể từ vạch thứ nhất, phần này mất đi, như trong hai cột cuối. Khi đó lớp $\qty{14}{nm}$ khớp trong phạm vi $\qty{3}{meV}$. Với một giếng vuông và hai con số cho khối lượng, đó là một thành công thật sự.

Lớp $\qty{21}{nm}$ kém hơn. Các khoảng cách tính được lớn hơn từ 10 đến 13 phần trăm. Năng lượng trong giếng giảm gần như theo $1/L^2$. Vậy nếu lớp ấy dày hơn 6 phần trăm so với con số đã công bố, chỗ chênh lệch sẽ biến mất. Có thể đó là nguyên nhân, nhưng ngồi ở đây ta không biết được. Ở phần cao của giếng, mô hình còn có những khuyết điểm của riêng nó. Khối lượng hiệu dụng không như nhau ở mọi năng lượng, và trong hai bên vách nó cũng khác. Một so sánh trung thực nói ra điều này, và không giấu nó bằng cách chọn lại các con số.

Ngày nay, những lớp như thế nằm trong laser của máy đọc mã vạch, và trong những laser gửi ánh sáng qua sợi quang của internet. Nhà sản xuất chọn màu của ánh sáng bằng bề dày của lớp. Các nguyên tử vẫn như cũ, và chỉ bề rộng của cái hộp thay đổi.

::: check chk:sst-quantum-wells
1. Một nhà sản xuất muốn một giếng GaAs phát ra ánh sáng có bước sóng dài hơn. Lớp ấy phải dày hơn hay mỏng hơn?
2. Vì sao electron làm năng lượng của photon tăng lên nhiều hơn lỗ trống?
3. Một lớp dày $\qty{400}{nm}$. Hai mức đầu tiên của electron cách nhau khoảng bao nhiêu? Vì sao Dingle không thấy các vạch riêng rẽ ở đó?
:::
