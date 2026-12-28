---
title: Đường đi có lực cản và xoáy
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/04-kck-spinning-paths.md
source_hash: "09e6bb2a"
translator: agent
reviewed_by: ""
---

Đường tròn của @sec:kck-magnus cần ba điều kiện: một $C_\mathrm{L}$ không đổi, một trục quay vuông góc với mặt phẳng của chỗ rẽ, và không có lực nào khác trong mặt phẳng đó. Một cú sút thật vi phạm cả ba điều kiện một chút. Quả bóng đi lên rồi đi xuống, lực cản làm nó chậm lại, và với một độ xoáy cố định, một quả bóng chậm hơn có tham số quay lớn hơn. Không có công thức nào cho toàn bộ đường đi. Trong mục này chúng ta viết các phương trình chuyển động, giải chúng theo từng bước, kiểm tra các bước, và tìm hai hiệu ứng mà đường tròn bỏ sót: đường xoắn ốc và bóng không xoáy.

## Các phương trình chuyển động

Lấy $x$ dọc theo mặt đất về phía mục tiêu, $y$ sang trái và $z$ hướng lên. Quả bóng chịu trọng lực của nó, lực cản dọc theo $-\hat v$ và lực Magnus dọc theo $\hat\omega \times \hat v$. Chia mỗi lực cho $m$, và dùng @eq:kck-drag-length và @eq:kck-curve-radius cho hai độ dài:
$$ \frac{\mathrm{d}\vec r}{\mathrm{d}t} = \vec v , \qquad \frac{\mathrm{d}\vec v}{\mathrm{d}t} = \vec g - \frac{v}{L_\mathrm{D}}\,\vec v + \frac{v}{R}\,(\hat\omega \times \vec v) . $$ {#eq:kck-motion}
Đây là sáu phương trình bậc nhất, cho ba thành phần của $\vec r$ và ba thành phần của $\vec v$. Sáu số ở một thời điểm $t$ là trạng thái của quả bóng. Khi biết trạng thái lúc sút, các phương trình xác định trạng thái ở mỗi thời điểm sau đó.

Các phương trình đúng với không khí đứng yên, một trục quay giữ nguyên hướng, và các hệ số $C_\mathrm{D}$ và $C_\mathrm{L}$ mà chúng ta biết dọc theo đường đi. Dupeux và các đồng nghiệp đã thấy rằng độ xoáy của một quả bóng chuyển động trong nước gần như không đổi trong khi tốc độ của nó giảm [@dupeux2010]. Chúng ta giả thiết điều đó cũng đúng với một quả bóng được sút trong thời gian bay ngắn của nó, nên chúng ta giữ $\vec\omega$ cố định. Các hệ số có thể thay đổi theo tốc độ: chúng ta có thể đưa một $C_\mathrm{L}$ phụ thuộc vào $S$ vào $R$, hoặc một $C_\mathrm{D}$ phụ thuộc vào $\mathrm{Re}$ vào $L_\mathrm{D}$, và phương pháp dưới đây không thay đổi.

## Runge-Kutta bằng tay

M1 đã tính các đường đi trong không khí bằng phương pháp Runge-Kutta bậc bốn, RK4 (M1, @sec:projectiles-in-air). Ở đây chúng ta làm hai bước bằng tay, để thấy phương pháp làm gì. Lấy một phương trình $\mathrm{d}v/\mathrm{d}t = a(v)$, với một bước thời gian $h$. Từ giá trị $v_n$ ở đầu một bước, RK4 lấy bốn hệ số góc:

1. $a_1 = a(v_n)$, hệ số góc ở đầu bước;
2. $a_2 = a(v_n + \tfrac12 h a_1)$, hệ số góc ở giữa bước, tới được bằng $a_1$;
3. $a_3 = a(v_n + \tfrac12 h a_2)$, hệ số góc ở giữa bước một lần nữa, tới được bằng hệ số góc tốt hơn $a_2$;
4. $a_4 = a(v_n + h a_3)$, hệ số góc ở cuối bước, tới được bằng $a_3$.

Sau đó bước dùng một trung bình có trọng số của bốn hệ số góc:
$$ v_{n+1} = v_n + \frac{h}{6}\,(a_1 + 2a_2 + 2a_3 + a_4) . $$ {#eq:kck-rk4}
Với trạng thái của @eq:kck-motion, mỗi hệ số góc là một danh sách sáu số, sáu vế phải, và mỗi bước dịch chuyển cả sáu số cùng lúc. Các trọng số $1, 2, 2, 1$ là các trọng số của quy tắc Simpson cho một tích phân, mà @exr:kck-rk4-simpson dùng tới.

::: example ex:kck-rk4-steps (Hai bước RK4 cho một quả bóng đá)
Một quả bóng đá trên một đường nằm ngang có $\mathrm{d}v/\mathrm{d}t = -v^2/L_\mathrm{D}$, với $L_\mathrm{D} = \qty{75.4}{m}$, từ @eq:kck-drag-length. Nó bắt đầu ở $\qty{25}{m/s}$. Hãy làm hai bước $h = \qty{0.5}{s}$, và so sánh với tốc độ chính xác.

Hệ số góc ở đầu bước là $a_1 = -(\qty{25}{m/s})^2/\qty{75.4}{m} = \qty{-8.2891}{m/s^2}$. Ở giữa bước, với hệ số góc này, tốc độ là $\qty{25}{m/s} + \qty{0.25}{s} \times a_1 = \qty{22.9277}{m/s}$, nên $a_2 = -(\qty{22.9277}{m/s})^2/\qty{75.4}{m} = \qty{-6.9719}{m/s^2}$. Với $a_2$, tốc độ ở giữa bước là $\qty{23.2570}{m/s}$ và $a_3 = \qty{-7.1736}{m/s^2}$. Với $a_3$, tốc độ ở cuối bước là $\qty{21.4132}{m/s}$ và $a_4 = \qty{-6.0812}{m/s^2}$. Theo @eq:kck-rk4,
$$ v_1 = \qty{25}{m/s} + \frac{\qty{0.5}{s}}{6}\,(-8.2891 - 2 \times 6.9719 - 2 \times 7.1736 - 6.0812)\ \mathrm{m/s^2} = \qty{21.4449}{m/s} . $$
Bước thứ hai bắt đầu từ $v_1$ và cho các hệ số góc $\qty{-6.0993}{m/s^2}$, $\qty{-5.2627}{m/s^2}$, $\qty{-5.3738}{m/s^2}$ và $\qty{-4.6666}{m/s^2}$, và $v_2 = \qty{18.7750}{m/s}$ tại $t = \qty{1}{s}$.

Nghiệm chính xác suy ra từ $\mathrm{d}(1/v)/\mathrm{d}t = 1/L_\mathrm{D}$, nên $1/v = 1/v_0 + t/L_\mathrm{D}$, và
$$ v = \frac{v_0}{1 + v_0 t/L_\mathrm{D}} . $$
Nó cho $\qty{21.4448}{m/s}$ tại $\qty{0.5}{s}$ và $\qty{18.7749}{m/s}$ tại $\qty{1}{s}$. Hai bước nửa giây sai lệch ít hơn $\qty{1e-4}{m/s}$.
:::

@fig:kck-rk4-slopes cho thấy bốn hệ số góc của bước thứ nhất. Hệ số góc $a_1$ quá dốc cho cả bước, vì quả bóng chậm lại và lực cản giảm. Các hệ số góc ở giữa và ở cuối bước sửa lại nó, và trung bình rơi đúng trên đường cong.

::: figure fig:kck-rk4-slopes {fig=b1-01-rk4-slopes width=0.9}
Bước RK4 thứ nhất của @ex:kck-rk4-steps. Đường cong màu xám là tốc độ chính xác. Mỗi đoạn thẳng ngắn là một hệ số góc, được vẽ qua điểm mà RK4 tính nó: $a_1$ ở đầu bước, $a_2$ và $a_3$ ở giữa bước, và $a_4$ ở cuối bước. Chấm $v_1$ là kết quả của bước.
:::

## Kiểm tra bước

Bước phải nhỏ đến mức nào? Chúng ta không biết đường đi chính xác của một cú sút, nên chúng ta thử phương pháp với chính nó. Tính cùng một đường bay với bước $h$ và với bước $h/2$. Với RK4, sai số trên một khoảng thời gian cố định giảm theo $h^4$ khi vế phải của các phương trình trơn, nên chia đôi bước sẽ chia sai số cho khoảng $2^4 = 16$. Khi đó hiệu giữa hai kết quả bằng khoảng $15/16$ sai số của kết quả thô hơn. Nếu hiệu đó nhỏ hơn độ chính xác mà bạn cần, bước đã đủ nhỏ. Phương pháp đơn giản nhất, phương pháp Euler, chỉ dùng hệ số góc ở đầu mỗi bước, $v_{n+1} = v_n + h a_1$. Sai số của nó chỉ giảm theo $h$.

@fig:kck-step-error cho thấy phép thử trên một cú sút phạt: quả bóng đá ở $\qty{25}{m/s}$, hướng lên $\qty{17}{°}$, với $C_\mathrm{D} = C_\mathrm{L} = 0{,}25$ và xoáy quanh một trục thẳng đứng. Sau $\qty{1}{s}$, quả bóng ở cách $\qty{20.45}{m}$ dọc theo sân và $\qty{2.88}{m}$ sang bên. Với $h = \qty{0.1}{s}$, phương pháp Euler đặt nó cách điểm đó $\qty{0.533}{m}$, và RK4 đặt nó cách điểm đó $\qty{1.85e-6}{m}$. Ở đây điểm tham chiếu lấy từ RK4 với $h = \qty{1e-4}{s}$, mà sai số của chính nó nhỏ hơn rất nhiều so với các sai số mà chúng ta vẽ. Mỗi lần chia đôi bước chia sai số của RK4 cho 16 và sai số của Euler cho 2.

::: figure fig:kck-step-error {fig=b1-01-step-error width=0.9}
Sai số của vị trí của một cú sút phạt sau $\qty{1}{s}$ theo bước $h$, trên các trục logarit, cho phương pháp Euler và cho RK4. Sai số là khoảng cách tới kết quả của RK4 với $h = \qty{1e-4}{s}$. Các điểm Euler giảm với hệ số góc 1, và các điểm RK4 với hệ số góc 4.
:::

## Đường xoắn ốc

Với một độ xoáy cố định, lực Magnus không tăng theo $v^2$. Dupeux và các đồng nghiệp mô hình hoá lực Magnus lên một quả bóng xoáy là tỉ lệ với $\omega v$ [@dupeux2010]. Theo kí hiệu của chúng ta, $C_\mathrm{L}$ tỉ lệ với $S$, nên $C_\mathrm{L} = C_\mathrm{L0}\, v_0/v$, trong đó $C_\mathrm{L0}$ là giá trị lúc sút. Khi lực cản làm quả bóng chậm lại, $C_\mathrm{L}$ tăng và bán kính của đường cong giảm.

::: derivation der:kck-spiral (Đường xoắn ốc của một quả bóng xoáy)
Lấy một đường nằm ngang với một trục quay thẳng đứng, bỏ qua trọng lực, và gọi $s$ là quãng đường dọc theo đường đi và $\theta$ là hướng của vận tốc. Lực cản tác dụng dọc theo đường đi, nên @eq:kck-speed-decay đúng với $s$ thay cho $x$: $v = v_0 e^{-s/L_\mathrm{D}}$. Hướng quay với tốc độ $\mathrm{d}\theta/\mathrm{d}s = 1/R$, với $R$ từ @eq:kck-curve-radius. Với $C_\mathrm{L} = C_\mathrm{L0}\, v_0/v$, bán kính là $R = R_\mathrm{k}\, v/v_0$, trong đó $R_\mathrm{k}$ là bán kính lúc sút. Vậy
$$ \frac{\mathrm{d}\theta}{\mathrm{d}s} = \frac{1}{R_\mathrm{k}}\, e^{s/L_\mathrm{D}} . $$
Với $\theta = 0$ tại $s = 0$, tích phân là
$$ \theta(s) = \frac{L_\mathrm{D}}{R_\mathrm{k}}\left(e^{s/L_\mathrm{D}} - 1\right) . $$ {#eq:kck-spiral}
:::

Với $s$ nhỏ hơn nhiều so với $L_\mathrm{D}$, $e^{s/L_\mathrm{D}} - 1 \approx s/L_\mathrm{D}$ và $\theta \approx s/R_\mathrm{k}$: đường tròn. Xa hơn, chỗ rẽ tăng ngày càng nhanh, và đường đi cuộn thành một đường xoắn ốc, như trong @fig:kck-spiral. Dupeux và các đồng nghiệp đã quay phim đường xoắn ốc này với các quả bóng xoáy được bắn vào nước, nơi độ dài cản chỉ vài xentimét [@dupeux2010]. Với quả bóng đá của chúng ta, $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$. Ở vạch cầu môn, cách $\qty{25}{m}$, @eq:kck-spiral cho $\theta = \qty{0.393}{rad}$, tức là $\qty{22.5}{°}$, so với $\qty{19.0}{°}$ trên đường tròn. Ở $\qty{35}{m}$ nó cho $\qty{33.8}{°}$ so với $\qty{26.6}{°}$. Quả bóng rẽ nhiều nhất gần cuối đường bay, gần khung thành, nơi thủ môn có ít thời gian nhất. Dupeux và các đồng nghiệp giải thích cú sút phạt của Roberto Carlos vào lưới Pháp năm 1997 theo cách này. Cú sút được thực hiện từ khoảng $\qty{35}{m}$, một khoảng cách cùng cỡ với độ dài cản, và quả bóng cong gắt về phía khung thành gần cuối đường bay [@dupeux2010].

::: figure fig:kck-spiral {fig=b1-01-spiral width=0.7}
Một quả bóng đá nhìn từ trên xuống trên một đường nằm ngang lí tưởng, với độ xoáy cố định, nên $C_\mathrm{L}$ tăng khi quả bóng chậm lại. Đường liền là đường xoắn ốc của @eq:kck-spiral với $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$, và đường đứt nét là đường tròn bán kính $R_\mathrm{k}$. Các chấm đánh dấu $25$ và $\qty{35}{m}$ dọc theo đường đi. Trọng lực bị bỏ qua: một cú sút thật chạm đất rất lâu trước khi đường xoắn ốc khép lại.
:::

## Bóng không xoáy

Một quả bóng được sút gần như không xoáy không có lực Magnus, nhưng nó cũng không bay thẳng. Dòng chảy quanh một quả bóng không xoáy không dừng. Lớp biên rời quả bóng ở những điểm di chuyển, vùng xoáy phía sau lắc từ bên này sang bên kia, và không khí đẩy quả bóng sang bên với một lực thay đổi cả độ lớn lẫn dấu. Một quả bóng đi zíc zắc theo cách này là một **bóng không xoáy**.

Texier và các đồng nghiệp đã nghiên cứu bóng không xoáy trong nhiều môn thể thao [@texier2016]. Trong bóng đá, nó xuất hiện ở các cú sút từ 20 đến $\qty{25}{m/s}$ [@texier2016]. Các tốc độ này gần khủng hoảng lực cản, nơi các lực ngang thay đổi nhiều nhất. Độ dịch ngang tăng theo quãng đường mà quả bóng đi, nên đường zíc zắc cần một đường bay dài. Mô hình của họ cho độ dài ngắn nhất của một zíc zắc,
$$ \lambda = 2\pi d\, \sqrt{\frac{4\rho_\mathrm{b}}{3\rho}} , $$ {#eq:kck-knuckle-length}
trong đó $d$ là đường kính của quả bóng và $\rho_\mathrm{b}$ là khối lượng riêng trung bình của nó [@texier2016]. Độ dài tăng theo đường kính và theo căn bậc hai của khối lượng riêng, nên một quả bóng nhẹ có zíc zắc ngắn: Texier và các đồng nghiệp cho $\qty{9.1}{m}$ với một quả bóng chuyền [@texier2016]. Trong mô hình của họ, độ dịch ngang tăng theo $(x/\lambda)^2$, nên một quả bóng phải bay xa hơn $\lambda$ để có độ dịch lớn hơn đường kính của nó [@texier2016]. Với một quả bóng đá, họ cho $\lambda = \qty{13.5}{m}$, và một cú sút điển hình $\qty{30}{m}$, bằng $2{,}2\lambda$ và có đủ chỗ cho một zíc zắc trọn vẹn [@texier2016]. Quả bóng đá của @sec:kck-flight-without-air có $\rho_\mathrm{b} = \qty{77}{kg/m^3}$. Với nó, @eq:kck-knuckle-length cho $\lambda = \qty{12.8}{m}$, gần với giá trị của họ. Một đường chuyền ngắn thì ngắn hơn $\lambda$. @fig:kck-knuckle cho thấy một mô hình của những đường đi như vậy.

::: figure fig:kck-knuckle {fig=b1-01-knuckle width=0.9}
Một mô hình của bóng không xoáy nhìn từ trên xuống: độ dịch ngang $y$ của một quả bóng đá không xoáy theo quãng đường $x$, với một lực ngang đổi dấu sau mỗi nửa $\lambda = \qty{13.5}{m}$. Bốn đường cong chỉ khác nhau ở pha của lực. Độ lớn của lực được chọn cho hình vẽ, sao cho các độ dịch sau $\qty{30}{m}$ gần bằng một đường kính của quả bóng.
:::

::: check chk:kck-spinning-paths
1. Viết ba thành phần của số hạng Magnus của @eq:kck-motion với $\hat\omega = \hat z$ và $\vec v = (v_x, v_y, v_z)$.
2. Một tầm xa được tính là $\qty{40.130}{m}$ với bước $h$ và $\qty{40.112}{m}$ với bước $h/2$, bằng RK4. Sai số của giá trị thứ hai lớn khoảng bao nhiêu?
3. Với $L_\mathrm{D} = R_\mathrm{k} = \qty{75.4}{m}$, sau $\qty{10}{m}$ một quả bóng xoáy đã quay một góc bao nhiêu, theo @eq:kck-spiral?
:::
