---
title: "Thực hành: một cú nhảy với điện thoại"
source: content/B1-physics-of-everyday-things/02-running-and-jumping/06-jmp-phone-lab.md
source_hash: "c86b4777"
translator: agent
reviewed_by: ""
---

Một bàn đo lực cho độ cao của một cú nhảy theo hai cách (@sec:jmp-standing-jump). Thời gian bay cho độ cao theo @eq:jmp-height-flight, và xung lượng của lực mặt đất cho tốc độ rời đất theo @eq:jmp-impulse. Một chiếc điện thoại làm được cả hai việc. Gia tốc kế của nó không đo gia tốc của điện thoại. Nó đo lực giữ điện thoại, chia cho khối lượng của điện thoại, như trong @lab:lift-height. Vì vậy, một chiếc điện thoại chuyển động cùng khối tâm của cơ thể đọc được $F_\mathrm{N}/m$, lực mặt đất trên mỗi kilôgam của cơ thể. Nó là một bàn đo lực mà bạn mang theo người. Trong bài thực hành này, bạn tìm độ cao của năm cú nhảy theo cả hai cách và so sánh hai kết quả.

## Bài thực hành

::: lab lab:jmp-phone-jump (Độ cao của một cú nhảy đo bằng điện thoại) {kind=home kit=phone}
*Mục tiêu.* Ghi năm cú nhảy tại chỗ với một chiếc điện thoại ở thắt lưng. Tìm độ cao của mỗi cú nhảy từ thời gian bay và từ tốc độ rời đất, rồi so sánh hai độ cao với độ bất định của năm cú nhảy.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng miễn phí phyphox [@staacks2018]. Một túi đeo thắt lưng hoặc một đai chạy bộ giữ điện thoại chặt và thẳng đứng ở thắt lưng. Một máy tính có bảng tính. Một thước dây. Một sàn phẳng không trơn, với một khoảng trống ít nhất $\qty{1}{m}$ quanh bạn và không có gì phía trên đầu.

*Bố trí.* Mở thí nghiệm "Acceleration with g" (gia tốc có g) của phyphox. Nó cho số đọc của cảm biến theo ba trục của điện thoại: $x$ sang phải của màn hình, $y$ hướng lên dọc theo màn hình và $z$ hướng ra khỏi màn hình. Ứng dụng này còn có "Acceleration without g" (gia tốc không có g), thí nghiệm này trừ đi một ước lượng của trọng lực mà điện thoại tính từ các cảm biến khác của nó. Bài thực hành này dùng thí nghiệm thứ nhất, để bạn biết mỗi con số có nghĩa là gì.

Trước hết hãy kiểm tra cảm biến. Dựng điện thoại thẳng đứng trên bàn, đầu hướng lên: số đọc $y$ gần bằng $\qty{9.8}{m/s^2}$, còn $x$ và $z$ gần bằng không. Sau đó cầm điện thoại phía trên một chiếc gối và thả cho nó rơi $\qty{20}{cm}$. Trong khi rơi, cả ba số đọc đều gần bằng không. Khi rơi tự do, không có gì đẩy lên điện thoại, nên nó đọc số không, mặc dù nó có gia tốc $\const{g}$.

Đặt điện thoại vào túi theo chiều thẳng đứng, đầu hướng lên, để trục $y$ của nó hướng lên (@fig:jmp-lab-setup). Đeo túi ở phía trước thắt lưng, dưới rốn. Khối tâm của một người đang đứng nằm thấp hơn rốn một chút, bên trong cơ thể. Thắt chặt đai để điện thoại không thể nảy hay xoay trong túi.

::: figure fig:jmp-lab-setup {fig=b1-02-lab-setup width=0.6}
Cách bố trí nhìn từ bên cạnh. Điện thoại đứng thẳng trong một túi ở thắt lưng, với trục $y$ hướng lên. Ở đỉnh của cú nhảy, điện thoại đã lên cao cùng cơ thể một độ cao $h$. Không có gì trong phạm vi $\qty{1}{m}$ quanh người nhảy.
:::

*Cách làm.*

1. Trước khi bắt đầu, hãy viết ra hai dự đoán. Số đọc $y$ sẽ là bao nhiêu khi bạn ở trên không? Cách nào sẽ cho độ cao lớn hơn, thời gian bay hay tốc độ rời đất?
2. Bắt đầu ghi trong phyphox và đặt điện thoại vào túi. Đứng yên và thẳng người, hai tay chống hông, trong $\qty{3}{s}$.
3. Thực hiện một cú nhảy có nhún. Gập gối nhanh, rồi đẩy thẳng lên mạnh hết sức. Giữ hai tay trên hông, để hai cánh tay không vung.
4. Trên không, giữ hai chân thẳng. Tiếp đất bằng phần trước của bàn chân với hai chân gần như thẳng, như lúc rời đất, rồi để gối gập lại cho cú tiếp đất nhẹ hơn.
5. Đứng yên lại trong $\qty{2}{s}$, rồi dừng ghi.
6. Nghỉ một phút và lặp lại cho đến khi bạn có năm cú nhảy tốt. Một cú nhảy mà tay rời khỏi hông, hoặc chân tiếp đất ở một chỗ khác, thì không tính.
7. Xuất mỗi bản ghi thành một tệp CSV sang máy tính. Cột đầu tiên là thời gian. Tìm bước thời gian $\Delta t$ giữa hai số đọc: tần số lấy mẫu $1/\Delta t$ khác nhau giữa các điện thoại.

*Phân tích.* Với mỗi cú nhảy, vẽ số đọc $y$, ký hiệu $R$, theo thời gian, như trong @fig:jmp-lab-record. Lấy số đọc lúc đứng yên $R_0$ là trung bình của các số đọc trong $\qty{0.8}{s}$ lúc bạn đứng yên trước khi nhún. Nó phải gần bằng $\const{g}$, và hiệu số là một sai số của cảm biến.

Pha bay là đoạn các số đọc nhỏ hơn $\qty{1}{m/s^2}$ ở giữa bản ghi. Hãy đếm chúng. Với $n$ số đọc, thời gian bay là $t_\mathrm{f} = n\,\Delta t$, và @eq:jmp-height-flight cho $h = g t_\mathrm{f}^2/8$.

Để tìm tốc độ rời đất, hãy dùng chính số đọc. Khi điện thoại chuyển động cùng cơ thể, $R = F_\mathrm{N}/m$, nên $R - R_0$ là gia tốc theo phương thẳng đứng của cơ thể. Tìm số đọc đầu tiên nhỏ hơn $R_0 - \qty{1.5}{m/s^2}$, nơi bắt đầu nhún. Bắt đầu phép cộng tại số đọc $\qty{0.1}{s}$ trước đó, khi cơ thể còn đứng yên, và cộng
$$ v_k = \sum_{i \le k} (R_i - R_0)\,\Delta t . $$ {#eq:jmp-lab-speed}
Đây là định luật xung lượng của @eq:jmp-impulse, tính cho mỗi kilôgam của cơ thể. Tốc độ rời đất $v_0$ là $v_k$ tại số đọc đầu tiên của pha bay, và độ cao là $h = v_0^2/(2g)$. Sau khi tiếp đất bạn lại đứng yên, nên $v_k$ phải trở về không. Nếu nó kết thúc xa giá trị không, thì $R_0$ sai hoặc điện thoại đã di chuyển trong túi.

Với mỗi cú nhảy, tìm hiệu của hai độ cao. Cho trung bình của năm hiệu số và độ bất định chuẩn của nó, tức độ lệch chuẩn chia cho $\sqrt 5$. Hãy so sánh hai độ cao của cùng một cú nhảy, không chỉ hai giá trị trung bình. Một cú nhảy mạnh làm tăng cả hai độ cao, và phần tản mát này triệt tiêu trong hiệu số.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng. Một máy tính đã tạo ra chúng từ một mô hình của cú nhảy, để cho thấy bài thực hành cho kết quả gì, và các số đọc của bạn sẽ khác. Mô hình đọc điện thoại 200 lần mỗi giây, nên $\Delta t = \qty{5}{ms}$. Người nhảy đứng yên trong $\qty{1}{s}$, rồi nhún trong $\qty{0.25}{s}$, với số đọc giảm xuống $0{,}4\,g$ và trở lại theo một nửa hình sin. Pha đẩy kéo dài $\qty{0.40}{s}$, và số đọc giảm về không lúc rời đất. Trong pha bay, số đọc bằng không. Pha tiếp đất kéo dài $\qty{0.30}{s}$, và khối tâm tiếp đất thấp hơn lúc rời đất $\qty{2}{cm}$. Tốc độ rời đất của năm cú nhảy là 2,68; 2,77; 2,63; 2,74 và $\qty{2.80}{m/s}$. Điện thoại đọc cao hơn $\qty{0.05}{m/s^2}$, và mỗi số đọc có một sai số ngẫu nhiên $\qty{0.25}{m/s^2}$.

| cú nhảy | $t_\mathrm{f}$ (s) | $h$ từ $t_\mathrm{f}$ (cm) | $v_0$ (m/s) | $h$ từ $v_0$ (cm) |
|---|---|---|---|---|
| 1 | 0,560 | 38,5 | 2,646 | 35,7 |
| 2 | 0,580 | 41,3 | 2,802 | 40,0 |
| 3 | 0,555 | 37,8 | 2,619 | 35,0 |
| 4 | 0,570 | 39,8 | 2,746 | 38,4 |
| 5 | 0,585 | 42,0 | 2,789 | 39,6 |

*Bản ghi của bạn.* Ghi lại tần số lấy mẫu của điện thoại của bạn và số đọc lúc đứng yên $R_0$ của mỗi cú nhảy. Với mỗi cú nhảy, ghi lại $n$, $t_\mathrm{f}$, $v_0$ và hai độ cao, trong một bảng như bảng trên.

::: safety
Chỉ nhảy trên một sàn phẳng, khô, không trơn, với giày bám tốt. Giữ khoảng cách ít nhất $\qty{1}{m}$ với tường, đồ đạc, cửa và cầu thang, và kiểm tra rằng không có gì treo phía trên đầu bạn. Kéo kín túi, để điện thoại không thể rơi ra, và không bao giờ nhảy khi cầm điện thoại trong tay. Tiếp đất nhẹ nhàng, và gập gối sau khi chân chạm sàn. Dừng lại nếu một cú nhảy làm đau gối, cổ chân hay lưng của bạn, và không làm bài thực hành này khi chân đang bị chấn thương.
:::
:::

## Kết quả

Các số đọc trong mục này là mô phỏng, như phần bản ghi mẫu đã nói. @fig:jmp-lab-record cho thấy bản ghi của cú nhảy 1.

::: figure fig:jmp-lab-record {fig=b1-02-lab-record width=1}
Bản ghi mẫu của cú nhảy 1 (số đọc mô phỏng). (a) Số đọc $y$ của điện thoại theo thời gian. Nó gần bằng số đọc lúc đứng yên (nét đứt) khi người nhảy đứng yên, giảm xuống trong pha nhún, tăng lên cao hơn nhiều so với số đọc lúc đứng yên trong pha đẩy và gần bằng không trong pha bay. (b) Vận tốc theo phương thẳng đứng từ phép cộng của @eq:jmp-lab-speed. Dấu chấm đánh dấu tốc độ rời đất $v_0$.
:::

Xét cú nhảy 1. Số đọc lúc đứng yên là $R_0 = \qty{9.87}{m/s^2}$, cao hơn $\const{g}$ một chút, vì điện thoại mô phỏng đọc cao. Pha bay có 112 số đọc nhỏ hơn $\qty{1}{m/s^2}$, nên $t_\mathrm{f} = 112 \times \qty{5}{ms} = \qty{0.560}{s}$. Khi đó $h = \const{g} \times (\qty{0.560}{s})^2/8 = \qty{38.5}{cm}$. Phép cộng của @eq:jmp-lab-speed bắt đầu tại $t = \qty{0.925}{s}$ và cho $v_0 = \qty{2.646}{m/s}$ tại số đọc đầu tiên của pha bay. Vậy $h = (\qty{2.646}{m/s})^2/(2\const{g}) = \qty{35.7}{cm}$. Ở cuối bản ghi, tổng trở về $\qty{-0.03}{m/s}$, gần bằng không, nên $R_0$ tốt.

Trong pha đẩy, số đọc trung bình khoảng $\qty{19}{m/s^2}$, gần gấp đôi $\const{g}$. Trong hình (b) của @fig:jmp-lab-record, vận tốc lớn nhất, $\qty{2.93}{m/s}$, đạt được trước khi rời đất. Ở cuối pha đẩy, hai chân gần như thẳng và $F_\mathrm{N}$ giảm xuống dưới trọng lượng, nên cơ thể chậm lại một chút trước khi bàn chân rời sàn. Tốc độ rời đất là tốc độ lúc rời đất, không phải tốc độ lớn nhất.

@fig:jmp-lab-heights cho thấy độ cao của năm cú nhảy. Từ thời gian bay, trung bình là $h = \qty{39.9}{cm}$, với độ lệch chuẩn $\qty{1.8}{cm}$ và độ bất định chuẩn $\qty{0.8}{cm}$. Từ tốc độ rời đất, trung bình là $h = \qty{37.7}{cm}$, với $\qty{2.3}{cm}$ và $\qty{1.0}{cm}$. Năm hiệu số có trung bình $\qty{2.1}{cm}$ và độ lệch chuẩn $\qty{0.7}{cm}$. Vậy thời gian bay cho độ cao lớn hơn, lớn hơn $\qty{2.1}{cm} \pm \qty{0.3}{cm}$. Hiệu số lớn hơn sáu lần độ bất định của nó, nên nó không phải do ngẫu nhiên. Sự tản mát của mỗi cách chủ yếu là sự tản mát thật của năm cú nhảy, và nó triệt tiêu trong hiệu số.

::: figure fig:jmp-lab-heights {fig=b1-02-lab-heights width=0.8}
Độ cao của năm cú nhảy trong bản ghi mẫu (số đọc mô phỏng), từ thời gian bay và từ tốc độ rời đất. Các đường thẳng là hai giá trị trung bình. Trong mọi cú nhảy, thời gian bay cho độ cao lớn hơn.
:::

Mô hình biết các độ cao thật. Năm tốc độ rời đất cho trung bình $\qty{37.8}{cm}$, và phép cộng tìm ra giá trị này trong phạm vi độ bất định của nó. Thời gian bay cao hơn khoảng $\qty{2}{cm}$, và trong cú nhảy 1 có hai nguyên nhân, mỗi nguyên nhân góp khoảng $\qty{1}{cm}$. Thứ nhất, khối tâm tiếp đất thấp hơn lúc rời đất $\qty{2}{cm}$. Khi đó pha bay kéo dài $\qty{0.5537}{s}$ thay vì $2v_0/g = \qty{0.5464}{s}$, và độ cao tính từ nó tăng từ 36,6 lên $\qty{37.6}{cm}$. Thứ hai, số đọc giảm xuống dưới $\qty{1}{m/s^2}$ hơi sớm trước khi rời đất và tăng lên trên mức đó hơi muộn sau khi tiếp đất. Việc đếm thêm $\qty{6}{ms}$ và cho $\qty{0.560}{s}$ và $\qty{38.5}{cm}$.

## Bài thực hành cho thấy gì

Trên không, điện thoại đọc gần bằng không, như khi rơi xuống gối. Trong pha bay không có gì đẩy lên cơ thể, nên $F_\mathrm{N} = 0$. Số đọc không phải là $-\const{g}$, mặc dù cơ thể có gia tốc $\const{g}$ hướng xuống.

Hai cách không cho kết quả trùng khớp hoàn toàn, và mỗi cách có điều kiện riêng của nó. @eq:jmp-height-flight chỉ đúng nếu khối tâm ở cùng một độ cao lúc rời đất và lúc tiếp đất. Một người nhảy tiếp đất với gối gập, hoặc bằng gót chân, làm pha bay dài hơn và độ cao quá lớn. Việc đếm cũng có một bước nhảy: thêm hay bớt một số đọc làm $t_\mathrm{f}$ thay đổi $\qty{5}{ms}$ và $h$ thay đổi $\qty{0.7}{cm}$.

Phép cộng của @eq:jmp-lab-speed không cần điều kiện nào về cú tiếp đất, nhưng nó cần một số đọc lúc đứng yên tốt. Một sai số $\delta R$ trong $R_0$ cộng thêm vào $v_0$ một lượng bằng $\delta R$ nhân với thời gian của phép cộng. Vì lý do này, bạn trừ đi $R_0$ chứ không trừ $\const{g}$. Trong cú nhảy 1, độ lệch $\qty{0.05}{m/s^2}$ trong $\qty{0.725}{s}$ của phép cộng sẽ cộng thêm $\qty{0.036}{m/s}$ vào $v_0$ và khoảng $\qty{1}{cm}$ vào độ cao.

Điện thoại ở thắt lưng không phải là khối tâm. Trong pha nhún, hông gập và thân nghiêng về phía trước, nên điện thoại chuyển động hơi khác khối tâm, và nó có thể bị nghiêng. Một độ nghiêng ổn định làm mọi số đọc $y$ nhỏ hơn lực theo phương thẳng đứng trên mỗi kilôgam, kể cả $R_0$, và khi đó phép cộng cho một tốc độ quá nhỏ. Trong pha bay, cả ba trục đều đọc gần bằng không ở mọi độ nghiêng, nên thời gian bay không phụ thuộc vào độ nghiêng.

Trong báo cáo của bạn, hãy cho bảng của bạn, hai độ cao trung bình với độ bất định của chúng, và hiệu số trung bình với độ bất định của nó. Thêm một câu về nguyên nhân của hiệu số trong các cú nhảy của bạn.
