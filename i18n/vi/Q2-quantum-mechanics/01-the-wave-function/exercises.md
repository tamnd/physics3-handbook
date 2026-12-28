---
title: Bài tập
source: content/Q2-quantum-mechanics/01-the-wave-function/exercises.md
source_hash: "7512d680"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Danh sách này gồm các bài tập của nửa đầu chương.

## Hai đường đến một chỗ

::: exercise exr:wfn-faster-electrons (Electron nhanh hơn) {level=1 kind=computation}
Các electron trong @ex:wfn-bach nay có năng lượng gấp bốn, $\qty{2400}{eV}$. Hai khe giữ nguyên. (a) Tìm bước sóng. (b) Tìm góc giữa hai vân sáng cạnh nhau, và góc của chỗ tối đầu tiên. (c) Bướu của một khe kết thúc ở góc $\lambda/a$. Số vân nằm dưới bướu có thay đổi không?
:::

::: exercise exr:wfn-unequal (Hai mũi tên dài ngắn khác nhau) {level=1 kind=computation}
Tại một chỗ trên màn, hai biên độ có độ dài $|\Psi_1| = 3$ và $|\Psi_2| = 1$, @fig:wfn-ex-unequal. (a) Khi chỉ một khe mở, bạn được những số đếm nào? (b) Khi cả hai khe mở, số đếm lớn nhất và nhỏ nhất là bao nhiêu? (c) Khi hai mũi tên hợp với nhau góc $90^\circ$ và góc $60^\circ$, số đếm là bao nhiêu? (d) Vì sao không có chỗ nào tối hoàn toàn?
:::

::: figure fig:wfn-ex-unequal {fig=q2-01-ex-unequal width=0.8}
Hai biên độ có độ dài 3 và 1. (a) Mũi tên thứ hai bắt đầu từ ngọn của mũi tên thứ nhất, và ngọn của nó có thể ở bất kì điểm nào trên đường tròn. (b) Hai mũi tên vuông góc với nhau, cùng với tổng của chúng.
:::

::: exercise exr:wfn-third (Nơi khe thứ hai lấy bớt electron) {level=2 kind=computation}
Khe 1 đang mở, và bạn mở thêm khe 2. Hai khe giống nhau. (a) Với những pha tương đối nào thì số đếm tại một chỗ giảm đi? (b) Phần đó chiếm bao nhiêu của mỗi khoảng vân? (c) Trong thí nghiệm của @ex:wfn-bach, vùng đầu tiên như vậy nằm giữa hai góc nào trên màn? Bỏ qua sự thay đổi chậm của $P_1$.
:::

::: exercise exr:wfn-total (Tổng số không đổi) {level=2 kind=derivation}
(a) Chứng minh rằng trung bình của @eq:wfn-cross-term trên một vòng trọn của $\delta$ là $P_1 + P_2$. (b) Một người bạn thấy rằng khi cả hai khe mở, năm khoảng vân nhận 6200 electron trong một giờ. Trong một giờ, một khe đưa khoảng bao nhiêu electron tới cùng phần đó của màn? (c) Chỗ sáng có số đếm gấp bốn lần của một khe. Phần nào của khoảng vân nhận nhiều hơn tổng $P_1 + P_2$?
:::

::: exercise exr:wfn-phase-voltage (Tạo pha bằng điện thế) {level=3 kind=computation}
Sau khe 2, electron bay qua một ống nhỏ dài $l = \qty{1.0}{\micro m}$ có điện thế $V_0$, @fig:wfn-ex-tube. Năng lượng của electron là $E = \qty{600}{eV}$, và $V_0$ nhiều nhất là vài chục milivôn. (a) Chứng minh rằng ống làm sóng của khe 2 có thêm pha $\varphi = eV_0l/(\hbar v)$. (b) $V_0$ bằng bao nhiêu thì giữa màn trở nên tối? (c) Bạn muốn các vân đứng yên với sai lệch không quá một phần hai mươi khoảng vân. Điện thế phải ổn định đến mức nào? (d) Kết quả này nói gì về các thành khe?
:::

::: figure fig:wfn-ex-tube {fig=q2-01-ex-tube width=0.8}
Hai khe, sau mỗi khe có một ống kim loại ngắn dài $l$. Ống sau khe 2 có điện thế $V_0$, ống sau khe 1 có điện thế bằng không. Hình là sơ đồ, không theo tỉ lệ.
:::

## Từ xác suất đến số đếm

::: exercise exr:wfn-read-density (Đọc một mật độ) {level=1 kind=computation}
@fig:wfn-ex-density cho mật độ xác suất của một hạt trên một đường thẳng. (a) Kiểm tra rằng mật độ này đã được chuẩn hoá. (b) Tìm xác suất để hạt ở giữa $\qty{1}{nm}$ và $\qty{2}{nm}$, và ở giữa $\qty{2.5}{nm}$ và $\qty{4}{nm}$. (c) Tìm $|\Psi|$ tại $x = \qty{2}{nm}$, kèm đơn vị. (d) Hình này không cho biết điều gì về $\Psi$?
:::

::: figure fig:wfn-ex-density {fig=q2-01-ex-density width=0.8}
Một mật độ xác suất có ba bậc: $\qty{0.10}{nm^-1}$ từ 0 đến $\qty{1}{nm}$, $\qty{0.30}{nm^-1}$ từ 1 đến $\qty{3}{nm}$, và $\qty{0.15}{nm^-1}$ từ 3 đến $\qty{5}{nm}$.
:::

::: exercise exr:wfn-strip-scatter (Một dải của màn) {level=1 kind=computation}
Dải ở giữa màn nhận phần $p = 0{,}0547$ của số electron, @ex:wfn-strip. Bạn ghi được 5240 electron. (a) Bạn trông đợi bao nhiêu electron trong dải, và độ lệch chuẩn là bao nhiêu? (b) Bạn đếm được 252. Số này cách số trông đợi mấy độ lệch chuẩn? (c) Bạn đo tiếp cho đến khi có số electron gấp đôi. Lúc này bạn trông đợi bao nhiêu?
:::

::: exercise exr:wfn-how-many (Chỗ tối không tối hẳn) {level=3 kind=estimation}
Trong một dụng cụ thật, dải ở chỗ tối đầu tiên nhận một phần $q$ của số đếm mà nó sẽ nhận nếu không có giao thoa, với $q$ nằm giữa 0 và 1. (a) Lập công thức cho số electron cần có để thấy chỗ trũng với năm độ lệch chuẩn. (b) Tính số đó với $q = 0{,}25$; 0,5 và 0,9, khi $p_0 = 0{,}0265$. (c) Nếu mỗi giây có một electron thì mỗi trường hợp mất bao lâu? (d) Bạn cũng có thể dùng ba chỗ tối còn lại giữa năm vân sáng. Nếu cả bốn chỗ tối giống nhau, cách này làm giảm số electron cần có bao nhiêu lần?
:::

::: exercise exr:wfn-cryo (Bức ảnh với ít electron) {level=2 kind=context}
Kính hiển vi electron chụp ảnh các protein nằm trong băng. Mỗi electron đập vào protein đều có thể làm hỏng nó. Vì vậy một bức ảnh chỉ được dùng khoảng 20 electron cho mỗi ô vuông $\qty{0.1}{nm} \times \qty{0.1}{nm}$. (a) Độ tản mạn của số đếm trong một ô là bao nhiêu, tính bằng số và bằng phần trăm? (b) Protein làm số đếm của một ô thay đổi khoảng 5 phần trăm. Bạn có thấy được điều đó trong một bức ảnh không? (c) Máy tính cộng ảnh của $M$ phân tử giống nhau, nằm theo cùng một hướng. Cần bao nhiêu phân tử để độ tản mạn còn 1 phần trăm?
:::

## Hạt phải ở đâu đó

::: exercise exr:wfn-tent (Hình mái lều) {level=2 kind=computation}
Một hàm sóng có dạng mái lều, @fig:wfn-ex-tent: $\Psi = N(1 - |x|/b)$ khi $|x| < b$ và bằng không ở ngoài. (a) Tìm công thức của $N$, và giá trị của nó khi $b = \qty{2.0}{nm}$. (b) Tìm xác suất để hạt ở nơi có $|x| < b/2$. (c) Một người bạn lấy diện tích dưới $\Psi$ thay vì dưới $|\Psi|^2$ và được 75 phần trăm. Bạn ấy sai ở đâu, và vì sao đáp số đúng lại lớn hơn?
:::

::: figure fig:wfn-ex-tent {fig=q2-01-ex-tent width=1}
(a) Hàm sóng của @exr:wfn-tent, một mái lều có nửa bề rộng $b$. (b) Mật độ xác suất của nó. Phần tô đậm là xác suất để $|x| < b/2$.
:::

::: exercise exr:wfn-behind-slits (Ngay phía sau hai khe) {level=2 kind=derivation}
Ngay phía sau hai khe mở rộng $a = \qty{62}{nm}$, hàm sóng bằng $N$ trên cửa của khe 1, bằng $Ne^{i\varphi}$ trên cửa của khe 2, và bằng không ở mọi chỗ khác, @fig:wfn-ex-two-boxes. (a) Tìm $N$ bằng công thức và bằng số. (b) Xác suất tìm thấy electron ở khe 2 là bao nhiêu, và nó phụ thuộc $\varphi$ thế nào? (c) Vì sao $\varphi$ không có ảnh hưởng ở đây mà lại có ảnh hưởng lớn trên màn?
:::

::: figure fig:wfn-ex-two-boxes {fig=q2-01-ex-two-boxes width=0.8}
Mật độ xác suất ngay phía sau hai khe. Mỗi cửa rộng $a$, và tâm của hai cửa cách nhau $d$. Các con số là của thí nghiệm.
:::

::: exercise exr:wfn-tails (Đuôi phải giảm nhanh đến mức nào?) {level=2 kind=derivation}
(a) Chứng minh rằng $f = 1/\sqrt{x^2 + b^2}$ chuẩn hoá được, và tìm $N$. Dùng $\int \mathrm{d}x/(x^2 + b^2) = \frac{1}{b}\arctan(x/b)$. (b) Tìm xác suất để $|x| < b$. (c) Khi $|x|$ lớn, một hàm sóng giảm như $|x|^{-n}$. Với những $n$ nào thì nó chuẩn hoá được? (d) Chỉ đòi hỏi $\Psi$ tiến tới không ở xa thì chưa đủ. Hãy cho một ví dụ.
:::

::: exercise exr:wfn-beam-current (Electron trong kính hiển vi) {level=1 kind=estimation}
Chùm tia của một kính hiển vi electron có dòng điện $\qty{1.0}{nA}$. Các electron có năng lượng $\qty{100}{keV}$ và chuyển động với tốc độ $\qty{1.64e8}{m/s}$. (a) Mỗi giây có bao nhiêu electron tới? (b) Trên mỗi mét của chùm có bao nhiêu electron, và trung bình chúng cách nhau bao xa? (c) Mẫu dày $\qty{100}{nm}$. Có thường xảy ra chuyện hai electron cùng ở trong mẫu không?
:::

## Có đúng là bình phương không?

::: exercise exr:wfn-two-counters (Gộp hai kết quả làm một) {level=1 kind=data}
Hai trong số các kết quả ở @tbl:wfn-kappa được đo bằng máy đếm photon: $0{,}0034 \pm 0{,}0038$ và $0{,}0064 \pm 0{,}0119$ [@sinha2010]. (a) Gộp chúng thành một giá trị trung bình. Cho mỗi kết quả trọng số $1/u^2$, trong đó $u$ là độ lệch chuẩn của nó. (b) Độ lệch chuẩn của trung bình này bằng một chia cho căn bậc hai của tổng các trọng số. Hãy tính nó. (c) Ở gần luật bình phương, $\kappa = 0{,}26\,(s - 2)$ với số mũ $s$. Hai máy đếm cho số mũ nào, với độ lệch chuẩn bao nhiêu? (d) Vì sao kết quả thứ hai làm thay đổi ít như vậy?
:::

::: exercise exr:wfn-eight-runs (Tám số đếm) {level=2 kind=computation}
Một lớp học làm lại phép kiểm tra với ba khe. Các số đếm trong bảng là số tự đặt ra, và mọi lần đo dài như nhau. (a) Tính $\varepsilon$, nhớ trừ đi số đếm khi mọi khe đều đóng. (b) Tìm độ lệch chuẩn của $\varepsilon$. Mỗi số đếm $n$ có độ tản mạn $\sqrt{n}$, và các phương sai cộng với nhau. (c) Tìm $\kappa$ và độ lệch chuẩn của nó. Kết quả có phù hợp với quy tắc Born không? (d) Lớp học muốn độ lệch chuẩn của $\kappa$ bằng 0,001. Họ phải đo lâu gấp bao nhiêu lần?

| Khe mở | không khe nào | $A$ | $B$ | $C$ | $A$, $B$ | $B$, $C$ | $A$, $C$ | $A$, $B$, $C$ |
|---|---|---|---|---|---|---|---|---|
| Số đếm | 52 | 1040 | 1012 | 1061 | 4028 | 4110 | 4133 | 9330 |

: Các số đếm tự đặt ra cho @exr:wfn-eight-runs. {#tbl:wfn-eight-runs}
:::

::: exercise exr:wfn-dead-time (Máy đếm bị mù trong chốc lát) {level=3 kind=derivation}
Sau mỗi photon, máy đếm bị mù trong một khoảng thời gian ngắn $\tau$, gọi là thời gian chết. Nếu photon tới với tốc độ đếm $r$ thì máy chỉ khoảng $r(1 - r\tau)$. (a) Giải thích công thức này. (b) Khi một khe mở, tốc độ đếm ở giữa màn là $r_1$. Chứng minh rằng máy đếm cho $\kappa = -6r_1\tau$, dù quy tắc Born vẫn đúng. (c) Tìm $\kappa$ khi $\tau = \qty{50}{ns}$ và tốc độ đếm là $\qty{1.0e5}{s^-1}$ với cả ba khe mở. (d) Muốn sai số này dưới 0,001 thì tốc độ đếm ở chỗ sáng nhiều nhất là bao nhiêu?
:::
