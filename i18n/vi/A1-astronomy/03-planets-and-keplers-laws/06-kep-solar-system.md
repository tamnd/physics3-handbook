---
title: Một chuyến đi qua Hệ Mặt Trời
source: content/A1-astronomy/03-planets-and-keplers-laws/06-kep-solar-system.md
source_hash: "8036a10d"
translator: agent:m1ch08
reviewed_by: ""
---

Hệ Mặt Trời có những gì? Các quỹ đạo và các khối lượng của những mục trước cho bản đồ của hệ tính bằng đơn vị thiên văn và kilôgam. Tám hành tinh chia thành hai họ. Giữa chúng và ở bên ngoài chúng là những bầy vật thể nhỏ, và các bầy này mang dấu vết của định luật thứ ba. Cuối mục là câu hỏi hành tinh là gì, điều mà các nhà thiên văn đã giải quyết bằng một cuộc bỏ phiếu năm 2006.

## Hành tinh đá và hành tinh khổng lồ

Một hành tinh được làm bằng gì? Khối lượng của hành tinh đến từ các vệ tinh của nó hoặc từ một tàu vũ trụ bay ngang qua, @sec:kep-weighing. Bán kính đến từ kích thước góc và khoảng cách tính bằng mét. Hai đại lượng này cho khối lượng riêng trung bình,
$$ \rho = \frac{M}{\tfrac43\pi R^3} , $$ {#eq:kep-density}
với $R$ là bán kính trung bình. Khối lượng riêng trả lời câu hỏi đó, vì đá, sắt, băng và khí có khối lượng riêng rất khác nhau.

::: example ex:kep-jupiter-density (Khối lượng riêng của Sao Mộc)
Sao Mộc có khối lượng $M = \qty{1.898e27}{kg}$ từ các vệ tinh của nó và bán kính trung bình $R = \qty{69911}{km}$ [@jplplanphys2026]. Tìm khối lượng riêng trung bình của nó và so sánh với nước, $\qty{1000}{kg/m^3}$.

Thể tích là $\tfrac43\pi(\qty{6.9911e7}{m})^3 = \qty{1.431e24}{m^3}$, nên theo @eq:kep-density
$$ \rho = \frac{\qty{1.898e27}{kg}}{\qty{1.431e24}{m^3}} = \qty{1326}{kg/m^3} . $$
Sao Mộc chỉ đặc hơn nước một phần ba, dù nó nặng gấp 318 lần Trái Đất.
:::

@fig:kep-densities đặt các hành tinh trên cùng một đồ thị. Sao Thủy, Sao Kim, Trái Đất và Sao Hỏa, các hành tinh đá, có từ $\qty{3900}{kg/m^3}$ đến $\qty{5500}{kg/m^3}$. Đá của vỏ Trái Đất có khoảng $\qty{2700}{kg/m^3}$ đến $\qty{3300}{kg/m^3}$. Vậy bên trong các hành tinh đá phải có thứ gì đó đặc hơn: lõi sắt, và đá bị chính sức nặng của nó nén lại. Trái Đất, với $\qty{5513}{kg/m^3}$, là hành tinh đặc nhất. Sao Mộc, Sao Thổ, Sao Thiên Vương và Sao Hải Vương, các hành tinh khổng lồ, có từ $\qty{690}{kg/m^3}$ đến $\qty{1640}{kg/m^3}$. Chúng chủ yếu là hiđrô và heli, hai chất khí nhẹ nhất, vì thế một vật nặng gấp 318 lần Trái Đất lại có thể kém đặc hơn. Sao Thổ, với $\qty{687}{kg/m^3}$, kém đặc hơn nước. Các hành tinh lùn Ceres, Pluto và Eris, khoảng $\qty{1850}{kg/m^3}$ đến $\qty{2300}{kg/m^3}$, là hỗn hợp của đá và băng.

::: figure fig:kep-densities {fig=a1-03-densities width=0.8}
Khối lượng riêng trung bình của các hành tinh, của các hành tinh lùn Ceres, Pluto và Eris (vòng tròn rỗng) và của Mặt Trăng. Khối lượng riêng được vẽ theo bán kính trung bình trên thang logarit [@jplplanphys2026; @jplsatphys2026]. Các hành tinh đá nằm cao ở bên trái, các hành tinh khổng lồ nằm thấp ở bên phải. Chỉ có Sao Thổ nằm dưới đường chấm chấm của nước.
:::

Hai họ hành tinh cũng nằm ở hai nơi. Các hành tinh đá ở trong vòng $\qty{1.7}{au}$ quanh Mặt Trời. Các hành tinh khổng lồ ở từ $\qty{5}{au}$ đến $\qty{30}{au}$. Vì sao lại chia như vậy? Gần Mặt Trời trẻ, trời quá ấm để nước đóng băng, và chỉ đá và kim loại mới tụ lại thành hành tinh. Xa hơn, băng góp thêm vào vật chất rắn, và các lõi lớn đủ để kéo khí xung quanh vào.

## Vành đai tiểu hành tinh

Giữa Sao Hỏa và Sao Mộc có một chỗ trống trong thứ tự các hành tinh. Ngày 1 tháng 1 năm 1801, Giuseppe Piazzi tìm thấy Ceres ở đó, tại $\qty{2.77}{au}$. Pallas, Juno và Vesta tiếp theo cho đến năm 1807, và ngày nay số tiểu hành tinh có quỹ đạo đủ tốt để mang một số hiệu là 895 910 [@sbdb2026ast]. Trong số đó, 853 636, tức 95 phần trăm, có bán trục lớn giữa $\qty{2.0}{au}$ và $\qty{3.3}{au}$: đó là **vành đai tiểu hành tinh**. Ceres là vật lớn nhất trong số chúng, lớn hơn hẳn. Với @eq:kep-density, bán kính $\qty{470}{km}$ và khối lượng riêng $\qty{2160}{kg/m^3}$, khối lượng của nó là $\qty{9.4e20}{kg}$, khoảng một phần tám mươi khối lượng Mặt Trăng.

@fig:kep-kirkwood đếm các tiểu hành tinh có số hiệu theo từng bước $\qty{0.01}{au}$ của bán trục lớn. Vành đai là một cái bướu rộng với tới 12 762 tiểu hành tinh trong một bước, bị cắt bởi những khe hẹp. Bước từ $\qty{2.50}{au}$ đến $\qty{2.51}{au}$ có 158 tiểu hành tinh, còn các bước bên cạnh có hàng nghìn. Năm 1866, khi mới biết chưa đến một trăm tiểu hành tinh, Daniel Kirkwood nhận ra rằng chúng tránh một số khoảng cách. Ở đó chu kì là một phân số đơn giản của chu kì Sao Mộc, và năm sau ông đưa quy luật này vào sách của mình [@kirkwood1867]. Theo định luật thứ ba, một vật có chu kì $T$ có
$$ a = a_\mathrm{J}\left(\frac{T}{T_\mathrm{J}}\right)^{2/3} , $$ {#eq:kep-resonance}
với $a_\mathrm{J} = \qty{5.203}{au}$ và $T_\mathrm{J}$ là bán trục lớn và chu kì của Sao Mộc. Một tiểu hành tinh ở khe 3:1 đi quanh Mặt Trời ba vòng trong khi Sao Mộc đi một vòng. Nó có $T/T_\mathrm{J} = 1/3$, nên $a = \qty{5.203}{au} \times (1/3)^{2/3} = \qty{2.50}{au}$. Các khe khác rơi vào các tỉ số 5:2, 7:3 và 2:1, tại $\qty{2.82}{au}$, $\qty{2.96}{au}$ và $\qty{3.28}{au}$.

::: figure fig:kep-kirkwood {fig=a1-03-kirkwood width=1}
Số $N$ tiểu hành tinh có số hiệu trong mỗi bước $\qty{0.01}{au}$ của bán trục lớn $a$. Số liệu lấy từ Cơ sở dữ liệu Vật thể nhỏ của JPL ngày 22 tháng 12 năm 2026 [@sbdb2026ast]. Các đường nét đứt đánh dấu các chu kì có tỉ số đơn giản với chu kì của Sao Mộc, @eq:kep-resonance. Tiểu hành tinh đi 3, 5, 7 và 2 vòng trong khi Sao Mộc đi 1, 2, 3 và 1 vòng.
:::

Vì sao lại có khe? Một tiểu hành tinh ở tỉ số 3:1 gặp Sao Mộc tại cùng vài điểm trên quỹ đạo của nó, hết lần này đến lần khác. Khi đó những lực kéo nhỏ của Sao Mộc cộng dồn lại thay vì triệt tiêu nhau, như những cú đẩy lên một chiếc xích đu cộng dồn khi chúng đến mỗi lần một nhịp đu. Qua một triệu năm, chúng kéo dãn quỹ đạo cho đến khi nó cắt quỹ đạo của Sao Hỏa hay của Trái Đất. Khi đó tiểu hành tinh bị ném ra khỏi vành đai. Nhiều thiên thạch rơi xuống Trái Đất đến từ khe 3:1. Ở tỉ số 1:1 hiệu ứng lại ngược lại. Khoảng mười nghìn tiểu hành tinh có số hiệu, các tiểu hành tinh Troia, chung quỹ đạo với Sao Mộc, ở phía trước và phía sau nó $\qty{60}{°}$.

## Vành đai Kuiper và xa hơn nữa

Pluto, được Clyde Tombaugh tìm thấy năm 1930, từ lâu là vật duy nhất được biết ở bên ngoài Sao Hải Vương. Năm 1992, David Jewitt và Jane Luu tìm thấy vật thứ hai, 1992 QB1, ở khoảng $\qty{41}{au}$ [@jewitt1993]. Hàng trăm vật khác tiếp theo. Cơ sở dữ liệu có 788 vật có số hiệu với bán trục lớn giữa $\qty{30}{au}$ và $\qty{50}{au}$, đó là **vành đai Kuiper**, và nhiều vật khác nữa chưa có số hiệu. Pluto là một trong những vật lớn nhất của nó. Quỹ đạo của Pluto có $e = 0{,}25$ và đi vào bên trong quỹ đạo Sao Hải Vương ở điểm cận nhật, $\qty{29.6}{au}$. Vì sao hai vật không bao giờ gặp nhau? Pluto đi quanh Mặt Trời hai vòng trong khi Sao Hải Vương đi ba vòng. Tỉ số 3:2 này giữ Pluto ở xa Sao Hải Vương mỗi khi nó cắt quỹ đạo của Sao Hải Vương. Ở đây một tỉ số chu kì bảo vệ một quỹ đạo thay vì quét sạch nó.

Xa hơn nữa, các quỹ đạo dãn dài ra. Sedna, được tìm thấy năm 2003, không bao giờ đến gần hơn $\qty{76}{au}$ và đi ra xa khoảng $\qty{1000}{au}$, với chu kì 12 700 năm (@exr:kep-sedna). Còn các sao chổi có chu kì dài nhất đến từ những nơi còn xa hơn nhiều. Năm 1950, Jan Oort nghiên cứu quỹ đạo của những sao chổi đi vào vùng các hành tinh lần đầu tiên. Chúng rơi vào từ khoảng cách 50 000 đến 150 000 au, từ mọi hướng [@oort1950]. Oort đề xuất một đám mây gồm một trăm nghìn triệu sao chổi bao quanh Mặt Trời, ngày nay gọi là **đám mây Oort**. Các ngôi sao đi ngang qua khuấy động nó, và thỉnh thoảng gửi một sao chổi vào trong. Chưa từng thấy một vật nào của đám mây Oort ở chính nơi đó; người ta biết đến đám mây nhờ những sao chổi rời khỏi nó.

Hệ Mặt Trời trải ra xa đến đâu? @fig:kep-scales vẽ Hệ Mặt Trời đúng tỉ lệ qua bốn bước. Mỗi hình lớn hơn hình trước 30 đến 100 lần. Ánh sáng từ Mặt Trời mất 8 phút để đến Trái Đất và 4 giờ để đến Sao Hải Vương. Nó mất 1,6 năm để đến rìa ngoài của đám mây Oort. Ngôi sao gần nhất, Proxima Centauri, cách 268 000 au, chưa đến ba lần xa hơn thế.

::: figure fig:kep-scales {fig=a1-03-scales width=1}
Hệ Mặt Trời đúng tỉ lệ, mỗi hình lớn hơn hình trước 30 đến 100 lần. (a) Các hành tinh đá và vành đai tiểu hành tinh. (b) Các hành tinh khổng lồ, vành đai Kuiper và Pluto, có quỹ đạo đi vào bên trong quỹ đạo Sao Hải Vương. (c) Quỹ đạo của Sedna, từ $\qty{76}{au}$ đến $\qty{1010}{au}$ [@sbdb2026kep]. (d) Đám mây Oort, từ khoảng $\qty{2000}{au}$ đến $\qty{100000}{au}$; cả hai rìa đều chưa chắc chắn. Các quỹ đạo được vẽ trong cùng một mặt phẳng.
:::

## Hành tinh là gì?

Năm 2005, Eris được tìm thấy ở bên ngoài Pluto và hóa ra lớn gần bằng Pluto. Nếu Pluto là một hành tinh thì Eris cũng phải là hành tinh, và còn nhiều vật nữa sẽ theo sau. Tháng 8 năm 2006, Hiệp hội Thiên văn Quốc tế bỏ phiếu về một định nghĩa [@iau2006]. Một hành tinh là một vật thỏa mãn ba điều kiện. (a) Nó đi quanh Mặt Trời. (b) Nó có đủ khối lượng để lực hấp dẫn của chính nó kéo nó thành một hình gần tròn. (c) Nó đã quét sạch vùng lân cận quỹ đạo của nó. Một vật thỏa mãn (a) và (b) nhưng không thỏa mãn (c), và không phải là vệ tinh, là một **hành tinh lùn**. Mọi vật khác đi quanh Mặt Trời, từ các tiểu hành tinh đến các sao chổi, là vật thể nhỏ của Hệ Mặt Trời.

Điều kiện (c) là điều kiện đã loại Pluto. Mỗi hành tinh trong tám hành tinh nặng hơn rất nhiều so với tất cả các vật khác gần quỹ đạo của nó cộng lại. Lực kéo của nó đã gom chúng lại hoặc ném chúng ra ngoài. Pluto chung vùng với phần còn lại của vành đai Kuiper, và ở đó chính Sao Hải Vương, chứ không phải Pluto, chi phối các quỹ đạo. Ceres, vật lớn nhất của vành đai tiểu hành tinh, chỉ là một vật trong hàng trăm nghìn vật cùng vùng. Vậy ngày nay có tám hành tinh và năm hành tinh lùn, Ceres, Pluto, Haumea, Makemake và Eris, và có lẽ sẽ có thêm những hành tinh lùn được đặt tên. Định nghĩa là một quyết định về từ ngữ, không phải một khám phá. Nhưng nó đi theo một sự phân chia có thật, mà @fig:kep-densities và @fig:kep-scales cho thấy. Một vài vật lớn đi trên những quỹ đạo gần tròn, cách nhau xa, còn những bầy vật nhỏ lấp đầy khoảng không giữa chúng.

::: check chk:kep-solar-system
1. Một hành tinh có bán kính gấp đôi và khối lượng gấp tám lần Trái Đất. Nó có nhiều khả năng là hành tinh đá hay là một hành tinh khổng lồ nhỏ?
2. Khe 4:1 với Sao Mộc nằm ở đâu?
3. Vì sao các khe Kirkwood hiện ra trên đồ thị của các bán trục lớn, nhưng hầu như không thấy trên một bức ảnh chụp các tiểu hành tinh trên bầu trời?
4. Ceres thỏa mãn những điều kiện nào trong ba điều kiện của năm 2006?
:::
