---
title: Cộng vectơ
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/01-vec-adding.md
source_hash: "48cd0f99"
translator: agent
reviewed_by: ""
---

Một số đại lượng vật lí được xác định bằng một con số và một đơn vị: một khối lượng \qty{2.0}{kg}, một nhiệt độ \qty{20}{°C}, một năng lượng \qty{5.0}{J}. Hai khối lượng trên cùng một cái cân cộng với nhau như các con số. Những đại lượng khác cần thêm một hướng. Đi bộ \qty{300}{m} về phía bắc rồi \qty{400}{m} về phía đông đưa bạn đến chỗ cách điểm xuất phát \qty{500}{m}, không phải \qty{700}{m}. Một lực \qty{10}{N} sang trái và một lực \qty{10}{N} sang phải lên cùng một cái hộp không cho lực nào cả. Một **đại lượng vectơ** là một đại lượng vật lí có độ lớn và hướng, và cộng với nhau theo quy tắc nối đuôi của mục này. Độ dịch chuyển, vận tốc, gia tốc, lực, động lượng và điện trường là các đại lượng vectơ. Đối tượng toán học đứng sau chúng là vectơ của math3:S23, Chương 1.

Phần cuối của định nghĩa là quan trọng. Một hướng thôi thì chưa đủ: đại lượng còn phải cộng như một độ dịch chuyển. Quay một cuốn sách $90^\circ$ quanh một trục rồi $90^\circ$ quanh một trục thứ hai có một độ lớn và một trục, nhưng hai phép quay như vậy theo thứ tự ngược lại để cuốn sách ở một vị trí khác. Các phép quay lớn không cộng như các vectơ. Các phép quay nhỏ và các vận tốc góc thì cộng như vectơ, và @sec:vec-three-dimensions dùng điều này.

Sách viết một vectơ bằng chữ đậm đứng, như $\mathbf{F}$ hoặc $\mathbf{v}$. Khi viết tay, hãy vẽ một mũi tên trên chữ, $\vec{F}$. Độ lớn của vectơ, tức độ dài của nó, là $\lvert \mathbf{F} \rvert$, hoặc $F$ bằng chữ thường khi không có nghĩa nào khác ở gần. Một độ dài không bao giờ âm.

## Quy tắc nối đuôi

Hãy vẽ mỗi vectơ thành một mũi tên. Độ dài của nó trên trang giấy tỉ lệ với độ lớn của nó, như \qty{1}{cm} cho \qty{10}{N}, và nó chỉ theo hướng của vectơ. Một mũi tên giữ nguyên nghĩa khi bạn dời nó trên trang giấy mà không quay nó, vì chỉ có độ dài và hướng của nó mang thông tin. Để cộng $\mathbf{a}$ và $\mathbf{b}$, hãy đặt gốc của $\mathbf{b}$ ở ngọn của $\mathbf{a}$. Tổng $\mathbf{a} + \mathbf{b}$ là mũi tên đi từ gốc của $\mathbf{a}$ đến ngọn của $\mathbf{b}$ (@fig:vec-head-tail a).

::: figure fig:vec-head-tail {fig=f3-01-head-tail width=1 interactive=vector-sum}
(a) Quy tắc nối đuôi: gốc của $\mathbf{b}$ đặt ở ngọn của $\mathbf{a}$, và $\mathbf{a} + \mathbf{b}$ đi từ gốc đầu tiên đến ngọn cuối cùng. (b) Quy tắc hình bình hành: cả hai mũi tên bắt đầu từ cùng một điểm, và tổng là đường chéo. (c) Hiệu $\mathbf{a} - \mathbf{b}$ là mũi tên đi từ ngọn của $\mathbf{b}$ đến ngọn của $\mathbf{a}$.
:::

Thay vào đó, hãy đặt hai mũi tên chung gốc và vẽ cho đủ hình bình hành. Đường chéo xuất phát từ gốc chung là cùng tổng đó (@fig:vec-head-tail b). Hai cạnh của hình bình hành cho thấy $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$. Quy tắc hình bình hành hợp với hai lực tác dụng lên một điểm, vì cả hai lực đều bắt đầu từ điểm đó. Quy tắc nối đuôi hợp với nhiều vectơ: hãy đặt tất cả nối đuôi nhau theo thứ tự bất kì, và tổng đi từ gốc đầu tiên đến ngọn cuối cùng.

Vectơ $-\mathbf{b}$ có độ dài của $\mathbf{b}$ và hướng ngược lại. Hiệu $\mathbf{a} - \mathbf{b}$ là $\mathbf{a} + (-\mathbf{b})$. Khi cả hai mũi tên xuất phát từ một điểm, nó là mũi tên đi từ ngọn của $\mathbf{b}$ đến ngọn của $\mathbf{a}$ (@fig:vec-head-tail c). Một số $c$ nhân với một vectơ, $c\mathbf{a}$, có độ dài $\lvert c \rvert a$; nó chỉ cùng hướng với $\mathbf{a}$ khi $c > 0$ và ngược hướng với nó khi $c < 0$.

Độ dài của một tổng không lớn hơn tổng các độ dài:
$$ \lvert \mathbf{a} + \mathbf{b} \rvert \le \lvert \mathbf{a} \rvert + \lvert \mathbf{b} \rvert . $$ {#eq:vec-triangle}
Hai vế chỉ bằng nhau khi hai mũi tên chỉ cùng một hướng. Trong mọi trường hợp khác, đường đi dọc theo hai mũi tên dài hơn đường thẳng từ điểm đầu đến điểm cuối của nó. @fig:vec-predict cho thấy bốn cặp lực kéo, mỗi lực \qty{30}{N}. Ở $0^\circ$ tổng là \qty{60}{N}, và ở $180^\circ$ nó bằng không. Ở $120^\circ$ hai mũi tên và tổng của chúng tạo thành một tam giác có ba cạnh bằng nhau, nên tổng là \qty{30}{N}. Không có góc nào cho hơn \qty{60}{N}.

## Các thành phần

Một hình vẽ cho tổng với độ chính xác khoảng 2 phần trăm. Để tính nó, hãy chọn hai trục vuông góc, $x$ và $y$, và viết mỗi vectơ thành tổng của một vectơ dọc theo $x$ và một vectơ dọc theo $y$. Các vectơ đơn vị $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ có độ dài 1 và chỉ dọc theo các trục. Khi đó một vectơ $\mathbf{a}$ trong mặt phẳng là
$$ \mathbf{a} = a_x \hat{\mathbf{x}} + a_y \hat{\mathbf{y}} , \qquad a_x = a\cos\theta , \quad a_y = a\sin\theta , $$ {#eq:vec-components}
trong đó $\theta$ là góc từ trục $+x$ đến $\mathbf{a}$, tính ngược chiều kim đồng hồ (@fig:vec-components). Các số $a_x$ và $a_y$ là các thành phần của $\mathbf{a}$. Một thành phần có thể âm: một vectơ chỉ sang trái có $a_x < 0$. Sách viết các vectơ đơn vị là $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, chứ không phải $\mathbf{i}$, $\mathbf{j}$ và $\mathbf{k}$, để $i$ còn dành cho căn bậc hai của $-1$ trong @sec:vec-complex.

::: figure fig:vec-components {fig=f3-01-components width=0.8}
Một vectơ $\mathbf{a}$ hợp với trục $x$ góc $\theta$, và các thành phần $a_x$ và $a_y$ của nó. Các vectơ đơn vị $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ có độ dài 1. Vectơ, các thành phần của nó và các đường nét đứt tạo thành một tam giác vuông.
:::

Vectơ và hai thành phần của nó tạo thành một tam giác vuông, nên định lí Pythagoras cho độ dài, và các thành phần cho góc:
$$ a = \sqrt{a_x^2 + a_y^2} , \qquad \tan\theta = \frac{a_y}{a_x} . $$ {#eq:vec-length}
Hãy cẩn thận với góc. Hàm tang có cùng giá trị tại $\theta$ và tại $\theta + 180^\circ$, nên một máy tính cho $\arctan(a_y/a_x)$ có thể sai $180^\circ$. Hãy nhìn dấu của $a_x$ và $a_y$ để tìm góc phần tư của mặt phẳng, hoặc dùng hàm $\operatorname{atan2}(a_y, a_x)$ của một chương trình, hàm này làm việc đó cho bạn.

Các thành phần biến phép cộng thành một tổng các con số. Hãy cộng các thành phần $x$, và cộng các thành phần $y$:
$$ \mathbf{a} + \mathbf{b} = (a_x + b_x)\,\hat{\mathbf{x}} + (a_y + b_y)\,\hat{\mathbf{y}} . $$ {#eq:vec-sum-components}
Đây là quy tắc nối đuôi viết bằng số: các bước dọc theo $x$ cộng lại, và các bước dọc theo $y$ cộng lại. Hãy viết gọn một vectơ thành danh sách các thành phần của nó, $\mathbf{a} = (a_x, a_y)$. Danh sách này chỉ có nghĩa khi đi cùng các trục. Quay các trục thì các thành phần thay đổi, nhưng mũi tên vẫn như cũ.

## Chọn các trục

Các trục là do bạn chọn, và một lựa chọn tốt tiết kiệm công sức. Với một khối trên một mặt dốc, hãy lấy $x$ hướng xuống dọc theo mặt dốc và $y$ vuông góc với nó. Khi đó phản lực pháp tuyến chỉ có thành phần $y$, lực ma sát chỉ có thành phần $x$, và chỉ trọng lực có hai thành phần (@fig:vec-slope). Trọng lực $m\mathbf{g}$ hợp với trục $-y$ góc $\alpha$ của mặt dốc, nên các thành phần của nó là
$$ W_x = mg\sin\alpha , \qquad W_y = -mg\cos\alpha . $$ {#eq:vec-slope}
Hãy kiểm tra hai giới hạn. Trên một sàn nằm ngang, $\alpha = 0$, toàn bộ trọng lực ép vào sàn. Trên một bức tường thẳng đứng, $\alpha = 90^\circ$, toàn bộ trọng lực kéo dọc theo tường. Với một cái hộp \qty{5.0}{kg} trên một mặt dốc $25^\circ$, với $g = \const{g}$, trọng lượng là \qty{49.05}{N}. Thành phần của nó dọc theo mặt dốc là \qty{20.7}{N}, và thành phần ép vào mặt dốc là \qty{44.5}{N}. Kiểm tra: $20{,}7^2 + 44{,}5^2 = 2409$, và $\sqrt{2409} = 49{,}1$.

::: figure fig:vec-slope {fig=f3-01-slope width=0.85}
Một cái hộp trên một mặt dốc góc $\alpha$. Các trục dọc theo mặt dốc ($x$) và vuông góc với nó ($y$). Trọng lực $m\mathbf{g}$ tách thành $mg\sin\alpha$ hướng xuống dọc theo mặt dốc và $mg\cos\alpha$ ép vào mặt dốc. Góc giữa $m\mathbf{g}$ và trục $-y$ là $\alpha$.
:::

## Một cái vòng đứng yên

Một vật đứng yên, và tiếp tục đứng yên, chỉ khi tổng các lực tác dụng lên nó bằng không. Khi đó mỗi thành phần của tổng phải bằng không:
$$ \sum_k \mathbf{F}_k = \mathbf{0} \quad\Longleftrightarrow\quad \sum_k F_{k,x} = 0 \ \text{ and } \ \sum_k F_{k,y} = 0 . $$ {#eq:vec-equilibrium}
Trên hình vẽ, các mũi tên của các lực, đặt nối đuôi nhau, kết thúc ở chỗ chúng bắt đầu: chúng tạo thành một đa giác khép kín. Một phương trình vectơ cho hai phương trình số trong mặt phẳng, và ba phương trình trong không gian.

::: example ex:vec-third-rope (Sợi dây thứ ba)
Cái vòng của @fig:vec-opening có hai lực kéo: $\mathbf{F}_1$ bằng \qty{40}{N} ở $0^\circ$ và $\mathbf{F}_2$ bằng \qty{30}{N} ở $120^\circ$. Tìm lực kéo $\mathbf{F}_3$ của sợi dây thứ ba giữ cho vòng đứng yên.

*Ước lượng.* Hai lực kéo hợp với nhau một góc lớn hơn góc vuông, nên tổng của chúng nhỏ hơn $\sqrt{40^2 + 30^2}\ \mathrm{N} = \qty{50}{N}$. Nó chỉ vào giữa hai sợi dây, gần lực kéo lớn hơn. Sợi dây thứ ba kéo theo hướng ngược lại.

*Các thành phần.* Theo @eq:vec-components (@fig:vec-ring-sum),
$$ \mathbf{F}_1 = (40,\ 0)\ \mathrm{N} , \qquad \mathbf{F}_2 = (30\cos 120^\circ,\ 30\sin 120^\circ)\ \mathrm{N} = (-15.0,\ 25.98)\ \mathrm{N} . $$
Tổng là $\mathbf{F}_1 + \mathbf{F}_2 = (25{,}0,\ 25{,}98)\ \mathrm{N}$, và @eq:vec-equilibrium đòi hỏi $\mathbf{F}_3 = -(\mathbf{F}_1 + \mathbf{F}_2) = (-25{,}0,\ -25{,}98)\ \mathrm{N}$.

*Độ lớn và hướng.* Theo @eq:vec-length,
$$ F_3 = \sqrt{25.0^2 + 25.98^2}\ \mathrm{N} = \qty{36.1}{N} . $$
Cả hai thành phần đều âm, nên $\mathbf{F}_3$ nằm trong góc phần tư thứ ba của mặt phẳng: $\arctan(25{,}98/25{,}0) = 46{,}1^\circ$, và góc là $180^\circ + 46{,}1^\circ = 226{,}1^\circ$ tính từ trục $+x$.

*Kiểm tra.* Độ lớn nhỏ hơn \qty{50}{N}, như ước lượng đã nói. Định lí côsin cho tam giác của @fig:vec-opening b cho cùng độ lớn đó: góc của tam giác giữa các mũi tên của $\mathbf{F}_1$ và $\mathbf{F}_2$ là $180^\circ - 120^\circ = 60^\circ$, và $40^2 + 30^2 - 2(40)(30)\cos 60^\circ = 1300$, với $\sqrt{1300} = 36{,}1$. Đơn vị ở mỗi bước là niutơn.
:::

::: figure fig:vec-ring-sum {fig=f3-01-ring-sum width=0.85}
Các thành phần của @ex:vec-third-rope. $\mathbf{F}_1$ và $\mathbf{F}_2$ bắt đầu từ cái vòng, và $\mathbf{F}_3$ là mũi tên triệt tiêu tổng của chúng. Các đường nét đứt cho thấy các thành phần của $\mathbf{F}_1 + \mathbf{F}_2$: \qty{25.0}{N} dọc theo $x$ và \qty{25.98}{N} dọc theo $y$.
:::

## Các vận tốc cũng cộng

Vận tốc là một đại lượng vectơ. Một chiếc thuyền chuyển động trong nước, và nước chuyển động trên lòng sông. Vận tốc của thuyền so với lòng sông là tổng của hai vận tốc đó:
$$ \mathbf{v}_\text{boat, bed} = \mathbf{v}_\text{boat, water} + \mathbf{v}_\text{water, bed} . $$ {#eq:vec-relative-velocity}
Cùng quy tắc này đúng cho một máy bay trong gió và cho một người bơi trong dòng nước. Đó là quy tắc nối đuôi cho các độ dịch chuyển, chia cho thời gian. Về vận tốc trong hai hệ quy chiếu, xem Chương 2 của M1.

::: example ex:vec-boat (Một chiếc thuyền qua sông theo đường thẳng)
Một con sông rộng \qty{80}{m} và chảy với tốc độ \qty{1.2}{m/s}. Một chiếc thuyền chuyển động với tốc độ \qty{2.0}{m/s} so với nước. (a) Thuyền hướng thẳng sang bờ bên kia. Nó cập bờ ở đâu, và khi nào? (b) Thuyền phải hướng theo phương nào để qua sông theo đường thẳng, và khi đó nó mất bao lâu?

*Các trục.* Hãy lấy $x$ hướng xuôi dòng dọc theo bờ và $y$ hướng ngang qua sông. Nước có $\mathbf{u} = (1{,}2,\ 0)\ \mathrm{m/s}$.

(a) Thuyền hướng ngang qua sông: vận tốc của nó so với nước là $(0,\ 2{,}0)\ \mathrm{m/s}$, và vận tốc của nó so với lòng sông là $(1{,}2,\ 2{,}0)\ \mathrm{m/s}$. Việc qua sông mất $\qty{80}{m} / (\qty{2.0}{m/s}) = \qty{40}{s}$. Trong thời gian đó dòng nước mang thuyền xuôi dòng $(\qty{1.2}{m/s})(\qty{40}{s}) = \qty{48}{m}$.

(b) Hãy hướng thuyền ngược dòng, hợp với trục $y$ góc $\beta$. Vận tốc của nó so với nước là $(-2{,}0\sin\beta,\ 2{,}0\cos\beta)\ \mathrm{m/s}$. Thành phần $x$ của tổng phải bằng không, nên $\sin\beta = (\qty{1.2}{m/s}) / (\qty{2.0}{m/s}) = 0{,}60$ và $\beta = 36{,}9^\circ$. Tốc độ ngang qua sông là $(\qty{2.0}{m/s})\cos\beta = \qty{1.6}{m/s}$, và việc qua sông mất $\qty{80}{m} / (\qty{1.6}{m/s}) = \qty{50}{s}$.

*Kiểm tra.* Ba tốc độ 1,2; 1,6 và 2,0 tạo thành một tam giác vuông có các cạnh theo tỉ lệ $3 : 4 : 5$ (@fig:vec-boat b). Qua sông theo đường thẳng mất nhiều thời gian hơn, vì một phần tốc độ của thuyền dùng để triệt tiêu dòng nước. Một chiếc thuyền chậm hơn dòng nước, $v < u$, không thể qua sông theo đường thẳng: $\sin\beta = u/v$ không có nghiệm.
:::

::: figure fig:vec-boat {fig=f3-01-boat width=1}
Một chiếc thuyền qua một con sông rộng \qty{80}{m} chảy với tốc độ \qty{1.2}{m/s}. (a) Thuyền hướng thẳng sang bờ bên kia với tốc độ \qty{2.0}{m/s} so với nước và cập bờ cách \qty{48}{m} về phía hạ lưu. (b) Thuyền hướng ngược dòng một góc $36{,}9^\circ$; tổng của vận tốc của nó so với nước và vận tốc của nước chỉ thẳng sang bờ bên kia, với tốc độ \qty{1.6}{m/s}.
:::

::: check chk:vec-adding
1. Một người đi bộ đi \qty{3.0}{km} về phía đông rồi \qty{4.0}{km} theo hướng $60^\circ$ về phía bắc so với hướng đông. Tìm độ lớn và hướng của độ dịch chuyển của cô ấy, bằng các thành phần.
2. Hai lực, mỗi lực \qty{5.0}{N}, tác dụng lên một điểm. Góc giữa chúng là bao nhiêu khi tổng của chúng là \qty{5.0}{N}? Khi tổng là \qty{7.07}{N}?
3. Một vectơ có các thành phần $(-3,\ -4)$. Một máy tính cho $\arctan(-4/-3) = 53{,}1^\circ$. Hãy cho góc đúng tính từ trục $+x$.
:::
