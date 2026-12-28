---
title: Con lắc thử đạn
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/07-mom-ballistic-pendulum.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Viên đạn súng hoả mai bay qua một căn phòng chỉ trong vài phần nghìn giây. Năm 1742, chưa có đồng hồ nào đo được một lần bay ngắn như thế. Benjamin Robins hứng viên đạn bằng một khối nặng treo như con lắc, rồi đo xem khối lắc lên bao xa. Làm sao một cú lắc chậm lại cho biết tốc độ của viên đạn nhanh?

## Hai giai đoạn, hai định luật

**Con lắc thử đạn** là một khối nặng treo vào một điểm treo, dùng để hứng một vật bay nhanh. Viên đạn khối lượng $m$ bay với tốc độ $v$ và đâm vào khối có khối lượng $M$ đang đứng yên, @fig:mom-ballistic. Chuyển động gồm hai giai đoạn, và mỗi giai đoạn tuân theo một định luật khác nhau.

::: figure fig:mom-ballistic {fig=s15-07-ballistic width=1}
Hai giai đoạn của con lắc thử đạn, với chiều dương hướng sang phải. (a) Trước va chạm, viên đạn mang toàn bộ động lượng. (b) Ngay sau va chạm, khối và viên đạn mang cùng động lượng đó, với tốc độ thấp hơn nhiều. (c) Ở điểm cao nhất, khối đã lên cao $h$, và dây cung $c$ nối tâm của khối ở vị trí thấp nhất và ở vị trí cao nhất.
:::

*Cú va chạm.* Lấy viên đạn và khối làm hệ. Viên đạn cắm lại trong khối, nên đây là va chạm mềm (@sec:mom-sticky). Cú va chạm ngắn tới mức khối chưa kịp rời khỏi chỗ ngay dưới điểm treo. Sợi dây vẫn kéo thẳng lên, nên không có ngoại lực nào tác dụng dọc theo phương va chạm. Động lượng dọc theo phương đó được bảo toàn, và theo @eq:mom-sticky, khối bắt đầu chuyển động với vận tốc
$$ v' = \frac{m}{m+M}\,v . $$
Động năng không được bảo toàn: khối chỉ giữ lại phần $m/(m+M)$ của động năng, còn phần kia đi vào gỗ.

*Lúc lắc lên.* Giờ lấy khối, viên đạn và Trái Đất làm hệ. Lực kéo của dây và trọng lượng tạo ra hợp lực lên khối, nên động lượng của khối không được bảo toàn. Nhưng dây kéo vuông góc với chuyển động, nên không thực hiện công. Nếu bỏ qua lực cản của không khí, cơ năng được bảo toàn (@eq:cen-conservation). Khối lên cao $h$, nên như ở @sec:cen-pendulum, $v' = \sqrt{2gh}$. Kết hợp hai giai đoạn, ta được tốc độ của viên đạn:
$$ v = \frac{m+M}{m}\sqrt{2gh} . $$ {#eq:mom-ballistic}

Nhờ thừa số lớn $(m+M)/m$, phương pháp này thay một lần bay nhanh không ai đo kịp bằng một cú lắc chậm ai cũng đo được. Không được đổi chỗ hai định luật cho nhau. Nếu giữ sai động năng không đổi qua cú va chạm, ta được $v = \sqrt{(m+M)/m}\,\sqrt{2gh}$. Kết quả này chỉ chứa căn bậc hai của thừa số đúng, nên tốc độ tìm được nhỏ hơn rất nhiều.

## Con lắc của Robins

Robins mô tả thiết bị của mình trong cuốn *New Principles of Gunnery* [@robins1742, Proposition VIII], @fig:mom-robins. Một con lắc bằng sắt được treo trên một trục, gắn vào giá đỡ làm bằng các cột. Một tấm gỗ dày ở phần dưới con lắc hứng viên đạn. Một dải băng hẹp gắn vào đáy con lắc, chạy qua giữa hai lưỡi thép được một con vít ép lại. Cú lắc kéo ra một đoạn dải băng, và chiều dài đoạn đó là dây cung $c$ của cung tròn.

::: figure fig:mom-robins {fig=s15-07-robins width=0.8}
Hình phác con lắc của Robins, vẽ theo lời mô tả của ông, không chép lại hình in của ông. Đường viền nét đứt là con lắc ở điểm cao nhất. Hãy nhìn dải băng: đoạn băng mà cú lắc kéo qua hai lưỡi thép chính là dây cung $c$.
:::

Dây cung cho biết độ cao. Xét một điểm của khối cách trục một khoảng $L$, dịch ra ngang một đoạn $x$ khi lên cao $h$. Với tam giác ở trục, định lí Pythagoras cho $x^2 + (L-h)^2 = L^2$. Dây cung tạo ra tam giác thứ hai, với $c^2 = x^2 + h^2$. Kết hợp hai hệ thức, ta được $c^2 = 2Lh$, một kết quả chính xác:
$$ h = \frac{c^2}{2L} . $$

::: example ex:mom-robins (Tốc độ của viên đạn súng hoả mai từ cú lắc của Robins)
Robins bắn một viên đạn súng hoả mai nặng một phần mười hai pao. Khối sắt quay quanh trục, nên ông tính khối lượng tương đương đặt tại tâm tấm gỗ, nơi viên đạn đâm vào: 42 pao và nửa aoxơ. Tâm đó nằm dưới trục 66 inch, và dây cung tại đó gần bằng 16 inch. Tìm tốc độ của viên đạn.

Dữ kiện: $m = \qty{0.03780}{kg}$; $M = \qty{19.065}{kg}$; $L = \qty{1.6764}{m}$; $c = \qty{0.4064}{m}$; $g = \const{g}$.

Ước lượng: thừa số $(m+M)/m$ vào khoảng 500, và cú lắc cao vài xentimét cần khoảng \qty{1}{m/s}, nên $v$ gần \qty{500}{m/s}.

*Lúc lắc lên.* Khối lên cao
$$ h = \frac{c^2}{2L} = \qty{0.04926}{m} , $$
nên ngay sau va chạm, khối chuyển động với tốc độ $v' = \sqrt{2gh} = \qty{0.9831}{m/s}$.

*Cú va chạm.* Thừa số là $(m+M)/m = 505{,}4$, nên theo @eq:mom-ballistic
$$ v = \frac{m+M}{m}\,v' = \qty{497}{m/s} . $$

Đơn vị: $\sqrt{\mathrm{m/s^2} \times \mathrm{m}} = \mathrm{m/s}$, và thừa số không có đơn vị.

Kiểm tra: khối không có khối lượng cho $v = \sqrt{2gh}$, tức tốc độ của vật ném lên tới độ cao $h$. Kết quả của ta khoảng 1630 foot mỗi giây. Robins tìm được 1641, khoảng \qty{500}{m/s}, vì ông làm tròn tốc độ lắc lên thành ba và một phần tư foot mỗi giây. Viên đạn mang tới \qty{4.67}{kJ}, còn cú lắc chỉ có \qty{9.23}{J}, đúng phần $1/505{,}4$. Nếu giữ động năng không đổi qua cú va chạm, ta sẽ được \qty{22.1}{m/s}, nhỏ đi hơn hai mươi lần.
:::

::: check chk:mom-ballistic-pendulum
1. Hãy nêu hệ trong mỗi giai đoạn của con lắc thử đạn. Đại lượng nào được bảo toàn trong mỗi giai đoạn, và vì sao?
2. Viên đạn \qty{0.010}{kg} cắm vào khối \qty{1.99}{kg}, và khối lên cao \qty{0.050}{m}. Tìm $v'$ và $v$.
3. Ở câu 2, ngay sau va chạm, khối giữ lại phần nào của động năng viên đạn?
4. Một học sinh cho động năng của viên đạn ở câu 2 bằng động năng của khối sau va chạm. Bạn ấy tìm được tốc độ bao nhiêu, và sai ở đâu?
5. Viên đạn có khối lượng gấp đôi đâm vào khối ở câu 2 với cùng tốc độ. Khối lên cao gấp khoảng bao nhiêu lần?
:::
