---
title: Hiệu ứng Doppler
source: content/M2-oscillations-and-waves/11-waves-in-space/04-wsp-doppler.md
source_hash: "bfdf7f93"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy lội xuống biển, đi ngược chiều sóng: sóng vỗ vào chân bạn dồn dập hơn so với khi bạn đứng yên. Quay lưng đi vào bờ, và các đợt sóng tới thưa hơn. Biển không thay đổi. Chuyển động của bạn mới thay đổi. Tiếng còi ô tô trầm xuống khi xe chạy qua bạn cũng theo cách đó, vì xe chuyển động. Khi nguồn hay người quan sát một sóng chuyển động, tần số mà người quan sát đo được không phải là tần số của nguồn. Sự thay đổi này là **hiệu ứng Doppler**. [Christian Doppler]{.idx key="Doppler, Christian"} đề xuất nó năm 1842, trong một bài báo về màu sắc của các sao đôi, cho ánh sáng và cho âm thanh [@doppler1842]. Ba năm sau, [Buys Ballot]{.idx key="Buys Ballot, C. H. D."} kiểm tra nó với những người thổi kèn trên một toa tàu hở, trong khi các nhạc công đứng bên đường ray đánh giá cao độ [@buysballot1845]. Mục này tìm độ dịch tần số cho một nguồn chuyển động, cho một người quan sát chuyển động và cho cả hai, rồi theo dõi chiếc xe chạy qua và một nguồn nhanh hơn âm thanh.

## Nguồn chuyển động {#sec:wsp-moving-source}

Một nguồn đứng yên phát ra một đỉnh sóng trong mỗi chu kì $T = 1/f$. Mỗi đỉnh sóng đi ra xa với tốc độ $v$ so với không khí, nên các đỉnh sóng là các mặt cầu quanh nguồn, cách nhau $\lambda = vT$. Bây giờ cho nguồn chuyển động với tốc độ $v_\mathrm{src}$ về phía một người quan sát. Trong một chu kì, đỉnh sóng vừa phát đi được quãng đường $vT$ về phía người quan sát, và nguồn đi theo nó một quãng $v_\mathrm{src}T$ trước khi phát đỉnh sóng tiếp theo. Vậy ở phía trước nguồn, các đỉnh sóng chỉ cách nhau

$$ \lambda' = (v - v_\mathrm{src})\,T $$

Ở phía sau nguồn, chúng cách nhau $(v + v_\mathrm{src})T$. @fig:wsp-doppler-source cho thấy các đỉnh sóng dồn lại phía trước nguồn và giãn ra phía sau nó. Các đỉnh sóng vẫn đi với tốc độ $v$ trong không khí. Vậy một người quan sát đứng yên ở phía trước nguồn gặp chúng với tần số $f' = v/\lambda' = f\,v/(v - v_\mathrm{src})$.

::: figure fig:wsp-doppler-source {fig=m2-11-doppler-source width=1.0 interactive=wsp-doppler}
Các đỉnh sóng của một nguồn tại một thời điểm. (a) Một nguồn đứng yên: các đường tròn đồng tâm, cách nhau $vT$. (b) Một nguồn chuyển động với nửa tốc độ âm: mỗi đường tròn có tâm tại vị trí của nguồn khi nó phát đỉnh sóng đó. Hãy so sánh khoảng cách ở phía trước và phía sau.
:::

## Người quan sát chuyển động {#sec:wsp-moving-observer}

Bây giờ cho nguồn đứng yên và người quan sát chuyển động về phía nó với tốc độ $v_\mathrm{obs}$. Các đỉnh sóng cách nhau $\lambda = v/f$, như với mọi nguồn đứng yên. Người quan sát không làm chúng thay đổi. Nhưng các đỉnh sóng đi tới người quan sát với tốc độ $v$, và người quan sát đi đón chúng với tốc độ $v_\mathrm{obs}$. Vậy người quan sát gặp chúng với tần số $f' = (v + v_\mathrm{obs})/\lambda = f\,(v + v_\mathrm{obs})/v$. @fig:wsp-doppler-observer cho thấy điều này trên một đồ thị vị trí theo thời gian.

::: figure fig:wsp-doppler-observer {fig=m2-11-doppler-observer width=1.0}
Mỗi đường màu xám là một đỉnh sóng đi ra xa nguồn. Đường nằm ngang là một người quan sát đứng yên, gặp một đỉnh sóng trong mỗi chu kì. Đường nghiêng là một người quan sát đi về phía nguồn với nửa tốc độ âm. Hãy đếm các chấm: người quan sát này gặp các đỉnh sóng nhiều gấp rưỡi.
:::

## Cả hai chuyển động {#sec:wsp-both-moving}

Hai kết quả gộp lại thành một công thức. Đo mỗi tốc độ so với không khí, dọc theo đường thẳng từ nguồn tới người quan sát. Coi $v_\mathrm{src}$ là dương khi nguồn đi về phía người quan sát, và $v_\mathrm{obs}$ là dương khi người quan sát đi về phía nguồn. Một tốc độ hướng ra xa bên kia là âm. @fig:wsp-doppler-signs cho thấy các dấu này. Phần còn lại của chương dùng chúng.

::: figure fig:wsp-doppler-signs {fig=m2-11-doppler-signs width=0.8}
Các dấu trong @eq:wsp-doppler. Mỗi tốc độ được đo so với không khí, và là dương khi nó hướng về phía bên kia.
:::

::: derivation der:wsp-doppler (Công thức Doppler từ việc đếm các đỉnh sóng)
Làm việc trong hệ quy chiếu của không khí, trên trục $x$ từ nguồn tới người quan sát. Cho $|v_\mathrm{src}| < v$ và $v_\mathrm{obs} > -v$, để mỗi đỉnh sóng rời được nguồn và tới được người quan sát. Tại $t = 0$, nguồn ở $x = 0$ và người quan sát ở $x = D$. Nguồn ở $v_\mathrm{src}t$ và người quan sát ở $D - v_\mathrm{obs}t$. Nguồn phát đỉnh sóng số $n$ tại thời điểm $nT$, từ điểm $v_\mathrm{src}nT$. Đỉnh sóng đi với tốc độ $v$, nên tại thời điểm $t$ nó ở $v_\mathrm{src}nT + v(t - nT)$. Nó gặp người quan sát tại thời điểm $t_n$ khi
$$ v_\mathrm{src}nT + v(t_n - nT) = D - v_\mathrm{obs}t_n, $$
nên
$$ t_n = \frac{D + nT(v - v_\mathrm{src})}{v + v_\mathrm{obs}}. $$
Thời gian giữa hai đỉnh sóng tới người quan sát là $t_{n+1} - t_n = T(v - v_\mathrm{src})/(v + v_\mathrm{obs})$, như nhau với mọi $n$. Nghịch đảo của nó là tần số mà người quan sát đo được:
$$ f' = f\,\frac{v + v_\mathrm{obs}}{v - v_\mathrm{src}}. $$ {#eq:wsp-doppler}
:::

::: lean der:wsp-doppler
Lean kiểm tra phép suy ra này với $T > 0$, $\lvert v_\mathrm{src}\rvert < v$ và $v_\mathrm{obs} > -v$. Với mỗi đỉnh sóng $n$, nó chỉ ra rằng đỉnh sóng gặp người quan sát tại thời điểm $t$ đúng khi $t = t_n$. Nó chỉ ra rằng $t_{n+1} - t_n = T(v - v_\mathrm{src})/(v + v_\mathrm{obs})$ với mọi $n$, rằng thời gian này dương, và nghịch đảo của nó là @eq:wsp-doppler với $f = 1/T$.
:::

Với $v_\mathrm{obs} = 0$, đây là trường hợp nguồn chuyển động, và với $v_\mathrm{src} = 0$ là người quan sát chuyển động. Chuyển động lại gần nhau làm tăng tần số, và chuyển động ra xa nhau làm giảm nó. Khoảng cách $D$ biến mất: độ dịch phụ thuộc vào các tốc độ, không phụ thuộc vào nguồn ở xa bao nhiêu. @fig:wsp-doppler-ratio so sánh hai trường hợp. Với các tốc độ nhỏ hơn nhiều so với $v$, chúng trùng nhau: cả hai cho $f' \approx f(1 + u/v)$ với một tốc độ $u$ hướng về phía bên kia. Với các tốc độ lớn hơn, chúng khác nhau. Một nguồn đi tới với $v/2$ làm tần số tăng gấp đôi, nhưng một người quan sát đi tới với $v/2$ chỉ làm nó tăng thêm một nửa. Khi tốc độ của một nguồn đang đi tới tiến gần $v$, tần số tăng lên không giới hạn. Một người quan sát đi ra xa với tốc độ $v$ không nghe thấy gì, vì không đỉnh sóng nào đuổi kịp.

::: figure fig:wsp-doppler-ratio {fig=m2-11-doppler-ratio width=0.9}
Tỉ số $f'/f$ theo tốc độ $u$ của nguồn hay của người quan sát, tính theo phần của $v$. Gần $u = 0$, hai trường hợp trùng nhau. Xa đó thì không: nguồn chuyển động tiến tới vô cùng ở $u = v$, còn người quan sát chuyển động là một đường thẳng.
:::

## Môi trường là một hệ quy chiếu {#sec:wsp-medium-frame}

Vì sao bên nào chuyển động lại quan trọng? Trong cơ học, chỉ vận tốc tương đối của hai vật mới đáng kể. Ở đây có thêm một vật thứ ba: không khí. Các đỉnh sóng đi với tốc độ $v$ so với không khí, không phải so với nguồn hay với người quan sát. Một nguồn chuyển động làm thay đổi bước sóng trong không khí. Một người quan sát chuyển động không làm thay đổi bước sóng. Người quan sát chỉ gặp các đỉnh sóng thường xuyên hơn. Không khí là một hệ quy chiếu riêng, và @eq:wsp-doppler dùng các tốc độ so với nó.

Gió cho thấy điều này. Cho nguồn và người quan sát đứng yên trên mặt đất trong khi gió thổi từ nguồn tới người quan sát với tốc độ $w$. Trong hệ quy chiếu của không khí, nguồn đi ra xa người quan sát với tốc độ $w$, nên $v_\mathrm{src} = -w$. Người quan sát đi về phía nguồn với tốc độ $w$, nên $v_\mathrm{obs} = w$. Khi đó @eq:wsp-doppler cho $f' = f(v + w)/(v + w) = f$: không có độ dịch. Có thể thấy điều này mà không cần công thức. Khoảng cách giữa nguồn và người quan sát không đổi, nên các đỉnh sóng không thể dồn lại ở giữa: chúng tới nơi đều đặn như khi rời đi.

Ánh sáng thì khác, vì nó không cần môi trường. Với ánh sáng, chỉ vận tốc của nguồn so với người quan sát là quan trọng. Tập R1 suy ra công thức Doppler của nó từ [thuyết tương đối hẹp]{.idx key="hiệu ứng Doppler!trong thuyết tương đối"}. Với các tốc độ nhỏ hơn nhiều so với tốc độ ánh sáng, nó cho cùng độ dịch bậc nhất, $f'/f \approx 1 + u/c$.

## Một chiếc xe chạy qua {#sec:wsp-passing-car}

::: example ex:wsp-car-horn (Tiếng còi tụt giọng của một chiếc xe)
Một chiếc xe có còi $f = \qty{400}{Hz}$ chạy với $v_\mathrm{src} = \qty{30}{m/s}$ thẳng về phía bạn, rồi sau khi qua bạn, chạy thẳng ra xa. Lấy $v = \qty{343}{m/s}$. Tìm tần số bạn nghe được trước và sau, và độ tụt.

*Lời giải.* Trước đó, xe đi về phía bạn, và @eq:wsp-doppler với $v_\mathrm{obs} = 0$ cho

$$ f'_1 = \frac{f v}{v - v_\mathrm{src}} = \qty{438.3}{Hz}. $$

Sau đó, xe đi ra xa, nên $v_\mathrm{src}$ đổi dấu:

$$ f'_2 = \frac{f v}{v + v_\mathrm{src}} = \qty{367.8}{Hz}. $$

Độ tụt là $\Delta f' = f'_1 - f'_2 = \qty{70.5}{Hz}$.

*Kiểm tra.* Tỉ số $f'_1/f'_2 = 1{,}192$ là khoảng ba nửa cung, một quãng ba thứ: độ tụt dễ nghe thấy. Nếu bạn lái xe với $v_\mathrm{obs} = \qty{30}{m/s}$ về phía một chiếc xe đang đỗ, bạn nghe thấy $f'_3 = f(v + v_\mathrm{obs})/v = \qty{435.0}{Hz}$, không phải $\qty{438.3}{Hz}$. Ở tốc độ này, hiệu số nhỏ, nhưng nó có thật.
:::

Một con đường thật không đi qua người nghe. Chiếc xe đi qua ở khoảng cách gần nhất $d$, như ở @fig:wsp-car-pass. Chỉ phần vận tốc dọc theo đường thẳng từ xe tới người nghe làm thay đổi khoảng cách giữa họ. Nếu $\theta$ là góc giữa vận tốc của xe và đường thẳng này, phần đó là $v_\mathrm{src}\cos\theta$, và

$$ f' = \frac{f v}{v - v_\mathrm{src}\cos\theta}. $$ {#eq:wsp-doppler-angle}

Rất lâu trước khi xe tới, $\theta \approx 0$ và $f' = \qty{438.3}{Hz}$. Rất lâu sau đó, $\theta \approx 180^\circ$ và $f' = \qty{367.8}{Hz}$. Ở giữa, cao độ giảm đều. Góc $\theta$ là góc tại thời điểm âm rời xe, không phải lúc nó tới nơi. Hình vẽ có tính độ trễ này.

::: figure fig:wsp-car-pass {fig=m2-11-car-pass width=1.0}
(a) Chỉ phần $v_\mathrm{src}\cos\theta$ của vận tốc, dọc theo đường ngắm, làm dịch tần số. (b) Tần số nghe được từ một cái còi $\qty{400}{Hz}$ trên một chiếc xe chạy $\qty{30}{m/s}$, với ba khoảng cách gần nhất. Xe ở gần nhất tại $t = 0$. Mỗi đường cong bắt đầu gần cùng một giá trị cao và kết thúc gần cùng một giá trị thấp. Hãy xem bề rộng của đoạn tụt tăng theo $d$ như thế nào.
:::

Hai lỗi thường gặp biến mất ở đây. Thứ nhất, cao độ tiếng còi của một chiếc xe đang lại gần không tăng lên. Nó ở gần $\qty{438}{Hz}$ khi xe còn xa, và chỉ tụt xuống khi xe đi qua. Thứ tăng lên là độ to. Thứ hai, độ dịch không phụ thuộc vào khoảng cách. Nó phụ thuộc vào góc. Khoảng cách gần nhất $d$ chỉ quyết định đoạn tụt kéo dài bao lâu: khoảng $2d/v_\mathrm{src}$, tức $\qty{0.2}{s}$ ở $\qty{3}{m}$ và $\qty{2}{s}$ ở $\qty{30}{m}$.

::: simulation sim:wsp-doppler (Đếm các đỉnh sóng) {sim=doppler}
Chương trình `sims/M2/doppler` không dùng @eq:wsp-doppler. Nó phát một đỉnh sóng trong mỗi chu kì, cho mỗi đỉnh sóng lớn dần với tốc độ âm quanh điểm mà nguồn đã ở, và tìm lúc mỗi đỉnh sóng gặp người nghe. Tần số nghe được bằng một chia cho thời gian giữa hai đỉnh sóng. Với chiếc xe của @ex:wsp-car-horn, nó cho \qty{438.3387}{Hz} và \qty{367.8284}{Hz}, và trên một đường thẳng nó khớp với @eq:wsp-doppler tới $6 \times 10^{-14}$. Với một chiếc xe đi qua ở một khoảng cách, nó khớp với @eq:wsp-doppler-angle tới $2 \times 10^{-6}$, và độ tụt từ $\theta = 45^\circ$ tới $135^\circ$ kéo dài \qty{0.2000}{s} ở \qty{3}{m} và \qty{2.0000}{s} ở \qty{30}{m}. Một cơn gió $\qty{15}{m/s}$ không gây ra độ dịch nào. Ở Mach 2, vùng mà các đỉnh sóng đã tới kết thúc trên một nón có nửa góc $30{,}0000^\circ$, như @eq:wsp-mach-angle cho biết. Chương trình cũng làm phần phân tích của @lab:wsp-doppler-swing và cho lại từng số trong bảng của nó.
:::

## Nón sóng xung kích {#sec:wsp-shock-cone}

@eq:wsp-doppler không còn đúng khi nguồn chuyển động nhanh hơn chính sóng của nó, $v_\mathrm{src} > v$. Khi đó không đỉnh sóng nào vượt lên trước nguồn. @fig:wsp-mach-cone cho thấy các đỉnh sóng tại một thời điểm. Đỉnh sóng phát ra cách đây một thời gian $t$ là một mặt cầu bán kính $vt$ quanh điểm mà nguồn ở lúc đó, cách phía sau nguồn một khoảng $v_\mathrm{src}t$. Mọi mặt cầu này tiếp xúc với một hình nón có đỉnh tại nguồn. Hình nón này là **nón Mach**. Các đỉnh sóng dồn lại trên nó thành một [sóng xung kích]{.idx} mỏng. Bán kính $vt$ gặp hình nón theo một góc vuông, nên nửa góc ở đỉnh $\theta_\mathrm{M}$ của hình nón thỏa mãn

$$ \sin\theta_\mathrm{M} = \frac{v}{v_\mathrm{src}}. $$ {#eq:wsp-mach-angle}

Tỉ số $v_\mathrm{src}/v$ là [số Mach]{.idx} của nguồn: một máy bay phản lực bay ở Mach 2 có tốc độ gấp đôi tốc độ âm. Nguồn càng nhanh, hình nón càng hẹp.

::: figure fig:wsp-mach-cone {fig=m2-11-mach-cone width=0.9}
Các đỉnh sóng của một nguồn ở Mach 2 tại một thời điểm. Mỗi đường tròn có tâm ở nơi nguồn đã ở khi nó phát đỉnh sóng đó. Hãy nhìn tam giác vuông của đường tròn lớn nhất: cạnh $vt$, cạnh $v_\mathrm{src}t$, và góc $\theta_\mathrm{M}$ tại nguồn.
:::

::: example ex:wsp-mach-two (Một máy bay phản lực ở Mach 2)
Một máy bay phản lực bay ở Mach 2 trong không khí có $v = \qty{343}{m/s}$, nên $v_\mathrm{src} = \qty{686}{m/s}$. Tìm nửa góc ở đỉnh của nón Mach của nó.

*Lời giải.* Theo @eq:wsp-mach-angle,

$$ \theta_\mathrm{M} = \arcsin\frac{v}{v_\mathrm{src}} = \qty{30.0}{\degree}. $$

*Kiểm tra.* Ở Mach 1, công thức cho $90^\circ$: hình nón mở thành một mặt phẳng vuông góc với chuyển động, và các đỉnh sóng dồn lại ngay trước nguồn. Ở các số Mach cao hơn, góc nhỏ dần về không.
:::

Trên mặt đất, nón của một máy bay phản lực quét qua mặt đất phía sau máy bay. Một người nghe thấy [tiếng nổ siêu thanh]{.idx} khi hình nón đi qua, vào bất kì lúc nào máy bay còn bay nhanh hơn âm thanh, chứ không chỉ vào lúc nó vượt qua tốc độ âm. Tiếng quất của một cái [roi]{.idx key="roi, tiếng quất của"} và tiếng đanh của một viên đạn bay qua là những nón sóng xung kích nhỏ. Hình chữ V của vệt sóng sau một con thuyền trông giống một nón Mach, nhưng không phải: sóng nước có tán sắc, như @sec:dsp-kelvin cho thấy, và vệt sóng của một con tàu giữ cùng một góc ở mọi tốc độ. Một hạt mang điện đi trong nước nhanh hơn ánh sáng đi trong nước tạo ra một hình nón ánh sáng xanh, [ánh sáng Cherenkov]{.idx key="bức xạ Cherenkov"}, như Tập E3 trình bày.

## Hiệu ứng Doppler của ánh sáng {#sec:wsp-light-doppler}

Ánh sáng cũng có hiệu ứng Doppler. Công thức của nó không phải là @eq:wsp-doppler, vì ánh sáng không có môi trường (@sec:wsp-medium-frame), nhưng với các tốc độ nhỏ, độ dịch là như nhau ở bậc nhất. Tập E3 dùng nó, và Tập R1 suy ra nó. Một [súng radar]{.idx} đo tốc độ của một chiếc xe từ độ dịch của sóng vô tuyến mà xe phản xạ. Các nhà thiên văn đo tốc độ của một ngôi sao dọc theo đường ngắm từ độ dịch của các vạch trong quang phổ của nó, và ánh sáng của các thiên hà xa bị dịch về phía tần số thấp hơn, dấu hiệu đầu tiên cho thấy vũ trụ giãn nở.

Ví dụ của chính Doppler là sai. Ông nghĩ rằng màu sắc của các sao đôi là do chuyển động của chúng. Nhưng các ngôi sao chuyển động với tốc độ vài chục kilômét mỗi giây, nên $u/c$ vào khoảng $10^{-4}$, quá nhỏ để làm thay đổi một màu mà mắt thấy được. Hơn nữa, hiệu ứng này làm dời toàn bộ quang phổ, kể cả vùng hồng ngoại và tử ngoại, nên một ngôi sao trắng vẫn trắng. Nhưng ý tưởng của ông đúng với âm thanh và, như máy quang phổ cho thấy vài thập kỉ sau, với ánh sáng.

::: check chk:wsp-doppler
1. Một nguồn $\qty{500}{Hz}$ đi về phía bạn với tốc độ $v/10$. Bạn nghe thấy gì? Bạn nghe thấy gì nếu thay vào đó bạn đi về phía nguồn với tốc độ $v/10$?
2. Gió thổi từ một còi báo động tới bạn với tốc độ $\qty{15}{m/s}$. Cả hai đều đứng yên. Có độ dịch Doppler không?
3. Một chiếc xe đi về phía bạn với tốc độ không đổi từ rất xa. Cao độ tiếng còi của nó có tăng lên khi nó lại gần không?
4. Tìm nửa góc ở đỉnh của nón Mach của một máy bay phản lực ở Mach 1,2.
:::
