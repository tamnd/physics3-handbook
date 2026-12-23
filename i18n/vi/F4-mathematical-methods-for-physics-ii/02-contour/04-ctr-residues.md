---
title: Tích phân thực bằng thặng dư
source: content/F4-mathematical-methods-for-physics-ii/02-contour/04-ctr-residues.md
source_hash: "550d89aa"
translator: agent
reviewed_by: ""
---

Nhiều tích phân của vật lí chạy dọc toàn bộ trục thực: diện tích dưới một dạng vạch, cường độ của một đáp ứng cộng trên mọi tần số, tín hiệu tại một thời điểm từ phổ của nó. Khi hàm dưới dấu tích phân là giá trị trên trục thực của một hàm có cực điểm, tích phân dọc trục có thể được khép thành một vòng bằng một cung lớn trong mặt phẳng phức. Tích phân vòng là một tổng các thặng dư, và cung thường không thêm gì. Mục này phát biểu định lí thặng dư và dùng nó để tính ba tích phân thực.

## Định lí thặng dư

Cho $f$ giải tích trên và bên trong một đường đi khép kín $C$, trừ tại một số hữu hạn cực điểm $z_1$, $z_2$, $\ldots$, $z_N$ bên trong $C$. Biến dạng $C$, như trong @sec:ctr-paths, thành các đường tròn nhỏ quanh mỗi cực điểm, nối với nhau bằng các cặp vết cắt được đi một lần theo mỗi chiều và triệt tiêu nhau. Mỗi đường tròn nhỏ cho $2\pi i$ nhân với thặng dư của nó theo @eq:ctr-residue, nên
$$ \oint_C f(z)\,\mathrm{d}z = 2\pi i\sum_{k = 1}^{N}\operatorname{Res}_{z_k} f . $$ {#eq:ctr-residue-theorem}
Đây là *định lí thặng dư* (math3:N5). Định lí Cauchy là trường hợp không có cực điểm nào bên trong, và công thức Cauchy là trường hợp một cực điểm đơn, của $f(z)/(z - z_0)$, với thặng dư $f(z_0)$.

## Khép đường đi ở vô cực

Tích phân $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^2) = \pi$ đã biết từ F3, qua hàm arctang. Ở đây nó dùng làm phép thử. Lấy đường đi dọc trục thực từ $-R$ tới $R$ và quay về dọc nửa đường tròn $C_R$ bán kính $R$ trong nửa mặt phẳng trên (@fig:ctr-closing). Với $R > 1$ đường đi bao cực điểm tại $i$, có thặng dư $-i/2$ (@ex:ctr-residues), và
$$ \int_{-R}^{R}\frac{\mathrm{d}x}{1 + x^2} + \int_{C_R}\frac{\mathrm{d}z}{1 + z^2} = 2\pi i\Bigl(-\frac{i}{2}\Bigr) = \pi . $$
Trên cung $|z| = R$, nên $|1 + z^2| \ge |z|^2 - 1 = R^2 - 1$, và cung có độ dài $\pi R$. Phần của nó có độ lớn không quá $\pi R/(R^2 - 1)$, tiến về không khi $R$ tăng. Vậy tích phân dọc toàn bộ trục là $\pi$.

Quy tắc đằng sau cận này là tổng quát. Nếu $|z f(z)|$ tiến về không trên cung khi $R$ tăng, phần của cung tiến về không, vì độ dài của nó chỉ tăng như $R$. Một tỉ số của hai đa thức $P/Q$ qua được phép thử này khi bậc của $Q$ ít nhất bằng bậc của $P$ cộng 2, và khi không có cực điểm nào trên trục thực
$$ \int_{-\infty}^{\infty}\frac{P(x)}{Q(x)}\,\mathrm{d}x = 2\pi i\sum_{\operatorname{Im} z_k > 0}\operatorname{Res}_{z_k}\frac{P}{Q} . $$ {#eq:ctr-rational}
Nửa mặt phẳng dưới cho cùng kết quả, với dấu trừ của một vòng đi theo chiều kim đồng hồ.

::: figure fig:ctr-closing {fig=f4-02-closing width=1 interactive=closing-arc}
Khép đường đi. (a) Đoạn từ $-R$ tới $R$ và nửa đường tròn $C_R$ bán kính $R = 2$ (màu nhấn), bao quanh cực điểm của $1/(1 + z^2)$ tại $i$ (chấm); cực điểm tại $-i$ (chấm rỗng) nằm bên ngoài; nửa đường tròn bán kính $5$ là nét đứt. (b) Phần của nửa đường tròn, $\pi - 2\arctan R$ (màu nhấn), và cận của nó $\pi R/(R^2 - 1)$ (nét đứt), theo $R$ từ $1{,}2$ tới $10$. Tại $R = 2$, $5$ và $10$ phần đó là $0{,}927$, $0{,}395$ và $0{,}199$ (các chấm). Trong hình động, thanh trượt đặt $R$: khi $R > 1$ đường đi kín cho $\pi$, và phần của nửa đường tròn tắt dần khi $R$ tăng.
:::

Cung của @fig:ctr-closing có thể tính trọn vẹn: đoạn thẳng cho $2\arctan R$, nên cung cho $\pi - 2\arctan R$. Tại $R = 10$ giá trị này là $0{,}199$, dưới cận $0{,}317$, và cả hai co lại như $1/R$.

::: example ex:ctr-lorentz-square (Bình phương của một hàm Lorentz)
Tính $\int_{-\infty}^{\infty}\mathrm{d}x/(1 + x^2)^2$.

*Ước lượng.* Hàm dưới dấu tích phân bằng $1$ tại $x = 0$ và $\tfrac{1}{4}$ tại $x = \pm 1$, và nó giảm như $1/x^4$ ở xa. Nó hẹp hơn $1/(1 + x^2)$, có diện tích $\pi$: tại $\pm 1$ nó đã giảm còn một phần tư đỉnh, trong khi $1/(1 + x^2)$ giảm còn một nửa. Hãy chờ đợi khoảng một nửa của $\pi$, gần $1{,}6$.

*Lời giải.* Hàm $1/(1 + z^2)^2 = 1/\bigl((z - i)^2(z + i)^2\bigr)$ có một cực điểm kép tại $i$ trong nửa mặt phẳng trên. Theo @eq:ctr-residue-order với $p = 2$,
$$ \operatorname{Res}_{i} = \frac{\mathrm{d}}{\mathrm{d}z}\frac{1}{(z + i)^2}\bigg|_{z = i} = -\frac{2}{(2i)^3} = -\frac{2}{-8i} = \frac{1}{4i} = -\frac{i}{4} . $$
Cung qua được phép thử của @eq:ctr-rational, với cận $\pi R/(R^2 - 1)^2$, nên
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{(1 + x^2)^2} = 2\pi i\Bigl(-\frac{i}{4}\Bigr) = \frac{\pi}{2} = 1.570796 . $$

*Kiểm tra.* Với $x = \tan u$, $\mathrm{d}x = \mathrm{d}u/\cos^2 u$ và $1 + x^2 = 1/\cos^2 u$, tích phân trở thành $\int_{-\pi/2}^{\pi/2}\cos^2 u\,\mathrm{d}u = \pi/2$, như nhau.
:::

## Bổ đề Jordan

Một tích phân có thừa số dao động cần thêm một bước. Lấy
$$ I(k) = \int_{-\infty}^{\infty}\frac{\cos kx}{x^2 + a^2}\,\mathrm{d}x , \qquad a > 0 , $$
một vạch Lorentz có nửa bề rộng $a$ nhân với một cosin; Chương 3 đọc nó như biến đổi Fourier của vạch. Hàm cosin $\cos kz$ tăng trong cả hai nửa mặt phẳng, như hàm sin của @sec:ctr-cauchy-formula, nên không thể khép cung với nó. Viết $\cos kx = \operatorname{Re} e^{ikx}$ và lấy tích phân $e^{ikz}/(z^2 + a^2)$ thay vào đó. Với $k > 0$, trên nửa đường tròn trên $z = Re^{i\theta}$,
$$ \bigl|e^{ikz}\bigr| = e^{-kR\sin\theta} \le 1 , $$
nên thừa số này nhỏ trong nửa mặt phẳng trên, và cận của cung $\pi R/(R^2 - a^2)$ đưa phần của nó về không. Cực điểm bên trong là $ia$, có thặng dư $-ie^{-ka}/(2a)$ của @ex:ctr-residues với $e^{ikz}$ thay cho $e^{iz}$. Vậy tích phân của $e^{ikx}/(x^2 + a^2)$ dọc trục là $2\pi i \times (-ie^{-ka}/2a) = (\pi/a)e^{-ka}$. Nó là số thực, nên nó là $I(k)$. Với $k < 0$ thừa số $e^{ikz}$ nhỏ trong nửa mặt phẳng dưới, và đường đi khép ở đó. Gộp hai trường hợp cho
$$ \int_{-\infty}^{\infty}\frac{\cos kx}{x^2 + a^2}\,\mathrm{d}x = \frac{\pi}{a}\,e^{-|k|a} . $$ {#eq:ctr-cos-integral}

Với $a = 1$ và $k = 2$ tích phân bằng $\pi e^{-2} = 0{,}425168$, và một tổng số của hàm dưới dấu tích phân từ $-2000$ tới $2000$ cũng cho $0{,}425168$ (@fig:ctr-cos-integral). Vạch càng rộng, $I(k)$ giảm theo $k$ càng nhanh.

Khi phần còn lại của hàm dưới dấu tích phân chỉ giảm như $1/R$, như với $x\,e^{ikx}/(x^2 + a^2)$, cận đơn giản không dùng được: nó cho $\pi R \times 1/R$, không co lại. *Bổ đề Jordan* (math3:N5) cứu trường hợp này. Thừa số $e^{-kR\sin\theta}$ gần $1$ chỉ gần hai đầu của cung, và
$$ \int_0^{\pi} e^{-kR\sin\theta}\,\mathrm{d}\theta < \frac{\pi}{kR} . $$ {#eq:ctr-jordan}
Vậy với $k > 0$ phần của cung trên của $e^{ikz}g(z)$ không quá $\pi M_R/k$, với $M_R$ là giá trị lớn nhất của $|g|$ trên cung, và nó tiến về không mỗi khi $M_R$ tiến về không.

::: figure fig:ctr-cos-integral {fig=f4-02-cos-integral width=1}
Tích phân @eq:ctr-cos-integral. (a) Hàm dưới dấu tích phân $\cos 2x/(x^2 + 1)$ (màu nhấn) nằm trong đường bao $\pm 1/(x^2 + 1)$ (nét đứt) với $-6 \le x \le 6$; diện tích của các thùy dương vượt diện tích của các thùy âm một lượng $\pi e^{-2} = 0{,}425$. (b) $I(k) = \pi e^{-|k|}$ với $a = 1$ theo $k$ (màu mực), và các giá trị của các tổng số tại $k = 0$, $0{,}5$, $1$, $\ldots$, $3$ (các chấm).
:::

::: check chk:ctr-residues
1. Tính $\int_{-\infty}^{\infty}\mathrm{d}x/(x^2 + 4)$ bằng thặng dư.
2. Tính $\int_{-\infty}^{\infty}\mathrm{d}x/(x^2 + 2x + 2)$ bằng thặng dư.
3. Với hàm nào trong $1/(1 + x^2)$, $x/(1 + x^2)$ và $x^2/(1 + x^4)$ thì cận đơn giản đưa phần của cung về không?
4. Tính $\int_{-\infty}^{\infty}\cos x/(x^2 + 1)\,\mathrm{d}x$.
:::
