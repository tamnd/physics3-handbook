---
title: Giản đồ lực và hệ vật
source: content/M1-mechanics/03-newtons-laws/05-free-body-diagrams.md
source_hash: "58010205"
translator: agent:m1ch03
reviewed_by: ""
---

Định luật 2 cần hợp lực tác dụng lên một vật, còn trong định luật 3 các lực đi thành từng cặp trên hai vật. Vì thế ta rất dễ đặt một lực nhầm vật, bỏ sót một lực, hoặc vẽ thêm một lực không hề có. Phần lớn các lỗi trong bài toán về lực là một trong ba lỗi đó. **Giản đồ lực** giúp ta tránh chúng. Đó là hình vẽ của riêng một vật, dưới dạng một chấm hay một hình hộp, với một mũi tên cho mỗi lực mà vật khác tác dụng lên nó. Mục này trình bày phương pháp theo năm bước và áp dụng nó cho các hệ vật liên kết với nhau.

## Phương pháp năm bước

@fig:fbd-method cho thấy năm bước đối với một khối hộp được sợi dây kéo trên mặt bàn.

::: figure fig:fbd-method {fig=m1-03-fbd-method width=1 alt="Một dải năm hình. Một: một khối hộp trên bàn được một sợi dây kéo, với một đường viền nét đứt bao quanh khối hộp. Hai: chỉ có khối hộp, với sợi dây và mặt bàn được đánh dấu là các chỗ tiếp xúc của nó. Ba: khối hộp là một chấm với bốn mũi tên cho trọng lượng, phản lực pháp tuyến, lực căng và lực ma sát. Bốn: cũng chấm đó với các trục x và y. Năm: hai phương trình cho các thành phần x và y."}
Năm bước cho một khối hộp được một sợi dây kéo trên mặt bàn nhám. (a) Chọn vật. (b) Tìm các chỗ tiếp xúc của nó: sợi dây và mặt bàn. (c) Vẽ một mũi tên cho mỗi lực: trọng lượng, phản lực pháp tuyến, lực căng và lực ma sát. (d) Chọn các trục. (e) Viết định luật 2 cho từng thành phần. Các mũi tên nằm ngang được vẽ lớn gấp 1,6 lần các mũi tên thẳng đứng.
:::

1. **Chọn vật.** Vẽ một đường khép kín bao quanh vật trên hình phác của bạn. Mọi thứ bên trong đường đó là vật, và mọi thứ bên ngoài tác dụng lên nó.
2. **Tìm các chỗ tiếp xúc.** Đi một vòng theo đường khép kín. Ở mỗi chỗ có vật khác chạm vào vật đang xét, có một [lực tiếp xúc]{.idx}: phản lực pháp tuyến, lực ma sát, lực căng của dây, hoặc một lực đẩy. Sau đó thêm các lực tác dụng từ xa. Trong tập này, đó là trọng lượng, và đôi khi là một lực từ hay một lực điện.
3. **Vẽ các lực.** Vẽ vật thành một chấm hay một hình hộp, và vẽ mỗi lực thành một mũi tên xuất phát từ nó. Đặt tên mỗi lực sao cho tên đó cho biết vật nào gây ra lực. Mũi tên nào cũng phải có một vật gây ra nó. Nếu không tìm được vật đó thì mũi tên ấy sai.
4. **Chọn các trục.** Nếu bạn biết hướng của gia tốc, hãy đặt một trục theo hướng đó. Khi đó thành phần kia của gia tốc bằng không.
5. **Viết định luật 2 cho từng thành phần.** Thêm các liên kết giữa các vật, đếm số ẩn và số phương trình, rồi giải. Kiểm tra đơn vị và các trường hợp giới hạn.

Có hai mũi tên không bao giờ được vẽ trên giản đồ lực. Thứ nhất là mũi tên $m\mathbf{a}$. Tích $m\mathbf{a}$ là kết quả của các lực, không phải là một trong các lực đó, và nó nằm ở vế bên kia của phương trình. Thứ hai là mũi tên "lực chuyển động" dọc theo vận tốc. Một vật đang chuyển động không cần lực nào để tiếp tục chuyển động (@sec:first-law), và không có vật nào gây ra một lực như vậy. @fig:fbd-block-on-table cho thấy một giản đồ đúng và hai lỗi đó.

::: figure fig:fbd-block-on-table {fig=m1-03-fbd-block-on-table width=0.9 alt="Hai giản đồ lực của một khối hộp được kéo trên mặt bàn. Bên trái, đúng: trọng lượng hướng xuống, phản lực pháp tuyến hướng lên, lực căng hướng sang phải và lực ma sát hướng sang trái. Bên phải, sai: cũng bốn lực đó cộng thêm một mũi tên ghi m a và một mũi tên ghi lực chuyển động, cả hai bị gạch chéo màu đỏ."}
Một khối hộp \qty{2.0}{kg} được một sợi dây kéo trên mặt bàn với lực \qty{10}{N}, chịu lực ma sát \qty{4.0}{N}. (a) Giản đồ lực đúng. Hợp lực là \qty{6.0}{N} hướng sang phải, nên $a = \qty{3.0}{m/s^2}$. Các mũi tên nằm ngang được vẽ lớn gấp 1,6 lần các mũi tên thẳng đứng. (b) Hai lỗi thường gặp. Không có vật nào gây ra "lực chuyển động", và $m\mathbf{a}$ không phải là một lực tác dụng lên khối hộp. Phải bỏ cả hai mũi tên này.
:::

## Nội lực và ngoại lực

Ngồi trong ô tô và lấy hết sức đẩy vào bảng điều khiển phía trước: xe không vì thế mà chạy đi. Lực đẩy của bạn tác dụng ở bên trong xe, và lực cùng cặp với nó cũng vậy. Để dùng được ý này, ta cần một tên gọi cho "chiếc xe và mọi thứ ở trong xe". Hệ vật là một tập hợp các vật mà bạn chọn để xét chung với nhau, ví dụ một đoàn tàu ba toa. Lực giữa hai vật của hệ là một **nội lực**. Lực do một vật ở ngoài hệ tác dụng lên một vật của hệ là một **ngoại lực**.

Hãy viết định luật 2 cho từng vật của hệ rồi cộng tất cả lại. Mỗi nội lực có lực cùng cặp với nó ở bên trong hệ, và theo định luật 3 hai lực của cặp cộng lại bằng không. Chỉ còn lại các ngoại lực:
$$ \mathbf{F}_\text{ext} = m_1\mathbf{a}_1 + m_2\mathbf{a}_2 + \dots + m_N\mathbf{a}_N. $$ {#eq:system-force}
Khi mọi vật có cùng gia tốc $\mathbf{a}$, vế phải là $M\mathbf{a}$ với tổng khối lượng $M$. Khi đó hệ tuân theo định luật 2 như một vật duy nhất. Vì thế động cơ của ô tô không thể tự mình làm ô tô tăng tốc: các lực của động cơ lên các bộ phận khác của xe là nội lực. Chương 5 cho thấy vế trái của @eq:system-force làm khối tâm của hệ chuyển động trong mọi trường hợp.

::: example ex:two-blocks (Hai khối hộp được đẩy cùng nhau)
Hai khối hộp chạm nhau trên một mặt bàn nằm ngang không có ma sát. Khối 1 có khối lượng $m_1 = \qty{3.0}{kg}$ và khối 2 có khối lượng $m_2 = \qty{1.0}{kg}$. Một bàn tay đẩy khối 1 về phía khối 2 với một lực nằm ngang $F = \qty{8.0}{N}$. Tìm gia tốc của các khối và lực của khối 1 lên khối 2. Sau đó bàn tay đẩy khối 2 về phía khối 1 với cùng lực đó. Điều gì thay đổi?

Xét hai khối như một hệ. Các trọng lượng và các phản lực pháp tuyến triệt tiêu nhau theo phương $y$. Ngoại lực nằm ngang duy nhất là lực đẩy $F$ của bàn tay, nên $a = F/(m_1 + m_2) = \qty{8.0}{N}/\qty{4.0}{kg} = \qty{2.0}{m/s^2}$.

Bây giờ vẽ giản đồ lực của riêng khối 2, như trong @fig:connected-blocks. Lực nằm ngang duy nhất tác dụng lên nó là lực đẩy $F_\text{c}$ của khối 1. Vậy $F_\text{c} = m_2 a = \qty{1.0}{kg} \times \qty{2.0}{m/s^2} = \qty{2.0}{N}$. Kiểm tra với khối 1: nó chịu $F$ hướng về phía trước và $F_\text{c}$ hướng về phía sau, và $F - F_\text{c} = \qty{6.0}{N} = m_1 a$.

Khi bàn tay đẩy khối 2, lực tiếp xúc phải làm tăng tốc khối 1, là khối có khối lượng lớn hơn. Khi đó $F_\text{c} = m_1 a = \qty{6.0}{N}$. Gia tốc vẫn như cũ, nhưng lực tiếp xúc lớn gấp ba lần. Lực tiếp xúc chỉ có việc làm tăng tốc khối mà bàn tay không chạm vào, nên độ lớn của nó phụ thuộc vào khối lượng của khối đó.
:::

::: figure fig:connected-blocks {fig=m1-03-connected-blocks width=1 alt="Ở trên: một bàn tay đẩy một khối hộp 3 kilôgam sang phải, tì vào một khối hộp 1 kilôgam trên mặt bàn. Bên dưới: giản đồ lực của từng khối. Khối 1 có lực đẩy 8 niutơn hướng sang phải và lực tiếp xúc 2 niutơn hướng sang trái. Khối 2 có lực tiếp xúc 2 niutơn hướng sang phải. Cả hai đều có trọng lượng và phản lực pháp tuyến."}
Hai khối hộp được đẩy cùng nhau với lực \qty{8.0}{N}. (a) Bố trí. (b) Khối 1: bàn tay đẩy nó với \qty{8.0}{N} và khối 2 đẩy ngược lại nó với \qty{2.0}{N}. (c) Khối 2: khối 1 đẩy nó với \qty{2.0}{N}. Hai lực tiếp xúc là một cặp lực tương tác và có cùng màu. Các mũi tên nằm ngang được vẽ lớn gấp sáu lần các mũi tên thẳng đứng, và (c) được vẽ với tỉ lệ gấp đôi (b).
:::

## Liên kết

Khi đầu máy của đoàn tàu đi được một mét, mỗi toa phía sau cũng phải đi được một mét. Các vật nối với nhau không chuyển động tự do. Một sợi dây, một thanh cứng hay một bề mặt ràng buộc chuyển động của chúng, và các ràng buộc đó gọi là các **liên kết**. Mỗi liên kết cho một phương trình giữa các gia tốc, và nếu thiếu chúng thì các phương trình của định luật 2 chưa đủ để giải bài toán. Ba liên kết hay gặp là:

- một vật trên mặt bàn nằm ngang cố định có $a_y = 0$;
- hai vật chạm nhau và chuyển động cùng nhau có cùng gia tốc;
- hai vật nối với nhau bằng một sợi dây không giãn vắt qua ròng rọc có gia tốc cùng độ lớn, một vật đi lên và một vật đi xuống.

Với một sợi dây lí tưởng, tổng chiều dài không đổi. Nếu một đầu đi xuống \qty{1}{cm}, đầu kia đi lên \qty{1}{cm}. Với một trục $y$ hướng lên cho mỗi vật, $y_1 + y_2$ không đổi, nên $v_1 = -v_2$ và $a_1 = -a_2$. Một sợi dây không có khối lượng có lực căng như nhau ở mọi điểm, và một ròng rọc không có khối lượng, không có ma sát thì giữ cho lực căng ở hai bên bằng nhau.

## Máy Atwood

[Máy Atwood]{.idx key="máy Atwood"} gồm hai vật nặng ở hai đầu một sợi dây vắt qua ròng rọc, như trong @fig:atwood-machine. George Atwood chế tạo nó vào những năm 1780 để làm chậm sự rơi tự do, nhờ đó có thể đo thời gian rơi bằng đồng hồ. Khi hai vật nặng gần bằng nhau, gia tốc chỉ là một phần nhỏ của $g$.

::: figure fig:atwood-machine {fig=m1-03-atwood-machine interactive=atwood-machine width=1 alt="Bên trái: một ròng rọc có sợi dây vắt qua và hai vật nặng treo 1,0 và 1,2 kilôgam, với các mũi tên gia tốc. Ở giữa: giản đồ lực của hai vật nặng, mỗi vật có lực căng hướng lên và trọng lượng hướng xuống. Bên phải: với ba cặp vật nặng, lực căng là một dấu nằm giữa hai trọng lượng."}
Máy Atwood. (a) Các vật nặng \qty{1.0}{kg} và \qty{1.2}{kg} trên một sợi dây vắt qua ròng rọc. (b) Các giản đồ lực: lực căng $F_T$ = \qty{10.70}{N} hướng lên trên mỗi vật, các trọng lượng $m_1g$ và $m_2g$ hướng xuống. (c) Với ba cặp vật nặng (\qty{1.0}{kg} đi với \qty{1.2}{kg}, \qty{2.0}{kg} và \qty{4.0}{kg}), lực căng luôn nằm giữa hai trọng lượng. Trong hình động, bạn chọn hai khối lượng.
:::

::: derivation der:atwood (Gia tốc của máy Atwood)
Xét một sợi dây không có khối lượng và không giãn, và một ròng rọc không có khối lượng và không có ma sát. Khi đó lực căng $F_T$ như nhau ở hai bên. Chọn một trục $y$ hướng lên cho mỗi vật và cho $m_2 > m_1$, sao cho vật 1 đi lên với gia tốc $a$ và vật 2 đi xuống với gia tốc $a$. Định luật 2 cho mỗi vật là
$$ F_T - m_1 g = m_1 a, \qquad m_2 g - F_T = m_2 a. $$
Cộng hai phương trình. Lực căng triệt tiêu, và $(m_2 - m_1)g = (m_1 + m_2)a$, nên
$$ a = \frac{m_2 - m_1}{m_1 + m_2}\,g. $$ {#eq:atwood-a}
Thay $a$ vào phương trình thứ nhất:
$$ F_T = m_1(g + a) = \frac{2m_1m_2}{m_1 + m_2}\,g. $$ {#eq:atwood-t}
Đơn vị của cả hai kết quả đều đúng: $a$ là một số nhân với $g$, và $F_T$ là một khối lượng nhân với $g$.
:::

Các kết quả này đứng vững trước ba phép kiểm tra. Khi $m_1 = m_2$, $a = 0$ và $F_T = m_1 g$: các vật nặng cân bằng. Khi $m_2 \gg m_1$, $a \to g$ và vật 2 rơi tự do, còn $F_T \to 2m_1g$ làm vật 1 đi lên với gia tốc $g$. Lực căng luôn nằm giữa hai trọng lượng, $m_1g < F_T < m_2g$: nó phải lớn hơn $m_1 g$ để nâng vật 1, và nhỏ hơn $m_2 g$ để vật 2 rơi xuống. @fig:atwood-a-vs-mass-ratio cho thấy gia tốc và lực căng theo tỉ số các khối lượng.

::: example ex:atwood (Máy Atwood với 1,0 kg và 1,2 kg)
Các vật nặng $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{1.2}{kg}$ treo trên một sợi dây nhẹ vắt qua một ròng rọc nhẹ không có ma sát. Tìm gia tốc, lực căng, và thời gian để các vật đi được \qty{1.0}{m} từ trạng thái đứng yên.

Các giản đồ lực nằm trong @fig:atwood-machine. Với $g = \const{g}$, @eq:atwood-a cho $a = (m_2 - m_1)g/(m_1 + m_2) = \qty{0.892}{m/s^2}$, và @eq:atwood-t cho $F_T = 2m_1m_2g/(m_1 + m_2) = \qty{10.70}{N}$. Giá trị này nằm giữa hai trọng lượng $m_1g$ và $m_2g = \qty{11.77}{N}$. Từ $d = \tfrac{1}{2}at^2$, các vật đi được $d = \qty{1.0}{m}$ trong $t = \sqrt{2d/a} = \qty{1.50}{s}$. Một lần rơi tự do \qty{1.0}{m} mất \qty{0.45}{s}. Cỗ máy làm chuyển động chậm đi hơn ba lần, và ta đo được thời gian bằng một chiếc đồng hồ bấm giây cầm tay.
:::

::: figure fig:atwood-a-vs-mass-ratio {fig=m1-03-atwood-a-vs-mass-ratio width=0.85 alt="Hai đường cong theo tỉ số khối lượng m2 chia cho m1, từ 1 đến 10. Gia tốc chia cho g tăng từ 0 tiến tới 1. Lực căng chia cho m1 g tăng từ 1 tiến tới 2. Các chấm đánh dấu các tỉ số 1,2; 2 và 4."}
Gia tốc $a/g$ và lực căng $F_T/(m_1g)$ của máy Atwood theo tỉ số khối lượng $m_2/m_1$. Các chấm là ba cặp vật của @fig:atwood-machine.
:::

Một ròng rọc thật có khối lượng và có ma sát, và sợi dây cũng có khối lượng. Mỗi yếu tố đó làm gia tốc nhỏ hơn giá trị cho bởi @eq:atwood-a. Chương 8 tính thêm khối lượng của ròng rọc.

::: check chk:free-body-diagrams
1. Một quả bóng bay trong không khí sau một cú đá. Bỏ qua không khí. Vẽ giản đồ lực của nó. Có lực nào dọc theo vận tốc của nó không?
2. Trong @ex:two-blocks, lực của khối 2 lên khối 1 bằng bao nhiêu khi bàn tay đẩy khối 1?
3. Một máy Atwood có các vật nặng \qty{2.0}{kg} và \qty{3.0}{kg}. Tìm gia tốc của nó và lực căng của sợi dây.
:::
