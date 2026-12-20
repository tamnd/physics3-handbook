---
title: Lời giải
source: content/M1-mechanics/13-accelerated-frames/solutions.md
source_hash: "5652753a"
translator: agent:m1ch13
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:linear-acceleration
1. Ô tô tăng tốc với $A = (27{,}8\ \mathrm{m/s})/(8{,}0\ \mathrm{s}) = 3{,}47\ \mathrm{m/s^2}$. Trong hệ quy chiếu gắn với ô tô, lực quán tính $-m\mathbf{A}$ hướng về phía sau, nên cặp xúc xắc treo nghiêng về phía sau, một góc $\arctan(A/g) = 19{,}5^\circ$ so với phương thẳng đứng.
2. (a) Có: tàu chuyển động với vận tốc không đổi, nên hệ quy chiếu của nó là quán tính. (b) Không: thang máy có gia tốc. (c) Không: vận tốc của ô tô đổi hướng, nên ô tô có gia tốc hướng về tâm khúc cua.
3. Điện thoại chuyển động cùng ô tô, nên $\mathbf{a}$ bằng $4{,}0\ \mathrm{m/s^2}$ hướng về phía sau. Theo @eq:accelerometer, số chỉ là $\mathbf{a} - \mathbf{g}$: $\qty{4.0}{m/s^2}$ về phía sau và $g = \const{g}$ hướng lên. Độ lớn của nó là $10{,}6\ \mathrm{m/s^2}$, hợp với phương thẳng đứng góc $22{,}2^\circ$, hướng lên và về phía sau.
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

::: answer chk:centrifugal-force
1. Ở xích đạo và ở hai cực. Theo @eq:plumb-deviation, độ nghiêng tỉ lệ với $\sin 2\lambda$, bằng không khi $\lambda = 0$ và $\lambda = 90^\circ$. Ở xích đạo, lực quán tính li tâm hướng thẳng lên, còn ở hai cực nó bằng không.
2. Hai vòng một giây là $\Omega = 4\pi\ \mathrm{rad/s} = 12{,}57\ \mathrm{rad/s}$. Theo @eq:paraboloid, $z = \Omega^2\rho^2/2g = (\qty{12.57}{rad/s})^2(\qty{0.10}{m})^2/(2 \times \const{g}) = \qty{8.0}{cm}$.
3. Gia tốc li tâm tăng theo $\Omega^2$, nên nó sẽ lớn gấp 4 lần: $4 \times \qty{0.0339}{m/s^2} = \qty{0.136}{m/s^2}$.
4. Trục của mặt paraboloid của @eq:paraboloid nằm dọc theo $\mathbf{g}$, vì mặt chất lỏng vuông góc với tổng của trọng lực và lực quán tính li tâm. Chất lỏng không có hình dạng riêng, nên một cái đĩa nghiêng chỉ làm nó tràn ra. Gương chỉ có thể nhìn thẳng lên trên.
:::

::: answer chk:coriolis-force
1. Sang bên phải của chuyển động, tức là về phía tây. Theo @eq:coriolis-local, độ lớn là $2\Omega v'\sin\lambda = 2 \times 7{,}292 \times 10^{-5} \times 40 \times 0{,}5\ \mathrm{m/s^2} = 2{,}92 \times 10^{-3}\ \mathrm{m/s^2}$. Đường ray phía tây đẩy đoàn tàu trở lại về phía đông.
2. Ngay bên dưới điểm thả. Ở cực, $\cos\lambda = 0$, nên @eq:eastward-deflection không cho độ lệch nào: vận tốc rơi song song với $\boldsymbol{\Omega}$, và $\boldsymbol{\Omega} \times \mathbf{v}' = 0$.
3. Theo chiều kim đồng hồ, nhìn từ trên xuống. Ở nửa nam của Trái Đất, lực Coriolis làm không khí rẽ sang bên trái của chuyển động, nên không khí chảy về phía một vùng áp thấp sẽ đi vòng quanh nó theo chiều kim đồng hồ.
4. Ở xích đạo, $\sin\lambda = 0$. Trục của Trái Đất ở đó nằm ngang, và theo @eq:coriolis-local, thành phần nằm ngang của lực Coriolis lên một dao động nằm ngang bằng không. Vậy không có gì làm mặt phẳng dao động quay trong hệ quy chiếu của mặt đất.
:::

::: answer chk:limits
1. $\gamma = 1{,}01$ cho $v/c = \sqrt{1 - 1/1{,}01^2} = 0{,}140$, nên $v = 0{,}140c = 4{,}2 \times 10^7\ \mathrm{m/s}$.
2. $7 \times 38{,}5\ \mu\mathrm{s} = 270\ \mu\mathrm{s}$. Trong thời gian đó, ánh sáng đi được $\const{c} \times \qty{270}{µs} = \qty{81}{km}$.
3. $36\,525/87{,}969 = 415{,}2$ vòng. Góc quay là $415{,}2 \times 5{,}02 \times 10^{-7}\ \mathrm{rad} = 2{,}08 \times 10^{-4}\ \mathrm{rad}$, và một radian bằng $206\,265$ giây cung, nên góc đó là 43,0 giây cung mỗi thế kỉ.
4. $h/(mv) = \const{h}/(\qty{1e-15}{kg} \times \qty{1e-3}{m/s}) = 6{,}6 \times 10^{-16}\ \mathrm{m}$, nhỏ hơn một proton. Hạt bụi lớn hơn bước sóng của nó rất nhiều, nên cơ học Newton đúng với nó.
:::

## Bài tập

::: answer exr:car-curve
(a) $4{,}5\ \mathrm{m/s^2}$, hướng về tâm khúc cua, sang trái. (b) $\theta = 24{,}6^\circ$, ra phía ngoài, sang phải. (c) 1,10.
:::

::: solution exr:car-curve
(a) Ô tô chuyển động tròn với tốc độ không đổi, nên $a = v^2/r = (15\ \mathrm{m/s})^2/(50\ \mathrm{m}) = 4{,}5\ \mathrm{m/s^2}$, hướng về tâm. (b) Trong hệ quy chiếu gắn với ô tô, lực quán tính $-m\mathbf{A}$ hướng ra xa tâm. Món đồ chơi treo đứng yên dọc theo $\mathbf{g} - \mathbf{A}$, nên theo @eq:bus-tilt, $\tan\theta = A/g = \qty{4.5}{m/s^2}/\const{g}$ và $\theta = 24{,}6^\circ$, sang phải. (c) Lực căng cân bằng với $m(\mathbf{g} - \mathbf{A})$, có độ lớn $m\sqrt{g^2 + A^2}$. Tỉ số là $\sqrt{g^2 + A^2}/g = \sqrt{1 + (A/g)^2} = 1{,}10$.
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
Điện thoại chuyển động cùng ô tô, nên $\mathbf{a}$ bằng $2{,}0\ \mathrm{m/s^2}$ hướng về phía trước. Theo @eq:accelerometer, số chỉ là $\mathbf{a} - \mathbf{g}$. Nó có $\qty{2.0}{m/s^2}$ về phía trước và $g = \const{g}$ hướng lên. Độ lớn của nó là $\sqrt{(\qty{2.0}{m/s^2})^2 + g^2} = \qty{10.01}{m/s^2}$, và góc của nó với phương thẳng đứng là $\arctan(\qty{2.0}{m/s^2}/\const{g}) = 11{,}5^\circ$, về phía đầu xe. Số chỉ ngược hướng với trọng lực hiệu dụng $\mathbf{g} - \mathbf{a}$ trong xe, vốn nghiêng về phía sau và ép bạn vào ghế.
:::

::: answer exr:strap-period
(a) đến (c) Xem lời giải. (d) $1{,}34\ \mathrm{s}$ trong xe buýt đang phanh, so với $1{,}42\ \mathrm{s}$ khi đứng yên.
:::

::: solution exr:strap-period
(a) Đặt trục $x$ hướng về phía trước và trục $y$ hướng lên, với điểm treo ở gốc tọa độ. Vật nặng ở $L(\sin\varphi, -\cos\varphi)$. Trong hệ quy chiếu gắn với xe buýt, có ba lực tác dụng lên nó: trọng lực $(0, -mg)$, lực quán tính $(mA, 0)$ hướng về phía trước, và lực căng dọc theo dây. Vật chuyển động trên một đường tròn, và hướng tăng của $\varphi$ là $(\cos\varphi, \sin\varphi)$. Lực căng không có thành phần theo hướng này. Vậy $mL\ddot\varphi = mA\cos\varphi - mg\sin\varphi$, cho ta phương trình cần tìm. (b) Khi đứng yên, $\ddot\varphi = 0$, nên $g\sin\varphi_0 = A\cos\varphi_0$ và $\tan\varphi_0 = A/g$. Đây là @eq:bus-tilt. (c) Với $\epsilon$ nhỏ, $\sin(\varphi_0 + \epsilon) = \sin\varphi_0 + \epsilon\cos\varphi_0$ và $\cos(\varphi_0 + \epsilon) = \cos\varphi_0 - \epsilon\sin\varphi_0$. Dùng (b), vế phải trở thành $-\epsilon(g\cos\varphi_0 + A\sin\varphi_0)$. Ở đây $\cos\varphi_0 = g/\sqrt{g^2 + A^2}$ và $\sin\varphi_0 = A/\sqrt{g^2 + A^2}$, nên $g\cos\varphi_0 + A\sin\varphi_0 = \sqrt{g^2 + A^2}$. Phương trình $L\ddot\epsilon = -\sqrt{g^2 + A^2}\,\epsilon$ là phương trình của một con lắc trong trọng lực $\sqrt{g^2 + A^2}$ (Chương 6). (d) $\sqrt{g^2 + A^2} = \qty{11.01}{m/s^2}$, nên $T = 2\pi\sqrt{0{,}50/11{,}01} = 1{,}34\ \mathrm{s}$. Khi đứng yên, $T = 2\pi\sqrt{\qty{0.50}{m}/\const{g}} = \qty{1.42}{s}$. Quai treo dao động nhanh hơn trong xe buýt đang phanh.
:::

::: answer exr:helium-balloon
Quả bóng bay chuyển động về phía trước. Sợi dây nghiêng về phía trước một góc $17{,}0^\circ$ so với phương thẳng đứng.
:::

::: solution exr:helium-balloon
Trong hệ quy chiếu gắn với ô tô, trọng lực hiệu dụng là $\mathbf{g} - \mathbf{A}$. Nó hướng xuống và về phía sau, nên quả bóng lăn về phía sau. Theo nguyên lí tương đương, mọi thứ trong xe, kể cả không khí, hoạt động như trong một trường hấp dẫn đều theo hướng này. Không khí đặc hơn ở phía sau, như không khí đặc hơn ở gần mặt đất dưới trọng lực bình thường. Một quả bóng nhẹ hơn không khí bay lên ngược hướng trọng lực hiệu dụng: lên trên và về phía trước. Sợi dây nằm dọc theo $\mathbf{g} - \mathbf{A}$, nên nó nghiêng về phía trước một góc $\arctan(\qty{3.0}{m/s^2}/\const{g}) = 17{,}0^\circ$. Quả bóng lăn và quả bóng bay chuyển động theo hai hướng ngược nhau vì quả bóng bay nhẹ hơn lượng không khí mà nó chiếm chỗ.
:::

::: answer exr:light-in-a-box
(a) Khoảng $5 \times 10^{-16}\ \mathrm{m}$. (b) Độ rơi nhỏ hơn kích thước của một proton, và không chùm sáng nào có thể được ngắm hay đo chính xác đến thế.
:::

::: solution exr:light-in-a-box
(a) Ánh sáng đi qua hộp trong thời gian $t = 3\ \mathrm{m}/c = 1{,}0 \times 10^{-8}\ \mathrm{s}$. Trong thời gian đó hộp tăng tốc, nên trong hệ quy chiếu của hộp, tia sáng rơi xuống $\tfrac12 g t^2 = \tfrac12 \times \const{g} \times (\qty{1.0e-8}{s})^2 \sim 5 \times 10^{-16}\ \mathrm{m}$. (b) Độ rơi này bằng khoảng một nửa kích thước của một proton. Bước sóng của ánh sáng nhìn thấy lớn hơn $10^9$ lần, và một chùm sáng loe ra nhiều hơn thế trên quãng 3 m. Ánh sáng phải đi rất xa mới rơi được một khoảng đo được. Gần Mặt Trời nó bị lệch $1{,}75''$, gấp đôi ước lượng Newton, và điều này đã được đo năm 1919 (Tập R2).
:::

::: answer exr:moon-overhead
(a) Khoảng $1 \times 10^{-7}$ trọng lượng, nhỏ hơn. (b) Khoảng 8 mg. (c) Số chỉ lại nhỏ hơn, cùng một lượng.
:::

::: solution exr:moon-overhead
(a) Ngay dưới Mặt Trăng, gia tốc thủy triều hướng lên, ra xa tâm Trái Đất, và độ lớn của nó là $a_M = 1{,}10 \times 10^{-6}\ \mathrm{m/s^2}$. Trọng lượng mà cân cảm nhận giảm đi một phần $a_M/g = 1{,}1 \times 10^{-7}$. (b) $70\ \mathrm{kg} \times 1{,}1 \times 10^{-7} \sim 8 \times 10^{-6}\ \mathrm{kg}$, khoảng 8 mg, bằng khối lượng một hạt cát cỡ 2 mm. (c) Ở phía bên kia, gia tốc thủy triều cũng hướng ra xa tâm Trái Đất (@fig:tidal-field), nên số chỉ giảm cùng một lượng. Khi Mặt Trăng ở đường chân trời, gia tốc thủy triều hướng xuống, với độ lớn bằng một nửa, và số chỉ tăng khoảng 4 mg.
:::

::: answer exr:black-hole
(a) $5{,}31 \times 10^3\ \mathrm{m/s^2}$, tức 541 $g$. (b) 8150 km. (c) 29,5 km. (d) Khoảng $1 \times 10^{-3}\ \mathrm{m/s^2}$.
:::

::: solution exr:black-hole
(a) $GM = 10 \times \const{GM_sun} = \qty{1.327e21}{m^3/s^2}$. Dọc theo đường nối tới lỗ đen, @eq:tidal-acceleration cho hiệu $2GML/r^3 = 2 \times 1{,}327 \times 10^{21} \times 2{,}0/(10^6)^3 = 5{,}31 \times 10^3\ \mathrm{m/s^2}$, gấp 541 lần $g$. Cơ thể bị kéo giãn theo chiều dài. Không cơ thể người nào chịu được điều này. (b) Cho $2GML/r^3 = g$: $r = (2GML/g)^{1/3} = (5{,}41 \times 10^{20}\ \mathrm{m^3})^{1/3} = 8{,}15 \times 10^6\ \mathrm{m}$, tức 8150 km. (c) $r_s = 2GM/c^2 = 2{,}654 \times 10^{21}/(8{,}988 \times 10^{16})\ \mathrm{m} = 2{,}95 \times 10^4\ \mathrm{m}$, tức 29,5 km. Thủy triều chết người bắt đầu từ rất xa bên ngoài chân trời. (d) Lúc này $GM = 5{,}31 \times 10^{26}\ \mathrm{m^3/s^2}$ và $r_s = 1{,}18 \times 10^{10}\ \mathrm{m}$. Hiệu gia tốc là $2GML/r_s^3 = 1{,}3 \times 10^{-3}\ \mathrm{m/s^2}$. Vì $r_s$ tỉ lệ với $M$, thủy triều tại chân trời tỉ lệ với $1/M^2$. Một nhà du hành có thể vượt qua chân trời của một lỗ đen hàng triệu lần khối lượng Mặt Trời mà không cảm thấy gì.
:::

::: answer exr:boston-tide-data
(a) 3,04 m lúc triều cường và 2,28 m lúc triều kém. Độ lớn triều đo được vượt ra ngoài cả hai, lên tới 3,72 m và xuống tới 2,16 m. (b) Tới 0,44 m theo mỗi chiều, nên hai lần triều kém có thể chênh nhau tới 0,88 m, đủ cho 0,63 m. (c) Thủy triều cân bằng cho các chu kì nhưng không cho độ cao.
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
(a) Một người đứng yên trên sàn cảm thấy lực quán tính li tâm $m\Omega^2 r$, nên $\Omega^2 r = g$ và $\Omega = \sqrt{\const{g}/\qty{100}{m}} = \qty{0.313}{rad/s}$. Chu kì là $2\pi/\Omega = 20{,}1\ \mathrm{s}$, và tốc độ quay là $60/20{,}1 = 2{,}99$ vòng mỗi phút. (b) Lực quán tính li tâm trên một đơn vị khối lượng, $\Omega^2\rho$, tỉ lệ với khoảng cách tới trục. Đầu ở 98,2 m, nên nhỏ hơn $1{,}8/100$, tức 1,8 phần trăm. (c) Sàn chuyển động với tốc độ $\Omega r = 31{,}32\ \mathrm{m/s}$ trong hệ quy chiếu của các ngôi sao. Khi đi theo chiều quay, người đó chuyển động với tốc độ 32,32 m/s trên đường tròn, nên sàn phải đẩy với lực $m(\qty{32.32}{m/s})^2/\qty{100}{m} = 1{,}065\,mg$. Khi đi ngược chiều quay, tốc độ là 30,32 m/s, và lực đẩy là $0{,}937\,mg$. Trong hệ quy chiếu của trạm, lực Coriolis $2m\Omega v'$ hướng ra ngoài khi đi theo chiều quay và hướng vào trong khi đi ngược chiều. Nó bằng $2 \times \qty{0.313}{rad/s} \times \qty{1.0}{m/s}/\const{g} = 0{,}064$ trọng lượng. Phần còn lại, $v'^2/(rg) = 0{,}001$, đến từ chuyển động trên sàn cong. Một trạm nhỏ có $\Omega$ lớn, và những thay đổi này là một lí do để làm trạm lớn.
:::

::: answer exr:euler-turntable
(a) Lực Euler, dọc theo đường tròn và ngược chiều quay, và lực quán tính li tâm, hướng ra ngoài. (b) $\Omega = 5{,}42\ \mathrm{rad/s}$ tại $t = 2{,}71\ \mathrm{s}$. (c) Về phía trước, dọc theo đường tròn theo chiều quay.
:::

::: hint exr:euler-turntable
(a) Dùng @def:rotating-inertial-forces với $\mathbf{v}' = 0$, vì đồng xu đứng yên trên bàn xoay trước khi trượt. (b) Lực Euler trên một đơn vị khối lượng, $\dot\Omega r$, không đổi, còn lực quán tính li tâm trên một đơn vị khối lượng, $\Omega^2 r$, tăng dần. Chúng vuông góc với nhau, nên ma sát phải cân bằng với tổng của chúng, có độ lớn $r\sqrt{\dot\Omega^2 + \Omega^4}$. Đồng xu trượt khi tổng này đạt $\mu g$. (c) Lúc bắt đầu, $\Omega = 0$.
:::

::: answer exr:scale-equator
(a) Ít hơn 0,242 kg. (b) 0,370 kg. (c) 1,41 h.
:::

::: solution exr:scale-equator
(a) Ở cực, lực quán tính li tâm bằng không. Ở xích đạo, nó hướng lên, với độ lớn $m\Omega^2 R = \qty{70.0}{kg} \times \qty{0.0339}{m/s^2} = \qty{2.37}{N}$, nên cân chỉ ít hơn $\qty{2.37}{N}/\const{g} = \qty{0.242}{kg}$. (b) Lực tác dụng lên cân bằng $m$ nhân với gia tốc rơi tự do tại chỗ, nên hai số chỉ khác nhau $\qty{70.0}{kg} \times (\qty{9.8322}{m/s^2} - \qty{9.7803}{m/s^2})/\const{g} = \qty{0.370}{kg}$. Hình dạng dẹt của Trái Đất cộng thêm khoảng một nửa vào hiệu ứng của sự quay. (c) Người đó không còn trọng lượng khi $\Omega^2 R = g$, tức là $\Omega = \sqrt{g/R} = 1{,}240 \times 10^{-3}\ \mathrm{rad/s}$. Một ngày sẽ kéo dài $2\pi/\Omega = 5066\ \mathrm{s} = 1{,}41\ \mathrm{h}$, bằng chu kì của một vệ tinh bay sát mặt đất.
:::

::: answer exr:bead-on-rod
(b) Sau 1,15 s, với tốc độ 0,980 m/s dọc theo thanh. (c) 0,196 N; nó cân bằng với lực Coriolis.
:::

::: solution exr:bead-on-rod
(a) Trong hệ quy chiếu của thanh, hạt cườm chỉ chuyển động dọc theo thanh. Dọc theo thanh, lực duy nhất là lực quán tính li tâm $m\Omega^2 r$, hướng ra ngoài: lực đẩy của thanh vuông góc với nó, và trọng lực được cân bằng bởi lực đẩy thẳng đứng của thanh. Vậy $m\ddot r = m\Omega^2 r$. Với $r = r_0\cosh(\Omega t)$, $\ddot r = \Omega^2 r_0\cosh(\Omega t) = \Omega^2 r$, và $r = r_0$, $\dot r = 0$ tại $t = 0$. (b) Hạt cườm tới đầu thanh khi $\cosh(\Omega t) = 0{,}50/0{,}10 = 5$, nên $\Omega t = 2{,}292$ và $t = 1{,}15\ \mathrm{s}$. Tốc độ của nó dọc theo thanh là $\dot r = r_0\Omega\sinh(\Omega t) = \Omega\sqrt{r^2 - r_0^2} = 2{,}0 \times \sqrt{0{,}25 - 0{,}01}\ \mathrm{m/s} = 0{,}980\ \mathrm{m/s}$. (c) Hạt cườm chuyển động ra ngoài với vận tốc $\dot r$ trong hệ quy chiếu của thanh, nên lực Coriolis $2m\Omega\dot r$ đẩy nó sang ngang, ngược chiều quay. Thanh giữ nó trên thanh, nên thanh đẩy nó với lực $2 \times 0{,}050 \times 2{,}0 \times 0{,}980\ \mathrm{N} = 0{,}196\ \mathrm{N}$ theo chiều quay. Trong hệ quy chiếu của mặt đất, chính lực đẩy này làm hạt cườm quay ngày càng nhanh khi nó đi ra ngoài.
:::

::: answer exr:liquid-surface
(c) Ở 13,2 rad/s, tức 2,10 vòng một giây. Cái xô phải cao ít nhất 0,20 m.
:::

::: solution exr:liquid-surface
(a) Một phần nhỏ của nước có khối lượng $m$ ở mặt nước có thế năng $m g z - \tfrac12 m\Omega^2\rho^2$ trong hệ quy chiếu của xô. Mặt của một chất lỏng đứng yên là một mặt đẳng thế năng, nên $g z - \tfrac12\Omega^2\rho^2$ không đổi. Với $z = 0$ trên trục, $z = \Omega^2\rho^2/2g$. (b) Gọi $R$ là bán kính của xô và $k = \Omega^2/2g$. Độ cao trung bình là $\frac{1}{\pi R^2}\int_0^R k\rho^2\, 2\pi\rho\,\mathrm{d}\rho = \tfrac12 kR^2$, bằng một nửa độ cao ở thành xô. Thể tích nước không đổi, nên mực trung bình vẫn ở mực lúc đứng yên. Tâm thấp hơn mực đó $\tfrac12 kR^2$, và thành xô cao hơn $\tfrac12 kR^2$. (c) Tâm chạm đáy khi $\tfrac12 kR^2 = 0{,}10\ \mathrm{m}$, nên $\Omega^2R^2/2g = 0{,}20\ \mathrm{m}$ và $\Omega = \sqrt{2 \times \const{g} \times \qty{0.20}{m}}/\qty{0.15}{m} = 13{,}2\ \mathrm{rad/s}$, tức là 2,10 vòng một giây. Khi đó nước ở thành xô cao 0,20 m so với đáy, nên cái xô phải cao ít nhất bằng đó.
:::

::: answer exr:foucault-latitude
(a) $4{,}16^\circ$ mỗi giờ, một vòng trong 86,5 h. (c) $29{,}9^\circ$.
:::

::: solution exr:foucault-latitude
(a) Ở cực, tốc độ là $360^\circ/23{,}934\ \mathrm{h} = 15{,}04^\circ$ mỗi giờ. Theo @eq:foucault-rate, ở Đà Nẵng nó là $15{,}04 \times \sin 16{,}05^\circ = 4{,}16^\circ$ mỗi giờ, và một vòng trọn mất $360/4{,}16 = 86{,}5$ giờ. (b) Nhân $15{,}04^\circ$ mỗi giờ với sin của vĩ độ của bạn. (c) Một vòng trọn mất $23{,}934\ \mathrm{h}/\sin\lambda$. Với 48 h, $\sin\lambda = 23{,}934/48 = 0{,}4986$, nên $\lambda = 29{,}9^\circ$.
:::

::: answer exr:cannon-ball
(a) 333 m/s và 294 m/s. (b) 61,9 m về phía đông. (c) 18,2 m về phía tây. (d) Cách mục tiêu 43,7 m về phía đông.
:::

::: solution exr:cannon-ball
(a) Tốc độ nằm ngang là $20\,000\ \mathrm{m}/60\ \mathrm{s} = 333{,}3\ \mathrm{m/s}$. Quả đạn đi lên trong nửa thời gian bay, nên tốc độ thẳng đứng lúc đầu của nó là $g T/2 = 294{,}3\ \mathrm{m/s}$. (b) Gia tốc $2\Omega v'_y\sin\lambda$ không đổi, nên độ lệch là $\tfrac12(2\Omega v'_y\sin\lambda)T^2 = \Omega v'_y T^2\sin\lambda = 7{,}292 \times 10^{-5} \times 333{,}3 \times 3600 \times 0{,}7071\ \mathrm{m} = 61{,}9\ \mathrm{m}$ về phía đông. (c) Với $v'_z = gT/2 - gt$, gia tốc dọc theo $x$ là $-2\Omega\cos\lambda\,(gT/2 - gt)$. Lấy tích phân hai lần từ 0 đến $T$: $-2\Omega\cos\lambda\,(gT^3/4 - gT^3/6) = -\Omega\cos\lambda\,gT^3/6$. Giá trị này là $\qty{7.292e-5}{rad/s} \times 0{,}7071 \times \const{g} \times (\qty{60}{s})^3/6 = 18{,}2\ \mathrm{m}$ về phía tây. Trên đường đi lên, quả đạn bị đẩy về phía tây, và trên đường đi xuống về phía đông. Lực đẩy về phía tây đến trước, nên quả đạn trôi về phía tây trong suốt thời gian bay. Lực đẩy về phía đông lúc đi xuống chỉ làm sự trôi này dừng lại lúc chạm đất. (d) Tổng là $61{,}9 - 18{,}2 = 43{,}7\ \mathrm{m}$ về phía đông của mục tiêu. Độ lệch nhỏ so với tầm xa, nên các tốc độ ở (a) đủ tốt.
:::

::: answer exr:football-kick
(a) 3,60 s và 63,7 m. (b) 11,8 mm về phía đông và 3,9 mm về phía tây. (c) Không: độ lệch tổng 8 mm nhỏ hơn một phần mười quả bóng.
:::

::: solution exr:football-kick
(a) Quả bóng rời chân với tốc độ nằm ngang $v'_y$ và tốc độ thẳng đứng $v'_z$, cả hai bằng $25\cos 45^\circ\ \mathrm{m/s} = 17{,}68\ \mathrm{m/s}$. Nó bay trong $T = 2v'_z/g = 3{,}604\ \mathrm{s}$ và rơi cách $17{,}68 \times 3{,}604\ \mathrm{m} = 63{,}7\ \mathrm{m}$. (b) Như trong @exr:cannon-ball, chuyển động nằm ngang cho $\Omega v'_y T^2\sin\lambda = 7{,}292 \times 10^{-5} \times 17{,}68 \times 12{,}99 \times 0{,}7071\ \mathrm{m} = 11{,}8\ \mathrm{mm}$ về phía đông, và chuyển động thẳng đứng cho $\Omega\cos\lambda\,g T^3/6 = 3{,}9\ \mathrm{mm}$ về phía tây. (c) Độ lệch tổng khoảng 8 mm về phía đông, nhỏ hơn một phần mười kích thước quả bóng. Một cơn gió nhẹ hay một sai sót nhỏ của bàn chân làm quả bóng lệch hàng mét. Lực Coriolis không giúp gì cho cầu thủ.
:::

::: answer exr:foucault-no-coriolis
(a) Với `-lat 0`, mặt phẳng không quay: con lắc dao động trên một đường thẳng. (b) Khoảng $10{,}3^\circ$, bằng $200 \times 0{,}0517^\circ$. (c) Ngược chiều kim đồng hồ, với khoảng $8{,}39^\circ$ mỗi giờ.
:::

::: solution exr:foucault-no-coriolis
(a) Ở Paris, góc trong `turn.csv` tăng theo một đường thẳng tới $272^\circ$ trong 24 h, với $11{,}33^\circ$ mỗi giờ. Với `-lat 0`, nó giữ ở số không. Khi không có số hạng Coriolis, @eq:foucault-equations là hai dao động tử riêng rẽ có cùng tần số $\omega_0$, và một quả cầu thả không vận tốc đầu dao động trên một đường thẳng không quay. Vậy toàn bộ sự quay của mặt phẳng đến từ lực Coriolis. (b) Tìm góc của hai điểm quay đầu cách nhau một chu kì. Góc quay trong một chu kì là $11{,}33^\circ$ mỗi giờ nhân với $16{,}42\ \mathrm{s}/3600\ \mathrm{s}$, tức $0{,}0517^\circ$, nên với sự quay lớn gấp 200 lần, nó là $10{,}3^\circ$. Chương trình cho cùng kết quả: góc quay tỉ lệ với $\Omega$. (c) Ở $-33{,}9^\circ$, $\sin\lambda < 0$, nên mặt phẳng quay ngược chiều kim đồng hồ, với $15{,}04 \times \sin 33{,}9^\circ = 8{,}39^\circ$ mỗi giờ.
:::

::: answer exr:foucault-equations
(c) Ở nửa bắc của Trái Đất, mặt phẳng quay theo chiều kim đồng hồ, với tốc độ $\Omega\sin\lambda$. (d) $w = A\cos\omega t + \mathrm{i}(\Omega_z A/\omega)\sin\omega t$, với $\omega = \sqrt{\omega_0^2 + \Omega_z^2}$.
:::

::: hint exr:foucault-equations
(a) Cộng phương trình thứ nhất với $\mathrm{i}$ nhân phương trình thứ hai. (b) Lấy đạo hàm tích hai lần; các số hạng chứa $\dot w$ triệt tiêu nhau, và hai số hạng chứa $\Omega_z^2 w$ cộng lại thành $\Omega_z^2 w$. (c) Phương trình của $w$ là phương trình của một con lắc không có số hạng Coriolis, nên $w$ dao động trên một đường thẳng cố định hoặc một elip mảnh cố định. Nhân với $\mathrm{e}^{-\mathrm{i}\Omega_z t}$ làm quay một điểm của mặt phẳng một góc $-\Omega_z t$. (d) Tìm $\zeta(0)$ và $\dot\zeta(0)$, rồi từ đó $w(0) = A$ và $\dot w(0) = \mathrm{i}\Omega_z A$. Tại một đầu của dao động, tìm vận tốc $\dot\zeta$ của quả cầu.
:::

::: answer exr:electron-tube
(a) $0{,}313c$. (b) $\gamma = 1{,}049$, $v = 0{,}302c$. (c) 3,6 phần trăm.
:::

::: solution exr:electron-tube
(a) $v/c = \sqrt{2K/mc^2} = \sqrt{2 \times 25/511{,}0} = 0{,}313$. (b) $\gamma = 1 + K/mc^2 = 1 + 25/511{,}0 = 1{,}0489$. Khi đó $v/c = \sqrt{1 - 1/\gamma^2} = 0{,}302$. (c) $0{,}313/0{,}302 = 1{,}036$, nên tốc độ theo Newton lớn quá 3,6 phần trăm. Ở 25 keV, phần hiệu chỉnh đã là vài phần trăm.
:::

::: answer exr:marble-lab
(a) $1{,}08\ \mathrm{m/s^2}$ và 6,9 cm. (b) 14 phần trăm. (c) Khoảng $6{,}9$ trên mét.
:::

::: solution exr:marble-lab
(a) $2\Omega v = 2 \times 1{,}92 \times 0{,}28\ \mathrm{m/s^2} = 1{,}08\ \mathrm{m/s^2}$. Bán kính cong là $1/14{,}4\ \mathrm{m} = 6{,}9\ \mathrm{cm}$, nên đường đi trong hệ quy chiếu của bàn xoay cong mạnh. (b) Ở 4 cm từ trục, $\Omega^2 r = 1{,}92^2 \times 0{,}04\ \mathrm{m/s^2} = 0{,}147\ \mathrm{m/s^2}$, bằng 14 phần trăm gia tốc Coriolis. Gần mép cửa sổ, lực quán tính li tâm đẩy viên bi ra ngoài và làm đường đi cong thêm, nên độ cong khớp được hơi quá lớn. Một cửa sổ nhỏ hơn làm sai lệch này nhỏ đi, nhưng nó có ít điểm hơn và vì thế độ bất định lớn hơn. (c) Theo @eq:marble-curvature, độ cong là $2\Omega/v$, nên nó giảm một nửa: $2 \times 1{,}92/0{,}56$ trên mét, khoảng 6,9 trên mét.
:::

::: answer exr:equivalence-data
(a) Gần năm 2078, trong khoảng từ 2071 đến 2087. (b) 4,3 độ bất định chuẩn. (c) Không: độ lệch chuẩn hoá là 1,3.
:::

::: solution exr:equivalence-data
(a) Từ $6{,}9 \times 10^{-15}$ đến $10^{-17}$ là $\log_{10}(6{,}9 \times 10^{-15}/10^{-17}) = 2{,}84$ bậc độ lớn. Với 0,51 bậc mỗi thập kỉ, việc này mất 56 năm, nên xu hướng đạt tới $10^{-17}$ vào khoảng năm 2078. Với 0,58 và 0,44 bậc mỗi thập kỉ, nó mất 49 hoặc 65 năm: trong khoảng từ 2071 đến 2087. Một dự báo như vậy không chắc chắn: xu hướng chỉ là một mô tả của quá khứ. (b) $(1 \times 10^{-14} - (-1{,}5 \times 10^{-15}))/(2{,}7 \times 10^{-15}) = 4{,}3$. MICROSCOPE loại trừ dự đoán đó. (c) Độ lệch chuẩn hoá là $1{,}3/1{,}0 = 1{,}3$. Một kết quả nằm trong hai độ bất định chuẩn quanh số không là điều mà sai số ngẫu nhiên cho khoảng 95 lần trong 100, nên nó không phải là bằng chứng của một sự vi phạm. Họ đã nêu một giới hạn.
:::
