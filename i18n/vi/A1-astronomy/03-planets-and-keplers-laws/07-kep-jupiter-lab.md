---
title: "Thí nghiệm: cân Sao Mộc"
source: content/A1-astronomy/03-planets-and-keplers-laws/07-kep-jupiter-lab.md
source_hash: "855aa1ea"
translator: agent:m1ch08
reviewed_by: ""
---

Bạn có thể tự cân Sao Mộc không? Tháng 1 năm 1610, Galileo hướng kính thiên văn của mình vào Sao Mộc và thấy ba ngôi sao nhỏ thẳng hàng bên cạnh nó. Đêm hôm sau chúng đã dịch chuyển, và chỉ trong một tuần ông biết rằng có bốn vệ tinh đi quanh Sao Mộc. Một ống nhòm trên chân máy cho thấy chính bốn vệ tinh ấy. Trong thí nghiệm này bạn theo dõi một trong số chúng trong một tuần và khớp chuyển động của nó bằng một hàm sin. Sau đó bạn cân Sao Mộc bằng @eq:kep-mass, như M1 làm từ các quỹ đạo đã công bố (M1, @sec:weighing).

## Các vệ tinh trong ống nhòm

Bốn vệ tinh lớn là Io, Europa, Ganymede và Callisto. Nhìn từ Trái Đất, quỹ đạo của chúng gần như nằm nghiêng hẳn về phía ta, vì Trái Đất luôn ở gần mặt phẳng xích đạo của Sao Mộc. Mỗi vệ tinh đi tới đi lui dọc theo một đường thẳng qua Sao Mộc. Một vệ tinh trên đường tròn bán kính $a$, nhìn nghiêng như vậy, ở khoảng cách $a\sin(2\pi t/T + \varphi)$ tính từ tâm Sao Mộc. Ở đây $\varphi$ xác định điểm xuất phát. Khoảng cách dao động như bóng của một quả bóng gắn trên một bánh xe đang quay. Khoảng cách lớn nhất chính là $a$, và thời gian cho một dao động trọn vẹn là chu kì $T$.

Bạn đo khoảng cách không phải bằng kilômét mà bằng đường kính Sao Mộc. Đĩa Sao Mộc có mặt trong mọi hình vẽ và mọi bức ảnh, nên nó là một cây thước đi kèm với bức hình. Đường kính xích đạo của Sao Mộc, $D_\mathrm{J} = \qty{142984}{km}$, do các tàu vũ trụ đo [@jplplanphys2026], đổi cây thước đó ra kilômét.

Vệ tinh nào? Io và Europa đi một vòng trong 1,8 và 3,6 ngày, quá nhanh để theo dõi với một lần nhìn mỗi đêm. Callisto mất 16,7 ngày và cần hơn hai tuần trời quang. Ganymede, với chu kì khoảng một tuần và khoảng cách lớn nhất 7,4 đường kính, vừa với một tuần các buổi tối. Nó cũng là vệ tinh sáng nhất trong bốn vệ tinh, cấp sao 4,6.

## Thí nghiệm

::: lab lab:kep-jupiter-mass (Cân Sao Mộc bằng ống nhòm) {kind=home kit=extras}
*Mục tiêu.* Đo chu kì và bán kính quỹ đạo của Ganymede, và tìm khối lượng của Sao Mộc.

*Dụng cụ.* Một ống nhòm phóng đại 7 hoặc 10 lần, chẳng hạn $7 \times 50$ hoặc $10 \times 50$. Một chân máy ảnh có kẹp cho ống nhòm, hoặc một bức tường hay hàng rào vững chắc để tì ống nhòm lên. Một điện thoại với một cái kẹp giữ camera của nó ở thị kính, nếu bạn muốn chụp ảnh. Một đèn pin ánh sáng đỏ, một cuốn sổ, một bút chì và một thước kẻ. Một người thứ hai.

*Khi nào.* Sao Mộc xung đối với Mặt Trời vào tháng 2 năm 2027 và đứng cao trên bầu trời buổi tối từ tháng 1 đến tháng 4. Vào những năm khác, hãy tra lần xung đối tiếp theo của nó trong `skychart`: Sao Mộc ở vị trí tốt trong khoảng ba tháng quanh thời điểm đó. Hãy lên kế hoạch cho chín buổi tối liên tiếp, tất cả vào cùng một giờ.

*Chuẩn bị.* Gắn ống nhòm lên chân máy, @fig:kep-lab-setup (a), và hướng nó vào Sao Mộc, điểm sáng nhất trên bầu trời buổi tối sau Sao Kim. Chỉnh tiêu cự cho đến khi các ngôi sao là những điểm sắc nét. Trong thị trường bạn thấy đĩa nhỏ của Sao Mộc và tới bốn điểm mờ trên một đường thẳng qua nó. Có những đêm một hoặc hai vệ tinh bị khuất sau Sao Mộc, ở trước nó hoặc trong ánh chói của nó.

::: figure fig:kep-lab-setup {fig=a1-03-lab-setup width=1}
Thí nghiệm. (a) Ống nhòm trên chân máy, có kẹp cho điện thoại; không theo tỉ lệ. (b) Hình vẽ cảnh nhìn thấy ngày 11 tháng 2 năm 2027 lúc 22:00 ở Hà Nội. Hình được xoay sao cho đường của các vệ tinh nằm ngang, với phía đông ở bên trái, như trên một bản đồ bầu trời. Các vị trí lấy từ JPL Horizons [@horizons2026]: Io 2,3, Ganymede 5,0 và Callisto 12,9 đường kính về phía đông, Europa 3,3 về phía tây. Đêm đó đĩa Sao Mộc rộng $\qty{45.2}{″}$.
:::

*Mỗi đêm.*

1. Vẽ một đoạn thẳng ngắn cho đường của các vệ tinh và một đường tròn trên đó cho Sao Mộc, rộng 5 đến 10 mm. Đánh dấu mỗi vệ tinh trên đường thẳng ở khoảng cách của nó tới Sao Mộc, ước lượng bằng đường kính của đĩa, như ở @fig:kep-lab-setup (b). Ghi lại ngày, giờ và phía nào là phía đông. Để tìm nó, hãy để Sao Mộc trôi qua thị trường đứng yên của ống nhòm: nó trôi về phía tây.
2. Hoặc chụp một bức ảnh qua một thị kính với điện thoại trong kẹp. Đo trên ảnh, bằng pixel, đường kính của đĩa và khoảng cách từ mỗi vệ tinh đến tâm đĩa, rồi chia cho nhau.
3. Gọi tên các vệ tinh bằng `skychart` hoặc bằng phiên bản tương tác của @fig:kep-lab-results. Ganymede thường là vệ tinh sáng nhất.

*Xử lí số liệu.*

1. Lập bảng khoảng cách $u$ từ Ganymede đến Sao Mộc, tính bằng đường kính, lấy phía đông là dương, theo thời gian $t$ tính bằng ngày. Vẽ đồ thị.
2. Tìm một chu kì gần đúng từ đồ thị. Vệ tinh đi ngang qua Sao Mộc hai lần trong mỗi chu kì, nên hai lần đi ngang theo cùng một chiều cách nhau $T$, và hai lần theo hai chiều ngược nhau cách nhau $T/2$. Tìm một biên độ gần đúng $A$ bằng một nửa khoảng cách giữa khoảng cách lớn nhất về phía đông và về phía tây.
3. Khớp $u = A\sin(2\pi t/T + \varphi)$ với các điểm. Một bảng tính có công cụ giải, hoặc vài dòng Python, tìm các giá trị tốt nhất của $A$, $T$ và $\varphi$. Đó là các giá trị làm cho tổng bình phương các hiệu giữa các điểm và đường cong là nhỏ nhất. Phép khớp cũng cho độ phân tán $s$ của các điểm quanh đường cong và các độ bất định $\sigma_A$ và $\sigma_T$ của $A$ và $T$.
4. Bán kính quỹ đạo là $a = A D_\mathrm{J}$. Đưa $a$ tính bằng mét và $T$ tính bằng giây vào @eq:kep-mass. Khối lượng của Ganymede nhỏ hơn một phần vạn khối lượng Sao Mộc, nên kết quả là khối lượng của Sao Mộc.
5. Khối lượng tỉ lệ với $a^3/T^2$. Vậy một sai số tương đối của $A$ tính ba lần và của $T$ tính hai lần, và hai sai số cộng lại như những sai số độc lập:
$$ \frac{\sigma_M}{M} = \sqrt{\left(3\,\frac{\sigma_A}{A}\right)^2 + \left(2\,\frac{\sigma_T}{T}\right)^2} . $$

*Một bản ghi mẫu.* Bảng dưới đây cho các số đọc mô phỏng của Ganymede trong chín đêm tháng 2 năm 2027 lúc 22:00 ở Hà Nội, 15:00 UT. Chúng là các vị trí của JPL Horizons cho những đêm đó cộng thêm một sai số ngẫu nhiên 0,3 đường kính, làm tròn đến 0,1. Chúng không phải là một phép đo. Hãy tự đọc và dùng số liệu của chính bạn.

| Tháng 2 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $u$ (đường kính) | $-6{,}5$ | $-1{,}7$ | 4,5 | 7,6 | 5,1 | $-1{,}2$ | $-6{,}4$ | $-6{,}8$ | $-2{,}7$ |

Ganymede đi ngang qua Sao Mộc từ tây sang đông giữa ngày 8 và ngày 9 tháng 2, và quay lại từ đông sang tây giữa ngày 11 và ngày 12 tháng 2. Hai lần đi ngang cách nhau khoảng 3,5 ngày, nửa chu kì, nên $T$ vào khoảng 7 ngày. Các số đọc chạy từ $-6{,}8$ đến $7{,}6$, nên $A$ vào khoảng 7,2. Phép khớp, @fig:kep-lab-results, cho $T = \qty{7.155}{d} \pm \qty{0.030}{d}$ và $A = 7{,}44 \pm 0{,}07$ đường kính, với độ phân tán $s = 0{,}15$ đường kính. Khi đó
$$ a = 7.437 \times \qty{142984}{km} = \qty{1.063e6}{km} , $$
$$ M = \frac{4\pi^2 \times (\qty{1.063e9}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{6.182e5}{s})^2} = \qty{1.86e27}{kg} . $$
Các sai số tương đối là $3 \times 0{,}07/7{,}44 = 0{,}028$ và $2 \times 0{,}030/7{,}155 = 0{,}008$. Cộng theo căn bậc hai của tổng bình phương, từ các sai số chưa làm tròn của phép khớp, chúng cho $\sigma_M/M = 0{,}031$, và
$$ M = \qty{1.86(6)e27}{kg} . $$
Khối lượng từ các tàu vũ trụ, $\qty{1.898e27}{kg}$ [@jplplanphys2026], nằm trong phạm vi một độ bất định. Một tuần các buổi tối với ống nhòm cân được Sao Mộc với sai số 3 phần trăm.

::: figure fig:kep-lab-results {fig=a1-03-lab-results width=1 interactive=jupiter-moons}
Số đọc mô phỏng, không phải phép đo. Các chấm là khoảng cách $u$ từ Ganymede đến Sao Mộc tính bằng đường kính Sao Mộc, phía đông là dương, trong chín đêm tháng 2 năm 2027. Nét liền là hàm sin được khớp, nét đứt là các vị trí của JPL Horizons [@horizons2026]. Phép khớp có $T = \qty{7.155}{d}$ và $A = 7{,}44$ đường kính. Các thanh sai số, bằng độ phân tán $0{,}15$ đường kính, nhỏ hơn các chấm.
:::

*Bản ghi của bạn.* Lập cùng một bảng và làm cùng một phép khớp với các số đọc của chính bạn. So sánh độ phân tán $s$ của bạn với $0{,}15$ đường kính: một hình vẽ bằng mắt thường phân tán nhiều hơn, một bức ảnh thì ít hơn.

*Nếu trời nhiều mây.* Bộ dữ liệu `horizons-sky` chứa vị trí của bốn vệ tinh cứ 3 giờ một lần từ ngày 20 tháng 1 đến ngày 5 tháng 3 năm 2027. Các vị trí lấy từ JPL Horizons, tính về phía đông và phía bắc của tâm Sao Mộc tính bằng giây cung, cùng với đường kính của Sao Mộc mỗi ngày [@horizons2026]. Lấy các dòng của Ganymede vào giờ của bạn trong chín đêm, chia khoảng cách cho đường kính, và làm cùng phép khớp. Một bạn đọc không có ống nhòm có thể làm toàn bộ thí nghiệm theo cách này, và một bạn đọc có ống nhòm có thể bù vào những đêm nhiều mây.

*Những điều đáng ngờ.* Ánh chói làm đĩa Sao Mộc trông lớn hơn thực tế, với mắt và trên ảnh. Nếu đĩa trông lớn hơn 10 phần trăm, mọi khoảng cách tính bằng đường kính sẽ nhỏ đi 10 phần trăm. Khi đó khối lượng nhỏ đi 30 phần trăm, một sai số mà không phép khớp nào nhìn thấy được. Hãy kiểm tra cây thước trên một bức ảnh. Khoảng cách giữa hai vệ tinh tính bằng pixel, cùng khoảng cách giữa chúng tính bằng giây cung từ Horizons, cho kích thước thật của một pixel. Một vệ tinh ở gần Sao Mộc khó định vị, nên các số đọc trong phạm vi khoảng một đường kính có giá trị thấp hơn. Và hàm sin giả thiết quỹ đạo được nhìn đúng nghiêng hẳn, điều này đúng trong phạm vi vài độ.

::: safety
Chỉ quan sát vào ban đêm. Không bao giờ hướng ống nhòm hay điện thoại vào Mặt Trời hoặc gần Mặt Trời, kể cả lúc hoàng hôn: Mặt Trời qua ống nhòm làm mù mắt trong khoảnh khắc. Chuẩn bị trước khi trời tối trên một chỗ đất bằng, an toàn mà bạn biết rõ, xa đường đi và xa mép nước. Hãy ra ngoài cùng một người khác. Dùng đèn pin ánh sáng đỏ và để ý bước chân. Đừng trèo lên mái nhà hay tường để nhìn rõ hơn, và đừng để chân máy ở chỗ người khác có thể vấp phải.
:::
:::

## Những đêm của Galileo

Galileo thấy các vệ tinh vào ngày 7 tháng 1 năm 1610 bằng một kính thiên văn nhỏ mà, theo lời chính ông, làm cho vật trông gần hơn khoảng ba mươi lần. Thị trường của nó hẹp và thấu kính của nó kém, và một ống nhòm tốt trên chân máy cho thấy bốn vệ tinh rõ không kém. Ông vẽ những gì ông thấy mỗi đêm và công bố các hình vẽ vào tháng 3 trong *Sidereus Nuncius*, *Sứ giả của các vì sao* [@galilei1880]. @fig:kep-galileo đặt những đêm đầu tiên của ông bên cạnh vị trí các vệ tinh mà JPL Horizons tính cho cùng những giờ đó. Ngày 7 tháng 1 ông thấy hai ngôi sao ở phía đông Sao Mộc và một ở phía tây. Khi đó Io và Europa cách nhau chưa đến một phần ba đường kính và trông như một ngôi sao. Ngày 8 tháng 1 cả ba đều ở phía tây Sao Mộc. Galileo sợ rằng Sao Mộc đã đi về phía đông qua ba ngôi sao cố định, trái với các bảng tính của các nhà thiên văn. Đêm hôm sau trời nhiều mây. Ngày 10 tháng 1 ông chỉ thấy hai, cả hai ở phía đông, và đoán rằng ngôi thứ ba bị Sao Mộc che khuất. Horizons đặt Io cách một đường kính về phía tây, trong ánh chói. Ngày 11 tháng 1 ông kết luận rằng các ngôi sao này chuyển động quanh Sao Mộc, như Sao Kim và Sao Thủy đi quanh Mặt Trời. Ngày 13 tháng 1 ông thấy bốn ngôi sao lần đầu tiên.

::: figure fig:kep-galileo {fig=a1-03-galileo width=1}
Bốn vệ tinh lớn trong bảy đêm tháng 1 năm 1610. Bên trái là vị trí của chúng theo JPL Horizons lúc 16:00 UT, khoảng giờ đầu tiên của đêm ở Padua. Bên phải là những gì Galileo ghi lại [@galilei1880]. Phía đông ở bên trái, như Galileo đã vẽ. Các vòng tròn rỗng đánh dấu những vệ tinh ở trong phạm vi 1,5 đường kính Sao Mộc, khó nhìn thấy trong ánh chói của nó. Ngày 8 tháng 1 Callisto ở cách Sao Mộc 10 phút cung về phía đông, xa các vệ tinh khác, và Galileo không ghi lại nó. Các đêm 9 và 14 tháng 1 trời nhiều mây.
:::

Galileo ghi khoảng cách bằng phút cung, không phải bằng đường kính Sao Mộc. Trong *Sidereus Nuncius* ông chỉ cho một chu kì thô cho vệ tinh ngoài cùng, khoảng nửa tháng. Ông công bố chu kì của cả bốn vệ tinh hai năm sau đó. Những đêm của ông cũng có trong bộ dữ liệu: `horizons-sky` chứa vị trí các vệ tinh cho mọi đêm từ ngày 7 tháng 1 đến ngày 2 tháng 3 năm 1610. Vì vậy bạn có thể khớp Ganymede trong những đêm của Galileo và cân Sao Mộc như ông đã có thể làm.

Với Galileo, các vệ tinh còn có ý nghĩa hơn khối lượng của Sao Mộc. Những người phản bác Copernicus hỏi làm sao một Trái Đất chuyển động có thể giữ được Mặt Trăng của nó. Galileo trả lời trong cùng cuốn sách: Sao Mộc, vật chuyển động trong mọi hệ thống thế giới, rõ ràng giữ được bốn vệ tinh [@galilei1880].
