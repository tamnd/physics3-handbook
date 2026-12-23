---
title: Bài tập
source: content/S14-motion-and-newtons-laws/04-falling-bodies/exercises.md
source_hash: "e4ebd628"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, kèm dấu khi đại lượng có dấu, và với số chữ số có nghĩa mà dữ liệu cho phép. Hãy lấy $g = \const{g}$ trừ khi bài cho một giá trị khác, bỏ qua không khí trừ khi bài nói khác, và nói rõ chiều của trục $y$ mà bạn chọn.

## Thả rơi và giá trị của g

::: exercise exr:ffa-bridge (Hòn đá rơi từ trên cầu) {level=1 kind=computation}
Bạn thả một hòn đá từ trạng thái đứng yên trên một cây cầu, và nó chạm mặt nước sau \qty{2.5}{s}. Không khí không đáng kể, và âm thanh truyền về nhanh đến mức bạn có thể bỏ qua thời gian của nó. Lấy trục $y$ hướng lên, gốc tọa độ ở tay bạn. (a) Tay bạn ở cao bao nhiêu so với mặt nước? (b) Vận tốc $v_y$ của hòn đá khi chạm nước là bao nhiêu?
:::

::: exercise exr:ffa-strobe-photo (Đọc một ảnh chụp hoạt nghiệm) {level=1 kind=data}
@fig:ffa-exr-strobe cho các số đọc của một ảnh chụp hoạt nghiệm một quả bóng được thả từ trạng thái đứng yên cạnh một cây thước, với một lần chớp sáng mỗi \qty{0.05}{s}. Các số đọc là quãng đường đã rơi, tính bằng xentimét, và chúng được đặt ra cho bài này. (a) Tìm năm khoảng cách giữa các vị trí kề nhau. Chúng có tỉ lệ như 1, 3, 5, 7 và 9 không? (b) Dùng số đọc cuối cùng và @eq:ffa-drop-y để tìm $g$.
:::

::: figure fig:ffa-exr-strobe {fig=s14-04-exr-strobe width=0.9}
Các số đọc của một ảnh chụp hoạt nghiệm một quả bóng được thả từ trạng thái đứng yên, tính bằng xentimét, với một lần chớp sáng mỗi \qty{0.05}{s} (@exr:ffa-strobe-photo). Các số đọc được đặt ra cho bài này.
:::

::: exercise exr:ffa-double-speed (Chạm sàn nhanh gấp đôi) {level=2 kind=computation}
Một chiếc điện thoại rơi từ trạng thái đứng yên khỏi một cái kệ cao \qty{1.5}{m} so với sàn. (a) Nó chuyển động nhanh bao nhiêu khi chạm sàn? (b) Nó phải rơi từ độ cao nào để chạm sàn với tốc độ gấp đôi? (c) Lần rơi đó lâu hơn bao nhiêu lần?
:::

::: exercise exr:ffa-two-balls (Thả rơi hay ném xuống) {level=2 kind=computation}
Từ một cửa sổ cao \qty{20.0}{m} so với mặt đất, bạn thả một quả bóng từ trạng thái đứng yên, và ném quả bóng thứ hai thẳng xuống với tốc độ \qty{5.0}{m/s}. Lấy trục $y$ hướng lên, gốc tọa độ ở cửa sổ. (a) Mỗi quả bóng cần bao lâu để chạm đất? (b) Mỗi quả chạm đất với tốc độ bao nhiêu? (c) Quả bóng thứ hai bắt đầu với tốc độ lớn hơn quả thứ nhất \qty{5.0}{m/s}. Nó có chạm đất với tốc độ lớn hơn \qty{5.0}{m/s} không? Hãy giải thích.
:::

::: exercise exr:ffa-drips (Giọt nước từ vòi) {level=2 kind=data}
Một vòi nước nhỏ giọt đều, nên các giọt rời vòi sau những khoảng thời gian bằng nhau. @fig:ffa-exr-drips cho thấy các giọt ở thời điểm giọt A rời vòi. Giọt E đã rơi được \qty{78.5}{cm}. Đáy bồn rửa ở dưới vòi \qty{90}{cm}. (a) Khoảng cách giữa các giọt tăng dần xuống dưới. Các khoảng AB, BC, CD và DE có tỉ lệ như thế nào? (b) Tìm thời gian giữa hai giọt. (c) Một giọt cần bao lâu để chạm bồn rửa? (d) Có bao nhiêu giọt ở trong không khí cùng một lúc, không kể giọt ở vòi?
:::

::: figure fig:ffa-exr-drips {fig=s14-04-exr-drips width=0.9}
Các giọt nước từ vòi, ở thời điểm giọt A rời vòi; chiều ngang không theo tỉ lệ (@exr:ffa-drips).
:::

## Ném lên và ném xuống

::: exercise exr:ffa-up-15 (Quả bóng ném lên với 15 m/s) {level=1 kind=computation}
Một quả bóng được ném thẳng đứng lên với tốc độ \qty{15}{m/s} và được bắt lại ở cùng độ cao. Không khí không đáng kể. (a) Nó lên cao bao nhiêu so với tay? (b) Nó ở trong không khí bao lâu? (c) Gia tốc của nó ở điểm cao nhất là bao nhiêu?
:::

::: exercise exr:ffa-balcony (Ném từ ban công) {level=2 kind=data}
Từ một ban công cao \qty{10.0}{m} so với mặt đất, một quả bóng được ném thẳng đứng lên với tốc độ \qty{8.0}{m/s}. Trên đường xuống, nó không rơi vào ban công mà rơi xuống đất. @fig:ffa-exr-balcony là đồ thị vận tốc theo thời gian của nó, với trục $y$ hướng lên và gốc tọa độ ở tay trên ban công. (a) Đọc trên đồ thị thời điểm bóng ở điểm cao nhất, và kiểm tra bằng @eq:ffa-throw-v. (b) Điểm cao nhất ở cao bao nhiêu so với mặt đất? (c) Quả bóng chạm đất với vận tốc bao nhiêu, và vào lúc nào? (d) Độ dốc của đường thẳng là bao nhiêu? Vì sao nó như nhau trước và sau điểm cao nhất?
:::

::: figure fig:ffa-exr-balcony {fig=s14-04-exr-balcony width=0.9}
Đồ thị vận tốc theo thời gian của một quả bóng ném thẳng đứng lên từ ban công, với trục $y$ hướng lên (@exr:ffa-balcony). Đồ thị kéo dài từ lúc ném đến lúc chạm đất.
:::

::: exercise exr:ffa-juggler (Người tung hứng) {level=2 kind=context}
Một người tung hứng ném mỗi quả bóng thẳng đứng lên sao cho nó lên cao \qty{0.80}{m} so với tay, và bắt nó lại ở độ cao lúc ném. (a) Người đó ném bóng với tốc độ bao nhiêu? (b) Mỗi quả bóng ở trong không khí bao lâu? (c) Để có \qty{1.0}{s} cho mỗi quả bóng, người đó phải ném cao bao nhiêu?
:::

## Không khí, Mặt Trăng và bài thực hành đo bằng âm thanh

::: exercise exr:ffa-moon-rock (Hòn đá thả trên Mặt Trăng) {level=1 kind=computation}
Một nhà du hành thả một hòn đá từ trạng thái đứng yên ở độ cao \qty{1.50}{m} trên mặt đất của Mặt Trăng, nơi $g_\mathrm{M} = \qty{1.62}{m/s^2}$ [@williams2024]. Lấy trục $y$ hướng lên, nên $a_y = -g_\mathrm{M}$. (a) Hòn đá cần bao lâu để rơi? (b) Nó chạm đất nhanh bao nhiêu? (c) Tìm thời gian và tốc độ cho cùng lần thả đó trên Trái Đất, với $g = \const{g}$, và tỉ số của hai thời gian.
:::

::: exercise exr:ffa-vacuum-tube (Ống chân không) {level=1 kind=computation}
Một đồng xu và một chiếc lông chim được thả cùng lúc từ trạng thái đứng yên ở đầu trên của một ống thủy tinh dài \qty{0.80}{m}, đã hút hết không khí. (a) Chúng cần bao lâu để đến đáy ống? (b) Ở đó chúng chuyển động nhanh bao nhiêu? (c) Vì sao đáp số không phụ thuộc vào khối lượng của mỗi vật?
:::

::: exercise exr:ffa-apollo-frames (Đếm lại các khung hình) {level=2 kind=data}
Hai người xem lần lượt từng khung hình của phim ghi lần thả trên Apollo 15, quay với 30 khung hình mỗi giây. Một người đếm được 34 khung hình từ lúc thả cái búa đến lúc nó chạm đất, người kia đếm được 38. Cả hai đều lấy độ cao là \qty{1.13}{m}. (a) Tìm $g_\mathrm{M}$ cho mỗi số đếm. (b) Lần rơi sẽ kéo dài bao nhiêu khung hình nếu $g_\mathrm{M}$ bằng \qty{1.62}{m/s^2}? (c) Vì sao một số đếm không thể đúng bằng số đó?
:::

::: exercise exr:ffa-video (Một lần thả rơi được quay phim) {level=2 kind=data}
@fig:ffa-exr-video cho thấy một quả bóng được thả từ trạng thái đứng yên cạnh một thước mét, được quay với 30 khung hình mỗi giây. Các số đọc được đặt ra cho bài này. Cứ mỗi ba khung hình, quả bóng đã rơi được 0, \qty{0.050}{m}, \qty{0.195}{m}, \qty{0.440}{m} và \qty{0.785}{m} dưới điểm thả. (a) Tìm quãng đường trong bốn khoảng thời gian bằng nhau \qty{0.1}{s}, và so sánh chúng với các số lẻ 1, 3, 5, 7. (b) Vẽ đồ thị quãng đường đã rơi theo $t^2$ và tìm độ dốc của đường thẳng tốt nhất đi qua gốc tọa độ. (c) Tìm $g$ từ độ dốc.
:::

::: figure fig:ffa-exr-video {fig=s14-04-exr-video width=0.9}
Một quả bóng được thả từ trạng thái đứng yên cạnh một thước mét, vẽ ở mỗi khung hình thứ ba của phim quay 30 khung hình mỗi giây (@exr:ffa-video). Vậy các thời điểm cách nhau \qty{0.1}{s}. Thang đo cho quãng đường dưới điểm thả. Các số đọc được đặt ra cho bài này.
:::

::: exercise exr:ffa-steel-paper (Quả bóng thép và quả bóng giấy) {level=2 kind=data}
@fig:ffa-exr-two-balls cho thấy ảnh chụp hoạt nghiệm của hai quả bóng cùng cỡ được thả cùng lúc, một bằng thép và một bằng giấy, mỗi \qty{0.05}{s} một hình. Các số đọc được đặt ra cho bài này. Quãng đường đã rơi ở các thời điểm 0; 0,05; 0,10; ...; \qty{0.30}{s} là 0; 0,012; 0,049; 0,110; 0,196; 0,307 và \qty{0.441}{m} với quả bóng thép. Với quả bóng giấy, các quãng đường đó là 0; 0,012; 0,047; 0,102; 0,171; 0,251 và \qty{0.338}{m}. (a) Chứng tỏ rằng quả bóng thép rơi tự do. (b) Tìm tốc độ trung bình của mỗi quả bóng trong khoảng \qty{0.05}{s} cuối cùng. (c) Mô tả các khoảng cách của quả bóng giấy thay đổi thế nào, và giải thích điều đó bằng lực cản.
:::

::: figure fig:ffa-exr-two-balls {fig=s14-04-exr-two-balls width=0.9}
Ảnh chụp hoạt nghiệm một quả bóng thép và một quả bóng giấy cùng cỡ, được thả cùng lúc từ trạng thái đứng yên, mỗi \qty{0.05}{s} một hình (@exr:ffa-steel-paper). Các số đọc được đặt ra cho bài này.
:::

::: exercise exr:ffa-one-reading (Một số đọc của đồng hồ bấm giờ âm thanh) {level=1 kind=computation}
Một quả bóng rơi từ trạng thái đứng yên qua \qty{1.000}{m}, và đồng hồ bấm giờ âm thanh đặt trên sàn chỉ \qty{0.449}{s}. (a) Tìm $g$ từ số đọc này. (b) Chỗ gõ ở cao hơn điện thoại \qty{1.000}{m}. Hãy cộng thêm thời gian để âm thanh của tiếng gõ đến điện thoại, với tốc độ \qty{343}{m/s}, và tìm lại $g$. (c) Phép hiệu chỉnh làm $g$ thay đổi bao nhiêu phần trăm?
:::

::: exercise exr:ffa-lab-second (Lần làm thứ hai của bài thực hành) {level=2 kind=data}
Một nhóm thứ hai làm bài thực hành của @sec:ffa-sound-lab với cùng các độ cao 0,315; 0,452; 0,628; 0,786 và \qty{1.497}{m}. Các thời gian trung bình của họ, đã cộng thêm độ trễ của âm thanh, là 0,251; 0,303; 0,359; 0,401 và \qty{0.552}{s}, mỗi giá trị có $\delta t = \qty{0.004}{s}$ (số đọc mô phỏng). @fig:ffa-exr-lab-second vẽ các kết quả của họ. (a) Tìm $t^2$ và độ bất định của nó cho điểm cao nhất. (b) Tìm độ dốc của đường thẳng tốt nhất đi qua gốc tọa độ. (c) Đường dốc nhất và đường ít dốc nhất đi qua gốc tọa độ và qua mọi thanh sai số đều đi qua thanh sai số của điểm cao nhất. Tìm độ dốc của chúng, và cho $g$ kèm độ bất định của nó.
:::

::: figure fig:ffa-exr-lab-second {fig=s14-04-exr-lab-second width=0.9}
Hai lần độ cao rơi theo bình phương thời gian cho lần làm thứ hai của bài thực hành (@exr:ffa-lab-second). Các thanh sai số là độ bất định của $t^2$. Các số đọc là số đọc mô phỏng, từ giá trị thật của $g$ bằng \const{g}, với thời gian tản mát khoảng \qty{0.003}{s}.
:::

::: exercise exr:ffa-top (Ở điểm cao nhất) {level=1 kind=context}
Một quả bóng được ném thẳng đứng lên và bỏ qua không khí. Lấy trục $y$ hướng lên. Ở thời điểm quả bóng ở điểm cao nhất, hãy cho biết mỗi phát biểu đúng hay sai, và sửa các phát biểu sai. (a) Vận tốc bằng không. (b) Gia tốc bằng không. (c) Không có lực nào tác dụng lên quả bóng. (d) Quả bóng đang rơi tự do.
:::

## Lập kế hoạch và đánh giá

::: exercise exr:ffa-deep-well (Một cái giếng sâu hơn) {level=3 kind=computation}
Bạn thả một hòn đá từ trạng thái đứng yên xuống một cái giếng và nghe tiếng nước bắn lên sau \qty{3.00}{s}. Dùng \qty{343}{m/s} cho tốc độ âm thanh, và coi không khí không đáng kể đối với hòn đá. (a) Tìm độ sâu của giếng khi bạn bỏ qua thời gian của âm thanh. (b) Tìm độ sâu khi bạn tính đến nó. (c) So sánh sai số của (a) với sai số ở cái giếng của @ex:ffa-well. Thời gian của âm thanh quan trọng hơn hay kém quan trọng hơn với một cái giếng sâu hơn?
:::

::: exercise exr:ffa-reaction-ruler (Cây thước đo thời gian phản xạ) {level=3 kind=context}
Một người bạn giữ thẳng đứng một cây thước \qty{30}{cm}, với vạch 0 ở giữa ngón cái và ngón trỏ đang mở của bạn, @fig:ffa-exr-ruler. Không báo trước, người bạn buông tay, và bạn bắt cây thước nhanh nhất có thể. Cây thước rơi từ trạng thái đứng yên, và số đọc ở chỗ bạn bắt là quãng đường nó đã rơi. (a) Bạn bắt ở vạch \qty{18}{cm}. Thời gian phản xạ của bạn là bao nhiêu? (b) Hãy làm một thang thời gian cho cây thước: bạn nên ghi \qty{0.10}{s}, \qty{0.15}{s} và \qty{0.20}{s} ở những vạch nào? Thời gian nào ứng với vạch \qty{30}{cm}? (c) Vì sao các vạch thời gian không cách đều nhau?
:::

::: figure fig:ffa-exr-ruler {fig=s14-04-exr-ruler width=0.9}
Phép đo thời gian phản xạ bằng một cây thước, rơi từ trạng thái đứng yên khi người bạn buông tay (@exr:ffa-reaction-ruler).
:::

::: exercise exr:ffa-report-height (Độ cao trong báo cáo) {level=3 kind=data}
Một báo cáo sớm của NASA cho độ cao của lần thả trên Apollo 15 là khoảng \qty{1.6}{m}. Phim cho thấy một lần rơi dài 36 khung hình với 30 khung hình mỗi giây. Lấy $g_\mathrm{M} = \qty{1.62}{m/s^2}$. Dùng phim để quyết định xem độ cao trong báo cáo có thể đúng không, và cho biết phim ủng hộ giá trị độ cao nào.
:::

::: exercise exr:ffa-phone-ledge (Điện thoại đặt trên gờ) {level=3 kind=computation}
Trong bài thực hành của @sec:ffa-sound-lab, một học sinh đặt điện thoại trên gờ, cạnh chỗ gõ, và thả quả bóng rơi qua \qty{1.50}{m}. (a) Âm thanh nào trong hai âm thanh bây giờ đến điện thoại muộn, và muộn bao nhiêu? (b) Tìm thời gian mà đồng hồ bấm giờ chỉ, và giá trị $g$ mà học sinh tìm được từ đó. (c) Có thể đặt điện thoại ở đâu để độ trễ của hai âm thanh triệt tiêu nhau?
:::
