---
title: Một phép đo chắc chắn đến đâu?
source: content/S14-motion-and-newtons-laws/01-measuring-motion/03-msr-how-sure.md
source_hash: "25946327"
translator: agent
reviewed_by: ""
---

Không phép đo nào là đúng tuyệt đối. Một cái thước chỉ có vạch chia mỗi milimét, một bàn tay trên nút đồng hồ bấm giờ bấm muộn, và một vận động viên không chạy cùng một cuộc đua hai lần. Vì vậy một kết quả trong vật lí có ba phần: một số, một đơn vị và một lời cho biết số đó chắc chắn đến đâu. Mục này cho thấy cách có được phần thứ ba.

## Đọc một thang đo

@fig:msr-scale-reading cho thấy đầu một cây bút chì trên một cái thước có vạch chia mỗi milimét. Độ chia nhỏ nhất của thang đo là \qty{1}{mm}. Đầu bút chì đã qua vạch 147 mm nhưng chưa tới vạch 148 mm, gần điểm giữa, nên bạn đọc \qty{147.5}{mm}. Bạn không thể đọc tốt hơn nhiều so với nửa độ chia, nên số đọc chỉ chắc chắn tới khoảng \qty{0.5}{mm}. Bạn viết kết quả là
$$ \qty{147.5}{mm} \pm \qty{0.5}{mm}. $$
Dấu $\pm$ đọc là "cộng trừ", và nó cho biết độ dài có lẽ nằm giữa \qty{147.0}{mm} và \qty{148.0}{mm}. Giá trị \qty{0.5}{mm} là **độ bất định** của số đọc: lượng mà giá trị thật có thể khác với số mà bạn đưa ra.

::: figure fig:msr-scale-reading {fig=s14-01-scale-reading width=0.9 interactive=msr-scale-reading}
Đầu một cây bút chì trên một cái thước có vạch chia mỗi milimét. Đầu bút nằm gần điểm giữa hai vạch 147 mm và 148 mm, nên số đọc là \qty{147.5}{mm}, bất định nửa độ chia. Dải tô màu là khoảng các độ dài phù hợp với số đọc. Trên trang web, bạn có thể di chuyển cây bút chì và tự đọc thước.
:::

Đầu ở vạch 0 cũng cần một số đọc. Nếu đầu kia của bút chì không nằm đúng ở vạch 0, độ dài có độ bất định của cả hai số đọc. Một thang đo hiện số có cùng giới hạn này: một màn hình hiện tới 0,01 s không thể phân biệt 1,234 s với 1,236 s. Với đồng hồ bấm giờ của điện thoại, màn hình không phải là giới hạn chính, như phần sau cho thấy.

## Các số đọc lặp lại

Khi bạn bấm giờ một vận động viên bằng tay, bạn bấm nút hơi sau lúc xuất phát và hơi sau lúc về đích. Độ trễ là thời gian phản xạ của bạn, và nó thay đổi từ lần thử này sang lần thử khác. Vì vậy hai mươi người bấm giờ cùng một lượt chạy có hai mươi thời gian khác nhau. @fig:msr-dot-plot cho thấy hai mươi thời gian như vậy của một lượt chạy \qty{100}{m}, thành các chấm trên một trục thời gian.

::: figure fig:msr-dot-plot {fig=s14-01-dot-plot width=0.9 interactive=msr-spread}
Biểu đồ chấm của 20 thời gian bấm tay cho cùng một lượt chạy 100 m, từ 20 đồng hồ bấm giờ của điện thoại (số đọc mô phỏng). Mỗi chấm là một thời gian; các chấm có cùng giá trị chồng lên nhau. Đường thẳng đánh dấu giá trị trung bình, \qty{14.375}{s}, và dấu ngoặc đánh dấu khoảng biến thiên, từ \qty{14.27}{s} đến \qty{14.52}{s}. Trên trang web, một thanh trượt đặt số thời gian mô phỏng được hiện ra, từ 1 đến 40.
:::

Từ một bộ số đọc lặp lại, bạn có hai số:

- *Giá trị trung bình* là tổng các số đọc chia cho số các số đọc. Nó là giá trị tốt nhất của đại lượng. Với các thời gian của @fig:msr-dot-plot, tổng là \qty{287.50}{s}, nên giá trị trung bình là $\qty{287.50}{s} / 20 = \qty{14.375}{s}$.
- *Khoảng biến thiên* là số đọc lớn nhất trừ số đọc nhỏ nhất. Ở đây nó là $\qty{14.52}{s} - \qty{14.27}{s} = \qty{0.25}{s}$.

Với một bộ số đọc nhỏ, từ khoảng 5 đến 20, cuốn sách này lấy nửa khoảng biến thiên làm độ bất định của giá trị trung bình. Quy tắc này chỉ đúng nếu mỗi số đọc là một lần thử thật của cùng một phép đo. Một số đọc có lỗi đã biết, như bấm trượt lúc xuất phát, không thuộc bộ số. Hãy ghi nó lại, nói vì sao bạn loại nó, và đo lại. Các cuốn sách sau dùng một quy tắc tốt hơn, độ lệch chuẩn, cho các bộ số lớn.

Hãy làm tròn độ bất định tới một chữ số có nghĩa, và làm tròn giá trị trung bình tới cùng hàng thập phân đó. Với các thời gian của @fig:msr-dot-plot, nửa khoảng biến thiên là \qty{0.125}{s}, làm tròn thành \qty{0.1}{s}, và kết quả là
$$ t = \qty{14.4}{s} \pm \qty{0.1}{s}. $$
Điều này trả lời câu hỏi của ô Dự đoán cho các thời gian này. Trong bốn chữ số trên màn hình, 14,37, chữ số 1 và chữ số 4 là chắc chắn, và chữ số 3 bất định khoảng một đơn vị. Chữ số 7 không cho bạn biết gì về vận động viên.

::: example ex:msr-five-readings (Năm thời gian của một quả bóng lăn)
Một quả bóng lăn xuống một máng nghiêng, và bạn bấm giờ nó năm lần bằng đồng hồ bấm giờ của điện thoại. Các số đọc là \qty{1.52}{s}, \qty{1.47}{s}, \qty{1.61}{s}, \qty{1.55}{s} và \qty{1.50}{s}. Tìm giá trị trung bình, khoảng biến thiên và độ bất định, rồi viết kết quả.

Giá trị trung bình là
$$ \frac{\qty{1.52}{s} + \qty{1.47}{s} + \qty{1.61}{s} + \qty{1.55}{s} + \qty{1.50}{s}}{5} = \qty{1.53}{s}. $$
Số đọc lớn nhất là \qty{1.61}{s} và số đọc nhỏ nhất là \qty{1.47}{s}, nên khoảng biến thiên là $\qty{1.61}{s} - \qty{1.47}{s} = \qty{0.14}{s}$. Một nửa của nó là $\qty{0.14}{s} / 2 = \qty{0.07}{s}$, đã có một chữ số có nghĩa. Giá trị trung bình có chữ số cuối ở cùng hàng đó, nên kết quả là $\qty{1.53}{s} \pm \qty{0.07}{s}$.

Kiểm tra: giá trị trung bình nằm giữa số đọc nhỏ nhất và số đọc lớn nhất, như mọi giá trị trung bình đều phải thế, và độ bất định nhỏ hơn khoảng biến thiên.
:::

## Độ chụm và độ chính xác

Hai từ mô tả một bộ phép đo, và rất dễ nhầm hai từ này với nhau. **Độ chụm** cho biết các số đọc lặp lại gần nhau đến đâu, nên khoảng biến thiên nhỏ nghĩa là độ chụm cao. **Độ chính xác** cho biết các số đọc gần giá trị thật đến đâu. @fig:msr-targets cho thấy sự khác nhau bằng các phát bắn vào một cái bia: tâm bia là giá trị thật.

::: figure fig:msr-targets {fig=s14-01-targets width=1}
Độ chụm và độ chính xác thể hiện bằng các phát bắn vào một cái bia, có tâm là giá trị thật. (a) Chụm và chính xác: các phát bắn sát nhau và quanh tâm. (b) Chụm nhưng không chính xác: các phát bắn sát nhau, xa tâm. (c) Chính xác nhưng không chụm: các phát bắn tản ra, quanh tâm. (d) Không chụm cũng không chính xác.
:::

Các thời gian rất gần nhau có thể vẫn sai không? Có thể, vì một bộ số đọc có thể chụm nhưng không chính xác. Giả sử bạn bấm giờ một cuộc chạy từ vạch đích, và bạn bấm đồng hồ khi nghe tín hiệu xuất phát ở cách xa \qty{100}{m}. Âm thanh cần khoảng \qty{0.3}{s} để đi \qty{100}{m}, nên mọi thời gian đều ngắn hơn khoảng \qty{0.3}{s}. Các thời gian có thể rất gần nhau, nhưng tất cả đều sai theo cùng một chiều. Lặp lại phép đo không cho thấy loại sai số này, vì mọi số đọc đều có nó. Bạn chỉ tìm ra nó khi so sánh với một phương pháp tốt hơn. Bài thực hành của @sec:msr-stopwatch-lab làm điều đó: nó so sánh bàn tay với đồng hồ bấm giờ âm thanh của điện thoại.

## Chữ số có nghĩa

Một kết quả không được có nhiều chữ số hơn mức phép đo cho phép. Các *chữ số có nghĩa* của một số là các chữ số bạn tin được, cùng với chữ số đầu tiên bất định. Bạn đếm chúng từ chữ số đầu tiên khác 0. Vì vậy \qty{1.53}{s} có ba chữ số có nghĩa, \qty{0.0072}{m} có hai, và \qty{2.50}{m} có ba. Chữ số 0 ở cuối của \qty{2.50}{m} cho biết độ dài được biết tới một xentimét.

Máy tính bỏ túi cho nhiều chữ số, và phần lớn trong số đó không đúng, @fig:msr-sig-figs. Hai quy tắc đơn giản cho số chữ số cần giữ:

- Khi nhân hoặc chia, hãy giữ số chữ số có nghĩa bằng số chữ số có nghĩa của số liệu vào có ít chữ số có nghĩa nhất.
- Khi cộng hoặc trừ, hãy giữ số chữ số thập phân bằng số chữ số thập phân của số liệu vào có ít chữ số thập phân nhất.

Các quy tắc này chỉ là gần đúng, và khi đã có độ bất định như ở trên thì nó là chỉ dẫn tốt hơn. S23 cho đầy đủ các quy tắc về độ bất định trong một phép tính.

::: figure fig:msr-sig-figs {fig=s14-01-sig-figs width=0.85}
Tốc độ của quả bóng trong @ex:msr-speed-figures: mười chữ số trên máy tính bỏ túi, và ba chữ số có nghĩa trong kết quả cần đưa ra. Các chữ số sau chữ số thứ ba không đúng: chúng đến từ phép chia, không đến từ phép đo.
:::

::: example ex:msr-speed-figures (Một tốc độ với số chữ số đúng)
Máng nghiêng của @ex:msr-five-readings dài \qty{2.50}{m}, và quả bóng lăn hết chiều dài đó trong thời gian trung bình \qty{1.53}{s}. Tìm tốc độ trung bình của nó với số chữ số có nghĩa đúng.

Tốc độ trung bình là quãng đường chia cho thời gian:
$$ \frac{\qty{2.50}{m}}{\qty{1.53}{s}} = \qty{1.63}{m/s}. $$
Máy tính bỏ túi hiện 1,633986928. Cả hai số liệu vào có ba chữ số có nghĩa, nên kết quả giữ ba chữ số, \qty{1.63}{m/s}.

Kiểm tra: thời gian bất định \qty{0.07}{s} trên \qty{1.53}{s}, khoảng 5 phần trăm, nên tốc độ cũng bất định khoảng 5 phần trăm, tức \qty{0.07}{m/s}. Chữ số thứ ba của \qty{1.63}{m/s} đã bất định, nên ba chữ số không phải là quá ít, và chữ số thứ tư sẽ là quá nhiều.
:::

::: check chk:msr-how-sure
1. Một cái thước có vạch chia mỗi milimét. Độ bất định của một số đọc trên nó là bao nhiêu?
2. Bốn thời gian của cùng một lần rơi là \qty{0.61}{s}, \qty{0.55}{s}, \qty{0.58}{s} và \qty{0.63}{s}. Viết kết quả cùng độ bất định của nó.
3. \qty{0.050}{m} và \qty{4.20e3}{m} có bao nhiêu chữ số có nghĩa?
4. Đồng hồ bấm giờ của một người bạn luôn chậm \qty{0.3}{s}. Các thời gian của bạn ấy chụm, chính xác, cả hai hay không cái nào?
:::
