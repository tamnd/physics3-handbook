---
title: Lực suy ra từ thế năng
source: content/F3-mathematical-methods-for-physics-i/05-gradient/05-grd-force-potential.md
source_hash: "c115bfe5"
translator: agent
reviewed_by: ""
---

Một quả bóng trên một ngọn đồi lăn xuống theo đường dốc nhất, về phía độ cao thấp hơn. Một vật trong trọng trường của Trái Đất rơi về phía thế năng thấp hơn. Cả hai sự kiện là một quy tắc: với nhiều lực của vật lí, lực bằng gradient của một thế năng, với một dấu trừ.

## Quy tắc

Cho một vật dịch chuyển một bước nhỏ $\mathrm{d}\mathbf{r}$ dưới tác dụng của một lực $\mathbf{F}$ chỉ phụ thuộc vào vị trí của nó. Lực thực hiện công $\mathbf{F} \cdot \mathrm{d}\mathbf{r}$, và nếu công này đến từ một năng lượng dự trữ $U(\mathbf{r})$, năng lượng đó giảm một lượng bằng thế: $\mathrm{d}U = -\mathbf{F} \cdot \mathrm{d}\mathbf{r}$. Hãy so sánh với @eq:grd-df, $\mathrm{d}U = \nabla U \cdot \mathrm{d}\mathbf{r}$, đúng với mỗi bước. Hai biểu thức khớp nhau với mọi bước chỉ khi
$$ \mathbf{F} = -\nabla U . $$ {#eq:grd-force-potential}
Đây là **lực suy ra từ thế năng**: lực hướng theo chiều giảm nhanh nhất của thế năng, và độ lớn của nó là tốc độ giảm đó, tính bằng jun trên mét, tức là niutơn. Lực cắt mỗi mặt mức của $U$ theo một góc vuông. Dọc theo một mặt mức, lực không thực hiện công, như một bước dọc theo một đường đồng mức không làm thay đổi độ cao.

Không phải lực nào cũng có dạng này. Ma sát phụ thuộc vào vận tốc, và công mà nó thực hiện phụ thuộc vào đường đi. Một trường xoay quanh một điểm, như gió của @fig:grd-wind, không thể là một lực suy ra từ thế năng. Dọc theo một vòng kín đi theo trường, $U$ sẽ giảm ở mỗi bước mà vẫn trở lại giá trị ban đầu của nó. Chương 7 cho một phép thử để biết một trường có là một gradient hay không.

## Trọng lực

Gần mặt đất, một vật khối lượng $m$ có thế năng $U = mgz$, với $z$ hướng lên. Các đạo hàm riêng theo $x$ và $y$ bằng không, và $\partial U/\partial z = mg$. Vậy $\nabla U = mg\,\hat{\mathbf{z}}$ và $\mathbf{F} = -mg\,\hat{\mathbf{z}}$, trọng lượng, hướng thẳng xuống. Các mặt mức của $U$ là các mặt phẳng nằm ngang.

Ở xa mặt đất, một vật khối lượng $m$ ở khoảng cách $r$ tới tâm Trái Đất có thế năng
$$ U = -\frac{GMm}{r} , $$ {#eq:grd-gravity-potential}
với $GM$ là tích của hằng số hấp dẫn và khối lượng của Trái Đất. Để tìm gradient của nó, hãy viết $r = (x^2 + y^2 + z^2)^{1/2}$. Khi đó
$$ \frac{\partial}{\partial x}\,\frac{1}{r} = -\frac{1}{2}\,(x^2 + y^2 + z^2)^{-3/2}\,(2x) = -\frac{x}{r^3} , $$
và tương tự với $y$ và $z$. Vậy $\nabla(1/r) = -\mathbf{r}/r^3$, và
$$ \mathbf{F} = -\nabla U = GMm\,\nabla\frac{1}{r} = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:grd-gravity-force}
định luật hấp dẫn, hướng về tâm. Các mặt mức của $U$ là các mặt cầu quanh tâm, và các đường sức của lực là các đường xuyên tâm của @fig:grd-gravity. Gần mặt đất, $r = R + z$ với $z$ nhỏ, và số hạng đầu của chuỗi Taylor của $-GMm/(R + z)$ theo $z$ cho $U = \text{hằng số} + (GMm/R^2)\,z$, tức là $mgz$ với $g = GM/R^2$.

::: example ex:grd-satellite (Lực hút lên một vệ tinh)
Một vệ tinh khối lượng $m = \qty{500}{kg}$ ở khoảng cách $r = \qty{7000}{km}$ tới tâm Trái Đất, với $GM = \const{GM_E}$. Tìm độ lớn của lực tác dụng lên nó từ @eq:grd-gravity-force, và độ thay đổi của $U$ trên một bước \qty{1}{m} hướng ra ngoài.

*Ước lượng.* Khoảng cách vào khoảng $1{,}1R$, nên lực hút vào khoảng $1/1{,}2$ trọng lượng ở mặt đất, gần $\qty{500}{kg} \times \qty{8}{m/s^2} = \qty{4000}{N}$.

*Lực.* Theo @eq:grd-gravity-force,
$$ F = \frac{GMm}{r^2} = \qty{4067}{N} , $$
bằng khối lượng nhân với $g = \qty{8.135}{m/s^2}$ ở khoảng cách đó.

*Bước.* Lực hướng vào trong, nên $\nabla U$ hướng ra ngoài, với độ dài \qty{4067}{N}. Một bước \qty{1}{m} ra ngoài làm $U$ tăng \qty{4067}{J}, theo @eq:grd-df.

*Kiểm tra.* Đơn vị của $GMm/r^2$ là $(\mathrm{m^3/s^2})(\mathrm{kg})/\mathrm{m^2} = \mathrm{kg\,m/s^2} = \mathrm{N}$, như nó phải thế.
:::

## Một lò xo theo hai hướng

Một viên bi nhỏ trên một mặt bàn phẳng được các lò xo giữ vào một điểm O. Hãy kéo nó một chút tới vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$, và nếu các lò xo kéo như nhau theo mỗi hướng, thế năng là
$$ U = \tfrac{1}{2} k (x^2 + y^2) , $$ {#eq:grd-spring-2d}
với $k$ là độ cứng của lò xo. Gradient của nó là $k x\,\hat{\mathbf{x}} + k y\,\hat{\mathbf{y}} = k\mathbf{r}$, nên $\mathbf{F} = -k\mathbf{r}$, định luật Hooke theo hai hướng. Các đường mức của $U$ là các đường tròn quanh O, và lực hướng thẳng vào O.

Nếu các lò xo cứng hơn theo $y$ so với theo $x$, năng lượng là $U = \tfrac{1}{2}(k_x x^2 + k_y y^2)$, với các đường mức là các elip. Lực $\mathbf{F} = -k_x x\,\hat{\mathbf{x}} - k_y y\,\hat{\mathbf{y}}$ vẫn vuông góc với đường mức, nhưng nó không hướng vào O. @fig:grd-spring-2d cho thấy hai trường hợp.

::: figure fig:grd-spring-2d {fig=f3-05-spring-2d width=1}
Lực của một lò xo dưới dạng $-\nabla U$. (a) Các lò xo có cùng độ cứng theo mỗi hướng: các đường mức của $U$ là các đường tròn, và lực (màu nhấn) hướng thẳng vào tâm O. (b) Một lò xo cứng gấp bốn lần theo $y$: các đường mức là các elip, và lực cắt chúng theo một góc vuông, không hướng về O.
:::

::: example ex:grd-spring (Một hướng cứng)
Một viên bi được giữ bằng các lò xo có $k_x = \qty{40}{N/m}$ và $k_y = \qty{160}{N/m}$. Nó bị kéo tới $x = \qty{0.030}{m}$, $y = \qty{0.040}{m}$. Tìm lực tác dụng lên nó, và so sánh hướng của lực với hướng tới O.

*Ước lượng.* Độ kéo theo $y$ dài hơn và cứng gấp bốn lần, nên lực theo $y$ vào khoảng năm lần lực theo $x$, và lực hướng phần lớn theo $-\hat{\mathbf{y}}$.

*Lực.* Theo @eq:grd-force-potential, $F_x = -k_x x = \qty{-1.2}{N}$ và $F_y = -k_y y = \qty{-6.4}{N}$. Độ lớn là
$$ F = \sqrt{1.2^2 + 6.4^2}\ \mathrm{N} = \qty{6.512}{N} , $$
ở góc $-100{,}6^\circ$ so với trục $x$.

*Hướng.* Hướng từ viên bi tới O là theo $-\mathbf{r}$, ở góc $-126{,}9^\circ$. Lực và hướng tới O lệch nhau $26{,}3^\circ$.

*Kiểm tra.* Với $k_x = k_y = \qty{40}{N/m}$, lực sẽ là $(\qty{-1.2}{N}, \qty{-1.6}{N})$, ở góc $-126{,}9^\circ$, hướng thẳng vào O. Hướng cứng làm lực quay về phía $-\hat{\mathbf{y}}$.
:::

## Áp suất đẩy theo chiều giảm của gradient

Cùng quy tắc đó đúng với lực đẩy của một chất lưu, với áp suất thay cho thế năng. Hãy lấy một hộp không khí nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$, như trong @fig:grd-parcel. Không khí ở mặt trái đẩy nó về phía $+x$ với lực $p(x)\,\mathrm{d}y\,\mathrm{d}z$, và không khí ở mặt phải đẩy nó ngược lại với lực $p(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$. Lực đẩy tổng hợp theo $x$ là $-(\partial p/\partial x)\,\mathrm{d}V$, với $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Tương tự theo $y$ và $z$, nên lực đẩy tổng hợp của áp suất lên hộp là
$$ \mathrm{d}\mathbf{F} = -\nabla p\,\mathrm{d}V . $$ {#eq:grd-pressure-force}
Không khí bị đẩy từ áp suất cao tới áp suất thấp, cắt ngang các đường đẳng áp theo một góc vuông. Trong một chất lưu đứng yên, lực đẩy này đỡ trọng lượng $\rho g\,\mathrm{d}V$ của hộp, nên $\partial p/\partial z = -\rho g$, quy tắc của @ex:ser-lift-pressure.

::: figure fig:grd-parcel {fig=f3-05-parcel width=0.8}
Một hộp không khí nhỏ. (a) Áp suất trên mặt trái và mặt phải chênh nhau $(\partial p/\partial x)\,\mathrm{d}x$, nên lực đẩy tổng hợp theo $x$ là $-(\partial p/\partial x)\,\mathrm{d}V$. (b) Trong không khí lặng, lực đẩy tổng hợp của áp suất (màu nhấn), hướng lên, đỡ trọng lượng $\rho g\,\mathrm{d}V$ của hộp.
:::

::: example ex:grd-air-density (Khối lượng riêng của không khí từ hai khí áp kế)
Hai khí áp kế trong một cầu thang bộ đọc được các áp suất chênh nhau \qty{12}{Pa} trên một độ cao \qty{1.0}{m}, thấp hơn ở trên. Tìm khối lượng riêng của không khí.

*Ước lượng.* Không khí trong một căn phòng có khối lượng riêng gần \qty{1.2}{kg/m^3}, nên độ giảm trên mỗi mét gần $(\qty{1.2}{kg/m^3})(\qty{10}{m/s^2}) = \qty{12}{Pa/m}$. Số đọc khớp.

*Gradient.* Áp suất giảm khi đi lên, với $\partial p/\partial z = \qty{-12}{Pa/m}$.

*Khối lượng riêng.* Từ $\partial p/\partial z = -\rho g$, với $g = \const{g}$,
$$ \rho = \frac{\qty{12}{Pa/m}}{g} = \qty{1.223}{kg/m^3} . $$

*Kiểm tra.* Về đơn vị: Pa/m là $\mathrm{N/m^3}$, và $\mathrm{N/m^3}$ chia cho $\mathrm{m/s^2}$ là $\mathrm{kg/m^3}$.
:::

Trên một bản đồ thời tiết, gradient nằm ngang của áp suất nhỏ, nhưng nó làm gió chuyển động. Một gradient \qty{1}{hPa} trên \qty{100}{km} đẩy mỗi mét khối không khí với lực \qty{0.001}{N}, và cho không khí có khối lượng riêng \qty{1.2}{kg/m^3} một gia tốc $\qty{8.3e-4}{m/s^2}$. Trong một giờ, nếu không có lực nào khác, gia tốc này sẽ cho không khí một tốc độ \qty{3}{m/s}. Sự quay của Trái Đất làm gió lệch đi, vì thế gió của @fig:grd-wind thổi gần như dọc theo các đường đẳng áp chứ không cắt ngang chúng.

::: check chk:grd-force-potential
1. Một thế năng là $U = (\qty{3.0}{J/m^2})\,(x^2 + 2y^2)$. Tìm lực tại điểm $x = \qty{1.0}{m}$, $y = \qty{1.0}{m}$.
2. Chứng tỏ rằng một bước dọc theo một mặt mức của $U$ không lấy công nào từ lực $\mathbf{F} = -\nabla U$.
3. Trên một bản đồ thời tiết, các đường đẳng áp chạy từ bắc xuống nam, và áp suất cao hơn ở phía tây. Áp suất đẩy không khí theo hướng nào?
:::
