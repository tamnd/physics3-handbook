---
title: Hình ảnh của một nguyên tử
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/06-hyd-orbitals.md
source_hash: "660ea696"
translator: agent
reviewed_by: ""
---

Nhiều lớp học treo một tấm tranh vẽ các quả bóng và quả tạ nhiều màu, bên dưới ghi chữ "nguyên tử". Nguyên tử trông như thế sao? Tấm tranh không sai. Nhưng nó trả lời một câu hỏi và giấu đi câu trả lời cho những câu khác. Bây giờ bạn đã có các hàm sóng chính xác, nên bạn tự vẽ được các bức hình và nói được mỗi bức cho thấy điều gì.

## Một cái tên có bẫy

Hàm sóng của một electron trong nguyên tử gọi là **obitan nguyên tử**. Từ này phiên theo chữ "orbital" mà Robert Mulliken đề nghị vào năm 1932 để gọi cho gọn [@mulliken1932]. Ông lấy nó từ chữ "orbit", nghĩa là quỹ đạo, và cái bẫy nằm ở đó. Obitan không phải là đường đi, cũng không phải là vết chạy. Nó là một hàm có giá trị tại mỗi điểm của không gian.

Tên của một obitan gồm một con số và một chữ cái. Con số là $n$. Chữ cái thay cho $l$: s, p, d, f ứng với 0, 1, 2, 3. Sau bốn chữ này, bảng chữ cái đi tiếp với g và h. Các chữ đầu tiên đến từ tên tiếng Anh mà người ta đặt cho các vạch quang phổ: sharp, principal, diffuse và fundamental. Chúng không cho biết gì về hình dạng.

Với $l \ge 1$, cần thêm một thông tin thứ ba là hướng. Bạn cho $m_l$, hoặc dùng các hàm thực ở @sec:agm-sum rồi gọi tên trục. Vậy $2\mathrm{p}_z$ là trạng thái có $n = 2$ và $l = 1$, với quả tạ nằm dọc theo $z$. Đó là trạng thái có $m_l = 0$.

## Hình thứ nhất: một lát cắt

Hàm sóng choán cả không gian, còn trang giấy thì phẳng. Vậy hãy cắt nguyên tử qua chính giữa rồi tô màu mặt cắt. @fig:hyd-cuts làm việc này cho chín trạng thái có $m_l = 0$. Màu đỏ nghĩa là $\psi$ dương, màu xám nghĩa là $\psi$ âm. Màu càng đậm thì giá trị càng lớn.

::: figure fig:hyd-cuts {fig=q2-08-cuts width=1}
Chín obitan có $m_l = 0$, cắt qua proton. Đỏ: $\psi$ dương. Xám: $\psi$ âm. Ba độ đậm bắt đầu từ 3, 10 và 30 phần trăm của giá trị lớn nhất. Trục $z$ hướng lên trên. Mỗi ô có thang riêng, và vạch ngang cho biết thang ấy.
:::

Hãy nhìn các ranh giới giữa đỏ và xám. Ở đó $\psi$ bằng không, và không bao giờ gặp electron. Có hai loại ranh giới.

- *Đường tròn.* Chúng đến từ các nút của $R$. Có $n - l - 1$ đường. Trong không gian, mỗi đường tròn là một mặt cầu.
- *Đường thẳng qua proton.* Chúng đến từ các điểm không của $Y_l^{m_l}$, và có $l$ đường. Trong không gian, mỗi đường là một mặt phẳng hoặc một mặt nón.

Cộng lại có $n - 1$ ranh giới. Vậy số ranh giới tất cả cho biết $n$, còn số đường thẳng cho biết $l$. Đi sang phải một ô thì có thêm một đường tròn. Đi xuống một ô thì có thêm một đường thẳng.

::: example ex:hyd-read (Đọc một bức hình)
Hình của một obitan có hai đường tròn và một đường thẳng. Đó là trạng thái nào, và cần bao nhiêu năng lượng để giải phóng electron?

*Các con số.* Một đường thẳng nghĩa là $l = 1$. Hai đường tròn nghĩa là $n - l - 1 = 2$, nên $n = 4$. Trạng thái là 4p.

*Năng lượng.* $E_4 = -\qty{13.6}{eV}/16 = -\qty{0.85}{eV}$. Vậy cần $\qty{0.85}{eV}$.

*Điều bạn không cần đến.* Màu không ảnh hưởng gì đến câu trả lời. Nếu bạn đổi đỏ và xám cho nhau ở khắp nơi thì $\psi$ thành $-\psi$, và đó vẫn là cùng một trạng thái.
:::

## Hình thứ hai: một đám chấm

Lát cắt cho thấy $\psi$. Nhưng thí nghiệm không tìm thấy $\psi$, nó tìm thấy electron ở các chỗ. Hình thứ hai bắt chước điều này. Hãy lấy nhiều nguyên tử ở cùng một trạng thái, đo xem electron ở đâu trong từng nguyên tử, rồi đánh một chấm vào đó. Mọi chấm vẽ chung vào một hình làm thành một đám mây, như ở @fig:hyd-opening.

::: figure fig:hyd-three-pictures {fig=q2-08-three-pictures width=1 interactive=hyd-dots}
Trạng thái $2\mathrm{p}_z$ qua ba bức hình cùng một thang. (a) Lát cắt có dấu của $\psi$. (b) Kết quả của 900 phép đo, nhìn từ bên cạnh. (c) Một mặt chứa electron ở bên trong trong 90 trên 100 phép đo. Trong hình động, bạn chọn một trạng thái rồi cho các chấm lần lượt hiện ra. Bạn cũng nhìn được đám mây từ trên xuống.
:::

Đám mây cho thấy mật độ, và cùng với nó là mọi mặt cầu và mặt phẳng luôn để trống. Nó không cho thấy dấu của $\psi$. Và nó dễ bị hiểu sai. Các chấm là nhiều kết quả, nhưng trong nguyên tử chỉ có một electron. Electron không loang ra như sương mù, và cũng không chạy từ chấm này sang chấm kia. Mỗi chấm thuộc về một nguyên tử mới, được chuẩn bị theo cùng một cách.

## Hình thứ ba: một mặt

Các quả bóng và quả tạ trên tấm tranh là những mặt, @fig:hyd-three-pictures (c). Hãy lấy mọi điểm mà ở đó $|\psi|^2$ có một giá trị đã chọn, và chọn giá trị này sao cho electron nằm bên trong trong 90 trên 100 phép đo. Ở bên trong, mật độ chỗ nào cũng lớn hơn giá trị ấy, còn ở bên ngoài thì nhỏ hơn.

Một mặt thì dễ vẽ, và nhìn qua là thấy ngay các hướng. Các nhà hoá học cần điều này nhất. Nhưng nó cũng có những cái bẫy lớn nhất:

- *Nó trông như một lớp da.* Không có lớp da nào cả. Trong 10 trên 100 phép đo, electron ở bên ngoài. Với trạng thái cơ bản, quả cầu 90 phần trăm có bán kính $2{,}66\,a$. Với 99 phần trăm thì là $4{,}20\,a$. Cái mép là do người vẽ chọn.
- *Nó giấu phần bên trong.* Mặt của 2s là một mặt cầu, giống như của 1s. Không thấy được mặt cầu trống ở $r = 2a$.
- *Màu của nó trông như điện tích.* Màu cho biết dấu của $\psi$. Điện tích của electron thì âm ở cả hai nửa của quả tạ.

| Hình | Cho thấy | Giấu đi |
| --- | --- | --- |
| lát cắt | dấu của $\psi$, mọi nút | những gì nằm trước và sau mặt cắt |
| đám chấm | kết quả của các phép đo | dấu của $\psi$ |
| mặt | hướng và kích thước áng chừng | các nút ở bên trong, và cái đuôi mỏng |

: Ba bức hình của một trạng thái. {#tbl:hyd-pictures}

## Vậy nguyên tử có giống quả tạ không?

Một nguyên tử hiđrô ở trạng thái $2\mathrm{p}_z$ có mật độ hình quả tạ. Nhưng phải có ai đó chuẩn bị nó sao cho trục của nó là $z$. Hãy lấy một chất khí trong đó cả ba trạng thái p có khả năng như nhau. Khi ấy, chấm của mọi nguyên tử gộp lại thành một đám mây tròn (@eq:agm-full). Trong chất khí không có hướng nào đặc biệt, nên cũng không hướng nào hiện ra được.

Có thấy được những chỗ không có chấm trong một thí nghiệm không? Với một trường hợp tương tự, người ta đã làm được vào năm 2013 [@stodolna2013]. Một tia laser đưa electron của các nguyên tử hiđrô đặt trong điện trường lên một trạng thái mà từ đó chúng rò ra ngoài từ từ. Một thấu kính điện ném chúng lên màn, từng electron một. Sau nhiều electron, trên màn hiện ra các vành sáng và tối. Các vành tối là những nút của hàm sóng trong nguyên tử, được phóng to đến mức mắt thấy được.

::: check chk:hyd-orbitals
1. Hãy vẽ lát cắt của một trạng thái 3p có $m_l = 0$. Có bao nhiêu đường tròn và bao nhiêu đường thẳng mà ở đó $\psi$ bằng không?
2. Một cuốn sách vẽ hai quả bóng to nhỏ khác nhau và ghi "1s" và "2s" ở dưới. Khác biệt nào giữa hai trạng thái còn thiếu trong hình?
3. Có người nói rằng electron ở $2\mathrm{p}_z$ phải bay qua mặt phẳng $z = 0$ để đi từ nửa này sang nửa kia. Bạn trả lời thế nào?
:::
