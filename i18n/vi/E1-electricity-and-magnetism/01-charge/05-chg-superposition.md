---
title: Nguyên lí chồng chất
source: content/E1-electricity-and-magnetism/01-charge/05-chg-superposition.md
source_hash: "4f4277e4"
translator: agent
reviewed_by: ""
---

Một điện tích hiếm khi chỉ chịu tác dụng của một điện tích khác. Quả bóng bay trên tường chịu tác dụng của điện tích trong hàng tỉ phân tử, và giọt dầu của Millikan chịu tác dụng của điện tích trên cả hai bản. Lực do nhiều điện tích cùng lúc tác dụng là bao nhiêu?

## Tổng vectơ

Thực nghiệm cho một câu trả lời ngắn gọn. Mỗi cặp điện tích tương tác như thể các điện tích khác không có mặt, và lực tác dụng lên một điện tích là tổng vectơ của các lực do từng điện tích khác tác dụng.

::: law law:chg-superposition (Chồng chất các lực điện) {lean="none: một định luật thực nghiệm; bằng chứng là các tiên đoán của tổng vectơ khớp với mọi phép đo"}
Lực do các điện tích $q_1, q_2, \dots, q_N$ tác dụng lên một điện tích $q$ là tổng vectơ của các lực mà từng điện tích đó tác dụng khi đứng một mình:

$$
\mathbf{F} = \sum_{i=1}^{N} \mathbf{F}_i = \sum_{i=1}^{N} k \frac{q q_i}{r_i^2} \, \hat{\mathbf{r}}_i,
$$ {#eq:chg-superposition}

trong đó $r_i$ là khoảng cách từ $q_i$ đến $q$, và $\hat{\mathbf{r}}_i$ là vectơ đơn vị hướng từ $q_i$ đến $q$.
:::

Đây là **nguyên lí chồng chất**. Nó là một định luật của tự nhiên, không phải một quy tắc logic: có thể có một thế giới trong đó lực giữa hai điện tích thay đổi khi có một điện tích thứ ba ở gần. Trong thế giới của chúng ta thì không, với độ chính xác của mọi thí nghiệm với các điện tích thông thường. Vì lực tác dụng lên $q$ là tổng của các số hạng, mỗi số hạng tỉ lệ với một điện tích $q_i$, nên khi mọi $q_i$ tăng gấp đôi thì lực tăng gấp đôi, và lực là tuyến tính theo các điện tích. @fig:chg-superposition cộng hai lực theo quy tắc nối đuôi.

::: figure fig:chg-superposition {fig=e1-01-superposition width=1 interactive=superposition-drag alt="Three charges: q1 positive at the lower left, q2 negative at the lower right, and the test charge q above them. On q, the force F1 from q1 points away from q1, and the force F2 from q2 points towards q2. F2 is also drawn again from the tip of F1, and the sum F runs from q to the tip of the second copy. A dashed parallelogram completes the picture."}
Phép chồng chất. Lực $\mathbf{F}_1$ do điện tích dương $q_1$ đẩy $q$ ra xa, và lực $\mathbf{F}_2$ do điện tích âm $q_2$ hút nó lại. Hợp lực $\mathbf{F}$ là tổng vectơ của chúng, theo quy tắc nối đuôi.
:::

Để dùng @eq:chg-superposition, hãy theo bốn bước. Vẽ các điện tích và chọn các trục. Vẽ mỗi lực tác dụng lên $q$ thành một mũi tên, với hướng suy ra từ các dấu. Tính độ lớn của mỗi lực bằng @eq:chg-coulomb-magnitude. Rồi cộng các thành phần. Mỗi ví dụ dưới đây đều theo các bước này, với một giản đồ vectơ cho mỗi lực.

::: example ex:chg-right-angle (Hai lực vuông góc)
Một điện tích $q_1 = +2{,}0\ \mu\mathrm{C}$ đặt tại gốc toạ độ. Một điện tích $q_2 = -3{,}0\ \mu\mathrm{C}$ đặt tại $x = 0{,}30\ \mathrm{m}$ trên trục $x$, và $q_3 = +5{,}0\ \mu\mathrm{C}$ đặt tại $y = 0{,}40\ \mathrm{m}$ trên trục $y$. Tìm lực tác dụng lên $q_1$.

Điện tích $q_2$ trái dấu, nên nó hút $q_1$ về phía nó, theo hướng $+x$. Điện tích $q_3$ cùng dấu, nên nó đẩy $q_1$ ra xa, theo hướng $-y$, @fig:chg-right-angle. Độ lớn các lực là

$$
F_2 = k\frac{|q_1 q_2|}{r^2} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(2.0 \times 10^{-6}\ \mathrm{C})(3.0 \times 10^{-6}\ \mathrm{C})}{(0.30\ \mathrm{m})^2} = 0.60\ \mathrm{N},
$$

$$
F_3 = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(2.0 \times 10^{-6}\ \mathrm{C})(5.0 \times 10^{-6}\ \mathrm{C})}{(0.40\ \mathrm{m})^2} = 0.56\ \mathrm{N}.
$$

Vậy $\mathbf{F} = (0{,}60\ \mathrm{N}, -0{,}56\ \mathrm{N})$. Độ lớn của nó là $\sqrt{0{,}60^2 + 0{,}56^2} \ \mathrm{N} = 0{,}82\ \mathrm{N}$, và nó hướng xuống dưới trục $+x$ một góc $\arctan(0{,}56/0{,}60) = 43^\circ$.
:::

::: figure fig:chg-right-angle {fig=e1-01-right-angle width=1 alt="Axes with q1 at the origin, q2 negative on the x axis at 0.30 m and q3 positive on the y axis at 0.40 m. On q1, F2 of 0.60 N points along plus x and F3 of 0.56 N points along minus y. Their sum F of 0.82 N points 43 degrees below the x axis, with a dashed rectangle."}
Giản đồ vectơ của @ex:chg-right-angle. Hai lực tác dụng lên $q_1$ vuông góc với nhau, và tổng của chúng là đường chéo của hình chữ nhật.
:::

## Cân bằng trên một đường thẳng

::: example ex:chg-line-equilibrium (Điểm không có lực)
Một điện tích $q_1 = +4{,}0\ \mu\mathrm{C}$ đặt tại $x = 0$ và một điện tích $q_2 = +1{,}0\ \mu\mathrm{C}$ đặt tại $x = d = 0{,}30\ \mathrm{m}$. Tại điểm nào trên trục $x$ thì một điện tích thứ ba $q$ không chịu lực nào?

Bên ngoài hai điện tích, cả hai lực tác dụng lên $q$ cùng hướng, nên chúng không thể triệt tiêu nhau. Giữa hai điện tích, hai lực ngược hướng nhau, @fig:chg-line-equilibrium. Tại một điểm $x$ nằm giữa chúng, hai lực triệt tiêu nhau khi

$$
k\frac{q q_1}{x^2} = k\frac{q q_2}{(d - x)^2}.
$$

Điện tích $q$ và hằng số $k$ bị giản ước, nên kết quả không phụ thuộc vào điện tích thứ ba. Lấy căn bậc hai hai vế: $\sqrt{q_1}\,(d - x) = \sqrt{q_2}\,x$, nên

$$
x = \frac{d}{1 + \sqrt{q_2/q_1}}.
$$ {#eq:chg-line-equilibrium}

Ở đây $\sqrt{q_2/q_1} = 1/2$, và $x = (0{,}30\ \mathrm{m})/(3/2) = 0{,}20\ \mathrm{m}$. Điểm này nằm gần điện tích nhỏ hơn, và phải như vậy: điện tích yếu hơn cần một khoảng cách ngắn hơn để cân bằng với điện tích mạnh hơn.
:::

::: figure fig:chg-line-equilibrium {fig=e1-01-line-equilibrium width=1 alt="Upper panel: q1 of 4 microcoulombs at x equal 0 and q2 of 1 microcoulomb at x equal 0.30 m, with a small positive test charge at 0.20 m where two equal and opposite arrows meet. Lower panel: the x component of the force on a positive test charge of 1 microcoulomb against x from 0.03 to 0.27 m. The curve falls from large positive values, crosses zero at x equal 0.20 m, and goes to large negative values near q2."}
(a) Các điện tích của @ex:chg-line-equilibrium và điểm không có lực. (b) Thành phần $x$ của lực tác dụng lên một điện tích thử $1\ \mu\mathrm{C}$ đặt giữa chúng. Nó đi qua không tại $x = 0{,}20\ \mathrm{m}$.
:::

Cân bằng này có bền không? Với $q$ dương, dời nó một chút về phía $q_2$: lực đẩy của $q_2$ tăng và lực đẩy của $q_1$ giảm, nên $q$ bị đẩy trở lại. Dọc theo đường thẳng, cân bằng là bền, như đường cong đi xuống của @fig:chg-line-equilibrium cho thấy. Nhưng dời $q$ ra khỏi đường thẳng một chút, cả hai lực đẩy đều có một thành phần hướng ra xa đường thẳng: cân bằng không bền theo hướng đó.

## Tính đối xứng

::: example ex:chg-square (Bốn điện tích trên một hình vuông)
Bốn điện tích bằng nhau $q = +1{,}0\ \mu\mathrm{C}$ đặt tại bốn đỉnh của một hình vuông cạnh $a = 0{,}10\ \mathrm{m}$. Tìm lực tác dụng lên một trong số chúng.

Xét điện tích tại đỉnh $(a, a)$, các điện tích còn lại ở $(0, 0)$, $(a, 0)$ và $(0, a)$, @fig:chg-square. Hai điện tích kề bên đẩy dọc theo các cạnh, mỗi lực có độ lớn

$$
F_\mathrm{s} = k\frac{q^2}{a^2} = 0.899\ \mathrm{N}.
$$

Điện tích ở đỉnh đối diện qua đường chéo cách một khoảng $\sqrt{2}\,a$, và đẩy dọc theo đường chéo với $F_\mathrm{d} = k q^2 / (2a^2) = 0{,}449\ \mathrm{N}$. Do tính đối xứng, hợp lực hướng dọc theo đường chéo, ra xa tâm. Mỗi lực dọc theo cạnh cho một thành phần $F_\mathrm{s}/\sqrt{2}$ theo đường chéo, nên

$$
F = \sqrt{2}\, F_\mathrm{s} + F_\mathrm{d} = \left( \sqrt{2} + \frac{1}{2} \right) k \frac{q^2}{a^2} = 1.72\ \mathrm{N}.
$$
:::

::: figure fig:chg-square {fig=e1-01-square width=1 alt="A square with four positive charges at its corners. At the upper right corner, two arrows of 0.899 N point right and up along the sides, and an arrow of 0.449 N points along the diagonal away from the centre. The sum of 1.72 N points along the diagonal, outward."}
Các lực tác dụng lên một đỉnh của hình vuông. Do tính đối xứng, tổng của chúng nằm dọc theo đường chéo.
:::

Tính đối xứng giúp bớt công tính toán. Trước khi tính, hãy hỏi phần nào của các lực phải triệt tiêu. Trong @ex:chg-square, cách sắp xếp không thay đổi khi lấy đối xứng qua đường chéo đi qua đỉnh đang xét, nên hợp lực không thể lệch về phía nào của đường chéo đó.

::: example ex:chg-ring (Một vòng điện tích)
$N$ điện tích bằng nhau $q$ đặt cách đều trên một vòng tròn bán kính $R$ trong mặt phẳng $xy$, tâm tại gốc toạ độ. Một điện tích $Q$ nằm trên trục của vòng ở độ cao $z$. Tìm lực tác dụng lên $Q$.

Mỗi điện tích trên vòng cách $Q$ một khoảng $\sqrt{R^2 + z^2}$, nên mỗi điện tích đẩy với cùng độ lớn $k qQ/(R^2 + z^2)$, dọc theo đường thẳng từ điện tích đó đến $Q$, @fig:chg-ring. Mỗi lực có một thành phần dọc theo trục và một thành phần nằm ngang, hướng ra xa trục. Khi $N$ chẵn, mỗi điện tích trên vòng có một điện tích đối xứng ở phía bên kia vòng, và các thành phần nằm ngang của chúng triệt tiêu nhau. Khi $N$ lẻ, tổng các thành phần nằm ngang vẫn bằng không, do tính đối xứng khi quay vòng một góc $360^\circ/N$. Thành phần dọc trục của mỗi lực bằng độ lớn của lực nhân với $z / \sqrt{R^2 + z^2}$. Vậy

$$
F_z = N k \frac{qQ\,z}{(R^2 + z^2)^{3/2}}.
$$ {#eq:chg-ring}

Tại tâm, $z = 0$, lực bằng không. Ở xa, với $z \gg R$, $F_z \approx k (Nq) Q / z^2$: nhìn từ xa, vòng tác dụng như một điện tích điểm $Nq$. Ở giữa hai miền đó, lực có một giá trị lớn nhất, mà @exr:chg-ring-max sẽ tìm.
:::

::: figure fig:chg-ring {fig=e1-01-ring width=1 alt="Left: a ring of eight positive charges seen at a slant, with a charge Q on the axis above the centre. The forces from two opposite ring charges are drawn, each split into an axial part and a sideways part; the sideways parts cancel. Right: the axial force on Q against z over R, from 0 to 4. It rises from zero, peaks at z equal R over the square root of 2, and falls; a dashed curve shows the point charge law, which it meets at large z."}
(a) Một vòng điện tích và một điện tích $Q$ trên trục của nó. Các thành phần nằm ngang của hai lực đối xứng triệt tiêu nhau. (b) Lực dọc trục @eq:chg-ring theo đơn vị $kNqQ/R^2$, vẽ theo $z/R$. Đường nét đứt là lực của một điện tích điểm $Nq$ đặt tại tâm.
:::

::: check chk:chg-superposition
1. Trong @ex:chg-right-angle, điện tích $q_3$ được thay bằng $-5{,}0\ \mu\mathrm{C}$. Thành phần nào của lực thay đổi, và thay đổi thế nào?
2. Trong @ex:chg-line-equilibrium, cả hai điện tích đều tăng lên mười lần. Bây giờ điểm không có lực ở đâu?
3. Trong @ex:chg-square, hợp lực tác dụng lên một điện tích thứ năm đặt tại tâm hình vuông là bao nhiêu?
:::
