---
title: Tính tương đối của sự đồng thời
source: content/R1-special-relativity/02-the-two-postulates/04-pst-simultaneity.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Giờ đây mỗi hệ quy chiếu đều chỉnh được các đồng hồ của mình về cùng một giờ, theo quy tắc của @sec:pst-synchronising. Toa tàu của @fig:pst-opening có các đồng hồ do hành khách chỉnh, và sân ga có các đồng hồ riêng. Cả hai đều dùng ánh sáng, và cả hai đều thấy ánh sáng đi với tốc độ $c$. Mục này hỏi hai bộ đồng hồ có khớp nhau không, và thấy rằng chúng không thể khớp.

## Chớp sáng trong toa tàu

Bắt đầu trong hệ quy chiếu của toa tàu. Ngọn đèn treo ở chính giữa, và theo tiên đề thứ hai ánh sáng chạy về hai cửa với tốc độ $c$. Hai quãng đường bằng nhau, nên theo các đồng hồ của toa, ánh sáng tới hai cửa cùng một lúc. Hành khách không cần nói gì thêm.

Bây giờ xét hệ quy chiếu của sân ga. Gọi $L$ là chiều dài toa tàu đo trên sân ga, và $v$ là tốc độ của toa. Hành khách có thể đo được chiều dài khác, và Chương 3 cho thấy đúng như vậy. Lập luận không cần đến điều đó. Lúc $t = 0$ ngọn đèn lóe sáng ở giữa toa. Theo tiên đề thứ hai, trên sân ga ánh sáng cũng đi với tốc độ $c$ theo cả hai chiều, bất kể đèn chuyển động thế nào. Cửa sau bắt đầu ở sau chớp sáng $L/2$ và tiến lên với tốc độ $v$, nên nó gặp ánh sáng khi $ct = L/2 - vt$. Cửa trước bắt đầu ở phía trước $L/2$ và chạy xa dần với tốc độ $v$, nên ánh sáng đuổi kịp nó khi $ct = L/2 + vt$. Hai thời điểm ấy là

$$
t_\mathrm{r} = \frac{L/2}{c + v} , \qquad t_\mathrm{f} = \frac{L/2}{c - v} .
$$ {#eq:pst-arrivals}

Cửa sau tiến lại đón ánh sáng, nên được ánh sáng tới trước. @fig:pst-coach cho thấy chớp sáng trong cả hai hệ quy chiếu.

::: figure fig:pst-coach {fig=r1-02-coach width=1 interactive=pst-coach}
Chớp sáng trong toa tàu trong hai hệ quy chiếu, mỗi hệ ở ba thời điểm. (a) Trong hệ quy chiếu của toa, ánh sáng tới hai cửa cùng một lúc. (b) Trong hệ quy chiếu của sân ga, toa dài \qty{24}{m} và chuyển động với tốc độ $0{,}6c$. Ánh sáng tới cửa sau sau \qty{25.0}{ns} và tới cửa trước sau \qty{100.1}{ns}. Trong hình động, hãy chọn tốc độ của toa.
:::

::: example ex:pst-coach (Chớp sáng trong toa tàu chạy nhanh)
*Bài toán.* Toa tàu của @fig:pst-coach chuyển động với tốc độ $v = 0{,}6c$, và chiều dài của toa đo trên sân ga là $L = \qty{24}{m}$. Theo các đồng hồ của sân ga, ánh sáng tới mỗi cửa lúc nào?

*Lời giải.* Với $L/2 = \qty{12}{m}$, @eq:pst-arrivals cho

$$
t_\mathrm{r} = \frac{\qty{12}{m}}{1{,}6c} = \qty{25.0}{ns} , \qquad t_\mathrm{f} = \frac{\qty{12}{m}}{0{,}4c} = \qty{100.1}{ns} .
$$

Ánh sáng tới cửa sau sớm hơn tới cửa trước \qty{75.1}{ns}.

*Kiểm tra.* Khi $v = 0$ cả hai thời điểm đều là $12/c = \qty{40.0}{ns}$, đúng như phải thế. Hiệu hai thời điểm là $t_\mathrm{f} - t_\mathrm{r} = Lv/(c^2 - v^2)$, tức $\qty{24}{m} \times 0{,}6/(0{,}64c) = \qty{75.1}{ns}$.
:::

Cả hai người quan sát đều đúng. Với hành khách, ánh sáng tới hai cửa cùng một lúc, còn với người trên sân ga thì không. Không ai bị đánh lừa bởi thời gian ánh sáng đi tới mắt. Mỗi người có một mạng đồng hồ, chỉnh theo quy tắc Einstein, và đọc các đồng hồ ở cạnh hai cửa. Sự khác nhau nằm ở chính các sự kiện, như hai hệ quy chiếu mô tả chúng.

::: definition def:pst-simultaneity (Tính tương đối của sự đồng thời)
**Tính tương đối của sự đồng thời**: lấy hai sự kiện ở hai nơi khác nhau, xảy ra cùng một lúc trong một hệ quy chiếu quán tính. Trong một hệ quy chiếu chuyển động dọc theo đường nối chúng, chúng xảy ra vào những thời điểm khác nhau. Trong hệ thứ hai, sự kiện nằm xa hơn về phía hệ ấy chuyển động tới sẽ xảy ra trước.
:::

Phép biến đổi Galilei có $t' = t$, nên hai sự kiện cùng lúc trong một hệ thì cùng lúc trong mọi hệ. Hai tiên đề gộp lại không cho phép điều đó. Quy tắc $t' = t$ chưa bao giờ được kiểm tra ở tốc độ gần $c$. Người ta mặc nhiên chấp nhận nó, vì mọi tốc độ trong đời thường đều rất nhỏ so với $c$.

## Đồng hồ ở cửa sau chỉ sớm hơn

Hành khách chỉnh hai đồng hồ ở hai cửa bằng chính chớp sáng. Ánh sáng từ giữa toa tới hai cửa cùng một lúc trong hệ của họ. Vậy hai đồng hồ được chỉnh về cùng một số đọc, chẳng hạn số không, khi ánh sáng tới. Quy tắc Einstein cũng sẽ chỉnh chúng theo cách ấy. Người trên sân ga nghĩ gì về hai đồng hồ này?

::: derivation der:pst-lag (Độ trễ của đồng hồ cửa trước, tới bậc nhất theo v/c)
Trên sân ga, cửa sau nhận ánh sáng trước, và đồng hồ ở đó chỉ số không vào lúc ấy. Đồng hồ cửa trước chỉ số không muộn hơn, khi ánh sáng tới nó, theo @eq:pst-arrivals:

$$
t_\mathrm{f} - t_\mathrm{r} = \frac{L/2}{c - v} - \frac{L/2}{c + v} = \frac{Lv}{c^2 - v^2} .
$$

Trong khoảng thời gian đó đồng hồ cửa sau vẫn chạy. Nếu nó giữ nguyên nhịp, nó chỉ $t_\mathrm{f} - t_\mathrm{r}$ vào lúc đồng hồ cửa trước chỉ số không. Vậy trên sân ga, tại cùng một thời điểm, đồng hồ cửa sau chỉ sớm hơn đồng hồ cửa trước $Lv/(c^2 - v^2)$. Khi $v$ nhỏ so với $c$, có thể bỏ số hạng $v^2$ ở mẫu số, và độ trễ là

$$
\Delta t = \frac{Lv}{c^2} .
$$ {#eq:pst-lag}
:::

Phép suy luận dùng hai giả thiết đúng tới bậc nhất theo $v/c$. Các đồng hồ của toa giữ nguyên nhịp khi chuyển động, và chiều dài toa như nhau trong cả hai hệ. Chương 3 hiệu chỉnh cả hai, và thấy rằng hai hiệu chỉnh triệt tiêu nhau. @eq:pst-lag là chính xác khi $L$ là chiều dài toa trong hệ của chính nó, chiều dài mà hành khách đo được.

::: example ex:pst-train-lag (Độ trễ trên tàu cao tốc)
*Bài toán.* Một đoàn tàu dài \qty{200}{m} chạy với tốc độ \qty{300}{km/h}. Các đồng hồ ở đầu và ở cuối tàu được chỉnh theo quy tắc Einstein trong hệ quy chiếu của tàu. Theo các đồng hồ dưới mặt đất, đồng hồ ở cuối tàu chỉ sớm hơn đồng hồ ở đầu tàu bao nhiêu?

*Lời giải.* Tốc độ là $300/3{,}6 = \qty{83.3}{m/s}$. Khi đó @eq:pst-lag cho

$$
\Delta t = \frac{\qty{200}{m} \times \qty{83.3}{m/s}}{(\qty{2.998e8}{m/s})^2} = \qty{1.85e-13}{s} = \qty{0.185}{ps} .
$$

*Kiểm tra.* Ánh sáng đi qua đoàn tàu trong $200/c = \qty{667}{ns}$. Độ trễ bằng thời gian ấy nhân với $v/c = 2{,}8 \times 10^{-7}$. Quy tắc $t' = t$ sai chừng một phần tư phần triệu thời gian ánh sáng đi qua tàu, nên không ai nhận ra.
:::

@fig:pst-lag cho độ trễ của các vật có ba kích thước. Đoàn tàu ở \qty{300}{km/h} có độ trễ \qty{0.185}{ps}. Trong thời gian ấy ánh sáng đi được \qty{56}{\micro m}, cỡ bề ngang sợi tóc. Ngay cả một vật dài bằng Trái Đất, chuyển động với tốc độ \qty{30}{km/s}, cũng chỉ có độ trễ \qty{4}{\micro s}. Thế nhưng đồng hồ của các vệ tinh định vị phải khớp nhau tới vài nano giây, nên người chế tạo phải tính đến hiệu ứng này.

::: figure fig:pst-lag {fig=r1-02-lag width=0.8}
Độ trễ $Lv/c^2$ của đồng hồ cửa sau theo tốc độ $v$, trên các thang lôgarit. Ba đường ứng với một toa \qty{24}{m}, một đoàn tàu \qty{200}{m}, và đường kính Trái Đất, \qty{12742}{km}. Chấm tròn đánh dấu đoàn tàu ở \qty{300}{km/h}, \qty{0.185}{ps}.
:::

## Sét đánh ở hai đầu đoàn tàu

Einstein kể cùng câu chuyện ấy bằng tia sét trong cuốn sách phổ thông năm 1917 của ông [@einstein1920, Chapter 9]. Sét đánh xuống đường ray tại hai điểm A và B cách nhau \qty{200}{m}. Hai tia sét xảy ra cùng một lúc trong hệ quy chiếu của mặt đất. Một người đứng ở trung điểm M, trên mặt đất, nhận ánh sáng của hai tia sét cùng một lúc. Một đoàn tàu chạy từ A về phía B, và vào lúc sét đánh, một hành khách ở ngay cạnh M (@fig:pst-lightning).

::: figure fig:pst-lightning {fig=r1-02-lightning width=1}
Sét đánh ở hai đầu đoàn tàu, theo Einstein [@einstein1920]. (a) Hai tia sét tại A và B, cách nhau \qty{200}{m}, cùng một lúc trong hệ quy chiếu của mặt đất. Hành khách ở giữa tàu ở ngay cạnh trung điểm M. (b) Một lát sau: hành khách đã tiến về phía B, và ánh sáng từ B tới chị trước ánh sáng từ A.
:::

Hành khách tiến về phía B. Trong hệ quy chiếu của mặt đất, ánh sáng từ B gặp chị sau $\qty{100}{m}/(c + v)$, còn ánh sáng từ A đuổi kịp chị sau $\qty{100}{m}/(c - v)$. Ở \qty{300}{km/h}, ánh sáng từ B tới trước $\qty{200}{m} \times v/(c^2 - v^2) = \qty{0.185}{ps}$.

Bây giờ xét hệ quy chiếu của tàu. Các tia sét để lại vết trên tàu ở hai đầu, và hành khách ngồi ở chính giữa hai vết. Trong hệ của chị, ánh sáng đi với tốc độ $c$ theo cả hai chiều, và đã đi cùng một quãng đường từ mỗi vết. Chị nhận ánh sáng từ B trước, nên tia sét ở B xảy ra trước. Với chị, tia sét ở B xảy ra trước tia sét ở A \qty{0.185}{ps}. Đây là quy tắc của @def:pst-simultaneity. Tàu chạy về phía B, và B nằm xa hơn theo hướng chuyển động của tàu, nên trong hệ của tàu tia sét ở B xảy ra trước. Ở @fig:pst-coach, theo hành khách thì sân ga chuyển động về phía đuôi toa. Vậy trong hệ quy chiếu của sân ga, ánh sáng tới cửa sau trước.

Thứ tự của hai sự kiện có thể thay đổi từ hệ này sang hệ khác không? Với hai sự kiện mà một tín hiệu có thể nối với nhau, không bao giờ. Ở Chương 1, @exr:gal-events có hai chớp sáng cách nhau \qty{900}{m} và \qty{3.0}{s}. Trong \qty{3.0}{s} ánh sáng đi được $9 \times 10^{8}$ m, xa hơn \qty{900}{m} rất nhiều. Không hệ quy chiếu nào làm cho hai chớp sáng này đồng thời, và không hệ nào đảo thứ tự của chúng. Chỉ những sự kiện cách xa nhau tới mức ánh sáng không kịp đi từ sự kiện này tới sự kiện kia mới có thể đổi thứ tự, hoặc xảy ra cùng lúc. Chương 5 vẽ các sự kiện ấy trong không thời gian và cho thấy vì sao nguyên nhân và kết quả giữ nguyên thứ tự.

::: check chk:pst-simultaneity
1. Trong @ex:pst-coach, toa phải có tốc độ bao nhiêu để ánh sáng tới cửa trước muộn gấp ba lần tới cửa sau?
2. Một hành khách trên đoàn tàu của @ex:pst-train-lag đi bộ từ đồng hồ ở cuối tàu tới đồng hồ ở đầu tàu. Độ trễ \qty{0.185}{ps} có thay đổi nếu chị chạy không? Điều gì làm thay đổi độ trễ?
3. Hai quả pháo nổ ở hai đầu một sân ga dài \qty{400}{m}, cùng một lúc theo các đồng hồ của sân ga. Một đoàn tàu chạy qua với tốc độ \qty{200}{km/h}. Theo các đồng hồ của tàu, quả nào nổ trước, và trước bao lâu?
4. Ánh sáng từ một siêu tân tinh và từ một quasar tới kính thiên văn trong cùng một đêm. Hai sự kiện ấy có đồng thời trong hệ quy chiếu của Trái Đất không? Hãy giải thích câu hỏi ấy khác câu hỏi của mục này ở chỗ nào.
:::
