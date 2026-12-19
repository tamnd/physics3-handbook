---
title: "Thí nghiệm: quả bóng nảy và vụ va chạm DART"
source: content/M1-mechanics/07-collisions/06-collision-labs.md
source_hash: "a394e6d8"
translator: agent:m1ch07
reviewed_by: ""
---

Hai bài thí nghiệm đo các va chạm. Bài thứ nhất là một thí nghiệm ở nhà: một điện thoại nghe một quả bóng nảy, và khoảng thời gian giữa các tiếng gõ cho hệ số phục hồi ở mỗi tốc độ va chạm. Bài thứ hai là một thí nghiệm với số liệu. Từ quỹ đạo của một tiểu hành tinh nhỏ trước và sau khi tàu vũ trụ DART đâm vào nó, bạn tìm xem cú va chạm đã đẩy nó mạnh đến đâu và bao nhiêu phần của cú đẩy đến từ các mảnh vỡ.

::: lab lab:bounce-restitution (Lần nảy của quả bóng, nghe bằng tai) {kind=home kit=phone}
*Mục tiêu.* Đo hệ số phục hồi $e$ của ba quả bóng trên một sàn cứng, và tìm xem $e$ thay đổi thế nào theo tốc độ va chạm.

*Dụng cụ.* Một điện thoại có ứng dụng phyphox [@staacks2018]. Ba quả bóng nảy tốt, ví dụ một quả bóng quần vợt, một quả bóng golf và một quả bóng cao su cứng. Một thước dây và một sàn cứng, phẳng bằng đá, gạch lát hoặc bê tông. Một căn phòng yên tĩnh.

::: safety
Dùng những quả bóng không thể vỡ, và không dùng bi thủy tinh hay bi thép trên sàn gạch. Dọn trống sàn quanh điểm thả, để không ai giẫm lên một quả bóng đang lăn. Thả quả bóng, đừng ném nó, và giữ mặt tránh xa phương nảy của quả bóng.
:::

*Phương pháp.* @fig:bounce-lab-setup cho thấy cách bố trí. Đặt điện thoại trên sàn, cách điểm thả khoảng \qty{50}{cm}. Mở thí nghiệm "Inelastic collision" của phyphox. Nó nghe các tiếng gõ của quả bóng trên sàn và ghi lại thời điểm của mỗi tiếng. Đặt ngưỡng cao hơn tiếng ồn của căn phòng. Giữ quả bóng sao cho đáy của nó ở độ cao $h_0 = \qty{1.00}{m}$ so với sàn, bắt đầu ghi, và thả quả bóng. Dừng ghi khi quả bóng nằm yên. Xuất các thời điểm ra. Lặp lại năm lần cho mỗi quả bóng.

::: figure fig:bounce-lab-setup {fig=m1-07-bounce-lab-setup width=1}
Bài thí nghiệm quả bóng nảy. Một quả bóng được thả từ độ cao $h_0$ xuống một sàn cứng. Một điện thoại đặt trên sàn gần đó ghi lại tiếng gõ của mỗi lần nảy. Khoảng thời gian $\tau_n$ giữa hai tiếng gõ là thời gian của một lần bay lên và rơi xuống.
:::

*Phân tích.* Giữa tiếng gõ $n$ và tiếng gõ $n + 1$, quả bóng bay lên và rơi xuống trong thời gian $\tau_n$. Nó rời sàn và chạm sàn lại với tốc độ $g\tau_n/2$. Mỗi lần nảy biến tốc độ va chạm $v$ thành $ev$, nên lần bay tiếp theo kéo dài gấp $e$ lần. Do đó hệ số phục hồi của lần nảy ở cuối lần bay $n$ là
$$ e_n = \frac{\tau_{n+1}}{\tau_n} , \qquad \text{tại tốc độ va chạm} \qquad v_n = \frac{g\tau_n}{2} . $$ {#eq:e-from-intervals}
Âm thanh đi từ sàn tới điện thoại mất cùng một thời gian cho mỗi tiếng gõ, nên độ trễ này triệt tiêu trong các hiệu. Lực cản của không khí nhỏ đối với những quả bóng chậm này, và bạn có thể bỏ qua nó.

Độ bất định của $e_n$ cần được xử lí cẩn thận. Mỗi $e_n$ dùng ba thời điểm gõ, $t_n$, $t_{n+1}$ và $t_{n+2}$, với $\tau_n = t_{n+1} - t_n$ và $\tau_{n+1} = t_{n+2} - t_{n+1}$. Thời điểm ở giữa xuất hiện trong cả hai khoảng, với dấu ngược nhau, nên sai số của $\tau_n$ và $\tau_{n+1}$ không độc lập. Nếu mỗi thời điểm gõ có độ bất định $\sigma$, các đạo hàm riêng của $e_n$ theo ba thời điểm cho
<!-- phb:allow U003 sigma is the uncertainty of a click time, in seconds; sigma_{e_n} is the uncertainty of the pure number e_n -->
$$ \sigma_{e_n} = \frac{\sigma}{\tau_n}\,\sqrt{1 + (1 + e_n)^2 + e_n^2} . $$ {#eq:e-uncertainty}
Hai giá trị liền nhau $e_n$ và $e_{n+1}$ dùng chung khoảng $\tau_{n+1}$, nên sai số của chúng cũng tương quan với nhau. Đừng lấy trung bình chúng như thể chúng độc lập. Qua $N$ lần nảy, tích của các $e_n$ là $\tau_{N+1}/\tau_1$, nên một giá trị trung bình an toàn hơn là $(\tau_{N+1}/\tau_1)^{1/N}$, chỉ dùng khoảng đầu tiên và khoảng cuối cùng.

*Bản ghi mẫu.* Bản ghi dưới đây được mô phỏng, không phải đo. Nó đến từ một mô hình của một quả bóng có $e$ giảm chậm theo tốc độ va chạm, như trong @fig:restitution-vs-speed, với sai số ngẫu nhiên \qty{1}{ms} ở mỗi thời điểm gõ. Hãy dùng nó để thử cách phân tích của bạn trước khi lấy số liệu của riêng bạn. Với quả bóng quần vợt, các thời điểm gõ đầu tiên, tính bằng giây kể từ tiếng gõ đầu tiên, là
$$ 0, \quad 0.684, \quad 1.210, \quad 1.622, \quad 1.949, \quad 2.212 . $$
Hai khoảng đầu tiên là \qty{0.684}{s} và \qty{0.526}{s}, nên $e_1 = 0{,}769$ tại $v_1 = \qty{3.35}{m/s}$, và theo @eq:e-uncertainty $\sigma_{e_1} = 0{,}003$. @fig:bounce-lab-record biểu diễn $e_n$ theo $v_n$ cho ba quả bóng. Ở lần nảy nhanh nhất, mô hình cho $e = 0{,}769 \pm 0{,}003$ với quả bóng quần vợt, $0{,}873 \pm 0{,}003$ với quả bóng golf và $0{,}904 \pm 0{,}003$ với quả bóng cao su. Với mỗi quả bóng, $e$ tăng khi các lần nảy chậm dần, và các thanh sai số dài ra vì các khoảng thời gian ngắn lại.

::: figure fig:bounce-lab-record {fig=m1-07-bounce-lab-record width=1}
Một bản ghi mô phỏng của bài thí nghiệm quả bóng nảy. (a) Các thời điểm gõ của quả bóng quần vợt. Các khoảng thời gian ngắn lại gần $e$ lần sau mỗi lần nảy. (b) Hệ số phục hồi $e_n = \tau_{n+1}/\tau_n$ theo tốc độ va chạm $v_n = g\tau_n/2$ cho ba quả bóng, với các thanh sai số theo @eq:e-uncertainty. Bản ghi đến từ một mô hình, không phải từ một phép đo.
:::

*So sánh.* So sánh lần nảy đầu tiên của mỗi quả bóng với một phép thử trực tiếp. Thả quả bóng từ \qty{1.00}{m} trước một thước dây gắn trên tường, quay video, và đọc đỉnh của lần nảy đầu tiên $h_1$. Theo @eq:e-from-heights, $e = \sqrt{h_1/h_0}$. Tốc độ va chạm ở đây lớn hơn một chút, $\sqrt{2gh_0} = \qty{4.43}{m/s}$, nên giá trị $e$ này phải nhỏ hơn $e_1$ của các tiếng gõ một chút. Các giá trị $e$ theo $v$ của bạn có nằm trên một đường cong trơn cho mỗi quả bóng không? Quả bóng cao su có giữ $e$ của nó ở tốc độ cao tốt hơn quả bóng quần vợt không?
:::

::: lab lab:dart (DART đã đẩy mạnh đến đâu?) {kind=data data=dart-dimorphos}
*Mục tiêu.* Từ chu kì quỹ đạo đo được của Dimorphos trước và sau vụ va chạm DART, tìm độ biến thiên tốc độ quỹ đạo của nó. So sánh nó với độ biến thiên mà DART sẽ gây ra nếu không có vật chất bắn ra, và tìm hệ số khuếch đại động lượng $\beta$.

*Số liệu.* Tệp `data/M1/dart-dimorphos/extract/dart.csv` cho các số liệu của hai bài báo, mỗi số liệu kèm nguồn của nó [@thomas2023; @cheng2023]. Trước vụ va chạm, Dimorphos quay quanh Didymos với chu kì $P = \qty{11.92148}{h}$. Sau đó chu kì là $\qty{11.372}{h}$, với độ bất định \qty{0.017}{h} ở mức ba độ lệch chuẩn. Khoảng cách giữa tâm của hai tiểu hành tinh trước vụ va chạm là $a = \qty{1.206}{km} \pm \qty{0.035}{km}$. DART có khối lượng \qty{579.4}{kg}, và thành phần vận tốc của nó dọc theo quỹ đạo của Dimorphos, ngược chiều chuyển động, là \qty{5.961}{km/s}. @fig:dart-period-change biểu diễn các chu kì.

::: figure fig:dart-period-change {fig=m1-07-dart-period-change width=1}
Chu kì quỹ đạo của Dimorphos quanh Didymos trước và sau vụ va chạm DART [@thomas2023]. Chu kì giảm từ \qty{11.921}{h} xuống \qty{11.372}{h}, tức giảm \qty{33.0}{min}. Các thanh sai số là ba độ lệch chuẩn. Thanh sai số trước vụ va chạm quá ngắn để nhìn thấy. Mức gạch là chu kì mà DART sẽ cho nếu không có cú đẩy của vật chất bắn ra.
:::

*Phương pháp.* (1) Tìm độ biến thiên chu kì $\Delta P$ tính bằng phút. (2) Tìm tốc độ quỹ đạo $v = 2\pi a/P$, nếu quỹ đạo là một đường tròn. (3) Với một cú đẩy nhỏ $\Delta v$ dọc theo quỹ đạo, chu kì thay đổi một lượng cho bởi
$$ \frac{\Delta P}{P} = 3\,\frac{\Delta v}{v} . $$ {#eq:period-change-push}
Điều này suy ra từ hai kết quả của Chương 12. Năng lượng của một quỹ đạo chỉ phụ thuộc vào bán trục lớn của nó, $E = -GMm/(2a)$, nên $mv\,\Delta v = \Delta E = GMm\,\Delta a/(2a^2)$ và $\Delta a/a = 2\Delta v/v$ trên một đường tròn, nơi $v^2 = GM/a$. Và $P^2$ tỉ lệ với $a^3$, nên $\Delta P/P = \tfrac32 \Delta a/a$. Dùng hệ thức đó để tìm $\Delta v$. (4) Tìm khối lượng của Dimorphos từ thể tích của nó, $\qty{1.87e6}{m^3}$, với khối lượng riêng \qty{2400}{kg/m^3}. Sau đó tìm độ biến thiên $\Delta v_0 = mU_T/M$ khi không có vật chất bắn ra, và $\beta = \Delta v/\Delta v_0$ theo @eq:momentum-enhancement.

*Phân tích.* Chu kì giảm $\Delta P = \qty{32.97}{min}$, trên tổng \qty{715.3}{min}. Tốc độ quỹ đạo là $v = \qty{0.1766}{m/s}$, chưa tới \qty{18}{cm} mỗi giây. Theo @eq:period-change-push, $\Delta v = v\,\Delta P/(3P) = \qty{2.71}{mm/s}$. Độ bất định của nó chủ yếu đến từ $a$: độ bất định tương đối của $a$ là 2,9 phần trăm, và của $\Delta P$ là 1,0 phần trăm ở mức một độ lệch chuẩn. Kết hợp lại, chúng cho $\Delta v = \qty{2.71}{mm/s} \pm \qty{0.08}{mm/s}$. Phân tích đầy đủ của @cheng2023, có tính đến hình dạng của hai tiểu hành tinh, cho $\qty{2.70}{mm/s} \pm \qty{0.10}{mm/s}$.

Với $M = \qty{4.49e9}{kg}$, nếu không có vật chất bắn ra, DART sẽ làm tốc độ thay đổi $\Delta v_0 = \qty{0.769}{mm/s}$, và chu kì thay đổi khoảng \qty{9}{min}, như mức gạch của @fig:dart-period-change cho thấy. Trước vụ va chạm, với các ước tính về khối lượng và quỹ đạo ở thời điểm đó, độ biến thiên dự kiến là khoảng \qty{7}{min} [@thomas2023]. Độ biến thiên đo được lớn hơn $\beta = 2{,}71/0{,}769 = 3{,}5$ lần. @fig:dart-beta cho thấy bảng cân đối động lượng: DART mang tới một phần, và vật chất bắn ra thêm vào khoảng hai phần rưỡi nữa.

::: figure fig:dart-beta {fig=m1-07-dart-beta width=1}
Bảng cân đối động lượng của vụ va chạm DART. (a) Động lượng dọc theo quỹ đạo mà Dimorphos nhận được, tính theo đơn vị động lượng của DART, với khối lượng riêng \qty{2400}{kg/m^3}. Một phần đến từ chính DART và $\beta - 1$ phần đến từ phản lực của vật chất bắn ra. (b) $\beta$ theo khối lượng riêng chưa biết của Dimorphos. Đường thẳng là mô hình đơn giản của bài thí nghiệm này, và các điểm là giá trị trung bình của phân tích đầy đủ của @cheng2023.
:::

*So sánh.* Cheng và các cộng sự tìm được $\beta = 3{,}61$, với độ bất định khoảng $0{,}2$, cho cùng khối lượng riêng [@cheng2023]. Giá trị đơn giản của bạn gần với nó, nhưng nó phụ thuộc vào hai điều mà mô hình đơn giản không thể xác định. Vật chất bắn ra không bay thẳng ngược lại theo đường đi của DART, và khối lượng riêng của Dimorphos chưa được đo. $\beta$ thay đổi thế nào nếu khối lượng riêng là \qty{1500}{kg/m^3} hay \qty{3300}{kg/m^3}? Vì sao một khối lượng riêng lớn hơn cho một $\beta$ lớn hơn, dù $\Delta v$ đo được là như nhau?
:::
