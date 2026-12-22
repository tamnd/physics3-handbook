---
title: Ma trận tia
source: content/E3-optics/03-lenses-mirrors/05-lns-matrices.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ống kính máy ảnh điện thoại có năm hoặc sáu thấu kính thành phần, còn vật kính hiển vi có nhiều hơn. Mỗi thành phần cần dùng @eq:lns-surface hai lần, và ta phải theo dõi từng ảnh trung gian cùng dấu của nó. Có cách nào ghi chép gọn hơn không? Trong gần đúng cận trục, mỗi bước đều tuyến tính theo độ cao và góc của tia. Vì thế mỗi bước là một ma trận hai hàng hai cột, và cả hệ là tích các ma trận đó.

## Tia sáng là một cột hai số

Tại một mặt phẳng vuông góc với trục, tia có độ cao $h$ và góc $\alpha$ so với trục. Trong mục này, $\alpha$ dương khi tia đi lên từ trái sang phải. Viết hai số này thành một cột. Một khoảng trống, một mặt cong hay một thấu kính biến cột tại mặt phẳng $1$ thành cột tại mặt phẳng $2$:
$$ \begin{pmatrix} h_2 \\ \alpha_2 \end{pmatrix} = \begin{pmatrix} M_{11} & M_{12} \\ M_{21} & M_{22} \end{pmatrix} \begin{pmatrix} h_1 \\ \alpha_1 \end{pmatrix} . $$ {#eq:lns-ray-matrix}
Ma trận $\mathsf{M}$ là **ma trận truyền tia** của phần nằm giữa hai mặt phẳng. Nó chỉ đúng trong gần đúng cận trục, khi $\alpha$ thay cho $\sin\alpha$ và $\tan\alpha$. Khi đó độ cao và góc mới tuyến tính theo giá trị cũ.

## Khoảng trống và thấu kính mỏng

Trong khoảng trống dài $d$, tia đi thẳng. Góc giữ nguyên, còn độ cao tăng thêm $d\tan\alpha \approx d\alpha$. Vậy
$$ \mathsf{T}(d) = \begin{pmatrix} 1 & d \\ 0 & 1 \end{pmatrix} . $$ {#eq:lns-gap}
Thấu kính mỏng làm điều ngược lại: độ cao giữ nguyên, còn góc thay đổi. Tia song song với trục ở độ cao $h$ đi qua $F'$, nên ló ra với góc $-h/f$. Tia qua quang tâm, với $h = 0$, đi thẳng không đổi hướng. Tia ở độ cao $h$ với góc $\alpha_1$ là tổng của hai trường hợp này, nên ló ra với $\alpha_2 = \alpha_1 - h/f$:
$$ \mathsf{L}(f) = \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix} . $$ {#eq:lns-lens-matrix}
@fig:lns-matrices vẽ cả hai bước.

::: figure fig:lns-matrices {fig=e3-03-matrices width=1}
(a) Khoảng trống dài $d$. Tia giữ góc $\alpha$, và độ cao tăng từ $h_1$ lên $h_2 = h_1 + d\alpha$. (b) Thấu kính mỏng tiêu cự $f$. Tia giữ độ cao $h$, và góc giảm từ $\alpha_1$ xuống $\alpha_2 = \alpha_1 - h/f$. Tia song song với trục ló ra hướng về $F'$.
:::

Mặt cong giữa hai môi trường cũng làm đổi góc. Theo @eq:lns-surface-focus, tia song song với trục ở độ cao $h$ ló ra hướng về tiêu điểm cách mặt $n_2R/(n_2 - n_1)$. Tia tới đúng đỉnh mặt tuân theo định luật Snell dưới dạng $n_1\alpha_1 = n_2\alpha_2$. Gộp hai điều này lại được
$$ \mathsf{S} = \begin{pmatrix} 1 & 0 \\ -\dfrac{n_2 - n_1}{n_2 R} & \dfrac{n_1}{n_2} \end{pmatrix} . $$ {#eq:lns-surface-matrix}
Định thức của $\mathsf{S}$ là $n_1/n_2$, còn định thức của khoảng trống hay thấu kính mỏng là 1. Định thức của một tích bằng tích các định thức. Vậy hệ bắt đầu và kết thúc trong không khí có ma trận với định thức 1, dù ở giữa có bao nhiêu mặt.

## Hệ quang học và tiêu cự của hệ

Các ma trận xếp theo thứ tự nào? Ánh sáng gặp các phần của hệ lần lượt, nên ma trận của chúng nhân từ phải sang trái. Với thấu kính rồi tới khoảng trống, ma trận là $\mathsf{T}(d)\,\mathsf{L}(f)$, không phải $\mathsf{L}(f)\,\mathsf{T}(d)$. Đặt sai thứ tự hai phần sẽ cho kết quả sai, vì phép nhân ma trận không giao hoán.

Chiếu vào hệ một tia song song với trục, với $\alpha_1 = 0$. Tia ló ra với $\alpha_2 = M_{21}h_1$. Thấu kính mỏng tiêu cự $f$ sẽ cho $\alpha_2 = -h_1/f$. Vậy cả hệ tác dụng như một thấu kính mỏng với tiêu cự hiệu dụng
$$ \frac{1}{f} = -M_{21} . $$ {#eq:lns-system-focal}

Ma trận cũng cho ta công thức thấu kính mỏng. Đặt vật cách thấu kính mỏng $s_\mathrm{o}$ ở phía trước và màn cách thấu kính $s_\mathrm{i}$ ở phía sau. Ma trận từ vật tới màn là
$$ \mathsf{T}(s_\mathrm{i})\,\mathsf{L}(f)\,\mathsf{T}(s_\mathrm{o}) = \begin{pmatrix} 1 - s_\mathrm{i}/f & s_\mathrm{o} + s_\mathrm{i} - s_\mathrm{o}s_\mathrm{i}/f \\ -1/f & 1 - s_\mathrm{o}/f \end{pmatrix} . $$
Màn có ảnh khi mọi tia từ một điểm của vật gặp nhau tại một điểm, bất kể góc của chúng. Điều đó xảy ra khi $M_{12} = 0$. Chia $s_\mathrm{o} + s_\mathrm{i} - s_\mathrm{o}s_\mathrm{i}/f = 0$ cho $s_\mathrm{o}s_\mathrm{i}$ là được @eq:lns-thin-lens. Khi đó $h_2 = M_{11}h_1$, nên $M_{11} = 1 - s_\mathrm{i}/f = -s_\mathrm{i}/s_\mathrm{o}$ chính là số phóng đại của @eq:lns-magnification.

## Hai thấu kính đặt cách nhau

Các thấu kính ghép sát thì độ tụ cộng lại, nhưng khoảng cách giữa chúng gây ra điều gì? Hai thấu kính mỏng tiêu cự $f_1$ và $f_2$ đặt cách nhau $d$. Ma trận của chúng là $\mathsf{L}(f_2)\,\mathsf{T}(d)\,\mathsf{L}(f_1)$:
$$ \begin{pmatrix} 1 - d/f_1 & d \\ -1/f_1 - 1/f_2 + d/(f_1 f_2) & 1 - d/f_2 \end{pmatrix} . $$
Theo @eq:lns-system-focal, tiêu cự hiệu dụng của cặp thấu kính là
$$ \frac{1}{f} = \frac{1}{f_1} + \frac{1}{f_2} - \frac{d}{f_1 f_2} . $$ {#eq:lns-two-lenses}
Với $d = 0$, các độ tụ cộng lại như trong @eq:lns-contact. Hai thấu kính hội tụ đặt cách nhau thì yếu hơn khi ghép sát, vì thấu kính sau gặp tia ở gần trục hơn.

::: example ex:lns-two-lenses (Hai thấu kính cách nhau \qty{20}{mm})
Hai thấu kính mỏng, mỗi cái có $f = \qty{50}{mm}$, đặt cách nhau \qty{20}{mm}. Tìm tiêu cự hiệu dụng của cặp, và chỗ ánh sáng song song hội tụ.

*Ước lượng.* Khi ghép sát, cặp này có $f = \qty{25}{mm}$. Khoảng cách làm nó yếu đi, nên $f$ dài hơn một chút, cỡ \qty{30}{mm}.

*Lời giải.* @eq:lns-two-lenses cho $1/f = 1/50 + 1/50 - 20/2500 = \qty{0.032}{mm^{-1}}$, nên $f = \qty{31.25}{mm}$. Tia song song với trục ở độ cao $h$ rời thấu kính thứ hai ở độ cao $M_{11}h = (1 - 20/50)h = 0{,}60h$, với góc $-h/f$. Tia tới trục sau thêm $0{,}60f = \qty{18.75}{mm}$. Vậy tiêu điểm nằm sau thấu kính thứ hai \qty{18.75}{mm}.

*Kiểm tra.* Lần theo tia qua từng thấu kính. Riêng thấu kính thứ nhất sẽ hội tụ tia ở \qty{50}{mm}. Với thấu kính thứ hai, điểm này là vật ảo ở $s_\mathrm{o} = -\qty{30}{mm}$. Khi đó $1/s_\mathrm{i} = 1/50 + 1/30$, và $s_\mathrm{i} = \qty{18.75}{mm}$, như trên.
:::

## Các mặt phẳng chính

Tiêu điểm của @ex:lns-two-lenses nằm sau thấu kính thứ hai \qty{18.75}{mm}, nhưng tiêu cự hiệu dụng là \qty{31.25}{mm}. Khoảng cách $f$ được đo từ đâu? Kéo dài tia tới song song với trục, và kéo dài ngược tia ló đi về $F'$. Hai đường cắt nhau trong một mặt phẳng ở trước $F'$ một khoảng $f$ (@fig:lns-two-lenses). Đó là mặt phẳng chính thứ hai $H'$. Các tia đi ra từ $F$ và ló ra song song xác định mặt phẳng chính thứ nhất $H$ theo cùng cách. Hai **mặt phẳng chính** là hai mặt phẳng mà từ đó thấu kính dày hay cả hệ tác dụng như một thấu kính mỏng. Khi đó công thức thấu kính mỏng vẫn đúng nếu đo $s_\mathrm{o}$ từ $H$ và $s_\mathrm{i}$ từ $H'$.

Với hai thấu kính, các bước như trong @ex:lns-two-lenses đặt các mặt phẳng chính tại
$$ \overline{L_1H} = \frac{f\,d}{f_2} , \qquad \overline{L_2H'} = -\frac{f\,d}{f_1} , $$ {#eq:lns-principal-planes}
trong đó khoảng cách dương hướng sang phải. Với cặp thấu kính của @ex:lns-two-lenses, $H$ nằm sau thấu kính thứ nhất \qty{12.5}{mm}, và $H'$ nằm trước thấu kính thứ hai \qty{12.5}{mm}. Vậy $H'$ nằm sau thấu kính thứ nhất \qty{7.5}{mm}, ở bên trái $H$. Hai mặt phẳng có thể đổi chỗ cho nhau, và có thể nằm ngoài thủy tinh.

::: figure fig:lns-two-lenses {fig=e3-03-two-lenses width=1}
Hai thấu kính mỏng $L_1$ và $L_2$, mỗi cái có $f = \qty{50}{mm}$, cách nhau \qty{20}{mm}. Tia song song với trục bị bẻ ở cả hai thấu kính và gặp trục tại $F'$, sau $L_2$ \qty{18.75}{mm}. Tia tới kéo dài tới trước và tia ló kéo dài ngược (nét đứt) cắt nhau ở mặt phẳng chính $H'$, cách $F'$ \qty{31.25}{mm}. Mặt phẳng chính thứ nhất $H$ nằm sau $L_1$ \qty{12.5}{mm}.
:::

Quả cầu thủy tinh của @ex:lns-ball là một thấu kính dày loại này. Hai mặt cầu và lớp thủy tinh ở giữa cho ma trận với $-1/M_{21} = nD/\big(4(n - 1)\big) = \qty{7.31}{mm}$. Quả cầu đối xứng, nên cả hai mặt phẳng chính đi qua tâm. Vì thế tiêu điểm, ở sau thủy tinh \qty{2.31}{mm}, cách tâm đúng $f$. Trong ống kính tele dài, mặt phẳng $H'$ nằm phía trước toàn bộ ống kính, nên ống kính ngắn hơn tiêu cự.

::: check chk:lns-matrices
1. Viết ma trận của khoảng trống \qty{30}{mm} và ma trận của thấu kính có $f = -\qty{100}{mm}$.
2. Tia ở độ cao \qty{2}{mm} với góc $0{,}01$ gặp thấu kính có $f = \qty{50}{mm}$. Tìm độ cao và góc của tia ngay sau thấu kính.
3. Vì sao phải nhân các ma trận của hệ từ phải sang trái?
4. Hai thấu kính có $f = \qty{100}{mm}$ đặt cách nhau \qty{100}{mm}. Tìm tiêu cự hiệu dụng.
5. Phần tử nào của ma trận từ vật tới màn bằng không khi màn có ảnh rõ nét?
:::
