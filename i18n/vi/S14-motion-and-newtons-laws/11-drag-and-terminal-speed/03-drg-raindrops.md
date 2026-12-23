---
title: Giọt mưa và dù
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/03-drg-raindrops.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Phần mở đầu chương đã hỏi giọt mưa rơi nhanh tới đâu. Nếu không có không khí, giọt nước rơi từ đám mây cao \qty{1}{km} sẽ chạm đất với khoảng \qty{140}{m/s}. Giọt mưa thật chạm đất với tốc độ dưới \qty{10}{m/s}, tức là tốc độ giới hạn của chúng. Mục này dùng mô hình ở @sec:drg-terminal cho ba chuyển động rơi: chồng cốc giấy, giọt mưa thật, và người nhảy dù khi dù mở.

## Bốn cốc so với một cốc

Hãy trở lại phần Dự đoán ở đầu chương. Chồng bốn cốc lồng vào nhau có cùng kích thước và hình dạng với một cốc, vì các cốc lồng khít vào nhau. Không khí gặp cùng một đường viền, nên chồng cốc có cùng thừa số cản $b$. Nhưng chồng cốc có khối lượng gấp bốn và trọng lượng gấp bốn.

Vậy chồng cốc rơi nhanh tới đâu? Ở tốc độ giới hạn, mỗi vật rơi với lực cản bằng trọng lượng của nó. Chồng cốc cần lực cản gấp bốn, và theo @eq:drg-quadratic, tốc độ gấp đôi cho lực cản gấp bốn. Vậy chồng cốc rơi nhanh gấp đôi một cốc, không nhanh gấp bốn và cũng không nhanh bằng. @fig:drg-stacked cho thấy các lực ở tốc độ giới hạn.

::: figure fig:drg-stacked {fig=s14-11-stacked width=0.9}
Một cốc giấy và một chồng bốn cốc ở tốc độ giới hạn, các lực vẽ theo cùng một tỉ lệ. Trên mỗi vật, lực cản của không khí bằng trọng lượng. Hãy nhìn các lực lên chồng cốc: chúng dài gấp bốn, nhưng mũi tên vận tốc chỉ dài gấp đôi.
:::

::: example ex:drg-stacked (Bốn cốc so với một cốc)
Một cốc giấy có khối lượng $m = \qty{0.50}{g}$ và thừa số cản $b = \qty{0.0050}{kg/m}$. Chồng bốn cốc lồng vào nhau có cùng thừa số cản. Tìm tốc độ giới hạn của một cốc và của chồng cốc.

Dữ kiện: $m = \qty{0.50}{g}$, $b = \qty{0.0050}{kg/m}$, $g = \const{g}$. Chồng cốc có khối lượng $4m$. Không khí lặng.

Ước lượng: trọng lượng của một cốc khoảng \qty{0.005}{N}, và 0,005 chia 0,005 bằng 1. Vậy một cốc rơi với khoảng \qty{1}{m/s}, và chồng cốc với khoảng \qty{2}{m/s}.

Theo @eq:drg-terminal, một cốc rơi với
$$ v_1 = \sqrt{\frac{m g}{b}} = \qty{0.990}{m/s} , $$
và chồng bốn cốc rơi với
$$ v_4 = \sqrt{\frac{4 m g}{b}} = \qty{1.98}{m/s} . $$
Tỉ số là $\sqrt{4} = 2$.

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2} / (\mathrm{kg/m}) = \mathrm{m^2/s^2}$, và căn bậc hai của nó là $\mathrm{m/s}$.

Kiểm tra: các kết quả gần với ước lượng. Số đọc mô phỏng của bài thực hành ở @sec:drg-cases-lab cho \qty{0.996}{m/s} và \qty{1.970}{m/s}, gần gấp đôi.
:::

## Giọt mưa

Giọt mưa đang rơi không có hình giọt lệ. Giọt nhỏ là một quả cầu nước tròn, còn giọt lớn bị dẹt ở đáy, như @fig:drg-drop-shapes cho thấy. Hãy coi giọt nhỏ là quả cầu: giọt rộng gấp đôi có thể tích gấp tám, nên khối lượng gấp tám. Tiết diện của nó, tức hình tròn hướng về phía dòng khí, chỉ có diện tích gấp bốn.

::: figure fig:drg-drop-shapes {fig=s14-11-drop-shapes width=0.9}
Hình dạng của các giọt mưa đang rơi, với ba cỡ, vẽ theo cùng một tỉ lệ. Hãy nhìn đáy giọt dẹt dần khi giọt lớn hơn.
:::

Thừa số cản của quả cầu nhỏ tăng theo tiết diện của nó. Với quả cầu trong không khí, $b$ bằng khoảng \qty{0.30}{kg/m^3} nhân với diện tích tiết diện. Tập M1 giải thích giá trị này ở Chương 4 của tập đó. Vậy giọt rộng gấp đôi có thừa số cản gấp bốn và trọng lượng gấp tám. Tốc độ giới hạn của nó lớn gấp $\sqrt{8/4} = \sqrt{2}$ lần, nên trong mô hình này giọt lớn rơi nhanh hơn.

::: example ex:drg-raindrop (Tốc độ giới hạn của giọt mưa)
Giọt mưa là một quả cầu nước bán kính $r = \qty{1.0}{mm}$. Mỗi mét khối nước có khối lượng \qty{1000}{kg}. Tìm tốc độ giới hạn của giọt theo mô hình quả cầu.

Dữ kiện: $r = \qty{1.0}{mm}$, $g = \const{g}$. Không khí lặng, và giọt vẫn tròn.

Ước lượng: giọt chứa khoảng 4 milimét khối nước, nên trọng lượng của nó khoảng \qty{4e-5}{N}. Tiết diện của nó khoảng 3 milimét vuông, nên $b$ khoảng \qty{1e-6}{kg/m}. Căn bậc hai của 40 khoảng 6, nên giọt rơi với khoảng \qty{6}{m/s}.

Thể tích và khối lượng của giọt là
$$ V = \frac{4}{3} \pi r^3 = \qty{4.19e-9}{m^3} , \qquad m = \qty{1000}{kg/m^3} \times V = \qty{4.19e-6}{kg} . $$
Diện tích tiết diện và thừa số cản của giọt là
$$ A = \pi r^2 = \qty{3.14e-6}{m^2} , \qquad b = \qty{0.30}{kg/m^3} \times A = \qty{9.42e-7}{kg/m} . $$
Theo @eq:drg-terminal,
$$ v_t = \sqrt{\frac{m g}{b}} = \qty{6.60}{m/s} . $$

Đơn vị: $\mathrm{kg/m^3} \times \mathrm{m^2} = \mathrm{kg/m}$, đơn vị của $b$; và $\sqrt{\mathrm{N}/(\mathrm{kg/m})} = \mathrm{m/s}$.

Kiểm tra: Gunn và Kinzer đo được \qty{6.49}{m/s} với các giọt có đường kính \qty{2.0}{mm} [@gunn1949], nên mô hình cao hơn 1,7 phần trăm.
:::

Năm 1949, Ross Gunn và Gilbert Kinzer cho từng giọt nước rơi trong không khí lặng và đo thời gian rơi [@gunn1949]. Họ đo các giọt có đường kính từ \qty{0.1}{mm} tới \qty{5.8}{mm}, với độ bất định dưới 0,7 phần trăm. @fig:drg-raindrops vẽ tốc độ giới hạn họ đo được cùng với mô hình quả cầu.

::: figure fig:drg-raindrops {fig=s14-11-raindrops width=1}
Tốc độ giới hạn của giọt mưa theo đường kính: số đo của Gunn và Kinzer [@gunn1949] và mô hình quả cầu với $F_D = b v^2$. Thanh sai số của các số đo nhỏ hơn các chấm. Hãy nhìn những chỗ các điểm rời khỏi đường cong, ở các giọt nhỏ và ở các giọt lớn.
:::

Mô hình quả cầu đúng ở đâu, và sai ở đâu? Nó khớp với các giọt có đường kính từ khoảng \qty{2}{mm} tới \qty{3}{mm}, chỉ lệch vài phần trăm. Giọt lớn rơi chậm hơn mô hình dự đoán. Giọt lớn bị dẹt thành hình bánh bao, có tiết diện lớn hơn quả cầu cùng lượng nước. Vì vậy thừa số cản tăng nhanh hơn mô hình dự đoán, và tốc độ giới hạn chững lại gần \qty{9}{m/s}. Giọt có đường kính trên khoảng \qty{6}{mm} bị vỡ ra khi đang rơi.

Giọt nhỏ cũng rơi chậm hơn mô hình. Giọt mưa phùn đường kính \qty{0.5}{mm} rơi với \qty{2.06}{m/s}, trong khi mô hình cho \qty{3.30}{m/s}. Mô hình $F_D = b v^2$ không đúng ở đây, như @sec:drg-air-pushes đã lưu ý: nó chỉ đúng với vật chuyển động đủ nhanh.

## Vật chậm và nhỏ

Với vật nhỏ và chậm, như giọt sương mù, hạt bụi hay hạt phấn hoa, lực cản theo một quy tắc khác. Nó tăng tỉ lệ thuận với tốc độ: tốc độ gấp đôi cho lực cản gấp đôi, không phải gấp bốn. Lực cản này cũng ngược chiều vận tốc và tăng theo tốc độ. Vật như vậy có đạt tới tốc độ giới hạn không? Có, nhưng tốc độ ấy rất nhỏ. Giọt sương mù rơi chậm tới mức không khí giữ nó lơ lửng rất lâu, và một làn gió nhẹ mang nó đi. Tập M1 bàn về lực cản tuyến tính này ở Chương 4 của tập đó, và chỉ ra mỗi quy tắc đúng ở đâu.

## Người nhảy dù và chiếc dù

Hãy trở lại người nhảy dù ở @ex:drg-skydiver, với $m = \qty{80}{kg}$ và $b = \qty{0.25}{kg/m}$. Cô nhảy khỏi máy bay và nhanh dần trong khoảng \qty{15}{s}. Khi đó tốc độ của cô chỉ còn kém tốc độ giới hạn \qty{56.0}{m/s} chưa tới một phần trăm. Tại $t = \qty{30}{s}$, cô mở dù, và tán dù phồng lên trong khoảng \qty{3}{s}.

Tán dù đã mở có diện tích lớn hướng về phía luồng khí, và giữ không khí trong vòm của nó. Lấy $b = \qty{30}{kg/m}$ cho người nhảy dù khi dù đã mở, lớn hơn trước hơn một trăm lần. Theo @eq:drg-terminal, tốc độ giới hạn mới của cô là \qty{5.11}{m/s}. Tốc độ này gần với tốc độ không đổi của người nhảy dù ở @ex:inr-parachute. @fig:drg-parachute cho thấy cả chuyển động rơi, tính từng bước như ở @sec:drg-terminal.

::: figure fig:drg-parachute {fig=s14-11-parachute width=1 interactive=drg-parachute}
Đồ thị vận tốc theo thời gian của người nhảy dù mở dù ở \qty{30}{s}, tính từng bước. Các đường nét đứt là tốc độ giới hạn trước và sau khi dù mở. Hãy nhìn tốc độ giảm nhanh thế nào khi tán dù phồng lên.
:::

Các lực thay đổi ra sao khi tán dù mở? Ở tốc độ cũ \qty{56}{m/s}, lực cản lên tán dù đã mở lớn hơn trọng lượng của cô rất nhiều. Vì vậy hợp lực tác dụng lên cô hướng lên, như @fig:drg-parachute-fbd cho thấy. Trong mô hình này, lực cản đạt tới khoảng 7,6 lần trọng lượng trong chốc lát, khi tán dù đang phồng lên.

::: figure fig:drg-parachute-fbd {fig=s14-11-parachute-fbd width=1}
Các lực tác dụng lên người nhảy dù có dù, vẽ theo cùng một tỉ lệ. (a) Trước khi dù mở, ở tốc độ giới hạn của cô. (b) Khi tán dù đang phồng lên: lực cản của không khí lớn hơn trọng lượng rất nhiều. (c) Ở tốc độ giới hạn mới. Hãy nhìn vận tốc: nó hướng xuống trong cả ba hình.
:::

Hợp lực hướng lên không làm cô chuyển động lên. Vận tốc của cô vẫn hướng xuống. Hợp lực ngược chiều vận tốc làm tốc độ của cô giảm, như phanh làm ô tô chậm lại. Khi cô chậm lại, lực cản giảm, cho tới khi nó lại bằng trọng lượng của cô ở \qty{5.11}{m/s}. Từ đó cô rơi với tốc độ không đổi này, và chạm đất như khi nhảy từ độ cao khoảng \qty{1.3}{m}. Trong hình động, bạn chọn lúc mở dù.

::: check chk:drg-raindrops
1. Quả bóng có khối lượng gấp chín quả bóng khác cùng kích thước và hình dạng. So sánh tốc độ giới hạn của chúng.
2. Vì sao giọt mưa lớn rơi chậm hơn mô hình quả cầu dự đoán?
3. Người nhảy dù rơi với tốc độ giới hạn rồi mở dù. Ngay sau khi dù mở, hợp lực tác dụng lên cô hướng theo chiều nào, và cô chuyển động theo chiều nào?
4. Người nhảy dù \qty{60}{kg} có $b = \qty{25}{kg/m}$ khi dù đã mở. Tìm tốc độ giới hạn của cô.
5. Hạt bụi rơi chậm trong không khí. Tốc độ của nó tăng gấp đôi. Lực cản lên nó tăng lên gấp bao nhiêu lần?
:::
