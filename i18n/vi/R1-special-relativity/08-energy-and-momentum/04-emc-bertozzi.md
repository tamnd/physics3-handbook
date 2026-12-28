---
title: Giới hạn tốc độ của electron
source: content/R1-special-relativity/08-energy-and-momentum/04-emc-bertozzi.md
source_hash: "793e842a"
translator: agent
reviewed_by: ""
---

Các công thức của chương này đưa ra một dự đoán rõ rệt. Công thực hiện lên một vật làm năng lượng của nó tăng mãi, nhưng tốc độ của nó chỉ nhích dần về phía $c$. Biểu thức $\tfrac{1}{2}mu^2$ của Newton thì lại nói tốc độ tăng theo căn bậc hai của năng lượng. Hai dự đoán tách xa nhau khi động năng cỡ $mc^2$. Với một proton, đó là khoảng \qty{1}{GeV}, còn với một electron chỉ là \qty{0.5}{MeV}, năng lượng của một máy gia tốc nhỏ.

## Thí nghiệm của Bertozzi

Năm 1964, William Bertozzi ở MIT đo thời gian bay của các electron có năm giá trị động năng, từ \qty{0.5}{MeV} đến \qty{15}{MeV} [@bertozzi1964]. Một máy gia tốc Van de Graaff cho electron động năng tới \qty{1.5}{MeV}, và một máy gia tốc thẳng đặt sau nó nâng động năng lên \qty{4.5}{MeV} và \qty{15}{MeV}. Các electron đi thành từng loạt ngắn. Mỗi loạt đi qua một bộ cảm ứng, bay $L = \qty{8.4}{m}$ trong một ống chân không rồi dừng lại trong một đĩa nhôm. Cả bộ cảm ứng và đĩa đều cho xung điện, và một máy hiện sóng chỉ ra khoảng thời gian $t$ giữa hai xung. Bộ dữ liệu `bertozzi1964` ghi thời gian của năm lần đo, theo bảng mà các tài liệu giảng dạy trích từ bài báo.

## Dự đoán của lí thuyết

Máy gia tốc ấn định động năng $K$. Tốc độ suy ra từ ba công thức của chương này. Năng lượng là $E = K + mc^2$ theo @eq:emc-energy. Từ đó @eq:emc-relation cho động lượng, $(pc)^2 = E^2 - (mc^2)^2 = K^2 + 2Kmc^2$. Tốc độ là $u/c = pc/E$ theo @eq:emc-velocity, nên

$$
\beta_u = \frac{\sqrt{K\,(K + 2mc^2)}}{K + mc^2} .
$$ {#eq:emc-beta-k}

Khi $K \ll mc^2$, tử số gần bằng $\sqrt{2Kmc^2}$ và mẫu số gần bằng $mc^2$, nên $\beta_u \approx \sqrt{2K/mc^2}$, đúng tốc độ của Newton. Khi $K \gg mc^2$, cả tử số và mẫu số đều tiến tới $K$, và $\beta_u$ tiến tới 1 từ phía dưới. Thời gian bay là $t = L/(\beta_u c)$, và nó không bao giờ ngắn hơn thời gian bay của ánh sáng, $L/c = \qty{2.802e-8}{s}$.

Bảng dưới đây đặt năm lần đo cạnh @eq:emc-beta-k, với $mc^2 = \qty{0.511}{MeV}$. Tốc độ đo được là $L/t$.

| $K$ (MeV) | $t$ đo được ($10^{-8}$ s) | $u/c$ đo được | $u/c$ theo @eq:emc-beta-k | $t$ theo @eq:emc-beta-k ($10^{-8}$ s) | $u/c$ theo Newton |
| --- | --- | --- | --- | --- | --- |
| 0,5 | 3,23 | 0,868 | 0,863 | 3,25 | 1,40 |
| 1,0 | 3,08 | 0,910 | 0,941 | 2,98 | 1,98 |
| 1,5 | 2,92 | 0,960 | 0,967 | 2,90 | 2,42 |
| 4,5 | 2,84 | 0,987 | 0,995 | 2,82 | 4,20 |
| 15 | 2,80 | 1,001 | 0,9995 | 2,80 | 7,66 |

Bốn trong năm thời gian khớp với dự đoán tới $\qty{0.03e-8}{s}$, tức trong phạm vi một phần trăm. Lần đo ở \qty{1.0}{MeV} kéo dài hơn dự đoán 3,5 phần trăm: tốc độ của nó, $0{,}910c$, thấp hơn $0{,}941c$ của electron trong @ex:emc-electron-mev. Bảng mà các tài liệu giảng dạy trích không ghi sai số của từng thời gian, nên từ bảng này không thể đánh giá độ lệch đó lớn hay nhỏ. Tốc độ theo Newton sai từ 1,6 đến 7,7 lần, và cả năm đều nhanh hơn ánh sáng.

::: figure fig:emc-bertozzi {fig=r1-08-bertozzi width=1 interactive=emc-bertozzi}
Các electron của Bertozzi. (a) Tốc độ $u/c$ theo động năng, trên thang logarit từ \qty{0.05}{MeV} đến \qty{20}{MeV}. Đường liền là @eq:emc-beta-k, đường đứt nét là tốc độ $\sqrt{2K/mc^2}$ của Newton, cắt đường chấm $u = c$ tại \qty{0.255}{MeV}. Các chấm là năm lần đo. (b) Thời gian bay hết \qty{8.4}{m}, với cùng các đường và các chấm. Đường chấm là thời gian bay của ánh sáng, \qty{2.80e-8}{s}.
:::

@fig:emc-bertozzi cho thấy cùng các số liệu đó. Đường của Newton vượt tốc độ ánh sáng tại $K = \tfrac{1}{2}mc^2 = \qty{0.255}{MeV}$, thấp hơn cả lần đo đầu tiên. Các tốc độ đo được uốn cong lại giống như đường liền và dừng ở mức $c$, trong phạm vi sai số của phép đo thời gian.

::: example ex:emc-bertozzi-run (Lần đo ở 4,5 MeV)
Các electron \qty{4.5}{MeV} của Bertozzi mất $\qty{2.84e-8}{s}$ để bay hết \qty{8.4}{m}. Tìm thời gian mà @eq:emc-beta-k dự đoán, và thời gian mà Newton dự đoán.

*Lời giải.* Năng lượng là $E = 4{,}5 + 0{,}511 = \qty{5.011}{MeV}$, và $pc = \sqrt{4{,}5 \times (4{,}5 + 1{,}022)} = \sqrt{24{,}849} = \qty{4.9849}{MeV}$. Vậy $u/c = 4{,}9849/5{,}011 = 0{,}99479$. Thời gian là $t = 8{,}4/(0{,}99479 \times \qty{2.9979e8}{m/s}) = \qty{2.817e-8}{s}$. Newton cho $u/c = \sqrt{2 \times 4{,}5/0{,}511} = 4{,}197$ và $t = \qty{0.668e-8}{s}$.

*Kiểm tra.* Thời gian đo được dài hơn dự đoán 0,8 phần trăm, và gấp hơn bốn lần thời gian theo Newton. Hệ số Lorentz là $E/mc^2 = 9{,}806$, và $\sqrt{1 - 1/9{,}806^2} = 0{,}99479$, cùng một tốc độ.
:::

## Gần ánh sáng đến đâu

Ở \qty{15}{MeV} electron có $E = \qty{15.511}{MeV}$, và theo @eq:emc-gap tốc độ của nó kém $c$ một lượng $1 - \beta_u = \tfrac{1}{2}(0{,}511/15{,}511)^2 = 5{,}43 \times 10^{-4}$. Trên quãng \qty{8.4}{m}, nó đến sau ánh sáng $(L/c)(1/\beta_u - 1) = \qty{2.802e-8}{s} \times 5{,}43 \times 10^{-4} = \qty{1.5e-11}{s}$. Sai một đơn vị ở chữ số cuối của thời gian đo được là $\qty{1e-10}{s}$, gần gấp bảy lần. Vì thế lần đo ở \qty{15}{MeV} không phân biệt được electron với ánh sáng. Nó kiểm tra giới hạn, còn các lần đo ở năng lượng thấp kiểm tra hình dạng của đường cong: ở \qty{0.5}{MeV} electron đến sau ánh sáng $\qty{0.45e-8}{s}$.

## Năng lượng có đến nơi

Bảng trên dựa vào năng lượng mà máy gia tốc truyền cho electron. Nếu electron có ít năng lượng hơn mức hiệu điện thế cho biết, chúng sẽ chậm vì lí do đó. Bertozzi kiểm tra điều này bằng nhiệt. Các electron dừng lại trong đĩa nhôm, và động năng của chúng làm đĩa nóng lên. Một cặp nhiệt điện đo độ tăng nhiệt độ, và điện tích tới đĩa cho biết số electron. Ở hai mức năng lượng, nhiệt lượng ứng với mỗi electron khớp với năng lượng mà máy gia tốc cho, trong phạm vi sai số của phép đo [@bertozzi1964].

Vậy công $eV$ của máy gia tốc đã tới đĩa dưới dạng động năng, chỉ có tốc độ là không tăng theo. Đó chính là điều @der:emc-kinetic đã giả thiết: định lí động năng vẫn đúng, với động lượng $\gamma_u mu$ thay cho $mu$. Quy tắc sai là $\tfrac{1}{2}mu^2$.

## Vì sao không vật nào đạt tới $c$

Cũng các công thức đó cho thấy không lượng công nào đưa được một vật có khối lượng tới tốc độ ánh sáng. Theo @eq:emc-velocity và @eq:emc-relation,

$$
\beta_u = \frac{pc}{E} = \frac{pc}{\sqrt{(pc)^2 + (mc^2)^2}} .
$$

Với $m > 0$, mẫu số lớn hơn tử số, nên $\beta_u < 1$ ở mọi giá trị hữu hạn của động lượng. Một lực tác dụng trong một thời gian hữu hạn cho một động lượng hữu hạn (@eq:emc-constant-force), và một công hữu hạn cho một năng lượng hữu hạn. Tốc độ $c$ chỉ đạt được ở giới hạn năng lượng vô hạn, vì $K = (\gamma_u - 1)\,mc^2$ tăng không giới hạn khi $u$ tiến tới $c$. Chỉ một hạt có $m = 0$ mới chuyển động với tốc độ $c$, và khi đó ở mọi năng lượng (@sec:emc-relation).

::: check chk:emc-bertozzi
1. Ở động năng nào thì công thức của Newton cho electron tốc độ ánh sáng? Ở động năng nào thì một proton đạt $0{,}5c$ theo @eq:emc-beta-k?
2. Một electron có $K = \qty{0.5}{MeV}$. Tìm tốc độ của nó theo @eq:emc-beta-k, và thời gian nó bay hết \qty{8.4}{m}.
3. Vì sao Bertozzi đo nhiệt lượng trong đĩa nhôm?
4. Vì sao lần đo ở \qty{15}{MeV} kiểm tra giới hạn tốc độ, nhưng không kiểm tra giá trị của $mc^2$?
:::
