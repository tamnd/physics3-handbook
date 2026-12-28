---
title: Định niên đại một bảng số từ các con số của nó
source: content/F7-history-of-physics-to-1945/01-reading-the-past/03-rdp-dating.md
source_hash: "650c6b57"
translator: agent
reviewed_by: ""
---

Ptolemy cho các hoàng kinh của mình ứng với đầu triều đại Antoninus. Ông đếm các năm của một triều đại theo lịch Ai Cập, có năm dài 365 ngày, bắt đầu vào ngày đầu tiên của tháng Thoth. Năm thứ hai triều Antoninus bắt đầu vào ngày 20 tháng 7 năm 138, như một bài tập ở cuối chương cho thấy, nên năm thứ nhất bắt đầu vào ngày 20 tháng 7 năm 137. Kỉ nguyên được nêu là năm 137,5. Chính các hoàng kinh cũng mang một niên đại, vì chúng tăng khoảng một độ trong 72 năm. Mục này đọc niên đại ấy từ 15 ngôi sao và hỏi nó có nghĩa là gì.

## Ý tưởng

Lấy một ngôi sao trong danh mục và tìm chính ngôi sao ấy trong một danh mục hiện đại. Danh mục hiện đại cho vị trí của nó tại J2000, thời điểm bắt đầu năm 2000, và chuyển động riêng của nó, tức chuyển động chậm của ngôi sao trên bầu trời. Đưa ngôi sao lùi về thời Ptolemy theo chuyển động riêng của nó, và viết hoàng kinh của nó ứng với điểm xuân phân J2000 là $\lambda_{2000}$. Độ dịch
$$
D = \lambda_{2000} - \lambda_\mathrm{P}
$$ {#eq:rdp-shift-d}
so với hoàng kinh $\lambda_\mathrm{P}$ của Ptolemy là tuế sai giữa năm mà hoàng kinh của ông đúng và năm 2000. Nếu $\bar p$ là tốc độ tuế sai trung bình trong khoảng thời gian đó, thì năm ấy là
$$
t = 2000 - \frac{D}{\bar p}.
$$ {#eq:rdp-years}
Đọc ra năm của một bảng số từ các hoàng kinh của nó theo cách này là **định niên đại bằng tuế sai**. Theo tuế sai của Capitaine và cộng sự, tốc độ trung bình giữa năm 137,5 và năm 2000 là $\bar p = \qty{50.08}{″}$ mỗi năm [@capitaine2003]. Tốc độ trung bình phụ thuộc một chút vào năm, nên muốn có đáp số chính xác thì phải tìm năm và tốc độ cùng lúc: thử một năm, tìm tốc độ của nó rồi lặp lại.

Một ngôi sao cho một năm, và các sai số đo đạc và sai số chép tay của nó truyền thẳng vào năm ấy. Sai số $10'$ của một hoàng kinh là sai số $10 × 60/50{,}08 = 12$ năm. Vì thế phương pháp này cần nhiều sao và một giá trị trung bình.

## Mười lăm ngôi sao

@tbl:rdp-stars chứa 15 ngôi sao sáng nhất của danh mục nằm trong khoảng $\qty{15}{°}$ quanh hoàng đạo và có tên được xác định chắc chắn. Các dòng của Ptolemy lấy từ ấn bản của Peters và Knobel [@peters1915, pp. 35 to 41], các vị trí hiện đại lấy từ Bright Star Catalogue [@hoffleit1991]. Bộ dữ liệu `data/F7/almagest-stars` chứa các dòng này và sáu sao nữa, cùng chương trình tính hai cột cuối.

| Sao | Baily | Danh mục | $\lambda_\mathrm{P}$ (°) | $\lambda_{2000}$ (°) | $D$ (°) |
| --- | --- | --- | --- | --- | --- |
| Hamal | 375 | Bạch Dương 10°40′ | 10,667 | 37,595 | 26,928 |
| Aldebaran | 393 | Kim Ngưu 12°40′ | 42,667 | 69,771 | 27,104 |
| Elnath | 400 | Kim Ngưu 25°40′ | 55,667 | 82,569 | 26,902 |
| Castor | 424 | Song Tử 23°20′ | 83,333 | 110,321 | 26,988 |
| Pollux | 425 | Song Tử 26°40′ | 86,667 | 113,533 | 26,866 |
| Regulus | 469 | Sư Tử 2°30′ | 122,500 | 149,950 | 27,450 |
| Denebola | 488 | Sư Tử 24°30′ | 144,500 | 171,834 | 27,334 |
| Spica | 510 | Xử Nữ 26°40′ | 176,667 | 203,856 | 27,189 |
| Zubenelgenubi | 529 | Thiên Bình 18°0′ | 198,000 | 225,125 | 27,125 |
| Zubeneschamali | 531 | Thiên Bình 22°10′ | 202,167 | 229,418 | 27,251 |
| Acrab | 546 | Thiên Yết 6°20′ | 216,333 | 243,191 | 26,858 |
| Antares | 553 | Thiên Yết 12°40′ | 222,667 | 249,766 | 27,099 |
| Deneb Algedi | 624 | Ma Kết 26°20′ | 296,333 | 323,465 | 27,132 |
| Sadalmelik | 630 | Bảo Bình 6°20′ | 306,333 | 333,344 | 27,011 |
| Sadalsuud | 632 | Ma Kết 26°30′ | 296,500 | 323,386 | 26,886 |

: 15 ngôi sao trong khoảng $\qty{15}{°}$ quanh hoàng đạo. Danh mục: hoàng kinh của Ptolemy [@peters1915, pp. 35 to 41]. $\lambda_{2000}$: hoàng kinh hiện đại ứng với điểm xuân phân J2000, với ngôi sao đã được đưa lùi theo chuyển động riêng về năm 137,5 [@hoffleit1991]. $D$: độ dịch trong @eq:rdp-shift-d. {#tbl:rdp-stars}

::: example ex:rdp-dating (Năm của danh mục)
Hãy tìm độ dịch trung bình $\bar D$ của 15 sao trong @tbl:rdp-stars, sai số chuẩn của nó, và năm mà nó cho với $\bar p = \qty{50.08}{″}$ mỗi năm.

*Ước lượng.* Các độ dịch đều gần $27°$. Tức là $27 × 3600/50 ≈ 1940$ năm, nên năm cần tìm ở gần năm 60.

*Lời giải.* Tổng của 15 độ dịch là $\qty{406.12}{°}$, nên $\bar D = 406{,}12°/15 = \qty{27.075}{°}$. Độ lệch chuẩn của các độ dịch là $s = \qty{0.179}{°}$ (@sec:rep-standard-deviation), và sai số chuẩn của giá trị trung bình là $s/\sqrt{15} = \qty{0.046}{°}$ (@sec:rep-standard-error). Với @eq:rdp-years,
$$
t = 2000 - \frac{27.075° × 3600''/°}{\qty{50.08}{″}\ \text{a year}} = 2000 - 1946 = 54,
$$
và sai số chuẩn tính theo năm là $0{,}046 × 3600/50{,}08 = 3{,}3$ năm. Trung bình, các con số của danh mục đúng cho năm $54 ± 3$.

*Kiểm tra.* Giải công thức tuế sai hiện đại để tìm đúng năm, không qua tốc độ trung bình, cho năm 53,5, trùng đến nửa năm. Cả 21 sao của bộ dữ liệu cho năm $57 ± 5$.
:::

Năm của các con số, năm 54, sớm hơn kỉ nguyên mà Ptolemy nêu 84 năm. Peters và Knobel tìm được kết quả cùng loại với các sao thuộc dải hoàng đạo trong ấn bản của họ: "sai số trung bình +34′,9, tương đương 42 năm, đưa kỉ nguyên thật của danh mục Ptolemy về năm 58" [@peters1915, p. 15], bản dịch của chúng tôi. Họ nói thêm rằng năm này gần với năm 63, năm mà Bode đã chọn [@peters1915, p. 15]. Năm của họ và năm của chúng ta lệch nhau 4 năm, hơn một sai số chuẩn một chút.

## Vì sao chọn các sao gần hoàng đạo

@eq:rdp-years giả thiết rằng tuế sai làm mọi hoàng kinh thay đổi cùng một lượng. Điều đó đúng ở gần hoàng đạo. Chính hoàng đạo cũng xoay chậm, khoảng $\qty{47}{″}$ mỗi thế kỉ, và ở xa nó sự xoay này làm các hoàng kinh thay đổi những lượng khác nhau. Với 15 sao, tuế sai từ năm 137,5 đến năm 2000 nằm giữa $\qty{25.87}{°}$ và $\qty{25.97}{°}$, lệch không quá $0{,}05°$ so với giá trị của nó trên hoàng đạo, $\qty{25.91}{°}$. Với Vega, ở hoàng vĩ $62°$, nó là $\qty{25.79}{°}$, và với Deneb, ở $60°$, là $\qty{25.52}{°}$. Vì lí do này, một ngôi sao như Deneb sẽ làm năm tìm được dịch đi khoảng 28 năm, ngay cả khi hoàng kinh của nó hoàn toàn chính xác. Vì thế các sao ở cao bị loại khỏi giá trị trung bình. Arcturus cũng bị loại. Chuyển động riêng hơn 2″ mỗi năm làm nó dịch khoảng một độ trong 1860 năm, và một sai số nhỏ của chuyển động ấy sẽ làm năm của nó dịch đi.

## Năm tìm được chắc chắn đến đâu

Độ tản mát của các độ dịch cho biết mỗi hoàng kinh tốt đến đâu. Các hoàng kinh của Ptolemy được cho đến $10'$, nên riêng việc làm tròn đã rải chúng đều trên một khoảng $10'$. Một phân bố đều có bề rộng $w$ có độ lệch chuẩn $w/\sqrt{12}$, ở đây là $10'/\sqrt{12} = 2{,}9' = 0{,}048°$. Các độ dịch tản mát $0{,}179°$, gần gấp bốn lần. Phần lớn độ tản mát đến từ việc đo hoặc chép các hoàng kinh, không phải từ việc làm tròn.

Sai số chuẩn 3 năm chỉ đo phần sai số thay đổi từ sao này sang sao khác. Một sai số giống nhau cho mọi sao không hiện ra trong độ tản mát, và nó không giảm theo $\sqrt{15}$. Nó làm dịch năm tìm được, và không gì trong 15 con số có thể cho thấy nó. Đó là một sai số hệ thống, theo cách nói của F2 (@sec:sys-what). Một sai số chung $0{,}72°$ của các hoàng kinh sẽ làm năm dịch đi $0{,}72 × 3600/49{,}85 = 52$ năm. Để hiểu kết quả, bạn phải hỏi một sai số chung có thể đến từ đâu.

## Hai cách hiểu

So sánh danh mục với các hoàng kinh thực tại chính kỉ nguyên của nó, năm 137,5. Tuế sai thực từ năm 137,5 đến năm 2000 là $\qty{25.91}{°}$, nên sai số trung bình của 15 hoàng kinh là
$$
\overline{\Delta\lambda} = 25.911° - 27.075° = \qty{-1.164}{°},
$$ {#eq:rdp-mean-error}
với sai số chuẩn $0{,}04°$. Cả 15 sao đều lùi sau vị trí thực của chúng: các sai số chạy từ $-0{,}94°$ với Pollux đến $-1{,}54°$ với Regulus. @fig:rdp-stars vẽ sai số của mỗi sao theo hoàng kinh của nó.

::: figure fig:rdp-stars {fig=f7-01-stars width=1}
Sai số của mỗi hoàng kinh trong danh mục tại kỉ nguyên của nó, năm 137,5, theo hoàng kinh. Chấm đặc: 15 sao của @tbl:rdp-stars. Chấm rỗng: sáu sao sáng cách hoàng đạo hơn $\qty{15}{°}$, không dùng. Các đường: giá trị trung bình của 15 sao, và các sai số mà hai cách hiểu dự đoán. Dữ liệu: [@peters1915] và [@hoffleit1991].
:::

**Cách hiểu (a): danh mục của Hipparchus.** Delambre, Peters và Knobel cho rằng danh mục này là danh mục của Hipparchus, với $2°40'$ được cộng vào mọi hoàng kinh. Knobel viết rằng nó "rất có thể là danh mục của Hipparchus, được quy đổi bằng cách cộng một hằng số vào các hoàng kinh, và giữ nguyên các hoàng vĩ gốc của ông" [@peters1915, p. 15], bản dịch của chúng tôi. Giả sử các hoàng kinh của Hipparchus đúng vào năm 128 TCN, năm ông đo Regulus. Tuế sai thực từ năm 128 TCN đến năm 137,5 là $\qty{3.669}{°}$. Cộng thêm $2{,}667°$ của Ptolemy thì mọi hoàng kinh vẫn lùi sau một lượng
$$
2.667° - 3.669° = \qty{-1.003}{°}.
$$
Khi đó các hoàng kinh sẽ đúng cho năm mà tuế sai thực kể từ năm 128 TCN đạt $2{,}667°$, tức năm 65.

**Cách hiểu (b): một sai số của Mặt Trời của Ptolemy.** Ptolemy đo các sao sáng từ Mặt Trăng, và Mặt Trăng từ Mặt Trời. Sau đó ông đo "các sao gần chúng nhất, rồi đến các sao khác" [@ptolemy1816, p. 13], bản dịch của chúng tôi. Vì thế một sai số trong vị trí Mặt Trời của ông sẽ truyền vào mọi hoàng kinh. Trong ví dụ ở @sec:rdp-old-table, Mặt Trời của ông ở $\qty{333.05}{°}$. Mặt Trời thực lúc $5\tfrac{1}{2}$ giờ sau giữa trưa ngày 23 tháng 2 năm 139 tại Alexandria ở $\qty{333.77}{°}$, theo các công thức của Meeus [@meeus1998, ch. 25]. Mặt Trời của Ptolemy lùi sau $0{,}72°$. Mặt Trăng của ông, $\qty{65.17}{°}$, lùi sau Mặt Trăng thực tối hôm ấy khoảng $1{,}0°$, theo lí thuyết Mặt Trăng trong Meeus [@meeus1998, ch. 47]. Một Mặt Trời hay một Mặt Trăng lệch về phía tây $0{,}7°$ đến $1{,}0°$ làm mọi ngôi sao lệch về phía tây đúng lượng ấy. @fig:rdp-readings đặt hai cách hiểu cạnh dữ liệu.

::: figure fig:rdp-readings {fig=f7-01-readings width=0.8}
Sai số trung bình của 15 hoàng kinh bên cạnh các sai số mà hai cách hiểu dự đoán. Cách hiểu (b) dùng một buổi tối, ngày 23 tháng 2 năm 139: các sai số của Mặt Trời và Mặt Trăng của Ptolemy khi ấy.
:::

::: experiment xp:rdp-catalogues (Hai danh mục cách nhau 1860 năm)
Peters bắt đầu so sánh danh mục của Ptolemy với các vị trí hiện đại vào năm 1876 hoặc đầu năm 1877, để biết "một vị trí của Ptolemy có thể sai đến mức nào" [@peters1915, p. 7], bản dịch của chúng tôi. Ông tính vị trí của mọi sao trong danh mục của Ptolemy từ danh mục hiện đại của Piazzi [@peters1915, p. 8]. Ông tính cho một kỉ nguyên mà ông giả định là năm 100, chứ không phải năm 138 mà Ptolemy nêu. Bộ dữ liệu của cuốn sách này làm lại phép so sánh cho 21 sao sáng với Bright Star Catalogue [@hoffleit1991] và tuế sai của Capitaine và cộng sự [@capitaine2003]. Chương trình và bảng số nằm trong `data/F7/almagest-stars`.
:::

Hai cách hiểu giải thích được những gì? Cách hiểu (a) dự đoán $-1{,}00°$, còn dữ liệu cho $-1{,}16° ± 0{,}04°$. Phần còn lại, $0{,}16°$, bằng bốn sai số chuẩn, nhưng sai số chuẩn không bao gồm một sai số chung của Hipparchus. Chính Regulus của ông, $\qty{119.83}{°}$, lùi sau vị trí thực vào năm 128 TCN $0{,}54°$, nên các hoàng kinh của ông có thể mang một sai số chung vài phần mười độ. Cách hiểu (b) giải thích được $0{,}72°$ với Mặt Trời của một buổi tối, hoặc $1{,}02°$ với Mặt Trăng. Một buổi tối không phải là cả danh mục, và sai số của những buổi tối khác không thể biết từ buổi tối này. Drayson đã chỉ ra thêm một nguyên nhân: khúc xạ ở gần đường chân trời có thể làm một vị trí đo được dịch đi đến một độ [@peters1915, p. 14].

Hai cách hiểu dự đoán một sai số cùng dấu và gần cùng độ lớn, nên riêng phép kiểm tra này không chọn được giữa chúng. Có thể cả hai đều đúng một phần. Chính Ptolemy viết rằng ông thấy khoảng cách giữa các ngôi sao gần như đúng như Hipparchus đã thấy, còn khoảng cách của chúng đến các điểm chí và điểm phân thì lớn hơn khoảng $2\tfrac{2}{3}$° [@ptolemy1816, p. 13]. Peters và Knobel kết luận rằng "phép hiệu chỉnh của ông cho Hipparchus không thể biểu diễn các vị trí quan sát được vào năm 138" [@peters1915, p. 15], bản dịch của chúng tôi. Các con số ở đây ủng hộ nửa đầu của câu ấy: các vị trí không đúng cho năm 138. Ai đã làm ra chúng, và làm thế nào, là câu hỏi mà riêng các hoàng kinh không trả lời được.

Những gì các con số trả lời được thì hữu ích cho bất kì ai đọc danh mục. Các hoàng kinh của nó lùi sau khoảng $1{,}2°$ so với kỉ nguyên được nêu, với độ tản mát khoảng $0{,}17°$ từ sao này sang sao khác. Ai dùng bảng này để kiểm tra một lần quan sát cổ cần biết điều đó. Định niên đại bằng tuế sai biến một danh sách con số thành bằng chứng về những người đã làm ra nó.

::: check chk:rdp-dating
1. Độ dịch trung bình của 15 sao là $\qty{27.075}{°}$. Nó sẽ bằng bao nhiêu nếu các hoàng kinh đúng cho năm 137,5?
2. Vì sao sai số chuẩn 3 năm không bao gồm một sai số của Mặt Trời của Ptolemy?
3. Mỗi cách hiểu dự đoán sai số trung bình bao nhiêu, và mỗi dự đoán cách dữ liệu bao xa?
:::
