---
title: Lỗ đen, cái nhìn đầu tiên
source: content/A1-astronomy/09-how-stars-die/06-die-black-holes.md
source_hash: 9bcec38e
translator: agent:m1ch08
reviewed_by: ""
---

Ngày 14 tháng 9 năm 2015, lúc 09:50:45 UT, hai máy dò ở Hoa Kỳ rung lên một lượng cực nhỏ, máy này sau máy kia. Máy thứ nhất ở Louisiana, máy thứ hai ở Washington, chậm hơn 7 mili giây [@abbott2016]. Mỗi máy là một chữ L gồm hai ống dài bốn kilômét, và mỗi máy đo chiều dài hai cánh tay của nó bằng ánh sáng laser. Trong một phần năm giây, hai cánh tay lần lượt dãn ra rồi co lại, mỗi lúc một nhanh hơn, rồi lặng hẳn. Hai bản ghi có cùng một hình dạng. Không thứ gì trên Trái Đất có thể làm cả hai máy rung theo cách đó. Vậy cái gì đã làm?

Câu trả lời là hai lỗ đen ở xa hơn một tỉ năm ánh sáng, quay quanh nhau rồi nhập làm một. Mục này giải thích lỗ đen là gì ở mức một phép ước lượng, và một lỗ đen có khối lượng cho trước lớn đến đâu. Sau đó mục đưa ra ba loại bằng chứng cho thấy lỗ đen có thật: một ngôi sao quay quanh một bạn đồng hành nặng mà ta không thấy, sóng từ cú hợp nhất kia, và hình ảnh cái bóng của hai lỗ đen khổng lồ.

## Khi ánh sáng không thoát ra được

M1 đã tìm tốc độ mà một vật cần để thoát khỏi bề mặt một ngôi sao khối lượng $M$, bán kính $r$, $v_\mathrm{esc} = \sqrt{2GM/r}$ (@eq:escape-speed). Ngôi sao càng nhỏ so với khối lượng của nó thì tốc độ này càng lớn. Năm 1784, John Michell hỏi chuyện gì xảy ra khi tốc độ ấy đạt tới tốc độ ánh sáng [@michell1784]. Khi đó ngay cả ánh sáng cũng không thoát ra được, và ngôi sao sẽ tối.

Đặt $v_\mathrm{esc} = c$ rồi giải ra bán kính, ta được **bán kính Schwarzschild**,
$$
R_\mathrm{S} = \frac{2GM}{c^2}.
$$ {#eq:die-schwarzschild-radius}
Lập luận của Michell chỉ là một phỏng đoán, vì tốc độ thoát của M1 dùng lực hấp dẫn của Newton, còn ánh sáng không chậm lại như một quả bóng. Câu trả lời đúng đến từ thuyết tương đối rộng của Einstein. Năm 1916, Karl Schwarzschild tìm ra nghiệm của thuyết này cho không gian quanh một khối lượng, và cũng bán kính ấy xuất hiện trong nghiệm [@schwarzschild1916]. Một khối lượng bị ép vào trong bán kính này là một **lỗ đen**. Mặt cầu bán kính $R_\mathrm{S}$ là chân trời sự kiện của nó. Thứ gì đã đi vào qua mặt cầu này, kể cả ánh sáng, đều không quay ra được.

::: example ex:die-schwarzschild-sun (Bán kính Schwarzschild của Mặt Trời và của Trái Đất)
Hãy tìm $R_\mathrm{S}$ cho Mặt Trời, $M = \qty{1.989e30}{kg}$, và cho Trái Đất, $M = \qty{5.972e24}{kg}$.

Với Mặt Trời,
$$
R_\mathrm{S} = \frac{2 \times \qty{6.674e-11}{N.m^2/kg^2} \times \qty{1.989e30}{kg}}{(\qty{2.998e8}{m/s})^2} = \qty{2.95e3}{m}.
$$
Khối lượng Trái Đất nhỏ hơn 333 000 lần, nên bán kính cũng nhỏ hơn chừng ấy lần: $R_\mathrm{S} = \qty{8.9e-3}{m}$, khoảng 9 milimét.

Muốn thành lỗ đen, Mặt Trời phải co lại thành một quả cầu rộng 6 kilômét, còn Trái Đất phải co lại cỡ một viên bi.
:::

$R_\mathrm{S}$ tăng tỉ lệ với khối lượng. @fig:die-rs-mass vẽ nó cho Trái Đất, Mặt Trời và lỗ đen ở tâm thiên hà của chúng ta, cạnh kích thước thật của từng vật.

::: figure fig:die-rs-mass {fig=a1-09-rs-mass width=0.8 interactive=die-schwarzschild}
Bán kính Schwarzschild theo khối lượng, trên thang logarit: một đường thẳng, $R_\mathrm{S} = 2GM/c^2$. Các chấm đặc trên đường đánh dấu Trái Đất, Mặt Trời, Sgr A* [@gravity2022] và M87* [@eht2019]. Các chấm rỗng là bán kính thật. Trái Đất và Mặt Trời lớn hơn nhiều so với bán kính Schwarzschild của chúng; một sao neutron $1.4\,M_\odot$ bán kính $\qty{12}{km}$ chỉ lớn hơn chừng ba lần [@riley2019; @miller2019]. Trong bản chuyển động, một thanh trượt đặt khối lượng, và chân trời co lại cho tới khi nằm gọn trong vật.
:::

Một sao neutron $1.4\,M_\odot$ có $R_\mathrm{S} = \qty{4.1}{km}$, nên bán kính chừng 10 km của nó không cao hơn bao nhiêu. Các neutron đỡ nó, nhưng chỉ tới một giới hạn. Sao neutron nặng nhất có khối lượng đo được chính xác nặng khoảng $2.1\,M_\odot$ [@fonseca2021]. Khi lõi đang sụp của một ngôi sao nặng nặng hơn chừng hai đến ba khối lượng Mặt Trời, không thứ gì ta biết có thể chặn nó lại, và nó thành một lỗ đen.

## Một ngôi sao có bạn đồng hành vô hình

Lỗ đen không phát ra ánh sáng, nên ta tìm nó qua lực hút của nó lên một vật ta thấy được. Cygnus X-1 là một trong những nguồn tia X sáng nhất trên bầu trời. Vị trí của nó trùng với một sao siêu khổng lồ xanh, HDE 226868. Năm 1972, hai nhóm phát hiện rằng ngôi sao này dịch tới dịch lui với chu kì 5,6 ngày, vậy nó quay quanh một bạn đồng hành mà ta không thấy [@webster1972; @bolton1972].

Bạn đồng hành ấy nhỏ, vì tia X của nó chập chờn trong vòng một phần trăm giây [@carroll2007], và trong thời gian đó ánh sáng chỉ đi được 3000 km. Khí bị kéo khỏi sao siêu khổng lồ xoáy vào nó thành một đĩa, và nóng tới mức phát ra tia X, @fig:die-cygx1. Khối lượng của nó suy ra từ quỹ đạo, như với các sao đôi của Chương 8. Giá trị tốt nhất hiện có là $21.2 \pm 2.2\,M_\odot$, từ quỹ đạo và một khoảng cách đo bằng thị sai [@millerjones2021]. Con số này vượt xa khối lượng lớn nhất của một sao neutron. Bạn đồng hành là một lỗ đen.

::: figure fig:die-cygx1 {fig=a1-09-cygx1 width=0.8}
Cygnus X-1 nhìn từ phía trên quỹ đạo. Sao siêu khổng lồ xanh HDE 226868, $40.6\,M_\odot$ và $22\,R_\odot$, được vẽ đúng tỉ lệ. Quỹ đạo của lỗ đen $21.2\,M_\odot$ và vạch thước cũng vậy. Riêng lỗ đen và đĩa của nó thì không. Hai thiên thể quay quanh nhau mỗi 5,6 ngày [@millerjones2021]. Khí từ sao siêu khổng lồ rơi vào một đĩa quanh lỗ đen và nóng lên tới khi phát sáng trong tia X.
:::

## Sóng từ hai lỗ đen

Tín hiệu ở đầu mục, GW150914, là một sóng hấp dẫn: một gợn sóng của chính không gian, phát ra khi các khối lượng chuyển động nhanh. Thuyết tương đối rộng tiên đoán các sóng này, và @sec:die-neutron-stars đã thấy chúng làm quỹ đạo của sao xung kép co lại. Ở đây sóng được bắt trực tiếp. @fig:die-gw150914 cho thấy hai bản ghi.

::: figure fig:die-gw150914 {fig=a1-09-gw150914 width=1}
GW150914 tại hai máy dò LIGO, độ biến dạng (độ dãn của cánh tay chia cho chiều dài của nó) theo thời gian, vẽ lại từ dữ liệu mở của Gravitational Wave Open Science Center [@abbott2016]. Hai bản ghi dùng chung một trục thời gian. Sóng tới Livingston trước; bản ghi ở Hanford đi sau chừng 7 mili giây và ngược dấu so với nó. Trong hai phần mười giây, sóng lớn dần và tần số tăng từ khoảng 35 lên 250 héc; rồi nó dừng.
:::

Độ biến dạng lớn nhất là $10^{-21}$ [@abbott2016]. Trên một cánh tay dài 4 km, đó là một thay đổi chiều dài $\qty{4e-18}{m}$, vài phần nghìn bề rộng một proton. Hình dạng của sóng cho biết các khối lượng. Hai lỗ đen chừng 36 và 29 khối lượng Mặt Trời xoắn vào nhau rồi thành một lỗ đen 62 khối lượng Mặt Trời [@abbott2016]. Ba khối lượng Mặt Trời đã mất. Chúng ra đi dưới dạng năng lượng của sóng, $3 M_\odot c^2 = \qty{5.4e47}{J}$, trong chưa tới nửa giây. Con số đó gấp vài nghìn lần toàn bộ ánh sáng Mặt Trời phát ra trong cả đời nó. Cú hợp nhất ở xa chừng 410 megaparsec, nên sóng đã đi hơn một tỉ năm.

Tần số tăng dần cũng cho biết kích thước các vật. Hai vật quay quanh nhau 75 lần mỗi giây, một nửa của 150 héc gần đỉnh, với các khối lượng này phải cách nhau chỉ vài trăm kilômét. Chỉ lỗ đen mới nhỏ đến thế so với khối lượng của chúng. Từ năm 2015, các máy dò đã bắt được thêm nhiều cú hợp nhất khác.

## Cái bóng của lỗ đen

Bản thân lỗ đen thì tối, nhưng khí nóng quanh nó phát sáng. Ánh sáng đi sát chân trời bị bẻ cong quanh nó, và một phần bị nuốt mất. Vì vậy lỗ đen trông như một mảng tối, cái bóng của nó, nằm trong một vòng sáng. Thuyết tương đối rộng tiên đoán vòng ấy có đường kính chừng $2\sqrt{27}\,GM/c^2$, khoảng 5,2 lần $R_\mathrm{S}$ [@eht2019].

Năm 2019, Kính thiên văn Chân trời Sự kiện (Event Horizon Telescope) cho thấy vòng này quanh lỗ đen ở tâm thiên hà M87, @fig:die-eht. Vòng rộng $42 \pm 3$ phần triệu giây cung [@eht2019]. Khối lượng của lỗ đen, $6.5 \times 10^9\,M_\odot$, cho $R_\mathrm{S} = \qty{1.9e13}{m}$, tức 128 au. Ở khoảng cách của M87, 16,8 megaparsec hay $\qty{5.2e23}{m}$, bán kính đó ứng với một góc 7,6 phần triệu giây cung. Nhân với 5,2, ta được một vòng 40 phần triệu giây cung, nằm trong khoảng đo được. Năm 2022, cũng kính thiên văn ấy cho thấy vòng của Sgr A*, lỗ đen bốn triệu khối lượng Mặt Trời ở tâm thiên hà của chính chúng ta. Vòng của nó rộng $51.8 \pm 2.3$ phần triệu giây cung [@eht2022].

::: figure fig:die-eht {fig=a1-09-eht width=0.8}
Vòng sáng quanh hai lỗ đen, do Kính thiên văn Chân trời Sự kiện chụp ở bước sóng 1,3 milimét. (a) M87*, $6.5 \times 10^9\,M_\odot$, trong thiên hà M87 [@eht2019]. (b) Sgr A*, $4 \times 10^6\,M_\odot$, ở tâm Ngân Hà [@eht2022]. Vạch thước trong mỗi ảnh dài 50 phần triệu giây cung. Hai vòng trông lớn gần bằng nhau: Sgr A* nhẹ hơn chừng 1600 lần, và gần hơn chừng 2000 lần. Ảnh: EHT Collaboration, ảnh ESO eso1907a và eso2208-eht-mwa [@eso2019m87; @eso2022sgra], CC BY 4.0; đổi sang xám, cắt còn 100 phần triệu giây cung, lấy trung bình theo khối và in âm bản.
:::

Vậy lỗ đen không còn chỉ là một nghiệm của phương trình. Ta cân lỗ đen bằng lực hút của chúng lên các ngôi sao, ta nghe chúng hợp nhất, và ta thấy bóng của chúng. Chương 10 cân lỗ đen ở tâm thiên hà của chúng ta từ quỹ đạo của một ngôi sao.

::: check chk:die-black-holes
1. Hãy tìm bán kính Schwarzschild của một lỗ đen $10\,M_\odot$ từ giá trị của Mặt Trời, $\qty{2.95}{km}$, mà không dùng $G$ hay $c$.
2. Vì sao tốc độ thoát của M1 chỉ cho một phỏng đoán về kích thước của lỗ đen?
3. Làm sao ta biết bạn đồng hành của HDE 226868 không phải là sao neutron?
4. GW150914 tới Livingston sớm hơn Hanford 7 ms. Hai máy dò cách nhau chừng 3000 km. Vì sao độ trễ này phù hợp với sóng đi với tốc độ ánh sáng?
5. Một lỗ đen $6.5 \times 10^9\,M_\odot$ sẽ có vòng lớn bao nhiêu nếu nó ở xa gấp đôi?
:::
