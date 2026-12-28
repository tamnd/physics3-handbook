---
title: Có thể có sự sống không?
source: content/A1-astronomy/13-exoplanets/05-exo-habitable.md
source_hash: d303c754
translator: agent:m1ch08
reviewed_by: ""
---

Trong mọi câu hỏi về các hành tinh khác, câu được hỏi nhiều nhất là liệu có gì sống ở đó không. Vật lí chưa trả lời được câu ấy, nhưng nó có thể thu hẹp cuộc tìm kiếm. Sự sống trên Trái Đất cần nước lỏng, và nước chỉ lỏng trong một khoảng nhiệt độ. Nhiệt độ của một hành tinh trước hết phụ thuộc vào khoảng cách từ nó đến ngôi sao. Mục này tìm nhiệt độ ấy, vùng mà nước có thể lỏng, và những dấu hiệu của sự sống mà một kính thiên văn có thể thấy.

## Nhiệt độ cân bằng

Một hành tinh nóng lên cho đến khi nó phát ra công suất bằng công suất nó nhận vào. Giả sử ngôi sao có độ trưng $L$, và hành tinh có bán kính $R_\mathrm{p}$, ở khoảng cách $a$. Thông lượng ánh sáng sao tại hành tinh là $L/(4\pi a^2)$, theo @eq:tel-inverse-square. Hành tinh hứng nó trên một đĩa diện tích $\pi R_\mathrm{p}^2$. Nó phản xạ phần $A$ của ánh sáng ấy, gọi là suất phản chiếu, và hấp thụ phần còn lại. Coi hành tinh quay đủ nhanh, hoặc có gió đủ mạnh, để rải nhiệt ra khắp bề mặt. Khi đó nó bức xạ như một vật đen ở nhiệt độ $T$ từ diện tích $4\pi R_\mathrm{p}^2$, theo @eq:spc-stefan. Hai công suất cân bằng nhau:
$$ (1 - A)\, \frac{L}{4\pi a^2}\, \pi R_\mathrm{p}^2 = 4\pi R_\mathrm{p}^2\, \sigma T^4 . $$
Bán kính triệt tiêu, và nhiệt độ là
$$ T_\mathrm{eq} = \left( \frac{(1 - A) L}{16 \pi \sigma a^2} \right)^{1/4} = T_\star\, (1 - A)^{1/4} \sqrt{\frac{R_\star}{2a}} , $$ {#eq:exo-teq}
trong đó dạng thứ hai thay $L = 4\pi R_\star^2 \sigma T_\star^4$ từ @eq:str-luminosity-radius. Đây là **nhiệt độ cân bằng**. Nó không phụ thuộc vào kích thước của hành tinh. Nó giảm theo $1/\sqrt{a}$, chậm hơn thông lượng.

::: example ex:exo-teq (Trái Đất không có không khí)
Tìm nhiệt độ cân bằng của Trái Đất, với $A = 0.30$, $T_\odot = \qty{5772}{K}$ và $R_\odot = \qty{6.957e8}{m}$.

$$ T_\mathrm{eq} = \qty{5772}{K} \times 0.70^{1/4} \times \sqrt{\frac{\qty{6.957e8}{m}}{2 \times \qty{1.496e11}{m}}} = \qty{5772}{K} \times 0.9147 \times 0.04822 = \qty{255}{K} , $$
tức $\qty{-18}{°C}$. Nhiệt độ trung bình của bề mặt là $\qty{288}{K}$, tức $\qty{15}{°C}$.
:::

Bề mặt Trái Đất ấm hơn $T_\mathrm{eq}$ tới $\qty{33}{K}$. Hơi nước và cacbon điôxit trong không khí cho ánh sáng Mặt Trời đi qua. Chúng hấp thụ một phần bức xạ hồng ngoại mà mặt đất phát ra, và gửi một phần trở xuống. Đó là hiệu ứng nhà kính. Với Sao Kim, có $A = 0.76$ ở $\qty{0.723}{au}$, @eq:exo-teq cho $\qty{229}{K}$, lạnh hơn Trái Đất. Lớp không khí cacbon điôxit dày của nó giữ bề mặt ở $\qty{737}{K}$. Với Sao Hỏa, có không khí mỏng, $T_\mathrm{eq} = \qty{210}{K}$ gần với giá trị trung bình thật. @fig:exo-teq vẽ $T_\mathrm{eq}$ theo khoảng cách đến Mặt Trời.

::: figure fig:exo-teq {fig=a1-13-teq width=0.8}
Nhiệt độ cân bằng theo khoảng cách đến Mặt Trời, với các suất phản chiếu 0 và 0,30, cùng các hành tinh của Hệ Mặt Trời ở suất phản chiếu riêng của chúng. Dải màu đánh dấu các nhiệt độ mà nước ở thể lỏng dưới áp suất của không khí Trái Đất.
:::

## Vùng ở được

Một hành tinh phải ở cách ngôi sao bao xa để nước còn lỏng trên bề mặt? **Vùng ở được** là khoảng các khoảng cách mà ở đó một hành tinh đá, có không khí giống Trái Đất, có thể giữ nước lỏng trên bề mặt. Quá gần thì các đại dương sôi cạn. Hơi nước giữ thêm nhiệt, làm sôi thêm nước, cho đến khi mất hết đại dương. Quá xa thì ngay cả một lớp không khí cacbon điôxit dày cũng không giữ được nước khỏi đóng băng. Các mô hình không khí của những hành tinh như thế đặt các biên của vùng với Mặt Trời ở $\qty{0.99}{au}$ và $\qty{1.70}{au}$ [@kopparapu2013]. Trái Đất nằm trong vùng, ngay phía ngoài biên trong của nó.

Các biên được định bởi thông lượng ánh sáng sao. Một ngôi sao độ trưng $L$ cho ở khoảng cách $d$ cùng thông lượng như Mặt Trời cho ở $d_\odot$ nếu $L/d^2 = L_\odot/d_\odot^2$. Vậy vùng co giãn theo
$$ d = d_\odot \sqrt{\frac{L}{L_\odot}} . $$ {#eq:exo-hz}
Với một ngôi sao lạnh, các biên nằm hơi xa ra so với công thức này. Ánh sáng đỏ của nó bị không khí phản xạ ít hơn và bị hơi nước hấp thụ nhiều hơn. @fig:exo-hz vẽ vùng ở được, và cho bạn dời nó theo độ trưng của ngôi sao.

::: example ex:exo-hz (Vùng của một sao lùn đỏ)
Một sao lùn đỏ có độ trưng $0.020\,L_\odot$. Tìm các biên của vùng ở được của nó.

Theo @eq:exo-hz, với $\sqrt{0.020} = 0.141$,
$$ d_\mathrm{in} = \qty{0.99}{au} \times 0.141 = \qty{0.140}{au} , \qquad d_\mathrm{out} = \qty{1.70}{au} \times 0.141 = \qty{0.240}{au} . $$
Cả vùng nằm bên trong quỹ đạo của Sao Thủy. Một ngôi sao như thế có khối lượng khoảng một phần ba Mặt Trời, nên một hành tinh ở đó quay quanh nó trong một đến hai tháng rưỡi.
:::

## TRAPPIST-1

Một sao lùn đỏ cách ta $\qty{12.4}{pc}$, TRAPPIST-1, có bảy hành tinh cỡ Trái Đất. Michaël Gillon và các cộng sự tìm ra ba hành tinh đầu tiên từ lần đi qua của chúng năm 2016, và bốn hành tinh kia năm 2017 [@gillon2016; @gillon2017]. Ngôi sao chỉ có khối lượng bằng 9 phần trăm Mặt Trời, và độ trưng $0.000553\,L_\odot$ [@agol2021]. Cả bảy quỹ đạo đều lọt vào trong quỹ đạo của Sao Thủy, với chu kì từ 1,5 đến 19 ngày. Thời điểm của các lần đi qua cho thấy chúng kéo nhau ra sao. Từ đó suy ra khối lượng của chúng, và khối lượng riêng gần bằng của Trái Đất.

Theo @eq:exo-hz, vùng ở được của TRAPPIST-1 trải từ $\qty{0.023}{au}$ đến $\qty{0.040}{au}$. Các hành tinh e và f nằm trong vùng, ở $\qty{0.029}{au}$ và $\qty{0.038}{au}$, còn g nằm hơi ra ngoài. Khi tính phần hiệu chỉnh cho một ngôi sao lạnh, g cũng nằm trong. Hành tinh e nhận 65 phần trăm thông lượng mà Trái Đất nhận.

::: figure fig:exo-hz {fig=a1-13-hz width=1 interactive=exo-habitable}
Vùng ở được của Mặt Trời (trên) và của TRAPPIST-1 (dưới), cùng quỹ đạo của các hành tinh. Khung dưới được phóng to 30 lần. Trong hình động, bạn chọn độ trưng của ngôi sao, và vùng dời đi theo @eq:exo-hz.
:::

Nằm trong vùng không làm một hành tinh thành nơi để ở. Một sao lùn đỏ khi còn trẻ thường bùng sáng, và các vụ bùng sáng có thể thổi bay không khí của những hành tinh ở gần. Các hành tinh gần như thế có lẽ bị khóa bởi thủy triều, với một mặt luôn hướng về ngôi sao. Các hành tinh của TRAPPIST-1 có giữ được chút không khí nào không là một trong những câu hỏi đầu tiên đặt ra cho JWST. Nó thấy rằng b và c, hai hành tinh gần nhất, không có lớp không khí cacbon điôxit dày [@greene2023; @zieba2023].

## Không khí nhìn thấy trong lần đi qua

Trong một lần đi qua, một phần ánh sáng sao đi xuyên qua vành không khí mỏng quanh hành tinh. Ở những bước sóng mà một chất khí trong không khí ấy hấp thụ, vành chặn ánh sáng, và hành tinh trông lớn hơn một chút. Khi đó độ sâu thay đổi theo bước sóng. Đồ thị độ sâu theo bước sóng là một **phổ truyền qua** (@fig:exo-ring). Nó cho biết không khí chứa những chất khí nào.

::: figure fig:exo-ring {fig=a1-13-ring width=0.8}
Ánh sáng từ ngôi sao đi xuyên qua vành không khí quanh một hành tinh đang đi qua. Ở những bước sóng mà một chất khí hấp thụ, vành chắn sáng lên tới độ cao lớn hơn, và hành tinh che nhiều ánh sáng hơn. Không theo tỉ lệ: vành được vẽ dày hơn thực tế nhiều lần.
:::

Vành dày bao nhiêu? Áp suất của một lớp không khí giảm đi $e$ lần qua mỗi độ cao thang
$$ H = \frac{k_\mathrm{B} T}{\mu\, m_\mathrm{u}\, g} , $$ {#eq:exo-scale-height}
trong đó $\mu$ là khối lượng của một phân tử tính bằng đơn vị khối lượng nguyên tử và $g$ là gia tốc trọng trường ở bề mặt. Đơn vị khối lượng nguyên tử là $m_\mathrm{u} = \qty{1.661e-27}{kg}$. Vành dày vài độ cao thang. Một chất khí hấp thụ mạnh thêm vào độ sâu khoảng $2 R_\mathrm{p} H/R_\star^2$ cho mỗi độ cao thang. Một hành tinh khổng lồ nóng có không khí hiđrô nhẹ thì có $H$ lớn, và cho tín hiệu lớn nhất. Năm 2022 JWST tìm thấy cacbon điôxit trong không khí của hành tinh khổng lồ nóng WASP-39 b. Nó hiện ra thành một chỗ nhô trong phổ truyền qua ở $\qty{4.3}{\micro m}$ [@jwst2023]. @fig:exo-jwst cho thấy phổ ấy.

::: figure fig:exo-jwst {fig=a1-13-jwst width=1}
Phổ truyền qua của WASP-39 b từ JWST: độ sâu của lần đi qua theo bước sóng, với các thanh sai số. Chỗ nhô gần $\qty{4.3}{\micro m}$ là do cacbon điôxit, còn các chỗ nhô khác là do hơi nước và natri. Dữ liệu: JWST [@rustamkulov2023].
:::

## Dấu hiệu của sự sống

Chất khí nào sẽ cho thấy có thứ gì đó sống trên một hành tinh? Một **dấu hiệu sinh học** là một chất khí, hay một hỗn hợp khí, khó giải thích nếu không có sự sống. Trên Trái Đất, ôxi gần như hoàn toàn đến từ cây cối và tảo. Không có chúng, ôxi sẽ kết hợp với đá và biến mất trong vài triệu năm. Trong không khí có ôxi, mêtan chỉ tồn tại khoảng mười năm, nên thấy cả hai cùng lúc nghĩa là có thứ gì đó liên tục tạo ra cả hai.

Tuy vậy, không có chất khí nào là dấu hiệu chắc chắn. Ánh sáng tử ngoại có thể tách nước ở trên cao trong không khí. Hiđrô khi đó thoát ra không gian và để lại ôxi, mà không cần sự sống nào [@meadows2018]. Núi lửa phun ra mêtan. Một lời khẳng định về sự sống cần một chất khí, lượng của nó, và cả hành tinh xung quanh: ngôi sao, nhiệt độ và các chất khí khác của nó. Trên Trái Đất, sinh vật biển tạo ra khí đimetyl sunfua. Năm 2025 một nhóm báo cáo dấu vết của khí này trong không khí của tiểu Hải Vương K2-18 b [@madhusudhan2025]. Các nhóm khác thấy rằng cùng dữ liệu ấy được giải thích tốt như vậy mà không cần đến nó [@luque2025]. Những lời khẳng định như thế cần thêm dữ liệu và nhiều hơn một nhóm.

::: check chk:exo-habitable
1. Tìm $T_\mathrm{eq}$ của một hành tinh có $A = 0.30$ ở cách Mặt Trời $\qty{4}{au}$, bằng cách suy theo tỉ lệ từ Trái Đất.
2. Vì sao nhiệt độ trung bình của Trái Đất cao hơn nhiệt độ cân bằng của nó?
3. Một ngôi sao có độ trưng $4\,L_\odot$. Tìm các biên của vùng ở được của nó.
4. Vì sao một hành tinh có không khí hiđrô cho tín hiệu truyền qua lớn hơn một hành tinh cùng kích thước có không khí cacbon điôxit?
:::
