---
title: "Thực hành: một con lắc trong không khí và trong nước"
source: content/M2-oscillations-and-waves/02-damping/06-dmp-decay-lab.md
source_hash: "7728226e"
translator: agent
reviewed_by: ""
---

Hãy treo một chai cát ướt vào một sợi dây rồi cho nó dao động. Trong không khí, nó đưa qua đưa lại nhiều phút. Khi chai nhúng trong một xô nước, nó dừng lại trong vòng nửa phút. Bài thực hành này ghi lại cả hai sự tắt dần và dùng chúng để kiểm tra các ý của @sec:dmp-energy-q và @sec:dmp-friction-laws. Một điện thoại quay phim mỗi lần đo, và chương trình miễn phí [Tracker]{.idx} đọc các điểm quay lui từ video. Từ biên độ của mỗi lần đưa, bạn tìm $Q$ trong không khí, kiểm tra xem sự mất năng lượng có phải bậc nhất không, và tìm [hệ số cản]{.idx} của chai trong nước. Chu kì cũng thay đổi, và sự thay đổi đó cho thấy phần nước chuyển động cùng chai. @fig:dmp-lab-setup cho thấy cách bố trí.

::: figure fig:dmp-lab-setup {fig=m2-02-lab-setup width=1}
Cách bố trí, đúng tỉ lệ, như điện thoại nhìn thấy. (a) Trong không khí: chai treo trên một sợi dây với tâm của nó ở dưới trục quay $L = \qty{1.00}{m}$, và một lá cờ bằng băng dính trên dây ở dưới trục quay $\ell_\mathrm{f} = \qty{0.60}{m}$. Một cây thước ở ngang tầm lá cờ cho thang đo. Chai được vẽ lúc được thả, lệch sang bên \qty{15}{cm}. (b) Trong nước: một cái xô lớn trên bàn giữ chai ở dưới mặt nước, với cùng trục quay và sợi dây.
:::

## Vì sao dùng một lá cờ

Trong nước, chai khó nhìn thấy, và mặt nước làm lệch ánh sáng đi ra từ nó. Đoạn dây ở trên mặt nước dễ quay phim, nên Tracker theo dõi một lá cờ bằng băng dính màu trên dây. Sợi dây thẳng, nên lá cờ dịch chuyển một phần $\ell_\mathrm{f}/L$ của chuyển động của tâm chai. Mỗi biên độ ở lá cờ được nhân với $L/\ell_\mathrm{f} = 1{,}67$ để được biên độ $A$ của chai. Với $Q$ trong không khí, ngay cả hệ số này cũng không quan trọng. Một hệ số nhân vào mọi biên độ chỉ cộng một hằng số vào $\ln A$ và không làm thay đổi hệ số góc.

::: lab lab:dmp-pendulum-decay (Một con lắc trong không khí và trong nước) {kind=home kit=phone}
*Mục tiêu.* Ghi biên độ của 100 lần đưa của một con lắc trong không khí và của khoảng một chục nửa lần dao động khi quả nặng ở trong nước. Tìm $Q$ trong không khí từ một phép khớp $\ln A$ theo $t$. Từ hình dạng của mỗi bản ghi tắt dần, quyết định xem sự mất năng lượng là bậc nhất hay bậc hai, và tìm hệ số cản của quả nặng trong nước. So sánh chu kì trong không khí và trong nước.

*Dụng cụ.* Một điện thoại quay phim được ít nhất 30 khung hình mỗi giây, và một giá đỡ hay một chồng sách để giữ nó. Chương trình miễn phí Tracker trên một máy tính. Một chai nhựa \qty{0.5}{L} đổ đầy cát ướt và đậy kín. Một sợi dây chắc hay một sợi cước câu cá dài khoảng \qty{1.2}{m}. Một cái móc ở đỉnh khung cửa, hoặc một cán chổi buộc ngang qua hai giá đỡ cao, ở độ cao khoảng \qty{2}{m} trên sàn. Băng dính màu, một cây thước và một thước dây. Một cái xô hay một thùng chứa đồ rộng ít nhất \qty{40}{cm} và cao bên trong ít nhất \qty{40}{cm}, đặt trên một cái bàn vững. Một cân nhà bếp.

*Các bước.*

1. Cân chai đầy, và đo đường kính $d$ và chiều cao $h$ của phần thân tròn của nó.
2. Buộc dây vào cổ chai và vào trục quay, sao cho tâm chai treo ở dưới trục quay $L = \qty{1.00}{m}$. Đo $L$ đến giữa chai.
3. Dán một lá cờ nhỏ bằng băng dính lên dây ở dưới trục quay $\ell_\mathrm{f} = \qty{0.60}{m}$. Dán cây thước lên một giá đỡ sau sợi dây, trong mặt phẳng dao động, ngang tầm lá cờ.
4. Đặt điện thoại trước sợi dây khoảng \qty{1.5}{m}, ống kính ngang tầm lá cờ, vuông góc với mặt phẳng dao động.
5. Lần đo trong không khí. Kéo chai sang một bên \qty{15}{cm}, giữ yên, rồi thả ra mà không đẩy. Quay phim ít nhất \qty{210}{s}.
6. Lần đo trong nước. Đặt xô lên bàn dưới chai, và đổ nước đến khi chai treo dưới mặt nước ít nhất \qty{3}{cm} và còn cách đáy xô một khoảng rõ rệt. Chờ đến khi nước đứng yên. Kéo chai sang bên \qty{8}{cm} rồi thả ra. Quay phim \qty{30}{s}.
7. Trong Tracker, đặt thang đo bằng cây thước và theo dõi lá cờ. Đọc vị trí và thời điểm của mỗi điểm quay lui của lá cờ. Lấy vị trí nghỉ từ những giây cuối của lần đo trong nước, hoặc từ một khung hình tĩnh khi chai đứng yên.
8. Nhân mỗi biên độ của lá cờ với $L/\ell_\mathrm{f}$. Trong không khí, dùng các điểm quay lui ở phía thả; trong nước, dùng các điểm quay lui ở cả hai phía.

::: safety
Để điện thoại, máy tính và mọi dây điện xa cái xô, và lau ngay nước đổ ra: sàn ướt rất trơn. Kiểm tra rằng cái móc và sợi dây chịu được hơn hai lần trọng lượng của chai trước lần đo đầu tiên. Đứng ngoài đường đi của con lắc. Xô đầy nước rất nặng; đổ nước vào ngay tại chỗ đặt xô, và múc nước ra bằng một cái ca trước khi di chuyển xô.
:::
:::

## Phân tích trong không khí

*Số đọc mô phỏng.* Các con số trong mục này và mục sau là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ một mô hình của con lắc, với các sai số ngẫu nhiên, bằng chương trình của bộ dữ liệu `dmp-pendulum-decay`. Số liệu của một lần đo thật cần thay thế chúng, và phần nghi vấn của chương đề nghị một lần đo như vậy. Hãy tự đo và dùng số liệu của chính bạn.

Mô hình lấy một chai $m = \qty{0.950}{kg}$, rộng \qty{6.5}{cm} và cao \qty{20}{cm}, trên một sợi dây với $L = \qty{1.000}{m}$. Trong không khí nó có một sự mất năng lượng bậc nhất nhỏ, $b = \qty{0.0019}{kg/s}$, cho sợi dây bị uốn ở trục quay, và lực cản bậc hai @eq:dmp-quadratic-drag của không khí với $C_\mathrm{D} = 1{,}2$. Mỗi số đọc của lá cờ có một sai số ngẫu nhiên \qty{0.5}{mm}, nên mỗi biên độ của chai có sai số \qty{0.8}{mm}. Bảng dưới đây ghi lại lần chạy mô phỏng trong không khí, cứ mười lần đưa lấy một lần.

| lần đưa $n$ | $t$ (s) | $A$ (mm) | $\ln(A/\unit{mm})$ |
| --- | --- | --- | --- |
| 0 | 0,00 | 150,7 | 5,015 |
| 10 | 20,06 | 141,3 | 4,951 |
| 20 | 40,12 | 133,3 | 4,893 |
| 30 | 60,18 | 126,2 | 4,838 |
| 40 | 80,24 | 119,5 | 4,783 |
| 50 | 100,30 | 114,2 | 4,738 |
| 60 | 120,36 | 109,0 | 4,691 |
| 70 | 140,42 | 105,8 | 4,662 |
| 80 | 160,49 | 98,3 | 4,588 |
| 90 | 180,55 | 94,5 | 4,549 |
| 100 | 200,61 | 91,5 | 4,516 |

Một trăm lần đưa kéo dài \qty{200.61}{s}, nên $T = \qty{2.006}{s}$, chu kì $2\pi\sqrt{L/g}$ của Chương 1. Trong 100 lần đưa, biên độ chỉ giảm từ 151 xuống \qty{92}{mm}. @fig:dmp-lab-traces cho thấy số đọc của cả hai lần chạy.

::: figure fig:dmp-lab-traces {fig=m2-02-lab-traces width=1}
Số đọc mô phỏng của bài thực hành, không phải một phép đo. (a) Biên độ của chai trong không khí ở mỗi cực đại trong 101 cực đại ở phía thả. (b) Biên độ của chai trong nước ở mỗi điểm quay lui trong 13 điểm, ở cả hai phía. Chú ý các thang thời gian khác nhau.
:::

Cả 101 điểm của lần chạy trong không khí, khớp bằng một đường thẳng $\ln A$ theo $t$ trên @fig:dmp-lab-air (a), cho hệ số góc $\qty{-2.544e-3}{1/s}$, với sai số chuẩn $\qty{0.012e-3}{1/s}$. Mỗi điểm có trọng số theo sai số riêng của nó, $0{,}8/A$ trong $\ln A$. Theo @eq:dmp-underdamped, hệ số góc là $-\gamma/2$, nên $\gamma = \qty{5.09e-3}{1/s}$. Với $\omega_0 = 2\pi/T = \qty{3.132}{rad/s}$, @eq:dmp-q cho
$$ Q = \frac{\omega_0}{\gamma} = \frac{\qty{3.132}{rad/s}}{\qty{5.09e-3}{1/s}} \approx 620 . $$
Năng lượng giảm còn $1/e$ trong $\tau = 1/\gamma = \qty{196}{s}$, khoảng 100 lần đưa. Con lắc mất 1 % năng lượng trong mỗi lần đưa.

::: figure fig:dmp-lab-air {fig=m2-02-lab-air width=1}
Số đọc mô phỏng của lần chạy trong không khí, không phải một phép đo. (a) $\ln(A/\unit{mm})$ theo thời gian, với đường thẳng khớp nhất; hệ số góc của nó cho $Q \approx 620$. (b) Các phần dư, $\ln A$ trừ đường thẳng, tính bằng phần nghìn. Các chấm nhỏ là từng lần đưa, và các chấm lớn là trung bình của mười lần đưa. Các phần dư cong thành hình cung: dương ở hai đầu và âm ở giữa.
:::

Phép khớp trông tốt trong @fig:dmp-lab-air (a), nhưng các [phần dư]{.idx} trong (b) không ngẫu nhiên. Chúng dương lúc đầu, âm ở giữa và lại dương ở cuối. Tổng bình phương các phần dư, mỗi phần dư chia cho bình phương sai số của nó, là 180, trong khi một mô hình tốt sẽ cho khoảng 99, số điểm trừ hai. Hình cung cho biết phần biên độ mất đi trong mỗi lần đưa lúc đầu lớn hơn lúc cuối. Một sự mất năng lượng bậc nhất sẽ giữ phần đó không đổi, nên sự mất năng lượng trong không khí không hoàn toàn là bậc nhất.

Để thấy hiệu ứng này lớn đến đâu, hãy khớp riêng từng nửa của lần chạy. Các lần đưa từ 0 đến 50, với biên độ trung bình \qty{131}{mm}, cho giảm lượng lôga $\Lambda = 0{,}00548$, với sai số chuẩn 0,00006, và do đó $Q = \pi/\Lambda = 573$. Các lần đưa từ 50 đến 100, với biên độ trung bình \qty{102}{mm}, cho $\Lambda = 0{,}00474 \pm 0{,}00008$ và $Q = 663$. Hai giá trị của $\Lambda$ chênh nhau 7 lần sai số chuẩn của hiệu của chúng. $Q$ của con lắc trong không khí tăng khi biên độ của nó giảm, như @sec:dmp-friction-laws đã tìm ra với lực cản bậc hai.

Tổng trong @sec:dmp-friction-laws tách sự mất năng lượng thành hai phần. Bỏ qua ma sát khô; khi đó giảm lượng lôga của mỗi nửa là $\Lambda = (\gamma/2 + \kappa\bar{A})\,T$, với $\bar{A}$ là biên độ trung bình của nửa đó. Hai nửa cho hai phương trình với hai ẩn: $\gamma/2 = \qty{0.0011}{1/s}$ và $\kappa = \qty{0.013}{1/(m s)}$, mỗi giá trị có sai số chuẩn khoảng 15 %. Theo @eq:dmp-kappa, $B = 3\pi m\kappa/4\omega_0 = \qty{0.0090}{kg/m}$. Nhìn theo phương chuyển động, chai có diện tích $S = dh = \qty{0.013}{m^2}$, nên @eq:dmp-quadratic-drag cho $C_\mathrm{D} = B/(\tfrac12\rho S) = 1{,}2$ với khối lượng riêng của không khí $\rho = \qty{1.2}{kg/m^3}$. Phần bậc nhất cho $b = m\gamma = \qty{0.0020}{kg/s}$. Mô hình đã đặt vào $C_\mathrm{D} = 1{,}2$ và $b = \qty{0.0019}{kg/s}$, nên phương pháp tìm ra cả hai trong phạm vi sai số của nó. Ở \qty{13}{cm}, phần bậc hai chiếm khoảng 60 % sự mất năng lượng.

## Phân tích trong nước

Trong mô hình, chai trong nước chịu [lực đẩy Archimedes]{.idx} $\rho Vg$, với $V = \qty{0.50}{L}$, và lực cản @eq:dmp-quadratic-drag của nước với cùng $C_\mathrm{D} = 1{,}2$ và $\rho = \qty{1000}{kg/m^3}$, cùng một sự mất năng lượng bậc nhất $b = \qty{0.030}{kg/s}$. Phần nước mà chai đẩy ra cũng phải chuyển động, nên nó cộng thêm vào khối lượng chuyển động. Mô hình lấy **khối lượng kèm theo** này là $m_\mathrm{a} = \rho V = \qty{0.50}{kg}$. Nó bỏ qua thành xô và đoạn dây ở dưới mặt nước. Bảng dưới đây cho tất cả các số đọc mô phỏng.

| nửa lần dao động $n$ | $t$ (s) | $A$ (mm) | $1/A$ (1/m) |
| --- | --- | --- | --- |
| 0 | 0,00 | 80,7 | 12,4 |
| 1 | 1,84 | 49,8 | 20,1 |
| 2 | 3,66 | 35,0 | 28,6 |
| 3 | 5,47 | 26,0 | 38,5 |
| 4 | 7,27 | 23,5 | 42,6 |
| 5 | 9,08 | 21,0 | 47,6 |
| 6 | 10,88 | 16,3 | 61,3 |
| 7 | 12,69 | 14,3 | 69,9 |
| 8 | 14,49 | 13,0 | 76,9 |
| 9 | 16,29 | 11,7 | 85,5 |
| 10 | 18,09 | 11,5 | 87,0 |
| 11 | 19,89 | 10,8 | 92,6 |
| 12 | 21,70 | 9,7 | 103,1 |

Nửa lần dao động đầu tiên lấy đi 38 % biên độ, và những nửa lần sau lấy đi mỗi lúc một ít hơn. @fig:dmp-lab-water (a) cho thấy $\ln A$ khác xa một đường thẳng: đường thẳng khớp nhất lệch khỏi các điểm nhiều lần sai số của chúng. Trong (b), $1/A$ theo $t$ nằm trên một đường thẳng, như @eq:dmp-quadratic-envelope tiên đoán cho lực cản bậc hai. Với mỗi điểm có trọng số theo sai số của nó, hệ số góc là $\kappa = \qty{4.29}{1/(m s)}$, với sai số chuẩn $\qty{0.08}{1/(m s)}$. Các phần dư phân tán ở hai bên đường thẳng mà không có quy luật, và tổng bình phương có trọng số của chúng là 12 với 11 [bậc tự do]{.idx key="bậc tự do!của một phép khớp"}.

::: figure fig:dmp-lab-water {fig=m2-02-lab-water width=1}
Số đọc mô phỏng của lần chạy trong nước, không phải một phép đo. (a) $\ln(A/\unit{mm})$ theo thời gian bị cong, và đường thẳng khớp nhất lệch khỏi hầu hết các điểm. (b) $1/A$ theo thời gian nằm trên một đường thẳng, dấu hiệu của lực cản bậc hai. Hệ số góc của nó là $\kappa = \qty{4.29}{1/(m s)}$.
:::

Mười hai nửa lần dao động kéo dài \qty{21.70}{s}, nên chu kì trong nước là $T_\mathrm{w} = \qty{3.617}{s}$ và $\omega_\mathrm{w} = \qty{1.737}{rad/s}$. Trong @eq:dmp-kappa, khối lượng $m$ là khối lượng chuyển động, trong nước là $m + m_\mathrm{a} = \qty{1.45}{kg}$. Khi đó
$$ B = \frac{3\pi(m + m_\mathrm{a})\kappa}{4\omega_\mathrm{w}} = \qty{8.4}{kg/m} , \qquad C_\mathrm{D} = \frac{B}{\tfrac12\rho S} = 1.3 . $$
Mô hình đã đặt vào 1,2. Phép khớp cao hơn 8 %, vì hai lí do. Thứ nhất, mô hình còn có một phần bậc nhất, và @eq:dmp-quadratic-envelope bỏ qua nó. Khi có phần này, hệ số góc của $1/A$ là $\kappa + \gamma/2A$, và phần bậc nhất cộng thêm khoảng $\qty{0.3}{1/(m s)}$ ở $A = \qty{3}{cm}$. Thứ hai, những nửa lần dao động đầu tiên mất nhiều hơn hẳn phần năng lượng nhỏ mà @der:dmp-quadratic-envelope giả thiết. Bỏ hai điểm đầu chỉ làm $C_\mathrm{D}$ đổi thành 1,26, nên phần bậc nhất là nguyên nhân lớn hơn.

Trong nước, năng lượng mất trong một chu kì không phải là một tỉ lệ cố định, nên không có một $Q$ duy nhất mô tả sự tắt dần. Tốc độ tắt dần của biên độ là $\kappa A$, nên năng lượng tắt dần với tốc độ $2\kappa A$, và $Q$ của một chu kì ở biên độ $A$ là $\omega_\mathrm{w}/2\kappa A$. Nó bằng 2,5 lúc thả, 4 ở \qty{5}{cm} và 20 ở \qty{1}{cm}. Trong không khí, cùng chai đó có $Q \approx 620$.

## Chu kì trong nước

Chu kì trong nước gấp 1,80 lần chu kì trong không khí. Hai hiệu ứng của nước làm nó thay đổi. Lực đẩy Archimedes lấy đi $\rho Vg$ của trọng lượng, nên lực kéo về nhỏ hơn. Khối lượng kèm theo làm khối lượng chuyển động lớn hơn. Một con lắc trong chất lưu cần cả hai hiệu chính [@nelson1986]. Lực kéo về là $(m - \rho V)g\,x/L$, và khối lượng chuyển động là $m + m_\mathrm{a}$. Vậy
$$ \frac{T_\mathrm{w}}{T} = \sqrt{\frac{m + m_\mathrm{a}}{m - \rho V}} . $$ {#eq:dmp-lab-period}
Chỉ với lực đẩy Archimedes và không có khối lượng kèm theo, $m_\mathrm{a} = 0$, tỉ số sẽ là $\sqrt{0{,}950/0{,}450} = 1{,}45$, và chu kì sẽ là \qty{2.91}{s}. Số đọc cho 1,80. Giải @eq:dmp-lab-period để tìm khối lượng kèm theo, ta được $m_\mathrm{a} = (T_\mathrm{w}/T)^2(m - \rho V) - m = \qty{0.51}{kg}$. Sự tắt dần trong nước làm chu kì dài thêm khoảng nửa phần trăm (@eq:dmp-shift), và vì thế kết quả hơi lớn hơn $\rho V$.

Con số này ra từ mô phỏng vì nó đã được đặt vào, nên nó chỉ kiểm tra phương pháp. Một cái chai thật có khối lượng kèm theo của riêng nó. Lí thuyết cho $\tfrac12\rho V$ với một quả cầu và $\rho V$ với một hình trụ dài chuyển động vuông góc với trục của nó. Một cái chai cao gấp ba lần bề rộng sẽ nằm giữa hai giá trị đó, gần với hình trụ. Thành của một cái xô hẹp làm khối lượng kèm theo lớn hơn. Lần đo của chính bạn sẽ cho biết giá trị đó.

## So sánh với lò xo và dây chun

Điện thoại trên lò xo của @lab:sho-phone-spring cũng tắt dần. Kéo nó xuống \qty{1}{cm}, thả ra, và ghi gia tốc bằng phyphox cho đến khi dao động gần như hết. Tỉ số biên độ giữa hai lần đưa liên tiếp của gia tốc bằng tỉ số đó của vị trí. Đếm số lần đưa mà sau đó biên độ giảm còn $e^{-\pi} = 4{,}3$ % biên độ ban đầu; theo @sec:dmp-energy-q, con số đó là $Q$. Lặp lại với dây chun của @lab:sho-band. Cao su biến một phần công của mỗi lần kéo giãn thành nhiệt, nên dây chun sẽ có $Q$ thấp hơn. Vẽ $\ln A$ cho cả hai, kiểm tra xem mỗi đồ thị có là một đường thẳng không, và đặt các giá trị $Q$ của bạn cạnh giá trị của con lắc trong không khí và trong nước.

## Độ bất định

Với $Q$ trong không khí, các thời điểm chính xác đến \qty{0.01}{s} trong \qty{200}{s}, và thang đo của video không tham gia, như ta đã thấy. [Sai số thống kê]{.idx key="sai số!thống kê"} của phép khớp toàn bộ là 0,5 %. [Sai số của mô hình]{.idx key="sai số!của mô hình"} lớn hơn: $Q$ thay đổi 15 % từ nửa đầu sang nửa sau của lần chạy. Vì thế kết quả nên được cho cùng với khoảng biên độ của nó, $Q \approx 620$ với biên độ từ 15 đến \qty{9}{cm}. Một khoảng biên độ hẹp không thể phân biệt các định luật ma sát. Với 100 lần đưa trong không khí, biên độ chỉ giảm 1,6 lần, và một đường thẳng duy nhất có vẻ khớp. Các phần dư và hai nửa làm lộ ra phần bậc hai. Với $C_\mathrm{D}$ trong nước, độ lớn của $A$ có tham gia, vì $\kappa$ có đơn vị \unit{1/(m s)}. Một sai số \qty{1}{cm} của $\ell_\mathrm{f}$ làm thay đổi mọi $A$, và do đó $C_\mathrm{D}$, 1,7 %. Diện tích $S$ và thể tích $V$ của một cái chai thật, vốn không phải một hình trụ hoàn hảo, chỉ được biết chính xác đến vài phần trăm.
