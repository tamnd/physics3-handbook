---
title: "Phép đo $h/e$ của Millikan"
source: content/Q1-modern-physics/04-photoelectric-effect/04-pho-millikan.md
source_hash: "98294ee0"
translator: agent
reviewed_by: ""
---

Đường thẳng của Einstein là một tiên đoán, và người kiểm tra nó cẩn thận nhất lại chờ nó sai. Robert Millikan ở Đại học Chicago nghiên cứu hiện tượng quang điện trong mười năm. Ông không tin rằng ánh sáng gồm các lượng tử. Năm 1916 ông công bố đường thẳng cho natri, đo tại sáu vạch của thuỷ ngân, và hệ số góc của nó cho hằng số Planck với sai khác không quá một phần trăm [@millikan1916]. Ở đây ta đọc bảng số liệu của ông và tìm các hiệu điện thế hãm bằng một phương pháp mà bạn có thể làm lại. Sau đó ta làm khớp đường thẳng bằng bình phương tối thiểu và cho $h$ cùng độ bất định. Số liệu ở trong `data/Q1/millikan1916/`.

## Thiết bị

Ống của Millikan là thiết bị của @fig:pho-opening. Các kim loại kiềm có công thoát nhỏ nhất, nên chúng phát ra electron trong ánh sáng nhìn thấy. Nhưng trong không khí, chỉ vài giây là một lớp oxit đã phủ lên chúng. Vì vậy Millikan cắt một bề mặt mới bằng con dao bên trong chân không. Khi bơm chạy, áp suất vào khoảng $10^{-7}$ milimét thuỷ ngân. Ông lấy các số đọc của bảng chính từ một đến bảy giờ sau một lần cắt. Khi đó bơm đã tắt, và áp suất là một hoặc hai phần trăm milimét. Ánh sáng của một vạch từ đèn hồ quang thuỷ ngân bằng thạch anh, được máy đơn sắc chọn ra, chiếu vào natri mới cắt. Các electron đi tới một lồng bằng lưới đồng đã bị oxi hoá. Tĩnh điện kế đo điện tích tới lồng trong 30 giây, dưới dạng độ lệch tính bằng milimét.

Gần điểm kết thúc của dòng điện, chỉ có ít electron tới được lồng. Millikan dùng các độ lệch từ 3 đến 80 milimét, trong khi toàn bộ dòng điện của cùng ánh sáng đó cho 3000 đến 31000 milimét. Vậy các số đọc của ông nằm trong vài phần trăm cuối của dòng điện, nơi @eq:pho-retarding nói rằng dòng điện gặp trục mà không có góc gãy. Ánh sáng có bước sóng ngắn hơn, bị tán xạ trong máy đơn sắc, thêm vào các electron quá nhanh, và chúng làm dịch điểm kết thúc của dòng điện. Vì vậy Millikan đặt các kính lọc vào ánh sáng để kiểm tra từng vạch về sai số này.

## Hiệu điện thế tiếp xúc

Natri và lưới đồng là hai kim loại khác nhau, được nối với nhau qua điện thế kế. Điều này quan trọng, vì hai kim loại tiếp xúc nhau không giữ cùng một điện thế. Electron chảy từ kim loại có công thoát nhỏ hơn sang kim loại kia, cho tới khi mặt trên của hai biển ở cùng một mức. Sau đó, không gian ngay bên ngoài natri có điện thế cao hơn không gian ngay bên ngoài đồng một lượng

$$
V_\mathrm{c} = \frac{\phi_\mathrm{C} - \phi_\mathrm{E}}{e},
$$ {#eq:pho-contact}

trong đó $\phi_\mathrm{E}$ là công thoát của cực phát, ở đây là natri, và $\phi_\mathrm{C}$ là công thoát của cực thu, ở đây là đồng. Đây là **hiệu điện thế tiếp xúc**. Một electron rời natri phải leo qua $V_\mathrm{c}$ trước khi nó tới đồng, @fig:pho-contact.

::: figure fig:pho-contact {fig=q1-04-contact width=1}
Các năng lượng của một tế bào quang điện có hai kim loại khác nhau, một hình phác không theo tỉ lệ. Nguồn giữ cực phát ở điện thế $P$ so với cực thu, điều này hạ mặt trên của biển của cực phát xuống $eP$. Electron nhanh nhất tới cực thu với tốc độ bằng không khi $h\nu = \phi_\mathrm{C} + eP$: công thoát của cực phát không còn xuất hiện.
:::

Cho điện thế kế giữ cực phát ở điện thế $P$ so với cực thu. Khi đó electron ở mặt trên của biển của cực phát có năng lượng $-eP$, tính từ mặt trên của biển của cực thu. Photon nâng nó lên $h\nu$. Nó chỉ tới được cực thu nếu khi đó nó nằm trên năng lượng bên ngoài cực thu. Năng lượng này cao hơn mặt trên của biển của cực thu một lượng $\phi_\mathrm{C}$. Vậy dòng điện ngừng tại

$$
P_\mathrm{s} = \frac{h\nu - \phi_\mathrm{C}}{e} = \frac{h\nu - \phi_\mathrm{E}}{e} - V_\mathrm{c}.
$$ {#eq:pho-millikan-line}

Số đọc $P_\mathrm{s}$ là một đường thẳng theo $\nu$ với hệ số góc $h/e$, như @thm:pho-line nói. Hiệu điện thế tiếp xúc dịch đường thẳng đi $V_\mathrm{c}$, nhưng nó không thay đổi hệ số góc. Công thoát trong đường thẳng là công thoát của cực thu. Để có công thoát của cực phát, bạn phải cộng thêm $V_\mathrm{c}$, được đo riêng.

Millikan đo $V_\mathrm{c}$ bằng tấm trong thiết bị của ông. Trước một lần cắt nó là $\qty{2.819}{V}$, lần cắt làm nó giảm xuống $\qty{2.30}{V}$, và trong nửa giờ nó tăng lên $\qty{2.520}{V}$. Sau đó nó giữ trong khoảng $\qty{0.01}{V}$ quanh $\qty{2.51}{V}$ trong chín giờ, thời gian ghi bảng số liệu. Natri có công thoát nhỏ hơn, nên hiệu điện thế tiếp xúc hãm các electron. Để tới được điểm kết thúc của dòng điện với năm trong sáu vạch, ông phải làm cho natri âm, điều này giúp các electron.

## Bảng số liệu

Bảng I của bài báo cho các số đọc với các vạch 5461, 4339, 4047, 3650, 3126 và 2535, được gọi tên theo bước sóng tính bằng ångström. Với năm vạch đầu, các số vôn được in là các số vôn âm: điện thế $P$ của natri là giá trị được in với một dấu trừ. Với vạch 2535, các số đọc có dấu riêng. Một giá trị bị in sai: số đọc đầu tiên của vạch 4339 được in là $\qty{1.581}{V}$. Nhưng bốn số đọc của cột giảm dần theo các bước $\qty{0.052}{V}$, và độ lệch giảm từ 44 xuống 20 giữa hai số đọc đầu. Vậy giá trị đó phải là $\qty{1.681}{V}$, và bộ số liệu giữ cả hai giá trị.

Độ lệch $D$ tỉ lệ với dòng điện. Gần điểm kết thúc, với $x = 1 - \varepsilon$, @eq:pho-retarding cho

$$
\frac{I}{I_\mathrm{s}} = \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{6} + \dots
$$ {#eq:pho-end}

nên dòng điện tăng theo bình phương của khoảng cách tới điểm kết thúc. Khi đó $\sqrt{D}$ là một đường thẳng theo $P$, cắt trục tại $P_\mathrm{s}$. Mô hình của @der:pho-retarding không phải là ống của Millikan, nhưng mọi điểm kết thúc trơn của dòng điện bắt đầu bằng một bình phương đều cho cùng quy tắc đó. Tại các độ lệch lớn nhất của Millikan, dòng điện bằng 2,7 phần trăm toàn bộ dòng điện, nên $\varepsilon$ nhiều nhất là 0,23. Khi đó số hạng $\varepsilon^3/6$ thay đổi dòng điện nhiều nhất 8 phần trăm, và nó thay đổi $P_\mathrm{s}$ ít hơn nhiều. @fig:pho-millikan-curves cho $\sqrt{D}$ theo $P$ với sáu vạch, cùng các đường thẳng được làm khớp bằng bình phương tối thiểu.

::: figure fig:pho-millikan-curves {fig=q1-04-millikan-curves width=1}
Các số đọc trong Bảng I của Millikan với natri, căn bậc hai của độ lệch theo điện thế của natri (các chấm) [@millikan1916]. Đây là các phép đo năm 1916, với lỗi in của vạch 4339 đã được sửa. Các đường thẳng là các phép khớp bình phương tối thiểu; mỗi đường gặp trục tại số đọc hãm $P_\mathrm{s}$ của vạch thuỷ ngân của nó (các vòng tròn).
:::

Các điểm cắt trục là $\qty{-2.029}{V}$, $\qty{-1.462}{V}$, $\qty{-1.294}{V}$, $\qty{-0.887}{V}$, $\qty{-0.332}{V}$ và $\qty{+0.595}{V}$. Các tần số suy ra từ $\nu = c/\lambda$ với các bước sóng trong không khí mà Millikan cho: 5,4900; 6,9086; 7,4081; 8,2130; 9,5918 và $11{,}8275 \times 10^{14}\ \mathrm{Hz}$. Bước sóng trong không khí ngắn hơn trong chân không 0,03 phần trăm. Điều này thay đổi mọi tần số theo cùng một thừa số và thay đổi hệ số góc 0,03 phần trăm, nhỏ hơn rất nhiều so với độ bất định. Millikan không lấy căn bậc hai. Ông vẽ các đường cong bằng tay và đọc chỗ chúng gặp trục. Ông cho hai phần trăm vôn là sai số lớn nhất của mình.

::: example ex:pho-millikan-two (Hệ số góc từ hai vạch)
Tìm $h/e$ và $h$ chỉ từ các vạch 5461 và 3126.

Hai điểm là $(5{,}4900 \times 10^{14}\ \mathrm{Hz},\ \qty{-2.0293}{V})$ và $(9{,}5918 \times 10^{14}\ \mathrm{Hz},\ \qty{-0.3321}{V})$. Hệ số góc là

$$
\frac{h}{e} = \frac{-0.3321 - (-2.0293)}{(9.5918 - 5.4900) \times 10^{14}}\ \mathrm{V/Hz} = \frac{1.6972}{4.1018 \times 10^{14}}\ \mathrm{V/Hz} = \qty{4.1376e-15}{V.s}.
$$

Với $e = \const{e}$, $h = \qty{6.629e-34}{J.s}$, lớn hơn giá trị chính xác 0,05 phần trăm. Nhưng sự phù hợp này tốt hơn mức mà số liệu cho phép. Một sai số $\qty{0.02}{V}$ ở mỗi điểm cắt trục, theo hai hướng ngược nhau, thay đổi hệ số góc một lượng $0{,}04/4{,}1018 \times 10^{-14} = 0{,}98 \times 10^{-16}$, tức là 2,4 phần trăm. Hai điểm cho một đường thẳng, nhưng không cho phép kiểm tra đường thẳng đó và không cho độ bất định từ số liệu.
:::

## Phép khớp

Với sáu điểm, đường thẳng bình phương tối thiểu kiểm tra đường thẳng và cho độ bất định của hệ số góc (math3:P2, Chương 10). Đặt $y_i = P_{\mathrm{s},i}$ và $x_i = \nu_i$. Đường thẳng $y = a + bx$ làm cho tổng bình phương các phần dư nhỏ nhất có

$$
b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b\bar{x},
$$ {#eq:pho-lsq}

và với các phần dư $r_i = y_i - a - bx_i$ và $s^2 = \sum r_i^2/(n - 2)$, các sai số chuẩn là

$$
\sigma_b = \frac{s}{\sqrt{\sum (x_i - \bar{x})^2}}, \qquad \sigma_a = s\sqrt{\frac{1}{n} + \frac{\bar{x}^2}{\sum (x_i - \bar{x})^2}}, \qquad \mathrm{cov}(a, b) = -\frac{\bar{x}\,s^2}{\sum (x_i - \bar{x})^2}.
$$ {#eq:pho-lsq-errors}

Các công thức này đúng khi các sai số chỉ ở $y$, độc lập, và có cùng độ lớn với mọi điểm. Sai số của các tần số nhỏ hơn rất nhiều so với sai số của các điểm cắt trục, nên điều kiện thứ nhất đúng ở đây.

::: experiment xp:pho-millikan (Đường thẳng của Millikan với natri, 1916)
Sáu điểm cắt trục của @fig:pho-millikan-curves, từ các số đọc của Millikan [@millikan1916], theo tần số cho, theo @eq:pho-lsq và @eq:pho-lsq-errors,

$$
b = (4.171 \pm 0.057) \times 10^{-15}\ \mathrm{V/Hz}, \qquad a = (-4.339 \pm 0.048)\ \mathrm{V},
$$

với $s = \qty{0.028}{V}$. Các phần dư là $+0{,}019$, $-0{,}005$, $-0{,}045$, $+0{,}026$, $+0{,}006$ và $+0{,}000$ vôn, không có quy luật nào, @fig:pho-millikan-fit. Trong cả khoảng $\qty{2.6}{V}$, từ $\qty{-2.03}{V}$ đến $\qty{+0.60}{V}$, các điểm nằm cách một đường thẳng chỉ vài phần trăm vôn. Đó đúng là điều phương trình Einstein tiên đoán. Vạch 2535, vạch mà Millikan tin ít nhất, có phần dư 0,000; riêng năm vạch kia cho $b = (4{,}170 \pm 0{,}107) \times 10^{-15}\ \mathrm{V/Hz}$.
:::

::: figure fig:pho-millikan-fit {fig=q1-04-millikan-fit width=1}
Natri của Millikan: các số đọc hãm của sáu vạch thuỷ ngân theo tần số (các chấm), từ các phép đo năm 1916, và đường thẳng bình phương tối thiểu [@millikan1916]. Bên dưới: các phần dư, tính bằng vôn. Dải tô đậm cho một sai số chuẩn của đường thẳng khớp, dải này hẹp nhất tại tần số trung bình.
:::

Hệ số góc là $h/e$. Với giá trị chính xác $e = \const{e}$,

$$
h = eb = (6.683 \pm 0.091) \times 10^{-34}\ \mathrm{J\,s}.
$$

Giá trị chính xác là $h = \const{h}$. Phép khớp cao hơn 0,86 phần trăm, tức là 0,63 sai số chuẩn: số liệu phù hợp với giá trị chính xác. Năm 1916 $e$ chưa có giá trị chính xác, và Millikan dùng giá trị của chính ông từ các giọt dầu năm 1913, $e = 4{,}774 \times 10^{-10}$ đơn vị tĩnh điện, tức là $\qty{1.5924e-19}{C}$ [@millikan1913]. Với $e$ đó, cùng hệ số góc cho $h = 6{,}642 \times 10^{-34}\ \mathrm{J\,s}$.

Chính Millikan lấy hệ số góc $4{,}124 \times 10^{-15}\ \mathrm{V/Hz}$ từ đường thẳng của ông qua các điểm cắt trục. Ông cũng lấy giá trị trung bình $4{,}131 \times 10^{-15}$ của chín hệ số góc từ các cặp vạch đo vào những ngày khác (Bảng II của ông, có trong bộ số liệu). Chín giá trị này phân tán với độ lệch chuẩn $0{,}089 \times 10^{-15}$, nên giá trị trung bình có sai số chuẩn $0{,}030 \times 10^{-15}$. Ông cho hệ số góc cuối cùng $4{,}128 \times 10^{-15}$ và, với $e$ của ông, $h = 6{,}569 \times 10^{-27}\ \mathrm{erg\,s}$, tức là $6{,}569 \times 10^{-34}\ \mathrm{J\,s}$, @fig:pho-h-values. Giá trị này thấp hơn giá trị chính xác 0,86 phần trăm. Nhưng hệ số góc của ông chỉ thấp hơn $h/e$ chính xác 0,19 phần trăm. Phần lớn sai khác đến từ $e$ của ông. Giá trị này thấp 0,61 phần trăm, vì ông dùng một giá trị độ nhớt của không khí quá nhỏ.

::: figure fig:pho-h-values {fig=q1-04-h-values width=1}
Các giá trị của hằng số Planck: phép khớp của Planck năm 1901 cho số liệu vật đen [@planck1901], giá trị năm 1916 của Millikan [@millikan1916], và phép khớp bình phương tối thiểu của mục này cho Bảng I của ông, với $e$ chính xác và với $e$ của Millikan. Các thanh chỉ cho một sai số chuẩn của hệ số góc. Đường đứt nét là giá trị chính xác của SI.
:::

## Ngưỡng của natri

Đường thẳng của @fig:pho-millikan-fit cắt $P_\mathrm{s} = 0$ tại $\nu = -a/b = 1{,}040 \times 10^{15}\ \mathrm{Hz}$. Theo @eq:pho-millikan-line, đây là $\phi_\mathrm{C}/h$, ngưỡng của lưới đồng, không phải của natri. Millikan đẩy đường thẳng lên một lượng bằng hiệu điện thế tiếp xúc $\qty{2.51}{V}$ để được đường thẳng của chính natri. Nó gặp trục tại

$$
\nu_0 = -\frac{a + V_\mathrm{c}}{b} = 4.384 \times 10^{14}\ \mathrm{Hz},
$$

ứng với bước sóng $\qty{684}{nm}$. Millikan tìm được $43{,}9 \times 10^{13}\ \mathrm{Hz}$ và $\qty{680}{nm}$ (ông viết 6800 angstrom). Ông cũng kiểm tra giá trị này từ phía bên kia. Các vạch vàng của thuỷ ngân, và cả vạch đỏ tại $\qty{623.5}{nm}$, đều cho dòng điện từ natri của ông. Công thoát của bề mặt này là $\phi_\mathrm{E} = h\nu_0 = \qty{1.83}{eV}$. Các bảng cho $\qty{2.36}{eV}$ đến $\qty{2.75}{eV}$ với natri sạch. Nhưng bề mặt trong ống có khí bám vào, nhiều giờ sau lần cắt, như các thay đổi của $V_\mathrm{c}$ cho thấy.

Độ bất định của $\nu_0$ cần được tính cẩn thận, vì $a$ và $b$ đến từ cùng sáu điểm và tương quan với nhau. Theo @eq:pho-lsq-errors, hệ số tương quan của chúng là $-0{,}971$: một đường thẳng dốc hơn gặp trục $P$ ở chỗ thấp hơn. Quy tắc cho một hàm của hai đại lượng tương quan (math3:P2, Chương 10) cho

$$
\sigma_{\nu_0}^2 = \left(\frac{\partial \nu_0}{\partial a}\right)^2\sigma_a^2 + \left(\frac{\partial \nu_0}{\partial b}\right)^2\sigma_b^2 + 2\frac{\partial \nu_0}{\partial a}\frac{\partial \nu_0}{\partial b}\,\mathrm{cov}(a, b),
$$

với $\partial\nu_0/\partial a = -1/b$ và $\partial\nu_0/\partial b = (a + V_\mathrm{c})/b^2$. Điều này cho $\sigma_{\nu_0} = 0{,}059 \times 10^{14}\ \mathrm{Hz}$, và độ bất định $\qty{0.01}{V}$ của $V_\mathrm{c}$ nâng nó lên $0{,}064 \times 10^{14}\ \mathrm{Hz}$. Nếu bạn bỏ số hạng cuối, bạn được $0{,}130 \times 10^{14}\ \mathrm{Hz}$, lớn gấp đôi mức đúng. Ngưỡng là $\nu_0 = (4{,}38 \pm 0{,}06) \times 10^{14}\ \mathrm{Hz}$, và công thoát là $\phi_\mathrm{E} = (1{,}83 \pm 0{,}05)\ \mathrm{eV}$.

## Những nghi ngờ của Millikan

Millikan viết rằng các sự kiện đã được Einstein "tiên đoán đúng và chính xác chín năm trước". Ông viết rằng hiện tượng quang điện "vật chất hoá, có thể nói như vậy, đại lượng $h$" [@millikan1916]. Nhưng ông gọi lượng tử ánh sáng là một "giả thuyết táo bạo, nếu không nói là liều lĩnh". Ông không hiểu một hạt ánh sáng có thể cho giao thoa ánh sáng như thế nào, trong khi lí thuyết sóng giải thích hiện tượng này tới từng chi tiết. Vì vậy ông chấp nhận phương trình nhưng không chấp nhận cách giải thích. Bảy năm sau, sự tán xạ tia X bởi các electron cho thấy photon cũng mang động lượng $h/\lambda$ (Chương 5). Khi đó phần lớn các nhà vật lí mới chấp nhận nó.

::: check chk:pho-millikan
1. Một ống có cực phát bằng kali, $\phi_\mathrm{E} = \qty{2.30}{eV}$, và cực thu bằng đồng, $\phi_\mathrm{C} = \qty{4.65}{eV}$, nhận ánh sáng $\qty{365.0}{nm}$. Dòng điện ngừng tại điện thế nào của cực phát?
2. Hai người làm khớp cùng sáu điểm, một người dùng vôn theo $10^{14}\ \mathrm{Hz}$, một người dùng milivôn theo héc. Họ có được cùng một giá trị $h$ không?
3. Vì sao tương quan của $a$ và $b$ làm cho độ bất định của $\nu_0$ nhỏ hơn ở đây, mà không lớn hơn?
:::
