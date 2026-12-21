---
title: Bài tập
source: content/M1-mechanics/09-angular-momentum/exercises.md
source_hash: "0c44eaa2"
translator: agent:m1ch09
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Coi các vật nhỏ là chất điểm, trừ khi đề bài nói khác.

## Mômen động lượng của một chất điểm

::: exercise exr:l-two-points (Một quả bóng, hai điểm) {level=1 kind=computation}
Một quả bóng $\qty{0.50}{kg}$ chuyển động trong mặt phẳng $xy$. Tại một thời điểm, nó ở $(3{,}0;\ 4{,}0)\ \mathrm{m}$ với vận tốc $(-2{,}0;\ 1{,}0)\ \mathrm{m/s}$, như @fig:exr-l-two-points cho thấy. (a) Tìm mômen động lượng của quả bóng đối với gốc $O$. (b) Tìm mômen động lượng của nó đối với điểm $A = (1{,}0;\ 1{,}0)\ \mathrm{m}$. (c) Đối với những điểm nào của mặt phẳng thì mômen động lượng của quả bóng bằng không?
:::

::: figure fig:exr-l-two-points {fig=m1-09-exr-l-two-points width=0.5}
Một quả bóng ở $(3{,}0;\ 4{,}0)\ \mathrm{m}$ với vận tốc $\mathbf{v}$, gốc $O$ và điểm $A$. Đường nét đứt là đường chuyển động (@exr:l-two-points).
:::

::: exercise exr:puck-hole (Vật trượt buộc vào sợi dây) {level=2 kind=computation}
Một vật trượt $\qty{0.20}{kg}$ trượt trên một mặt bàn nhẵn theo đường tròn bán kính $\qty{0.40}{m}$ với tốc độ $\qty{2.0}{m/s}$. Sợi dây buộc vào nó đi xuống qua một lỗ nhỏ ở tâm đường tròn, như @fig:exr-puck-hole cho thấy. Bạn kéo dây từ từ ở phía dưới cho đến khi bán kính còn $\qty{0.10}{m}$. (a) Vì sao mômen động lượng của vật trượt đối với lỗ không đổi? (b) Tìm tốc độ cuối, và động năng trước và sau. (c) Ở mỗi bán kính, lực căng là $F_T = mv^2/r$. Chứng minh rằng công của lực căng, $\int F_T\,\mathrm{d}r$ từ $\qty{0.10}{m}$ đến $\qty{0.40}{m}$, bằng độ biến thiên của động năng. (d) Lực căng lúc cuối bằng bao nhiêu?
:::

::: figure fig:exr-puck-hole {fig=m1-09-exr-puck-hole width=0.6}
Một vật trượt trên mặt bàn nhẵn, buộc vào sợi dây đi qua một lỗ ở tâm đường tròn của nó. Một bàn tay kéo dây từ từ ở phía dưới (@exr:puck-hole).
:::

::: exercise exr:hurricane-l (Mômen động lượng của một cơn bão) {level=1 kind=estimation}
Mô hình hóa một cơn bão như một đĩa không khí bán kính $\qty{250}{km}$, cao $\qty{10}{km}$, khối lượng riêng khoảng $\qty{1}{kg/m^3}$, quay như một vật rắn với tốc độ $\qty{25}{m/s}$ ở mép. (a) Ước tính khối lượng và mômen động lượng của nó đối với trục của nó. (b) Giả sử không khí lấy toàn bộ mômen động lượng này từ phần rắn của Trái Đất. (Các cơn bão thật lấy phần lớn mômen động lượng từ không khí đang quay xung quanh.) Bỏ qua độ nghiêng của trục cơn bão, và dùng mômen động lượng của chuyển động tự quay của Trái Đất trong @ex:earth-spin-l. Độ dài của ngày thay đổi bao nhiêu? Bạn có đo được sự thay đổi đó không?
:::

## Bảo toàn mômen động lượng

::: exercise exr:disc-drop (Đất sét trên bàn xoay của thợ gốm) {level=1 kind=computation}
Bàn xoay của một thợ gốm là một đĩa đồng chất $\qty{8.0}{kg}$, bán kính $\qty{0.25}{m}$. Nó quay tự do với tốc độ $60\ \text{vòng/phút}$. Một cục đất sét $\qty{2.0}{kg}$ rơi thẳng xuống đĩa và dính vào đĩa ở cách trục $\qty{0.10}{m}$, như @fig:exr-disc-drop cho thấy. (a) Tìm tốc độ quay mới của bàn xoay theo vòng/phút. (b) Bao nhiêu phần động năng bị mất?
:::

::: figure fig:exr-disc-drop {fig=m1-09-exr-disc-drop width=0.5}
Một cục đất sét rơi xuống bàn xoay đang quay của thợ gốm, cách trục $\qty{0.10}{m}$ (@exr:disc-drop).
:::

::: exercise exr:merry-go-round-child (Em nhỏ nhảy lên đu quay) {level=2 kind=computation}
Một đu quay ở sân chơi là một đĩa đồng chất $\qty{150}{kg}$, bán kính $R = \qty{2.0}{m}$, đặt trên một ổ trục không ma sát. Đu quay đang đứng yên. Một em nhỏ $\qty{30}{kg}$ chạy với tốc độ $\qty{4.0}{m/s}$ dọc theo một đường tiếp xúc với mép đĩa và nhảy lên ở mép, như @fig:exr-merry-go-round cho thấy. (a) Tìm vận tốc góc của đu quay và em nhỏ. (b) Bao nhiêu động năng bị mất? (c) Sau đó em nhỏ đi vào đến chỗ cách trục $\qty{0.50}{m}$. Tìm vận tốc góc mới và công mà em nhỏ thực hiện.
:::

::: figure fig:exr-merry-go-round {fig=m1-09-exr-merry-go-round width=0.5}
Một đu quay đứng yên, nhìn từ trên xuống. Một em nhỏ chạy với tốc độ $\qty{4.0}{m/s}$ dọc theo một đường tiếp xúc với mép đĩa (@exr:merry-go-round-child).
:::

::: exercise exr:rod-hit-end (Vật trượt va vào thanh trên mặt băng) {level=2 kind=computation}
Một thanh đồng chất $\qty{1.0}{kg}$, dài $\qty{1.0}{m}$, nằm yên trên mặt băng nhẵn. Một vật trượt $\qty{0.10}{kg}$ trượt với tốc độ $\qty{5.0}{m/s}$ theo phương vuông góc với thanh, va vào một đầu thanh và dính vào đó, như @fig:exr-rod-hit-end cho thấy. (a) Tìm vận tốc của khối tâm của thanh và vật trượt sau va chạm. (b) Tìm vận tốc góc sau va chạm. Dùng mômen động lượng đối với khối tâm của thanh và vật trượt. (c) Bao nhiêu phần động năng bị mất?
:::

::: figure fig:exr-rod-hit-end {fig=m1-09-exr-rod-hit-end width=0.6}
Một thanh nằm yên trên mặt băng nhẵn, nhìn từ trên xuống, và một vật trượt đang trượt về phía một đầu thanh (@exr:rod-hit-end).
:::

::: exercise exr:helicopter-tail (Vì sao trực thăng có cánh quạt đuôi) {level=1 kind=context}
Động cơ của một trực thăng cung cấp $\qty{600}{kW}$ cho cánh quạt chính, cánh quạt này quay với $\qty{30}{rad/s}$ khi bay ổn định. Cánh quạt đuôi cách trục của cánh quạt chính $\qty{7.5}{m}$, như @fig:exr-helicopter-tail cho thấy. (a) Động cơ tác dụng lên cánh quạt chính một mômen lực bằng bao nhiêu? (b) Nếu không có cánh quạt đuôi, thân trực thăng sẽ chuyển động thế nào? (c) Cánh quạt đuôi phải tạo ra một lực ngang bằng bao nhiêu?
:::

::: figure fig:exr-helicopter-tail {fig=m1-09-exr-helicopter-tail width=0.5}
Một trực thăng nhìn từ trên xuống. Cánh quạt chính quay ngược chiều kim đồng hồ, và cánh quạt đuôi, cách trục $\qty{7.5}{m}$, đẩy sang ngang với lực $\mathbf{F}$ (@exr:helicopter-tail).
:::

::: exercise exr:cm-torque-derivation (Định lí cho chuyển động tự quay) {level=3 kind=derivation}
Chứng minh @eq:torque-l-cm: tốc độ biến thiên của mômen động lượng riêng $\mathbf{L}_{\text{cm}}$ bằng tổng mômen ngoại lực đối với khối tâm, kể cả khi khối tâm chuyển động có gia tốc. Bắt đầu từ @eq:l-orbital-spin và @eq:torque-angular-momentum-system đối với một điểm cố định $O$. Dùng $M\dot{\mathbf{v}}_\mathrm{cm} = \mathbf{F}^{\text{ext}}$ trong @der:cm-motion.
:::

## Tuế sai và trục quay

::: exercise exr:top-precession (Một con quay đồ chơi) {level=1 kind=computation}
Một con quay đồ chơi có khối lượng $M = \qty{0.20}{kg}$ và mômen quán tính $I = \qty{1.6e-4}{kg m^2}$ đối với trục của nó. Khối tâm của nó cách mũi nhọn $d = \qty{3.0}{cm}$. Nó quay với tần số $f = \qty{25}{Hz}$, trục nghiêng $\qty{20}{°}$ so với phương thẳng đứng, và mũi nhọn của nó luôn ở một điểm trên sàn, như @fig:exr-top-precession cho thấy. (a) Tìm tốc độ tuế sai và thời gian để trục quay hết một vòng. (b) Con quay có quay đủ nhanh để áp dụng kết quả của @sec:precession không? (c) Điều gì thay đổi nếu trục nghiêng $\qty{40}{°}$ so với phương thẳng đứng? (d) Ma sát ở mũi nhọn làm con quay quay chậm dần. Chuyển động tuế sai thay đổi thế nào?
:::

::: figure fig:exr-top-precession {fig=m1-09-exr-top-precession width=0.5}
Một con quay trên sàn, trục nghiêng so với phương thẳng đứng. Khối tâm của nó cách mũi nhọn một khoảng $d$. Trục quay chậm quanh phương thẳng đứng trên một mặt nón, với tốc độ tuế sai $\Omega$ (@exr:top-precession).
:::

::: exercise exr:gyro-hands (Dùng tay xoay một bánh xe đang quay) {level=2 kind=computation}
Bạn cầm bánh xe của @ex:bicycle-wheel-precession ở hai đầu trục, hai tay cách nhau $\qty{0.30}{m}$ và bánh xe ở giữa. Trục nằm ngang, từ bên phải sang bên trái bạn. Bánh xe quay sao cho mômen động lượng của nó, $L = \qty{11.3}{kg m^2/s}$, hướng sang trái bạn. Bạn xoay người trên gót chân sang trái, để trục quay quanh phương thẳng đứng với tốc độ $\Omega = \qty{0.50}{rad/s}$. (a) Hai tay bạn phải tác dụng lên bánh xe một mômen lực bằng bao nhiêu, theo hướng nào? (b) Mômen lực đó do hai lực thẳng đứng bằng nhau và ngược chiều của hai tay tạo ra. Tìm các lực đó. Tay nào đẩy lên? (c) Bánh xe có khối lượng $M = \qty{2.0}{kg}$. Tìm tổng lực thẳng đứng của mỗi tay. (d) Bạn cảm thấy gì nếu xoay người sang phải?
:::

::: exercise exr:turntable-wheel (Lật một bánh xe khi ngồi trên ghế xoay) {level=2 kind=computation}
Bạn ngồi yên trên một chiếc ghế quay tự do, và cầm một bánh xe đạp trên đầu với trục thẳng đứng, như @fig:exr-turntable-wheel cho thấy. Nhìn từ trên xuống, bánh xe quay ngược chiều kim đồng hồ với $\omega = \qty{20}{rad/s}$, và mômen quán tính của nó đối với trục của nó là $I_\mathrm{w} = \qty{0.12}{kg m^2}$. Bạn, chiếc ghế và bánh xe có mômen quán tính $I = \qty{3.0}{kg m^2}$ đối với trục của ghế, nếu không kể chuyển động quay của bánh xe quanh trục của nó. Sau đó bạn lật ngược bánh xe. Ổ trục của bánh xe không có ma sát, nên bánh xe giữ nguyên tốc độ quay $\omega$ quanh trục của nó. (a) Tìm vận tốc góc của bạn lúc cuối, và chiều của nó. (b) Tìm động năng của bạn lúc cuối. Nó đến từ đâu? (c) Vận tốc góc của bạn bằng bao nhiêu nếu bạn dừng lại khi trục nằm ngang? (d) Lực nào cho bạn mômen lực làm bạn bắt đầu quay?
:::

::: figure fig:exr-turntable-wheel {fig=m1-09-exr-turntable-wheel width=0.8}
(a) Một người ngồi yên trên ghế xoay cầm một bánh xe đang quay với trục thẳng đứng, và mômen động lượng của bánh xe hướng lên. (b) Sau khi người đó lật ngược bánh xe, mômen động lượng của bánh xe hướng xuống, và người cùng chiếc ghế quay (@exr:turntable-wheel).
:::

::: exercise exr:dumbbell-bearings (Một quả tạ nghiêng trên một trục quay) {level=3 kind=computation}
Hai quả cầu nhỏ, mỗi quả có khối lượng $m = \qty{0.50}{kg}$, ở hai đầu một thanh nhẹ dài $2a = \qty{0.40}{m}$. Trung điểm của thanh được gắn chặt vào một trục quay, thanh hợp với trục góc $\alpha = \qty{30}{°}$, như @fig:exr-dumbbell-bearings cho thấy. Trục quay với tốc độ không đổi $\omega = \qty{20}{rad/s}$ trong hai ổ trục, mỗi ổ cách trung điểm của thanh $b = \qty{0.25}{m}$. Bỏ qua trọng lực. (a) Tìm mômen động lượng $\mathbf{L}$ của hai quả cầu đối với trung điểm của thanh. Cho thành phần của nó dọc theo trục và thành phần vuông góc với trục. (b) Chứng minh rằng $\mathbf{L}$ quay cùng với thanh, và tìm mômen lực mà các ổ trục phải tạo ra. (c) Tìm lực của mỗi ổ trục lên trục quay. So sánh nó với trọng lượng của hai quả cầu. (d) Với những góc $\alpha$ nào thì mômen lực bằng không, và với góc nào thì nó lớn nhất? Quả tạ của @ex:tilted-dumbbell có cùng $m$, $a$ và $\omega$, nhưng thanh của nó hợp với trục góc $\qty{60}{°}$. Vì sao các ổ trục của nó cần cùng một mômen lực? Dùng @sec:l-not-parallel-to-omega để giải thích vì sao bánh xe ô tô phải được cân bằng khi đang quay, chứ không chỉ khi đứng yên.
:::

::: figure fig:exr-dumbbell-bearings {fig=m1-09-exr-dumbbell-bearings width=0.7}
Một thanh nhẹ có một quả cầu ở mỗi đầu, gắn chặt vào một trục đang quay, hợp với trục góc $\alpha$. Trục quay trong hai ổ trục, mỗi ổ cách trung điểm của thanh một khoảng $b$ (@exr:dumbbell-bearings).
:::

::: exercise exr:bicycle-upright (Vì sao xe đạp không đổ) {level=2 kind=context}
Nhiều người nói rằng các bánh xe của xe đạp hoạt động như những con quay hồi chuyển và giữ cho xe không đổ. Hãy kiểm tra ý kiến này. Bạn đạp xe với tốc độ $v = \qty{5.0}{m/s}$. Mỗi bánh xe có khối lượng $m = \qty{1.2}{kg}$, gần như tập trung hết ở vành, và bán kính $r = \qty{0.34}{m}$. Bạn và xe đạp có khối lượng $M = \qty{80}{kg}$, và khối tâm cao hơn mặt đường $h = \qty{1.0}{m}$. (a) Tìm mômen động lượng của một bánh xe. (b) Xe đạp nghiêng $\qty{5}{°}$. Tìm mômen của trọng lực đối với đường thẳng nối hai điểm tiếp xúc của bánh xe với mặt đường. Nếu hai bánh xe chịu mômen lực này như những con quay hồi chuyển, chúng sẽ tuế sai với tốc độ bao nhiêu? Chuyển động đó có hợp lí không? (c) Bạn xoay ghi đông với tốc độ $\qty{1.0}{rad/s}$. Bánh trước cần một mômen lực bằng bao nhiêu cho chuyển động quay này? So sánh nó với (b). (d) Người đạp xe giữ thăng bằng bằng cách lái về phía xe đang nghiêng, để các bánh xe chạy trở lại bên dưới khối tâm. Tìm bán kính của khúc quanh làm cân bằng độ nghiêng $\qty{5}{°}$, và góc lái khi hai trục bánh xe cách nhau $\qty{1.0}{m}$. (e) Các con quay hồi chuyển đóng vai trò gì?
:::

## Độ dài của ngày

::: exercise exr:greenland-day (Nếu băng ở Greenland tan) {level=3 kind=estimation}
Lớp băng phủ Greenland có khối lượng $M = \qty{2.6e18}{kg}$, có tâm gần vĩ độ $\qty{72}{°}$ Bắc. Giả sử toàn bộ băng tan ra và nước trải đều trên các đại dương. (a) Coi băng là một chất điểm ở vĩ độ $\qty{72}{°}$ Bắc, và nước là một lớp mỏng đều phủ khắp Trái Đất. Chứng minh rằng giá trị trung bình của $r_\perp^2$ trên một mặt cầu bằng $\tfrac23 R_\mathrm{E}^2$, trong đó $r_\perp$ là khoảng cách đến trục. (b) Ước tính độ biến thiên của mômen quán tính của Trái Đất. Dùng $R_\mathrm{E} = \const{R_E_mean}$. (c) Với lập luận của @sec:length-of-the-day và $I_\mathrm{E}$ từ @ex:earth-spin-l, tìm độ biến thiên của độ dài của ngày. Ngày dài ra hay ngắn đi? (d) Giả thiết nào của ước tính này yếu nhất?
:::

## Bài thực hành

::: exercise exr:chair-lab-result (Dùng chiếc ghế của bạn) {level=2 kind=data}
Dùng các giá trị $I_0$ và $I_\mathrm{a}$ của bạn trong @lab:swivel-chair, hoặc các giá trị mẫu $I_0 = \qty{2.30}{kg m^2}$ và $I_\mathrm{a} = \qty{1.64}{kg m^2}$. (a) Dự đoán tỉ số $k = \omega_2/\omega_1$ với hai chai $\qty{1.0}{kg}$, giữ ở $r_{\text{out}} = \qty{0.70}{m}$ và $r_{\text{in}} = \qty{0.20}{m}$. (b) Trong lần đo C1 của bản ghi mẫu, với các chai $\qty{0.50}{kg}$, $\omega_1 = \qty{1.792}{rad/s}$ và $\omega_2 = \qty{3.457}{rad/s}$. Tìm động năng trước và sau khi thu tay. (c) Hai tay bạn đã thực hiện một công bằng bao nhiêu? Năng lượng đó đến từ đâu?
:::

::: exercise exr:spinup-program (Ma sát trong lúc thu tay) {level=2 kind=computation}
Một chiếc ghế và người ngồi trên đó có $I_{\text{out}} = \qty{5.65}{kg m^2}$ khi dang tay và $I_{\text{in}} = \qty{2.40}{kg m^2}$ khi thu tay. Ổ trục gây ra một mômen lực ma sát không đổi $\tau_f = \qty{0.25}{N m}$ ngược chiều quay. Lúc $t = 0$, ghế quay với $\qty{2.05}{rad/s}$ khi người dang tay. Lúc $t = \qty{4.0}{s}$, người bắt đầu thu tay, và $I$ giảm tuyến tính đến $I_{\text{in}}$ trong thời gian $T$. (a) Viết một chương trình ngắn tính từng bước $\mathrm{d}L/\mathrm{d}t = -\tau_f$ với $\omega = L/I(t)$, và tìm $k = \omega(4{,}0\ \mathrm{s} + T)/\omega(4{,}0\ \mathrm{s})$ với $T = 0{,}2$, $0{,}4$, $1{,}0$ và $\qty{2.0}{s}$. (b) Chứng minh rằng $k = (I_{\text{out}}/I_{\text{in}})(1 - \tau_f T/L_4)$, trong đó $L_4$ là mômen động lượng lúc $t = \qty{4.0}{s}$, với mọi dạng của $I(t)$, và so sánh với chương trình của bạn. (c) Các lần thu tay trong bài thực hành kéo dài khoảng $\qty{0.4}{s}$. Ma sát làm tỉ số giảm bao nhiêu phần trăm?
:::

::: exercise exr:lod-seasons (Các mùa trong độ dài của ngày) {level=2 kind=data}
Trong @lab:length-of-day bạn đọc độ dài của ngày từ số liệu của IERS. Bảng cho giá trị trung bình của từng tháng trong các năm từ 2000 đến 2025, dưới dạng phần vượt quá $\qty{86400}{s}$, tính bằng mili giây. Sự thay đổi chậm từ năm này sang năm khác đã được loại bỏ: từ mỗi giá trị trung bình tháng ta trừ đi giá trị trung bình của mười hai tháng quanh nó. Các giá trị đã được làm tròn. Hãy coi toàn bộ sự thay đổi là do trao đổi với không khí, và coi Trái Đất là một vật rắn. Thực ra khoảng một phần năm khoảng biến thiên đến từ thủy triều mà Mặt Trời gây ra trong phần rắn của Trái Đất, và lõi lỏng không theo kịp sự thay đổi.

| Tháng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Phần vượt (ms) | 0,08 | 0,21 | 0,36 | 0,37 | 0,23 | −0,42 | −0,71 | −0,55 | −0,17 | 0,18 | 0,26 | 0,13 |

(a) Ngày dài nhất và ngắn nhất vào những tháng nào? Tìm khoảng biến thiên. (b) Trong một năm, phần rắn của Trái Đất và không khí của nó cùng nhau giữ nguyên mômen động lượng. Tìm độ biến thiên mômen động lượng của phần rắn của Trái Đất từ ngày dài nhất đến ngày ngắn nhất. Dùng $I_\mathrm{E}$ từ @ex:earth-spin-l. (c) Không khí có khối lượng $M_\mathrm{a} = \qty{5.1e18}{kg}$. Coi nó là một lớp vỏ mỏng, với $I_\mathrm{a} = \tfrac23 M_\mathrm{a}R_\mathrm{E}^2$, quay như một vật rắn. Vận tốc góc của nó thay đổi bao nhiêu? Điều này ứng với độ thay đổi tốc độ gió ở xích đạo bằng bao nhiêu? (d) Vào mùa nào thì các luồng gió thổi từ phía tây mang nhiều mômen động lượng nhất?
:::
