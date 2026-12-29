---
title: Bài tập
source: content/Q2-quantum-mechanics/13-transitions/exercises.md
source_hash: "c835018c"
translator: agent
reviewed_by: ""
---

Bài mức 1 dùng một ý của một mục, bài mức 2 nối hai hoặc ba ý. Bài mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương. Các đường cong trong bài tập được tính ra, trừ khi có ghi nguồn. Với proton hãy dùng $\qty{42.58}{MHz/T}$, với electron $\qty{28.0}{GHz/T}$ (@tbl:spn-gamma).

## Hai trạng thái

::: exercise exr:tdp-read (Ba đường cong, một cú đẩy) {level=1 kind=data}
@fig:tdp-ex-curves cho thấy xác suất của trạng thái 2 với ba tần số của một cú đẩy. Cú đẩy luôn có cùng độ mạnh. (a) Đường nào thuộc về cộng hưởng? (b) Đọc giá trị lớn nhất và thời điểm của cực đại đầu tiên trên mỗi đường. Tính $\Omega$ từ mỗi đường. (c) Tìm độ lệch tần số của các đường B và C, theo kilôhéc. (d) Với đường C, có người đẩy mạnh gấp đôi. Bây giờ giá trị lớn nhất và thời điểm của cực đại đầu tiên là bao nhiêu?
:::

::: figure fig:tdp-ex-curves {fig=q2-13-ex-curves width=0.9}
Xác suất của trạng thái 2 theo thời gian với ba tần số của cùng một cú đẩy. Dùng cho @exr:tdp-read.
:::

::: exercise exr:tdp-hold (Giữ nguyên tử nitơ lại) {level=2 kind=computation}
Nguyên tử nitơ của @ex:tdp-ammonia bắt đầu ở phía trên. Một điện trường $\mathcal{E}$ dọc theo trục làm năng lượng ở hai chỗ chênh nhau $2d\mathcal{E}$, với $d = \qty{4.92e-30}{C.m}$. (a) Trong điện trường nào thì chỉ một phần mười xác suất sang bên kia? (b) Khi đó việc chuyển sang mất bao lâu? (c) Không khí khô bị đánh thủng ở khoảng $\qty{3}{MV/m}$. Với điện trường này, phần sang bên kia là bao nhiêu? (d) Điện trường có làm nguyên tử nitơ chậm lại không?
:::

::: exercise exr:tdp-who-pays (Ai trả cho mức trên?) {level=2 kind=derivation}
Với một liên kết không đổi, hệ bắt đầu ở trạng thái 1. Về sau, người ta tìm thấy nó ở trạng thái 2 với xác suất $P_2$, và trạng thái 2 nằm cao hơn $\hbar\omega_0$. (a) Chứng minh rằng năng lượng trung bình là
$$ \langle E\rangle = E_1|c_1|^2 + E_2|c_2|^2 + \hbar\Omega\,\mathrm{Re}(c_1^*c_2) . $$
(b) Toán tử $\hat{H}$ không thay đổi theo thời gian. Vậy tại mỗi lúc $\langle E\rangle$ bằng bao nhiêu? (c) Số hạng thứ ba bằng bao nhiêu khi $P_2$ đạt giá trị lớn nhất và $\omega_0 = \Omega$? (d) Một cú đẩy đúng cộng hưởng lật một hạt nhân, và nó kết thúc ở mức trên. Cú đẩy lại được tắt đi. Lần này ai đã trả năng lượng $\hbar\omega_0$?
:::

## Spin và từ trường

::: exercise exr:tdp-electron (Lật một electron) {level=1 kind=computation}
Spin của một electron ở trong từ trường $\qty{0.35}{T}$. (a) Cú đẩy cần tần số nào, và sóng dài bao nhiêu? (b) Từ trường quay là $\qty{0.10}{mT}$. Lật spin mất bao lâu? (c) Trong thời gian đó, mũi tên chạy bao nhiêu vòng quanh từ trường mạnh? (d) Cộng hưởng rộng bao nhiêu, theo héc và theo tesla?
:::

::: exercise exr:tdp-earth (Một cộng hưởng trong từ trường Trái Đất) {level=2 kind=estimation}
Các proton trong một chai nước ở trong từ trường Trái Đất, $\qty{50}{\micro T}$. Một cuộn dây tạo ra một từ trường xoay chiều dọc theo một đường thẳng, với biên độ $\qty{20}{\micro T}$. (a) Tần số của cộng hưởng là bao nhiêu? Bạn có thể nghe được âm này. (b) Một xung $180°$ dài bao lâu, và nó chứa bao nhiêu chu kì của cú đẩy? (c) Ước lượng phần lớn nhất mà cú quay sai chiều chuyển đi được. (d) Một máy chụp có $\qty{1.5}{T}$. Vì sao ở đó không ai lo về cú quay sai chiều?
:::

::: exercise exr:tdp-nuclei (Ba hạt nhân) {level=2 kind=data}
Bảng cho các cộng hưởng lấy từ bài báo năm 1939 [@rabi1939], và @fig:tdp-ex-nuclei vẽ chúng ra.

| Hạt nhân | Spin | Tần số (MHz) và từ trường (T) |
| --- | --- | --- |
| liti 6 | 1 | 1.714 ở 0.2742; 2.127 ở 0.3405; 2.193 ở 0.3506 |
| liti 7 | $\frac32$ | 2.113 ở 0.1278; 3.517 ở 0.2133; 5.611 ở 0.3399; 6.587 ở 0.3992 |
| flo 19 | $\frac12$ | 4.204 ở 0.1053; 5.634 ở 0.1407; 7.799 ở 0.1949 |

: Cộng hưởng của ba hạt nhân [@rabi1939]. {#tbl:tdp-ex-nuclei}

(a) Vì sao các điểm của một hạt nhân phải nằm trên một đường thẳng đi qua gốc? (b) Tìm tần số ứng với mỗi tesla cho từng hạt nhân. (c) Mômen lớn nhất dọc theo từ trường là $\mu = Ihf/B_0$, trong đó $I$ là spin. Tìm nó theo đơn vị manheton hạt nhân, $\qty{5.051e-27}{J/T}$. (d) Một chùm liti florua bay qua một từ trường $\qty{0.250}{T}$. Ở những tần số nào chùm yếu đi? (e) Các con số của liti 7 lấy từ hai phân tử khác nhau. Vì sao việc chúng khớp nhau lại quan trọng?
:::

::: figure fig:tdp-ex-nuclei {fig=q2-13-ex-nuclei width=0.9}
Tần số của cộng hưởng theo từ trường tĩnh với ba hạt nhân [@rabi1939]. Đường gạch là của một proton. Dùng cho @exr:tdp-nuclei.
:::

::: exercise exr:tdp-loop (Vòng dây phải dài bao nhiêu?) {level=2 kind=computation}
Bạn chuẩn bị một thí nghiệm như của Rabi. Hạt nhân có spin $\frac12$ và mômen bằng một manheton hạt nhân. Vòng dây tạo ra một từ trường xoay chiều dọc theo một đường thẳng với biên độ $\qty{1.0}{mT}$. Các phân tử bay với $\qty{1000}{m/s}$. (a) Hạt nhân này có bao nhiêu megahéc mỗi tesla? (b) Vòng dây phải dài bao nhiêu để lật được các hạt nhân? (c) Cộng hưởng rộng bao nhiêu, theo héc và theo tesla? (d) Bạn chỉ có chỗ cho một vòng dây dài bằng nửa. Bạn có thể làm gì?
:::

## Xung

::: exercise exr:tdp-fringes (Đọc một hệ vân) {level=2 kind=data}
Một chùm nguyên tử xesi đi qua hai nửa xung ngắn. @fig:tdp-ex-fringes cho thấy phần nguyên tử ở trạng thái 2 theo tần số của cú đẩy. (a) Đọc khoảng cách giữa các vân, và tìm thời gian giữa hai xung. (b) Các nguyên tử bay với $\qty{250}{m/s}$. Hai chỗ có xung cách nhau bao xa? (c) Vân giữa rộng bao nhiêu ở nửa chiều cao, tính theo phần của $\qty{9.19}{GHz}$? (d) Trong một chùm thật, tốc độ tản ra 10 phần trăm về cả hai phía. Vân nào vẫn nét, và từ vân nào trở đi thì hệ vân nhoè hết?
:::

::: figure fig:tdp-ex-fringes {fig=q2-13-ex-fringes width=0.9}
Xác suất của trạng thái 2 sau hai nửa xung, theo độ chênh của tần số so với $\qty{9192631770}{Hz}$. Dùng cho @exr:tdp-fringes.
:::

::: exercise exr:tdp-echo (Tiếng vọng của spin) {level=3 kind=derivation}
Từ trường mạnh trong một nam châm không như nhau ở mọi chỗ. Sau một xung $90°$, các mũi tên của những proton chạy tách nhau ra, và tín hiệu tắt đi. Năm 1950, Erwin Hahn tìm ra cách đưa nó trở lại [@hahn1950]. Sau thời gian $T$, ông cho một xung thứ hai. Trong phiên bản của ta, đó là một xung $180°$ quanh trục $x$, @fig:tdp-ex-echo. (a) Trong một từ trường $\qty{1.5}{T}$, hai chỗ khác nhau một phần triệu. Trong $\qty{10}{ms}$, hai mũi tên của chúng lệch nhau một góc bao nhiêu? (b) Một mũi tên nằm trên xích đạo, ở góc $\varphi$ tính từ trục $x$. Nó ở đâu sau khi quay $180°$ quanh $x$? (c) Chứng minh rằng mọi mũi tên gặp lại nhau vào lúc $2T$, dù độ lệch tần số của chúng là bao nhiêu. (d) Tiếng vọng không chữa được loại lộn xộn nào?
:::

::: figure fig:tdp-ex-echo {fig=q2-13-ex-echo width=1}
Bốn mũi tên trên xích đạo, nhìn từ trên xuống trong hệ quy chiếu quay. (a) Sau xung thứ nhất. (b) Sau thời gian $T$. Các mũi tên đã tách nhau ra. (c) Sau khi quay $180°$ quanh $x$. (d) Vào lúc $2T$. Dùng cho @exr:tdp-echo.
:::

## Cú đẩy yếu

::: exercise exr:tdp-shapes (Bốn cách đẩy) {level=2 kind=context}
Một hạt ở trạng thái thấp nhất của một lò xo có chu kì $T_0$. @fig:tdp-ex-shapes vẽ bốn cú đẩy. Tất cả đều có cùng xung lượng toàn phần $p$ và đều yếu. (a) Sắp xếp chúng theo xác suất tìm thấy hạt ở trạng thái kế tiếp sau đó. (b) Tính xác suất này cho cú đẩy C, so với cú đẩy A. (c) Giải thích cú đẩy D mà không dùng công thức. (d) Phải đổi khoảng cách giữa hai cái gõ trong D ra sao để được nhiều như trong A? (e) Một viên bi gắn vào lò xo có cho cùng thứ tự không?
:::

::: figure fig:tdp-ex-shapes {fig=q2-13-ex-shapes width=1}
Bốn lực theo thời gian, theo đơn vị chu kì $T_0$ của lò xo. Cả bốn có cùng diện tích. (A) Một cái gõ. (B) Một cú đẩy đều trong một chu kì. (C) Một cú đẩy đều trong nửa chu kì. (D) Hai cái gõ, mỗi cái mạnh bằng nửa, cách nhau nửa chu kì. Dùng cho @exr:tdp-shapes.
:::

::: exercise exr:tdp-limit (Bậc một sai bao nhiêu?) {level=2 kind=derivation}
So sánh $(\Omega t/2)^2$ với $\sin^2(\Omega t/2)$. (a) Dùng $\sin x \approx x - x^3/6$, và chứng minh rằng $P$ của bậc một lớn quá một phần là $P/3$. (b) Bạn chấp nhận sai số 1 phần trăm. $P$ được lớn tới đâu, và $\Omega t$ được lớn tới đâu? (c) Ở xa cộng hưởng, bậc một cho $\Omega^2\sin^2(\delta t/2)/\delta^2$. Với $\delta = 20\,\Omega$ thì độ lớn là đúng. Nhưng tần số của dao động chính xác lớn hơn một chút. Sau bao lâu thì hai công thức dao động ngược nhau?
:::

::: exercise exr:tdp-tritium (Một hạt nhân thay đổi đột ngột) {level=2 kind=computation}
Trong nguyên tử triti, hạt nhân có điện tích 1. Nó phân rã và phóng ra một electron nhanh. Một khoảnh khắc sau, hạt nhân có điện tích 2, và nguyên tử là một ion heli 3. Electron còn lại, ở 1s, không kịp chuyển động. (a) Electron nhanh có tốc độ vào cỡ $\qty{4.4e7}{m/s}$. So sánh thời gian nó đi hết một $a_0$ với $\hbar/\qty{40.8}{eV}$, trong đó $\qty{40.8}{eV}$ là bước đầu tiên của ion. (b) Trạng thái cũ là một tổng của các trạng thái mới. Chứng minh rằng electron ở trạng thái 1s mới với xác suất $(16\sqrt2/27)^2 = 0{,}70$. (c) Độ chồng phủ với trạng thái 2s mới, tính theo cùng cách, là $-\frac12$. Còn lại phần nào cho tất cả các trạng thái khác? (d) Vì sao không thể tìm thấy electron ở 2p?
:::

## Nhiều trạng thái cuối

::: exercise exr:tdp-wire (Nhanh hơn, nhanh hơn nữa) {level=2 kind=derivation}
Một electron rò vào một dây dẫn dài, có chiều dài $L$, như trong @ex:tdp-wire. (a) Chứng minh rằng tốc độ rò là $\Gamma = 2w^2L/(\hbar^2v)$. (b) Năng lượng của electron, tính từ đáy của dây, được làm lớn gấp bốn lần, còn $w$ giữ nguyên. Tốc độ rò thay đổi ra sao? (c) Một dây thứ hai được đặt ở phía bên kia. Liên kết với nó mạnh gấp đôi. Thời gian sống thay đổi ra sao, và phần electron nào kết thúc trong dây thứ hai? (d) Khi $v \to 0$, công thức cho một tốc độ rò vô hạn. Điều kiện nào của quy tắc vàng không được thoả mãn ở đó?
:::

::: exercise exr:tdp-read-band (Đọc một sự phân rã) {level=2 kind=data}
@fig:tdp-ex-band cho thấy xác suất để một trạng thái vẫn còn đó. Nó nằm ở giữa một dải mức rộng, với khoảng cách đều và liên kết như nhau. (a) Đọc thời gian sống. (b) Đọc thời điểm mà trạng thái bắt đầu quay về, và tìm khoảng cách giữa các mức. (c) Tìm liên kết $w$. (d) Liên kết được làm yếu đi, chỉ còn một nửa. Điều gì xảy ra với thời gian sống và thời gian trở về? Có còn một sự phân rã rõ ràng không?
:::

::: figure fig:tdp-ex-band {fig=q2-13-ex-band width=0.9}
Xác suất để trạng thái đầu vẫn còn đó, với một dải 200 mức. Dùng cho @exr:tdp-read-band.
:::

## Ánh sáng

::: exercise exr:tdp-steps (Được phép hay bị cấm?) {level=1 kind=context}
(a) Những bước nào sau đây của hiđrô có thể xảy ra bằng cách phát ra một photon qua cú đẩy của @eq:tdp-dipole: 3s → 1s, 3s → 2p, 4p → 1s, 4f → 2p, 4d → 3p, 2s → 1s? (b) Một nguyên tử ở 4f. Nó đi xuống trạng thái cơ bản theo đường nào, và phát ra bao nhiêu photon? (c) Ánh sáng có điện trường dọc theo $z$ chiếu vào các nguyên tử ở 1s. Chúng có giá trị $m_l$ nào sau khi đã lên 2p? (d) Các nguyên tử nằm ở 2s có thể đi theo đường nào?
:::

::: exercise exr:tdp-two-ways (Hai đường xuống từ 3p) {level=2 kind=computation}
Một nguyên tử hiđrô ở 3p với $m_l = 0$ có thể rơi xuống 1s hoặc 2s. Các độ dài là $z_{21}^2 = 0{,}0890\,a_0^2$ và $3{,}131\,a_0^2$. (a) Tính hai tốc độ từ @eq:tdp-spontaneous. (b) Độ dài thứ hai lớn hơn nhiều, nhưng tốc độ thứ hai lại nhỏ hơn. Vì sao? (c) Tìm thời gian sống của 3p. (d) Phần nguyên tử nào phát ra ánh sáng đỏ? Sau đó điều gì xảy ra với các nguyên tử này?
:::

::: exercise exr:tdp-ion-light (Cũng trạng thái ấy trong một ion heli) {level=2 kind=derivation}
Ion He⁺ có một electron và điện tích hạt nhân $Z = 2$. (a) $\omega_0$ và $z_{21}$ của bước từ 2p xuống 1s phụ thuộc vào $Z$ ra sao? (b) Chứng minh rằng tốc độ tăng như $Z^4$, và tìm thời gian sống cho He⁺. (c) Bước sóng của ánh sáng là bao nhiêu? (d) Độ rộng của vạch, so với tần số của nó, phụ thuộc vào $Z$ ra sao?
:::

::: exercise exr:tdp-half (Vì sao laser cần mức thứ ba) {level=3 kind=derivation}
Ánh sáng mạnh chiếu trong một thời gian dài vào các nguyên tử có hai mức. Nó đẩy chúng lên và xuống với cùng tốc độ $R$. Các nguyên tử ở mức trên còn tự rơi xuống với tốc độ $A$. (a) Viết ra phần $P$ của mức trên thay đổi theo thời gian như thế nào. (b) Chứng minh rằng nó dừng lại ở $P = R/(2R + A)$. (c) Có bao giờ loại ánh sáng này đưa được nhiều nguyên tử vào mức trên hơn vào mức dưới không? (d) Bây giờ có thêm mức thứ ba, mức 3, nằm trên cả hai. Ánh sáng nâng nguyên tử từ 1 lên 3. Từ 3 chúng rơi ngay xuống 2, và từ 2 xuống 1 chậm rãi với tốc độ $A$. Cần $R$ nào để có nhiều nguyên tử ở 2 hơn ở 1? (e) Một xung $180°$ đưa *tất cả* nguyên tử lên mức trên. Vì sao điều này không mâu thuẫn với (c)?
:::

::: exercise exr:tdp-lamp (Vì sao nguyên tử không dao động dưới ánh đèn) {level=2 kind=estimation}
Một nguyên tử ở 2p rơi xuống với tốc độ $A = \qty{6.3e8}{s^{-1}}$. Nó chỉ dao động được giữa 1s và 2p nếu $\Omega$ ít nhất lớn bằng $A$. (a) Cần biên độ nào của điện trường? (b) Cường độ của ánh sáng là $\frac12\varepsilon_0c\,\mathcal{E}_0^2$. Ở đây nó bằng bao nhiêu? (c) Một ngọn đèn mạnh cho $\qty{1000}{W/m^2}$, trải đều trên $\qty{3e15}{Hz}$. Bao nhiêu trong số đó rơi vào vạch rộng $\qty{100}{MHz}$? (d) $A$ lớn gấp bao nhiêu lần $\Omega$ của ngọn đèn?
:::
