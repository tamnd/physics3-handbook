---
title: Lực suy ra từ thế năng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/05-grd-force-potential.md
source_hash: "8361f90a"
translator: agent
reviewed_by: ""
---

Thả một quả bóng trên sườn đồi, nó bắt đầu lăn thẳng xuống dốc, về phía thấp hơn. Thả một hòn đá, nó rơi về phía thế năng nhỏ hơn. Hai hiện tượng này theo cùng một quy tắc. Với nhiều lực trong vật lí, lực bằng gradient của thế năng, kèm một dấu trừ.

## Quy tắc

Một vật dịch chuyển một bước nhỏ $\mathrm{d}\mathbf{r}$ dưới tác dụng của lực $\mathbf{F}$, và lực này chỉ phụ thuộc vào vị trí của vật. Lực thực hiện công $\mathbf{F} \cdot \mathrm{d}\mathbf{r}$. Nếu công này lấy từ một năng lượng dự trữ $U(\mathbf{r})$, năng lượng đó giảm đúng một lượng như thế: $\mathrm{d}U = -\mathbf{F} \cdot \mathrm{d}\mathbf{r}$. Hãy so sánh với @eq:grd-df, theo đó $\mathrm{d}U = \nabla U \cdot \mathrm{d}\mathbf{r}$ với mỗi bước. Hai biểu thức chỉ khớp nhau với mọi bước khi
$$ \mathbf{F} = -\nabla U . $$ {#eq:grd-force-potential}
Đây là **lực suy ra từ thế năng**. Lực hướng về phía thế năng giảm nhanh nhất. Độ lớn của lực là mức giảm trên mỗi mét, tính bằng jun trên mét, mà một jun trên mét là một niutơn. Lực vuông góc với mặt mức của $U$ tại mọi điểm. Khi vật đi dọc theo một mặt mức, lực không thực hiện công, cũng như khi đi dọc theo một đường đồng mức, độ cao không thay đổi.

Không phải lực nào cũng có dạng này. Lực ma sát phụ thuộc vào vận tốc, và công của lực ma sát phụ thuộc vào đường đi. Một trường xoay quanh một điểm, như gió ở @fig:grd-wind, không thể là lực suy ra từ thế năng. Nếu đi theo trường hết một vòng kín, $U$ sẽ phải giảm ở mỗi bước mà cuối cùng vẫn trở lại giá trị ban đầu. Chương 7 có một phép thử để biết một trường có phải là gradient hay không.

## Trọng lực

Gần mặt đất, một vật khối lượng $m$ có thế năng $U = mgz$, với $z$ hướng lên. Các đạo hàm riêng theo $x$ và $y$ bằng không, và $\partial U/\partial z = mg$. Vậy $\nabla U = mg\,\hat{\mathbf{z}}$ và $\mathbf{F} = -mg\,\hat{\mathbf{z}}$, chính là trọng lực, hướng thẳng xuống. Các mặt mức của $U$ là các mặt phẳng nằm ngang.

Ở xa mặt đất, một vật khối lượng $m$ cách tâm Trái Đất một khoảng $r$ có thế năng
$$ U = -\frac{GMm}{r} , $$ {#eq:grd-gravity-potential}
với $GM$ là tích của hằng số hấp dẫn và khối lượng của Trái Đất. Để tìm gradient của nó, hãy viết $r = (x^2 + y^2 + z^2)^{1/2}$. Khi đó
$$ \frac{\partial}{\partial x}\,\frac{1}{r} = -\frac{1}{2}\,(x^2 + y^2 + z^2)^{-3/2}\,(2x) = -\frac{x}{r^3} , $$
và tương tự với $y$ và $z$. Vậy $\nabla(1/r) = -\mathbf{r}/r^3$, và
$$ \mathbf{F} = -\nabla U = GMm\,\nabla\frac{1}{r} = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:grd-gravity-force}
đúng là định luật hấp dẫn, với lực hướng về tâm. Các mặt mức của $U$ là các mặt cầu quanh tâm, và các đường sức là các đường xuyên tâm ở @fig:grd-gravity. Gần mặt đất, $r = R + z$ với $z$ nhỏ. Khai triển Taylor của $-GMm/(R + z)$ đến bậc nhất theo $z$, ta được $U = \text{hằng số} + (GMm/R^2)\,z$. Số hạng thứ hai chính là $mgz$ với $g = GM/R^2$, như ở trên.

::: example ex:grd-satellite (Lực hút lên một vệ tinh)
Một vệ tinh khối lượng $m = \qty{500}{kg}$ cách tâm Trái Đất $r = \qty{7000}{km}$, với $GM = \const{GM_E}$. Dùng @eq:grd-gravity-force tìm độ lớn của lực tác dụng lên vệ tinh, và độ thay đổi của $U$ khi đi ra xa thêm \qty{1}{m}.

*Ước lượng.* Khoảng cách vào khoảng $1{,}1R$, nên lực hút vào khoảng $1/1{,}2$ trọng lượng ở mặt đất, gần $\qty{500}{kg} \times \qty{8}{m/s^2} = \qty{4000}{N}$.

*Lực.* Theo @eq:grd-gravity-force,
$$ F = \frac{GMm}{r^2} = \qty{4067}{N} , $$
bằng khối lượng nhân với $g = \qty{8.135}{m/s^2}$ ở khoảng cách đó.

*Bước.* Lực hướng vào tâm, nên $\nabla U$ hướng ra ngoài, với độ dài \qty{4067}{N}. Theo @eq:grd-df, đi ra ngoài \qty{1}{m} thì $U$ tăng \qty{4067}{J}.

*Kiểm tra.* Đơn vị của $GMm/r^2$ là $(\mathrm{m^3/s^2})(\mathrm{kg})/\mathrm{m^2} = \mathrm{kg\,m/s^2} = \mathrm{N}$, đúng đơn vị của lực.
:::

## Một lò xo theo hai hướng

Một viên bi nhỏ trên mặt bàn phẳng được các lò xo giữ ở điểm O. Hãy kéo nó lệch một chút, tới vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$. Nếu các lò xo cứng như nhau theo mọi hướng, thế năng là
$$ U = \tfrac{1}{2} k (x^2 + y^2) , $$ {#eq:grd-spring-2d}
với $k$ là độ cứng của lò xo. Gradient của nó là $k x\,\hat{\mathbf{x}} + k y\,\hat{\mathbf{y}} = k\mathbf{r}$, nên $\mathbf{F} = -k\mathbf{r}$, tức là định luật Hooke theo hai hướng. Các đường mức của $U$ là các đường tròn quanh O, và lực hướng thẳng vào O.

Nếu các lò xo theo $y$ cứng hơn theo $x$, thế năng là $U = \tfrac{1}{2}(k_x x^2 + k_y y^2)$, và các đường mức là những elip. Lực $\mathbf{F} = -k_x x\,\hat{\mathbf{x}} - k_y y\,\hat{\mathbf{y}}$ vẫn vuông góc với đường mức, nhưng không hướng vào O. @fig:grd-spring-2d cho thấy hai trường hợp.

::: figure fig:grd-spring-2d {fig=f3-05-spring-2d width=1}
Lực của một lò xo dưới dạng $-\nabla U$. (a) Các lò xo có cùng độ cứng theo mỗi hướng: các đường mức của $U$ là các đường tròn, và lực (màu nhấn) hướng thẳng vào tâm O. (b) Một lò xo cứng gấp bốn lần theo $y$: các đường mức là các elip, và lực cắt chúng theo một góc vuông, không hướng về O.
:::

::: example ex:grd-spring (Một hướng cứng)
Một viên bi được giữ bằng các lò xo có $k_x = \qty{40}{N/m}$ và $k_y = \qty{160}{N/m}$. Nó bị kéo tới $x = \qty{0.030}{m}$, $y = \qty{0.040}{m}$. Tìm lực tác dụng lên nó, và so sánh hướng của lực với hướng tới O.

*Ước lượng.* Theo $y$, viên bi bị kéo xa hơn và lò xo cứng gấp bốn lần, nên lực theo $y$ gấp khoảng năm lần lực theo $x$. Lực tổng hợp gần như hướng theo $-\hat{\mathbf{y}}$.

*Lực.* Theo @eq:grd-force-potential, $F_x = -k_x x = \qty{-1.2}{N}$ và $F_y = -k_y y = \qty{-6.4}{N}$. Độ lớn là
$$ F = \sqrt{1.2^2 + 6.4^2}\ \mathrm{N} = \qty{6.512}{N} , $$
ở góc $-100{,}6^\circ$ so với trục $x$.

*Hướng.* Hướng từ viên bi tới O là theo $-\mathbf{r}$, ở góc $-126{,}9^\circ$. Lực và hướng tới O lệch nhau $26{,}3^\circ$.

*Kiểm tra.* Với $k_x = k_y = \qty{40}{N/m}$, lực sẽ là $(\qty{-1.2}{N}, \qty{-1.6}{N})$, ở góc $-126{,}9^\circ$, hướng thẳng vào O. Lò xo cứng hơn theo $y$ làm lực lệch về phía $-\hat{\mathbf{y}}$.
:::

## Áp suất đẩy ngược chiều gradient

Mở van một chiếc lốp xe, không khí xì ra ngoài, từ nơi áp suất cao tới nơi áp suất thấp. Quy tắc cho lực đẩy này có cùng dạng, chỉ khác là áp suất thay cho thế năng. Xét một hộp không khí nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$, như trong @fig:grd-parcel. Không khí ở mặt trái đẩy hộp về phía $+x$ với lực $p(x)\,\mathrm{d}y\,\mathrm{d}z$. Không khí ở mặt phải đẩy ngược lại với lực $p(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$. Lực đẩy tổng hợp theo $x$ là $-(\partial p/\partial x)\,\mathrm{d}V$, với $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Theo $y$ và $z$ cũng vậy, nên lực đẩy tổng hợp của áp suất lên hộp là
$$ \mathrm{d}\mathbf{F} = -\nabla p\,\mathrm{d}V . $$ {#eq:grd-pressure-force}
Lực đẩy hướng từ nơi áp suất cao tới nơi áp suất thấp, vuông góc với các đường đẳng áp. Trong chất lưu đứng yên, lực này đỡ trọng lượng $\rho g\,\mathrm{d}V$ của hộp, nên $\partial p/\partial z = -\rho g$, đúng quy tắc ở @ex:ser-lift-pressure.

::: figure fig:grd-parcel {fig=f3-05-parcel width=0.8}
Một hộp không khí nhỏ. (a) Áp suất trên mặt trái và mặt phải chênh nhau $(\partial p/\partial x)\,\mathrm{d}x$, nên lực đẩy tổng hợp theo $x$ là $-(\partial p/\partial x)\,\mathrm{d}V$. (b) Trong không khí lặng, lực đẩy tổng hợp của áp suất (màu nhấn), hướng lên, đỡ trọng lượng $\rho g\,\mathrm{d}V$ của hộp.
:::

::: example ex:grd-air-density (Khối lượng riêng của không khí từ hai khí áp kế)
Hai khí áp kế trong một cầu thang bộ, đặt cách nhau \qty{1.0}{m} theo độ cao, chỉ hai áp suất chênh nhau \qty{12}{Pa}; cái ở trên chỉ áp suất thấp hơn. Tìm khối lượng riêng của không khí.

*Ước lượng.* Không khí trong một căn phòng có khối lượng riêng gần \qty{1.2}{kg/m^3}, nên mỗi mét áp suất giảm gần $(\qty{1.2}{kg/m^3})(\qty{10}{m/s^2}) = \qty{12}{Pa/m}$. Số đọc phù hợp với giá trị này.

*Gradient.* Áp suất giảm khi đi lên, với $\partial p/\partial z = \qty{-12}{Pa/m}$.

*Khối lượng riêng.* Từ $\partial p/\partial z = -\rho g$, với $g = \const{g}$,
$$ \rho = \frac{\qty{12}{Pa/m}}{g} = \qty{1.223}{kg/m^3} . $$

*Kiểm tra.* Về đơn vị: Pa/m là $\mathrm{N/m^3}$, và $\mathrm{N/m^3}$ chia cho $\mathrm{m/s^2}$ là $\mathrm{kg/m^3}$.
:::

Trên bản đồ thời tiết, gradient của áp suất theo phương ngang rất nhỏ, nhưng chính nó gây ra gió. Khi áp suất thay đổi \qty{1}{hPa} trên \qty{100}{km}, mỗi mét khối không khí chịu lực đẩy \qty{0.001}{N}. Với khối lượng riêng \qty{1.2}{kg/m^3}, không khí có gia tốc $\qty{8.3e-4}{m/s^2}$. Nếu không có lực nào khác, sau một giờ không khí đạt tốc độ \qty{3}{m/s}. Nhưng Trái Đất quay làm đường đi của gió lệch đi. Vì thế gió ở @fig:grd-wind thổi gần như dọc theo các đường đẳng áp chứ không cắt ngang chúng.

::: check chk:grd-force-potential
1. Một thế năng là $U = (\qty{3.0}{J/m^2})\,(x^2 + 2y^2)$. Tìm lực tại điểm $x = \qty{1.0}{m}$, $y = \qty{1.0}{m}$.
2. Chứng tỏ rằng khi vật đi một bước dọc theo mặt mức của $U$, lực $\mathbf{F} = -\nabla U$ không thực hiện công.
3. Trên một bản đồ thời tiết, các đường đẳng áp chạy từ bắc xuống nam, và áp suất cao hơn ở phía tây. Áp suất đẩy không khí theo hướng nào?
:::
