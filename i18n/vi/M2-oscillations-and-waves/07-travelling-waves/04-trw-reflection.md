---
title: Phản xạ và truyền qua
source: content/M2-oscillations-and-waves/07-travelling-waves/04-trw-reflection.md
source_hash: "6a52d179"
translator: agent:m1ch10
reviewed_by: ""
---

Bây giờ ta trở lại [nút buộc]{.idx key="nút giữa hai sợi dây"} của @fig:trw-opening. Một sóng đi dọc theo một sợi dây và tới một sợi dây thứ hai có trở kháng khác. Bao nhiêu phần của nó đi tiếp, và bao nhiêu phần quay lại? Hai điều kiện tại nút là đủ để trả lời. Sau đó ta xét các giới hạn của một đầu cố định, một đầu tự do và một đầu được giữ bởi một bộ giảm chấn.

## Hai sợi dây nối với nhau tại một nút

Buộc một sợi dây có trở kháng $Z_1$ vào một sợi dây có trở kháng $Z_2$, và kéo cả hai với cùng một lực căng $F_\mathrm{T}$. Đặt nút tại $x = 0$. Một sóng đi tới từ bên trái. Nói chung có ba sóng: [sóng tới]{.idx key="sóng!tới"} $f(x - v_1 t)$ và sóng phản xạ $g(x + v_1 t)$ trên sợi dây bên trái, và sóng truyền qua $h(x - v_2 t)$ trên sợi dây bên phải. Gọi $w_\mathrm{i}$, $w_\mathrm{r}$ và $w_\mathrm{t}$ là các vận tốc mà ba sóng truyền cho sợi dây tại nút. Trước khi sóng tới đến, cả ba đều bằng không.

::: derivation der:trw-join (Các điều kiện tại một chỗ nối)
Điều kiện thứ nhất là sợi dây không đứt. Hai sợi dây có cùng độ cao tại nút ở mỗi thời điểm, nên các vận tốc cũng bằng nhau:
$$ w_\mathrm{i} + w_\mathrm{r} = w_\mathrm{t} . $$
Điều kiện thứ hai là [định luật 2 Newton]{.idx} cho nút. Nút không có khối lượng, nên hợp lực tác dụng lên nó bằng không. Dọc theo $x$, hai lực kéo đều bằng $F_\mathrm{T}$ và triệt tiêu nhau. Dọc theo $y$, sợi dây bên phải kéo nút với lực $F_\mathrm{T}\,\partial y/\partial x$ ở phía của nó, và sợi dây bên trái với lực $-F_\mathrm{T}\,\partial y/\partial x$ ở phía của nó. Vậy độ dốc ở hai phía là như nhau.

Bây giờ viết mỗi độ dốc theo một vận tốc. Một sóng chuyển động sang phải có $\partial y/\partial x = -(1/v)\,\partial y/\partial t$, và một sóng chuyển động sang trái có $\partial y/\partial x = +(1/v)\,\partial y/\partial t$. Các độ dốc bằng nhau cho
$$ \frac{F_\mathrm{T}}{v_1}\,(w_\mathrm{i} - w_\mathrm{r}) = \frac{F_\mathrm{T}}{v_2}\,w_\mathrm{t} , \qquad\text{that is,}\qquad Z_1\,(w_\mathrm{i} - w_\mathrm{r}) = Z_2\,w_\mathrm{t} , $$
với $Z = F_\mathrm{T}/v$ từ @eq:trw-z. Thay $w_\mathrm{t}$ từ điều kiện thứ nhất vào điều kiện thứ hai: $Z_1(w_\mathrm{i} - w_\mathrm{r}) = Z_2(w_\mathrm{i} + w_\mathrm{r})$. Giải ra $w_\mathrm{r}$, rồi dùng điều kiện thứ nhất để tìm $w_\mathrm{t}$.
:::

::: lean der:trw-join
Lean kiểm tra phép suy ra này với $F_\mathrm{T} > 0$, $v_1 > 0$ và $v_2 > 0$, với $Z_1 = F_\mathrm{T}/v_1$ và $Z_2 = F_\mathrm{T}/v_2$. Từ hai điều kiện, với các độ dốc viết theo các vận tốc, nó chỉ ra $Z_1(w_\mathrm{i} - w_\mathrm{r}) = Z_2 w_\mathrm{t}$, $w_\mathrm{r} = \mathcal{R} w_\mathrm{i}$ và $w_\mathrm{t} = \mathcal{T} w_\mathrm{i}$, với $\mathcal{R}$ và $\mathcal{T}$ từ @eq:trw-coefficients. Nó cũng chỉ ra $1 + \mathcal{R} = \mathcal{T}$ và @eq:trw-energy.
:::

Kết quả là $w_\mathrm{r} = \mathcal{R}\,w_\mathrm{i}$ và $w_\mathrm{t} = \mathcal{T}\,w_\mathrm{i}$, với
$$ \mathcal{R} = \frac{Z_1 - Z_2}{Z_1 + Z_2} , \qquad \mathcal{T} = \frac{2Z_1}{Z_1 + Z_2} . $$ {#eq:trw-coefficients}
$\mathcal{R}$ là **hệ số phản xạ** và $\mathcal{T}$ là **hệ số truyền qua**. Chúng đúng ở mỗi thời điểm, nên chúng cũng đúng cho các độ dịch chuyển, vì cả ba độ dịch chuyển đều bắt đầu từ không. [Sóng phản xạ]{.idx key="sóng!phản xạ"} là một bản sao của sóng tới, có độ cao nhân với $\mathcal{R}$, và [sóng truyền qua]{.idx key="sóng!truyền qua"} là một bản sao có độ cao nhân với $\mathcal{T}$. Điều kiện thứ nhất cho ngay $1 + \mathcal{R} = \mathcal{T}$.

Hai hệ số chỉ phụ thuộc vào tỉ số $Z_2/Z_1$, không phụ thuộc vào hình dạng của sóng. Một xung, một sóng điều hòa và mọi hình dạng khác đều tách ra theo cùng một cách. Khi $Z_2 = Z_1$, $\mathcal{R} = 0$ và $\mathcal{T} = 1$: sóng đi qua mà không có tiếng vọng. Khi $Z_2 > Z_1$, $\mathcal{R} < 0$ và sóng phản xạ bị [lộn ngược]{.idx key="phản xạ!có lộn ngược"}. Khi $Z_2 < Z_1$, $\mathcal{R} > 0$ và $\mathcal{T} > 1$: sóng truyền qua cao hơn sóng tới.

Hình dạng của các xung cũng thay đổi. Tại nút mỗi xung kéo dài cùng một khoảng thời gian, nhưng xung truyền qua chuyển động với tốc độ $v_2$, nên chiều dài của nó trên sợi dây bằng $v_2/v_1$ lần chiều dài của xung tới. Xung phản xạ chuyển động với tốc độ $v_1$ và giữ chiều dài của xung tới.

::: example ex:trw-join (Một sợi dây nhẹ buộc vào một sợi dây nặng)
Một sợi dây \qty{1.0}{g/m} được buộc vào một sợi dây \qty{4.0}{g/m}, và cả hai được kéo với lực \qty{10}{N}. Một xung cao \qty{6.0}{mm} đi tới dọc theo sợi dây nhẹ. Tìm độ cao của xung phản xạ và xung truyền qua, và phần năng lượng mà mỗi xung mang theo.

*Lời giải.* Các tốc độ là $v_1 = \sqrt{(\qty{10}{N})/(\qty{1.0e-3}{kg/m})} = \qty{100}{m/s}$ và $v_2 = \qty{50}{m/s}$. Các trở kháng là $Z_1 = \sqrt{(\qty{10}{N})(\qty{1.0e-3}{kg/m})} = \qty{0.100}{kg/s}$ và $Z_2 = \qty{0.200}{kg/s}$. Theo @eq:trw-coefficients,
$$ \mathcal{R} = \frac{0.100 - 0.200}{0.100 + 0.200} = -\frac13 , \qquad \mathcal{T} = \frac{2 \times 0.100}{0.100 + 0.200} = \frac23 . $$
Xung phản xạ bị lộn ngược và xuống tới \qty{2.0}{mm} dưới đường thẳng. Xung truyền qua cao \qty{4.0}{mm} và dài bằng một nửa xung tới. Các phần năng lượng là $\mathcal{R}^2 = 1/9 = 0{,}111$ phản xạ và $(Z_2/Z_1)\,\mathcal{T}^2 = 2 \times 4/9 = 8/9 = 0{,}889$ truyền qua, theo @eq:trw-energy ở dưới. Tổng của chúng bằng 1.
:::

::: simulation sim:trw-join (Hai sợi dây trên một lưới) {sim=join}
Chương trình `sims/M2/join` giải từng bước phương trình sóng trên hai sợi dây của @ex:trw-join, với bước thời gian \qty{50}{µs} và $v\,\Delta t/\Delta x = 1$ trên mỗi sợi dây, lựa chọn làm cho lưới chính xác (@sim:weq-string). Nút là một điểm lưới tuân theo định luật 2 Newton. Xung phản xạ có độ cao $-0{,}333333$ và xung truyền qua có độ cao $0{,}666667$ lần độ cao của xung tới, và chuyển động khớp với @eq:trw-coefficients tới $3 \times 10^{-15}$. Các năng lượng bằng 0,111111 và 0,888889 lần năng lượng tới. Với $Z_2/Z_1$ từ 0,1 tới 10, chương trình khớp với @eq:trw-coefficients tới $8 \times 10^{-15}$: chẳng hạn $\mathcal{R} = 0{,}8182$ và $\mathcal{T} = 1{,}8182$ tại $Z_2/Z_1 = 0{,}1$.
:::

## Năng lượng tại chỗ nối

Nút không có khối lượng, nên nó không tích trữ năng lượng. Toàn bộ công suất đi vào phải đi ra trong hai sóng kia. @sec:trw-impedance đã tìm ra rằng một sóng trên sợi dây mang công suất $Zw^2$, trong đó $w$ là vận tốc mà nó truyền cho sợi dây. Vậy
$$ Z_1 w_\mathrm{i}^2 = Z_1 w_\mathrm{r}^2 + Z_2 w_\mathrm{t}^2 , \qquad\text{that is,}\qquad \mathcal{R}^2 + \frac{Z_2}{Z_1}\,\mathcal{T}^2 = 1 . $$ {#eq:trw-energy}
Hãy kiểm tra nó bằng @eq:trw-coefficients: $(Z_1 - Z_2)^2 + 4Z_1Z_2 = (Z_1 + Z_2)^2$. Các hệ số [bảo toàn năng lượng]{.idx key="năng lượng!bảo toàn tại chỗ nối"}, dù không có điều kiện năng lượng nào được đưa vào chúng. Một xung truyền qua cao hơn xung tới không tạo ra năng lượng: khi $Z_2 < Z_1$, thừa số $Z_2/Z_1$ làm phần của nó nhỏ hơn 1.

@fig:trw-rt-ratio và @fig:trw-energy-fractions vẽ @eq:trw-coefficients và @eq:trw-energy. Các phần năng lượng như nhau với $Z_2/Z_1$ và với $Z_1/Z_2$: trên thang logarit các đường cong đối xứng qua tỉ số 1. Một sóng đi qua nút từ sợi dây nặng sang sợi dây nhẹ mất một phần năng lượng bằng phần mà một sóng đi theo chiều ngược lại mất. Các hệ số thì không đối xứng: chỉ dấu của $\mathcal{R}$ cho biết sợi dây nào nặng hơn.

::: figure fig:trw-energy-fractions {fig=m2-07-energy-fractions width=0.8}
Các phần năng lượng mà sóng phản xạ và sóng truyền qua mang theo, theo tỉ số của các trở kháng. Hai đường cong có tổng bằng 1 ở mỗi tỉ số. Các chấm là chỗ nối của @ex:trw-join.
:::

::: figure fig:trw-rt-ratio {fig=m2-07-rt-ratio width=0.8}
Hệ số phản xạ và hệ số truyền qua theo tỉ số của các trở kháng, trên thang logarit. Các chấm là chỗ nối của @ex:trw-join. Về phía trái, sợi dây thứ hai trở thành một đầu tự do, và về phía phải, một đầu cố định.
:::

## Một đầu cố định và một đầu tự do

Một [đầu buộc vào tường]{.idx key="dây!đầu cố định"} không thể chuyển động. Đó là giới hạn $Z_2 \to \infty$, nên $\mathcal{R} = -1$ và $\mathcal{T} = 0$. Xung quay lại bị lộn ngược, với độ cao đầy đủ, và nó mang toàn bộ năng lượng trở lại.

@fig:trw-fixed-end cho một cách thứ hai để hiểu điều này. Hãy hình dung sợi dây kéo dài ra phía bên kia bức tường, với một [ảnh]{.idx key="phương pháp ảnh"} lộn ngược của xung chuyển động về phía bức tường từ phía bên kia. Xung và ảnh của nó tới bức tường cùng lúc, và ở đó chúng triệt tiêu nhau ở mỗi thời điểm. Vậy tổng tuân theo phương trình sóng và giữ đầu dây đứng yên, và trên sợi dây thật nó chính là chuyển động. Sau khi xung đã đi qua bức tường và ảnh đã đi ra, sợi dây mang ảnh: một xung lộn ngược chuyển động sang trái.

::: figure fig:trw-fixed-end {fig=m2-07-fixed-end width=1 interactive=trw-image-pulse}
Một xung phản xạ tại một đầu cố định, ở ba thời điểm. Xung nét đứt ở phía bên kia bức tường là ảnh: một bản sao lộn ngược chuyển động sang trái. Ở mỗi thời điểm, sợi dây là tổng của xung và ảnh của nó, ở bên trái bức tường.
:::

Một đầu buộc vào một vòng nhẹ trượt trên một cột nhẵn là một [đầu tự do]{.idx key="dây!đầu tự do"}. Cột không tác dụng lên vòng lực nào dọc theo $y$, nên độ dốc của sợi dây tại vòng bằng không. Đó là giới hạn $Z_2 \to 0$, nên $\mathcal{R} = +1$: xung quay lại không lộn ngược, với độ cao đầy đủ. Ở đây ảnh không lộn ngược (@fig:trw-free-end). Khi xung và ảnh của nó gặp nhau tại vòng, chúng cộng lại, và vòng lên cao gấp đôi độ cao của xung. Đó là $\mathcal{T} = 2$: "sóng truyền qua" là chuyển động của vòng. Chương trình `sims/M2/string` tìm được độ cao 2,000000 tại một đầu tự do, và độ cao $-1{,}000000$ cho xung quay lại từ một đầu cố định.

::: figure fig:trw-free-end {fig=m2-07-free-end width=1}
Một xung phản xạ tại một đầu tự do, một vòng trên một cột nhẵn, ở ba thời điểm. Ảnh không lộn ngược. Khi xung ở tại vòng, vòng lên tới độ cao gấp đôi độ cao $h$ của xung.
:::

Bây giờ trở lại @fig:trw-predict. Trong (a) một sợi thừng nặng được buộc vào một sợi dây nhẹ, nên $Z_2 < Z_1$. Xung phản xạ không lộn ngược, và xung đi tiếp vào sợi dây nhẹ cao hơn xung tới. Trong (b) đầu dây là tự do, nên một xung không lộn ngược có độ cao đầy đủ quay lại.

## Một đầu được giữ bởi một bộ giảm chấn

@sec:trw-impedance đã tìm ra rằng một bộ giảm chấn với $b = Z$ đẩy lên đầu của một sợi dây đúng như phần dây tiếp theo sẽ đẩy. Một [bộ giảm chấn]{.idx key="bộ giảm chấn!ở đầu một sợi dây"} với $b$ bất kì tác dụng lên đầu dây như một sợi dây thứ hai có $Z_2 = b$, vì cả hai đều cần lực $bw$ để chuyển động với vận tốc $w$. Vậy hệ số phản xạ tại bộ giảm chấn là
$$ \mathcal{R} = \frac{Z - b}{Z + b} , $$
và bộ giảm chấn lấy phần $1 - \mathcal{R}^2$ của năng lượng thành nhiệt.

@fig:trw-dashpot-end cho thấy ba bộ giảm chấn. Một bộ giảm chấn yếu, $b = Z/4$, gần với một đầu tự do, và $\mathcal{R} = 0{,}6$. Một bộ giảm chấn mạnh, $b = 4Z$, gần với một đầu cố định, và $\mathcal{R} = -0{,}6$. Mỗi bộ lấy $1 - 0{,}36 = 0{,}64$ của năng lượng. Với $b = Z$ không có gì quay lại: trong `sims/M2/join` xung phản xạ bằng $3 \times 10^{-16}$ lần xung tới, sai số làm tròn của máy tính. Một sợi dây kết thúc ở bộ giảm chấn này hoạt động như [một sợi dây dài vô hạn]{.idx key="dây!đầu được phối hợp"}. Chương trình dùng một bộ giảm chấn như vậy ở đầu xa của sợi dây thứ hai, để không có gì quay lại từ đó.

::: figure fig:trw-dashpot-end {fig=m2-07-dashpot-end width=1}
Một sợi dây kết thúc ở một vòng được giữ bởi một bộ giảm chấn có hằng số $b$, với ba giá trị của $b$. Mỗi hàng cho thấy xung phản xạ sau khi xung tới (nét đứt) đã tới đầu dây.
:::

::: check chk:trw-reflection
1. Một sợi dây \qty{4.0}{g/m} được buộc vào một sợi dây \qty{1.0}{g/m}, với cùng lực căng. Một xung đi tới dọc theo sợi dây nặng. Tìm $\mathcal{R}$, $\mathcal{T}$ và hai phần năng lượng.
2. Chứng tỏ rằng $\mathcal{R} = -1$ và $\mathcal{T} = 0$ thỏa mãn @eq:trw-energy với mọi $Z_2/Z_1$, và giải thích vì sao điều này không có nghĩa là chúng đúng cho mọi chỗ nối.
3. Một xung tới đầu của một sợi dây được giữ bởi một bộ giảm chấn với $b = 2Z$. Tìm $\mathcal{R}$ và phần năng lượng mà bộ giảm chấn lấy.
4. Vì sao xung truyền qua trong @fig:trw-join-pulses hẹp hơn xung tới, trong khi xung phản xạ rộng bằng xung tới?
:::

::: figure fig:trw-join-pulses {fig=m2-07-join-pulses width=1 interactive=trw-join}
Một xung tại chỗ nối của một sợi dây \qty{1}{g/m} và một sợi dây \qty{4}{g/m}, với lực căng \qty{10}{N}. (a) Trước khi xung tới nút. (b) Sau đó. Hãy so sánh độ cao và độ rộng của ba xung.
:::
