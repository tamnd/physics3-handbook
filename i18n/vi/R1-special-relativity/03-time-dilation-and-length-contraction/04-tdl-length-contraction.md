---
title: Thanh chuyển động thì ngắn lại
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/04-tdl-length-contraction.md
source_hash: "d557b728"
translator: agent
reviewed_by: ""
---

Hãy cùng bay với một muon của Frisch và Smith. Trong hệ quy chiếu của chính nó, nó đứng yên, và giống như mọi muon đứng yên, nó sống trung bình \qty{2.2}{\micro s}. Đồng hồ của nó không chạy chậm. Thế nhưng 72 phần trăm số muon rời đỉnh núi tới được mặt biển. Vậy theo đồng hồ của muon, chuyến đi phải ngắn hơn \qty{6.4}{\micro s} rất nhiều. Câu trả lời là đối với muon, ngọn núi thấp đi.

## Đo một thanh đang chuyển động như thế nào

Độ dài của một thanh đứng yên thì dễ định nghĩa. Đặt một cây thước cạnh nó và đọc vị trí hai đầu. Với một thanh đang chuyển động, hai đầu phải được đánh dấu cùng một lúc, nếu không thanh sẽ dịch đi giữa hai lần đánh dấu. "Cùng một lúc" là theo thời gian của hệ đang đo, tức theo các đồng hồ của hệ đó, đã chỉnh theo quy tắc Einstein. Đánh dấu xong rồi, có thể thong thả đo khoảng cách giữa hai dấu.

::: definition def:tdl-contraction (Sự co độ dài)
Cho một thanh có độ dài $L_0$ trong hệ quy chiếu mà nó đứng yên. Trong một hệ quy chiếu mà thanh chuyển động dọc theo chiều dài của nó với tốc độ $v$, độ dài của thanh là

$$
L = \frac{L_0}{\gamma} = L_0 \sqrt{1 - v^2/c^2} .
$$ {#eq:tdl-contraction}

Vì $\gamma > 1$, thanh dài nhất trong hệ quy chiếu của chính nó. Đó là **sự co độ dài**.
:::

::: derivation der:tdl-contraction (Sự co độ dài suy ra từ sự giãn thời gian)
Cho một thanh dài $L_0$ nằm yên trên sân ga, và một đồng hồ chuyển động dọc theo thanh với tốc độ $v$ (@fig:tdl-rod). Lấy hai sự kiện: đồng hồ đi qua đầu trái, và đồng hồ đi qua đầu phải. Trong hệ quy chiếu của sân ga, đồng hồ đi hết quãng $L_0$, nên khoảng thời gian giữa hai sự kiện là $L_0/v$.

Đồng hồ chuyển động có mặt ở cả hai sự kiện. Theo @eq:tdl-dilation, nó đọc được khoảng thời gian ngắn hơn

$$
\Delta t_0 = \frac{L_0}{\gamma v} .
$$

Bây giờ xét hệ quy chiếu của đồng hồ. Trong hệ này thanh chuyển động ngang qua với tốc độ $v$, vì mỗi hệ thấy hệ kia chuyển động với cùng một tốc độ. Hai đầu thanh lần lượt đi qua đồng hồ, cách nhau một khoảng $\Delta t_0$ trên đồng hồ. Trong khoảng thời gian đó thanh dịch đi một quãng $v\,\Delta t_0$. Đó là độ dài của thanh trong hệ này:

$$
L = v\,\Delta t_0 = \frac{L_0}{\gamma} .
$$

Nếu đánh dấu cùng một lúc ở hai đầu thanh, hai dấu cũng cách nhau đúng quãng đó, vì mọi điểm của thanh chuyển động với cùng một tốc độ.
:::

::: figure fig:tdl-rod {fig=r1-03-rod width=1 interactive=tdl-rod}
Một thanh dài $L_0$ nằm yên trên sân ga, và một đồng hồ chuyển động dọc theo thanh với tốc độ $v = 0{,}6c$. (a) Hệ quy chiếu của sân ga: đồng hồ đi hết thanh trong khoảng thời gian $L_0/v$, còn số đọc của chính nó tăng thêm $L_0/(\gamma v)$. (b) Hệ quy chiếu của đồng hồ: thanh chuyển động sang trái với tốc độ $v$, và hai đầu thanh đi qua đồng hồ cách nhau $L_0/(\gamma v)$. Thanh dài $L_0/\gamma$, ở đây là $0{,}8L_0$.
:::

Đoàn tàu ở @sec:tdl-time-dilation đã cho một ví dụ. Hai đồng hồ A và B đặt cách nhau \qty{1.80}{km} trên sân ga. Đối với đoàn tàu, chúng chuyển động với tốc độ $0{,}6c$, và @eq:tdl-contraction cho khoảng cách giữa chúng là $1{,}80/1{,}25 = \qty{1.44}{km}$. Đó đúng là khoảng cách mà đoàn tàu tìm được từ tốc độ và \qty{8.0}{\micro s} của chuyến đi.

## Độ trễ là chính xác

Chương 2 tìm ra độ trễ $Lv/c^2$ giữa các đồng hồ của một toa tàu chuyển động (@eq:pst-lag) với hai giả thiết. Toa tàu trên sân ga dài bằng trong hệ quy chiếu của chính nó, và các đồng hồ của toa giữ nguyên nhịp. Giờ ta biết cả hai giả thiết đều sai, và hai cái sai bù trừ cho nhau.

::: derivation der:tdl-lag (Độ trễ với đồng hồ chạy chậm và toa tàu ngắn lại)
Một toa tàu có độ dài $L$ trong hệ quy chiếu của chính nó chuyển động với tốc độ $v$ dọc theo sân ga. Ngọn đèn ở giữa toa lóe sáng, và đồng hồ ở mỗi đầu toa được đặt về số không khi ánh sáng tới nó. Trên sân ga, toa dài $L/\gamma$, nên lúc đầu mỗi đầu toa cách đèn $L/(2\gamma)$. Đầu sau tiến lại đón ánh sáng, và ánh sáng tới đó sau $L/(2\gamma)/(c + v)$. Đầu trước chạy ra xa, và ánh sáng tới đó sau $L/(2\gamma)/(c - v)$.

Hiệu của hai thời gian ấy, theo các đồng hồ của sân ga, là

$$
\frac{L}{2\gamma}\left(\frac{1}{c - v} - \frac{1}{c + v}\right) = \frac{L}{2\gamma} \cdot \frac{2v}{c^2 - v^2} = \frac{\gamma L v}{c^2} .
$$

Bước cuối dùng $c^2 - v^2 = c^2/\gamma^2$. Đồng hồ ở đầu sau bắt đầu chạy trước và vẫn chạy trong suốt khoảng thời gian này. Nó chạy chậm hơn, nên chỉ nhích thêm $1/\gamma$ khoảng thời gian đó, tức $\gamma L v/c^2$ chia cho $\gamma$. Khi đồng hồ ở đầu trước bắt đầu từ số không, đồng hồ ở đầu sau chỉ $Lv/c^2$, đúng bằng @eq:pst-lag.
:::

## Bầu khí quyển trong hệ quy chiếu của muon

Muon ở @ex:tdl-fs có $\gamma = 9$. Đối với nó, ngọn núi chuyển động lên với tốc độ $0{,}99381c$, và chiều cao \qty{1907}{m} của núi co lại còn $1907/9 = \qty{212}{m}$. Theo đồng hồ của muon, mặt biển dâng lên hết \qty{212}{m} trong \qty{0.711}{\micro s}. Đó cũng chính là \qty{0.711}{\micro s} mà mặt đất thấy trên đồng hồ chạy chậm của muon. Hai hệ quy chiếu cho cùng một phần sống sót, 72 phần trăm, và cùng một số đếm ở mực nước biển.

::: example ex:tdl-atmosphere (Bầu khí quyển đối với một muon \qty{10}{GeV})
*Bài toán.* Một muon có năng lượng \qty{10}{GeV} được sinh ra ở độ cao \qty{15}{km} và rơi thẳng xuống. Năng lượng nghỉ của nó là \qty{105.7}{MeV}, nên $\gamma = 10\,000/105{,}7 = 94{,}6$. Trong hệ quy chiếu của muon, lớp không khí \qty{15}{km} dày bao nhiêu? Theo đồng hồ của chính nó, muon đi qua lớp đó mất bao lâu? Phần muon như vậy sống sót sau cú rơi là bao nhiêu?

*Lời giải.* Theo @eq:tdl-contraction, đối với muon lớp không khí dày

$$
L = \frac{15\,000}{94.6} = \qty{158.5}{m}
$$

Mặt đất tiến lên với tốc độ gần bằng $c$, nên muon đi qua lớp không khí mất $158{,}5/(2{,}998 \times 10^8) = \qty{0.529}{\micro s}$. Phần sống sót là $e^{-0{,}529/2{,}197} = 0{,}786$.

*Kiểm tra.* Trong hệ quy chiếu của mặt đất, cú rơi kéo dài $15\,000/c = \qty{50.0}{\micro s}$. Muon sống $\gamma\tau_\mu = 94{,}6 \times 2{,}197 = \qty{207.9}{\micro s}$, và @eq:tdl-decay-moving cho $e^{-50{,}0/207{,}9} = 0{,}786$, cùng một phần sống sót.
:::

Trong hệ quy chiếu của mặt đất, muon sống sót vì đồng hồ của nó chạy chậm hơn. Trong hệ quy chiếu của muon, đồng hồ của nó chạy bình thường còn lớp không khí thì mỏng. Hai câu chuyện đồng ý với nhau về mọi thứ đếm được. Cả hai hệ đều đồng ý rằng muon tới được mặt đất, và đồng ý về số mà đồng hồ của chính nó chỉ khi nó tới nơi. Với muon ở @ex:tdl-atmosphere, số đó là \qty{0.529}{\micro s}. Với một muon có $\gamma = 9$, số đó là \qty{5.6}{\micro s} trong cả hai hệ (@fig:tdl-two-frames).

::: figure fig:tdl-two-frames {fig=r1-03-two-frames width=1 interactive=tdl-two-frames}
Cú rơi của một muon có $\gamma = 9$ trong hai hệ quy chiếu. (a) Hệ quy chiếu của mặt đất. Lớp không khí dày \qty{15}{km}, và theo các đồng hồ của mặt đất cú rơi kéo dài \qty{50.3}{\micro s}. Đồng hồ của muon nhích thêm \qty{5.6}{\micro s}. (b) Hệ quy chiếu của muon. Lớp không khí dày \qty{1.67}{km} và chuyển động lên với tốc độ $0{,}994c$. Khi mặt đất tới nơi, đồng hồ của muon cũng lại chỉ \qty{5.6}{\micro s}.
:::

## Không co theo phương vuông góc với chuyển động

Lập luận về chổi sơn ở @sec:pst-light-clock cho thấy một thanh đặt vuông góc với phương chuyển động giữ nguyên độ dài. Hai thanh dựng đứng, mỗi thanh có một chiếc chổi sơn ở đầu, phải đồng ý với nhau về việc có vệt sơn hay không. Lập luận đúng vì hai thanh đi qua nhau tại một chỗ, và cả hai hệ quy chiếu thấy cùng một sự kiện. Theo phương chuyển động thì lập luận không còn đúng. Hai đầu của một thanh ở hai nơi, và các hệ quy chiếu không đồng ý với nhau về những sự kiện nào ở hai nơi xảy ra cùng một lúc.

Vậy một vật chuyển động chỉ ngắn lại theo phương chuyển động. Một quả bóng bay với tốc độ $0{,}866c$, ứng với $\gamma = 2$, chỉ còn dài một nửa theo phương chuyển động, và giữ nguyên bề ngang theo phương vuông góc. Nó là một quả bóng bị dẹt, chứ không phải một quả bóng nhỏ hơn.

Sự co độ dài không ép các nguyên tử của thanh lại gần nhau, và thanh không chịu lực nào. Trong hệ quy chiếu của chính thanh, không có gì thay đổi. Hệ đo thanh đánh dấu hai đầu thanh cùng một lúc theo các đồng hồ của chính nó. Các đồng hồ đó không đồng ý với các đồng hồ của thanh về những gì xảy ra cùng một lúc, nên độ dài khác đi.

::: check chk:tdl-contraction
1. Một thanh dài \qty{1.00}{m} khi đứng yên chuyển động dọc theo chiều dài của nó với tốc độ $0{,}8c$. Trong hệ quy chiếu của phòng thí nghiệm, thanh dài bao nhiêu?
2. Một con tàu vũ trụ dài \qty{100}{m} bay ngang qua Trái Đất với tốc độ $0{,}6c$. Đối với Trái Đất, tàu dài bao nhiêu, và tàu đi qua một điểm trên Trái Đất mất bao lâu?
3. Một khối lập phương cạnh \qty{1.0}{m} chuyển động dọc theo một cạnh của nó với tốc độ $0{,}6c$. Trong phòng thí nghiệm, thể tích của nó là bao nhiêu?
4. Trong @ex:tdl-atmosphere, đối với một muon \qty{1}{GeV} lớp không khí sẽ dày bao nhiêu?
:::
