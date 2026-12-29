---
title: "Thực hành: hai nhà máy điện theo từng giờ"
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/06-pwp-plant-lab.md
source_hash: "f8318015"
translator: agent
reviewed_by: ""
---

Cho tới đây, các nhà máy của chương này chạy ở điểm thiết kế, với tải ổn định và không khí ở một nhiệt độ chuẩn. Các nhà máy thật chạy theo nhu cầu của lưới điện. Mỗi ngày chúng chạy non tải hàng giờ liền, và ở Arizona không khí lên tới $\qty{45}{°C}$ vào mùa hè. Trong bài thực hành này, bạn lấy số liệu từng giờ của hai tổ máy thật, một tổ đốt than và một tổ chu trình hỗn hợp. Bạn tìm xem hiệu suất của chúng thay đổi thế nào theo tải và theo cái nóng của không khí.

::: lab lab:pwp-plants-hourly (Hai nhà máy điện theo từng giờ) {kind=data data=campd-arizona}
*Mục tiêu.* Tìm hiệu suất của một tổ máy than và một tổ máy chu trình hỗn hợp trong mỗi giờ của hai tuần. Tìm xem nó giảm thế nào khi non tải, và giải thích sự giảm đó bằng một đường thẳng qua nhiên liệu và công suất. Rồi tìm xem công suất và hiệu suất của chu trình hỗn hợp thay đổi thế nào theo nhiệt độ của không khí.

*Dụng cụ.* Một máy tính có bảng tính hoặc Python.

*Dữ liệu.* Mọi nhà máy điện lớn đốt nhiên liệu hóa thạch ở Hoa Kỳ đều báo cáo nhiên liệu và công suất của mình mỗi giờ cho Cơ quan Bảo vệ Môi trường (EPA), cơ quan này công bố chúng dưới tên Clean Air Markets Program Data [@epa2026campd]. Hai tệp trong `data/B2/campd-arizona/extract/` chứa đủ các giờ của hai tổ máy ở Arizona năm 2025:

- `springerville-1-2025.csv`, tổ máy 1 của Nhà máy điện Springerville, một tổ máy than khoảng $\qty{400}{MW}$, từ 30 tháng 7 đến 12 tháng 8, 336 giờ;
- `west-phoenix-cc5b-2025.csv`, tổ máy CC5B của Nhà máy điện West Phoenix, một tuabin khí của một khối chu trình hỗn hợp, từ 21 đến 27 tháng 1 và từ 6 đến 12 tháng 6, 329 giờ.

Mỗi dòng cho thời điểm bắt đầu của giờ theo giờ địa phương, công suất thô $P$ tính bằng MW và nhiệt của nhiên liệu đốt trong giờ đó, $H$, tính bằng GJ. Nhiệt này tính cả nước trong khói như đã ngưng tụ, tức là nhiệt trị cao của Mục 1. Với West Phoenix, cột cuối là nhiệt độ không khí ở sân bay Phoenix, cách khoảng $\qty{10}{km}$, lấy từ bản tin thường lệ của sân bay trong giờ đó [@iem2026asos]. Có một giờ không có bản tin.

*Phân tích.*

1. Trong một giờ, công suất $\qty{1}{MW}$ phát ra $\qty{1}{MW} \times \qty{3600}{s} = \qty{3.6}{GJ}$. Vậy hiệu suất của mỗi giờ là
$$ \eta = \frac{3{,}6\,P}{H} , $$ {#eq:pwp-lab-eta}
với $P$ tính bằng MW và $H$ tính bằng GJ. Tính nó cho mỗi giờ của cả hai tổ máy.
2. Vẽ công suất của mỗi tổ máy theo thời gian. Rồi vẽ $\eta$ theo $P$ cho cả hai tổ máy trên cùng một đồ thị.
3. Vẽ $H$ theo $P$ cho mỗi tổ máy. Khớp một đường thẳng,
$$ H = H_0 + b\,P , $$ {#eq:pwp-fuel-line}
bằng bình phương tối thiểu. Dùng mọi giờ của tổ máy than. Với West Phoenix, bỏ năm giờ dưới $\qty{150}{MW}$; phần kết quả nói vì sao. Ở đây $H_0$ tính bằng GJ và $b$ tính bằng GJ/(MW h).
4. Thay @eq:pwp-fuel-line vào @eq:pwp-lab-eta. Tìm hiệu suất mà đường thẳng cho ở nửa tải và ở tải đầy đủ, và so sánh với các chấm.
5. Với West Phoenix, giữ các giờ có $P$ ít nhất $\qty{250}{MW}$, khi tổ máy chạy gần mức cao nhất. Vẽ $P$ và $\eta$ theo nhiệt độ không khí, và khớp một đường thẳng cho mỗi đại lượng.

*Kết quả.* Theo thời gian, tổ máy than dao động mỗi ngày. Nó chạy thấp nhất vào buổi sáng, gần $\qty{170}{MW}$ từ 8:00 đến 10:00, và cao nhất vào buổi tối, gần $\qty{390}{MW}$ lúc 19:00, khi công suất của các nhà máy điện mặt trời trong vùng giảm xuống mà các gia đình vẫn chạy máy điều hòa. Chu trình hỗn hợp chạy gần mức cao nhất, khoảng $\qty{259}{MW}$, trong phần lớn các giờ. @fig:pwp-lab-load cho hiệu suất của mỗi giờ theo tải.

::: figure fig:pwp-lab-load {fig=b2-04-lab-load width=1}
Hiệu suất của mỗi giờ theo công suất thô, theo @eq:pwp-lab-eta. Bên trái: Springerville 1, một tổ máy than, 336 giờ từ 30 tháng 7 đến 12 tháng 8 năm 2025. Bên phải: West Phoenix CC5B, một tổ máy chu trình hỗn hợp, 329 giờ từ 21 đến 27 tháng 1 và từ 6 đến 12 tháng 6 năm 2025. Các đường cong suy ra từ các đường thẳng của @fig:pwp-lab-fuel. Các chấm rỗng là năm giờ của chu trình hỗn hợp dưới $\qty{150}{MW}$, bị bỏ ra khỏi đường thẳng của nó. Dữ liệu là các báo cáo từng giờ của các tổ máy [@epa2026campd].
:::

Hiệu suất của tổ máy than tăng từ khoảng 0,345 ở tải thấp nhất, gần $\qty{155}{MW}$, lên 0,38 gần tải đầy đủ. Hiệu suất của chu trình hỗn hợp tăng từ 0,45 gần $\qty{180}{MW}$ lên 0,465 gần mức cao nhất. Năm giờ của chu trình hỗn hợp nằm tách riêng, dưới $\qty{150}{MW}$ và ở 0,27 đến 0,38. Chúng không phải là những giờ non tải ổn định. Một giờ là giờ đầy đủ đầu tiên sau một lần dừng máy: tổ máy dừng vào khoảng 2:45 ngày 12 tháng 6, khởi động lại sau 8:00 và cho $\qty{131}{MW}$ từ 9:00. Bốn giờ kia là những lần tụt tải đột ngột. Ngày 21 tháng 1, tải giảm từ $\qty{234}{MW}$ xuống $\qty{105}{MW}$ rồi trở lại $\qty{224}{MW}$ trong vòng bốn giờ, và ngày 25 tháng 1 tải giảm trong một giờ từ $\qty{244}{MW}$ xuống $\qty{145}{MW}$.

@fig:pwp-lab-fuel cho thấy vì sao. Theo tải, nhiên liệu của mỗi giờ nằm gần một đường thẳng. Các đường khớp cho

| Tổ máy | $H_0$ (GJ) | $b$ (GJ/(MW h)) | $3{,}6/b$ | $\eta$ của đường thẳng ở nửa tải | $\eta$ của đường thẳng ở tải đầy đủ |
| --- | --- | --- | --- | --- | --- |
| Springerville 1, than | 212 | 8,90 | 0,405 | 0,361 | 0,382 |
| West Phoenix CC5B, chu trình hỗn hợp | 165 | 7,10 | 0,507 | 0,430 | 0,465 |

: Các đường thẳng @eq:pwp-fuel-line qua nhiên liệu và tải của hai tổ máy: cả 336 giờ của tổ máy than, và 324 giờ của chu trình hỗn hợp ở $\qty{150}{MW}$ trở lên. Tải đầy đủ được lấy là $\qty{397}{MW}$ cho tổ máy than và $\qty{259}{MW}$ cho chu trình hỗn hợp, các mức tải mà 2 phần trăm số giờ vượt quá. {#tbl:pwp-lab-fits}

::: figure fig:pwp-lab-fuel {fig=b2-04-lab-fuel width=1}
Nhiệt của nhiên liệu đốt trong mỗi giờ theo công suất thô, cho hai tổ máy của @fig:pwp-lab-load. Các đường thẳng là các đường khớp của @tbl:pwp-lab-fits, vẽ nét đứt ở dưới các mức tải có trong dữ liệu. Nơi một đường thẳng gặp tải bằng không, nó cho lượng nhiên liệu giữ tổ máy nóng và quay, $H_0$. Các chấm rỗng là năm giờ của chu trình hỗn hợp bị bỏ ra khỏi đường thẳng của nó.
:::

Đường thẳng không đi qua gốc. Ngay cả khi không tải, một tổ máy vẫn phải giữ lò hơi nóng, quay các cỗ máy thắng ma sát và chạy các máy bơm và quạt. Việc đó tốn lượng nhiên liệu $H_0$ mỗi giờ, $\qty{212}{GJ}$ hay $\qty{59}{MW}$ nhiên liệu với tổ máy than. Mỗi megaoát giờ thêm vào tốn thêm $b$. Vậy hiệu suất là
$$ \eta = \frac{3{,}6\,P}{H_0 + b\,P} , $$
tăng theo tải và tiến về $3{,}6/b$. Ở nửa tải, phần cố định chiếm một phần lớn hơn của nhiên liệu, và hiệu suất thấp hơn. Với tổ máy than, đường thẳng cho $3{,}6 \times 397/(212 + 8{,}90 \times 397) = 0{,}382$ ở tải đầy đủ. Ở nửa tải nó cho $3{,}6 \times 198{,}5/(212 + 8{,}90 \times 198{,}5) = 0{,}361$. Phần cố định của chu trình hỗn hợp chiếm một phần lớn hơn trong nhiên liệu của nó, 8 phần trăm ở tải đầy đủ so với 6 phần trăm của tổ máy than, nên nó mất nhiều hơn: đường thẳng của nó giảm từ 0,465 ở tải đầy đủ xuống 0,430 ở nửa tải. Nửa tải của nó, $\qty{130}{MW}$, nằm dưới giờ ổn định thấp nhất, $\qty{161}{MW}$, nên 0,430 là giá trị mà đường thẳng cho ở đó, chứ không phải giá trị đã quan sát được.

Năm giờ bị bỏ ra nằm trên đường thẳng của các giờ khác từ $\qty{130}{GJ}$ đến $\qty{480}{GJ}$. Nếu đưa chúng vào, đường thẳng của chu trình hỗn hợp trở thành $H_0 = \qty{277}{GJ}$ và $b = \qty{6.64}{GJ/(MW h)}$. Khi đó năm giờ trong 329 giờ nâng $H_0$ lên thêm hai phần ba, và hiệu suất mà đường thẳng cho ở nửa tải giảm xuống 0,410. Một vài giờ nằm xa đường thẳng có thể kéo một đường khớp bình phương tối thiểu đi rất xa.

@fig:pwp-lab-temp cho 131 giờ của West Phoenix ở $\qty{250}{MW}$ trở lên. Các đường khớp cho
$$ P = \qty{259.2}{MW} - \qty{0.200}{MW/K} \times T , \qquad \eta = 0{,}4672 - \qty{1.6e-4}{K^{-1}} \times T , $$
với $T$ là nhiệt độ không khí tính bằng °C. Trong các giờ được giữ, công suất giảm $\qty{0.200}{MW}$ cho mỗi kelvin của không khí, tức là $\qty{7}{MW}$ hay 3 phần trăm từ $\qty{5}{°C}$ đến $\qty{40}{°C}$. Hiệu suất chỉ giảm từ 0,466 xuống 0,461. Giờ cao nhất của mỗi ngày trung bình là $\qty{259}{MW}$ vào tháng 1 và $\qty{255}{MW}$ vào tháng 6.

::: figure fig:pwp-lab-temp {fig=b2-04-lab-temp width=0.9}
Công suất thô (trên) và hiệu suất (dưới) của West Phoenix CC5B theo nhiệt độ không khí ở sân bay Phoenix, cho 131 giờ ở $\qty{250}{MW}$ trở lên. Các chấm lạnh là của tháng 1 và các chấm nóng là của tháng 6 năm 2025. Các đường thẳng là các đường khớp trong bài. Dữ liệu là các báo cáo của tổ máy [@epa2026campd] và của sân bay [@iem2026asos].
:::

*Mô hình.* Một tuabin khí hút một thể tích không khí cố định mỗi giây. Không khí nóng loãng hơn, nên khối lượng đi qua nhỏ hơn, và cỗ máy cho ít công hơn. Không khí nóng cũng rời máy nén nóng hơn, nên với cùng nhiệt độ cao nhất, buồng đốt thêm vào ít nhiệt hơn. Mục 3 đã chỉ ra rằng khi đó máy nén lấy một phần lớn hơn của công tuabin. Chu trình hơi nước cũng mất, vì bình ngưng của nó chạy ấm hơn vào ngày nóng.

Nếu chỉ có khối lượng riêng đáng kể, khối lượng không khí sẽ giảm 13 phần trăm từ $\qty{5}{°C}$ đến $\qty{46}{°C}$, theo tỉ số $278{,}15/319{,}15$, và công giảm theo. Đường khớp chỉ cho 3 phần trăm. Ba điều có thể che phần mất ấy. Vào những ngày mát, công suất bị giữ ở một mức trần gần $\qty{259}{MW}$, do các cỗ máy hay do người vận hành đặt ra, nên tổ máy không cho thấy nó còn có thể cho thêm bao nhiêu. Ngưỡng cắt ở $\qty{250}{MW}$ chỉ giữ những giờ nóng mà tổ máy vẫn đạt $\qty{250}{MW}$, và bỏ đi những giờ nó không đạt được: đường khớp cho đúng $\qty{250.0}{MW}$ ở $\qty{46}{°C}$. Cuối cùng, nhiều tuabin khí ở những nơi nóng làm mát không khí ở cửa vào bằng cách phun nước, và các báo cáo không nói tổ máy này có làm vậy hay không. Vậy đường thẳng mô tả các giờ được giữ, chứ không phải bản thân cỗ máy.

So sánh các tổ máy ở tải đầy đủ với các giới hạn. Tổ máy than đạt 0,38 và chu trình hỗn hợp đạt 0,47 theo nhiệt trị cao. Khí đường ống chủ yếu là metan. Từ các entanpi tạo thành, nhiệt trị cao của nó bằng 1,11 lần nhiệt trị thấp [@chase1998]. Vậy theo nhiệt trị thấp, chu trình hỗn hợp đạt $0{,}465 \times 1{,}11 = 0{,}52$, thấp hơn nhiều so với 0,61 của nhà máy trong @ex:pwp-combined. Cả hai đều là số thô: các máy bơm và quạt của nhà máy lấy thêm vài phần trăm. Cả hai tổ máy đều nằm xa dưới các giới hạn Carnot của Mục 1 và Mục 4.

Các báo cáo có sai số riêng của chúng. Với tổ máy khí, nhiệt của nhiên liệu lấy từ một lưu lượng kế trên đường khí. Với tổ máy than, nó lấy từ lưu lượng và lượng cacbon điôxit của khói, đo trong ống khói. Công suất được đo ở máy phát. Một tổ máy thay đổi tải trong một giờ thì tích lại hoặc nhả ra nhiệt trong lò hơi, nên một giờ đơn lẻ có thể nằm trên hoặc dưới đường thẳng. Sáng ngày 6 tháng 8, tổ máy than tăng từ $\qty{153}{MW}$ lúc 9:00 lên $\qty{405}{MW}$ lúc 13:00. Giờ lúc 10:00 của nó nằm trên đường thẳng $\qty{270}{GJ}$, ở 0,31, và giờ lúc 13:00 nằm dưới đường thẳng $\qty{510}{GJ}$, ở 0,44, cao nhất trong hai tuần của nó.

*Câu hỏi.* Tìm $H_0$ và $b$ cho cả hai tổ máy, và so sánh chúng với @tbl:pwp-lab-fits. Tìm xem tổ máy than đã chạy dưới nửa tải bao nhiêu giờ, và lượng nhiên liệu nó lẽ ra tiết kiệm được nếu làm ra cùng lượng điện ở tải đầy đủ. Khớp lại $P$ theo $T$ với mọi giờ trên $\qty{245}{MW}$, và giải thích vì sao độ dốc thay đổi. Tìm hiệu suất của chu trình hỗn hợp ở $\qty{45}{°C}$ từ đường khớp, và nói vì sao đường thẳng có thể không còn đúng ở đó.
:::

Bài thực hành cho hai con số mà các bài tập dùng tới. Tổ máy than cần $\qty{212}{GJ}$ nhiên liệu mỗi giờ cộng thêm $\qty{8.90}{GJ}$ cho mỗi megaoát giờ. Trong các giờ được giữ, công suất của chu trình hỗn hợp giảm $\qty{0.200}{MW}$ cho mỗi kelvin của không khí.
