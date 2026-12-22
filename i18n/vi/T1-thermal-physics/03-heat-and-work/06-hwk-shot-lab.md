---
title: "Thực hành: bi thép ấm lên khi rơi"
source: content/T1-thermal-physics/03-heat-and-work/06-hwk-shot-lab.md
source_hash: "0af5a779"
translator: agent
reviewed_by: ""
---

Joule cần quả nặng rơi, bánh guồng và nhiệt kế đọc tới vài phần nghìn kelvin (@sec:hwk-joule). Bài thực hành này tìm lại cùng hiện tượng vật lí ấy trong một ống bìa cứng đựng nửa kilôgam bi thép. Lật ngược ống, bi rơi chừng một mét xuống nắp phía dưới. Ở đó bi dừng lại thành một đống, và năng lượng của cú rơi ở lại dưới dạng nội năng. Một cú rơi chỉ làm bi ấm lên \qty{0.02}{K}. Một trăm cú rơi làm bi ấm lên khoảng \qty{2}{K}, mức mà đầu dò của @lab:tem-jar-zero đọc dễ dàng (@fig:hwk-lab-setup).

::: figure fig:hwk-lab-setup {fig=t1-03-lab-setup width=1}
Ống của @lab:hwk-shot-tube, hình không theo tỉ lệ. (a) Một ống kín có chiều dài trong $L$ chứa bi thép, bi chiếm một đoạn dài $\ell$ ở đáy. Mỗi lần lật ngược ống, bi rơi một độ cao $h = L - \ell$. (b) Để đọc nhiệt độ, bi được đổ vào một cốc xốp quanh đầu dò DS18B20, đầu dò nối với Arduino.
:::

::: lab lab:hwk-shot-tube (Bi thép ấm lên khi rơi) {kind=home kit=maker}
*Mục tiêu.* Lật ngược 100 lần một ống kín đựng bi thép, và đọc nhiệt độ của bi sau mỗi 25 lần lật. So sánh độ ấm lên của bi với công của các cú rơi. Tìm xem bao nhiêu phần của công ấy ở lại trong bi.

*Dụng cụ.* Cần một ống bìa cứng hoặc ống nhựa dài khoảng \qty{1}{m}, đường kính trong khoảng \qty{5}{cm}, có hai nắp đậy khít. Ống đựng áp phích để gửi bưu điện là dùng được. Thêm \qty{0.50}{kg} bi thép cỡ 2 đến \qty{5}{mm}, loại bán để phun bi làm sạch hoặc làm đạn súng hơi, và băng dính chắc. Để đọc nhiệt độ, cần đầu dò DS18B20 và Arduino của @lab:tem-jar-zero. Ngoài ra cần một cốc xốp có nắp bằng bìa, một thước dây và một thỏi nam châm.

*Các bước.*

1. Đo chiều dài trong $L$ của ống. Dựng ống đứng trên nắp đáy, đổ bi vào và lắc cho mặt bi phẳng. Đo độ sâu từ miệng ống xuống mặt bi, rồi trừ đi phần nắp trên lọt vào trong ống. Đó là độ cao rơi $h$. Đổ bi ra.
2. Nạp chương trình của @lab:tem-jar-zero in ra nhiệt độ cứ \qty{2}{s} một lần, ở độ phân giải cao nhất của đầu dò. Xuyên đầu dò qua giữa nắp cốc, sao cho đầu mút của nó gần chạm đáy cốc. Đọc nhiệt độ phòng khi đầu dò còn ở ngoài không khí.
3. Làm lạnh bi một chút trước khi đo. Để bi trong túi ở chỗ mát, hoặc vài phút trong tủ lạnh, đến khi bi lạnh hơn phòng khoảng \qty{1}{K}.
4. Đổ bi vào cốc rồi đậy nắp, để đầu dò nằm giữa đống bi. Chờ đến khi số đọc thôi thay đổi, khoảng \qty{30}{s}. Ghi lại, đó là số đọc ở $N = 0$ lần lật.
5. Đổ bi vào ống, đậy nắp lại và dán băng dính. Lật ngược ống 25 lần. Lật nhanh, đầu này qua đầu kia, mỗi lần chừng nửa giây, và đếm to số lần lật.
6. Đổ bi trở lại cốc và đọc như ở bước 4. Lặp lại bước 5 và 6 đến khi bi đã rơi đủ 100 lần.

Sao phải đổ bi ra ở mỗi lần dừng? Đầu dò đặt trong ống sẽ bị bi đập vào ở mỗi cú rơi. Trong cốc, đầu dò chạm nhiều viên bi cùng lúc, và lớp xốp giữ nhiệt lại. Buổi đo bắt đầu lạnh hơn phòng cũng có lí do. Nhờ vậy bi ở dưới nhiệt độ phòng nửa đầu buổi đo, và ở trên nó nửa sau. Phần nhiệt bi nhận từ không khí trong nửa đầu, nó trả lại trong nửa sau. Đây chính là hao hụt mà Joule đo bằng các lần đo bức xạ.

::: safety
Nắp mà bung ra thì nửa kilôgam bi văng khắp phòng. Dán thật chắc cả hai nắp, và lật ống hướng ra xa mặt người và cửa kính. Bi rơi vãi lăn rất xa và làm sàn trơn: hãy gom lại bằng nam châm. Để bi xa tầm tay trẻ nhỏ, kẻo các em nuốt phải. Dùng bi thép, đừng bao giờ dùng bi chì. Chì ấm lên nhiều hơn, nhưng bụi chì là chất độc và bám vào tay.
:::
:::

## Phân tích

*Độ ấm lên dự đoán.* Mỗi lần lật, ống nâng bi lên cao $h$, và tay bạn thực hiện công $mgh$. Rồi bi rơi, chạm nắp phía dưới và dừng lại. Cuối cùng bi đứng yên, ở đúng độ cao lúc đầu. Vậy công của tay bạn đã chuyển thành nội năng. Giả sử toàn bộ công ở lại trong bi, và không có nhiệt lượng nào đi qua biên của bi. Sau $N$ lần lật, nguyên lí thứ nhất (@eq:hwk-first-law) cho $\Delta U = W = N m g h$.

Công ấy làm bi ấm lên bao nhiêu? Gọi $c$ là năng lượng làm một kilôgam bi ấm lên một kelvin. Chương 4 gọi nó là nhiệt dung riêng. Muốn ấm lên $\Delta T$ thì cần năng lượng $m c \, \Delta T$, nên
$$ \Delta T = \frac{N m g h}{m c} = \frac{N g h}{c} . $$ {#eq:hwk-shot-warming}
Khối lượng triệt tiêu, giống như với nước thác Niagara ở @ex:hwk-niagara. Chỉ độ cao rơi là quan trọng, lượng bi thì không. Với sắt ở nhiệt độ phòng, $c = \qty{449}{J/(kg.K)}$ [@chase1998]. Thép chủ yếu là sắt, và phần lớn các loại thép chỉ lệch giá trị này vài phần trăm. Với $h = \qty{0.95}{m}$, một cú rơi làm bi ấm lên $gh/c = \qty{0.0208}{K}$, còn 100 cú rơi làm bi ấm lên \qty{2.08}{K}.

Chì chỉ cần \qty{130}{J/(kg.K)} để ấm lên cùng mức đó [@chase1998]. Vì thế bi chì sẽ ấm lên nhiều gấp 3,5 lần, và các phiên bản cũ của bài thực hành này dùng chì. Thép cho độ ấm lên ít hơn, nhưng cầm nắm an toàn.

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải kết quả đo. Chúng được tạo cho một căn phòng ở \qty{21.2}{°C}, một ống có $L = \qty{1.00}{m}$ và $h = \qty{0.95}{m}$, cùng \qty{0.50}{kg} bi thép. Mỗi số đọc được làm tròn theo bước của đầu dò, \qty{0.0625}{K} [@maxim2019ds18b20]. Cột cuối là độ ấm lên theo @eq:hwk-shot-warming, khi không có hao hụt.

| $N$ | $\theta$ (°C) | độ ấm lên (K) | không hao hụt (K) |
| --- | --- | --- | --- |
| 0 | 20,5000 | 0 | 0 |
| 25 | 20,8750 | 0,375 | 0,52 |
| 50 | 21,2500 | 0,750 | 1,04 |
| 75 | 21,5625 | 1,063 | 1,56 |
| 100 | 21,9375 | 1,438 | 2,08 |

*Phép khớp.* Khớp một đường thẳng với năm số đọc $\theta$ theo $N$ bằng phương pháp bình phương tối thiểu (@fig:hwk-lab-fit). Hệ số góc là \qty{0.01425(25)}{K} mỗi lần lật, tung độ gốc là \qty{20.51(2)}{°C}. Các số đọc lệch khỏi đường thẳng cỡ \qty{0.02}{K}, chưa tới một bước của đầu dò. Vậy độ ấm lên tăng tỉ lệ với số cú rơi, đúng như @eq:hwk-shot-warming. Thế nhưng hệ số góc chỉ bằng \qty{69}{\%} của $gh/c = \qty{0.0208}{K}$ mỗi lần lật.

::: figure fig:hwk-lab-fit {fig=t1-03-lab-fit width=0.9}
Số đọc mô phỏng của @lab:hwk-shot-tube: nhiệt độ của bi theo số lần lật $N$, đọc sau mỗi 25 lần lật. Đường liền là đường khớp bình phương tối thiểu, hệ số góc \qty{0.01425}{K} mỗi lần lật. Đường nét đứt bắt đầu từ số đọc đầu tiên và tăng $gh/c = \qty{0.0208}{K}$ mỗi lần lật, tức độ ấm lên khi không có hao hụt.
:::

*Phần công còn lại.* Khoảng một phần ba công không ở lại trong bi. Bài thực hành không đo được từng hao hụt, nhưng có thể chỉ ra chúng.

- *Các cú rơi ngắn hơn ống.* Bi bắt đầu trượt khi ống còn đang nghiêng. Nó cọ dọc thành ống và chạm nắp với tốc độ nhỏ hơn khi rơi tự do một độ cao $h$. Một phần công làm ấm thành ống chứ không làm ấm bi.
- *Ống và không khí ấm lên.* Nắp phía dưới nhận một phần của mỗi cú va, và một phần năng lượng ở lại trong nắp. Một ít thoát đi dưới dạng âm thanh. Bi ấm cũng truyền nhiệt cho không khí và thành ống.
- *Bi nguội đi khi được đổ ra.* Khi chảy thành dòng, hàng nghìn viên bi tiếp xúc với không khí trên một diện tích lớn. Vì thế bi tới cốc hơi nguội hơn lúc rời ống.
- *Cốc và đầu dò ấm lên cùng bi.* Một cốc xốp khoảng \qty{2}{g} và phần thép của đầu dò cần khoảng \qty{4}{J/K}. Bi cần $m c = \qty{224}{J/K}$, nên hao hụt này chỉ \qty{2}{\%}.

Mỗi hao hụt ấy lặp lại ở mỗi lần lật hoặc mỗi lần dừng. Chúng làm hệ số góc nhỏ đi, nhưng đường vẫn thẳng. Trao đổi nhiệt với căn phòng thì khác. Nếu phòng lấy nhiệt của bi khi bi ấm, độ ấm lên sẽ chậm dần khi bi ấm hơn. Khi đó các số đọc sẽ cong xuống dưới một đường thẳng, mà chúng không cong. Bắt đầu lạnh hơn phòng \qty{0.7}{K} đã giữ cho hao hụt này nhỏ. Hãy thử một lần lật chậm: nếu hệ số góc giảm, sự trượt là một phần lớn của hao hụt.

*Các sai số.* Đầu dò có thể lệch tới \qty{0.5}{K} [@maxim2019ds18b20]. Nhưng độ lệch ấy có mặt như nhau trong mọi số đọc, nên nó triệt tiêu khi tính độ ấm lên. Phép khớp cho hệ số góc chính xác đến \qty{1.8}{\%}. Độ cao rơi $h$ biết được đến khoảng \qty{1}{cm}, tức \qty{1}{\%}. Giá trị $c$ của loại thép bạn dùng có thể sai chừng \qty{5}{\%}. Cộng theo căn bậc hai của tổng bình phương, ta được \qty{5.4}{\%}. Vậy phần công ở lại trong bi là \qty{69(4)}{\%}.

*Bài thực hành cho thấy gì.* Một cái ống, một túi bi và một đầu dò vài đô la lặp lại ý tưởng của Joule ngay trên bàn. Độ ấm lên tăng theo đường thẳng với số cú rơi, và khối lượng của bi không có mặt. Khoảng hai phần ba công ở lại trong bi, phần còn lại làm ấm ống, nắp và không khí. Joule làm cho từng hao hụt nhỏ đi và đo nó, nhờ vậy ông chỉ lệch \qty{0.7}{\%}. Ở đây hao hụt lớn, nên bài thực hành cho thấy rõ định luật nhưng không cho con số chính xác.

::: check chk:hwk-shot-lab
1. Một người bạn làm bài thực hành với \qty{0.25}{kg} bi cùng loại trong cùng cái ống. @eq:hwk-shot-warming cho độ ấm lên bao nhiêu sau 100 lần lật?
2. Đầu dò đọc cao hơn \qty{0.4}{K} ở mọi nhiệt độ. Điều đó làm hệ số góc của phép khớp thay đổi thế nào?
3. Với bi chì và cùng độ cao rơi \qty{0.95}{m}, 100 lần lật sẽ cho độ ấm lên bao nhiêu khi không có hao hụt? Lấy $c = \qty{129.5}{J/(kg.K)}$ cho chì.
4. Một học sinh lật ống 100 lần không dừng, và bi ấm lên \qty{1.30}{K}. Bao nhiêu phần của công đã ở lại trong bi?
5. Giả sử bi bắt đầu ở nhiệt độ phòng, và căn phòng lấy nhiệt của bi một khi bi ấm hơn. Các số đọc trong @fig:hwk-lab-fit sẽ trông thế nào?
:::
