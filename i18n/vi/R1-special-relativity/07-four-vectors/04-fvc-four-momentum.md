---
title: Động lượng bốn chiều và sự bảo toàn
source: content/R1-special-relativity/07-four-vectors/04-fvc-four-momentum.md
source_hash: "913c94d1"
translator: agent
reviewed_by: ""
---

Khi các viên bi-a va chạm, tổng các động lượng $m\mathbf{u}$ trước và sau va chạm như nhau. Vận tốc cộng theo các quy tắc của @eq:lrt-add-across, nên một tổng $m\mathbf{u}$ được bảo toàn trong hệ quy chiếu này lại không được bảo toàn trong hệ quy chiếu khác. Một định luật mà mọi hệ quy chiếu đều chấp nhận phải được viết bằng vectơ bốn chiều. Nếu hai vectơ bốn chiều bằng nhau trong một hệ quy chiếu, thì cùng một ma trận biến chúng thành hai cột bằng nhau trong mọi hệ quy chiếu khác. Vậy một tổng các vectơ bốn chiều như nhau trước và sau va chạm trong một hệ quy chiếu thì cũng như nhau trong mọi hệ quy chiếu.

## Định nghĩa

Khối lượng của một hạt được đo trong hệ quy chiếu mà hạt đứng yên, nên mọi hệ quy chiếu đều đồng ý về nó. Hãy nhân vận tốc bốn chiều với số này.

::: definition def:fvc-four-momentum (Động lượng bốn chiều)
**Động lượng bốn chiều** của một hạt khối lượng $m$ chuyển động với vận tốc $\mathbf{u}$ là

$$
P^\mu = m\,U^\mu = (\gamma_u m c, \gamma_u m \mathbf{u}) .
$$ {#eq:fvc-four-momentum}
:::

Một vectơ bốn chiều nhân với một số bất biến là một vectơ bốn chiều, nên $P^\mu$ thay đổi từ hệ quy chiếu này sang hệ quy chiếu khác theo ma trận Lorentz. Nó hướng dọc theo đường vũ trụ của hạt, như $U^\mu$.

## Năng lượng và động lượng

Ở tốc độ thấp, các thành phần có dạng quen thuộc. Theo khai triển nhị thức, $\gamma_u = (1 - u^2/c^2)^{-1/2} \approx 1 + u^2/2c^2$ khi $u \ll c$. Khi đó phần không gian là $\gamma_u m \mathbf{u} \approx m\mathbf{u}$, động lượng của Newton. Phần thời gian nhân với $c$ là

$$
\gamma_u m c^2 \approx m c^2 + \tfrac{1}{2} m u^2 ,
$$

tức động năng của Newton cộng với hằng số $mc^2$. Các giới hạn này đặt tên cho các thành phần. Phần không gian là động lượng $\mathbf{p} = \gamma_u m \mathbf{u}$, còn $c$ nhân với phần thời gian là năng lượng $E = \gamma_u m c^2$:

$$
P^\mu = \left( \frac{E}{c}, \mathbf{p} \right) .
$$ {#eq:fvc-p-energy}

Khi hạt đứng yên, năng lượng là $mc^2$, và động năng là phần còn lại, $K = E - mc^2 = (\gamma_u - 1)\,mc^2$. Chương 8 tìm lại đúng động lượng và năng lượng này từ một va chạm nhìn trong hai hệ quy chiếu, và kiểm chứng chúng trên các electron nhanh.

Các nhà vật lí hạt cho năng lượng bằng MeV hoặc GeV, động lượng bằng MeV/$c$ và khối lượng bằng MeV/$c^2$. Proton có năng lượng nghỉ \qty{938.272}{MeV}. Ở $0{,}6c$, hệ số Lorentz của nó là 1,25, nên năng lượng của nó là $1{,}25 \times 938{,}272 = \qty{1172.84}{MeV}$ và động lượng là $1{,}25 \times 0{,}6 \times 938{,}272 = \qty{703.70}{MeV}/c$. Động năng của nó là \qty{234.57}{MeV}, trong khi $\tfrac{1}{2}mu^2$ chỉ cho $0{,}18 \times 938{,}272 = \qty{168.89}{MeV}$.

## Chuẩn bằng $m^2c^2$

Theo @eq:fvc-u-norm, chuẩn của vận tốc bốn chiều là $c^2$. Chuẩn của động lượng bốn chiều bằng $m^2$ nhân với số đó:

$$
P \cdot P = m^2\,U \cdot U = m^2 c^2 .
$$ {#eq:fvc-p-norm}

Viết vế trái bằng các thành phần của @eq:fvc-p-energy, $P \cdot P = E^2/c^2 - p^2$, rồi nhân với $c^2$:

$$
E^2 = (pc)^2 + (mc^2)^2 .
$$ {#eq:fvc-energy-momentum}

Khi năng lượng tính bằng MeV, động lượng bằng MeV/$c$ và khối lượng bằng MeV/$c^2$, các thừa số $c$ biến mất khỏi các con số, và $E^2 = p^2 + m^2$.

::: example ex:fvc-beam-proton (Một proton của chùm tia)
*Bài toán.* Năm 1972, máy gia tốc đồng bộ proton của CERN bắn các proton có động lượng $\qty{24}{GeV}/c$ vào một buồng bọt [@woithe2018]. Tìm năng lượng, động năng, hệ số Lorentz và tốc độ của một proton như vậy.

*Lời giải.* Theo @eq:fvc-energy-momentum, tính bằng GeV, $E = \sqrt{24^2 + 0{,}938272^2} = \sqrt{576{,}880354} = \qty{24.0183}{GeV}$. Động năng là $24{,}0183 - 0{,}9383 = \qty{23.0801}{GeV}$. Hệ số Lorentz là $E/mc^2 = 24{,}0183/0{,}938272 = 25{,}598$. Tốc độ suy ra từ hai thành phần, $\beta = pc/E = 24/24{,}0183 = 0{,}999237$.

*Kiểm tra.* Khi $pc \gg mc^2$, căn bậc hai gần bằng $pc + (mc^2)^2/2pc = 24 + 0{,}880354/48 = \qty{24.0183}{GeV}$, đúng như trên.
:::

Một hạt không có khối lượng có $P \cdot P = 0$, nên động lượng bốn chiều của nó thuộc kiểu ánh sáng. Khi đó $E = pc$, và tốc độ của nó là $pc^2/E = c$. Ánh sáng gồm những hạt như thế, các photon. Một photon của ánh sáng xanh lục có năng lượng \qty{2.3}{eV} và động lượng $\qty{2.3}{eV}/c$. Động lượng bốn chiều của nó nằm trên nón ánh sáng, trong mọi hệ quy chiếu.

## Sự bảo toàn

Trong một phân rã hay một va chạm của các hạt mà không có gì bên ngoài tác dụng lên, tổng các động lượng bốn chiều sau bằng tổng trước. Tổng trước và tổng sau là các vectơ bốn chiều, và hiệu $\Delta P^\mu$ của chúng cũng vậy. Định luật nói rằng mọi thành phần của $\Delta P^\mu$ đều bằng không. Theo lập luận ở đầu mục này, khi đó định luật đúng trong mọi hệ quy chiếu. Nó còn chứa một điều bất ngờ.

::: derivation der:fvc-conservation (Động lượng bảo toàn trong mọi hệ quy chiếu kéo theo bảo toàn năng lượng)
Giả sử động lượng được bảo toàn trong mọi hệ quy chiếu quán tính, và không đòi hỏi gì ở năng lượng. Khi đó trong $S$ các thành phần không gian của hiệu bằng không, $\Delta P^1 = \Delta P^2 = \Delta P^3 = 0$. Cho $S'$ chuyển động với tốc độ $\beta c$ dọc theo $x$. Theo @eq:fvc-boost, thành phần $x$ trong $S'$ là

$$
\Delta P'^1 = \gamma\,(\Delta P^1 - \beta\,\Delta P^0) = -\gamma\beta\,\Delta P^0 .
$$

Động lượng cũng được bảo toàn trong $S'$, nên $\Delta P'^1 = 0$. Thừa số $\gamma\beta$ khác không, nên $\Delta P^0 = 0$. Năng lượng cũng được bảo toàn.
:::

Vậy sự bảo toàn động lượng, khi đòi hỏi ở mọi hệ quy chiếu, kéo theo sự bảo toàn năng lượng. Năng lượng được bảo toàn là toàn bộ $E = \gamma_u mc^2$, kể cả năng lượng nghỉ. Các khối lượng và các động năng không nhất thiết được bảo toàn riêng rẽ. @fig:fvc-decay cho thấy một phân rã trong đó một phần năng lượng nghỉ trở thành động năng.

::: figure fig:fvc-decay {fig=r1-07-decay width=1}
Sự phân rã của một kaon trung hoà thành hai pion, trên các trục động lượng theo $x$ và năng lượng, cả hai tính bằng MeV. (a) Trong hệ quy chiếu của kaon, các pion bay ra xa nhau với động lượng $\pm\qty{206.0}{MeV}/c$, và các động lượng bốn chiều của chúng, vẽ nối tiếp nhau, cộng lại thành động lượng bốn chiều của kaon đứng yên, $(0, 497{,}6)$. (b) Trong một hệ quy chiếu mà kaon chuyển động với tốc độ $0{,}6c$, các mũi tên có thành phần mới, $(444{,}1, 465{,}5)$ và $(-70{,}9, 156{,}5)$, và chúng vẫn cộng lại thành động lượng bốn chiều của kaon, $(373{,}2, 622{,}0)$.
:::

::: example ex:fvc-kaon (Một phân rã khi đứng yên)
*Bài toán.* Một kaon trung hoà đứng yên, có năng lượng nghỉ \qty{497.611}{MeV}, phân rã thành hai pion mang điện, mỗi pion có năng lượng nghỉ \qty{139.570}{MeV} [@navas2024]. Tìm năng lượng, động lượng và động năng của mỗi pion.

*Lời giải.* Kaon không có động lượng, nên các pion bay ra xa nhau với động lượng bằng nhau và ngược chiều. Động lượng bằng nhau và khối lượng bằng nhau cho năng lượng bằng nhau, theo @eq:fvc-energy-momentum. Các năng lượng cộng lại bằng năng lượng của kaon, nên mỗi pion có $E = 497{,}611/2 = \qty{248.806}{MeV}$. Động lượng của nó là

$$
pc = \sqrt{248.806^2 - 139.570^2} = \sqrt{42424.6} = \qty{205.97}{MeV} ,
$$

và động năng của nó là $248{,}806 - 139{,}570 = \qty{109.24}{MeV}$.

*Kiểm tra.* Hai động năng cộng lại được \qty{218.47}{MeV}, và năng lượng nghỉ mất đi là $497{,}611 - 2 \times 139{,}570 = \qty{218.47}{MeV}$. Tổng các khối lượng không được bảo toàn, nhưng năng lượng thì có.
:::

::: check chk:fvc-four-momentum
1. Tìm năng lượng và động lượng của một electron, có năng lượng nghỉ \qty{0.511}{MeV}, chuyển động với tốc độ $0{,}6c$.
2. Một hạt có $E = \qty{5}{GeV}$ và $pc = \qty{4}{GeV}$. Tìm khối lượng và tốc độ của nó.
3. Động lượng bốn chiều có thể thuộc kiểu không gian được không?
4. Trong phân rã của @ex:fvc-kaon, những đại lượng nào như nhau trước và sau: tổng các năng lượng, tổng các khối lượng, tổng các động năng?
:::
