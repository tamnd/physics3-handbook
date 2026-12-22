---
title: "Thực hành: một xung tại một chỗ nối"
source: content/M2-oscillations-and-waves/07-travelling-waves/06-trw-rope-join.md
source_hash: "fa7800fd"
translator: agent:m1ch10
reviewed_by: ""
---

Chỉ cần hai sợi dây, một túi nước và một chiếc điện thoại là đủ để kiểm tra @eq:trw-coefficients ở nhà. Bạn nối một sợi dây nhẹ với một sợi dây nặng, kéo cả hai bằng một lực căng, và gửi một xung dọc theo một trong hai sợi. Một điện thoại quay xung tại chỗ nối bằng [video chậm]{.idx key="video quay chậm"}. Từ video bạn đọc độ cao của xung tới, xung phản xạ và xung truyền qua, và từ chúng tìm $\mathcal{R}$ và $\mathcal{T}$. Một [cân nhà bếp]{.idx} cho mật độ khối lượng dài của mỗi sợi dây, và từ đó cho giá trị dự đoán. @fig:trw-lab-setup cho thấy cách bố trí. Các bảng và các đồ thị của mục này cho thấy số đọc mô phỏng, không phải một phép đo.

::: figure fig:trw-lab-setup {fig=m2-07-lab-setup width=1}
(a) Cách bố trí, đúng tỉ lệ trừ điện thoại và cán chổi. Một sợi dây nhẹ chạy từ một tay nắm cửa tới một chỗ nối với một sợi dây nặng, sợi này vắt qua một cán chổi đặt trên lưng hai cái ghế và treo một túi nước. Hai dải băng dính trên sàn đánh dấu $M_1$ và $M_2$, và một thước mét dựng đứng phía sau chỗ nối. (b) Hai sợi dây gần chỗ nối trong ba khung hình của video một xung đi từ sợi dây nhẹ.
:::

## Ba phép kiểm tra

Ở cùng một lực căng, $Z = \sqrt{F_\mathrm{T}\mu}$ cho $Z_2/Z_1 = \sqrt{\mu_2/\mu_1}$. Lực căng triệt tiêu, nên bạn không cần đo nó. Khi đó cân nhà bếp và @eq:trw-coefficients dự đoán $\mathcal{R}$ và $\mathcal{T}$ cho mỗi chỗ nối, và bài thực hành so sánh video với chúng theo ba cách.

Phép kiểm tra thứ nhất là dấu và độ lớn của mỗi hệ số. Một xung đi từ sợi dây nhẹ quay lại lộn ngược, và một xung đi từ sợi dây nặng quay lại hướng lên. Xung truyền qua luôn hướng lên, và nó cao hơn xung tới khi nó đi vào sợi dây nhẹ.

Phép kiểm tra thứ hai dùng điều kiện thứ nhất tại chỗ nối, $1 + \mathcal{R} = \mathcal{T}$, nên $\mathcal{T} - \mathcal{R} = 1$ với mọi chỗ nối. Một sợi dây thật mất một ít năng lượng do [ma sát bên trong nó]{.idx key="dây thừng!mất mát trong"} và do không khí, nên một xung thấp dần khi nó chuyển động. Bạn không đọc các xung tại chỗ nối, mà tại hai dấu trên sàn, $M_1$ và $M_2$, mỗi dấu cách chỗ nối \qty{0.80}{m}. Khi bạn đọc chúng, xung phản xạ và xung truyền qua mỗi xung đã đi xa hơn xung tới \qty{1.60}{m}. Nếu sợi dây làm mỗi độ cao nhỏ đi cùng một thừa số trên quãng đường này, thì $\mathcal{T} - \mathcal{R}$ đo được chính là thừa số đó.

Phép kiểm tra thứ ba không phụ thuộc vào sự mất mát. Chia $\mathcal{R}$ cho $\mathcal{T}$:
$$ \frac{\mathcal{R}}{\mathcal{T}} = \frac{Z_1 - Z_2}{2Z_1} , \qquad\text{so}\qquad \frac{Z_2}{Z_1} = 1 - 2\,\frac{\mathcal{R}}{\mathcal{T}} . $$ {#eq:trw-lab-ratio}
Một sự mất mát làm cả hai xung nhỏ đi cùng một thừa số không làm thay đổi tỉ số. Vậy riêng video cũng cho $Z_2/Z_1$, và bạn có thể so sánh nó với cân nhà bếp.

Có hai điểm cần cẩn thận trong cách bố trí. Điểm thứ nhất là chỗ nối. Một nút nặng là một vật nhỏ có khối lượng trên dây, và một vật như vậy phản xạ một xung ngắn ngay cả giữa hai sợi dây như nhau (@exr:trw-bead). Hãy nối các đầu dây bằng một vòng ngắn của sợi chỉ chắc, không phải bằng một nút của chính các sợi dây. Một vòng chỉ thêm vào khoảng \qty{0.1}{g}. Điểm thứ hai là chiều dài của xung. Tại dấu $M_1$, xung tới phải đi qua hết trước khi xung phản xạ quay lại, nên xung phải ngắn hơn \qty{1.60}{m}. Một cú đánh mạnh bằng cạnh bàn tay cho một xung kéo dài khoảng \qty{20}{ms}. Trên sợi dây nhanh nhất của lần đo dưới đây, ở \qty{44.7}{m/s}, nó dài khoảng \qty{0.9}{m}.

Ở 240 khung hình mỗi giây, xung trên sợi dây nhanh nhất đi \qty{0.19}{m} từ khung này sang khung sau. Đỉnh của nó hiếm khi nằm đúng trên một dấu. Hãy đọc độ cao của đỉnh trong khung mà đỉnh gần dấu nhất. Chương trình [Tracker]{.idx} đặt tỉ lệ từ thước mét và cho độ cao của một điểm mà bạn nhấp chuột vào, tới khoảng \qty{1}{mm}.

::: lab lab:trw-rope-join (Một xung tại chỗ nối của hai sợi dây) {kind=home kit=phone}
*Mục tiêu.* Đo hệ số phản xạ và hệ số truyền qua tại chỗ nối của hai sợi dây, từ mỗi phía. So sánh chúng với @eq:trw-coefficients và các mật độ khối lượng dài từ một cân nhà bếp, và tìm sự mất mát của sợi dây giữa hai dấu.

*Dụng cụ.* Ba sợi dây, mỗi sợi dài \qty{3}{m}: một sợi dây nhẹ khoảng \qty{20}{g/m}, một sợi dây phơi dày hơn khoảng \qty{80}{g/m}, và một sợi dây mảnh khoảng \qty{10}{g/m}. Chỉ mảnh và chắc. Một cái túi chắc chứa được \qty{2}{L} nước. Một cái chổi, hai cái ghế và một cánh cửa có tay nắm. Một cân nhà bếp, một thước dây và một thước mét. Một điện thoại quay được video chậm 240 khung hình mỗi giây, một chồng sách, và chương trình miễn phí Tracker trên một máy tính.

*Các bước.*

1. Cân mỗi sợi dây trên cân nhà bếp và đo chiều dài của nó. Khối lượng của nó chia cho chiều dài của nó là $\mu$.
2. Nối đầu của sợi dây nhẹ với đầu của sợi dây phơi bằng một vòng chỉ ngắn. Buộc đầu tự do của sợi dây nhẹ vào tay nắm cửa. Đặt cán chổi ngang trên lưng hai cái ghế, cách cửa khoảng \qty{5.5}{m}, ở độ cao của tay nắm. Vắt sợi dây phơi qua nó và buộc túi vào đầu dây.
3. Đổ \qty{2}{L} nước vào túi. Khi đó lực căng vào khoảng \qty{20}{N}, nhưng bạn không cần giá trị của nó.
4. Dán hai dải băng dính trên sàn dưới các sợi dây, $M_1$ và $M_2$, mỗi dải cách chỗ nối \qty{0.80}{m}. Dán thước mét đứng thẳng vào một cái ghế sát phía sau chỗ nối.
5. Đặt điện thoại trên chồng sách, cách các sợi dây khoảng \qty{2.5}{m} về một bên, sao cho $M_1$, $M_2$ và thước mét nằm trong khung hình. Bắt đầu quay một video chậm.
6. Đánh mạnh vào sợi dây nhẹ bằng cạnh bàn tay, cách cửa khoảng \qty{1}{m}. Gửi năm xung, cách nhau vài giây.
7. Đánh vào sợi dây phơi theo cách như vậy, cách cán chổi khoảng \qty{1}{m}, và gửi thêm năm xung.
8. Thay sợi dây nhẹ bằng sợi dây mảnh, và lặp lại các bước 5 đến 7.
9. Cuối cùng, nối hai đoạn như nhau của một sợi dây và gửi vài xung. Xung phản xạ từ chỗ nối này phải nhỏ hơn \qty{1}{mm}.
10. Mở video trong Tracker. Đặt tỉ lệ bằng thước mét. Với mỗi xung, tìm khung hình mà đỉnh của mỗi xung gần dấu của nó nhất, và đọc độ cao của nó phía trên hoặc phía dưới sợi dây khi đứng yên. Xung tới và xung phản xạ được đọc tại dấu ở phía cú đánh, và xung truyền qua được đọc tại dấu kia.

::: safety
Buộc sợi dây vào tay nắm cửa thật chắc, và kiểm tra rằng cán chổi giữ được túi trước khi bạn buông tay. Không để chân dưới túi, và không để mặt nằm trên đường thẳng của các sợi dây.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong bảng của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ @eq:trw-coefficients, với một sự mất mát 4 phần trăm của độ cao trên \qty{1.60}{m} dây và một sai số ngẫu nhiên khoảng \qty{0.4}{mm} trong mỗi độ cao trung bình. Hãy tự đo và dùng số liệu của chính bạn.

Trong lần đo mô phỏng, cân nhà bếp cho \qty{0.0200}{kg/m} với sợi dây nhẹ, \qty{0.0800}{kg/m} với sợi dây phơi và \qty{0.0100}{kg/m} với sợi dây mảnh. Bảng cho, với mỗi chỗ nối và mỗi phía, tỉ số $Z_2/Z_1 = \sqrt{\mu_2/\mu_1}$ từ cân, và độ cao trung bình của năm xung: $h_\mathrm{i}$ của xung tới, $h_\mathrm{r}$ của xung phản xạ và $h_\mathrm{t}$ của xung truyền qua. Một độ cao phía dưới sợi dây khi đứng yên là âm. Các hệ số đo được là $\mathcal{R} = h_\mathrm{r}/h_\mathrm{i}$ và $\mathcal{T} = h_\mathrm{t}/h_\mathrm{i}$. Hai cột cuối cho giá trị dự đoán của @eq:trw-coefficients.

| xung đi từ, vào | $Z_2/Z_1$ | $h_\mathrm{i}$ (mm) | $h_\mathrm{r}$ (mm) | $h_\mathrm{t}$ (mm) | $\mathcal{R}$ | $\mathcal{T}$ | $\mathcal{R}$ dự đoán | $\mathcal{T}$ dự đoán |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dây nhẹ, dây phơi | 2,00 | 42,4 | -13,2 | 27,3 | -0,31 | 0,64 | -0,33 | 0,67 |
| dây phơi, dây nhẹ | 0,50 | 37,6 | 12,0 | 48,2 | 0,32 | 1,28 | 0,33 | 1,33 |
| dây mảnh, dây phơi | 2,83 | 45,2 | -20,9 | 22,9 | -0,46 | 0,51 | -0,48 | 0,52 |
| dây phơi, dây mảnh | 0,35 | 36,3 | 16,6 | 51,3 | 0,46 | 1,41 | 0,48 | 1,48 |

Ở hàng thứ nhất, $Z_2/Z_1 = \sqrt{0{,}0800/0{,}0200} = 2{,}00$, nên $\mathcal{R} = (1 - 2)/(1 + 2) = -0{,}33$ và $\mathcal{T} = 2/3 = 0{,}67$. Video cho $\mathcal{R} = -13{,}2/42{,}4 = -0{,}31$ và $\mathcal{T} = 27{,}3/42{,}4 = 0{,}64$. Một sai số ngẫu nhiên \qty{0.4}{mm} trong mỗi độ cao cho một sai số khoảng 0,01 trong mỗi hệ số. @fig:trw-lab-fit (a) cho thấy bốn cặp giá trị so với các đường cong của @eq:trw-coefficients.

::: figure fig:trw-lab-fit {fig=m2-07-lab-fit width=1}
Số đọc mô phỏng của bài thực hành, không phải một phép đo. (a) Hệ số phản xạ và hệ số truyền qua đo được của bốn lần đo, theo tỉ số các trở kháng từ cân nhà bếp, cùng các đường cong của @eq:trw-coefficients. (b) Hiệu $\mathcal{T} - \mathcal{R}$ của mỗi lần đo. Tại chỗ nối nó bằng 1, và đường nét đứt là giá trị trung bình của bốn lần đo.
:::

Phép kiểm tra thứ nhất đạt. Mỗi dấu khớp với dự đoán, và mỗi xung truyền qua vào một sợi dây nhẹ hơn đều cao hơn xung tới. Nhưng mỗi giá trị đo được nhỏ hơn dự đoán về độ lớn từ 2 đến 5 phần trăm, và điều này lớn hơn sai số ngẫu nhiên. Phép kiểm tra thứ hai cho thấy vì sao. $\mathcal{T} - \mathcal{R}$ bằng $0{,}64 + 0{,}31 = 0{,}95$ ở hàng thứ nhất, và bằng 0,96, 0,97 và 0,95 ở các hàng khác (@fig:trw-lab-fit (b)). Giá trị trung bình là 0,96, không phải 1: trên \qty{1.60}{m} các sợi dây làm độ cao của một xung nhỏ đi khoảng 4 phần trăm. Hãy chia mỗi hệ số đo được cho 0,96. Hàng thứ nhất cho $-0{,}31/0{,}96 = -0{,}32$, và bốn giá trị của $\mathcal{R}$ trở thành $-0{,}32$, $0{,}33$, $-0{,}48$ và $0{,}48$. Mỗi giá trị nằm trong khoảng 0,01 quanh dự đoán.

Phép kiểm tra thứ ba không cần hiệu chỉnh. Theo @eq:trw-lab-ratio, hàng thứ nhất cho $Z_2/Z_1 = 1 - 2 \times (-0{,}31)/0{,}64 = 1{,}97$, và các hàng khác cho 0,50, 2,80 và 0,35. Cân nhà bếp cho 2,00, 0,50, 2,83 và 0,35. Bình phương của giá trị thứ nhất, 3,88, là tỉ số các mật độ khối lượng dài mà video cho, so với 4,00 từ cân.

Năng lượng cũng cho thấy sự mất mát. Với các hệ số đo được, $\mathcal{R}^2 + (Z_2/Z_1)\,\mathcal{T}^2$ bằng $0{,}31^2 + 2{,}00 \times 0{,}64^2 = 0{,}92$ ở hàng thứ nhất, và bằng 0,92, 0,95 và 0,91 ở các hàng khác, không phải 1 như trong @eq:trw-energy. Năng lượng của một xung tỉ lệ với bình phương độ cao của nó, và $0{,}96^2 = 0{,}92$. Vậy chỗ nối giữ năng lượng, và phần năng lượng thiếu đã đi vào các sợi dây giữa hai dấu.

## Độ bất định

Sai số ngẫu nhiên của mỗi hệ số khoảng 0,01, và thừa số mất mát trung bình 0,96 có sai số ngẫu nhiên khoảng 0,005. Hai [sai số hệ thống]{.idx} có thể làm lệch các kết quả. Sự mất mát có thể không như nhau trên hai sợi dây. So với khối lượng của nó, một sợi dây mảnh cọ xát với không khí nhiều hơn một sợi dây phơi, nên một xung trên nó có thể mất nhiều hơn. Để kiểm tra điều này, hãy đọc độ cao của một xung tại hai điểm trên một sợi dây, cách nhau \qty{1.6}{m}, trước khi nó tới chỗ nối. Sai số thứ hai là khối lượng của chỗ nối. Theo @exr:trw-bead, một khối lượng $m$ tại chỗ nối phản xạ một phần khoảng $m/(2Z\tau)$ của một xung tăng lên trong thời gian $\tau$. Một xung \qty{20}{ms} tăng lên trong khoảng \qty{10}{ms}. Với một vòng chỉ \qty{0.1}{g} trên sợi dây nhẹ, phần đó nhỏ hơn một phần trăm. Một nút của chính các sợi dây có thể có khối lượng vài gam, và nó phản xạ 20 phần trăm hoặc hơn. Bước 9 kiểm tra chỗ nối.

::: check chk:trw-rope-join
1. Ở những lần đo nào xung phản xạ lộn ngược, và vì sao?
2. Vì sao tỉ số $\mathcal{R}/\mathcal{T}$ không phụ thuộc vào sự mất mát của sợi dây giữa hai dấu?
3. Ở hàng thứ hai, tìm phần năng lượng mà xung truyền qua mang đi, với $\mathcal{T}$ dự đoán và với $\mathcal{T}$ đo được. Vì sao hai giá trị khác nhau?
:::
