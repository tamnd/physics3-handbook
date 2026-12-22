---
title: Tỉ số của các đơn vị
source: content/E1-electricity-and-magnetism/12-maxwell-equations/05-mxw-weber-kohlrausch.md
source_hash: "169cdf28"
translator: agent:m1ch12
reviewed_by: ""
---

Muốn đo một tốc độ, bạn thường quan sát một vật chuyển động, với một cái thước và một chiếc đồng hồ. Tốc độ trong mục này được tìm ra mà không cần như thế. Ta biết $\varepsilon_0$ nhờ lực giữa các điện tích đứng yên và $\mu_0$ nhờ lực giữa các dòng điện. Trong @sec:mxw-conservation, $1/\sqrt{\mu_0\varepsilon_0}$ hóa ra là một tốc độ. Năm 1856, trước khi Maxwell viết các phương trình của ông, Wilhelm Weber và Rudolf Kohlrausch đã đo tốc độ này bằng một bình Leyden, một quả cầu lớn và một [điện kế]{.idx}. Trong mục này, chúng ta xem họ đã đo gì, đọc số liệu của họ, rồi xem Maxwell đã rút ra điều gì từ con số đó.

## Hai cách đo một điện tích

Vào những năm 1850, có hai cách để nói một điện tích lớn bao nhiêu. Cách thứ nhất dùng lực giữa các điện tích đứng yên, như ở Chương 1. Đơn vị tĩnh điện của điện tích là điện tích đẩy một điện tích bằng nó ở cách \qty{1}{mm} với một đơn vị lực. Cách thứ hai dùng tác dụng từ của một điện tích chuyển động. Đơn vị từ của dòng điện được xác định bằng lực mà dòng điện tạo ra, và một dòng điện một đơn vị từ chạy trong \qty{1}{s} mang một đơn vị từ của điện tích. @fig:mxw-two-units cho thấy hai cách này. [Weber]{.idx key="Weber, Wilhelm"} và [Kohlrausch]{.idx key="Kohlrausch, Rudolf"} muốn biết một đơn vị từ của điện tích chứa bao nhiêu [đơn vị tĩnh điện]{.idx}.

::: figure fig:mxw-two-units {fig=e1-12-two-units width=1}
Một điện tích, hai đơn vị. (a) Đứng yên: hai điện tích bằng nhau ở khoảng cách $r$ đẩy nhau, và lực xác định đơn vị tĩnh điện. (b) Chuyển động: hai dây dẫn có dòng điện bằng nhau hút nhau, lực xác định đơn vị từ của dòng điện, và điện tích chạy qua trong thời gian $t$ là $q_\mathrm{m} = I_\mathrm{m}t$.
:::

::: derivation der:mxw-units-ratio (Tỉ số của hai đơn vị là một tốc độ)
Trong SI, hai điện tích $q$ ở khoảng cách $r$ đẩy nhau với lực $F = q^2/(4\pi\varepsilon_0 r^2)$. Hệ tĩnh điện viết cùng lực đó là $F = q_\mathrm{s}^2/r^2$, không có hằng số. Vậy con số đo điện tích trong hệ đó là
$$ q_\mathrm{s} = \frac{q}{\sqrt{4\pi\varepsilon_0}} . $$
Hai dây dài song song mang dòng điện $I$ ở khoảng cách $d$ hút nhau với lực trên một đơn vị chiều dài $\mu_0 I^2/(2\pi d)$ (@eq:bsv-parallel-force). Hệ từ viết lực đó là $2I_\mathrm{m}^2/d$, cũng không có hằng số. Vậy $I_\mathrm{m} = I\sqrt{\mu_0/(4\pi)}$, và điện tích mà dòng điện này mang trong thời gian $t$ được đo bằng
$$ q_\mathrm{m} = I_\mathrm{m}t = q\sqrt{\frac{\mu_0}{4\pi}} . $$
Với cùng một điện tích $q$, tỉ số của hai con số là
$$ \frac{q_\mathrm{s}}{q_\mathrm{m}} = \frac{1}{\sqrt{4\pi\varepsilon_0}}\sqrt{\frac{4\pi}{\mu_0}} = \frac{1}{\sqrt{\mu_0\varepsilon_0}} . $$ {#eq:mxw-units-ratio}
*Đơn vị.* Với chiều dài tính bằng milimét, khối lượng bằng miligam và thời gian bằng giây, một lực có đơn vị $\mathrm{mg\,mm/s^2}$. Khi đó $q_\mathrm{s} = r\sqrt{F}$ có đơn vị $\mathrm{mg^{1/2}\,mm^{3/2}\,s^{-1}}$. Dòng điện $I_\mathrm{m} = \sqrt{(F/L)\,d/2}$ là căn bậc hai của một lực, $\mathrm{mg^{1/2}\,mm^{1/2}\,s^{-1}}$, nên $q_\mathrm{m} = I_\mathrm{m}t$ có đơn vị $\mathrm{mg^{1/2}\,mm^{1/2}}$. Tỉ số của chúng có đơn vị $\mathrm{mm/s}$: đó là một tốc độ.
:::

Vậy hãy đo một điện tích hai lần, một lần bằng lực lên các điện tích đứng yên và một lần bằng lực lên các dòng điện. Tỉ số của hai con số là tốc độ $1/\sqrt{\mu_0\varepsilon_0}$. Trong thí nghiệm không có gì chuyển động với tốc độ này, và ánh sáng không góp gì vào kết quả.

## Phép đo năm 1856

::: experiment xp:mxw-weber-kohlrausch (Weber và Kohlrausch đo tỉ số của các đơn vị)
[Weber và Kohlrausch]{.idx key="thí nghiệm Weber-Kohlrausch"} tích điện cho một [bình Leyden]{.idx} nhỏ rồi chạm núm của nó vào một quả cầu lớn, đường kính khoảng 13 inch, bọc giấy thiếc (@fig:mxw-wk-apparatus). Quả cầu nhận một phần điện tích đã biết. Sau đó họ cho điện tích còn lại trong bình chạy xuống đất qua cuộn dây 5635 vòng của một điện kế, qua hai ống nước dài làm chậm sự phóng điện. Dòng điện chỉ kéo dài một thời gian ngắn so với một lần đung đưa của kim nam châm, nên kim như bị hích một cái. Độ lệch đầu tiên $\varphi$ của kim, đọc bằng gương và thước, cho biết điện tích đã đi qua. Cùng lúc đó, họ chạm quả cầu lớn vào quả cầu cố định của một [cân xoắn]{.idx} lớn. Lực giữa quả cầu này và một quả cầu di động cho điện tích theo đơn vị tĩnh điện, và từ đó cho điện tích $E$ đã đi qua cuộn dây. Từ các hằng số của điện kế, họ tìm được thời gian $\tau = A\varphi$, với $A = \qty{0.020915}{s}$, mà một dòng điện một đơn vị từ phải chạy qua cuộn dây để cho cùng cú hích đó. Vậy $E/\tau$ là số đơn vị tĩnh điện của điện tích trong một đơn vị từ [@weber1856; @assis2003]. [Assis]{.idx key="Assis, Andre Koch Torres"} cho một bản dịch tiếng Anh của bài báo.
:::

::: figure fig:mxw-wk-apparatus {fig=e1-12-wk-apparatus width=1}
Phép đo của Weber và Kohlrausch, vẽ dưới dạng sơ đồ và không theo tỉ lệ. (a) Một bình Leyden đã tích điện chia điện tích với một quả cầu lớn. Rồi quả cầu chia điện tích với quả cầu cố định của một cân xoắn, nơi lực lên một quả cầu di động đo điện tích đó. (b) Điện tích còn lại trong bình chạy xuống đất qua các ống nước và một cuộn dây nhiều vòng. Kim trong cuộn dây nhận một cú hích, và độ lệch đầu tiên $\varphi$ của nó được đọc bằng gương và thước.
:::

Năm lần đo nằm trong bộ dữ liệu `weber-kohlrausch1856`. Điện tích $E$ tính theo đơn vị tĩnh điện của hệ milimét, miligam và giây, và $E/\tau$ tính bằng milimét trên giây; cột cuối cho nó bằng mét trên giây.

| Lần đo | $E$ ($10^6$ đơn vị) | $\varphi$ (mrad) | $\tau$ ($10^{-4}$ s) | $E/\tau$ ($10^8$ m/s) |
| --- | --- | --- | --- | --- |
| 1 | 36,06 | 5,709 | 1,194 | 3,020 |
| 2 | 41,94 | 6,214 | 1,300 | 3,226 |
| 3 | 49,70 | 7,495 | 1,568 | 3,170 |
| 4 | 44,35 | 7,076 | 1,480 | 2,997 |
| 5 | 49,66 | 7,596 | 1,589 | 3,125 |

::: example ex:mxw-wk-speed (Tốc độ từ các lần đo năm 1856)
Tìm tốc độ từ lần đo 1, rồi giá trị trung bình của năm lần đo cùng độ bất định của nó, và so sánh với [tốc độ ánh sáng]{.idx sub="và tỉ số các đơn vị"}.

*Lần đo 1.* $\tau = A\varphi = \qty{0.020915}{s} \times 0{,}0057087 = \qty{1.194e-4}{s}$. Khi đó $E/\tau = 36{,}06 \times 10^6\ \text{đơn vị}/\qty{1.194e-4}{s} = 3{,}020 \times 10^{11}$ đơn vị trên giây, tức là $3{,}020 \times 10^{11}\ \mathrm{mm/s} = \qty{3.020e8}{m/s}$ theo @eq:mxw-units-ratio.

*Giá trị trung bình.* Năm giá trị trong bảng có trung bình $\qty{3.108e8}{m/s}$ và độ lệch chuẩn $\qty{0.098e8}{m/s}$. Sai số chuẩn của giá trị trung bình là $0{,}098/\sqrt5 = 0{,}044$, theo đơn vị $10^8$ m/s, nên
$$ \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \qty{3.108(44)e8}{m/s} . $$
*So sánh.* Giá trị ngày nay là $\const[4]{c}$. Giá trị trung bình năm 1856 cao hơn 3,7 phần trăm, khoảng 2,5 sai số chuẩn. Vậy các lần đo có chung một sai số mà độ phân tán của chúng không cho thấy. Sai số đó có thể nằm trong hằng số $A$ của điện kế hoặc trong điện tích trên các quả cầu của cân xoắn. Dù vậy, con số này chỉ cách tốc độ ánh sáng vài phần trăm, có được từ một cái bình, một quả cầu và một cuộn dây (@fig:mxw-wk-runs).
:::

::: figure fig:mxw-wk-runs {fig=e1-12-wk-runs width=0.8}
Năm lần đo của Weber và Kohlrausch: $E/\tau$ của mỗi lần đo, và giá trị trung bình của chúng cùng sai số chuẩn. Đường nằm ngang là tốc độ ánh sáng ngày nay. Các lần đo phân tán khoảng 3 phần trăm, và giá trị trung bình nằm trên đường đó một khoảng lớn hơn thanh sai số của nó.
:::

Weber và Kohlrausch công bố $E/(2\tau)$, một nửa con số của chúng ta, với trung bình $155\,370 \times 10^6$ mm/s. Trong hình dung của họ về dòng điện, điện dương chạy theo một chiều và một lượng điện âm bằng thế chạy theo chiều kia. Vì vậy chỉ một nửa điện tích mà một dòng điện đơn vị dời đi là dương. Ngày nay ta biết rằng trong kim loại chỉ có electron chuyển động, và toàn bộ điện tích đều được tính. Maxwell dùng tỉ số đầy đủ, $310\,740\,000$ m/s. Nó khác giá trị trung bình của chúng ta ở chữ số cuối, vì Weber và Kohlrausch làm tròn từng giá trị trước khi lấy trung bình.

## Bước đi của Maxwell

Năm 1861, Maxwell thấy rằng sóng trong mô hình trường của ông sẽ chuyển động với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, theo cách viết hiện đại. Ông nhận ra tỉ số của Weber và Kohlrausch gần với tốc độ ánh sáng. Trong bài báo năm 1865, ông đặt các con số cạnh nhau [@maxwell1865]:

| Phép đo | Tốc độ (m/s) |
| --- | --- |
| Ánh sáng, Fizeau, 1849 | 314 858 000 |
| Ánh sáng, từ quang sai của ánh sáng sao | 308 000 000 |
| Ánh sáng, Foucault, 1862 | 298 000 000 |
| Tỉ số của các đơn vị, Weber và Kohlrausch, 1856 | 310 740 000 |

Ông viết về phép đo điện: "Ánh sáng chỉ được dùng trong thí nghiệm để nhìn các dụng cụ." Hai loại phép đo phù hợp với nhau không kém gì các phép đo ánh sáng phù hợp với nhau (@fig:mxw-maxwell-1865). Maxwell rút ra kết luận: "ánh sáng là một nhiễu loạn điện từ lan truyền qua trường theo các định luật điện từ." Chương 13 trình bày điều này một cách chính xác.

::: figure fig:mxw-maxwell-1865 {fig=e1-12-maxwell-1865 width=0.8}
Bảng trong bài báo năm 1865 của Maxwell, vẽ thành đồ thị. Ba phép đo ánh sáng trải rộng khoảng 6 phần trăm, và tỉ số các đơn vị của Weber và Kohlrausch nằm giữa chúng. Bảng không cho độ bất định; thanh sai số trên tỉ số là sai số chuẩn của năm lần đo (@fig:mxw-wk-runs). Đường nét đứt là giá trị chính xác ngày nay của $c$.
:::

Sau Maxwell, người ta tiếp tục làm cả hai loại phép đo, như @fig:mxw-c-history cho thấy. Người ta đo thời gian ánh sáng đi hết một quãng đường đã biết, bằng một bánh xe răng cưa rồi bằng các gương quay [@fizeau1849; @foucault1862; @michelson1880; @michelson1935]. Tỉ số của các đơn vị được đo bằng các tụ điện có điện dung tính được từ hình dạng của chúng [@rosa1907]. Sau năm 1945, các phương pháp vi sóng thay thế [@essen1950; @froome1958]. Năm 1972, tần số và bước sóng của một tia laser được đo riêng, cho $c$ với độ chính xác bốn phần tỉ [@evenson1972]. Khi đó giá trị tốt nhất bị giới hạn bởi chính [mét]{.idx key="mét!định nghĩa của"}. Vì vậy năm 1983 mét được định nghĩa từ giây và tốc độ ánh sáng, và $c = \const{c}$ trở thành chính xác [@cgpm1983].

::: figure fig:mxw-c-history {fig=e1-12-c-history width=1}
Các phép đo tốc độ ánh sáng và tỉ số của các đơn vị từ 1849 đến 1983, trên trục logarit của độ bất định tương đối. Các chấm đặc cho độ bất định mà tác giả công bố; Fizeau không công bố. Các vòng tròn rỗng cho mỗi giá trị cách giá trị chính xác ngày nay bao xa. Chỗ vòng tròn nằm trên chấm, độ bất định đã công bố là quá nhỏ. Trước khoảng năm 1940, các độ bất định đã công bố là sai số lớn nhất hoặc độ lệch trung bình, không phải sai số chuẩn.
:::

Hãy nhìn các vòng tròn rỗng trong @fig:mxw-c-history. Cho đến năm 1950, phần lớn chúng nằm trên chấm của mình: các giá trị lệch khỏi giá trị đúng nhiều hơn tác giả nghĩ. Giá trị của [Rosa]{.idx key="Rosa, E. B."} và [Dorsey]{.idx key="Dorsey, N. E."} thấp chủ yếu vì ôm quốc tế năm 1907, mà phép đo của họ dùng, về sau được thấy là lệch khoảng 0,05 phần trăm. Thanh sai số của họ không tính sai số này. Weber và Kohlrausch không công bố độ bất định, nên chấm của họ là sai số chuẩn của năm lần đo. Sai số chung của mọi lần đo không lộ ra trong độ phân tán, nên nó là sai số khó tìm nhất, vào năm 1856 cũng như ngày nay.

::: check chk:mxw-wk
1. Trong lần đo 3, $\varphi = 0{,}0074952$. Tìm $\tau$ và $E/\tau$ theo m/s.
2. Vì sao sự phóng điện phải kéo dài một thời gian ngắn so với dao động của kim?
3. Từ năm 1983, $c$ có giá trị chính xác. Một lần lặp lại tốt hơn thí nghiệm năm 1856 có còn kiểm tra được gì không?
:::
