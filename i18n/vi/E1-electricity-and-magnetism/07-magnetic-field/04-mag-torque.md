---
title: Mômen lực tác dụng lên một vòng dây
source: content/E1-electricity-and-magnetism/07-magnetic-field/04-mag-torque.md
source_hash: "cc0235c0"
translator: agent
reviewed_by: ""
---

Dùng ngón tay xoay kim la bàn lệch khỏi hướng bắc rồi thả ra. Kim quay trở lại, nhưng nó không trôi về phía bắc: từ trường của Trái Đất làm kim quay mà không tác dụng hợp lực nào lên kim. Một vòng dây có dòng điện trong một từ trường đều cũng vậy. Nó không chịu hợp lực nào (@prop:mag-closed-loop), nhưng hình (a) của @fig:mag-loop-uniform đã cho thấy hai lực không tác dụng dọc theo cùng một đường thẳng. Hai lực đó làm quay vòng dây, và cũng theo cách đó chúng làm quay cuộn dây của mọi động cơ điện. Mục này tính mômen lực, và cho thấy rằng trong từ trường một vòng dây xử sự giống như lưỡng cực điện của Chương 2.

## Mômen lực tác dụng lên một vòng dây hình chữ nhật

::: derivation der:mag-loop-torque (Mômen lực tác dụng lên một vòng dây hình chữ nhật)
Một vòng dây hình chữ nhật có các cạnh $a$ và $b$ và mang dòng điện $I$ trong một từ trường đều $\mathbf{B}$. Nó có thể quay quanh một trục đi qua tâm của nó, song song với các cạnh có chiều dài $a$, và trục này vuông góc với $\mathbf{B}$. Gọi $\theta$ là góc giữa pháp tuyến $\hat{\mathbf{n}}$ của vòng dây và $\mathbf{B}$ (@fig:mag-torque-loop). Hai cạnh có chiều dài $a$ vuông góc với $\mathbf{B}$, nên theo @eq:mag-wire-element mỗi cạnh chịu một lực có độ lớn $IaB$. Dòng điện trong hai cạnh này ngược chiều nhau, nên hai lực ngược chiều nhau. Mỗi cạnh cách trục một khoảng $b/2$, và nhìn dọc theo trục, mỗi lực có cánh tay đòn $(b/2)\sin\theta$. Hai mômen lực làm quay vòng dây theo cùng một chiều, nên mômen lực đối với trục có độ lớn
$$ \tau = 2\,IaB\,\frac{b}{2}\sin\theta = IabB\sin\theta = IAB\sin\theta , $$ {#eq:mag-loop-torque}
trong đó $A = ab$ là diện tích của vòng dây. Các lực tác dụng lên hai cạnh có chiều dài $b$ ngược chiều nhau và tác dụng dọc theo cùng một đường thẳng, song song với trục, nên chúng không tạo ra mômen lực nào đối với trục.
:::

::: figure fig:mag-torque-loop {fig=e1-07-torque-loop width=0.95}
(a) Một vòng dây hình chữ nhật có dòng điện $I$ trong một từ trường đều $\mathbf{B}$ hướng sang phải. Vòng dây có thể quay quanh trục vẽ bằng nét đứt. Các lực tác dụng lên hai cạnh có chiều dài $a$ ngược chiều nhau. (b) Cũng vòng dây đó nhìn dọc theo trục. Hai cạnh là hai chấm, một cạnh có dòng điện hướng ra khỏi trang giấy và một cạnh có dòng điện hướng vào trong trang giấy. Mỗi lực $IaB$ có cánh tay đòn $(b/2)\sin\theta$, và mômen lực làm quay pháp tuyến $\hat{\mathbf{n}}$ về phía $\mathbf{B}$.
:::

Mômen lực lớn nhất, bằng $IAB$, khi mặt phẳng của vòng dây nằm dọc theo $\mathbf{B}$, tức là $\theta = 90^\circ$. Nó bằng không khi vòng dây quay mặt về phía từ trường, $\theta = 0$, như trong hình (b) của @fig:mag-loop-uniform.

## Mômen lưỡng cực từ

@eq:mag-loop-torque có cùng dạng với mômen lực $pE\sin\theta$ tác dụng lên một lưỡng cực điện (@eq:efl-dipole-torque). Dòng điện và diện tích chỉ xuất hiện dưới dạng tích, và hướng cần biết là hướng của pháp tuyến của vòng dây. Hãy gộp chúng vào một vectơ.

::: definition def:mag-dipole-moment (Mômen lưỡng cực từ)
Một vòng dây phẳng có diện tích $A$ và dòng điện $I$ có **mômen lưỡng cực từ**
$$ \mathbf{m} = IA\,\hat{\mathbf{n}} , $$ {#eq:mag-dipole-moment}
trong đó pháp tuyến đơn vị $\hat{\mathbf{n}}$ tuân theo quy tắc bàn tay phải: khum các ngón tay của bàn tay phải theo chiều dòng điện, thì ngón cái chỉ theo $\hat{\mathbf{n}}$. Một cuộn dây có $N$ vòng có $m = NIA$. Đơn vị SI của $\mathbf{m}$ là ampe mét vuông, $\mathrm{A\,m^2}$.
:::

Trong mục này và các mục sau, $m$ là độ lớn của mômen chứ không phải khối lượng. Khi có một khối lượng xuất hiện bên cạnh, ta viết nó với một chỉ số dưới, như $m_\mathrm{e}$ cho electron.

Với $\mathbf{m}$, mômen lực @eq:mag-loop-torque và hướng của nó trở thành một phương trình vectơ duy nhất, như với lưỡng cực điện:
$$ \boldsymbol{\tau} = \mathbf{m}\times\mathbf{B} . $$ {#eq:mag-torque}
Ta đã chứng minh điều này cho một hình chữ nhật, nhưng trong một từ trường đều nó đúng cho một vòng dây phẳng có hình dạng bất kì: cắt vòng dây thành những hình chữ nhật mảnh nằm cạnh nhau, như trong @exr:mag-any-loop. Các cạnh bên trong của những hình chữ nhật kề nhau mang các dòng điện ngược chiều và triệt tiêu nhau, và các mômen của những hình chữ nhật cộng lại thành $IA\,\hat{\mathbf{n}}$.

Công để quay vòng dây ngược với mômen lực được tích trữ dưới dạng năng lượng, giống như với lưỡng cực điện (@eq:efl-dipole-energy). Với $U = 0$ tại $\theta = 90^\circ$,
$$ U = -mB\cos\theta = -\mathbf{m}\cdot\mathbf{B} . $$ {#eq:mag-dipole-energy}
Năng lượng nhỏ nhất khi $\mathbf{m}$ cùng chiều với $\mathbf{B}$ và lớn nhất khi $\mathbf{m}$ ngược chiều với $\mathbf{B}$ (@fig:mag-dipole-energy). Ở cả hai vị trí, mômen lực bằng không, nhưng chúng không giống nhau. Quay mômen lệch khỏi $\mathbf{B}$ một chút, thì mômen lực quay nó trở lại: vị trí này là bền. Quay nó lệch một chút khỏi vị trí ngược chiều với $\mathbf{B}$, thì mômen lực quay nó ra xa hơn nữa: vị trí này là không bền. Một vòng dây quay tự do sẽ quay về phía vị trí bền và dao động quanh vị trí đó, cho tới khi ma sát làm nó dừng lại.

::: figure fig:mag-dipole-energy {fig=e1-07-dipole-energy width=0.7}
Năng lượng $U$ (nét liền) và mômen lực $\tau$ (nét đứt) của một lưỡng cực từ theo góc $\theta$ giữa $\mathbf{m}$ và $\mathbf{B}$, tính theo đơn vị $mB$. Một mômen lực dương quay mômen về phía $\theta$ lớn hơn. Mômen lực bằng trừ hệ số góc của đường năng lượng, nên nó bằng không tại năng lượng thấp nhất và tại năng lượng cao nhất. Điểm thấp nhất là bền và điểm cao nhất là không bền.
:::

Kim la bàn là một nam châm nhỏ, và một nam châm có mômen lưỡng cực từ, giống như một cuộn dây (Chương 9 cho thấy mômen đó từ đâu mà có). Từ trường của Trái Đất làm quay kim cho tới khi mômen của nó hướng theo phần nằm ngang của $\mathbf{B}$. Đầu kim ở phía đầu mũi tên của $\mathbf{m}$ là cực bắc của nó. Đây là chuyển động quay mà Oersted đã thấy trong @fig:mag-opening: dây dẫn tạo ra một từ trường tại chỗ kim, và kim quay theo tổng của từ trường đó và từ trường của Trái Đất.

::: example ex:mag-coil-torque (Mômen lực tác dụng lên một cuộn dây nhỏ)
Một cuộn dây có $N = 100$ vòng, kích thước $\qty{2.0}{cm}$ nhân $\qty{3.0}{cm}$, mang dòng điện $I = \qty{0.50}{A}$ trong một từ trường $B = \qty{0.20}{T}$. Tìm mômen lưỡng cực từ của nó, mômen lực lớn nhất tác dụng lên nó, và công để quay nó từ vị trí $\mathbf{m}$ cùng chiều với $\mathbf{B}$ tới vị trí $\mathbf{m}$ ngược chiều với $\mathbf{B}$.

Diện tích là $A = \qty{6.0e-4}{m^2}$, nên $m = NIA = 100 \times \qty{0.50}{A} \times \qty{6.0e-4}{m^2} = \qty{0.030}{A m^2}$. Mômen lực lớn nhất là $mB = \qty{0.030}{A m^2} \times \qty{0.20}{T} = \qty{6.0e-3}{N m}$, bằng mômen của một lực $\qty{0.60}{N}$ trên một cánh tay đòn $\qty{1}{cm}$. Theo @eq:mag-dipole-energy, công là $U(180^\circ) - U(0) = 2mB = \qty{0.012}{J}$.
:::

## Động cơ điện

Một cuộn dây trong từ trường quay cho tới khi $\mathbf{m}$ hướng theo $\mathbf{B}$, rồi dừng lại. Để nó tiếp tục quay, hãy đổi chiều dòng điện mỗi lần cuộn dây đi qua vị trí này. Khi đó $\mathbf{m}$ đổi chiều và hướng ngược với $\mathbf{B}$, và mômen lực tiếp tục làm quay cuộn dây theo cùng một chiều. Một [động cơ điện một chiều]{.idx key="động cơ điện!một chiều"} làm việc này bằng một **bộ góp**, một vành khuyên được cắt thành hai nửa và quay cùng với cuộn dây (@fig:mag-motor). Hai tiếp điểm cố định, gọi là chổi than, ép lên hai nửa vành. Sau mỗi nửa vòng quay, mỗi chổi than chuyển từ nửa vành này sang nửa vành kia, và dòng điện trong cuộn dây đổi chiều.

::: figure fig:mag-motor {fig=e1-07-motor width=0.95 interactive=dc-motor}
(a) Một động cơ điện một chiều có một cuộn dây giữa hai cực của một nam châm. Hai đầu cuộn dây nối với hai nửa của một vành khuyên bị cắt đôi, tức là bộ góp, và hai chổi than nối nó với một bộ pin. (b) Mômen lực tác dụng lên cuộn dây khi nó quay, tính theo đơn vị $mB$. Không có bộ góp (nét đứt), mômen lực đổi dấu sau mỗi nửa vòng và cuộn dây chỉ lắc qua lắc lại. Có bộ góp (nét liền), mômen lực chỉ có một dấu, và giá trị trung bình của nó trong một vòng là $(2/\pi)mB$.
:::

Mômen lực của một cuộn dây vẫn giảm về không hai lần trong mỗi vòng quay. Các động cơ thực có nhiều cuộn dây đặt ở những góc khác nhau trên cùng một trục, và một bộ góp có nhiều phiến, để mômen lực gần như không đổi. Công suất của một động cơ quay với vận tốc góc $\omega$ và mômen lực $\tau$ là $P = \tau\omega$ (Tập M1, Chương 8).

::: example ex:mag-toy-motor (Một động cơ đồ chơi)
Cuộn dây của @ex:mag-coil-torque quay trong một động cơ có bộ góp với tốc độ 1500 vòng mỗi phút. Tìm mômen lực trung bình và công suất cơ trung bình.

Mômen lực trung bình là $\tau = (2/\pi)mB = (2/\pi) \times \qty{6.0e-3}{N m} = \qty{3.8e-3}{N m}$. Vận tốc góc là $\omega = 2\pi \times 1500/(\qty{60}{s}) = \qty{157}{rad/s}$, nên công suất là $P = \tau\omega = \qty{0.60}{W}$. Một động cơ đồ chơi cỡ này lấy khoảng $\qty{1}{W}$ từ bộ pin của nó. Phần còn lại làm nóng dây dẫn và mất đi do ma sát.
:::

## Điện kế

Mômen lực tác dụng lên một cuộn dây cũng dùng để đo dòng điện. Trong một **điện kế** khung quay, một cuộn dây nhẹ treo giữa hai cực cong của một nam châm, với một lõi sắt non hình trụ bên trong cuộn dây (@fig:mag-galvanometer). Từ trường trong khe hướng dọc theo bán kính ở mọi nơi, nên mặt phẳng của cuộn dây luôn nằm dọc theo $\mathbf{B}$ khi cuộn dây quay, và mômen lực bằng $NIAB$ ở mọi góc. Một lò xo xoắn ốc mảnh quay cuộn dây trở lại với mômen lực $k_\mathrm{t}\varphi$, trong đó $\varphi$ là góc quay và $k_\mathrm{t}$ là hằng số xoắn của lò xo. Cuộn dây dừng lại ở vị trí mà hai mômen lực bằng nhau:
$$ \varphi = \frac{NAB}{k_\mathrm{t}}\,I . $$ {#eq:mag-galvanometer}
Góc quay tỉ lệ với cường độ dòng điện, nên thang đo của dụng cụ là thang tuyến tính. Các [ampe kế]{.idx} và [vôn kế]{.idx} của thế kỉ hai mươi là những điện kế có một điện trở mắc song song hoặc nối tiếp (Chương 6). Đồng hồ vạn năng số thì đo điện áp bằng mạch điện tử, nhưng khung quay vẫn có mặt trong nhiều đồng hồ đo gắn trên bảng điều khiển.

::: figure fig:mag-galvanometer {fig=e1-07-galvanometer width=0.6}
Một điện kế khung quay nhìn dọc theo trục của cuộn dây. Hai cực N và S có dạng cong, và một lõi sắt non hình trụ lấp đầy bên trong cuộn dây, nên từ trường trong khe hướng dọc theo bán kính. Hai cạnh của cuộn dây luôn vuông góc với $\mathbf{B}$, và các lực tác dụng lên chúng tạo ra mômen lực $NIAB$ ở mọi góc. Một lò xo, không được vẽ, quay cuộn dây trở lại.
:::

::: example ex:mag-galvanometer (Độ nhạy của một dụng cụ đo)
Một điện kế có một cuộn dây 200 vòng, kích thước $\qty{1.0}{cm}$ nhân $\qty{1.5}{cm}$, trong một từ trường xuyên tâm $\qty{0.15}{T}$. Toàn thang đo ứng với góc quay $90^\circ$ khi dòng điện là $\qty{100}{\mu A}$. Tìm hằng số xoắn của lò xo.

Mômen lực ở toàn thang đo là $NIAB = 200 \times \qty{1.0e-4}{A} \times \qty{1.5e-4}{m^2} \times \qty{0.15}{T} = \qty{4.5e-7}{N m}$. Theo @eq:mag-galvanometer, $k_\mathrm{t} = NIAB/\varphi = \qty{4.5e-7}{N m}/(\pi/2) = \qty{2.9e-7}{N m/rad}$. Đây là một lò xo yếu, một lò xo tóc mảnh bằng đồng thanh, và cuộn dây phải quay trên các ổ đỡ bằng đá quý gần như không có ma sát.
:::

## Nguyên tử như một vòng dây nhỏ

Một electron chuyển động trên một đường tròn quanh hạt nhân là một vòng dòng điện nhỏ. Xét electron trên một đường tròn bán kính $r$ với tốc độ $v$. Nó đi qua mỗi điểm một lần trong mỗi chu kì $2\pi r/v$, nên cường độ dòng điện là $I = ev/(2\pi r)$, và mômen có độ lớn
$$ m = I\pi r^2 = \frac{evr}{2} = \frac{e}{2m_\mathrm{e}}\,L , $$ {#eq:mag-orbit-moment}
trong đó $L = m_\mathrm{e}vr$ là mômen động lượng của electron. Điện tích của nó âm, nên dòng điện chạy ngược chiều chuyển động và $\mathbf{m}$ hướng ngược chiều với $\mathbf{L}$ (@fig:mag-orbit-moment). Tỉ số $m/L = e/(2m_\mathrm{e})$ không phụ thuộc vào bán kính hay tốc độ.

::: figure fig:mag-orbit-moment {fig=e1-07-orbit-moment width=0.6}
Một electron trên một đường tròn. Vận tốc $\mathbf{v}$ của nó đi quanh đường tròn theo một chiều, và dòng điện $I$ đi theo chiều kia vì điện tích âm. Mômen động lượng $\mathbf{L}$ hướng lên, và mômen từ $\mathbf{m}$ hướng xuống.
:::

Hình ảnh này là một mô hình, và cơ học lượng tử làm thay đổi nó, nhưng nó cho đúng độ lớn. Ở trạng thái cơ bản trong mẫu Bohr của nguyên tử hiđrô, mômen động lượng là $L = \hbar$, và mômen là $e\hbar/(2m_\mathrm{e}) = \const[4]{mu_B}$, gọi là [magneton Bohr]{.idx}. Mômen của các nguyên tử có độ lớn cỡ này. Electron còn có một mômen riêng, gần bằng một magneton Bohr, và không thể hình dung mômen này như của một vòng dây. Chương 9 dùng các mômen này để giải thích vì sao sắt có từ tính.

::: check chk:mag-torque
1. Một vòng dây nằm phẳng trên mặt bàn, với dòng điện chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống. Mômen $\mathbf{m}$ của nó hướng về phía nào?
2. Vòng dây của câu 1 nằm trong một từ trường hướng về phía bắc. Mômen lực làm nó quay theo chiều nào?
3. Hai cuộn dây có cùng cường độ dòng điện và cùng diện tích. Một cuộn có 10 vòng và cuộn kia có 20 vòng. So sánh các mômen lực lớn nhất trong cùng một từ trường.
4. Vì sao một động cơ có một cuộn dây cần một bộ góp? Không có bộ góp thì mômen lực làm gì?
5. Vì sao hai cực của một điện kế có dạng cong, với một lõi sắt hình trụ bên trong cuộn dây?
:::
