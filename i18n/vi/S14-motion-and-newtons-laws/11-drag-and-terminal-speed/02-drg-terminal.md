---
title: Tốc độ giới hạn
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/02-drg-terminal.md
source_hash: "edfc1c0f"
translator: agent
reviewed_by: ""
---

Thả quả cầu lông từ trên đầu xuống. Nó quay cho đầu bần đi trước và nhanh dần trong một thoáng. Rồi nó rơi với tốc độ không đổi khoảng \qty{7}{m/s}, chậm hơn nhiều so với hòn đá. Lực cản ở @sec:drg-air-pushes giải thích điều này, và mục này theo dõi chuyển động rơi từ lúc thả tới khi tốc độ không đổi. Mục này dùng xuyên suốt một quả cầu lông có khối lượng $m = \qty{5.0}{g}$ và thừa số cản $b = \qty{1.0e-3}{kg/m}$, gần với các giá trị của quả cầu lông thật.

## Ba thời điểm của chuyển động rơi

Các lực tác dụng lên quả cầu lông thay đổi ra sao khi nó rơi? Chọn chiều dương hướng xuống. Hai lực tác dụng lên quả cầu lông đang rơi: trọng lượng $F_g = mg$ (@eq:wgt-weight), hướng xuống, và lực cản của không khí $F_D = b v^2$, hướng lên, ngược chiều vận tốc. Trọng lượng giữ nguyên trong khi rơi, nhưng lực cản tăng theo tốc độ. Vì vậy hợp lực hướng xuống, $F_\text{net} = mg - b v^2$, giảm dần khi quả cầu lông nhanh dần. @fig:drg-fall-fbd cho thấy giản đồ lực ở ba thời điểm.

Lúc thả, tốc độ bằng không, nên không có lực cản. Hợp lực là trọng lượng, và gia tốc bằng $g$, như khi rơi tự do. Giữa chừng, ở khoảng \qty{5}{m/s}, lực cản đã tăng tới nửa trọng lượng. Hợp lực bằng nửa trọng lượng, và gia tốc bằng $g/2$: quả cầu lông vẫn nhanh dần, nhưng chậm hơn. Sau đó lực cản bằng trọng lượng, nên hợp lực bằng không, gia tốc bằng không, và tốc độ thôi tăng.

::: figure fig:drg-fall-fbd {fig=s14-11-fall-fbd width=1 interactive=drg-fall}
Giản đồ lực của quả cầu lông đang rơi ở ba thời điểm, các lực vẽ theo cùng một tỉ lệ. (a) Lúc thả: chỉ có trọng lượng. (b) Giữa chừng: lực cản của không khí bằng nửa trọng lượng. (c) Ở tốc độ giới hạn: lực cản bằng trọng lượng. Hãy nhìn mũi tên lực cản dài ra trong khi mũi tên trọng lượng giữ nguyên.
:::

Ở hình cuối, quả cầu lông vẫn chuyển động xuống, nhanh, mà hợp lực tác dụng lên nó bằng không. Đây là định luật 1 (@law:inr-first-law): khi hợp lực bằng không, vận tốc giữ nguyên. Không cần gì đẩy quả cầu lông xuống để giữ nó chuyển động. Trong hình động, bạn thay đổi khối lượng và thừa số cản, và xem các mũi tên và tốc độ thay đổi.

## Tốc độ giới hạn

Khi lực cản của không khí lên vật đang rơi bằng trọng lượng, vật rơi với tốc độ không đổi. Tốc độ đó là **tốc độ giới hạn** của vật, $v_t$. Vật rơi từ trạng thái đứng yên trong không khí lặng nhanh dần tới tốc độ này, rồi giữ gần tốc độ đó. Sự cân bằng của hai lực cho ta tốc độ này.

::: derivation der:drg-terminal-speed (Tốc độ giới hạn)
Vật khối lượng $m$ rơi thẳng xuống trong không khí lặng, và lực cản lên vật theo @eq:drg-quadratic, với $b > 0$. Ở tốc độ giới hạn, hợp lực bằng không, nên lực cản bằng trọng lượng:
$$ b v_t^2 = m g . $$
Chia hai vế cho $b$ để được $v_t^2 = mg/b$. Tốc độ $v_t$ không âm, nên nó là căn bậc hai dương:
$$ v_t = \sqrt{\frac{m g}{b}} . $$ {#eq:drg-terminal}
:::

Công thức nói hai điều mà bạn có thể kiểm tra bằng cốc giấy hay quả bóng. Vật nặng hơn có cùng kích thước và hình dạng, với cùng $b$, có tốc độ giới hạn lớn hơn. Nhưng khối lượng gấp bốn chỉ cho tốc độ gấp đôi, vì có căn bậc hai. Và vật có thừa số cản lớn hơn, như người nhảy dù dang rộng tay, rơi chậm hơn. Với quả cầu lông, @eq:drg-terminal cho \qty{7.00}{m/s}, gần với tốc độ của quả cầu lông thật.

::: example ex:drg-skydiver (Tốc độ giới hạn của người nhảy dù)
Người nhảy dù khối lượng $m = \qty{80}{kg}$, kể cả trang bị, rơi nằm sấp, dang rộng tay và chân. Thừa số cản của cô là $b = \qty{0.25}{kg/m}$. Tìm tốc độ giới hạn của cô.

Dữ kiện: $m = \qty{80}{kg}$, $b = \qty{0.25}{kg/m}$, $g = \const{g}$. Không khí lặng.

Ước lượng: trọng lượng của cô khoảng \qty{800}{N}, và 800 chia 0,25 là 3200. Căn bậc hai của 3200 nhỏ hơn 60 một chút, nên tốc độ giới hạn của cô gần \qty{60}{m/s}.

Theo @eq:drg-terminal,
$$ v_t = \sqrt{\frac{m g}{b}} = \qty{56.03}{m/s} \approx \qty{56.0}{m/s} , $$
tức là khoảng \qty{202}{km/h}.

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2} / (\mathrm{kg/m}) = \mathrm{m^2/s^2}$, và căn bậc hai của nó là $\mathrm{m/s}$.

Kiểm tra: kết quả gần với ước lượng, và người nhảy dù ở tư thế này thực tế rơi với khoảng \qty{200}{km/h} [@ling2016, Section 6.4].
:::

## Chuyển động rơi từng bước

Chuyển động rơi rốt cuộc đạt tới tốc độ giới hạn, nhưng trên đường tới đó, tốc độ tăng ra sao? Các phương trình chuyển động của Chương 3 chỉ đúng khi gia tốc không đổi, còn ở đây gia tốc giảm khi tốc độ tăng. @sec:snd-changing-force đã gặp vấn đề này. Trong một bước thời gian ngắn $\Delta t$, gia tốc gần như không đổi, nên vận tốc thay đổi một lượng $a\,\Delta t$. Làm như vậy lặp đi lặp lại, và bạn theo dõi được cả chuyển động rơi.

Mỗi bước có bốn phần, và bắt đầu với tốc độ $v$ ở đầu bước. Tìm lực cản $b v^2$, rồi hợp lực $mg - b v^2$, rồi gia tốc $a = F_\text{net}/m$ (@law:snd-second-law). Cuối cùng, coi gia tốc này không đổi trong suốt bước: tốc độ ở cuối bước là $v + a\,\Delta t$, và nó mở đầu bước tiếp theo. Bảng cho sáu bước đầu của quả cầu lông, có trọng lượng $mg = \qty{49.05}{mN}$, với $\Delta t = \qty{0.1}{s}$.

| $t$ (s) | $v$ ở đầu bước (m/s) | $F_D$ (mN) | $F_\text{net}$ (mN) | $a$ (m/s²) | $v$ ở cuối bước (m/s) |
| --- | --- | --- | --- | --- | --- |
| 0,0 | 0,00 | 0,00 | 49,05 | 9,81 | 0,98 |
| 0,1 | 0,98 | 0,96 | 48,09 | 9,62 | 1,94 |
| 0,2 | 1,94 | 3,77 | 45,28 | 9,06 | 2,85 |
| 0,3 | 2,85 | 8,11 | 40,94 | 8,19 | 3,67 |
| 0,4 | 3,67 | 13,45 | 35,60 | 7,12 | 4,38 |
| 0,5 | 4,38 | 19,18 | 29,87 | 5,97 | 4,98 |

Bảng giữ mọi chữ số khi tính và chỉ làm tròn số được in ra, nên một bước tính tay có thể khác ở chữ số cuối. Hãy đọc dọc theo các cột: lực cản tăng ngày càng nhanh, hợp lực giảm, và tốc độ tăng ít hơn sau mỗi bước. @fig:drg-steps vẽ mỗi bước thành một cột, chia thành lực cản và hợp lực. Trong hình động, một thanh trượt thêm từng bước một.

::: figure fig:drg-steps {fig=s14-11-steps width=1 interactive=drg-steps}
Phép tính từng bước cho chuyển động rơi của quả cầu lông, với các bước \qty{0.1}{s}, trong hai giây đầu. Mỗi cột cao bằng trọng lượng. Lực cản của không khí ở đầu bước nằm ở trên, và hợp lực nằm ở dưới. Hãy nhìn hợp lực co lại từ bước này sang bước khác khi lực cản tăng.
:::

::: example ex:drg-three-steps (Ba bước tính tay)
Tính ba bước đầu của bảng cho quả cầu lông rơi từ trạng thái đứng yên.

Dữ kiện: $m = \qty{5.0}{g}$, $b = \qty{1.0e-3}{kg/m}$, $\Delta t = \qty{0.1}{s}$, $g = \const{g}$, và tốc độ lúc thả $v_0 = \qty{0}{m/s}$.

Ước lượng: ở mỗi bước, tốc độ tăng ít hơn $g\,\Delta t$ một chút, tức khoảng \qty{1}{m/s}. Vậy sau ba bước, tốc độ nhỏ hơn \qty{3}{m/s} một chút.

Bước 1. Lúc thả không có lực cản, nên gia tốc là $a_0 = g = \qty{9.81}{m/s^2}$, và
$$ v_1 = v_0 + a_0 \Delta t = \qty{0.981}{m/s} . $$

Bước 2. Lực cản là $F_D = b v_1^2 = \qty{0.962}{mN}$, và hợp lực là $F_\text{net} = m g - F_D = \qty{48.09}{mN}$. Khi đó $a_1 = F_\text{net}/m = \qty{9.62}{m/s^2}$, và
$$ v_2 = v_1 + a_1 \Delta t = \qty{1.94}{m/s} . $$

Bước 3. Lúc này $F_D = b v_2^2 = \qty{3.77}{mN}$ và $F_\text{net} = m g - F_D = \qty{45.28}{mN}$. Khi đó $a_2 = F_\text{net}/m = \qty{9.06}{m/s^2}$, và
$$ v_3 = v_2 + a_2 \Delta t = \qty{2.85}{m/s} . $$

Đơn vị: $\mathrm{kg/m} \times \mathrm{m^2/s^2}$ là niutơn; niutơn trên mỗi kilôgam là $\mathrm{m/s^2}$; và $\mathrm{m/s^2} \times \mathrm{s} = \mathrm{m/s}$.

Kiểm tra: kết quả gần với ước lượng và với bảng. Không có không khí, tốc độ sau \qty{0.3}{s} sẽ là \qty{2.94}{m/s}; lực cản đã làm tốc độ giảm đi một chút.
:::

## Đồ thị vận tốc theo thời gian

Tiếp tục như vậy, và các bước vẽ nên cả chuyển động rơi, @fig:drg-vt-curve. Đồ thị bắt đầu với độ dốc $g$, như khi rơi tự do, rồi uốn cong dần khi lực cản tăng. Nó tiến ngày càng gần tới đường $v = v_t$ và không bao giờ cắt đường đó. Sau khoảng \qty{2}{s}, tốc độ của quả cầu lông chỉ còn kém tốc độ giới hạn chưa tới một phần trăm.

::: figure fig:drg-vt-curve {fig=s14-11-vt-curve width=0.9}
Đồ thị vận tốc theo thời gian của quả cầu lông đang rơi. Các chấm lấy từ các bước \qty{0.1}{s}, như trong bảng; đường cong lấy từ các bước \qty{0.001}{s}. Đường nét đứt là tốc độ giới hạn, và đường thẳng xám là chuyển động rơi khi không có không khí. Hãy nhìn các chấm nằm cao hơn đường cong một chút.
:::

Vì sao các chấm nằm cao hơn đường cong? Ở mỗi bước, bảng dùng gia tốc ở đầu bước, giá trị lớn nhất trong bước, vì lực cản tăng trong suốt bước. Vì vậy các bước \qty{0.1}{s} cho tốc độ hơi cao, và bước nhỏ hơn làm sai số này nhỏ đi. Tại $t = \qty{0.6}{s}$, các bước \qty{0.1}{s} cho \qty{4.98}{m/s}, các bước \qty{0.05}{s} cho \qty{4.89}{m/s}, còn các bước \qty{0.001}{s} cho \qty{4.81}{m/s}. Máy tính thực hiện hàng nghìn bước nhỏ trong chớp mắt; đường cong trong hình được vẽ theo cách này.

::: check chk:drg-terminal
1. Vật rơi với tốc độ giới hạn. Hợp lực tác dụng lên vật bằng bao nhiêu, và gia tốc của vật bằng bao nhiêu?
2. Quả bóng khối lượng \qty{0.20}{kg} rơi với tốc độ giới hạn. Tìm lực cản của không khí lên quả bóng.
3. Vật có $m = \qty{0.10}{kg}$ và $b = \qty{0.010}{kg/m}$. Tìm tốc độ giới hạn của vật.
4. Hai quả bóng có cùng kích thước và hình dạng, và quả này có khối lượng gấp bốn quả kia. So sánh tốc độ giới hạn của chúng.
5. Vì sao phép tính từng bước với bước thời gian nhỏ hơn cho kết quả tốt hơn?
:::
