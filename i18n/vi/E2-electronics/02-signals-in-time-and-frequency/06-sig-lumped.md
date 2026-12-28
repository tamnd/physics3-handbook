---
title: Khi dây dẫn không chỉ là dây dẫn
source: content/E2-electronics/02-signals-in-time-and-frequency/06-sig-lumped.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mọi mạch trong tập sách này cho đến giờ đều được vẽ thành các linh kiện nối với nhau bằng những đường kẻ, và mỗi đường kẻ là một nút: một hiệu điện thế duy nhất trên suốt chiều dài của nó, và dòng điện đi vào ở một đầu thì đi ra ở đầu kia ngay cùng lúc. Đó là một mô hình, và phần mở đầu của chương đã hỏi khi nào mô hình ấy không còn đúng. Câu trả lời cần đến tốc độ lan của một thay đổi dọc theo dây dẫn, và các tần số của tín hiệu, thứ mà các mục trước đã dạy bạn cách đọc.

## Mô hình thông số tập trung

::: definition def:sig-lumped (Mô hình mạch thông số tập trung)
Một mạch tuân theo **mô hình mạch thông số tập trung** khi mỗi linh kiện có thể được mô tả bằng một dòng điện và một hiệu điện thế giữa hai đầu của nó, và mỗi dây dẫn bằng một hiệu điện thế duy nhất dọc theo chiều dài của nó. Khi đó hai quy tắc Kirchhoff đúng tại mọi thời điểm, và mạch là một mạng gồm điện trở, tụ điện, cuộn cảm và nguồn nối với nhau tại các nút.
:::

Mô hình này giấu các trường đi. Một tụ điện giữ điện trường của nó giữa hai bản, và một cuộn cảm giữ từ trường bên trong các vòng dây, nên phần còn lại của mạch không cảm nhận được chúng. Một dây dẫn được coi là không có trường nào đáng kể xung quanh. Tất cả những điều này chỉ đúng khi một thay đổi ở một chỗ được cảm nhận ở mọi chỗ trong mạch cùng một lúc, hoặc gần như vậy.

Một thay đổi không đến nơi ngay lập tức. Một bước nhảy hiệu điện thế ở một đầu của một cặp dây lan dọc theo chúng dưới dạng sóng, với tốc độ $v$ do lớp cách điện quanh dây quyết định. Trong một cáp đồng trục có lớp polyetylen đặc bên trong, $v = c/\sqrt{\varepsilon_\mathrm{r}}$ với $\varepsilon_\mathrm{r} = 2{,}25$, nên $v = 0{,}667c = \qty{2.0e8}{m/s}$. Khi đó một hàm sin tần số $f$ trên dây có bước sóng $\lambda = v/f$ dọc theo dây. Khi dây chỉ dài bằng một phần nhỏ của bước sóng, hiệu điện thế ở đầu này và ở đầu kia chỉ lệch nhau một phần nhỏ của chu kì, và dây là một nút. Khi dây dài cỡ bước sóng, hiệu điện thế đổi dấu dọc theo nó, và không còn có thể nói về một hiệu điện thế duy nhất của dây.

Một quy tắc thô đặt ranh giới ở một phần mười bước sóng:
$$ \ell < \frac{\lambda}{10} = \frac{v}{10f} . $$ {#eq:sig-lumped}
Ở đây $f$ là tần số cao nhất còn có ý nghĩa trong tín hiệu. Với một tín hiệu có sườn, các sườn quyết định tần số đó: theo @eq:sig-rise-time, một sườn tăng trong thời gian $t_\mathrm{r}$ có các hàm sin đến khoảng $0{,}35/t_\mathrm{r}$, nên quy tắc trở thành: thời gian trễ $\ell/v$ dọc theo dây phải ngắn hơn khoảng $t_\mathrm{r}/3{,}5$. Một tín hiệu chậm có thể đi qua một dây dài, còn một tín hiệu nhanh chỉ đi qua được một dây ngắn.

::: example ex:sig-two-cables (Hai sợi cáp ở phần mở đầu)
*Bài toán.* Một cáp loa và một cáp ăng-ten cùng dài $\qty{5}{m}$, và một thay đổi lan dọc theo mỗi sợi với tốc độ $\qty{2.0e8}{m/s}$. Tìm bước sóng trong mỗi sợi cáp ở tần số cao nhất mà nó mang, $\qty{20}{kHz}$ và $\qty{100}{MHz}$, rồi kiểm tra @eq:sig-lumped. Đầu xa của mỗi sợi cáp trễ pha bao nhiêu so với đầu gần?

*Lời giải.* Ở $\qty{20}{kHz}$, $\lambda = \qty{2.0e8}{m/s}/\qty{2.0e4}{Hz} = \qty{10}{km}$. Sợi cáp dài bằng $5/10000 = 5 \times 10^{-4}$ bước sóng, nhỏ hơn giới hạn hai trăm lần, và đầu xa trễ $360^\circ \times 5 \times 10^{-4} = 0{,}18^\circ$. Ở $\qty{100}{MHz}$, $\lambda = \qty{2.0}{m}$, và sợi cáp chứa $2{,}5$ bước sóng: độ trễ pha là $900^\circ$, và @eq:sig-lumped bị vi phạm tới 25 lần.

*Kiểm tra.* Các bước sóng trong chân không ở phần mở đầu, $\qty{15}{km}$ và $\qty{3.0}{m}$, lớn hơn $c/v = 1{,}5$ lần. Dùng con số nào thì cáp loa cũng qua được phép kiểm tra, và dùng con số nào thì cáp ăng-ten cũng không qua.
:::

## Cáp loa là một điện trở nhỏ

Trong mô hình thông số tập trung, cáp loa không phải là không có gì: nó là một điện trở và một độ tự cảm mắc nối tiếp với loa. Một cặp dây đồng, mỗi sợi tiết diện $\qty{0.75}{mm^2}$, dài $\qty{5}{m}$, có $\qty{10}{m}$ dây đồng trong mạch vòng, và theo $R = \rho\ell/A$ với $\rho = \qty{1.68e-8}{Ω.m}$, điện trở của nó là $\qty{0.22}{Ω}$. Với một loa $\qty{8}{Ω}$, cáp và loa tạo thành một mạch chia điện áp, và loa nhận được $8/8{,}22 = 0{,}973$ hiệu điện thế, tức mất $0{,}24$ dB. Mạch vòng còn có độ tự cảm khoảng $\qty{0.6}{\mu H}$ trên mỗi mét, tổng cộng $\qty{3}{\mu H}$, với điện kháng ở $\qty{20}{kHz}$ là $\qty{0.38}{Ω}$, và độ suy giảm ở đầu trên của dải tần tăng lên $0{,}25$ dB. Đó là những hiệu ứng mà một cáp loa tốt hơn có thể giảm bớt, và chúng nhỏ hơn nhiều so với mức tai người nghe ra được. Một sợi dây mảnh kéo đi xa lại là chuyện khác: $\qty{20}{m}$ dây chuông điện tiết diện $\qty{0.2}{mm^2}$ có $\qty{3.4}{Ω}$ trong mạch vòng và làm mất $3{,}0$ dB của một loa $\qty{8}{Ω}$, một lỗi mà mô hình thông số tập trung phát hiện ngay.

## Cáp ăng-ten là đường đi của sóng

Mô hình thông số tập trung vẫn mô tả được sợi cáp dài, nếu ta cắt sợi cáp thành những đoạn ngắn. Mỗi đoạn dài $\Delta x$, ngắn hơn bước sóng rất nhiều, là một phần tử thông số tập trung: nó có một độ tự cảm nhỏ $L'\Delta x$ dọc theo dây và một điện dung nhỏ $C'\Delta x$ giữa hai dây, trong đó $L'$ và $C'$ là độ tự cảm và điện dung trên mỗi mét (@fig:sig-cable-ladder). Một cáp đồng trục truyền hình $\qty{75}{Ω}$, có lớp polyetylen bên trong, có $C' = \qty{67}{pF/m}$ và $L' = \qty{375}{nH/m}$.

::: figure fig:sig-cable-ladder {fig=e2-02-cable-ladder width=1}
Một cặp dây dài được coi như một chuỗi các đoạn ngắn, mỗi đoạn đủ ngắn để có thể coi là thông số tập trung. Mỗi đoạn dài $\Delta x$ có độ tự cảm $L'\Delta x$ dọc theo dây và điện dung $C'\Delta x$ giữa hai dây. Một thay đổi ở nguồn nạp điện dung thứ nhất qua cuộn cảm thứ nhất, rồi đến điện dung tiếp theo, và cứ thế lan dọc theo chuỗi với tốc độ $1/\sqrt{L'C'}$.
:::

Một bước nhảy ở nguồn không thể đến đầu xa ngay lập tức. Trước hết nó phải nạp điện dung của đoạn thứ nhất qua độ tự cảm của đoạn thứ nhất, rồi đến đoạn thứ hai, cứ thế tiếp tục, và nó lan dọc theo chuỗi với tốc độ $v = 1/\sqrt{L'C'}$. Với các số liệu của cáp truyền hình, $L'C' = 2{,}5 \times 10^{-17}\ \mathrm{s^2/m^2}$, và $v = \qty{2.0e8}{m/s}$: đúng tốc độ ở phần mở đầu. Trong khi bước nhảy lan đi, nguồn chỉ thấy những đoạn mà bước nhảy đã tới, và các đoạn đó nhận một dòng điện tỉ lệ với hiệu điện thế, $I = V/Z_0$ với $Z_0 = \sqrt{L'/C'} = \qty{75}{Ω}$. Đây là tổng trở được in trên sợi cáp bán ở cửa hàng, tổng trở đặc tính của cáp. Khi sóng đến đầu xa, một tải $\qty{75}{Ω}$ nhận toàn bộ sóng, như thể sợi cáp kéo dài mãi mãi. Mọi tải khác đều gửi một phần sóng trở lại, và phần quay về trộn lẫn với tín hiệu. Vì thế cáp ăng-ten phải đúng loại, với đúng tải ở đầu cuối. Chương 12 sẽ tính toán kĩ điều này.

## Ranh giới nằm ở đâu

::: figure fig:sig-lumped-map {fig=e2-02-lumped-map width=1}
Kích thước của mạch theo tần số cao nhất của tín hiệu, cả hai trên trục logarit. Đường kẻ là $\ell = \lambda/10$ trong một sợi cáp, với $v = \qty{2.0e8}{m/s}$. Bên dưới đường này mô hình thông số tập trung đúng; bên trên nó, dây dẫn là đường đi của sóng. Cáp loa, hệ thống dây điện trong nhà và bảng cắm của bài thực hành nằm xa bên dưới đường này; cáp ăng-ten, một đường mạch in trên bo mạch với các sườn $\qty{1}{ns}$ và một đường dây tải điện trên không dài $\qty{1000}{km}$ nằm bên trên.
:::

@fig:sig-lumped-map đặt một số mạch ở cả hai phía của đường ranh giới. Điện lưới $\qty{50}{Hz}$ có bước sóng $\qty{6000}{km}$ dọc theo một đường dây trên không, nơi tốc độ gần bằng $c$. Hệ thống dây điện trong nhà thoả điều kiện thông số tập trung với dư rất nhiều lần, nhưng một đường dây tải điện dài $\qty{1000}{km}$ dài bằng một phần sáu bước sóng, và các kĩ sư lưới điện coi nó là một đường dây có sóng. Một đường mạch in dài $\qty{10}{cm}$ trên bo mạch mang các sườn của một chip logic nhanh, tăng trong khoảng $\qty{1}{ns}$. Các sườn này có các hàm sin đến $\qty{350}{MHz}$, tốc độ trên bo mạch khoảng $\qty{1.5e8}{m/s}$, và bước sóng là $\qty{43}{cm}$: đường mạch dài bằng một phần tư bước sóng, vượt xa giới hạn, và người thiết kế bo mạch coi mỗi đường mạch nhanh là một đường truyền có $Z_0$ riêng. Bảng cắm của bài thực hành trong chương này rộng $\qty{10}{cm}$ và mang tín hiệu cao nhất là $\qty{20}{kHz}$; nó thoả điều kiện thông số tập trung với dư $10^4$ lần.

Một dây dài còn có thể làm mô hình thất bại theo một cách thứ hai, mà tập sách này chỉ gọi tên chứ không đi sâu. Một vòng dây hay một thanh dẫn dài bằng một phần đáng kể của bước sóng sẽ bức xạ một phần năng lượng của nó ra không gian, và khi đó nó là một ăng-ten. Ở $\qty{20}{kHz}$, không mạch nào trên bàn thí nghiệm đủ lớn để bức xạ đáng kể.

::: check chk:sig-lumped
1. Một thay đổi lan dọc theo một sợi cáp với tốc độ $\qty{2.0e8}{m/s}$. Theo @eq:sig-lumped, một sợi cáp dài $\qty{1.0}{m}$ có thể coi là thông số tập trung đến tần số nào?
2. Các sườn của một tín hiệu tăng trong $\qty{5}{ns}$. Một sợi cáp dài $\qty{30}{cm}$, với tốc độ như ở câu 1, có phải là thông số tập trung đối với tín hiệu này không?
3. Tìm $Z_0$ và $v$ của một sợi cáp có $C' = \qty{100}{pF/m}$ và $L' = \qty{250}{nH/m}$.
4. Một loa $\qty{4}{Ω}$ được nối bằng $\qty{10}{m}$ cặp dây đồng, mỗi sợi tiết diện $\qty{1.5}{mm^2}$. Tìm điện trở của mạch vòng và độ suy giảm tính theo đêxiben.
:::
