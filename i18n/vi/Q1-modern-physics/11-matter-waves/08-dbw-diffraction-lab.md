---
title: "Thí nghiệm: sợi tóc và tấm lưới trong ánh sáng laser"
source: content/Q1-modern-physics/11-matter-waves/08-dbw-diffraction-lab.md
source_hash: "ac928e07"
translator: agent
reviewed_by: ""
---

Davisson và Germer biết khoảng cách giữa các hàng nguyên tử niken và tìm ra bước sóng của electron. Kính hiển vi điện tử làm điều ngược lại: một bước sóng đã biết đo một kích thước chưa biết. Trong thí nghiệm này, một bút laser có bước sóng đã biết đo bề rộng của một sợi tóc và bước lưới của một cái lọc trà. Sợi tóc đóng vai một khe hẹp, còn tấm lưới đóng vai một mặt tinh thể. Sóng ở đây là ánh sáng chứ không phải electron, nhưng hình học vẫn như ở Mục 2 và Mục 3.

## Sợi tóc và khe hẹp

Một khe rộng $w$ đặt trong một chùm rộng có bước sóng $\lambda$ không gửi ánh sáng đi theo những hướng mà
$$
w\sin\theta_n = n\lambda, \qquad n = \pm 1, \pm 2, \dots
$$ {#eq:dbw-slit-zeros}
Với $n = 1$, đây là @eq:itf-gap-zero. Sợi tóc là phần bù của khe: một dải cùng bề rộng chặn ánh sáng ở đúng chỗ khe cho ánh sáng đi qua. Theo nguyên lí Babinet, hai vật cho cùng một hình nhiễu xạ ở ngoài chùm thẳng (@sec:ftr-diffraction). Có ba điều kiện để sợi tóc thay được khe hẹp khi quan sát trên tường ở khoảng cách $L$.

1. Chùm tia phải rộng hơn sợi tóc rất nhiều. Khi đó ánh sáng đi lướt qua sợi tóc chỉ tạo một vệt sáng hẹp ở giữa. Chùm của bút laser rộng $\qty{1.5}{mm}$ thì gấp 20 lần bề rộng của sợi tóc $\qty{74}{\micro m}$.
2. Tường phải nằm trong vùng xa, $L \gg w^2/\lambda$. Với sợi tóc đó trong ánh sáng đỏ $\qty{650}{nm}$, $w^2/\lambda = \qty{8.4}{mm}$, còn tường cách $\qty{2}{m}$.
3. Các góc phải nhỏ, để $\sin\theta \approx \tan\theta \approx \theta$.

Khi đó các chỗ tối trên tường nằm ở khoảng cách
$$
y_n = \frac{n\lambda L}{w}
$$ {#eq:dbw-hair-minima}
tính từ giữa, cách đều nhau một khoảng $\lambda L/w$. Tóc người rộng từ 50 đến $\qty{100}{\micro m}$. Sợi tóc $\qty{74}{\micro m}$ đặt cách tường $L = \qty{2.00}{m}$ cho các chỗ tối cách nhau $\qty{17.6}{mm}$ trong ánh sáng đỏ. Năm bậc ở mỗi bên trải dài $\qty{18}{cm}$, vừa một tờ A4 đặt nằm ngang. Bậc năm nằm ở $\theta = \qty{0.044}{rad}$, tại đó $\tan\theta$ và $\sin\theta$ chênh nhau 0,1 phần trăm.

Lưới lọc trà được đan từ hai lớp sợi vuông góc với nhau. Nó là một cách tử hai chiều, giống mặt tinh thể niken của Davisson và Germer. Các sợi có bước lưới $g$ gửi ánh sáng đi theo những hướng mà $g\sin\theta = n\lambda$ (@eq:dbw-grating), và lớp sợi kia cũng làm như vậy theo phương vuông góc. Với góc nhỏ, các đốm sáng tạo thành một lưới vuông trên tường, với khoảng cách
$$
b = \frac{\lambda L}{g}.
$$ {#eq:dbw-mesh-spots}
Tấm lưới có $g = \qty{0.40}{mm}$ đặt cách tường $\qty{2.00}{m}$ cho $b = \qty{3.25}{mm}$. Chùm của bút laser loe ra cỡ một miliradian, nên vệt của nó trên tường rộng chừng $\qty{2}{mm}$ ở nửa độ cao. Các đốm tách rời nhau nhưng khoảng hở giữa chúng không nhiều. Một tấm lưới thưa hơn sẽ làm chúng chồng lên nhau.

## Thí nghiệm

::: lab lab:dbw-hair-mesh (Sợi tóc và tấm lưới trong ánh sáng laser) {kind=home kit=optics}
*Mục tiêu.* Đo bề rộng của một sợi tóc từ các chỗ tối trong hình nhiễu xạ của nó. Đo bước lưới của một cái lọc trà từ lưới đốm sáng của nó.

*Dụng cụ.* Một bút laser đỏ cấp 2, dưới $\qty{1}{mW}$, có ghi bước sóng trên nhãn, ở đây là $(650 \pm 10)\ \mathrm{nm}$. Một sợi tóc và một tấm bìa có lỗ rộng chừng $\qty{10}{mm}$. Băng dính, một sợi chun và một chồng sách. Một tờ giấy trắng dán trên tường, một thước $\qty{30}{cm}$ có vạch milimét, một thước dây và một bút chì nhọn. Một cái lọc trà lưới mịn và một kính lúp. Một căn phòng có thể làm tối.

*Lắp đặt.* Dán sợi tóc căng thẳng ngang qua lỗ của tấm bìa. Dựng tấm bìa đứng và đặt bút laser lên chồng sách sao cho chùm tia chiếu vào sợi tóc, @fig:dbw-lab-setup. Một sợi chun giữ nút bấm. Dùng thước dây đo $\qty{2.00}{m}$ từ sợi tóc tới tờ giấy.

::: figure fig:dbw-lab-setup {fig=q1-11-lab-setup width=1}
Cách bố trí thí nghiệm, không theo tỉ lệ. (a) Nhìn từ bên cạnh: chùm tia đi qua sợi tóc và loe ra thành một hình nhiễu xạ trên tường ở $L = \qty{2.00}{m}$. (b) Tấm bìa nhìn dọc theo chùm tia: sợi tóc được dán ngang qua lỗ, và vệt sáng của chùm nằm trên nó.
:::

*Các bước.*

1. Làm tối phòng và bật bút laser. Dịch tấm bìa cho tới khi chùm tia loe ra thành một hàng đốm vuông góc với sợi tóc.
2. Dán thước lên tờ giấy dọc theo hàng đốm.
3. Dùng bút chì đánh dấu giữa mỗi chỗ tối, năm chỗ ở mỗi bên của vùng sáng giữa.
4. Đọc các dấu trên thước. Gọi hai số đọc của bậc $n$ là TRÁI và PHẢI.
5. Đặt cái lọc trà vào chỗ tấm bìa, cho chùm tia đi qua phần đáy phẳng của lưới. Dọc theo một hàng đốm, đo khoảng cách giữa đốm bậc $-3$ và đốm bậc 3.
6. Xoay chậm cái lọc trà quanh chùm tia và quan sát lưới đốm.
7. Tắt bút laser. Đặt thước lên lưới và đếm số sợi trong $\qty{20}{mm}$ dưới kính lúp.

*Phân tích.* Theo @eq:dbw-hair-minima, hai chỗ tối của bậc $n$ cách nhau $D_n = \text{PHẢI} - \text{TRÁI} = 2n\lambda L/w$. Hiệu này không cần đọc vị trí chính giữa, chỗ bị vệt sáng che khuất. Nếu thước bị lệch thì độ lệch cũng triệt tiêu. Vậy $D_n$ tỉ lệ với $n$. Hãy khớp một đường thẳng đi qua gốc (math3:P2, Chương 10); hệ số góc của nó là $S = 2\lambda L/w$, nên $w = 2\lambda L/S$. Với tấm lưới, khoảng cách giữa đốm bậc $-3$ và đốm bậc 3 là $6b$. Khi đó $g = \lambda L/b$ theo @eq:dbw-mesh-spots.

*Một bộ số liệu mẫu.* Các số đọc trong @tbl:dbw-hair-record là mô phỏng, không phải số đo. Mô hình có $w = \qty{74}{\micro m}$, $\lambda = \qty{650}{nm}$ và $L = \qty{2.000}{m}$, nên các chỗ tối cách nhau $\qty{17.568}{mm}$. Chính giữa hình nằm ở vạch $\qty{203.6}{mm}$ của thước. Mỗi dấu có sai số ngẫu nhiên $\qty{0.7}{mm}$ và được đọc tới $\qty{1}{mm}$. Hãy tự đo và dùng số liệu của chính bạn.

| $n$ | TRÁI (mm) | PHẢI (mm) | $D$ (mm) |
| --- | --- | --- | --- |
| 1 | 185 | 220 | 35 |
| 2 | 168 | 240 | 72 |
| 3 | 151 | 256 | 105 |
| 4 | 132 | 275 | 143 |
| 5 | 116 | 291 | 175 |

: Bộ số liệu mô phỏng của sợi tóc: số đọc của hai chỗ tối bậc $n$ và khoảng cách $D$ giữa chúng. Các số đọc lấy từ một mô hình, không phải từ một bộ dụng cụ thật. {#tbl:dbw-hair-record}

Tấm lưới mô phỏng cho $\qty{20}{mm}$ giữa đốm bậc $-3$ và đốm bậc 3, và 50 sợi trong $\qty{20}{mm}$.

*Kết quả.* Đường thẳng qua gốc có hệ số góc $S = \qty{35.29}{mm}$, @fig:dbw-lab-record. Độ tản mát của các điểm cho nó sai số chuẩn $\qty{0.19}{mm}$. Vậy
$$
w = \frac{2\lambda L}{S} = \frac{2 \times \qty{650e-9}{m} \times \qty{2.000}{m}}{\qty{35.29e-3}{m}} = \qty{73.7}{\micro m}.
$$
Sai số gồm ba phần: 1,5 phần trăm từ $\lambda$, 0,5 phần trăm từ $L$, đọc tới $\qty{1}{cm}$, và 0,55 phần trăm từ $S$. Chúng đến từ ba phép đo riêng rẽ, nên độc lập với nhau và cộng theo căn tổng bình phương thành 1,7 phần trăm. Sợi tóc rộng $w = (73{,}7 \pm 1{,}3)\ \mathrm{\mu m}$; mô hình có $\qty{74}{\micro m}$.

::: figure fig:dbw-lab-record {fig=q1-11-lab-record width=1}
Bộ số liệu mô phỏng của sợi tóc, không lấy từ bộ dụng cụ thật. Mô hình có $w = \qty{74}{\micro m}$ và sai số ngẫu nhiên $\qty{0.7}{mm}$ ở mỗi dấu. (a) Hình nhiễu xạ của một khe cùng bề rộng, với năm chỗ tối đầu tiên ở mỗi bên. Sợi tóc có cùng các chỗ tối, cộng thêm vệt sáng hẹp của chùm ở giữa. (b) Khoảng cách giữa hai chỗ tối bậc $n$, cùng đường thẳng qua gốc có hệ số góc $\qty{35.3}{mm}$.
:::

Với tấm lưới, $b = \qty{20}{mm}/6 = \qty{3.33}{mm}$ và $g = \lambda L/b = \qty{0.390}{mm}$. Sai số đọc $\qty{1}{mm}$ trên $\qty{20}{mm}$ là 5 phần trăm, nên $g = (0{,}39 \pm 0{,}02)\ \mathrm{mm}$. Phép đếm sợi cho $\qty{20}{mm}/50 = \qty{0.400}{mm}$, nằm trong sai số đó. Khi bạn xoay cái lọc trà, lưới đốm xoay theo, @fig:dbw-lab-mesh (a). Mười hai tấm lưới, mỗi tấm xoay thêm $7{,}5^\circ$, sẽ đặt các đốm của chúng lên những vòng tròn, @fig:dbw-lab-mesh (b). Một lá kim loại chứa nhiều tinh thể nhỏ nằm theo mọi góc, nên các đốm của nó hoà thành các vòng của Thomson (@sec:dbw-thomson).

::: figure fig:dbw-lab-mesh {fig=q1-11-lab-mesh width=1}
Hình nhiễu xạ mô phỏng của một lưới vuông bước $\qty{0.40}{mm}$ trên tường cách $\qty{2.000}{m}$, lấy từ một mô hình, không phải từ bộ dụng cụ thật. Diện tích mỗi chấm biểu thị độ sáng của đốm. (a) Một tấm lưới: lưới vuông các đốm cách nhau $\qty{3.25}{mm}$, @eq:dbw-mesh-spots. (b) Mười hai bản sao của lưới, mỗi bản xoay thêm $7{,}5^\circ$: các đốm nằm trên những vòng tròn, bước đầu của các vòng nhiễu xạ bột.
:::

*Những điều còn ngờ.* Bước sóng ghi trên nhãn gây ra sai số lớn nhất. Bút laser đỏ có bước sóng từ 630 đến $\qty{670}{nm}$, và đĩa CD trong @lab:xry-cd-grating đo được bước sóng của bút của bạn. Rất khó đánh dấu giữa một chỗ tối chính xác hơn một milimét. Sợi tóc không tròn, nên bề rộng của nó phụ thuộc vào cách nó nằm, và thay đổi dọc theo sợi. Chùm tia đo bề rộng trung bình trên vệt sáng $\qty{1.5}{mm}$ của nó. Lưới của cái lọc trà bị cong, và các sợi không cách đều nhau. Các đốm bậc 3 rất mờ, dưới 1 phần trăm độ sáng của đốm giữa.

*Số liệu của bạn.* Lập bảng và vẽ đồ thị như trên với số đọc của chính bạn. Sau đó đo sợi tóc của một người khác và một sợi chỉ mảnh. Vật nào trong ba vật rộng nhất? Đặt lại cái lọc trà, để camera điện thoại ở chế độ phơi sáng lâu, rồi xoay cái lọc trà trong lúc chụp. Tìm các vòng tròn trong ảnh.

::: safety
Không bao giờ nhìn vào chùm tia, và không bao giờ chiếu nó vào người hay con vật. Kim loại của cái lọc trà và của thước có thể phản xạ chùm tia. Giữ mắt cao hơn chùm tia và chỉ nhìn lên tường. Dùng bút laser cấp 2, dưới $\qty{1}{mW}$; một số bút bán trên mạng mạnh hơn mức ghi trên nhãn. Tháo sợi chun và tắt bút laser giữa các lần đọc.
:::
:::

::: check chk:dbw-hair-mesh
1. Thay vào chùm tia một sợi tóc dày hơn. Các chỗ tối dịch lại gần nhau hơn hay ra xa nhau hơn?
2. Tại sao phần phân tích dùng khoảng cách giữa hai chỗ tối cùng bậc, chứ không dùng khoảng cách từ chúng tới chính giữa?
3. Tại sao chùm tia phải rộng hơn sợi tóc rất nhiều?
:::
