---
title: Ánh sáng mang động lượng
source: content/Q1-modern-physics/02-light-and-fast-particles/01-fst-momentum-of-light.md
source_hash: "1f1d1b58"
translator: agent
reviewed_by: ""
---

Hãy đưa bàn tay ra dưới nắng. Bạn thấy da ấm lên, nhưng không thấy bị đẩy. Vậy mà ánh sáng có đẩy, dù nó không có khối lượng. E1 đã tìm ra lực đẩy này từ các phương trình Maxwell (@sec:emw-momentum). Điện trường của sóng làm các điện tích trên bề mặt chuyển động, rồi từ trường của chính sóng đó đẩy các điện tích đang chuyển động ấy về phía trước. Lực đẩy rất nhỏ, và ở đây ta tìm xem nó nhỏ đến mức nào. Ta viết kết quả cho một xung và cho một chùm sáng, rồi tính lực đẩy của ánh sáng Mặt Trời và của laser. Sau đó ta kể lại những phép đo đầu tiên, và cánh buồm đầu tiên bay nhờ lực đẩy của ánh sáng Mặt Trời.

## Động lượng của một xung

Bắt đầu với một xung ánh sáng trong chân không, hình dạng và màu bất kì, mang năng lượng $E$. Theo @eq:emw-momentum nó mang động lượng

$$
p = \frac{E}{c}
$$ {#eq:fst-light-momentum}

theo hướng truyền. Hệ thức đúng cho từng phần của xung. Vì thế nó đúng cho một chớp sáng ngắn và cho một chùm dài, và ở Chương 4 nó đúng cho từng photon. Hệ thức này đúng trong chân không. Trong vật liệu, ánh sáng và các điện tích của vật liệu chia nhau động lượng. Chia như thế nào là chuyện khó hơn, và cuốn sách này không cần đến.

Động lượng của ánh sáng nhỏ vì $c$ lớn. Một xung $\qty{1}{J}$ có động lượng $\qty{1}{J}/\const{c} = \qty{3.34e-9}{kg.m/s}$. Một viên bi $\qty{1}{g}$ có động lượng đó khi chuyển động với tốc độ $\qty{3.3}{\mu m/s}$.

Khi xung chạm vào một bề mặt, bề mặt nhận một phần động lượng của xung. Mặt đen hấp thụ ánh sáng và nhận toàn bộ động lượng $p$. Gương nhận nhiều hơn. Nó hắt ánh sáng trở lại với động lượng $-p$, nên gương nhận $2p$, @fig:fst-wave-push. Bề mặt hấp thụ một phần ánh sáng và phản xạ phần còn lại thì nhận một lượng nằm giữa $p$ và $2p$.

::: figure fig:fst-wave-push {fig=q1-02-wave-push width=1}
Một xung có động lượng $p$ chiếu vuông góc vào một bề mặt. Trái: một tấm đen hấp thụ nó và nhận động lượng $p$. Phải: một gương phản xạ nó; động lượng của ánh sáng đổi từ $p$ thành $-p$, nên gương nhận $2p$.
:::

## Lực của một chùm sáng

Đèn hay laser không chỉ phát một xung. Chúng chiếu sáng liên tục, nên điều ta cần là một lực đều. Giả sử chùm sáng mang công suất $P$, tức năng lượng trong mỗi đơn vị thời gian. Trong thời gian $\Delta t$ chùm mang đến năng lượng $P\,\Delta t$ và động lượng $P\,\Delta t/c$. Lực lên bề mặt là động lượng mà bề mặt nhận trong mỗi đơn vị thời gian. Vậy với chùm chiếu vuông góc vào bề mặt, lực lên mặt đen và lực lên gương là

$$
F = \frac{P}{c}, \qquad F = \frac{2P}{c}.
$$ {#eq:fst-light-force}

Các lực này đúng khi ánh sáng truyền trong chân không và bề mặt hấp thụ hết hoặc phản xạ hết ánh sáng. Bề mặt cũng phải chuyển động chậm hơn ánh sáng rất nhiều. Nếu chùm chiếu vào gương dưới góc $\theta$ so với pháp tuyến, lực sẽ nhỏ hơn. Chỉ thành phần động lượng dọc theo pháp tuyến đổi chiều, và lực bằng $(2P/c)\cos\theta$ dọc theo pháp tuyến. Với chùm có cường độ $I$ chiếu lên diện tích $A$, $P = IA$, và lực trên mỗi đơn vị diện tích là áp suất bức xạ của @eq:emw-pressure.

::: example ex:fst-sunlight-mirror (Ánh sáng Mặt Trời trên một gương)
Bên trên khí quyển, ở khoảng cách từ Trái Đất đến Mặt Trời, ánh sáng Mặt Trời có cường độ $I = \qty{1361}{W/m^2}$ [@kopp2011]. Tìm lực lên một gương $\qty{1}{m^2}$ hướng về phía Mặt Trời, và lên một tấm đen cùng kích thước.

Công suất trên gương là $P = IA = \qty{1361}{W}$. Theo @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1361}{W}/\const{c} = \qty{9.08e-6}{N}$. Tấm đen nhận một nửa, $\qty{4.54e-6}{N}$. Lực lên gương bằng trọng lượng của một khối lượng $\qty{9.08e-6}{N}/\const{g} = \qty{0.93}{mg}$, một hạt cát.
:::

::: example ex:fst-laser-pulse (Một xung laser)
Một laser gửi một xung $\qty{1.0}{J}$ trong $\qty{1.0e-9}{s}$ lên một lá đen $\qty{1.0}{g}$ treo tự do. Tìm động lượng của xung, lực trung bình trong thời gian của xung, và tốc độ của lá sau đó.

Theo @eq:fst-light-momentum, $p = \qty{1.0}{J}/\const{c} = \qty{3.3e-9}{kg.m/s}$. Lực trung bình là $p/\Delta t = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-9}{s} = \qty{3.3}{N}$, trọng lượng của một khối lượng $\qty{340}{g}$. Lá nhận toàn bộ động lượng, nên tốc độ của nó là $p/m = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-3}{kg} = \qty{3.3e-6}{m/s}$. Lực lớn, nhưng nó chỉ tác dụng trong một thời gian ngắn. Năng lượng của xung cũng làm nóng lá.
:::

## Phép đo lực đẩy

Có thể bạn đã thấy chiếc máy đo bức xạ đồ chơi: một bóng thuỷ tinh có các cánh đen ở một mặt và sáng ở mặt kia. Dưới nắng nó quay, với các mặt đen chạy ra xa ánh sáng. Trông như ánh sáng đẩy nó, nhưng nó lại quay ngược chiều. Lực đẩy của ánh sáng lớn hơn ở mặt sáng, mặt phản xạ. Lực làm đồ chơi quay đến từ chất khí trong bóng. Các phân tử khí chạm vào mặt ấm của cánh bật ra với tốc độ lớn hơn, nên chúng đẩy cánh. Cũng vì chất khí này mà lực đẩy của ánh sáng khó đo. Maxwell tiên đoán áp suất ánh sáng năm 1873, và phép đo phải chờ 28 năm. Lực đẩy của ánh sáng nhỏ, còn bề mặt ấm trong chất khí lại chịu lực đẩy lớn hơn từ chất khí.

::: experiment xp:fst-nichols-hull (Áp suất của ánh sáng, 1901 đến 1903)
Ba nhà vật lí đã đo lực đẩy của ánh sáng bằng cân xoắn [@lebedev1901; @nichols1903]. Pyotr Lebedev đo ở Moskva năm 1901, còn Ernest Nichols và Gordon Hull đo ở Đại học Dartmouth năm 1901 và 1903. Các cánh mỏng treo trên một sợi mảnh trong bình thuỷ tinh kín, @fig:fst-nichols-hull. Ánh sáng từ đèn hồ quang chiếu vào một cánh và làm cân quay một góc nhỏ. Một gương gắn trên sợi và một thước chia độ đặt xa giúp nhìn thấy góc này. Công suất của chùm được đo riêng, từ tốc độ nóng lên của một vật hấp thụ màu đen. Cái khó là lực đẩy của chất khí. Lebedev làm nó nhỏ đi bằng cách hút bình đến chân không cao. Nichols và Hull chọn áp suất không khí thật cẩn thận, và chỉ cho ánh sáng tác dụng vài giây, trước khi chất khí kịp tác dụng nhiều. Họ tìm được đúng áp suất Maxwell đã tiên đoán, trong phạm vi sai số của phép đo.
:::

::: figure fig:fst-nichols-hull {fig=q1-02-nichols-hull width=0.8}
Một hình vẽ phác, không đúng tỉ lệ, của cân xoắn của Nichols và Hull. Ánh sáng trên một cánh làm cân quay một góc nhỏ. Một chùm mảnh phản xạ từ gương nhỏ trên sợi cho thấy góc đó trên một thước chia độ ở xa.
:::

Vậy các lực này rất nhỏ. Theo @eq:fst-light-force, chùm $\qty{1}{W}$ chiếu lên gương cho lực $\qty{6.7e-9}{N}$, bằng trọng lượng của khối lượng $\qty{0.68}{\mu g}$. Dù vậy, ngày nay áp suất ánh sáng Mặt Trời là một trong các lực phải đưa vào khi tính quỹ đạo của vệ tinh và tàu thăm dò vũ trụ.

## Buồm Mặt Trời

Trong không gian không có chất khí nào đẩy, còn lực đẩy của ánh sáng Mặt Trời tác dụng suốt nhiều năm. Vì thế một gương lớn và nhẹ trong không gian có thể chuyển động nhờ lực đẩy của ánh sáng Mặt Trời. Gương như vậy gọi là buồm Mặt Trời. Năm 2010 cơ quan vũ trụ Nhật Bản JAXA phóng buồm IKAROS về phía Sao Kim [@tsuda2011]. Cánh buồm hình vuông, mỗi cạnh $\qty{14}{m}$. Đó là một màng chất dẻo dày chưa đến một phần trăm milimét, và con tàu tự quay để giữ buồm phẳng. Qua nhiều tháng, lực đẩy của ánh sáng Mặt Trời đã thay đổi tốc độ và đường đi của tàu. IKAROS là con tàu đầu tiên cho thấy buồm hoạt động được giữa các hành tinh.

::: figure fig:fst-sail {fig=q1-02-sail width=0.8 interactive=light-push}
Một cánh buồm phản xạ ánh sáng Mặt Trời. Ánh sáng đến từ bên trái và đi ra theo hướng phản xạ gương. Cánh buồm nhận hiệu của hai động lượng, nên lực vuông góc với cánh buồm. Trong bản động, bạn chọn công suất của chùm sáng, khối lượng của cánh buồm và góc tới của chùm. Bạn đọc lực và tốc độ sau một ngày.
:::

Lực của ánh sáng lên gương luôn vuông góc với gương. Cánh buồm hướng thẳng về Mặt Trời nhận toàn bộ lực $2P/c$ dọc theo ánh sáng Mặt Trời. Cánh buồm nghiêng nhận lực nhỏ hơn. Lực này vuông góc với cánh buồm, nên nghiêng so với ánh sáng Mặt Trời, @fig:fst-sail, và nhờ vậy cánh buồm lái được hướng. E1 đã tính lực lên cánh buồm $\qty{200}{m^2}$ hướng về Mặt Trời, $\qty{1.82e-3}{N}$ (@ex:emw-solar-sail). Lực lên IKAROS nhỏ hơn, vì màng không phản xạ hết ánh sáng và cánh buồm không luôn hướng thẳng về Mặt Trời.

::: example ex:fst-laser-sail (Một cánh buồm được đẩy bằng laser)
Một laser trên mặt đất gửi một chùm $\qty{1.0}{kW}$ vuông góc lên một cánh buồm gương có khối lượng $\qty{1.0}{kg}$ trong không gian. Coi cánh buồm đứng yên lúc đầu và công suất không đổi trong một ngày. Tìm lực và tốc độ sau một ngày.

Theo @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1.0e3}{W}/\const{c} = \qty{6.67e-6}{N}$. Gia tốc là $F/m = \qty{6.67e-6}{m/s^2}$, và sau $\qty{86400}{s}$ tốc độ là $\qty{0.58}{m/s}$. Với chùm có công suất cố định, tốc độ sau một thời gian cho trước tăng theo $1/m$. Vì vậy các dự án buồm đẩy bằng laser dùng những cánh buồm chỉ nặng vài gam.
:::

Mọi điều trên đều giả thiết cánh buồm chuyển động chậm hơn ánh sáng rất nhiều. Cánh buồm chạy ra xa với tốc độ gần $c$ nhận ánh sáng có công suất nhỏ hơn và năng lượng mỗi xung nhỏ hơn. Đây là một kết quả của thuyết tương đối, và cuốn R1 sẽ suy ra nó.

::: check chk:fst-momentum-of-light
1. Một xung $\qty{3}{J}$ mang động lượng bao nhiêu?
2. Vì sao một gương nhận động lượng gấp đôi động lượng mà một tấm đen nhận từ cùng một ánh sáng?
3. Một máy đo bức xạ đồ chơi quay theo chiều nào dưới ánh sáng Mặt Trời, và vì sao điều này không cho thấy lực đẩy của ánh sáng?
:::
