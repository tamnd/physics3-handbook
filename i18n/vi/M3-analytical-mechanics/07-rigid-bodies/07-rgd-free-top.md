---
title: Con quay đối xứng tự do
source: content/M3-analytical-mechanics/07-rigid-bodies/07-rgd-free-top.md
source_hash: "0afccfcb"
translator: agent:m1ch12
reviewed_by: ""
---

Một đồng xu, một cái đĩa, một chiếc đĩa bay và Trái Đất đều có hai mômen bằng nhau. Một vật như thế là một con quay đối xứng. Với $I_1 = I_2$, các phương trình Euler giải được bằng tay, và nghiệm là một dao động lắc đều. Mục này tìm tốc độ của nó, trong vật và trong phòng. Sau đó nó so tốc độ tính cho Trái Đất với dao động lắc mà cực Trái Đất thực hiện.

## Hai mômen bằng nhau

Cho $I_1 = I_2 = I$, và gọi $\mathbf{e}_3$ là trục đối xứng. Khi không có mômen lực, phương trình thứ ba của @eq:rgd-euler là $I_3\dot\omega_3 = 0$, nên $\omega_3$ giữ nguyên. Hai phương trình kia trở thành

$$ \dot\omega_1 = -\Omega_\mathrm{b}\,\omega_2 , \qquad \dot\omega_2 = \Omega_\mathrm{b}\,\omega_1 , \qquad \Omega_\mathrm{b} = \frac{I_3 - I}{I}\,\omega_3 . $$ {#eq:rgd-body-wobble}

Đây là phương trình của một điểm chạy quanh một đường tròn với tốc độ $\Omega_\mathrm{b}$. Vậy nhìn từ vật, phần của $\boldsymbol\omega$ vuông góc với trục giữ nguyên độ dài và quay quanh $\mathbf{e}_3$ với tốc độ ấy. Dao động lắc đều không cần mômen lực này là **chương động tự do** của vật. Với một vật dẹt, có $I_3 > I$, nó quay cùng chiều với sự quay của vật. Với một vật dài, có $I_3 < I$, nó quay theo chiều ngược lại.

## Nón vật và nón không gian

Nhìn từ phòng, dao động lắc trông thế nào? Tách $\mathbf{L}$ thành phần dọc $\mathbf{e}_3$ và phần vuông góc với nó. Theo phương vuông góc với trục, mômen là $I$, nên $\mathbf{L} = I\boldsymbol\omega + (I_3 - I)\,\omega_3\mathbf{e}_3$, hay

$$ \boldsymbol\omega = \frac{\mathbf{L}}{I} - \frac{I_3 - I}{I}\,\omega_3\,\mathbf{e}_3 . $$ {#eq:rgd-omega-split}

Vậy $\boldsymbol\omega$, $\mathbf{L}$ và $\mathbf{e}_3$ luôn nằm trong một mặt phẳng. Trục chuyển động như một điểm của vật, với $\dot{\mathbf{e}}_3 = \boldsymbol\omega\times\mathbf{e}_3$. Số hạng thứ hai của @eq:rgd-omega-split không đóng góp gì vào tích này, nên $\dot{\mathbf{e}}_3 = (\mathbf{L}/I)\times\mathbf{e}_3$. Trục quay quanh vectơ $\mathbf{L}$ cố định với tốc độ

$$ \Omega_\mathrm{s} = \frac{L}{I} , $$ {#eq:rgd-space-wobble}

và giữ nguyên góc $\theta$ với nó. Mặt phẳng chứa ba vectơ quay theo. Vậy trong phòng, $\boldsymbol\omega$ quét một hình nón quanh $\mathbf{L}$, gọi là nón không gian. Trong vật, nó quét một hình nón quanh $\mathbf{e}_3$, gọi là nón vật.

Hai hình nón tiếp xúc nhau dọc đường thẳng của $\boldsymbol\omega$. Các điểm của vật trên đường ấy đứng yên, nên nón vật lăn không trượt trên nón không gian (@fig:rgd-cones). Đó là hình ảnh Poinsot của @sec:rgd-kinetic-energy cho một vật có hai mômen bằng nhau. Góc của $\boldsymbol\omega$ so với trục thỏa mãn $\tan\theta_\omega = (I_3/I)\tan\theta$. Với một vật dài, $\boldsymbol\omega$ nằm giữa $\mathbf{e}_3$ và $\mathbf{L}$, và nón vật lăn bên ngoài nón không gian. Với một vật dẹt, $\mathbf{L}$ nằm giữa hai vectơ kia, và nón vật lăn quanh nón không gian, ôm nón không gian ở bên trong.

::: figure fig:rgd-cones {fig=m3-07-cones interactive=rgd-free-top width=1}
Con quay đối xứng tự do. Trục $\mathbf{e}_3$ quay quanh vectơ $\mathbf{L}$ cố định, và $\boldsymbol\omega$ luôn nằm trong mặt phẳng của chúng. Nón vật, gắn với vật quanh $\mathbf{e}_3$, lăn không trượt trên nón không gian, gắn với phòng quanh $\mathbf{L}$. (a) Một vật dài, $I_3 = I/2$: nón vật lăn bên ngoài nón không gian. (b) Một vật dẹt, $I_3 = 2I$: nón vật ôm nón không gian ở bên trong.
:::

::: example ex:rgd-plate (Cái đĩa lắc lư)
*Bài toán.* Một cái đĩa mỏng được ném lên, quay với $\omega_3 = \qty{12}{rad/s}$ quanh trục của nó, với trục lệch $5{,}0^\circ$ so với $\mathbf{L}$. Tìm tốc độ dao động lắc của nó khi nhìn từ đĩa và khi nhìn từ phòng.

*Ước lượng.* Với một đĩa mỏng $I_3 = 2I$, nên $\Omega_\mathrm{b} = \omega_3$, và dao động lắc trong vật nhanh bằng sự quay. Trong phòng $\Omega_\mathrm{s} = L/I$, và $L$ vào khoảng $I_3\omega_3 = 2I\omega_3$. Vậy dao động lắc nhìn từ phòng phải vào khoảng gấp đôi sự quay.

*Lời giải.* @eq:rgd-body-wobble cho $\Omega_\mathrm{b} = \qty{12}{rad/s}$. Phần của $\mathbf{L}$ dọc trục là $L\cos\theta = I_3\omega_3$, nên $L = 2I\omega_3/\cos\theta$, và @eq:rgd-space-wobble cho
$$ \Omega_\mathrm{s} = \frac{2\omega_3}{\cos 5.0^\circ} = \qty{24.09}{rad/s} . $$
Nhìn từ phòng, hướng nghiêng của đĩa đi vòng khoảng hai lần sau mỗi vòng quay của đĩa.

*Kiểm tra.* Hai tốc độ không độc lập với nhau. So với mặt phẳng đang quay chứa ba vectơ, đĩa quay quanh $\mathbf{e}_3$ với tốc độ $\omega_3 - \Omega_\mathrm{s}\cos\theta = -\Omega_\mathrm{b}$, ở đây là \qty{-12}{rad/s}. Mặt phẳng ấy quay với $\Omega_\mathrm{s}$ quanh $\mathbf{L}$, góp thêm $\Omega_\mathrm{s}\cos\theta = \qty{24}{rad/s}$ quanh trục. Vậy một vết đánh dấu trên vành đi vòng với $24 - 12 = \qty{12}{rad/s}$, tức là $\omega_3$, đúng như phải thế. Hướng nghiêng đi vòng nhanh gấp đôi vết đánh dấu.
:::

## Dao động lắc tự do của Trái Đất

Trái Đất là một con quay đối xứng dẹt. Mômen của nó quanh trục lớn hơn các mômen kia một phần nhỏ, $H = (I_3 - I)/I_3 = 3{,}273795\times10^{-3}$ [@petit2010]. Nếu trục hình dạng lệch một chút so với trục quay, trục quay sẽ đi vòng quanh trục hình dạng, như @eq:rgd-body-wobble nói. Ta sống trên vật, nên ta thấy dao động lắc này trong vật. Chu kì của nó là

$$ \frac{2\pi}{\Omega_\mathrm{b}} = \frac{I}{I_3 - I}\,\frac{2\pi}{\omega_3} = \frac{1 - H}{H}\ \text{sidereal days} = 304.5\ \text{sidereal days} , $$ {#eq:rgd-euler-period}

với sidereal days là ngày sao, tức là 303,6 ngày. Lí thuyết năm 1765 của Euler tiên đoán một dao động lắc như vậy [@euler1765]. Khi đó cực quay sẽ đi vòng quanh cực hình dạng mỗi vòng trong khoảng mười tháng. Các vì sao trên một đài thiên văn sẽ dịch chuyển theo, và vĩ độ của đài sẽ thay đổi.

Suốt thế kỉ mười chín, các nhà thiên văn tìm một chu kì mười tháng mà không thấy gì. Năm 1891, Chandler xem lại các ghi chép cũ về vĩ độ mà không đoán trước chu kì. Ông tìm thấy một dao động lắc với chu kì 427 ngày và biên độ vài phần mười giây cung [@chandler1891]. Một năm sau, Newcomb giải thích vì sao chu kì dài hơn [@newcomb1892]. Trái Đất không rắn tuyệt đối. Thân của nó hơi biến dạng theo sự quay, và các đại dương cũng chuyển động, và cả hai làm dao động lắc chậm lại.

IERS cho vị trí của cực trong mỗi ngày kể từ năm 1962 [@iers-eop20c04]. Từ năm 2000, sai số của nó vào khoảng $0{,}07$ mili giây cung. Trên mặt đất $1''$ ứng với \qty{30.9}{m}, nên vị trí cực được biết với độ chính xác khoảng \qty{2}{mm}. @fig:rgd-chandler vẽ đường đi ấy. Nó là tổng của hai đường tròn. Một đường có chu kì 433 ngày, chính là dao động lắc mà Chandler tìm thấy. Đường kia có chu kì một năm, do không khí và nước chuyển động theo mùa gây ra [@gross2015]. Hai đường tròn tạo phách sau mỗi 6,4 năm, khi vòng hằng năm lúc cùng pha, lúc lệch pha với vòng tự do. Từ năm 2015, vòng tự do đã co lại còn khoảng một phần ba kích thước cũ. Nguyên nhân vẫn đang được nghiên cứu.

::: figure fig:rgd-chandler {fig=m3-07-chandler width=1}
Dao động lắc của cực, theo chuỗi số liệu EOP 20 C04 của IERS (bộ dữ liệu `iers-eop`). (a) Đường đi của cực trên mặt đất từ năm 2008 đến năm 2014, tính bằng mili giây cung, với $x$ hướng về Greenwich. (b) Biên độ của mỗi chu kì trong chuyển động từ năm 1962 đến năm 2026. Dao động lắc tự do nằm ở 433 ngày, còn dao động hằng năm ở 365 ngày. Chu kì 304 ngày của Euler cho một Trái Đất rắn được đánh dấu, ở chỗ số liệu không có gì.
:::

::: check chk:rgd-free-top
1. Một thanh mảnh có $I_3 \approx 0$. @eq:rgd-body-wobble nói gì về dao động lắc của nó?
2. Một đồng xu được tung lên, quay với \qty{30}{rad/s}, với trục lệch $10^\circ$ so với $\mathbf{L}$. Tìm $\Omega_\mathrm{s}$.
3. Vì sao các nhà thiên văn trước Chandler không tìm thấy dao động lắc của Trái Đất?
:::
