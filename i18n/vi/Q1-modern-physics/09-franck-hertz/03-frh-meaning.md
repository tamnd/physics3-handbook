---
title: Ý nghĩa của các đỉnh
source: content/Q1-modern-physics/09-franck-hertz/03-frh-meaning.md
source_hash: "e5cf2e52"
translator: agent
reviewed_by: ""
---

Mục 2 tìm được khoảng cách $\qty{4.9}{V}$, nhưng nó đo năng lượng nào của nguyên tử thuỷ ngân? Mục ấy cũng chưa trả lời vì sao các khoảng cách trong ống hiện đại tăng dần dọc đường cong. Các mức năng lượng của nguyên tử giải quyết điều thứ nhất, còn quãng đường tự do trung bình ở Mục 1 giải quyết điều thứ hai.

## Các mức của thuỷ ngân

Franck và Hertz hiểu $\qty{4.9}{V}$ là điện áp ion hoá nguyên tử thuỷ ngân [@franck1914]. Bảng mức năng lượng ngày nay loại bỏ cách hiểu đó. Muốn tách một electron khỏi nguyên tử thuỷ ngân cần $\qty{10.44}{eV}$, hơn gấp đôi khoảng cách, @fig:frh-hg-levels. Vậy ở đỉnh đầu tiên, electron không ion hoá nguyên tử mà nâng nó lên một mức kích thích. **Năng lượng kích thích** của một mức là năng lượng của mức ấy tính từ trạng thái cơ bản. Ở Mục 1 và Mục 2, $E_\mathrm{x}$ là năng lượng kích thích của mức mà các va chạm đạt tới.

Ở chân thang mức của thuỷ ngân có ba mức sát nhau, mang tên $6^3P_0$, $6^3P_1$ và $6^3P_2$, lần lượt ở 4,667; 4,886 và $\qty{5.461}{eV}$ [@kramida2026]. Phía trên chúng là mức $6^1P_1$ ở $\qty{6.704}{eV}$. Tập Q2 giải thích các tên gọi; ở đây chỉ năng lượng là đáng kể. Nguyên tử ở một mức kích thích rơi trở xuống và phát ra một photon có năng lượng $h\nu$ bằng độ chênh (@eq:pho-photon-energy). Từ $6^3P_1$ về trạng thái cơ bản, đó là vạch tử ngoại $\qty{253.7}{nm}$. Từ $6^1P_1$, đó là vạch $\qty{184.9}{nm}$, nằm sâu hơn trong vùng tử ngoại. Mức thấp nhất, $6^3P_0$, hoàn toàn không cho vạch nào về trạng thái cơ bản, vì các quy tắc ở Q2 cấm bước nhảy ấy với một photon. Nguyên tử ở mức này giữ năng lượng cho tới khi một va chạm lấy nó đi.

::: figure fig:frh-hg-levels {fig=q1-09-hg-levels width=1}
Các mức thấp nhất của nguyên tử thuỷ ngân, lấy từ Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Một va chạm nâng nguyên tử lên một mức (mũi tên nét đứt), và nguyên tử rơi trở xuống kèm theo một photon (mũi tên nét liền). Bước sóng là bước sóng trong chân không. Giới hạn ion hoá nằm ở $\qty{10.44}{eV}$, cao hơn hẳn đỉnh đầu tiên của dòng điện.
:::

::: example ex:frh-photon (Ánh sáng theo sau một va chạm)
Một electron nâng nguyên tử thuỷ ngân lên mức $6^3P_1$, ở $\qty{4.8865}{eV}$. Nguyên tử rơi về trạng thái cơ bản. Hãy tìm bước sóng của photon, và so sánh nó với bước sóng ứng với $\qty{4.9}{eV}$.

Theo @eq:pho-photon-energy, $\lambda = hc/E_\mathrm{x} = \qty{1239.842}{eV.nm}/\qty{4.8865}{eV} = \qty{253.728}{nm}$. Đây là bước sóng trong chân không. NIST cho $\qty{253.65}{nm}$ trong không khí, ngắn hơn theo chiết suất của không khí, như ở Chương 8. Một khoảng cách đúng bằng $\qty{4.9}{eV}$ sẽ cho $\qty{1239.842}{eV.nm}/\qty{4.9}{eV} = \qty{253.03}{nm}$. Hai giá trị chênh nhau 0,3 phần trăm, nhỏ hơn độ bất định của khoảng cách đo năm 1914.
:::

Chính Franck và Hertz đã thấy mối liên hệ này. Trong bài báo đầu tiên năm 1914, họ nhận xét rằng $h\nu$ của vạch cộng hưởng $\qty{253.6}{nm}$ bằng năng lượng của electron sau khi đi qua $\qty{4.84}{V}$. Họ viết rằng điều này khó có thể là ngẫu nhiên [@franck1914]. Họ cân nhắc khả năng electron trao năng lượng cho ánh sáng ấy mà không ion hoá nguyên tử. Họ vẫn giữ cách hiểu ion hoá, và dự định một phép thử trong thạch anh, chất để tia tử ngoại đi qua. Cuối năm đó, họ nung hơi thuỷ ngân tới khoảng $\qty{150}{°C}$ trong một bình thạch anh và cho electron đi qua [@franck1914b]. Hơi phát ra vạch $\qty{253.6}{nm}$ và không có vạch thuỷ ngân nào khác. Vạch có mặt ở $\qty{6}{V}$ và vắng mặt ở $\qty{4}{V}$. Từ điện áp tới hạn và bước sóng, họ tìm được $h = \qty{6.59e-34}{J.s}$ trong phạm vi 2 phần trăm, thấp hơn giá trị ngày nay 0,5 phần trăm.

Vậy khoảng cách năm 1914 khớp với mức $6^3P_1$ và vạch của nó. Nhưng như phần còn lại của mục này cho thấy, khoảng cách không phải là năng lượng kích thích. Đỉnh đầu tiên cũng không nằm ở $E_\mathrm{x}/e$. Theo @eq:frh-peaks, mọi đỉnh đều mang độ dịch $V_\mathrm{c}$. Với $E_\mathrm{x} = \qty{4.9}{eV}$ và $V_\mathrm{c} = \qty{2}{V}$, đỉnh đầu tiên nằm ở $\qty{6.9}{V}$ và đỉnh thứ năm ở $5 \times 4{,}9 + 2 = \qty{26.5}{V}$. Chỉ hiệu giữa các đỉnh mới khử được $V_\mathrm{c}$.

## Vì sao khoảng cách tăng

Chín đáy của đường cong hiện đại không nằm trên một đường thẳng, @fig:frh-peak-order. Đường thẳng khớp tốt nhất qua chúng có hệ số góc $\qty{4.893}{V}$, nhưng các đáy lệch khỏi nó theo hình chữ U. Chúng nằm trên đường thẳng $\qty{0.22}{V}$ ở $k = 4$, dưới nó $\qty{0.16}{V}$ ở $k = 8$ và lại trên nó $\qty{0.26}{V}$ ở $k = 12$. Độ cong kiểu này có nghĩa là khoảng cách tăng theo bậc. Ba đỉnh năm 1914 khớp với đường thẳng của chúng với hệ số góc $\qty{4.915}{V}$, nhưng ba điểm thì không thể cho thấy độ cong.

::: figure fig:frh-peak-order {fig=q1-09-peak-order width=1}
(a) Các đáy từ thứ 4 đến thứ 12 năm 2006 [@rapior2006] và các đỉnh của Kurve 3 năm 1914 [@franck1914], mỗi bộ với đường thẳng bình phương tối thiểu của nó. (b) Phần dư của các đáy so với đường thẳng, cùng parabol khớp tốt nhất qua chúng. Hình chữ U cho thấy khoảng cách tăng theo bậc.
:::

Mục 1 cho biết lí do. Electron vượt quá $E_\mathrm{x}$ không va vào nguyên tử ngay. Trung bình nó đi thêm một quãng đường tự do trung bình $\ell$, và trên đoạn ấy điện trường vẫn tăng tốc cho nó, @fig:frh-energy-gain. Rapior, Sengstock và Baev dựng một mô hình đơn giản trên hình ảnh này [@rapior2006]. Mỗi bước từ cú va chạm này tới cú va chạm sau gồm đoạn mà điện trường trao $E_\mathrm{x}$, cộng thêm độ dài $\ell$. Trong điện trường đều, năng lượng thu được trên một đơn vị độ dài là $e(V_\mathrm{a} - V_\mathrm{c})/L$. Vậy đoạn thêm $\ell$ cộng năng lượng
$$
\delta_k = \frac{e(V_k - V_\mathrm{c})\,\ell}{L} \approx k E_\mathrm{x}\,\frac{\ell}{L}
$$ {#eq:frh-extra}
vào mỗi bước tại đáy thứ $k$. Tại đáy ấy, $k$ bước vừa lấp đầy khoảng cách giữa hai điện cực: $e(V_k - V_\mathrm{c}) = k(E_\mathrm{x} + \delta_k)$.

::: figure fig:frh-energy-gain {fig=q1-09-energy-gain width=1}
Mô hình của Rapior, Sengstock và Baev, không theo tỉ lệ. (a) Ở đáy thứ nhất, electron vượt quá $E_\mathrm{x}$ và đi thêm một quãng đường tự do trung bình $\ell$. Nó thu thêm $\delta_1$ trước khi va chạm tại lưới. (b) Ở đáy thứ hai, điện trường mạnh gần gấp đôi, nên cùng đoạn $\ell$ cho năng lượng thêm gần gấp đôi. Hình vẽ lấy $\ell/L = 0{,}12$; trong ống thực, tỉ số này gần 0,005.
:::

Mô hình coi mỗi bước như thể tốn $E_\mathrm{x} + \delta_k$. Thực ra nguyên tử nhận đúng $E_\mathrm{x}$, và electron bắt đầu bước tiếp theo với $\delta_k$ sẵn trong tay. Các cú va chạm cũng xảy ra ở những khoảng cách ngẫu nhiên, chứ không đúng bằng $\ell$. Vậy mô hình là một chỉ dẫn, không phải một phép suy ra, và dữ liệu phải kiểm tra nó. Mô hình cho
$$
V_k \approx V_\mathrm{c} + k\,\frac{E_\mathrm{x}}{e} + k^2\,\frac{E_\mathrm{x}}{e}\,\frac{\ell}{L},
$$ {#eq:frh-dips}
và do đó khoảng cách giữa đáy $k - 1$ và đáy $k$ là
$$
\Delta V_k = V_k - V_{k-1} = \frac{E_\mathrm{x}}{e}\left[1 + (2k - 1)\frac{\ell}{L}\right].
$$ {#eq:frh-spacing}
Các hệ thức này đúng khi điện trường giữa catôt và lưới là đều và khi $k\ell \ll L$. Từ đáy này sang đáy sau, khoảng cách tăng thêm $2(E_\mathrm{x}/e)\ell/L$. Nó không chứa $V_\mathrm{c}$, và đường thẳng qua các khoảng cách đạt $E_\mathrm{x}/e$ tại $k = 1/2$.

::: example ex:frh-quadratic (Một parabol qua các đáy năm 2006)
Hãy khớp $V_k = a_0 + a_1k + a_2k^2$ với chín đáy ở @xp:frh-2006, và so kết quả với @eq:frh-dips khi $L = \qty{7}{mm}$.

Phép khớp bình phương tối thiểu cho $a_0 = \qty{0.97(12)}{V}$, $a_1 = \qty{4.516(31)}{V}$ và $a_2 = \qty{0.0236(19)}{V}$. Độ lệch chuẩn của phần dư bây giờ là $\qty{0.034}{V}$, so với $\qty{0.160}{V}$ của đường thẳng. Theo @eq:frh-dips, $a_1 = E_\mathrm{x}/e$ và $a_2 = a_1\ell/L$, nên $\ell/L = a_2/a_1$ và $\ell = \qty{7}{mm} \times 0{,}0236/4{,}516 = \qty{0.0366}{mm}$. Với $\sigma = \qty{2.1e-19}{m^2}$, hơi ở $\qty{170}{°C}$ cho $\ell = \qty{0.0349}{mm}$ theo @eq:frh-free-path. Hai giá trị phù hợp với nhau.

Độ bất định của $a_2/a_1$ cần đến hiệp phương sai của $a_1$ và $a_2$, vì hệ số tương quan của chúng là $-0{,}99$. Có tính hiệp phương sai thì $\ell = \qty{0.0366(33)}{mm}$; bỏ qua nó thì sai số tính ra nhỏ hơn thực tế 7 phần trăm. Giá trị $a_1 = \qty{4.52}{V}$ thấp hơn mọi mức của thuỷ ngân. Lí do là $a_1$ cũng gắn chặt với $a_0$, với hệ số tương quan $-0{,}98$. Các đáy bắt đầu từ $k = 4$, xa $k = 0$, nên một thay đổi nhỏ của độ cong kéo hệ số góc và độ dịch đi cùng nhau. Vị trí của chín đáy ở một nhiệt độ không xác định tốt $E_\mathrm{x}$.
:::

## Thí nghiệm: các khoảng cách ở bốn nhiệt độ

Các khoảng cách khử được độ dịch, và khi đổi nhiệt độ thì $\ell$ thay đổi còn $E_\mathrm{x}$ giữ nguyên. Rapior, Sengstock và Baev đo các khoảng cách ở chín nhiệt độ. Hình 7 của họ cho thấy bốn trong số đó, và bài thí nghiệm này khớp bốn nhiệt độ ấy.

::: lab lab:frh-spacing (Quãng đường tự do trung bình từ khoảng cách giữa các đáy) {kind=data data=rapior2006}
*Mục đích.* Tìm $E_\mathrm{x}$ và quãng đường tự do trung bình $\ell$ ở mỗi nhiệt độ trong bốn nhiệt độ, từ khoảng cách giữa các đáy. Sau đó tìm tiết diện $\sigma$ của các va chạm kích thích.

*Dữ liệu.* Tệp `data/Q1/rapior2006/extract/fig7-spacings.csv` cho các khoảng cách $\Delta V_k$ ở 145, 160, 175 và $\qty{190}{°C}$ [@rapior2006]. Chúng được đọc từ hình đã công bố với độ chính xác cỡ $\qty{0.005}{V}$; không số nào là mô phỏng. Bốn nhiệt độ lần lượt cho 3, 4, 8 và 7 khoảng cách.

*Phân tích.*

1. Với mỗi nhiệt độ, khớp đường thẳng $\Delta V_k = A + Sk$ bằng phương pháp bình phương tối thiểu. Theo @eq:frh-spacing, giá trị của nó tại $k = 1/2$ là $E_\mathrm{x}/e$, còn hệ số góc là $S = 2(E_\mathrm{x}/e)\,\ell/L$.
2. Tính $\ell = LS/(2E_\mathrm{x}/e)$ với $L = \qty{7}{mm}$ và $E_\mathrm{x} = \qty{4.67}{eV}$.
3. Tính áp suất hơi $p$ theo công thức ở @ex:frh-free-path và mật độ $n = p/(k_\mathrm{B}T)$. Theo @eq:frh-free-path, ở mỗi nhiệt độ $\sigma = 1/(n\ell)$. Sau đó khớp $1/\ell = \sigma n$, một đường thẳng qua gốc toạ độ, với bốn điểm.

*Kết quả.* @tbl:frh-spacing-fits cho các kết quả khớp. Mỗi sai số chuẩn lấy từ độ tản mạn của các điểm quanh đường thẳng của chính chúng.

| $T$ (°C) | số khoảng cách | $S$ (V) | $\Delta V_{1/2}$ (V) | $\ell$ (mm) | $\sigma$ ($10^{-19}\ \mathrm{m^2}$) |
|---|---|---|---|---|---|
| 145 | 3 | 0,089(13) | 4,651(48) | 0,0667 | 2,72 |
| 160 | 4 | 0,0479(34) | 4,685(20) | 0,0359 | 2,90 |
| 175 | 8 | 0,0380(34) | 4,585(25) | 0,0285 | 2,17 |
| 190 | 7 | 0,0200(57) | 4,608(44) | 0,0150 | 2,54 |

: Đường thẳng qua các khoảng cách ở mỗi nhiệt độ, quãng đường tự do trung bình suy từ hệ số góc của nó, và tiết diện, với $L = \qty{7}{mm}$ và $E_\mathrm{x} = \qty{4.67}{eV}$. {#tbl:frh-spacing-fits}

Lò càng nóng thì hệ số góc càng nhỏ, vì hơi đặc hơn cho $\ell$ ngắn hơn, @fig:frh-spacing. Bốn giá trị $\Delta V_{1/2}$ có trung bình $\qty{4.632}{V}$ và độ lệch chuẩn $\qty{0.045}{V}$, nên $E_\mathrm{x}/e = \qty{4.63(2)}{V}$. Giá trị này gần mức $6^3P_0$ ở $\qty{4.667}{eV}$ và thấp hơn hẳn mức $6^3P_1$ ở $\qty{4.886}{eV}$. Đường thẳng qua gốc toạ độ cho $\sigma = \qty{2.5e-19}{m^2}$. Từ cả chín nhiệt độ, bài báo tìm được $\qty{4.65(3)}{V}$ và $\sigma = \qty{2.1(1)e-19}{m^2}$, và gọi $6^3P_0$ là mức mà electron kích thích.

*Điều còn ngờ.* Phần lời của bài báo cho $L = \qty{7}{mm}$, nhưng Bảng I của nó lại suy ra từ $L = \qty{10}{mm}$. Vì $\ell$ tăng theo $L$, cách chọn ấy cho $\sigma = \qty{1.74e-19}{m^2}$. Phép khớp ở $\qty{145}{°C}$ chỉ dựa trên ba điểm, nên hệ số góc của nó bất định tới 15 phần trăm. Nhiệt độ của hơi có thể khác nhiệt độ của lò. Và ống kích thích cả ba mức thấp, mỗi mức một phần, trong khi phép khớp cho chung một năng lượng. Dữ liệu cho phép hiểu đó là mức $6^3P_0$, nhưng không buộc phải hiểu như vậy.
:::

::: figure fig:frh-spacing {fig=q1-09-spacing width=1}
(a) Khoảng cách giữa các đáy ở bốn nhiệt độ, lấy từ Hình 7 của Rapior, Sengstock và Baev [@rapior2006], với đường thẳng bình phương tối thiểu của mỗi nhiệt độ kéo dài về $k = 1/2$. (b) Quãng đường tự do trung bình tính từ hệ số góc của mỗi đường thẳng, với $L = \qty{7}{mm}$ (các chấm). Đường liền là @eq:frh-free-path với $\sigma = \qty{2.49e-19}{m^2}$ từ phép khớp, còn đường nét đứt dùng giá trị $\qty{2.1e-19}{m^2}$ của bài báo.
:::

Vậy va chạm và ánh sáng kể cùng một câu chuyện. Mức $6^3P_1$ cho vạch mà Franck và Hertz thấy năm 1914. Khoảng cách trong ống hiện đại chỉ về một năng lượng gần mức $6^3P_0$. Cả hai đều gần $\qty{4.9}{eV}$, và độ tăng chậm của khoảng cách đo được electron bay xa bao nhiêu trước khi trao năng lượng đi.

::: check chk:frh-meaning
1. Một photon của vạch $\qty{184.9}{nm}$ mang năng lượng bao nhiêu? Một electron đã rơi qua $\qty{5.5}{V}$ có thể trao năng lượng ấy cho nguyên tử không?
2. Lấy $\ell/L = 0{,}005$ trong @eq:frh-spacing. Khoảng cách giữa đáy 9 và đáy 10 lớn hơn khoảng cách giữa đáy 1 và đáy 2 bao nhiêu phần trăm?
3. Lò được nâng từ $\qty{160}{°C}$ lên $\qty{190}{°C}$. Hệ số góc $S$ của các khoảng cách tăng hay giảm, và vì sao?
:::
