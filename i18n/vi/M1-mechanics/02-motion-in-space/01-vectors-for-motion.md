---
title: Vectơ cho chuyển động
source: content/M1-mechanics/02-motion-in-space/01-vectors-for-motion.md
source_hash: "53cac16d"
translator: agent:m1ch02
reviewed_by: ""
---

Nếu chỉ biết một chiếc drone ở cách mình bao xa, bạn chưa thể tìm ra nó trên trời: nó có thể ở phía đông hay phía bắc, là là trên mặt cỏ hay cao hơn ngọn cây. Trên đường thẳng của Chương 1, một số $x$ là đủ. Một drone trên cánh đồng, một quả bóng đang bay hay một ô tô trên đường đèo cần nhiều hơn thế. Ta chọn một điểm $O$ cố định làm gốc tọa độ, và ba trục đi qua $O$, vuông góc với nhau từng đôi một. Khi đó ba số cho biết vị trí của vật, và một mũi tên từ $O$ đến vật chứa cả ba số ấy.

## Vectơ vị trí

::: definition def:position-vector (Vectơ vị trí)
Cố định một gốc tọa độ $O$ và ba trục $x$, $y$ và $z$ vuông góc với nhau. **Vectơ vị trí** $\mathbf{r}$ của một điểm $P$ là mũi tên từ $O$ đến $P$. Các thành phần $x$, $y$ và $z$ của nó là các tọa độ của $P$, và

$$ \mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}, $$ {#eq:position-components}

trong đó $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$ là các vectơ đơn vị dọc theo các trục. Độ lớn của nó là khoảng cách từ $O$ đến $P$, $r = \lvert\mathbf{r}\rvert = \sqrt{x^2 + y^2 + z^2}$. Đơn vị SI của nó là mét.
:::

@fig:position-vector cho thấy các đại lượng này. Một [vectơ đơn vị]{.idx} có độ dài 1 và không có đơn vị: nó chỉ cho biết hướng. Đơn vị nằm ở thành phần $x$, nên $x\,\hat{\mathbf{x}}$ là một mũi tên dài $\lvert x\rvert$ mét dọc theo trục $x$, cùng chiều trục khi $x > 0$ và ngược chiều trục khi $x < 0$. Ba trục tạo thành một hệ thuận: quay các ngón của bàn tay phải từ $x$ sang $y$, ngón cái chỉ theo $z$. Trong tập này, trục $z$ hướng lên khi ta xét chuyển động trong không gian. Với chuyển động trong một mặt phẳng thẳng đứng, ta chỉ dùng $x$ và $y$, và $y$ hướng lên.

::: figure fig:position-vector {fig=m1-02-position-vector width=0.6}
Vectơ vị trí $\mathbf{r}$ của điểm $P$ là mũi tên từ gốc tọa độ $O$ đến $P$. Các đường đứt nét cho các thành phần $x$, $y$ và $z$ của nó. Các mũi tên ngắn tại $O$ là các vectơ đơn vị, mỗi vectơ dài 1.
:::

Vectơ $\mathbf{r}$ và bộ số $(x, y, z)$ là hai cách nhìn cùng một đối tượng: ta tính bằng bộ số, còn hình dung bằng mũi tên. Math 3.0 xây dựng cả hai cách nhìn với chứng minh đầy đủ (math3:A1, Chương 1, và math3:S23, Chương 1 và 2). Ở đây ta dùng các quy tắc về tổng, tích với một số và độ dài mà không chứng minh lại.

## Độ dịch chuyển

Sự thay đổi vị trí cũng là một mũi tên: gốc ở chỗ cũ của vật, ngọn ở chỗ mới. Khi một vật đi từ điểm có vị trí $\mathbf{r}_1$ đến điểm có vị trí $\mathbf{r}_2$, độ dịch chuyển của nó là

$$ \Delta\mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1 = \Delta x\,\hat{\mathbf{x}} + \Delta y\,\hat{\mathbf{y}} + \Delta z\,\hat{\mathbf{z}}. $$ {#eq:displacement-vector}

Như ở Chương 1, $\Delta$ luôn có nghĩa là giá trị cuối trừ giá trị đầu. Độ dịch chuyển không phụ thuộc vào chỗ ta đặt gốc tọa độ. Dời $O$ đi, thì $\mathbf{r}_1$ và $\mathbf{r}_2$ cùng thay đổi một mũi tên như nhau, và mũi tên này triệt tiêu trong hiệu. Một chuyến đi gồm nhiều chặng có độ dịch chuyển bằng tổng độ dịch chuyển của các chặng. Hãy vẽ các chặng nối đuôi nhau, ngọn của chặng trước là gốc của chặng sau: tổng đi từ gốc của chặng đầu đến ngọn của chặng cuối. Quãng đường đi được $s$ là độ dài của đường đi. Nó không bao giờ nhỏ hơn $\lvert\Delta\mathbf{r}\rvert$, vì đoạn thẳng là đường ngắn nhất giữa hai điểm. Hai số này chỉ bằng nhau khi vật đi thẳng và không quay đầu.

::: example ex:drone-displacement (Độ dịch chuyển của một drone)
Một drone cất cánh từ một điểm trên cánh đồng. Nó bay $\qty{30}{m}$ về phía đông, rồi $\qty{40}{m}$ về phía bắc, rồi lên cao $\qty{12}{m}$. Tìm độ dịch chuyển, độ lớn của nó và quãng đường đi được.

Lấy $x$ hướng đông, $y$ hướng bắc và $z$ hướng lên, với gốc tọa độ tại điểm cất cánh. Ba chặng là $\qty{30}{m}\,\hat{\mathbf{x}}$, $\qty{40}{m}\,\hat{\mathbf{y}}$ và $\qty{12}{m}\,\hat{\mathbf{z}}$, và tổng của chúng là $\Delta\mathbf{r} = (30\,\hat{\mathbf{x}} + 40\,\hat{\mathbf{y}} + 12\,\hat{\mathbf{z}})\ \mathrm{m}$. Độ lớn của nó là $\lvert\Delta\mathbf{r}\rvert = \sqrt{30^2 + 40^2 + 12^2}\ \mathrm{m} = \sqrt{2644}\ \mathrm{m} = \qty{51.4}{m}$.

Quãng đường đi được là $s = (30 + 40 + 12)\ \mathrm{m} = \qty{82}{m}$. Nếu bay thẳng đến điểm cuối, drone chỉ đi $\qty{51.4}{m}$. @fig:displacement-sum cho thấy ba chặng và tổng của chúng.
:::

::: figure fig:displacement-sum {fig=m1-02-displacement-sum width=0.6}
Ba chặng bay của drone, nối đuôi nhau, và tổng $\Delta\mathbf{r}$ của chúng. Tổng ngắn hơn đường đi: $\qty{51.4}{m}$ so với $\qty{82}{m}$.
:::

## Vectơ không phụ thuộc vào các trục

Các trục là do ta chọn; chuyển động thì không. Quay các trục đi, mũi tên $\Delta\mathbf{r}$ vẫn là mũi tên đó, nhưng các thành phần của nó thay đổi. @fig:components-two-axes cho thấy một độ dịch chuyển trong mặt phẳng trên hai hệ trục. Các trục $x'$ và $y'$ là các trục $x$ và $y$ quay một góc $\varphi$ ngược chiều kim đồng hồ. Các thành phần mới là hình chiếu của mũi tên lên các trục mới:

$$ x' = x\cos\varphi + y\sin\varphi, \qquad y' = -x\sin\varphi + y\cos\varphi. $$ {#eq:rotate-components}

Bình phương hai thành phần rồi cộng lại. Các số hạng chứa $xy$ triệt tiêu, và vì $\cos^2\varphi + \sin^2\varphi = 1$, ta còn lại $x'^2 + y'^2 = x^2 + y^2$. Độ dài của mũi tên không đổi, và góc giữa hai mũi tên cũng không đổi. Đây là các tính chất của chính mũi tên.

::: figure fig:components-two-axes {fig=m1-02-components-two-axes width=0.65}
Một độ dịch chuyển $\Delta\mathbf{r}$ trên hai hệ trục. Trên các trục $x$, $y$, các thành phần của nó là $(4;\ 3)\ \mathrm{m}$. Trên các trục $x'$, $y'$, quay một góc $\varphi = 30^\circ$, chúng là $(4{,}96;\ 0{,}60)\ \mathrm{m}$. Độ dài là $\qty{5.00}{m}$ trong cả hai hệ.
:::

::: example ex:rotated-axes (Cùng một mũi tên trên các trục đã quay)
Một độ dịch chuyển có các thành phần $x = \qty{4.0}{m}$ và $y = \qty{3.0}{m}$ trên các trục $x$, $y$. Tìm các thành phần của nó trên các trục quay một góc $\varphi = 30^\circ$, và kiểm tra độ dài của nó.

Với $\cos 30^\circ = 0{,}8660$ và $\sin 30^\circ = 0{,}5000$, @eq:rotate-components cho $x' = \qty{4.0}{m} \times 0{,}8660 + \qty{3.0}{m} \times 0{,}5000 = \qty{4.96}{m}$ và $y' = -\qty{4.0}{m} \times 0{,}5000 + \qty{3.0}{m} \times 0{,}8660 = \qty{0.60}{m}$.

Độ dài là $\sqrt{x'^2 + y'^2} = \qty{5.00}{m}$ trên các trục mới, và $\sqrt{x^2 + y^2} = \qty{5.0}{m}$ trên các trục cũ.
:::

Đây là lí do vật lí viết các định luật bằng vectơ. Một định luật có dạng "vectơ bằng vectơ" đúng cùng lúc trong mọi hệ trục, vì hai vế quay theo cùng một cách. Nhờ vậy, bạn được tự do chọn hệ trục làm cho bài toán ngắn gọn. Với một quả bóng được ném đi, trục $y$ thẳng đứng làm cho gia tốc chỉ có một thành phần, và @sec:projectiles dùng cách chọn này. Với một vật trên mặt dốc, Chương 4 lấy một trục dọc theo mặt dốc.

::: pitfall
Không cộng độ lớn với nhau; hãy cộng vectơ. Drone ở @ex:drone-displacement bay các chặng $\qty{30}{m}$, $\qty{40}{m}$ và $\qty{12}{m}$, nhưng nó không dừng ở chỗ cách điểm xuất phát $\qty{82}{m}$. Hãy cộng các thành phần, rồi tính độ dài của tổng.
:::

::: pitfall
Thành phần có thể âm, còn độ lớn thì không bao giờ âm. Một quả bóng chuyển động sang trái có $v_x < 0$ khi $x$ hướng sang phải, nhưng tốc độ của nó vẫn dương. Hãy giữ dấu của mỗi thành phần, và nói rõ mỗi trục hướng về đâu.
:::

::: check chk:vectors-for-motion
1. Một vật đi từ $(2{,}0;\ -1{,}0;\ 0)\ \mathrm{m}$ đến $(5{,}0;\ 3{,}0;\ 0)\ \mathrm{m}$. Tìm $\Delta\mathbf{r}$ và $\lvert\Delta\mathbf{r}\rvert$.
2. Một người chạy đi một vòng quanh đường chạy tròn dài $\qty{400}{m}$ và dừng tại điểm xuất phát. Tìm độ dịch chuyển của cô và quãng đường cô đã đi.
3. Quay các trục một góc $\varphi = 90^\circ$. Các thành phần mới của mũi tên $(4{,}0;\ 3{,}0)\ \mathrm{m}$ là gì?
:::
