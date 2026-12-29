---
title: Trường của một điện tích chuyển động
source: content/R1-special-relativity/11-electromagnetism-and-relativity/02-emr-moving-charge.md
source_hash: "eddef6be"
translator: agent
reviewed_by: ""
---

Định luật Coulomb cho điện trường của một điện tích đứng yên (@eq:chg-coulomb-vector). Mục này tìm điện trường của một điện tích chuyển động với vận tốc không đổi, bằng cách nhìn nó từ hệ quy chiếu mà ở đó nó đứng yên. Trên đường đi, mục này cũng tìm cách một điện trường thay đổi từ hệ này sang hệ khác khi các nguồn của nó đứng yên trong một hệ.

## Điện trường của các bản tích điện trong hai hệ

Cho hai bản phẳng rộng, song song, đứng yên trong hệ $S'$, mang điện tích $+\sigma'$ và $-\sigma'$ trên mỗi đơn vị diện tích. Giữa hai bản, điện trường bằng $\sigma'/\varepsilon_0$ và vuông góc với các bản (@eq:gau-plane). Hệ $S'$ chuyển động với tốc độ $v$ dọc theo trục $x$ của hệ $S$. Hai trường hợp sau bao quát mọi phương của điện trường.

::: derivation der:emr-plates (Điện trường của các bản chuyển động)
Đặt các bản song song với trục $x$, để điện trường $E'_y$ hướng ngang qua chuyển động. Trong $S$ các bản trượt dọc theo chính mặt của chúng. Chiều dài của chúng dọc theo $x$ co lại $\gamma$ lần (@eq:tdl-contraction), còn chiều rộng dọc theo $z$ không đổi. Điện tích của một bản như nhau trong cả hai hệ, còn diện tích của bản trong $S$ co lại theo hệ số $\gamma$. Vậy $\sigma = \gamma\sigma'$.

Định luật Gauss là một trong các phương trình Maxwell, và theo nguyên lí tương đối nó cũng đúng trong $S$ (@sec:pst-postulates). Do đối xứng, điện trường của các bản chuyển động vẫn vuông góc với các bản, nên định luật Gauss cho độ lớn của nó là $\sigma/\varepsilon_0$. Khi đó

$$
E_y = \frac{\sigma}{\varepsilon_0} = \gamma\,\frac{\sigma'}{\varepsilon_0} = \gamma E'_y .
$$

Bây giờ hãy xoay các bản cho chúng vuông góc với trục $x$, để điện trường $E'_x$ hướng dọc theo chuyển động. Trong $S$ các bản chuyển động với mặt đi trước. Các cạnh của chúng nằm dọc theo $y$ và $z$, là những phương không co lại, nên $\sigma = \sigma'$. Khoảng cách giữa hai bản co lại, nhưng điện trường của một cặp bản không phụ thuộc vào khoảng cách ấy. Vậy

$$
E_x = E'_x .
$$

Cũng các bước ấy, với các bản song song với trục $x$ và điện trường dọc theo $z$, cho $E_z = \gamma E'_z$. Khi các nguồn đứng yên trong $S'$,

$$
E_\parallel = E'_\parallel , \qquad E_\perp = \gamma E'_\perp ,
$$ {#eq:emr-e-static}

với $\parallel$ là phần điện trường dọc theo chuyển động và $\perp$ là phần ngang qua chuyển động.
:::

Quy tắc này đúng với mọi điện tích đứng yên trong $S'$, không riêng gì các bản. Mọi điện trường tĩnh đều có thể ghép từ điện trường của nhiều cặp bản nhỏ, và mỗi cặp tuân theo @eq:emr-e-static. Quy tắc không còn đúng khi các nguồn cũng chuyển động trong $S'$. Khi đó $S'$ còn có cả từ trường, và @sec:emr-transform cho quy tắc đầy đủ.

## Điện trường của một điện tích điểm

Cho một điện tích $q$ chuyển động với tốc độ $v$ dọc theo trục $x$ của $S$, và đi qua gốc tọa độ lúc $t = 0$. Trong hệ $S'$ của chính nó, điện tích nằm ở gốc của $S'$, và điện trường của nó là điện trường của định luật Coulomb.

::: derivation der:emr-moving-charge (Điện trường của một điện tích chuyển động đều)
Xét điểm $(x, y, 0)$ của $S$ tại thời điểm $t = 0$. Phép chuyển hệ (@eq:lrt-boost) cho vị trí của điểm ấy trong $S'$ là $x' = \gamma x$ và $y' = y$. Điện trường trong $S'$ không đổi theo thời gian, nên thời điểm $t'$ của sự kiện không quan trọng. Với $k = 1/(4\pi\varepsilon_0)$, định luật Coulomb cho điện trường tại vị trí ấy

$$
E'_x = \frac{kq\,\gamma x}{(\gamma^2x^2 + y^2)^{3/2}} , \qquad E'_y = \frac{kq\,y}{(\gamma^2x^2 + y^2)^{3/2}} .
$$

Điện tích đứng yên trong $S'$, nên @eq:emr-e-static áp dụng được: $E_x = E'_x$ và $E_y = \gamma E'_y$. Cả hai thành phần trong $S$ đều mang cùng một thừa số:

$$
E_x = \frac{kq\,\gamma x}{(\gamma^2x^2 + y^2)^{3/2}} , \qquad E_y = \frac{kq\,\gamma y}{(\gamma^2x^2 + y^2)^{3/2}} .
$$

Vậy $E_y/E_x = y/x$, và điện trường hướng thẳng ra xa gốc tọa độ, nơi điện tích nằm lúc $t = 0$. Gọi $r$ là khoảng cách từ điện tích tới điểm, và $\theta$ là góc giữa đường nối tới điểm và vận tốc. Khi đó $x = r\cos\theta$ và $y = r\sin\theta$, và

$$
\gamma^2x^2 + y^2 = r^2 \left( \gamma^2\cos^2\theta + \sin^2\theta \right) = \gamma^2 r^2 \left( 1 - \beta^2\sin^2\theta \right) ,
$$

với $\beta = v/c$. Bước cuối dùng $\cos^2\theta = 1 - \sin^2\theta$ và $1/\gamma^2 = 1 - \beta^2$. Thay kết quả này vào $E = \sqrt{E_x^2 + E_y^2} = kq\gamma r/(\gamma^2x^2 + y^2)^{3/2}$:

$$
E = \frac{kq}{r^2} \, \frac{1 - \beta^2}{\left( 1 - \beta^2\sin^2\theta \right)^{3/2}} .
$$ {#eq:emr-moving-charge}
:::

Đây là **trường của điện tích chuyển động**. Theo mọi phương, nó hướng ra xa vị trí của điện tích ở cùng thời điểm của $S$. Nó không phải điện trường của định luật Coulomb, vì độ lớn của nó phụ thuộc vào phương. Dọc theo đường chuyển động, ở $\theta = 0$ và $180°$, sin bằng không và điện trường bằng $kq/(\gamma^2 r^2)$, yếu hơn điện trường Coulomb $\gamma^2$ lần. Ngang qua đường chuyển động, ở $\theta = 90°$, sin bằng một. Ở đó điện trường bằng $\gamma kq/r^2$, mạnh gấp $\gamma$ lần. Ở tốc độ thấp, cả hai thừa số đều gần bằng 1, và định luật Coulomb đúng tới các số hạng cỡ $\beta^2$.

@fig:emr-pancake cho thấy các đường sức điện. Trong $S'$ chúng rời điện tích đều nhau theo mọi phương. Trong $S$ mỗi đường giữ nguyên vị trí theo phương ngang qua chuyển động và xích lại gần điện tích theo phương dọc. Vì thế các đường dồn về phía mặt phẳng vuông góc với chuyển động. Ở tốc độ $0{,}9c$, điện trường theo phương ngang mạnh gấp 12 lần theo phương dọc. Khi $\beta \to 1$, điện trường bị ép thành một đĩa mỏng chuyển động cùng điện tích, giống một chiếc bánh kếp. Theo @eq:emr-moving-charge, nó giảm còn một nửa giá trị ở $90°$ tại góc khoảng $0{,}77/\gamma$ rad tính từ mặt phẳng của đĩa.

::: figure fig:emr-pancake {fig=r1-11-pancake width=1 interactive=emr-pancake}
Các đường sức điện của một điện tích chuyển động sang phải, vào lúc nó đi qua tâm. (a) Khi đứng yên, hoặc ở tốc độ thấp: 16 đường rời điện tích theo những góc đều nhau, cách nhau $22{,}5°$. (b) Ở tốc độ $0{,}9c$, với $\gamma = 2{,}29$: vẫn 16 đường ấy, dồn về phía phương thẳng đứng. Các mũi tên trên đường tròn nét đứt cho độ lớn của điện trường ở những khoảng cách bằng nhau. Theo phương ngang qua chuyển động, nó bằng $\gamma = 2{,}29$ lần điện trường khi đứng yên; theo phương dọc, nó bằng $1/\gamma^2 = 0{,}19$ lần.
:::

Điện trường hướng ra xa vị trí hiện tại của điện tích, chứ không phải vị trí lúc điện trường rời nó. Điều đó có vẻ vi phạm quy tắc rằng không tín hiệu nào đi nhanh hơn ánh sáng. Nhưng không phải vậy. Điện tích đã chuyển động với cùng một vận tốc từ xưa tới nay, và điện trường quanh mỗi điểm mang thông tin về chuyển động đó. Nếu điện tích dừng lại, tin tức sẽ lan ra với tốc độ $c$. Bên ngoài mặt cầu mà tin tức đã tới, điện trường vẫn hướng về nơi điện tích lẽ ra đã ở [@purcell2013].

Định luật Gauss vẫn đúng với điện tích chuyển động. Điện trường yếu hơn theo phương dọc và mạnh hơn theo phương ngang, và thông lượng qua một mặt cầu bao quanh điện tích vẫn bằng $q/\varepsilon_0$. @exr:emr-gauss đề nghị bạn chứng minh điều đó.

::: example ex:emr-lhc-field (Điện trường của một proton trong LHC)
*Bài toán.* Một proton trong Máy va chạm Hadron Lớn (LHC) có năng lượng \qty{6.8}{TeV} (@sec:emc-relation), và năng lượng nghỉ của nó là \qty{0.938272}{GeV}. (a) Tìm điện trường của nó ở cách đường đi \qty{1.0}{cm}, vào lúc nó đi ngang qua, và ở phía trước nó \qty{1.0}{cm}. (b) Một máy dò đặt cách đường đi \qty{1.0}{cm}. Điện trường ở đó lớn hơn một nửa giá trị lớn nhất của nó trong bao lâu?

*Lời giải.* (a) Ở đây $\gamma = E/(mc^2) = 6800/0{,}938272 = 7247$. Nếu proton đứng yên, điện trường ở khoảng cách \qty{1.0}{cm} sẽ là

$$
\frac{ke}{r^2} = \frac{8.988 \times 10^9 \times 1.602 \times 10^{-19}}{(0.010)^2} = \qty{1.44e-5}{V/m} .
$$

Theo @eq:emr-moving-charge, điện trường ở bên cạnh proton bằng $\gamma$ lần giá trị này, $7247 \times 1{,}44 \times 10^{-5} = \qty{0.104}{V/m}$. Ở phía trước, điện trường bằng $1/\gamma^2$ lần điện trường khi đứng yên, $1{,}44 \times 10^{-5}/7247^2 = \qty{2.7e-13}{V/m}$.

(b) Gọi $b$ là khoảng cách từ máy dò tới đường đi, và $x$ là vị trí của proton dọc theo đường đi. Theo @der:emr-moving-charge, thành phần điện trường hướng về máy dò là $E_y = kq\gamma b/(\gamma^2x^2 + b^2)^{3/2}$. Nó lớn nhất khi $x = 0$, và giảm còn một nửa khi $(1 + \gamma^2x^2/b^2)^{3/2} = 2$, tức là $\gamma x/b = \sqrt{2^{2/3} - 1} = 0{,}7664$. Vậy điện trường lớn hơn một nửa trong lúc proton đi được quãng $2 \times 0{,}7664\,b/\gamma$, với tốc độ gần bằng $c$:

$$
\Delta t = \frac{1.533\,b}{\gamma c} = \frac{1.533 \times 0.010}{7247 \times 2.998 \times 10^8} = \qty{7.1e-15}{s} .
$$

*Kiểm tra.* Đó là thời gian ánh sáng đi qua quãng $1{,}533\,b/\gamma = \qty{2.1}{\micro m}$, bề dày của chiếc bánh kếp tại máy dò. Một điện tích chậm sẽ cho một xung kéo dài cỡ $b/v$, và thừa số $\gamma$ làm xung ngắn đi.
:::

::: check chk:emr-moving-charge
1. Một electron chuyển động với tốc độ $0{,}6c$. Hãy so sánh điện trường của nó ở cách \qty{1}{mm} thẳng phía trước và ở cách \qty{1}{mm} bên cạnh với điện trường của nó khi đứng yên.
2. Ở tốc độ nào thì điện trường theo phương ngang gấp đôi điện trường khi đứng yên? Khi đó điện trường theo phương dọc lớn bao nhiêu?
3. Hai điện tích chuyển động cạnh nhau với cùng một vận tốc. Trong hệ của chúng, chúng đẩy nhau theo định luật Coulomb. Trong $S$, lực điện giữa chúng lớn hơn hay nhỏ hơn trong hệ của chúng? Còn lực nào khác tác dụng lên chúng trong $S$?
:::
