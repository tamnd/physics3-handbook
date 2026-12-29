---
title: Đọc một bảng số cũ
source: content/F7-history-of-physics-to-1945/01-reading-the-past/02-rdp-old-table.md
source_hash: "87f93cc7"
translator: agent
reviewed_by: ""
---

Một bảng số cũ được viết theo cách ghi của thời nó. Trước khi dùng các con số của nó, bạn phải biết mỗi cột có nghĩa gì, đếm theo đơn vị nào, và đúng cho thời điểm nào. Mục này đọc ba dòng trong danh mục của Ptolemy, rồi theo chân Ptolemy khi ông đo một ngôi sao trong đó.

## Các cột của danh mục

Chính Ptolemy mô tả bảng của mình. Trong ấn bản của Halma, đoạn văn ấy như sau, theo bản dịch của chúng tôi: "một bảng gồm bốn cột: với mỗi chòm sao, ở cột thứ nhất chúng tôi ghi các hình của chúng; ở cột thứ hai, vị trí theo hoàng kinh trong các phần mười hai, đã quy từ các lần quan sát về đầu triều đại Antoninus, dải hoàng đạo được chia thành bốn phần bằng nhau bắt đầu tại các điểm chí và điểm phân; cột thứ ba chứa hoàng vĩ của các sao, bắc và nam; và cột thứ tư, cấp độ lớn của mỗi sao" [@ptolemy1816, p. 30]. Các hình là lời mô tả mỗi sao theo vị trí của nó trong hình vẽ của chòm sao. Cấp độ lớn là hạng độ sáng, tức cấp sao, từ 1 cho các sao sáng nhất đến 6 cho các sao mờ nhất.

| Baily | Sao | Cung | Độ | Phút | Hoàng vĩ | Cấp sao |
| --- | --- | --- | --- | --- | --- | --- |
| 469 | Regulus | Sư Tử | 2 | 30 | 0°10′ bắc | 1 |
| 510 | Spica | Xử Nữ | 26 | 40 | 2°0′ nam | 1 |
| 553 | Antares | Thiên Yết | 12 | 40 | 4°0′ nam | 2 |

: Ba dòng trong danh mục của Ptolemy theo ấn bản của Peters và Knobel, kèm số hiệu của Baily và tên hiện đại [@peters1915, pp. 37 to 39]. Ptolemy gọi mỗi sao theo vị trí của nó trong hình: Regulus là ngôi sao ở tim của con Sư Tử. {#tbl:rdp-rows}

@tbl:rdp-rows cho ba dòng. Hoàng kinh được viết thành một cung hoàng đạo kèm số độ và số phút trong cung đó. Trong bản tiếng Hy Lạp của Halma, số phút được viết thành phân số của một độ, và Peters và Knobel đổi chúng ra phút, tức phần sáu mươi của một độ.

## Cung và phần sáu mươi

Mười hai cung chia vòng hoàng đạo thành mười hai phần, mỗi phần $\qty{30}{°}$, đếm về phía đông từ điểm mà Mặt Trời cắt xích đạo vào mùa xuân. Theo thứ tự, đó là Bạch Dương (Aries), Kim Ngưu (Taurus), Song Tử (Gemini), Cự Giải (Cancer), Sư Tử (Leo), Xử Nữ (Virgo), Thiên Bình (Libra), Thiên Yết (Scorpius), Nhân Mã (Sagittarius), Ma Kết (Capricornus), Bảo Bình (Aquarius) và Song Ngư (Pisces), @fig:rdp-signs. Ptolemy chia dải hoàng đạo trong bảng của ông thành bốn phần bằng nhau bắt đầu tại các điểm chí và điểm phân, nên các cung được đo từ điểm xuân phân [@ptolemy1816, p. 30]. Chúng không phải là các chòm sao đã cho chúng tên gọi: một cung là một khoảng cố định $\qty{30}{°}$, còn một chòm sao là một nhóm sao có kích thước bất kì.

::: figure fig:rdp-signs {fig=f7-01-signs width=0.62}
Mười hai cung hoàng đạo, mỗi cung là một hình quạt $\qty{30}{°}$ hoàng kinh, đếm về phía đông từ điểm xuân phân. Regulus, ở Sư Tử 2°30′, có hoàng kinh $\qty{122.5}{°}$.
:::

Một cung kèm số độ và số phút cho hoàng kinh tính bằng độ từ điểm xuân phân. Nếu cung đứng thứ $n$ trong danh sách, với $d$ độ và $m$ phút, thì
$$
\lambda = 30°\,(n - 1) + d + \frac{m}{60}.
$$ {#eq:rdp-longitude}
Sư Tử là cung thứ năm, nên Regulus có $\lambda = 120° + 2° + 30/60 = \qty{122.5}{°}$. Spica, ở Xử Nữ 26°40', có $\lambda = 150° + 26° + 40/60 = 176{,}667°$. Ptolemy viết phần lẻ của độ bằng phân số, còn một phút trong ấn bản hiện đại là $1/60$ độ. Khi tính toán, hãy viết mỗi giá trị bằng độ thập phân và chỉ làm tròn ở bước cuối.

## Hoàng kinh, hoàng vĩ và kỉ nguyên

Các góc trong bảng được đo từ hoàng đạo, vòng tròn mà Mặt Trời đi giữa các vì sao trong một năm (@sec:sky-sun-year). **Hoàng kinh** của một ngôi sao là góc đo dọc hoàng đạo về phía đông, từ điểm xuân phân đến đường tròn lớn đi qua ngôi sao và hai cực của hoàng đạo. Hoàng vĩ là góc của ngôi sao tính từ hoàng đạo dọc theo đường tròn lớn đó, về phía bắc hoặc phía nam. @fig:rdp-sphere vẽ hai góc này.

::: figure fig:rdp-sphere {fig=f7-01-sphere width=0.66}
Hoàng kinh $\lambda$ và hoàng vĩ $\beta$ của một ngôi sao. Hoàng kinh đếm dọc hoàng đạo từ điểm xuân phân, hoàng vĩ đếm về phía cực P của hoàng đạo.
:::

**Danh mục sao** là một danh sách các ngôi sao với vị trí của chúng tại một thời điểm, thường kèm theo độ sáng. Thời điểm mà các vị trí ấy đúng là **kỉ nguyên của danh mục**. Ptolemy cần một kỉ nguyên vì các hoàng kinh thay đổi. Theo lời ông, trong bản dịch của chúng tôi: "các hoàng vĩ luôn giữ nguyên, nhưng vị trí theo hoàng kinh có thể dễ dàng tìm cho những thời điểm khác, theo tốc độ một độ trong 100 năm" [@ptolemy1816, p. 30]. Ông dặn người dùng bảng trừ đi số độ thích hợp cho một thời điểm sớm hơn, và cộng thêm cho một thời điểm muộn hơn.

Các hoàng kinh tăng vì điểm xuân phân trượt về phía tây dọc hoàng đạo, đó là hiện tượng tuế sai của các điểm phân trong A1 (@sec:sky-moving-axis). Các ngôi sao gần như đứng yên với nhau, còn điểm mốc để đếm hoàng kinh của chúng thì di chuyển. Với tốc độ $p$, hoàng kinh của một ngôi sao vào năm $t$ là
$$
\lambda(t) = \lambda(t_\mathrm{e}) + p\,(t - t_\mathrm{e}),
$$ {#eq:rdp-shift}
trong đó $t_\mathrm{e}$ là kỉ nguyên của danh mục. Quy tắc của Ptolemy là @eq:rdp-shift với $p = 1°$ trong 100 năm. Tốc độ hiện đại là $\qty{50.29}{″}$ mỗi năm tại J2000 [@capitaine2003]. Tốc độ này thay đổi chậm theo thời gian, và giá trị trung bình của nó trong 265 năm trước kỉ nguyên của Ptolemy là $\qty{49.85}{″}$ mỗi năm. Quy tắc trên đúng cho các sao gần hoàng đạo. Ở xa hoàng đạo, một sự xoay nhỏ của chính hoàng đạo cũng làm thay đổi hoàng kinh, và @sec:rdp-dating sẽ trở lại điểm này.

## Ptolemy đo Regulus

Ptolemy đo một hoàng kinh như thế nào? Không thể thấy sao cùng lúc với Mặt Trời, nên ông không thể đo trực tiếp một ngôi sao từ Mặt Trời. Ông đo Mặt Trăng từ Mặt Trời lúc trời còn sáng hoặc lúc chạng vạng, rồi đo ngôi sao từ Mặt Trăng sau khi Mặt Trời lặn. Theo lời ông, "bằng cách ấy, chúng tôi lấy vị trí của mỗi sao sáng theo khoảng cách của nó đến Mặt Trăng" [@ptolemy1816, p. 12], bản dịch của chúng tôi. Dụng cụ của ông là một astrolabe, một bộ vòng có thể xoay cho khớp với hoàng đạo, với một vòng ngắm vào Mặt Trăng và một vòng khác ngắm vào ngôi sao [@ptolemy1816, p. 12].

Ông thuật lại đầy đủ một lần quan sát, @fig:rdp-regulus-chain. Hôm ấy là ngày 9 tháng Pharmouthi của lịch Ai Cập, năm thứ hai triều Antoninus, tại Alexandria. Ông đo khoảng cách từ Mặt Trời đến Mặt Trăng lúc $5\tfrac{1}{2}$ giờ phân sau giữa trưa, khi Mặt Trời đang lặn. Nửa giờ sau, khi Mặt Trời đã lặn, ông đo khoảng cách từ Mặt Trăng đến Regulus [@ptolemy1816, p. 12]. Ngày ấy là 23 tháng 2 năm 139 theo lịch của chúng ta, như một bài tập ở cuối chương cho thấy.

::: figure fig:rdp-regulus-chain {fig=f7-01-regulus-chain width=1 interactive=rdp-chain}
Chuỗi đo của Ptolemy từ Mặt Trời đến Regulus vào ngày 9 Pharmouthi năm thứ hai triều Antoninus [@ptolemy1816, p. 12]. Mỗi cung là một hiệu hoàng kinh đo được hoặc tính được. Bước nhảy tại Mặt Trăng là chuyển động của nó trong nửa giờ và sự thay đổi thị sai của nó.
:::

::: example ex:rdp-regulus (Regulus của Ptolemy)
Ptolemy cho các con số sau [@ptolemy1816, p. 12]. Mặt Trời ở Song Ngư $3\tfrac{1}{20}$°. Lúc $5\tfrac{1}{2}$ giờ sau giữa trưa, Mặt Trăng ở phía đông Mặt Trời $92\tfrac{1}{8}$°. Trong nửa giờ tiếp theo, Mặt Trăng dịch về phía đông khoảng $\tfrac{1}{4}$°. Thị sai đẩy nó về phía tây khoảng $\tfrac{1}{12}$°. Thị sai là độ dịch của vị trí nhìn thấy, do người quan sát đứng trên mặt Trái Đất chứ không ở tâm Trái Đất. Khi đó Regulus ở phía đông Mặt Trăng $57\tfrac{1}{6}$°. Hãy tìm hoàng kinh của Regulus, và viết nó thành cung và số độ.

*Ước lượng.* Mặt Trời ở gần $\qty{333}{°}$. Cộng thêm khoảng $92° + 57° = 149°$ đưa ngôi sao đến gần $\qty{122}{°}$, ở đầu cung Sư Tử.

*Lời giải.* Song Ngư là cung thứ mười hai, nên @eq:rdp-longitude cho Mặt Trời ở $330° + 3{,}05° = \qty{333.05}{°}$. Lúc $5\tfrac{1}{2}$ giờ, Mặt Trăng ở
$$
333.05° + 92.125° - 360° = \qty{65.175}{°}.
$$
Ptolemy cho Song Tử $5\tfrac{1}{6}$°, tức $\qty{65.167}{°}$, khớp đến nửa phút. Nửa giờ sau, Mặt Trăng ở $65{,}167° + 0{,}250° - 0{,}083° = \qty{65.333}{°}$, tức Song Tử $5\tfrac{1}{3}$°. Regulus ở
$$
65.333° + 57.167° = \qty{122.500}{°}.
$$
Tức là quá điểm đầu cung Sư Tử ở $\qty{120}{°}$ một khoảng $2{,}5°$, vậy là Sư Tử 2°30′, giá trị trong @tbl:rdp-rows.

*Kiểm tra.* Ptolemy viết rằng ngôi sao "ở 2°30′ của Sư Tử, và cách điểm chí mùa hè 32°30′" [@ptolemy1816, p. 12], bản dịch của chúng tôi. Điểm hạ chí ở $\qty{90}{°}$, và $122{,}5° - 90° = 32{,}5°$.
:::

Mỗi bước của chuỗi mang theo bước trước nó. Nếu vị trí của Mặt Trời sai một lượng nào đó, thì Mặt Trăng rồi Regulus cũng sai đúng lượng ấy. Ptolemy dùng cùng phương pháp này cho mọi sao sáng, nên một sai số của Mặt Trời sẽ truyền vào tất cả chúng. @sec:rdp-dating kiểm tra điều này.

## Tốc độ tuế sai của Ptolemy

Sau đó Ptolemy so sánh Regulus của mình với Regulus của Hipparchus. Vào năm thứ năm mươi của chu kì Callippus thứ ba, Hipparchus đã thấy ngôi sao cách điểm hạ chí $29\tfrac{5}{6}$° [@ptolemy1816, p. 12], tức là ở $\qty{119.83}{°}$. Ptolemy thấy $32\tfrac{1}{2}$°. Ông viết tiếp, theo bản dịch của chúng tôi, rằng ngôi sao "như vậy đã dịch về phía đông $2\tfrac{2}{3}$°", và nó đã dịch như thế "trong những năm từ lần quan sát của Hipparchus đến đầu triều đại Antoninus, thời điểm mà chúng tôi quan sát phần lớn các chuyển động của các ngôi sao, khoảng 265 năm sau Hipparchus. Từ đó chúng tôi nhận định rằng các ngôi sao dịch về phía đông khoảng một độ trong một trăm năm, như Hipparchus dường như đã ngờ tới" [@ptolemy1816, p. 13].

Rồi ông trích cuốn sách của Hipparchus về độ dài của năm, theo bản dịch của chúng tôi: "vì nếu do nguyên nhân này mà các điểm chí và các điểm phân đã dịch về phía tây không dưới một phần trăm độ mỗi năm, thì trong 300 năm chúng phải dịch 3 độ" [@ptolemy1816, p. 13]. Trong câu này, một phần trăm độ là một cận dưới. Ptolemy thấy Regulus của chính ông phù hợp với nó, và ông dùng giá trị tròn một độ mỗi thế kỉ làm tốc độ cho toàn bộ bảng của mình.

Tốc độ của Ptolemy theo đơn vị hiện đại là
$$
p_\mathrm{P} = \frac{2\tfrac{2}{3}° \times 3600''/°}{265\ \text{years}} = \qty{36.2}{″}\ \text{a year},
$$ {#eq:rdp-ptolemy-rate}
so với tốc độ trung bình thực $\qty{49.85}{″}$ mỗi năm trong cùng những năm đó. Tốc độ của ông bằng 0,73 lần tốc độ thực. @fig:rdp-regulus-time vẽ hai tốc độ này trên hoàng kinh của Regulus. Từ các vị trí hiện đại, hoàng kinh thực của Regulus là $\qty{120.37}{°}$ vào năm 128 TCN và $\qty{124.04}{°}$ tại kỉ nguyên của Ptolemy, năm 137,5. Giá trị của Hipparchus nhỏ hơn $0{,}54°$, và của Ptolemy nhỏ hơn $1{,}5°$. Hiệu giữa hai giá trị, $2{,}67°$, nhỏ hơn độ thay đổi thực, $3{,}67°$.

::: figure fig:rdp-regulus-time {fig=f7-01-regulus-time width=0.86 interactive=rdp-precession}
Hoàng kinh của Regulus theo thời gian. Đường liền là hoàng kinh thực, tính từ Bright Star Catalogue [@hoffleit1991] và tuế sai của Capitaine và cộng sự [@capitaine2003]. Các dấu rỗng là giá trị của Hipparchus và Ptolemy [@ptolemy1816, p. 12]. Đường nét đứt qua chúng là tốc độ của Ptolemy, một độ trong một trăm năm.
:::

::: check chk:rdp-old-table
1. Antares ở Thiên Yết 12°40'. Hãy tìm hoàng kinh của nó bằng độ thập phân.
2. Theo quy tắc của Ptolemy, Regulus sẽ có hoàng kinh bao nhiêu vào năm 2000? Hoàng kinh thực của nó ứng với điểm xuân phân J2000 vào khoảng $\qty{149.8}{°}$. Chênh lệch là bao nhiêu?
3. Vì sao một sai số về vị trí của Mặt Trời vào ngày 23 tháng 2 năm 139 lại truyền vào hoàng kinh của Regulus?
:::
