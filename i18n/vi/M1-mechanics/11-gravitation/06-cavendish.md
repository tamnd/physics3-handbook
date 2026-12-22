---
title: Cân Trái Đất
source: content/M1-mechanics/11-gravitation/06-cavendish.md
source_hash: "2b74edaa"
translator: agent:m1ch11
reviewed_by: ""
---

Làm sao cân được Trái Đất? Ta không thể đặt nó lên một cái cân. Trường tại mặt đất chỉ cho tích $GM_\oplus = g_\text{s}R_\oplus^2$, và quỹ đạo của các vệ tinh cũng cho chính tích ấy, với rất nhiều chữ số. Muốn có riêng khối lượng $M_\oplus$, hay [khối lượng riêng trung bình của Trái Đất]{.idx key="khối lượng riêng của Trái Đất"}, ta phải biết $G$. Nghĩa là ta phải đo lực hút giữa hai vật có khối lượng đã biết, ngay trong phòng thí nghiệm. @ex:two-balls đã cho thấy lực hút này nhỏ đến mức nào: khoảng một phần tỉ trọng lượng của các vật. [Henry Cavendish]{.idx key="Cavendish, Henry"} đã đo nó vào năm 1798 bằng một chiếc cân do [John Michell]{.idx key="Michell, John"} thiết kế và chế tạo [@cavendish1798]. Mục này giải thích chiếc cân của ông, tìm $G$ từ nó, và cho biết vì sao đến nay $G$ vẫn là hằng số cơ bản được biết kém chính xác nhất.

## Cân xoắn

Muốn cảm nhận một lực rất nhỏ, ta cần một thứ dễ bị lực làm lệch đi. Hãy treo một thanh nhẹ tại điểm giữa vào một sợi dây mảnh thẳng đứng, mỗi đầu thanh gắn một quả cầu nhỏ. Đó là một **cân xoắn**. Khi một mômen lực làm thanh quay một góc $\theta$ quanh sợi dây, sợi dây bị xoắn, và nó tác dụng ngược lại một mômen lực
$$ \tau = -\kappa\theta , $$ {#eq:torsion-torque}
trong đó $\kappa$ là hằng số xoắn của sợi dây. Một sợi dây dài và mảnh có $\kappa$ nhỏ, nên một mômen lực nhỏ cũng cho một góc lớn.

Bạn không cần biết gì về sợi dây để tìm $\kappa$. Hãy quay thanh đi một chút rồi buông ra. Với @eq:torsion-torque, định luật chuyển động quay của Chương 8, $\tau = I\alpha$, cho $I\ddot\theta = -\kappa\theta$, phương trình của dao động điều hòa. Thanh dao động quanh vị trí cân bằng với chu kì
$$ T = 2\pi\sqrt{\frac{I}{\kappa}} , \qquad \text{so} \qquad \kappa = \frac{4\pi^2 I}{T^2} . $$ {#eq:torsion-period}
Ở đây $I$ là mômen quán tính của thanh và hai quả cầu nhỏ đối với sợi dây. Với hai quả cầu nhỏ khối lượng $m$ ở hai đầu một thanh dài $L$, bỏ qua khối lượng của thanh, $I = 2m(L/2)^2 = \tfrac12 mL^2$. Đồng hồ đo chu kì rất chính xác, và chu kì cho ta hằng số xoắn.

## Thí nghiệm của Cavendish

Cavendish dùng một thanh gỗ dài khoảng \qty{1.8}{m}, mỗi đầu mang một quả cầu chì đường kính khoảng \qty{5}{cm}. Hai quả cầu chì lớn, đường kính khoảng \qty{30}{cm} và mỗi quả nặng khoảng \qty{158}{kg}, được treo bên ngoài vỏ hộp của cân [@cavendish1798]. @fig:torsion-balance cho thấy sơ đồ bố trí. Hai quả cầu lớn đặt gần hai quả cầu nhỏ, ở hai phía đối nhau, để hai lực hút của chúng tạo ra mômen lực theo cùng một chiều. Thanh quay cho đến khi độ xoắn của sợi dây cân bằng mômen lực này. Sau đó Cavendish chuyển hai quả cầu lớn sang phía bên kia của các quả cầu nhỏ, và thanh quay theo chiều ngược lại. Một nửa độ biến thiên của góc là độ lệch $\theta$. Thanh cũng dao động quanh vị trí cân bằng mới, và các dao động này cho chu kì. Ông quan sát thanh qua kính thiên văn từ bên ngoài căn phòng đóng kín. Lí do là hơi ấm của cơ thể ông tạo ra các dòng không khí, và chúng làm thanh dịch chuyển nhiều hơn cả lực hấp dẫn.

::: figure fig:torsion-balance {fig=m1-11-torsion-balance width=1}
Cân xoắn của Cavendish, không theo tỉ lệ. (a) Nhìn từ bên cạnh: sợi dây giữ thanh mang các quả cầu nhỏ $m$; các quả cầu lớn $M$ treo trên một khung quay được quanh cùng trục đó. (b) Nhìn từ trên xuống: mỗi quả cầu lớn hút quả cầu nhỏ ở gần nó với lực $GMm/r^2$. Hai lực này tạo ra một mômen lực làm thanh quay một góc $\theta$, cho đến khi độ xoắn của sợi dây cân bằng mômen đó. Khi chuyển các quả cầu lớn đến các vị trí vẽ nét đứt, thanh quay theo chiều ngược lại.
:::

::: derivation der:cavendish-g (G từ cân xoắn) {lean="none: a model of the measurement, not a theorem"}
Mỗi quả cầu lớn khối lượng $M$ hút quả cầu nhỏ ở gần nó với lực $F = GMm/r^2$, trong đó $r$ là khoảng cách giữa hai tâm. Hai lực vuông góc với thanh, đặt cách sợi dây một khoảng $L/2$, và cùng làm thanh quay theo một chiều. Mômen lực của chúng là $2F \cdot L/2 = GMmL/r^2$. Khi thanh đứng yên, mômen lực này cân bằng với độ xoắn của sợi dây: $\kappa\theta = GMmL/r^2$. Thay $\kappa$ từ @eq:torsion-period với $I = \tfrac12 mL^2$:
$$ \frac{4\pi^2}{T^2}\,\frac{mL^2}{2}\,\theta = \frac{GMmL}{r^2} , $$
rồi giải ra $G$:
$$ G = \frac{2\pi^2 L r^2\,\theta}{M\,T^2} . $$ {#eq:cavendish-g}
:::

Khối lượng $m$ của các quả cầu nhỏ bị triệt tiêu, cũng như khối lượng của một vật rơi bị triệt tiêu khỏi gia tốc của nó. @eq:cavendish-g bỏ qua hai hiệu ứng nhỏ hơn mà Cavendish đã hiệu chỉnh: lực hút của mỗi quả cầu lớn lên quả cầu nhỏ ở đầu xa của thanh, và lực hút của các quả cầu lớn lên thanh và vỏ hộp. @fig:cavendish-far-ball vẽ hiệu ứng thứ nhất theo đúng tỉ lệ.

::: figure fig:cavendish-far-ball {fig=m1-11-cavendish-far-ball width=1 alt="Sơ đồ chiếc cân xoắn nhìn từ trên xuống, đúng tỉ lệ: một thanh dài 1,86 mét với một quả cầu nhỏ ở mỗi đầu. Một quả cầu lớn đặt cách mỗi quả cầu nhỏ 0,225 mét, ở hai phía đối nhau. Một mũi tên tại mỗi quả cầu nhỏ chỉ về quả cầu lớn ở gần, vuông góc với thanh. Một đường nét đứt đi từ quả cầu nhỏ bên trái đến quả cầu lớn ở xa, cách 1,87 mét, hợp với thanh một góc 6,9 độ. Một mũi tên ngắn dọc theo đường đó chỉ lực hút ở xa, 0,014 F."}
Sơ đồ nhìn từ trên xuống của chiếc cân trong @ex:cavendish-twist, đúng tỉ lệ: thanh có $L = \qty{1.86}{m}$, các quả cầu nhỏ đường kính \qty{5}{cm} và các quả cầu lớn đường kính \qty{30}{cm}, và $r = \qty{0.225}{m}$. Mỗi quả cầu lớn hút quả cầu nhỏ ở gần nó với lực $F$ vuông góc với thanh. Nó cũng hút quả cầu nhỏ ở đầu xa, cách một khoảng $d = \qty{1.87}{m}$. Lực hút ở xa này bằng $(r/d)^2F = 0{,}014F$, hợp với thanh một góc $6{,}9^\circ$. Chỉ thành phần vuông góc với thanh của nó, $(r/d)^3F$, tạo ra mômen lực, theo chiều ngược lại. Vì thế lực hút ở xa làm mômen lực nhỏ đi 0,17 phần trăm. Các mũi tên cho hướng, không cho độ lớn.
:::

::: example ex:cavendish-twist (Thanh quay được bao xa)
Lấy các số liệu cỡ chiếc cân của Cavendish: $L = \qty{1.86}{m}$, $r = \qty{0.225}{m}$, $M = \qty{158}{kg}$, và chu kì $T = \qty{420}{s}$, tức 7 phút. Tìm độ lệch $\theta$ mà @eq:cavendish-g dự đoán với $G = \const[3]{G}$, và quãng đường mà một đầu thanh dịch chuyển.

*Lời giải.* Giải @eq:cavendish-g ra $\theta$:
$$ \theta = \frac{G M T^2}{2\pi^2 L r^2} = \qty{1.00e-3}{rad} , $$
khoảng $0{,}06^\circ$. Đầu thanh, cách sợi dây $L/2$, dịch chuyển một đoạn $s = \theta L/2 = \qty{0.93}{mm}$. @fig:cavendish-swing cho thấy thanh chuyển động thế nào với các số liệu này.

*Kiểm tra.* Một dịch chuyển chưa đến một milimét ở đầu một thanh dài gần hai mét là nhỏ, nhưng không khó đọc bằng một thang chia và một kính thiên văn. Chu kì dài làm điều này khả thi: theo @eq:cavendish-g, $\theta$ tăng theo $T^2$, nên một sợi dây mềm hơn cho độ lệch lớn hơn. Cái giá phải trả là thanh cần nhiều phút mới ổn định, và trong thời gian đó các dòng không khí nhỏ hay sự thay đổi nhiệt độ làm nó dịch chuyển.
:::

::: figure fig:cavendish-swing {fig=m1-11-cavendish-swing width=1 alt="Đồ thị góc quay của thanh, tính bằng miliradian, theo thời gian tính bằng phút. Trước thời điểm không, thanh đứng yên ở cộng 1. Tại thời điểm không, các quả cầu lớn được chuyển sang phía bên kia. Sau đó thanh dao động giữa cộng 1 và trừ 3, quanh vị trí cân bằng mới ở trừ 1, với chu kì 7 phút. Các đường nét đứt đánh dấu hai vị trí cân bằng, cách nhau 2 theta."}
Góc quay của thanh theo thời gian, với các số liệu của @ex:cavendish-twist: $\theta = \qty{1.00e-3}{rad}$ và $T = \qty{420}{s}$. Trước $t = 0$, thanh đứng yên ở $+\theta$. Tại $t = 0$, các quả cầu lớn được chuyển sang phía bên kia, và vị trí cân bằng chuyển đến $-\theta$. Thanh dao động quanh vị trí cân bằng mới, giữa $+\theta$ và $-3\theta$. Điểm giữa của các điểm quay đầu cho vị trí cân bằng, và thời gian giữa hai đỉnh liên tiếp cho $T$. Độ biến thiên của vị trí cân bằng là $2\theta$. Hình vẽ bỏ qua sự tắt dần của dao động.
:::

## Khối lượng riêng của Trái Đất

Cavendish không phát biểu kết quả của mình dưới dạng một giá trị của $G$. Ông so sánh lực hút của các quả cầu lớn với lực hút của Trái Đất lên chính các quả cầu nhỏ đó, và tìm được khối lượng riêng của Trái Đất so với nước. Hai cách nói này chỉ là một kết quả. Với một Trái Đất hình cầu có khối lượng riêng trung bình $\rho$, $g_\text{s} = GM_\oplus/R^2$ với $M_\oplus = \tfrac43\pi R^3\rho$, nên
$$ \rho = \frac{3g_\text{s}}{4\pi G R} \qquad\text{and}\qquad G = \frac{3g_\text{s}}{4\pi \rho R} . $$ {#eq:density-earth}

Cavendish đã thực hiện 29 phép đo. @fig:cavendish-29-values trình bày chúng, theo bảng của Stigler [@stigler1977]. Giá trị trung bình của chúng bằng 5,448 lần khối lượng riêng của nước, và độ lệch chuẩn của chúng là 0,22. Vậy độ bất định chuẩn của giá trị trung bình là $0{,}22/\sqrt{29} = 0{,}041$, và kết quả là
$$ \rho = \qty{5448(41)}{kg/m^3} . $$
Cavendish công bố giá trị trung bình là 5,48. Nếu đọc giá trị thứ ba, 4,88, thành 5,88, thì giá trị trung bình của 29 số là 5,48. Vậy giá trị được công bố có một lỗi tính toán nhỏ. Giá trị trung bình của chính các số liệu của ông là 5,448.

::: figure fig:cavendish-29-values {fig=m1-11-cavendish-29-values width=0.9}
Hai mươi chín giá trị khối lượng riêng của Trái Đất, so với nước, mà Cavendish đo được năm 1798, theo đúng thứ tự [@cavendish1798; @stigler1977]. Đường liền nét là giá trị trung bình của chúng, 5,448. Dải tô màu rộng một độ bất định chuẩn của giá trị trung bình, 0,041, về mỗi phía. Đường nét đứt là giá trị ngày nay, 5,513. Sau giá trị thứ sáu, Cavendish đổi sang một sợi dây cứng hơn.
:::

::: example ex:g-from-cavendish (G từ khối lượng riêng của Cavendish)
Tìm $G$ từ khối lượng riêng trung bình $\rho = \qty{5448}{kg/m^3}$ của Cavendish, với $g_\text{s} = \const{g}$ và $R = \const{R_E_mean}$, rồi so sánh với giá trị ngày nay.

*Lời giải.* Theo @eq:density-earth,
$$ G = \frac{3g_\text{s}}{4\pi \rho R} = \qty{6.75e-11}{m^3 kg^-1 s^-2} . $$
Độ bất định tương đối của $\rho$, $0{,}041/5{,}448 = 0{,}75$ phần trăm, cho $G$ cùng độ bất định tương đối đó, $\qty{0.05e-11}{m^3 kg^-1 s^-2}$.

*Kiểm tra.* Giá trị ngày nay là $\const[3]{G}$. Kết quả của Cavendish lớn hơn 1,1 phần trăm, khoảng 1,4 lần độ bất định của nó. Với một phép đo năm 1798, đó là một sự phù hợp tốt. Khối lượng riêng trung bình của Trái Đất ngày nay, tính từ $GM_\oplus$ và thể tích của Trái Đất, là \qty{5513}{kg/m^3}. Con số này gấp đôi khối lượng riêng của đất đá ở bề mặt. Vậy bên trong Trái Đất phải đặc hơn nhiều so với lớp vỏ của nó, như lõi đặc trên @fig:field-inside-earth cho thấy.
:::

29 giá trị này là số liệu của @lab:cavendish.

## G ngày nay

Từ năm 1798 đến nay, nhiều phòng thí nghiệm đã đo $G$, bằng cân xoắn, bằng con lắc, bằng những đòn cân nghiêng và bằng những đám nguyên tử lạnh rơi tự do. Bộ giá trị [CODATA]{.idx} năm 2022 cho
$$ G = \const[full]{G} , $$
với độ bất định chuẩn tương đối 2,2 phần trên $10^5$ [@mohr2025]. Khối lượng của electron và của proton được biết với độ bất định khoảng 3 phần trên $10^{10}$, chính xác hơn trên mười nghìn lần. Ba điều làm cho $G$ khó đo.

- Lực rất nhỏ. Giữa các vật đặt trên bàn, lực hút chỉ cỡ $10^{-9}$ trọng lượng của chúng. Vì thế những lực nhỏ do dòng không khí, điện tích, nam châm và sự thay đổi nhiệt độ có thể sánh với nó.
- Không gì che chắn được lực hấp dẫn. Mọi khối lượng gần chiếc cân, từ các bức tường, người làm thí nghiệm đến nước trong lòng đất, cũng hút các quả cầu. Người làm thí nghiệm phải tính hoặc triệt tiêu tất cả các lực hút này.
- Một sợi dây thật không phải là một lò xo lí tưởng. Hằng số xoắn của nó thay đổi một chút theo tốc độ xoắn, nên $\kappa$ tìm từ chu kì không đúng hẳn bằng $\kappa$ của một độ lệch chậm.

Ngay cả những thí nghiệm tốt nhất trong vài thập kỉ gần đây cũng cho kết quả khác nhau nhiều hơn độ bất định mà chúng công bố. Vì thế CODATA tăng độ bất định của các phép đo trước khi lấy trung bình [@mohr2025]. Vậy độ bất định của $G$ không do một thí nghiệm riêng lẻ nào quyết định. Nó phản ánh sự bất đồng giữa các thí nghiệm.

::: check chk:cavendish
1. Hai cân xoắn giống hệt nhau, chỉ khác là sợi dây của cân thứ hai có $\kappa$ lớn gấp bốn. Chu kì và độ lệch của chúng so với nhau thế nào?
2. Vì sao khối lượng $m$ của các quả cầu nhỏ không có mặt trong @eq:cavendish-g?
3. Khối lượng riêng trung bình của Trái Đất là \qty{5.5e3}{kg/m^3}, còn đất đá ở bề mặt có khoảng \qty{2.7e3}{kg/m^3}. Điều này cho bạn biết gì về bên trong Trái Đất?
4. Nếu $G$ lớn hơn 1 phần trăm so với ta nghĩ, thì đại lượng nào sau đây thay đổi: $g$ đo được, giá trị $GM_\oplus$ từ vệ tinh, giá trị $M_\oplus$?
:::
