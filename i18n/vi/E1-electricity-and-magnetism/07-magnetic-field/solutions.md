---
title: Lời giải
source: content/E1-electricity-and-magnetism/07-magnetic-field/solutions.md
source_hash: "4492286d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mag-ready
1. $(2, 0, 0) \times (0, 3, 0) = (0, 0, 6)$ và $(0, 1, 0) \times (0, 0, 1) = (1, 0, 0)$. Độ dài của tích có hướng là $2 \times 3 \times \sin 30^\circ = 3$.
2. $a = v^2/r = (\qty{3.0}{m/s})^2/\qty{0.50}{m} = \qty{18}{m/s^2}$, hướng vào tâm. Hợp lực là $ma = \qty{0.20}{kg} \times \qty{18}{m/s^2} = \qty{3.6}{N}$, cũng hướng vào tâm.
3. $K = e \times \qty{1000}{V} = \qty{1000}{eV} = \qty{1.602e-16}{J}$. Khi đó $v = \sqrt{2K/m_\mathrm{p}} = \sqrt{2 \times \qty{1.602e-16}{J}/\const[4]{m_p}} = \qty{4.38e5}{m/s}$.
4. $Q = It = \qty{2.0}{A} \times \qty{60}{s} = \qty{120}{C}$. Điện lượng đó ứng với $\qty{120}{C}/\const[4]{e} = \qty{7.5e20}{}$ electron.
:::

::: answer chk:mag-field
1. Hướng bắc là $\hat{\mathbf{y}}$ và hướng lên là $\hat{\mathbf{z}}$, nên lực tác dụng lên proton có chiều $\hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$, hướng đông. Lực tác dụng lên electron hướng tây.
2. Không đại lượng nào. Hợp lực $q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ bằng không. Điều này có thể xảy ra khi $\mathbf{E} = 0$ và $\mathbf{B}$ cùng phương với $\mathbf{v}$, hoặc với điện trường và từ trường vuông góc nhau có các lực triệt tiêu nhau, như trong một bộ lọc vận tốc.
3. Hướng và động lượng của nó. Tốc độ và động năng không đổi, vì lực từ không sinh công.
4. $\qty{1}{N} = \qty{1}{kg m/s^2}$, nên $\qty{1}{N/(A m)} = \qty{1}{kg m/(s^2 A m)} = \qty{1}{kg/(A s^2)}$.
:::

::: answer chk:mag-motion
1. Theo @eq:mag-radius, $r = mv/(eB)$, nên đường tròn của proton lớn hơn theo tỉ số các khối lượng, $m_\mathrm{p}/m_\mathrm{e} = 1836$. Theo @eq:mag-period, electron đi hết một vòng trong thời gian ngắn hơn 1836 lần.
2. Bán kính và chu kì đều giảm còn một nửa.
3. Cũng tăng gấp đôi $B$, vì tốc độ được chọn là $v = E/B$.
4. Proton đi qua khe nhiều lần, và mỗi lần đi qua nó nhận thêm $e\,\Delta V$. Chẳng hạn với $\Delta V = \qty{50}{kV}$, muốn đạt $\qty{27}{MeV}$ cần 540 lần đi qua khe, tức là 270 vòng.
:::

::: answer chk:mag-force-on-wire
1. Hướng bắc là $\hat{\mathbf{y}}$ và hướng xuống là $-\hat{\mathbf{z}}$. Lực có chiều $\hat{\mathbf{y}}\times(-\hat{\mathbf{z}}) = -\hat{\mathbf{x}}$, hướng tây.
2. $F = I\ell B\sin\theta = \qty{3.0}{A} \times \qty{0.20}{m} \times \qty{0.40}{T} \times \sin 30^\circ = \qty{0.12}{N}$.
3. Theo @eq:mag-curved-wire, lực bằng lực tác dụng lên dây thẳng nối hai đầu: $2IRB$, nằm trong mặt phẳng của nửa đường tròn, vuông góc với đường thẳng nối hai đầu.
4. Nó không thể dời chỗ, vì hợp lực tác dụng lên một vòng dây kín trong từ trường đều bằng không (@eq:mag-closed-loop). Nó có thể quay, vì các lực tác dụng lên các cạnh của nó có thể tạo ra một mômen lực. Mục tiếp theo chỉ ra điều này.
:::

## Bài tập

::: answer exr:mag-directions
(a) Sang trái. (b) Lên phía trên trang giấy. (c) Bằng không. (d) Sang trái.
:::

::: solution exr:mag-directions
Lấy $\hat{\mathbf{x}}$ hướng sang phải, $\hat{\mathbf{y}}$ hướng lên phía trên trang giấy và $\hat{\mathbf{z}}$ hướng ra khỏi trang giấy.

(a) $\mathbf{v}\times\mathbf{B}$ có chiều $\hat{\mathbf{y}}\times(-\hat{\mathbf{z}}) = -\hat{\mathbf{x}}$. Proton mang điện dương, nên lực hướng sang trái.

(b) $\mathbf{v}\times\mathbf{B}$ có chiều $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$. Electron mang điện âm, nên lực hướng theo chiều ngược lại, lên phía trên trang giấy.

(c) Vận tốc cùng phương với từ trường (nhưng ngược chiều), nên $\sin\theta = 0$ và lực bằng không.

(d) $\mathbf{v}\times\mathbf{B}$ có chiều $(-\hat{\mathbf{z}})\times\hat{\mathbf{y}} = \hat{\mathbf{x}}$. Electron mang điện âm, nên lực hướng theo $-\hat{\mathbf{x}}$, sang trái. Kiểm tra bằng bàn tay phải: các ngón tay chỉ vào trong trang giấy rồi khum lên trên, và ngón cái chỉ sang phải, nên lực tác dụng lên một điện tích dương hướng sang phải và lên electron hướng sang trái.
:::

::: answer exr:mag-force-vector
(a) $\mathbf{F} = (\qty{1.44e-14}{N}, \qty{-9.6e-15}{N}, \qty{1.28e-14}{N})$. (b) $\qty{2.2e-14}{N}$. (d) $48^\circ$.
:::

::: solution exr:mag-force-vector
(a) Theo đơn vị $\qty{1e5}{m/s}$ và $\qty{1}{T}$, $\mathbf{v} = (2{,}0;\ 3{,}0;\ 0)$ và $\mathbf{B} = (0;\ 0{,}40;\ 0{,}30)$. Khi đó
$$ \mathbf{v}\times\mathbf{B} = (3.0 \times 0.30 - 0,\ 0 - 2.0 \times 0.30,\ 2.0 \times 0.40 - 0) = (0.90, -0.60, 0.80) , $$
theo đơn vị $\qty{1e5}{T m/s}$. Nhân với $e = \const[4]{e}$: $\mathbf{F} = (\qty{1.44e-14}{N}, \qty{-9.6e-15}{N}, \qty{1.28e-14}{N})$.

(b) $|\mathbf{v}\times\mathbf{B}| = \sqrt{0{,}81 + 0{,}36 + 0{,}64} \times \qty{1e5}{T m/s} = \qty{1.35e5}{T m/s}$, nên $F = \qty{2.2e-14}{N}$.

(c) $\mathbf{v}\cdot(\mathbf{v}\times\mathbf{B}) = 2{,}0 \times 0{,}90 + 3{,}0 \times (-0{,}60) + 0 = 0$ và $\mathbf{B}\cdot(\mathbf{v}\times\mathbf{B}) = 0 - 0{,}40 \times 0{,}60 + 0{,}30 \times 0{,}80 = 0$.

(d) $v = \qty{3.61e5}{m/s}$, $B = \qty{0.50}{T}$ và $\mathbf{v}\cdot\mathbf{B} = \qty{1.2e5}{T m/s}$, nên $\cos\theta = 1{,}2/(3{,}61 \times 0{,}50) = 0{,}666$ và $\theta = 48^\circ$. Khi đó $evB\sin\theta = \const[4]{e} \times \qty{3.61e5}{m/s} \times \qty{0.50}{T} \times 0{,}746 = \qty{2.2e-14}{N}$, đúng như trên.
:::

::: answer exr:mag-crt
(a) $\qty{9.4e7}{m/s}$. (b) $\qty{18}{m}$. (c) Khoảng $\qty{2.5}{mm}$.
:::

::: solution exr:mag-crt
(a) $K = e \times \qty{25}{kV} = \qty{4.0e-15}{J}$, và $v = \sqrt{2K/m_\mathrm{e}} = \qty{9.4e7}{m/s}$. Tốc độ này bằng 0,31 lần tốc độ ánh sáng, nên công thức của Newton chỉ cho một ước lượng tạm được. Thuyết tương đối cho bán kính ở câu (b) lớn hơn khoảng 1 %, điều này không làm thay đổi kết luận.

(b) $r = m_\mathrm{e}v/(eB) = \const[4]{m_e} \times \qty{9.38e7}{m/s}/(\const[4]{e} \times \qty{30e-6}{T}) = \qty{18}{m}$.

(c) $y \approx L^2/(2r) = (\qty{0.30}{m})^2/(2 \times \qty{17.8}{m}) = \qty{2.5}{mm}$.

(d) Vài milimét là một độ xê dịch của hình ảnh mà mắt thấy được. Khi tivi quay sang hướng khác, từ trường Trái Đất có hướng khác so với đèn hình, nên độ xê dịch thay đổi. Sắt dẫn từ trường đi vòng theo phía trong lớp vỏ chắn và làm từ trường trong đèn hình nhỏ đi nhiều.
:::

::: answer exr:mag-fine-beam
(b) $\qty{1.74e11}{C/kg}$. (c) Thấp hơn khoảng 1,3 %. Bán kính hoặc từ trường nhiều khả năng là nguyên nhân.
:::

::: solution exr:mag-fine-beam
(a) Năng lượng cho $\tfrac12 m_\mathrm{e}v^2 = eV$, nên $v^2 = 2eV/m_\mathrm{e}$. Đường tròn cho $r = m_\mathrm{e}v/(eB)$, nên $v = eBr/m_\mathrm{e}$ và $v^2 = e^2B^2r^2/m_\mathrm{e}^2$. Cho hai biểu thức bằng nhau và chia cho $e/m_\mathrm{e}$: $e/m_\mathrm{e} = 2V/(B^2r^2)$.

(b) $r = \qty{0.060}{m}$, nên $e/m_\mathrm{e} = 2 \times \qty{200}{V}/((\qty{0.80e-3}{T})^2 \times (\qty{0.060}{m})^2) = \qty{1.74e11}{C/kg}$.

(c) Giá trị trong bảng hằng số là $e/m_\mathrm{e} = \qty{1.759e11}{C/kg}$, nên kết quả thấp hơn 1,3 %. $B$ và $r$ có mặt dưới dạng bình phương, nên một sai số 0,7 % ở một trong hai đại lượng là đủ gây ra toàn bộ độ chênh lệch. Đường kính của một đường tròn phát sáng, đọc trên một thước chia độ đặt bên ngoài lớp thuỷ tinh, khó đo chính xác hơn một milimét, tức là 0,8 %. Từ trường của các cuộn dây cũng không hoàn toàn đều.
:::

::: answer exr:mag-alpha-proton
(a) $f_\alpha/f_\mathrm{p} = 1/2$. (b) Các bán kính bằng nhau. (c) $r_\alpha/r_\mathrm{p} = 2$.
:::

::: solution exr:mag-alpha-proton
(a) Theo @eq:mag-cyclotron, $f = qB/(2\pi m)$ tỉ lệ với $q/m$. Tỉ số là $(2e/4m_\mathrm{p})/(e/m_\mathrm{p}) = 1/2$.

(b) $p = mv = \sqrt{2mK}$, nên $r = \sqrt{2mK}/(qB)$. Tỉ số là $\sqrt{4}/2 = 1$.

(c) $r = mv/(qB)$ tỉ lệ với $m/q$. Tỉ số là $4/2 = 2$.
:::

::: answer exr:mag-helix-pitch
(a) $\qty{3.0}{cm}$. (b) $\qty{7.1e-8}{s}$. (c) $\qty{11}{cm}$.
:::

::: solution exr:mag-helix-pitch
$v_\perp = v\sin 60^\circ = \qty{2.60e6}{m/s}$ và $v_\parallel = v\cos 60^\circ = \qty{1.5e6}{m/s}$.

(a) $r = m_\mathrm{e}v_\perp/(eB) = \const[4]{m_e} \times \qty{2.60e6}{m/s}/(\const[4]{e} \times \qty{0.50e-3}{T}) = \qty{3.0}{cm}$.

(b) $T = 2\pi m_\mathrm{e}/(eB) = \qty{7.1e-8}{s}$.

(c) Theo @eq:mag-pitch, $d = v_\parallel T = \qty{1.5e6}{m/s} \times \qty{7.14e-8}{s} = \qty{11}{cm}$.
:::

::: answer exr:mag-carbon
(a) $\qty{1.0e5}{m/s}$. (b) $\qty{6.2}{cm}$ và $\qty{7.3}{cm}$. (c) $\qty{1.0}{cm}$.
:::

::: solution exr:mag-carbon
(a) Theo @eq:mag-selector, $v = E/B = \qty{4.0e4}{V/m}/\qty{0.40}{T} = \qty{1.0e5}{m/s}$.

(b) Mỗi ion rơi xuống ở khoảng cách $2r = 2mv/(eB)$ tính từ khe. Với carbon-12, $m = 12{,}000 \times \const[4]{m_u} = \qty{1.993e-26}{kg}$, và
$$ 2r = \frac{2 \times \qty{1.993e-26}{kg} \times \qty{1.0e5}{m/s}}{\const[4]{e} \times \qty{0.40}{T}} = \qty{6.22}{cm} . $$
Với carbon-14, khoảng cách lớn hơn theo tỉ số $14{,}003/12{,}000$: $\qty{7.26}{cm}$.

(c) $\qty{7.26}{cm} - \qty{6.22}{cm} = \qty{1.04}{cm}$.
:::

::: answer exr:mag-medical-cyclotron
(a) $\qty{29}{MHz}$. (b) $\qty{0.32}{m}$. (c) Khoảng 225 vòng. (d) Giảm tần số khi các proton tăng tốc, hoặc làm cho từ trường tăng theo bán kính.
:::

::: solution exr:mag-medical-cyclotron
(a) $f = eB/(2\pi m_\mathrm{p}) = \const[4]{e} \times \qty{1.9}{T}/(2\pi \times \const[4]{m_p}) = \qty{29}{MHz}$.

(b) $K = \qty{18}{MeV} = \qty{2.88e-12}{J}$, nên $v = \sqrt{2K/m_\mathrm{p}} = \qty{5.87e7}{m/s}$ và $R = m_\mathrm{p}v/(eB) = \qty{0.32}{m}$. Nam châm chỉ cần đường kính khoảng $\qty{0.7}{m}$, nên máy vừa trong một phòng của bệnh viện.

(c) Mỗi vòng cho $2 \times \qty{40}{keV} = \qty{80}{keV}$, nên $\qty{18}{MeV}/\qty{80}{keV} = 225$ vòng.

(d) Khi chu kì tăng, các proton tới khe ngày càng muộn hơn, và sau một số vòng chúng gặp một điện áp làm chúng chậm lại. Một synchrocyclotron giảm tần số của điện áp trong khi mỗi chùm proton tăng tốc. Một cyclotron đẳng thời, loại thường dùng trong y tế, làm cho từ trường mạnh hơn một chút ở bán kính lớn hơn, để chu kì giữ nguyên trong mọi vòng.
:::

::: answer exr:mag-boris
(a) Tốc độ giữ bằng 1 với sai lệch cỡ $10^{-14}$. Bán kính là $1{,}031$ với $\Delta t = 0{,}5$ và $1{,}00001$ với $\Delta t = 0{,}01$. (c) Tốc độ trôi trung bình là $E/B = 1$ và chiều cao của các vòm là $2mE/(qB^2) = 2$. (d) Sự trôi có cùng chiều với cả hai dấu.
:::

::: hint exr:mag-boris
Viết một hàm thực hiện một bước và trả về vị trí và vận tốc mới. Ở câu (a), lấy tâm đường tròn là trung bình của nhiều vị trí trong một số nguyên vòng, và đo khoảng cách từ mỗi vị trí tới tâm đó. Ở câu (c), chia quãng đường theo trục $x$ cho thời gian.
:::

::: solution exr:mag-boris
Chương trình `examples/E1/boris` làm cả bốn câu. Bước của nó là đoạn mã dưới đây; các vectơ có các phương thức `Add`, `Scale`, `Cross` và `Norm`.

```go file=examples/E1/boris/boris.go region=step
vm := v.Add(e.Scale(qm * dt / 2)) // the first half of the electric kick
t := b.Scale(qm * dt / 2)
s := t.Scale(2 / (1 + t.Norm()*t.Norm()))
vp := vm.Add(vm.Cross(t))
v = vm.Add(vp.Cross(s))         // the turn about b, which keeps the speed
v = v.Add(e.Scale(qm * dt / 2)) // the second half of the electric kick
return x.Add(v.Scale(dt)), v
```

(a) Hàm `Circle` theo dõi điện tích trong 1000 vòng trọn. Tốc độ lệch khỏi 1 ít hơn $10^{-13}$, với mỗi bước. Phép quay của bước Boris không làm thay đổi độ dài của vận tốc, dù bước lớn hay nhỏ, nên tốc độ chỉ thay đổi do sai số làm tròn của máy tính. Các điểm nằm trên một đường tròn, nhưng bán kính của nó là $\sqrt{1 + (\Delta t/2)^2}$: $1{,}031$ với $\Delta t = 0{,}5$ và $1{,}00001$ với $\Delta t = 0{,}01$. Sai số giảm theo bình phương của bước. Ngược lại, phương pháp Euler làm tốc độ tăng lên sau mỗi bước, và điện tích đi theo đường xoắn ra ngoài.

(b) Đường đi là một dãy vòm, đường cycloid của @fig:mag-crossed-fields. Điện tích dừng lại ở đáy của mỗi vòm.

(c) Hàm `Drift` cho tốc độ trung bình $1{,}000$ theo trục $x$, bằng $E/B$, và chiều cao $2{,}000$, bằng $2mE/(qB^2)$.

(d) Với $q/m = -1$, các vòm treo bên dưới trục, nhưng sự trôi vẫn theo chiều $+x$, với cùng tốc độ. Vận tốc trôi $\mathbf{E}\times\mathbf{B}/B^2$ không phụ thuộc vào điện tích.
:::

::: answer exr:mag-rails
(a) $\qty{0.30}{N}$, dọc theo các thanh ray, hướng ra xa bộ pin. (b) $\qty{6.0}{m/s^2}$. (c) Có, với $a = \qty{2.1}{m/s^2}$.
:::

::: solution exr:mag-rails
(a) Dòng điện trong thanh kim loại hướng xuống phía dưới trang giấy, $-\hat{\mathbf{y}}$, và từ trường hướng vào trong trang giấy, $-\hat{\mathbf{z}}$. Lực có chiều $(-\hat{\mathbf{y}})\times(-\hat{\mathbf{z}}) = \hat{\mathbf{x}}$, sang phải, ra xa bộ pin. Độ lớn của nó là $I\ell B = \qty{5.0}{A} \times \qty{0.20}{m} \times \qty{0.30}{T} = \qty{0.30}{N}$.

(b) $a = F/m = \qty{0.30}{N}/\qty{0.050}{kg} = \qty{6.0}{m/s^2}$.

(c) Lực ma sát lớn nhất là $\mu mg = 0{,}40 \times \qty{0.050}{kg} \times \const{g} = \qty{0.20}{N}$. Lực này nhỏ hơn $\qty{0.30}{N}$, nên thanh kim loại chuyển động, với $a = (\qty{0.30}{N} - \qty{0.196}{N})/\qty{0.050}{kg} = \qty{2.1}{m/s^2}$. Khi thanh tăng tốc, trong thanh xuất hiện một điện áp cảm ứng làm dòng điện nhỏ đi. Chương 9 giải thích điều này.
:::

::: answer exr:mag-float-wire
(a) $\qty{0.069}{N}$. (b) $\qty{1.4e3}{A}$. (c) Không.
:::

::: solution exr:mag-float-wire
(a) Tiết diện là $\pi(\qty{0.50e-3}{m})^2 = \qty{7.85e-7}{m^2}$, nên một mét dây có khối lượng $\qty{8960}{kg/m^3} \times \qty{7.85e-7}{m^2} \times \qty{1}{m} = \qty{7.0e-3}{kg}$ và trọng lượng $F_\mathrm{g} = \qty{0.069}{N}$.

(b) $I = F_\mathrm{g}/(\ell B) = \qty{0.069}{N}/(\qty{1}{m} \times \qty{50e-6}{T}) = \qty{1.4e3}{A}$.

(c) Không. Dòng điện này lớn gấp khoảng một trăm lần mức dây có thể chịu được; dây sẽ nóng chảy trong một phần nhỏ của giây. Từ trường Trái Đất quá yếu để làm việc này. Với từ trường của một nam châm vĩnh cửu mạnh, khoảng $\qty{0.5}{T}$, dòng điện chỉ cần $\qty{0.14}{A}$.
:::

::: answer exr:mag-half-circle
(a) $\mathrm{d}\mathbf{F} = IRB(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi$. (b) $\mathbf{F} = 2IRB\,\hat{\mathbf{y}}$. (d) $-2IRB\,\hat{\mathbf{y}}$ trên dây thẳng, và bằng không trên vòng dây.
:::

::: hint exr:mag-half-circle
Điểm tại góc $\phi$ là $R(\cos\phi, \sin\phi, 0)$. Lấy đạo hàm của nó theo $\phi$ để có $\mathrm{d}\boldsymbol{\ell}$, và dùng $\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -\hat{\mathbf{y}}$ và $\hat{\mathbf{y}}\times\hat{\mathbf{z}} = \hat{\mathbf{x}}$.
:::

::: solution exr:mag-half-circle
(a) Điểm tại góc $\phi$ là $R(\cos\phi, \sin\phi, 0)$. Khi $\phi$ tăng, dòng điện đi theo $\mathrm{d}\boldsymbol{\ell} = R(-\sin\phi, \cos\phi, 0)\,\mathrm{d}\phi$. Khi đó
$$ \mathrm{d}\boldsymbol{\ell}\times\hat{\mathbf{z}} = R(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi , \qquad \mathrm{d}\mathbf{F} = IRB(\cos\phi, \sin\phi, 0)\,\mathrm{d}\phi . $$
Mỗi phần lực hướng thẳng ra xa tâm.

(b) $\int_0^\pi \cos\phi\,\mathrm{d}\phi = 0$ và $\int_0^\pi \sin\phi\,\mathrm{d}\phi = 2$, nên $\mathbf{F} = 2IRB\,\hat{\mathbf{y}}$. Các thành phần $x$ của các lực trên hai nửa cung triệt tiêu nhau.

(c) Dây thẳng từ $(R, 0)$ tới $(-R, 0)$ là $\boldsymbol{\ell}_{ab} = (-2R, 0, 0)$, và @eq:mag-curved-wire cho $I\boldsymbol{\ell}_{ab}\times\mathbf{B} = I(-2R)B\,\hat{\mathbf{x}}\times\hat{\mathbf{z}} = 2IRB\,\hat{\mathbf{y}}$, đúng như trên.

(d) Dây thẳng mang dòng điện theo chiều $+\hat{\mathbf{x}}$, nên lực tác dụng lên nó là $I(2R)B\,\hat{\mathbf{x}}\times\hat{\mathbf{z}} = -2IRB\,\hat{\mathbf{y}}$. Hợp lực tác dụng lên vòng dây bằng không, như @eq:mag-closed-loop cho biết.
:::

::: answer exr:mag-voice-coil
(a) $\qty{2.1}{m}$. (b) 18 vòng. (c) Chẳng hạn, khối lượng của cuộn dây.
:::

::: solution exr:mag-voice-coil
(a) Ở mọi chỗ, dây vuông góc với từ trường hướng theo bán kính, nên $F = I\ell B$ và $\ell = F/(IB) = \qty{5.0}{N}/(\qty{2.0}{A} \times \qty{1.2}{T}) = \qty{2.1}{m}$.

(b) Một vòng có độ dài $2\pi \times \qty{0.019}{m} = \qty{0.119}{m}$, nên $N = \qty{2.08}{m}/\qty{0.119}{m} = 17{,}5$. Lấy 18 vòng.

(c) Nhiều vòng hơn làm cuộn dây nặng hơn, nên một phần của lực lớn hơn chỉ dùng để làm khối lượng lớn hơn chuyển động, và màng loa phản ứng chậm hơn với các nốt cao. Dây dài hơn cũng có điện trở lớn hơn, nên nó biến nhiều công suất hơn thành nhiệt, và có độ tự cảm lớn hơn, làm dòng điện nhỏ đi ở tần số cao. Một cuộn dây nhiều vòng hơn cũng cao hơn, và các vòng trên cùng và dưới cùng của nó ra khỏi khe, nơi từ trường mạnh.
:::
