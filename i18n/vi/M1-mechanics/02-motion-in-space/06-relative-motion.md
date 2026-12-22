---
title: Chuyển động tương đối
source: content/M1-mechanics/02-motion-in-space/06-relative-motion.md
source_hash: "fdb8574c"
translator: agent:m1ch02
reviewed_by: ""
---

Bạn đi về phía đầu tàu dọc lối đi của một toa tàu với tốc độ $\qty{1.5}{m/s}$, và tàu chạy trên một đường ray thẳng với tốc độ $\qty{25}{m/s}$. Một người bạn trên sân ga thấy bạn đi qua với tốc độ $\qty{26.5}{m/s}$. Cả hai con số đều đúng, vì mỗi con số là một vận tốc so với một vật nào đó: con số thứ nhất so với tàu, con số thứ hai so với mặt đất. Mọi vận tốc trong các mục trước đều so với mặt đất. Mục này chuyển từ một hệ quy chiếu sang một hệ quy chiếu khác chuyển động với vận tốc không đổi, và cho thấy đại lượng nào thay đổi, đại lượng nào không.

## Hai hệ quy chiếu {#sec:two-frames}

Một hệ quy chiếu gồm một vật làm mốc, cùng với gốc tọa độ, các trục và một đồng hồ gắn với vật đó. Ta dùng hai hệ quy chiếu. Hệ S gắn với mặt đất. Hệ S' gắn với tàu, và nó chuyển động với vận tốc không đổi $\mathbf{v}_0$ so với S. Tại $t = 0$ hai gốc ở cùng một điểm, và các trục của S' luôn song song với các trục của S. Dấu phẩy trên chỉ một đại lượng đo trong S'.

Tại thời điểm $t$, gốc $O'$ của S' đã dịch chuyển một đoạn $\mathbf{v}_0 t$ so với $O$. Một vật tại điểm $P$ có vectơ vị trí $\mathbf{r}$ tính từ $O$ và $\mathbf{r}'$ tính từ $O'$. Ta cộng các mũi tên bằng cách đặt chúng nối đuôi nhau, như trong @sec:vectors-for-motion, nên $\mathbf{r} = \mathbf{v}_0 t + \mathbf{r}'$.

::: definition def:galilean-transformation (Phép biến đổi Galilei)
Cho hệ S' chuyển động với vận tốc không đổi $\mathbf{v}_0$ so với hệ S, với các trục song song và các gốc trùng nhau tại $t = 0$. **Phép biến đổi Galilei** cho vị trí và thời điểm của một sự kiện trong S' từ vị trí và thời điểm của nó trong S:

$$ \mathbf{r}' = \mathbf{r} - \mathbf{v}_0 t, \qquad t' = t. $$ {#eq:galilean-transformation}
:::

Phương trình thứ hai nói rằng hai hệ quy chiếu có chung một thời gian: đồng hồ trên tàu và đồng hồ trên sân ga luôn chỉ cùng một giờ. Newton coi điều này là hiển nhiên. Ở các tốc độ gặp trong cuốn sách này, sai số quá nhỏ để điện thoại hay đồng hồ bấm giờ phát hiện được. Khi tốc độ gần với tốc độ ánh sáng, [thuyết tương đối]{.idx} thay cho @eq:galilean-transformation.

## Cộng vận tốc {#sec:velocities-add}

Lấy đạo hàm @eq:galilean-transformation theo $t$. Vận tốc $\mathbf{v}_0$ không đổi, nên vận tốc của vật trong S' là

$$ \mathbf{v}' = \mathbf{v} - \mathbf{v}_0. $$ {#eq:velocity-transformation}

Mỗi hệ quy chiếu đo được một vận tốc riêng của vật, và cả hai đều đúng. Vì vậy, nói đến vận tốc là nói đến vận tốc so với một hệ quy chiếu nào đó. Trong cuốn sách này, một vận tốc không nêu hệ quy chiếu là vận tốc so với mặt đất.

::: definition def:relative-velocity (Vận tốc tương đối)
**Vận tốc tương đối** của một vật B đối với một vật A là vận tốc của B trong một hệ quy chiếu chuyển động cùng A. Nếu một hệ quy chiếu đo được các vận tốc $\mathbf{v}_\mathrm{A}$ và $\mathbf{v}_\mathrm{B}$, thì

$$ \mathbf{v}_\mathrm{BA} = \mathbf{v}_\mathrm{B} - \mathbf{v}_\mathrm{A}. $$ {#eq:relative-velocity}
:::

Đọc $\mathbf{v}_\mathrm{BA}$ là "B so với A". @eq:relative-velocity là @eq:velocity-transformation với $\mathbf{v}_0 = \mathbf{v}_\mathrm{A}$. Viết nó dưới dạng $\mathbf{v}_\mathrm{B} = \mathbf{v}_\mathrm{BA} + \mathbf{v}_\mathrm{A}$: vận tốc so với mặt đất bằng vận tốc so với tàu cộng vận tốc của tàu. Với người đi trong tàu, $1{,}5 + 25 = 26{,}5$, tính bằng mét trên giây. Quy tắc này đúng với mọi hướng, vì ta cộng các vận tốc như cộng các mũi tên nối đuôi nhau, giống như với độ dịch chuyển. Từ đó có hai quy tắc. Thứ nhất, $\mathbf{v}_\mathrm{AB} = -\mathbf{v}_\mathrm{BA}$: nếu bạn đi về phía trước so với tàu, thì tàu đi về phía sau so với bạn. Thứ hai, với ba vật, $\mathbf{v}_\mathrm{CA} = \mathbf{v}_\mathrm{CB} + \mathbf{v}_\mathrm{BA}$. Ở vế phải, hai chữ cái nằm trong giống nhau, và chúng không còn ở vế trái.

## Một chiếc thuyền qua sông {#sec:boat-river}

Nếu bạn hướng mũi thuyền thẳng sang bờ bên kia rồi chèo, bạn sẽ cập bờ ở phía hạ lưu so với chỗ đã nhắm. Thuyền chuyển động so với nước, và nước chuyển động so với mặt đất. Vận tốc của thuyền so với mặt đất là tổng của hai vận tốc đó.

::: example ex:boat-river (Hướng của một chiếc thuyền qua sông)
Một con sông rộng $d = \qty{60}{m}$, và nước chảy với tốc độ $u = \qty{1.5}{m/s}$, như nhau tại mọi điểm. Một chiếc thuyền chuyển động với tốc độ $v' = \qty{2.5}{m/s}$ so với nước. Phải hướng mũi thuyền theo phương nào để thuyền qua sông vuông góc với bờ, và mất bao lâu?

*Ước lượng.* Mũi thuyền phải chếch một chút về phía thượng lưu, nên tốc độ theo phương ngang sông nhỏ hơn $\qty{2.5}{m/s}$ một chút. Thời gian qua sông dài hơn $d/v' = \qty{24}{s}$ một chút.

*Lời giải.* Lấy $\hat{\mathbf{x}}$ dọc theo bờ, xuôi dòng, và $\hat{\mathbf{y}}$ ngang qua sông. Nước có vận tốc $\mathbf{u}$, độ lớn $u$ theo $\hat{\mathbf{x}}$. Mũi thuyền lệch một góc $\phi$ về phía thượng lưu so với đường ngang sông, nên vận tốc $\mathbf{v}'$ của thuyền so với nước có các thành phần $-v'\sin\phi$ theo $\hat{\mathbf{x}}$ và $v'\cos\phi$ theo $\hat{\mathbf{y}}$. Vận tốc $\mathbf{v}$ của nó so với mặt đất là tổng của $\mathbf{v}'$ và $\mathbf{u}$, như @fig:boat-river cho thấy. Để thuyền đi thẳng qua sông, thành phần $x$ của $\mathbf{v}$ phải bằng không: $u - v'\sin\phi = 0$. Vậy $\sin\phi = u/v' = 0{,}6$, và

$$ \phi = \arcsin(u/v') = 36.9^\circ. $$

Tốc độ qua sông là

$$ v_y = \sqrt{v'^2 - u^2} = \qty{2.0}{m/s}, $$

và việc qua sông mất $t = d/v_y = \qty{30}{s}$.

*Kiểm tra.* Nếu mũi thuyền hướng thẳng sang bờ bên kia, tốc độ ngang sông của nó là $v'$, và thời gian qua sông ngắn nhất, $t = d/v' = \qty{24}{s}$. Nhưng nước cuốn nó xuôi dòng một đoạn $x = u d/v' = \qty{36}{m}$. Nếu $u > v'$, $\sin\phi$ sẽ phải lớn hơn 1: một chiếc thuyền chậm hơn dòng nước không thể đi thẳng qua sông. @exr:river-least-drift hỏi khi đó nó cập bờ gần nhất ở đâu.
:::

::: figure fig:boat-river {fig=m1-02-boat-river width=0.75}
Chiếc thuyền của @ex:boat-river. Vận tốc $\mathbf{v}'$ của nó so với nước hướng $36{,}9^\circ$ ngược dòng. Vận tốc $\mathbf{u}$ của nước mang nó xuôi dòng. Tổng $\mathbf{v} = \mathbf{v}' + \mathbf{u}$ hướng thẳng qua sông, với tốc độ $\qty{2.0}{m/s}$. Các mũi tên được vẽ theo tỉ lệ.
:::

## Mưa nhìn từ một ô tô đang chạy {#sec:rain-on-car}

Khi một ô tô dừng trong mưa, các giọt mưa rơi thẳng xuống bên ngoài cửa kính hai bên. Khi xe chạy, chúng đập vào kính chắn gió và để lại những vệt xiên trên cửa kính hai bên. Mưa vẫn thế, chỉ có hệ quy chiếu là khác.

::: example ex:rain-on-car (Mưa nhìn từ một ô tô đang chạy)
Trong không khí lặng, một giọt mưa đường kính $\qty{2.0}{mm}$ rơi đều với tốc độ $\qty{6.49}{m/s}$ [@gunn1949]; Chương 4 giải thích vì sao nó có tốc độ ổn định. Lấy $v_\mathrm{R} = \qty{6.5}{m/s}$ thẳng xuống và không có gió. Một ô tô chạy trên một con đường bằng phẳng với $v_\mathrm{C} = \qty{25}{m/s}$, tức là $\qty{90}{km/h}$. Tìm vận tốc của các giọt mưa so với ô tô.

*Lời giải.* Lấy $\hat{\mathbf{x}}$ theo hướng đi của ô tô và $\hat{\mathbf{y}}$ hướng lên. So với mặt đất, giọt mưa có vận tốc $\mathbf{v}_\mathrm{R}$, độ lớn $v_\mathrm{R}$ theo $-\hat{\mathbf{y}}$, và ô tô có vận tốc $\mathbf{v}_\mathrm{C}$, độ lớn $v_\mathrm{C}$ theo $\hat{\mathbf{x}}$. Theo @eq:relative-velocity, giọt mưa chuyển động so với ô tô với vận tốc

$$ \mathbf{v}_\mathrm{RC} = \mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{C} = -v_\mathrm{C}\,\hat{\mathbf{x}} - v_\mathrm{R}\,\hat{\mathbf{y}}, $$

hướng về phía sau và xuống dưới, như @fig:rain-on-car cho thấy. Độ lớn của nó là

$$ v_\mathrm{RC} = \sqrt{v_\mathrm{C}^2 + v_\mathrm{R}^2} = \qty{25.8}{m/s}, $$

và nó hợp với phương thẳng đứng góc $\beta = \arctan(v_\mathrm{C}/v_\mathrm{R}) = 75{,}4^\circ$. Trong hệ quy chiếu của ô tô, mưa đến từ phía trước, chỉ cao $14{,}6^\circ$ so với phương ngang. Vì vậy các giọt mưa đập vào kính chắn gió, và các vệt trên một cửa kính bên xiên về phía sau khoảng $75^\circ$ so với phương thẳng đứng.

*Kiểm tra.* Khi $v_\mathrm{C} = 0$, góc bằng không và mưa rơi thẳng xuống. Khi $v_\mathrm{C}$ tăng, $\beta$ tiến tới $90^\circ$. Dòng không khí quanh ô tô cũng đẩy các giọt mưa ở gần kính, nên một vệt nước thật không nhất thiết có đúng góc này.
:::

::: figure fig:rain-on-car {fig=m1-02-rain-on-car width=0.9}
Trái: trong hệ quy chiếu của mặt đất, các giọt mưa rơi thẳng xuống với tốc độ $\qty{6.5}{m/s}$, và ô tô chạy với tốc độ $\qty{25}{m/s}$. Phải: trong hệ quy chiếu của ô tô, các giọt mưa chuyển động với $\mathbf{v}_\mathrm{RC} = \mathbf{v}_\mathrm{R} - \mathbf{v}_\mathrm{C}$, lệch $75{,}4^\circ$ so với phương thẳng đứng, và đập vào kính chắn gió. Các mũi tên được vẽ theo tỉ lệ.
:::

## Cùng một gia tốc {#sec:same-acceleration}

Hai hệ quy chiếu đo được những vị trí khác nhau và những vận tốc khác nhau. Nhưng chúng đo được cùng một gia tốc.

::: proposition prop:same-acceleration (Các hệ quy chiếu chuyển động đều đo được cùng một gia tốc)
Nếu hệ S' chuyển động với vận tốc không đổi so với hệ S, thì một vật có cùng một gia tốc trong cả hai hệ: $\mathbf{a}' = \mathbf{a}$.
:::

::: proof
Hai hệ quy chiếu có chung một thời gian, theo @eq:galilean-transformation. Lấy đạo hàm @eq:velocity-transformation theo thời gian đó. Đạo hàm của hằng số $\mathbf{v}_0$ bằng không, nên $\mathbf{a}' = \dot{\mathbf{v}}' = \dot{\mathbf{v}} = \mathbf{a}$.
:::

Một hành khách trên một toa tàu chạy với vận tốc không đổi giữ yên một quả bóng rồi thả nó ra. Trong hệ quy chiếu của tàu, quả bóng bắt đầu từ trạng thái nghỉ và rơi thẳng xuống với gia tốc $\mathbf{g}$. Nó chạm sàn ngay dưới bàn tay. Trong hệ quy chiếu của mặt đất, quả bóng bắt đầu với vận tốc của tàu, theo phương ngang. Nó là một vật bị ném ngang, như trong @sec:projectiles, và đường đi của nó là một parabol. @fig:galilean-frames cho thấy hai cách nhìn. Hai người quan sát không thống nhất với nhau về vận tốc hay về đường đi. Họ thống nhất về gia tốc $\mathbf{g}$ và về điểm trên sàn nơi quả bóng chạm xuống. Họ cũng thống nhất về thời gian rơi, $\sqrt{2h/g}$ khi rơi từ độ cao $h$. Đây cũng là bí mật của @fig:opening-two-balls: quả bóng được ném và quả bóng được thả là cùng một thí nghiệm nhìn từ hai hệ quy chiếu.

::: figure fig:galilean-frames {fig=m1-02-galilean-frames interactive=galilean-frames width=1}
Một quả bóng thả từ độ cao $\qty{1.25}{m}$ trong một toa tàu chạy với tốc độ $\qty{3.0}{m/s}$, với vị trí của nó sau mỗi $\qty{0.1}{s}$. Trái: trong hệ quy chiếu của tàu, nó rơi thẳng xuống. Phải: trong hệ quy chiếu của mặt đất, nó chuyển động trên một parabol, và tàu chuyển động cùng nó. Trong cả hai hệ, quả bóng chạm sàn ngay dưới bàn tay, sau $\qty{0.50}{s}$. Trong hình động, bạn đặt tốc độ của tàu.
:::

@prop:same-acceleration cần $\mathbf{v}_0$ không đổi. Nếu tàu tăng tốc hoặc phanh, với gia tốc $\mathbf{a}_0$, cũng các bước đó cho $\mathbf{a}' = \mathbf{a} - \mathbf{a}_0$. Một quả bóng thả rơi trong một toa tàu đang phanh chạm sàn ở phía trước điểm ngay dưới bàn tay. Chương 3 dùng @prop:same-acceleration: các định luật chuyển động nói về gia tốc, nên chúng có cùng một dạng trong mọi hệ quy chiếu chuyển động với vận tốc không đổi so với nhau. Chương 13 xét các hệ quy chiếu có gia tốc hoặc quay.

::: check chk:relative-motion
1. Ô tô A chạy về phía đông với tốc độ $\qty{20}{m/s}$ và ô tô B chạy về phía tây với tốc độ $\qty{15}{m/s}$ trên cùng một con đường. Tìm vận tốc của B so với A, và của A so với B.
2. Hệ S' chuyển động với tốc độ $\qty{3.0}{m/s}$ theo $\hat{\mathbf{x}}$ so với S. Một vật có vận tốc $(5{,}0;\ 4{,}0)\ \mathrm{m/s}$ và gia tốc $(0;\ -9{,}8)\ \mathrm{m/s^2}$ trong S. Tìm vận tốc và gia tốc của nó trong S'.
3. Trong một toa tàu chạy với vận tốc không đổi, bạn ném một quả bóng thẳng lên. Nó rơi xuống ở đâu? Mô tả đường đi của nó trong hệ quy chiếu của mặt đất.
:::
