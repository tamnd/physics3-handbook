---
title: Nguyên tử là những nam châm
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/01-mmt-atoms.md
source_hash: "0f1bd35e"
translator: agent:e1ch03
reviewed_by: ""
---

Năm 1820, không lâu sau khi nghe tin dòng điện làm quay kim la bàn, Ampère đề xuất rằng một nam châm chứa đầy những dòng điện kín nhỏ, mỗi phân tử một dòng. Khi đó không ai biết cái gì có thể mang những dòng điện như thế mà không bị mất mát. Một thế kỉ sau, electron cho câu trả lời. Mục này xây dựng mô hình nguyên tử như một vòng dòng điện, tính mômen của nó, rồi chỉ ra mô hình sai ở đâu.

## Quỹ đạo là một vòng dòng điện

::: derivation der:mmt-orbit-moment (Mômen của một electron chuyển động trên quỹ đạo)
Một electron, có điện tích $-e$ và khối lượng $m_\mathrm{e}$, chuyển động trên một đường tròn bán kính $r$ với tốc độ $v$. Mỗi giây nó đi qua mỗi điểm của đường tròn $v/(2\pi r)$ lần, và mỗi lần nó mang điện tích $e$ qua điểm đó. Vậy quỹ đạo là một vòng dòng điện với cường độ
$$ I = \frac{e v}{2\pi r} , $$ {#eq:mmt-orbit-current}
chạy theo chiều ngược lại quanh đường tròn, vì điện tích của electron âm. Mômen của một vòng phẳng bằng cường độ dòng điện nhân diện tích (Chương 7), nên
$$ m = I\pi r^2 = \frac{e v r}{2} . $$
Mômen động lượng của electron đối với tâm là $L = m_\mathrm{e} v r$. Cả $m$ và $L$ đều tỉ lệ với $vr$, nên tỉ số của chúng không phụ thuộc vào kích thước hay tốc độ trên quỹ đạo:
$$ \mathbf{m} = -\frac{e}{2m_\mathrm{e}}\,\mathbf{L} . $$ {#eq:mmt-gyro}
Dấu trừ cho biết mômen từ hướng ngược với mômen động lượng.
:::

@fig:mmt-orbit cho thấy các hướng. Quy tắc bàn tay phải cho chuyển động của electron cho $\mathbf{L}$. Quy tắc bàn tay phải cho dòng điện, chạy theo chiều ngược lại, cho $\mathbf{m}$. Tỉ số $e/(2m_\mathrm{e}) = \qty{8.79e10}{C/kg}$ là như nhau với mọi quỹ đạo. Vậy trong mô hình này, một nguyên tử là một nam châm khi và chỉ khi các electron của nó có mômen động lượng tổng khác không.

::: figure fig:mmt-orbit {fig=e1-09-orbit}
Một electron trên một quỹ đạo tròn bán kính $r$ quanh hạt nhân. Vận tốc $\mathbf{v}$ của nó quay ngược chiều kim đồng hồ khi nhìn từ trên xuống, nên mômen động lượng $\mathbf{L}$ hướng lên. Dòng điện $I$ chạy theo chiều ngược lại, và mômen từ $\mathbf{m}$ hướng xuống.
:::

::: example ex:mmt-bohr (Mômen từ của electron trong mẫu Bohr)
Trong mẫu Bohr của nguyên tử hiđrô, electron chuyển động trên một đường tròn bán kính $a_0 = \qty{5.29e-11}{m}$ với tốc độ $v = \alpha c = \qty{2.19e6}{m/s}$. Tìm cường độ dòng điện, mômen từ và mômen động lượng.

*Ước lượng.* Electron đi một vòng khoảng $10^6/10^{-10} = 10^{16}$ lần mỗi giây, nên dòng điện khoảng $10^{-19} \times 10^{16} = 10^{-3}$ tính bằng ampe. Diện tích khoảng $10^{-20}$ tính bằng mét vuông, và mômen từ khoảng $10^{-23}$ tính bằng $\mathrm{A\,m^2}$.

*Lời giải.* Từ @eq:mmt-orbit-current,
$$ I = \frac{e v}{2\pi a_0} = \qty{1.05e-3}{A} . $$
Diện tích quỹ đạo là $\pi a_0^2 = \qty{8.79e-21}{m^2}$, nên
$$ m = I\pi a_0^2 = \qty{9.27e-24}{A.m^2} . $$
Mômen động lượng là
$$ L = m_\mathrm{e} v a_0 = \qty{1.055e-34}{J.s} , $$
bằng $\hbar$, đơn vị mômen động lượng của vật lí lượng tử.

*Kiểm tra.* Với $L = \hbar$, @eq:mmt-gyro cho $m = e\hbar/(2m_\mathrm{e})$. Đây là một hằng số của tự nhiên, magneton Bohr:
$$ \mu_\mathrm{B} = \frac{e\hbar}{2m_\mathrm{e}} = \qty{9.274e-24}{A.m^2} , $$ {#eq:mmt-bohr-magneton}
bằng giá trị của $m$ ở trên.
:::

Một dòng điện một miliampe trong một vòng rộng một phần mười nanômét: đó là một nguyên tử. Magneton Bohr là đơn vị tự nhiên cho mômen từ của nguyên tử, và các mômen nguyên tử đo được quả thật bằng vài $\mu_\mathrm{B}$ hoặc nhỏ hơn.

## Spin

Mô hình quỹ đạo chưa phải là toàn bộ câu chuyện. Bản thân electron có một mômen động lượng, gọi là spin, có độ lớn $\hbar/2$ dọc theo bất kì trục nào mà ta đo nó, và một mômen từ gần như đúng bằng một magneton Bohr (chính xác hơn là $1{,}00116\,\mu_\mathrm{B}$). Với spin, tỉ số giữa mômen từ và mômen động lượng gấp đôi tỉ số của @eq:mmt-gyro. Spin không phải là một quả cầu nhỏ đang quay. Một quả cầu có khối lượng của electron và bán kính $\qty{2.8e-15}{m}$, lớn hơn nhiều so với giới hạn trên mà các thí nghiệm đặt ra cho kích thước của electron, sẽ cần tốc độ ở bề mặt khoảng $\qty{5e10}{m/s}$, gấp 170 lần tốc độ ánh sáng, để có mômen động lượng $\hbar/2$. Q1 Vật lí hiện đại trình bày về spin. Ở đây ta coi nó là một sự thật mà thí nghiệm dưới đây cho thấy.

::: experiment xp:mmt-stern-gerlach (Thí nghiệm của Stern và Gerlach)
Năm 1922, Gerlach và Stern cho một chùm hẹp các nguyên tử bạc từ một lò nung đi qua một từ trường rất không đều: một cực là một cạnh sắc và cực kia là một mặt phẳng có rãnh [@gerlach1922]. Trong từ trường như thế, một nguyên tử có thành phần mômen $m_z$ dọc theo từ trường chịu lực $F_z = m_z\,\mathrm{d}B_z/\mathrm{d}z$, vì năng lượng $U = -\mathbf{m}\cdot\mathbf{B}$ của nó (Chương 7) thay đổi theo $z$. Nếu mômen của các nguyên tử hướng theo mọi phương, các giá trị của $m_z$ sẽ lấp đầy một khoảng, và chùm tia sẽ toả thành một dải rộng trên tấm kính. Thay vào đó, chùm tia tách thành hai vết riêng biệt. Mômen của một nguyên tử bạc dọc theo từ trường chỉ có hai giá trị, $+\mu_\mathrm{B}$ và $-\mu_\mathrm{B}$, trong phạm vi độ bất định của thí nghiệm.
:::

::: figure fig:mmt-stern-gerlach {fig=e1-09-stern-gerlach width=1}
(a) Thí nghiệm của Stern và Gerlach: các nguyên tử bạc từ một lò nung đi qua một khe rồi qua từ trường giữa một cực bắc sắc nhọn và một cực nam có rãnh, nơi từ trường tăng về phía cạnh sắc. Chùm tia tách làm hai. (b) Vết trên tấm kính: một mômen cổ điển với hướng bất kì sẽ cho một mảng đặc; thí nghiệm cho hai đường riêng biệt chỉ gặp nhau ở hai đầu, nơi gradien của từ trường nhỏ. Hình vẽ không theo tỉ lệ.
:::

Một nguyên tử bạc có 47 electron. Mômen của nó là mômen của spin của một electron, vì 46 electron còn lại triệt tiêu nhau từng cặp. Đây là quy tắc cho mọi nguyên tử. Trong một lớp đầy, mỗi electron có một electron bạn có spin ngược và chuyển động quỹ đạo ngược, và cặp đó không có mômen. Chỉ các electron trong những lớp chưa đầy mới có thể cho nguyên tử một mômen. @fig:mmt-shells cho thấy ba trường hợp. Heli không có mômen. Natri có một electron không ghép cặp, và mômen của nó khoảng $\mu_\mathrm{B}$. Một nguyên tử sắt tự do có sáu electron trong lớp $3d$, lớp có chỗ cho mười electron. Năm electron vào với một chiều spin và một electron với chiều kia, nên bốn electron không ghép cặp, và nguyên tử có mômen khoảng $4\,\mu_\mathrm{B}$.

::: figure fig:mmt-shells {fig=e1-09-shells}
Các electron ngoài cùng của ba nguyên tử tự do, mỗi ô là một quỹ đạo và mỗi mũi tên là một electron với spin của nó. Heli: một cặp, không có mômen. Natri: một electron không ghép cặp, mômen khoảng một magneton Bohr. Sắt: sáu electron trong năm quỹ đạo $3d$, nên bốn electron không ghép cặp.
:::

Điều này cũng giải thích vì sao hầu hết vật chất hoàn toàn không có từ tính theo nghĩa thường ngày. Trong hầu hết các phân tử, mọi electron đều ghép cặp, như trong nước, $\mathrm{CO_2}$ và các phân tử dài của chất dẻo và gỗ. Chúng không có mômen riêng. @sec:mmt-dia-para chỉ ra rằng từ trường vẫn cho chúng một mômen nhỏ, hướng ngược với từ trường.

## Từ trường của một lưỡng cực từ

Một vòng dòng điện nhỏ, và do đó một nguyên tử hay một nam châm nhỏ, là một lưỡng cực từ. Ở xa nó, từ trường chỉ phụ thuộc vào mômen $\mathbf{m}$, không phụ thuộc vào hình dạng.

::: derivation der:mmt-dipole-axis (Từ trường trên trục của một vòng dây nhỏ) {lean="none: physics3-lean chưa phát biểu giới hạn xa của từ trường của một vòng dây; đã được đề nghị"}
Một vòng dây tròn bán kính $a$ mang dòng $I$ có từ trường trên trục, tại khoảng cách $z$ tính từ tâm (@eq:bsv-loop-axis),
$$ B = \frac{\mu_0 I a^2}{2\left(a^2 + z^2\right)^{3/2}} . $$
Ở xa vòng dây, $z \gg a$, nên $a^2 + z^2$ gần bằng $z^2$, và từ trường trở thành $\mu_0 I a^2/(2z^3)$. Với mômen $m = I\pi a^2$ của vòng dây,
$$ B = \frac{\mu_0 m}{2\pi z^3} . $$ {#eq:mmt-dipole-axis}
Từ trường giảm theo nghịch đảo lập phương của khoảng cách, và nó chỉ phụ thuộc vào $I$ và $a$ qua $m$.
:::

Ngoài trục, từ trường ở xa của một vòng dây nhỏ có cùng dạng với điện trường của một lưỡng cực điện, @eq:efl-dipole-far, khi thay $\mathbf{p}/\varepsilon_0$ bằng $\mu_0\mathbf{m}$:
$$ \mathbf{B} = \frac{\mu_0}{4\pi r^3}\left[3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}\right] . $$ {#eq:mmt-dipole-field}
E4 suy ra nó từ thế vectơ. Trên trục nó cho @eq:mmt-dipole-axis. Trong mặt phẳng giữa, nơi $\mathbf{m}\cdot\hat{\mathbf{r}}$ bằng không, nó cho độ lớn bằng một nửa và hướng ngược với $\mathbf{m}$. @fig:mmt-dipole-fall cho thấy các đường sức và kiểm tra công thức với từ trường chính xác của một vòng dây.

::: figure fig:mmt-dipole-fall {fig=e1-09-dipole-fall width=1 interactive=dipole-drag}
(a) Các đường sức của một nam châm nhỏ có mômen $\mathbf{m}$ ở tâm, theo @eq:mmt-dipole-field. Tại điểm $P$, ở khoảng cách $r$ và góc $\theta$ so với trục, từ trường có phần $B_r$ dọc theo $\hat{\mathbf{r}}$ và phần $B_\theta$ vuông góc với nó, vẽ theo tỉ lệ; $\mathbf{B}$ là tổng của chúng. (b) Từ trường chính xác của một vòng dây bán kính $a$ trên trục và trong mặt phẳng giữa, tính bằng số, theo khoảng cách trên các trục log-log. Các đường nét đứt là từ trường lưỡng cực, hai đường có hệ số góc $-3$. Từ $7a$ trở đi, từ trường chính xác trên trục sai khác từ trường lưỡng cực không quá 3 %.
:::

Sự giảm theo $1/r^3$ rất nhanh. Ở khoảng cách gấp đôi, từ trường yếu đi tám lần. Vì vậy từ trường của một nam châm nhỏ, mạnh ở mặt của nó, lại yếu hơn từ trường của Trái Đất, khoảng $\qty{50}{\mu T}$, ở cách vài chục xentimét. Bài thực hành của chương này dùng sự giảm này để đo mômen của một nam châm.

@fig:mmt-loop-bar so sánh các đường sức của một vòng dây và của một nam châm thẳng. Ở gần nguồn chúng khác nhau. Gần vòng dây, các đường sức bao quanh dây. Gần nam châm thẳng, chúng đi ra từ đầu bắc và đi vào đầu nam của nó, và bên trong nam châm chúng chạy từ đầu nam đến đầu bắc, nên chúng khép kín. Ở xa, hai hình ảnh là cùng một hình ảnh lưỡng cực. @sec:mmt-magnetization chỉ ra rằng đây không phải là ngẫu nhiên: một nam châm thẳng là một tập hợp các vòng dòng điện.

::: figure fig:mmt-loop-bar {fig=e1-09-loop-bar width=1}
Các đường sức của $\mathbf{B}$ trong một mặt phẳng chứa trục, tính từ định luật Biot và Savart. (a) Một vòng dây tròn: dòng điện đi ra khỏi trang ở bên trái và đi vào ở bên phải. (b) Một nam châm thẳng, đầu bắc hướng lên. Bên trong nam châm, $\mathbf{B}$ hướng từ đầu nam đến đầu bắc. Ở xa cả hai nguồn, các đường sức như nhau.
:::

## Một giới hạn của bức tranh cổ điển

Vậy nam châm có phải là một vật cổ điển, một tập hợp các dòng điện nhỏ không? Không hẳn. Bohr năm 1911, và van Leeuwen một cách độc lập năm 1919, đã chứng minh rằng vật lí cổ điển không cho một vật ở cân bằng nhiệt chút từ tính nào [@vanleeuwen1921]. Lực từ lên một điện tích vuông góc với vận tốc của nó, nên nó không sinh công. Trong vật lí thống kê cổ điển, từ trường khi đó biến mất khỏi giá trị trung bình nhiệt, và mômen trung bình đúng bằng không. Mômen của các nguyên tử tồn tại vì vật lí lượng tử cố định mômen động lượng của các electron theo đơn vị $\hbar$ và cho electron spin của nó. Trong chương này ta dùng mômen của các nguyên tử như đã cho, và xử lí chúng bằng vật lí cổ điển ở chỗ nó đúng: cho từ trường của các mômen và cho lực tác dụng lên chúng.

::: check chk:mmt-atoms
1. Một electron chuyển động theo chiều kim đồng hồ trên một đường tròn, khi nhìn từ trên xuống. Mômen động lượng và mômen từ của nó hướng theo chiều nào?
2. Vì sao nguyên tử heli không có mômen, còn nguyên tử natri thì có?
3. Vì sao chùm nguyên tử bạc tách thành hai vết, mà không thành một dải rộng?
4. Từ trường của một nam châm nhỏ bằng $\qty{400}{\mu T}$ tại $\qty{5}{cm}$ trên trục của nó. Tại $\qty{10}{cm}$ nó bằng bao nhiêu? Tại $\qty{10}{cm}$ trong mặt phẳng giữa thì bằng bao nhiêu?
:::
