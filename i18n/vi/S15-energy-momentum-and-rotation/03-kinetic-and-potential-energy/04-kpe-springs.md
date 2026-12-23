---
title: Thế năng đàn hồi
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/04-kpe-springs.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ấn quả bóng xuống ống của bệ phóng lò xo đồ chơi, nén lò xo lại, rồi thả tay. Quả bóng vọt ra rất nhanh, dù tay bạn không hề chạm vào nó khi nó chạy dọc ống. Động năng của quả bóng từ đâu mà có? Động năng đó đến từ lò xo bị nén. Mục này tìm năng lượng mà lò xo bị kéo giãn hay bị nén tích trữ được.

## Công được tích trữ trong lò xo

Chương 2 đã tìm công kéo giãn chậm lò xo từ chiều dài tự nhiên (@sec:wrk-graphs). Lực kéo tăng theo $F = k x$, và công là diện tích tam giác dưới đường thẳng, @eq:wrk-spring. Lò xo không làm mất công này. Thả tay ra, lò xo kéo vật trở lại và trả lại công đó. Lò xo tuân theo định luật Hooke trả lại toàn bộ công, miễn là không có gì cọ xát.

Vậy lò xo bị kéo giãn tích trữ năng lượng, sẵn sàng thực hiện công lên bất cứ vật gì nó kéo. Ta gọi kho năng lượng này là **thế năng đàn hồi**. Với lò xo có độ cứng $k$, bị kéo giãn hay bị nén đoạn $x$ so với chiều dài tự nhiên,
$$ U_s = \tfrac12 k x^2 . $$ {#eq:kpe-spring}

Quy tắc này đúng với lò xo tuân theo định luật Hooke, @eq:spr-hooke, trên toàn bộ khoảng từ 0 tới $x$. Quá giới hạn tỉ lệ, đồ thị lực theo độ giãn bị cong (@sec:spr-hooke). Khi đó vùng dưới đồ thị không còn là tam giác, và @eq:kpe-spring cho năng lượng sai. Niutơn trên mét nhân mét bình phương cho niutơn mét, tức là jun, đơn vị của mọi dạng năng lượng.

Lò xo xoắn tuân theo định luật Hooke cả khi giãn lẫn khi nén thì có cùng độ cứng $k$ khi bị nén. Vậy độ nén \qty{2}{cm} tích trữ năng lượng bằng độ giãn \qty{2}{cm}. Bình phương trong @eq:kpe-spring làm năng lượng tăng nhanh. Độ nén gấp đôi tích trữ năng lượng gấp bốn, và độ nén gấp ba tích trữ năng lượng gấp chín.

Thế năng đàn hồi có mức không mà không ai cần chọn. Ở chiều dài tự nhiên, lò xo không có thế năng đàn hồi. Mọi độ giãn hay độ nén, theo chiều nào cũng vậy, đều thêm vào một ít. Thế năng trọng trường thì khác, vì bạn chọn mức không của nó (@sec:kpe-gravity). Khi lò xo trở dần về chiều dài tự nhiên, nó thực hiện công dương lên vật. Thế năng đàn hồi giảm đúng bằng lượng công đó.

## Bệ phóng đồ chơi

Bệ phóng lò xo biến thế năng đàn hồi thành động năng, @fig:kpe-launcher. Khi bạn giữ quả bóng, lò xo bị nén tích trữ $U_s$ và quả bóng không có động năng. Sau khi bạn thả tay, lò xo đẩy quả bóng dọc theo ống cho tới khi lò xo trở về chiều dài tự nhiên. Ở đó quả bóng rời lò xo, mang theo dưới dạng động năng phần năng lượng mà lò xo đã nhả ra.

::: figure fig:kpe-launcher {fig=s15-03-launcher width=1 interactive=kpe-spring}
Bệ phóng lò xo đặt nằm ngang trên bàn. (a) Một cái chốt giữ quả bóng tựa vào lò xo bị nén một đoạn $x$; cột cho biết thế năng đàn hồi $U_s$. (b) Lò xo đã trở về chiều dài tự nhiên, và quả bóng rời đi với tốc độ $v$. Cột động năng $K$ của quả bóng cao bằng cột lúc trước.
:::

Trong hình động của @fig:kpe-launcher, một thanh trượt đặt độ nén, và $U_s$ cùng tốc độ phóng thay đổi theo.

::: example ex:kpe-launcher (Tốc độ phóng của đồ chơi)
Bệ phóng đồ chơi nằm ngang có lò xo $k = \qty{400}{N/m}$. Bạn nén lò xo \qty{5.0}{cm} sau quả bóng \qty{50}{g} rồi thả tay. (a) Tìm thế năng đàn hồi tích trữ trong lò xo. (b) Tìm tốc độ của quả bóng khi rời bệ phóng.

Dữ kiện: $k = \qty{400}{N/m}$; $x = \qty{0.050}{m}$; $m = \qty{0.050}{kg}$. Ta bỏ qua khối lượng của lò xo và lực ma sát trong ống. Bệ phóng nằm ngang, nên độ cao của quả bóng không đổi.

Ước lượng: lực đẩy của lò xo giảm từ $k x = \qty{20}{N}$ về 0 trên \qty{5}{cm}. Trung bình khoảng \qty{10}{N}, nên lò xo thực hiện công khoảng \qty{0.5}{J}. Quả bóng \qty{50}{g} có \qty{0.5}{J} thì $v^2 = 2 \times 0{,}5 / 0{,}05 = 20$ trong đơn vị SI, nên $v$ nằm giữa 4 và \qty{5}{m/s}.

*Thế năng đàn hồi.* Theo @eq:kpe-spring, @fig:kpe-ex-launcher,
$$ U_s = \tfrac12 k x^2 = \tfrac12 \times \qty{400}{N/m} \times (\qty{0.050}{m})^2 = \qty{0.50}{J} . $$

*Tốc độ.* Quả bóng bắt đầu từ trạng thái đứng yên, và toàn bộ $U_s$ biến thành động năng của nó, nên $\tfrac12 m v^2 = U_s$. Khi đó
$$ v = \sqrt{\frac{2 U_s}{m}} = \sqrt{\frac{2 \times \qty{0.50}{J}}{\qty{0.050}{kg}}} = \qty{4.472}{m/s} \approx \qty{4.5}{m/s} . $$

Đơn vị: jun trên kilôgam là mét bình phương trên giây bình phương, và căn bậc hai cho mét trên giây.

Kiểm tra: thay $U_s = \tfrac12 k x^2$ vào công thức tốc độ, ta được $v = x \sqrt{k/m}$. Khi không nén, quả bóng không chuyển động. Lò xo cứng hơn cho quả bóng nhanh hơn, còn quả bóng nặng hơn rời đi chậm hơn. Độ nén gấp đôi, \qty{10}{cm}, cho tốc độ gấp đôi, \qty{8.944}{m/s}.
:::

::: figure fig:kpe-ex-launcher {fig=s15-03-ex-launcher width=0.9}
Lực đẩy của lò xo ở @ex:kpe-launcher lên quả bóng theo độ nén. Lực đẩy bằng \qty{20}{N} ở độ nén \qty{0.050}{m}. Tam giác tô màu dưới đường thẳng có diện tích \qty{0.50}{J}, chính là thế năng đàn hồi của lò xo bị nén.
:::

Bệ phóng thật cho tốc độ nhỏ hơn \qty{4.5}{m/s} một chút. Các vòng lò xo cũng chuyển động, nên chúng lấy đi một phần năng lượng, và lực ma sát trong ống lấy thêm một ít. Hướng bệ phóng lên trên, thì quả bóng còn đi lên vài xentimét trước khi rời bệ phóng. Các biểu đồ cột năng lượng ở @sec:kpe-bar-charts theo dõi phần năng lượng đó.

## Bạt nhún

Bạt nhún là bệ phóng lò xo cỡ lớn dành cho người. Khi người nhảy tiếp đất, mặt bạt lún xuống và các lò xo quanh mép bạt giãn ra. Người nhảy chậm lại, và động năng mà người nhảy mất đi chuyển vào các lò xo bị giãn dưới dạng thế năng đàn hồi. Ở điểm thấp nhất, người nhảy dừng lại trong chốc lát, và các lò xo có thế năng lớn nhất trong lần nảy đó. Rồi các lò xo kéo mặt bạt lên lại, và thế năng đàn hồi lại biến thành động năng.

Người nhảy cũng hạ xuống và nâng lên khi mặt bạt lún và nảy, nên thế năng trọng trường cũng thay đổi. Vì sao các lần nảy tắt dần khi người nhảy giữ yên người? Mặt bạt thật không trả lại toàn bộ năng lượng mà nó nhận. Vậy mỗi lần nảy thấp hơn lần trước một chút, trừ khi người nhảy đạp chân xuống ở điểm thấp nhất. Chương 4 theo dõi phần năng lượng mà mặt bạt không trả lại.

::: check chk:kpe-springs
1. Lò xo có $k = \qty{250}{N/m}$ bị kéo giãn \qty{0.20}{m} so với chiều dài tự nhiên. Tìm thế năng đàn hồi của lò xo.
2. Độ nén của lò xo bệ phóng tăng gấp ba. Thế năng đàn hồi tăng gấp mấy lần?
3. Hai lò xo bị kéo giãn cùng một đoạn. Lò xo này có độ cứng gấp đôi lò xo kia. Lò xo nào tích trữ nhiều năng lượng hơn, và nhiều hơn mấy lần?
4. Lò xo bị nén có thế năng đàn hồi \qty{0.32}{J} ở độ nén \qty{4.0}{cm}. Tìm độ cứng của lò xo.
5. Nêu hai lí do khiến bệ phóng thật cho quả bóng chậm hơn ở @ex:kpe-launcher.
:::
