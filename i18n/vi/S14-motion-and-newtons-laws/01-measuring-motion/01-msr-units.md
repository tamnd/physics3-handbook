---
title: Đơn vị
source: content/S14-motion-and-newtons-laws/01-measuring-motion/01-msr-units.md
source_hash: "80efe5ea"
translator: agent
reviewed_by: ""
---

Một phép đo so sánh một đại lượng với một đơn vị. "Đường chạy dài 100 m" nghĩa là độ dài của đường chạy bằng 100 lần độ dài của một mét. Vì vậy mỗi phép đo có hai phần, một số và một đơn vị, và số không có nghĩa nếu không có đơn vị. Con số 100 trơ trọi không phải là độ dài; nó có thể là 100 m, 100 cm hoặc 100 km, và đó là ba đường chạy khác nhau.

## Các đơn vị cơ bản

Các nhà khoa học trên toàn thế giới dùng một hệ đơn vị, Hệ đơn vị quốc tế, gọi tắt là SI. Hệ SI có bảy **đơn vị cơ bản**, và mọi đơn vị khác được tạo ra từ chúng. Cơ học, phần vật lí về chuyển động và lực, chỉ cần ba trong số đó, @fig:msr-base-units:

- *giây* (s), đơn vị của thời gian;
- *mét* (m), đơn vị của độ dài;
- *kilôgam* (kg), đơn vị của khối lượng.

Các cuốn sách sau dùng bốn đơn vị còn lại: ampe (A) cho cường độ dòng điện, kelvin (K) cho nhiệt độ, mol cho lượng chất và canđêla (cd) cho độ sáng.

::: figure fig:msr-base-units {fig=s14-01-base-units width=1}
Ba đơn vị cơ bản của cơ học. (a) Giây, đơn vị của thời gian, được xác định bằng một đồng hồ đếm các sóng ánh sáng từ các nguyên tử xesi. (b) Mét, đơn vị của độ dài, được xác định bằng quãng đường ánh sáng đi trong một phần cố định của một giây. (c) Kilôgam, đơn vị của khối lượng, được xác định bằng một số cố định của tự nhiên, hằng số Planck, qua một cái cân đặc biệt.
:::

Một đơn vị chỉ có ích nếu mọi người đều tạo ra được cùng một đơn vị. Vì vậy hệ SI định nghĩa mỗi đơn vị cơ bản bằng một hằng số của tự nhiên không bao giờ thay đổi [@bipm2019]:

- Giây. Một nguyên tử xesi có thể phát ra ánh sáng có một tần số đúng bằng \const[full]{Delta_nu_Cs}. Một héc (Hz) là một sóng trong mỗi giây, nên giây là thời gian của số sóng đó của ánh sáng này. Một đồng hồ nguyên tử đếm các sóng, và nó nhanh hay chậm ít hơn một giây trong hàng triệu năm.
- Mét. Ánh sáng trong chân không đi với một tốc độ mà hệ SI cố định đúng bằng \const[full]{c}. Mét là quãng đường ánh sáng đi trong $1/c$ giây, với $c$ là số mét trên giây đó. Vì vậy mét có nguồn gốc từ giây.
- Kilôgam. Cho tới năm 2019, kilôgam là khối lượng của một khối trụ kim loại trong một két sắt gần Paris. Bây giờ một giá trị cố định của một hằng số của tự nhiên, hằng số Planck, xác định nó. Một cái cân đặc biệt, cân Kibble, so sánh một khối lượng với một lực điện qua hằng số này.

Bạn không cần các định nghĩa này để dùng một cái thước hay một đồng hồ bấm giờ. Chúng giải thích vì sao một mét ở Hà Nội và một mét ở Berlin dài bằng nhau: cả hai đều đến từ cùng ánh sáng và cùng loại nguyên tử.

## Các đơn vị dẫn xuất

Tốc độ cho biết một vật đi được bao xa trong mỗi đơn vị thời gian. Một người chạy được 10 mét trong mỗi giây có tốc độ 10 mét trên giây, viết là \qty{10}{m/s}. Đơn vị m/s được tạo ra từ hai đơn vị cơ bản, mét và giây. Một đơn vị được tạo ra từ các đơn vị cơ bản là một **đơn vị dẫn xuất**. Cuốn sách này dùng nhiều đơn vị như vậy:

- mét trên giây (m/s) cho tốc độ;
- mét trên giây bình phương ($\mathrm{m/s^2}$) cho gia tốc, độ thay đổi của tốc độ trong mỗi giây, từ Chương 3;
- niutơn (N) cho lực, từ Chương 7. Một niutơn là một $\mathrm{kg\,m/s^2}$.

Kilômét trên giờ (km/h) trên đồng hồ tốc độ của ô tô cũng là một đơn vị của tốc độ, nhưng nó không phải là đơn vị SI. Một km là 1000 m và một giờ là 3600 s, nên bạn có thể đổi km/h ra m/s.

## Đổi đơn vị

Làm sao đổi km/h trên đồng hồ tốc độ ra m/s? Công cụ là một phân số có tử số và mẫu số là cùng một đại lượng, vì phân số như vậy bằng một. Một kilômét là 1000 mét, nên
$$ \frac{\qty{1000}{m}}{\qty{1}{km}} = 1 \quad \text{và} \quad \frac{\qty{1}{h}}{\qty{3600}{s}} = 1. $$
Nhân với một không làm thay đổi đại lượng, nên bạn có thể nhân một tốc độ tính bằng km/h với hai phân số này. Đơn vị nào có mặt ở cả tử số lẫn mẫu số thì triệt tiêu nhau, giống như các số, và chỉ còn lại các đơn vị bạn muốn. @fig:msr-unit-chain cho thấy chuỗi thừa số này.

::: figure fig:msr-unit-chain {fig=s14-01-unit-chain width=0.95}
Phép đổi 50 km/h ra m/s thành một chuỗi các thừa số bằng một. Kilômét triệt tiêu với thừa số thứ nhất và giờ triệt tiêu với thừa số thứ hai, nên chỉ còn lại mét trên giây.
:::

::: example ex:msr-km-h (Từ km/h ra m/s và ngược lại)
(a) Một ô tô chạy với \qty{50}{km/h}, tốc độ giới hạn trong nhiều thị trấn. Tìm tốc độ của nó theo m/s. (b) Bolt chạy 100 m trong \qty{9.58}{s}. Tìm tốc độ trung bình của anh theo m/s và theo km/h.

(a) Nhân với hai thừa số bằng một:
$$ \qty{50}{km/h} = 50 \times \frac{\qty{1000}{m}}{\qty{3600}{s}} = \qty{13.9}{m/s}. $$
Hai thừa số gộp lại là $1000/3600 = 1/3{,}6$. Vì vậy để đổi km/h ra m/s bạn chia cho 3,6, và để đổi m/s ra km/h bạn nhân với 3,6. Quy tắc này chỉ đúng cho hai đơn vị này.

(b) Tốc độ trung bình là quãng đường chia cho thời gian, $\qty{100}{m} / \qty{9.58}{s} = \qty{10.44}{m/s}$. Để có km/h, hãy viết quãng đường theo km và nhân với thừa số bằng một cho giờ, trước khi làm tròn:
$$ \frac{\qty{0.100}{km}}{\qty{9.58}{s}} \times \frac{\qty{3600}{s}}{\qty{1}{h}} = \qty{37.6}{km/h}. $$

Kiểm tra: tính bằng km/h, một tốc độ luôn là số lớn hơn khi tính bằng m/s, vì km/h là đơn vị nhỏ hơn. Cả hai đáp số đều phù hợp với điều này. Thời gian \qty{9.58}{s} tính từ tiếng súng, nên nó gồm cả \qty{0.146}{s} trước khi Bolt bắt đầu chuyển động.
:::

Hãy giữ đơn vị đi cùng mỗi số trong mọi bước của phép tính. Khi đó đơn vị của kết quả tự hiện ra từ phép tính, và một đơn vị sai cho thấy phép tính có lỗi. Nếu bạn chia một quãng đường cho một thời gian và được $\mathrm{s/m}$, bạn đã chia ngược.

::: check chk:msr-units
1. Đơn vị nào trong các đơn vị sau là đơn vị cơ bản của SI: giây, giờ, mét, kilômét, kilôgam, niutơn?
2. Đổi \qty{90}{km/h} ra m/s, và \qty{25}{m/s} ra km/h.
3. Một con ốc sên bò được \qty{6}{cm} trong một phút. Tìm tốc độ của nó theo m/s.
:::
