---
title: Bài tập
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/exercises.md
source_hash: "fa945b96"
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
