---
title: Bài tập
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/exercises.md
source_hash: "65e7ffef"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Các đường cong trong @fig:hyd-ex-curves và @fig:hyd-ex-momenta là do tính ra, còn các số đếm trong @fig:hyd-ex-counts là do mô phỏng. Các năng lượng của natri trong @exr:hyd-next-levels và các vạch trong @fig:hyd-ex-mistakes là đo được.

## Một hạt

::: exercise exr:hyd-gravity (Nguyên tử giữ bằng lực hấp dẫn) {level=2 kind=estimation}
Neutron không có điện tích, nhưng nó có khối lượng, nên nó hút electron bằng lực hấp dẫn. Hai hạt ấy có tạo thành một nguyên tử được không? (a) Trong @eq:hyd-radial, đại lượng nào thay cho $e^2/4\pi\varepsilon_0$? (b) Tìm độ dài $a$ của nguyên tử này. (c) Ánh sáng từ những thiên hà già nhất phải đi $1{,}3 \times 10^{10}$ năm mới đến chỗ ta, và mỗi năm nó đi được $\qty{9.5e15}{m}$. Hãy so sánh. (d) Tìm năng lượng đủ để giải phóng electron, tính bằng electronvôn. Bạn kết luận gì cho nguyên tử hiđrô, nơi lực hấp dẫn cũng tác dụng?
:::

::: exercise exr:hyd-shares (Động năng là của ai?) {level=1 kind=computation}
Một nguyên tử hiđrô đứng yên, xét như một khối. (a) Động lượng của proton lớn thế nào so với động lượng của electron? (b) Proton giữ phần nào của động năng? (c) Ở trạng thái cơ bản, động năng là $\qty{13.6}{eV}$. Bao nhiêu trong đó thuộc về proton? (d) Làm lại như thế cho nguyên tử gồm một electron và một positron, hai hạt có khối lượng bằng nhau.
:::

::: exercise exr:hyd-whole-atom (Nguyên tử là một sóng) {level=1 kind=computation}
(a) Một nguyên tử hiđrô bay với tốc độ $\qty{2.2}{km/s}$. Tìm bước sóng của sóng thuộc về khối tâm của nó. (b) So được bước sóng này với kích thước nào trong một tinh thể? Bạn chờ đợi điều gì nếu một chùm nguyên tử như thế rơi lên một tinh thể sạch? (c) Bước sóng có thay đổi không nếu nguyên tử ở trạng thái 2p và có cùng tốc độ? Dùng kết quả của Mục 1, và bỏ qua khối lượng của năng lượng kích thích.
:::

## Hai đầu

::: exercise exr:hyd-kink (Chỗ gãy giống nhau cho tất cả) {level=2 kind=derivation}
(a) Lấy $l = 0$ và một năng lượng $\varepsilon$ bất kì. Đặt $u = \rho + c\rho^2$ vào @eq:hyd-unitless, rồi so các số hạng không chứa $\rho$. Tìm $c$. (b) Chứng minh rằng trên bước nhỏ đầu tiên rời khỏi proton, $\psi$ giảm cùng một tỉ lệ, dù năng lượng là bao nhiêu. (c) Kiểm tra điều này với các hàm 2s và 3s của @tbl:hyd-radial. (d) Một hạt nhân có điện tích $2e$. Chỗ gãy ở đó thế nào? Từ chỗ gãy, bạn biết được gì về hạt nhân?
:::

::: exercise exr:hyd-other-pulls (Ba thế giới khác) {level=2 kind=data}
Giả sử lực hút không cho $-2/\rho$ mà cho $-2/\rho^s$ với một số mũ $s$ khác. Với đám mây có kích thước $b$, động năng cỡ $1/b^2$, còn năng lượng của lực hút cỡ $-2/b^s$. (a) @fig:hyd-ex-powers vẽ tổng của chúng với $s = \frac12$, 1 và 3. Đường nào là của số nào? (b) Trong những thế giới nào có nguyên tử? (c) Với những số mũ $s$ nào thì electron rơi vào hạt nhân? (d) Với $s < 2$, tìm công thức cho kích thước $b$ tốt nhất, và kiểm tra nó với $s = 1$.
:::

::: figure fig:hyd-ex-powers {fig=q2-08-ex-powers width=0.8}
Năng lượng $1/b^2 - 2/b^s$ của một đám mây theo kích thước $b$ của nó, với ba số mũ $s$. Dùng cho @exr:hyd-other-pulls.
:::

::: exercise exr:hyd-bell (Hình chuông thay cho đỉnh nhọn) {level=3 kind=derivation}
Bạn không biết trạng thái cơ bản, và bạn đoán nó là một hình chuông, $\psi \propto e^{-\alpha\rho^2}$. (a) Chứng minh rằng động năng trung bình là $3\alpha$, theo đơn vị $E_\mathrm{R}$. (b) Chứng minh rằng trung bình của $-2/\rho$ là $-4\sqrt{2\alpha/\pi}$. (c) Tìm $\alpha$ tốt nhất và năng lượng thấp nhất, tính bằng electronvôn. (d) Bạn lệch khỏi giá trị thật bao nhiêu? Hình chuông sai ở những chỗ nào? (e) Đoán khéo hơn thì có được năng lượng thấp hơn $-\qty{13.6}{eV}$ không?
:::

## Chuỗi

::: exercise exr:hyd-third-level (Trọn mức $n = 3$) {level=1 kind=computation}
Lấy $\kappa = \frac13$. (a) Dùng @eq:hyd-recursion để tìm chuỗi với $l = 0$, 1 và 2. (b) Các nút của 3s và của 3p nằm ở đâu? (c) Với $l = 3$ thì điều gì xảy ra? (d) So kết quả của bạn với @tbl:hyd-radial.
:::

::: exercise exr:hyd-which-energy (Đọc năng lượng từ đường cong) {level=2 kind=data}
@fig:hyd-ex-curves vẽ bốn nghiệm của @eq:hyd-unitless với $l = 0$. Không nghiệm nào là một trạng thái. (a) Mỗi đường cong có bao nhiêu nút? (b) Mỗi năng lượng nằm giữa hai mức nào? (c) Trong bốn năng lượng, cái nào gần một mức nhất, và nhờ đâu bạn nhìn ra? (d) Một người bạn nói "đường (b) gần như là một trạng thái, vì nó có một nút, như 2s". Bạn trả lời thế nào?
:::

::: figure fig:hyd-ex-curves {fig=q2-08-ex-curves width=1}
Bốn nghiệm với $l = 0$ và bốn năng lượng khác nhau. Dùng cho @exr:hyd-which-energy.
:::

::: exercise exr:hyd-photons (Nó nhận ánh sáng nào?) {level=1 kind=computation}
Một khối khí gồm các nguyên tử hiđrô ở trạng thái cơ bản được chiếu bằng những photon có cùng một năng lượng. Điều gì xảy ra với các photon (a) $\qty{10.0}{eV}$, (b) $\qty{12.09}{eV}$, và (c) $\qty{16.0}{eV}$? (d) Sau trường hợp (b), các nguyên tử lại phát ra ánh sáng. Có thể xuất hiện ba bước sóng nào? (e) Bước sóng nào đủ ngắn để giải phóng electron từ mức $n = 2$? Mắt có nhìn thấy nó không?
:::

## Đếm

::: exercise exr:hyd-names (Tên và số) {level=1 kind=computation}
Sau s, p, d và f, các chữ tiếp theo là g và h. (a) Trong nguyên tử hiđrô có những trạng thái nào sau đây: 1p, 2s, 3f, 4d, 5g? (b) Liệt kê mọi loại trạng thái của mức $n = 4$ và đếm số trạng thái mỗi loại. (c) Trên đường đi ra, mỗi loại có bao nhiêu nút? (d) Các mức từ $n = 1$ đến 4 có tất cả bao nhiêu trạng thái, kể cả spin?
:::

::: exercise exr:hyd-next-levels (Các mức kế tiếp của natri) {level=2 kind=data}
Trong @ex:hyd-sodium, bạn đã tìm được độ hụt lượng tử 1,357 cho 4s và 0,867 cho 4p. (a) Lấy 1,35 và 0,86 cho các mức kế tiếp, rồi dự đoán năng lượng của 5s và 5p. So với @fig:bhr-sodium-levels. (b) Ánh sáng vàng đến từ bước nhảy từ 3p xuống 3s. Tìm bước sóng cho bước nhảy từ 4p xuống 3s. (c) Một nguyên tử natri ở 4s. Với một photon, nó xuống được mức nào nếu $l$ phải thay đổi một đơn vị? Tìm bước sóng. (d) Trong các giá trị 5,139, 3,035 và $\qty{1.522}{eV}$, bạn cũng gặp giá trị nào ở hiđrô, sai kém không quá 1 phần trăm? Vì sao?
:::

::: exercise exr:hyd-room (Chất khí chứa được bao nhiêu mức?) {level=2 kind=estimation}
Nguyên tử có $n$ lớn thì chính nó cũng lớn. Trong một chất khí, đến lúc nào đó nó sẽ vướng nguyên tử bên cạnh. (a) Lấy $\frac32n^2a$ làm kích thước của nguyên tử, và cho nó vươn đến nửa đường sang nguyên tử bên cạnh. Chứng minh rằng $n$ lớn nhất tỉ lệ với $N^{-1/6}$, trong đó $N$ là số nguyên tử trên một đơn vị thể tích. (b) Tìm $n$ này với $N = \qty{1e23}{m^{-3}}$, như ở lớp ngoài của Mặt Trời. (c) Tìm nó với $N = \qty{1e18}{m^{-3}}$, như trong một ngọn đèn tốt ở phòng thí nghiệm. (d) Về nguyên tắc, các trạng thái liên kết không bao giờ hết. Bạn chờ đợi điều gì ở những vạch cuối của dãy Balmer nếu chất khí đặc lên?
:::

::: exercise exr:hyd-turning-ellipse (Đường elip biết quay) {level=3 kind=derivation}
Một hạt cổ điển chuyển động trong giếng $l(l + 1)/\rho^2 - 2/\rho$. Bây giờ thêm lực hút $-\beta/\rho^2$. (a) Gọi $L^2$ là bình phương mômen động lượng theo đơn vị $\hbar^2$. Chứng minh rằng khoảng cách thay đổi theo thời gian y như với một hạt không có số hạng thêm, nhưng có ${L'}^2 = L^2 - \beta$. (b) Góc thì tăng theo tốc độ ứng với $L$ thật. Chứng minh rằng góc từ một điểm gần nhất đến điểm gần nhất kế tiếp là $360° \times L/L'$. (c) Tính góc ấy với $L^2 = 2$ và $\beta = 0{,}3$. Đường elip quay tới hay quay lui? (d) Độ hụt lượng tử với $l = 1$ và cùng $\beta$ ấy là bao nhiêu? (e) Nói trong một câu xem sự quay ấy và độ hụt có gì chung.
:::

## Khoảng cách

::: exercise exr:hyd-two-p (Khoảng cách ở 2p) {level=1 kind=computation}
Trạng thái 2p có $u = \frac{1}{2\sqrt6}\,\rho^2\,e^{-\rho/2}$. (a) Kiểm tra rằng tổng xác suất bằng 1. (b) Tìm khoảng cách dễ gặp nhất. (c) Tìm khoảng cách trung bình, và so với @eq:hyd-mean-r. (d) Vì sao trung bình lớn hơn khoảng cách dễ gặp nhất? (e) Một quả bóng có năng lượng này và $l = 1$ chuyển động được giữa hai khoảng cách nào?
:::

::: exercise exr:hyd-whose-counts (Các khoảng cách này của ai?) {level=2 kind=data}
Trong ba thí nghiệm với nguyên tử hiđrô, mỗi thí nghiệm đo khoảng cách của electron 2000 lần, @fig:hyd-ex-counts. Trong mỗi thí nghiệm, mọi nguyên tử ở cùng một trạng thái, một trong sáu trạng thái của @tbl:hyd-radial. (a) Tìm số $n$ từ các kích thước. (b) Tìm $l$ từ số khoảng trống. (c) Trong thí nghiệm nào electron không có mômen động lượng? (d) Nếu chỉ có các số đếm ở dưới $2a$, bạn sẽ nhìn vào cột nào để phân biệt 2s với 2p?
:::

::: figure fig:hyd-ex-counts {fig=q2-08-ex-counts width=1}
Số đếm mô phỏng của khoảng cách của electron, 2000 lần cho mỗi trạng thái trong ba trạng thái. Mỗi cột rộng một nửa $a$ trong (a) và rộng một $a$ trong (b) và (c). Dùng cho @exr:hyd-whose-counts.
:::

::: exercise exr:hyd-visits (Ai ghé thăm hạt nhân?) {level=2 kind=computation}
Với $\rho$ nhỏ, các hàm $u$ của @tbl:hyd-radial gần bằng số hạng đầu tiên của chúng. (a) Tìm khả năng electron ở trong một quả cầu nhỏ bán kính $\rho_0$. Chứng minh rằng nó là $\frac43\rho_0^3$ cho 1s, $\frac16\rho_0^3$ cho 2s và $\frac{1}{120}\rho_0^5$ cho 2p. (b) Tính ba số ấy cho quả cầu có bán kính của proton, $\qty{0.84}{fm}$. (c) Proton không phải là một điểm. Ở bên trong nó, lực hút yếu hơn $-2/\rho$. Trong hai mức 2s và 2p, mức nào bị dời nhiều hơn vì chuyện này, và dời theo chiều nào? (d) Để đo bán kính của proton, bạn sẽ dùng hiđrô hay dùng nguyên tử có muon? Hãy nêu lí do bằng con số.
:::

## Các bức hình

::: exercise exr:hyd-read-cuts (Đây là obitan nào?) {level=1 kind=data}
@fig:hyd-ex-cuts cho thấy lát cắt của bốn obitan có $m_l = 0$. (a) Tìm $n$ và $l$ của từng obitan. (b) Xếp chúng theo thứ tự năng lượng. (c) Ở obitan nào có thể gặp electron ngay tại proton? (d) Có người xoay hình (b) đi $90°$. Bây giờ đó là trạng thái nào?
:::

::: figure fig:hyd-ex-cuts {fig=q2-08-ex-cuts width=1}
Lát cắt của bốn obitan, dùng cho @exr:hyd-read-cuts. Đỏ và xám là hai dấu của $\psi$. Mỗi ô có thang riêng.
:::

::: exercise exr:hyd-home-dots (Tự mình làm nguyên tử) {level=2 kind=home}
Bạn cần một máy tính cho được số ngẫu nhiên giữa 0 và 1, và một tờ giấy kẻ ô. Hãy vẽ một dấu thập làm proton và lấy $\qty{2}{cm}$ làm độ dài $a$. Tờ giấy nên rộng ít nhất $\qty{20}{cm}$, vì cứ khoảng một trăm khoảng cách thì có một lớn hơn $\qty{8.4}{cm}$. Với mỗi chấm, lấy năm số ngẫu nhiên từ $w_1$ đến $w_5$. (a) Tính $\rho = -\frac12\ln(w_1w_2w_3)$. Đó là một khoảng cách như thiên nhiên chọn ở trạng thái cơ bản. Sau đó tính $c = 2w_4 - 1$, $z = \rho c$ và $x = \rho\sqrt{1 - c^2}\,\cos(360° \times w_5)$. Đánh chấm tại vị trí $(x, z)$. (b) Làm 50 chấm, có thể cùng làm với bạn bè. Bao nhiêu khoảng cách $\rho$ của bạn nhỏ hơn 1? So với @eq:hyd-share. (c) Tìm trung bình của các khoảng cách rồi so sánh. (d) Vì sao mỗi chấm mới cần các số ngẫu nhiên mới? Trong thí nghiệm, điều này ứng với cái gì?
:::

## Giá trị trung bình

::: exercise exr:hyd-mean-check (Thử sự cân bằng trên 2p) {level=1 kind=computation}
Lấy $u = \frac{1}{2\sqrt6}\,\rho^2\,e^{-\rho/2}$ cho trạng thái 2p. (a) Tính trung bình của $1/\rho$, và so với $1/n^2$. (b) Tính trung bình của $1/\rho^2$, và so với @eq:hyd-one-over-square. (c) Bao nhiêu động năng nằm trong chuyển động quanh proton, và bao nhiêu nằm trong chuyển động ra vào, tính bằng electronvôn? (d) Khoảng cách trung bình là $5a$. Nếu đặt khoảng cách này vào $-2/\rho$ thì bạn được thế năng bằng bao nhiêu? Con số ấy sai đến đâu?
:::

::: exercise exr:hyd-other-balance (Sự cân bằng với các lực khác) {level=2 kind=derivation}
Cho thế năng $U = C\,r^s$ với hằng số $C$. (a) Hãy kéo giãn một trạng thái như ở @der:hyd-balance, và chứng minh rằng $2\langle T\rangle = s\,\langle U\rangle$. (b) Với dao động tử, điều này nói gì, và có khớp với Chương 4 không? (c) Hai quark trong một hạt nặng hút nhau, và ở khoảng cách lớn thì lực ấy không phụ thuộc khoảng cách. Bao nhiêu phần của năng lượng $\langle T\rangle + \langle U\rangle$ là động năng? (d) Điều gì xảy ra khi $s = -2$? So với @exr:hyd-other-pulls.
:::

## Họ hàng

::: exercise exr:hyd-exciton (Một nguyên tử trong tinh thể) {level=2 kind=estimation}
Trong tinh thể đồng oxit, lực hút giữa hai điện tích chỉ bằng lực hút trong chân không chia cho khoảng 7,5. Một electron và chỗ trống mà nó để lại làm thành một cặp. Các mức của cặp này theo $-\qty{0.092}{eV}/n^2$ [@kazimierczuk2014]. (a) Tìm khối lượng rút gọn của cặp theo đơn vị $m_\mathrm{e}$. (b) Tìm độ dài $a$ của nó theo nanômét. (c) Với $n = 25$ thì $n^2a$ lớn chừng nào? (d) Tìm năng lượng liên kết với $n = 25$. Vì sao người ta làm thí nghiệm ở nhiệt độ gần $\qty{1}{K}$?
:::

::: exercise exr:hyd-tritium (Hạt nhân biến đổi) {level=3 kind=derivation}
Triti là hiđrô có hạt nhân nặng với điện tích $e$. Hạt nhân này phân rã. Một electron nhanh bay đi ngay, và còn lại một hạt nhân heli có điện tích $2e$. Với electron của nguyên tử, việc này xảy ra nhanh đến mức hàm sóng của nó không kịp thay đổi. (a) Viết hàm sóng trước khi phân rã và trạng thái cơ bản của He⁺. Lấy $\mu = m_\mathrm{e}$ cho cả hai. (b) Tìm khả năng electron ở trạng thái cơ bản của He⁺ sau khi phân rã. (c) Trong các trường hợp khác thì đã xảy ra chuyện gì? (d) Chứng minh rằng năng lượng trung bình của electron sau khi phân rã là $-\qty{40.8}{eV}$. Vì sao nó cao hơn trạng thái cơ bản của He⁺?
:::

## Động lượng

::: exercise exr:hyd-momentum-size (Kích thước nguyên tử từ các động lượng) {level=2 kind=data}
Một thí nghiệm như ở Mục 9 cho mật độ $|\Phi|^2$ của động lượng với ba nguyên tử có một electron, tất cả ở trạng thái cơ bản, @fig:hyd-ex-momenta. Động lượng tính theo đơn vị $\hbar/a_0$. (a) Tại động lượng $\hbar/a_0$, $|\Phi|^2$ của hiđrô đã giảm bao nhiêu lần? (b) Hai đường cong kia giảm chừng ấy lần ở động lượng nào? (c) Tìm $a$ cho từng nguyên tử. (d) Một trong hai là positronium, còn cái kia là một ion. Đó là ion nào?
:::

::: figure fig:hyd-ex-momenta {fig=q2-08-ex-momenta width=0.8}
Mật độ động lượng của ba nguyên tử có một electron, mỗi đường đã chia cho giá trị của nó tại số không. Dùng cho @exr:hyd-momentum-size.
:::

::: exercise exr:hyd-fast-electrons (Bao nhiêu lần nó chạy nhanh?) {level=1 kind=computation}
Ở trạng thái cơ bản, khả năng gặp $q$ lớn hơn một giá trị lớn $Q$ vào khoảng $\frac{32}{5\pi Q^5}$. (a) Suy ra điều này từ @eq:hyd-momentum-shell với $q \gg 1$. (b) Bao nhiêu lần thì electron nhanh hơn $\qty{2.2e7}{m/s}$, tức là nhanh hơn mười lần tốc độ của Bohr? (c) Khi ấy động năng lớn hơn $\qty{1360}{eV}$, trong khi năng lượng liên kết của electron là 13,6. Năng lượng ấy từ đâu ra? (d) Electron phải ở gần nơi nào khi người ta gặp một động lượng như thế? Dùng @thm:cmt-robertson.
:::

## Các mức

::: exercise exr:hyd-lab-mistakes (Tìm chỗ sai) {level=2 kind=data}
Ba sinh viên làm @lab:hyd-levels với các vạch 2 đến $n$ của hiđrô. Mỗi người mắc một lỗi. @fig:hyd-ex-mistakes cho thấy các độ lệch của họ, tính theo phần triệu của mức $n = 2$. Một người lấy các bước sóng trong không khí. Một người khác lấy $R_\infty = \qty{109737.316}{cm^{-1}}$, giá trị cho hạt nhân có khối lượng vô hạn. Người thứ ba gán cho một vạch số $n$ sai. (a) Đồ thị nào ứng với lỗi nào? (b) Tính độ lệch của vạch 2 đến 5 cho hai lỗi đầu. Bước sóng của nó trong không khí là $\qty{434.0472}{nm}$. (c) Vì sao trong hai đồ thị ấy, độ lệch phụ thuộc $n$? (d) Ở trường hợp thứ ba, vạch có $\lambda = \qty{389.0166}{nm}$ trong chân không, và bạn sinh viên lấy $n = 9$. Số nào mới đúng?
:::

::: figure fig:hyd-ex-mistakes {fig=q2-08-ex-mistakes width=1}
Độ lệch của ba sinh viên, tính theo phần triệu của độ sâu của mức $n = 2$. Dùng cho @exr:hyd-lab-mistakes.
:::
