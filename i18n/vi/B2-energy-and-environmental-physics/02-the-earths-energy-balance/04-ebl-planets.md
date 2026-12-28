---
title: Các hành tinh khác
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/04-ebl-planets.md
source_hash: "7c3f24db"
translator: agent
reviewed_by: ""
---

@eq:ebl-te chỉ cần ánh nắng và suất phản chiếu của một hành tinh. Vậy nó cũng phải dùng được cho các hành tinh đá khác, không riêng gì Trái Đất. NASA có một bảng dữ kiện cho mỗi hành tinh, ghi ánh nắng, suất phản chiếu và nhiệt độ đo được của bề mặt [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. Mục này đặt bốn hành tinh bên trong cạnh nhau và xem công thức đúng ở đâu.

## Bốn hành tinh, một công thức

Thông lượng ở mỗi hành tinh suy ra từ luật nghịch đảo bình phương, $S = S_0/d^2$ với $d$ tính bằng đơn vị thiên văn. Sao Thuỷ, ở 0,387 au, nhận gần bảy lần ánh nắng của Trái Đất. Sao Hoả, ở 1,524 au, nhận chưa tới một nửa. Suất phản chiếu còn trải rộng hơn nữa, từ 0,068 của đá sẫm màu trên Sao Thuỷ tới 0,77 của lớp mây trên Sao Kim.

| Hành tinh | $d$ (au) | $S$ ($\mathrm{W/m^2}$) | $\alpha$ | $T_\mathrm{e}$ (K) | Bề mặt (K) | Khí quyển ở bề mặt (bar) |
| --- | --- | --- | --- | --- | --- | --- |
| Sao Thuỷ | 0,387 | 9082,7 | 0,068 | 439,5 | 440 | không có |
| Sao Kim | 0,723 | 2601,3 | 0,77 | 226,6 | 737 | 92 |
| Trái Đất | 1,000 | 1361,0 | 0,291 | 255,4 | 288 | 1,014 |
| Sao Hoả | 1,524 | 586,2 | 0,250 | 209,8 | 214 | 0,00636 |

: Các hành tinh bên trong. Thông lượng, suất phản chiếu, nhiệt độ bề mặt và áp suất khí quyển lấy từ các bảng dữ kiện của NASA [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. Với Trái Đất, suất phản chiếu là giá trị CERES của @sec:ebl-albedo. Cột $T_\mathrm{e}$ tính theo @eq:ebl-te. Giá trị bề mặt của Sao Thuỷ được tính từ chính cân bằng, không phải trung bình của các nhiệt độ đo được. {#tbl:ebl-planets}

@fig:ebl-planets vẽ hai cột nhiệt độ. Với Sao Hoả, nhiệt độ phát xạ rơi sát nhiệt độ bề mặt. Với Sao Thuỷ, hai giá trị trùng nhau chỉ vì giá trị bề mặt được tính từ chính cân bằng, như phần dưới cho thấy. Với Trái Đất, nó thấp hơn khoảng $\qty{33}{K}$. Với Sao Kim, nó thấp hơn tới hơn $\qty{500}{K}$.

::: figure fig:ebl-planets {fig=b2-02-planets width=0.9}
Nhiệt độ phát xạ theo @eq:ebl-te và nhiệt độ trung bình của bề mặt bốn hành tinh bên trong, theo các bảng dữ kiện của NASA [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars]. Các hành tinh xếp từ Mặt Trời ra ngoài. Số ghi trên mỗi cặp cột là nhiệt độ bề mặt trừ đi $T_\mathrm{e}$. Giá trị bề mặt của Sao Thuỷ được tính từ chính cân bằng, nên cặp cột của nó không kiểm tra được @eq:ebl-te.
:::

::: example ex:ebl-venus (Nhiệt độ phát xạ của Sao Kim)
Sao Kim nhận $S = \qty{2601.3}{W/m^2}$ và có suất phản chiếu 0,77. Tìm nhiệt độ phát xạ của nó, và nhiệt độ phát xạ nó sẽ có nếu mang suất phản chiếu của Trái Đất, 0,291.

*Ước lượng.* Sao Kim nhận khoảng gấp đôi ánh nắng của Trái Đất nhưng chỉ giữ lại chừng một phần tư. Như vậy nó giữ khoảng một nửa lượng ánh nắng tới Trái Đất, nhưng Trái Đất giữ 0,7 phần ánh nắng của mình. Vậy trên mỗi mét vuông, Sao Kim giữ khoảng $0{,}5/0{,}7 \approx 0{,}7$ lượng mà Trái Đất giữ. Nhiệt độ của nó thấp hơn theo hệ số $0{,}7^{1/4} \approx 0{,}915$, tức khoảng $\qty{255}{K} \times 0{,}915 \approx \qty{233}{K}$.

*Lời giải.* Thông lượng được hấp thụ là $\qty{2601.3}{W/m^2} \times 0{,}23/4 = \qty{149.6}{W/m^2}$. Khi đó
$$ T_\mathrm{e} = \left( \frac{\qty{149.6}{W/m^2}}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \qty{226.6}{K} . $$
Với $\alpha = 0{,}291$, thông lượng được hấp thụ sẽ là $\qty{2601.3}{W/m^2} \times 0{,}709/4 = \qty{461.1}{W/m^2}$, và $T_\mathrm{e} = \qty{300.3}{K}$.

*Kiểm tra.* Bảng dữ kiện ghi $\qty{226.6}{K}$ là nhiệt độ vật đen của Sao Kim [@williams2024venus]. Hai giá trị của $T_\mathrm{e}$ có tỉ số $(461{,}1/149{,}6)^{1/4} = 1{,}325$, và $1{,}325 \times \qty{226.6}{K} = \qty{300.2}{K}$, bằng $\qty{300.3}{K}$ nếu kể đến sai số làm tròn.
:::

Sao Kim gần Mặt Trời hơn, vậy mà nhiệt độ phát xạ của nó lại thấp hơn của Trái Đất. Lớp mây của nó hắt trở lại 77 phần trăm ánh nắng. Hành tinh gần Mặt Trời hơn không phải lúc nào cũng nóng hơn ở đỉnh khí quyển.

## Sao Thuỷ: không có khí quyển, ngày dài

Sao Thuỷ gần như không có khí quyển: bảng dữ kiện ghi tổng khối lượng khí quyển của nó dưới $\qty{10000}{kg}$ [@williams2024mercury]. Một ngày của nó, từ trưa tới trưa, dài 176 ngày Trái Đất. Nó giống Mặt Trăng ở @sec:ebl-balance, chỉ khác là nhận nhiều ánh nắng hơn và có ngày dài hơn.

Bảng dữ kiện ghi $\qty{440}{K}$ là nhiệt độ trung bình của Sao Thuỷ, lệch $T_\mathrm{e}$ chưa tới một kelvin. Sự trùng khớp này không kiểm tra được điều gì. Giống Mặt Trăng, Sao Thuỷ có đêm lạnh hơn $T_\mathrm{e}$ nhiều và trưa nóng hơn $T_\mathrm{e}$ nhiều. Theo @eq:ebl-means, trung bình của $T$ khi đó nằm dưới $(\overline{T^4})^{1/4}$, mà đại lượng này chính là $T_\mathrm{e}$ với một hành tinh ở cân bằng. Trung bình thật của bề mặt phải thấp hơn $\qty{439.5}{K}$ khá nhiều, nên con số $\qty{440}{K}$ hẳn được tính từ chính cân bằng.

Phép thử thật là phía hướng về Mặt Trời, nơi bảng dữ kiện cho 590 tới $\qty{725}{K}$. Mô hình không có nhiệt dung của @sec:ebl-balance dự đoán được khoảng này. Tại điểm Mặt Trời ở thiên đỉnh, $T_\text{ss} = [S(1-\alpha)/\sigma]^{1/4}$, và quỹ đạo của Sao Thuỷ rất dẹt. Ở điểm gần nhất, cách Mặt Trời 0,3075 au, thông lượng là $\qty{1361}{W/m^2}/0{,}3075^2 = \qty{14390}{W/m^2}$, và $T_\text{ss} = \qty{697}{K}$. Ở điểm xa nhất, 0,4667 au, thông lượng là $\qty{6249}{W/m^2}$, và $T_\text{ss} = \qty{566}{K}$. Mô hình thấp hơn bảng dữ kiện khoảng $\qty{25}{K}$ ở cả hai đầu, còn độ rộng của khoảng thì gần như bằng nhau.

## Sao Hoả: khí quyển mỏng, khớp gần đúng

Sao Hoả có khí quyển, nhưng rất ít. Áp suất ở bề mặt của nó là $\qty{6.36}{mbar}$, chưa tới 1 phần trăm áp suất trên Trái Đất [@williams2025mars]. Một ngày của nó dài 24,7 giờ. Nhiệt độ phát xạ, $\qty{209.8}{K}$, thấp hơn khoảng $\qty{4}{K}$ so với trung bình của bề mặt, chừng $\qty{214}{K}$. Ngày thì ngắn, nhưng nhiệt độ dao động mạnh. Tại nơi tàu đổ bộ Viking 1 hạ cánh, bề mặt đi từ $\qty{184}{K}$ ban đêm lên $\qty{242}{K}$ ban ngày. Với khí quyển ít như vậy, Sao Hoả nằm sát cân bằng đơn giản.

## Sao Kim và Trái Đất: khí quyển thêm hơi ấm

Sao Kim có khí quyển ngược hẳn. Áp suất ở bề mặt của nó là 92 bar, và 96,5 phần trăm khí quyển là cacbon điôxit [@williams2024venus]. Bề mặt ở $\qty{737}{K}$, đủ nóng để chảy chì, cả ngày lẫn đêm. Như thế là cao hơn nhiệt độ phát xạ của nó $\qty{510}{K}$. Bề mặt Sao Kim còn nóng hơn phía hướng về Mặt Trời của Sao Thuỷ, dù Sao Kim nhận chưa tới một phần ba lượng ánh nắng của Sao Thuỷ.

Trái Đất nằm giữa hai trường hợp đó. Khí quyển của nó có áp suất khoảng 1 bar ở mặt đất, và nhiệt độ trung bình của bề mặt là $\qty{288}{K}$, tức $\qty{15}{°C}$ [@williams2024earth]. Như vậy là
$$ \qty{288}{K} - \qty{255.4}{K} = \qty{32.6}{K} $$
cao hơn nhiệt độ phát xạ. Với suất phản chiếu của bảng dữ kiện, 0,294, nhiệt độ phát xạ là $\qty{255.1}{K}$ và khoảng chênh là $\qty{32.9}{K}$. Tính cách nào thì khí quyển của Trái Đất cũng thêm khoảng $\qty{33}{K}$.

Quy luật của bảng khá rõ. Khoảng chênh tăng theo lượng khí quyển: khoảng $\qty{4}{K}$ với Sao Hoả, $\qty{33}{K}$ với Trái Đất và $\qty{510}{K}$ với Sao Kim. Điều quyết định không phải toàn bộ khí quyển mà là những chất khí trong đó hấp thụ hồng ngoại, và Chương 3 cho biết đó là những khí nào. Khí quyển hấp thụ hồng ngoại giúp mặt đất giữ nhiệt độ cao hơn đỉnh khí quyển, nơi hồng ngoại được phát ra vũ trụ. Đó là hiệu ứng nhà kính, và Chương 3 xây dựng nó từ các lớp khí quyển. Hình mở đầu của chương đã cho thấy dấu hiệu của nó. Mặt đất của Trái Đất phát lên $\qty{398.8}{W/m^2}$, nhiều hơn hẳn $\qty{240.5}{W/m^2}$ đi ra ở đỉnh khí quyển.

::: check chk:ebl-planets
1. Sao Hoả cách Mặt Trời $\qty{206.65e6}{km}$ ở điểm gần nhất và $\qty{249.26e6}{km}$ ở điểm xa nhất, còn Trái Đất cách trung bình $\qty{149.6e6}{km}$. Tìm thông lượng ở Sao Hoả tại cả hai điểm.
2. Giải thích trong một câu vì sao Sao Kim có nhiệt độ phát xạ thấp hơn Trái Đất.
3. Một hành tinh không có khí quyển, có suất phản chiếu 0,1 và nhận thông lượng $\qty{1361}{W/m^2}$. Tìm nhiệt độ phát xạ của nó, và cho biết nhiệt độ trung bình của bề mặt nhiều khả năng cao hơn hay thấp hơn giá trị đó.
4. Tìm khoảng chênh giữa nhiệt độ bề mặt và nhiệt độ phát xạ của Trái Đất khi dùng suất phản chiếu của bảng dữ kiện, 0,294.
:::
