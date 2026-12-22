---
title: Lời giải
source: content/E1-electricity-and-magnetism/07-magnetic-field/solutions.md
source_hash: "3f7c2de8"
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

::: answer chk:mag-torque
1. Hướng lên, ra khỏi mặt bàn, theo quy tắc bàn tay phải.
2. Mômen hướng lên và $\mathbf{B}$ hướng về phía bắc, nên mômen lực $\mathbf{m}\times\mathbf{B}$ hướng về phía tây. Vòng dây quay quanh một trục đông tây cho tới khi mômen của nó hướng về phía bắc: mép phía bắc của nó đi xuống và mép phía nam đi lên.
3. Mômen lực $NIAB\sin\theta$ tăng tỉ lệ với $N$, nên cuộn dây 20 vòng chịu mômen lực gấp đôi.
4. Không có bộ góp, mômen lực đổi dấu mỗi lần mômen từ đi qua hướng của $\mathbf{B}$. Cuộn dây dao động quanh vị trí này và dừng lại ở đó. Bộ góp đổi chiều dòng điện tại vị trí này, để mômen lực giữ một dấu.
5. Với một từ trường xuyên tâm, mặt phẳng của cuộn dây nằm dọc theo $\mathbf{B}$ ở mọi góc, nên mômen lực bằng $NIAB$ ở mọi góc. Khi đó góc mà tại đó lò xo giữ cuộn dây dừng lại tỉ lệ với cường độ dòng điện, và thang đo là tuyến tính.
:::

::: answer chk:mag-hall
1. Lực từ tác dụng lên các hạt tải điện đổi chiều, nên chúng tập trung ở mép kia, và điện áp Hall đổi dấu.
2. Dòng điện do các điện tích dương mang, hoặc xử sự như thể vậy: đó là các lỗ trống, như trong một chất bán dẫn loại p hoặc trong nhôm khi từ trường mạnh.
3. $V_\mathrm{H} = IB/(nqh)$ lớn khi $n$ và $h$ nhỏ. Một lớp mỏng chất bán dẫn có số hạt tải điện ít hơn đồng một triệu lần, nên điện áp của nó đủ lớn để đọc được. Một miếng đồng dày chỉ cho vài micrôvôn hoặc ít hơn.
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

(d) $v = \qty{3.61e5}{m/s}$, $B = \qty{0.50}{T}$ và $\mathbf{v}\cdot\mathbf{B} = \qty{1.2e5}{T m/s}$, nên $\cos\theta = 1{,}2/(\sqrt{13} \times 0{,}50) = 0{,}666$ và $\theta = 48^\circ$. Khi đó $evB\sin\theta = \const[4]{e} \times \qty{3.61e5}{m/s} \times \qty{0.50}{T} \times 0{,}746 = \qty{2.2e-14}{N}$, đúng như trên.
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

(c) Giá trị trong bảng hằng số là $e/m_\mathrm{e} = \qty{1.759e11}{C/kg}$, nên kết quả thấp hơn 1,3 %. $B$ và $r$ có mặt dưới dạng bình phương, nên một sai số 0,7 % ở một trong hai đại lượng là đủ gây ra toàn bộ độ chênh lệch. Đường kính của một đường tròn phát sáng, đọc trên một thước chia độ đặt bên ngoài lớp thủy tinh, khó đo chính xác hơn một milimét, tức là 0,8 %. Từ trường của các cuộn dây cũng không hoàn toàn đều.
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
(a) $\qty{3.0}{cm}$. (b) $\qty{7.1e-8}{s}$. (c) Các bước xoắn là $\qty{11}{cm}$ và $\qty{19}{cm}$, và hai electron cách nhau $\qty{7.8}{cm}$.
:::

::: solution exr:mag-helix-pitch
$v_\perp = v\sin 60^\circ = \qty{2.60e6}{m/s}$ và $v_\parallel = v\cos 60^\circ = \qty{1.5e6}{m/s}$.

(a) $r = m_\mathrm{e}v_\perp/(eB) = \const[4]{m_e} \times \qty{2.60e6}{m/s}/(\const[4]{e} \times \qty{0.50e-3}{T}) = \qty{3.0}{cm}$.

(b) $T = 2\pi m_\mathrm{e}/(eB) = \qty{7.1e-8}{s}$.

(c) Chu kì $T = 2\pi m_\mathrm{e}/(eB)$ không phụ thuộc vào tốc độ hay vào góc, nên nó như nhau với cả hai electron. Nhìn dọc theo từ trường, mỗi electron đi hết một vòng của một đường tròn qua điểm xuất phát trong thời gian $T$, nên sau một vòng cả hai lại nằm trên đường sức từ đi qua điểm xuất phát. Theo @eq:mag-pitch, khi đó electron thứ nhất ở cách điểm xuất phát $d_1 = v_\parallel T = \qty{1.5e6}{m/s} \times \qty{7.14e-8}{s} = \qty{11}{cm}$. Electron thứ hai có $v_\parallel = v\cos 30^\circ = \qty{2.60e6}{m/s}$, nên $d_2 = \qty{2.60e6}{m/s} \times \qty{7.14e-8}{s} = \qty{19}{cm}$. Hai electron cách nhau $d_2 - d_1 = v(\cos 30^\circ - \cos 60^\circ)T = \qty{3.0e6}{m/s} \times 0{,}366 \times \qty{7.14e-8}{s} = \qty{7.8}{cm}$, trên cùng một đường sức từ. Các electron rời một điểm theo những góc nhỏ so với từ trường có $v_\parallel$ gần như bằng nhau, nên sau một vòng chúng lại gặp nhau gần một điểm của đường sức từ. Bằng cách này, một từ trường đều hội tụ một chùm electron.
:::

::: answer exr:mag-carbon
(a) $\qty{1.0e5}{m/s}$. (b) $\qty{6.2}{cm}$ và $\qty{7.3}{cm}$. (c) Gần khe hơn carbon-12 một đoạn $\qty{0.039}{mm}$. Khối phổ kế đo $m/q$.
:::

::: solution exr:mag-carbon
(a) Theo @eq:mag-selector, $v = E/B = \qty{4.0e4}{V/m}/\qty{0.40}{T} = \qty{1.0e5}{m/s}$.

(b) Mỗi ion rơi xuống ở khoảng cách $2r = 2mv/(eB)$ tính từ khe. Với carbon-12, $m = 12{,}000 \times \const[4]{m_u} = \qty{1.993e-26}{kg}$, và
$$ 2r = \frac{2 \times \qty{1.993e-26}{kg} \times \qty{1.0e5}{m/s}}{\const[4]{e} \times \qty{0.40}{T}} = \qty{6.22}{cm} . $$
Với carbon-14, khoảng cách lớn hơn theo tỉ số $14{,}003/12{,}000$: $\qty{7.26}{cm}$.

(c) Bộ lọc cho đi qua tốc độ $E/B$ với mọi điện tích. Trong từ trường, ion magie có $2r = 2mv/(2eB) = 2(m/2)v/(eB)$. Vậy nó rơi xuống ở chỗ mà một ion có khối lượng $23{,}985/2 = \qty{11.9925}{u}$ và điện tích $e$ sẽ rơi xuống. Khối lượng này nhỏ hơn khối lượng của carbon-12 là $\qty{0.0075}{u}$, nên ion magie rơi xuống gần khe hơn một đoạn $2 \times 0{,}0075 \times \const[4]{m_u} \times \qty{1.0e5}{m/s}/(\const[4]{e} \times \qty{0.40}{T}) = \qty{0.039}{mm}$. Khối phổ kế đo tỉ số $m/q$, chứ không đo khối lượng. Để phân biệt hai loại ion này, nó phải phân giải được một độ chênh lệch 6 phần vạn.
:::

::: answer exr:mag-medical-cyclotron
(a) $\qty{29}{MHz}$. (b) $\qty{0.32}{m}$. (c) Khoảng 225 vòng. (d) Khoảng hai chu kì. Giảm tần số khi các proton tăng tốc, hoặc làm cho từ trường tăng theo bán kính.
:::

::: solution exr:mag-medical-cyclotron
(a) $f = eB/(2\pi m_\mathrm{p}) = \const[4]{e} \times \qty{1.9}{T}/(2\pi \times \const[4]{m_p}) = \qty{29}{MHz}$.

(b) $K = \qty{18}{MeV} = \qty{2.88e-12}{J}$, nên $v = \sqrt{2K/m_\mathrm{p}} = \qty{5.87e7}{m/s}$ và $R = m_\mathrm{p}v/(eB) = \qty{0.32}{m}$. Nam châm chỉ cần đường kính khoảng $\qty{0.7}{m}$, nên máy vừa trong một phòng của bệnh viện.

(c) Mỗi vòng cho $2 \times \qty{40}{keV} = \qty{80}{keV}$, nên $\qty{18}{MeV}/\qty{80}{keV} = 225$ vòng.

(d) Năng lượng tăng thêm cùng một lượng trong mỗi vòng, nên ở vòng thứ $n$ chu kì dài thêm khoảng $0{,}02 \times n/225$ lần giá trị ban đầu của nó. Các độ trễ cộng lại thành $0{,}02 \times (1 + 2 + \dots + 225)/225 = 0{,}02 \times 113 = 2{,}3$ chu kì, nên proton bị chậm khoảng hai chu kì. Một proton đi qua khe lần đầu đúng lúc điện áp cực đại sẽ trễ một phần tư chu kì sau khoảng 75 vòng, khi $0{,}02 \times n^2/(2 \times 225) = 1/4$. Lúc đó điện áp bằng không, và ở các vòng sau điện áp làm proton chậm lại. Một synchrocyclotron giảm tần số của điện áp trong khi mỗi chùm proton tăng tốc. Một cyclotron đẳng thời, loại thường dùng trong y tế, làm cho từ trường mạnh hơn một chút ở bán kính lớn hơn, để chu kì giữ nguyên trong mọi vòng.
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

(c) Lực ma sát lớn nhất là $\mu mg = 0{,}40 \times \qty{0.050}{kg} \times \const{g} = \qty{0.196}{N}$. Lực này nhỏ hơn $\qty{0.30}{N}$, nên thanh kim loại chuyển động, với $a = (\qty{0.30}{N} - \qty{0.196}{N})/\qty{0.050}{kg} = \qty{2.1}{m/s^2}$. Khi thanh tăng tốc, trong thanh xuất hiện một điện áp cảm ứng làm dòng điện nhỏ đi. Chương 10 giải thích điều này.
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

::: answer exr:mag-any-loop
(a) và (b) $\boldsymbol{\tau} = IA\,\hat{\mathbf{n}}\times\mathbf{B}$, giống như @eq:mag-torque. (c) Lực bằng không.
:::

::: hint exr:mag-any-loop
Ở câu (b), mỗi dải có mômen $I\,\mathrm{d}A\,\hat{\mathbf{n}}$ với cùng một $\hat{\mathbf{n}}$, và diện tích của các dải cộng lại bằng $A$. Ở câu (c), mỗi hình chữ nhật không chịu hợp lực nào trong một từ trường đều.
:::

::: solution exr:mag-any-loop
(a) Hai dải kề nhau có chung một cạnh. Dòng điện chạy quanh cả hai dải theo cùng một chiều, chẳng hạn ngược chiều kim đồng hồ. Trên cạnh chung, dòng điện của dải bên trái chạy theo một chiều, và dòng điện của dải bên phải chạy theo chiều kia (@fig:mag-exr-any-loop). Hai dòng điện bằng nhau và ngược chiều, nên trên cạnh này chúng cộng lại bằng không, và các lực tác dụng lên chúng cũng vậy. Phần còn lại là dòng điện trên các cạnh ngoài, tạo thành mép của vòng dây. Vậy các dải gộp lại chính là vòng dây.

(b) Mỗi dải là một hình chữ nhật có diện tích $\mathrm{d}A$, với mômen $I\,\mathrm{d}A\,\hat{\mathbf{n}}$, nên theo @der:mag-loop-torque mômen lực tác dụng lên nó là $\mathrm{d}\boldsymbol{\tau} = I\,\mathrm{d}A\,\hat{\mathbf{n}}\times\mathbf{B}$. Mọi dải có cùng $\hat{\mathbf{n}}$, nên
$$ \boldsymbol{\tau} = \sum I\,\mathrm{d}A\,\hat{\mathbf{n}}\times\mathbf{B} = I\Big(\sum \mathrm{d}A\Big)\hat{\mathbf{n}}\times\mathbf{B} = IA\,\hat{\mathbf{n}}\times\mathbf{B} . $$
Hai đầu của các dải không hoàn toàn thẳng, nhưng khi các dải càng mảnh thì sai số càng tiến tới không.

(c) Mỗi hình chữ nhật là một vòng dây kín trong một từ trường đều, nên lực tác dụng lên nó bằng không (@prop:mag-closed-loop), và tổng của các số không bằng không.
:::

::: answer exr:mag-galvanometer
(a) $0{,}52$ rad, tức là $30^\circ$. (b) $\qty{1.5e-4}{A}$, tức là $\qty{150}{\mu A}$. (c) $54^\circ$.
:::

::: solution exr:mag-galvanometer
Diện tích là $A = \qty{1.2e-2}{m} \times \qty{1.8e-2}{m} = \qty{2.16e-4}{m^2}$, nên $NAB = 120 \times \qty{2.16e-4}{m^2} \times \qty{0.20}{T} = \qty{5.18e-3}{m^2 T}$.

(a) Theo @eq:mag-galvanometer, $\varphi = NABI/k_\mathrm{t} = \qty{5.18e-3}{m^2 T} \times \qty{5.0e-5}{A}/\qty{5.0e-7}{N m/rad} = 0{,}52$ rad $= 30^\circ$.

(b) $I = k_\mathrm{t}\varphi/(NAB) = \qty{5.0e-7}{N m/rad} \times (\pi/2)/\qty{5.18e-3}{m^2 T} = \qty{1.5e-4}{A}$.

(c) Cuộn dây dừng lại ở vị trí mà $NIAB\cos\varphi = k_\mathrm{t}\varphi$, nên $\varphi/\cos\varphi = NIAB/k_\mathrm{t} = \pi/2$. Thử dần, ta được $\varphi = 0{,}934$ rad $= 54^\circ$, chứ không phải $90^\circ$. Mômen lực của từ trường nhỏ dần khi cuộn dây quay, nên những bước tăng bằng nhau của dòng điện cho những bước tăng ngày càng nhỏ của góc quay, và các vạch chia dồn lại ở đầu trên của thang đo. Cuộn dây không bao giờ tới được $90^\circ$, nơi mômen lực của từ trường bằng không.
:::

::: answer exr:mag-bohr-magneton
(a) $\const[4]{mu_B}$, tức là $\mathrm{A\,m^2}$. (b) $\qty{1.85e-23}{J}$, tức là $\qty{1.16e-4}{eV}$. (c) $k_\mathrm{B}T = \qty{0.026}{eV}$, lớn hơn khoảng 220 lần.
:::

::: solution exr:mag-bohr-magneton
(a) $e\hbar/(2m_\mathrm{e}) = \const[4]{e} \times \const[4]{hbar}/(2 \times \const[4]{m_e}) = \const[4]{mu_B}$. Đơn vị là $\mathrm{C\,J\,s/kg}$. Với $\qty{1}{T} = \qty{1}{N/(A m)}$, ta có $\qty{1}{J/T} = \qty{1}{A m^2}$, là đơn vị của mômen từ.

(b) Theo @eq:mag-dipole-energy, năng lượng tăng từ $-\mu_\mathrm{B}B$ tới $+\mu_\mathrm{B}B$, nên công là $2\mu_\mathrm{B}B = \qty{1.85e-23}{J}$. Chia cho $\const[4]{e}$, ta được $\qty{1.16e-4}{eV}$.

(c) $k_\mathrm{B}T = \const[4]{k_B} \times \qty{300}{K} = \qty{4.14e-21}{J} = \qty{0.0259}{eV}$, lớn hơn năng lượng ở câu (b) khoảng 220 lần. Va chạm giữa các nguyên tử làm quay các mômen của chúng mạnh hơn nhiều so với từ trường. Một từ trường $\qty{1}{T}$ chỉ làm một phần nhỏ các mômen xếp thẳng hàng ở nhiệt độ phòng, nên từ tính của phần lớn các vật liệu là yếu. Chương 9 quay lại vấn đề này.
:::

::: answer exr:mag-spinning-ring
(a) $I = Q\omega/(2\pi)$, nên $m = I\pi R^2 = Q\omega R^2/2$. (b) $m/L = Q/(2M)$. (c) Cùng tỉ số như @eq:mag-orbit-moment, với $Q$ và $M$ thay cho $e$ và $m_\mathrm{e}$.
:::

::: solution exr:mag-spinning-ring
(a) Vành quay một vòng trong thời gian $2\pi/\omega$, và toàn bộ điện tích $Q$ của nó đi qua một điểm cố định trong thời gian này, nên cường độ dòng điện là $I = Q\omega/(2\pi)$. Vành bao quanh diện tích $\pi R^2$, nên $m = I\pi R^2 = Q\omega R^2/2$.

(b) Toàn bộ khối lượng nằm ở khoảng cách $R$ tới trục, nên mômen động lượng là $L = MR^2\omega$, và $m/L = (Q\omega R^2/2)/(MR^2\omega) = Q/(2M)$.

(c) Với electron, $Q = e$ và $M = m_\mathrm{e}$, ta được $e/(2m_\mathrm{e})$, là tỉ số của @eq:mag-orbit-moment. Cả $m$ và $L$ đều tăng theo $R^2\omega$, nên bán kính và tốc độ bị triệt tiêu. Cùng tỉ số đó đúng cho mọi vật có điện tích và khối lượng phân bố theo cùng một cách, chẳng hạn một quả cầu quay có điện tích phân bố bên trong nó giống như khối lượng.
:::

::: answer exr:mag-compass-period
(a) $T = 2\pi\sqrt{J/(mH)}$. (b) $\qty{0.82}{s}$. (c) $\qty{1.15}{s}$. (d) $H_1/H_2 = T_2^2/T_1^2$.
:::

::: hint exr:mag-compass-period
Ở câu (a), dùng @eq:mag-torque với $\sin\theta \approx \theta$, và phương trình của chuyển động quay $J\,\mathrm{d}^2\theta/\mathrm{d}t^2 = \tau$, có cùng dạng với phương trình của một vật nặng gắn vào lò xo. Ở câu (b), coi kim là một thanh mảnh quay quanh tâm của nó, $J = ML^2/12$.
:::

::: solution exr:mag-compass-period
(a) Mômen từ của kim hướng dọc theo kim, hợp với $\mathbf{H}$ góc $\theta$. Theo @eq:mag-torque, mômen lực có độ lớn $mH\sin\theta$ và quay kim trở lại về phía bắc, nên $\tau = -mH\sin\theta \approx -mH\theta$ với một góc nhỏ. Khi đó $J\,\mathrm{d}^2\theta/\mathrm{d}t^2 = -mH\theta$. Đây là phương trình của dao động điều hòa với $\omega^2 = mH/J$, nên chu kì là $T = 2\pi/\omega = 2\pi\sqrt{J/(mH)}$.

(b) $J = ML^2/12 = \qty{7.0e-5}{kg} \times (\qty{0.030}{m})^2/12 = \qty{5.25e-9}{kg m^2}$. Khi đó $mH = \qty{8.0e-3}{A m^2} \times \qty{38.8e-6}{T} = \qty{3.10e-7}{N m}$, và $T = 2\pi\sqrt{\qty{5.25e-9}{kg m^2}/\qty{3.10e-7}{N m}} = \qty{0.82}{s}$.

(c) $T$ tăng theo $1/\sqrt{H}$, nên ở London $T = \qty{0.817}{s} \times \sqrt{38{,}8/19{,}6} = \qty{1.15}{s}$.

(d) Với cùng một kim, $J$ và $m$ như nhau ở cả hai nơi, nên $T^2H = 4\pi^2J/m$ như nhau, và $H_1/H_2 = T_2^2/T_1^2$. Gauss đã làm như vậy vào những năm 1830, rồi tìm cả $m$, để cho $H$ theo đơn vị tuyệt đối. Phương pháp này chỉ cần một chiếc đồng hồ, miễn là kim giữ nguyên mômen của nó.
:::

::: answer exr:mag-car-motor
(a) Khoảng $\qty{4}{kN}$. (b) Khoảng $\qty{10}{m}$. (c) Khoảng $\qty{190}{kW}$.
:::

::: solution exr:mag-car-motor
(a) Mômen lực bằng lực ở vành nhân với bán kính, nên $F \approx \qty{300}{N m}/\qty{0.08}{m} = \qty{3750}{N} \approx \qty{4e3}{N}$, bằng trọng lượng của khoảng 400 kilôgam.

(b) Các dây vuông góc với từ trường, nên lực tác dụng lên một đoạn dây dài $\ell$ là $I\ell B$, và tổng độ dài là $\ell \approx F/(IB) = \qty{3750}{N}/(\qty{300}{A} \times \qty{1}{T}) = \qty{12.5}{m}$, tức là khoảng $\qty{10}{m}$ nếu chỉ lấy một chữ số. Các động cơ thực có chừng ấy dây đồng trong các rãnh của chúng, quấn thành nhiều vòng.

(c) $\omega = 2\pi \times 6000/(\qty{60}{s}) = \qty{628}{rad/s}$, và $P = \tau\omega = \qty{300}{N m} \times \qty{628}{rad/s} \approx \qty{1.9e5}{W}$, là công suất của một chiếc ô tô cỡ này.
:::

::: answer exr:mag-hall-semiconductor
(a) Loại p. (b) $\qty{2.1e21}{m^-3}$. (c) $\qty{15}{m/s}$. (d) Số hạt tải điện ít hơn khoảng $4 \times 10^7$ lần, với tốc độ trôi lớn hơn khoảng $2 \times 10^4$ lần.
:::

::: solution exr:mag-hall-semiconductor
(a) Các hạt tải điện dương, tức là các lỗ trống, tạo nên một chất bán dẫn loại p.

(b) Từ @eq:mag-hall-voltage, với độ dày $h$, $n = IB/(ehV_\mathrm{H}) = \qty{5.0e-3}{A} \times \qty{0.40}{T}/(\const[4]{e} \times \qty{5.0e-4}{m} \times \qty{0.012}{V}) = \qty{2.1e21}{m^-3}$.

(c) Ở trạng thái dừng $E_\mathrm{H} = v_\mathrm{d}B$ với $E_\mathrm{H} = V_\mathrm{H}/w$, nên $v_\mathrm{d} = V_\mathrm{H}/(wB) = \qty{0.012}{V}/(\qty{2.0e-3}{m} \times \qty{0.40}{T}) = \qty{15}{m/s}$.

(d) $\qty{8.5e28}{m^-3}/\qty{2.1e21}{m^-3} = 4 \times 10^7$. Tốc độ trôi trong @ex:mag-hall-copper là $\qty{7.3e-4}{m/s}$, nên các hạt tải điện ở đây trôi nhanh hơn $2 \times 10^4$ lần, với một dòng điện nhỏ hơn nhiều. Khi có ít hạt tải điện, chúng phải chuyển động nhanh để mang được một dòng điện.
:::

::: answer exr:mag-hall-data
(a) $\qty{-62.6}{mV/T}$. (b) Âm, $n = \qty{1.0e21}{m^-3}$. (c) Xem lời giải.
:::

::: solution exr:mag-hall-data
(a) Phép khớp một đường thẳng bằng phương pháp bình phương tối thiểu cho hệ số góc $\qty{-62.6(2)}{mV/T}$ và tung độ gốc $\qty{0.31(5)}{mV}$.

(b) Điện áp Hall có dấu của các hạt tải điện, nên chúng mang điện âm: germani này là loại n. Theo @eq:mag-hall-voltage, hệ số góc là $k = V_\mathrm{H}/B = I/(nqh)$, nên $n = I/(|k|\,eh) = \qty{0.0100}{A}/(\qty{0.0626}{V/T} \times \const[4]{e} \times \qty{1.0e-3}{m}) = \qty{1.0e21}{m^-3}$.

(c) Dòng điện tạo ra một điện áp dọc theo dải theo định luật Ohm. Nếu một tiếp điểm nằm lệch lên trước tiếp điểm kia một chút dọc theo dải, vôn kế đo được một phần nhỏ của điện áp này. Phần đó phụ thuộc vào dòng điện và vị trí của các tiếp điểm, chứ không phụ thuộc vào $B$, nên nó dịch toàn bộ đường thẳng đi cùng một lượng. Khi từ trường đổi chiều, điện áp Hall đổi dấu nhưng phần này thì không. Một nửa hiệu của hai số đọc là điện áp Hall, không còn phần này.
:::

::: answer exr:mag-ss49e
(a) $\qty{15}{mT}$. (b) $\qty{0.35}{mT}$; không, từ trường của Trái Đất nhỏ hơn một bước. (c) Khoảng $\qty{120}{mT}$.
:::

::: solution exr:mag-ss49e
(a) $B = (\qty{2.71}{V} - \qty{2.50}{V})/(\qty{14}{mV/mT}) = \qty{210}{mV}/(\qty{14}{mV/mT}) = \qty{15}{mT}$.

(b) $\qty{4.9}{mV}/(\qty{14}{mV/mT}) = \qty{0.35}{mT}$. Từ trường của Trái Đất nằm giữa $\qty{0.025}{mT}$ và $\qty{0.065}{mT}$, chỉ bằng một phần nhỏ của một bước, nên Arduino không thấy được nó. Một đồng hồ vạn năng đọc được tới $\qty{0.1}{mV}$ thấy được các bước $\qty{7}{\mu T}$, đủ để thấy từ trường của Trái Đất nhưng không đủ để đo nó tốt.

(c) $(\qty{4.2}{V} - \qty{2.50}{V})/(\qty{14}{mV/mT}) = \qty{120}{mT}$. Một nam châm neodymi mạnh cho từ trường lớn hơn thế ở mặt của nó, nên ở đó cảm biến chỉ giá trị lớn nhất mà nó có thể chỉ.
:::

::: answer exr:mag-circle-fit
(b) $P = 52{,}8$, $Q = -16{,}2$ và $C = 743$, theo đơn vị micrôtesla; vậy $a = \qty{26.4}{\mu T}$, $b = \qty{-8.1}{\mu T}$ và $H = \qty{38.8}{\mu T}$.
:::

::: hint exr:mag-circle-fit
Ở câu (a), khai triển $(x - a)^2 + (y - b)^2 = H^2$. Ở câu (b), trừ từng cặp phương trình của các điểm để khử $C$. Ở câu (c), các ẩn chỉ có mặt trong tổng với bậc nhất, bên trong các bình phương.
:::

::: solution exr:mag-circle-fit
(a) $(x - a)^2 + (y - b)^2 = H^2$ cho $x^2 + y^2 = 2ax + 2by + (H^2 - a^2 - b^2)$.

(b) Tính theo micrôtesla, ba điểm cho
$$ 4316.65 = 65.2P - 8.1Q + C , \quad 699.25 = 7.0P + 25.5Q + C , \quad 1787.89 = 7.0P - 41.7Q + C . $$
Phương trình thứ hai trừ phương trình thứ ba cho $-1088{,}64 = 67{,}2Q$, nên $Q = -16{,}2$. Phương trình thứ nhất trừ phương trình thứ hai cho $3617{,}40 = 58{,}2P - 33{,}6Q = 58{,}2P + 544{,}32$, nên $P = 52{,}80$. Khi đó $C = 699{,}25 - 7{,}0 \times 52{,}80 + 25{,}5 \times 16{,}2 = 742{,}75$. Vậy $a = P/2 = 26{,}4$, $b = Q/2 = -8{,}1$, và $H = \sqrt{C + a^2 + b^2} = \sqrt{742{,}75 + 696{,}96 + 65{,}61} = 38{,}8$.

(c) Đại lượng $x^2 + y^2 - Px - Qy - C$ tuyến tính theo các ẩn $P$, $Q$ và $C$, cũng như $y - kx - c$ tuyến tính theo hệ số góc $k$ và tung độ gốc $c$ của một đường thẳng. Tổng các bình phương của nó là một hàm bậc hai của các ẩn, và giá trị nhỏ nhất của nó nằm ở chỗ ba đạo hàm bằng không. Điều này cho ba phương trình tuyến tính, giải được trong một bước, như với một đường thẳng. Một phép khớp trực tiếp theo các ẩn $a$, $b$ và $H$ không tuyến tính, và nó cần một giá trị đoán ban đầu và nhiều bước lặp.

(d) Các giá trị cực trị là bốn điểm bị độ tản mát ngẫu nhiên đẩy ra xa nhất, nên chúng làm đường tròn quá lớn. Một phép khớp dùng mọi điểm, và độ tản mát của mỗi điểm lệch vào hay lệch ra một cách ngẫu nhiên và triệt tiêu trong tổng. Với 600 điểm, phép khớp của bài thực hành cho $H$ lệch không quá $\qty{0.05}{\mu T}$ so với giá trị thật, trong khi các giá trị cực trị cho giá trị lớn hơn $\qty{0.8}{\mu T}$ (@ex:mag-lab-analysis).
:::

::: answer exr:mag-igrf-dip
(b) Lưỡng cực cho $22{,}6^\circ$ ở Hà Nội, $69{,}5^\circ$ ở London và $-8{,}6^\circ$ ở Nairobi; mô hình cho $31{,}9^\circ$, $66{,}5^\circ$ và $-22{,}5^\circ$. (c) Nairobi, lệch $13{,}9^\circ$.
:::

::: solution exr:mag-igrf-dip
(a) $\tan\delta = Z/H = 2B_\mathrm{e}\sin\lambda_\mathrm{m}/(B_\mathrm{e}\cos\lambda_\mathrm{m}) = 2\tan\lambda_\mathrm{m}$.

(b) Hà Nội: $\lambda_\mathrm{m} = 11{,}73^\circ$, nên $\tan\delta = 2 \times 0{,}2076 = 0{,}415$ và $\delta = 22{,}6^\circ$, so với $31{,}9^\circ$. London: $\lambda_\mathrm{m} = 53{,}16^\circ$, $\tan\delta = 2 \times 1{,}335 = 2{,}67$ và $\delta = 69{,}5^\circ$, so với $66{,}5^\circ$. Nairobi: $\lambda_\mathrm{m} = -4{,}33^\circ$, $\tan\delta = 2 \times (-0{,}0757) = -0{,}151$ và $\delta = -8{,}6^\circ$, so với $-22{,}5^\circ$.

(c) Độ chênh lệch ở cả 14 thành phố có trong @fig:mag-igrf-dip. Độ chênh lệch lớn nhất là ở Nairobi, $13{,}9^\circ$, và ở Sao Paulo và Cape Town độ chênh lệch vào khoảng $12^\circ$. Lưỡng cực cho đúng dấu và độ lớn gần đúng của góc từ khuynh ở mọi nơi, nên từ trường của Trái Đất chủ yếu là từ trường của một lưỡng cực. Nhưng những độ chênh lệch cỡ $10^\circ$ cho thấy nó còn có những phần khác, có quy mô nhỏ hơn, do dòng chảy trong lõi Trái Đất. Ở Nam Đại Tây Dương, từ trường cũng yếu một cách bất thường: Sao Paulo có $B$ nhỏ nhất trong bảng, $\qty{22.8}{\mu T}$.
:::

::: answer exr:mag-declination
(a) $\qty{0.44}{km}$ về phía đông. (b) Lệch $21{,}86^\circ$ về phía đông so với kim la bàn. (c) Góc từ thiên thay đổi từ năm này sang năm khác.
:::

::: solution exr:mag-declination
(a) Cô ấy đi $\qty{2.0}{km}$ dọc theo một đường thẳng lệch $12{,}80^\circ$ về phía đông so với hướng bắc địa lí, nên cô dừng lại cách đường thẳng chỉ hướng bắc địa lí $\qty{2.0}{km} \times \sin 12{,}80^\circ = \qty{0.44}{km}$ về phía đông, và cách điểm xuất phát $\qty{2.0}{km} \times \cos 12{,}80^\circ = \qty{1.95}{km}$ về phía bắc.

(b) Góc từ thiên âm nghĩa là kim chỉ lệch $21{,}86^\circ$ về phía tây so với hướng bắc địa lí. Khi đó hướng bắc địa lí lệch $21{,}86^\circ$ về phía đông so với kim.

(c) Từ trường của Trái Đất thay đổi chậm, vì dòng chảy trong lõi Trái Đất thay đổi. Góc từ thiên tại một nơi thay đổi tới vài phần mười độ mỗi năm, nên một bản đồ cho góc từ thiên của một năm, thường kèm theo mức thay đổi hằng năm của nó.
:::
