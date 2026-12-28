---
title: Từng electron một
source: content/Q1-modern-physics/11-matter-waves/04-dbw-one-at-a-time.md
source_hash: "f2fcd979"
translator: agent
reviewed_by: ""
---

Một tinh thể gửi một chùm gồm nhiều electron đi theo vài hướng. Điều đó chưa cho biết một electron đơn lẻ làm gì. Có thể sóng thuộc về cả đám đông, như sóng trên mặt nước thuộc về nhiều phân tử. Các thí nghiệm trong mục này cho electron đi qua hai lối và ghi lại từng electron một. Câu trả lời chúng đưa ra là nền móng của cơ học lượng tử.

## Hai khe cho electron

Thí nghiệm Young với ánh sáng cần hai khe và một màn đặt xa (@sec:ifr-young). Với electron vài chục kilôvôn, bước sóng chỉ cỡ vài picômét, nên các khe phải hẹp và gần nhau, và các vân phải được phóng đại. Năm 1961, Claus Jönsson ở Tübingen cắt tới năm khe trên một màng kim loại mỏng, mỗi khe rộng chưa tới một micrômét và cách nhau chừng một micrômét [@jonsson1961]. Electron nhanh đi qua các khe, nhiều electron cùng lúc, và ông chụp được các vân giống như vân Young.

Cách thứ hai để tách sóng là lưỡng lăng kính electron. Một sợi dây mảnh, dày cỡ một micrômét, được căng giữa hai bản nối đất và giữ ở một hiệu điện thế dương nhỏ. Electron đi qua một bên dây bị bẻ cong một chút về phía dây, và electron đi qua bên kia cũng vậy. Sau dây, hai phần chồng lên nhau như thể chúng đến từ hai nguồn, @fig:dbw-biprism. Dụng cụ này đóng vai lưỡng lăng kính Fresnel trong quang học.

::: figure fig:dbw-biprism {fig=q1-11-biprism width=1}
Một lưỡng lăng kính electron, không theo tỉ lệ. Sợi dây tích điện bẻ hai nửa của sóng về phía nhau. Sau dây, chúng chồng lên nhau như thể đến từ hai nguồn ảo, và vân hình thành ở chỗ chúng chồng lên nhau.
:::

## Hình vân dựng lên từ các chấm

Năm 1976, Pier Giorgio Merli, Gian Franco Missiroli và Giulio Pozzi đặt một lưỡng lăng kính vào một kính hiển vi điện tử [@merli1976]. Một máy dò nối với camera truyền hình hiển thị mỗi electron thành một chớp sáng trên màn hình. Ở dòng điện thấp, các chớp sáng đến lần lượt từng cái một, ở những chỗ ngẫu nhiên, và các vân lớn dần khi các chớp sáng chồng chất lên nhau.

::: experiment xp:dbw-tonomura (Sự hình thành vân của Tonomura và các cộng sự, 1989)
Akira Tonomura và các cộng sự ở Hitachi cho electron $\qty{50}{kV}$ từ một mũi phát xạ trường đi qua một lưỡng lăng kính [@tonomura1989]. Các vân, cách nhau $\qty{700}{nm}$, được phóng đại 2000 lần lên một máy dò đếm được từng electron với hiệu suất gần 100 phần trăm. Khoảng 1000 electron đến mỗi giây, và nguồn cách máy dò $\qty{1.5}{m}$. Các ảnh sau 10, 100, 3000, 20 000 và 70 000 electron cho thấy những chấm đơn lẻ ở những chỗ ngẫu nhiên, rồi đến các vân. Cả hình vân mất 20 phút.
:::

@fig:dbw-opening ở đầu chương cho thấy cùng quá trình ấy trong một mô phỏng. Lúc đầu các chấm trông như rải ngẫu nhiên. Sau vài nghìn chấm, chúng dồn thành các dải, và sau 70 000 chấm các dải ấy là vân của hình giao thoa hai khe.

::: example ex:dbw-electron-gap (Các electron cách nhau bao xa?)
Trong thí nghiệm của Tonomura, mỗi giây có 1000 electron $\qty{50}{keV}$ đến máy dò. Trên đường đi chúng cách nhau bao xa?

Theo @eq:fst-energy, $\gamma = 1 + K/(m_\mathrm{e}c^2) = 1 + 50/511{,}0 = 1{,}0978$. Khi đó $v/c = \sqrt{1 - 1/\gamma^2} = 0{,}4127$, nên $v = \qty{1.237e8}{m/s}$. Cứ mỗi mili giây có một electron rời nguồn, nên hai electron liền nhau cách nhau trung bình $v \times \qty{1}{ms} = \qty{124}{km}$. Thiết bị dài $\qty{1.5}{m}$. Hầu như lúc nào trong đó cũng chỉ có một electron, hoặc không có electron nào.
:::

Vậy các vân không đến từ những electron gặp nhau trên đường đi. Mỗi electron đi qua lưỡng lăng kính mà không có electron nào khác ở gần, và rơi xuống tại một điểm, thế mà nhiều lần rơi đơn lẻ như thế lại tạo nên các vân. Năm 2013, Bach và các cộng sự lặp lại phép thử với một khe kép thật và một tấm che có thể đóng một trong hai khe [@bach2013]. Các electron $\qty{600}{eV}$ của họ đến với nhịp chừng một electron mỗi giây. Khi mở cả hai khe, các chấm dựng nên vân hai khe; khi đóng một khe, chúng dựng nên hình rộng của một khe.

## Quy tắc Born

Năm 1926, Max Born đề xuất cách hiểu sóng [@born1926]. Sóng không mang electron trải ra như một đám mây điện tích, và người ta không bao giờ tìm thấy electron bị vỡ thành từng mảnh. Sóng cho khả năng electron được tìm thấy ở đâu.

Sóng của một hạt là một số phức $\psi(x, y, z)$ tại mỗi điểm, gọi là **biên độ xác suất**. **Quy tắc Born** biến nó thành một xác suất.

::: law law:dbw-born-rule (Quy tắc Born) {evidence=xp:dbw-tonomura lean="none: a postulate of quantum mechanics, tested by counting; Q2 states it for a general state"}
Xác suất tìm thấy hạt trong một thể tích nhỏ $\mathrm{d}V$ quanh một điểm là
$$
\mathrm{d}P = |\psi|^2\,\mathrm{d}V,
$$ {#eq:dbw-born}
trong đó $\psi$ là biên độ xác suất tại điểm đó. Biên độ được chuẩn hoá sao cho tổng xác suất trên toàn không gian bằng 1.
:::

Trên một màn, @eq:dbw-born nói rằng số chấm trong một dải tỉ lệ với $|\psi|^2$ tại đó, khi đã có nhiều chấm. Một chấm chỉ cho biết một electron đã rơi ở đâu. Mật độ xác suất nói chung đều vận hành như vậy: một lần rút cho một giá trị, còn biểu đồ tần suất của nhiều lần rút thì theo mật độ (math3:P1, Chương 6).

## Các biên độ cộng với nhau

Sau hai khe, biên độ là một tổng. Gọi $\psi_1$ là biên độ tại một điểm trên màn khi chỉ mở khe 1, và $\psi_2$ khi chỉ mở khe 2. Khi mở cả hai, $\psi = \psi_1 + \psi_2$, và
$$
|\psi_1 + \psi_2|^2 = |\psi_1|^2 + |\psi_2|^2 + 2\,\mathrm{Re}\,(\psi_1^*\psi_2).
$$ {#eq:dbw-two-slit}
Số hạng cuối là số hạng giao thoa. Ở chỗ hai sóng đến cùng pha, nó dương, và ở chỗ chúng lệch nhau nửa bước sóng, nó âm. Vì vậy mật độ khi mở cả hai khe không bằng tổng hai mật độ khi mở từng khe, @fig:dbw-two-slit. Ở các vân tối, mở thêm khe thứ hai lại làm giảm số electron đến đó.

::: figure fig:dbw-two-slit {fig=q1-11-two-slit width=1 interactive=electron-buildup}
Mật độ electron trên màn sau hai khe. (a) Khi mỗi lần chỉ mở một khe: $|\psi_1|^2$ và $|\psi_2|^2$. (b) Khi mở cả hai: $|\psi_1 + \psi_2|^2$, với các vân cách nhau $\lambda L/d$. (c) Với một máy dò ghi lại mỗi electron đi qua khe nào: $|\psi_1|^2 + |\psi_2|^2$, không có vân.
:::

Các vân giống vân của ánh sáng, với bước sóng de Broglie thay cho bước sóng ánh sáng. Ở xa các khe, các vân sáng cách nhau $\lambda L/d$ (@eq:ifr-spacing), trong đó $d$ là khoảng cách giữa hai khe và $L$ là khoảng cách tới màn.

::: example ex:dbw-bach (Các vân của Bach và các cộng sự)
Electron $\qty{600}{eV}$ đi qua hai khe cách nhau $\qty{272}{nm}$ [@bach2013]. Góc giữa hai vân sáng liền nhau bằng bao nhiêu?

Theo @eq:dbw-electron-wavelength, $\lambda = \qty{1.2264}{nm}/\sqrt{600} = \qty{50.07}{pm}$; hiệu chỉnh tương đối tính làm nó thay đổi 0,03 phần trăm. Góc giữa các vân là
$$
\frac{\lambda}{d} = \frac{\qty{50.07e-12}{m}}{\qty{272e-9}{m}} = \qty{1.84e-4}{rad},
$$
tức $\qty{0.18}{mm}$ trên một màn đặt cách $\qty{1}{m}$. Vì thế hình vân phải được phóng đại trước khi ghi lại.
:::

## Đường nào?

Giả sử một máy dò đặt cạnh các khe ghi lại mỗi electron đi qua khe nào mà không chặn nó lại. Khi đó mỗi electron có một đường đi đã biết, và biên độ của nó là $\psi_1$ hoặc $\psi_2$, không phải tổng của chúng. Mật độ trên màn trở thành $|\psi_1|^2 + |\psi_2|^2$, và các vân biến mất, @fig:dbw-two-slit (c). Feynman bàn về điều này với ánh sáng tán xạ trên electron gần các khe [@feynman1965]. Ánh sáng phân biệt được hai khe phải có bước sóng ngắn hơn $d$. Khi đó photon của nó mang động lượng lớn hơn $h/d$ và đẩy electron đủ mạnh để xoá nhoà các vân.

Hai cách mô tả trả lời hai câu hỏi. Electron được ghi nhận như một hạt, tại một điểm, với toàn bộ điện tích của nó. Còn chỗ nó dễ được ghi nhận thì theo một sóng, có giao thoa. Tên gọi của bản chất kép này là **lưỡng tính sóng-hạt**. Nó không có nghĩa là electron lúc là hòn bi, lúc là sóng. Nó có nghĩa là sóng cho xác suất của những chỗ tìm thấy hạt.

::: check chk:dbw-one-at-a-time
1. Một chấm trên máy dò của Tonomura cho bạn biết điều gì, và không cho biết điều gì?
2. Tại một điểm có $\psi_1 = -\psi_2$, có bao nhiêu electron đến khi mở cả hai khe?
3. Vì sao hình của 70 000 electron không thể đến từ những electron xô đẩy nhau trên đường đi?
:::
