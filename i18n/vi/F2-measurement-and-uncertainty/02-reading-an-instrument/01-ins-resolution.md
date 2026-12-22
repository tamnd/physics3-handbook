---
title: Độ phân giải
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/01-ins-resolution.md
source_hash: "9f24ca6b"
translator: agent
reviewed_by: ""
---

Mọi dụng cụ đo hiện kết quả của nó là một con số trong một danh sách. Một thước có vạch chia mỗi milimét cho các độ dài 0 mm, 1 mm, 2 mm, và cứ thế. Một thước cặp hiện hai chữ số thập phân cho 23,24 mm, 23,25 mm, 23,26 mm. Một đồng hồ bấm giây cho các phần trăm giây nguyên. Giữa hai con số của danh sách, dụng cụ không có cách nào trả lời, nên nhiều giá trị của đại lượng cho cùng một số đọc.

**Độ phân giải** của một dụng cụ đo là thay đổi nhỏ nhất của đại lượng được đo gây ra một thay đổi nhận thấy được của số đọc [@jcgm2012vim]. Ta viết nó là $\delta x$. Với một màn hiển thị số, nó là bước của chữ số cuối: 0,01 mm cho thước cặp, 0,01 s cho đồng hồ bấm giây. Nếu một màn hiển thị hiện nhiều chữ số hơn mức cảm biến của nó theo kịp, chữ số cuối nhảy liên tục, và độ phân giải thật thô hơn bước đó.

## Khoảng đằng sau một số đọc

Phần lớn các màn hiển thị số làm tròn: chúng hiện con số trong danh sách gần nhất với giá trị mà cảm biến đưa ra. Khi đó một số đọc $r$ có nghĩa là giá trị nằm giữa $r - \delta x/2$ và $r + \delta x/2$. **Nửa độ rộng** của khoảng đằng sau một số đọc là
$$ a = \frac{\delta x}{2} , $$ {#eq:ins-half-width}
và giá trị là $r$, xê dịch $a$. @fig:ins-rounding cho thấy việc làm tròn: khi độ dài thật trượt dần, số đọc nhảy theo các bước $\delta x$, và sai số nằm giữa $-a$ và $+a$.

::: figure fig:ins-rounding {fig=f2-02-digital-interval width=1 interactive=display-rounding}
Một màn hiển thị số làm tròn. (a) Số đọc theo giá trị thật: một bậc thang có các bậc cao $\delta x = 0{,}01$ mm, có tâm trên đường thẳng mà số đọc bằng giá trị thật. (b) Sai số, tức số đọc trừ giá trị thật, theo giá trị thật: một đường răng cưa giữa $-a$ và $+a$, với $a = \delta x/2 = 0{,}005$ mm. Trong hình động, một thanh trượt đặt giá trị thật, và số đọc cùng sai số thay đổi theo.
:::

@eq:ins-half-width có hai điều kiện. Màn hiển thị phải làm tròn đến bước gần nhất, và bước phải là độ phân giải thật. Một số màn hiển thị cắt bỏ: chúng bỏ các chữ số sau chữ số cuối, nên một số đọc $r$ có nghĩa là một giá trị giữa $r$ và $r + \delta x$. Nửa độ rộng vẫn là $\delta x/2$, nhưng khoảng không có tâm tại số đọc. Tâm của nó là $r + \delta x/2$, và trung bình số đọc thấp hơn $\delta x/2$. Đó là một hiệu ứng hệ thống đã biết, và cách khắc phục là một số hiệu chính (@sec:ins-calibration), không phải một độ bất định lớn hơn.

::: example ex:ins-stopwatch (Một đồng hồ bấm giây cắt bỏ chữ số)
Một đồng hồ bấm giây hiện 9,87 s. Sách hướng dẫn của nó nói rằng nó cắt bỏ chữ số, như nhiều đồng hồ bấm giây khác. Tìm khoảng đằng sau số đọc, giá trị đã hiệu chính và nửa độ rộng.

*Ước lượng.* Bước là 0,01 s, nên khoảng rộng 0,01 s, và số hiệu chính bằng một nửa giá trị đó.

*Khoảng.* Một màn hiển thị cắt bỏ chữ số hiện 9,87 s cho mọi thời gian từ 9,870 s đến 9,880 s.

*Giá trị đã hiệu chính.* Tâm của khoảng là $9{,}87 + 0{,}005 = 9{,}875$ s. Số hiệu chính là $+\qty{0.005}{s}$, và nửa độ rộng là $a = \qty{0.005}{s}$.

*Kiểm tra.* Một màn hiển thị làm tròn cho cùng nửa độ rộng mà không cần số hiệu chính. Ở đây cả hai đều nhỏ: thời gian phản xạ của bàn tay bấm bắt đầu và dừng đồng hồ vào khoảng 0,1 s, gấp hai mươi lần nửa độ rộng (Chương 3).
:::

## Thang đo tương tự

Trên một thang đo tương tự, như một cái thước hay một mặt đồng hồ, bạn quyết định kim hay mép vật nằm ở đâu, nên mắt bạn và thang đo cùng đặt ra độ phân giải (@fig:ins-analogue). Nếu bạn chỉ đọc đến vạch gần nhất, nửa độ rộng là một nửa khoảng cách giữa hai vạch, như với một màn hiển thị số. Một người đọc cẩn thận có thể đọc đến một phần năm độ chia. Khi đó nửa độ rộng là một phần mười độ chia, một giá trị bạn chọn bằng phán đoán, không phải do dụng cụ cố định. Chương 3 cho thấy cách kiểm tra một phán đoán như thế bằng các số đọc lặp lại.

::: figure fig:ins-analogue {fig=f2-02-analogue-scale width=1}
Đọc một thang đo tương tự. (a) Một kim nằm giữa các vạch 2,3 và 2,4 trên một mặt đồng hồ. Đọc đến vạch gần nhất, số đọc là 2,3 với nửa độ rộng bằng nửa độ chia. Đọc đến một phần năm độ chia, nó là 2,34 với nửa độ rộng bằng một phần mười độ chia. (b) Thị sai: mắt nhìn một cái kim nằm cao hơn mặt thang đo. Nhìn thẳng, kim che vạch 2,34; nhìn từ bên trái hay bên phải, nó che một vạch ở phía bên kia.
:::

Hai hiệu ứng làm rộng khoảng. Thứ nhất là độ rộng của các vạch và của kim: một vạch rộng 0,2 mm chiếm một phần năm của một độ chia milimét. Thứ hai là thị sai: một cái kim nằm cao hơn mặt thang đo dường như dịch so với thang khi mắt di chuyển. Nhìn xiên một góc, số đọc dịch đi bằng độ cao của kim trên thang nhân với tang của góc (@fig:ins-analogue b). Một đồng hồ đo tốt có một tấm gương sau kim. Hãy đặt kim trùng với ảnh của nó, khi đó mắt ở thẳng phía trên kim.

Trên một cái thước dày 2 mm, đọc lệch 20° so với phương thẳng đứng, thị sai làm vạch dịch khoảng $2 \times \tan 20° = 0{,}7$ mm, hơn nửa độ chia. Hãy đặt thước nằm nghiêng trên cạnh của nó, để các vạch chạm vào vật.

Mỗi hiệu ứng là một lí do để lấy $a$ lớn hơn nửa độ chia, theo một lượng bạn phán đoán. Phần còn lại của chương coi $a$ là đã cho.

::: check chk:ins-resolution
1. Một cân nhà bếp hiện các bước 1 g và làm tròn. Nó chỉ 253 g. Hãy cho khoảng đằng sau số đọc và nửa độ rộng của nó.
2. Một nhiệt kế số hiện 21,4 °C và cắt bỏ chữ số. Hãy cho khoảng đằng sau số đọc, giá trị đã hiệu chính và nửa độ rộng.
3. Một đồng hồ đo có kim cao hơn mặt thang 3 mm. Bạn đọc nó lệch 10° so với hướng nhìn vuông góc với thang. Số đọc dịch đi bao xa?
:::
