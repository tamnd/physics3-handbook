---
title: Rãnh ghi là cách tử
source: content/E3-optics/12-gratings/03-grt-cd-dvd.md
source_hash: "c80263b8"
translator: agent
reviewed_by: ""
---

Nghiêng một đĩa CD dưới ngọn đèn, bạn thấy các dải màu chạy ngang mặt đĩa. Đĩa CD ép sẵn không chứa chất nhuộm nào có thể tạo ra các màu đó, và màu thay đổi khi xoay đĩa. Dữ liệu của đĩa nằm dọc theo một rãnh ghi xoắn ốc. Các vòng xoắn lặp lại ngang qua đĩa như các vạch của cách tử. Mục này coi đĩa CD và đĩa DVD là các cách tử phản xạ. Mục đo bước rãnh của chúng bằng bút laser và một tấm bìa, rồi giải thích màu sắc của chúng.

## Rãnh ghi của đĩa

Đĩa CD lưu dữ liệu dưới dạng các hố ngắn ép vào nhựa, dọc theo một đường xoắn ốc chạy từ tâm ra ngoài. Lớp nhựa được phủ kim loại, và một chùm laser đọc các hố xuyên qua lớp nhựa. Các vòng xoắn cách nhau \qty{1.6}{\micro m}, sai lệch không quá \qty{0.1}{\micro m} [@ecma130]. Trên đĩa DVD, các vòng cách nhau $\qty{0.74}{\micro m} \pm \qty{0.03}{\micro m}$ [@ecma267], còn trên đĩa Blu-ray thì khoảng \qty{0.32}{\micro m}. Đĩa CD được đọc bằng ánh sáng hồng ngoại gần \qty{780}{nm}, đĩa DVD bằng ánh sáng đỏ gần \qty{650}{nm}. Đĩa Blu-ray được đọc bằng ánh sáng tím gần \qty{405}{nm}. Vết sáng càng nhỏ thì các rãnh ghi càng xếp được sát nhau (@fig:grt-tracks).

::: figure fig:grt-tracks {fig=e3-12-tracks width=1}
Rãnh ghi của ba loại đĩa, vẽ cùng tỉ lệ theo bước rãnh chuẩn của chúng. (a) Đĩa CD, \qty{1.6}{\micro m}. (b) Đĩa DVD, \qty{0.74}{\micro m}. (c) Đĩa Blu-ray, \qty{0.32}{\micro m}. Các hố dọc theo mỗi rãnh ghi mang dữ liệu. Các vòng tròn cho thấy kích thước của vết sáng đọc mỗi đĩa.
:::

Các hố dọc theo một rãnh ghi dài ngắn khác nhau. Nhưng chính các rãnh ghi thì lặp lại ngang qua đĩa với chu kì $d$. Trên một mảnh nhỏ, các vòng tròn gần như thẳng. Nên một mảnh đĩa là một cách tử phản xạ có các vạch chạy dọc theo rãnh ghi. Đĩa CD có $1/\qty{1.6}{\micro m} = 625$ vạch trên milimét, còn đĩa DVD có 1351. Các bậc trải ra theo hướng ngang qua các rãnh ghi, tức là dọc theo một bán kính của đĩa.

Lớp dữ liệu nằm bên trong lớp nhựa, cách mặt đĩa CD khoảng \qty{1.2}{mm} và cách mặt đĩa DVD \qty{0.6}{mm}. Lớp nhựa có làm lệch các bậc không? Nó làm lệch mỗi bậc khi ở bên trong, nhưng trên đường ra lại bẻ bậc đó trở về. Mặt phẳng của lớp nhựa không làm thay đổi thành phần của vectơ sóng dọc theo bề mặt. Nên theo @sec:grt-equation, các bậc ra khỏi đĩa ở các góc của @eq:grt-equation trong không khí, với bước sóng trong không khí. Lớp nhựa chỉ dịch mỗi chùm sang ngang, chưa tới một milimét.

## Đo bước rãnh bằng bút laser

Góc của các bậc cho biết bước rãnh $d$ khi đã biết bước sóng. Bút laser cho một bước sóng, còn một tấm bìa hứng các bậc (@fig:grt-disc-laser). Đục một lỗ nhỏ gần giữa một tấm bìa A4, kích thước \qty{210}{mm} nhân \qty{297}{mm}. Chiếu bút laser qua lỗ, vuông góc lên mặt sáng bóng của đĩa. Chỉ dùng bút laser loại 2, công suất dưới \qty{1}{mW}. Đừng dùng bút laser xanh lục rẻ tiền không có kính lọc hồng ngoại, vì nó có thể lọt ra ánh sáng không nhìn thấy ở \qty{1064}{nm}. Giữ đĩa song song với tấm bìa ở khoảng cách $L$. Xoay tấm bìa cho cạnh dài nằm dọc theo một bán kính của đĩa. Hai bậc một quay về tấm bìa thành hai chấm sáng, mỗi chấm một bên lỗ, cách nhau $2X$.

::: figure fig:grt-disc-laser {fig=e3-12-disc-laser width=1}
Đo bước rãnh của đĩa DVD, nhìn từ bên cạnh, đúng tỉ lệ. Một bút laser đỏ chiếu qua lỗ trên tấm bìa A4 lên đĩa, cách bìa \qty{75}{mm}. Các bậc 1 và $-1$ ra ở góc $61{,}3^\circ$ và quay về tấm bìa thành hai chấm cách nhau \qty{274}{mm}, gần hai đầu bìa. Bậc 0 quay lại lỗ.
:::

Ánh sáng tới vuông góc, nên @eq:grt-equation cho $d\sin\theta_1 = \lambda$. Mỗi chấm nằm ở $\tan\theta_1 = X/L$, nên $\sin\theta_1 = X/\sqrt{X^2 + L^2}$. Khi đó
$$ d = \frac{\lambda\sqrt{X^2 + L^2}}{X} . $$ {#eq:grt-pitch}
Đọc cả hai chấm rồi lấy một nửa khoảng cách giữa chúng thì kết quả ít nhạy hơn với độ nghiêng nhỏ của đĩa. Giữ mắt ở phía trên mặt phẳng của các chùm tia. Chỉ nhìn các chấm trên tấm bìa, không bao giờ nhìn vào bút laser hay dọc theo một chùm tia ra khỏi đĩa.

Cần biết $X$ và $L$ chính xác tới đâu? Lấy logarit của $\sin\theta_1 = X/\sqrt{X^2 + L^2}$ rồi lấy vi phân. Với các thay đổi nhỏ, ta được
$$ \frac{\delta d}{d} = \frac{\delta\lambda}{\lambda} + \cos^2\theta_1\left(\frac{\delta L}{L} - \frac{\delta X}{X}\right) . $$ {#eq:grt-pitch-error}
Ở góc lớn, $\cos^2\theta_1$ nhỏ. Nên sai số của thước ít ảnh hưởng, còn sai số của bước sóng ảnh hưởng trọn vẹn.

::: example ex:grt-dvd-pitch (Bước rãnh của đĩa DVD)
Một bút laser đỏ ghi nhãn \qty{650}{nm} chiếu qua tấm bìa lên một đĩa DVD ở $L = \qty{75}{mm}$, đọc chính xác tới \qty{1}{mm}. Hai chấm bậc một cách nhau \qty{274}{mm}, và mỗi chấm được đọc chính xác tới \qty{1}{mm}. Bước sóng của bút có thể lệch khỏi nhãn tới \qty{10}{nm}. Tìm bước rãnh và độ bất định của nó, rồi so sánh với tiêu chuẩn.

*Ước lượng.* Các chấm cách lỗ gần gấp đôi khoảng cách từ bìa tới đĩa. Nên $\tan\theta_1 \approx 2$, $\theta_1 \approx 60^\circ$, và $d \approx \lambda/\sin 60^\circ \approx \qty{750}{nm}$.

*Lời giải.* Nửa khoảng cách giữa hai chấm là $X = \qty{137}{mm}$. Mỗi chấm đọc tới \qty{1}{mm}, nên $X$ chính xác tới khoảng \qty{0.7}{mm}. Lấy \qty{1}{mm} để tính cả kích thước của lỗ. Khi đó $\sqrt{X^2 + L^2} = \qty{156.2}{mm}$, $\sin\theta_1 = 0{,}8772$ và $\theta_1 = 61{,}30^\circ$. Theo @eq:grt-pitch,
$$ d = \frac{\qty{650}{nm}}{0.8772} = \qty{741}{nm} . $$
Về độ bất định, $\cos^2\theta_1 = 0{,}231$. Theo @eq:grt-pitch-error, ba nguồn sai số cho
$$ \frac{\qty{10}{nm}}{\qty{650}{nm}} = 1.54\,\% , \qquad 0.231 \times \frac{\qty{1}{mm}}{\qty{75}{mm}} = 0.31\,\% , \qquad 0.231 \times \frac{\qty{1}{mm}}{\qty{137}{mm}} = 0.17\,\% . $$
Chúng độc lập với nhau, nên cộng theo căn bậc hai của tổng bình phương được 1,58 phần trăm, và $d = \qty{741}{nm} \pm \qty{12}{nm}$.

*Kiểm tra.* Tiêu chuẩn cho $\qty{740}{nm} \pm \qty{30}{nm}$ [@ecma267], và kết quả phù hợp với tiêu chuẩn. Độ bất định gần như hoàn toàn đến từ bước sóng của bút laser.
:::

Bút laser lục tốt hơn cho phép đo này. Ánh sáng của nó đến từ một tinh thể nhân đôi tần số của một laser hồng ngoại \qty{1064}{nm}. Nên bước sóng của nó là \qty{532}{nm}, và không bị trôi như bước sóng của laser điốt đỏ. Trên đĩa DVD, các chấm bậc một của nó ra ở $46{,}0^\circ$, và với $L = \qty{75}{mm}$ chúng cách nhau \qty{155}{mm}. Đĩa CD trong ánh sáng đỏ cho hai bậc ở mỗi bên. Các chấm bậc một cách nhau \qty{67}{mm} và các chấm bậc hai cách nhau \qty{209}{mm}, đều nằm trên tấm bìa. Bậc ba cần $\sin\theta = 1{,}22$, nên không tồn tại.

## Màu sắc của đĩa

Giờ chiếu sáng đĩa bằng một ngọn đèn trắng. Mỗi bậc gửi mỗi bước sóng theo một hướng riêng, nên theo mỗi hướng mắt thấy một màu từ mỗi bậc. Cho đèn đặt thẳng phía trên đĩa, để $\theta_\mathrm{i} = 0$, và cho mắt nhìn dưới góc $\theta$ so với pháp tuyến. Theo @eq:grt-equation, ở mỗi bậc $m$ mắt thấy bước sóng
$$ \lambda = \frac{d\sin\theta}{m} $$
và màu mắt thấy là hỗn hợp của các bước sóng này.

Đĩa CD có $d = \qty{1.6}{\micro m}$. Bậc một trải các màu từ \qty{400}{nm} tới \qty{700}{nm} trên các góc từ $14{,}5^\circ$ tới $25{,}9^\circ$. Bậc hai trải chúng từ $30{,}0^\circ$ tới $61{,}0^\circ$. Bậc ba bắt đầu ở $48{,}6^\circ$ và tới \qty{533}{nm} ở góc sát mặt đĩa. Giữa $48{,}6^\circ$ và $61{,}0^\circ$, mắt thấy màu đỏ hoặc cam của bậc hai cùng với màu tím hoặc lam của bậc ba. Nên màu ở đó trông nhợt nhạt. Đĩa DVD, với $d = \qty{0.74}{\micro m}$, chỉ có bậc một của ánh sáng nhìn thấy, từ $32{,}7^\circ$ tới $71{,}1^\circ$. Bậc hai cần $\lambda \le d/2 = \qty{370}{nm}$, nằm trong vùng tử ngoại. Nên khi nghiêng, đĩa CD cho thấy nhiều dải màu, còn đĩa DVD cho thấy một dải màu rộng ở góc lớn (@fig:grt-disc-colours).

::: figure fig:grt-disc-colours {fig=e3-12-disc-colours width=1}
Bước sóng tới mắt dưới góc $\theta$ so với pháp tuyến, với đèn trắng đặt thẳng phía trên đĩa. (a) Đĩa CD, với các bậc 1, 2 và 3. Bậc hai và bậc ba chồng nhau ở các góc trên $48{,}6^\circ$. (b) Đĩa DVD, chỉ có bậc một. Các dải phía trên các trục cho thấy màu nhìn thấy theo mỗi hướng.
:::

Vậy màu sắc của đĩa là các bậc của rãnh ghi, được sắp xếp theo @eq:grt-equation. Chất nhuộm của đĩa ghi được cho đĩa một sắc màu cố định, như lam hay vàng kim, giữ nguyên ở mọi góc. Cầu vồng phủ trên sắc màu đó dịch chuyển khi đĩa nghiêng, điều mà chất nhuộm không làm được.

::: check chk:grt-cd-dvd
1. Một đĩa CD được chiếu vuông góc bằng bút laser lục \qty{532}{nm}. Tìm góc của mọi bậc.
2. Vì sao lớp nhựa phủ trên lớp dữ liệu không làm thay đổi góc của các bậc ra khỏi đĩa?
3. Trong @ex:grt-dvd-pitch, giờ tấm bìa đặt cách đĩa DVD \qty{80}{mm}. Hai chấm bậc một giờ cách nhau bao xa?
4. Một ngọn đèn đặt thẳng phía trên một đĩa DVD. Dưới góc nào so với pháp tuyến thì mắt thấy ánh sáng lục \qty{530}{nm}?
:::
