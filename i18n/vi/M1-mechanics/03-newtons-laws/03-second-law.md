---
title: Định luật 2
source: content/M1-mechanics/03-newtons-laws/03-second-law.md
source_hash: "eacc2888"
translator: agent:m1ch03
reviewed_by: ""
---

Bây giờ ta đã đo được lực bằng lò xo và đo được khối lượng bằng tỉ số các gia tốc. Các thí nghiệm của @sec:force-and-mass cho thêm một kết quả nữa. Kéo các xe có khối lượng khác nhau bằng các lực khác nhau. Gia tốc của mỗi xe cùng hướng với hợp lực tác dụng lên xe, và độ lớn của nó tỉ lệ thuận với lực, tỉ lệ nghịch với khối lượng. Kết quả này là định luật 2.

## Định luật

::: law law:newton-second (Định luật 2 Newton) {evidence=lab:cart-second-law,lab:sprinter-splits}
Trong một hệ quy chiếu quán tính, hợp lực tác dụng lên một vật bằng khối lượng của vật nhân với gia tốc của nó:
$$ \mathbf{F}_\text{net} = m\mathbf{a}. $$ {#eq:second-law}
:::

Phát biểu trên là **định luật 2 Newton**. Đây là một phương trình vectơ, nên nó đúng cho từng thành phần: $F_{\text{net},x} = ma_x$, $F_{\text{net},y} = ma_y$ và $F_{\text{net},z} = ma_z$. Gia tốc cùng hướng với hợp lực, không phải cùng hướng với vận tốc. Một quả bóng ném lên có vận tốc hướng lên và hợp lực hướng xuống, nên tốc độ của nó giảm.

::: lean law:newton-second
Lean phát biểu định luật 2 như một định nghĩa: một vật khối lượng $m$ tuân theo định luật này dưới hợp lực $\mathbf{F}_\text{net}(t)$ khi $\mathbf{F}_\text{net}(t) = m\mathbf{a}(t)$ tại mỗi thời điểm. Ở đây $\mathbf{a}$ là đạo hàm của vận tốc, và $\mathbf{v}$ là đạo hàm của vị trí. Một định luật không phải một định lý, nên Lean không có gì để chứng minh ở đây. Lean dùng phát biểu này làm giả thiết của định luật 1 và của @prop:zero-force-motion. Các thí nghiệm, như @lab:cart-second-law, kiểm tra xem tự nhiên có tuân theo định luật này không.
:::

Định luật này xác định đơn vị lực từ các đơn vị khối lượng, độ dài và thời gian.

::: definition def:newton-unit (Niutơn)
**Niutơn** (N) là hợp lực gây cho một vật khối lượng \qty{1}{kg} gia tốc \qty{1}{m/s^2}:
$$ \qty{1}{N} = \qty{1}{kg}\,\text{m/s}^2. $$
:::

Một quả táo \qty{100}{g} có trọng lượng khoảng \qty{1}{N}. Một người \qty{70}{kg} có trọng lượng khoảng \qty{690}{N}. Động cơ ô tô đẩy xe về phía trước với một lực vài nghìn niutơn.

Trong văn bản năm 1687, Newton phát biểu định luật cho "sự biến đổi của chuyển động", mà ngày nay ta gọi là sự biến đổi của động lượng $\mathbf{p} = m\mathbf{v}$ [@newton1999, Law 2]. Với một vật có khối lượng không đổi, $\mathrm{d}\mathbf{p}/\mathrm{d}t = m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = m\mathbf{a}$, và hai dạng này trùng nhau. Chương 5 dùng dạng theo động lượng cho các hệ có khối lượng thay đổi, chẳng hạn tên lửa.

## Trọng lượng

Mọi vật ở gần mặt đất đều rơi với cùng gia tốc $\mathbf{g}$ khi có thể bỏ qua không khí (Chương 1 của tập này). Khi đó định luật 2 cho biết hợp lực tác dụng lên một vật đang rơi là $m\mathbf{g}$. Trong rơi tự do, lực duy nhất là lực hút của Trái Đất, nên lực hút của Trái Đất lên một vật khối lượng $m$ là
$$ \mathbf{F}_g = m\mathbf{g}. $$ {#eq:weight}
Lực này là trọng lượng của vật. Nó tác dụng lên vật dù vật đang rơi, nằm yên trên bàn hay treo vào một sợi dây. Trong chương này $g = \const[3]{g_n}$, và Chương 11 cho thấy $g$ thay đổi thế nào trên Trái Đất.

## Hai ví dụ có lời giải

Mỗi bài toán về lực bắt đầu bằng một giản đồ lực: một vật, vẽ thành một chấm hay một hình hộp, với một mũi tên cho mỗi lực mà một vật khác tác dụng lên nó. Mục 3.5 trình bày phương pháp này theo năm bước. Hai ví dụ dưới đây dùng nó ở dạng rút gọn.

::: example ex:car-braking (Một ô tô hãm phanh)
Một ô tô khối lượng $m = \qty{1200}{kg}$ hãm phanh trên đường nằm ngang, từ $v_0 = \qty{20}{m/s}$ đến dừng hẳn sau $\Delta x = \qty{40}{m}$, với gia tốc hãm không đổi. Tìm hợp lực tác dụng lên ô tô.

Giản đồ lực ở @fig:car-braking-fbd. Chọn trục $x$ theo chiều chuyển động và trục $y$ hướng lên. Các lực tác dụng lên ô tô là trọng lượng $\mathbf{F}_g$ (do Trái Đất), phản lực pháp tuyến $\mathbf{F}_N$ của mặt đường (hướng lên), và lực ma sát $\mathbf{F}_f$ của mặt đường lên lốp xe (hướng về phía sau). Ở các tốc độ này lực cản của không khí nhỏ, và ta bỏ qua nó.

Từ chuyển động có gia tốc không đổi (Chương 1), $v^2 = v_0^2 + 2a_x\Delta x$, nên
$$ a_x = \frac{v^2 - v_0^2}{2\Delta x} = \frac{0 - (\qty{20}{m/s})^2}{2 \times \qty{40}{m}}. $$
Vậy $a_x = \qty{-5.0}{m/s^2}$. Thành phần $x$ của định luật 2 cho $-F_f = ma_x$, nên $F_f = \qty{1200}{kg} \times \qty{5.0}{m/s^2} = \qty{6.0}{kN}$. Thành phần $y$ cho $F_N - mg = 0$, nên $F_N = mg = \qty{11.8}{kN}$ với $g = \const[3]{g_n}$. Ô tô dừng lại sau $t = v_0/|a_x| = \qty{4.0}{s}$.

Kiểm tra: lực ma sát bằng một nửa trọng lượng. Một lốp xe tốt trên mặt nhựa đường khô có thể cho lực ma sát khoảng 0,8 lần trọng lượng (Chương 4), nên lần hãm phanh này mạnh nhưng chưa phải là phanh khẩn cấp.
:::

::: figure fig:car-braking-fbd {fig=m1-03-car-braking-fbd width=1 alt="Left: a car on a road moves to the right with velocity arrow v and acceleration arrow a to the left. Right: a dot for the car with three force arrows: the weight down, the normal force of the road up with the same length, and the friction of the road to the left."}
Một ô tô hãm phanh. (a) Ô tô chuyển động sang phải và gia tốc của nó hướng sang trái. (b) Giản đồ lực: trọng lượng $\mathbf{F}_g$ = \qty{11.8}{kN}, phản lực pháp tuyến $\mathbf{F}_N$ = \qty{11.8}{kN} và lực ma sát $\mathbf{F}_f$ = \qty{6.0}{kN}. Hợp lực là lực ma sát, và nó cùng hướng với $\mathbf{a}$, không cùng hướng với $\mathbf{v}$.
:::

::: example ex:lift-scale (Cân trong thang máy)
Một người khối lượng \qty{60}{kg} đứng trên một cái cân sức khỏe trong thang máy. Thang máy bắt đầu đi lên với gia tốc \qty{1.5}{m/s^2}. Cân chỉ bao nhiêu?

Cân sức khỏe đo lực mà nó đẩy lên bàn chân, tức là phản lực pháp tuyến $\mathbf{F}_N$. Nó hiển thị lực này chia cho \const[3]{g_n}, dưới dạng một khối lượng tính bằng kilôgam. Giản đồ lực của người ở @fig:lift-scale-fbd. Chọn trục $y$ hướng lên. Thành phần $y$ của định luật 2 là
$$ F_N - mg = ma_y, \qquad F_N = m(g + a_y). $$
Với $a_y = \qty{1.5}{m/s^2}$, $F_N = \qty{60}{kg} \times (\const[3]{g_n} + \qty{1.5}{m/s^2}) = \qty{679}{N}$. Cân chỉ $\qty{679}{N}/\const[3]{g_n} = \qty{69.2}{kg}$, nhiều hơn 15 phần trăm so với khi đứng yên. Khi thang máy chậm dần ở gần đỉnh, $a_y$ âm và cân chỉ ít hơn \qty{60}{kg}. Trong một thang máy rơi tự do, $a_y = -g$ và cân chỉ số không. Ở trường phổ thông bạn đã gặp kết quả này như một quy tắc (S14); ở đây nó suy ra từ giản đồ lực.
:::

::: figure fig:lift-scale-fbd {fig=m1-03-lift-scale-fbd width=0.8 alt="Left: a person on a scale in a lift, with an acceleration arrow up. Right: the free-body diagram of the person: the weight of 589 newtons down and a longer normal force of 679 newtons up."}
Cái cân trong một thang máy đang đi lên nhanh dần. (a) Người, cái cân và thang máy. (b) Giản đồ lực của người: trọng lượng $\mathbf{F}_g$ = \qty{589}{N} hướng xuống và phản lực pháp tuyến $\mathbf{F}_N$ = \qty{679}{N} hướng lên. Hiệu của chúng, \qty{90}{N}, gây ra gia tốc \qty{1.5}{m/s^2}.
:::

## Định luật dưới dạng phương trình vi phân

Gia tốc là đạo hàm cấp hai của vị trí. Với một vật chuyển động dọc trục $x$, định luật 2 là
$$ m\frac{\mathrm{d}^2x}{\mathrm{d}t^2} = F(t, x, v), \qquad v = \frac{\mathrm{d}x}{\mathrm{d}t}, $$ {#eq:equation-of-motion}
trong đó $F$ là hợp lực. Lực có thể phụ thuộc vào thời gian (một cú đẩy yếu dần), vào vị trí (một lò xo) và vào vận tốc (lực cản của không khí). @eq:equation-of-motion là một phương trình vi phân cấp hai cho $x(t)$, gọi là phương trình chuyển động. Muốn giải nó cần thêm hai số: vị trí $x_0$ và vận tốc $v_0$ tại một thời điểm $t_0$. Với các lực trong tập này, mỗi cặp $(x_0, v_0)$ cho một và chỉ một chuyển động (math3:N1, Chương 17). Đó là ý nghĩa của việc cơ học Newton dự đoán: biết các lực và trạng thái lúc này, bạn biết chuyển động ở mọi thời điểm sau đó. Mục 3.6 giải phương trình này cho từng loại lực. @fig:initial-state cho thấy ba chuyển động dưới tác dụng của cùng một lực, trọng lượng của một quả bóng, từ cùng một $x_0$. Chỉ $v_0$ khác nhau, và ba chuyển động khác nhau.

::: figure fig:initial-state {fig=m1-03-initial-state width=0.9}
Độ cao $x$ của một quả bóng theo thời gian trong ba lần ném lên từ $x_0 = \qty{1.5}{m}$, với $v_0 = 0$, 4 và \qty{8}{m/s}, và $g = \const[3]{g_n}$. Các đường nét đứt là các tiếp tuyến tại $t = 0$: hệ số góc của chúng là ba giá trị của $v_0$. Các quả bóng chạm đất sau \qty{0.55}{s}, \qty{1.09}{s} và \qty{1.80}{s}. Quả nhanh nhất lên tới \qty{4.76}{m}.
:::

Trường hợp đơn giản nhất là không có hợp lực nào. Khi đó định luật 2 cho lại chuyển động của định luật 1.

::: proposition prop:zero-force-motion (Hợp lực bằng không cho chuyển động thẳng đều)
Nếu $\mathbf{F}_\text{net} = \mathbf{0}$ tại mọi thời điểm, thì $\mathbf{r}(t) = \mathbf{r}_0 + \mathbf{v}_0 t$, trong đó $\mathbf{r}_0$ và $\mathbf{v}_0$ là vị trí và vận tốc tại $t = 0$.
:::

::: proof
Từ @eq:second-law, $m\,\mathrm{d}\mathbf{v}/\mathrm{d}t = \mathbf{0}$ với $m > 0$, nên mỗi thành phần của $\mathbf{v}$ có đạo hàm bằng không và là hằng số: $\mathbf{v}(t) = \mathbf{v}_0$. Khi đó mỗi thành phần của $\mathbf{r}$ có đạo hàm không đổi $\mathbf{v}_0$, và định lý giá trị trung bình cho $\mathbf{r}(t) - \mathbf{r}_0 = \mathbf{v}_0 t$.
:::

::: lean prop:zero-force-motion
Lean chứng minh mệnh đề này cho một vật khối lượng $m > 0$ tuân theo định luật 2 với hợp lực bằng không tại mọi thời điểm. Chứng minh đi theo chứng minh ở trên: gia tốc bằng không, nên vận tốc không đổi, và khi đó $\mathbf{r}(t) = \mathbf{r}_0 + \mathbf{v}_0 t$. Lean không tách các vectơ thành các thành phần. Nó dùng định lý của Mathlib rằng một hàm có đạo hàm bằng không là hằng số, một dạng của định lý giá trị trung bình. Trên một đường thẳng, Lean cũng chứng tỏ rằng một chuyển động như vậy là một hạt tự do của Physlib (ClassicalMechanics.FreeParticle), tuân theo định luật 2 của Physlib khi không có lực.
:::

Mệnh đề này không biến định luật 1 thành một trường hợp riêng của định luật 2. Định luật 2 chỉ đúng trong các hệ quy chiếu quán tính, và chính định luật 1 cho ta biết đó là những hệ nào.

## Làm sao ta biết định luật đúng

Phép thử định luật là một loạt phép đo $a$ theo $F$ với một khối lượng, và $a$ theo $m$ với một lực. @lab:cart-second-law là một phép thử như vậy: một vật nặng treo kéo một xe qua một sợi dây, và một điện thoại đặt trên xe ghi lại gia tốc của xe. Đồ thị của $a$ theo lực kéo là một đường thẳng, và hệ số góc của nó là $1/m$, với $m$ là tổng khối lượng chuyển động. Bài thí nghiệm đạt độ chính xác khoảng 2 phần trăm với một xe đồ chơi và một điện thoại, như @fig:cart-a-vs-force cho thấy. Đệm không khí trong phòng thí nghiệm dạy học đạt 1 phần trăm. Chuyển động của các hành tinh và của tàu vũ trụ kiểm tra định luật này, cùng với định luật hấp dẫn, đến nhiều chữ số hơn nhiều (Chương 11 và 12).

## Định luật không còn đúng ở đâu

Định luật không còn đúng ở hai nơi, và cả hai đều nằm ngoài tập này.

- **Tốc độ gần tốc độ ánh sáng.** Động lượng của một vật là $\gamma m\mathbf{v}$ với $\gamma = 1/\sqrt{1 - v^2/c^2}$, và lực là tốc độ biến đổi của động lượng này. Ở một phần mười tốc độ ánh sáng, $\gamma = 1{,}005$. Khi đó $m\mathbf{a}$ lệch khỏi lực 0,5 phần trăm với lực vuông góc với chuyển động và 1,5 phần trăm với lực dọc theo chuyển động, như @fig:relativity-error cho thấy. Với một ô tô chạy \qty{30}{m/s}, sai số khoảng 1 phần $10^{14}$. Nhóm tập R nghiên cứu các vật chuyển động nhanh.
- **Nguyên tử.** Một êlectron trong nguyên tử không có quỹ đạo $x(t)$ nào để ta đặt vào @eq:equation-of-motion. Chuyển động của nó tuân theo cơ học lượng tử (tập Q1). Với một vật lớn, độ trải của vị trí lượng tử rất nhỏ, và vị trí trung bình tuân theo định luật Newton với độ chính xác cao (tập Q1).

::: figure fig:relativity-error {fig=m1-03-relativity-error width=0.9 alt="Log-log plot of the relative error of F equals m a against the speed as a fraction of the speed of light, from ten to the minus eight to 0.9. Two straight lines rise with slope 2 and bend up near the speed of light. Marks show a car, a satellite in low orbit and the Earth on its orbit."}
Sai số tương đối của $\mathbf{F}_\text{net} = m\mathbf{a}$ theo tốc độ $v/c$. Với lực vuông góc với chuyển động, sai số là $\gamma - 1$, và với lực dọc theo chuyển động, sai số là $\gamma^3 - 1$. Ở tốc độ thấp, cả hai tăng theo $v^2/c^2$. Một ô tô chạy \qty{30}{m/s}, một vệ tinh bay \qty{7.7}{km/s} và Trái Đất trên quỹ đạo với \qty{30}{km/s} đều ở rất xa dưới sai số của mọi phép đo trong tập này.
:::

Chương 13 tổng kết các giới hạn này và cho biết độ lớn của chúng với các ví dụ của tập này.

::: check chk:second-law
1. Một hợp lực \qty{12}{N} tác dụng lên một vật \qty{4.0}{kg}. Gia tốc của vật là bao nhiêu? Lực nào gây cho cùng vật đó gia tốc \qty{0.50}{m/s^2}?
2. Một quả bóng được ném lên. Ở điểm cao nhất của quỹ đạo, gia tốc của nó là bao nhiêu, và hợp lực tác dụng lên nó là bao nhiêu?
3. Trong thang máy của @ex:lift-scale, thang máy đi lên với tốc độ không đổi. Cân chỉ bao nhiêu?
:::
