---
title: Sai số và độ bất định
source: content/F2-measurement-and-uncertainty/01-why-measure/02-msr-error-uncertainty.md
source_hash: "09bd5b99"
translator: agent
reviewed_by: ""
---

Túi bột có một khối lượng. Đó là một khối lượng xác định, dù có ai cân nó hay không, trong phạm vi mà đại lượng đo được định nghĩa (@sec:msr-measurement). VIM gọi một giá trị phù hợp với định nghĩa của đại lượng đo là một giá trị thực. Một cái cân cho một giá trị đo được. **Sai số đo** là giá trị đo được trừ giá trị thực [@jcgm2012vim]. Nếu túi chứa 500,8 g bột và giấy, một số đọc 497 g có sai số $-3{,}8$ g.

Bạn không bao giờ biết con số đó. Để biết sai số, bạn sẽ cần giá trị thực, và nếu bạn có giá trị thực thì bạn đã không cần đo. Mọi giá trị bạn có về khối lượng của túi đều đến từ một phép đo nào đó, và mang một sai số của riêng nó. Vì vậy sai số của một phép đo là một đại lượng tồn tại mà bạn không thể tìm ra. Trong cuốn sách này, một câu cho sai số dưới dạng một con số luôn nói về một trong hai trường hợp. Trường hợp thứ nhất là một mô phỏng, trong đó chương trình biết giá trị thực vì chính nó đặt ra giá trị đó. Trường hợp thứ hai là một phép kiểm tra với một chuẩn tham chiếu tốt hơn dụng cụ rất nhiều, trong đó chuẩn tham chiếu đứng thay cho giá trị thực.

## Hai loại sai số

Sai số của một số đọc có những phần biến đổi khác nhau khi bạn lặp lại số đọc. VIM gọi tên hai phần trong số đó.

- Một sai số ngẫu nhiên thay đổi từ số đọc này sang số đọc khác theo một cách mà bạn không thể dự đoán. Ví dụ là chữ số cuối của một cái cân trong gió lùa, thời điểm bạn bấm đồng hồ bấm giây, nhiễu của một cảm biến điện thoại. Lặp lại số đọc nhiều lần thì các sai số ngẫu nhiên tản ra về cả hai phía. Giá trị trung bình của chúng tiến về không, và Chương 3 cho thấy nhanh đến mức nào.
- Một sai số hệ thống giữ nguyên từ số đọc này sang số đọc khác, hoặc thay đổi theo một cách mà bạn có thể dự đoán nếu biết nguyên nhân của nó. Ví dụ là một cái cân chỉ cao 0,6 phần trăm, một thước cuộn được in hơi ngắn, một con lắc mà bạn đo chiều dài đến sai điểm. Lặp lại số đọc không làm nó giảm, và độ tản của các số đọc không cho thấy nó.

Khi bạn biết một hiệu ứng hệ thống, bạn hiệu chính cho nó. Một thước cuộn mà giấy chứng nhận nói là ngắn 0,4 mm trên 2 m nhận một số hiệu chính $+0{,}4$ mm ở 2 m. GUM yêu cầu mọi kết quả được hiệu chính cho tất cả các hiệu ứng hệ thống đã biết và đáng kể [@jcgm2008gum]. Bản thân một số hiệu chính cũng được đo, nên nó có một độ bất định, và độ bất định đó ở lại trong kết quả. Sai số còn lại sau mọi phép hiệu chính thì không biết được, và dấu của nó cũng vậy. Chương 12 cho thấy những sai số hệ thống mà lịch sử vật lí chỉ tìm ra về sau.

## Độ bất định là một con số bạn có thể nêu ra

Bạn không thể nêu sai số, nhưng bạn có thể nêu nó có khả năng lớn đến đâu. Phát biểu đó là **độ bất định**: một con số, không bao giờ âm, cho độ trải của các giá trị có thể gán một cách hợp lí cho đại lượng đo, dựa trên bằng chứng mà bạn có [@jcgm2012vim]. Khi độ bất định được viết dưới dạng một độ lệch chuẩn, nó được gọi là độ bất định chuẩn $u(x)$. Mỗi nước dùng VIM có các tên này trong ngôn ngữ của mình, và đó là các từ trên giấy chứng nhận hiệu chuẩn của nước đó. Tiêu chuẩn Việt Nam TCVN 6165:2009 gọi hai đại lượng này là *độ không đảm bảo đo* và *độ không đảm bảo đo chuẩn* [@tcvn2009vim]. Độ lệch chuẩn là từ của xác suất cho khoảng cách điển hình của một giá trị đến tâm của phân bố của nó. Math 3.0 định nghĩa nó trong math3:S22, Chương 2, và Chương 4 của cuốn sách này dùng nó đầy đủ. Lúc này, hãy đọc $u(x)$ là độ lớn của sai số mà bạn chờ đợi, khi biết mọi điều bạn biết về phép đo.

@fig:msr-error-target đặt hai từ này cạnh nhau. Sai số là một con số xác định có dấu, không biết được. Độ bất định là một độ rộng được nêu ra, không có dấu. Độ bất định đến từ những gì bạn biết: độ phân giải của màn hình, một giấy chứng nhận hiệu chuẩn, độ tản của các số đọc lặp lại, độ lớn của các số hiệu chính. Nó không cần giá trị thực. Đó là lí do một kết quả có thể mang một độ bất định mà không thể mang một sai số.

::: figure fig:msr-error-target {fig=f2-01-error-target width=0.85}
Sai số và độ bất định trên một trục khối lượng. Giá trị thực (một dấu rỗng, vẽ mờ vì không ai biết nó ở đâu) và giá trị đo được (dấu chấm) cách nhau một khoảng, đó là sai số. Vạch quanh giá trị đo được, dài một độ bất định chuẩn về mỗi phía, là độ bất định, điều bạn có thể nêu ra. Sai số cố định nhưng không biết được; độ bất định biết được nhưng không nói gì về dấu của sai số.
:::

GUM xếp các cách tìm một độ bất định chuẩn thành hai nhóm. Một đánh giá loại A dùng thống kê của các số đọc lặp lại (Chương 3). Một đánh giá loại B dùng thông tin khác: độ phân giải của một thang đo, một giấy chứng nhận, một thông số kĩ thuật của nhà sản xuất, một giá trị trong sổ tay (Chương 2). Hai loại này là hai cách đánh giá một độ bất định. Chúng không phải là hai loại sai số, và một sai số ngẫu nhiên có thể được đánh giá theo loại B, một sai số hệ thống theo loại A.

## Độ chính xác và độ chụm

Hai từ này thông dụng trong lời nói hằng ngày, và VIM cho mỗi từ một nghĩa hẹp.

- Độ chính xác của một phép đo là mức độ gần nhau giữa một giá trị đo được và giá trị thực. Nó là một phẩm chất, không phải một con số: một số đọc chính xác hơn hoặc kém chính xác hơn, và độ bất định là cái bạn nêu ra để cho phẩm chất đó một độ lớn.
- Độ chụm của một phép đo là mức độ gần nhau giữa các số đọc trên cùng một vật được lặp lại trong các điều kiện đã nêu. Nó nói các số đọc gần nhau đến đâu, chứ không phải gần giá trị thực đến đâu.
- Độ đúng là mức độ gần nhau giữa giá trị trung bình của nhiều số đọc lặp lại và giá trị thực. Một phép đo có sai số hệ thống lớn thì có độ đúng kém.

@fig:msr-accuracy-precision cho thấy bốn trường hợp dưới dạng các phát bắn vào một tấm bia, trong đó tâm bia đứng thay cho giá trị thực. Một tập số đọc có thể chụm mà vẫn xa sự thật: một cái cân chỉ cao 0,6 phần trăm cho cùng một giá trị sai mỗi lần. Độ chụm dễ thấy, vì nó là độ tản của các số đọc. Độ đúng khó thấy, vì nó cần một chuẩn tham chiếu.

::: figure fig:msr-accuracy-precision {fig=f2-01-accuracy-precision width=1}
Bốn tập mười số đọc dưới dạng các phát bắn vào một tấm bia; tâm bia đứng thay cho giá trị thực. (a) Chụm và đúng: một nhóm sít nhau ở tâm. (b) Chụm, không đúng: một nhóm sít nhau lệch khỏi tâm, như do một sai số hệ thống. (c) Đúng, không chụm: một nhóm rộng có tâm ở tâm bia. (d) Không chụm cũng không đúng: một nhóm rộng lệch khỏi tâm. Chỉ có (a) là chính xác theo nghĩa của VIM.
:::

Cuốn sách này nói "độ bất định" ở chỗ nhiều sách cũ nói "sai số", như trong "sai số là $\pm 3$ g". Cách dùng cũ trộn một con số bạn có thể nêu với một con số bạn không thể nêu. Chương 13 cho thấy rắc rối mà nó gây ra trong một bản báo cáo.

## Khi hai kết quả có chung một sai số

@eq:msr-u-difference cho độ bất định của một hiệu đã giả thiết hai kết quả độc lập. Khi cùng một sai số hệ thống có mặt trong cả hai kết quả, nó triệt tiêu trong hiệu của chúng, và hiệu được biết tốt hơn mức quy tắc nói. Khi đó độ bất định chuẩn của hiệu là
$$ u^2(d) = u^2(x_1) + u^2(x_2) - 2\,u(x_1, x_2) , $$ {#eq:msr-u-difference-shared}
trong đó $u(x_1, x_2)$ là hiệp phương sai của hai ước lượng: tích của các độ bất định chuẩn chung khi một sai số đi vào cả hai kết quả trọn vẹn và cùng dấu. Với các kết quả độc lập nó bằng không, và @eq:msr-u-difference-shared trở thành @eq:msr-u-difference. Chương 7 suy ra phương trình này và xét một sai số chung một phần. Ví dụ tiếp theo dùng trường hợp một sai số chung trọn vẹn.

::: example ex:msr-two-desks (Hai người đo một cái bàn)
Ana và Ben lần lượt đo chiều dài của một cái bàn bằng cùng một thước cuộn thép. Ana được 1503,0 mm và Ben được 1505,0 mm. Mỗi số đọc có độ bất định chuẩn 0,6 mm do việc đặt thước ở hai đầu; các sai số này độc lập. Bản thân thước cuộn có thể được in hơi dài hoặc hơi ngắn, với độ bất định chuẩn 0,5 mm trên độ dài này, và cả hai người dùng cùng một đoạn của cùng một thước. Hai kết quả có phù hợp với nhau không?

*Ước lượng.* Hiệu 2 mm lớn hơn ba lần 0,6 mm của một số đọc. Sai số chung của thước không thể gây ra một hiệu, vì nó làm hai số đọc dịch đi theo cùng một hướng.

*Độ bất định của một số đọc.* Mỗi kết quả có hai phần, độc lập với nhau, và độ bất định chuẩn của nó là $\sqrt{0{,}6^2 + 0{,}5^2}\ \mathrm{mm} = \qty{0.78}{mm}$.

*Cách sai.* Coi hai kết quả là độc lập, với @eq:msr-u-difference: $\sqrt{0{,}61 + 0{,}61}\ \mathrm{mm} = \qty{1.10}{mm}$. Hiệu 2,0 mm bằng 1,8 lần giá trị này, và các kết quả có vẻ tương thích.

*Cách đúng.* Sai số của thước là như nhau ở cả hai số đọc, nên hiệp phương sai là $(\qty{0.5}{mm})^2 = 0{,}25\ \mathrm{mm}^2$, và @eq:msr-u-difference-shared cho
$$ \sqrt{0.61 + 0.61 - 2(0.25)}\ \mathrm{mm} = \qty{0.85}{mm} . $$
Đây chỉ là độ bất định của hai lần đặt thước, $\sqrt{0{,}6^2 + 0{,}6^2}$, vì sai số của thước đã triệt tiêu. Hiệu 2,0 mm bằng 2,4 lần $u(d)$, trên giới hạn 2 của @eq:msr-compatible.

*Kiểm tra.* Hai kết quả không tương thích, và thước dùng chung không thể là nguyên nhân. Ana hỏi Ben đã đặt thước ở đâu: dọc theo cạnh sau, trong khi cô dùng cạnh trước. Cái bàn không phải là một hình chữ nhật hoàn hảo, cũng như cái bàn của @ex:msr-table-length, và hai người đã đo hai đại lượng đo. Bỏ qua hiệp phương sai thì đã che giấu điều này.
:::

::: check chk:msr-error-uncertainty
1. Một cái cân chỉ 20,003 g cho một quả cân chuẩn mà giấy chứng nhận cho 20,000 0(1) g. Sai số của số đọc là bao nhiêu, ở mức tốt nhất bạn có thể biết, và vì sao ở đây bạn có thể đưa ra nó?
2. Một người bấm đồng hồ bấm giây muộn 0,2 s trong mọi lần đo. Đây là sai số ngẫu nhiên hay sai số hệ thống? Đo thời gian 20 lần và lấy giá trị trung bình có làm nó giảm không?
3. Một chiếc điện thoại đo $g$ mười lần và được các giá trị khớp nhau đến 0,01 m/s², tất cả đều gần 9,95 m/s². Điện thoại có chụm không? Nó có chính xác không? Bạn cần biết gì để trả lời?
:::
