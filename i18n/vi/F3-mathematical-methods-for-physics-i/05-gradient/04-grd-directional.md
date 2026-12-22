---
title: Đạo hàm theo hướng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/04-grd-directional.md
source_hash: "28f633f1"
translator: agent
reviewed_by: ""
---

Hãy nhìn một người đạp xe lên con phố dốc, lượn từ mép đường này sang mép đường kia. Quãng đường dài hơn, nhưng mỗi mét đường bớt dốc hơn. Đường ô tô, lối đi bộ hay đường trượt tuyết cũng dùng mẹo ấy: chúng cắt chéo sườn dốc. Chỉ với một tích vô hướng, gradient cho biết độ dốc theo mọi hướng.

## Độ dốc theo một hướng

Hãy chọn một hướng trên bản đồ, cho bởi vectơ đơn vị $\hat{\mathbf{u}}$, và đi theo hướng đó từ điểm P. Sau quãng đường $s$, bạn ở $\mathbf{r}_P + s\hat{\mathbf{u}}$, và trường ở đó chỉ còn là hàm của $s$. Đạo hàm của hàm này tại $s = 0$ là đạo hàm của $f$ theo hướng $\hat{\mathbf{u}}$, viết là $D_{\hat{\mathbf{u}}} f$. Chia @eq:grd-df cho $\mathrm{d}s$, với $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$:
$$ D_{\hat{\mathbf{u}}} f = \frac{\mathrm{d}f}{\mathrm{d}s} = \hat{\mathbf{u}} \cdot \nabla f = \lvert \nabla f \rvert \cos\theta . $$ {#eq:grd-directional}
Đây là quy tắc đạo hàm hàm hợp (@eq:ser-chain) cho hàm hai biến, trong đó mỗi biến phụ thuộc vào $s$. Phần chứng minh có trong Math 3.0, ở math3:N2, Chương 5. Hai đạo hàm riêng là hai trường hợp của @eq:grd-directional: $\partial f/\partial x$ là đạo hàm theo hướng $\hat{\mathbf{x}}$, và $\partial f/\partial y$ là đạo hàm theo hướng $\hat{\mathbf{y}}$.

Đạo hàm theo hướng là hình chiếu của gradient lên hướng đó (@eq:vec-projection). Cắt mặt biểu diễn trường bằng một mặt phẳng thẳng đứng qua P theo $\hat{\mathbf{u}}$, ta được một đường cong. Đạo hàm theo hướng là hệ số góc của đường cong đó tại P, như trong @fig:grd-cut. Bây giờ hãy xoay mặt phẳng quanh P. Hệ số góc của đường cắt là $+\lvert \nabla f \rvert$ khi đi theo gradient, bằng không khi đi dọc đường đồng mức, và là $-\lvert \nabla f \rvert$ khi đi ngược gradient.

::: figure fig:grd-cut {fig=f3-05-cut width=1 interactive=directional-slope}
Đạo hàm theo hướng là hệ số góc của một mặt cắt. (a) Bản đồ của ngọn đồi tròn, với gradient tại P và một hướng $\hat{\mathbf{u}}$ hợp với nó một góc $\theta$. (b) Độ cao dọc theo đường thẳng qua P theo hướng $\hat{\mathbf{u}}$, với tiếp tuyến tại P. Hệ số góc của nó là $\hat{\mathbf{u}} \cdot \nabla h = \lvert \nabla h \rvert \cos\theta$.
:::

::: example ex:grd-slope-north-east (Độ dốc về phía đông bắc)
Trên ngọn đồi tròn của @ex:grd-steepest-climb, tại P, gradient là $\nabla h = -0{,}1331\,\hat{\mathbf{x}} - 0{,}1997\,\hat{\mathbf{y}}$. Một con đường rời P về phía đông bắc. Tìm độ dốc của nó.

*Ước lượng.* Đỉnh ở phía tây nam, nên đi về phía đông bắc là đi xuống, gần theo lối dốc nhất. Độ dốc có giá trị âm, với độ lớn nhỏ hơn 0,24 một chút.

*Hướng.* Vectơ đơn vị về phía đông bắc là $\hat{\mathbf{u}} = (\hat{\mathbf{x}} + \hat{\mathbf{y}})/\sqrt{2}$.

*Độ dốc.* Theo @eq:grd-directional,
$$ D_{\hat{\mathbf{u}}} h = \frac{-0.1331 - 0.1997}{\sqrt{2}} = -0.2353 . $$
Cứ đi một mét, con đường xuống thấp khoảng \qty{24}{cm}.

*Kiểm tra.* Độ lớn $0{,}2353$ nhỏ hơn độ dốc lớn nhất 0,2400. Góc giữa con đường và $-\nabla h$ là $\arccos(0{,}2353/0{,}2400) = 11{,}3^\circ$, chính là góc giữa hướng đông bắc và đường thẳng từ đỉnh qua P.
:::

## Khúc quanh gấp

Lối đi bộ ít khi dốc hơn khoảng 0,10, mà nhiều sườn đồi lại dốc hơn thế. Vì vậy lối đi cắt chéo sườn dốc, và cứ hết mỗi đoạn lại quay ngược trở lại. Chỗ quay ấy là một khúc quanh gấp. Gọi độ dốc lớn nhất là $\lvert \nabla h \rvert$ và độ dốc của lối đi là $G$. Từ @eq:grd-directional, ta có góc $\theta$ giữa lối đi và gradient:
$$ \cos\theta = \frac{G}{\lvert \nabla h \rvert} . $$ {#eq:grd-switchback}
Trên sườn dốc 0,40 (góc nghiêng $21{,}8^\circ$), lối đi có $G = 0{,}10$ hợp với gradient một góc $\theta = 75{,}5^\circ$, tức là lệch $14{,}5^\circ$ so với đường đồng mức. Khi đó, để lên cao một mét, bạn phải đi \qty{10}{m} thay vì \qty{2.5}{m} nếu đi thẳng lên. @fig:grd-hiker cho thấy lối đi trên bản đồ. Đường cho ô tô có $G$ nhỏ hơn và các đoạn dài hơn.

::: figure fig:grd-hiker {fig=f3-05-hiker width=1}
Một lối đi có các khúc quanh gấp. (a) Bản đồ của một sườn đồi, với gradient và một lối đi (màu nhấn) cắt các đường đồng mức, hợp với gradient một góc $\theta$, với $\cos\theta = G/\lvert \nabla h \rvert$. (b) Độ cao dọc theo lối đi và dọc theo đường dốc nhất: lối đi leo cùng một độ cao trên một quãng dài hơn.
:::

Quy tắc này dùng được theo cả hai chiều. Hãy đọc trên bản đồ góc $\theta$ giữa lối đi và đường dốc nhất, và độ dốc của lối đi là $\lvert \nabla h \rvert \cos\theta$. Lối đi chạy dọc theo một đường đồng mức thì nằm ngang, dù sườn đồi dốc đến đâu.

## Tốc độ thay đổi dọc theo một đường đi

Hãy cầm một nhiệt kế đi từ cửa sổ về phía lò sưởi. Số đọc tăng dần, và bạn đi càng nhanh thì nó tăng càng nhanh. Xét một đầu dò chuyển động trong một trường với vận tốc $\mathbf{v}$. Trong thời gian $\mathrm{d}t$, nó dịch chuyển $\mathrm{d}\mathbf{r} = \mathbf{v}\,\mathrm{d}t$, và theo @eq:grd-df, số đọc thay đổi $\nabla f \cdot \mathbf{v}\,\mathrm{d}t$. Vậy tốc độ thay đổi của số đọc là
$$ \frac{\mathrm{d}f}{\mathrm{d}t} = \nabla f \cdot \mathbf{v} = \lvert \mathbf{v} \rvert \, D_{\hat{\mathbf{v}}} f , $$ {#eq:grd-rate-path}
với một trường không đổi theo thời gian. Tốc độ thay đổi bằng tốc độ chuyển động nhân với đạo hàm theo hướng chuyển động. Khi đầu dò chuyển động dọc theo một mặt mức, số đọc không đổi, dù nó đi nhanh đến đâu.

::: example ex:grd-drone (Một máy bay không người lái trong không khí ấm)
Vào một buổi sáng lặng gió, một máy bay không người lái mang một nhiệt kế bay trên vùng đất bằng gần một thị trấn. Thị trấn ở phía đông, và không khí ấm hơn về phía đó, với $\partial T/\partial x = \qty{0.0020}{K/m}$. Không khí lạnh đi theo độ cao, với $\partial T/\partial z = \qty{-0.0065}{K/m}$. Máy bay vừa bay về phía đông vừa lên cao, với tốc độ $\qty{5.0}{m/s}$, theo góc $30^\circ$ so với mặt đất. Tìm tốc độ thay đổi của số đọc.

*Ước lượng.* Máy bay lên cao \qty{2.5}{m/s}. Tính theo mỗi mét, mức lạnh đi khi lên cao gấp ba lần mức ấm lên khi về phía thị trấn. Vậy do lên cao, số đọc giảm khoảng $(\qty{0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{0.016}{K/s}$, bớt đi một phần do chuyển động về phía đông.

*Vận tốc.* Với $x$ hướng về phía đông và $z$ hướng lên, $v_x = (\qty{5.0}{m/s})\cos 30^\circ = \qty{4.330}{m/s}$ và $v_z = (\qty{5.0}{m/s})\sin 30^\circ = \qty{2.5}{m/s}$.

*Tốc độ thay đổi.* Theo @eq:grd-rate-path,
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = (\qty{0.0020}{K/m})(\qty{4.330}{m/s}) + (\qty{-0.0065}{K/m})(\qty{2.5}{m/s}) = \qty{-0.00759}{K/s} . $$
Trong một phút, số đọc giảm \qty{0.455}{K}.

*Kiểm tra.* Về đơn vị: K/m nhân với m/s ra K/s. Riêng chuyển động về phía đông đóng góp $+\qty{0.0087}{K/s}$, riêng việc lên cao đóng góp $-\qty{0.0163}{K/s}$; tích vô hướng cộng hai phần này lại.
:::

Nhiệt kế phản ứng chậm thì số đọc của nó trễ so với @eq:grd-rate-path. Vì vậy, khi khảo sát bằng máy bay không người lái, người điều khiển cho máy bay bay chậm qua những nơi có gradient lớn.

::: check chk:grd-directional
1. Tại một điểm có $\nabla f = 3\,\hat{\mathbf{x}} - 4\,\hat{\mathbf{y}}$, tìm đạo hàm theo hướng $\hat{\mathbf{u}} = (3\,\hat{\mathbf{x}} + 4\,\hat{\mathbf{y}})/5$.
2. Một sườn đồi có độ dốc lớn nhất 0,30. Một con đường cắt ngang sườn dốc, hợp với đường dốc nhất một góc $60^\circ$. Tìm độ dốc của con đường.
3. Một chiếc thuyền chạy với tốc độ \qty{2.0}{m/s} dọc theo một đường đồng mức của độ sâu trên một hải đồ. Số đọc độ sâu trên thuyền thay đổi nhanh đến đâu?
:::
