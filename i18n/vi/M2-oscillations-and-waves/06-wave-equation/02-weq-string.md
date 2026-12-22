---
title: Phương trình sóng của một sợi dây
source: content/M2-oscillations-and-waves/06-wave-equation/02-weq-string.md
source_hash: "0bc8ffac"
translator: agent:m1ch10
reviewed_by: ""
---

Hãy gõ vào dây phơi gần một cột: một chỗ nhô chạy dọc theo dây. Kéo dây căng hơn, chỗ nhô chạy nhanh hơn. Thay bằng một sợi dây thừng nặng, căng như cũ, chỗ nhô chạy chậm hơn. Trong mục này, ta tìm hiểu vì sao. @sec:weq-continuum đã thu được phương trình sóng như giới hạn của một chuỗi hạt. Ở đây ta suy ra nó một lần nữa, trực tiếp từ định luật 2 Newton cho một đoạn nhỏ của sợi dây. Cách suy ra này cho thấy phương trình cần những điều kiện nào, và nó cho tốc độ truyền sóng theo hai số mà ta đo được: lực căng và mật độ khối lượng dài. Cuối mục, ta nghiên cứu các sóng trong đó môi trường chuyển động dọc theo phương của sóng.

## Một đoạn dây nhỏ

Ta lấy một sợi [dây lí tưởng]{.idx key="dây!lí tưởng"}, với năm điều kiện. Nó uốn tự do, không có độ cứng riêng. Mật độ khối lượng dài $\mu$ của nó như nhau ở mọi nơi. Lực căng $F_\mathrm{T}$ của nó như nhau tại mọi điểm và không thay đổi khi sợi dây chuyển động. Các độ dốc của nó luôn nhỏ. Và ta bỏ qua trọng lực và không khí. Sợi dây lí tưởng của Chương 4 của M1 (@mod:ideal-rope) không có khối lượng. Ở đây khối lượng là điều cốt yếu: chính nó làm cho sợi dây cần thời gian để chuyển động.

::: derivation der:weq-string (Phương trình sóng của một sợi dây)
Cắt ra đoạn từ $x$ đến $x + \mathrm{d}x$ (@fig:weq-string-piece). Khối lượng của nó là $\mu\,\mathrm{d}x$. Phần dây bên phải kéo đầu phải của đoạn với lực $F_\mathrm{T}$ ở góc $\theta_2$ phía trên phương ngang. Phần dây bên trái kéo đầu trái của đoạn với lực $F_\mathrm{T}$, sang trái, ở góc $\theta_1$ phía dưới phương ngang.

Theo trục $x$, hợp lực là $F_\mathrm{T}\cos\theta_2 - F_\mathrm{T}\cos\theta_1$. Với góc nhỏ, $\cos\theta \approx 1 - \theta^2/2$, nên lực này là bậc hai theo các độ dốc, và ta bỏ nó đi. Đoạn dây chỉ chuyển động sang bên.

Theo trục $y$, hợp lực là $F_\mathrm{T}\sin\theta_2 - F_\mathrm{T}\sin\theta_1$. Với góc nhỏ, $\sin\theta \approx \tan\theta$, và $\tan\theta$ là độ dốc $\partial y/\partial x$ tại đầu đó. Vậy hợp lực là
$$ F_\mathrm{T}\left(\frac{\partial y}{\partial x}\bigg|_{x + \mathrm{d}x} - \frac{\partial y}{\partial x}\bigg|_{x}\right) = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2}\,\mathrm{d}x . $$
Gia tốc của đoạn dây là $\partial^2 y/\partial t^2$. Định luật 2 Newton, khối lượng nhân gia tốc bằng hợp lực, cho $\mu\,\mathrm{d}x\;\partial^2 y/\partial t^2 = F_\mathrm{T}\,\partial^2 y/\partial x^2\,\mathrm{d}x$. Chia cho $\mathrm{d}x$.
:::

::: figure fig:weq-string-piece {fig=m2-06-string-piece width=0.45}
Các lực tác dụng lên một đoạn ngắn của sợi dây, từ $x$ đến $x + \mathrm{d}x$. Phần còn lại của sợi dây kéo mỗi đầu với lực căng $F_\mathrm{T}$ dọc theo dây. Các độ dốc được vẽ lớn hơn mức văn bản cho phép, để có thể thấy các góc. Hãy so sánh các phần thẳng đứng của hai lực kéo.
:::

Kết quả là phương trình sóng của một sợi dây,
$$ \mu\,\frac{\partial^2 y}{\partial t^2} = F_\mathrm{T}\,\frac{\partial^2 y}{\partial x^2} . $$ {#eq:weq-string}
Đó là @eq:weq-wave với
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:weq-speed}
Đây là **tốc độ truyền sóng** của sợi dây. Nó khớp với @sec:weq-continuum, nơi sợi dây xâu hạt có $\kappa a = F_\mathrm{T}$ và $m/a = \mu$. Các đơn vị cũng khớp: $\mathrm{N}/(\mathrm{kg/m}) = (\mathrm{kg\,m/s^2})(\mathrm{m/kg}) = \mathrm{m^2/s^2}$. Một sợi dây căng hơn truyền sóng nhanh hơn, và một sợi dây nặng hơn truyền sóng chậm hơn. Các đoạn của sợi dây chuyển động vuông góc với sợi dây, trong khi hình dạng chuyển động dọc theo nó. Một sóng thuộc loại này là một **sóng ngang**.

Bây giờ hãy trở lại câu hỏi thứ nhất của @fig:weq-predict. Tốc độ chỉ chứa $F_\mathrm{T}$ và $\mu$. Nó không chứa độ cao của xung. Có một cách thứ hai để thấy điều này. Nếu $y(x, t)$ là nghiệm của @eq:weq-string thì $2y(x, t)$ cũng vậy, vì cả hai vế đều tăng gấp đôi. Vậy một xung cao gấp đôi chuyển động theo cùng một cách, với cùng một tốc độ. Xung cao và xung thấp tới bức tường cùng lúc, miễn là các độ dốc của chúng luôn nhỏ.

::: example ex:weq-guitar (Tốc độ trên một dây đàn guitar)
Một [dây thép trơn của đàn guitar]{.idx key="đàn guitar!dây"} có đường kính $d = \qty{0.30}{mm}$ và lực căng $F_\mathrm{T} = \qty{70}{N}$. Khối lượng riêng của thép là $\rho = \qty{7.85e3}{kg/m^3}$. Tìm tốc độ của sóng trên dây, và thời gian một xung đi hết chiều dài dao động \qty{0.65}{m}.

*Lời giải.* Mật độ khối lượng dài bằng khối lượng riêng nhân với diện tích tiết diện:
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7.85e3}{kg/m^3} \times \frac{\pi\,(\qty{0.30e-3}{m})^2}{4} = \qty{5.55e-4}{kg/m} . $$
Khi đó
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} = \sqrt{\frac{\qty{70}{N}}{\qty{5.55e-4}{kg/m}}} = \qty{355}{m/s} . $$
Một xung đi hết chiều dài dao động trong $(\qty{0.65}{m})/(\qty{355}{m/s}) = \qty{1.83e-3}{s}$.

*Kiểm tra.* Tốc độ này vào khoảng tốc độ âm trong không khí, nên một xung trên dây nhanh nhưng không vượt ngoài kinh nghiệm của ta. Chương 8 chỉ ra rằng dây phát âm ở tần số $v/(2L)$, ở đây là $(\qty{355}{m/s})/(\qty{1.30}{m}) = \qty{273}{Hz}$, một nốt ở giữa âm vực của đàn guitar.
:::

@fig:weq-speed-tension cho thấy @eq:weq-speed với ba sợi dây. Trên các [thang logarit]{.idx key="thang logarit"}, mỗi đường là một đường thẳng có độ dốc $1/2$, vì $v$ tỉ lệ với $F_\mathrm{T}^{1/2}$. Các đường thẳng song song, và độ cao của chúng khác nhau một thừa số $1/\sqrt{\mu}$. Để tăng gấp đôi tốc độ trên một sợi dây, bạn cần lực căng gấp bốn.

::: figure fig:weq-speed-tension {fig=m2-06-speed-tension width=0.75}
Tốc độ truyền sóng theo lực căng của ba sợi dây, trên các thang logarit: dây đàn guitar bằng thép của @ex:weq-guitar, sợi dây thừng của bài thực hành và một sợi dây thừng nặng. Các chấm đánh dấu hai ví dụ mẫu. Hãy chú ý rằng ba đường thẳng song song với nhau.
:::

::: example ex:weq-rope-tension (Căng bao nhiêu để có một sóng chậm?)
Một sợi dây thừng nặng có $\mu = \qty{0.20}{kg/m}$. Bạn muốn các xung trên nó chuyển động với tốc độ \qty{10}{m/s}, để bạn có thể theo dõi chúng bằng mắt. Bạn cần lực căng bao nhiêu?

*Lời giải.* Bình phương @eq:weq-speed và giải ra lực căng: $F_\mathrm{T} = \mu v^2 = \qty{0.20}{kg/m} \times (\qty{10}{m/s})^2 = \qty{20}{N}$.

*Kiểm tra.* Trọng lượng của một cái túi \qty{2.0}{kg} là \qty{19.6}{N}, nên một túi nước treo ở đầu sợi dây vắt qua một thanh nhẵn cho lực căng vào khoảng này. Bài thực hành của chương này dùng cách đó.
:::

Cách suy ra đã bỏ qua trọng lực. Một sợi dây treo giữa hai điểm cố định bị võng, và điểm giữa của nó hạ xuống một đoạn $\mu g L^2/(8F_\mathrm{T})$ khi [độ võng]{.idx key="độ võng của sợi dây"} nhỏ. Với dây đàn guitar của @ex:weq-guitar, đoạn này là $\qty{5.55e-4}{kg/m} \times \const{g} \times (\qty{0.65}{m})^2/(8 \times \qty{70}{N}) = \qty{4.1e-6}{m}$. Ở đó trọng lực không đáng kể. Một sợi dây thừng \qty{5}{m} và \qty{1.0}{kg} với lực căng \qty{80}{N} võng \qty{7.7}{cm}, mắt ta thấy được. Một sóng trên nó vẫn tuân theo @eq:weq-string miễn là độ võng nhỏ so với chiều dài, nhưng một sợi dây chùng thì không.

## Sóng dọc

Một [lò xo dài]{.idx key="lò xo!sóng dọc trên"} truyền một loại sóng thứ hai. Hãy đẩy một đầu dọc theo lò xo rồi để nó trở về. Một vùng mà các vòng dồn lại với nhau chạy dọc theo lò xo, như trong @fig:weq-two-kinds (b). Mỗi vòng chuyển động dọc theo lò xo, tiến lên một chút rồi lùi lại. Một sóng trong đó môi trường chuyển động dọc theo phương của sóng là một **sóng dọc**. Gọi $s(x, t)$ là độ dịch chuyển dọc theo lò xo của vòng có vị trí khi đứng yên là $x$.

::: figure fig:weq-two-kinds {fig=m2-06-two-kinds width=1}
Hai loại xung trên một lò xo dài, với một vạch cho mỗi vòng. (a) Các vòng chuyển động vuông góc với lò xo. (b) Các vòng chuyển động dọc theo lò xo. Hãy theo vòng được đánh dấu trong mỗi hình, và tìm chỗ các vòng dồn lại với nhau trong (b).
:::

Chuỗi hạt cho ngay phương trình của nó. Giả sử lò xo có khối lượng $M$, chiều dài $L$, và độ cứng của cả lò xo là $k_\mathrm{s}$. Cắt nó thành $N$ đoạn ngắn có chiều dài $a = L/N$. Mỗi đoạn là một hạt khối lượng $m = M/N$ và một liên kết. Một đoạn ngắn hơn $N$ lần giãn ít hơn $N$ lần dưới cùng một lực, nên độ cứng của nó là $\kappa = Nk_\mathrm{s}$. Lực của một liên kết bằng $\kappa$ nhân với độ biến thiên chiều dài của nó, $\kappa(s_{j+1} - s_j)$, nên mỗi hạt tuân theo @eq:weq-chain với $s$ thay cho $y$. Trong giới hạn liên tục, $\kappa a = k_\mathrm{s}L$ và $\mu = M/L$, và $s(x, t)$ tuân theo phương trình sóng với
$$ v = \sqrt{\frac{\kappa a}{\mu}} = L\sqrt{\frac{k_\mathrm{s}}{M}} . $$ {#eq:weq-spring-speed}

Một thanh cũng là một lò xo. Một đoạn thanh có chiều dài $a$, [suất Young]{.idx key="môđun Young"} $Y$ và diện tích mặt cắt $A_\mathrm{c}$, có độ cứng $\kappa = YA_\mathrm{c}/a$ và khối lượng $m = \rho A_\mathrm{c} a$. Khi đó $\kappa a = YA_\mathrm{c}$ và $\mu = \rho A_\mathrm{c}$, và diện tích bị triệt tiêu:
$$ v = \sqrt{\frac{Y}{\rho}} . $$ {#eq:weq-rod-speed}
Với thép, $Y = \qty{200}{GPa}$ và $\rho = \qty{7.85e3}{kg/m^3}$, nên $v = \sqrt{(\qty{2.00e11}{Pa})/(\qty{7.85e3}{kg/m^3})} = \qty{5050}{m/s}$, vào khoảng 15 lần [tốc độ âm trong không khí]{.idx key="tốc độ âm!trong không khí"}. Âm trong không khí cũng là một sóng dọc. Chương 8 đo tốc độ của nó trong một ống, và M6 suy ra nó.

::: example ex:weq-slinky-wave (Hai tốc độ của một lò xo mềm dài)
Một lò xo mềm dài có khối lượng $M = \qty{0.20}{kg}$ và độ cứng $k_\mathrm{s} = \qty{1.0}{N/m}$. Nó nằm trên một sàn nhẵn, được kéo căng tới $L = \qty{4.0}{m}$. Chiều dài của nó khi không có tải nhỏ so với \qty{4.0}{m}. Tìm tốc độ của một xung dọc và của một xung ngang trên nó.

*Lời giải.* Với xung dọc, @eq:weq-spring-speed cho
$$ v = L\sqrt{\frac{k_\mathrm{s}}{M}} = \qty{4.0}{m} \times \sqrt{\frac{\qty{1.0}{N/m}}{\qty{0.20}{kg}}} = \qty{8.94}{m/s} . $$
Với xung ngang, ta cần lực căng và $\mu$. Độ giãn vào khoảng $L$, nên $F_\mathrm{T} = k_\mathrm{s}L = \qty{4.0}{N}$, và $\mu = M/L = \qty{0.050}{kg/m}$. Khi đó @eq:weq-speed cho $v = \sqrt{(\qty{4.0}{N})/(\qty{0.050}{kg/m})} = \qty{8.94}{m/s}$, cùng một tốc độ.

*Kiểm tra.* Với $F_\mathrm{T} = k_\mathrm{s}L$ và $\mu = M/L$, tốc độ ngang $\sqrt{F_\mathrm{T}/\mu}$ cũng bằng $L\sqrt{k_\mathrm{s}/M}$ khi viết bằng kí hiệu. Vậy hai tốc độ khớp nhau với mọi lò xo mềm bị kéo căng xa hơn nhiều so với chiều dài tự nhiên của nó. Một lò xo có chiều dài tự nhiên \qty{0.10}{m} có $F_\mathrm{T} = k_\mathrm{s}(L - \qty{0.10}{m}) = \qty{3.9}{N}$, và các xung ngang của nó chậm hơn 1,3 phần trăm. Xung của @fig:weq-opening chuyển động với tốc độ này, \qty{0.447}{m} trong mỗi bước \qty{0.05}{s}.
:::

::: check chk:weq-string
1. Bạn tăng gấp đôi lực căng của một sợi dây. Tốc độ truyền sóng thay đổi bao nhiêu lần? Bạn phải thay đổi $\mu$ bao nhiêu lần để có lại tốc độ cũ?
2. Một sợi dây thừng dài \qty{5.0}{m} và nặng \qty{1.0}{kg} được giữ ở lực căng \qty{80}{N}. Một xung mất bao lâu để đi từ đầu này tới đầu kia?
3. Trong @der:weq-string, đoạn dây chỉ chuyển động sang bên. Điều kiện nào của sợi dây lí tưởng làm cho các lực nằm ngang triệt tiêu nhau?
4. Nhôm có $Y = \qty{70}{GPa}$ và $\rho = \qty{2.70e3}{kg/m^3}$. Âm trong một thanh nhôm nhanh hơn hay chậm hơn trong thép?
:::
