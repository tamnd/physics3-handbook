---
title: "Thực hành: kích thước của Mặt Trời qua một lỗ kim"
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/05-oom-pinhole-lab.md
source_hash: "ec06a806"
translator: agent:f1
reviewed_by: ""
---

Mặt Trời có bề ngang $10^{9}$ m, trên nấc của thang độ dài nằm giữa Trái Đất và quỹ đạo của Trái Đất. Bài thực hành này tìm nấc đó bằng một cái kim, một mảnh giấy nhôm và một cây thước. Một lỗ nhỏ tạo ra một ảnh của Mặt Trời trên một tấm bìa. Ảnh có bề ngang vài milimét, và kích thước của nó cho góc trông của Mặt Trời trên bầu trời. Cùng với khoảng cách đến Mặt Trời, góc đó cho đường kính.

## Các tam giác đồng dạng

Một tia sáng từ mép trên của Mặt Trời đi qua lỗ kim và rơi xuống đáy của ảnh. Một tia từ mép dưới rơi lên đỉnh của ảnh (@fig:oom-lab-setup). Hai tia cắt nhau tại lỗ kim, nên chúng tạo thành hai tam giác đồng dạng. Một tam giác có đáy là đường kính $D$ của Mặt Trời và chiều cao là khoảng cách $r$ đến Mặt Trời. Tam giác kia có đáy là đường kính $d$ của ảnh và chiều cao là khoảng cách $L$ từ lỗ kim đến tấm bìa. Vậy
$$ \frac{d}{L} = \frac{D}{r} = \theta , $$ {#eq:oom-pinhole}
trong đó $\theta$ là góc trông của Mặt Trời tính bằng radian. Quy tắc này cần một góc nhỏ và một lỗ nhỏ hơn ảnh nhiều.

::: figure fig:oom-lab-setup {fig=f1-02-lab-setup width=1 interactive=oom-pinhole}
Bộ dụng cụ của @lab:oom-pinhole-sun. (a) Một lỗ kim trên giấy nhôm che một lỗ trên một tấm bìa. Các tia từ hai mép của Mặt Trời cắt nhau tại lỗ kim và tạo ra ảnh có đường kính $d$ trên một tấm bìa thứ hai ở khoảng cách $L$. Hai tam giác tô màu là đồng dạng; các góc không theo tỉ lệ. (b) Người quan sát đứng quay lưng về phía Mặt Trời và chỉ nhìn vào ảnh trên tấm bìa.
:::

::: example ex:oom-sun-diameter (Đường kính của Mặt Trời từ ảnh của nó)
Một ảnh của Mặt Trời có bề ngang $d = \qty{9.3}{mm}$ trên một tấm bìa đặt cách lỗ kim $L = \qty{1.00}{m}$. Hãy tìm đường kính của Mặt Trời.

*Góc.* Theo @eq:oom-pinhole, góc là $\theta = d/L = 0.0093$ rad.

*Đường kính.* Khoảng cách đến Mặt Trời là $r = \const{au}$. Vậy
$$ D = \frac{d}{L} r = \qty{1.39e9}{m} . $$
*Kiểm tra.* Bậc độ lớn là $10^{9}$ m. Đường kính của Mặt Trời gấp 109 lần đường kính của Trái Đất [@williams2024sun], và $109 \times 1.276 \times 10^{7}$ m là $1.39 \times 10^{9}$ m.
:::

Một lỗ kim thật có một kích thước $p$, nên ảnh của một điểm là một đĩa có đường kính khoảng $p$. Khi đó ảnh của Mặt Trời là $d = \theta L + p$. Một số đọc ở một khoảng cách không thể tách $\theta$ khỏi $p$. Các số đọc ở nhiều khoảng cách thì làm được. Trên một đồ thị của $d$ theo $L$, hệ số góc là $\theta$ và tung độ gốc là $p$. Đó là kế hoạch của bài thực hành.

::: lab lab:oom-pinhole-sun (Kích thước của Mặt Trời qua một lỗ kim) {kind=home kit=kitchen}
*Mục tiêu.* Đo góc trông của Mặt Trời từ ảnh của nó qua một lỗ kim ở bốn khoảng cách, và tìm đường kính của Mặt Trời. Đo bề dày của một tờ giấy từ một chồng giấy.

*Dụng cụ.* Hai tấm bìa. Một mảnh giấy nhôm hình vuông cạnh 5 cm. Một cái kim. Băng dính. Một cây thước 1 m hoặc một thước dây, và một cây thước 30 cm có vạch milimét. 100 tờ giấy in cùng một loại.

*Các bước.*

1. Cắt một lỗ vuông cạnh 2 cm ở giữa một tấm bìa. Dán giấy nhôm lên trên lỗ, và dùng đầu kim tạo một lỗ tròn trên giấy nhôm. Giữ lỗ nhỏ, gần 1 mm.
2. Vào một ngày nắng, đứng quay lưng về phía Mặt Trời. Cầm tấm bìa có giấy nhôm sao cho bóng của nó rơi lên tấm bìa thứ hai, đặt trên mặt đất hoặc trên một cái hộp.
3. Tìm đĩa sáng của ảnh trong bóng. Giữ hai tấm bìa ở $L = 0.50$ m, đo bằng thước dây từ giấy nhôm đến tấm bìa thứ hai.
4. Đánh dấu hai mép của ảnh bằng bút chì qua chỗ rộng nhất của nó. Đo khoảng cách giữa hai dấu bằng thước 30 cm, chính xác đến 0,5 mm. Làm ba lần, và lấy giá trị trung bình.
5. Làm bước 4 ở $L = 1.00$, 1,50 và 2,00 m. Một người thứ hai giúp ở các khoảng cách lớn hơn.
6. Vẽ đồ thị của $d$ theo $L$, vẽ đường thẳng khớp nhất, và tìm hệ số góc $\theta$ và tung độ gốc $p$ của nó.
7. Đo bề dày của chồng 100 tờ giấy bằng thước 30 cm, khi chồng giấy được ép phẳng dưới một cuốn sách. Chia cho 100.

::: safety
Không bao giờ nhìn vào Mặt Trời. Không nhìn qua lỗ kim, và không nhìn qua bất kì thấu kính, ống nhòm hay camera điện thoại nào. Chỉ nhìn vào ảnh trên tấm bìa, và đứng quay lưng về phía Mặt Trời. Kim thì nhọn: hãy đâm kim vào giấy nhôm đặt trên một tấm ván, và cất kim đi sau khi dùng.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải số đo. Hãy dùng các số đọc của chính bạn.

| $L$ (m) | $d$ (mm) | $d/L$ (mm/m) |
| --- | --- | --- |
| 0,50 | 5,5 | 11,0 |
| 1,00 | 10,0 | 10,0 |
| 1,50 | 15,0 | 10,0 |
| 2,00 | 19,0 | 9,5 |

Tỉ số $d/L$ giảm khi $L$ tăng. Đó là dấu hiệu của kích thước lỗ kim, vốn cộng thêm cùng một $p$ ở mỗi khoảng cách. Đường thẳng khớp với bốn điểm theo phương pháp bình phương tối thiểu (@fig:oom-lab-readings) cho hệ số góc $\theta = 9.10 \pm 0.26$ mm/m và tung độ gốc $p = 1.0 \pm 0.4$ mm. Tung độ gốc bằng kích thước của một lỗ tạo bằng kim, đúng như mong đợi. Các độ bất định đến từ độ tản của bốn điểm quanh đường thẳng.

::: figure fig:oom-lab-readings {fig=f1-02-lab-readings width=0.8}
Các số đọc mô phỏng của @lab:oom-pinhole-sun: đường kính $d$ của ảnh Mặt Trời theo khoảng cách $L$ từ lỗ kim đến tấm bìa. Các chấm là bốn số đọc, và đường thẳng là đường khớp theo phương pháp bình phương tối thiểu, với hệ số góc 9,10 mm/m và tung độ gốc 1,0 mm. Đường nét đứt qua gốc có hệ số góc bằng góc trông thật của Mặt Trời, 9,30 mm/m. Các số đọc là mô phỏng.
:::

Hệ số góc là góc trông: $\theta = 9.10 \times 10^{-3}$ rad. Với $r = 1.496 \times 10^{11}$ m, đường kính của Mặt Trời là
$$ D = \theta r = (1.361 \pm 0.040) \times 10^{9} \ \mathrm{m} . $$
Đường kính thật là $2 R_\odot = 1.391 \times 10^{9}$ m. Kết quả bằng 0,978 lần giá trị đó, và chênh lệch nhỏ hơn một độ bất định. Hệ số góc và tung độ gốc của một đường khớp có sai số tương quan, ở đây với hệ số tương quan $-0.91$. Đường kính chỉ dùng hệ số góc, nên nó không cần số hạng hiệp phương sai. Một giá trị của $d$ dự đoán ở một khoảng cách từ cả hai đại lượng thì sẽ cần số hạng đó.

Tỉ số đơn lẻ ở 1,00 m, 10,0 mm/m, cho $1.50 \times 10^{9}$ m, lớn quá 8 %. Đường khớp loại bỏ sai số của lỗ kim. Đó là lí do bài thực hành dùng bốn khoảng cách.

*Tờ giấy.* Chồng 100 tờ dày 10,4 mm (mô phỏng), nên một tờ dày 0,104 mm, tức là $1.04 \times 10^{-4}$ m. Một ram 500 tờ giấy văn phòng dày gần 50 mm, tức là 0,10 mm mỗi tờ, nên số đọc phù hợp. Cùng mẹo đó đo được mọi vật mỏng mà bạn có thể xếp chồng hay đếm. Ví dụ là một đồng xu, một sợi tóc quấn quanh một cây bút chì, hay các hạt gạo xếp thành một hàng.

*Bài thực hành cho thấy gì.* Một cái kim và một cây thước đạt tới nấc $10^{9}$ m với sai lệch trong khoảng 3 %. Phương pháp có hai phần sẽ lặp lại trong tập sách này. Các tam giác đồng dạng biến một độ dài mà bạn không với tới thành một tỉ số mà bạn đo được. Một đường khớp ở nhiều khoảng cách tách đại lượng mà bạn cần khỏi một sai số không đổi của bộ dụng cụ.
