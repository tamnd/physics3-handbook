---
title: Điện trường cảm ứng
source: content/E1-electricity-and-magnetism/10-faraday-law/04-far-induced-field.md
source_hash: "c9783b1d"
translator: agent:m1ch07
reviewed_by: ""
---

Trong @sec:far-motional, dây dẫn chuyển động, và lực từ $q\mathbf{v}\times\mathbf{B}$ tác dụng lên các điện tích của nó tạo ra suất điện động. Nhưng trong vòng sắt của Faraday, cuộn B đứng yên, và các điện tích trong dây của nó cũng vậy, trước khi dòng điện bắt đầu chạy. Lực từ tác dụng lên một điện tích đứng yên bằng không. Thế nhưng một dòng điện bắt đầu chạy trong cuộn B khi từ trường qua nó biến thiên. Có một lực nào đó đẩy các điện tích đang đứng yên, và lực duy nhất tác dụng lên một điện tích đứng yên, ngoài trọng lực, là một lực điện. Vậy một từ trường biến thiên phải tạo ra một điện trường.

## Định luật cho trường

Khi đó suất điện động quanh một vòng đứng yên là công trên một đơn vị điện tích của điện trường này khi đi một vòng quanh vòng dây, $\oint \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell}$, trong đó $\mathrm{d}\boldsymbol{\ell}$ là một bước nhỏ dọc theo vòng, theo chiều dương. Định luật Faraday cho một vòng đứng yên trở thành một định luật cho trường.

::: law law:far-faraday-field (Định luật Faraday cho điện trường) {evidence=xp:far-kerst lean="none: định lí Stokes cho các mặt trong R^3 chưa có trong Mathlib ở phiên bản được ghim"}
Với mọi đường cong kín $C$ đứng yên, và mọi mặt $S$ nhận $C$ làm biên,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\frac{\mathrm{d}}{\mathrm{d}t}\int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:far-integral}
Chiều đi quanh $C$ và pháp tuyến $\hat{\mathbf{n}}$ của $S$ đi cùng nhau theo quy tắc bàn tay phải.
:::

Điện trường của @eq:far-integral là **điện trường xoáy**, hay điện trường cảm ứng. Đường cong $C$ không nhất thiết phải là một dây dẫn. Nó có thể là bất kì đường cong kín nào, trong kim loại, trong thủy tinh hay trong chân không. Điện trường có mặt ở đó dù có hay không có một dây dẫn để mang dòng điện. Dây dẫn chỉ làm lộ ra điện trường: các điện tích tự do của nó chuyển động dưới tác dụng của điện trường, và một đồng hồ đo trong dây đo được dòng điện. Đây là cách nhìn của Maxwell về định luật Faraday, và nó là một trong bốn phương trình của trường ở Chương 12.

Hãy so sánh @eq:far-integral với @eq:pot-loop của Chương 4. Với điện trường của các điện tích đứng yên, công trên mọi đường cong kín bằng không, và điện trường là [trường thế]{.idx}. Với điện trường cảm ứng, công trên một đường cong bao quanh một từ thông biến thiên khác không. Một điện tích đi một vòng quanh một đường như vậy nhận thêm năng lượng, và một điện tích đi thêm một vòng nữa lại nhận thêm năng lượng. Vậy điện trường cảm ứng không phải là trường thế, và nó không có điện thế: hiệu điện thế giữa hai điểm phụ thuộc vào đường đi giữa chúng. Đây chính là trường mà Chương 4 để lại cho phần sau, một trường có các đường sức khép kín.

@fig:far-curl-e cho thấy hai loại điện trường đặt cạnh nhau. Cả hai loại đều đẩy một điện tích bằng lực $q\mathbf{E}$, và tại một điểm, một điện tích không thể phân biệt chúng. Sự khác nhau nằm ở hình dạng của trường. Điện trường tổng là tổng của hai loại. Trong một dây dẫn có dòng điện, cả hai thường cùng có mặt: điện trường cảm ứng đẩy dòng điện chạy, và các điện tích trên bề mặt dây tạo ra một trường thế dẫn dòng điện đi dọc theo dây.

::: figure fig:far-curl-e {fig=e1-10-curl-e width=1}
Hai loại điện trường. (a) Điện trường của các điện tích đứng yên: các đường sức bắt đầu ở điện tích dương và kết thúc ở điện tích âm. Trên mọi đường cong kín, công của điện trường lên một điện tích bằng không. (b) Điện trường cảm ứng quanh một vùng mà $\mathbf{B}$ biến thiên: các đường sức khép kín, không có điểm đầu và điểm cuối. Trên mỗi đường sức, công của điện trường lên một điện tích khác không.
:::

## Điện trường của một ống dây biến thiên

Một ống dây (solenoid) dài bán kính $R$ có một từ trường đều $\mathbf{B}$ bên trong, dọc theo trục của nó, và gần như không có từ trường bên ngoài (@eq:bsv-solenoid). Cho dòng điện trong nó tăng lên, để $B$ tăng với tốc độ $\mathrm{d}B/\mathrm{d}t$. Nó tạo ra điện trường cảm ứng nào, bên trong và bên ngoài?

Tính đối xứng quyết định hình dạng. Quay [ống dây]{.idx sub="điện trường cảm ứng của"} quanh trục của nó, hoặc dịch nó dọc theo trục: nó trông vẫn như cũ. Vậy điện trường cảm ứng có cùng độ lớn tại mọi điểm cách trục một khoảng $r$, và nó có thể hướng vòng quanh trục, dọc theo bán kính, hoặc dọc theo trục. Một thành phần dọc theo bán kính sẽ cho một thông lượng đi ra khỏi một hình trụ kín bao quanh trục, và theo định luật Gauss (Chương 3) điều đó cần một điện tích bên trong, mà ở đây không có. Với thành phần dọc theo trục, hãy lấy một hình chữ nhật trong một mặt phẳng chứa trục, có hai cạnh song song với trục ở hai khoảng cách khác nhau tới trục. Từ trường $\mathbf{B}$ nằm trong mặt phẳng của hình chữ nhật, nên không có từ thông nào đi qua nó, và theo @eq:far-integral công quanh nó bằng không. Vậy thành phần dọc theo trục có cùng độ lớn ở mọi khoảng cách. Ở xa ống dây nó phải triệt tiêu, nên nó bằng không ở mọi nơi. Các đường sức của $\mathbf{E}$ là những đường tròn quanh trục, như trong @fig:far-solenoid-e.

::: figure fig:far-solenoid-e {fig=e1-10-solenoid-e width=0.8 interactive=induced-field}
Đầu của một ống dây dài bán kính $R$, nhìn dọc theo trục của nó. Từ trường bên trong hướng ra ngoài trang giấy và tăng lên. Điện trường cảm ứng đi vòng quanh trục theo những đường tròn khép kín, ở đây theo chiều kim đồng hồ. Độ lớn của nó, biểu diễn bằng độ dài của các mũi tên, tăng tỉ lệ với $r$ ở bên trong và giảm theo $1/r$ ở bên ngoài.
:::

::: derivation der:far-solenoid-e (Điện trường cảm ứng của một ống dây)
Lấy $C$ là một đường tròn bán kính $r$ quanh trục, trong một mặt phẳng cắt ngang ống dây, và $S$ là đĩa phẳng bên trong nó, với pháp tuyến dọc theo $\mathbf{B}$. Trên đường tròn, $\mathbf{E}$ hướng dọc theo đường đi và có cùng độ lớn $E$ ở mọi nơi, nên vế trái của @eq:far-integral có độ lớn $E \times 2\pi r$.

Bên trong ống dây, $r < R$, từ thông qua đĩa là $\pi r^2B$. Vậy
$$ E \cdot 2\pi r = \pi r^2\frac{\mathrm{d}B}{\mathrm{d}t} , \qquad E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} . $$ {#eq:far-e-inside}
Bên ngoài, $r > R$, từ trường bằng không ở bên ngoài lớp dây quấn, nên từ thông qua đĩa là $\pi R^2B$, dù bán kính $r$ của đường tròn là bao nhiêu:
$$ E \cdot 2\pi r = \pi R^2\frac{\mathrm{d}B}{\mathrm{d}t} , \qquad E = \frac{R^2}{2r}\,\frac{\mathrm{d}B}{\mathrm{d}t} . $$ {#eq:far-e-outside}
Hai biểu thức khớp nhau tại lớp dây quấn. Theo định luật Lenz, điện trường hướng vòng quanh trục theo chiều mà một dòng điện chạy theo chiều đó sẽ tạo ra một từ trường chống lại sự tăng của $\mathbf{B}$.
:::

::: lean der:far-solenoid-e
Lean kiểm tra hai kết quả cho một ống dây bán kính $R$ và một đường tròn bán kính $r > 0$. Nó lấy từ thông qua đĩa là $\pi r^2B$ với $r \le R$ và $\pi R^2B$ với $r \ge R$. Khi $B$ có đạo hàm, Lean chỉ ra rằng từ thông có đạo hàm $\pi r^2\,\mathrm{d}B/\mathrm{d}t$ ở trong và $\pi R^2\,\mathrm{d}B/\mathrm{d}t$ ở ngoài. Với $E \cdot 2\pi r$ bằng tốc độ biến thiên này, nó chỉ ra @eq:far-e-inside với $r \le R$ và @eq:far-e-outside với $r \ge R$, và rằng $E$ là một hàm liên tục của $r$, nên hai kết quả khớp nhau tại cuộn dây. Vế trái của @eq:far-integral và hướng của $\mathbf{E}$ là các giả thiết trong Lean.
:::

Bên trong, điện trường tăng tỉ lệ với khoảng cách tới trục, giống như tốc độ của một điểm trên một bánh xe đang quay. Bên ngoài, nó giảm theo $1/r$. Hãy để ý phía bên ngoài: ở đó không có từ trường, nhưng có điện trường. Một vòng dây quấn quanh một ống dây, ở bên ngoài ống, có suất điện động $\pi R^2\,\mathrm{d}B/\mathrm{d}t$ dù vòng lớn tới đâu, mặc dù từ trường $\mathbf{B}$ bằng không dọc theo toàn bộ dây. Trong định luật, điều quan trọng là từ thông qua vòng, chứ không phải từ trường tại dây.

::: example ex:far-solenoid (Điện trường cảm ứng của một ống dây)
Một ống dây dài bán kính $R = \qty{5.0}{cm}$ có $n = \qty{1000}{m^-1}$, một nghìn vòng trên mét. Dòng điện của nó tăng đều với tốc độ $\qty{10}{A/s}$. Tìm điện trường cảm ứng tại $r = \qty{2.0}{cm}$ tính từ trục, tại lớp dây quấn, và tại $\qty{10}{cm}$ tính từ trục.

Từ trường bên trong là $B = \mu_0 n I$ (Chương 8), nên nó tăng với tốc độ
$$ \frac{\mathrm{d}B}{\mathrm{d}t} = \const[4]{mu_0} \times \qty{1000}{m^-1} \times \qty{10}{A/s} = \qty{0.0126}{T/s} . $$
Tại $r = \qty{2.0}{cm}$, ở bên trong, @eq:far-e-inside cho
$$ E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \frac{\qty{0.020}{m}}{2} \times \qty{0.0126}{T/s} = \qty{1.3e-4}{V/m} . $$
Tại lớp dây quấn, điện trường lớn gấp $5/2$ lần, $\qty{0.31}{mV/m}$. Tại $\qty{10}{cm}$ tính từ trục, ở bên ngoài, @eq:far-e-outside cho
$$ E = \frac{R^2}{2r}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \frac{(\qty{0.050}{m})^2}{2 \times \qty{0.10}{m}} \times \qty{0.0126}{T/s} = \qty{1.6e-4}{V/m} . $$
@fig:far-e-vs-r cho thấy điện trường ở mọi khoảng cách. Các điện trường này rất nhỏ: một phần nhỏ của một milivôn trên mét. Nhưng quanh một cuộn dây nhiều vòng, hay quanh lõi sắt của một máy biến áp có từ thông lớn, cùng định luật đó cho hàng vôn và hàng kilôvôn.
:::

::: figure fig:far-e-vs-r {fig=e1-10-e-vs-r width=0.8}
Độ lớn của điện trường cảm ứng của @ex:far-solenoid theo khoảng cách tới trục: một ống dây bán kính \qty{5.0}{cm} có từ trường tăng với tốc độ \qty{0.0126}{T/s}. Bên trong, $E = (r/2)\,\mathrm{d}B/\mathrm{d}t$; bên ngoài, $E = (R^2/2r)\,\mathrm{d}B/\mathrm{d}t$. Điện trường lớn nhất, \qty{0.31}{mV/m}, nằm tại lớp dây quấn. Tại $r = \qty{2.0}{cm}$, điện trường là \qty{0.13}{mV/m}.
:::

## Dạng cục bộ

@eq:far-integral đúng với mọi đường cong kín, kể cả một đường nhỏ. Theo định lí Stokes (math3:N2, Chương 15), công của $\mathbf{E}$ quanh một vòng nhỏ bằng thành phần của rôta $\nabla\times\mathbf{E}$ dọc theo pháp tuyến của vòng, nhân với diện tích của vòng. Từ thông qua vòng nhỏ bằng thành phần của $\mathbf{B}$ dọc theo pháp tuyến, nhân với diện tích. Vậy với mọi điểm và mọi hướng của pháp tuyến,
$$ \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} . $$ {#eq:far-curl}
Đây là định luật Faraday ở [dạng cục bộ]{.idx key="định luật Faraday!dạng cục bộ"}. Ở đâu từ trường biến thiên, điện trường cuộn xoáy quanh sự biến thiên đó. Ở đâu $\mathbf{B}$ không đổi, $\nabla\times\mathbf{E} = \mathbf{0}$, như trong @eq:pot-curl của Chương 4: tĩnh điện học là trường hợp các trường không biến thiên. Đạo hàm riêng $\partial/\partial t$ được lấy tại một điểm cố định. Bên ngoài ống dây của @ex:far-solenoid, $\mathbf{B}$ bằng không và không biến thiên, nên rôta của $\mathbf{E}$ ở đó bằng không, mặc dù $\mathbf{E}$ đi vòng theo những đường tròn. Bạn có thể kiểm tra: một trường giảm theo $1/r$ quanh một trục không có rôta, trừ trên trục, @fig:far-wedge-loops. Tương tự, một xoáy nước có tốc độ giảm theo $1/r$ không làm quay một bánh guồng nhỏ nổi trong nó. Lưu số khác không là nhờ từ thông ở giữa.

::: figure fig:far-wedge-loops {fig=e1-10-wedge-loops width=0.8}
Công của điện trường cảm ứng trong @ex:far-solenoid dọc theo hai vòng kín, mỗi vòng là một hình quạt $45^\circ$, vẽ đúng tỉ lệ. Điện trường vuông góc với các cạnh thẳng, nên chỉ các cung cho công. Bên trong ống dây, giữa \qty{2}{cm} và \qty{4}{cm} tính từ trục, cung ngoài cho công lớn hơn cung trong. Công tổng, \qty{5.9}{\mu V}, bằng tốc độ biến thiên của từ thông qua hình quạt. Bên ngoài, giữa \qty{6}{cm} và \qty{10}{cm}, điện trường trên cung trong lớn hơn, nhưng cung ngắn hơn theo cùng tỉ số đó. Hai cung cho cùng một công, và công tổng bằng không: rôta của $\mathbf{E}$ bằng không ở nơi $\mathbf{B}$ không biến thiên.
:::

## Betatron

Điện trường cảm ứng thực hiện công lên các điện tích trong chân không, không cần dây dẫn. [Betatron]{.idx key="betatron"} dùng nó để tăng tốc electron, @fig:far-betatron. Các electron chạy vòng trong một ống chân không hình vành khuyên đặt giữa hai cực của một nam châm điện được cấp dòng điện xoay chiều. Trong mỗi phần tư chu kì, từ trường tăng từ không, và điện trường cảm ứng quanh quỹ đạo đẩy các electron dọc theo quỹ đạo. Chúng nhận thêm một chút năng lượng trong mỗi vòng, và chúng chạy khoảng một triệu vòng trước khi từ trường ngừng tăng.

::: figure fig:far-betatron {fig=e1-10-betatron width=1}
Betatron (không theo tỉ lệ). (a) Mặt cắt qua cỗ máy: hai cực của một nam châm điện, có hình dạng sao cho từ trường mạnh hơn ở gần trục, và ống chân không hình vành khuyên trong đó các electron chạy vòng. (b) Nhìn từ trên xuống: các electron chuyển động trên một đường tròn bán kính $r_0$. Từ thông qua đường tròn tăng, nên một điện trường cảm ứng $\mathbf{E}$ tác dụng dọc theo quỹ đạo và tăng tốc các electron, trong khi từ trường tại quỹ đạo giữ chúng trên đường tròn.
:::

Từ trường phải làm hai việc cùng lúc. Từ trường tại quỹ đạo, $B_0$, uốn các electron thành một đường tròn bán kính $r_0$. @eq:mag-radius cho thấy điều này cần $p = eB_0r_0$, trong đó $p$ là động lượng của electron; hệ thức này vẫn đúng ở tốc độ gần tốc độ ánh sáng, với động lượng của thuyết tương đối hẹp. Khi các electron nhận thêm động lượng, $B_0$ phải tăng theo $p$ để giữ $r_0$ cố định. Từ thông $\Phi_B$ qua quỹ đạo tạo ra lực đẩy. Theo @eq:far-integral, điện trường cảm ứng tại quỹ đạo có độ lớn $E = (\mathrm{d}\Phi_B/\mathrm{d}t)/(2\pi r_0)$, và theo định luật 2 Newton ở dạng $\mathrm{d}p/\mathrm{d}t = eE$,
$$ \frac{\mathrm{d}p}{\mathrm{d}t} = \frac{e}{2\pi r_0}\,\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$
Với $r_0$ cố định, $p = eB_0r_0$ cho $\mathrm{d}p/\mathrm{d}t = er_0\,\mathrm{d}B_0/\mathrm{d}t$. Hai biểu thức khớp nhau nếu $\mathrm{d}\Phi_B/\mathrm{d}t = 2\pi r_0^2\,\mathrm{d}B_0/\mathrm{d}t$, nên, tính từ không, $\Phi_B = 2\pi r_0^2 B_0$. Từ thông qua quỹ đạo phải gấp đôi từ thông mà một từ trường đều $B_0$ cho, $\pi r_0^2B_0$. Từ trường trung bình bên trong quỹ đạo phải gấp đôi từ trường tại quỹ đạo. Đây là [quy tắc hai trên một]{.idx key="betatron!quy tắc hai trên một"} của betatron, và hai cực được tạo hình của @fig:far-betatron(a) đáp ứng nó: từ trường ở gần trục mạnh hơn ở quỹ đạo.

::: estimate est:far-betatron (Năng lượng của một betatron)
Một betatron có quỹ đạo bán kính $r_0 = \qty{0.20}{m}$. Từ trường tại quỹ đạo tăng từ không tới $B_0 = \qty{0.40}{T}$ trong một phần tư chu kì của dòng điện $\qty{60}{Hz}$, $\Delta t = \qty{4.2e-3}{s}$. Theo quy tắc hai trên một, từ thông qua quỹ đạo tăng tới
$$ \Phi_B = 2\pi r_0^2B_0 = 2\pi \times (\qty{0.20}{m})^2 \times \qty{0.40}{T} = \qty{0.10}{Wb} , $$
nên suất điện động trung bình quanh quỹ đạo là $\Phi_B/\Delta t = \qty{24}{V}$, và một electron nhận thêm khoảng $\qty{24}{eV}$ trong mỗi vòng. Nó chuyển động với tốc độ gần bằng tốc độ ánh sáng, nên nó chạy $c\Delta t/(2\pi r_0) = \const{c} \times \qty{4.2e-3}{s}/(2\pi \times \qty{0.20}{m}) \approx 1{,}0 \times 10^6$ vòng, và cuối cùng có khoảng $\qty{24}{MeV}$. Động lượng lúc cuối cho cùng kết quả: $pc = ecB_0r_0 = \const{e} \times \const{c} \times \qty{0.40}{T} \times \qty{0.20}{m} \approx \qty{3.8e-12}{J}$, tức là $\qty{24}{MeV}$, lớn hơn nhiều so với năng lượng nghỉ của electron, $\qty{0.51}{MeV}$. Vậy năng lượng là $pc$, và hai cách tính khớp nhau.
:::

::: experiment xp:far-kerst (Betatron của Kerst)
Ý tưởng về betatron đã có từ trước, nhưng những cỗ máy đầu tiên thất bại vì các electron không ở yên trên quỹ đạo của chúng. Năm 1940, [Donald Kerst]{.idx key="Kerst, Donald W."}, ở Đại học Illinois, chế tạo betatron đầu tiên hoạt động được, với hình dạng đúng của hai cực và một chân không tốt. Nó cho các electron năng lượng $\qty{2.3}{MeV}$ [@kerst1941]. Các electron nhận năng lượng trong chân không, từ một điện trường do một từ trường biến thiên tạo ra, không có điện tích và dây dẫn nào ở gần chúng. Tới năm 1950, các betatron lớn hơn đạt $\qty{300}{MeV}$, và trong nhiều năm các betatron nhỏ hơn tạo ra tia X cho các bệnh viện và cho việc kiểm tra mối hàn.
:::

::: check chk:far-induced-field
1. Trong @ex:far-solenoid, dòng điện ngừng tăng và giữ ở một giá trị không đổi. Khi đó điện trường cảm ứng bằng bao nhiêu?
2. Một vòng dây bán kính $\qty{20}{cm}$ bao quanh ống dây của @ex:far-solenoid, ở bên ngoài nó, trong khi dòng điện tăng với tốc độ $\qty{10}{A/s}$. Tìm suất điện động trong vòng. Nó có phụ thuộc vào bán kính của vòng không?
3. Điện trường $E = (r/2)\,\mathrm{d}B/\mathrm{d}t$ bên trong ống dây có phải là một trường thế không? Cho biết công của điện trường lên một điện tích $q$ khi đi một vòng quanh đường tròn bán kính $r$.
:::
