---
title: Trục giữa
source: content/M3-analytical-mechanics/07-rigid-bodies/06-rgd-intermediate-axis.md
source_hash: "00000000"
translator: agent:m1ch12
reviewed_by: ""
---

Quay quanh cạnh dài hoặc quanh trục xuyên qua màn hình, chiếc điện thoại chỉ lắc nhẹ. Quay quanh cạnh ngắn, nó lật ngược. @sec:rgd-kinetic-energy đã thấy điều này qua các đường đi của $\mathbf{L}$, nhưng chưa nói được một lần tung rời trục giữa nhanh đến đâu. Các phương trình Euler cho tốc độ ấy chỉ sau vài dòng đại số. Chúng cũng cho thời gian giữa hai lần lật, và giải thích một chiếc ốc tai hồng đã lật ngược trong vũ trụ.

## Những dao động lắc nhỏ

Cho một vật tự do quay với tốc độ $\Omega$ quanh một trục chính $k$, với các thành phần nhỏ $\eta_i$ và $\eta_j$ quanh hai trục kia. Lấy $i$, $j$, $k$ theo thứ tự vòng của 1, 2, 3. Tốc độ biến thiên của $\omega_k$ trong @eq:rgd-euler là tích của hai thành phần nhỏ, nên ở bậc nhất $\omega_k$ giữ nguyên bằng $\Omega$. Hai phương trình kia trở thành

$$ I_i\dot\eta_i = (I_j - I_k)\,\Omega\,\eta_j , \qquad I_j\dot\eta_j = (I_k - I_i)\,\Omega\,\eta_i . $$

Lấy đạo hàm theo thời gian của phương trình đầu rồi thay phương trình sau vào:

$$ \ddot\eta_i = -\Omega^2\,\frac{(I_k - I_i)(I_k - I_j)}{I_iI_j}\,\eta_i , $$ {#eq:rgd-wobble}

và $\eta_j$ cũng vậy. Nếu $I_k$ là mômen lớn nhất hoặc nhỏ nhất, hai thừa số ở tử số cùng dấu. Khi đó phân số dương, và các thành phần nhỏ dao động như một lò xo, với tần số góc bằng $\Omega$ nhân căn bậc hai của phân số. Nếu $I_k$ là mômen ở giữa, hai thừa số trái dấu. Khi đó các thành phần nhỏ lớn dần, giống như một độ lệch khỏi vị trí cân bằng không bền ở @sec:sml-stability.

::: derivation der:rgd-growth (Tốc độ tăng quanh trục giữa)
Cho $I_1 < I_2 < I_3$ và quay vật quanh trục 2, tức là $k = 2$, $i = 3$ và $j = 1$. Khi đó $(I_k - I_i)(I_k - I_j) = (I_2 - I_3)(I_2 - I_1)$, một số âm. Vậy @eq:rgd-wobble trở thành $\ddot\eta = \lambda^2\eta$ với
$$ \lambda = \Omega\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1I_3}} , $$ {#eq:rgd-growth}
một số thực dương. Nghiệm của nó là $\eta = A\,\mathrm{e}^{\lambda t} + B\,\mathrm{e}^{-\lambda t}$. Trừ khi điều kiện đầu được chỉnh để $A = 0$ chính xác, số hạng đầu tăng không giới hạn chừng nào các phương trình còn tuyến tính.
:::

Đó là **định lí trục trung gian**, còn gọi là định lí vợt tennis. Một vật tự do có ba mômen khác nhau quay bền quanh trục có mômen lớn nhất và quanh trục có mômen nhỏ nhất. Quanh trục giữa, sự quay không bền. Phép chứng minh không cần đến không khí, ma sát hay một vật biến dạng được.

Với chiếc điện thoại ở $\Omega = \qty{10}{rad/s}$, @eq:rgd-wobble cho một dao động lắc \qty{7.85}{rad/s} quanh trục 1, với chu kì \qty{0.80}{s}. Quanh trục 3 nó lắc với \qty{9.85}{rad/s}, chu kì \qty{0.64}{s}. Quanh trục 2, @eq:rgd-growth cho $\lambda = \qty{7.77}{s^-1}$. Dao động lắc tăng gấp e lần sau mỗi \qty{0.129}{s}, và gấp mười lần sau \qty{0.30}{s} (@fig:rgd-wobbles).

::: figure fig:rgd-wobbles {fig=m3-07-wobbles interactive=rgd-tennis-racket width=1}
Chiếc điện thoại lần lượt quay \qty{10}{rad/s} quanh từng trục, với \qty{0.10}{rad/s} quanh mỗi trục kia. (a) Quanh trục 1, hai thành phần nhỏ dao động với chu kì \qty{0.80}{s}. (b) Quanh trục 2 chúng lớn dần, và các đường nét đứt là nghiệm của các phương trình tuyến tính, tăng như $\mathrm{e}^{\lambda t}$. (c) Quanh trục 3 chúng dao động với chu kì \qty{0.64}{s}.
:::

::: example ex:rgd-opening-growth (Lần tung mở đầu rời trục như thế nào)
*Bài toán.* Lần tung của @fig:rgd-opening bắt đầu với $\boldsymbol\omega = (0{,}10; 10; 0{,}10)\,\unit{rad/s}$. Tách điều kiện đầu thành một phần tăng và một phần giảm, rồi tìm lúc $\omega_1$ đạt một phần mười của $\Omega$.

*Ước lượng.* Một dao động lắc \qty{0.1}{rad/s} phải tăng gấp mười để đạt \qty{1}{rad/s}, tức là mất \qty{0.30}{s}.

*Lời giải.* Đặt $\eta_1 = r\,\eta_3$ và $\eta \propto \mathrm{e}^{\lambda t}$ vào phương trình của $\eta_1$. Ta được $r = (I_2 - I_3)\Omega/(I_1\lambda) = -1{,}256$. Phần giảm có $r = +1{,}256$. Viết $\eta_3 = G + D$ và $\eta_1 = -1{,}256\,(G - D)$, với $G$ là phần tăng và $D$ là phần giảm. Lúc đầu $G = \tfrac12(0{,}10 - 0{,}10/1{,}256) = \qty{0.0102}{rad/s}$ và $D = \qty{0.0898}{rad/s}$. Vậy chín phần mười điều kiện đầu là phần giảm. Phần tăng của $\omega_1$ bắt đầu từ $1{,}256\times\qty{0.0102}{rad/s} = \qty{0.0128}{rad/s}$ và đạt \qty{1}{rad/s} sau $\ln(78{,}1)/\lambda = \qty{0.561}{s}$.

*Kiểm tra.* Nghiệm đầy đủ cũng đạt $\lvert\omega_1\rvert = \qty{1}{rad/s}$ tại \qty{0.561}{s}. Tại \qty{0.50}{s}, nghiệm tuyến tính và nghiệm đầy đủ cho \qty{-0.6222}{rad/s} và \qty{-0.6217}{rad/s}. Ước lượng sớm hơn gần gấp đôi, vì nó coi cả điều kiện đầu là phần tăng.
:::

Phần tăng có tỉ số $L_1$ trên $L_3$ cố định. Với $L_i = I_i\eta_i$, tỉ số ấy là $-1{,}256\,I_1/I_3 = -0{,}242$ với chiếc điện thoại. Các đường cong cắt nhau của @eq:rgd-separatrix nằm trong các mặt phẳng $L_1/L_3 = \pm0{,}242$. Vậy dao động lắc tăng dọc một trong hai mặt phẳng cắt nhau và giảm dọc mặt phẳng kia.

## Thời gian giữa hai lần lật

Các phương trình tuyến tính đúng cho đến khi dao động lắc lớn cỡ $\Omega$. Khi đó $\omega_2$ giảm qua không, và $\mathbf{L}$ chạy dọc một đường cong cắt nhau đến đầu kia của trục 2. Ở đó vật quay theo chiều ngược lại, và dao động lắc giảm đi rồi lại tăng lên. Đường đi luôn nằm sát các đường cong cắt nhau, nên điều tương tự xảy ra ở mỗi đầu. Thời gian giữa hai lần lật bằng hai lần thời gian để dao động lắc tăng từ giá trị nhỏ ban đầu.

Thời gian chính xác suy ra từ các hàm elliptic Jacobi [@landau1976, §37]. Với điều kiện đầu gần trục 2, nó bằng

$$ T \approx \frac{2}{\lambda}\ln\frac{4}{k'} , \qquad k' = \varepsilon\sqrt{\frac{I_3(I_3 - I_1)}{I_2(I_2 - I_1)}} , $$ {#eq:rgd-flip-time}

trong đó điều kiện đầu chỉ có một dao động lắc $\varepsilon\Omega$ quanh trục 3. Với chiếc điện thoại, $k' = 1{,}267\,\varepsilon$. Một dao động lắc $\varepsilon\Omega$ chỉ quanh trục 1 cho $k' = \varepsilon\sqrt{I_1(I_3 - I_1)/\bigl(I_2(I_3 - I_2)\bigr)}$, tức là $1{,}009\,\varepsilon$. Trộn cả hai có thể cho $k'$ nhỏ hơn, vì tác dụng của chúng triệt tiêu nhau một phần. Lần tung mở đầu, với một phần trăm quanh mỗi trục, có $k' = 0{,}00767$. Khi đó @eq:rgd-flip-time cho $T = \qty{1.610}{s}$, đúng \qty{1.61}{s} của @fig:rgd-opening.

::: figure fig:rgd-flip {fig=m3-07-flip width=0.8}
Thời gian giữa hai lần lật của chiếc điện thoại quay \qty{10}{rad/s} quanh trục 2, theo dao động lắc ban đầu $\varepsilon$. Các đường liền là kết quả chính xác, cho dao động lắc quanh trục 3 và quanh trục 1. Đường nét đứt là @eq:rgd-flip-time. Mỗi lần $\varepsilon$ chỉ còn một phần mười, thời gian lại thêm đúng \qty{0.59}{s}.
:::

Hàm lôgarit là điều bất ngờ của @fig:rgd-flip. Một dao động lắc mười phần trăm quanh trục 3 cho một lần lật sau mỗi \qty{0.89}{s}, còn một phần mười phần trăm cho \qty{2.07}{s}. Một cú tung cẩn thận gấp trăm lần chỉ làm lần lật đến muộn hơn hai lần một chút. Vì thế lần lật có vẻ chắc chắn xảy ra, dù bạn tung khéo đến đâu. Cả $T$ lẫn $1/\lambda$ đều tỉ lệ với $1/\Omega$. Vậy số vòng giữa hai lần lật chỉ phụ thuộc vào hình dạng của vật và vào $\varepsilon$. Lần tung mở đầu quay $\Omega T/2\pi = 2{,}56$ vòng giữa hai lần lật, với mọi tốc độ quay.

## Chiếc ốc tai hồng trong vũ trụ

Năm 1985, nhà du hành vũ trụ Vladimir Dzhanibekov làm việc trên trạm vũ trụ Salyut 7. Ông vặn một chiếc ốc tai hồng, nó quay ra khỏi đầu bu lông rồi trôi qua khoang. Nó quay quanh trục ren nhiều vòng rồi đột nhiên lật ngược. Vài vòng sau nó lại lật về, và cứ thế lặp đi lặp lại [@mardesic2020].

Trục ren là trục giữa của một chiếc ốc tai hồng. Hai tai của nó chìa ra hai phía đối nhau dọc một đường thẳng. Mômen quanh đường ấy là nhỏ nhất, vì toàn bộ khối lượng nằm gần nó. Mômen quanh trục vuông góc với cả đường ấy và trục ren là lớn nhất, vì hai tai cũng ở xa trục này. Mômen quanh trục ren nằm ở giữa, và gần với mômen lớn nhất. Trên Trái Đất, chiếc ốc sẽ rơi chạm sàn rất lâu trước lần lật đầu tiên. Trên trạm, nó bay tự do đủ lâu. Các lần lật của nó chính là những lần lật của @fig:rgd-opening.

## Các đường đi trên elipxoit

Giờ đây các đường đi của @fig:rgd-ellipsoid có thêm tốc độ. Các vòng nhỏ quanh trục 1 và trục 3 là các dao động lắc của @eq:rgd-wobble, mỗi chu kì chạy hết một vòng. Gần trục 2, đường đi bám theo một đường cong cắt nhau, và ở đó chuyển động chậm, vì dao động lắc tăng từ một giá trị nhỏ. Sau đó nó chạy dọc đường cong đến đầu kia của trục 2 trong thời gian ngắn. Vì thế @fig:rgd-opening cho thấy những đoạn dài quay đều, xen giữa là những đợt ngắn.

Trong bản động của @fig:rgd-ellipsoid, bạn giữ $2K$ cố định và chọn $L$. Dưới $L^2 = 2KI_2$, đường đi là một vòng quanh trục 1, còn trên giá trị ấy là một vòng quanh trục 3. Gần các đường cong cắt nhau, chấm trên đường đi nán lại gần hai đầu trục 2 rồi chạy vội dọc đường cong.

Một vật thật cũng có thể mất năng lượng, qua một bộ phận biến dạng hay chất lỏng bên trong. Với $L$ cho trước, nó khi đó trượt từ vòng này sang vòng khác về phía trục 3, như @sec:rgd-kinetic-energy đã tìm ra. Vậy với một vật biến dạng được, chỉ trục 3 là bền. Sự quay quanh trục 1 dần chuyển thành sự quay quanh trục 3. Trục giữa không bền với mọi vật, rắn hay không.

::: check chk:rgd-intermediate-axis
1. Cuốn sách của @ex:rgd-book được tung với \qty{5.0}{rad/s} quanh trục ngang bìa. Tìm $\lambda$, và thời gian để một dao động lắc nhỏ tăng gấp mười.
2. Với cùng $\Omega$, sự quay nào của chiếc điện thoại lắc nhanh hơn, quanh trục 1 hay quanh trục 3?
3. Chiếc điện thoại được tung với \qty{20}{rad/s}, với cùng các tỉ lệ dao động lắc như lần tung mở đầu. Thời gian giữa hai lần lật là bao lâu?
4. Bạn làm dao động lắc ban đầu chỉ còn một phần trăm. Ở \qty{10}{rad/s}, lần lật đến muộn hơn bao nhiêu?
:::
