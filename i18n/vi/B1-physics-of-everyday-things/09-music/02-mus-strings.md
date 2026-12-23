---
title: Dây đàn
source: content/B1-physics-of-everyday-things/09-music/02-mus-strings.md
source_hash: "b6657525"
translator: agent
reviewed_by: ""
---

Hãy căng một sợi dây chun giữa ngón cái và ngón trỏ rồi gảy nó. Căng nó thêm và gảy lại, tiếng bựt cao hơn. Giờ hãy giữ sợi chun ở cùng độ căng nhưng kẹp nó ở giữa, để chỉ một nửa của nó dao động được. Nốt nhạc lại vọt lên. Một cây guitar dùng cả hai mẹo. Các khóa đàn đặt độ mạnh mà mỗi dây kéo, và các phím đàn đặt phần dây được dao động. Mẹo thứ ba nằm trong chính các dây, dày ở phía dưới cần đàn và mảnh ở phía trên. Cái gì quyết định cao độ của một dây, và ba điều đó thay đổi nó ra sao?

## Một sóng trên dây

Hãy giật một đầu của một sợi dây thừng dài buộc vào cột, và một cái bướu chạy dọc theo nó. Sợi dây không đi; hình dạng đi. Một dây guitar cũng mang một sóng như thế, nhanh hơn nhiều. @fig:mus-pulse cho thấy vì sao tốc độ phụ thuộc vào lực căng và vào khối lượng.

::: figure fig:mus-pulse {fig=b1-09-pulse width=0.85}
Một cái bướu chạy sang phải dọc theo một dây có lực căng $F_\mathrm{T}$. Một đoạn ngắn của dây ở phía trước cái bướu bị lực căng kéo ở mỗi đầu. Hai lực kéo hướng dọc theo dây, và tổng của chúng hướng ngang dây và đẩy đoạn dây sang bên. Độ dốc của cái bướu được vẽ lớn hơn so với trên một dây thật.
:::

Mỗi đoạn nhỏ của dây bị lực căng kéo ở cả hai đầu. Ở chỗ dây thẳng, hai lực kéo triệt tiêu nhau. Ở chỗ dây cong thì không, và tổng của chúng kéo đoạn dây về phía trong của chỗ cong. Lực căng lớn hơn cho lực kéo lớn hơn, nên mỗi đoạn được đặt vào chuyển động sớm hơn, và cái bướu chạy nhanh hơn. Một dây nặng hơn có nhiều khối lượng hơn trong mỗi đoạn cần đẩy, nên cái bướu chạy chậm hơn. M2 tìm tốc độ từ phương trình sóng (@eq:weq-speed):
$$ v = \sqrt{\frac{F_\mathrm{T}}{\mu}} , $$ {#eq:mus-string-speed}
trong đó $\mu$ là khối lượng của mỗi mét dây, tức mật độ khối lượng dài. Định luật đúng cho một dây mảnh, mềm, có độ dốc nhỏ ở mọi chỗ. Các đơn vị khớp nhau: $\mathrm{N}/(\mathrm{kg/m})$ là $\mathrm{m^2/s^2}$.

Dây E cao của một cây guitar là một sợi thép trơn rộng $\qty{0.254}{mm}$. Thép có khối lượng riêng $\qty{7850}{kg/m^3}$, nên một mét sợi dây có khối lượng
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7850}{kg/m^3} \times \frac{\pi \times (\qty{0.254e-3}{m})^2}{4} = \qty{3.98e-4}{kg/m} , $$
chưa tới nửa gam. Khi được kéo với $\qty{73}{N}$, như @ex:mus-high-e tìm ra, nó mang một sóng với tốc độ $\qty{428}{m/s}$, nhanh hơn âm thanh trong không khí.

## Hai đầu cố định và các mode

Một dây guitar được giữ ở lược đàn và ở ngựa đàn, và hai điểm này không thể chuyển động. Một sóng tới một đầu thì quay lại, lộn ngược. Các sóng đi theo hai chiều cộng lại thành một [sóng dừng]{.idx}, một hình dạng dao động tại chỗ mà không chạy dọc dây. Chỉ một số hình dạng là vừa: dây phải đứng yên ở cả hai đầu, nên chiều dài của nó phải chứa một số nguyên nửa bước sóng. @fig:mus-modes cho thấy bốn mode đầu tiên.

::: figure fig:mus-modes {fig=b1-09-modes width=0.85}
Bốn mode đầu tiên của một dây có chiều dài $L$ cố định ở hai đầu. Mỗi mode được vẽ ở hai vị trí biên của nó. Mode $n$ có $n$ nửa bước sóng dọc theo dây, $n - 1$ điểm ở giữa luôn đứng yên, và tần số $n f_1$.
:::

Mode $n$ có bước sóng $\lambda_n = 2L/n$. Tần số của nó là tốc độ chia cho bước sóng, $f_n = v/\lambda_n$, và cùng với @eq:mus-string-speed điều này cho
$$ f_n = \frac{n}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}}, \qquad n = 1, 2, 3, \dots $$ {#eq:mus-string-modes}
Đây là định luật của dây, như M2 suy ra (@eq:stw-string-frequencies). Nó đúng cho một dây mảnh, mềm, có mật độ khối lượng dài như nhau ở mọi chỗ, cố định ở hai đầu và dao động với biên độ nhỏ. Các tần số là bội nguyên của tần số thấp nhất, tần số cơ bản $f_1$. Các bội này là các [hoạ âm]{.idx} của dây, và [tần số cơ bản]{.idx} là cao độ mà ta nghe.

Một dây được gảy dao động ở nhiều mode cùng lúc. @fig:mus-harmonics cho thấy tần số của các mode đầu tiên của dây A trên một cây guitar. Chúng nằm trên một đường thẳng qua gốc. Tai nghe hỗn hợp này như một nốt ở cao độ $f_1$, được các mode khác tô màu. Ở phần sau của chương, hỗn hợp này trở thành âm sắc của nốt.

::: figure fig:mus-harmonics {fig=b1-09-harmonics width=0.7}
Tần số $f_n$ của tám mode đầu tiên của dây A trên một cây guitar, lên dây ở $f_1 = \qty{110}{Hz}$, theo @eq:mus-string-modes. Các điểm nằm trên một đường thẳng qua gốc với hệ số góc $\qty{110}{Hz}$.
:::

## Lực căng, chiều dài và khối lượng

@eq:mus-string-modes có ba thứ mà người chơi thay đổi được. Tần số cơ bản của nó là
$$ f_1 = \frac{1}{2L}\sqrt{\frac{F_\mathrm{T}}{\mu}} . $$ {#eq:mus-fundamental}
Lực căng nằm dưới một căn bậc hai, nên một dây căng hơn kêu cao hơn, nhưng ít hơn mức tăng của lực căng. Lực căng gấp đôi cho tần số gấp $\sqrt{2} = 1{,}41$ lần, không phải gấp đôi. Điều này trả lời câu hỏi Dự đoán thứ nhất của chương. Một dây ngắn hơn kêu cao hơn theo đúng tỉ lệ: nửa chiều dài cho tần số gấp đôi. Một dây nặng hơn kêu thấp hơn, lại theo một căn bậc hai.

::: example ex:mus-high-e (Lực căng của dây E cao)
Dây E cao của một cây guitar được lên ở $\qty{329.6}{Hz}$. Chiều dài dao động của nó, từ lược đàn tới ngựa đàn, là $\qty{650}{mm}$, và mật độ khối lượng dài của nó là $\qty{3.98e-4}{kg/m}$. Hãy tìm lực căng của nó.

*Ước lượng.* Sóng đi một vòng khứ hồi $2L = \qty{1.3}{m}$ trong mỗi chu kì, nên tốc độ của nó vào khoảng $1{,}3 \times 330$, cỡ $\qty{430}{m/s}$. Lực căng là $\mu v^2$, vào khoảng $4 \times 10^{-4} \times 1{,}8 \times 10^{5}$, cỡ $\qty{70}{N}$.

*Lời giải.* Giải @eq:mus-fundamental để tìm lực căng:
$$ F_\mathrm{T} = \mu\,(2Lf_1)^2 = \qty{3.98e-4}{kg/m} \times (2 \times \qty{0.650}{m} \times \qty{329.6}{Hz})^2 = \qty{73.1}{N} . $$

*Kiểm tra.* Đó là trọng lượng của một vật $\qty{7.4}{kg}$, một túi đồ chợ nặng, treo trên một sợi dây rộng một phần tư milimét. Một cây guitar có sáu dây như thế, nên cần đàn của nó chịu cỡ $\qty{400}{N}$.
:::

::: example ex:mus-ten-percent (Một vòng vặn khóa)
Một người chơi guitar vặn khóa của một dây để lực căng của nó tăng 10 phần trăm. Cao độ tăng bao nhiêu? Trên một cây guitar, một phím đàn nâng một nốt lên 5,9 phần trăm. Hãy so sánh.

*Ước lượng.* Tần số tỉ lệ với căn bậc hai của lực căng. Vậy một mức tăng nhỏ của lực căng cho khoảng một nửa mức tăng đó ở tần số, cỡ 5 phần trăm.

*Lời giải.* Với cùng chiều dài và cùng dây, @eq:mus-fundamental cho
$$ \frac{f_1'}{f_1} = \sqrt{\frac{F_\mathrm{T}'}{F_\mathrm{T}}} = \sqrt{1.10} = 1.049 . $$
Cao độ tăng 4,9 phần trăm, ít hơn một phím đàn một chút.

*Kiểm tra.* Với một thay đổi nhỏ, nửa số phần trăm là một chỉ dẫn tốt: 10 phần trăm lực căng cho 5 phần trăm cao độ. Một máy lên dây hiện cao độ tới một phần mười phần trăm cần lực căng tới hai phần mười phần trăm.
:::

Phím đàn thay đổi chiều dài. Ấn dây xuống một phím, và chỉ phần từ phím tới ngựa đàn dao động. Phím thứ mười hai nằm ở giữa dây, nên nó cho tần số gấp đôi, quãng tám. Các phím đàn sát nhau hơn về phía ngựa đàn. Mỗi phím rút ngắn chiều dài dao động đi cùng một tỉ lệ, 5,6 phần trăm, và điều đó nâng cao độ lên 5,9 phần trăm.

## Sáu dây của một cây guitar

Một cây guitar ở cách lên dây chuẩn có sáu dây cùng chiều dài, $\qty{650}{mm}$, lên ở E2, A2, D3, G3, B3 và E4, từ $\qty{82.41}{Hz}$ tới $\qty{329.63}{Hz}$. Nốt cao nhất gấp bốn lần nốt thấp nhất. Nếu cả sáu dây có cùng mật độ khối lượng dài, dây trên cùng sẽ cần lực căng gấp mười sáu lần dây dưới cùng. Điều đó sẽ uốn cần đàn không đều và làm gãy đầu mảnh của cần. Vì vậy người làm đàn cho các dây lực căng gần bằng nhau, và làm các dây trầm nặng hơn.

@tbl:mus-strings hỏi mỗi dây phải nặng bao nhiêu để có lực căng $\qty{70}{N}$. Theo @eq:mus-fundamental, mật độ khối lượng dài là $\mu = F_\mathrm{T}/(2Lf_1)^2$. Với ba dây trên cùng, bảng cũng cho độ rộng của một sợi thép trơn có khối lượng đó.

| Dây | $f_1$ (Hz) | $v$ (m/s) | $\mu$ (g/m) | độ rộng thép trơn (mm) |
| --- | --- | --- | --- | --- |
| E4 | 329,63 | 428,5 | 0,381 | 0,249 |
| B3 | 246,94 | 321,0 | 0,679 | 0,332 |
| G3 | 196,00 | 254,8 | 1,078 | 0,418 |
| D3 | 146,83 | 190,9 | 1,921 | dây quấn |
| A2 | 110,00 | 143,0 | 3,423 | dây quấn |
| E2 | 82,41 | 107,1 | 6,099 | dây quấn |
: Sáu dây của một cây guitar $\qty{650}{mm}$, mỗi dây có lực căng $\qty{70}{N}$, theo @eq:mus-fundamental. Tốc độ là $2Lf_1$. Cột cuối là độ rộng của một sợi thép trơn có khối lượng riêng $\qty{7850}{kg/m^3}$ với mật độ khối lượng dài đó. {#tbl:mus-strings}

Độ rộng của ba dây trên cùng ra gần với các dây bán ở cửa hàng: 0,254; 0,330 và $\qty{0.432}{mm}$ trong một bộ dây nhẹ. @fig:mus-guitar-strings cho thấy các khối lượng. Dây E trầm phải nặng gấp mười sáu lần dây E cao. Một sợi thép trơn sẽ cần rộng gần $\qty{1}{mm}$, và phần sau cho thấy vì sao một sợi như thế kêu sai. Vì vậy ba dây trầm là dây quấn. Một lõi thép mảnh chịu lực căng, và một vòng xoắn dây quấn quanh nó thêm khối lượng mà không thêm nhiều độ cứng.

::: figure fig:mus-guitar-strings {fig=b1-09-guitar-strings width=0.85}
Mật độ khối lượng dài của sáu dây của một cây guitar $\qty{650}{mm}$, mỗi dây ở lực căng $\qty{70}{N}$, theo @tbl:mus-strings, trên một trục lôgarit. Phần lớn các dây nặng gấp 1,78 lần dây kế trên; từ B3 tới G3 thừa số là 1,59. Ba dây trơn và ba dây quấn được đánh dấu.
:::

## Dây thật thì cứng

Một sợi thép chống lại sự uốn, một chút. Định luật của @eq:mus-string-modes bỏ qua điều này, và với một dây mảnh nó không gây hại. Với một dây dày thì có. Độ cứng thêm lực đẩy riêng của nó về phía đường thẳng, và nó đẩy mạnh hơn ở các chỗ uốn ngắn của các mode cao. Vì vậy mỗi mode kêu cao hơn $n f_1$ một chút, và mode càng cao thì càng lệch cao. Với một sợi dây tròn có hai đầu giữ nó nhưng không kẹp chặt độ dốc của nó, các mode là [@fletcher1998]
$$ f_n = n f_1\sqrt{1 + Bn^2}, \qquad B = \frac{\pi^3 E d^4}{64\,F_\mathrm{T} L^2} , $$ {#eq:mus-stiff}
trong đó $E$ là suất Young của sợi dây, $d$ là độ rộng của nó và $f_1$ là tần số của @eq:mus-fundamental. Quy tắc đúng khi $Bn^2$ nhỏ.

Lấy $E = \qty{200}{GPa}$ cho thép. Với dây E cao, $B$ là $1{,}3 \times 10^{-5}$, và mode thứ mười của nó lệch cao chưa tới một phần mười phần trăm. Tai không phân biệt được. Với một dây E trầm bằng thép trơn $\qty{0.995}{mm}$ ở $\qty{70}{N}$, $B$ là $3{,}2 \times 10^{-3}$, và mode thứ mười lệch cao 15 phần trăm. Các hoạ âm không còn khớp với một nốt, và dây kêu đục và lệch với chính nó. @fig:mus-stiff so sánh hai dây. Dây quấn giữ $d$ của lõi nhỏ, và $B$ tỉ lệ với $d^4$. Dây đàn piano dày và ngắn ở phía cao, và thợ lên dây piano kéo giãn các quãng tám một chút để khớp với các hoạ âm lệch cao.

::: figure fig:mus-stiff {fig=b1-09-stiff width=0.7}
Tần số của mode $n$ chia cho $n f_1$ với hai dây thép $\qty{650}{mm}$, theo @eq:mus-stiff. Dây E cao trơn nằm trên đường ở mức 1. Một sợi thép trơn $\qty{0.995}{mm}$ lên ở E trầm có các mode leo lên trên đường đó.
:::

::: check chk:mus-strings
1. Dây A của một cây guitar $\qty{650}{mm}$ được lên ở $\qty{110}{Hz}$. Hãy tìm tốc độ của một sóng trên nó.
2. Một dây được căng từ $\qty{60}{N}$ lên $\qty{70}{N}$. Cao độ của nó tăng theo thừa số nào?
3. Bạn phải ấn dây A ở đâu để chơi $\qty{220}{Hz}$, và vì sao chỗ này không phụ thuộc vào lực căng?
:::
