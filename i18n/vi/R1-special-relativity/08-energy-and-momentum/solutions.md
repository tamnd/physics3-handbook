---
title: Lời giải
source: content/R1-special-relativity/08-energy-and-momentum/solutions.md
source_hash: "7493f161"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:emc-ready
1. $\gamma = 1/\sqrt{1 - 0{,}36} = 1{,}25$ ở $0{,}6c$, và $1/\sqrt{1 - 0{,}64} = 5/3 = 1{,}667$ ở $0{,}8c$.
2. Theo @eq:lrt-add-across với $u'_x = 0$, $u_x = 0{,}6c$ và $u_y = 0{,}5c/1{,}25 = 0{,}4c$.
3. $E = 1{,}25 \times 938{,}272 = \qty{1172.84}{MeV}$ và $p = 0{,}75 \times 938{,}272 = \qty{703.70}{MeV}/c$.
4. $(1 - x)^{-1/2} \approx 1 + \tfrac{1}{2}x + \tfrac{3}{8}x^2$. Với $x = 0{,}01$, biểu thức này cho 1,0050375, còn $1/\sqrt{0{,}99} = 1{,}0050378$.
:::

::: answer chk:emc-momentum
1. $u_x = 0{,}6c$ và $u_y = -0{,}3c/1{,}25 = -0{,}24c$.
2. $p = \beta_u\gamma_u mc = 0{,}75 \times 938{,}272 = \qty{703.70}{MeV}/c$. Newton cho $0{,}6 \times 938{,}272 = \qty{562.96}{MeV}/c$.
3. Ở tốc độ thấp ta biết hệ số, $f(u) \to 1$, và điều đó xác định $f(v)$. Sau đó phép kiểm tra với $\gamma_w = \gamma_v\gamma_u$ cho thấy điều kiện đúng với mọi $u$, không chỉ ở giới hạn.
4. Động lượng $Ft$ không có giới hạn trên. Tốc độ thì có, đó là $c$, và nó không bao giờ đạt tới.
:::

::: answer chk:emc-energy
1. $K = (5/3 - 1) \times 0{,}511 = \qty{0.3407}{MeV}$. Newton cho $0{,}32 \times 0{,}511 = \qty{0.1635}{MeV}$.
2. Khi $\gamma_u = 2$, tức là $u = \sqrt{1 - 1/4}\,c = 0{,}866c$.
3. Tăng $\qty{1}{J}/c^2 = \qty{1.11e-17}{kg}$.
4. Có. Trà nóng có nhiều năng lượng hơn khi đứng yên, nên có khối lượng lớn hơn. Một tách \qty{0.3}{kg} nguội đi \qty{60}{K} thì toả ra $0{,}3 \times 4186 \times 60 = \qty{75348}{J}$ và mất \qty{8.4e-13}{kg}.
:::

::: answer chk:emc-relation
1. $E = \sqrt{2} \times 938{,}272 = \qty{1326.92}{MeV}$, và $u/c = pc/E = 1/\sqrt{2} = 0{,}70711$.
2. $mc^2 = \sqrt{25 - 16} = \qty{3}{GeV}$, nên $m = \qty{3}{GeV}/c^2$. Tốc độ là $u/c = 4/5 = 0{,}8$.
3. Không. Một hạt có khối lượng bằng không chuyển động với tốc độ $c$ trong mọi hệ quy chiếu.
4. Với các hạt có khối lượng bằng không, chẳng hạn photon.
:::

## Bài tập

::: answer exr:emc-newton-fails
(a) $(0{,}8c; -0{,}18c)$, tốc độ $0{,}82c$. (b) $-0{,}24\,mc$. (c) $-0{,}6290\,mc$ với $A$ và $+0{,}6290\,mc$ với $B$.
:::

::: solution exr:emc-newton-fails
(a) Theo @eq:emc-ball-b với $\gamma_v = 5/3$, $u_x = 0{,}8c$ và $u_y = -0{,}3c/(5/3) = -0{,}18c$. Tốc độ là $\sqrt{0{,}64 + 0{,}0324}\,c = \sqrt{0{,}6724}\,c = 0{,}82c$. (b) Quả bóng $A$ làm động lượng Newton theo $y$ thay đổi $-2 \times 0{,}3\,mc = -0{,}6\,mc$, quả bóng $B$ làm nó thay đổi $+2 \times 0{,}18\,mc = +0{,}36\,mc$. Tổng thay đổi $-0{,}24\,mc$. (c) $\gamma_u = 1/\sqrt{0{,}91} = 1{,}0483$, nên quả bóng $A$ làm $\gamma_u m u_y$ thay đổi $-2 \times 1{,}0483 \times 0{,}3\,mc = -0{,}6290\,mc$. Quả bóng $B$ có $\gamma_w = 1/\sqrt{1 - 0{,}6724} = 1{,}7471$, bằng $(5/3) \times 1{,}0483$. Nó làm $\gamma m u_y$ thay đổi $+2 \times 1{,}7471 \times 0{,}18\,mc = +0{,}6290\,mc$. Hai độ thay đổi triệt tiêu nhau.
:::

::: answer exr:emc-middle
(a) $v_m = (c^2/v)\,(1 - \sqrt{1 - v^2/c^2})$: bằng $c/3$ với $v = 0{,}6c$, và $0{,}5c$ với $v = 0{,}8c$. (b) Cả hai đều có $u/\gamma_m$ theo $y$, với dấu ngược nhau. (c) Nó chỉ đúng trong một hệ quy chiếu.
:::

::: solution exr:emc-middle
(a) Trong một hệ quy chiếu chuyển động với tốc độ $v_m$ dọc $x$, quả bóng $A$ chuyển động dọc $x$ với vận tốc $-v_m$, còn quả bóng $B$ với vận tốc $(v - v_m)/(1 - v v_m/c^2)$ theo @eq:lrt-add-inverse. Đặt vận tốc thứ hai bằng $v_m$: $v - v_m = v_m - v v_m^2/c^2$, hay $(v/c^2)\,v_m^2 - 2v_m + v = 0$. Nghiệm nhỏ hơn $c$ là $v_m = (c^2/v)(1 - \sqrt{1 - v^2/c^2})$. Với $v = 0{,}6c$, nó bằng $(c/0{,}6)(1 - 0{,}8) = c/3$, và với $v = 0{,}8c$, nó bằng $(c/0{,}8)(1 - 0{,}6) = 0{,}5c$. (b) Quy tắc theo phương vuông góc với chuyển động, ở dạng của @eq:lrt-add-across đi từ $S$ sang hệ quy chiếu mới, chia $u_y$ cho $\gamma_m(1 - u_x v_m/c^2)$. Quả bóng $A$ có $u_x = 0$, nên nó được $u/\gamma_m$. Quả bóng $B$ có $u_x = v$ và $u_y = -u/\gamma_v$. Theo (a), $1 - v v_m/c^2 = \sqrt{1 - v^2/c^2} = 1/\gamma_v$, nên nó được $-u/\gamma_m$. Sau va chạm cả hai dấu đều đảo lại. (c) Một định luật vật lí phải đúng trong mọi hệ quy chiếu quán tính. Trong mọi hệ quy chiếu khác dọc $x$, tổng của Newton thay đổi trong va chạm, như @sec:emc-momentum đã chỉ ra đối với $S$.
:::

::: answer exr:emc-field
(a) \qty{1.7045}{ns}, $u = 0{,}70711c$. (b) $K = \qty{0.21166}{MeV}$, sau \qty{21.2}{cm}. (c) Động lượng bằng $Ft$ trong cả hai lí thuyết.
:::

::: solution exr:emc-field
(a) Tích $pc$ tăng \qty{0.29979}{MeV} mỗi nano giây, nên nó đạt \qty{0.511}{MeV} sau $0{,}511/0{,}29979 = \qty{1.7045}{ns}$. Khi đó $E = \sqrt{2} \times 0{,}511 = \qty{0.72266}{MeV}$ theo @eq:emc-relation, và $u/c = pc/E = 1/\sqrt{2} = 0{,}70711$ theo @eq:emc-velocity. (b) $K = 0{,}72266 - 0{,}51100 = \qty{0.21166}{MeV}$. Lực thực hiện công \qty{1}{MeV} trên mỗi mét, nên electron đã đi được \qty{0.21166}{m}, tức \qty{21.2}{cm}. (c) Cả hai lí thuyết đều viết định luật dưới dạng $dp/dt = F$, nên cả hai đều cho $p = Ft$. Động lượng $mu$ của Newton bằng $mc$ khi $p = mc$, đó chính là thời điểm ở (a).
:::

::: answer exr:emc-k-electron
$K = \qty{0.07905}{MeV}$, \qty{0.6613}{MeV} và \qty{3.1114}{MeV}. Newton cho \qty{0.0639}{MeV}, \qty{0.2070}{MeV} và \qty{0.2504}{MeV}.
:::

::: solution exr:emc-k-electron
Theo @eq:emc-kinetic, $K = (\gamma_u - 1) \times \qty{0.511}{MeV}$. Ở $0{,}5c$, $\gamma_u = 1{,}1547$ và $K = 0{,}1547 \times 0{,}511 = \qty{0.07905}{MeV}$, so với $\tfrac{1}{2} \times 0{,}25 \times 0{,}511 = \qty{0.0639}{MeV}$. Ở $0{,}9c$, $\gamma_u = 2{,}2942$ và $K = 1{,}2942 \times 0{,}511 = \qty{0.6613}{MeV}$, so với $0{,}405 \times 0{,}511 = \qty{0.2070}{MeV}$. Ở $0{,}99c$, $\gamma_u = 7{,}0888$ và $K = 6{,}0888 \times 0{,}511 = \qty{3.1114}{MeV}$, so với $0{,}49005 \times 0{,}511 = \qty{0.2504}{MeV}$. Dưới tốc độ $c$, giá trị của Newton không bao giờ vượt quá $0{,}5 \times 0{,}511 = \qty{0.2555}{MeV}$.
:::

::: answer exr:emc-speed-from-k
(a) $0{,}87503c$; Newton cho $1{,}4600c$. (b) $0{,}30184c$; Newton cho $0{,}31281c$.
:::

::: solution exr:emc-speed-from-k
(a) $\gamma_u = 1 + 1000/938{,}272 = 2{,}0658$, nên $u/c = \sqrt{1 - 1/2{,}0658^2} = 0{,}87503$. Newton cho $u/c = \sqrt{2 \times 1000/938{,}272} = 1{,}4600$, nhanh hơn ánh sáng. (b) $\gamma_u = 1 + 0{,}025/0{,}511 = 1{,}04892$, nên $u/c = \sqrt{1 - 1/1{,}04892^2} = 0{,}30184$. Newton cho $\sqrt{2 \times 0{,}025/0{,}511} = 0{,}31281$, nhanh quá 3,6%. Người thiết kế đèn hình phải dùng tốc độ theo thuyết tương đối.
:::

::: answer exr:emc-one-percent
(a) $0{,}1155c$. (b) $0{,}1148c$. (c) Khoảng \qty{34400}{km/s}.
:::

::: solution exr:emc-one-percent
(a) Theo @eq:emc-k-series, tỉ số giữa $K$ và $\tfrac{1}{2}mu^2$ xấp xỉ $1 + \tfrac{3}{4}\beta_u^2$. Đặt $\tfrac{3}{4}\beta_u^2 = 0{,}01$, ta được $\beta_u = \sqrt{0{,}04/3} = 0{,}1155$. (b) Với $\beta_u = 0{,}1148$, $\gamma_u - 1 = 0{,}0066554$ và $\tfrac{1}{2}\beta_u^2 = 0{,}0065895$, tỉ số là 1,0100. Với $\beta_u = 0{,}1155$, tỉ số là 1,0101, hơi cao. Vậy $\beta_u = 0{,}1148$. Giá trị ước lượng hơi cao, vì số hạng tiếp theo của chuỗi làm tỉ số tăng thêm. (c) $0{,}1148 \times \qty{299792}{km/s} = \qty{34416}{km/s}$.
:::

::: answer exr:emc-kettle
\qty{5.59e-12}{kg}, bằng $3{,}7 \times 10^{-12}$ khối lượng của nước.
:::

::: solution exr:emc-kettle
Nhiệt lượng là $1{,}5 \times 4186 \times 80 = \qty{502320}{J}$. Chia cho $c^2 = \qty{8.988e16}{m^2/s^2}$, ta được \qty{5.59e-12}{kg}, vài nanogam. So với \qty{1.5}{kg}, lượng này bằng $3{,}7 \times 10^{-12}$.
:::

::: answer exr:emc-stick-rest
(a) $M = \sqrt{4{,}5}\,m = 2{,}1213\,m$, với tốc độ $c/3$. (b) $0{,}25\,mc^2$ trước và $0{,}1287\,mc^2$ sau. (c) Phần mất là $0{,}1213\,mc^2$.
:::

::: hint exr:emc-stick-rest
Tổng năng lượng và động lượng lúc đầu là $(\gamma_u + 1)\,mc^2$ và $\gamma_u m u$. Áp dụng @eq:emc-relation cho cục mới với các giá trị này, và dùng @eq:emc-velocity để tìm tốc độ của nó.
:::

::: solution exr:emc-stick-rest
(a) Ở $0{,}6c$, $\gamma_u = 1{,}25$. Năng lượng lúc đầu là $E = (1{,}25 + 1)\,mc^2 = 2{,}25\,mc^2$, và động lượng là $pc = 1{,}25 \times 0{,}6\,mc^2 = 0{,}75\,mc^2$. Cả hai đều được bảo toàn. Với cục mới, @eq:emc-relation cho $(Mc^2)^2 = (2{,}25^2 - 0{,}75^2)(mc^2)^2 = (5{,}0625 - 0{,}5625)(mc^2)^2 = 4{,}5\,(mc^2)^2$, nên $M = \sqrt{4{,}5}\,m = 2{,}1213\,m$. Tốc độ của nó là $pc^2/E = (0{,}75/2{,}25)\,c = c/3$. (b) Lúc đầu, $K = (1{,}25 - 1)\,mc^2 = 0{,}25\,mc^2$. Lúc sau, $K = E - Mc^2 = (2{,}25 - 2{,}1213)\,mc^2 = 0{,}1287\,mc^2$. (c) Phần mất là $(0{,}25 - 0{,}1287)\,mc^2 = 0{,}1213\,mc^2$, và $(M - 2m)c^2 = 0{,}1213\,mc^2$. Năng lượng $E$ bằng $K + 2mc^2$ lúc đầu và $K + Mc^2$ lúc sau. Vì $E$ được bảo toàn, phần động năng biến mất xuất hiện trở lại dưới dạng khối lượng.
:::

::: answer exr:emc-muon
$E = \qty{226.19}{MeV}$, $K = \qty{120.53}{MeV}$, $u = 0{,}88421c$, $\gamma_u = 2{,}1408$.
:::

::: solution exr:emc-muon
Theo @eq:emc-relation, $E = \sqrt{200^2 + 105{,}658^2} = \sqrt{40000 + 11163{,}61} = \sqrt{51163{,}61} = \qty{226.19}{MeV}$. Động năng là $226{,}19 - 105{,}658 = \qty{120.53}{MeV}$. Theo @eq:emc-velocity, $u/c = 200/226{,}19 = 0{,}88421$. Hệ số Lorentz là $226{,}19/105{,}658 = 2{,}1408$.
:::

::: answer exr:emc-lhc-lap
(a) 7247,4. (b) \qty{0.2538}{mm}. (c) 11 245 vòng, và $11245 \times \qty{0.2538}{mm} = \qty{2.854}{m}$.
:::

::: solution exr:emc-lhc-lap
(a) $\gamma_u = E/mc^2 = 6800/0{,}938272 = 7247{,}4$. (b) Theo @eq:emc-gap, $1 - \beta_u = \tfrac{1}{2}(0{,}938272/6800)^2 = 9{,}519 \times 10^{-9}$. Trong lúc proton chạy hết một vòng, chớp sáng đi được $\qty{26659}{m}/\beta_u$, dài hơn $26659 \times 9{,}519 \times 10^{-9} = \qty{2.538e-4}{m}$, tức \qty{0.2538}{mm}. (c) Proton chạy $\qty{299792458}{m/s}/\qty{26659}{m} = 11245$ vòng mỗi giây. Mỗi giây chớp sáng vượt thêm $11245 \times \qty{0.2538}{mm} = \qty{2.854}{m}$, bằng $c\,(1 - \beta_u)$ như trong @sec:emc-relation.
:::

::: answer exr:emc-sn1987a
(a) \qty{0.0265}{s}. (b) Khoảng \qty{26}{eV}/$c^2$. (c) Năng lượng nghỉ của nó nhỏ hơn khoảng 30 eV.
:::

::: hint exr:emc-sn1987a
Dùng @eq:emc-gap, $1 - \beta_u \approx \tfrac{1}{2}(mc^2/E)^2$. Ánh sáng đi mất $t = 168000 \times \qty{3.156e7}{s} = \qty{5.30e12}{s}$.
:::

::: solution exr:emc-sn1987a
(a) Với $mc^2 = \qty{1e-6}{MeV}$ và $E = \qty{10}{MeV}$, $1 - \beta_u = \tfrac{1}{2}(10^{-7})^2 = 5 \times 10^{-15}$. Độ trễ là $\qty{5.30e12}{s} \times 5 \times 10^{-15} = \qty{0.0265}{s}$. (b) Neutrino có năng lượng $E$ đến muộn một khoảng $t\,(mc^2)^2/(2E^2)$. Với $E$ tính bằng MeV, hai độ trễ chênh nhau $\tfrac{1}{2}\,t\,(mc^2)^2\,(1/100 - 1/400) = \tfrac{1}{2}\,t\,(mc^2)^2 \times 0{,}0075$. Đặt hiệu này bằng \qty{13}{s}, ta được $(mc^2)^2 = 2 \times 13/(5{,}30 \times 10^{12} \times 0{,}0075) = 6{,}54 \times 10^{-10}$, nên $mc^2 = \qty{2.56e-5}{MeV}$, khoảng \qty{26}{eV}. (c) Bản thân loạt neutrino kéo dài vài giây, nên khoảng trải 13 s không hoàn toàn do khối lượng. Một khối lượng lớn hơn hẳn 30 eV sẽ làm thời điểm đến trải ra hơn 13 s, với các neutrino chậm đến sau cùng, và người ta không thấy điều đó. Ngày nay, các phép đo sự phân rã của triti cho thấy khối lượng ấy nhỏ hơn một electronvôn [@aker2022].
:::
