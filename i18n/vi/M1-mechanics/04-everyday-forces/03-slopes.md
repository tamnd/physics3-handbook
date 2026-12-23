---
title: Mặt phẳng nghiêng
source: content/M1-mechanics/04-everyday-forces/03-slopes.md
source_hash: "be186ed9"
translator: agent:m1ch04
reviewed_by: ""
---

Đặt một khối gỗ lên mặt bàn nằm ngang: mọi lực tác dụng lên nó đều hướng thẳng lên hoặc thẳng xuống. Bây giờ nâng một đầu bàn lên. Trọng lượng vẫn hướng thẳng xuống, nhưng phản lực pháp tuyến xoay theo mặt bàn, còn lực ma sát nằm dọc theo mặt bàn. Trên [mặt phẳng nghiêng]{.idx}, các lực tác dụng lên vật không còn cùng nằm trên một trục nữa. Phương pháp của Chương 3 vẫn dùng được, nhưng bạn phải chọn trục cẩn thận. Mục này giải bài toán khối gỗ trên mặt phẳng nghiêng khi có và khi không có ma sát, tìm góc kéo xe trượt tuyết tốt nhất, và xem cái gì giữ một chiếc ô tô đỗ trên dốc.

## Khối gỗ trên mặt phẳng nghiêng

Một khối gỗ khối lượng $m$ nằm yên trên mặt phẳng nghiêng góc $\theta$. @fig:block-on-slope-fbd vẽ ba lực tác dụng lên nó: trọng lượng $\mathbf{F}_g$, phản lực pháp tuyến $\mathbf{F}_N$ vuông góc với mặt nghiêng, và lực ma sát nghỉ $\mathbf{F}_{f,s}$ dọc theo mặt nghiêng.

::: figure fig:block-on-slope-fbd {fig=m1-04-block-on-slope-fbd width=0.8}
(a) Khối gỗ nằm yên trên mặt phẳng nghiêng nhám, với ba lực tác dụng lên nó. (b) Giản đồ lực, với trục $x$ hướng xuống dọc mặt nghiêng và trục $y$ vuông góc, hướng ra khỏi mặt nghiêng. Hai trong ba lực nằm dọc theo một trục.
:::

Bạn có thể chọn hai trục vuông góc bất kì, và kết quả vật lí vẫn như nhau. Nhưng nếu chọn trục $x$ hướng xuống dọc mặt nghiêng và trục $y$ hướng ra khỏi mặt nghiêng, thì hai lực nằm dọc theo trục, và bạn chỉ phải phân tích trọng lượng. Với trục nằm ngang và trục thẳng đứng, bạn lại phải phân tích phản lực pháp tuyến và lực ma sát, rồi giải hệ hai phương trình hai ẩn. Khối gỗ cũng chỉ chuyển động dọc theo mặt nghiêng, nên $a_y = 0$ với mọi khối gỗ không rời khỏi mặt nghiêng.

@fig:slope-components phân tích trọng lượng. Đường vuông góc với mặt nghiêng lệch khỏi phương thẳng đứng đúng một góc bằng góc mà mặt nghiêng lệch khỏi mặt sàn. Vì thế góc giữa $\mathbf{F}_g$ và trục $-y$ là $\theta$. Khi đó
$$ F_{g,x} = mg\sin\theta, \qquad F_{g,y} = -mg\cos\theta. $$ {#eq:slope-components}
Kiểm tra lại: khi $\theta = 0$, mặt nghiêng là mặt sàn, trọng lượng vuông góc với nó và không có thành phần nào dọc theo nó. Khi $\theta = 90°$, mặt nghiêng là bức tường, và toàn bộ trọng lượng nằm dọc theo nó. Cả hai trường hợp giới hạn đều khớp với @eq:slope-components.

::: figure fig:slope-components {fig=m1-04-slope-components width=0.8}
Trọng lượng trên mặt phẳng nghiêng góc $\theta$, được phân tích thành thành phần $F_g\sin\theta$ hướng xuống dọc mặt nghiêng và thành phần $F_g\cos\theta$ ép vào mặt nghiêng. Góc giữa $\mathbf{F}_g$ và đường vuông góc với mặt nghiêng bằng $\theta$, vì hai đường này lần lượt lệch một góc $\theta$ so với phương thẳng đứng và so với mặt sàn.
:::

*Không có ma sát.* Trên băng nhẵn, lực ma sát nhỏ đến mức có thể bỏ qua, và chỉ còn trọng lượng và phản lực pháp tuyến. Định luật 2 Newton theo trục $y$ cho $F_N - mg\cos\theta = 0$, và theo trục $x$ cho $mg\sin\theta = m a_x$. Vậy
$$ F_N = mg\cos\theta, \qquad a = g\sin\theta. $$ {#eq:slope-frictionless}
Phản lực pháp tuyến nhỏ hơn trọng lượng, và càng nhỏ khi mặt nghiêng càng dốc. Gia tốc không phụ thuộc vào khối lượng. [Galilei]{.idx key="Galileo"} đã dùng kết quả này: một viên bi lăn trên mặt nghiêng thoai thoải "rơi" đủ chậm để đo được thời gian. (Viên bi lăn chậm hơn một chút so với khối gỗ trượt, vì một phần chuyển động của nó là chuyển động quay; Chương 8 cho hệ số này.)

*Có ma sát, vật đứng yên.* Khối gỗ đứng yên khi $F_{f,s} = mg\sin\theta$ và $F_{f,s} \le \mu_s F_N = \mu_s mg\cos\theta$. Giống như ở Mục 4.2, điều này cho $\tan\theta \le \mu_s$.

*Có ma sát, vật trượt xuống.* Lực ma sát trượt $\mu_k mg\cos\theta$ hướng lên dọc mặt nghiêng, ngược chiều trượt, nên
$$ a = g\,(\sin\theta - \mu_k\cos\theta). $$ {#eq:slope-friction}
Khối lượng lại triệt tiêu. Một khối nặng và một khối nhẹ làm cùng vật liệu trượt xuống cùng một mặt nghiêng với cùng một gia tốc. @fig:slope-a-vs-angle vẽ gia tốc theo góc nghiêng.

::: figure fig:slope-a-vs-angle {fig=m1-04-slope-a-vs-angle width=0.85 interactive=slope-a-vs-angle}
Gia tốc của khối gỗ được thả không vận tốc đầu trên mặt phẳng nghiêng, theo góc nghiêng. Nét đứt: không có ma sát, $a = g\sin\theta$. Nét liền: $\mu_s = 0{,}50$ và $\mu_k = 0{,}40$. Khối gỗ đứng yên cho đến $\theta = \arctan\mu_s = 26{,}6°$; vượt quá góc đó nó trượt với $a = g(\sin\theta - \mu_k\cos\theta)$, bắt đầu từ $\qty{0.88}{m/s^2}$. Trong hình động, bạn nghiêng mặt phẳng và chọn $\mu_s$, $\mu_k$.
:::

Bước nhảy trên @fig:slope-a-vs-angle chính là cú trượt ở phần mở đầu chương. Tại góc mà khối gỗ bắt đầu trượt, lực ma sát nghỉ "buông" ra, và lực ma sát trượt nhỏ hơn không giữ nổi khối gỗ. Vì thế khối gỗ không nhích dần; nó bắt đầu trượt với một gia tốc hữu hạn, $g\cos\theta\,(\mu_s - \mu_k)$, giống như quyển sách trên @fig:opening-book-on-slope.

::: example ex:push-up-slope (Đẩy khối gỗ lên mặt phẳng nghiêng)
Một khối gỗ 5,0 kg nằm trên mặt phẳng nghiêng 25°, với $\mu_k = 0{,}30$. Bạn đẩy nó lên bằng một lực 40 N dọc theo mặt nghiêng, và nó trượt lên. Tìm gia tốc của nó.

@fig:ex-push-up-slope vẽ giản đồ lực. Lần này chọn trục $x$ hướng lên dọc mặt nghiêng. Khối gỗ đi lên, nên lực ma sát trượt hướng xuống dọc mặt nghiêng. Theo trục $y$:
$$ F_N = mg\cos \qty{25}{°} = \qty{5.0}{kg} \times \const{g} \times 0.9063 = \qty{44.45}{N}, $$
nên $F_{f,k} = 0{,}30 \times \qty{44.45}{N} = \qty{13.34}{N}$. Theo trục $x$:
$$ m a_x = F - mg\sin \qty{25}{°} - F_{f,k} = (40 - 20.73 - 13.34)\ \mathrm{N} = \qty{5.93}{N}, $$
nên $a_x = \qty{5.93}{N} / \qty{5.0}{kg} = \qty{1.19}{m/s^2}$, hướng lên dọc mặt nghiêng.

Kiểm tra dấu: nếu không đẩy, khối gỗ sẽ chậm dần với gia tốc $(20{,}73 + 13{,}34)\ \mathrm{N} / \qty{5.0}{kg} = \qty{6.8}{m/s^2}$. Lực đẩy 40 N lớn hơn một chút so với 34,07 N là lực giữ cho tốc độ không đổi, nên một gia tốc nhỏ hướng lên là hợp lí.
:::

::: figure fig:ex-push-up-slope {fig=m1-04-ex-push-up-slope width=0.8}
@ex:push-up-slope. (a) Khối gỗ được đẩy lên mặt phẳng nghiêng 25°. (b) Giản đồ lực vẽ theo tỉ lệ: lực đẩy 40 N, lực ma sát trượt 13,3 N hướng xuống dọc mặt nghiêng, phản lực pháp tuyến 44,5 N và trọng lượng 49,1 N.
:::

## Xe trượt tuyết

Bạn kéo một chiếc [xe trượt tuyết]{.idx} trên mặt tuyết nằm ngang bằng một sợi dây. Nên kéo dây nằm ngang, hay chếch lên một góc nào đó? Sợi dây chếch lên làm hai việc. Thành phần nằm ngang của nó kéo xe về phía trước. Thành phần hướng lên của nó nâng bớt một phần trọng lượng khỏi mặt tuyết, nên phản lực pháp tuyến và lực ma sát giảm đi.

Gọi $\phi$ là góc giữa dây và mặt tuyết, và cho xe chuyển động với tốc độ không đổi, tức là hợp lực bằng không. Với lực căng $F_T$ của dây:
$$ F_N = mg - F_T\sin\phi, \qquad F_T\cos\phi = \mu_k F_N. $$
Thay phương trình thứ nhất vào phương trình thứ hai rồi giải ra $F_T$:
$$ F_T(\phi) = \frac{\mu_k mg}{\cos\phi + \mu_k\sin\phi}. $$ {#eq:sledge-pull}
Lực kéo nhỏ nhất khi mẫu số lớn nhất. Đạo hàm của mẫu số, $-\sin\phi + \mu_k\cos\phi$, bằng không tại
$$ \tan\phi = \mu_k. $$ {#eq:sledge-best}
Tại góc đó mẫu số bằng $\sqrt{1 + \mu_k^2}$, nên lực kéo nhỏ nhất là $\mu_k mg/\sqrt{1 + \mu_k^2}$.

::: example ex:sledge-angle (Góc kéo tốt nhất cho xe trượt tuyết)
Xe trượt tuyết và hàng trên xe có tổng khối lượng 30 kg, và $\mu_k = 0{,}10$ trên tuyết. Tìm lực kéo để xe đi đều khi dây nằm ngang, khi dây ở góc tốt nhất, và khi dây chếch 30°.

Với dây nằm ngang, $F_T = \mu_k mg = 0{,}10 \times \qty{30}{kg} \times \const{g} = \qty{29.43}{N}$. Góc tốt nhất là $\arctan 0{,}10 = 5{,}71°$, và tại đó
$$ F_T = \frac{\qty{29.43}{N}}{\sqrt{1.01}} = \qty{29.28}{N}. $$
Ở góc 30°, @eq:sledge-pull cho $F_T = \qty{29.43}{N} / (0{,}8660 + 0{,}0500) = \qty{32.13}{N}$.

Góc tốt nhất chỉ tiết kiệm được 0,5 phần trăm. Dây chếch 30° lại tốn hơn 9 phần trăm so với dây nằm ngang. Trên tuyết, nơi ma sát nhỏ, tốt nhất là dùng dây dài và gần như nằm ngang. @fig:sledge-angle so sánh trường hợp này với một mặt sàn nhám.
:::

::: figure fig:sledge-angle {fig=m1-04-sledge-angle width=1.0}
(a) Xe trượt tuyết được kéo đều bằng sợi dây chếch góc $\phi$, với bốn lực tác dụng lên xe. (b) Lực kéo, tính theo tỉ lệ với lực kéo khi dây nằm ngang, theo $\phi$, với $\mu_k = 0{,}10$ và với $\mu_k = 0{,}50$. Mỗi đường có giá trị nhỏ nhất $1/\sqrt{1 + \mu_k^2}$ tại $\tan\phi = \mu_k$, tức là ở 5,7° và ở 26,6°.
:::

@fig:sledge-angle cho thấy vì sao câu trả lời phụ thuộc vào $\mu_k$. Với $\mu_k = 0{,}50$, như khi kéo một cái thùng trên sàn nhám, góc tốt nhất là 26,6° và tiết kiệm được 11 phần trăm. Khi ma sát lớn, kéo chếch lên mới có lợi.

## Ô tô đỗ trên dốc

Một ô tô đỗ trên con dốc nghiêng 12°. Phanh khóa các bánh xe, nên lốp không quay. Cái gì giữ chiếc xe lại? @fig:car-on-hill vẽ các lực. Mặt đường tác dụng lên lốp bằng một phản lực pháp tuyến vuông góc với mặt đường và một lực ma sát nghỉ dọc theo mặt đường. Lực ma sát nghỉ hướng lên dốc, ngược chiều với sự trượt sẽ xảy ra nếu không có nó, và có độ lớn $mg\sin 12° = 0{,}21\,mg$. Xe đứng yên chừng nào $\tan\theta \le \mu_s$, nên giữa lốp và mặt đường cần có $\mu_s \ge 0{,}21$.

::: figure fig:car-on-hill {fig=m1-04-car-on-hill width=0.8}
(a) Ô tô đỗ trên dốc nghiêng $\theta = 12°$, với trọng lượng $\mathbf{F}_g$ đặt ở khối tâm và phản lực pháp tuyến $\mathbf{F}_N$ của mặt đường. (b) Giản đồ lực bổ sung lực ma sát nghỉ $\mathbf{F}_{f,s}$ của mặt đường lên lốp, hướng lên dốc. Mỗi lực của mặt đường được vẽ gộp thành một lực, và các mũi tên vẽ theo tỉ lệ.
:::

Bây giờ cho xe chạy lên dốc với tốc độ không đổi. Động cơ làm quay các bánh chủ động. Mỗi lốp đẩy mặt đường về phía sau tại chỗ tiếp xúc, và mặt đường đẩy lốp về phía trước bằng lực ma sát nghỉ. Lốp lăn không trượt, nên lực ma sát là ma sát nghỉ, dù xe đang chuyển động. Chính lực ma sát hướng về phía trước này đẩy xe lên dốc: động cơ nằm bên trong xe, và chỉ có ngoại lực mới làm xe tăng tốc hay giữ cho xe khỏi tụt xuống dốc. Con dốc đứng nhất mà một xe dẫn động bốn bánh leo được có $\tan\theta = \mu_s$. Xe chỉ dẫn động hai bánh leo được dốc thoải hơn, vì chỉ có phản lực pháp tuyến lên hai bánh đó mới tính.

::: check chk:slopes
1. Một khối gỗ trượt xuống mặt phẳng nghiêng 20° không ma sát. Tìm gia tốc của nó.
2. Cũng khối gỗ đó trượt xuống cũng mặt nghiêng đó với $\mu_k = 0{,}20$. Tìm gia tốc của nó.
3. Một khối 2 kg và một khối 4 kg làm cùng một loại gỗ trượt xuống cùng một tấm ván. Khối nào có gia tốc lớn hơn?
4. Giá trị nhỏ nhất của $\mu_s$ để giữ một ô tô đỗ trên dốc 12° là bao nhiêu? Vì sao kết quả không phụ thuộc vào khối lượng của xe?
:::
