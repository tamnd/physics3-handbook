---
title: Bài tập
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/exercises.md
source_hash: "982b1e84"
translator: agent
reviewed_by: ""
---

## Đồng hồ chuyển động

::: exercise exr:tdl-predict-check {level=1 kind=computation}
Xem lại hai số đếm mà bạn đã viết cho phần dự đoán ở đầu chương. (a) Tính lại chúng với $\gamma$ ứng với $0{,}995c$ và thời gian \qty{6.4}{\micro s}. (b) Frisch và Smith đếm được $408 \pm 9$ muon mỗi giờ ở mực nước biển. Số đếm nào của bạn gần với kết quả đó? (c) Số đếm có sự giãn thời gian ra hơi cao. Dựa vào @sec:tdl-muons-cosmic, hãy giải thích vì sao.
:::

::: exercise exr:tdl-reciprocal {level=2 kind=computation}
Làm lại @ex:tdl-train cho một đoàn tàu chạy với tốc độ $0{,}8c$, với hai đồng hồ A và B của sân ga cách nhau \qty{2.40}{km}. (a) Khi gặp nhau, B và đồng hồ trên tàu chỉ bao nhiêu? (b) Trong hệ quy chiếu của đoàn tàu, đồng hồ A nhích thêm bao nhiêu trong chuyến đi? (c) Trong hệ quy chiếu của đoàn tàu, B nhanh hơn A bao nhiêu? (d) Chứng tỏ rằng tổng của (b) và (c) bằng số đọc của B ở (a).
:::

::: exercise exr:tdl-iss {level=2 kind=estimation}
Một nhà du hành ở \qty{340}{d} trên một trạm vũ trụ bay quanh Trái Đất với tốc độ \qty{7.66}{km/s}. Bỏ qua ảnh hưởng của độ cao, điều mà Chương 12 sẽ bàn. (a) Dùng $\gamma \approx 1 + \beta^2/2$ (@eq:pst-gamma-small) để tìm xem đồng hồ đeo tay của chị ấy chỉ ít hơn một đồng hồ trên mặt đất bao nhiêu. (b) Chị ấy phải ở trên quỹ đạo bao nhiêu năm thì đồng hồ đeo tay của chị ấy chậm hơn một giây?
:::

::: exercise exr:tdl-pion {level=1 kind=computation}
Pion mang điện khi đứng yên có thời gian sống trung bình \qty{26.0}{ns}. Một chùm pion rời bia với tốc độ $0{,}99c$. (a) Tìm thời gian sống trung bình của chúng trong phòng thí nghiệm. (b) Sau khi bay \qty{30}{m}, phần còn lại là bao nhiêu? (c) Nếu pion chuyển động sống lâu bằng pion đứng yên thì phần còn lại là bao nhiêu?
:::

## Muon

::: exercise exr:tdl-fs-errors {level=2 kind=computation}
Dùng các số đếm của Frisch và Smith ở @sec:tdl-muons-cosmic. (a) Cộng sáu lần đo trên đỉnh núi. Tìm giá trị trung bình và sai số $\sqrt{N}/n$ của nó, trong đó $N$ là tổng số lần đếm và $n$ là số lần đo. (b) Làm như vậy với năm lần đo ở Cambridge. (c) Độ tản mát của việc đếm làm mỗi lần đo trên đỉnh núi dao động chừng $\sqrt{563}$. So sánh con số đó với độ lệch chuẩn của sáu lần đo.
:::

::: exercise exr:tdl-fs-gamma {level=2 kind=computation}
Frisch và Smith thấy rằng một phần $0{,}722$ số muon của họ sống sót sau cú rơi \qty{1907}{m}. (a) Lấy $\beta = 1$ và $\tau = \qty{2.211}{\micro s}$, rồi tìm $\gamma$ từ $e^{-1907/(\gamma c \tau)} = 0{,}722$. (b) Sai số của phần sống sót là $0{,}021$. Tìm $\gamma$ ứng với phần sống sót $0{,}70$. (c) Với $\gamma = 1$ thì phần sống sót là bao nhiêu, và từ 563 muon thì số đếm là bao nhiêu?
:::

::: exercise exr:tdl-rossi {level=2 kind=estimation}
Hai trạm của Rossi và Hall ở độ cao \qty{1616}{m} và \qty{3240}{m} so với mực nước biển. (a) Chứng tỏ rằng sau khi rơi qua độ cao $h$, phần muon còn lại là $e^{-h/(\beta\gamma c\tau_\mu)}$. (b) Tìm phần còn lại giữa hai trạm khi $\beta\gamma = 5$ và khi $\beta\gamma = 10$. (c) Tìm cả hai phần đó khi không có sự giãn thời gian. Cặp số nào cho thấy trên đường bay, muon chậm hơn thì phân rã nhanh hơn?
:::

::: exercise exr:tdl-decay-length {level=3 kind=derivation}
(a) Chứng tỏ rằng một hạt có thời gian sống trung bình $\tau$ khi đứng yên đi được trung bình một quãng $\beta\gamma c\tau$ trước khi phân rã. (b) Chứng tỏ rằng $\beta\gamma = p/(mc)$ với một hạt có động lượng $p = \gamma m v$ và khối lượng $m$. (c) Tìm quãng đường trung bình của một muon có $pc = \qty{1}{GeV}$ và $mc^2 = \qty{105.7}{MeV}$. (d) Trong số các muon như vậy sinh ra ở độ cao \qty{15}{km}, phần nào tới được mặt đất?
:::

## Muon trong vòng lưu trữ

::: exercise exr:tdl-ring-time {level=1 kind=computation}
Các muon trong vòng lưu trữ của CERN có thời gian sống trung bình \qty{64.44}{\micro s}. (a) Sau \qty{200}{\micro s}, phần còn lại là bao nhiêu? (b) Trong thời gian đó một muon chạy được bao nhiêu vòng dài \qty{44}{m}? (c) Nếu muon chỉ sống \qty{2.197}{\micro s} thì phần còn lại là bao nhiêu? Cho biết lũy thừa của mười.
:::

## Thanh chuyển động

::: exercise exr:tdl-ship {level=1 kind=computation}
Một con tàu vũ trụ dài \qty{120}{m} trong hệ quy chiếu của chính nó bay ngang qua một trạm vũ trụ với tốc độ $0{,}8c$. (a) Đối với trạm, con tàu dài bao nhiêu? (b) Theo đồng hồ đặt tại một điểm của trạm, con tàu đi qua điểm đó mất bao lâu? (c) Theo các đồng hồ của con tàu thì mất bao lâu? (d) Đồng hồ nào có mặt ở cả hai sự kiện trong (b) và (c), và hai khoảng thời gian liên hệ với nhau thế nào?
:::

::: exercise exr:tdl-two-frames {level=2 kind=computation}
Một muon có năng lượng \qty{1}{GeV} được sinh ra ở độ cao \qty{15}{km} và rơi thẳng xuống. Năng lượng nghỉ của nó là \qty{105.7}{MeV}. (a) Tìm $\gamma$ và $\beta$. (b) Trong hệ quy chiếu của mặt đất, tìm thời gian rơi, thời gian sống trung bình của muon và phần sống sót. (c) Trong hệ quy chiếu của muon, tìm bề dày của lớp không khí, thời gian đi qua nó và phần sống sót. (d) So sánh.
:::

::: exercise exr:tdl-earth {level=2 kind=estimation}
(a) Chứng tỏ rằng khi $v \ll c$, một thanh dài $L_0$ ngắn đi chừng $L_0\beta^2/2$. (b) Trái Đất chuyển động quanh Mặt Trời với tốc độ \qty{29.8}{km/s}. Trong hệ quy chiếu của Mặt Trời, đường kính \qty{12742}{km} của Trái Đất theo phương chuyển động ngắn đi bao nhiêu? (c) Lượng đó bằng bao nhiêu phần của đường kính?
:::

## Máy ảnh thấy gì

::: exercise exr:tdl-terrell-cube {level=1 kind=computation}
Một khối lập phương cạnh \qty{2.0}{m} đi ngang qua một máy ảnh ở xa với tốc độ $0{,}9c$, vuông góc với hướng nhìn. (a) Trong ảnh, mặt gần và mặt sau của nó trông rộng bao nhiêu? (b) Khối lập phương trông như bị xoay đi một góc bao nhiêu? (c) Chứng tỏ rằng hai bề rộng ấy khớp với một khối lập phương cạnh \qty{2.0}{m} đứng yên.
:::

::: exercise exr:tdl-terrell-car {level=2 kind=estimation}
Một chiếc ô tô dài \qty{4}{m} chạy qua một máy ảnh ở xa với tốc độ \qty{30}{m/s}. (a) Theo @eq:tdl-terrell-widths, mặt sau của xe trông rộng bao nhiêu trong ảnh? (b) Xe trông như bị xoay đi một góc bao nhiêu? Hãy tính theo độ. (c) Thành xe phía gần máy ảnh ngắn hơn \qty{4}{m} bao nhiêu? Vì sao trước năm 1959 không ai để ý tới phép xoay Terrell?
:::

## Bài thí nghiệm

::: exercise exr:tdl-lab-time {level=2 kind=computation}
Hai máy dò đếm được 0,28 muon mỗi giây trên mái của @sec:tdl-muon-lab. Khi mỗi chỗ đếm được chừng $N$ muon, sai số của tỉ số các tốc độ đếm là $\sigma_R \approx R\sqrt{2/N}$. (a) Mỗi chỗ phải đếm bao nhiêu muon để hai dự đoán 0,989 và 0,818 cách nhau năm lần sai số? Việc đó mất bao nhiêu giờ ở mỗi chỗ? (b) Muốn thấy độ giảm 0,011 so với 1 mà sự giãn thời gian vẫn để lại, ở mức ba lần sai số, thì cần bao nhiêu muon và bao nhiêu ngày ở mỗi chỗ?
:::

::: exercise exr:tdl-lab-mountain {level=2 kind=computation sim=muons}
Với một máy dò trên đỉnh núi Washington và một máy dò ở mực nước biển, thấp hơn \qty{1907}{m}, chương trình `sims/R1/muons` cho tỉ số 0,771 nếu có sự giãn thời gian và 0,028 nếu không có. Chương trình lấy khối lượng riêng \qty{1.2}{kg/m^3} cho không khí suốt quãng đường xuống. (a) Trên đỉnh núi đếm được 0,28 muon mỗi giây. Trong một giờ, ở mực nước biển đếm được bao nhiêu muon trong mỗi trường hợp? (b) Frisch và Smith tìm được 0,722 cho dải tốc độ hẹp gần $0{,}995c$ của họ. Vì sao tỉ số cho mọi tốc độ lại cao hơn? (c) Chương trình dùng phổ của mực nước biển cho cả đỉnh núi. Phổ thật trên đỉnh núi có nhiều muon chậm hơn, vì ít muon đã phân rã hay dừng lại hơn. Điều đó đẩy tỉ số có sự giãn thời gian theo hướng nào?
:::

::: exercise exr:tdl-lab-floors {level=2 kind=estimation}
Một bạn học sinh làm bài thí nghiệm bên trong một tòa tháp, ở tầng trên cùng và ở tầng trệt. Giữa hai chỗ có 30 sàn bê tông, mỗi sàn dày \qty{20}{cm} và nặng chừng \qty{46}{g/cm^2}. (a) Bao nhiêu mét không khí có khối lượng riêng \qty{1.2}{kg/m^3} nặng bằng chừng ấy? (b) Một muon mất chừng \qty{2}{MeV} khi đi qua mỗi \qty{1}{g/cm^2}. Nó cần năng lượng bao nhiêu để đi qua hết các sàn? (c) Chương trình cho tỉ số 0,40 ngay cả khi có sự giãn thời gian. Bạn ấy sẽ kết luận gì nếu so tỉ số này với các dự đoán cho \qty{100}{m} không khí?
:::

## Độ trễ của ánh sáng và sự giãn thời gian

::: exercise exr:tdl-ticks {level=2 kind=computation}
Một đồng hồ bay thẳng về phía bạn với tốc độ $0{,}6c$, rồi sau khi đi qua thì bay thẳng ra xa. Mỗi nhịp nó phát một chớp sáng, cứ mỗi giây theo thời gian của chính nó một lần. (a) Trong hệ quy chiếu của bạn, nơi các chớp được phát ra, hai chớp liên tiếp cách nhau bao lâu? (b) Trong khoảng thời gian ấy, đồng hồ lại gần thêm một đoạn bằng $v$ nhân với nó. Khi đồng hồ đang lại gần, các chớp tới chỗ bạn cách nhau bao lâu? (c) Khi nó đang ra xa thì cách nhau bao lâu? (d) Bỏ đi thời gian ánh sáng đi đường. Khoảng thời gian còn lại là bao nhiêu, theo cả hai chiều?
:::
