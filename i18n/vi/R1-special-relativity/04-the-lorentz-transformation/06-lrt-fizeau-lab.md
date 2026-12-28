---
title: "Thực hành: ánh sáng trong nước chảy"
source: content/R1-special-relativity/04-the-lorentz-transformation/06-lrt-fizeau-lab.md
source_hash: "b48b29c8"
translator: agent
reviewed_by: ""
---

Ánh sáng đi qua nước đứng yên với tốc độ $c/n$, trong đó $n = 1{,}333$ là chiết suất của nước. Nếu nước chảy thì sao? Quy tắc Galilei cộng trọn vẹn tốc độ của nước. Năm 1818, Augustin Fresnel cho rằng một vật chuyển động chỉ kéo theo ánh sáng một phần. Năm 1851, Hippolyte Fizeau đem câu hỏi ra thử nghiệm với nước chảy trong ống [@fizeau1851]. Nửa thế kỉ sau, thuyết tương đối giải thích các con số của ông từ @eq:lrt-add. Bài thực hành này đọc lại các con số ấy.

## Sự kéo theo suy ra từ phép cộng vận tốc

Cho nước chảy dọc theo trục $x$ của phòng thí nghiệm với tốc độ $w$, và cho ánh sáng đi trong nước theo chiều dòng chảy. Trong hệ quy chiếu của nước, nước đứng yên và ánh sáng đi với tốc độ $c/n$. Phòng thí nghiệm thấy hệ quy chiếu ấy chuyển động với tốc độ $w$.

::: derivation der:lrt-drag (Tốc độ ánh sáng trong nước chảy)
Thay $u' = c/n$ và $v = w$ vào @eq:lrt-add:

$$
u = \frac{c/n + w}{1 + w/(nc)} .
$$

Tốc độ $w$ rất nhỏ so với $c$, nên tới bậc nhất theo $w/c$, $1/(1 + w/(nc))$ bằng $1 - w/(nc)$. Nhân ra và giữ các số hạng bậc nhất:

$$
u = \left(\frac{c}{n} + w\right)\left(1 - \frac{w}{nc}\right) = \frac{c}{n} + w - \frac{w}{n^2} - \frac{w^2}{nc} .
$$

Số hạng cuối là số hạng bậc hai, ta bỏ nó đi. Phần còn lại là

$$
u = \frac{c}{n} + \left(1 - \frac{1}{n^2}\right) w .
$$ {#eq:lrt-drag}
:::

Ánh sáng chỉ nhận thêm một phần $f = 1 - 1/n^2$ của tốc độ nước. Phần nhận thêm này được gọi là **sự kéo theo ánh sáng**, và $f$ là hệ số kéo theo Fresnel. Với nước, $f = 1 - 1/1{,}333^2 = 0{,}437$. Trong chân không $n = 1$ và $f = 0$, nên ánh sáng giữ tốc độ $c$, đúng như phải thế. Trong một môi trường có $n$ lớn, ánh sáng sẽ bò rất chậm, và $f$ sẽ tiến gần 1, tức sự kéo theo hoàn toàn của Galilei.

Năm 1818, Fresnel đã tìm ra cùng hệ số này từ hình ảnh một lớp ête mà vật chuyển động kéo theo một phần. Thuyết tương đối không cần ête. Hệ số đến từ quy tắc cộng vận tốc, vốn chẳng biết gì về nước.

::: example ex:lrt-drag-water (Ánh sáng trong nước chảy \qty{7}{m/s})
*Bài toán.* Nước chảy với tốc độ \qty{7.059}{m/s}, tốc độ lớn nhất trong thí nghiệm của Fizeau. Ánh sáng đi theo chiều dòng chảy nhanh hơn trong nước đứng yên bao nhiêu?

*Lời giải.* Trong nước đứng yên, ánh sáng đi với tốc độ $c/n = 2{,}998 \times 10^8/1{,}333 = \qty{2.249e8}{m/s}$. Theo @eq:lrt-drag, dòng chảy thêm vào $f w = 0{,}437 \times 7{,}059 = \qty{3.09}{m/s}$.

*Kiểm tra.* Phần thêm vào cỡ 1 phần $10^8$ của tốc độ ánh sáng trong nước. Số hạng bậc hai, $f w^2/(nc)$, cỡ \qty{5e-8}{m/s}, quá nhỏ để có ảnh hưởng.
:::

## Dụng cụ của Fizeau

Không đồng hồ nào đo được phần thêm \qty{3}{m/s} trên \qty{2.25e8}{m/s}. Fizeau so sánh hai chùm sáng bằng giao thoa, như Michelson và Morley về sau làm với gió ête (@sec:gal-michelson-morley). @fig:lrt-fizeau-setup cho thấy sơ đồ.

Một thấu kính biến ánh sáng mặt trời thành một chùm song song, và hai khe cắt từ đó ra hai chùm. Mỗi chùm chạy dọc theo một trong hai ống thủy tinh dài \qty{1.487}{m}, đường kính trong \qty{5.3}{mm}. Nước chảy qua hai ống theo hai chiều ngược nhau. Ở đầu xa, một thấu kính hội tụ cả hai chùm lên một gương đặt tại tiêu điểm của nó. Gương gửi mỗi chùm trở lại qua ống kia. Vậy một chùm đi xuôi dòng trong cả hai ống, còn chùm kia đi ngược dòng trong cả hai ống. Hai chùm gặp lại nhau ở điểm xuất phát và tạo ra một hệ vân, mà Fizeau quan sát qua một thị kính có thang chia.

Khí nén đẩy nước từ các bình thủy tinh, với áp suất tới hai atmôtphe. Fizeau tìm tốc độ của nước từ thể tích chảy ra trong một giây, chia cho tiết diện của một ống. Ông thấy các vân dịch chuyển ở \qty{2}{m/s} và đo tốt độ dịch chuyển ở 4 tới \qty{7}{m/s} [@fizeau1851].

::: figure fig:lrt-fizeau-setup {fig=r1-04-fizeau-setup width=1}
Sơ đồ dụng cụ của Fizeau năm 1851. Ánh sáng từ một khe tách thành hai chùm chạy dọc theo hai ống nước dài \qty{1.487}{m}. Một thấu kính và một gương gửi mỗi chùm trở lại qua ống kia. Chùm vẽ nét liền đi xuôi dòng trong cả hai ống, còn chùm vẽ nét đứt đi ngược dòng. Hai chùm gặp nhau trong thị kính.
:::

::: derivation der:lrt-fizeau-shift (Độ dịch chuyển của các vân)
Cho mỗi ống có chiều dài $L$. Chùm xuôi dòng đi hết $2L$ trong nước với tốc độ $c/n + fw$, còn chùm ngược dòng đi hết $2L$ với tốc độ $c/n - fw$. Hiệu các thời gian của chúng là

$$
\Delta t = \frac{2L}{c/n - fw} - \frac{2L}{c/n + fw} = \frac{4Lfw}{c^2/n^2 - f^2w^2} .
$$

Số hạng $f^2w^2$ nhỏ hơn $c^2/n^2$ cỡ $10^{-16}$ lần, nên $\Delta t = 4Ln^2fw/c^2$. Ánh sáng có bước sóng $\lambda$ trong không khí tạo ra $c/\lambda$ sóng mỗi giây. Một độ trễ $\Delta t$ làm các vân dịch đi $c\,\Delta t/\lambda$ vân so với chỗ của chúng khi nước đứng yên. Fizeau đảo chiều dòng chảy, việc này đổi vai trò của hai chùm và làm các vân dịch về phía kia. Độ dịch chuyển giữa hai chiều chảy lớn gấp đôi:

$$
\Delta N = \frac{8Ln^2fw}{\lambda c} .
$$ {#eq:lrt-fizeau-shift}
:::

Fizeau gọi độ dịch chuyển so với khi nước đứng yên là độ dịch đơn, và độ dịch chuyển giữa hai chiều chảy là độ dịch kép.

## Dự đoán

Giá trị của $f$ quyết định độ dịch kép. Fizeau tính ba trường hợp cho các ống và dòng chảy nhanh nhất của ông [@fizeau1851]. Nếu ête đứng yên và nước hoàn toàn không kéo theo ánh sáng, thì $f = 0$ và các vân không dịch chuyển. Nếu nước kéo theo ánh sáng hoàn toàn, thì $f = 1$ và độ dịch kép là 0,92 vân. Với hệ số của Fresnel, độ dịch kép là 0,40 vân. Theo @eq:lrt-drag, thuyết tương đối cho đúng hệ số của Fresnel.

Bài báo không cho bước sóng. Với $\lambda = \qty{530}{nm}$, một màu lục ở giữa phổ ánh sáng mặt trời, là lựa chọn của riêng ta, @eq:lrt-fizeau-shift cho

$$
\Delta N = \frac{8 \times 1.487 \times 1.7769 \times 0.4372 \times 7.059}{530 \times 10^{-9} \times 2.998 \times 10^8} = 0.4106
$$

với hệ số của Fresnel, và $0{,}4106/0{,}4372 = 0{,}939$ với sự kéo theo hoàn toàn. Các giá trị này gần với 0,40 và 0,92 của Fizeau. Tỉ số của hai giá trị không phụ thuộc vào $\lambda$: nó chính là $f$, bằng 0,437 theo các con số của ta và $0{,}40/0{,}92 = 0{,}435$ theo các con số của ông.

::: lab lab:lrt-fizeau (Các con số của Fizeau) {kind=data data=fizeau-1851}
*Dữ liệu.* Bộ dữ liệu `fizeau-1851` chứa các con số trong bài báo của Fizeau đăng trên Comptes rendus năm 1851 [@fizeau1851]. Các ống dài \qty{1.487}{m}, đường kính trong \qty{5.3}{mm}, và nước chảy với tốc độ \qty{7.059}{m/s}. Trung bình của mười chín lần quan sát cho độ dịch đơn 0,23 vân, tức độ dịch kép 0,46 vân. Bài báo cũng cho ba dự đoán của phần trước, và kết quả của một phép thử với không khí chuyển động \qty{25}{m/s}. Bộ dữ liệu còn chứa lần lặp lại thí nghiệm của Michelson và Morley năm 1886 [@michelson1886].

*Các bước.*

1. Ghi lại độ dịch kép quan sát được, $2 \times 0{,}23 = 0{,}46$ vân.
2. Lấy độ dịch kép của Fizeau cho sự kéo theo hoàn toàn, 0,92 vân. Con số này đã chứa chiều dài, tốc độ, chiết suất và bước sóng trong thí nghiệm của ông, nên không cần con số nào khác.
3. Theo @eq:lrt-fizeau-shift, độ dịch tỉ lệ với $f$. Vậy tỉ số $0{,}46/0{,}92$ là giá trị của $f$ mà thí nghiệm cho.
4. Tính $1 - 1/n^2$ với $n = 1{,}333$, rồi so sánh với giá trị ấy.
5. Tìm sai số của giá trị ấy do chữ số in cuối cùng của 0,23 gây ra.
6. Tính số Reynolds $wd/\nu$ của dòng chảy, với $d = \qty{5.3}{mm}$ và $\nu = \qty{1.0e-6}{m^2/s}$ cho nước, để biết dòng chảy là chảy tầng hay chảy rối.
:::

## Phân tích

Các bước cho một giá trị đầu tiên của $f$. Còn lại hai câu hỏi: giá trị ấy chắc chắn đến đâu, và nước có chảy với tốc độ đo được ở chỗ ánh sáng đi qua hay không.

::: example ex:lrt-fizeau-lab (Hệ số kéo theo từ độ dịch của Fizeau)
*Bài toán.* Hãy tìm $f$ từ các con số của Fizeau, cùng với sai số do cách in, rồi so sánh với $1 - 1/n^2$.

*Lời giải.* Tỉ số là $f = 0{,}46/0{,}92 = 0{,}50$. Fizeau in 0,23 với hai chữ số, nên độ dịch đơn nằm giữa 0,225 và 0,235. Khi đó độ dịch kép nằm giữa 0,45 và 0,47, và $f$ nằm giữa 0,49 và 0,51. Hệ số của Fresnel và của thuyết tương đối là $1 - 1/1{,}333^2 = 0{,}437$. Ête tự do, $f = 0$, và sự kéo theo hoàn toàn, $f = 1$, đều nằm rất xa ngoài khoảng ấy (@fig:lrt-fizeau-shift).

*Kiểm tra.* Bài báo không in mười chín số đọc, nên không biết độ tản mát của chúng. Fizeau nói chúng khá phù hợp với nhau. Sai số thật có thể lớn hơn mức mà cách in gợi ra, và phần phân tích dưới đây tìm một nguyên nhân mà cách in không thể cho thấy.
:::

Giá trị 0,50 lớn hơn 0,437 nhiều hơn mức các chữ số in cho phép. Một kết quả xa giá trị được chấp nhận không phải là một bài thực hành thất bại; nó chỉ ra một nguyên nhân. Chính Fizeau đã nêu một nguyên nhân. Nước không chảy với cùng một tốc độ trên khắp tiết diện ống. Nó chảy nhanh nhất ở giữa và đứng yên ở thành ống, và ánh sáng có thể đi chủ yếu qua phần giữa ống.

Bước 6 cho thấy tốc độ thay đổi ra sao. Với $w = \qty{7.059}{m/s}$ và $d = \qty{5.3}{mm}$, số Reynolds bằng $7{,}059 \times 0{,}0053/10^{-6} = 3{,}7 \times 10^4$. Dòng chảy trong ống có số Reynolds trên vài nghìn là dòng chảy rối. Các xoáy trộn nước trên khắp tiết diện ống, nên tốc độ gần như đều, trừ một lớp mỏng sát thành. Một dòng chảy tầng sẽ có tốc độ trên trục gấp đôi tốc độ trung bình, còn dòng chảy rối chỉ hơn khoảng một phần năm. Năm 1886, Michelson và Morley đo phân bố tốc độ trong các ống của họ và thấy tốc độ trên trục bằng 1,165 lần tốc độ trung bình [@michelson1886]. Nếu ánh sáng trong các ống của Fizeau gặp tốc độ trên trục với hệ số ấy, thì $f = 0{,}50/1{,}165 = 0{,}43$. Giá trị thật nằm giữa 0,43 và 0,50, và hệ số 0,437 nằm gần đầu dưới.

Fizeau kết thúc bài báo bằng việc ủng hộ định luật của Fresnel. Michelson và Morley lặp lại thí nghiệm với các ống có đường kính \qty{28}{mm} và dài tới \qty{6}{m}. Lấy tốc độ trên trục, họ tìm được $f = 0{,}434$, với sai số có thể tới 0,02, so với $1 - 1/n^2 = 0{,}437$ [@michelson1886]. Lớp ête đằng sau hình ảnh của Fresnel không đứng vững, nhưng định luật thì còn, như một trường hợp của phép cộng vận tốc.

::: figure fig:lrt-fizeau-shift {fig=r1-04-fizeau-shift width=1 interactive=lrt-fizeau}
Độ dịch kép của các vân theo tốc độ của nước. Mỗi dự đoán tăng tỉ lệ với tốc độ, và đường của nó kéo dài tới \qty{8}{m/s}. Tại \qty{7.059}{m/s}, nó có giá trị trong bài báo của Fizeau: bằng không với ête đứng yên, 0,40 với sự kéo theo của Fresnel và của thuyết tương đối, và 0,92 với sự kéo theo hoàn toàn. Quan sát, 0,46, là trung bình của mười chín số đọc. Nó được vẽ thành một chấm rỗng nhỏ giữa hai vạch chặn rộng, ở 0,45 và 0,47, là khoảng do chữ số in cuối cùng.
:::

::: check chk:lrt-fizeau
1. Hãy tìm hệ số kéo theo $f$ của thủy tinh có $n = 1{,}50$.
2. Vì sao độ dịch kép không còn phụ thuộc vào bước sóng khi đã chia cho độ dịch ứng với sự kéo theo hoàn toàn?
3. Theo @eq:lrt-fizeau-shift, với hệ số của Fresnel, các ống của Fizeau sẽ cho độ dịch kép bao nhiêu ở \qty{4}{m/s}? Hãy dùng 0,40 vân ở \qty{7.059}{m/s} của ông.
4. Không khí của Fizeau chuyển động với tốc độ \qty{25}{m/s}, và $n = 1{,}0003$ đối với không khí. Hãy tìm $f$, và giải thích vì sao ông không thấy vân dịch chuyển.
:::
