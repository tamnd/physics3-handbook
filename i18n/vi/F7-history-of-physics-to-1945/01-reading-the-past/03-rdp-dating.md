---
title: Định niên đại một bảng số từ các con số của nó
source: content/F7-history-of-physics-to-1945/01-reading-the-past/03-rdp-dating.md
source_hash: "9b956ae9"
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
t = 2000 - \frac{27.075° \times 3600''/°}{\qty{50.08}{″}\ \text{a year}} = 2000 - 1946 = 54,
$$
và sai số chuẩn tính theo năm là $0{,}046 × 3600/50{,}08 = 3{,}3$ năm. Trung bình, các con số của danh mục đúng cho năm $54 ± 3$.

*Kiểm tra.* Giải công thức tuế sai hiện đại để tìm đúng năm, không qua tốc độ trung bình, cho năm 53,5, trùng đến nửa năm. Cả 21 sao của bộ dữ liệu cho năm $57 ± 5$.
:::

Năm của các con số, năm 54, sớm hơn kỉ nguyên mà Ptolemy nêu 84 năm. Peters và Knobel tìm được kết quả cùng loại với các sao thuộc dải hoàng đạo trong ấn bản của họ: "sai số trung bình +34′,9, tương đương 42 năm, đưa kỉ nguyên thật của danh mục Ptolemy về năm 58" [@peters1915, p. 15], bản dịch của chúng tôi. Họ nói thêm rằng năm này gần với năm 63, năm mà Bode đã chọn [@peters1915, p. 15]. Năm của họ và năm của chúng ta lệch nhau 4 năm, hơn một sai số chuẩn một chút.

## Vì sao chọn các sao gần hoàng đạo

@eq:rdp-years giả thiết rằng tuế sai làm mọi hoàng kinh thay đổi cùng một lượng. Điều đó đúng ở gần hoàng đạo. Chính hoàng đạo cũng xoay chậm, khoảng $\qty{47}{″}$ mỗi thế kỉ, và ở xa nó sự xoay này làm các hoàng kinh thay đổi những lượng khác nhau. Với 15 sao, tuế sai từ năm 137,5 đến năm 2000 nằm giữa $\qty{25.87}{°}$ và $\qty{25.97}{°}$, lệch không quá $0{,}05°$ so với giá trị của nó trên hoàng đạo, $\qty{25.91}{°}$. Với Vega, ở hoàng vĩ $62°$, nó là $\qty{25.79}{°}$, và với Deneb, ở $60°$, là $\qty{25.52}{°}$. Vì lí do này, một ngôi sao như Deneb sẽ làm năm tìm được dịch đi khoảng 28 năm, ngay cả khi hoàng kinh của nó hoàn toàn chính xác. Vì thế các sao ở cao bị loại khỏi giá trị trung bình. Arcturus cũng bị loại. Chuyển động riêng hơn 2″ mỗi năm làm nó dịch khoảng một độ trong 1860 năm, và một sai số nhỏ của chuyển động ấy sẽ làm năm của nó dịch đi.

## Năm tìm được chắc chắn đến đâu

Độ tản mát của các độ dịch cho biết mỗi hoàng kinh tốt đến đâu. Các hoàng kinh của Ptolemy được cho đến $10'$, nên riêng việc làm tròn đã rải chúng đều trên một khoảng $10'$. Một phân bố đều có bề rộng $w$ có độ lệch chuẩn $w/\sqrt{12}$, ở đây là $10'/\sqrt{12} = 2{,}9' = 0{,}048°$. Các độ dịch tản mát $0{,}179°$, gần gấp bốn lần. Phần lớn độ tản mát đến từ việc đo hoặc chép các hoàng kinh, không phải từ việc làm tròn.

Sai số chuẩn 3 năm chỉ đo phần sai số thay đổi từ sao này sang sao khác. Một sai số giống nhau cho mọi sao không hiện ra trong độ tản mát, và nó không giảm theo $\sqrt{15}$. Nó làm dịch năm tìm được, và không gì trong 15 con số có thể cho thấy nó. Đó là một sai số hệ thống, theo cách nói của F2 (@sec:sys-what). Một sai số chung $1{,}1°$ của các hoàng kinh sẽ làm năm dịch đi $1{,}1 × 3600/50{,}08 = 79$ năm. Để hiểu kết quả, bạn phải hỏi một sai số chung có thể đến từ đâu.

## Hai cách hiểu

So sánh danh mục với các hoàng kinh thực tại chính kỉ nguyên của nó, năm 137,5. Tuế sai thực từ năm 137,5 đến năm 2000 là $\qty{25.91}{°}$, nên sai số trung bình của 15 hoàng kinh là
$$
\overline{\Delta\lambda} = 25.911° - 27.075° = \qty{-1.164}{°},
$$ {#eq:rdp-mean-error}
với sai số chuẩn $0{,}04°$. Cả 15 sao đều lùi sau vị trí thực của chúng: các sai số chạy từ $-0{,}94°$ với Pollux đến $-1{,}54°$ với Regulus. @fig:rdp-stars vẽ sai số của mỗi sao theo hoàng kinh của nó.

::: figure fig:rdp-stars {fig=f7-01-stars width=1 interactive=rdp-dating}
Sai số của mỗi hoàng kinh trong danh mục tại kỉ nguyên của nó, năm 137,5, theo hoàng kinh. Chấm đặc: 15 sao của @tbl:rdp-stars. Chấm rỗng: sáu sao sáng cách hoàng đạo hơn $\qty{15}{°}$, không dùng. Các đường: giá trị trung bình của 15 sao, sai số mà cách hiểu (a) dự đoán, và số không. Dữ liệu: [@peters1915] và [@hoffleit1991].
:::

**Cách hiểu (a): danh mục của Hipparchus.** Delambre, Peters và Knobel cho rằng danh mục này là danh mục của Hipparchus, với $2°40'$ được cộng vào mọi hoàng kinh. Knobel viết rằng nó "rất có thể là danh mục của Hipparchus, được quy đổi bằng cách cộng một hằng số vào các hoàng kinh, và giữ nguyên các hoàng vĩ gốc của ông" [@peters1915, p. 15], bản dịch của chúng tôi. Giả sử các hoàng kinh của Hipparchus đúng vào năm 128 TCN, năm ông đo Regulus. Tuế sai thực từ năm 128 TCN đến năm 137,5 là $\qty{3.669}{°}$. Cộng thêm $2{,}667°$ của Ptolemy thì mọi hoàng kinh vẫn lùi sau một lượng
$$
2.667° - 3.669° = \qty{-1.003}{°}.
$$
Khi đó các hoàng kinh sẽ đúng cho năm mà tuế sai thực kể từ năm 128 TCN đạt $2{,}667°$, tức năm 65.

**Cách hiểu (b): một sai số của Mặt Trời của Ptolemy.** Ptolemy đo các sao sáng từ Mặt Trăng, và Mặt Trăng từ Mặt Trời. Sau đó ông đo "các sao gần chúng nhất, rồi đến các sao khác" [@ptolemy1816, p. 13], bản dịch của chúng tôi. Vì thế một sai số trong vị trí Mặt Trời của ông sẽ truyền vào mọi hoàng kinh. Trong ví dụ ở @sec:rdp-old-table, Mặt Trời của ông ở $\qty{333.05}{°}$. Mặt Trời thực lúc $5\tfrac{1}{2}$ giờ sau giữa trưa ngày 23 tháng 2 năm 139 tại Alexandria ở $\qty{333.77}{°}$, theo các công thức của Meeus [@meeus1998, ch. 25]. Mặt Trời của Ptolemy lùi sau $0{,}72°$. Mặt Trăng của ông, $\qty{65.17}{°}$, là Mặt Trăng nhìn từ Alexandria. Nó bằng Mặt Trời của ông cộng một khoảng cách đo được. Ptolemy nói thêm rằng phép tính chuyển động và thị sai của ông cho cùng vị trí ấy [@ptolemy1816, p. 12]. Mặt Trăng nhìn thấy tối hôm ấy ở $\qty{66.28}{°}$, theo lí thuyết Mặt Trăng trong Meeus cùng thị sai cho Alexandria [@meeus1998, ch. 47]. Phép tính này dùng $\Delta T = \qty{9000}{s}$ cho độ trễ của Trái Đất quay so với thời gian đều. Công thức của Espenak và Meeus cho $\qty{9220}{s}$ với năm 139 [@espenak2006], và chênh lệch ấy chỉ dời Mặt Trăng $0{,}03°$. Vậy Mặt Trăng của ông lùi sau Mặt Trăng nhìn thấy $1{,}11°$.

Vì sao Mặt Trăng của ông lùi sau nhiều hơn Mặt Trời của ông $0{,}39°$? Khi ấy Mặt Trời đang lặn: lúc $5\tfrac{1}{2}$ giờ, nó chỉ cao $1{,}0°$ trên đường chân trời. Không khí làm ánh sáng bị bẻ cong và nâng một thiên thể ở gần đường chân trời lên, trung bình $34'$ ngay tại đường chân trời [@usno2026rst]. Ở độ cao $1{,}0°$, độ nâng khoảng $22'$, theo công thức của Saemundsson [@meeus1998, ch. 16]. Tối hôm ấy hoàng đạo dựng đứng trên đường chân trời phía tây. Vì thế độ nâng dời Mặt Trời nhìn thấy về phía đông dọc hoàng đạo $0{,}36°$, về phía Mặt Trăng. Mặt Trăng ở cao $75°$ nên chỉ được nâng chưa tới $1'$. Do đó khoảng cách đo được từ Mặt Trời đến Mặt Trăng ngắn đi $0{,}36°$, và Mặt Trăng bị đặt lệch về phía tây đúng lượng ấy. Khoảng cách giữa Mặt Trời nhìn thấy và Mặt Trăng nhìn thấy tính ra là $92{,}15°$, còn Ptolemy đo được $92\tfrac{1}{8}° = 92{,}125°$. Như vậy $1{,}11°$ gồm $0{,}72°$ từ Mặt Trời của ông, $0{,}36°$ từ khúc xạ và $0{,}03°$ từ việc đọc dụng cụ. Phần của khúc xạ thay đổi rất nhanh theo thời điểm: sớm hơn hoặc muộn hơn sáu phút, nó sẽ là $0{,}26°$ hoặc $0{,}51°$.

## Một con số sai đứng sau cả hai

Một buổi tối không cho được sai số trung bình của cả danh mục, nhưng độ dài của năm thì cho được. Ptolemy lấy độ dài năm của Hipparchus. Hipparchus viết rằng năm Mặt Trời "gồm ba trăm sáu mươi lăm ngày và một phần tư, bớt đi chừng một phần ba trăm của một ngày và một đêm" [@ptolemy1813, p. 164], bản dịch của chúng tôi. Tức là
$$
365 + \tfrac{1}{4} - \tfrac{1}{300} = \qty{365.24667}{d}.
$$ {#eq:rdp-year}
Ptolemy chia $360°$ cho năm này để được chuyển động trung bình của Mặt Trời của ông, $0;59,8,17,13,12,31$ độ mỗi ngày [@ptolemy1813, pp. 165 to 166].

Năm thực của thời ấy suy ra từ hoàng kinh trung bình của Mặt Trời trong Meeus [@meeus1998, ch. 25]. Vào năm 139, Mặt Trời trung bình đi được $\qty{36000.759}{°}$ trong một thế kỉ 36 525 ngày, nên năm chí tuyến dài
$$
\frac{360° \times 36\,525\ \text{d}}{36\,000.759°} = \qty{365.24230}{d}.
$$ {#eq:rdp-true-year}
Năm của Hipparchus dài hơn $\qty{0.00436}{d}$. Trong khoảng thời gian ấy Mặt Trời đi được $0{,}00436 × 0{,}98565° = 0{,}00430°$, tức $\qty{15.5}{″}$. Một Mặt Trời tính theo năm này tụt lại sau Mặt Trời thực $\qty{15.5}{″}$ mỗi năm.

Hipparchus định vị Mặt Trời của ông bằng chính các điểm phân ông đo. Ptolemy so các điểm phân của ông năm 139 và 140 với các điểm phân của Hipparchus "trong 285 năm Ai Cập" [@ptolemy1813, pp. 161 to 162], bản dịch của chúng tôi. Qua 285 năm, độ tụt cộng lại thành $285 × 15{,}5'' = 1{,}23°$. Chính các bảng của Ptolemy cho cùng kết quả mà không cần chọn điểm bắt đầu. Mặt Trời trung bình của ông ở $330°45'$ lúc giữa trưa ngày đầu tháng Thoth của năm thứ nhất triều Nabonassar [@ptolemy1813, p. 205]. Đếm lùi 885 năm Ai Cập, mỗi năm 365 ngày, từ ngày 20 tháng 7 năm 138 thì ngày ấy là 26 tháng 2 năm 747 TCN. So với Mặt Trời trung bình của Meeus, Mặt Trời trung bình của ông đi trước $0{,}11°$ vào năm 146 TCN, lúc Hipparchus đo các điểm phân. Đến năm 137,5 nó lùi sau $1{,}10°$, còn danh mục lùi sau $1{,}16° ± 0{,}04°$. Chương trình của bộ dữ liệu `data/F7/almagest-stars` làm phép tính này.

Vì sao ngày 23 tháng 2 Mặt Trời của ông chỉ lùi sau $0{,}72°$? Hôm ấy Mặt Trời trung bình của ông lùi sau $1{,}11°$, nhưng phần hiệu chỉnh cho chuyển động không đều của Mặt Trời lại lớn hơn $0{,}41°$. Ông đặt điểm viễn địa, nơi Mặt Trời đi chậm nhất, ở Song Tử $5\tfrac{1}{2}$° [@ptolemy1813, p. 205], lệch về phía tây $5{,}6°$ so với vị trí thực. Tâm sai $\tfrac{1}{24}$ của ông [@ptolemy1813, p. 184] cho phần hiệu chỉnh lớn nhất $2{,}39°$ thay vì $2{,}00°$ như thực tế. Qua một năm các sai số này bù trừ nhau, và sai số trung bình là sai số của Mặt Trời trung bình. Cũng chính năm sai ấy giải thích vì sao tuế sai của Ptolemy chậm.

::: example ex:rdp-year (Tuế sai từ một Mặt Trời bị tụt lại)
Ptolemy so các hoàng kinh của ông với các hoàng kinh của Hipparchus 265 năm trước đó (@sec:rdp-old-table). Giả sử cả hai đều đo các sao từ Mặt Trời của mình, và Mặt Trời của Hipparchus đúng vào thời của ông. Ptolemy sẽ tìm thấy độ dịch và tốc độ bao nhiêu?

*Ước lượng.* Tốc độ thực khoảng $50''$ mỗi năm, còn Mặt Trời tụt lại khoảng $15''$ mỗi năm. Các sao có vẻ dịch đi bằng hiệu số, khoảng $35''$ mỗi năm.

*Lời giải.* Cách hiểu (a) đã cho tuế sai thực trong 265 năm, $\qty{3.669}{°}$. Trong thời gian ấy Mặt Trời của Ptolemy tụt lại $265 × 15{,}48'' = 1{,}139°$. Các sao của ông cũng tụt lại đúng chừng ấy, nên độ dịch ông tìm được là
$$
3.669° - 1.139° = \qty{2.53}{°},
$$ {#eq:rdp-slip-shift}
tức $2{,}53 × 3600/265 = \qty{34.4}{″}$ mỗi năm. Ptolemy tìm được $2\tfrac{2}{3}° = 2{,}667°$, tức $\qty{36.2}{″}$ mỗi năm (@eq:rdp-ptolemy-rate).

*Kiểm tra.* Tính theo tốc độ cũng ra như vậy: $49{,}84'' - 15{,}48'' = 34{,}36''$ mỗi năm. Phần còn lại $0{,}14°$ nhỏ hơn độ tản mát của từng sao, $0{,}18°$, mà Ptolemy thì so từng sao một.
:::

Lập luận này không mới. Bản in của Halma năm 1813 dẫn nó từ Laplace. Hipparchus "đã cho rằng năm quá dài, và do đó chuyển động của Mặt Trời nhỏ hơn thực, nên rõ ràng sai số này đã làm giảm các hoàng kinh của Mặt Trời và Mặt Trăng mà Ptolemy dùng" [@ptolemy1813, p. xxv], bản dịch của chúng tôi. Laplace lấy năm thực vào thời Hipparchus là 365,24234 ngày, gần với @eq:rdp-true-year. Ông kết luận rằng nên tin Ptolemy khi ông nói đã tự quan sát các sao của mình, "kể cả những sao cấp sáu" [@ptolemy1813, pp. xxv to xxvi], bản dịch của chúng tôi.

::: figure fig:rdp-readings {fig=f7-01-readings width=0.84}
Sai số trung bình của 15 hoàng kinh bên cạnh các sai số mà hai cách hiểu dự đoán. Cách hiểu (b): sai số của Mặt Trời trung bình của Ptolemy vào năm 137,5, sinh ra từ năm của Hipparchus. Bên dưới là sai số của Mặt Trời của ông vào tối ngày 23 tháng 2 năm 139.
:::

::: experiment xp:rdp-catalogues (Hai danh mục cách nhau 1860 năm)
Peters bắt đầu so sánh danh mục của Ptolemy với các vị trí hiện đại vào năm 1876 hoặc đầu năm 1877, để biết "một vị trí của Ptolemy có thể sai đến mức nào" [@peters1915, p. 7], bản dịch của chúng tôi. Ông tính vị trí của mọi sao trong danh mục của Ptolemy từ danh mục hiện đại của Piazzi [@peters1915, p. 8]. Ông tính cho một kỉ nguyên mà ông giả định là năm 100, chứ không phải năm 138 mà Ptolemy nêu. Bộ dữ liệu của cuốn sách này làm lại phép so sánh cho 21 sao sáng với Bright Star Catalogue [@hoffleit1991] và tuế sai của Capitaine và cộng sự [@capitaine2003]. Chương trình và bảng số nằm trong `data/F7/almagest-stars`.
:::

## Những gì các con số trả lời được

Hai cách hiểu giải thích được những gì? Cách hiểu (a) dự đoán $-1{,}00°$, còn dữ liệu cho $-1{,}16° ± 0{,}04°$. Phần còn lại, $0{,}16°$, bằng bốn sai số chuẩn, nhưng sai số chuẩn không bao gồm một sai số chung của Hipparchus. Chính Regulus của ông, $\qty{119.83}{°}$, lùi sau vị trí thực vào năm 128 TCN $0{,}54°$, nên các hoàng kinh của ông có thể mang một sai số chung vài phần mười độ. Cách hiểu (b) dự đoán $-1{,}10°$ từ các bảng Mặt Trời của Ptolemy, cách dữ liệu $0{,}06°$. Drayson đã chỉ ra rằng việc bỏ qua khúc xạ có thể đưa vào các hoàng kinh những sai số "đến 1°" [@peters1915, p. 14], bản dịch của chúng tôi. Buổi tối ngày 23 tháng 2 cho thấy một sai số như thế, $0{,}36°$, trong một lần đo.

Vậy độ lớn của sai số chung không còn cần đến danh mục của Hipparchus: một năm sai giải thích được nó, và cả tuế sai chậm của Ptolemy. Nhưng riêng độ lớn ấy không cho thấy Ptolemy đã quan sát mọi ngôi sao. Cộng $2°40'$ vào các vị trí của Hipparchus cũng cho $-1{,}00°$, gần như nhau, vì chính $2°40'$ ấy đến từ cùng một Mặt Trời bị tụt lại. Chính Ptolemy viết rằng ông thấy khoảng cách giữa các ngôi sao gần như đúng như Hipparchus đã thấy, còn khoảng cách của chúng đến các điểm chí và điểm phân thì lớn hơn khoảng $2\tfrac{2}{3}$° [@ptolemy1816, p. 13]. Peters và Knobel kết luận rằng "phép hiệu chỉnh của ông cho Hipparchus không thể biểu diễn các vị trí quan sát được vào năm 138" [@peters1915, p. 15], bản dịch của chúng tôi. Các con số ở đây ủng hộ nửa đầu của câu ấy: các vị trí không đúng cho năm 138. Ai đã làm ra chúng, và làm thế nào, là câu hỏi mà riêng sai số trung bình không trả lời được.

Những gì các con số trả lời được thì hữu ích cho bất kì ai đọc danh mục. Các hoàng kinh của nó lùi sau khoảng $1{,}2°$ so với kỉ nguyên được nêu, với độ tản mát khoảng $0{,}18°$ từ sao này sang sao khác. Ai dùng bảng này để kiểm tra một lần quan sát cổ cần biết điều đó. Định niên đại bằng tuế sai biến một danh sách con số thành bằng chứng về những người đã làm ra nó.

::: check chk:rdp-dating
1. Độ dịch trung bình của 15 sao là $\qty{27.075}{°}$. Nó sẽ bằng bao nhiêu nếu các hoàng kinh đúng cho năm 137,5?
2. Vì sao sai số chuẩn 3 năm không bao gồm một sai số của Mặt Trời của Ptolemy?
3. Mỗi cách hiểu dự đoán sai số trung bình bao nhiêu, và mỗi dự đoán cách dữ liệu bao xa?
:::
