---
title: Lời giải
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/solutions.md
source_hash: "ddea6db6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bdg-ready
1. $\qty{1}{mm}/\sqrt{6} = \qty{0.408}{mm}$, từ hai sai số làm tròn độc lập, mỗi sai số 0,289 mm.
2. $\qty{1.8}{s} \times 50 \times 10^{-6}/\sqrt{3} = \qty{0.052}{ms}$.
3. $\qty{0.25}{ms}/\sqrt{5} = \qty{0.112}{ms}$, với $\nu = 4$.
4. $\sqrt{0{,}3^2 + 0{,}4^2} = \qty{0.5}{mm}$.
5. $1/1{,}001^2 = 0{,}998003$: $1/x^2$ giảm khoảng 0,2 phần trăm, gấp đôi thay đổi của $x$.
:::

::: answer chk:bdg-model
1. Các đầu vào là số đọc $r$, nhiệt độ $\theta$ và hiệu chính theo cấp $\delta_\mathrm{c}$; $\alpha$ và $\theta_\mathrm{ref}$ được coi là chính xác. Đầu ra là $L$.
2. Ước lượng của nó bằng không, nhưng độ bất định chuẩn của nó, 0,404 mm, thì không. Thiếu đầu vào này, độ bất định đó sẽ không có chỗ trong bảng tổng hợp.
3. $r_\mathrm{g}^2 = (0{,}150^2 + 0{,}070^2)/12\ \mathrm{m^2} = \qty{0.002283}{m^2}$, và $1 + r_\mathrm{g}^2/L^2 = 1{,}00406$.
:::

::: answer chk:bdg-sources
1. Đồng hồ thuộc về dụng cụ, khối tâm thuộc về đối tượng, và việc thả cho con lắc dao động thuộc về con người.
2. $\ell$ được đọc khi điện thoại đang treo, nên độ giãn đã nằm trong số đọc.
3. $\sqrt{1 + 1/16} = 1{,}031$: tăng 3,1 phần trăm.
:::

::: answer chk:bdg-evaluating
1. Sai số đồng hồ như nhau trong mọi lượt, nên nó không giảm khi lấy trung bình. Sai số lấy mẫu thay đổi từ lượt này sang lượt khác, nên nó hiện ra trong độ tản và giảm theo $\sqrt{n}$.
2. $\theta_0 = \qty{0.130}{rad}$ và $u(\theta_0) = \qty{0.020}{rad}/\sqrt{3} = \qty{0.0115}{rad}$.
3. $d$ trước khi dùng bút chì, $r_\mathrm{g}^2$ và $C_\mathrm{b}$. Bút chì đo $d$ (@sec:bdg-dominant). Bấm giờ điện thoại quanh một điểm treo thứ hai đo $r_\mathrm{g}^2$ (@exr:bdg-radius-gyration). Phần không khí chuyển động theo điện thoại cần phép tính của Chương 12.
:::

::: answer chk:bdg-combining
1. $\sqrt{0{,}2^2 + 0{,}2^2 + 0{,}4^2 + 0{,}4^2}\ \mathrm{mm} = \qty{0.632}{mm}$.
2. Các thay đổi là $+0{,}030$ và $-0{,}032$. Chúng khác nhau 7 phần trăm, nên mô hình gần tuyến tính; hãy lấy trung bình của chúng, 0,031.
3. Một bước tính từ bước trước sẽ mang theo các thay đổi trước đó, và mỗi thành phần sẽ lẫn với các thành phần khác.
:::

::: answer chk:bdg-dominant
1. $\sqrt{0{,}040^2 + 0{,}010^2}/0{,}040 = 1{,}031$: tăng 3,1 phần trăm.
2. Không. Bạn cần biết mỗi đầu vào làm đầu ra dịch đi bao xa: thành phần $u_i(y)$ của nó theo đơn vị của đầu ra.
3. $\sqrt{0{,}018651^2 - \tfrac34 (0{,}015303^2 + 0{,}007943^2)}\ \mathrm{m/s^2} = \qty{0.0112}{m/s^2}$.
:::

::: answer chk:bdg-gravimeter
1. $\sqrt{122 - 2 \times 36 + 2 \times 9}\ \mathrm{nm/s^2} = \qty{8.2}{nm/s^2}$.
2. Bước sóng laser, chuẩn chiều dài.
3. Với khoảng 30 nm/s² cho mỗi xentimét, 0,5 cm cho một giá trị nhỏ hơn khoảng 15 nm/s² so với giá trị ở độ cao ghi trong hồ sơ.
:::

## Mô hình và các nguồn của nó

::: answer exr:bdg-predict-check
(a) 1,3 mm. (b) Giảm một nửa thành phần lớn nhất: 30 phần trăm so với 7 phần trăm. (c) Giá trị của một hiệu chính đã biết được giữ lại; độ bất định của nó có thể bỏ đi.
:::

::: solution exr:bdg-predict-check
(a) $\sqrt{0{,}3^2 + 0{,}4^2 + 1{,}2^2}\ \mathrm{mm} = \qty{1.3}{mm}$, theo @eq:bdg-rss-sum cho các đầu vào độc lập. Tổng thông thường, 1,9 mm, phóng đại nó. (b) Trong @ex:bdg-improve, giảm một nửa thành phần của $d$ cho $u_\mathrm{c} = \qty{0.01312}{m/s^2}$, và giảm một nửa thành phần của $r_\mathrm{g}^2$ cho 0,01734 m/s². (c) Một hiệu chính đã biết được áp dụng dù nhỏ đến đâu (@mis:bdg-drop-correction). Độ bất định của nó có thể bỏ đi nếu nó được chỉ ra là nhỏ hơn khoảng một phần mười $u_\mathrm{c}$, vì khi đó nó chỉ làm $u_\mathrm{c}$ tăng 0,5 phần trăm.
:::

::: answer exr:bdg-coin-density
(a) $\rho = m/[10(V_2 - V_1)]$, với các đầu vào $m$, $V_1$ và $V_2$. (b) Một hiệu chính của cái cân và một hiệu chính cho việc đọc mặt cong, cả hai có ước lượng bằng không. (c) Một nguyên nhân trong mỗi nhóm của năm nhóm.
:::

::: solution exr:bdg-coin-density
(a) $\rho = m/[10(V_2 - V_1)]$, với $m$ là khối lượng của mười đồng xu. Các đầu vào là $m$, $V_1$ và $V_2$; đầu ra là $\rho$. (b) $m = m_\mathrm{r} + \delta_\mathrm{s}$, với hiệu chính $\delta_\mathrm{s}$ của cái cân có ước lượng 0 và một độ bất định từ sai số cho phép lớn nhất của nó. Và $V_i = v_i + \delta_\mathrm{m}$, với một hiệu chính $\delta_\mathrm{m}$ cho việc đọc mặt cong, có ước lượng 0. (c) Ví dụ: bước của cái cân (dụng cụ), bọt khí trên các đồng xu (phương pháp), các đồng xu không giống nhau (đối tượng). Thêm nữa là nhiệt độ của nước (môi trường), mắt ở trên hoặc dưới mặt nước (con người).
:::

::: answer exr:bdg-free-fall
(c) Tiếng tách lúc thả, muộn 4,4 ms. Đó là một hiệu chính, làm $g$ tăng 1,6 phần trăm, và nó có độ bất định riêng.
:::

::: solution exr:bdg-free-fall
(a) và (b) Đi vào mô hình là việc đọc $H$ và cấp của thước dây, trong $u(H)$, cùng đồng hồ và việc lấy mẫu của micro, trong $u(t)$. Thời gian truyền của âm thanh đi vào như một hiệu chính. Lực cản của không khí được đánh giá và là nhỏ với một quả bóng thép. Phương pháp loại bỏ một cú đẩy lúc thả, bằng cách thả từ trạng thái đứng yên. Nó cũng loại bỏ kích thước của quả bóng, bằng cách đo đến đáy của quả bóng. Sự nảy lên, tiếng vọng và tiếng ồn của căn phòng được phương pháp xử lí, hoặc chưa được đánh giá. (c) Tiếng tách lúc thả truyền xuống 1,50 m: nó đến muộn $\qty{1.50}{m}/\qty{343}{m/s} = \qty{4.4}{ms}$, trong khi tiếng đập bắt đầu ngay cạnh điện thoại. Vậy điện thoại đo $t$ thiếu 4,4 ms trên 0,553 s, làm $g$ tăng 1,6 phần trăm. Đó là một hiệu chính đã biết, với một độ bất định từ các khoảng cách.
:::

## Đánh giá và tổng hợp

::: answer exr:bdg-thermometer
(c) 23,58 °C với $u_\mathrm{c} = \qty{0.059}{K}$; các tỉ phần 72, 24 và 4 phần trăm cho giấy chứng nhận, bể nước và độ tản. (d) Không.
:::

::: solution exr:bdg-thermometer
(a) $\theta = \bar{r} + C + \delta_\mathrm{b}$. (b) $u(\bar{r}) = \qty{0.035}{K}/\sqrt{10} = \qty{0.01107}{K}$, loại A với $\nu = 9$. $u(C) = \qty{0.10}{K}/2 = \qty{0.0500}{K}$, loại B. $u(\delta_\mathrm{b}) = \qty{0.05}{K}/\sqrt{3} = \qty{0.02887}{K}$, loại B. (c) $\theta$ = 23,58 °C, với $u_\mathrm{c} = \sqrt{0{,}01107^2 + 0{,}0500^2 + 0{,}02887^2}\ \mathrm{K} = \qty{0.0588}{K}$. Các tỉ phần là 72 phần trăm cho giấy chứng nhận, 24 phần trăm cho bể nước và 4 phần trăm cho độ tản. (d) Không. Độ tản 0,035 K trải qua nhiều bước 0,01 K, nên sự làm tròn đã nằm trong nó. Một dòng $\qty{0.005}{K}/\sqrt{3} = \qty{0.0029}{K}$ sẽ tính nó hai lần, dù nó chỉ làm $u_\mathrm{c}$ thay đổi thành 0,0589 K.
:::

::: answer exr:bdg-bars
(a) 0,337 mm; 79,4, 12,7, 5,6 và 2,2 phần trăm. (b) 0,55 mm, lớn quá 63 phần trăm. (c) 0,214 mm và 0,300 mm.
:::

::: solution exr:bdg-bars
(a) $u_\mathrm{c} = \sqrt{0{,}30^2 + 0{,}12^2 + 0{,}08^2 + 0{,}05^2}\ \mathrm{mm} = \qty{0.337}{mm}$. Các tỉ phần là các bình phương chia cho $u_\mathrm{c}^2$: 79,4, 12,7, 5,6 và 2,2 phần trăm. (b) Tổng thông thường là 0,55 mm, lớn hơn $u_\mathrm{c}$ 63 phần trăm. (c) Khi thành phần lớn nhất giảm một nửa, $\sqrt{0{,}15^2 + 0{,}12^2 + 0{,}08^2 + 0{,}05^2}\ \mathrm{mm} = \qty{0.214}{mm}$. Khi ba thành phần nhỏ hơn bị loại bỏ, 0,300 mm: ba đầu vào, 21 phần trăm phương sai, và chỉ 11 phần trăm $u_\mathrm{c}$.
:::

::: answer exr:bdg-spring
(a) 1,190 g. (b) $k = \qty{11.734}{N/m}$, $u_\mathrm{c} = \qty{0.075}{N/m}$. (c) Khối lượng của điện thoại. (d) 0,240 N/m.
:::

::: solution exr:bdg-spring
(a) $u(m) = \sqrt{(0{,}5/\sqrt{3})^2 + (2/\sqrt{3})^2}\ \mathrm{g} = \qty{1.190}{g}$, từ bước của cái cân và sai số cho phép lớn nhất của nó. (b) $k = 4\pi^2 \times \qty{0.1952}{kg}/(\qty{0.8104}{s})^2 = \qty{11.734}{N/m}$. Các bước cho 0,0716 N/m với $m$, 0,0200 N/m với $m_\mathrm{s}$ và $-0{,}0116$ N/m với $T$, nên $u_\mathrm{c}(k) = \qty{0.0752}{N/m}$. (c) Khối lượng của điện thoại, với 90 phần trăm phương sai, do cấp của cái cân. (d) Thiếu hiệu chính, $k = \qty{11.493}{N/m}$, thấp hơn 0,240 N/m, hơn ba lần $u_\mathrm{c}$. Hiệu chính được giữ lại.
:::

::: answer exr:bdg-curvature
(a) $+0{,}41$ và $-0{,}39$: gần tuyến tính. (b) $+0{,}03$ và $-0{,}01$: không tuyến tính. (c) Một thay đổi $+0{,}01$ theo cả hai hướng, và không có thành phần nào từ độ dốc, vốn bằng không.
:::

::: solution exr:bdg-curvature
(a) $2{,}1^2 - 2{,}0^2 = 0{,}41$ và $1{,}9^2 - 2{,}0^2 = -0{,}39$, so với $2x\,u(x) = 0{,}40$. (b) $0{,}2^2 - 0{,}1^2 = 0{,}03$ và $0 - 0{,}1^2 = -0{,}01$: khác nhau 3 lần, nên mô hình còn xa mới tuyến tính trên bước đó. (c) Cả hai bước cho $+0{,}01$, vì $y$ tăng ở cả hai phía của $x = 0$. Độ dốc ở đó bằng không, nên hình ảnh đường thẳng đứng sau @eq:bdg-step không còn đúng. Nó không thấy độ trải của $X^2$, cũng không thấy giá trị trung bình của nó dịch tới 0,01. Chương 6 thêm số hạng tiếp theo, và Chương 11 dùng mô phỏng.
:::

## Đầu vào chiếm ưu thế

::: answer exr:bdg-many-lines
(a) Việc lấy mẫu. (b) Khối tâm. (c) Ba hệ số hiệu chính, 0,063 m/s². (d) Nhiệt độ của thước dây, đồng hồ, sự tắt dần và thủy triều.
:::

::: solution exr:bdg-many-lines
(a) Việc lấy mẫu: nó đã nằm trong độ tản của các lượt (@sec:bdg-evaluating). (b) Khối tâm: lời đoán $\pm 10$ mm cho 0,070 m/s². (c) Ba hiệu chính cho kích thước của điện thoại, biên độ và không khí. Gộp lại, chúng làm $g$ tăng 0,063 m/s², tức 0,64 phần trăm, gấp mười lần $u_\mathrm{c}$ của học sinh; các độ bất định của chúng cũng bị thiếu. (d) Các dòng nhỏ hơn một phần mười $u_\mathrm{c}$: nhiệt độ của thước dây, đồng hồ, sự tắt dần và thủy triều. Mỗi dòng có thể là một câu kèm con số của nó, "đã đánh giá và thấy là nhỏ".
:::

::: answer exr:bdg-improve-options
(a) 0,0181, 0,0128 và 0,0170 m/s². (b) Không cặp nào; cả ba cho 0,0091 m/s². (c) Cấp chỉ là một phần nhỏ của $u(d)$ và $u(\ell)$.
:::

::: solution exr:bdg-improve-options
(a) (i) Cấp cho $\qty{0.2}{mm}/\sqrt{3} = \qty{0.115}{mm}$ thay cho 0,289 mm, nên $u(\ell) = \qty{0.424}{mm}$ và $u(d) = \qty{1.230}{mm}$, và $u_\mathrm{c} = \qty{0.0181}{m/s^2}$. (ii) Đường thăng bằng cho 0,289 mm thay cho 1,155 mm, nên $u(d) = \qty{0.577}{mm}$ và $u_\mathrm{c} = \qty{0.0128}{m/s^2}$. (iii) $u(r_\mathrm{g}^2)$ giảm còn một phần tư, và $u_\mathrm{c} = \qty{0.0170}{m/s^2}$. (b) Không cặp nào đạt: cặp tốt nhất, (ii) với (iii), cho 0,0102 m/s². Cả ba cho 0,0091 m/s², dưới mục tiêu. (c) Cấp là một trong ba số hạng của $u(d)$ và của $u(\ell)$, và không phải số hạng lớn nhất trong cả hai.
:::

::: answer exr:bdg-length-choice
(a) Theo $1/L$ và theo $1/L^2$. (b) 0,0332 m/s² ở 0,5 m và 0,0098 m/s² ở 1,5 m. (c) 1,5 m.
:::

::: solution exr:bdg-length-choice
(a) $d$ đi vào qua $L$, nên thành phần của nó giảm theo $1/L$. $r_\mathrm{g}^2$ đi vào qua $r_\mathrm{g}^2/L^2$, nên thành phần của nó giảm theo $1/L^2$. (b) Với $L = \qty{0.5}{m}$, $u_\mathrm{c} = \qty{0.0332}{m/s^2}$, với $d$ ở 0,0242 và $r_\mathrm{g}^2$ ở 0,0202. Với $L = \qty{1.5}{m}$, $u_\mathrm{c} = \qty{0.0098}{m/s^2}$, với $d$ ở 0,0082 và $r_\mathrm{g}^2$ ở 0,0023. (c) 1,5 m, gần mục tiêu. Một con lắc dài hơn cần một căn phòng cao hơn và một thước dây dài hơn, có cấp tăng theo chiều dài. Các số hạng không giảm theo $L$, gồm chu kì, biên độ và không khí, đặt ra một mức sàn.
:::

::: answer exr:bdg-fg5
(a) $1{,}13 \times 10^{-9}$ của $g$. (b) 10,30 nm/s². (c) 6,6 phần trăm; loại bỏ chúng lợi được 3,3 phần trăm.
:::

::: solution exr:bdg-fg5
(a) Các bình phương cộng lại thành 122 theo đơn vị (nm/s²)², và $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, tức $1{,}13 \times 10^{-9}$ của $g$. (b) $\sqrt{122 - 16}\ \mathrm{nm/s^2} = \qty{10.30}{nm/s^2}$. (c) 8 trên 122, tức 6,6 phần trăm. Loại bỏ cả tám sẽ cho 10,68 nm/s², lợi được 3,3 phần trăm cho tám nỗ lực riêng rẽ.
:::

## Các hiệu chính và bài thực hành

::: hint exr:bdg-buoyancy
Trong (a), viết hợp lực hướng xuống tác dụng lên quả nặng có thể tích $V$, và chia nó cho khối lượng $\rho_\mathrm{p} V$. Trong (b), khai triển $1/(1 - x)$ với $x$ nhỏ. Trong (c), tìm khối lượng riêng của quả bóng từ khối lượng và thể tích của nó; số hạng bị bỏ qua đầu tiên là $(\rho_\mathrm{a}/\rho_\mathrm{p})^2$.
:::

::: hint exr:bdg-radius-gyration
Trong (a), dùng $T = 2\pi\sqrt{I/(MgL)}$ cho một vật dao động quanh một điểm treo ở khoảng cách $L$ đến khối tâm của nó. Trong (b), nhân $T^2$ với $L$. Trong (d), $u(L^2) = 2L\,u(L)$.
:::

::: answer exr:bdg-lab-own
Các câu trả lời phụ thuộc vào chiếc điện thoại của bạn.
:::

::: solution exr:bdg-lab-own
Các câu trả lời phụ thuộc vào chiếc điện thoại của bạn. Một tỉ phần khác xa tỉ phần mô phỏng thường có nguyên nhân trong cách bố trí. Một sợi chỉ dày quấn quanh một cái móc làm $\ell$ chiếm ưu thế. Một chiếc điện thoại có ốp nặng làm khối tâm dịch đi và làm $r_\mathrm{g}^2$ thay đổi.
:::
