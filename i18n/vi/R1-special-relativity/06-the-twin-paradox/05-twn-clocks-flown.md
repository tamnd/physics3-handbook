---
title: "Những đồng hồ đi xa: Hafele và Keating, các muon trong vòng, GPS"
source: content/R1-special-relativity/06-the-twin-paradox/05-twn-clocks-flown.md
source_hash: "3dc03788"
translator: agent
reviewed_by: ""
---

Chưa có người song sinh nào bay tới một ngôi sao. Dù vậy, đã có những đồng hồ đi xa rồi trở về, và có những đồng hồ được so sánh với nhau mà không cần trở về. Mục này xét ba trường hợp: các đồng hồ nguyên tử bay vòng quanh Trái Đất năm 1971, các muon chạy vòng trong một vòng lưu trữ, và các đồng hồ trên vệ tinh GPS. Trong mỗi trường hợp, thời gian riêng của một đường vũ trụ quyết định số chỉ của đồng hồ.

## Đồng hồ bay vòng quanh Trái Đất

Một đồng hồ trên máy bay chở khách chuyển động với tốc độ khoảng \qty{250}{m/s}. Theo @eq:pst-gamma-small, nó chạy chậm đi $\beta^2/2 = 3{,}5 \times 10^{-13}$, khoảng \qty{30}{ns} mỗi ngày. Một đồng hồ nguyên tử xesi giữ giờ chính xác tới vài nanô giây mỗi ngày, nên hiệu ứng này đo được. Có hai điều làm phép tính không đơn giản như trong @sec:twn-twins.

Thứ nhất, mặt đất không phải là một hệ quy chiếu quán tính, vì Trái Đất tự quay. Thay vào đó ta dùng hệ quy chiếu gắn với tâm Trái Đất, với các trục không quay theo Trái Đất. Tâm Trái Đất chuyển động quanh Mặt Trời, nhưng trong vài ngày và ở gần Trái Đất, hệ quy chiếu này dùng được như một hệ quy chiếu quán tính. Trong hệ ấy, đồng hồ trên mặt đất cũng chuyển động.

Thứ hai, hấp dẫn làm thay đổi nhịp của đồng hồ. Một đồng hồ ở cao hơn một đồng hồ khác một độ cao $h$ thì chạy nhanh hơn một lượng $gh/c^2$. Chương 12 tìm ra điều này từ nguyên lí tương đương; ở đây ta coi nó là đã biết. Ở độ cao \qty{10}{km}, $gh/c^2 = 1{,}1 \times 10^{-12}$, gấp ba lần hiệu ứng của tốc độ.

::: derivation der:twn-flight (Thời gian mà một đồng hồ bay vòng quanh Trái Đất nhanh thêm)
Cho một máy bay bay dọc xích đạo ở độ cao $h$ với tốc độ $v$ so với mặt đất, với $v > 0$ khi bay về phía đông. Trong hệ quy chiếu của tâm, mặt đất ở xích đạo chuyển động về phía đông với tốc độ $u = R\Omega$, trong đó $R$ là bán kính Trái Đất và $\Omega$ là tốc độ góc tự quay của nó. Máy bay chuyển động với tốc độ $u + v$, và ta bỏ qua phần tốc độ nhỏ $h\Omega$ mà độ cao đem lại.

Với tốc độ nhỏ hơn $c$ rất nhiều, một đồng hồ có tốc độ $w$ chạy với nhịp $\sqrt{1 - w^2/c^2} \approx 1 - w^2/2c^2$. Đồng hồ trên mặt đất chạy với nhịp $1 - u^2/2c^2$, còn đồng hồ trên máy bay chạy với nhịp $1 - (u + v)^2/2c^2$. Hiệu hai nhịp là

$$
-\frac{(u + v)^2 - u^2}{2c^2} = -\frac{2uv + v^2}{2c^2} .
$$

Hấp dẫn cộng thêm $gh/c^2$ vào nhịp của đồng hồ trên máy bay. Một chuyến bay kéo dài $\tau_0$ trên mặt đất làm cho đồng hồ được mang bay nhanh thêm

$$
\Delta\tau = \left[\frac{gh}{c^2} - \frac{2uv + v^2}{2c^2}\right]\tau_0 .
$$ {#eq:twn-flight}

Ở mức chính xác này, đo $\tau_0$ bằng đồng hồ nào cũng được. Hafele và Keating đã viết đúng phương trình này, với $u = R\Omega$ [@hafele1972a].
:::

Dấu của $v$ là quan trọng. Khi bay về phía đông, máy bay cộng tốc độ của nó vào tốc độ của mặt đất, nên đồng hồ được mang bay chạy chậm hơn đồng hồ trên mặt đất. Khi bay về phía tây, máy bay lấy bớt tốc độ đi, và đồng hồ được mang bay chạy nhanh hơn. Trong hệ quy chiếu của tâm, đồng hồ trên mặt đất mới là người du hành, còn máy bay bay về phía tây gần với trạng thái đứng yên hơn.

::: example ex:twn-equator (Một chuyến bay vòng quanh xích đạo)
*Bài toán.* Một máy bay bay vòng quanh xích đạo với tốc độ \qty{250}{m/s} so với mặt đất, ở độ cao \qty{10}{km}. Lấy $R = \qty{6378}{km}$, $\Omega = \qty{7.292e-5}{rad/s}$ và $g = \qty{9.8}{m/s^2}$. Tìm thời gian mà đồng hồ được mang bay nhanh thêm trong chuyến về phía đông và trong chuyến về phía tây.

*Lời giải.* Mặt đất chuyển động với tốc độ $u = R\Omega = 6{,}378 \times 10^6 \times 7{,}292 \times 10^{-5} = \qty{465.1}{m/s}$. Một vòng mất $\tau_0 = 2\pi R/v = \qty{1.6030e5}{s}$, tức là 44,5 giờ. Với $2c^2 = \qty{1.79751e17}{m^2/s^2}$, số hạng của tốc độ khi bay về phía đông là

$$
\frac{2uv + v^2}{2c^2} = \frac{232\,550 + 62\,500}{1.79751 \times 10^{17}} = 1.6414 \times 10^{-12} .
$$

Qua một vòng, nó cho $1{,}6414 \times 10^{-12} \times 1{,}6030 \times 10^5 = \qty{2.6312e-7}{s}$, tức là chậm đi \qty{263.1}{ns}. Khi bay về phía tây, $v = \qty{-250}{m/s}$, và số hạng ấy là $(-232\,550 + 62\,500)/(1{,}79751 \times 10^{17}) = -9{,}460 \times 10^{-13}$. Như thế là nhanh thêm \qty{151.6}{ns} sau một vòng. Hấp dẫn cho

$$
\frac{gh}{c^2}\,\tau_0 = \frac{9.8 \times 10^4}{8.98755 \times 10^{16}} \times 1.6030 \times 10^5 = \qty{1.748e-7}{s} ,
$$

tức là nhanh thêm \qty{174.8}{ns} theo cả hai chiều. Chuyến về phía đông kết thúc ở $-263{,}1 + 174{,}8 = \qty{-88.3}{ns}$, còn chuyến về phía tây ở $151{,}6 + 174{,}8 = \qty{326.4}{ns}$.

*Kiểm tra.* Hai chuyến bay chênh nhau $4uv\,\tau_0/2c^2$, bằng $2 \times 232\,550/(1{,}79751 \times 10^{17}) \times 1{,}6030 \times 10^5 = \qty{4.148e-7}{s}$, đúng bằng khoảng cách giữa $-263{,}1$ và $151{,}6$ ns.
:::

## Các chuyến bay năm 1971

Tháng 10 năm 1971, Joseph Hafele và Richard Keating mang bốn đồng hồ xesi bay vòng quanh thế giới trên các máy bay chở khách, lần đầu về phía đông, rồi về phía tây [@hafele1972a; @hafele1972b]. Trước và sau mỗi chuyến, họ so các đồng hồ ấy với các đồng hồ của Đài Thiên văn Hải quân Hoa Kì ở Washington. Chuyến về phía đông bắt đầu ngày 4 tháng 10 và kéo dài 65,4 giờ, trong đó 41,2 giờ trên không. Chuyến về phía tây bắt đầu ngày 13 tháng 10 và kéo dài 80,3 giờ, trong đó 48,6 giờ trên không. Các máy bay không bay dọc xích đạo, cũng không bay ở một độ cao và một tốc độ cố định. Vì vậy, dự đoán lấy lộ trình đã ghi lại của từng chuyến bay rồi cộng @eq:twn-flight dọc theo lộ trình ấy, với $R\Omega\cos\lambda$ là tốc độ của mặt đất ở vĩ độ $\lambda$.

| Thời gian nhanh thêm, ns | Phía đông | Phía tây |
| --- | --- | --- |
| Dự đoán, hấp dẫn | $144 \pm 14$ | $179 \pm 18$ |
| Dự đoán, tốc độ | $-184 \pm 18$ | $96 \pm 10$ |
| Dự đoán, tổng | $-40 \pm 23$ | $275 \pm 21$ |
| Đo được, trung bình của bốn đồng hồ | $-59 \pm 10$ | $273 \pm 7$ |

Các dự đoán lấy từ bài báo thứ nhất, còn các giá trị đo được lấy từ bài báo thứ hai. Sai số của các giá trị đo được là độ tản mạn giữa bốn đồng hồ. Một giá trị âm nghĩa là các đồng hồ được mang bay chỉ ít hơn các đồng hồ ở Đài Thiên văn Hải quân. @fig:twn-flights cho thấy từng đồng hồ so với các dự đoán.

::: figure fig:twn-flights {fig=r1-06-flights width=0.75}
Các chuyến bay năm 1971, tính bằng số nanô giây mà các đồng hồ được mang bay nhanh thêm. Với mỗi chuyến, các chấm nhỏ là bốn đồng hồ, còn vạch ghi "đo được" là giá trị trung bình của chúng cùng độ tản mạn. Vạch ghi "dự đoán" là tổng các tác dụng dự đoán của hấp dẫn và của tốc độ, cùng sai số của nó. Đường đứt nét là tác dụng chỉ do hấp dẫn. Chuyến về phía đông nằm phía dưới đường ấy và chuyến về phía tây nằm phía trên nó, do tác dụng của tốc độ.
:::

Nếu chỉ có tác dụng của hấp dẫn, cả hai nhóm đồng hồ đều nhanh thêm, 144 và 179 ns. Các đồng hồ bay về phía đông lại chậm đi 59 ns. Vậy tốc độ đã lấy đi của chúng khoảng 200 ns, như @eq:twn-flight dự đoán. Các đồng hồ bay về phía tây nhanh thêm 273 ns, hơn phần do hấp dẫn khoảng 100 ns. Cả hai kết quả đều khớp với dự đoán trong phạm vi sai số. Các tác giả gọi chúng là "unambiguous empirical resolution of the famous clock paradox with macroscopic clocks" (lời giải thực nghiệm không thể hiểu sai của nghịch lí đồng hồ nổi tiếng, bằng những đồng hồ vĩ mô) [@hafele1972b]. Trong hệ quy chiếu của tâm, đồng hồ ở Đài Thiên văn Hải quân chuyển động về phía đông với tốc độ khoảng \qty{360}{m/s}. Các đồng hồ bay về phía tây chuyển động chậm hơn nó và trở về già hơn, giống như người song sinh quán tính.

## Các muon trong vòng như một cặp song sinh

Vòng lưu trữ của @sec:tdl-storage-ring cho một cặp song sinh gọn gàng hơn [@bailey1977]. Một muon đứng yên trong phòng thí nghiệm, tại một điểm của vòng, là người ở nhà. Một muon trong vòng đi qua nó mỗi vòng một lần. Chu vi vòng là \qty{44}{m}, và các muon chuyển động với tốc độ gần bằng $c$, nên một vòng mất \qty{146.9}{ns} trong phòng thí nghiệm. Với $\gamma = 29{,}33$, một muon trong vòng già thêm $146{,}9/29{,}33 = \qty{5.008}{ns}$ sau mỗi vòng.

Mỗi vòng là một lần gặp lại. Ở mỗi lần gặp lại, muon trong vòng trẻ hơn, và nó tụt lại cùng một lượng \qty{141.9}{ns} sau mỗi vòng. Sau 440 vòng, muon đứng yên già thêm \qty{64.6}{\micro s}, còn muon trong vòng khoảng \qty{2.2}{\micro s}. Các muon trong vòng chuyển động trên một đường tròn, với gia tốc khoảng $10^{18}\,g$. Dù vậy, thời gian sống trung bình của chúng vẫn gấp $\gamma$ lần thời gian sống khi đứng yên, chính xác tới 2 phần nghìn. Nhịp của một đồng hồ phụ thuộc vào tốc độ của nó chứ không phụ thuộc vào gia tốc, như giả thuyết đồng hồ khẳng định. Một đường vũ trụ cong liên tục già đi ít hơn chỉ vì tốc độ dọc đường.

## Các đồng hồ của GPS

Các đồng hồ trên vệ tinh GPS không trở về mặt đất, nhưng chúng được so liên tục với các đồng hồ trên mặt đất qua các tín hiệu của chúng. Trong hệ quy chiếu của tâm Trái Đất, cả hai loại đồng hồ đều chuyển động, và mỗi đồng hồ chạy với nhịp do tốc độ và độ cao của nó quyết định.

::: example ex:twn-gps (Phần chậm đi mỗi ngày của một đồng hồ GPS do tốc độ)
*Bài toán.* Một vệ tinh GPS bay quanh Trái Đất ở khoảng cách $a = \qty{26562}{km}$ tính từ tâm. Một vòng quỹ đạo mất \qty{43082}{s}, bằng nửa thời gian Trái Đất tự quay một vòng. (a) Tìm tốc độ của vệ tinh trong hệ quy chiếu của tâm. (b) Trong một ngày dài \qty{86400}{s}, đồng hồ của vệ tinh chậm đi bao nhiêu do tốc độ, so với một đồng hồ đứng yên trong hệ quy chiếu ấy? (c) Khi tính cả hấp dẫn, các đồng hồ trên vệ tinh nhanh thêm $4{,}4647 \times 10^{-10}$ của mỗi giây so với các đồng hồ trên mặt đất [@ashby2003]. Trước khi phóng, người ta cho các đồng hồ ấy chạy với một tần số đặt thấp hơn, để trên quỹ đạo chúng giữ đúng giờ của mặt đất. Tần số nào thay cho \qty{10.23}{MHz} của hệ thống?

*Lời giải.* (a) Trong một vòng quỹ đạo, vệ tinh đi được $2\pi a = 2\pi \times 2{,}6562 \times 10^7 = \qty{1.6689e8}{m}$. Tốc độ của nó là $1{,}6689 \times 10^8/43\,082 = \qty{3874}{m/s}$.

(b) Đồng hồ chạy chậm đi

$$
\frac{v^2}{2c^2} = \frac{3874^2}{1.79751 \times 10^{17}} = 8.349 \times 10^{-11} .
$$

Trong một ngày, nó chậm đi $8{,}349 \times 10^{-11} \times 86\,400 = \qty{7.214e-6}{s}$, tức là \qty{7.2}{\micro s}. Các đồng hồ trên mặt đất cũng chuyển động trong hệ quy chiếu này, với tốc độ tới \qty{465}{m/s} ở xích đạo. Điều đó làm phần chậm đi thay đổi nhiều nhất $465^2/(1{,}79751 \times 10^{17}) \times 86\,400 = \qty{1.0e-7}{s}$, tức là \qty{0.1}{\micro s}.

(c) Phần nhanh thêm thực là $4{,}4647 \times 10^{-10}$, tức là $4{,}4647 \times 10^{-10} \times 86\,400 = \qty{3.8575e-5}{s}$, hay \qty{38.6}{\micro s} mỗi ngày. Tần số được hạ đi $4{,}4647 \times 10^{-10} \times 10{,}23 \times 10^6 = \qty{4.567e-3}{Hz}$, xuống \qty{10229999.99543}{Hz}, tức là \qty{10.22999999543}{MHz}.

*Kiểm tra.* Phần nhanh thêm do hấp dẫn bằng phần nhanh thêm thực cộng phần chậm đi do tốc độ, $38{,}6 + 7{,}2 = \qty{45.8}{\micro s}$ mỗi ngày. Chương 12 tìm ra nó từ độ cao của quỹ đạo và của mặt đất.
:::

Một đồng hồ vệ tinh chạy ở \qty{10.23}{MHz} trên quỹ đạo sẽ nhanh thêm \qty{38.6}{\micro s} mỗi ngày. Trong thời gian ấy ánh sáng đi được \qty{11.6}{km}, nên các vị trí tính ra sẽ trôi đi hàng kilômét mỗi ngày. Các đồng hồ của GPS là những người song sinh không bao giờ gặp lại, vậy mà hệ thống vẫn giữ hiệu thời gian riêng của chúng chính xác tới vài nanô giây.

::: check chk:twn-clocks-flown
1. Vì sao Hafele và Keating dùng hệ quy chiếu của tâm Trái Đất, chứ không dùng hệ quy chiếu của mặt đất?
2. Trong @ex:twn-equator, đồng hồ nào gần trạng thái đứng yên nhất trong hệ quy chiếu của tâm: đồng hồ trên mặt đất, đồng hồ bay về phía đông hay đồng hồ bay về phía tây?
3. Nếu không có tác dụng của tốc độ, các đồng hồ bay về phía đông năm 1971 sẽ nhanh thêm hay chậm đi?
4. Một muon trong vòng già thêm \qty{5.008}{ns} sau một vòng. Vì sao gia tốc $10^{18}\,g$ của nó không làm thay đổi điều đó?
:::
