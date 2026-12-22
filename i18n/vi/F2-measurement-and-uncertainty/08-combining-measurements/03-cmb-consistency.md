---
title: Các kết quả có phù hợp nhau không?
source: content/F2-measurement-and-uncertainty/08-combining-measurements/03-cmb-consistency.md
source_hash: "c278fb59"
translator: agent
reviewed_by: ""
---

Trung bình có trọng số ở mục trước hứa $u = \qty{0.0091}{m/s^2}$. Lời hứa đó dựa trên các độ bất định đã công bố, và công thức không bao giờ kiểm tra chúng. Chính các giá trị thì có thể kiểm tra. Nếu mỗi $u(x_i)$ đều đúng, các kết quả sẽ tản quanh trung bình cỡ bằng độ bất định của chính chúng, không hơn không kém. Mục này biến ý tưởng đó thành một con số.

## Khi bình phương của một trung bình có trọng số

Đo mỗi độ lệch so với trung bình có trọng số theo đơn vị là độ bất định của chính nó, rồi cộng các bình phương:
$$ \chi^2 = \sum_{i=1}^{n} \frac{(x_i - \bar{x}_\mathrm{w})^2}{u^2(x_i)} = \sum_{i=1}^{n} w_i (x_i - \bar{x}_\mathrm{w})^2 . $$ {#eq:cmb-chi2}
Đây là tổng bình phương có trọng số mà $\bar{x}_\mathrm{w}$ làm cho nhỏ nhất. Giả sử các điều kiện của @sec:cmb-weighted-mean được thỏa mãn và sai số phân bố chuẩn. Khi đó $\chi^2$ tuân theo phân bố khi bình phương với $n - 1$ bậc tự do (@fig:cmb-chi-square). Giá trị kì vọng của nó là $n - 1$, và độ lệch chuẩn của nó là $\sqrt{2(n - 1)}$.

Vì sao là $n - 1$ mà không phải $n$? Mỗi số hạng sẽ có giá trị kì vọng 1 nếu các độ lệch được lấy so với giá trị thực. Nhưng chúng được lấy so với $\bar{x}_\mathrm{w}$, mà chính dữ liệu đã kéo về phía các giá trị. Điều đó làm mất một bậc tự do, như giá trị trung bình đã làm với $s$ trong @sec:rep-standard-deviation.

Tỉ số giữa giá trị quan sát và giá trị kì vọng dễ đọc hơn bản thân $\chi^2$. **Tỉ số Birge** là
$$ R_\mathrm{B} = \sqrt{\frac{\chi^2}{n - 1}} . $$ {#eq:cmb-birge}
Với các kết quả nhất quán có độ bất định đúng, tỉ số này nằm gần 1. Nó là hệ số cho biết độ tản của các giá trị lớn hơn bao nhiêu lần so với mức mà độ bất định của chúng dự báo. Với hai kết quả độc lập, $\chi^2 = \zeta^2$, nên $R_\mathrm{B} = \lvert \zeta \rvert$, và ta trở lại phép thử của @sec:cmb-two-results.

::: figure fig:cmb-chi-square {fig=f2-08-chi-square width=1}
Phân bố khi bình phương và hai giá trị quan sát. (a) Hai bậc tự do, cho ba kết quả. Đường cong giảm dần từ đỉnh tại số không, và giá trị 1,06 của ba giá trị của $g$ nằm trong phần thân của nó. Diện tích phía ngoài giá trị đó, được tô màu, là 0,59. (b) Ba bậc tự do, cho bốn kết quả. Giá trị 17,05 của bốn giá trị của $g$ nằm xa trong phần đuôi, nơi diện tích phía ngoài nó là 0,0007.
:::

$R_\mathrm{B}$ có thể lệch khỏi 1 bao xa chỉ do ngẫu nhiên? Điều đó phụ thuộc vào $n$. Với ít kết quả, nó tản rộng; với nhiều kết quả, nó ổn định gần 1 (@fig:cmb-birge-n). Với dữ liệu nhất quán, 95 phần trăm các tập cho $R_\mathrm{B}$ dưới 1,96 khi $n = 2$, dưới 1,61 khi $n = 4$, và dưới 1,29 khi $n = 16$. Vì thế một $R_\mathrm{B}$ bằng 1,5 ít có ý nghĩa với bốn kết quả nhưng rất có ý nghĩa với mười sáu kết quả.

::: figure fig:cmb-birge-n {fig=f2-08-birge-n width=0.9}
Tỉ số Birge của các tập kết quả nhất quán mô phỏng theo số kết quả $n$, từ 2 đến 20. Với mỗi $n$, 2000 tập kết quả được rút từ các phân bố chuẩn có độ lệch chuẩn bằng các độ bất định đã công bố. Các chấm xám là một mẫu các giá trị $R_\mathrm{B}$ của chúng. Đường liền là trung vị và đường nét đứt là phân vị thứ 95 của phân bố khi bình phương, 1,96 tại $n = 2$, 1,61 tại $n = 4$ và 1,29 tại $n = 16$. Cả hai đường tiến dần về 1 khi $n$ tăng.
:::

::: example ex:cmb-chi2 (Ba giá trị của g có phù hợp nhau không?)
Tìm $\chi^2$ và $R_\mathrm{B}$ cho ba giá trị của $g$ trong @ex:cmb-three, có trung bình có trọng số là $\qty{9.811830}{m/s^2}$.

*Ước lượng.* Mỗi giá trị nằm cách trung bình khoảng một $u$ của chính nó trở xuống. Vậy mỗi số hạng gần 1 hoặc nhỏ hơn, và $\chi^2$ sẽ vào khoảng 2 hoặc nhỏ hơn.

*Giải.* Các độ lệch tính theo đơn vị $u$ là $(9{,}808494 - 9{,}811830)/0{,}019300867 = -0{,}173$, $(9{,}8160 - 9{,}811830)/0{,}0108 = 0{,}386$ và $(9{,}7790 - 9{,}811830)/0{,}0350 = -0{,}938$. Tổng bình phương của chúng là $\chi^2 = 1{,}06$, với $n - 1 = 2$ bậc tự do. Vậy $R_\mathrm{B} = \sqrt{1{,}06/2} = 0{,}73$.

*Kiểm tra.* Xác suất để $\chi^2$ bằng 1,06 trở lên với 2 bậc tự do là 0,59 (@fig:cmb-chi-square, hình a). Không có gì bất thường.

*Ý nghĩa.* Ba giá trị phù hợp nhau trong phạm vi độ bất định của chúng, và $u(\bar{g}_\mathrm{w}) = \qty{0.0091}{m/s^2}$ đứng vững. Một giá trị $R_\mathrm{B}$ dưới 1 không cho thấy các độ bất định quá lớn. Với ba kết quả, một nửa số tập nhất quán cho $R_\mathrm{B}$ dưới 0,83.
:::

## Khi tỉ số Birge lớn

Một $R_\mathrm{B}$ lớn cho biết có điều kiện nào đó không được thỏa mãn. Các kết quả có thể không đo cùng một đại lượng đo, hoặc một số độ bất định có thể quá nhỏ, hoặc cả hai. Từ đó có ba quy tắc.

- *Trước hết hãy tìm nguyên nhân.* Đó có thể là một lỗi tính toán, một hiệu ứng mà một thí nghiệm bỏ sót, hay một đại lượng đo khác nhau giữa các thí nghiệm. Nguyên nhân tìm ra thì có thể hiệu chính, và kết quả đã hiệu chính được đưa vào trung bình.
- *Nếu không tìm ra nguyên nhân, hãy mở rộng các độ bất định.* Birge nhân mọi $u(x_i)$ với $R_\mathrm{B}$ [@birge1932]. Cách đó giữ nguyên $\bar{x}_\mathrm{w}$, đưa $\chi^2$ về $n - 1$, và nhân $u(\bar{x}_\mathrm{w})$ với $R_\mathrm{B}$. Nó giả định rằng mọi kết quả đều sai theo cùng một hệ số. Đó là một phán đoán, nên hãy nói rõ rằng bạn đã đưa ra phán đoán đó.
- *Đừng bao giờ bỏ một kết quả vì giá trị của nó.* Một kết quả nằm xa các kết quả khác có thể lại là kết quả đúng. Bỏ các giá trị ngoại lai làm phần còn lại trông nhất quán và độ bất định trông nhỏ, dù sự thật thế nào. Chỉ bỏ một kết quả vì một nguyên nhân mà bạn nêu được mà không cần nhìn vào giá trị của nó.

::: example ex:cmb-far-off (Trung bình có trọng số với một kết quả nằm xa)
Thêm quả bóng rơi của @ex:cmb-difference, $\qty{9.690463}{m/s^2}$ với độ bất định chuẩn $\qty{0.02895252}{m/s^2}$ (mô phỏng), vào ba giá trị của $g$. Tìm trung bình có trọng số, $u$ của nó, $\chi^2$ và $R_\mathrm{B}$. Trung bình đó có phải là một giá trị tốt của $g$ không?

*Ước lượng.* Quả bóng nằm thấp hơn các kết quả khác khoảng 0,12 m/s², cỡ bốn lần $u$ của chính nó. Số hạng của nó trong $\chi^2$ sẽ vào khoảng 15, cao hơn nhiều so với giá trị kì vọng 3 của cả bốn.

*Giải.* Trọng số mới là $1/0{,}02895252^2 = 1192{,}9638$ theo $\mathrm{s^4/m^2}$, nên $W = 12074{,}1093 + 1192{,}9638 = 13267{,}0731$. Tổng có trọng số tăng lên $118469{,}104 + 1192{,}9638 \times 9{,}690463 = 130029{,}48$, theo $\mathrm{s^2/m}$. Vậy
$$ \bar{g}_\mathrm{w} = \frac{130029.48}{13267.0731}\ \mathrm{m/s^2} = \qty{9.80092}{m/s^2} , \qquad u(\bar{g}_\mathrm{w}) = \frac{1}{\sqrt{13267.0731}}\ \mathrm{m/s^2} = \qty{0.008682}{m/s^2} . $$
Các độ lệch theo đơn vị $u$ là 0,393, 1,397, $-0{,}626$ và $-3{,}815$, lần lượt cho con lắc điện thoại, con lắc của bạn cùng lớp, điện thoại nằm yên và quả bóng. Tổng bình phương của chúng là $\chi^2 = 17{,}05$ với 3 bậc tự do, nên $R_\mathrm{B} = \sqrt{17{,}05/3} = 2{,}38$.

*Kiểm tra.* Với bốn kết quả nhất quán, $R_\mathrm{B}$ nằm dưới 1,61 trong 95 phần trăm số tập. Một $\chi^2$ bằng 17,05 trở lên xuất hiện với xác suất 0,0007 (@fig:cmb-chi-square, hình b). Quả bóng đóng góp 14,55 trong 17,05.

*Ý nghĩa.* Ở đây một điều kiện của trung bình có trọng số không được thỏa mãn: bốn kết quả không tương thích. Vì vậy 9,8009 m/s² với độ bất định chuẩn $\qty{0.0087}{m/s^2}$ không phải là một giá trị của $g$ được biết tới 0,0087 m/s². Quả bóng đã kéo trung bình xuống 0,0109 m/s², bằng 1,2 lần $u$ của ba kết quả kia. Mở rộng mọi $u$ theo hệ số 2,38 cho $u(\bar{g}_\mathrm{w}) = \qty{0.0207}{m/s^2}$ (@fig:cmb-expanded). Cách đó trung thực về độ tản, nhưng trung bình vẫn mang sai số của quả bóng. Bước tốt hơn là quy tắc thứ nhất: tìm nguyên nhân. @sec:cmb-free-fall-lab tìm ra nó, và @exr:cmb-lab-result hiệu chính quả bóng, để kết quả này được đưa vào trung bình.
:::

::: figure fig:cmb-expanded {fig=f2-08-expanded width=1}
Bốn giá trị của $g$ tính bằng m/s², mỗi giá trị có một thanh dài bằng một độ bất định chuẩn. Con lắc điện thoại, con lắc của bạn cùng lớp và điện thoại nằm yên nằm gần 9,81, còn quả bóng rơi nằm tại 9,6905. Trừ giá trị đầu tiên, tất cả đều là mô phỏng. (a) Như đã công bố: trung bình có trọng số của cả bốn, 9,8009, với dải $\pm 0{,}0087$, và trung bình có trọng số của ba giá trị đầu, 9,8118, là đường nét đứt. (b) Mọi thanh được mở rộng theo tỉ số Birge 2,38: trung bình vẫn ở 9,8009, và dải của nó rộng ra thành $\pm 0{,}0207$.
:::

Bỏ quả bóng vì nó nằm xa các kết quả khác thì ở đây sẽ cho đáp án đúng, nhưng với lí do sai. Trong @sec:cmb-big-g, kết quả nằm xa nhất không được biết là sai, và cùng thói quen đó sẽ quyết định giá trị của một hằng số bằng biểu quyết.

::: check chk:cmb-consistency
1. Năm kết quả cho $\chi^2 = 12$. Tìm $R_\mathrm{B}$.
2. Một tập kết quả có $R_\mathrm{B} = 2$. Quy tắc của Birge nhân $u(\bar{x}_\mathrm{w})$ với hệ số nào, và $\bar{x}_\mathrm{w}$ thay đổi ra sao?
3. Vì sao $R_\mathrm{B} = 1{,}5$ là tín hiệu mạnh hơn với 16 kết quả so với 4 kết quả?
:::
