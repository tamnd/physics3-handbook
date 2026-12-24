---
title: Biểu đồ cột năng lượng
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/05-kpe-bar-charts.md
source_hash: "a4c36122"
translator: agent
reviewed_by: ""
---

Bảng số có thể che khuất câu chuyện của chuyển động. Hình vẽ năng lượng cho thấy ngay kho nào đầy lên, kho nào cạn đi, và tổng có giữ nguyên hay không. Mục này vẽ những hình như thế cho vật rơi, cú ném và lò xo, trước tiên không có số, rồi có số.

## Vẽ biểu đồ cột

**Biểu đồ cột năng lượng** cho thấy các kho năng lượng của hệ ở các thời điểm được chọn của chuyển động, mỗi kho một cột. Trong chương này, các kho là động năng $K$, thế năng trọng trường $U_g$ và thế năng đàn hồi $U_s$. Mỗi kho giữ màu riêng trong mọi biểu đồ của chương. Các cột đứng trên cùng một đường đáy, ứng với năng lượng bằng không.

Để vẽ biểu đồ, làm theo các bước sau.

1. Gọi tên hệ: vật chuyển động, Trái Đất nếu vật đi lên hay rơi xuống, và lò xo nào đẩy vật.
2. Chọn các thời điểm cần so sánh, chẳng hạn "trước" và "sau".
3. Chọn mức không của $U_g$, và đánh dấu mức đó trên hình phác chuyển động.
4. Vẽ một cột cho mỗi kho ở mỗi thời điểm. Kho không có năng lượng thì không có cột, nhưng vẫn giữ tên.
5. So sánh độ cao các cột: cao hơn, thấp hơn hay bằng nhau.

Bắt đầu khi chưa có số, vì độ cao các cột chỉ cần đúng khi so với nhau, và đó là phần khó. Khi các cột trông đã đúng, các con số sẽ đến mà không tốn nhiều công sức.

Trái Đất thuộc về hệ vì $U_g$ thuộc về vật và Trái Đất cùng nhau (@sec:kpe-gravity). Vậy công của trọng lực không có cột riêng. Công đó đã có trong biểu đồ dưới dạng độ biến thiên của $U_g$, vì $W_g = -\Delta U_g$ (@eq:kpe-work-gravity). Thêm một cột cho nó nữa sẽ tính trọng lực hai lần.

Trong các biểu đồ của mục này, tổng độ cao các cột giữ nguyên từ thời điểm này sang thời điểm khác. Điều đó chỉ xảy ra khi có đủ hai điều kiện. Không có lực cản hay lực ma sát, và không có gì bên ngoài hệ thực hiện công lên hệ. Không khí cản phá vỡ điều kiện thứ nhất, còn bàn tay ném hay sợi dây kéo phá vỡ điều kiện thứ hai. Chương 4 phát biểu quy tắc này và cho thấy điều gì thay đổi khi các điều kiện không được thỏa mãn.

## Quả bóng rơi

Thả quả bóng rơi từ trạng thái đứng yên qua \qty{2.0}{m} xuống sàn, không có lực cản, @fig:kpe-drop-bars. Đặt mức không ở sàn. Ở trên cùng, quả bóng đứng yên, nên toàn bộ năng lượng nằm trong $U_g$. Khi quả bóng rơi, $U_g$ giảm và $K$ tăng đúng bằng lượng đó. Ở nửa đường, hai cột bằng nhau. Khi quả bóng tới sàn, toàn bộ năng lượng nằm trong $K$.

::: figure fig:kpe-drop-bars {fig=s15-03-drop-bars width=1 interactive=kpe-bars}
Quả bóng rơi từ trạng thái đứng yên qua \qty{2.0}{m} xuống sàn, tức mức không, không có lực cản. Các cột $K$ và $U_g$ ở trên cùng, ở nửa đường và sát sàn, không có số. Đường nét đứt đánh dấu tổng, như nhau ở cả ba thời điểm.
:::

Trong hình động của @fig:kpe-drop-bars, quả bóng rơi từng bước, và hai cột đổi độ cao cho nhau trong khi tổng của chúng giữ nguyên.

::: example ex:kpe-drop (Các cột của quả bóng rơi)
Quả bóng \qty{0.50}{kg} rơi từ trạng thái đứng yên qua \qty{2.0}{m} xuống sàn, không có lực cản. Đặt mức không ở sàn. Tìm $K$ và $U_g$ ở trên cùng, sau khi rơi \qty{1.0}{m}, và khi quả bóng tới sàn. Rồi tìm tốc độ khi tới sàn.

Dữ kiện: $m = \qty{0.50}{kg}$; $h = \qty{2.0}{m}$ ở trên cùng; $v_0 = 0$; $g = \const{g}$.

Ước lượng: $m g h$ khoảng $0{,}5 \times 10 \times 2 = 10$ jun, nên các cột đi từ 0 tới khoảng \qty{10}{J}.

*Ở trên cùng.* Theo @eq:kpe-gravity, $U_g = m g h = \qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J}$, và $K = 0$.

*Sau \qty{1.0}{m}.* Quả bóng cách sàn \qty{1.0}{m}, nên $U_g = \qty{4.905}{J}$. Trọng lực đã thực hiện công \qty{4.905}{J} lên quả bóng, nên $K = \qty{4.905}{J}$.

*Sát sàn.* $U_g = 0$ và $K = \qty{9.81}{J}$, @fig:kpe-ex-drop. Từ $K = \tfrac12 m v^2$ (@eq:kpe-kinetic),
$$ v = \sqrt{\frac{2 K}{m}} = \sqrt{\frac{2 \times \qty{9.81}{J}}{\qty{0.50}{kg}}} = \qty{6.264}{m/s} \approx \qty{6.3}{m/s} . $$

Đơn vị: kilôgam nhân mét trên giây bình phương nhân mét cho jun.

Kiểm tra: tốc độ khớp với $\sqrt{2 g h}$ của Tập S14, @eq:ffa-fall-speed. Khối lượng bị triệt tiêu, nên khi không có lực cản, quả bóng có khối lượng bao nhiêu cũng chạm sàn với cùng tốc độ. Độ cao gấp đôi cho năng lượng gấp đôi, nhưng tốc độ chỉ gấp $\sqrt2$ lần, \qty{8.859}{m/s}.
:::

::: figure fig:kpe-ex-drop {fig=s15-03-ex-drop width=1}
Các cột của quả bóng ở @ex:kpe-drop, kèm giá trị tính bằng jun. Mức không là sàn. Tổng giữ nguyên ở \qty{9.81}{J}.
:::

## Ném thẳng đứng lên

Ném quả bóng thẳng đứng lên rồi bắt lại ở cùng độ cao. Ở đỉnh, bạn sẽ vẽ những cột nào? Hãy phác ba thời điểm trước khi xem @fig:kpe-throw-bars. Lấy quả bóng ở @ex:kpe-drop, ném lên với tốc độ \qty{8.0}{m/s}, mức không ở tay. Biểu đồ bắt đầu khi quả bóng rời tay, nên công của tay trong cú ném đã xong và không cần cột.

::: example ex:kpe-throw (Độ cao của cú ném)
Quả bóng \qty{0.50}{kg} rời tay thẳng đứng lên với tốc độ \qty{8.0}{m/s}. Không có lực cản, tìm động năng của quả bóng ở tay và độ cao của đỉnh so với tay. Rồi tìm động năng khi quả bóng về lại tay.

Dữ kiện: $m = \qty{0.50}{kg}$; $v_0 = \qty{8.0}{m/s}$; mức không ở tay.

Ước lượng: $\tfrac12 \times 0{,}5 \times 64 = 16$ jun. Với $m g \approx \qty{5}{N}$, quả bóng đi lên khoảng $16 / 5 \approx \qty{3}{m}$.

*Ở tay.* $K = \tfrac12 m v_0^2 = \tfrac12 \times \qty{0.50}{kg} \times (\qty{8.0}{m/s})^2 = \qty{16}{J}$, và $U_g = 0$.

*Ở đỉnh.* Quả bóng dừng lại trong chốc lát, nên $K = 0$ và $U_g = \qty{16}{J}$. Từ $U_g = m g h$,
$$ h = \frac{U_g}{m g} = \frac{\qty{16}{J}}{\qty{0.50}{kg} \times \const{g}} = \qty{3.262}{m} \approx \qty{3.3}{m} . $$

*Về lại tay.* Quả bóng lại ở mức không, nên $U_g = 0$ và $K = \qty{16}{J}$. Quả bóng quay về với tốc độ \qty{8.0}{m/s}.

Đơn vị: jun trên niutơn là mét.

Kiểm tra: $h = v_0^2 / (2 g)$ là độ cao ở Tập S14, @eq:ffa-max-height. Khối lượng lại bị triệt tiêu. Ném nhanh hơn thì quả bóng lên cao hơn, và tốc độ gấp đôi cho độ cao gấp bốn.
:::

::: figure fig:kpe-throw-bars {fig=s15-03-throw-bars width=1}
Quả bóng ở @ex:kpe-throw, ném thẳng đứng lên với tốc độ \qty{8.0}{m/s}, mức không ở tay. Các cột khi quả bóng rời tay, ở đỉnh và khi về lại tay, kèm giá trị tính bằng jun.
:::

Trên đường đi lên, hai cột bằng nhau ở nửa độ cao của đỉnh, \qty{1.631}{m}, nơi mỗi cột có \qty{8.0}{J}. Tốc độ ở đó là \qty{5.657}{m/s}, không phải một nửa của \qty{8.0}{m/s}. Một nửa động năng ứng với $1/\sqrt2$ tốc độ, vì $K$ tăng theo bình phương của tốc độ.

## Quả bóng trên lò xo

Giờ hãy kết hợp hai dạng thế năng. Dựng thẳng đứng lò xo bệ phóng ở @ex:kpe-launcher, ấn quả bóng \qty{50}{g} xuống lò xo một đoạn \qty{5.0}{cm}, rồi thả tay. Quả bóng lên cao bao nhiêu? Đặt mức không ở điểm thấp nhất của quả bóng, @fig:kpe-spring-bars.

Lúc đầu quả bóng đứng yên ở thấp, nên toàn bộ năng lượng là thế năng đàn hồi: $U_s = \qty{0.50}{J}$. Lò xo đẩy quả bóng lên cho tới khi lò xo trở về chiều dài tự nhiên, và ở đó quả bóng rời lò xo. Lúc ấy quả bóng đã lên cao \qty{5.0}{cm}, nên thế năng trọng trường của nó là
$$ U_g = m g x = \qty{0.050}{kg} \times \const{g} \times \qty{0.050}{m} = \qty{0.024525}{J} . $$

Phần còn lại, $\qty{0.50}{J} - \qty{0.024525}{J} = \qty{0.475475}{J}$, là động năng của quả bóng khi rời lò xo. Khi đó tốc độ là $\sqrt{2 K / m} = \qty{4.361}{m/s}$, nhỏ hơn một chút so với \qty{4.472}{m/s} của bệ phóng nằm ngang. Ở đỉnh, toàn bộ \qty{0.50}{J} nằm trong $U_g$, ở độ cao $U_g / (m g) = \qty{1.019}{m}$ so với điểm thấp nhất.

::: figure fig:kpe-spring-bars {fig=s15-03-spring-bars width=1}
Quả bóng \qty{50}{g} được ấn xuống \qty{5.0}{cm} trên lò xo thẳng đứng \qty{400}{N/m}, mức không ở điểm thấp nhất của quả bóng. Các cột $K$, $U_g$ và $U_s$ tính bằng jun, khi quả bóng bị giữ, khi rời lò xo và ở đỉnh.
:::

Cột $U_g$ nhỏ ở thời điểm quả bóng rời lò xo cho thấy độ lớn của hiệu ứng độ cao mà @ex:kpe-launcher đã bỏ qua. Ở đây hiệu ứng đó lấy khoảng \qty{0.025}{J} trong \qty{0.50}{J}, tức 5 phần trăm. Nó chỉ làm tốc độ phóng giảm khoảng 2,5 phần trăm.

::: check chk:kpe-bar-charts
1. Quyển sách trượt khỏi giá sách và rơi \qty{1.5}{m} xuống sàn. Phác các cột của quyển sách khi ở trên giá và khi tới sàn, với mức không ở sàn.
2. Vì sao biểu đồ cột năng lượng của quả bóng rơi không có cột cho công của trọng lực?
3. Vẽ lại biểu đồ của @ex:kpe-throw với mức không ở đỉnh. Những giá trị nào thay đổi, và độ biến thiên nào của $U_g$ giữ nguyên?
4. Quả bóng ở @fig:kpe-spring-bars được ấn xuống sâu gấp đôi. Quả bóng lên cao gấp khoảng mấy lần?
5. Quả bóng rơi có lực cản. Tổng độ cao các cột có giữ nguyên không? Nêu lí do.
:::
