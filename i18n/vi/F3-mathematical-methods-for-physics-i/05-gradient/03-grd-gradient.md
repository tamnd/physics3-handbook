---
title: Gradient
source: content/F3-mathematical-methods-for-physics-i/05-gradient/03-grd-gradient.md
source_hash: "c1ee9cdb"
translator: agent
reviewed_by: ""
---

Hãy đứng tại điểm P của ngọn đồi tròn của @ex:grd-hill-slopes. Mặt đất hạ 0,133 cho mỗi mét về phía đông và 0,200 cho mỗi mét về phía bắc. Đường leo dốc nhất theo hướng nào, và nó dốc đến đâu? Hai đạo hàm riêng chứa câu trả lời, khi bạn ghép chúng lại thành một vectơ.

## Một bước nhỏ

Hãy đi một bước nhỏ từ điểm $(x, y)$ tới $(x + \mathrm{d}x, y + \mathrm{d}y)$. Trên một bước nhỏ, mặt của trường gần với một mặt phẳng, như đồ thị của một hàm một biến gần với tiếp tuyến của nó. Bước theo $x$ làm $f$ thay đổi $(\partial f/\partial x)\,\mathrm{d}x$, và bước theo $y$ làm nó thay đổi $(\partial f/\partial y)\,\mathrm{d}y$. Hai độ thay đổi cộng lại:
$$ \mathrm{d}f = \frac{\partial f}{\partial x}\,\mathrm{d}x + \frac{\partial f}{\partial y}\,\mathrm{d}y . $$ {#eq:grd-differential}
Đây là số hạng đầu của chuỗi Taylor của @eq:ser-taylor, với hai biến. Vế phải có dạng của một tích vô hướng (@eq:vec-dot-components): bước là vectơ $\mathrm{d}\mathbf{r} = \mathrm{d}x\,\hat{\mathbf{x}} + \mathrm{d}y\,\hat{\mathbf{y}}$, và vectơ kia chứa hai đạo hàm riêng. Vectơ đó là gradient của $f$, viết là $\nabla f$ và đọc là "grad f" [@boas2006, Chapter 6]:
$$ \nabla f = \frac{\partial f}{\partial x}\,\hat{\mathbf{x}} + \frac{\partial f}{\partial y}\,\hat{\mathbf{y}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} , $$ {#eq:grd-gradient}
với số hạng thứ ba cho một trường trong không gian. Khi đó @eq:grd-differential trở thành
$$ \mathrm{d}f = \nabla f \cdot \mathrm{d}\mathbf{r} . $$ {#eq:grd-df}
Độ thay đổi của trường trên một bước nhỏ là tích vô hướng của gradient với bước đó. Math 3.0 cho gradient và các tính chất của nó trong math3:N2, Chương 4 và 8. Kí hiệu $\nabla$ gọi là nabla, và nó chỉ phép toán "lấy các đạo hàm riêng theo các trục". Nó có đơn vị 1/m. Vậy gradient của một trường có đơn vị bằng đơn vị của trường trên mét: K/m cho một nhiệt độ, Pa/m cho một áp suất, và không có đơn vị cho một độ cao trên bản đồ.

## Hướng tăng nhanh nhất

Hãy viết bước dưới dạng một độ dài $\mathrm{d}s$ theo hướng của một vectơ đơn vị $\hat{\mathbf{u}}$, nên $\mathrm{d}\mathbf{r} = \hat{\mathbf{u}}\,\mathrm{d}s$. Khi đó tích vô hướng của @eq:vec-dot cho
$$ \mathrm{d}f = \lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta , $$ {#eq:grd-df-angle}
trong đó $\theta$ là góc giữa bước và gradient. Mọi bước có cùng độ dài $\mathrm{d}s$ làm trường thay đổi một lượng chỉ phụ thuộc vào $\cos\theta$ (@fig:grd-steepest). Ba hướng nổi bật:

- $\theta = 0$: bước theo $\nabla f$ cho độ tăng lớn nhất, $\lvert \nabla f \rvert \,\mathrm{d}s$. Vậy gradient chỉ theo hướng tăng nhanh nhất, và độ dài của nó là tốc độ tăng đó, độ thay đổi của trường trên mỗi mét.
- $\theta = 180^\circ$: bước ngược với $\nabla f$ cho độ giảm lớn nhất. Vậy $-\nabla f$ chỉ theo hướng giảm nhanh nhất.
- $\theta = 90^\circ$: một bước vuông góc với $\nabla f$ không làm trường thay đổi. Trường giữ nguyên giá trị dọc theo một đường đồng mức, nên đường đồng mức vuông góc với gradient.

::: figure fig:grd-steepest {fig=f3-05-steepest width=0.8}
Gradient $\nabla f$ tại một điểm P, với đường đồng mức qua P (nét liền) và các đường kế tiếp (nét đứt). Một bước $\mathrm{d}\mathbf{r}$ có độ dài $\mathrm{d}s$ hợp với $\nabla f$ một góc $\theta$ làm trường thay đổi $\lvert \nabla f \rvert \,\mathrm{d}s\,\cos\theta$. Bước dọc theo đường đồng mức, ở góc $90^\circ$, không làm nó thay đổi.
:::

Điểm cuối cho một quy tắc để vẽ gradient trên một bản đồ đồng mức bất kì, không cần công thức. Mũi tên cắt đường đồng mức theo một góc vuông, về phía các giá trị cao hơn, và nó dài ở nơi các đường gần nhau. Ở nơi hai đường cách nhau một khoảng $\Delta s$ và chênh nhau $\Delta f$, độ dài của gradient vào khoảng $\Delta f/\Delta s$. @fig:grd-gradient-map cho thấy các mũi tên của $\nabla h$ trên bản đồ của một ngọn đồi.

::: figure fig:grd-gradient-map {fig=f3-05-gradient-map width=1 interactive=gradient-probe}
Gradient trên một bản đồ đồng mức của một ngọn đồi có hai đỉnh. Tại mỗi điểm được đánh dấu, mũi tên của $\nabla h$ cắt đường đồng mức theo một góc vuông và chỉ lên dốc. Các mũi tên dài ở nơi các đường gần nhau và ngắn gần các đỉnh và trên vùng đất bằng, nơi $\nabla h$ gần bằng không.
:::

Bây giờ các câu hỏi của @fig:grd-predict đã có câu trả lời. Mặt đất dốc nhất tại A, nơi các đường gần nhau nhất, và ít dốc nhất tại C, gần đỉnh, nơi các đường cách xa nhau. Nước tại A bắt đầu đi cắt thẳng góc đường đồng mức, theo $-\nabla h$, đường xuống dốc nhất. Học sinh đó sai: độ dốc phụ thuộc vào việc độ cao thay đổi nhanh đến đâu, không phụ thuộc vào độ cao. Tại một đỉnh, độ cao lớn nhất và gradient bằng không.

::: example ex:grd-steepest-climb (Đường leo dốc nhất trên một ngọn đồi tròn)
Trên ngọn đồi của @ex:grd-hill-slopes, tại điểm P có $x = \qty{200}{m}$ và $y = \qty{300}{m}$, các đạo hàm riêng là $-0{,}1331$ và $-0{,}1997$. Tìm hướng và độ dốc của đường leo dốc nhất.

*Ước lượng.* Ngọn đồi tròn, nên đường leo dốc nhất chỉ thẳng vào đỉnh, về phía tây nam. Độ dốc của nó lớn hơn đạo hàm riêng lớn hơn trong hai đạo hàm riêng một chút, gần 0,2.

*Gradient.* Theo @eq:grd-gradient, $\nabla h = -0{,}1331\,\hat{\mathbf{x}} - 0{,}1997\,\hat{\mathbf{y}}$. Độ dài của nó là độ dốc lớn nhất:
$$ \lvert \nabla h \rvert = \sqrt{0.1331^2 + 0.1997^2} = 0.2400 , $$
và góc của độ dốc là $\arctan 0{,}2400 = 13{,}50^\circ$. Vectơ có thành phần $-0{,}1331$ về phía đông và $-0{,}1997$ về phía bắc. Đây là hướng của $-(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, chỉ thẳng vào đỉnh.

*Kiểm tra.* Với ngọn đồi tròn, $\nabla h = -(2h/w^2)(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, nên độ dài của nó là $2hr/w^2 = 2(53{,}25)(360{,}6)/400^2 = 0{,}2400$, với $r = \qty{360.6}{m}$ tính từ đỉnh. Độ dốc 0,24 lớn hơn cả hai đạo hàm riêng, như nó phải thế: độ dốc theo một trục là $\lvert \nabla h \rvert \cos\theta$.
:::

## Nhiệt truyền xuôi theo chiều giảm của gradient

Nhiệt truyền từ nóng sang lạnh, và trong một vật rắn đứng yên nó truyền theo hướng mà nhiệt độ giảm nhanh nhất. Fourier viết định luật dẫn nhiệt này năm 1822 [@fourier1822]: nhiệt đi qua một đơn vị diện tích mỗi giây, gọi là mật độ dòng nhiệt $\mathbf{q}$, là
$$ \mathbf{q} = -\lambda \nabla T , $$ {#eq:grd-fourier}
trong đó $\lambda$ là hệ số dẫn nhiệt của vật liệu, tính bằng W/(m K). Dấu trừ đưa nhiệt xuôi theo chiều giảm của gradient, từ $T$ cao tới $T$ thấp. Vậy nhiệt đi cắt ngang các đường đẳng nhiệt theo một góc vuông, và nó truyền nhanh nhất ở nơi các đường đẳng nhiệt gần nhau. Trong không khí của một căn phòng, không khí ấm còn bốc lên và mang nhiệt theo nó, và dòng nhiệt lớn hơn mức @eq:grd-fourier cho. Bản đồ của @fig:grd-opening cho thấy hướng của nhiệt đi qua không khí gần mặt bàn; cách không khí chuyển động là một trường riêng.

::: example ex:grd-room-gradient (Dòng nhiệt trong một căn phòng)
Một căn phòng dài có một cửa sổ ở bức tường tại $x = 0$ và một lò sưởi ở đầu xa. Hai bức tường bên của nó, tại $y = \pm\qty{2.0}{m}$, là các bức tường ngoài lạnh. Gần sàn, nhiệt độ là $T = T_0 + ax - by^2$, với $T_0 = \qty{18.0}{°C}$, $a = \qty{1.2}{K/m}$ và $b = \qty{0.30}{K/m^2}$. Tìm gradient của nhiệt độ tại điểm $x = \qty{2.0}{m}$, $y = \qty{1.0}{m}$, và hướng mà nhiệt truyền đi tại đó.

*Ước lượng.* Nhiệt độ tăng về phía lò sưởi, theo $+x$, và giảm về phía bức tường bên tại $y = \qty{2.0}{m}$. Nhiệt truyền về phía cửa sổ và về phía bức tường bên gần đó.

*Gradient.* Với $y$ cố định, $\partial T/\partial x = a = \qty{1.2}{K/m}$. Với $x$ cố định, $\partial T/\partial y = -2by = \qty{-0.60}{K/m}$. Vậy
$$ \nabla T = (\qty{1.2}{K/m})\,\hat{\mathbf{x}} - (\qty{0.60}{K/m})\,\hat{\mathbf{y}} , $$
với độ dài $\sqrt{1{,}2^2 + 0{,}60^2}\ \mathrm{K/m} = \qty{1.342}{K/m}$. Góc của nó so với trục $x$ là $\arctan(-0{,}60/1{,}2) = -26{,}57^\circ$.

*Nhiệt.* Theo @eq:grd-fourier, nhiệt truyền theo $-\nabla T = \qty{-1.2}{K/m}\,\hat{\mathbf{x}} + \qty{0.60}{K/m}\,\hat{\mathbf{y}}$, ở góc $180^\circ - 26{,}57^\circ = 153{,}43^\circ$ so với trục $x$: phần lớn về phía cửa sổ, và một phần về phía bức tường bên tại $y = \qty{2.0}{m}$ (@fig:grd-room-gradient).

*Kiểm tra.* Nhiệt độ tại điểm đó là $\qty{18.0}{°C} + \qty{2.4}{K} - \qty{0.3}{K} = \qty{20.1}{°C}$. Một bước \qty{10}{cm} theo $-\nabla T$ làm nó giảm $(\qty{1.342}{K/m})(\qty{0.10}{m}) = \qty{0.134}{K}$, nhiều hơn một bước \qty{10}{cm} theo bất kì hướng nào khác. Về đơn vị: $b$ tính bằng $\mathrm{K/m^2}$ nhân với $y$ tính bằng m là một gradient tính bằng K/m.
:::

::: figure fig:grd-room-gradient {fig=f3-05-room-gradient width=0.85}
Các đường đẳng nhiệt của $T = T_0 + ax - by^2$ trong căn phòng của @ex:grd-room-gradient, cách nhau \qty{0.5}{°C}, với cửa sổ ở bên trái. Tại điểm P, gradient $\nabla T$ chỉ theo chiều nhiệt độ tăng, vuông góc với đường đẳng nhiệt, và nhiệt truyền theo $-\nabla T$ (màu nhấn).
:::

Trong một bức tường phẳng, các mặt đẳng nhiệt là các mặt phẳng song song với các mặt tường, và nhiệt đi thẳng qua bức tường. @fig:grd-wall cho thấy nhiệt độ bên trong một bức tường gạch, một đường thẳng từ mặt ấm tới mặt lạnh, và mật độ dòng nhiệt, như nhau tại mỗi điểm của bức tường.

::: example ex:grd-wall (Nhiệt đi qua một bức tường)
Một bức tường gạch có độ dày $L = \qty{0.25}{m}$ có hệ số dẫn nhiệt $\lambda = \qty{0.70}{W/(m K)}$. Mặt trong của nó ở \qty{18}{°C} và mặt ngoài ở \qty{2}{°C}, một độ chênh $\Delta T = \qty{16}{K}$. Tìm mật độ dòng nhiệt, và nhiệt đi qua $A = \qty{10}{m^2}$ của bức tường mỗi giây.

*Ước lượng.* Nhiệt độ giảm \qty{16}{K} trên \qty{0.25}{m}, khoảng \qty{60}{K/m}, và mật độ dòng nhiệt gần $(\qty{0.7}{W/(m K)})(\qty{60}{K/m}) = \qty{42}{W/m^2}$.

*Gradient và dòng nhiệt.* Ở trạng thái dừng, nhiệt độ trong bức tường là một đường thẳng theo độ sâu, nên gradient của nó như nhau tại mỗi điểm. Nó chỉ vào trong phòng, theo chiều nhiệt độ tăng, và độ dài của nó là $\Delta T/L = \qty{64}{K/m}$. Theo @eq:grd-fourier, nhiệt truyền ra ngoài, với
$$ q = \frac{\lambda \Delta T}{L} = \qty{44.8}{W/m^2} , $$
và qua diện tích $A$ dòng nhiệt là $P = qA = \qty{448}{W}$.

*Kiểm tra.* Một lò sưởi vài trăm oát bù lại nhiệt mà bức tường này mất đi trong một ngày lạnh. Một bức tường dày gấp đôi làm gradient giảm một nửa và làm lượng nhiệt mất giảm một nửa.
:::

::: figure fig:grd-wall {fig=f3-05-wall width=0.85}
Một bức tường gạch có độ dày $L$, ấm ở bên trong và lạnh ở bên ngoài. (a) Nhiệt độ qua bức tường giảm theo một đường thẳng, nên gradient $\nabla T$ như nhau tại mỗi điểm và chỉ vào trong phòng. (b) Các mặt đẳng nhiệt là các mặt phẳng song song với các mặt tường, và mật độ dòng nhiệt $\mathbf{q} = -\lambda \nabla T$ (màu nhấn) cắt chúng theo một góc vuông, hướng ra khỏi phòng.
:::

## Đường dốc nhất

Hãy đi theo $-\nabla h$ từ điểm này tới điểm khác trên một ngọn đồi, và bạn vạch ra một đường dốc nhất, đường cong của lối xuống dốc nhất. Nó là một đường sức của $-\nabla h$, và nó cắt mỗi đường đồng mức theo một góc vuông. Nước chảy rỉ trên mặt đất đi theo các đường dốc nhất, và một quả bóng lăn chậm qua cỏ dày cũng vậy, nơi ma sát giữ cho tốc độ của nó nhỏ. Trên ngọn đồi tròn, các đường dốc nhất là các đường thẳng tỏa ra từ đỉnh. Trên một ngọn đồi có hình dạng khác, chúng cong, như trong @fig:grd-fall-lines.

::: figure fig:grd-fall-lines {fig=f3-05-fall-lines width=1 interactive=ball-on-hill}
Các đường dốc nhất (màu nhấn) của một ngọn đồi dài có hai đỉnh, từ các điểm gần các đỉnh. Mỗi đường cắt các đường đồng mức theo một góc vuông. Đường cong nét đứt là đường đi của một quả bóng lăn tự do từ điểm xuất phát được đánh dấu của một trong các đường. Nó tăng tốc, chạy vượt ra phía ngoài đường dốc nhất ở khúc cong của đường đó, băng qua vùng thấp giữa hai đỉnh và leo lên một phần sườn của đỉnh thấp hơn.
:::

Một quả bóng lăn tự do không đi theo một đường dốc nhất. Độ dốc cho nó một gia tốc theo $-\nabla h$, không phải một vận tốc. Vậy quả bóng tăng tốc, giữ hướng của nó trong một lúc, và chạy rộng ra khỏi đường dốc nhất ở một khúc cong, như đường cong nét đứt của @fig:grd-fall-lines cho thấy. Chỉ khi ma sát lấy đi tốc độ nhanh bằng độ dốc cung cấp nó thì vận tốc mới chỉ theo $-\nabla h$. Đây cũng là sự khác nhau giữa một đường sức và một đường đi trong @sec:grd-vector-fields.

## Gradient trong không gian

Trong không gian, một trường $T(x, y, z)$ có một gradient với ba thành phần, và @eq:grd-df đúng với một bước theo bất kì hướng nào. Các mặt mức của $T$ thay cho các đường đồng mức, và gradient cắt mỗi mặt mức theo một góc vuông. Trong một căn phòng, không khí gần trần thường ấm hơn không khí gần sàn vài độ, nên $\partial T/\partial z$ vào khoảng \qty{1}{K/m}, và gradient của nhiệt độ chỉ một phần lên trên. Khi đó dòng nhiệt do dẫn nhiệt có một phần hướng xuống, trong khi chính không khí ấm bốc lên.

::: check chk:grd-gradient
1. Tìm gradient của $f = x^2 y + 3y$ tại điểm $(1, 2)$, và độ dài của nó.
2. Trên một bản đồ, hai đường đồng mức chênh nhau \qty{10}{m} về độ cao cách nhau \qty{40}{m} trên mặt đất. Tìm độ dài của $\nabla h$ giữa chúng, và cho góc của độ dốc.
3. Gradient của nhiệt độ tại một điểm của một tấm kính cửa sổ có độ dài \qty{30}{K/m}. Kính có $\lambda = \qty{1.0}{W/(m K)}$. Tìm mật độ dòng nhiệt.
:::
