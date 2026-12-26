---
title: Từ xác suất đến số đếm
source: content/Q2-quantum-mechanics/01-the-wave-function/02-wfn-density.md
source_hash: "b7c04bae"
translator: agent
reviewed_by: ""
---

Sóng của @sec:wfn-two-slits phủ cả màn cùng một lúc. Không electron nào làm như thế. Mỗi electron rơi vào một điểm và để lại một chấm. Mục này nói sóng cho bạn biết gì về chấm đó, và về một nghìn chấm tiếp theo.

## Một electron, một chấm

Trong phần thứ hai của thí nghiệm, Bach và các cộng sự giảm chùm cho tới khi mỗi giây có khoảng một electron tới máy dò [@bach2013]. Một electron $\qty{600}{eV}$ bay với tốc độ $\qty{1.45e7}{m/s}$. Nó cần $\qty{69}{ns}$ để đi hết một mét từ nguồn tới máy dò. Vậy gần như lúc nào trong dụng cụ cũng không có electron nào, và hầu như không bao giờ có hai electron.

@fig:wfn-dots cho thấy một bản ghi như thế lớn dần ra sao. Đây là một mô phỏng với sóng của @eq:wfn-two-slit. Sau 7 electron, bạn thấy bảy chấm nằm lộn xộn. Sau 209 electron, các vân bắt đầu lộ ra, vì trong mô phỏng này các chỗ tối là tối hẳn. Sau 1004 electron, ai cũng nhìn thấy chúng. Các ảnh đo thật cũng lớn dần như thế, nhưng chỗ tối của chúng không tối bằng.

::: figure fig:wfn-dots {fig=q2-01-dots width=1}
Bản ghi mô phỏng của 7, 209 và 1004 electron phía sau hai khe, mỗi electron một chấm. Vị trí theo chiều ngang của mỗi chấm được lấy ngẫu nhiên với xác suất của @eq:wfn-two-slit, trên năm vân ở giữa. Theo chiều dọc, các chấm rải đều. Các con số là số electron của ba bức ảnh trong thí nghiệm năm 2013.
:::

Các hình này cho thấy hai điều. Thứ nhất, mỗi electron tới nơi một cách nguyên vẹn. Không bao giờ có nửa chấm ở hai chỗ. Thứ hai, các vân được dựng lên từ những electron chưa từng gặp nhau. Vậy các vân không phải do các electron đẩy nhau. Quy tắc của @sec:wfn-two-slits đúng với từng electron riêng lẻ.

Quy tắc ấy nói gì về một electron? Nó không nói electron sẽ rơi vào đâu. Mọi electron đều được chuẩn bị như nhau, với cùng một sóng, mà chúng rơi vào những chỗ khác nhau. Sóng cho xác suất của mỗi chỗ, và không có gì trong lí thuyết cho biết nhiều hơn thế.

## Xác suất trên mỗi đơn vị độ dài

Bây giờ ta làm cho cụm từ "xác suất của một chỗ" trở nên chính xác. Xét một hạt có thể ở bất kì đâu trên một đường thẳng, và hỏi xác suất tìm thấy nó tại $x = \qty{0.3}{nm}$, đúng đến vô hạn chữ số thập phân. Có vô số chỗ như vậy, và chúng chia nhau tổng xác suất bằng 1. Vậy câu trả lời là không, với chỗ này cũng như với mọi chỗ khác. Câu hỏi có ích là câu hỏi về một khoảng.

Với một khoảng ngắn từ $x$ đến $x + \mathrm{d}x$, xác suất tỉ lệ với độ dài của khoảng. Dạng đầy đủ của quy tắc Born là
$$ \mathrm{d}P = |\Psi(x,t)|^2\,\mathrm{d}x . $$ {#eq:wfn-density}
Đại lượng $|\Psi(x,t)|^2$ là **mật độ xác suất**: xác suất trên mỗi đơn vị độ dài tại chỗ $x$. Với một khoảng dài hơn, ta cắt nó thành những đoạn ngắn rồi cộng lại (math3:N2). Xác suất tìm thấy hạt ở giữa $x_1$ và $x_2$ là một diện tích,
$$ P(x_1 \text{ đến } x_2) = \int_{x_1}^{x_2} |\Psi(x,t)|^2\,\mathrm{d}x , $$ {#eq:wfn-interval}
như @fig:wfn-strip cho thấy.

::: figure fig:wfn-strip {fig=q2-01-strip width=0.8}
Một mật độ xác suất trong một chiều. Dải hẹp tại $x$ có bề rộng $\mathrm{d}x$ và diện tích $|\Psi|^2\,\mathrm{d}x$. Diện tích này là xác suất tìm thấy hạt trong dải. Phần tô nhạt từ $x_1$ đến $x_2$ là xác suất của khoảng đó. Diện tích dưới toàn bộ đường cong bằng 1.
:::

Đơn vị suy ra từ công thức. Xác suất là một số thuần tuý, nên $|\Psi|^2$ có đơn vị $\unit{m^-1}$, hoặc $\unit{nm^-1}$ khi nói về nguyên tử. Vậy bản thân hàm sóng có đơn vị $\unit{m^{-1/2}}$. Đơn vị này trông lạ, nhưng nó nhắc ta một điều: $\Psi$ không phải là thứ có thể cân hay sờ thấy, và chỉ diện tích dưới bình phương của nó mới là xác suất.

Mật độ có thể lớn hơn 1. Nếu một hạt nằm rải đều trong một hộp rộng $\qty{0.1}{nm}$, mật độ của nó ở đó là $\qty{10}{nm^-1}$, và diện tích vẫn bằng 1. Trong ba chiều, $|\Psi|^2$ là xác suất trên mỗi đơn vị thể tích. Trên màn của ta, vị trí là một góc, nên ở đó mật độ là xác suất trên mỗi miliradian. Quy tắc vẫn như cũ.

::: example ex:wfn-strip (Xác suất của một dải)
Các máy đếm chỉ xét năm vân ở giữa, từ $\qty{-0.460}{mrad}$ đến $\qty{0.460}{mrad}$. Khi đó mật độ ở giữa màn là $\qty{3.00}{mrad^-1}$. Cắt mỗi khoảng vân thành mười dải. Bao nhiêu phần electron rơi vào dải ở giữa màn, và bao nhiêu phần rơi vào dải ở chỗ tối đầu tiên?

Mỗi dải rộng bằng một phần mười của $\qty{0.184}{mrad}$. Tích của mật độ và bề rộng là $p = 3{,}00 \times 0{,}0184 = 0{,}0552$. Mật độ giảm một chút khi ra tới mép của dải. Tích phân @eq:wfn-interval, tính bằng máy, có kể đến điều này và cho 0,0547. Với dải ở chỗ tối đầu tiên, cũng tích phân ấy cho 0,00043. Nếu hai khe cộng với nhau như cát, dải này sẽ nhận 0,0265.
:::

## Trông đợi bao nhiêu số đếm

Một electron thì hoặc rơi vào dải, hoặc không. Với $N$ electron, lí thuyết nói được nhiều hơn: trông đợi bao nhiêu electron, và số đếm có thể lệch khỏi đó bao xa.

::: derivation der:wfn-scatter (Giá trị trung bình và độ tản mạn của số đếm)
Gán cho mỗi electron một số $q$: bằng 1 nếu nó rơi vào dải, và bằng 0 nếu không. Xác suất để được 1 là $p$. Trung bình của $q$ trên nhiều electron là $1 \times p + 0 \times (1 - p) = p$. Vì $1^2 = 1$ và $0^2 = 0$, trung bình của $q^2$ cũng là $p$. Phương sai bằng trung bình của bình phương trừ bình phương của trung bình, nên với một electron nó là $p - p^2 = p(1 - p)$.

Số đếm $n$ là tổng các số $q$ của cả $N$ electron. Các giá trị trung bình cộng với nhau, nên trung bình của $n$ là $Np$. Các electron độc lập với nhau, nên các phương sai cũng cộng với nhau (@eq:dcy-binomial). Phương sai của $n$ là $Np(1 - p)$, và độ lệch chuẩn là căn bậc hai của nó:
$$ \langle n \rangle = Np , \qquad \Delta n = \sqrt{Np(1 - p)} . $$ {#eq:wfn-scatter}
:::

Khi $p$ nhỏ, $1 - p$ gần bằng 1, và $\Delta n = \sqrt{\langle n \rangle}$. Đó là quy tắc căn bậc hai cho số đếm trong Q1 (@sec:dcy-poisson). Nếu bạn trông đợi 100, phần lớn các lần đo lại cho một số từ 90 đến 110. Nếu bạn trông đợi 10 000, phần lớn cho một số từ 9900 đến 10 100. Độ tản mạn tăng lên, nhưng so với số đếm thì nó giảm, từ 10 phần trăm xuống 1 phần trăm.

@tbl:wfn-strip-counts áp dụng quy tắc này cho hai dải của @ex:wfn-strip. Bảng này giải thích các hình ở trên. Với 7 electron, không dải nào trông đợi được dù chỉ một số đếm, nên không hình ảnh nào có thể hiện ra. Với 209 electron, dải sáng trông đợi khoảng 11 còn dải tối thì không có số đếm nào, nên các vân bắt đầu lộ ra. Với 6235 electron thì không còn gì phải nghi ngờ.

| Số electron $N$ | Dải ở giữa màn | Dải ở chỗ tối đầu tiên | Bạn thấy gì |
|---|---|---|---|
| 7 | $0{,}4 \pm 0{,}6$ | $0{,}003 \pm 0{,}055$ | bảy chấm |
| 209 | $11{,}4 \pm 3{,}3$ | $0{,}09 \pm 0{,}30$ | các vân bắt đầu lộ ra |
| 1004 | $55 \pm 7$ | $0{,}4 \pm 0{,}7$ | các vân |
| 6235 | $341 \pm 18$ | $2{,}7 \pm 1{,}6$ | các vân rõ nét |

: Số đếm kì vọng và độ lệch chuẩn của nó, @eq:wfn-scatter, trong hai dải của màn. Mỗi dải rộng bằng một phần mười khoảng vân. {#tbl:wfn-strip-counts}

@fig:wfn-histogram so sánh một bản ghi như vậy, gồm 6235 electron mô phỏng, với các số đếm kì vọng. Trong bản ghi này, 40 trong 50 cột lệch khỏi đường cong không quá một độ lệch chuẩn, còn mười cột lệch nhiều hơn. Tính trung bình, bạn trông đợi khoảng 34 cột nằm trong, tức hai phần ba. Những cột nằm ngoài không phải là lỗi của lí thuyết. Một bản ghi mà cột nào cũng nằm đúng trên đường cong mới đáng ngờ.

::: figure fig:wfn-histogram {fig=q2-01-histogram width=1 interactive=wfn-counts}
Số đếm của 6235 electron mô phỏng trong 50 dải, trên năm vân ở giữa (các cột). Đường cong là số đếm kì vọng $Np$, và dải màu quanh nó có nửa bề rộng bằng $\Delta n$ của @eq:wfn-scatter.
:::

## Cần bao nhiêu electron để thấy một chỗ tối?

Thí nghiệm tốn thời gian, nên trước khi bắt đầu, bạn muốn biết mình cần bao nhiêu electron. Giả sử bạn muốn chọn giữa hai ý tưởng của @sec:wfn-two-slits. Nếu số đếm của hai khe cộng với nhau, dải ở chỗ tối đầu tiên nhận phần $p_0 = 0{,}0265$ số electron. Nếu các biên độ cộng với nhau, nó nhận phần $p_1 = 0{,}0004$.

Sau $N$ electron, hai ý tưởng cho kết quả khác nhau $(p_0 - p_1)N$ số đếm. Độ tản mạn của số đếm lớn hơn là khoảng $\sqrt{p_0N}$. Ta đòi hỏi độ chênh gấp năm lần độ tản mạn. Khi đó sự ngẫu nhiên hầu như không còn vai trò gì trong kết quả:
$$ (p_0 - p_1)N = 5\sqrt{p_0N} , \qquad N = \frac{25\,p_0}{(p_0 - p_1)^2} . $$ {#eq:wfn-needed}
Thay số, ta được $N = 25 \times 0{,}0265/0{,}0261^2 = 973$, khoảng một nghìn electron. Với mỗi giây một electron, việc này mất khoảng mười lăm phút.

Ước lượng này chỉ dựa vào một dải. Giữa năm vân có bốn chỗ tối. Nếu các số đếm cộng với nhau, bốn dải ở đó nhận tổng cộng phần 0,0902 số electron. Nếu các biên độ cộng với nhau, chúng chỉ nhận 0,0015. Khi đó, cũng công thức ấy cho khoảng 290 electron. Mắt bạn dùng mọi chỗ tối cùng một lúc. Vì vậy mắt nhận ra các vân ngay trong hình thứ hai của @fig:wfn-dots, từ lâu trước khi có 1000 electron.

Ước lượng này bỏ qua những gì dụng cụ thật thêm vào. Hai khe không bao giờ giống hệt nhau, chùm electron có hướng hơi toả ra, và máy dò làm nhoè mỗi chấm. Khi đó các chỗ tối không tối hẳn, và bạn cần nhiều electron hơn. Thí nghiệm phù hợp với điều này: các tác giả chưa thấy trật tự nào trong bức ảnh 209 electron, và thấy các vân trong bức ảnh 1004 electron [@bach2013]. @exr:wfn-how-many đưa độ nhoè này vào ước lượng.

::: check chk:wfn-density
1. Mật độ xác suất của một hạt là $\qty{0.4}{nm^-1}$ ở mọi chỗ giữa 0 và $\qty{2.5}{nm}$, và bằng không ở những chỗ khác. Xác suất tìm thấy hạt giữa $\qty{1.0}{nm}$ và $\qty{1.5}{nm}$ là bao nhiêu? $\Psi$ của nó có đơn vị gì?
2. Bạn trông đợi 400 số đếm trong một dải và đếm được 375. Có gì sai không?
3. Một người bạn nói: "$|\Psi|^2$ là một xác suất, nên không bao giờ lớn hơn 1." Sai ở đâu?
:::
