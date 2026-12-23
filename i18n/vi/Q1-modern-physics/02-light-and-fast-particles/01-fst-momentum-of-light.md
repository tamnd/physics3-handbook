---
title: Ánh sáng mang động lượng
source: content/Q1-modern-physics/02-light-and-fast-particles/01-fst-momentum-of-light.md
source_hash: "45624988"
translator: agent
reviewed_by: ""
---

Ánh sáng không có khối lượng, nhưng nó đẩy. E1 đã tìm ra lực đẩy từ các phương trình Maxwell: điện trường của một sóng làm chuyển động các điện tích của một bề mặt, và từ trường của cùng sóng đó đẩy các điện tích đang chuyển động về phía trước (@sec:emw-momentum). Mục này viết kết quả cho một xung và cho một chùm, tính lực đẩy của ánh sáng Mặt Trời và của một laser, và mô tả những phép đo đầu tiên và cánh buồm đầu tiên bay nhờ lực đẩy của ánh sáng Mặt Trời.

## Động lượng của một xung

Xét một xung ánh sáng trong chân không, có hình dạng và màu bất kì, mang năng lượng $E$. Theo @eq:emw-momentum nó mang động lượng

$$
p = \frac{E}{c}
$$ {#eq:fst-light-momentum}

theo hướng truyền của nó. Hệ thức đúng cho mỗi phần của xung, nên nó đúng cho một chớp sáng ngắn, cho một chùm dài và, trong Chương 4, cho mỗi photon. Nó đúng trong chân không. Trong một vật liệu, ánh sáng và các điện tích của vật liệu chia nhau động lượng, và sự phân chia đó là một câu hỏi khó hơn mà cuốn sách này không cần đến.

Động lượng của ánh sáng nhỏ vì $c$ lớn. Một xung $\qty{1}{J}$ có động lượng $\qty{1}{J}/\const{c} = \qty{3.34e-9}{kg.m/s}$. Một viên bi $\qty{1}{g}$ có động lượng đó khi chuyển động với tốc độ $\qty{3.3}{\mu m/s}$.

Khi xung chạm vào một bề mặt, bề mặt nhận một phần động lượng của nó. Một mặt đen hấp thụ ánh sáng và nhận toàn bộ động lượng $p$. Một gương gửi ánh sáng trở lại với động lượng $-p$, nên gương nhận $2p$, @fig:fst-wave-push. Một bề mặt hấp thụ một phần ánh sáng và phản xạ phần còn lại nhận một lượng nằm giữa $p$ và $2p$.

::: figure fig:fst-wave-push {fig=q1-02-wave-push width=1}
Một xung có động lượng $p$ chiếu vuông góc vào một bề mặt. Trái: một tấm đen hấp thụ nó và nhận động lượng $p$. Phải: một gương phản xạ nó; động lượng của ánh sáng đổi từ $p$ thành $-p$, nên gương nhận $2p$.
:::

## Lực của một chùm sáng

Một chùm là một dòng ánh sáng dài. Giả sử nó mang công suất $P$, năng lượng trên một đơn vị thời gian. Trong thời gian $\Delta t$ nó mang đến năng lượng $P\,\Delta t$ và động lượng $P\,\Delta t/c$. Lực lên bề mặt là động lượng mà bề mặt nhận trên một đơn vị thời gian. Với một chùm chiếu vuông góc vào bề mặt, lực lên một mặt đen và lực lên một gương là

$$
F = \frac{P}{c}, \qquad F = \frac{2P}{c}.
$$ {#eq:fst-light-force}

Các điều kiện là: ánh sáng truyền trong chân không, bề mặt hấp thụ toàn bộ hoặc phản xạ toàn bộ ánh sáng, và bề mặt chuyển động chậm hơn ánh sáng rất nhiều. Nếu chùm chiếu vào gương dưới góc $\theta$ so với pháp tuyến, chỉ thành phần của động lượng dọc theo pháp tuyến đổi chiều, và lực bằng $(2P/c)\cos\theta$ dọc theo pháp tuyến. Với một chùm có cường độ $I$ trên diện tích $A$, $P = IA$, và lực trên một đơn vị diện tích là áp suất bức xạ của @eq:emw-pressure.

::: example ex:fst-sunlight-mirror (Ánh sáng Mặt Trời trên một gương)
Bên trên khí quyển, ở khoảng cách từ Trái Đất đến Mặt Trời, ánh sáng Mặt Trời có cường độ $I = \qty{1361}{W/m^2}$ [@kopp2011]. Tìm lực lên một gương $\qty{1}{m^2}$ hướng về phía Mặt Trời, và lên một tấm đen cùng kích thước.

Công suất trên gương là $P = IA = \qty{1361}{W}$. Theo @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1361}{W}/\const{c} = \qty{9.08e-6}{N}$. Tấm đen nhận một nửa, $\qty{4.54e-6}{N}$. Lực lên gương bằng trọng lượng của một khối lượng $\qty{9.08e-6}{N}/\const{g} = \qty{0.93}{mg}$, một hạt cát.
:::

::: example ex:fst-laser-pulse (Một xung laser)
Một laser gửi một xung $\qty{1.0}{J}$ trong $\qty{1.0e-9}{s}$ lên một lá đen $\qty{1.0}{g}$ treo tự do. Tìm động lượng của xung, lực trung bình trong thời gian của xung, và tốc độ của lá sau đó.

Theo @eq:fst-light-momentum, $p = \qty{1.0}{J}/\const{c} = \qty{3.3e-9}{kg.m/s}$. Lực trung bình là $p/\Delta t = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-9}{s} = \qty{3.3}{N}$, trọng lượng của một khối lượng $\qty{340}{g}$. Lá nhận toàn bộ động lượng, nên tốc độ của nó là $p/m = \qty{3.3e-9}{kg.m/s}/\qty{1.0e-3}{kg} = \qty{3.3e-6}{m/s}$. Lực lớn, nhưng nó chỉ tác dụng trong một thời gian ngắn. Năng lượng của xung cũng làm nóng lá.
:::

## Phép đo lực đẩy

Maxwell tiên đoán áp suất của ánh sáng năm 1873. Phép đo phải chờ 28 năm, vì lực đẩy của ánh sáng nhỏ và vì một bề mặt ấm trong một chất khí chịu một lực đẩy lớn hơn từ chất khí. Các phân tử khí chạm vào mặt ấm của một cánh rời nó với tốc độ lớn hơn, và chúng đẩy cánh. Đây là lực làm quay chiếc máy đo bức xạ đồ chơi, bóng thuỷ tinh có các cánh đen ở một mặt và sáng ở mặt kia. Dưới ánh sáng Mặt Trời nó quay với các mặt đen chuyển động ra xa ánh sáng. Lực đẩy của ánh sáng lớn hơn ở mặt sáng, mặt phản xạ, nên đồ chơi quay ngược chiều so với một phép đo ánh sáng. Chính chất khí làm nó quay.

::: experiment xp:fst-nichols-hull (Áp suất của ánh sáng, 1901 đến 1903)
Pyotr Lebedev ở Moskva, năm 1901, và Ernest Nichols và Gordon Hull ở Đại học Dartmouth, năm 1901 và 1903, đã đo lực đẩy của ánh sáng trên một cân xoắn [@lebedev1901; @nichols1903]. Các cánh mỏng treo trên một sợi mảnh trong một bình thuỷ tinh kín, @fig:fst-nichols-hull. Ánh sáng từ một đèn hồ quang chiếu vào một cánh và làm cân quay một góc nhỏ, góc này được làm cho nhìn thấy nhờ một gương gắn trên sợi và một thước chia độ ở xa. Công suất của chùm được đo riêng, từ tốc độ nóng lên của một vật hấp thụ đen. Để làm nhỏ lực đẩy của chất khí, Lebedev hút bình đến chân không cao, còn Nichols và Hull chọn áp suất không khí một cách cẩn thận và chỉ cho ánh sáng tác dụng vài giây, trước khi chất khí kịp tác dụng nhiều. Nichols và Hull tìm được áp suất mà Maxwell đã tiên đoán, trong phạm vi sai số của phép đo.
:::

::: figure fig:fst-nichols-hull {fig=q1-02-nichols-hull width=0.8}
Một hình vẽ phác, không đúng tỉ lệ, của cân xoắn của Nichols và Hull. Ánh sáng trên một cánh làm cân quay một góc nhỏ. Một chùm mảnh phản xạ từ gương nhỏ trên sợi cho thấy góc đó trên một thước chia độ ở xa.
:::

Các lực rất nhỏ. Theo @eq:fst-light-force, một chùm $\qty{1}{W}$ trên một gương cho $\qty{6.7e-9}{N}$, trọng lượng của một khối lượng $\qty{0.68}{\mu g}$. Ngày nay áp suất của ánh sáng Mặt Trời là một trong các lực trong các quỹ đạo tính toán của vệ tinh và tàu thăm dò vũ trụ.

## Buồm Mặt Trời

Trong không gian không có chất khí nào đẩy, và lực đẩy của ánh sáng Mặt Trời tác dụng trong nhiều năm. Một buồm Mặt Trời là một gương lớn và nhẹ mà lực đẩy của ánh sáng Mặt Trời làm chuyển động. Năm 2010 cơ quan vũ trụ Nhật Bản JAXA đã phóng buồm IKAROS về phía Sao Kim [@tsuda2011]. Cánh buồm vuông của nó, mỗi cạnh $\qty{14}{m}$, là một màng chất dẻo dày chưa đến một phần trăm milimét, và con tàu tự quay để giữ cho buồm phẳng. Qua nhiều tháng lực đẩy của ánh sáng Mặt Trời đã thay đổi tốc độ và đường đi của nó, và IKAROS là con tàu đầu tiên cho thấy một cánh buồm hoạt động được giữa các hành tinh.

::: figure fig:fst-sail {fig=q1-02-sail width=0.8 interactive=light-push}
Một cánh buồm phản xạ ánh sáng Mặt Trời. Ánh sáng đến từ bên trái và đi ra theo hướng phản xạ gương. Cánh buồm nhận hiệu của hai động lượng, nên lực vuông góc với cánh buồm. Trong bản động, bạn chọn công suất của chùm sáng, khối lượng của cánh buồm và góc tới của chùm. Bạn đọc lực và tốc độ sau một ngày.
:::

Lực của ánh sáng lên một gương luôn vuông góc với gương. Một cánh buồm hướng về phía Mặt Trời nhận toàn bộ lực $2P/c$ dọc theo ánh sáng Mặt Trời. Một cánh buồm nghiêng nhận một lực nhỏ hơn, vuông góc với cánh buồm và do đó nghiêng với ánh sáng Mặt Trời, @fig:fst-sail, và đó là cách một cánh buồm lái hướng. E1 đã tính lực lên một cánh buồm $\qty{200}{m^2}$ hướng về phía Mặt Trời, $\qty{1.82e-3}{N}$ (@ex:emw-solar-sail). Lực lên IKAROS nhỏ hơn, vì màng không phản xạ toàn bộ ánh sáng và cánh buồm không luôn hướng về phía Mặt Trời.

::: example ex:fst-laser-sail (Một cánh buồm được đẩy bằng laser)
Một laser trên mặt đất gửi một chùm $\qty{1.0}{kW}$ vuông góc lên một cánh buồm gương có khối lượng $\qty{1.0}{kg}$ trong không gian. Coi cánh buồm đứng yên lúc đầu và công suất không đổi trong một ngày. Tìm lực và tốc độ sau một ngày.

Theo @eq:fst-light-force, $F = 2P/c = 2 \times \qty{1.0e3}{W}/\const{c} = \qty{6.67e-6}{N}$. Gia tốc là $F/m = \qty{6.67e-6}{m/s^2}$, và sau $\qty{86400}{s}$ tốc độ là $\qty{0.58}{m/s}$. Với một chùm có công suất cố định, tốc độ sau một thời gian cho trước tăng theo $1/m$, vì vậy các dự án buồm đẩy bằng laser dùng những cánh buồm nặng vài gam.
:::

Ở đây cánh buồm chuyển động chậm hơn ánh sáng rất nhiều. Một cánh buồm chuyển động ra xa với tốc độ gần $c$ nhận ánh sáng có công suất nhỏ hơn và năng lượng mỗi xung nhỏ hơn, một kết quả của thuyết tương đối mà cuốn R1 suy ra.

::: check chk:fst-momentum-of-light
1. Một xung $\qty{3}{J}$ mang động lượng bao nhiêu?
2. Vì sao một gương nhận động lượng gấp đôi động lượng mà một tấm đen nhận từ cùng một ánh sáng?
3. Một máy đo bức xạ đồ chơi quay theo chiều nào dưới ánh sáng Mặt Trời, và vì sao điều này không cho thấy lực đẩy của ánh sáng?
:::
