---
title: Lời giải
source: content/Q1-modern-physics/07-radioactivity/solutions.md
source_hash: "51a45ac9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dcy-three-rays
1. Giấy chặn được tia alpha, còn nam châm làm lệch tia beta. Vậy đó là tia gamma.
2. Theo @eq:dcy-attenuation, lớp dày $\ln 2/\mu = \ln 2/\qty{0.6669}{cm^{-1}} = \qty{1.04}{cm}$ làm cường độ giảm một nửa. Còn một phần tám nghĩa là giảm một nửa ba lần, nên cần $3 \times \qty{1.039}{cm} = \qty{3.12}{cm}$.
3. ${}^{210}_{84}\mathrm{Po} \rightarrow {}^{206}_{82}\mathrm{Pb} + {}^{4}_{2}\mathrm{He}$ và ${}^{210}_{82}\mathrm{Pb} \rightarrow {}^{210}_{83}\mathrm{Bi} + \mathrm{e}^- + \bar{\nu}$. Trong mỗi phương trình, tổng các số $A$ và tổng các số $Z$ ở hai vế bằng nhau.
:::

::: answer chk:dcy-decay-law
1. Ba mươi phút là ba chu kì bán rã, nên còn lại $(1/2)^3 = 1/8$. Theo @eq:dcy-mean-life, $\tau = \qty{10}{min}/\ln 2 = \qty{14.4}{min}$.
2. Xác suất $p = 1/6$ thuộc về cả một lần gieo, còn $\lambda$ là một tốc độ. Sau một lần gieo còn lại $1 - p = 5/6$, nên $e^{-\lambda} = 5/6$ và $\lambda = -\ln(5/6) = 0{,}182$. Hai giá trị gần bằng nhau khi $p$ nhỏ, vì khi đó $-\ln(1 - p) \approx p$.
3. Hạt nhân không có trí nhớ, nên tuổi của nó không ảnh hưởng gì. Xác suất là $(1/2)^{3{,}8/3{,}8215} = 0{,}502$, giống như với hạt nhân mới.
:::

::: answer chk:dcy-poisson
1. Độ bất định chuẩn là $\sqrt{400} = 20$, tức 5 phần trăm. Muốn đạt 1 phần trăm thì cần $1/\sqrt{N} = 0{,}01$, nên $N = 10\,000$ số đếm.
2. Giới hạn này giữ $\mu = np$ cố định trong khi $p \to 0$. Khi đó $1 - p \to 1$, và $np(1 - p) \to np = \mu$.
3. Mười lăm lớp cho 15 số hạng. Tổng số và giá trị trung bình đều lấy từ bảng, nên còn lại $15 - 2 = 13$ bậc tự do.
:::

::: answer chk:dcy-chains
1. Độ phóng xạ bằng nhau nghĩa là $\lambda_1 N_1 = \lambda_2 N_2$. Các hằng số phóng xạ khác nhau, nên các số hạt nhân khác nhau theo tỉ lệ nghịch: thành viên có thời gian sống ngắn hơn là thành viên hiếm hơn.
2. Radi được tạo lại từ hạt nhân mẹ thori 230, có chu kì bán rã $75\,400$ năm nên độ phóng xạ hầu như không đổi. Vì vậy độ phóng xạ của radi tăng theo $1 - e^{-\lambda t}$ với chu kì bán rã của radi là 1600 năm. Sau một nghìn năm, nó trở lại $1 - 2^{-1000/1600} = 35$ phần trăm giá trị cũ.
3. $A$ giảm từ 232 xuống 208, tức giảm 24, nên có $24/4 = 6$ phân rã alpha. Các phân rã này làm $Z$ giảm 12, nhưng $Z$ chỉ giảm từ 90 xuống 82, tức giảm 8. Vậy có 4 phân rã beta.
:::

::: answer chk:dcy-energy
1. Nguyên tử mẹ có $Z$ electron, còn nguyên tử con có $Z + 1$ electron. Electron phát ra bù vào phần chênh lệch, nên khối lượng nguyên tử ở hai vế ứng với cùng số electron. Chỉ có năng lượng liên kết nhỏ của các electron là bị bỏ qua.
2. Trên đường thẳng, $\log_{10}(t_{1/2}/\mathrm{s}) = -54{,}459 + 142{,}005/\sqrt{Q_\alpha/\mathrm{MeV}}$. Đường này cho 9,05 ở $\qty{5}{MeV}$ và $-4{,}25$ ở $\qty{8}{MeV}$. Chất phát có $\qty{8}{MeV}$ có chu kì bán rã ngắn hơn, khoảng $10^{13}$ lần. Đường thẳng này lập cho poloni, nên với các nguyên tố khác, kết quả chỉ là ước lượng thô.
3. Hai vật có tổng động lượng bằng không chỉ chia một năng lượng cố định theo một cách duy nhất. Vì vậy mọi hạt alpha đều nhận cùng một năng lượng. Electron có năng lượng trải rộng nghĩa là ở mỗi phân rã, một vật thứ ba lấy đi phần còn lại.
:::

::: answer chk:dcy-dating
1. Tốc độ tạo ra cacbon 14 đã thay đổi theo thời gian, nên độ phóng xạ ban đầu không phải lúc nào cũng là $\qty{0.226}{Bq}$ cho mỗi gam. Ngoài ra, chu kì bán rã Libby ngắn hơn thực tế 2 phần trăm. Đường cong, được đo trên vòng năm của cây và các mẫu khác đã biết tuổi, hiệu chỉnh cả hai điều này. Sau 50 000 năm chỉ còn 0,23 phần trăm cacbon 14, và phông nền của máy đếm che lấp các phân rã của nó.
2. Dung nham nóng chảy mất hết argon, nên khi dung nham đông cứng, đồng hồ bắt đầu với lượng argon 40 bằng không. Mẫu đá đã mất một nửa argon cho tỉ số $N_{\mathrm{Ar}}/N_{\mathrm{K}}$ chỉ bằng một nửa. Với đá trẻ, điều đó nghĩa là tuổi đo được chỉ khoảng một nửa tuổi thật: mẫu bazan của @ex:dcy-imnaha sẽ cho $\qty{8.74e6}{yr}$ thay vì $\qty{1.744e7}{yr}$.
3. Thiên thạch sắt gần như không chứa urani, nên chì của chúng hầu như không tăng thêm kể từ khi hình thành. Các tỉ số của chúng nằm gần $a_0$ và $b_0$, tức chì lúc ban đầu, và cố định đầu dưới của đường thẳng. Các thiên thạch đá chứa nhiều urani hơn, nên đã dịch chuyển lên xa trên đường thẳng và cố định hệ số góc của nó.
:::

::: answer chk:dcy-lab
1. Tốc độ đếm là $1200/\qty{3600}{s} = \qty{0.333}{s^{-1}}$. Số đếm có độ bất định $\sqrt{1200} = 34{,}6$, nên tốc độ đếm là $(0{,}333 \pm 0{,}010)\ \mathrm{s^{-1}}$.
2. Hai số đếm độc lập với nhau, nên phương sai của chúng cộng lại, và phương sai của một hiệu bằng tổng hai phương sai. Bản thân các độ bất định chỉ cộng được khi hai sai số luôn lệch về cùng một phía.
3. Không. Với $m = 100$, tỉ số có độ tản mạn $\sqrt{2/99} = 0{,}142$, và 1,25 nằm trên 1 một khoảng bằng 1,76 lần độ tản mạn. Một giá trị xa 1 như vậy xuất hiện ngẫu nhiên ở khoảng một trong mười ba bản ghi. Hãy đếm lâu hơn trước khi kết luận.
:::

## Bài tập

::: answer exr:dcy-equations
(a) Thori 234. (b) Protactini 234. (c) Neon 22. (d) Canxi 40.
:::

::: solution exr:dcy-equations
Trong phân rã alpha, $A$ giảm 4 và $Z$ giảm 2. Trong phân rã beta phát electron, $Z$ tăng 1, còn khi phát pozitron thì $Z$ giảm 1. Trong cả hai loại phân rã beta, $A$ giữ nguyên.

$$ {}^{238}_{92}\mathrm{U} \rightarrow {}^{234}_{90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}, \qquad {}^{234}_{90}\mathrm{Th} \rightarrow {}^{234}_{91}\mathrm{Pa} + \mathrm{e}^- + \bar{\nu}, $$

$$ {}^{22}_{11}\mathrm{Na} \rightarrow {}^{22}_{10}\mathrm{Ne} + \mathrm{e}^+ + \nu, \qquad {}^{40}_{19}\mathrm{K} \rightarrow {}^{40}_{20}\mathrm{Ca} + \mathrm{e}^- + \bar{\nu}. $$

Hai phương trình đầu là hai bước đầu tiên trên @fig:dcy-decay-moves. Kali 40 cũng có thể biến thành argon 40, bằng cách phát pozitron hoặc bắt electron, nhưng nhánh phát electron chiếm tỉ lệ lớn hơn.
:::

::: answer exr:dcy-lead-brick
(a) 0,0356, tức 3,6 phần trăm. (b) $\qty{10.4}{cm}$.
:::

::: solution exr:dcy-lead-brick
(a) Theo @eq:dcy-attenuation, $I/I_0 = e^{-0{,}6669 \times 5{,}0} = e^{-3{,}3345} = 0{,}0356$. (b) Để giảm 1000 lần cần $e^{-\mu x} = 10^{-3}$, nên $x = \ln 1000/\mu = 6{,}908/\qty{0.6669}{cm^{-1}} = \qty{10.36}{cm}$. Đó là mười lần giảm một nửa, vì $2^{10} = 1024$. Định luật này đúng với chùm hẹp. Trong chùm rộng, một số tia bị tán xạ trong chì nhưng vẫn đi ra được, nên tấm chắn thật cần dày hơn một chút.
:::

::: answer exr:dcy-royds-helium
Khoảng $4{,}9 \times 10^{15}$ nguyên tử heli, tức $\qty{1.8e-4}{cm^3}$, bằng $\qty{0.18}{mm^3}$.
:::

::: hint exr:dcy-royds-helium
Tìm số nguyên tử radon từ độ phóng xạ bằng @eq:dcy-activity. Sau đó tìm phần trong số đó phân rã trong sáu ngày.
:::

::: solution exr:dcy-royds-helium
Độ phóng xạ của radon là $A = 0{,}140 \times \qty{3.658e10}{Bq} = \qty{5.121e9}{Bq}$. Radon 222 có $\lambda = \ln 2/(\qty{3.8215}{d}) = \qty{2.099e-6}{s^{-1}}$, nên theo @eq:dcy-activity ống chứa $N_0 = A/\lambda = 2{,}439 \times 10^{15}$ nguyên tử radon. Trong sáu ngày, một phần $1 - (1/2)^{6/3{,}8215} = 0{,}663$ số nguyên tử đó đã phân rã. Mỗi phân rã cho ba hạt alpha, nên đã có $3 \times 0{,}663 \times 2{,}439 \times 10^{15} = 4{,}85 \times 10^{15}$ nguyên tử heli được tạo ra. Thể tích của chúng là $4{,}85 \times 10^{15}/(2{,}687 \times 10^{19}\ \mathrm{cm^{-3}}) = \qty{1.8e-4}{cm^3}$. Đó chỉ là một bọt khí nhỏ, nhưng thuỷ ngân đã ép nó vào ống hẹp V. Khí ở áp suất thấp trong ống phóng điện chỉ cần rất ít chất là đã cho các vạch phổ, nên phép thử là hợp lí. Thực tế Royds đã thấy vạch vàng của heli sau hai ngày.
:::

::: answer exr:dcy-c14-times
$\lambda = \qty{1.2160e-4}{yr^{-1}} = \qty{3.854e-12}{s^{-1}}$, $\tau = \qty{8223}{yr}$, và sau $\qty{1000}{yr}$ còn lại 0,8855.
:::

::: solution exr:dcy-c14-times
Theo @eq:dcy-half-life, $\lambda = \ln 2/\qty{5700}{yr} = \qty{1.2160e-4}{yr^{-1}}$. Một năm có $\qty{3.1557e7}{s}$, nên $\lambda = \qty{3.854e-12}{s^{-1}}$. Theo @eq:dcy-mean-life, $\tau = 1/\lambda = \qty{8223}{yr}$. Sau $\qty{1000}{yr}$, @eq:dcy-decay-law cho $e^{-0{,}12160} = 0{,}8855$. Mẫu mất khoảng 11 phần trăm trong một nghìn năm.
:::

::: answer exr:dcy-co60-source
(a) $\qty{9.93e9}{Bq}$. (b) $8{,}88 \times 10^{18}$ hạt nhân, tức $\qty{0.884}{mg}$.
:::

::: solution exr:dcy-co60-source
(a) Độ phóng xạ giảm theo số hạt nhân, nên $A = \qty{3.7e10}{Bq} \times (1/2)^{10/5{,}2714} = \qty{3.7e10}{Bq} \times 0{,}2685 = \qty{9.93e9}{Bq}$. (b) $\lambda = \ln 2/(5{,}2714 \times \qty{3.1557e7}{s}) = \qty{4.167e-9}{s^{-1}}$. Theo @eq:dcy-activity, $N_0 = A_0/\lambda = 8{,}88 \times 10^{18}$. Số này bằng $8{,}88 \times 10^{18}/(6{,}022 \times 10^{23}) = 1{,}475 \times 10^{-5}$ mol, tức $\qty{0.884}{mg}$. Nguồn dùng trong bệnh viện chứa chưa tới một miligam kim loại phóng xạ.
:::

::: answer exr:dcy-dice-lambda
(c) Với $p = 1/6$, $\lambda = 0{,}1823$ và $t_{1/2} = 3{,}80$ lần gieo, so với $\ln 2/p = 4{,}16$. Với $p = 1/20$, $t_{1/2} = 13{,}51$ lần gieo, so với 13,86.
:::

::: solution exr:dcy-dice-lambda
(a) Ở mỗi lần gieo, mỗi con xúc xắc được giữ lại với xác suất $1 - p$, và các lần gieo độc lập với nhau. Vậy nó trụ lại qua $n$ lần gieo với xác suất $(1 - p)^n$, và số con dự kiến còn lại là $N_0(1 - p)^n$. Viết $1 - p = e^{-\lambda}$, khi đó $\lambda = -\ln(1 - p)$ và $(1 - p)^n = e^{-\lambda n}$. (b) Chuỗi $-\ln(1 - p) = p + p^2/2 + \cdots$ cho $\lambda \approx p$ khi $p \ll 1$. (c) Với $p = 1/6$, $\lambda = 0{,}1823$ và $t_{1/2} = \ln 2/\lambda = 3{,}80$ lần gieo, trong khi $\ln 2/p = 4{,}16$, lớn hơn 9 phần trăm. Với $p = 1/20$, $\lambda = 0{,}05129$ và $t_{1/2} = 13{,}51$, trong khi $\ln 2/p = 13{,}86$, chỉ lớn hơn 3 phần trăm. Với hạt nhân, xác suất phân rã trong khoảng thời gian ngắn $\mathrm{d}t$ là $\lambda\,\mathrm{d}t$, nhỏ tuỳ ý, nên hai giá trị trùng nhau hoàn toàn.
:::

::: answer exr:dcy-memory
(a) $e^{-\lambda s}$, bất kể $t$ bằng bao nhiêu. (b) $e^{-\lambda t_m} = 1/2$ cho $t_m = t_{1/2}$. (c) Một số ít hạt nhân sống lâu hơn hẳn phần còn lại và kéo giá trị trung bình lên.
:::

::: solution exr:dcy-memory
(a) Theo @eq:dcy-decay-law, xác suất để hạt nhân tồn tại tới $t$ là $e^{-\lambda t}$. Xác suất để nó tồn tại tới $t + s$, khi biết nó đã tồn tại tới $t$, là $e^{-\lambda(t + s)}/e^{-\lambda t} = e^{-\lambda s}$. Giá trị này không phụ thuộc $t$. (b) Thời gian sống trung vị $t_m$ là thời điểm mà một nửa số hạt nhân đã phân rã, nên $e^{-\lambda t_m} = 1/2$ và $t_m = \ln 2/\lambda = t_{1/2}$. (c) Không thời gian sống nào ngắn hơn không, nhưng có những thời gian sống dài bằng nhiều chu kì bán rã. Những thời gian sống dài này nâng giá trị trung bình lên $\tau = 1/\lambda = 1{,}443\,t_{1/2}$, trong khi trung vị vẫn giữ nguyên.
:::

::: answer exr:dcy-two-point
(a) $\lambda = \qty{0.01268}{s^{-1}}$ và $t_{1/2} = \qty{54.6}{s}$. (b) $\lambda = \qty{0.01098}{s^{-1}}$ và $t_{1/2} = \qty{63.1}{s}$.
:::

::: solution exr:dcy-two-point
(a) $\lambda = \ln(1/0{,}14)/\qty{155}{s} = \qty{0.01268}{s^{-1}}$, và $t_{1/2} = \ln 2/\lambda = \qty{54.6}{s}$. (b) $\lambda = \ln(0{,}69/0{,}018)/\qty{332}{s} = \qty{0.01098}{s^{-1}}$, và $t_{1/2} = \qty{63.1}{s}$. (c) Hai số đọc cho một đường thẳng đi qua hai điểm, và độ tản mạn của mỗi điểm dồn trọn vào hệ số góc. Hai cặp cho kết quả khác nhau $\qty{8.5}{s}$, lớn hơn nhiều so với độ bất định $\qty{2.2}{s}$ của phép khớp trong @ex:dcy-thoron-half. Khớp với cả tám điểm thì độ tản mạn của các điểm triệt tiêu nhau một phần. Phép khớp ấy còn cho biết chính độ tản mạn, và từ đó cho độ bất định, điều mà một cặp điểm không làm được.
:::

::: answer exr:dcy-thoron-offset
(a) $\lambda = \qty{0.01318}{s^{-1}}$, $I_0 = 1{,}018$ và $C = 0{,}0094$. (b) $t_{1/2} = \qty{52.6}{s}$. (c) Không chắc chắn.
:::

::: hint exr:dcy-thoron-offset
Với mỗi giá trị thử của $\lambda$, hai hàm $e^{-\lambda t}$ và 1 cho một phép khớp tuyến tính với hai ẩn. Một chương trình ngắn có thể quét $\lambda$ từ $\qty{0.010}{s^{-1}}$ đến $\qty{0.015}{s^{-1}}$.
:::

::: solution exr:dcy-thoron-offset
(a) Với $\lambda$ cố định, cho các đạo hàm của $\sum_i w_i(I_i - I_0e^{-\lambda t_i} - C)^2$ theo $I_0$ và theo $C$ bằng không, với $w_i = 1/I_i^2$. Ta được hai phương trình tuyến tính cho $I_0$ và $C$. Quét $\lambda$ với bước $\qty{1e-5}{s^{-1}}$ thì thấy tổng nhỏ nhất ở $\lambda = \qty{0.01318}{s^{-1}}$, với $I_0 = 1{,}018$ và $C = 0{,}0094$. (b) Khi đó $t_{1/2} = \ln 2/\lambda = \qty{52.6}{s}$. Dòng điện không đổi đã lấy đi phần đuôi dài khỏi hàm mũ, nên chu kì bán rã giảm từ $\qty{60.6}{s}$ xuống $\qty{52.6}{s}$. Bây giờ nó thấp hơn giá trị ngày nay $\qty{55.6}{s}$ khoảng $\qty{3}{s}$, thay vì cao hơn $\qty{5}{s}$. Chia mỗi số đọc cho $e^{-t\ln 2/55{,}6}$ để thấy hiệu ứng này: các tỉ số là 1,00; 0,98; 1,10; 1,00; 0,97; 0,92; 1,22 và 1,60. Chỉ hai tỉ số cuối tăng lên, đúng như khi có thêm một thành phần không đổi. (c) Tổng bình phương tương đối giảm từ khoảng 0,116 với hàm mũ đơn thuần xuống 0,028, tức giảm bốn lần chỉ nhờ thêm một tham số. Điều này ủng hộ mô hình có thành phần không đổi. Nhưng các số đọc chỉ có hai chữ số với độ bất định không rõ, và điểm cuối cùng gánh phần lớn hiệu ứng. Vậy số liệu gợi ý có $C$, nhưng không thể khẳng định.
:::

::: answer exr:dcy-zero-count
$P(0) = e^{-7{,}74} = 4{,}35 \times 10^{-4}$. Khoảng 0,57 khoảng, nên nhiều khả năng là không có khoảng nào.
:::

::: solution exr:dcy-zero-count
Một khoảng 15 s gồm hai khoảng 7,5 s, nên giá trị trung bình là $\mu = 2 \times 3{,}87 = 7{,}74$. Theo @eq:dcy-poisson, $P(0) = e^{-\mu} = e^{-7{,}74} = 4{,}35 \times 10^{-4}$. Gộp 2608 khoảng 7,5 s được 1304 khoảng 15 s. Số khoảng dự kiến không có số đếm nào là $1304 \times 4{,}35 \times 10^{-4} = 0{,}57$.
:::

::: answer exr:dcy-poisson-mean
Tổng bằng $e^{-\mu}e^{\mu} = 1$, giá trị trung bình của $k$ là $\mu$, và giá trị trung bình của $k(k - 1)$ là $\mu^2$, nên phương sai là $\mu^2 + \mu - \mu^2 = \mu$.
:::

::: solution exr:dcy-poisson-mean
Tổng là $\sum_k e^{-\mu}\mu^k/k! = e^{-\mu}e^{\mu} = 1$. Với giá trị trung bình, số hạng $k = 0$ bằng không, còn với các số hạng khác thì $k/k! = 1/(k - 1)!$:

$$
\langle k\rangle = e^{-\mu}\sum_{k=1}^{\infty}\frac{\mu^k}{(k - 1)!} = \mu e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!} = \mu.
$$

Tương tự, các số hạng $k = 0$ và $k = 1$ biến mất khỏi $\langle k(k - 1)\rangle$, và $k(k - 1)/k! = 1/(k - 2)!$. Vậy $\langle k(k - 1)\rangle = \mu^2$. Khi đó $\langle k^2\rangle = \mu^2 + \mu$, và phương sai là $\langle k^2\rangle - \langle k\rangle^2 = \mu$.
:::

::: answer exr:dcy-background
(a) $800 \pm 40$ số đếm trong 10 phút. (b) Phương sai đo độ tản mạn, mà độ tản mạn không triệt tiêu khi ta lấy hiệu.
:::

::: solution exr:dcy-background
(a) Số đếm thực là $1200 - 400 = 800$. Hai số đếm tuân theo định luật Poisson, nên phương sai của chúng là 1200 và 400. Với các số đếm độc lập, phương sai của hiệu là $1200 + 400 = 1600$, nên độ bất định chuẩn là $\sqrt{1600} = 40$, tức 5 phần trăm. (b) Nếu $x$ và $y$ độc lập, phương sai của $x - y$ là $\sigma_x^2 + \sigma_y^2$, vì dấu của $y$ mất đi khi bình phương. Số đọc phông nền cao có khả năng xảy ra ngang với số đọc thấp, nên nó có thể làm hiệu lớn lên cũng như nhỏ đi. Số đếm thực có độ bất định 40, chứ không phải $\sqrt{800} = 28$.
:::

::: answer exr:dcy-count-time
(a) $\qty{2000}{s}$. (b) $\qty{6000}{s}$ cho mỗi lần đếm.
:::

::: solution exr:dcy-count-time
(a) Độ bất định tương đối 1 phần trăm cần $1/\sqrt{N} = 0{,}01$, nên $N = 10\,000$ số đếm. Với 5 số đếm mỗi giây, việc này mất $\qty{2000}{s}$, khoảng 33 phút. (b) Đếm trong thời gian $T$ khi có nguồn và trong thời gian $T$ khi không có nguồn. Với $T$ tính bằng giây, các số đếm là $10T$ và $5T$, số đếm thực là $5T$, và phương sai của nó là $10T + 5T = 15T$. Độ bất định tương đối là $\sqrt{15T}/(5T) = 0{,}01$, nên $T = 15/(5 \times 0{,}01)^2 = \qty{6000}{s}$. Phông nền làm thời gian của mỗi lần đếm tăng gấp ba, và vì phải đếm hai lần, toàn bộ công việc kéo dài gấp sáu lần.
:::

::: answer exr:dcy-tmax
$t_{\max} = \ln(\lambda_2/\lambda_1)/(\lambda_2 - \lambda_1)$, và tại đó $\lambda_1 N_1 = \lambda_2 N_2$.
:::

::: solution exr:dcy-tmax
Lượng hạt nhân con lớn nhất khi $\mathrm{d}N_2/\mathrm{d}t = 0$. Theo @eq:dcy-bateman, điều này đòi hỏi $-\lambda_1 e^{-\lambda_1 t} + \lambda_2 e^{-\lambda_2 t} = 0$, tức $e^{(\lambda_2 - \lambda_1)t} = \lambda_2/\lambda_1$. Lấy lôgarit ta được @eq:dcy-tmax. Tại thời điểm này, phương trình thứ hai của @eq:dcy-chain-rates trở thành $0 = \lambda_1 N_1 - \lambda_2 N_2$. Vậy $A_1 = A_2$, dù hai hằng số phóng xạ là bao nhiêu. Trên @fig:dcy-chain-ratios (b) và (c), hai đường cong cắt nhau tại $t_{\max}$.
:::

::: answer exr:dcy-actinium-series
7 phân rã alpha và 4 phân rã beta trừ.
:::

::: solution exr:dcy-actinium-series
$A$ giảm từ 235 xuống 207, tức giảm 28, và chỉ phân rã alpha mới làm $A$ thay đổi. Vậy có $28/4 = 7$ phân rã alpha. Các phân rã này làm $Z$ giảm 14, từ 92 xuống 78. Chuỗi kết thúc ở $Z = 82$, nên có 4 phân rã beta trừ làm $Z$ tăng 4.
:::

::: answer exr:dcy-basement
$7{,}15 \times 10^{9}$ nguyên tử, với khối lượng $\qty{2.6e-12}{g}$.
:::

::: solution exr:dcy-basement
Cả tầng hầm có độ phóng xạ $A = \qty{300}{Bq/m^3} \times \qty{50}{m^3} = \qty{15000}{Bq}$. Hằng số phóng xạ là $\lambda = 0{,}693147/(3{,}8215 \times \qty{86400}{s}) = \qty{2.0993e-6}{s^{-1}}$. Vậy $N = A/\lambda = 7{,}15 \times 10^{9}$ nguyên tử. Khối lượng của chúng là $N \times \qty{222.02}{g/mol}/(\qty{6.02214e23}{mol^{-1}}) = \qty{2.6e-12}{g}$, cỡ vài picogam. Không chiếc cân nhạy nào phát hiện được lượng radon này, nhưng máy đếm thì phát hiện nó dễ dàng.
:::

::: answer exr:dcy-radium-alpha
$Q_\alpha = \qty{4870.7}{keV}$ và $K_\alpha = \qty{4784.4}{keV}$.
:::

::: solution exr:dcy-radium-alpha
Theo @eq:dcy-q-alpha, $Q_\alpha = 23667{,}6 - 16372{,}0 - 2424{,}9 = \qty{4870.7}{keV}$. Hạt alpha nhận phần $M_{\mathrm{Rn}}/(M_{\mathrm{Rn}} + M_{\mathrm{He}}) = 222{,}0176/226{,}0202$ của năng lượng này, nên $K_\alpha = \qty{4784.4}{keV}$. Nguyên tử radon giật lùi với $\qty{86.3}{keV}$ còn lại.
:::

::: answer exr:dcy-c14-q
$\qty{156.5}{keV}$.
:::

::: solution exr:dcy-c14-q
Theo @eq:dcy-q-beta, $Q_{\beta^-} = \qty{3019.89}{keV} - \qty{2863.42}{keV} = \qty{156.47}{keV}$. Hạt nhân nitơ nặng nên hầu như không nhận năng lượng, vì vậy điểm cuối của phổ electron bằng năng lượng toả ra Q, $\qty{156.5}{keV}$.
:::

::: answer exr:dcy-potassium-branches
1. $\qty{1310.9}{keV}$ khi thành canxi 40 và $\qty{1504.4}{keV}$ khi thành argon 40. 2. Có, với động năng nhiều nhất $\qty{482.4}{keV}$.
:::

::: solution exr:dcy-potassium-branches
1. Với nhánh beta trừ, @eq:dcy-q-beta cho $Q = -33535{,}5 + 34846{,}4 = \qty{1310.9}{keV}$. Khi bắt electron, nguyên tử kali 40 biến thành nguyên tử argon 40, và số electron ở hai vế bằng nhau. Vậy $Q = -33535{,}5 + 35039{,}9 = \qty{1504.4}{keV}$.
2. Trong phân rã pozitron, hạt nhân mất một điện tích, nên nguyên tử con phải bỏ đi một trong $Z$ electron của nó. Cả electron đó và pozitron được tạo ra đều phải trả bằng hiệu khối lượng. Vì vậy các khối lượng nguyên tử phải chênh nhau hơn $2m_ec^2$, và động năng lớn nhất của pozitron là $\qty{1504.4}{keV} - \qty{1022.0}{keV} = \qty{482.4}{keV}$. Kali 40 phát được pozitron, và NUBASE2020 ghi rằng nhánh này cùng với bắt electron chiếm 10,72 phần trăm số phân rã của nó [@kondev2021].
:::

::: answer exr:dcy-charcoal
$\qty{8041}{yr}$, và tuổi quy ước là $\qty{7855}{yr}$ BP.
:::

::: solution exr:dcy-charcoal
Tỉ số là $A_0/A = 0{,}226/0{,}085 = 2{,}6588$, và $\ln 2{,}6588 = 0{,}97788$. Theo @eq:dcy-age, $t = (\qty{5700}{yr}/0{,}693147) \times 0{,}97788 = \qty{8041}{yr}$. Cũng công thức đó với 5568 năm cho $\qty{7855}{yr}$ BP. Tuổi quy ước ngắn hơn 2,3 phần trăm, đúng bằng mức chênh lệch giữa hai chu kì bán rã.
:::

::: answer exr:dcy-young-lava
$\qty{1.72e5}{yr}$.
:::

::: solution exr:dcy-young-lava
Với $\lambda/\lambda_{\mathrm{e}} = 5{,}543/0{,}581 = 9{,}540$, @eq:dcy-kar-age cho $t = \ln(1 + 9{,}540 \times 10^{-5})/\qty{5.543e-10}{yr^{-1}} = \qty{1.721e5}{yr}$.
:::

::: answer exr:dcy-kar-short
Dạng rút gọn cho $\qty{1.752e7}{yr}$ so với $\qty{1.744e7}{yr}$, tức lớn hơn 0,5 phần trăm.
:::

::: solution exr:dcy-kar-short
Đặt $x = (\lambda/\lambda_{\mathrm{e}})(N_{\mathrm{Ar}}/N_{\mathrm{K}})$. Khi $\lambda t \ll 1$ thì $x$ cũng nhỏ, và $\ln(1 + x) \approx x$. Khi đó $t \approx x/\lambda = N_{\mathrm{Ar}}/(\lambda_{\mathrm{e}} N_{\mathrm{K}})$. Trong thời gian ngắn, lượng kali hầu như không giảm, nên argon tích tụ với tốc độ không đổi $\lambda_{\mathrm{e}} N_{\mathrm{K}}$. Với mẫu bazan, $N_{\mathrm{Ar}}/N_{\mathrm{K}} = 1{,}0179 \times 10^{-3}$, và dạng rút gọn cho $1{,}0179 \times 10^{-3}/\qty{5.81e-11}{yr^{-1}} = \qty{1.752e7}{yr}$. Công thức đầy đủ cho $\qty{1.744e7}{yr}$, nên dạng rút gọn lớn hơn 0,5 phần trăm, vì $x = 0{,}0097$ nhỏ nhưng không bằng không.
:::

::: answer exr:dcy-patterson-slope
$t = \qty{4.557e9}{yr}$.
:::

::: solution exr:dcy-patterson-slope
Gọi vế phải của @eq:dcy-isochron là $f(t)$, với $\lambda_{235} = \qty{9.72e-10}{yr^{-1}}$ và $\lambda_{238} = \qty{1.537e-10}{yr^{-1}}$. Khi đó $f(\qty{4.55e9}{yr}) = 0{,}5900$ và $f(\qty{4.56e9}{yr}) = 0{,}5940$. Hệ số góc 0,5927 nằm giữa hai giá trị này, và chia đôi khoảng thêm vài lần nữa cho $t = \qty{4.557e9}{yr}$. Bài báo của Patterson cho $(4{,}55 \pm 0{,}07) \times 10^{9}$ năm.
:::

::: answer exr:dcy-background-energy
$\qty{0.168}{J}$.
:::

::: solution exr:dcy-background-energy
Với tia gamma $w_R = 1$, và với liều phân bố đều khắp cơ thể thì liều hiệu dụng bằng liều tương đương. Vậy $D = \qty{2.4}{mGy} = \qty{2.4e-3}{J/kg}$, và trong năm đó cơ thể hấp thụ $\qty{2.4e-3}{J/kg} \times \qty{70}{kg} = \qty{0.168}{J}$. Đó là năng lượng cần để nâng một quả táo $\qty{100}{g}$ lên cao $\qty{17}{cm}$. Năng lượng ít như vậy vẫn có thể gây hại, vì mỗi tia để lại năng lượng của nó trong một số ít phân tử và có thể làm chúng vỡ ra.
:::

::: answer exr:dcy-alpha-weight
$\qty{20}{mSv}$; $\qty{20}{mGy}$ tia gamma.
:::

::: solution exr:dcy-alpha-weight
Với $w_R = 20$ cho hạt alpha, $H = 20 \times \qty{1}{mGy} = \qty{20}{mSv}$. Tia gamma có $w_R = 1$, nên cần liều hấp thụ $\qty{20}{mGy}$ để có cùng liều tương đương.
:::

::: answer exr:dcy-c14-inventory
Khoảng $2{,}2 \times 10^{30}$ nguyên tử, tức 50 tấn.
:::

::: hint exr:dcy-c14-inventory
Coi như sự tạo thành và sự phân rã cân bằng nhau. Ở trạng thái ổn định đó, số nguyên tử được tạo ra mỗi giây bằng độ phóng xạ $\lambda N$.
:::

::: solution exr:dcy-c14-inventory
Trái Đất có bán kính $\qty{6371}{km}$, nên có diện tích $4\pi R^2 = \qty{5.10e18}{cm^2}$. Vậy mỗi giây Trái Đất tạo ra $P = 1{,}64 \times 5{,}10 \times 10^{18} = \qty{8.37e18}{s^{-1}}$ nguyên tử cacbon 14. Ở trạng thái ổn định $\lambda N = P$, nên $N = P\tau$ với thời gian sống trung bình $\tau = \qty{5700}{yr}/0{,}693147 = \qty{8223}{yr} = \qty{2.595e11}{s}$. Kết quả là $N = 2{,}17 \times 10^{30}$ nguyên tử. Với khối lượng mol $\qty{14.003}{g/mol}$, khối lượng của chúng là $\qty{5.05e7}{g}$, khoảng 50 tấn.
:::

::: answer exr:dcy-lab-time
Khoảng $\qty{26000}{s}$, tức 7,2 giờ.
:::

::: solution exr:dcy-lab-time
Số đếm $N$ có độ bất định tương đối $\sqrt{N}/N = 1/\sqrt{N}$. Để được 1 phần trăm, bạn cần $N = 10\,000$ số đếm. Với $\qty{0.384}{s^{-1}}$, chúng cần $10\,000/0{,}384 = \qty{26042}{s}$, tức 7,23 giờ.
:::

::: answer exr:dcy-lab-dead-time
$\qty{556}{s^{-1}}$; ống bỏ sót 10 phần trăm số xung.
:::

::: solution exr:dcy-lab-dead-time
Trong một thời gian dài $T$, ống đếm được $R_\mathrm{c}T$ xung và chết trong $R_\mathrm{c}T\tau_\mathrm{d}$ của thời gian đó. Ống sống trong $T(1 - R_\mathrm{c}\tau_\mathrm{d})$, và trong thời gian ấy tốc độ thật cho $RT(1 - R_\mathrm{c}\tau_\mathrm{d})$ số đếm. Đây chính là các xung được đếm, nên $R(1 - R_\mathrm{c}\tau_\mathrm{d}) = R_\mathrm{c}$. Giải theo $R_\mathrm{c}$, ta được $R_\mathrm{c} = R/(1 + R\tau_\mathrm{d})$. Giải theo $R$, ta được $R = R_\mathrm{c}/(1 - R_\mathrm{c}\tau_\mathrm{d})$. Với $R_\mathrm{c}\tau_\mathrm{d} = 500 \times 0{,}0002 = 0{,}1$, $R = 500/0{,}9 = \qty{555.6}{s^{-1}}$. Ở tốc độ $\qty{0.73}{s^{-1}}$ của thí nghiệm, phần bị mất chỉ là $R_\mathrm{c}\tau_\mathrm{d} = 1{,}5 \times 10^{-4}$.
:::

::: answer exr:dcy-lab-lite-salt
Khoảng $\qty{2200}{Bq}$, và tốc độ đếm tăng thêm $\qty{0.23}{s^{-1}}$.
:::

::: solution exr:dcy-lab-lite-salt
Muối chứa $0{,}66 \times \qty{200}{g} = \qty{132}{g}$ KCl. Theo @eq:dcy-kcl-activity, độ phóng xạ của nó là $132 \times \qty{16.634}{Bq} = \qty{2196}{Bq}$. Bản ghi mẫu cho $\varepsilon = 0{,}3433/3327 = 1{,}032 \times 10^{-4}$. Vậy tốc độ đếm tăng thêm khoảng $1{,}032 \times 10^{-4} \times \qty{2196}{s^{-1}} = \qty{0.227}{s^{-1}}$. Kết quả này đúng nếu muối lấp đầy đĩa tới cùng độ sâu và có cùng khối lượng riêng, để ống thấy cùng một lớp muối.
:::

::: answer exr:dcy-lab-1910-ratio
Trung bình 3,872, phương sai 3,696, tỉ số 0,955; tỉ số nằm dưới 1 một khoảng bằng 1,6 lần độ tản mạn.
:::

::: solution exr:dcy-lab-1910-ratio
2608 khoảng chứa 10 097 hạt, nên $\bar{n} = 10\,097/2608 = 3{,}8715$. Tổng các $(k - \bar{n})^2$ theo từng lớp, có trọng số là số khoảng của lớp, bằng 9636,0. Chia cho $m - 1 = 2607$, ta được $s^2 = 3{,}6962$. Tỉ số là $s^2/\bar{n} = 0{,}9547$. Độ tản mạn của nó là $\sqrt{2/2607} = 0{,}0277$, nên tỉ số nằm dưới 1 một khoảng $(1 - 0{,}9547)/0{,}0277 = 1{,}6$ lần độ tản mạn. Một giá trị xa 1 như thế xuất hiện ngẫu nhiên ở khoảng một trong mười bản ghi, nên số đếm năm 1910 phù hợp với định luật Poisson.
:::

::: answer exr:dcy-old-radon
0,166 trong cả hai trường hợp.
:::

::: solution exr:dcy-old-radon
Một hạt nhân sống sót qua một ngày với xác suất $2^{-1/3{,}8215} = 0{,}8341$, nên nó phân rã trong ngày đó với xác suất $0{,}1659$. Định luật phân rã không có trí nhớ (@sec:dcy-decay-law), nên hạt nhân đã sống 10 ngày cũng có xác suất ấy, 0,1659.
:::

::: answer exr:dcy-two-grams
$\qty{1.24e4}{Bq}$, nhỏ hơn khoảng ba triệu lần.
:::

::: solution exr:dcy-two-grams
Hằng số phóng xạ là $\lambda = 0{,}693147/(\qty{4.468e9}{yr} \times \qty{3.1557e7}{s/yr}) = \qty{4.916e-18}{s^{-1}}$. Một gam chứa $N = 6{,}02214 \times 10^{23}/238{,}051 = 2{,}5298 \times 10^{21}$ hạt nhân. Vậy $A = \lambda N = \qty{1.244e4}{Bq}$. Tỉ số với $\qty{3.658e10}{Bq}$ của radi là $2{,}94 \times 10^{6}$.
:::
