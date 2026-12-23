---
title: Gradient
source: content/F3-mathematical-methods-for-physics-i/05-gradient/03-grd-gradient.md
source_hash: "b453fb50"
translator: agent
reviewed_by: ""
---

Bạn hãy đứng tại điểm P trên ngọn đồi tròn ở @ex:grd-hill-slopes. Đi về phía đông, cứ mỗi mét bạn xuống thấp 0,133 mét, còn về phía bắc là 0,200 mét. Lối lên dốc nhất đi theo hướng nào, và dốc đến đâu? Bạn chỉ cần hai con số này, sau khi ghép chúng lại thành một vectơ.

## Một bước nhỏ

Hãy đi một bước nhỏ từ điểm $(x, y)$ tới $(x + \mathrm{d}x, y + \mathrm{d}y)$. Trên một bước nhỏ, mặt biểu diễn trường gần như một mặt phẳng, cũng như đồ thị của hàm một biến gần trùng với tiếp tuyến. Bước theo $x$ làm $f$ thay đổi $(\partial f/\partial x)\,\mathrm{d}x$, và bước theo $y$ làm $f$ thay đổi $(\partial f/\partial y)\,\mathrm{d}y$. Cộng hai độ thay đổi, ta được:
$$ \mathrm{d}f = \frac{\partial f}{\partial x}\,\mathrm{d}x + \frac{\partial f}{\partial y}\,\mathrm{d}y . $$ {#eq:grd-differential}
Đây là số hạng đầu của chuỗi Taylor ở @eq:ser-taylor, nay với hai biến. Vế phải có dạng một tích vô hướng (@eq:vec-dot-components). Một vectơ là bước đi, $\mathrm{d}\mathbf{r} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}}$. Vectơ kia gồm hai đạo hàm riêng, và nó là gradient của $f$, viết là $\nabla f$ và đọc là "grad f" [@boas2006, Chapter 6]:
$$ \nabla f = \frac{\partial f}{\partial x}\,\hat{\mathbf{x}} + \frac{\partial f}{\partial y}\,\hat{\mathbf{y}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} , $$ {#eq:grd-gradient}
có thêm số hạng thứ ba khi trường ở trong không gian. Khi đó @eq:grd-differential trở thành
$$ \mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} . $$ {#eq:grd-df}
Độ thay đổi của trường trên một bước nhỏ là tích vô hướng của gradient với bước đó. Kí hiệu $\nabla$ gọi là nabla, chỉ phép toán "lấy các đạo hàm riêng theo các trục". Nó có đơn vị 1/m. Vậy đơn vị của gradient là đơn vị của trường chia cho mét: K/m với nhiệt độ, Pa/m với áp suất, còn gradient của độ cao trên bản đồ thì không có đơn vị. Gradient và các tính chất của nó có trong Math 3.0, ở math3:N2, Chương 4 và 8.

## Hướng tăng nhanh nhất

Ta viết bước đi thành một độ dài $\mathrm{d}s$ theo hướng của vectơ đơn vị $\hat{\mathbf{u}}$, tức là $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$. Theo tích vô hướng ở @eq:vec-dot,
$$ \mathrm{d}f = \lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta , $$ {#eq:grd-df-angle}
trong đó $\theta$ là góc giữa bước đi và gradient. Bây giờ hãy giữ nguyên độ dài $\mathrm{d}s$ và xoay hướng của bước đi. Độ thay đổi của trường chỉ phụ thuộc vào $\cos\theta$ (@fig:grd-steepest). Có ba hướng đáng chú ý:

- $\theta = 0$: đi theo $\nabla f$, trường tăng nhiều nhất, $\lvert \nabla f \rvert \,\mathrm{d}s$. Vậy gradient chỉ hướng tăng nhanh nhất, và độ dài của nó cho biết mức tăng ấy, tính theo mỗi mét.
- $\theta = 180^\circ$: đi ngược với $\nabla f$, trường giảm nhiều nhất. Vậy $-\nabla f$ chỉ hướng giảm nhanh nhất.
- $\theta = 90^\circ$: đi vuông góc với $\nabla f$, trường không thay đổi. Dọc theo đường đồng mức, trường giữ nguyên giá trị, nên đường đồng mức vuông góc với gradient.

::: figure fig:grd-steepest {fig=f3-05-steepest width=0.8}
Gradient $\nabla f$ tại một điểm P, với đường đồng mức qua P (nét liền) và các đường kế tiếp (nét đứt). Một bước $\mathrm{d}\mathbf{r}$ có độ dài $\mathrm{d}s$ hợp với $\nabla f$ một góc $\theta$ làm trường thay đổi $\lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta$. Bước dọc theo đường đồng mức, ở góc $90^\circ$, không làm nó thay đổi.
:::

Vì vậy, bạn có thể vẽ gradient trên bất kì bản đồ đồng mức nào mà không cần công thức. Mũi tên vuông góc với đường đồng mức, chỉ về phía giá trị cao hơn, và chỗ nào các đường sát nhau thì mũi tên dài. Nếu hai đường cách nhau một khoảng $\Delta s$ và chênh nhau $\Delta f$, độ dài của gradient vào khoảng $\Delta f/\Delta s$. @fig:grd-gradient-map cho thấy các mũi tên của $\nabla h$ trên bản đồ một ngọn đồi.

::: figure fig:grd-gradient-map {fig=f3-05-gradient-map width=1 interactive=gradient-probe}
Gradient trên một bản đồ đồng mức của một ngọn đồi có hai đỉnh. Tại mỗi điểm được đánh dấu, mũi tên của $\nabla h$ cắt đường đồng mức theo một góc vuông và chỉ lên dốc. Các mũi tên dài ở nơi các đường gần nhau và ngắn gần các đỉnh và trên vùng đất bằng, nơi $\nabla h$ gần bằng không.
:::

Bây giờ các câu hỏi ở @fig:grd-predict đã có câu trả lời. Mặt đất dốc nhất tại A, nơi các đường sát nhau nhất, và thoải nhất tại C, gần đỉnh, nơi các đường cách xa nhau. Nước tại A bắt đầu chảy vuông góc với đường đồng mức, theo $-\nabla h$, là lối xuống dốc nhất. Bạn học sinh đã nhầm. Độ dốc phụ thuộc vào việc độ cao thay đổi nhanh hay chậm, không phụ thuộc vào bản thân độ cao: ở đỉnh, độ cao lớn nhất mà gradient bằng không.

::: example ex:grd-steepest-climb (Đường leo dốc nhất trên một ngọn đồi tròn)
Trên ngọn đồi của @ex:grd-hill-slopes, tại điểm P có $x = \qty{200}{m}$ và $y = \qty{300}{m}$, các đạo hàm riêng là $-0{,}1331$ và $-0{,}1997$. Tìm hướng và độ dốc của lối lên dốc nhất.

*Ước lượng.* Ngọn đồi tròn, nên lối lên dốc nhất đi thẳng tới đỉnh, về phía tây nam. Độ dốc của lối đó lớn hơn đạo hàm riêng lớn nhất một chút, gần 0,2.

*Gradient.* Theo @eq:grd-gradient, $\nabla h = -0{,}1331\,\hat{\mathbf{x}} - 0{,}1997\,\hat{\mathbf{y}}$. Độ dài của nó là độ dốc lớn nhất:
$$ \lvert \nabla h \rvert = \sqrt{0.1331^2 + 0.1997^2} = 0.2400 , $$
và góc nghiêng của sườn đồi là $\arctan 0{,}2400 = 13{,}50^\circ$. Vectơ có thành phần $-0{,}1331$ về phía đông và $-0{,}1997$ về phía bắc. Đây là hướng của $-(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, chỉ thẳng vào đỉnh.

*Kiểm tra.* Với ngọn đồi tròn, $\nabla h = -(2h/w^2)(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, nên độ dài của nó là $2hr/w^2 = 2(53{,}25)(360{,}6)/400^2 = 0{,}2400$, với $r = \qty{360.6}{m}$ tính từ đỉnh. Độ dốc 0,24 lớn hơn cả hai đạo hàm riêng. Điều đó là tất nhiên, vì độ dốc theo một trục là $\lvert \nabla h \rvert \cos\theta$.
:::

## Nhiệt truyền ngược chiều gradient

Nhúng một đầu chiếc thìa kim loại vào trà nóng, chẳng bao lâu đầu kia cũng ấm lên. Nhiệt truyền từ nóng sang lạnh, và trong một vật rắn đứng yên, nó truyền theo hướng nhiệt độ giảm nhanh nhất. Fourier viết ra định luật dẫn nhiệt này năm 1822 [@fourier1822]. Nhiệt lượng đi qua một đơn vị diện tích trong mỗi giây là mật độ dòng nhiệt $\mathbf{q}$, và
$$ \mathbf{q} = -\lambda \nabla T , $$ {#eq:grd-fourier}
trong đó $\lambda$ là hệ số dẫn nhiệt của vật liệu, tính bằng W/(m K). Dấu trừ cho biết nhiệt truyền ngược chiều gradient, từ nơi $T$ cao tới nơi $T$ thấp. Vậy nhiệt truyền vuông góc với các đường đẳng nhiệt, và truyền mạnh nhất ở nơi các đường này sát nhau. Trong một căn phòng, không khí ấm còn bốc lên và mang nhiệt theo, nên nhiệt truyền đi nhiều hơn mức tính theo @eq:grd-fourier. Bản đồ ở @fig:grd-opening cho thấy hướng truyền nhiệt qua lớp không khí gần mặt bàn. Chuyển động của không khí lại là một trường khác.

::: example ex:grd-room-gradient (Dòng nhiệt trong một căn phòng)
Một căn phòng dài có cửa sổ trên bức tường tại $x = 0$ và lò sưởi ở đầu bên kia. Hai bức tường bên, tại $y = \pm\qty{2.0}{m}$, là tường ngoài, lạnh. Gần sàn, nhiệt độ là $T = T_0 + ax - by^2$, với $T_0 = \qty{18.0}{°C}$, $a = \qty{1.2}{K/m}$ và $b = \qty{0.30}{K/m^2}$. Tìm gradient của nhiệt độ tại điểm $x = \qty{2.0}{m}$, $y = \qty{1.0}{m}$, và hướng truyền nhiệt tại đó.

*Ước lượng.* Nhiệt độ tăng về phía lò sưởi, theo $+x$, và giảm về phía bức tường bên tại $y = \qty{2.0}{m}$. Nhiệt truyền về phía cửa sổ và về phía bức tường bên gần đó.

*Gradient.* Với $y$ cố định, $\partial T/\partial x = a = \qty{1.2}{K/m}$. Với $x$ cố định, $\partial T/\partial y = -2by = \qty{-0.60}{K/m}$. Vậy
$$ \nabla T = (\qty{1.2}{K/m})\,\hat{\mathbf{x}} - (\qty{0.60}{K/m})\,\hat{\mathbf{y}} , $$
với độ dài $\sqrt{1{,}2^2 + 0{,}60^2}\ \mathrm{K/m} = \qty{1.342}{K/m}$. Góc của nó so với trục $x$ là $\arctan(-0{,}60/1{,}2) = -26{,}57^\circ$.

*Nhiệt.* Theo @eq:grd-fourier, nhiệt truyền theo $-\nabla T = \qty{-1.2}{K/m}\,\hat{\mathbf{x}} + \qty{0.60}{K/m}\,\hat{\mathbf{y}}$, ở góc $180^\circ - 26{,}57^\circ = 153{,}43^\circ$ so với trục $x$: chủ yếu về phía cửa sổ, và một phần về phía bức tường bên tại $y = \qty{2.0}{m}$ (@fig:grd-room-gradient).

*Kiểm tra.* Nhiệt độ tại điểm đó là $\qty{18.0}{°C} + \qty{2.4}{K} - \qty{0.3}{K} = \qty{20.1}{°C}$. Đi \qty{10}{cm} theo $-\nabla T$, nhiệt độ giảm $(\qty{1.342}{K/m})(\qty{0.10}{m}) = \qty{0.134}{K}$, nhiều hơn khi đi \qty{10}{cm} theo bất kì hướng nào khác. Về đơn vị: $b$ tính bằng $\mathrm{K/m^2}$, nhân với $y$ tính bằng m, ra gradient tính bằng K/m.
:::

::: figure fig:grd-room-gradient {fig=f3-05-room-gradient width=0.85}
Các đường đẳng nhiệt của $T = T_0 + ax - by^2$ trong căn phòng của @ex:grd-room-gradient, cách nhau \qty{0.5}{°C}, với cửa sổ ở bên trái. Tại điểm P, gradient $\nabla T$ chỉ theo chiều nhiệt độ tăng, vuông góc với đường đẳng nhiệt, và nhiệt truyền theo $-\nabla T$ (màu nhấn).
:::

Trong một bức tường phẳng, các mặt đẳng nhiệt là những mặt phẳng song song với hai mặt tường, và nhiệt đi thẳng qua tường. @fig:grd-wall vẽ một bức tường nét đứt. Nhiệt độ giảm theo một đường thẳng từ mặt ấm tới mặt lạnh, và mật độ dòng nhiệt như nhau tại mọi điểm trong tường.

::: example ex:grd-wall (Nhiệt đi qua một bức tường)
Một bức tường nét đứt dày $L = \qty{0.25}{m}$, hệ số dẫn nhiệt $\lambda = \qty{0.70}{W/(m K)}$. Mặt trong ở \qty{18}{°C} và mặt ngoài ở \qty{2}{°C}, chênh nhau $\Delta T = \qty{16}{K}$. Tìm mật độ dòng nhiệt, và nhiệt lượng đi qua $A = \qty{10}{m^2}$ tường trong mỗi giây.

*Ước lượng.* Nhiệt độ giảm \qty{16}{K} trên \qty{0.25}{m}, khoảng \qty{60}{K/m}, và mật độ dòng nhiệt gần $(\qty{0.7}{W/(m K)})(\qty{60}{K/m}) = \qty{42}{W/m^2}$.

*Gradient và dòng nhiệt.* Ở trạng thái dừng, nhiệt độ trong tường giảm đều theo độ sâu, nên gradient như nhau tại mọi điểm. Nó chỉ vào trong phòng, theo chiều nhiệt độ tăng, và có độ dài $\Delta T/L = \qty{64}{K/m}$. Theo @eq:grd-fourier, nhiệt truyền ra ngoài, với
$$ q = \frac{\lambda \Delta T}{L} = \qty{44.8}{W/m^2} , $$
và qua diện tích $A$ dòng nhiệt là $P = qA = \qty{448}{W}$.

*Kiểm tra.* Một lò sưởi vài trăm oát là đủ bù lại nhiệt mất qua bức tường này trong một ngày lạnh. Nếu tường dày gấp đôi, gradient giảm một nửa, và lượng nhiệt mất cũng giảm một nửa.
:::

::: figure fig:grd-wall {fig=f3-05-wall width=0.85}
Một bức tường nét đứt có độ dày $L$, ấm ở bên trong và lạnh ở bên ngoài. (a) Nhiệt độ qua bức tường giảm theo một đường thẳng, nên gradient $\nabla T$ như nhau tại mỗi điểm và chỉ vào trong phòng. (b) Các mặt đẳng nhiệt là các mặt phẳng song song với các mặt tường, và mật độ dòng nhiệt $\mathbf{q} = -\lambda \nabla T$ (màu nhấn) cắt chúng theo một góc vuông, hướng ra khỏi phòng.
:::

## Đường dốc nhất

Đổ một ít nước lên sườn đồi rồi xem nó chảy đi đâu. Tại mỗi điểm, nước đi theo lối xuống dốc nhất, tức là theo $-\nabla h$. Đường đi đó là một đường dốc nhất. Nó là một đường sức của $-\nabla h$, và vuông góc với mọi đường đồng mức mà nó cắt. Một quả bóng lăn chậm qua cỏ dày, nơi ma sát giữ cho tốc độ nhỏ, cũng đi theo đường dốc nhất. Trên ngọn đồi tròn, các đường dốc nhất là những đường thẳng tỏa ra từ đỉnh. Trên những ngọn đồi khác, chúng cong, như trong @fig:grd-fall-lines.

::: figure fig:grd-fall-lines {fig=f3-05-fall-lines width=1 interactive=ball-on-hill}
Các đường dốc nhất (màu nhấn) của một ngọn đồi dài có hai đỉnh, từ các điểm gần các đỉnh. Mỗi đường cắt các đường đồng mức theo một góc vuông. Đường cong nét đứt là đường đi của một quả bóng lăn tự do từ điểm xuất phát được đánh dấu của một trong các đường. Nó tăng tốc, chạy vượt ra phía ngoài đường dốc nhất ở khúc cong của đường đó, băng qua vùng thấp giữa hai đỉnh và leo lên một phần sườn của đỉnh thấp hơn.
:::

Quả bóng lăn tự do thì không đi theo đường dốc nhất. Độ dốc cho nó một gia tốc theo $-\nabla h$, chứ không phải một vận tốc. Vì vậy quả bóng nhanh dần và văng rộng ra ngoài đường dốc nhất ở khúc cong, như đường cong nét đứt ở @fig:grd-fall-lines. Vận tốc chỉ theo $-\nabla h$ khi ma sát làm bóng chậm lại đúng bằng mức mà độ dốc làm nó nhanh lên. Đây cũng là chỗ khác nhau giữa đường sức và đường đi ở @sec:grd-vector-fields.

## Gradient trong không gian

Trong không gian, gradient của trường $T(x, y, z)$ có ba thành phần, và @eq:grd-df đúng với bước đi theo bất kì hướng nào. Các mặt mức của $T$ thay cho các đường đồng mức, và gradient vuông góc với mặt mức tại mọi điểm. Trong một căn phòng, không khí gần trần thường ấm hơn không khí gần sàn vài độ. Khi đó $\partial T/\partial z$ vào khoảng \qty{1}{K/m}, và gradient của nhiệt độ hơi chếch lên trên. Nhiệt truyền bằng dẫn nhiệt có một phần đi xuống, trong khi chính không khí ấm lại bốc lên.

::: check chk:grd-gradient
1. Tìm gradient của $f = x^2 y + 3y$ tại điểm $(1, 2)$ và độ dài của gradient đó.
2. Trên một bản đồ, hai đường đồng mức chênh nhau \qty{10}{m} về độ cao cách nhau \qty{40}{m} trên mặt đất. Tìm độ dài của $\nabla h$ giữa hai đường, và góc nghiêng của sườn dốc.
3. Gradient của nhiệt độ tại một điểm của một tấm kính cửa sổ có độ dài \qty{30}{K/m}. Kính có $\lambda = \qty{1.0}{W/(m K)}$. Tìm mật độ dòng nhiệt.
:::
