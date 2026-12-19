---
title: Lời giải
source: content/M1-mechanics/13-accelerated-frames/solutions.md
source_hash: "6af9a52c"
translator: agent:m1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:linear-acceleration
1. Ô tô tăng tốc với $A = (27{,}8\ \mathrm{m/s})/(8{,}0\ \mathrm{s}) = 3{,}47\ \mathrm{m/s^2}$. Trong hệ quy chiếu gắn với ô tô, lực quán tính $-m\mathbf{A}$ hướng về phía sau, nên cặp xúc xắc treo nghiêng về phía sau, một góc $\arctan(A/g) = 19{,}5^\circ$ so với phương thẳng đứng.
2. (a) Có: tàu chuyển động với vận tốc không đổi, nên hệ quy chiếu của nó là quán tính. (b) Không: thang máy có gia tốc. (c) Không: vận tốc của ô tô đổi hướng, nên ô tô có gia tốc hướng về tâm khúc cua.
3. Điện thoại chuyển động cùng ô tô, nên $\mathbf{a}$ bằng $4{,}0\ \mathrm{m/s^2}$ hướng về phía sau. Theo @eq:accelerometer, số chỉ là $\mathbf{a} - \mathbf{g}$: $4{,}0\ \mathrm{m/s^2}$ về phía sau và $9{,}81\ \mathrm{m/s^2}$ hướng lên. Độ lớn của nó là $10{,}6\ \mathrm{m/s^2}$, hợp với phương thẳng đứng góc $22{,}2^\circ$, hướng lên và về phía sau.
4. Số không, theo cả ba phương. Khi ở trên không, điện thoại rơi tự do, nên $\mathbf{a} = \mathbf{g}$ và $\mathbf{a} - \mathbf{g} = 0$. Lực cản của không khí nhỏ ở những tốc độ này.
:::

::: answer chk:equivalence-principle
1. Với các vật rơi trong một khoang nhỏ thì không: mọi vật rơi với cùng gia tốc $g$ trong cả hai trường hợp. Sau một thời gian dài, trong một khoang lớn thì có: trên Trái Đất, trọng lực hướng về tâm Trái Đất, nên hai quả bóng thả rơi cách xa nhau sẽ từ từ tiến lại gần nhau, còn trong tên lửa thì không. Đây là một hiệu ứng thủy triều, và nguyên lí tương đương chỉ đúng trong một vùng nhỏ.
2. Không. Kết quả nằm trong một độ lệch chuẩn quanh số không. Ở mức khoảng 95 phần trăm, $\eta$ nằm giữa $2 - 2 \times 3 = -4$ và $2 + 2 \times 3 = 8$ theo đơn vị $10^{-13}$, nên $|\eta| < 8 \times 10^{-13}$.
3. Hai quả bóng rơi trong cùng một thời gian, và hiệu các gia tốc của chúng là $\eta g$. Vậy hiệu các quãng đường bằng $\eta$ nhân với độ cao rơi: $10^{-3} \times 50\ \mathrm{m} = 5\ \mathrm{cm}$.
4. Trên Trái Đất, ngọn lửa dài vì khí nóng nhẹ hơn không khí xung quanh và bốc lên. Khi rơi tự do, trọng lực hiệu dụng trong hộp bằng không. Không còn phía trên, khí nóng không bốc lên, và ngọn lửa lan ra như nhau theo mọi hướng.
:::

::: answer chk:tides
1. Gia tốc thủy triều hướng ra xa tâm Trái Đất cả ở phía hướng về Mặt Trăng lẫn ở phía bên kia (@fig:tidal-field). Vì vậy biển có hai chỗ phồng, và một điểm trên Trái Đất đi qua dưới cả hai trong mỗi ngày Mặt Trăng.
2. Theo @eq:tidal-acceleration, $a = 2GMR/d^3 = 5{,}87 \times 10^{-9}\ \mathrm{m/s^2}$. Giá trị này nhỏ hơn khoảng 190 lần so với gia tốc thủy triều của Mặt Trăng tại Trái Đất, $1{,}10 \times 10^{-6}\ \mathrm{m/s^2}$.
3. Gia tốc thủy triều tỉ lệ với $1/d^3$, nên nó lớn hơn $(1/0{,}94)^3 = 1{,}20$ lần: khoảng 20 phần trăm.
4. Nước lớn đến sau mỗi 12,42 h, nên lần nước lớn thứ hai sau đó đến muộn hơn 24,84 h, vào khoảng 10:50 ngày hôm sau.
:::

::: answer chk:rotating-frames
1. Sang bên phải của nó, nhìn từ trên xuống: ngược chiều quay. Lực $-2m\boldsymbol{\Omega} \times \mathbf{v}'$ vuông góc với $\mathbf{v}'$, và với $\boldsymbol{\Omega}$ hướng lên và $\mathbf{v}'$ hướng ra ngoài, nó hướng theo chiều kim đồng hồ.
2. Khi quay đều, chỉ có lực quán tính li tâm, vì $\mathbf{v}' = 0$ và $\dot{\boldsymbol{\Omega}} = 0$. Khi bàn xoay quay nhanh dần, còn có thêm lực Euler $-m\dot{\boldsymbol{\Omega}} \times \mathbf{r}$, ngược chiều quay.
3. $\Omega = 1200 \times 2\pi/(60\ \mathrm{s}) = 125{,}7\ \mathrm{rad/s}$, nên $\Omega^2\rho = 3948\ \mathrm{m/s^2}$, gấp 402 lần $g$.
4. Công suất của lực Coriolis trong hệ quy chiếu quay là $(-2m\boldsymbol{\Omega} \times \mathbf{v}') \cdot \mathbf{v}'$. Một tích có hướng vuông góc với cả hai vectơ của nó, nên tích này bằng không, và lực không sinh công.
:::

## Bài tập

::: answer exr:car-curve
(a) $4{,}5\ \mathrm{m/s^2}$, hướng về tâm khúc cua, sang trái. (b) $\theta = 24{,}6^\circ$, ra phía ngoài, sang phải. (c) 1,10.
:::

::: solution exr:car-curve
(a) Ô tô chuyển động tròn với tốc độ không đổi, nên $a = v^2/r = (15\ \mathrm{m/s})^2/(50\ \mathrm{m}) = 4{,}5\ \mathrm{m/s^2}$, hướng về tâm. (b) Trong hệ quy chiếu gắn với ô tô, lực quán tính $-m\mathbf{A}$ hướng ra xa tâm. Món đồ chơi treo đứng yên dọc theo $\mathbf{g} - \mathbf{A}$, nên theo @eq:bus-tilt, $\tan\theta = A/g = 4{,}5/9{,}81$ và $\theta = 24{,}6^\circ$, sang phải. (c) Lực căng cân bằng với $m(\mathbf{g} - \mathbf{A})$, có độ lớn $m\sqrt{g^2 + A^2}$. Tỉ số là $\sqrt{9{,}81^2 + 4{,}5^2}/9{,}81 = 1{,}10$.
:::

::: answer exr:lift-scale-reading
(a) $0{,}981\ \mathrm{m/s^2}$, hướng xuống. (b) Thang máy đi xuống và nhanh dần, hoặc đi lên và chậm dần. (c) Số không.
:::

::: solution exr:lift-scale-reading
(a) Cân chỉ $F_N/g$, nên $F_N = 63{,}0\ \mathrm{kg} \times g$. Theo @eq:lift-scale, $F_N = m(g + A_y)$ với $A_y$ hướng lên. Vậy $A_y = g(63{,}0/70{,}0 - 1) = -0{,}981\ \mathrm{m/s^2}$: gia tốc bằng $0{,}981\ \mathrm{m/s^2}$ hướng xuống, một phần mười của $g$. (b) Gia tốc hướng xuống. Thang máy có thể đi xuống ngày càng nhanh, hoặc đi lên ngày càng chậm. Cân không phân biệt được hai trường hợp này, và cũng không phân biệt được chúng với một thang máy đứng yên trên một hành tinh có trọng lực $0{,}9g$. (c) Khi rơi tự do, $A_y = -g$ và $F_N = 0$: cân chỉ số không.
:::

::: answer exr:car-accelerometer
$10{,}0\ \mathrm{m/s^2}$, hợp với phương thẳng đứng góc $11{,}5^\circ$. Số chỉ nghiêng về phía trước: hướng lên và về phía đầu xe.
:::

::: solution exr:car-accelerometer
Điện thoại chuyển động cùng ô tô, nên $\mathbf{a}$ bằng $2{,}0\ \mathrm{m/s^2}$ hướng về phía trước. Theo @eq:accelerometer, số chỉ là $\mathbf{a} - \mathbf{g}$. Nó có $2{,}0\ \mathrm{m/s^2}$ về phía trước và $9{,}81\ \mathrm{m/s^2}$ hướng lên. Độ lớn của nó là $\sqrt{2{,}0^2 + 9{,}81^2} = 10{,}01\ \mathrm{m/s^2}$, và góc của nó với phương thẳng đứng là $\arctan(2{,}0/9{,}81) = 11{,}5^\circ$, về phía đầu xe. Số chỉ ngược hướng với trọng lực hiệu dụng $\mathbf{g} - \mathbf{a}$ trong xe, vốn nghiêng về phía sau và ép bạn vào ghế.
:::

::: answer exr:strap-period
(a) đến (c) Xem lời giải. (d) $1{,}34\ \mathrm{s}$ trong xe buýt đang phanh, so với $1{,}42\ \mathrm{s}$ khi đứng yên.
:::

::: solution exr:strap-period
(a) Đặt trục $x$ hướng về phía trước và trục $y$ hướng lên, với điểm treo ở gốc tọa độ. Vật nặng ở $L(\sin\varphi, -\cos\varphi)$. Trong hệ quy chiếu gắn với xe buýt, có ba lực tác dụng lên nó: trọng lực $(0, -mg)$, lực quán tính $(mA, 0)$ hướng về phía trước, và lực căng dọc theo dây. Vật chuyển động trên một đường tròn, và hướng tăng của $\varphi$ là $(\cos\varphi, \sin\varphi)$. Lực căng không có thành phần theo hướng này. Vậy $mL\ddot\varphi = mA\cos\varphi - mg\sin\varphi$, cho ta phương trình cần tìm. (b) Khi đứng yên, $\ddot\varphi = 0$, nên $g\sin\varphi_0 = A\cos\varphi_0$ và $\tan\varphi_0 = A/g$. Đây là @eq:bus-tilt. (c) Với $\epsilon$ nhỏ, $\sin(\varphi_0 + \epsilon) = \sin\varphi_0 + \epsilon\cos\varphi_0$ và $\cos(\varphi_0 + \epsilon) = \cos\varphi_0 - \epsilon\sin\varphi_0$. Dùng (b), vế phải trở thành $-\epsilon(g\cos\varphi_0 + A\sin\varphi_0)$. Ở đây $\cos\varphi_0 = g/\sqrt{g^2 + A^2}$ và $\sin\varphi_0 = A/\sqrt{g^2 + A^2}$, nên $g\cos\varphi_0 + A\sin\varphi_0 = \sqrt{g^2 + A^2}$. Phương trình $L\ddot\epsilon = -\sqrt{g^2 + A^2}\,\epsilon$ là phương trình của một con lắc trong trọng lực $\sqrt{g^2 + A^2}$ (Chương 6). (d) $\sqrt{9{,}81^2 + 5{,}0^2} = 11{,}01\ \mathrm{m/s^2}$, nên $T = 2\pi\sqrt{0{,}50/11{,}01} = 1{,}34\ \mathrm{s}$. Khi đứng yên, $T = 2\pi\sqrt{0{,}50/9{,}81} = 1{,}42\ \mathrm{s}$. Quai treo dao động nhanh hơn trong xe buýt đang phanh.
:::

::: answer exr:helium-balloon
Quả bóng bay chuyển động về phía trước. Sợi dây nghiêng về phía trước một góc $17{,}0^\circ$ so với phương thẳng đứng.
:::

::: solution exr:helium-balloon
Trong hệ quy chiếu gắn với ô tô, trọng lực hiệu dụng là $\mathbf{g} - \mathbf{A}$. Nó hướng xuống và về phía sau, nên quả bóng lăn về phía sau. Theo nguyên lí tương đương, mọi thứ trong xe, kể cả không khí, hoạt động như trong một trường hấp dẫn đều theo hướng này. Không khí đặc hơn ở phía sau, như không khí đặc hơn ở gần mặt đất dưới trọng lực bình thường. Một quả bóng nhẹ hơn không khí bay lên ngược hướng trọng lực hiệu dụng: lên trên và về phía trước. Sợi dây nằm dọc theo $\mathbf{g} - \mathbf{A}$, nên nó nghiêng về phía trước một góc $\arctan(3{,}0/9{,}81) = 17{,}0^\circ$. Quả bóng lăn và quả bóng bay chuyển động theo hai hướng ngược nhau vì quả bóng bay nhẹ hơn lượng không khí mà nó chiếm chỗ.
:::

::: answer exr:light-in-a-box
(a) Khoảng $5 \times 10^{-16}\ \mathrm{m}$. (b) Độ rơi nhỏ hơn kích thước của một proton, và không chùm sáng nào có thể được ngắm hay đo chính xác đến thế.
:::

::: solution exr:light-in-a-box
(a) Ánh sáng đi qua hộp trong thời gian $t = 3\ \mathrm{m}/c = 1{,}0 \times 10^{-8}\ \mathrm{s}$. Trong thời gian đó hộp tăng tốc, nên trong hệ quy chiếu của hộp, tia sáng rơi xuống $\tfrac12 g t^2 = \tfrac12 \times 9{,}81 \times (1{,}0 \times 10^{-8})^2\ \mathrm{m} \sim 5 \times 10^{-16}\ \mathrm{m}$. (b) Độ rơi này bằng khoảng một nửa kích thước của một proton. Bước sóng của ánh sáng nhìn thấy lớn hơn $10^9$ lần, và một chùm sáng loe ra nhiều hơn thế trên quãng 3 m. Ánh sáng phải đi rất xa mới rơi được một khoảng đo được. Gần Mặt Trời nó bị lệch $1{,}75''$, gấp đôi ước lượng Newton, và điều này đã được đo năm 1919 (Tập R2).
:::

::: answer exr:moon-overhead
(a) Khoảng $1 \times 10^{-7}$ trọng lượng, nhỏ hơn. (b) Khoảng 8 mg. (c) Số chỉ lại nhỏ hơn, cùng một lượng.
:::

::: solution exr:moon-overhead
(a) Ngay dưới Mặt Trăng, gia tốc thủy triều hướng lên, ra xa tâm Trái Đất, và độ lớn của nó là $a_M = 1{,}10 \times 10^{-6}\ \mathrm{m/s^2}$. Trọng lượng mà cân cảm nhận giảm đi một phần $a_M/g = 1{,}1 \times 10^{-7}$. (b) $70\ \mathrm{kg} \times 1{,}1 \times 10^{-7} \sim 8 \times 10^{-6}\ \mathrm{kg}$, khoảng 8 mg, bằng khối lượng một hạt cát nhỏ. (c) Ở phía bên kia, gia tốc thủy triều cũng hướng ra xa tâm Trái Đất (@fig:tidal-field), nên số chỉ giảm cùng một lượng. Khi Mặt Trăng ở đường chân trời, gia tốc thủy triều hướng xuống, với độ lớn bằng một nửa, và số chỉ tăng khoảng 4 mg.
:::

::: answer exr:black-hole
(a) $5{,}31 \times 10^3\ \mathrm{m/s^2}$, tức 541 $g$. (b) 8150 km. (c) 29,5 km. (d) Khoảng $1 \times 10^{-3}\ \mathrm{m/s^2}$.
:::

::: solution exr:black-hole
(a) $GM = 10 \times 1{,}327 \times 10^{20} = 1{,}327 \times 10^{21}\ \mathrm{m^3/s^2}$. Dọc theo đường nối tới lỗ đen, @eq:tidal-acceleration cho hiệu $2GML/r^3 = 2 \times 1{,}327 \times 10^{21} \times 2{,}0/(10^6)^3 = 5{,}31 \times 10^3\ \mathrm{m/s^2}$, gấp 541 lần $g$. Cơ thể bị kéo giãn theo chiều dài. Không cơ thể người nào chịu được điều này. (b) Cho $2GML/r^3 = g$: $r = (2GML/g)^{1/3} = (5{,}41 \times 10^{20}\ \mathrm{m^3})^{1/3} = 8{,}15 \times 10^6\ \mathrm{m}$, tức 8150 km. (c) $r_s = 2GM/c^2 = 2{,}654 \times 10^{21}/(8{,}988 \times 10^{16})\ \mathrm{m} = 2{,}95 \times 10^4\ \mathrm{m}$, tức 29,5 km. Thủy triều chết người bắt đầu từ rất xa bên ngoài chân trời. (d) Lúc này $GM = 5{,}31 \times 10^{26}\ \mathrm{m^3/s^2}$ và $r_s = 1{,}18 \times 10^{10}\ \mathrm{m}$. Hiệu gia tốc là $2GML/r_s^3 = 1{,}3 \times 10^{-3}\ \mathrm{m/s^2}$. Vì $r_s$ tỉ lệ với $M$, thủy triều tại chân trời tỉ lệ với $1/M^2$. Một nhà du hành có thể vượt qua chân trời của một lỗ đen hàng triệu lần khối lượng Mặt Trời mà không cảm thấy gì.
:::

::: answer exr:boston-tide-data
(a) 3,04 m lúc triều cường và 2,28 m lúc triều kém. Độ lớn triều đo được vượt ra ngoài cả hai, lên tới 3,72 m và xuống tới 2,16 m. (b) Tới 0,88 m, đủ cho 0,63 m. (c) Thủy triều cân bằng cho các chu kì nhưng không cho độ cao.
:::

::: solution exr:boston-tide-data
(a) Lúc triều cường, hai lần nước lớn trùng nhau, và độ lớn triều là $2(1{,}33 + 0{,}19) = 3{,}04\ \mathrm{m}$. Lúc triều kém, nước lớn của thành phần này rơi vào nước ròng của thành phần kia, và độ lớn triều là $2(1{,}33 - 0{,}19) = 2{,}28\ \mathrm{m}$. Độ lớn triều lớn nhất đo được, 3,72 m, cao hơn giá trị thứ nhất 0,68 m, và độ lớn triều nhỏ nhất, 2,16 m, thấp hơn giá trị thứ hai 0,12 m. Vậy M2 và S2 không giải thích được các giá trị cực trị. (b) N2 cộng vào M2 khi Mặt Trăng ở gần điểm gần nhất của quỹ đạo và trừ bớt khi nó ở gần điểm xa nhất. Nó làm độ lớn triều thay đổi tới $\pm 2 \times 0{,}22\ \mathrm{m}$, nên hai lần thủy triều ở cùng một pha Mặt Trăng có thể chênh nhau tới $4 \times 0{,}22 = 0{,}88\ \mathrm{m}$. Con số này lớn hơn 0,63 m đo được. Các chu kì ngày K1 và O1 và thời tiết cũng làm thay đổi độ lớn triều của mỗi ngày. (c) Trong bản ghi, S2 bằng $0{,}19/1{,}33 = 0{,}14$ của M2, nhỏ hơn ba lần so với 0,46 của thủy triều cân bằng. Lực của Mặt Trời và của Mặt Trăng có cùng dạng, nên sự khác biệt đến từ cách đại dương đáp ứng với mỗi chu kì. Thủy triều cân bằng cho các chu kì và độ lớn tương đối của các lực. Nó không cho độ cao của thủy triều ở một cảng.
:::

::: answer exr:equilibrium-tide
(b) $h = \dfrac{GMR^2}{2gd^3}(3\cos^2\theta - 1) + \text{const}$. (c) Hằng số bằng không, cho ta @eq:equilibrium-tide. (d) $H = 0{,}358\ \mathrm{m}$ cho Mặt Trăng và $0{,}165\ \mathrm{m}$ cho Mặt Trời.
:::

::: hint exr:equilibrium-tide
(a) Viết $U$ với $\mathbf{r} = (x, y, z)$ và $\hat{\mathbf{d}} = (1, 0, 0)$, rồi lấy ba đạo hàm riêng. (b) Trên mặt biển, tại $r = R$, tổng $gh + U$ như nhau tại mọi điểm. (c) Giá trị trung bình của $\cos^2\theta$ trên mặt cầu là $1/3$. (d) Viết $g = GM_E/R^2$ trong kết quả của (b).
:::

::: answer exr:merry-go-round-aim
(a) $\beta = 38{,}2^\circ$, phía trước người bạn, theo chiều quay. (b) Quả bóng rời tay theo góc $\beta$ ở bên trái đường nối tới người bạn, và lực Coriolis uốn nó sang phải, tới đúng người bạn. (c) $\beta = 19{,}1^\circ$.
:::

::: solution exr:merry-go-round-aim
(a) Trong hệ quy chiếu mặt đất, quả bóng chuyển động thẳng với tốc độ 3,0 m/s và tới mép sau $t = R/v = 0{,}667\ \mathrm{s}$, như trong @ex:merry-go-round-throw. Người bạn phải ở đúng điểm quả bóng tới. Trong thời gian đó, người bạn đi quanh mép một góc $\Omega t = 0{,}667\ \mathrm{rad} = 38{,}2^\circ$, ngược chiều kim đồng hồ. Vậy em bé nhắm trước người bạn $38{,}2^\circ$, theo chiều quay. (b) Em bé ở trên trục, nên trong hệ quy chiếu quay, quả bóng rời tay với cùng vận tốc đó, lệch $38{,}2^\circ$ sang bên trái đường nối tới người bạn. Lực Coriolis đẩy nó sang bên phải hướng chuyển động, và đường đi cong lại tới người bạn. (c) $t = 2{,}0/6{,}0\ \mathrm{s} = 0{,}333\ \mathrm{s}$, nên $\beta = 0{,}333\ \mathrm{rad} = 19{,}1^\circ$. Một cú ném nhanh hơn bay trong không khí ít thời gian hơn và cần nhắm lệch ít hơn.
:::

::: answer exr:rotating-axes-2d
Xem lời giải.
:::

::: solution exr:rotating-axes-2d
Viết $C = \cos\Omega t$ và $S = \sin\Omega t$, nên $\dot C = -\Omega S$ và $\dot S = \Omega C$. Các đạo hàm bậc nhất là
$$ \dot x = (\dot x' - \Omega y')C - (\dot y' + \Omega x')S, \qquad \dot y = (\dot x' - \Omega y')S + (\dot y' + \Omega x')C. $$
Lấy đạo hàm lần nữa. Các phần chứa $C$ và $S$ gom lại thành
$$ \ddot x = (\ddot x' - 2\Omega\dot y' - \Omega^2 x')C - (\ddot y' + 2\Omega\dot x' - \Omega^2 y')S, $$
$$ \ddot y = (\ddot x' - 2\Omega\dot y' - \Omega^2 x')S + (\ddot y' + 2\Omega\dot x' - \Omega^2 y')C. $$
Các thành phần của lực theo cùng quy tắc: $F_x = F'_x C - F'_y S$ và $F_y = F'_x S + F'_y C$. Vậy $m\ddot x = F_x$ và $m\ddot y = F_y$ đúng khi và chỉ khi $m(\ddot x' - 2\Omega\dot y' - \Omega^2 x') = F'_x$ và $m(\ddot y' + 2\Omega\dot x' - \Omega^2 y') = F'_y$, chính là hai phương trình cần tìm. Với $\boldsymbol{\Omega} = \Omega\,\mathbf{e}_z$, $\boldsymbol{\Omega} \times \mathbf{v}' = \Omega(-\dot y', \dot x', 0)$ và $\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}) = -\Omega^2(x', y', 0)$. Khi đó @eq:rotating-newton, với $\dot{\boldsymbol{\Omega}} = 0$, có các thành phần $m\ddot x' = F'_x + 2m\Omega\dot y' + m\Omega^2 x'$ và $m\ddot y' = F'_y - 2m\Omega\dot x' + m\Omega^2 y'$, cũng là hai phương trình đó.
:::

::: answer exr:space-station
(a) $\Omega = 0{,}313\ \mathrm{rad/s}$, 2,99 vòng mỗi phút, với chu kì 20,1 s. (b) 1,8 phần trăm. (c) 1,065 khi đi theo chiều quay và 0,937 khi đi ngược chiều. Lực Coriolis gây ra phần lớn sự thay đổi.
:::

::: solution exr:space-station
(a) Một người đứng yên trên sàn cảm thấy lực quán tính li tâm $m\Omega^2 r$, nên $\Omega^2 r = g$ và $\Omega = \sqrt{9{,}81/100}\ \mathrm{rad/s} = 0{,}313\ \mathrm{rad/s}$. Chu kì là $2\pi/\Omega = 20{,}1\ \mathrm{s}$, và tốc độ quay là $60/20{,}1 = 2{,}99$ vòng mỗi phút. (b) Lực quán tính li tâm trên một đơn vị khối lượng, $\Omega^2\rho$, tỉ lệ với khoảng cách tới trục. Đầu ở 98,2 m, nên nhỏ hơn $1{,}8/100$, tức 1,8 phần trăm. (c) Sàn chuyển động với tốc độ $\Omega r = 31{,}3\ \mathrm{m/s}$ trong hệ quy chiếu của các ngôi sao. Khi đi theo chiều quay, người đó chuyển động với tốc độ 32,3 m/s trên đường tròn, nên sàn phải đẩy với lực $m(32{,}3)^2/(100\ \mathrm{m}) = 1{,}065\,mg$. Khi đi ngược chiều quay, tốc độ là 30,3 m/s, và lực đẩy là $0{,}937\,mg$. Trong hệ quy chiếu của trạm, lực Coriolis $2m\Omega v'$ hướng ra ngoài khi đi theo chiều quay và hướng vào trong khi đi ngược chiều. Nó bằng $2 \times 0{,}313 \times 1{,}0/9{,}81 = 0{,}064$ trọng lượng. Phần còn lại, $v'^2/(rg) = 0{,}001$, đến từ chuyển động trên sàn cong. Một trạm nhỏ có $\Omega$ lớn, và những thay đổi này là một lí do để làm trạm lớn.
:::

::: answer exr:euler-turntable
(a) Lực Euler, dọc theo đường tròn và ngược chiều quay, và lực quán tính li tâm, hướng ra ngoài. (b) $\Omega = 5{,}42\ \mathrm{rad/s}$ tại $t = 2{,}71\ \mathrm{s}$. (c) Về phía trước, dọc theo đường tròn theo chiều quay.
:::

::: hint exr:euler-turntable
(a) Dùng @def:rotating-inertial-forces với $\mathbf{v}' = 0$, vì đồng xu đứng yên trên bàn xoay trước khi trượt. (b) Lực Euler trên một đơn vị khối lượng, $\dot\Omega r$, không đổi, còn lực quán tính li tâm trên một đơn vị khối lượng, $\Omega^2 r$, tăng dần. Chúng vuông góc với nhau, nên ma sát phải cân bằng với tổng của chúng, có độ lớn $r\sqrt{\dot\Omega^2 + \Omega^4}$. Đồng xu trượt khi tổng này đạt $\mu g$. (c) Lúc bắt đầu, $\Omega = 0$.
:::
