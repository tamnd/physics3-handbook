---
title: Bài tập
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/exercises.md
source_hash: "3f4f4037"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Lấy không khí có $\rho = \qty{1.2}{kg/m^3}$ và $\eta = \qty{1.8e-5}{Pa.s}$ trừ khi bài cho các giá trị khác, và dùng lực cản bậc hai.

## Bay khi không có không khí

::: exercise exr:kck-womens-shot (Quả tạ của nữ) {level=1 kind=computation}
Một quả tạ của nữ có khối lượng $\qty{4.0}{kg}$ và đường kính khoảng $\qty{0.10}{m}$. Nó rời tay ở $\qty{13}{m/s}$. Lấy $C_\mathrm{D} = 0{,}5$. (a) Tìm tốc độ giới hạn của nó và tỉ số $(v/v_t)^2$. (b) Dùng @est:kck-air-small để ước tính phần của tầm xa ở $\qty{45}{°}$ mà không khí lấy đi. (c) Mô hình không có không khí có đủ tốt cho cú ném này không?
:::

::: exercise exr:kck-volleyball (Một cú phát bóng chuyền) {level=1 kind=computation}
Một quả bóng chuyền có khối lượng khoảng $\qty{0.27}{kg}$ và đường kính khoảng $\qty{0.21}{m}$. Lấy $C_\mathrm{D} = 0{,}5$. (a) Tìm độ dài cản và tốc độ giới hạn của nó. (b) Một cú phát bóng thẳng rời tay ở $\qty{20}{m/s}$. Coi đường đi là nằm ngang, và tìm tốc độ của quả bóng sau $\qty{18}{m}$ của sân. (c) Tìm $(v/v_t)^2$ lúc phát bóng. Phép thử 10 phần trăm có cho phép dùng mô hình không có không khí không?
:::

## Lực cản lên một quả bóng

::: exercise exr:kck-linear-decay (Lực cản tuyến tính trên một đường nằm ngang) {level=2 kind=derivation}
Với một quả bóng nhỏ và chậm, lực cản là tuyến tính, $F_\mathrm{D} = bv$, với một hằng số $b$ (M1, @mod:drag). (a) Làm theo @der:kck-drag-length với định luật này trên một đường nằm ngang, và chứng tỏ rằng $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) Tìm $v(x)$ và quãng đường mà ở đó quả bóng dừng lại. (c) So sánh với lực cản bậc hai: theo @eq:kck-speed-decay, một quả bóng chịu lực cản bậc hai có bao giờ dừng lại trên một đường nằm ngang không? Điều này nói gì về giới hạn của mỗi mô hình?
:::

::: exercise exr:kck-crisis-speeds (Những quả bóng nào tới được khủng hoảng?) {level=2 kind=computation}
Lấy số Reynolds tới hạn của một quả cầu nhẵn là $\qty{3.5e5}{}$. (a) Tìm tốc độ mà ở đó một quả bóng nhẵn đạt tới nó, với các đường kính $\qty{40}{mm}$ (một quả bóng bàn), $\qty{0.12}{m}$ (một quả tạ) và $\qty{0.40}{m}$ (một quả bóng bãi biển). (b) Quả bóng nào trong số này có thể vượt qua khủng hoảng trong môn chơi của nó, ở các tốc độ của @sec:kck-flight-without-air? (c) Một quả bóng bãi biển được ném mạnh ở $\qty{16}{m/s}$ chậm lại khi bay. Hãy mô tả điều xảy ra với hệ số cản của nó trong khi bay.
:::

::: exercise exr:kck-altitude (Một cú sút phạt trên cao) {level=2 kind=computation}
Ở Thành phố Mexico, cao khoảng $\qty{2240}{m}$ so với mực nước biển, khối lượng riêng của không khí khoảng $\qty{0.98}{kg/m^3}$. Lấy quả bóng đá của @ex:kck-curve-radius, với cùng $C_\mathrm{D} = C_\mathrm{L} = 0{,}25$. (a) Tìm độ dài cản và bán kính của đường cong ở đó. (b) Tìm độ dịch ngang trên $\qty{25}{m}$, và so sánh nó với giá trị ở mực nước biển. (c) Một cầu thủ nhắm một cú sút phạt như ở mực nước biển. Quả bóng trượt mục tiêu sang bên bao nhiêu?
:::

## Lực Magnus

::: exercise exr:kck-spin-direction (Xoáy ngược và xoáy ngang cùng lúc) {level=1 kind=computation}
Một quả bóng chuyển động dọc theo $x$ với $\vec v = (20, 0, 0)\ \mathrm{m/s}$, với $z$ hướng lên và $y$ hướng sang trái. Nó quay với $\vec\omega = (0, -30, 40)\ \mathrm{rad/s}$. (a) Tìm $\hat\omega$ và $\hat\omega \times \hat v$. (b) Phần nào của độ xoáy là xoáy ngược và phần nào làm quả bóng rẽ sang bên? (c) Lực Magnus đẩy quả bóng theo những hướng nào, và phần nào của nó hướng lên?
:::

::: exercise exr:kck-topspin (Xoáy xuôi trên một mặt bàn) {level=2 kind=computation}
Một quả bóng bàn đi qua mặt bàn dài $\qty{2.74}{m}$ ở tốc độ gần $\qty{10}{m/s}$, với xoáy xuôi. Lấy $C_\mathrm{L} = 0{,}3$ và bỏ qua lực cản. (a) Tìm bán kính của đường cong mà lực Magnus cho khi không có lực nào khác. (b) Tìm độ rơi mà lực Magnus cho trên mặt bàn, từ @eq:kck-shift. (c) Tìm độ rơi mà trọng lực cho trong thời gian đi qua bàn, nếu quả bóng xuất phát theo phương ngang. (d) Vì sao một người chơi đánh mạnh dùng xoáy xuôi?
:::

::: exercise exr:kck-bend-aim (Cần bao nhiêu xoáy cho một độ cong 3 m?) {level=3 kind=computation}
Một cầu thủ muốn một cú sút phạt từ $\qty{20}{m}$ cong $\qty{3}{m}$ sang bên khi tới vạch cầu môn. (a) Tìm bán kính của đường cong cần cho điều này, và hệ số nâng với một quả bóng đá $\qty{0.43}{kg}$ và $\qty{0.22}{m}$. (b) Kiểm tra parabol so với đường tròn ở khoảng cách này. (c) Dùng các giá trị ống khí động của @sec:kck-magnus để ước tính tham số quay, và độ xoáy tính theo số vòng một giây ở $\qty{25}{m/s}$.
:::

::: exercise exr:kck-tightening (Một đường cong ngày càng gắt) {level=3 kind=derivation}
Ở một độ xoáy cố định $\omega$, một tốc độ nhỏ hơn cho một tham số quay lớn hơn. Giả sử $C_\mathrm{L} = kS$ với một hằng số $k$. (a) Chứng tỏ rằng độ cong $1/R$ của đường đi tỉ lệ với $1/v$. (b) Với $v = v_0 e^{-x/L_\mathrm{D}}$ từ @eq:kck-speed-decay, viết $1/R$ như một hàm của $x$. (c) Với một chỗ rẽ nhỏ, độ dịch ngang tuân theo $\mathrm{d}^2 y/\mathrm{d}x^2 = 1/R(x)$, với $y = 0$ và $\mathrm{d}y/\mathrm{d}x = 0$ tại $x = 0$. Giải ra $y(x)$. (d) Lấy $R = L_\mathrm{D} = \qty{75.4}{m}$ lúc bắt đầu. So sánh $y$ ở $\qty{25}{m}$ với giá trị $\qty{4.14}{m}$ của @ex:kck-curve-radius.
:::

## Đường đi có lực cản và xoáy

::: exercise exr:kck-rk4-simpson (RK4 và quy tắc Simpson) {level=2 kind=derivation}
Giả sử độ dốc chỉ phụ thuộc vào thời gian, $\mathrm{d}v/\mathrm{d}t = f(t)$. Khi đó RK4 lấy $a_1$ tại $t_n$, $a_2$ và $a_3$ tại $t_n + h/2$, và $a_4$ tại $t_n + h$. (a) Chứng tỏ rằng $a_2 = a_3$, và rằng @eq:kck-rk4 trở thành quy tắc Simpson, $v_{n+1} = v_n + (h/6)\,[f(t_n) + 4 f(t_n + h/2) + f(t_n + h)]$. (b) Quy tắc Simpson cho diện tích dưới parabol đi qua ba điểm của @fig:kck-exr-simpson. Lấy $t_n = 0$ và chứng tỏ rằng nó đúng chính xác với $f = 1$, $t$, $t^2$ và $t^3$. (c) Tìm sai số của một bước với $f = t^4$. (d) Trong một khoảng thời gian cố định $T$ có $T/h$ bước. Sai số tổng tăng theo $h$ như thế nào? So sánh với độ dốc của đường RK4 trong @fig:kck-step-error.
:::

::: figure fig:kck-exr-simpson {fig=b1-01-exr-simpson width=0.7}
Một độ dốc $f(t)$ trong một bước (nét liền), các giá trị của nó ở đầu, ở giữa và ở cuối bước (các chấm), và parabol đi qua ba chấm (nét đứt).
:::

## Năm môn thể thao

::: exercise exr:kck-wall-height (Qua hàng rào và dưới xà ngang, khi không có không khí) {level=2 kind=computation}
Xét một cú sút phạt khi không có không khí, và coi quả bóng là một chất điểm bắt đầu trên mặt đất với tốc độ $v_0$ và góc $\theta$. Hàng rào cao $\qty{2.0}{m}$ ở $\qty{9.15}{m}$, và xà ngang cao $\qty{2.44}{m}$ ở $\qty{25}{m}$ [@ifab2026]. (a) Viết độ cao $z(x)$ của đường đi với $T = \tan\theta$ và $u = g/(2 v_x^2)$, trong đó $v_x = v_0 \cos\theta$. (b) Viết hai điều kiện, qua hàng rào và dưới xà ngang, thành các bất đẳng thức theo $T$ và $u$. Chứng tỏ rằng cả hai chỉ đúng khi $v_x$ nhỏ hơn khoảng $\qty{25.3}{m/s}$. (c) Tìm $\theta$ và $v_0$ của cú sút có $v_x$ lớn nhất, và thời gian bay của nó tới vạch cầu môn. (d) @fig:kck-exr-wall cho thấy một cú sút với $\qty{30}{m/s}$ và $\qty{16}{°}$. Tìm các độ cao của nó ở hàng rào và ở vạch cầu môn. Lực cản của @sec:kck-sports thay đổi điều gì?
:::

::: figure fig:kck-exr-wall {fig=b1-01-exr-wall width=0.9}
Cú sút phạt của @exr:kck-wall-height, nhìn từ bên, với hàng rào và xà ngang. Đường đi là cú sút với $\qty{30}{m/s}$ và $\qty{16}{°}$, khi không có không khí.
:::

::: exercise exr:kck-net-clear (Một cú đánh nằm ngang qua lưới) {level=2 kind=computation}
Một người chơi quần vợt đánh bóng nằm ngang, không xoáy, từ độ cao $\qty{1.0}{m}$ trên vạch cuối sân. Bỏ qua không khí và coi quả bóng là một chất điểm. Lưới cao $\qty{0.914}{m}$ ở $\qty{11.89}{m}$, và sân dài $\qty{23.77}{m}$ [@itf2024court]. (a) Tìm tốc độ nhỏ nhất mà quả bóng qua được lưới, và điểm quả bóng rơi khi đó. (b) Tìm tốc độ lớn nhất mà quả bóng rơi trong sân, và độ cao của nó ở lưới. (c) @fig:kck-exr-net cho thấy một cú đánh nằm ngang với $\qty{40}{m/s}$. Có cú đánh nằm ngang nào từ $\qty{1.0}{m}$ vừa qua lưới vừa rơi trong sân không? Người chơi phải làm gì?
:::

::: figure fig:kck-exr-net {fig=b1-01-exr-net width=0.9}
Cú đánh nằm ngang của @exr:kck-net-clear với $\qty{40}{m/s}$ từ độ cao $\qty{1.0}{m}$ trên vạch cuối sân, khi không có không khí, được vẽ tới lưới.
:::

::: exercise exr:kck-reverse-swing (Bóng lượn về phía nào?) {level=1 kind=context}
@fig:kck-exr-reverse vẽ dòng chảy quanh một quả bóng cricket ở tốc độ cao, với đường may nghiêng về phía trên như trong @fig:kck-cricket. (a) Dòng chảy rời quả bóng trước ở phía nào? Vùng xoáy bị lệch về phía nào? (b) Quả bóng bị đẩy về phía nào? Đây là lượn thuận hay lượn ngược? (c) Lấy $C_\mathrm{S} = -0{,}1$, trong khoảng của @sec:kck-sports, và tìm độ lượn của một quả bóng nảy cách điểm ném $\qty{17}{m}$. So sánh với độ lượn khi $C_\mathrm{S} = 0{,}3$ trên cùng độ dài.
:::

::: figure fig:kck-exr-reverse {fig=b1-01-exr-reverse width=0.65}
Một hình vẽ dòng chảy quanh quả bóng cricket của @exr:kck-reverse-swing, nhìn từ trên xuống, với không khí đến từ bên trái. Các chấm đánh dấu các điểm nơi dòng chảy rời quả bóng.
:::

::: exercise exr:kck-swing-drag (Lượn khi có lực cản) {level=3 kind=derivation}
Một quả bóng cricket chuyển động trên một đường nằm ngang, nhìn từ trên xuống, với $x$ dọc theo hướng ban đầu của nó và $y$ sang bên. Tính trên một đơn vị khối lượng, lực cản là $-(v/L_\mathrm{D})\,\vec v$ và lực lượn có độ lớn $v^2/R$, vuông góc với $\vec v$ và hướng về $+y$, với một hằng số $R = 2m/(\rho C_\mathrm{S} A)$. (a) Viết $\mathrm{d}v_x/\mathrm{d}t$ và $\mathrm{d}v_y/\mathrm{d}t$. (b) Đặt $p = \mathrm{d}y/\mathrm{d}x = v_y/v_x$. Chứng tỏ rằng $\mathrm{d}p/\mathrm{d}x = (1 + p^2)^{3/2}/R$, không có $L_\mathrm{D}$ trong đó. (c) Đây là đường đi gì, và nó cho gì khi $p$ nhỏ? So sánh với @eq:kck-swing. (d) Với một quả bóng thật, lực cản vẫn có vai trò. Tại sao? Dùng các giá trị của $C_\mathrm{S}$ trong @sec:kck-sports.
:::

## Bài thực hành

::: exercise exr:kck-lab-sidespin (Xoáy ngang trên quả bóng của bài thực hành) {level=2 kind=data}
Dùng hệ số nâng trung bình trong bản ghi của bạn ở @lab:kck-spinning-ball, hoặc $C_\mathrm{L} = 0{,}252 \pm 0{,}005$ của bản ghi mẫu (số đo mô phỏng). Ném cùng quả bóng nằm ngang, ở cùng tham số quay, với trục quay thẳng đứng, như trong @fig:kck-exr-sidespin. Bỏ qua sự thay đổi của tốc độ, để $C_\mathrm{L}$ không đổi. (a) Tìm bán kính của đường cong. (b) Tìm độ dịch ngang $y$ sau $\qty{3}{m}$ theo @eq:kck-shift, và độ bất định của nó từ độ bất định của $C_\mathrm{L}$. (c) Kiểm tra parabol so với đường tròn. (d) Tìm độ dài cản của quả bóng với $C_\mathrm{D} = 0{,}5$, và tốc độ sau $\qty{3}{m}$ tính theo phần của tốc độ ban đầu. Ở một độ xoáy cố định, sự giảm tốc độ làm độ dịch lớn hơn hay nhỏ hơn? Lấy $C_\mathrm{L}$ tăng theo $S$, như trong @sec:kck-magnus.
:::

::: figure fig:kck-exr-sidespin {fig=b1-01-exr-sidespin width=0.9}
Quả bóng của bài thực hành trong @exr:kck-lab-sidespin, được ném với xoáy ngang và nhìn từ trên xuống, với $C_\mathrm{L} = 0{,}252$ từ bản ghi mẫu (số đo mô phỏng). Đường nét đứt là đường của cú ném. Mũi tên đánh dấu độ dịch $y$ sau $\qty{3}{m}$.
:::
