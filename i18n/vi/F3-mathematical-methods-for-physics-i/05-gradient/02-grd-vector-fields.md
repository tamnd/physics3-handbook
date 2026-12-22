---
title: Trường vectơ
source: content/F3-mathematical-methods-for-physics-i/05-gradient/02-grd-vector-fields.md
source_hash: "6d9f0995"
translator: agent
reviewed_by: ""
---

Đứng trên cầu, bạn thả vài chiếc lá xuống nước. Ở giữa sông, chúng trôi đi vội vã, còn gần bờ thì hầu như không nhúc nhích. Sau trụ cầu, chúng xoay chậm trong vùng nước lặng. Tại mỗi điểm, nước có một tốc độ và một hướng, nên dòng chảy là một vectơ tại mỗi điểm: một trường vectơ, $\mathbf{v}(\mathbf{r})$. Gió, lực hút của trọng trường và dòng nhiệt trong một bức tường cũng là các trường vectơ. Một trường vectơ trong mặt phẳng gồm hai trường vô hướng, mỗi thành phần một trường:
$$ \mathbf{v}(x, y) = v_x(x, y)\,\hat{\mathbf{x}} + v_y(x, y)\,\hat{\mathbf{y}} , $$ {#eq:grd-vector-field}
và trong không gian nó có thành phần thứ ba theo $\hat{\mathbf{z}}$. Trường có độ lớn và hướng tại mọi điểm của miền, dù bản đồ có vẽ mũi tên ở đó hay không.

## Mũi tên trên một lưới

Có thể vẽ một trường vectơ theo cách bản đồ thời tiết vẽ gió. Hãy chọn một lưới điểm, tính vectơ tại mỗi điểm, rồi vẽ nó thành một mũi tên có gốc hoặc có điểm giữa tại điểm đó. Độ dài của mỗi mũi tên bằng độ lớn của vectơ nhân với một tỉ lệ chung cho cả bản đồ, nên một mũi tên ngắn nghĩa là một trường yếu. Hãy ghi tỉ lệ lên bản đồ, chẳng hạn \qty{1}{cm} ứng với \qty{10}{m/s}, để người đọc đo được tốc độ bằng thước. @fig:grd-wind là một bản đồ loại này.

::: figure fig:grd-wind {fig=f3-05-wind width=0.85}
Gió gần mặt đất quanh một vùng áp thấp ở bán cầu bắc. Các đường xám là các đường đẳng áp, cách nhau \qty{4}{hPa} từ \qty{996}{hPa} ở tâm tới \qty{1012}{hPa}. Các mũi tên cho thấy gió trên một lưới: gió thổi quanh vùng áp thấp ngược chiều kim đồng hồ và hơi hướng vào tâm của nó, và nó nhanh nhất ở nơi các đường đẳng áp gần nhau nhất.
:::

Bản đồ này vẽ một vùng áp thấp, nơi áp suất không khí thấp hơn xung quanh. Gió không thổi thẳng vào vùng áp thấp. Trái Đất quay bên dưới làm đường đi của gió lệch đi, nên ở bán cầu bắc không khí đi quanh vùng áp thấp ngược chiều kim đồng hồ, gần như theo các đường đẳng áp. Ma sát với mặt đất làm lớp không khí thấp nhất chậm lại, và nó hơi rẽ vào phía vùng áp thấp. Bản đồ chứa hai trường cùng lúc: trường vô hướng của áp suất, vẽ bằng các đường đẳng áp, và trường vectơ của gió, vẽ bằng các mũi tên. @sec:grd-force-potential cho thấy lực đẩy của không khí sinh ra từ trường vô hướng của áp suất.

Bản đồ mũi tên có hai hạn chế. Nếu lưới quá mịn, các mũi tên chồng lên nhau. Và bạn chỉ thấy trường tại các điểm lưới. Giữa các điểm đó vẫn có trường. Muốn biết trường ở đó, bạn dùng công thức của trường, hoặc dùng các mũi tên gần đó, vì trên một đoạn ngắn chúng thay đổi ít.

## Đường sức

Bây giờ hãy theo một chiếc lá trôi xuôi dòng và vẽ đường đi của nó. Đường sức là một đường cong mà tại mỗi điểm, hướng của nó là hướng của trường. Hãy bắt đầu tại một điểm, đi một bước ngắn theo trường, tìm trường tại điểm mới, rồi đi bước kế tiếp. Các bước tạo thành một đường cong đi theo các mũi tên, như trong @fig:grd-river. Một đường như thế cho thấy hướng của trường tại mọi điểm của nó, chứ không chỉ tại các điểm của một lưới.

::: figure fig:grd-river {fig=f3-05-river width=1}
Dòng chảy của một con sông như một trường vectơ. (a) Một con sông thẳng rộng \qty{20}{m}: các mũi tên dài nhất ở giữa và bằng không ở bờ, nhưng các đường sức (màu nhấn) thẳng, song song và cách đều nhau. (b) Nước chảy qua trụ tròn của một cây cầu. Các đường sức dồn sát nhau bên cạnh trụ, nơi nước chảy nhanh nhất, và giãn ra ở phía trước và phía sau trụ, nơi nước chảy chậm.
:::

Khi dòng sông chảy không đổi theo thời gian, đường sức là đường đi của một chiếc lá nhỏ trên mặt nước. Các kĩ sư gọi các đường này là đường dòng. Riêng các đường sức không phải lúc nào cũng cho biết độ lớn của trường. Trong con sông thẳng ở @fig:grd-river a, nước chảy nhanh nhất ở giữa và đứng yên ở bờ, nhưng các đường vẫn cách đều nhau. Các mũi tên cho thấy tốc độ, còn các đường chỉ cho thấy hướng. Gần trụ cầu ở @fig:grd-river b, các đường đúng là dồn sát nhau ở nơi nước chảy nhanh. Nước ở giữa hai đường không thoát ra ngoài được, nên ở chỗ hai đường hẹp lại, nước phải chảy nhanh hơn. Chương 6 cho thấy khi nào khoảng cách giữa các đường cho biết độ lớn của trường. Trường phải không có nguồn, như dòng nước không nén được.

Đường sức không phải lúc nào cũng là đường đi của một vật. Các đường sức của trọng trường hướng thẳng xuống, nhưng quả bóng ném đi lại bay theo một đường cong. Trọng trường cho hướng của gia tốc quả bóng, không phải hướng của vận tốc. Chỉ khi trường là vận tốc của một dòng chảy ổn định thì đường sức mới là đường đi.

::: example ex:grd-river (Dòng chảy của một con sông)
Một con sông thẳng có bề rộng $W = \qty{20}{m}$. Theo chiều ngang của sông, với $y$ tính từ giữa sông, tốc độ của nước là $v = v_\text{max}(1 - 4y^2/W^2)$, với $v_\text{max} = \qty{1.5}{m/s}$, và nước chảy theo $\hat{\mathbf{x}}$. Tìm vận tốc dòng chảy tại $y = \qty{5.0}{m}$, ở chính giữa khoảng từ giữa sông tới bờ, và tốc độ trung bình theo chiều ngang của sông.

*Ước lượng.* Tốc độ giảm từ \qty{1.5}{m/s} ở giữa sông xuống không ở bờ. Ở điểm cần tìm, nó nằm giữa hai giá trị đó. Giá trị trung bình lớn hơn một nửa tốc độ lớn nhất một chút, vì đường cong phẳng ở giữa.

*Dòng chảy.* Trường là $\mathbf{v} = v\,\hat{\mathbf{x}}$, với $v_y = 0$ ở mọi nơi. Tại $y = \qty{5.0}{m}$,
$$ v = v_\text{max}\left(1 - \frac{4y^2}{W^2}\right) = \qty{1.125}{m/s} . $$
*Trung bình.* Giá trị trung bình của $1 - 4y^2/W^2$ từ $y = -W/2$ tới $W/2$ là $\tfrac23$, theo công thức giá trị trung bình của một hàm, @eq:itg-mean, nên tốc độ trung bình là $\tfrac23 v_\text{max} = \qty{1.0}{m/s}$.

*Kiểm tra.* Đi nửa đường tới bờ, nước vẫn chảy với ba phần tư tốc độ lớn nhất: tốc độ gần như không đổi ở giữa sông và giảm nhanh gần bờ. Một que gỗ nổi ở giữa sông mỗi giây trôi được \qty{1.5}{m}, còn que ở gần bờ trôi ít hơn nhiều. Vì vậy một hàng que thả ngang sông sẽ cong dần thành một parabol.
:::

## Trọng trường

Lực hút của trọng trường lên một vật khối lượng $m$ là $m\mathbf{g}$, trong đó $\mathbf{g}(\mathbf{r})$ là trọng trường tại vị trí của vật. Gần mặt đất, trong một căn phòng hay trên một ngọn đồi, $\mathbf{g}$ như nhau tại mọi điểm: nó hướng xuống và có độ lớn $g = \const{g}$. Một trường đều loại này có các mũi tên song song và dài bằng nhau, như trong @fig:grd-gravity a.

Ở xa mặt đất, trường của Trái Đất hướng về tâm của nó và giảm theo bình phương khoảng cách $r$ tới tâm:
$$ \mathbf{g}(\mathbf{r}) = -\frac{GM}{r^2}\,\hat{\mathbf{r}} = -\frac{GM}{r^3}\,\mathbf{r} , $$ {#eq:grd-gravity-field}
trong đó $\hat{\mathbf{r}} = \mathbf{r}/r$ là vectơ đơn vị hướng ra xa tâm, và $GM = \const{GM_E}$ với Trái Đất. Dạng thứ hai cho ngay các thành phần: $g_x = -GMx/r^3$, và tương tự cho $y$ và $z$. Cách tâm hai lần bán kính Trái Đất, trường bằng một phần tư giá trị ở mặt đất, và cách ba lần bán kính thì bằng một phần chín (@fig:grd-gravity b). Gần mặt đất, trong một miền nhỏ hơn Trái Đất rất nhiều, các mũi tên gần như song song và gần như bằng nhau. Trường đều chính là trường của Trái Đất khi nhìn thật gần.

::: figure fig:grd-gravity {fig=f3-05-gravity width=1}
Trọng trường của Trái Đất. (a) Trong một miền \qty{1}{km} gần mặt đất, trường đều: các mũi tên song song và dài bằng nhau. (b) Ở xa Trái Đất, các mũi tên hướng về tâm và độ dài của chúng giảm theo $1/r^2$; các đường tròn ở hai lần và ba lần bán kính $R$ của Trái Đất.
:::

::: example ex:grd-gravity-orbit (Trọng trường ở độ cao của một trạm vũ trụ)
Một trạm vũ trụ bay vòng quanh Trái Đất ở độ cao $z = \qty{420}{km}$ so với mặt đất. Tìm độ lớn của trọng trường ở đó, với $GM = \const{GM_E}$ và bán kính trung bình $R = \const{R_E_mean}$ của Trái Đất.

*Ước lượng.* Độ cao bằng khoảng 7 phần trăm bán kính, nên $r^2$ lớn hơn $R^2$ khoảng 14 phần trăm, và trường nhỏ hơn ở mặt đất khoảng 12 phần trăm, gần \qty{8.6}{m/s^2}.

*Trường.* Khoảng cách tới tâm là $r = R + z = \qty{6791}{km}$, và theo @eq:grd-gravity-field
$$ g = \frac{GM}{r^2} = \qty{8.643}{m/s^2} . $$
*Kiểm tra.* Tỉ số so với giá trị ở mặt đất là $(R/r)^2 = 0{,}8801$, và $0{,}8801\,g = \qty{8.63}{m/s^2}$ với $g = \const{g}$, gần với kết quả. Độ chênh nhỏ này là do $g$ ở mặt đất bao gồm cả ảnh hưởng của sự quay của Trái Đất. Trạm và các nhà du hành trong đó lơ lửng vì họ rơi tự do trong trường này, không phải vì trường bằng không.
:::

::: check chk:grd-vector-fields
1. Một trường trong mặt phẳng là $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. Vẽ các mũi tên của nó tại bốn điểm $(1, 0)$, $(0, 1)$, $(-1, 0)$ và $(0, -1)$. Các đường sức của nó có hình dạng gì?
2. Tìm trọng trường của Trái Đất tại $r = 2R$, dưới dạng một phần của $g$ ở mặt đất.
3. Một quả bóng được ném ngang trong một căn phòng. Nó có đi theo một đường sức của $\mathbf{g}$ không? Giải thích.
:::
