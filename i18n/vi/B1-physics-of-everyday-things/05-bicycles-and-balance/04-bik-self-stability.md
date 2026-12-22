---
title: Tự ổn định
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/04-bik-self-stability.md
source_hash: "20ab70e3"
translator: agent
reviewed_by: ""
---

Đẩy một chiếc xe đạp không người lái cho chạy rồi buông tay, xe có thể lăn thêm nhiều mét trước khi đổ. Không ai lái, vậy mà xe vẫn đứng. Ở @sec:bik-steering-geometry ta đã thấy xe đạp đang nghiêng tự lái bánh trước vào phía nghiêng. Đó chính là cách giữ thăng bằng bằng tay lái của @sec:bik-balance-by-steering, do xe tự làm. Mục này hỏi cách đó có tác dụng ở những tốc độ nào, và những bộ phận nào của xe làm nên nó.

## Chiếc xe đạp tự chạy

Lái vào phía nghiêng chỉ có ích ở tốc độ thích hợp. Khi đi chậm như người đi bộ, góc lái cần để giữ một góc nghiêng, $\const{g}w\phi/v^2$, rất lớn (@sec:bik-balance-by-steering). Góc tự lái nhỏ không kịp đưa các điểm tiếp xúc trở về, và xe đổ. Ở tốc độ cao hơn, cũng góc lái đó dời các điểm tiếp xúc nhanh, và góc nghiêng tắt dần. Tốc độ quá cao lại gây ra vấn đề mới: xe lái quá ít, quá muộn, và đổ chậm sang một bên.

Xe đạp **tự ổn định** ở một tốc độ khi, không người lái và không điều khiển, một góc nghiêng hay góc lái nhỏ tự tắt dần. Xe đạp tự ổn định ở một tốc độ sẽ trở lại thẳng đứng sau một cú đẩy nhỏ sang bên. Khi đó người đi xe không cần làm gì để đứng vững. Dải tốc độ này phụ thuộc vào thiết kế.

## Xe đạp chuẩn

Để tìm dải tốc độ này, ta cần các phương trình cho góc nghiêng và góc lái cùng lúc. Năm 1899, Whipple viết các phương trình đó cho một chiếc xe đạp gồm bốn phần cứng. Đó là bánh sau, khung xe cùng người đi xe, khung trước gồm phuộc và tay lái, và bánh trước. Các bánh xe mỏng, chạm đất tại một điểm và lăn không trượt. Người đi xe là một vật rắn gắn chặt vào khung, tay không cầm lái. Năm 2007, Meijaard và các đồng nghiệp kiểm tra lại các phương trình này và đưa ra một xe đạp mô hình với đầy đủ số liệu, gọi là xe đạp chuẩn [@meijaard2007]. @fig:bik-benchmark vẽ xe này, và bảng cho các số liệu chính của nó [@meijaard2007].

::: figure fig:bik-benchmark {fig=b1-05-benchmark width=0.6}
Xe đạp chuẩn của Meijaard và các đồng nghiệp, nhìn từ bên cạnh và vẽ đúng tỉ lệ, đầu xe ở bên phải. Chiều dài cơ sở là $\qty{1.02}{m}$, khoảng vết là $\qty{0.08}{m}$ và góc cổ lái là $72°$. Các đường tròn chia bốn đánh dấu khối tâm của khung xe cùng người đi xe, $\qty{85}{kg}$, và của khung trước, $\qty{4}{kg}$. Bánh sau có bán kính $\qty{0.30}{m}$ và bánh trước $\qty{0.35}{m}$.
:::

| Bộ phận | Số liệu |
| --- | --- |
| chiều dài cơ sở $w$ | $\qty{1.02}{m}$ |
| khoảng vết $c$ | $\qty{0.08}{m}$ |
| góc cổ lái $\theta$ | $72°$ |
| bánh sau | bán kính $\qty{0.30}{m}$, khối lượng $\qty{2}{kg}$ |
| khung xe cùng người đi xe | khối lượng $\qty{85}{kg}$, khối tâm ở trước điểm tiếp xúc sau $\qty{0.3}{m}$ và cao $\qty{0.9}{m}$ |
| khung trước | khối lượng $\qty{4}{kg}$, khối tâm ở trước điểm tiếp xúc sau $\qty{0.9}{m}$ và cao $\qty{0.7}{m}$ |
| bánh trước | bán kính $\qty{0.35}{m}$, khối lượng $\qty{3}{kg}$, mômen quán tính quanh trục bánh $\qty{0.28}{kg\,m^2}$ |

Với góc nghiêng $\phi$ nhỏ và góc lái $\delta$ nhỏ ở tốc độ không đổi $v$, các phương trình là tuyến tính. Đặt hai góc vào cột $\mathbf{q}$. Khi đó
$$ \mathbf{M}\ddot{\mathbf{q}} + v\,\mathbf{C}_1\dot{\mathbf{q}} + \left(\const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2\right)\mathbf{q} = \mathbf{0} , \qquad \mathbf{q} = \begin{pmatrix} \phi \\ \delta \end{pmatrix} , $$ {#eq:bik-benchmark}
trong đó $\mathbf{M}$, $\mathbf{C}_1$, $\mathbf{K}_0$ và $\mathbf{K}_2$ là các ma trận số 2 nhân 2, tính từ thiết kế [@meijaard2007]. Hàng thứ nhất là cân bằng mômen lực quanh trục nghiêng, hàng thứ hai quanh trục lái. $\mathbf{M}$ chứa các khối lượng và mômen quán tính. $\mathbf{K}_0$ chứa các mômen lực của trọng lực, như cú đổ của @eq:bik-fall và sự tự lái của @eq:bik-steer-torque. Các số hạng chứa $v$ và $v^2$ chứa chuyển động rẽ của @eq:bik-steer-lean và sự quay của các bánh xe. @eq:bik-benchmark là @eq:bik-steer-lean viết đầy đủ.

Làm sao đọc ra chuyển động từ @eq:bik-benchmark? Thử một chuyển động trong đó cả hai góc cùng tăng hay cùng giảm với cùng một tốc độ, $\mathbf{q} = \mathbf{q}_0 e^{\lambda t}$. Khi đó $\ddot{\mathbf{q}} = \lambda^2\mathbf{q}$, và @eq:bik-benchmark trở thành
$$ \left(\lambda^2\mathbf{M} + \lambda v\,\mathbf{C}_1 + \const{g}\,\mathbf{K}_0 + v^2\,\mathbf{K}_2\right)\mathbf{q}_0 = \mathbf{0} . $$ {#eq:bik-eigen}
Phương trình này có nghiệm $\mathbf{q}_0 \ne \mathbf{0}$ chỉ khi định thức của ma trận bằng không. Định thức là đa thức bậc bốn theo $\lambda$, nên có bốn tốc độ $\lambda$, gọi là các giá trị riêng. Mỗi giá trị là một cách chuyển động của xe. Một $\lambda$ thực cho góc nghiêng tăng hay tắt dần mà không dao động. Một cặp $\lambda = \sigma \pm i\omega$ phức cho dao động với tần số góc $\omega$, và biên độ thay đổi theo $e^{\sigma t}$. Xe tự ổn định khi mọi giá trị riêng đều có phần thực âm.

## Tốc độ dao động lắc và tốc độ lật nghiêng

@fig:bik-eigenvalues vẽ phần thực của bốn giá trị riêng của xe đạp chuẩn theo tốc độ. Khi đứng yên có hai cặp, $\pm\qty{3.13}{s^{-1}}$ và $\pm\qty{5.53}{s^{-1}}$. Cặp $\pm\qty{3.13}{s^{-1}}$ chủ yếu là nghiêng. Đó là cú đổ của @sec:bik-balance-by-steering, với hằng số thời gian $1/\qty{3.13}{s^{-1}} = \qty{0.319}{s}$. Cặp $\pm\qty{5.53}{s^{-1}}$ chủ yếu là lái: tay lái ngoặt hẳn sang một bên.

::: figure fig:bik-eigenvalues {fig=b1-05-eigenvalues width=0.9 interactive=bik-eigenvalues}
Phần thực của các giá trị riêng của xe đạp chuẩn theo tốc độ, tính từ @eq:bik-eigen. Ở nơi hai giá trị riêng tạo thành một cặp phức, một đường cong, dao động lắc, cho phần thực chung của chúng. Đường dao động lắc cắt không tại $v_\mathrm{w} = \qty{4.29}{m/s}$, còn đường lật nghiêng tại $v_\mathrm{c} = \qty{6.02}{m/s}$. Giữa hai tốc độ này, trong dải tô nhạt, mọi phần thực đều âm và xe tự ổn định. Trong hình động, bạn chọn tốc độ, rồi hình cho thấy chuyển động sau một cú đẩy và các giá trị riêng ở tốc độ đó.
:::

Tại $\qty{0.684}{m/s}$, hai tốc độ tăng nhập lại thành một cặp phức, gọi là *dao động lắc* [@meijaard2007]. Trong dao động lắc, xe lắc từ bên này sang bên kia, và góc lái dao động cùng góc nghiêng. Dưới $v_\mathrm{w} = \qty{4.29}{m/s}$, dao động lớn dần. Trên tốc độ đó, dao động tắt dần [@meijaard2007]. Giá trị riêng thứ ba, *lật nghiêng*, là số thực. Nó âm cho tới $v_\mathrm{c} = \qty{6.02}{m/s}$, và trên $v_\mathrm{c}$ thì nhỏ và dương. Giá trị thứ tư, bám vết, lớn và âm ở mọi tốc độ. Đó là bánh trước tự xoay theo hướng chuyển động, như bánh xe đẩy siêu thị.

Vậy xe đạp chuẩn tự ổn định từ $\qty{4.29}{m/s}$ tới $\qty{6.02}{m/s}$, tức từ $\qty{15.5}{km/h}$ tới $\qty{21.7}{km/h}$. Trên $v_\mathrm{c}$, xe đổ chậm theo đường xoắn ốc. Ở $\qty{7}{m/s}$, giá trị riêng lật nghiêng là $\qty{0.103}{s^{-1}}$, nên góc nghiêng tăng lên $e$ lần trong $\qty{9.7}{s}$. Người đi xe sửa cú đổ chậm như vậy mà không tốn sức, nên lật nghiêng ở tốc độ cao không gây khó cho người đi xe.

::: example ex:bik-weave-5 (Dao động lắc ở 5 m/s)
Ở $v = \qty{5.0}{m/s}$, dao động lắc của xe đạp chuẩn có các giá trị riêng $\lambda = -0{,}775 \pm 4{,}465i$ tính bằng $\unit{s^{-1}}$ [@meijaard2007]. Tìm thời gian của một dao động và quãng đường xe lăn được trong thời gian đó. Tìm cả thời gian để biên độ dao động giảm một nửa.

*Ước lượng.* Tần số góc khoảng $\qty{4.5}{s^{-1}}$, nên một dao động mất khoảng $2\pi/\qty{4.5}{s^{-1}} \approx \qty{1.4}{s}$, và xe lăn khoảng $\qty{7}{m}$. Biên độ giảm theo $e^{-0{,}8t}$, nên giảm một nửa trong chưa tới một giây.

*Lời giải.* Một dao động mất
$$ T = \frac{2\pi}{\omega} = \frac{2\pi}{\qty{4.465}{s^{-1}}} = \qty{1.407}{s} . $$
Trong thời gian này xe lăn $vT = \qty{5.0}{m/s} \times \qty{1.407}{s} = \qty{7.04}{m}$. Biên độ dao động bằng $e^{\sigma t}$ lần biên độ lúc đầu, với $\sigma = \qty{-0.775}{s^{-1}}$. Biên độ giảm một nửa khi $e^{\sigma t} = 1/2$, tại
$$ t = \frac{\ln 2}{0.775}\ \unit{s} = \qty{0.894}{s} . $$

*Kiểm tra.* Sau một dao động, biên độ bằng $e^{-0{,}775 \times 1{,}407} = 0{,}336$ lần biên độ lúc đầu. Vậy một cú đẩy ở $\qty{5}{m/s}$ gây ra vài dao động nhỏ rồi tắt. Vết bánh trước lượn quanh vết bánh sau với bước sóng khoảng $\qty{7}{m}$.
:::

## Con quay hồi chuyển của bánh trước

Nhiều người nói xe đạp đứng được vì các bánh xe là con quay hồi chuyển. Bánh trước đang quay đúng là có lái xe, nhưng theo cách khác. Bánh trước của xe đạp chuẩn có mômen quán tính $I = \qty{0.28}{kg\,m^2}$ quanh trục bánh [@meijaard2007]. Bánh quay $v/r$ radian mỗi giây, nên mômen động lượng riêng là $L = Iv/r$. Ở $\qty{5}{m/s}$, $L = \qty{0.28}{kg\,m^2} \times \qty{5}{m/s}/\qty{0.35}{m} = \qty{4.0}{kg\,m^2/s}$.

Khi xe bắt đầu nghiêng với tốc độ $\dot\phi$, trục bánh trước nghiêng theo. Vậy $\mathbf{L}$ quay với tốc độ $\dot\phi$. Theo @eq:torque-angular-momentum-system, việc này cần một mômen lực độ lớn $L\dot\phi$ quanh một đường thẳng đứng, như trong tuế sai của @eq:precession-rate. Phuộc quay tự do quanh trục lái, nên không thể tạo mômen lực này. Thay vào đó, bánh xe quay quanh trục lái, vào phía nghiêng. Với tốc độ nghiêng $\qty{0.2}{rad/s}$ ở $\qty{5}{m/s}$, mômen lực là $\qty{4.0}{kg\,m^2/s} \times \qty{0.2}{s^{-1}} = \qty{0.8}{N m}$. Đó là cỡ mômen lực của khoảng vết ở góc nghiêng vài độ (@sec:bik-steering-geometry).

Liệu con quay hồi chuyển có thể tự giữ xe đứng thẳng không? Lấy người và xe nặng $\qty{80}{kg}$ với $h = \qty{1.1}{m}$, các giá trị mô hình, nghiêng $5°$. Trọng lực có mômen $\qty{80}{kg} \times \const{g} \times \qty{1.1}{m} \times \sin 5° = \qty{75.2}{N m}$ quanh đường tiếp xúc. Bánh xe đang quay chỉ cân bằng được mômen lực như vậy bằng tuế sai, với tốc độ $\Omega = \qty{75.2}{N m}/\qty{4.0}{kg\,m^2/s} = \qty{18.8}{rad/s}$ quanh phương thẳng đứng. Bánh trước sẽ phải quay vòng ba lần mỗi giây. Vậy con quay hồi chuyển không giữ xe đứng thẳng; nó giúp xe tự lái.

## Xe đạp không có con quay hồi chuyển và không có khoảng vết

Con quay hồi chuyển và khoảng vết đều lái bánh xe vào phía nghiêng, nên có thể xe đạp không cần cái nào. Năm 2011, Kooijman và các đồng nghiệp chế tạo một chiếc xe đạp để kiểm tra điều này, gọi là xe đạp hai khối lượng (two-mass-skate bicycle, @fig:bik-tms). Bên cạnh mỗi bánh có một bánh thứ hai không chạm đất, quay theo chiều ngược lại. Vậy mỗi cặp bánh không có mômen động lượng riêng. Khoảng vết của xe là $\qty{-4}{mm}$: điểm tiếp xúc nằm trước trục lái. Góc cổ lái là $83°$ và chiều dài cơ sở là $\qty{0.750}{m}$ [@kooijman2011].

::: figure fig:bik-tms {fig=b1-05-tms width=0.6}
Xe đạp hai khối lượng của Kooijman và các đồng nghiệp, nhìn từ bên cạnh, đầu xe ở bên phải, không đúng tỉ lệ. Phía trên mỗi bánh có một bánh thứ hai không chạm đất, quay theo chiều ngược lại, như các mũi tên cong cho thấy. Trục lái gần thẳng đứng và gặp mặt đất hơi sau điểm tiếp xúc trước, nên khoảng vết âm. Một khối lượng trên khung trước nằm trước trục lái, và một khối lượng thứ hai nằm trên khung sau.
:::

Được đẩy đi trong một phòng tập rồi bị va từ bên cạnh, xe tự trở lại thẳng đứng [@kooijman2011]. Mô hình @eq:bik-benchmark, với các số liệu của xe này, cũng có một dải tốc độ tự ổn định. Điều làm nên sự ổn định là vị trí của các khối lượng. Khối lượng của khung trước nằm trước trục lái. Vì thế trọng lực của nó lái bánh xe vào phía nghiêng, như khoảng vết làm trên một xe đạp thường. Cùng nghiên cứu đó cho thấy điều ngược lại. Một xe đạp mô hình có khoảng vết dương và bánh xe quay, nhưng các khối lượng đặt khác, thì không ổn định ở mọi tốc độ [@kooijman2011].

Vậy không có bộ phận riêng lẻ nào giữ xe đạp đứng. Khoảng vết, sự quay của bánh trước và khối lượng phía trước đều lái bánh xe vào phía nghiêng. Sự tự ổn định đến từ cách chúng phối hợp với nhau theo tốc độ [@meijaard2007; @kooijman2011].

::: check chk:bik-self-stability
1. Ở $\qty{6}{m/s}$, dao động lắc của xe đạp chuẩn có các giá trị riêng $-1{,}526 \pm 5{,}877i$ tính bằng $\unit{s^{-1}}$. Tìm thời gian của một dao động.
2. Một giá trị riêng thực là $\qty{-0.323}{s^{-1}}$. Chuyển động cần bao lâu để giảm còn $1/e$ độ lớn ban đầu?
3. Vì sao bánh trước đang quay không thể giữ một chiếc xe đạp đứng yên khỏi đổ?
:::
