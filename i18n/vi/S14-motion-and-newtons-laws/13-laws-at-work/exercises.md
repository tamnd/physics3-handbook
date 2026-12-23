---
title: Bài tập
source: content/S14-motion-and-newtons-laws/13-laws-at-work/exercises.md
source_hash: "d5be5b65"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Coi mỗi dây, dây thừng và dây cáp là nhẹ, luôn căng và không giãn. Coi mỗi ròng rọc là nhẹ và trơn, trừ khi bài nói khác. Bỏ qua không khí. Mỗi mặt dốc được cho bằng chiều cao $h$, cạnh đáy $d$ và chiều dài $L$, như ở @sec:frc-slope-parts. Vẽ giản đồ lực của từng vật trước khi viết định luật 2, như ở @sec:nla-method.

## Phương pháp

::: exercise exr:nla-mistake (Tìm chỗ sai) {level=1 kind=context}
Một em bé kéo xe trượt tuyết \qty{12}{kg} trên mặt tuyết nằm ngang bằng một sợi dây nằm ngang, @fig:nla-exr-mistake. Lực kéo của dây là $F = \qty{30}{N}$, và giữa xe trượt và mặt tuyết $\mu_k = 0{,}10$ (số liệu giả định). Một học sinh viết: "Lực ma sát là $0{,}10 \times \qty{12}{kg} \times \const{g} = \qty{11.77}{N}$. Vậy $F_\text{net} = \qty{30}{N} + \qty{11.77}{N}$, và $a = \qty{3.48}{m/s^2}$." (a) Tìm bước sai trong giản đồ và trong bài làm. (b) Tìm gia tốc đúng. (c) Kiểm tra công thức của học sinh bằng giới hạn $F = 0$. Công thức nói gì về chiếc xe trượt không có ai kéo? (d) Xe trượt xuất phát từ trạng thái đứng yên. Tìm thời gian nó cần để đi được \qty{5.0}{m}.
:::

::: figure fig:nla-exr-mistake {fig=s14-13-exr-mistake width=1}
Xe trượt tuyết của @exr:nla-mistake (số liệu giả định). (a) Tình huống. (b) Giản đồ lực của học sinh. Hãy so sánh chiều của mỗi mũi tên với chuyển động của xe trượt.
:::

::: exercise exr:nla-three-formulas (Kiểm tra công thức trước) {level=2 kind=derivation}
Một khối vật khối lượng $m$ nằm trên mặt bàn nằm ngang nhẵn, mỗi mép bàn có một ròng rọc, @fig:nla-exr-two-hang. Từ mỗi bên khối vật, một sợi dây vắt qua một ròng rọc. Vật $m_1$ treo ở dây bên trái, và vật $m_2$ lớn hơn treo ở dây bên phải. Bốn học sinh đưa ra công thức cho độ lớn của gia tốc:
$$ \text{(A)}\ a = \frac{(m_2 - m_1)\,g}{m_1 + m_2} , \quad \text{(B)}\ a = \frac{(m_2 - m_1)\,g}{m + m_1 + m_2} , \quad \text{(C)}\ a = \frac{m_2 - m_1}{m + m_1 + m_2} , \quad \text{(D)}\ a = \frac{(m_1 + m_2)\,g}{m + m_1 + m_2} . $$
(a) Kiểm tra mỗi công thức bằng đơn vị, bằng trường hợp $m_1 = m_2$, và với $m$ rất lớn so với $m_1$ và $m_2$. Công thức nào qua được cả ba phép thử? (b) Chứng tỏ rằng công thức qua được phép thử cũng cho máy Atwood ở @sec:nla-atwood khi $m = 0$. (c) Suy ra gia tốc từ định luật 2 cho từng vật trong ba vật. (d) Tìm lực kéo $F_{T1}$ của dây bên trái và $F_{T2}$ của dây bên phải theo các khối lượng, $g$ và $a$. (e) Lấy $m = \qty{2.0}{kg}$, $m_1 = \qty{0.50}{kg}$ và $m_2 = \qty{1.5}{kg}$. Tìm $a$, $F_{T1}$ và $F_{T2}$, và kiểm tra rằng $F_{T2} - F_{T1} = m a$.
:::

::: figure fig:nla-exr-two-hang {fig=s14-13-exr-two-hang width=1}
Khối vật trên mặt bàn nhẵn, giữa hai vật treo (@exr:nla-three-formulas). Mỗi dây vắt qua ròng rọc riêng của nó. Hãy tìm vật treo nặng hơn.
:::

## Các vật chuyển động cùng nhau

::: exercise exr:nla-tractor (Máy kéo kéo hai rơ moóc) {level=1 kind=computation}
Một máy kéo kéo hai rơ moóc thành một hàng trên con đường nằm ngang trong trang trại, @fig:nla-exr-tractor. Một thanh nối máy kéo với rơ moóc trước \qty{1200}{kg}, và thanh thứ hai nối rơ moóc này với rơ moóc sau \qty{800}{kg}. Các thanh nối nhẹ và nằm ngang. Lực của thanh trước là $F_{T1}$, và lực của thanh sau là $F_{T2}$. (a) Máy kéo nhanh dần với gia tốc \qty{0.60}{m/s^2}. Bỏ qua lực ma sát của mặt đường, và tìm $F_{T1}$ và $F_{T2}$. (b) Bây giờ mỗi rơ moóc chịu lực cản lăn bằng 0,020 trọng lượng của nó (số liệu giả định). Tìm lực của hai thanh với cùng gia tốc. (c) Máy kéo phanh và chậm dần với gia tốc \qty{1.5}{m/s^2}, với cùng lực cản. Tìm lực của mỗi thanh. Mỗi thanh kéo hay đẩy rơ moóc phía sau nó?
:::

::: figure fig:nla-exr-tractor {fig=s14-13-exr-tractor width=1}
Máy kéo kéo hai rơ moóc bằng các thanh nối nhẹ trên con đường nằm ngang (@exr:nla-tractor). Thanh trước nối máy kéo với rơ moóc trước. Hãy so sánh khối lượng của hai rơ moóc.
:::

::: exercise exr:nla-boxes (Hai thùng hàng trên sàn nhám) {level=2 kind=computation}
Hai thùng hàng đặt sát nhau trên sàn nằm ngang, một thùng $m_1 = \qty{30}{kg}$ và một thùng $m_2 = \qty{20}{kg}$. Một công nhân đẩy thùng lớn bằng lực nằm ngang $F = \qty{180}{N}$, và cả hai thùng cùng trượt. Giữa mỗi thùng và sàn $\mu_k = 0{,}25$ (số liệu giả định). (a) Tìm gia tốc của hai thùng. (b) Tìm lực đẩy của thùng lớn lên thùng nhỏ. Kiểm tra lại bằng hệ là thùng lớn. (c) Chứng tỏ rằng lực đẩy này bằng $F m_2 / (m_1 + m_2)$, và không phụ thuộc vào $\mu_k$. Giải thích vì sao. (d) Bây giờ sàn dưới thùng nhỏ nhẵn, còn dưới thùng lớn vẫn có $\mu_k = 0{,}25$. Tìm gia tốc và lực đẩy giữa hai thùng. Vì sao kết quả của (c) không còn đúng ở đây?
:::

::: exercise exr:nla-tow (Kéo ô tô hỏng) {level=2 kind=context}
Một ô tô \qty{1200}{kg} kéo một ô tô hỏng \qty{1000}{kg} trên con đường nằm ngang, @fig:nla-exr-tow. Dây kéo nằm ngang, và đứt nếu lực kéo của nó lớn hơn \qty{2500}{N}. Lực cản của mặt đường và không khí là \qty{350}{N} lên xe trước và \qty{300}{N} lên xe được kéo (số liệu giả định). (a) Tìm gia tốc lớn nhất mà dây cho phép. (b) Tìm lực đẩy của mặt đường lên các bánh chủ động của xe trước ứng với gia tốc này. Kiểm tra lại bằng hệ gồm hai xe. (c) Tìm thời gian ngắn nhất để đạt \qty{15}{m/s} từ trạng thái đứng yên. (d) Sau đó người lái xe trước giảm tốc với gia tốc hãm \qty{1.0}{m/s^2}. Tìm gia tốc hãm của xe được kéo khi nó không tự phanh. Vì sao người lái xe được kéo phải phanh, và với lực bao nhiêu?
:::

::: figure fig:nla-exr-tow {fig=s14-13-exr-tow width=1}
Ô tô kéo một ô tô hỏng bằng dây kéo nằm ngang (@exr:nla-tow). Hãy so sánh khối lượng của hai xe.
:::

## Máy Atwood

::: exercise exr:nla-atwood-design (Thiết kế một lần rơi chậm) {level=1 kind=computation}
Một giáo viên muốn có máy Atwood mà vật nặng hơn rơi với $a = g/10$. Vật nhẹ hơn có $m_1 = \qty{0.200}{kg}$. (a) Dùng @eq:nla-atwood-a để tìm $m_2$. (b) Tìm lực căng $F_T$, và kiểm tra lại bằng định luật 2 cho từng vật. (c) Tìm thời gian vật nặng hơn cần để rơi \qty{0.80}{m} từ trạng thái đứng yên. (d) Một học sinh thay $m_2$ bằng vật \qty{20}{kg}. Tìm $a$ và $F_T$. So sánh chúng với $g$ và với $2 m_1 g$, và giải thích kết quả.
:::

::: exercise exr:nla-lift (Đối trọng của thang máy) {level=2 kind=context}
Buồng thang máy cùng những người trong đó có khối lượng \qty{1120}{kg}. Một sợi cáp đi từ buồng thang lên, vắt qua một bánh xe ở đỉnh giếng thang, rồi xuống một đối trọng \qty{1000}{kg}, @fig:nla-exr-lift. Coi cáp là nhẹ, và bánh xe là ròng rọc nhẹ và trơn. Động cơ đã tắt, và không có ma sát. (a) Phanh nhả ra, và buồng thang bắt đầu chuyển động từ trạng thái đứng yên. Tìm gia tốc của buồng thang cùng chiều của nó, và lực căng của cáp. (b) Động cơ phải tác dụng lực bao nhiêu để giữ buồng thang đứng yên? So sánh lực này với trọng lượng của buồng thang. (c) Buồng thang rỗng có khối lượng \qty{800}{kg}. Tìm gia tốc của nó cùng chiều khi phanh nhả ra. (d) Trong trường hợp (a), một hành khách \qty{80}{kg} đứng trên sàn buồng thang. Tìm lực đẩy của sàn lên anh ấy, và so sánh với trọng lượng của anh ấy. (e) Giải thích vì sao thang máy có đối trọng.
:::

::: figure fig:nla-exr-lift {fig=s14-13-exr-lift width=0.9}
Buồng thang máy và đối trọng treo trên một sợi cáp vắt qua bánh xe ở đỉnh giếng thang (@exr:nla-lift). Hãy so sánh khối lượng của hai vật.
:::

## Khối vật trên mặt bàn

::: exercise exr:nla-bench (Quả nặng có khe trên giá treo) {level=2 kind=computation}
Một khối vật $m_1 = \qty{0.75}{kg}$ nằm trên bàn thí nghiệm nằm ngang, @fig:nla-exr-bench. Một sợi dây đi từ khối vật, vắt qua ròng rọc ở mép bàn, tới một giá treo \qty{50}{g}. Mỗi quả nặng có khe đặt lên giá treo cũng nặng \qty{50}{g}. Giữa khối vật và mặt bàn $\mu_s = 0{,}45$ và $\mu_k = 0{,}30$ (số liệu giả định). (a) Một học sinh lần lượt đặt thêm từng quả nặng có khe. Tìm khối lượng treo mà tại đó khối vật bắt đầu chuyển động. (b) Với \qty{0.30}{kg} treo trên dây, tìm lực ma sát lên khối vật, và gọi tên loại ma sát. (c) Khối vật trượt khi treo \qty{0.35}{kg} trên dây. Tìm $a$ và $F_T$, và so sánh $F_T$ với trọng lượng của vật treo. (d) Tìm thời gian để vật treo rơi \qty{0.50}{m} từ trạng thái đứng yên. (e) Tìm $a$ với cùng vật treo trên máng đệm khí nhẵn.
:::

::: figure fig:nla-exr-bench {fig=s14-13-exr-bench width=1}
Khối vật trên bàn thí nghiệm, được kéo bởi giá treo có các quả nặng có khe (@exr:nla-bench). Hãy đếm số quả nặng có khe trên giá treo.
:::

::: exercise exr:nla-crevasse (Hai người leo núi trên sông băng) {level=2 kind=context}
Hai người leo núi đi trên một sông băng nằm ngang, buộc với nhau bằng một sợi dây, @fig:nla-exr-crevasse. Người B, \qty{75}{kg}, rơi xuống một khe nứt. Người A, \qty{65}{kg}, vẫn ở trên mặt tuyết, và dây vắt qua mép khe nứt. Coi mép khe nứt là ròng rọc nhẹ và trơn, và đoạn dây trên mặt tuyết là nằm ngang. (a) Mặt tuyết dưới A nhẵn. Tìm gia tốc của hai người và lực kéo của dây. (b) Giữa A và mặt tuyết $\mu_s = 0{,}30$ (số liệu giả định). Lực ma sát có làm B dừng lại được không? Tìm $\mu_s$ nhỏ nhất có thể giữ B đứng yên. (c) A trượt với $\mu_k = 0{,}20$ (số liệu giả định). Tìm $a$, $F_T$ và quãng đường B rơi trong \qty{1.0}{s} đầu tiên. (d) A cắm rìu băng vào tuyết và dừng lại. Tìm lực mà rìu phải tác dụng để giữ cả hai người đứng yên.
:::

::: figure fig:nla-exr-crevasse {fig=s14-13-exr-crevasse width=1}
Người leo núi B treo trong khe nứt, và dây vắt qua mép khe nứt tới người leo núi A trên mặt tuyết (@exr:nla-crevasse). Hãy tự vẽ các lực tác dụng lên từng người.
:::

## Khối vật trên mặt dốc

::: exercise exr:nla-ramp (Thùng hàng không chịu chuyển động mãi) {level=2 kind=computation}
Một thùng hàng \qty{4.0}{kg} nằm trên mặt dốc chất hàng có $h = \qty{0.50}{m}$, $d = \qty{1.20}{m}$ và $L = \qty{1.30}{m}$, @fig:nla-exr-ramp. Một sợi dây đi từ thùng lên dọc theo mặt dốc, vắt qua ròng rọc ở đỉnh, tới một cái xô \qty{1.5}{kg}. Giữa thùng và mặt dốc $\mu_s = 0{,}25$ và $\mu_k = 0{,}20$ (số liệu giả định). (a) Tìm thành phần dọc theo mặt dốc và thành phần vuông góc với mặt dốc của trọng lượng thùng. (b) Thùng đứng yên. Tìm lực ma sát nghỉ lên thùng và chiều của nó. Kiểm tra xem mặt dốc có cho được lực ma sát này không. (c) Một công nhân đẩy mạnh cho thùng đi lên mặt dốc với tốc độ \qty{0.80}{m/s}. Tìm gia tốc của thùng khi nó trượt lên, và quãng đường nó đi được trước khi dừng. (d) Công nhân đẩy cho thùng đi xuống mặt dốc với tốc độ \qty{0.80}{m/s}. Tìm gia tốc và quãng đường nó đi được. (e) Giải thích vì sao thùng đứng yên ở cuối (c) và ở cuối (d).
:::

::: figure fig:nla-exr-ramp {fig=s14-13-exr-ramp width=1}
Thùng hàng trên mặt dốc chất hàng, buộc vào một cái xô treo qua ròng rọc ở đỉnh (@exr:nla-ramp). Các cạnh của mặt dốc được vẽ theo tỉ lệ.
:::

::: exercise exr:nla-two-slopes (Hai mặt dốc và một sợi dây) {level=3 kind=derivation}
Một cái nêm có hai mặt nhẵn gặp nhau ở một ròng rọc trên đỉnh, @fig:nla-exr-two-slopes. Cả hai mặt có cùng chiều cao $h$. Mặt bên trái có chiều dài $L_1$, và mặt bên phải có chiều dài $L_2$. Một sợi dây vắt qua ròng rọc nối khối vật $m_1$ trên mặt bên trái với khối vật $m_2$ trên mặt bên phải. (a) Lấy chiều dương là chiều $m_2$ đi xuống dọc theo mặt của nó. Suy ra gia tốc của hai khối vật. (b) Tìm điều kiện của các khối lượng để hai khối vật đứng yên. (c) Lấy $h = \qty{0.60}{m}$, $L_1 = \qty{1.00}{m}$, $L_2 = \qty{0.75}{m}$ và hai khối vật \qty{2.0}{kg}. Tìm $a$ và $F_T$. (d) Chứng tỏ rằng kết quả (a) của bạn cho @eq:nla-slope khi không có ma sát, lúc mặt bên phải dựng đứng. (e) Giải thích bằng lời vì sao khối vật trên mặt dốc hơn đi xuống.
:::

::: figure fig:nla-exr-two-slopes {fig=s14-13-exr-two-slopes width=1}
Hai khối vật trên hai mặt nhẵn của một cái nêm, nối với nhau bằng dây vắt qua ròng rọc ở đỉnh (@exr:nla-two-slopes). Hãy so sánh độ dốc của hai mặt.
:::

## Cột mốc

::: exercise exr:nla-ms-track (Dự đoán, rồi đo) {level=2 kind=data}
Một xe đẩy $m_1 = \qty{0.500}{kg}$ chạy trên đường ray nằm ngang, được kéo bởi một vật treo $m_2 = \qty{0.060}{kg}$. Cân đọc mỗi khối lượng tới \qty{1}{g} (số liệu giả định). (a) Dự đoán $a$ khi không có ma sát. (b) Tìm xem \qty{1}{g} của mỗi khối lượng làm dự đoán thay đổi bao nhiêu, và cho dự đoán kèm độ bất định. (c) Năm lần chạy cho $a = \qty{1.00}{m/s^2} \pm \qty{0.02}{m/s^2}$ (số liệu giả định). Dự đoán có qua được phép kiểm tra ở @sec:nla-milestone không? (d) Trong lần đo ma sát, xe đẩy lăn với tốc độ đều khi treo $\qty{3.0}{g} \pm \qty{0.5}{g}$ trên dây (số liệu giả định). Tìm lực ma sát lên xe đẩy. (e) Cho dự đoán mới kèm độ bất định, và kiểm tra lại.
:::

## Bài thực hành

::: exercise exr:nla-lab-readings (Một lần chạy của bài thực hành với hai chai) {level=2 kind=data}
Trong bài thực hành ở @sec:nla-atwood-lab, chai 1 có khối lượng \qty{0.920}{kg} và chai 2 có khối lượng \qty{1.080}{kg}. Lần đo ma sát cho lực ma sát $\qty{0.196}{N} \pm \qty{0.049}{N}$ ở các ròng rọc. Tracker cho quãng đường rơi $y$ của chai 2 tính từ lúc buông tay, @fig:nla-exr-lab-y (số đọc mô phỏng):

| $t$ (s) | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 | 1,2 | 1,4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ (m) | 0,014 | 0,055 | 0,122 | 0,220 | 0,343 | 0,491 | 0,669 |

(a) Lập một hàng $t^2$, và vẽ $y$ theo $t^2$. Giải thích vì sao các điểm nằm gần một đường thẳng. (b) Tìm độ dốc của đường thẳng và gia tốc $a$. (c) Tìm dự đoán $a_0$ khi không có ma sát. (d) Tìm lực ma sát $F_f$ ở các ròng rọc từ độ chênh $a_0 - a$. Lấy $\delta a = \qty{0.020}{m/s^2}$, và mỗi khối lượng chắc chắn tới \qty{1}{g}. Cho $F_f$ kèm độ bất định. (e) $F_f$ của bạn có phù hợp với lần đo ma sát không? Độ bất định nào lớn nhất?
:::

::: figure fig:nla-exr-lab-y {fig=s14-13-exr-lab-y width=0.9}
Quãng đường rơi của chai 2 theo thời gian, tính từ lúc buông tay (số đọc mô phỏng, @exr:nla-lab-readings). Hãy xem khoảng cách giữa hai điểm liên tiếp tăng lên thế nào.
:::

::: exercise exr:nla-lab-plan (Một nửa khối lượng) {level=3 kind=estimation}
Một học sinh dự định làm bài thực hành ở @sec:nla-atwood-lab với hai chai nửa lít, nên tổng khối lượng là $M = \qty{1.000}{kg}$. Bạn ấy giữ nguyên các ròng rọc và cái cân. (a) Lấy lực ma sát ở các ròng rọc là \qty{0.20}{N}, như trong bài thực hành. Tìm độ chênh $a_0 - a$ cho mỗi cặp. So sánh nó với độ chênh khi $M = \qty{2.000}{kg}$. (b) Lấy $\delta a = \qty{0.020}{m/s^2}$ từ độ phân tán của các lần chạy, và mỗi khối lượng chắc chắn tới \qty{1}{g}. Ước lượng độ bất định của $F_f$ tìm từ một cặp, với mỗi giá trị của $M$. Phương án nào đo lực ma sát tốt hơn? (c) Lực ma sát ở ròng rọc đến từ trục quay, và tăng theo lực ép của dây lên ròng rọc. Ước lượng xem điều này làm câu trả lời của (a) thay đổi thế nào. (d) Nêu độ bất định lớn nhất trong phương án, và đề xuất một thay đổi làm nó nhỏ đi.
:::

## Các quan niệm sai

::: exercise exr:nla-claims (Bốn lời khẳng định sai) {level=1 kind=context}
Mỗi lời khẳng định dưới đây đều sai. Hãy giải thích vì sao, và cho giá trị đúng. (a) "Một cái tời nâng bao xi măng \qty{40}{kg} và làm nó nhanh dần đi lên với gia tốc \qty{0.50}{m/s^2}. Cáp của tời kéo bằng trọng lượng của bao, \qty{392}{N}." (b) "Hai cái xô \qty{10}{kg} và \qty{9.0}{kg} treo trên một sợi dây vắt qua ròng rọc. Xô \qty{10}{kg} rơi với gia tốc $g$." (c) "Một sợi dây đi từ khối vật trên mặt bàn, vắt qua ròng rọc, tới một vật treo. Dây kéo khối vật mạnh hơn kéo vật treo, vì khối vật nặng hơn." (d) "Một xe tải đồ chơi \qty{0.80}{kg} nằm trên mặt bàn. Một sợi dây đi từ xe qua mép bàn tới một cốc đựng đồng xu \qty{0.15}{kg}. Không vật nào chuyển động, nên không có lực ma sát lên xe."
:::
