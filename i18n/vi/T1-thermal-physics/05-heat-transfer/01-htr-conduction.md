---
title: Dẫn nhiệt
source: content/T1-thermal-physics/05-heat-transfer/01-htr-conduction.md
source_hash: "70465c3e"
translator: agent
reviewed_by: ""
---

Vào một đêm lạnh, hãy áp một tay lên mặt trong của ô kính và tay kia lên bức tường bên cạnh. Cả hai đều ngăn căn phòng ấm ấy với không khí mùa đông ấy, vậy mà kính lạnh hơn hẳn. Có điều gì đó ở ô kính cho nhiệt đi qua nhanh hơn. Do vật liệu, hay chỉ vì kính mỏng? Ta cần một định luật cho biết dòng nhiệt qua một lớp.

## Dòng nhiệt qua một tấm phẳng

Nhiệt đi xuyên qua bức tường đặc, dù trong tường chẳng có gì di chuyển. Phân tử ở phía ấm rung mạnh hơn phân tử ở phía lạnh. Mỗi phân tử xô đẩy các phân tử bên cạnh và chuyền cho chúng chút năng lượng, nên năng lượng được chuyền dần từ phía ấm sang phía lạnh. Trong kim loại, các electron tự do làm phần lớn việc này. Chúng chạy giữa các nguyên tử và mỗi bước mang năng lượng đi xa hơn nhiều.

::: definition def:htr-conduction (Sự dẫn nhiệt)
**Sự dẫn nhiệt** là dòng nhiệt đi trong một vật từ phần nóng sang phần lạnh hơn. Các phân tử và electron chuyền nhiệt cho nhau, còn bản thân vật liệu thì không chảy đi đâu.
:::

Xét một tấm phẳng có diện tích $A$ và bề dày $d$, một mặt giữ ở $T_1$ và mặt kia ở nhiệt độ thấp hơn $T_2$ (@fig:htr-slab). Sau một lúc, nhiệt độ bên trong thôi thay đổi. Ở *trạng thái dừng* này không lớp nào của tấm tích thêm nhiệt, nên mỗi giây nhiệt rời mặt lạnh đúng bằng nhiệt đi vào mặt ấm. Ta gọi lượng này là *dòng nhiệt* $\Phi$. Đó là nhiệt lượng $Q$ đi qua trong một đơn vị thời gian, và đơn vị của nó là oát.

::: figure fig:htr-slab {fig=t1-05-slab width=1}
Dẫn nhiệt qua một tấm ở trạng thái dừng. (a) Dòng nhiệt $\Phi$ đi vào mặt ấm và rời mặt lạnh, qua diện tích $A$. (b) Nhiệt độ giảm theo một đường thẳng từ $T_1$ xuống $T_2$ trên bề dày $d$.
:::

$\Phi$ phụ thuộc vào những gì? Hai tấm giống nhau đặt cạnh nhau cho qua gấp đôi nhiệt so với một tấm, nên $\Phi$ tỉ lệ với $A$. Hiệu $T_1 - T_2$ lớn hơn hẳn phải đẩy nhiều nhiệt hơn, còn tấm dày hơn thì cản lại nhiều hơn. Nhưng dòng nhiệt có tỉ lệ đúng với hiệu nhiệt độ và với $1/d$ hay không thì chỉ thí nghiệm mới nói được. Người xây kho lạnh cần câu trả lời, và một thiết bị đơn giản cho ta câu trả lời ấy.

::: experiment xp:htr-hot-plate (Tấm nóng có vành bảo vệ)
Một tấm điện trở phẳng nằm giữa hai tấm giống nhau của cùng một vật liệu, và mỗi phía ngoài có một tấm lạnh ép vào. Ở trạng thái dừng, công suất điện của tấm nóng chính là dòng nhiệt đi qua hai tấm vật liệu. Một vành quanh tấm nóng được giữ ở cùng nhiệt độ với nó, để nhiệt không thoát ra bên cạnh. Viện tiêu chuẩn của Mỹ dựng thiết bị đầu tiên thuộc loại này vào khoảng năm 1912 [@zarr2001]. Các tấm sợi thủy tinh của viện được đo bằng cách này suốt 36 năm. Hãy lấy các số đọc gần \qty{297}{K} trên những tấm có khối lượng riêng gần như nhau. Với mỗi tấm, nhân dòng nhiệt qua một mét vuông với bề dày rồi chia cho hiệu nhiệt độ. Các tấm dày khoảng \qty{13}{mm} cho \qty{0.032}{W/(m.K)}, còn các tấm khoảng \qty{25}{mm} cho từ 0,032 đến \qty{0.033}{W/(m.K)}. Một loạt đo dùng hiệu nhiệt độ từ \qty{12.5}{K} đến \qty{124}{K}, và kết quả nằm trên một đường cong trơn theo nhiệt độ trung bình [@zarr2014].
:::

Vậy dày gấp đôi thì dòng nhiệt còn một nửa, và hiệu nhiệt độ gấp đôi thì dòng nhiệt gấp đôi. Năm 1822, Joseph Fourier xây dựng lí thuyết về nhiệt trên quy tắc này [@fourier1822].

::: law law:htr-fourier (Định luật Fourier) {evidence=xp:htr-hot-plate}
**Định luật Fourier** cho tấm phẳng ở trạng thái dừng: dòng nhiệt qua diện tích $A$ của tấm dày $d$, có hai mặt ở $T_1$ và $T_2$, là
$$ \Phi = kA\,\frac{T_1 - T_2}{d} . $$ {#eq:htr-fourier}
Ở đây $k$ là hằng số của vật liệu.
:::

::: definition def:htr-conductivity (Độ dẫn nhiệt)
**Độ dẫn nhiệt** $k$ của một vật liệu là dòng nhiệt qua một mét vuông của tấm dày một mét, ứng với mỗi kelvin chênh lệch giữa hai mặt. Đơn vị của nó là \unit{W/(m.K)}.
:::

Định luật cần một tấm rộng so với bề dày của nó, để nhiệt đi thẳng qua. Nó cũng cần $k$ như nhau ở mọi chỗ trong tấm. Thật ra $k$ thay đổi chút ít theo nhiệt độ, và ta lấy giá trị ở giữa nhiệt độ của hai mặt. Chia định luật cho diện tích, ta được *mật độ dòng nhiệt* $q = \Phi/A$, tức dòng nhiệt qua mỗi mét vuông. F3 viết định luật cho dòng nhiệt theo hướng bất kì, ở @eq:grd-fourier, với $\lambda$ là độ dẫn nhiệt.

## Vật dẫn nhiệt tốt và kém

Từ đồng xuống tới không khí, $k$ giảm 15000 lần (@fig:htr-conductivity). Kim loại đứng đầu nhờ các electron tự do. Kim cương không có electron tự do mà vẫn hơn tất cả, vì các liên kết cứng của nó chuyền dao động của nguyên tử rất tốt. Đá, gạch, thủy tinh và nước nằm gần \qty{1}{W/(m.K)}. Gỗ thấp hơn, và chất khí đứng cuối. Phân tử khí ở xa nhau, nên chỉ có ít phân tử mang năng lượng.

::: figure fig:htr-conductivity {fig=t1-05-conductivity width=0.85}
Độ dẫn nhiệt của một số vật liệu gần nhiệt độ phòng, trên trục lôgarit [@bergman2011]. Các vật liệu ở dưới cùng chứa những túi khí nhỏ đứng yên, và không thứ nào hơn được chính không khí.
:::

Hãy nhìn phần dưới của hình. Bần, bông thủy tinh và xốp polystyren làm từ những chất rắn chẳng giống gì nhau, vậy mà chúng dẫn nhiệt kém gần như nhau. Phần lớn thể tích của chúng là không khí. Chất rắn chỉ để ngăn không khí thành những túi nhỏ đến mức nó không xáo động được, mà không khí đứng yên thì dẫn nhiệt kém. Áo len và lông chim cũng làm như vậy. Khi áo len ướt, nước lấp đầy các túi khí, và nước dẫn nhiệt tốt hơn không khí 23 lần. Vì thế quần áo ướt không còn giữ ấm.

## Câu đố của cửa sổ

Giờ ta thử định luật với cửa sổ. Một ô kính dày \qty{4.0}{mm}, và thủy tinh có $k = \qty{1.4}{W/(m.K)}$. Cho phòng ở \qty{20}{°C}, trời đêm ở \qty{0}{°C}, và coi hai mặt kính có đúng hai nhiệt độ ấy. Khi đó mỗi mét vuông cho qua
$$ q = \frac{\qty{1.4}{W/(m.K)} \times \qty{20}{K}}{\qty{0.0040}{m}} = \qty{7000}{W/m^2} . $$
Một cửa sổ \qty{2}{m^2} sẽ mất \qty{14}{kW}, bằng công suất của bảy ấm điện. Không ngôi nhà nào cần nhiều đến thế. Bàn tay bạn đã tìm ra chỗ sai: mặt trong của kính lạnh, thấp hơn \qty{20}{°C} rất nhiều. Hai mặt kính gần như cùng nhiệt độ, nên kính không phải là thứ giữ nhiệt lại.

Vậy cái gì giữ? Ở mỗi phía, một lớp không khí mỏng bám vào kính và hầu như không chuyển động, và nhiệt phải đi qua lớp ấy để tới kính và để rời kính. Phần lớn \qty{20}{K} tiêu ở đó. Ta cần một cách cộng các lớp đặt lớp này sau lớp kia.

## Các lớp nối tiếp

Mạch điện đã giải bài toán này rồi. Hiệu điện thế đẩy dòng điện, và tỉ số của hai đại lượng là điện trở. Hiệu nhiệt độ đẩy dòng nhiệt, nên ta mượn ý tưởng ấy.

::: definition def:htr-resistance (Nhiệt trở)
**Nhiệt trở** $R$ của một lớp là hiệu nhiệt độ giữa hai phía của lớp chia cho dòng nhiệt đi qua nó,
$$ R = \frac{T_1 - T_2}{\Phi} . $$ {#eq:htr-resistance}
Đơn vị của nó là \unit{K/W}. Theo @eq:htr-fourier, một tấm phẳng có $R = d/(kA)$.
:::

Lớp dày bằng vật liệu dẫn nhiệt kém có nhiệt trở lớn, còn diện tích lớn làm nhiệt trở nhỏ đi. Người làm nhà cho nhiệt trở của một mét vuông, $RA = d/k$ tính bằng \unit{m^2 K/W}, rồi mới chia cho diện tích. Tiêu chuẩn quốc tế về tường và cửa sổ cho cả giá trị của không khí [@iso1996]. Lớp không khí ở mặt tường được tính là \qty{0.13}{m^2 K/W} trong nhà, nơi không khí lặng. Ngoài trời, gió làm lớp này mỏng đi, nên nó được tính là \qty{0.04}{m^2 K/W}. Nhiệt vượt qua các lớp này cùng lúc qua không khí và bằng bức xạ, và các giá trị trên gồm cả hai.

::: derivation der:htr-series (Nhiệt trở nối tiếp thì cộng lại)
Đặt nhiều lớp nối tiếp nhau, có nhiệt trở $R_1, R_2, R_3, \dots$ Ở trạng thái dừng không lớp nào tích thêm nhiệt, nên cùng một $\Phi$ đi qua mọi lớp. Theo @eq:htr-resistance, hiệu nhiệt độ ở các lớp là $\Phi R_1$, $\Phi R_2$, $\Phi R_3$, v.v. Cộng lại, chúng thành toàn bộ hiệu nhiệt độ từ phía ấm sang phía lạnh:
$$ T_1 - T_2 = \Phi R_1 + \Phi R_2 + \Phi R_3 + \dots = \Phi\,(R_1 + R_2 + R_3 + \dots) . $$
Vậy các lớp hoạt động như một lớp duy nhất có nhiệt trở
$$ R = R_1 + R_2 + R_3 + \dots $$ {#eq:htr-series}
Mỗi lớp chiếm một phần của hiệu nhiệt độ, tỉ lệ với nhiệt trở của nó.
:::

::: lean der:htr-series
Lean kiểm tra phép suy ra này cho số lớp bất kì. Theo giả thiết, độ chênh nhiệt độ qua mỗi lớp là $\Phi R_i$. Khi đó độ chênh toàn phần bằng $\Phi$ nhân với tổng các nhiệt trở. Nếu tổng này khác không, mỗi lớp chiếm phần $R_i/(R_1 + R_2 + \dots)$ của độ chênh toàn phần.
:::

::: example ex:htr-window (Cửa sổ một lớp kính và hai lớp kính)
Một cửa sổ \qty{2.0}{m^2} ngăn căn phòng ở \qty{20}{°C} với trời đêm ở \qty{0}{°C}. Tìm dòng nhiệt và nhiệt độ mặt trong của kính, (a) với một lớp kính \qty{4.0}{mm} và (b) với hai lớp kính như thế, cách nhau \qty{15}{mm} không khí. Tiêu chuẩn tính khe không khí này là \qty{0.17}{m^2 K/W}.

*Giải.* (a) Chia các giá trị của một mét vuông cho \qty{2.0}{m^2}. Lớp không khí trong nhà có \qty{0.0650}{K/W} và lớp ngoài trời có \qty{0.0200}{K/W}. Kính chỉ có
$$ R = \frac{\qty{0.0040}{m}}{\qty{1.4}{W/(m.K)} \times \qty{2.0}{m^2}} = \qty{0.00143}{K/W} . $$
Nối tiếp nhau, chúng thành \qty{0.0864}{K/W}, nên
$$ \Phi = \frac{\qty{20}{K}}{\qty{0.0864}{K/W}} = \qty{231}{W} . $$
Lớp không khí trong nhà chiếm $\qty{231}{W} \times \qty{0.0650}{K/W} = \qty{15.0}{K}$ của hiệu nhiệt độ, nên mặt trong của kính ở \qty{5.0}{°C}.

(b) Lớp kính thứ hai thêm \qty{0.00143}{K/W} và khe không khí thêm $0{,}17/2{,}0 = \qty{0.0850}{K/W}$. Tổng bây giờ là \qty{0.1729}{K/W}, nên $\Phi = \qty{116}{W}$. Lớp không khí trong nhà chiếm \qty{7.5}{K}, và mặt trong ở \qty{12.5}{°C}.

*Kiểm tra.* Trong (a), bản thân kính chỉ chiếm \qty{0.33}{K} của \qty{20}{K}. Hai lớp kính ở (b) tiết kiệm được một nửa nhiệt, và gần như toàn bộ phần tiết kiệm là nhờ lớp không khí ở giữa.
:::

@fig:htr-window vẽ nhiệt độ dọc theo một đường xuyên qua hai loại cửa sổ. Đường này gần như nằm ngang trong kính và dốc đứng trong không khí. Mặt trong ấm hơn của cửa sổ hai lớp còn có một cái lợi nữa. Không khí ẩm không gặp kính lạnh, nên sáng ra không có nước chảy thành dòng trên kính.

::: figure fig:htr-window {fig=t1-05-window width=1}
Nhiệt độ từ trong phòng ra trời đêm, (a) qua một lớp kính và (b) qua hai lớp kính. Lớp không khí ở mỗi mặt được vẽ với bề dày mà không khí đứng yên phải có để cho cùng nhiệt trở nếu nó chỉ dẫn nhiệt.
:::

Bạn có thể nghĩ rằng khe rộng hơn thì còn tốt hơn. Cho tới khoảng \qty{15}{mm} thì đúng thế. Trong khe rộng hơn, không khí bắt đầu chạy vòng, lên dọc theo tấm kính ấm và xuống dọc theo tấm kính lạnh, và mang nhiệt sang. Không khí đứng yên dày \qty{15}{mm} sẽ được tính là $0{,}015/0{,}0263 = \qty{0.57}{m^2 K/W}$, hơn ba lần giá trị của tiêu chuẩn. Phần lớn lượng nhiệt còn lại vượt qua khe bằng bức xạ, từ tấm kính này sang tấm kính kia. Vì vậy người làm cửa sổ phủ lên một tấm kính một màng kim loại mỏng hầu như không bức xạ.

## Nhiệt đi mọi lối ra

Ngôi nhà còn có những lớp nằm cạnh nhau. Tường và cửa sổ cùng nằm giữa một căn phòng và một trời đêm, mỗi thứ có dòng nhiệt riêng. Các dòng nhiệt cộng lại. Cũng như với điện trở mắc song song, lối dễ đi nhất nhận phần lớn nhất.

::: example ex:htr-room-wall (Nên sửa chỗ nào trước)
Căn phòng của @ex:htr-window có \qty{8.0}{m^2} tường gạch trần bên cạnh cửa sổ một lớp kính. Lớp gạch dày \qty{22}{cm}, với $k = \qty{0.72}{W/(m.K)}$. Tìm dòng nhiệt qua tường. Rồi tìm phần tiết kiệm được khi thay cửa sổ hai lớp kính, và phần tiết kiệm được khi ốp lên tường \qty{10}{cm} bông thủy tinh, với $k = \qty{0.038}{W/(m.K)}$.

*Giải.* Các nhiệt trở của tường là $0{,}13/8{,}0 = \qty{0.01625}{K/W}$ trong nhà, $0{,}04/8{,}0 = \qty{0.00500}{K/W}$ ngoài trời, và với lớp gạch
$$ R = \frac{\qty{0.22}{m}}{\qty{0.72}{W/(m.K)} \times \qty{8.0}{m^2}} = \qty{0.03819}{K/W} . $$
Cộng lại được \qty{0.05944}{K/W}, nên tường mất $20/0{,}05944 = \qty{336}{W}$. Thêm \qty{231}{W} của cửa sổ, căn phòng mất khoảng \qty{570}{W}. Cửa sổ chỉ chiếm một phần năm diện tích mà gây ra 41 phần trăm tổn thất.

Cửa sổ hai lớp kính tiết kiệm khoảng \qty{115}{W}. Bông thủy tinh thêm
$$ R = \frac{\qty{0.10}{m}}{\qty{0.038}{W/(m.K)} \times \qty{8.0}{m^2}} = \qty{0.329}{K/W} $$
vào tường. Tổng nhiệt trở của tường tăng lên \qty{0.3884}{K/W}, và tổn thất giảm xuống $20/0{,}3884 = \qty{51.5}{W}$. Như vậy tiết kiệm được khoảng \qty{285}{W}.

*Kiểm tra.* Lớp bông thủy tinh mỏng hơn nửa lớp gạch, nhưng nhiệt trở của nó lớn hơn tám lần. Ở đây phải làm tường trước. Nếu tường đã có bông thủy tinh, cửa sổ sẽ gây ra 82 phần trăm tổn thất, và khi đó phải làm cửa sổ trước.
:::

@fig:htr-wall cho thấy \qty{20}{K} tiêu ở đâu. Trong bức tường trần, lớp gạch chiếm phần lớn, và mặt trong của nó chỉ ở \qty{14.5}{°C}. Khi có bông thủy tinh phía ngoài, lớp gạch ấm từ trong ra ngoài, và người ngồi cạnh tường không còn thấy hơi lạnh tỏa ra. Hình này cũng sửa một phỏng đoán thường gặp, rằng mỗi xentimét thêm vào đều tiết kiệm như nhau. Từ không có gì đến \qty{10}{cm} bông thủy tinh, tổn thất giảm 85 phần trăm. Thêm \qty{10}{cm} nữa chỉ giảm được 7 phần trăm, vì nó được cộng vào một nhiệt trở vốn đã lớn.

::: figure fig:htr-wall {fig=t1-05-wall width=1 interactive=htr-wall}
Nhiệt độ từ trong phòng ra trời đêm qua bức tường của @ex:htr-room-wall, (a) để trần và (b) có bông thủy tinh ở phía ngoài. Lớp không khí ở mỗi mặt được vẽ dày hơn thật. Trong hình động bạn chọn bề dày của gạch, của bông thủy tinh và nhiệt độ ngoài trời.
:::

Cũng các phép tính ấy cho ra màu của @fig:htr-opening. Mặt ngoài của tường ấm hơn trời đêm một lượng bằng mật độ dòng nhiệt nhân với \qty{0.04}{m^2 K/W}. Lượng đó là \qty{1.7}{K} với tường gạch trần, \qty{0.3}{K} với tường có bông thủy tinh, \qty{4.6}{K} với kính một lớp và \qty{2.3}{K} với kính hai lớp. Vào mùa hè, các mũi tên quay ngược lại. Căn phòng có máy lạnh ở \qty{26}{°C} dưới mái nhà \qty{50}{°C} nhận nhiệt qua chính những lớp ấy, và cũng lớp bông thủy tinh ấy ngăn nhiệt lại.

::: check chk:htr-conduction
1. Dòng nhiệt qua một tấm ván là \qty{12}{W}. Nó thành bao nhiêu nếu ván dày gấp đôi, và nếu ván có diện tích gấp đôi?
2. Ở @fig:htr-window(a), nhiệt độ giảm dốc nhất trong những lớp nào, và điều đó nói gì về độ dẫn nhiệt của chúng?
3. Một bức tường bê tông dày \qty{0.20}{m}, có $k = \qty{1.4}{W/(m.K)}$ và diện tích \qty{10}{m^2}. Hai mặt của nó ở \qty{15}{°C} và \qty{5}{°C}. Tìm dòng nhiệt và nhiệt trở.
4. Một lớp bần có $k = \qty{0.039}{W/(m.K)}$ cần có cùng nhiệt trở như bức tường ở câu 3. Lớp bần phải dày bao nhiêu?
5. Hai lớp nối tiếp có nhiệt trở \qty{0.1}{K/W} và \qty{0.3}{K/W}, và hiệu nhiệt độ toàn phần là \qty{20}{K}. Tìm hiệu nhiệt độ ở mỗi lớp.
:::
