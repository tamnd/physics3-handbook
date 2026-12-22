---
title: Cộng vectơ
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/01-vec-adding.md
source_hash: "4f81295f"
translator: agent
reviewed_by: ""
---

Hãy đi bộ \qty{300}{m} về phía bắc rồi \qty{400}{m} về phía đông. Bạn đã đi \qty{700}{m}, nhưng chỉ cách điểm xuất phát \qty{500}{m}. Hãy đẩy một cái hộp sang trái với \qty{10}{N} trong khi một người bạn đẩy sang phải với \qty{10}{N}: hai lực đó triệt tiêu nhau. Khối lượng không bao giờ như vậy: hai khối lượng đặt trên cùng một cái cân cộng với nhau như hai con số. Một khối lượng \qty{2.0}{kg}, một nhiệt độ \qty{20}{°C}, một năng lượng \qty{5.0}{J} đều được xác định bằng một con số và một đơn vị. Độ dịch chuyển và lực thì cần thêm hướng. Một **đại lượng vectơ** là một đại lượng vật lí có độ lớn và hướng, và tuân theo quy tắc cộng nối đuôi của mục này. Độ dịch chuyển, vận tốc, gia tốc, lực, động lượng và điện trường là các đại lượng vectơ. Đối tượng toán học đứng sau chúng là vectơ của math3:S23, Chương 1.

Đừng bỏ qua phần cuối của định nghĩa. Có hướng thôi thì chưa đủ: đại lượng đó còn phải cộng được theo cách của độ dịch chuyển. Hãy quay một cuốn sách $90^\circ$ quanh một trục, rồi $90^\circ$ quanh một trục thứ hai. Bây giờ hãy làm lại từ đầu, theo thứ tự ngược lại: cuốn sách kết thúc ở một vị trí khác. Mỗi phép quay đều có một độ lớn và một trục, nhưng các phép quay góc lớn không cộng như vectơ. Các phép quay góc nhỏ và các vận tốc góc thì có, và @sec:vec-three-dimensions dùng điều này.

Sách viết một vectơ bằng chữ đậm đứng, như $\mathbf{F}$ hoặc $\mathbf{v}$. Khi viết tay, hãy vẽ một mũi tên trên chữ, $\vec{F}$. Độ lớn của vectơ, tức độ dài của nó, là $\lvert \mathbf{F} \rvert$, hoặc viết gọn là $F$, chữ không đậm, khi không sợ nhầm. Một độ dài không bao giờ âm.

## Quy tắc nối đuôi

Hãy vẽ mỗi vectơ thành một mũi tên theo hướng của vectơ. Độ dài mũi tên trên trang giấy tỉ lệ với độ lớn của vectơ, chẳng hạn \qty{1}{cm} ứng với \qty{10}{N}. Bạn có thể dời mũi tên trên trang giấy, miễn là không quay, mà ý nghĩa không đổi, vì chỉ độ dài và hướng mang thông tin. Để cộng $\mathbf{a}$ và $\mathbf{b}$, hãy đặt gốc của $\mathbf{b}$ ở ngọn của $\mathbf{a}$. Tổng $\mathbf{a} + \mathbf{b}$ là mũi tên đi từ gốc của $\mathbf{a}$ đến ngọn của $\mathbf{b}$ (@fig:vec-head-tail a).

::: figure fig:vec-head-tail {fig=f3-01-head-tail width=1 interactive=vector-sum}
(a) Quy tắc nối đuôi: gốc của $\mathbf{b}$ đặt ở ngọn của $\mathbf{a}$, và $\mathbf{a} + \mathbf{b}$ đi từ gốc đầu tiên đến ngọn cuối cùng. (b) Quy tắc hình bình hành: cả hai mũi tên bắt đầu từ cùng một điểm, và tổng là đường chéo. (c) Hiệu $\mathbf{a} - \mathbf{b}$ là mũi tên đi từ ngọn của $\mathbf{b}$ đến ngọn của $\mathbf{a}$.
:::

Còn một cách khác: đặt hai mũi tên chung gốc và vẽ cho đủ hình bình hành. Đường chéo xuất phát từ gốc chung cũng là tổng đó (@fig:vec-head-tail b). Hai cạnh của hình bình hành cho thấy $\mathbf{a} + \mathbf{b} = \mathbf{b} + \mathbf{a}$. Quy tắc hình bình hành tiện cho hai lực tác dụng lên một điểm, vì cả hai lực đều bắt đầu từ điểm đó. Quy tắc nối đuôi tiện khi có nhiều vectơ: hãy đặt tất cả nối đuôi nhau theo thứ tự bất kì, và tổng đi từ gốc đầu tiên đến ngọn cuối cùng.

Vectơ $-\mathbf{b}$ dài bằng $\mathbf{b}$ và có hướng ngược lại. Hiệu $\mathbf{a} - \mathbf{b}$ là $\mathbf{a} + (-\mathbf{b})$. Khi hai mũi tên xuất phát từ cùng một điểm, hiệu là mũi tên đi từ ngọn của $\mathbf{b}$ đến ngọn của $\mathbf{a}$ (@fig:vec-head-tail c). Tích của một số $c$ với một vectơ, $c\mathbf{a}$, có độ dài $\lvert c \rvert a$; tích này cùng hướng với $\mathbf{a}$ khi $c > 0$ và ngược hướng khi $c < 0$.

Độ dài của một tổng không lớn hơn tổng các độ dài:
$$ \lvert \mathbf{a} + \mathbf{b} \rvert \le \lvert \mathbf{a} \rvert + \lvert \mathbf{b} \rvert . $$ {#eq:vec-triangle}
Hai vế chỉ bằng nhau khi hai mũi tên cùng hướng. Trong mọi trường hợp khác, đi dọc theo hai mũi tên dài hơn đi thẳng từ điểm đầu đến điểm cuối. @fig:vec-predict cho thấy bốn cặp lực kéo, mỗi lực \qty{30}{N}. Ở $0^\circ$ tổng là \qty{60}{N}, và ở $180^\circ$ nó bằng không. Ở $120^\circ$ hai mũi tên và tổng của chúng tạo thành một tam giác có ba cạnh bằng nhau, nên tổng là \qty{30}{N}. Không có góc nào mà tổng lớn hơn \qty{60}{N}.

## Các thành phần

Hình vẽ cho tổng với độ chính xác khoảng 2 phần trăm. Muốn chính xác hơn, hãy tính. Chọn hai trục vuông góc, $x$ và $y$, và viết mỗi vectơ thành tổng của một vectơ dọc theo $x$ và một vectơ dọc theo $y$. Các vectơ đơn vị $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ có độ dài 1 và hướng theo các trục. Khi đó một vectơ $\mathbf{a}$ trong mặt phẳng là
$$ \mathbf{a} = a_x \hat{\mathbf{x}} + a_y \hat{\mathbf{y}} , \qquad a_x = a\cos\theta , \quad a_y = a\sin\theta , $$ {#eq:vec-components}
trong đó $\theta$ là góc từ trục $+x$ đến $\mathbf{a}$, tính ngược chiều kim đồng hồ (@fig:vec-components). Các số $a_x$ và $a_y$ là các thành phần của $\mathbf{a}$. Thành phần có thể âm: một vectơ hướng sang trái có $a_x < 0$. Sách viết các vectơ đơn vị là $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$ và $\hat{\mathbf{z}}$, chứ không phải $\mathbf{i}$, $\mathbf{j}$ và $\mathbf{k}$, vì @sec:vec-complex cần chữ $i$ cho căn bậc hai của $-1$.

::: figure fig:vec-components {fig=f3-01-components width=0.8}
Một vectơ $\mathbf{a}$ hợp với trục $x$ góc $\theta$, và các thành phần $a_x$ và $a_y$ của nó. Các vectơ đơn vị $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ có độ dài 1. Vectơ, các thành phần của nó và các đường nét đứt tạo thành một tam giác vuông.
:::

Vectơ và hai thành phần của nó tạo thành một tam giác vuông, nên định lí Pythagoras cho độ dài, và các thành phần cho góc:
$$ a = \sqrt{a_x^2 + a_y^2} , \qquad \tan\theta = \frac{a_y}{a_x} . $$ {#eq:vec-length}
Hãy cẩn thận với góc. Hàm tang có cùng giá trị tại $\theta$ và tại $\theta + 180^\circ$, nên kết quả $\arctan(a_y/a_x)$ trên máy tính có thể sai $180^\circ$. Dấu của $a_x$ và $a_y$ cho biết góc phần tư. Khi viết chương trình, bạn dùng hàm $\operatorname{atan2}(a_y, a_x)$, vì hàm này tự xét các dấu.

Khi đã có các thành phần, cộng vectơ chỉ còn là cộng các con số. Hãy cộng các thành phần $x$ với nhau, và các thành phần $y$ với nhau:
$$ \mathbf{a} + \mathbf{b} = (a_x + b_x)\,\hat{\mathbf{x}} + (a_y + b_y)\,\hat{\mathbf{y}} . $$ {#eq:vec-sum-components}
Đây là quy tắc nối đuôi viết bằng số: cộng các bước dọc theo $x$, rồi cộng các bước dọc theo $y$. Có thể viết gọn một vectơ thành danh sách các thành phần của nó, $\mathbf{a} = (a_x, a_y)$. Danh sách này chỉ có nghĩa khi đi cùng các trục. Quay các trục thì các thành phần thay đổi, nhưng mũi tên vẫn như cũ.

## Chọn các trục

Các trục là do bạn chọn, và chọn khéo thì đỡ tốn công. Với một khối trên một mặt dốc, hãy lấy $x$ hướng xuống dọc theo mặt dốc và $y$ vuông góc với nó. Khi đó phản lực pháp tuyến chỉ có thành phần $y$, lực ma sát chỉ có thành phần $x$, và chỉ trọng lực có hai thành phần (@fig:vec-slope). Trọng lực $m\mathbf{g}$ hợp với trục $-y$ góc $\alpha$ của mặt dốc, nên các thành phần của nó là
$$ W_x = mg\sin\alpha , \qquad W_y = -mg\cos\alpha . $$ {#eq:vec-slope}
Hãy kiểm tra hai giới hạn. Trên một sàn nằm ngang, $\alpha = 0$, toàn bộ trọng lực ép vào sàn. Trên một bức tường thẳng đứng, $\alpha = 90^\circ$, toàn bộ trọng lực kéo dọc theo tường. Với một cái hộp \qty{5.0}{kg} trên một mặt dốc $25^\circ$, với $g = \const{g}$, trọng lượng là \qty{49.05}{N}. Thành phần của nó dọc theo mặt dốc là \qty{20.7}{N}, và thành phần ép vào mặt dốc là \qty{44.5}{N}. Kiểm tra: $20{,}7^2 + 44{,}5^2 = 2409$, và $\sqrt{2409} = 49{,}1$.

::: figure fig:vec-slope {fig=f3-01-slope width=0.85}
Một cái hộp trên một mặt dốc góc $\alpha$. Các trục dọc theo mặt dốc ($x$) và vuông góc với nó ($y$). Trọng lực $m\mathbf{g}$ tách thành $mg\sin\alpha$ hướng xuống dọc theo mặt dốc và $mg\cos\alpha$ ép vào mặt dốc. Góc giữa $m\mathbf{g}$ và trục $-y$ là $\alpha$.
:::

## Một cái vòng đứng yên

Một vật đứng yên, và tiếp tục đứng yên, chỉ khi tổng các lực tác dụng lên nó bằng không. Khi đó mỗi thành phần của tổng phải bằng không:
$$ \sum_k \mathbf{F}_k = \mathbf{0} \quad\Longleftrightarrow\quad \sum_k F_{k,x} = 0 \ \text{ và } \ \sum_k F_{k,y} = 0 . $$ {#eq:vec-equilibrium}
Trên hình vẽ, các mũi tên của các lực, đặt nối đuôi nhau, kết thúc ở chỗ chúng bắt đầu: chúng tạo thành một đa giác khép kín. Một phương trình vectơ cho hai phương trình số trong mặt phẳng, và ba phương trình trong không gian.

::: example ex:vec-third-rope (Sợi dây thứ ba)
Cái vòng của @fig:vec-opening có hai lực kéo: $\mathbf{F}_1$ bằng \qty{40}{N} ở $0^\circ$ và $\mathbf{F}_2$ bằng \qty{30}{N} ở $120^\circ$. Tìm lực kéo $\mathbf{F}_3$ của sợi dây thứ ba giữ cho vòng đứng yên.

*Ước lượng.* Hai lực kéo hợp với nhau một góc lớn hơn góc vuông, nên tổng của chúng nhỏ hơn $\sqrt{40^2 + 30^2}\ \mathrm{N} = \qty{50}{N}$. Tổng này nằm giữa hai sợi dây, lệch về phía lực kéo lớn hơn. Sợi dây thứ ba kéo theo hướng ngược lại.

*Các thành phần.* Theo @eq:vec-components (@fig:vec-ring-sum),
$$ \mathbf{F}_1 = (40,\ 0)\ \mathrm{N} , \qquad \mathbf{F}_2 = (30\cos 120^\circ,\ 30\sin 120^\circ)\ \mathrm{N} = (-15.0,\ 25.98)\ \mathrm{N} . $$
Tổng là $\mathbf{F}_1 + \mathbf{F}_2 = (25{,}0,\ 25{,}98)\ \mathrm{N}$, và @eq:vec-equilibrium đòi hỏi $\mathbf{F}_3 = -(\mathbf{F}_1 + \mathbf{F}_2) = (-25{,}0,\ -25{,}98)\ \mathrm{N}$.

*Độ lớn và hướng.* Theo @eq:vec-length,
$$ F_3 = \sqrt{25.0^2 + 25.98^2}\ \mathrm{N} = \qty{36.1}{N} . $$
Cả hai thành phần đều âm, nên $\mathbf{F}_3$ nằm trong góc phần tư thứ ba của mặt phẳng: $\arctan(25{,}98/25{,}0) = 46{,}1^\circ$, và góc là $180^\circ + 46{,}1^\circ = 226{,}1^\circ$ tính từ trục $+x$.

*Kiểm tra.* Độ lớn nhỏ hơn \qty{50}{N}, đúng như ước lượng. Định lí côsin áp dụng vào tam giác của @fig:vec-opening b cũng cho độ lớn đó. Góc giữa hai cạnh $\mathbf{F}_1$ và $\mathbf{F}_2$ của tam giác là $180^\circ - 120^\circ = 60^\circ$, và $40^2 + 30^2 - 2(40)(30)\cos 60^\circ = 1300$, với $\sqrt{1300} = 36{,}1$. Đơn vị ở mỗi bước là niutơn.
:::

::: figure fig:vec-ring-sum {fig=f3-01-ring-sum width=0.85}
Các thành phần của @ex:vec-third-rope. $\mathbf{F}_1$ và $\mathbf{F}_2$ bắt đầu từ cái vòng, và $\mathbf{F}_3$ là mũi tên triệt tiêu tổng của chúng. Các đường nét đứt cho thấy các thành phần của $\mathbf{F}_1 + \mathbf{F}_2$: \qty{25.0}{N} dọc theo $x$ và \qty{25.98}{N} dọc theo $y$.
:::

## Vận tốc cũng cộng như vectơ

Vận tốc là một đại lượng vectơ. Một chiếc thuyền chuyển động trong nước, và nước chuyển động trên lòng sông. Vận tốc của thuyền so với lòng sông là tổng của hai vận tốc đó:
$$ \mathbf{v}_\text{thuyền, sông} = \mathbf{v}_\text{thuyền, nước} + \mathbf{v}_\text{nước, sông} . $$ {#eq:vec-relative-velocity}
Quy tắc này cũng đúng cho máy bay trong gió và cho người bơi trong dòng nước. Đó chính là quy tắc nối đuôi của các độ dịch chuyển, chia cho thời gian. Về vận tốc trong hai hệ quy chiếu, xem Chương 2 của M1.

::: example ex:vec-boat (Một chiếc thuyền qua sông theo đường thẳng)
Một con sông rộng \qty{80}{m} và chảy với tốc độ \qty{1.2}{m/s}. Một chiếc thuyền chuyển động với tốc độ \qty{2.0}{m/s} so với nước. (a) Mũi thuyền hướng thẳng sang bờ bên kia. Thuyền cập bờ ở đâu, và khi nào? (b) Mũi thuyền phải hướng theo phương nào để thuyền sang thẳng bờ bên kia, và khi đó mất bao lâu?

*Các trục.* Hãy lấy $x$ hướng xuôi dòng dọc theo bờ và $y$ hướng ngang qua sông. Nước có $\mathbf{u} = (1{,}2,\ 0)\ \mathrm{m/s}$.

(a) Mũi thuyền hướng ngang sông: vận tốc của thuyền so với nước là $(0,\ 2{,}0)\ \mathrm{m/s}$, còn so với lòng sông là $(1{,}2,\ 2{,}0)\ \mathrm{m/s}$. Thời gian qua sông là $\qty{80}{m} / (\qty{2.0}{m/s}) = \qty{40}{s}$. Trong thời gian đó dòng nước mang thuyền xuôi dòng $(\qty{1.2}{m/s})(\qty{40}{s}) = \qty{48}{m}$.

(b) Hãy hướng mũi thuyền chếch ngược dòng, hợp với trục $y$ góc $\beta$. Vận tốc của thuyền so với nước là $(-2{,}0\sin\beta,\ 2{,}0\cos\beta)\ \mathrm{m/s}$. Thành phần $x$ của tổng phải bằng không, nên $\sin\beta = (\qty{1.2}{m/s}) / (\qty{2.0}{m/s}) = 0{,}60$ và $\beta = 36{,}9^\circ$. Tốc độ ngang qua sông là $(\qty{2.0}{m/s})\cos\beta = \qty{1.6}{m/s}$, và thời gian qua sông là $\qty{80}{m} / (\qty{1.6}{m/s}) = \qty{50}{s}$.

*Kiểm tra.* Ba tốc độ 1,2; 1,6 và 2,0 tạo thành một tam giác vuông có các cạnh theo tỉ lệ $3 : 4 : 5$ (@fig:vec-boat b). Qua sông theo đường thẳng mất nhiều thời gian hơn, vì một phần tốc độ của thuyền dùng để triệt tiêu dòng nước. Thuyền chạy chậm hơn dòng nước, $v < u$, thì không thể sang thẳng bờ bên kia: $\sin\beta = u/v$ không có nghiệm.
:::

::: figure fig:vec-boat {fig=f3-01-boat width=1}
Một chiếc thuyền qua một con sông rộng \qty{80}{m} chảy với tốc độ \qty{1.2}{m/s}. (a) Mũi thuyền hướng thẳng sang bờ bên kia, tốc độ so với nước là \qty{2.0}{m/s}, và thuyền cập bờ lệch \qty{48}{m} về phía hạ lưu. (b) Mũi thuyền hướng chếch ngược dòng một góc $36{,}9^\circ$; tổng của vận tốc thuyền so với nước và vận tốc của nước hướng thẳng sang bờ bên kia, với tốc độ \qty{1.6}{m/s}.
:::

::: check chk:vec-adding
1. Một người đi bộ đi \qty{3.0}{km} về phía đông rồi \qty{4.0}{km} theo hướng $60^\circ$ về phía bắc so với hướng đông. Dùng các thành phần, tìm độ lớn và hướng của độ dịch chuyển của người đó.
2. Hai lực, mỗi lực \qty{5.0}{N}, tác dụng lên một điểm. Góc giữa chúng là bao nhiêu khi tổng của chúng là \qty{5.0}{N}? Khi tổng là \qty{7.07}{N}?
3. Một vectơ có các thành phần $(-3,\ -4)$. Một máy tính cho $\arctan(-4/-3) = 53{,}1^\circ$. Hãy tìm góc đúng, tính từ trục $+x$.
:::
