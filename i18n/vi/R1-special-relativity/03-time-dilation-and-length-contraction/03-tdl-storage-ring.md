---
title: Muon trong vòng lưu trữ
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/03-tdl-storage-ring.md
source_hash: "a6c024f1"
translator: agent
reviewed_by: ""
---

Các muon của Frisch và Smith cho hệ số $8{,}8 \pm 0{,}8$, một phép thử chính xác tới chừng 10 phần trăm. Các muon ấy lại bay gần như theo đường thẳng. Một phép thử chính xác hơn, với một đồng hồ chuyển động theo đường cong, đến từ một vòng nam châm ở CERN.

## Vòng lưu trữ ở CERN

Vào những năm 1970, một nhóm ở CERN xây dựng một vòng lưu trữ muon có đường kính \qty{14}{m} [@bailey1977]. Mục đích của vòng là đo mômen từ của muon, nhưng vòng cũng đo được thời gian phân rã của các muon. Một từ trường \qty{1.47}{T} giữ các muon có năng lượng gần \qty{3.1}{GeV} chạy trên một đường tròn (@fig:tdl-ring). Chúng chạy vòng với $\gamma = 29{,}33$, và nhiều muon ở lại trong vòng hàng trăm micrô giây.

::: figure fig:tdl-ring {fig=r1-03-ring width=1}
Vòng lưu trữ muon của CERN [@bailey1977]. Các muon có $\gamma = 29{,}33$ chạy vòng trong một vòng đường kính \qty{14}{m}, được giữ bởi một từ trường \qty{1.47}{T}. Khi một muon phân rã, electron của nó cong vào trong và đập vào một trong các ống đếm đặt quanh mép trong của vòng. Mỗi lần đếm đánh dấu một lần phân rã, kèm thời điểm của nó.
:::

Khi một muon phân rã, electron mà nó sinh ra có động lượng nhỏ hơn, nên từ trường bẻ cong electron mạnh hơn. Electron cong vào trong và đập vào một trong các ống đếm ở phía trong của vòng. Mỗi lần đếm là một lần phân rã, và thời điểm của nó được biết. Khi các muon được lưu trữ chết dần, số lần đếm trong mỗi micrô giây giảm theo @eq:tdl-decay-moving. Khớp hàm mũ với các số đếm cho thời gian sống trung bình của muon trong hệ quy chiếu của vòng (@fig:tdl-ring-decay).

Nhóm nghiên cứu tìm được

$$
\tau^{+} = \qty{64.419}{\micro s} \pm \qty{0.058}{\micro s}, \qquad \tau^{-} = \qty{64.368}{\micro s} \pm \qty{0.029}{\micro s}
$$

với muon dương và muon âm. Muon dương khi đứng yên có $\tau_\mu = \qty{2.197}{\micro s}$, đo bằng các muon bị chặn lại trong vật chất. Vậy sự giãn thời gian dự đoán thời gian sống trong vòng là $29{,}33 \times 2{,}197 = \qty{64.44}{\micro s}$.

::: figure fig:tdl-ring-decay {fig=r1-03-ring-decay width=1}
Số muon còn lại trong vòng theo thời gian, trên thang lôgarit, tính từ định luật phân rã. Đường liền: thời gian sống trung bình $\gamma\tau_\mu = \qty{64.4}{\micro s}$, như đã đo được [@bailey1977]. Đường nét đứt: thời gian sống trung bình \qty{2.2}{\micro s} khi đứng yên. Theo đường nét đứt, các muon sẽ biến mất sau vài vòng, từ rất lâu trước \qty{100}{\micro s}.
:::

::: example ex:tdl-ring (Thời gian sống của muon trong vòng)
*Bài toán.* Các muon có $\gamma = 29{,}33$ chạy vòng trong vòng lưu trữ. Tìm thời gian sống trung bình của chúng trong hệ quy chiếu của vòng, rồi so với giá trị đo được \qty{64.419}{\micro s}, có sai số \qty{0.058}{\micro s}. Trong một thời gian sống trung bình, một muon đi được bao xa, và quãng đó bằng bao nhiêu vòng của vòng lưu trữ có chu vi \qty{44}{m}?

*Lời giải.* Theo định nghĩa ở @def:tdl-mean-life, thời gian sống trung bình là

$$
\gamma\tau_\mu = 29.33 \times \qty{2.197}{\micro s} = \qty{64.44}{\micro s} .
$$

Thời gian sống đo được nhỏ hơn \qty{0.018}{\micro s}, tức $0{,}3$ phần nghìn. Sai số của phép đo là $0{,}058/64{,}44 = 0{,}9$ phần nghìn, nên hai giá trị phù hợp với nhau. Tốc độ là $\beta = \sqrt{1 - 1/29{,}33^2} = 0{,}99942$. Trong một thời gian sống trung bình, muon đi được $0{,}99942 \times 2{,}998 \times 10^8 \times 64{,}44 \times 10^{-6} = \qty{19.3}{km}$. Quãng đó bằng $19\,300/44 = 440$ vòng.

*Kiểm tra.* Khi đứng yên muon sống \qty{2.2}{\micro s}. Kể cả với tốc độ ánh sáng, trong thời gian đó nó cũng chỉ đi được \qty{660}{m}, tức 15 vòng. Các muon trong vòng đã chạy hàng trăm vòng.
:::

Nhóm nghiên cứu phát biểu kết quả như sau: sự giãn thời gian đúng trong phạm vi 2 phần nghìn, với độ tin cậy 95 phần trăm. Phép thử này chính xác gấp năm mươi lần phép thử trên núi Washington.

## Một đồng hồ chạy theo đường cong

Một muon trong vòng không chuyển động theo đường thẳng. Vận tốc của nó luôn đổi hướng, nên nó có gia tốc hướng vào tâm, độ lớn $v^2/r$. Với $v = 0{,}99942c$ và $r = \qty{7.0}{m}$,

$$
a = \frac{v^2}{r} = \frac{(0.99942 \times 2.998 \times 10^8)^2}{7.0} = \qty{1.3e16}{m/s^2} ,
$$

gấp chừng $10^{15}$ lần gia tốc rơi tự do. Trong hệ quy chiếu của muon, gia tốc còn lớn hơn nữa, gấp $\gamma^2$ lần, tức chừng $10^{18}\,g$. Chương 12 cho thấy hệ số này từ đâu mà có.

Thế nhưng thời gian sống đo được khớp với $\gamma\tau_\mu$, thời gian sống mà riêng tốc độ dự đoán, tới một phần nghìn. Gia tốc $10^{18}\,g$ không làm thay đổi nhịp đồng hồ của muon. Nhịp của một đồng hồ phụ thuộc vào tốc độ của nó, chứ không phụ thuộc vào gia tốc. Điều này được gọi là giả thuyết đồng hồ. Đó là một sự thật thực nghiệm, không phải hệ quả của hai tiên đề, và vòng lưu trữ kiểm chứng nó.

Nhờ giả thuyết này, có thể tính thời gian của một đồng hồ trên đường đi bất kì bằng cách cộng các đoạn ngắn. Trên mỗi đoạn ngắn, đồng hồ chuyển động với tốc độ gần như không đổi, và nó chạy chậm đi theo hệ số $\gamma$ của tốc độ ấy. Chương 6 dùng cách này để tìm thời gian trên đồng hồ của người anh em sinh đôi đi xa rồi quay về. Gia tốc có làm thay đổi các đồng hồ thật nếu nó đủ lớn để làm hỏng chúng. Một đồng hồ quả lắc ngừng chạy khi rơi tự do, và một chiếc đồng hồ đeo tay vỡ khi bị va đập. Muon không có bộ phận nào để hỏng, nên vẫn giữ đúng nhịp ở $10^{18}\,g$.

::: check chk:tdl-ring
1. Vòng lưu trữ giữ các muon có $\gamma = 29{,}33$. Nếu muon chuyển động sống lâu bằng muon đứng yên, vòng sẽ đo được thời gian sống trung bình là bao nhiêu?
2. Pion đứng yên có thời gian sống trung bình \qty{26.0}{ns}. Một chùm pion có $\gamma = 20$. Thời gian sống trung bình của chúng trong phòng thí nghiệm là bao nhiêu?
3. Vì sao nhóm nghiên cứu nói rằng kết quả của họ kiểm chứng giả thuyết đồng hồ?
:::
