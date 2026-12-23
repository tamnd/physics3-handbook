---
title: Sóng nổ
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/03-ssm-blast.md
source_hash: "00000000"
translator: agent:f1
reviewed_by: ""
---

Chương 5 đã tìm ra định luật của quả cầu lửa chỉ từ các nhóm, $R = S(\gamma)(E t^{2}/\rho_0)^{1/5}$ trong @eq:bpi-blast. Với $S = 1$, các bán kính của Taylor cho 19,5 kt TNT. Các nhóm không cho được $S$. Nó ẩn trong dòng chảy của không khí phía sau mặt sóng, và dòng chảy đó là tự đồng dạng. Mục này tìm dòng chảy và hằng số, rồi tìm năng lượng của vụ thử Trinity.

## Dòng chảy giữ nguyên hình dạng

Phía sau mặt sóng, không khí chuyển động ra ngoài với tốc độ $u$, và nó có khối lượng riêng $\rho$ và áp suất $p$. Mỗi đại lượng phụ thuộc vào vị trí $r$ và thời điểm $t$, và vào $E$, $\rho_0$ và $\gamma$. Áp suất $p_0$ của không khí phía trước bị bỏ qua, vì sóng xung kích mạnh, như ở @sec:bpi-trinity. Từ $E$, $\rho_0$ và $t$ chỉ có một chiều dài, $(E t^{2}/\rho_0)^{1/5}$, và $R$ là một bội số cố định của nó. Vậy vị trí chỉ đi vào thông qua biến đồng dạng
$$ \xi = \frac{r}{R(t)} , $$ {#eq:ssm-xi}
bằng 0 ở tâm và bằng 1 ở mặt sóng. Mặt sóng chuyển động với tốc độ $U = \mathrm{d}R/\mathrm{d}t = \frac{2}{5} R/t$. Khi đó mỗi đại lượng là một thang đo thay đổi theo thời gian, nhân với một hàm cố định của $\xi$:
$$ u = u_2\, f(\xi) , \qquad \rho = \rho_2\, g(\xi) , \qquad p = p_2\, h(\xi) , $$ {#eq:ssm-blast-form}
với $f = g = h = 1$ ở mặt sóng. Dòng chảy tại một thời điểm là dòng chảy tại một thời điểm khác, được kéo giãn theo tỉ số của các bán kính. Đó là điều @fig:ssm-opening cho thấy với quả cầu lửa.

## Mặt sóng

Mặt sóng là một sóng xung kích, một lớp mỏng trong đó không khí bị đẩy từ trạng thái nghỉ lên một tốc độ cao. Khối lượng, động lượng và năng lượng được bảo toàn qua lớp này. Với một sóng xung kích mạnh trong một chất khí có tỉ số $\gamma$ của các nhiệt dung, chúng cho các giá trị ngay phía sau mặt sóng [@kamm2007]:
$$ \rho_2 = \frac{\gamma + 1}{\gamma - 1}\, \rho_0 , \qquad u_2 = \frac{2 U}{\gamma + 1} , \qquad p_2 = \frac{2 \rho_0 U^{2}}{\gamma + 1} . $$ {#eq:ssm-jump}
Với không khí có $\gamma = 1.4$, khối lượng riêng ngay phía sau mặt sóng là $6\rho_0$, và không khí chuyển động với tốc độ $0.83\,U$. Một sóng xung kích mạnh chỉ làm không khí đặc hơn tối đa 6 lần, dù nó mạnh đến đâu. Các giá trị này đúng khi $p_2$ lớn hơn nhiều so với $p_0$, là điều kiện của một sóng xung kích mạnh.

## Các phân bố phía sau mặt sóng

Thay @eq:ssm-blast-form vào các phương trình của dòng chảy, cho khối lượng, động lượng và entropy của mỗi phần không khí. Chúng trở thành các phương trình vi phân thường theo $\xi$, như phương trình khuếch tán đã trở thành ở @der:ssm-gaussian. Von Neumann, Taylor và Sedov đã giải chúng một cách độc lập trong những năm 1940 [@kamm2007]. Nghiệm của Sedov có dạng tường minh, và @fig:ssm-sedov vẽ nó với $\gamma = 1.4$, theo các công thức của Kamm và Timmes [@kamm2007].

::: figure fig:ssm-sedov {fig=f1-10-sedov width=0.8}
Dòng chảy phía sau mặt sóng của một sóng nổ trong một chất khí có $\gamma = 1.4$, theo nghiệm của Sedov. Khối lượng riêng, tốc độ và áp suất đều được chia cho giá trị của chúng ngay phía sau mặt sóng, và trục ngang là $\xi = r/R$.
:::

Khối lượng riêng giảm mạnh phía sau mặt sóng. Khoảng 79 % toàn bộ không khí mà vụ nổ đã quét qua nằm trong một phần mười phía ngoài của bán kính. Bên trong là một chất khí nóng và loãng. Tốc độ giảm gần như tỉ lệ với $\xi$. Áp suất chỉ giảm tới 0,37 của $p_2$ và gần như không đổi trên nửa phía trong. Áp suất cao ở khối lượng riêng thấp nghĩa là nhiệt độ cao. Quả cầu nóng, gần như trống rỗng này là quả cầu lửa trong các bức ảnh, và lớp vỏ không khí đặc là rìa của nó.

## Hằng số

Năng lượng của vụ nổ là động năng và nội năng của không khí bên trong mặt sóng:
$$ E = \int_0^{R} \left( \frac{1}{2} \rho u^{2} + \frac{p}{\gamma - 1} \right) 4\pi r^{2}\, \mathrm{d}r . $$
Theo @eq:ssm-blast-form và @eq:ssm-jump, $\rho u^{2}$ và $p$ đều bằng $\rho_0 U^{2}$ nhân với một hàm của $\xi$, và $\mathrm{d}r = R\,\mathrm{d}\xi$. Vậy tích phân bằng $\rho_0 U^{2} R^{3}$ nhân với một con số thuần túy. Với $U = \frac{2}{5} R/t$,
$$ E = \alpha\, \frac{\rho_0 R^{5}}{t^{2}} , $$ {#eq:ssm-alpha}
và $\alpha$ là tích phân của các phân bố theo $\xi$. Nó chỉ phụ thuộc vào $\gamma$. Đây lại là định luật của Chương 5, giờ có thêm con số của nó. Với $\gamma = 1.4$, các phân bố cho $\alpha = 0.851$ [@kamm2007]. Giải @eq:ssm-alpha theo $R$:
$$ R = \xi_0 \left( \frac{E t^{2}}{\rho_0} \right)^{1/5} , \qquad \xi_0 = \alpha^{-1/5} . $$ {#eq:ssm-blast}
Vậy $\xi_0 = 0.851^{-1/5} = 1.033$ là hằng số $S$ của @eq:bpi-blast. Mặt sóng của một vụ thả năng lượng tại một điểm, lớn lên theo định luật này, là một **sóng nổ**. Cùng tích phân năng lượng đó cho $\xi_0$ với các giá trị khác của $\gamma$:

| $\gamma$ | 1.2 | 1.3 | 1.4 | 5/3 |
| --- | --- | --- | --- | --- |
| $\xi_0$ | 0.898 | 0.974 | 1.033 | 1.152 |

Một chất khí có $\gamma$ nhỏ hơn thì dễ nén hơn. Nhiều không khí hơn dồn vào lớp vỏ, mặt sóng chuyển động chậm hơn với cùng một năng lượng, và $\xi_0$ nhỏ hơn. Năng lượng tính từ một bán kính tỉ lệ với $\xi_0^{-5}$. Vậy một thay đổi 6 % của $\xi_0$, khi $\gamma$ đổi từ 1,4 sang 1,3, làm năng lượng thay đổi 34 %.

## Năng lượng của Trinity

::: example ex:ssm-trinity-energy (Năng lượng của vụ thử Trinity)
Hãy khớp @eq:ssm-blast với 24 điểm của `taylor-trinity` từ 19,9 m trở đi, với số mũ cố định bằng $\frac{2}{5}$. Lấy $\rho_0 = \qty{1.2}{kg/m^3}$ và $\gamma = 1.4$. Hãy tìm $E$ và độ bất định của nó từ độ phân tán.

*Phép khớp.* Khi số mũ cố định, phép khớp $\log_{10} R = A + \frac{2}{5} \log_{10} t$ có một tham số. Bình phương tối thiểu đặt $A$ bằng trung bình của $\log_{10} R - \frac{2}{5}\log_{10} t$, với $R$ tính bằng mét và $t$ tính bằng giây. Trung bình đó là $A = 2.7664$. Các phần dư có độ lệch chuẩn 0,0099, nên $u(A) = 0.0099/\sqrt{24} = 0.0020$.

*Năng lượng.* Theo @eq:ssm-blast, $E = \rho_0\, 10^{5A}/\xi_0^{5} = 1.2 \times 10^{13.832}/1.175\ \unit{J} = \qty{6.93e13}{J}$. Theo kilôtấn, $6.93 \times 10^{13}/(4.184 \times 10^{12}) = 16.6$ kt.

*Độ bất định.* $E$ tỉ lệ với $10^{5A}$, nên $u(E)/E = 5 \ln 10 \times u(A) = 0.023$, và $u(E) = 0.4$ kt.

*Kiểm tra.* Với $\xi_0 = 1$, Chương 5 tìm được 19,5 kt (@ex:bpi-trinity-energy), và $19.5/1.175 = 16.6$ kt. Taylor cho 16,8 kt [@taylor1950b].
:::

Độ bất định 0,4 kt chỉ đến từ độ phân tán của các điểm. Các điểm còn cho thấy một xu hướng chậm. Khi để số mũ tự do, Chương 5 tìm được $0.390 \pm 0.002$, thấp hơn $\frac{2}{5}$ khoảng bốn độ bất định. @fig:ssm-trinity-fits cho thấy xu hướng đó trên một đồ thị đã loại bỏ định luật. Nó chia mỗi bán kính cho $t^{2/5}$, nên một định luật có số mũ $\frac{2}{5}$ là một đường nằm ngang. Các điểm giảm chậm trên toàn khoảng.

::: figure fig:ssm-trinity-fits {fig=f1-10-trinity-fits width=1}
Bán kính của quả cầu lửa Trinity chia cho $t^{2/5}$, theo thời gian trên một trục log, từ `taylor-trinity`. Điểm đầu tiên là điểm rỗng và không có trong các phép khớp. Đường nằm ngang màu nhấn là phép khớp với số mũ $\frac{2}{5}$. Đường màu xám là phép khớp với số mũ tự do, 0,390.
:::

Vậy năng lượng phụ thuộc vào phần của khoảng mà bạn khớp. 13 điểm từ 0,24 ms đến 1,93 ms cho 17,8 kt, và 11 điểm từ 3,26 ms đến 62 ms cho 15,3 kt. Hiệu 2,5 kt này lớn hơn độ bất định do độ phân tán. Một kết quả trung thực là $E = 17 \pm 1$ kt với $\gamma = 1.4$, với độ bất định do xu hướng quyết định.

@fig:ssm-yields so sánh các ước lượng. Định luật sóng nổ cho hai phần ba đương lượng nổ của Selby và các cộng sự, $24.8 \pm 2.0$ kt [@selby2021]. Giá trị của họ cao hơn giá trị 21 kt mà Bộ Năng lượng Hoa Kỳ đã công bố trước đó [@selby2021]. Khoảng cách tới định luật sóng nổ lớn hơn nhiều so với độ bất định của phép khớp. Vậy một trong các điều kiện của định luật phải không thỏa mãn.

::: figure fig:ssm-yields {fig=f1-10-yields width=0.8}
Các ước lượng năng lượng của vụ thử Trinity, theo kilôtấn TNT. Từ trên xuống: định luật sóng nổ với $\xi_0 = 1$ của Chương 5, và với $\xi_0 = 1.033$ của mục này. Thanh của ước lượng thứ hai là khoảng giữa các điểm sớm và các điểm muộn. Tiếp theo là ước lượng năm 1950 của Taylor, giá trị của Bộ Năng lượng Hoa Kỳ, và giá trị của Selby và các cộng sự cùng độ bất định của nó.
:::

Hai điều kiện là yếu. Điều kiện thứ nhất là chất khí. Trong quả cầu lửa, không khí đủ nóng để các phân tử của nó bị tách ra. Việc đó tốn năng lượng, và khi đó không khí hoạt động như một chất khí có $\gamma$ nhỏ hơn. Với $\gamma = 1.3$ và $\xi_0 = 0.974$, cùng phép khớp đó cho 22,3 kt. Điều kiện thứ hai là chính năng lượng. Định luật chỉ tính năng lượng mà không khí mang. Năng lượng rời quả cầu lửa dưới dạng ánh sáng không nằm trong $E$. Riêng các bức ảnh không phân biệt được hai điều này. Dù vậy, chúng cho năng lượng sai khác trong khoảng một phần ba, chỉ từ một trang lập luận và một bảng các bán kính.

::: example ex:ssm-fireball-later (Quả cầu lửa tại 0,1 s)
Dùng @eq:ssm-blast với $E = 16.6$ kt, $\rho_0 = \qty{1.2}{kg/m^3}$ và $\xi_0 = 1.033$. Hãy tìm bán kính của mặt sóng tại $t = \qty{0.1}{s}$, và kiểm tra điều kiện sóng xung kích mạnh tại đó, với $p_0 = \qty{1e5}{Pa}$.

*Bán kính.* $E t^{2}/\rho_0 = 6.93 \times 10^{13} \times 0.01/1.2\ \unit{m^5} = \qty{5.78e11}{m^5}$. Căn bậc năm của nó là 225 m, nên $R = 1.033 \times 225 = \qty{232}{m}$.

*Tốc độ và áp suất.* $U = \frac{2}{5} R/t = \qty{930}{m/s}$. Theo @eq:ssm-jump, $p_2 = 2 \times 1.2 \times 930^{2}/2.4\ \unit{Pa} = \qty{8.6e5}{Pa}$, tức là $8.6\,p_0$.

*Điều kiện.* Áp suất phía sau mặt sóng chỉ vào khoảng 9 lần áp suất của không khí phía trước. Mặt sóng không còn là một sóng xung kích mạnh, và định luật đã gần tới giới hạn của nó.

*Kiểm tra.* Áp suất phía sau mặt sóng giảm theo $U^{2} \propto t^{-6/5}$. Theo định luật, nó sẽ đạt $p_0$ tại 0,60 s, ở bán kính 477 m. Từ lâu trước đó, $p_0$ phải trở lại danh sách, và mặt sóng chậm dần thành một sóng âm.
:::

::: check chk:ssm-blast
1. Mặt sóng của một vụ nổ ở 130 m sau 25 ms. Hãy tìm tốc độ của nó, và khối lượng riêng và áp suất ngay phía sau nó, với $\gamma = 1.4$ và $\rho_0 = \qty{1.2}{kg/m^3}$.
2. Cùng các bán kính đó được khớp với $\xi_0 = 0.974$ thay cho 1,033. Năng lượng thay đổi theo thừa số nào?
3. Vì sao khối lượng riêng ngay phía sau một mặt sóng mạnh chỉ có thể lớn nhất bằng $(\gamma + 1)/(\gamma - 1)$ lần $\rho_0$, dù mặt sóng mạnh đến đâu?
:::
