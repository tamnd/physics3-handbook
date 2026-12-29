---
title: Suất tiêu hao nhiệt, làm mát và dòng sông
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/05-pwp-cooling.md
source_hash: "bb0a6bda"
translator: agent
reviewed_by: ""
---

Một nhà máy điện bán điện và mua nhiên liệu. Giới trong ngành viết hiệu suất theo chiều ngược lại, thành lượng nhiên liệu mà mỗi đơn vị điện tốn. Mục này xét thước đo ấy, rồi chuyển sang phần lớn hơn của nhiệt, phần đi ra qua bình ngưng. Nhiệt đó làm ấm một dòng sông hay biển, hoặc làm bay hơi nước trong một tháp giải nhiệt. Một số nhà máy thì bán nó dưới dạng nhiệt.

## Suất tiêu hao nhiệt

Suất tiêu hao nhiệt của một nhà máy là nhiệt của nhiên liệu nó đốt cho mỗi kilôoát giờ điện nó phát ra. Một kilôoát giờ là $\qty{3600}{kJ}$. Vậy một nhà máy có hiệu suất $\eta$ có suất tiêu hao nhiệt
$$ \mathrm{HR} = \frac{\qty{3600}{kJ/(kW h)}}{\eta} . $$ {#eq:pwp-heat-rate}

::: definition def:pwp-heat-rate (Suất tiêu hao nhiệt)
**Suất tiêu hao nhiệt** HR của một nhà máy điện là nhiệt của nhiên liệu mà nó đốt cho mỗi đơn vị điện mà nó phát ra, $\mathrm{HR} = \qty{3600}{kJ/(kW h)}/\eta$. Suất tiêu hao nhiệt càng thấp thì nhà máy càng tốt.
:::

Suất tiêu hao nhiệt $\qty{9000}{kJ/(kW h)}$ nghĩa là $\eta = 3600/9000 = 0{,}40$. Riêng tuabin OGT5-4000F có $\qty{8780}{kJ/(kW h)}$, và nhà máy chu trình hỗn hợp xây trên nó có $\qty{5900}{kJ/(kW h)}$ [@omterra2026ogt5]. Đó là 0,410 và 0,610. Ở Hoa Kỳ, suất tiêu hao nhiệt được cho theo đơn vị nhiệt Anh (BTU), và T1 đã dùng nó ở dạng ấy (T1, @sec:eng-real). Một kilôoát giờ là 3412 BTU, nên suất tiêu hao nhiệt 10000 BTU cho mỗi kilôoát giờ nghĩa là 0,341.

::: figure fig:pwp-heat-rate {fig=b2-04-heat-rate width=0.85}
Suất tiêu hao nhiệt và hiệu suất trên cùng một thang, theo @eq:pwp-heat-rate. Suất tiêu hao nhiệt giảm mạnh khi hiệu suất tăng. Các điểm đánh dấu là nhà máy than thiết kế của Mục 1 (38,6 phần trăm, tính theo nhiệt trị cao [@netl2019]), tuabin OGT5-4000F khi chạy riêng và trong một chu trình hỗn hợp [@omterra2026ogt5], và Keadby 2 [@omterra2024keadby].
:::

Suất tiêu hao nhiệt làm phép tính tiền trở nên dễ. Nhiên liệu của một giờ bằng công suất nhân với suất tiêu hao nhiệt. Một nhà máy $\qty{1}{GW}$ với $\qty{9000}{kJ/(kW h)}$ đốt $\qty{9.0}{TJ}$ nhiên liệu mỗi giờ. Giảm suất tiêu hao nhiệt đi 1 phần trăm thì nó đốt ít hơn $\qty{90}{GJ}$. Vì thế những người vận hành ở Mục 6 theo dõi nó từng giờ.

Mỗi suất tiêu hao nhiệt đi kèm hai lời cảnh báo. Thứ nhất là nhiệt trị. Các nhà chế tạo tuabin khí dùng nhiệt trị thấp, còn nhà máy than của Mục 1 được tính theo nhiệt trị cao. Thứ hai là thô và tịnh. Suất tiêu hao nhiệt thô tính tất cả những gì các máy phát làm ra. Suất tiêu hao nhiệt tịnh tính phần còn lại sau khi nhà máy chạy các máy bơm, quạt và máy nghiền của chính nó. Trong nhà máy than thiết kế, phần tự dùng ấy là 37 trong số $\qty{687}{MW}$ mà các máy phát làm ra [@netl2019]. Chỉ so sánh hai nhà máy khi cả hai dùng cùng một nhiệt trị và cả hai cùng là thô hoặc cùng là tịnh.

## Nước làm mát

Trong mỗi 100 đơn vị nhiệt của than ở Mục 1, 48 đơn vị vào nước làm mát (@fig:pwp-opening). Lấy một nhà máy than phát ra $\qty{1.0}{GW}$ với hiệu suất 38,6 phần trăm. Nó đốt nhiên liệu với công suất $\qty{1.0}{GW}/0{,}386 = \qty{2.59}{GW}$, và bình ngưng nhận $0{,}48 \times \qty{2.59}{GW} = \qty{1.24}{GW}$. Nhiệt rời nhà máy theo nước làm mát, và nước ấm lên $\Delta T$. Với $c = \qty{4.18}{kJ/(kg K)}$, lưu lượng nước phải là
$$ \dot m = \frac{\dot Q}{c\,\Delta T} . $$ {#eq:pwp-cooling-flow}

::: example ex:pwp-cooling (Nước làm mát của một nhà máy than)
Nhà máy than ở trên đưa $\qty{1.24}{GW}$ tới bình ngưng. Một nhà máy lấy nước từ sông rồi trả lại, chỉ cho nước chảy qua một lần, có thể làm nước ấm lên khoảng $\qty{8}{K}$. Tìm lưu lượng nước. Rồi tìm xem một dòng sông $\qty{500}{m^3/s}$ ấm lên bao nhiêu khi toàn bộ nước hòa trộn.

*Kế hoạch.* @eq:pwp-cooling-flow cho lưu lượng. Cùng phương trình ấy, đọc theo chiều ngược lại, cho mức ấm lên của dòng sông.

*Lời giải.* Lưu lượng là
$$ \dot m = \frac{\qty{1.24e9}{W}}{\qty{4180}{J/(kg K)} \times \qty{8}{K}} = \qty{3.72e4}{kg/s} , $$
khoảng 37 tấn nước mỗi giây. Một mét khối nước có khối lượng $\qty{1000}{kg}$, nên dòng sông mang $\qty{5.0e5}{kg/s}$. Khi nước ấm hòa vào, dòng sông ấm lên
$$ \Delta T = \frac{\qty{1.24e9}{W}}{\qty{4180}{J/(kg K)} \times \qty{5.0e5}{kg/s}} = \qty{0.59}{K} . $$

*Kiểm tra.* Nhà máy lấy 7 phần trăm nước sông và làm phần đó ấm lên $\qty{8}{K}$, và $0{,}074 \times \qty{8}{K} = \qty{0.59}{K}$. Cá ở gần cửa xả gặp đủ $\qty{8}{K}$, chứ không phải giá trị trung bình.
:::

Quy định của phần lớn các nước giới hạn mức ấm lên của dòng sông và nhiệt độ của nước trả lại. Vào một mùa hè nóng, nước sông đã ấm sẵn, và một nhà máy có thể phải giảm công suất để ở trong giới hạn.

Một chu trình hỗn hợp cần ít nước làm mát hơn hẳn cho mỗi đơn vị điện. Trong @ex:pwp-combined chỉ chu trình hơi nước có bình ngưng. Bình ngưng nhận $\qty{399}{MW} - \qty{156}{MW} = \qty{243}{MW}$ cho một nhà máy $\qty{485}{MW}$. Đó là $\qty{0.50}{GW}$ cho mỗi gigaoát phát ra, so với $\qty{1.24}{GW}$ của nhà máy than. Phần nhiệt thải còn lại của nó đi lên ống khói.

## Tháp giải nhiệt

Một nhà máy ở xa sông lớn hay biển làm mát nước của mình trong một tháp. Nước ấm chảy xuống qua lớp đệm trong tháp và gặp không khí bốc lên qua đó. Một phần nước bay hơi. Mỗi kilôgam bay hơi ở gần $\qty{30}{°C}$ mang theo $\qty{2430}{kJ}$, ẩn nhiệt hóa hơi của T1. Phần nước còn lại được làm nguội và quay về bình ngưng.

Nếu toàn bộ $\qty{1.24}{GW}$ đi ra bằng bay hơi, tháp sẽ mất
$$ \frac{\qty{1.24e9}{W}}{\qty{2.43e6}{J/kg}} = \qty{512}{kg/s} $$
nước, khoảng $\qty{1.8}{kg}$ cho mỗi kilôoát giờ. Thực tế một phần nhiệt cũng làm ấm không khí, nên lượng mất có ít hơn một chút. Nước ấy đi vào không khí dưới dạng hơi. Đám mây trắng trên một tháp là hơi đó ngưng tụ lại thành những giọt nhỏ, như hơi thở vào một ngày lạnh. Nó không phải là khói.

::: figure fig:pwp-cooling {fig=b2-04-cooling width=1}
Hai cách thải nhiệt của một bình ngưng $\qty{1.24}{GW}$. Bên trái: nước chảy qua một lần, $\qty{37}{t/s}$ nước sông ấm lên $\qty{8}{K}$. Bên phải: một tháp giải nhiệt, nơi khoảng $\qty{0.5}{t/s}$ nước bay hơi và mang nhiệt đi. Lượng nước mà tháp mất phải được bù lại từ sông hay giếng.
:::

Một tháp lấy ít nước hơn hẳn một nhà máy làm mát bằng nước chảy qua một lần, khoảng $\qty{0.5}{t/s}$ so với $\qty{37}{t/s}$. Nhưng nhà máy làm mát một lần trả lại gần như toàn bộ nước, còn tháp thì không. Một tháp cũng làm việc với nhiệt độ bầu ướt của không khí, chứ không phải nhiệt độ của một dòng sông. Đó là nhiệt độ mà nước nguội tới khi bay hơi vào không khí. Trong không khí khô, nó thấp hơn nhiều so với nhiệt độ của không khí, còn trong không khí ẩm thì gần bằng. Vào một ngày nóng và ẩm, nước quay về ấm hơn, bình ngưng chạy nóng hơn, và theo @eq:pwp-mean-temp nhà máy mất hiệu suất.

## Đồng phát nhiệt điện

Nhiệt của bình ngưng đi ra ở khoảng $\qty{30}{°C}$ đến $\qty{45}{°C}$. Như vậy là quá lạnh để sưởi một ngôi nhà vào mùa đông hay để chạy một nhà máy sản xuất. Thay vào đó, một nhà máy có thể nhả nhiệt ở nhiệt độ cao hơn. Khi ấy tuabin của nó dừng ở một áp suất cao hơn, và hơi ngưng tụ trong một bộ trao đổi nhiệt làm ấm nước của một thị trấn hay hơi của một nhà máy sản xuất. Đó là đồng phát nhiệt điện.

::: definition def:pwp-chp (Đồng phát nhiệt điện)
Một nhà máy **đồng phát nhiệt điện** phát ra điện và nhiệt có ích từ cùng một nhiên liệu. Tuabin của nó nhả hơi ở một nhiệt độ đủ cao để nhiệt dùng được.
:::

Lấy chu trình đơn giản của @ex:pwp-rankine, với hơi ở $\qty{10}{MPa}$ và $\qty{500}{°C}$. Với bình ngưng ở $\qty{10}{kPa}$ và $\qty{46}{°C}$, chu trình lí tưởng biến 0,402 nhiệt của nó thành công và nhả 0,598 dưới dạng nhiệt ở $\qty{46}{°C}$. Thay vào đó, cho tuabin dừng ở $\qty{0.1}{MPa}$. Hơi ngưng tụ ở $\qty{99.6}{°C}$, và các bảng cho 0,330 thành công và 0,670 thành nhiệt. Nhà máy mất 0,072 nhiệt của nó lẽ ra thành công, và được nhiệt ở $\qty{100}{°C}$ mà một thị trấn có thể dùng.

Thế nào là có ích? Cộng công với nhiệt thì mọi chu trình lí tưởng đều đạt 1,00, và điều đó chẳng nói lên gì. Một cách tính tốt hơn gán cho mỗi jun nhiệt phần công mà một động cơ Carnot còn lấy được từ nó, xuống tới không khí ở $\qty{288}{K}$. Ở $\qty{373}{K}$ đó là $1 - 288/373 = 0{,}227$ jun. Ở $\qty{319}{K}$ nó chỉ là 0,097. Theo cách tính này, chu trình thứ nhất cho $0{,}402 + 0{,}598 \times 0{,}097 = 0{,}46$, và nhà máy đồng phát nhiệt điện cho $0{,}330 + 0{,}670 \times 0{,}227 = 0{,}48$. Nhiệt ở $\qty{100}{°C}$ đáng giá hơn phần công mà nó tốn, nhưng không hơn nhiều. Đồng phát nhiệt điện có lời khi có ai đó gần nhà máy cần nhiệt quanh năm, và một vùng khí hậu lạnh hay một nhà máy sản xuất cần như vậy.

Còn một cách khác để lấy nhiệt từ nhiên liệu. Đốt nó trong một chu trình hỗn hợp 60 phần trăm, và dùng điện chạy một bơm nhiệt có COP bằng 3. Cách đó cho 1,8 đơn vị nhiệt cho mỗi đơn vị nhiên liệu (T1, @def:frg-cop). Một lò đốt cho nhiều nhất là 1. Chương 5 bàn về bơm nhiệt.

::: check chk:pwp-cooling
1. Một nhà máy có suất tiêu hao nhiệt $\qty{7200}{kJ/(kW h)}$. Tìm hiệu suất của nó.
2. Một bình ngưng đưa $\qty{600}{MW}$ vào nước làm mát, và nước ấm lên $\qty{10}{K}$. Tìm lưu lượng nước.
3. Nhà máy nào cần nhiều nước làm mát hơn cho mỗi kilôoát giờ, một nhà máy than 38 phần trăm hay một chu trình hỗn hợp 60 phần trăm? Vì sao?
4. Vì sao một nhà máy đồng phát nhiệt điện làm ra ít điện hơn từ mỗi đơn vị nhiên liệu so với cùng nhà máy đó có bình ngưng lạnh?
:::
