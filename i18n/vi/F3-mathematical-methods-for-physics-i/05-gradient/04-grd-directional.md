---
title: Đạo hàm theo hướng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/04-grd-directional.md
source_hash: "a74ddff9"
translator: agent
reviewed_by: ""
---

Một con đường lên đồi hiếm khi đi theo lối dốc nhất. Một con đường ô tô, một lối đi bộ hay một đường trượt tuyết cắt ngang sườn dốc theo một góc, và độ dốc mà bạn cảm thấy trên nó nhỏ hơn độ dốc lớn nhất. Gradient cho độ dốc theo mọi hướng, chỉ với một tích vô hướng.

## Độ dốc theo một hướng

Hãy chọn một hướng trên bản đồ, với một vectơ đơn vị $\hat{\mathbf{u}}$, và đi theo nó từ điểm P. Sau một quãng $s$, bạn ở $\mathbf{r}_P + s\hat{\mathbf{u}}$, và trường ở đó là một hàm chỉ của $s$. Đạo hàm của nó tại $s = 0$ là đạo hàm theo hướng của $f$ theo $\hat{\mathbf{u}}$, viết là $D_{\hat{\mathbf{u}}} f$. Hãy chia @eq:grd-df cho bước $\mathrm{d}s$, với $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$:
$$ D_{\hat{\mathbf{u}}} f = \frac{\mathrm{d}f}{\mathrm{d}s} = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta . $$ {#eq:grd-directional}
Đây là quy tắc đạo hàm hàm hợp (@eq:ser-chain) cho một hàm hai biến, mỗi biến phụ thuộc vào $s$. Math 3.0 cho chứng minh của nó trong math3:N2, Chương 5. Các đạo hàm riêng là hai trường hợp của @eq:grd-directional: $\partial f/\partial x$ là đạo hàm theo hướng $\hat{\mathbf{x}}$, và $\partial f/\partial y$ là đạo hàm theo hướng $\hat{\mathbf{y}}$.

Đạo hàm theo hướng là hình chiếu của gradient lên hướng đó (@eq:vec-projection). Hãy cắt mặt của trường bằng một mặt phẳng thẳng đứng qua P theo $\hat{\mathbf{u}}$, và mặt cắt là một đường cong. Đạo hàm theo hướng là hệ số góc của đường cong đó tại P, như trong @fig:grd-cut. Khi mặt phẳng quay quanh P, hệ số góc của mặt cắt đi từ $+\lvert \nabla f \rvert$ theo gradient, qua không dọc theo đường đồng mức, tới $-\lvert \nabla f \rvert$ ngược với gradient.

::: figure fig:grd-cut {fig=f3-05-cut width=1 interactive=directional-slope}
Đạo hàm theo hướng là hệ số góc của một mặt cắt. (a) Bản đồ của ngọn đồi tròn, với gradient tại P và một hướng $\hat{\mathbf{u}}$ hợp với nó một góc $\theta$. (b) Độ cao dọc theo đường thẳng qua P theo hướng $\hat{\mathbf{u}}$, với tiếp tuyến tại P. Hệ số góc của nó là $\hat{\mathbf{u}} \cdot \nabla h = \lvert \nabla h \rvert \cos\theta$.
:::

::: example ex:grd-slope-north-east (Độ dốc về phía đông bắc)
Trên ngọn đồi tròn của @ex:grd-steepest-climb, tại P, gradient là $\nabla h = -0{,}1331\,\hat{\mathbf{x}} - 0{,}1997\,\hat{\mathbf{y}}$. Một con đường rời P về phía đông bắc. Tìm độ dốc của nó.

*Ước lượng.* Đỉnh ở phía tây nam, nên một con đường về phía đông bắc đi xuống, gần theo lối dốc nhất. Độ lớn của độ dốc của nó nhỏ hơn 0,24 một chút, và nó âm.

*Hướng.* Vectơ đơn vị về phía đông bắc là $\hat{\mathbf{u}} = (\hat{\mathbf{x}} + \hat{\mathbf{y}})/\sqrt{2}$.

*Độ dốc.* Theo @eq:grd-directional,
$$ D_{\hat{\mathbf{u}}} h = \frac{-0.1331 - 0.1997}{\sqrt{2}} = -0.2353 . $$
Con đường hạ khoảng \qty{24}{cm} cho mỗi mét.

*Kiểm tra.* Độ lớn $0{,}2353$ nhỏ hơn độ dốc lớn nhất 0,2400. Góc giữa con đường và $-\nabla h$ là $\arccos(0{,}2353/0{,}2400) = 11{,}3^\circ$, chính là góc giữa hướng đông bắc và đường thẳng từ đỉnh qua P.
:::

## Khúc quanh gấp

Một lối đi bộ hiếm khi leo với độ dốc lớn hơn khoảng 0,10, và nhiều sườn đồi dốc hơn thế. Vì vậy lối đi cắt ngang sườn dốc theo một góc, và quay ngược lại ở cuối mỗi đoạn: một khúc quanh gấp. Nếu độ dốc lớn nhất là $\lvert \nabla h \rvert$ và lối đi có độ dốc $G$, @eq:grd-directional cho góc $\theta$ giữa lối đi và gradient:
$$ \cos\theta = \frac{G}{\lvert \nabla h \rvert} . $$ {#eq:grd-switchback}
Trên một sườn dốc 0,40 (một góc $21{,}8^\circ$), một lối đi có $G = 0{,}10$ hợp với gradient một góc $\theta = 75{,}5^\circ$, lệch $14{,}5^\circ$ so với đường đồng mức. Khi đó mỗi mét độ cao cần \qty{10}{m} lối đi thay vì \qty{2.5}{m} đi thẳng lên. @fig:grd-hiker cho thấy lối đi trên một bản đồ. Một con đường cho ô tô có $G$ nhỏ hơn và các đoạn dài hơn.

::: figure fig:grd-hiker {fig=f3-05-hiker width=1}
Một lối đi có các khúc quanh gấp. (a) Bản đồ của một sườn đồi, với gradient và một lối đi (màu nhấn) cắt các đường đồng mức, hợp với gradient một góc $\theta$, với $\cos\theta = G/\lvert \nabla h \rvert$. (b) Độ cao dọc theo lối đi và dọc theo đường dốc nhất: lối đi leo cùng một độ cao trên một quãng dài hơn.
:::

Quy tắc này dùng được theo cả hai chiều. Nếu một lối đi trên bản đồ cắt các đường đồng mức, hợp với đường dốc nhất một góc $\theta$, thì độ dốc của nó là $\lvert \nabla h \rvert \cos\theta$. Một lối đi chạy dọc theo một đường đồng mức thì nằm ngang, dù sườn đồi dốc đến đâu.

## Tốc độ thay đổi dọc theo một đường đi

Bây giờ hãy cho một đầu dò chuyển động qua một trường, với vận tốc $\mathbf{v}$. Trong thời gian $\mathrm{d}t$, nó dịch chuyển $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$, và theo @eq:grd-df trường mà nó đọc được thay đổi $\nabla f \cdot \mathbf{v}\,\mathrm{d}t$. Vậy tốc độ thay đổi của số đọc của nó là
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \nabla f \cdot \mathbf{v} = \lvert \mathbf{v} \rvert \, D_{\hat{\mathbf{v}}} f , $$ {#eq:grd-rate-path}
với một trường không thay đổi theo thời gian. Tốc độ thay đổi bằng tốc độ chuyển động nhân với đạo hàm theo hướng chuyển động. Một đầu dò chuyển động dọc theo một mặt mức đọc được một giá trị không đổi, dù nó chuyển động nhanh đến đâu.

::: example ex:grd-drone (Một máy bay không người lái trong không khí ấm)
Vào một buổi sáng lặng gió, một máy bay không người lái mang một nhiệt kế bay trên vùng đất bằng gần một thị trấn. Thị trấn ở phía đông, và không khí ấm hơn về phía đó, với $\partial T/\partial x = \qty{0.0020}{K/m}$. Không khí lạnh đi theo độ cao, với $\partial T/\partial z = \qty{-0.0065}{K/m}$. Máy bay leo về phía đông với tốc độ $\qty{5.0}{m/s}$, ở góc $30^\circ$ so với mặt đất. Tìm tốc độ thay đổi số đọc của nó.

*Ước lượng.* Tốc độ leo là \qty{2.5}{m/s}, và độ lạnh đi theo độ cao trên mỗi mét lớn gấp ba lần độ ấm lên về phía thị trấn. Vậy số đọc giảm khoảng $(\qty{0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{0.016}{K/s}$ do việc leo, trừ đi một phần do chuyển động về phía đông.

*Vận tốc.* Với $x$ hướng về phía đông và $z$ hướng lên, $v_x = (\qty{5.0}{m/s})\cos 30^\circ = \qty{4.330}{m/s}$ và $v_z = (\qty{5.0}{m/s})\sin 30^\circ = \qty{2.5}{m/s}$.

*Tốc độ thay đổi.* Theo @eq:grd-rate-path,
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = (\qty{0.0020}{K/m})(\qty{4.330}{m/s}) + (\qty{-0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{-0.00759}{K/s} . $$
Trong một phút, số đọc giảm \qty{0.455}{K}.

*Kiểm tra.* Về đơn vị: K/m nhân với m/s cho K/s. Riêng chuyển động về phía đông cho $+\qty{0.0087}{K/s}$ và riêng việc leo cho $-\qty{0.0163}{K/s}$; hai phần cộng lại, như tích vô hướng nói.
:::

Một nhiệt kế phản ứng chậm sẽ trễ so với tốc độ thay đổi của @eq:grd-rate-path. Vì lí do này, người điều khiển một chuyến khảo sát bằng máy bay không người lái bay chậm qua những nơi có gradient lớn.

::: check chk:grd-directional
1. Tại một điểm có $\nabla f = 3\,\hat{\mathbf{x}} - 4\,\hat{\mathbf{y}}$, tìm đạo hàm theo hướng $\hat{\mathbf{u}} = (3\,\hat{\mathbf{x}} + 4\,\hat{\mathbf{y}})/5$.
2. Một sườn đồi có độ dốc lớn nhất 0,30. Một con đường cắt ngang sườn dốc, hợp với đường dốc nhất một góc $60^\circ$. Tìm độ dốc của con đường.
3. Một chiếc thuyền chạy với tốc độ \qty{2.0}{m/s} dọc theo một đường đồng mức của độ sâu trên một hải đồ. Số đọc độ sâu của nó thay đổi nhanh đến đâu?
:::
