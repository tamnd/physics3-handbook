---
title: Nơi tự đồng dạng kết thúc
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/05-ssm-limits.md
source_hash: "161705aa"
translator: agent:f1
reviewed_by: ""
---

Mỗi nghiệm tự đồng dạng trong chương này đúng trong một khoảng thời gian rồi sai. Đường lên tới đỉnh cốc, nước dừng lại trong ống, và vụ nổ trở thành một sóng âm. Trong mỗi trường hợp, một thang đo đã bị bỏ khỏi danh sách quay trở lại. Mục này tìm các thang đo đó, và cửa sổ thời gian nằm giữa chúng. Mục kết thúc với những bài toán mà thứ nguyên hoàn toàn không cho được số mũ.

## Vụ nổ trở thành một sóng âm

Định luật của vụ nổ đã bỏ qua áp suất $p_0$ của không khí phía trước. Khi đưa $p_0$ trở lại danh sách, bài toán có một chiều dài riêng. Năng lượng $E$ lấp đầy một quả cầu có bán kính
$$ R_0 = \left( \frac{E}{p_0} \right)^{1/3} $$ {#eq:ssm-r0}
với áp suất $p_0$. Với 16,6 kt của Trinity, $E = \qty{6.93e13}{J}$. Với $p_0 = \qty{1e5}{Pa}$, $R_0$ bằng 885 m. Khi $R$ còn nhỏ hơn nhiều so với $R_0$, không khí bên trong mặt sóng chứa năng lượng trên mỗi thể tích lớn hơn nhiều so với không khí phía trước. Khi đó sóng xung kích là mạnh. Tại $R = \qty{37}{m}$, 1 ms sau lúc bắt đầu, @eq:ssm-jump cho $p_2 = 2200\,p_0$. Tại 25 ms mặt sóng ở 134 m, và $p_2 = 46\,p_0$. Tại 0,1 s nó giảm xuống $9\,p_0$, như @ex:ssm-fireball-later đã tìm.

Ở xa, mặt sóng là một sóng áp suất yếu, và một sóng áp suất yếu đi với tốc độ âm thanh, 343 m/s ở 20 °C. Khi đó $R$ tăng thêm khoảng 343 m mỗi giây, và hình dạng của sóng không còn co giãn theo $R$. Theo @eq:ssm-blast, $U = \frac{2}{5} R/t$ giảm xuống bằng tốc độ âm thanh tại 0,53 s và 452 m, vào khoảng một nửa $R_0$. Mặt sóng thật chuyển từ định luật này sang định luật kia trong khoảng thời gian đó.

@fig:ssm-blast-end cho thấy hai giới hạn. Mọi điểm trong bảng của Taylor đều dưới 190 m, tức là nằm sâu bên trong $R_0$. Đó là lí do định luật khớp với chúng tốt đến vậy. Định luật cũng sai ở lúc đầu, vì một lí do khác. Quả bom có kích thước khoảng một mét và khối lượng vài tấn. Khi mặt sóng mới quét được ít không khí hơn khối lượng này, vật liệu của quả bom mang năng lượng, và danh sách thiếu nó. Không khí trong một quả cầu 10 m nặng khoảng 5 t. Vậy định luật đúng trong khoảng từ chừng 10 m tới chừng 400 m, tức là bán kính thay đổi khoảng 40 lần.

::: figure fig:ssm-blast-end {fig=f1-10-blast-end width=0.84 interactive=ssm-blast-front}
Bán kính của mặt sóng của một vụ nổ 16,6 kt theo thời gian, trên các thang logarit. Nét liền: định luật của vụ nổ mạnh, @eq:ssm-blast. Nét đứt: một mặt sóng tiếp tục với tốc độ âm thanh từ điểm mà định luật cho tốc độ này, chấm rỗng. Các điểm: các bán kính trong bảng của Taylor. Đường chấm đánh dấu $R_0 = (E/p_0)^{1/3}$.
:::

## Cột nước dừng ở độ cao Jurin

Ống của @sec:ssm-rising-liquids có cùng hai giới hạn. Khi có trọng lượng trong phương trình của dòng chảy, sự dâng lên có một dạng đóng. Đặt $x = h/h_\text{J}$. Khi đó
$$ \frac{t}{\tau_\text{J}} = -x - \ln(1 - x) , $$ {#eq:ssm-rise-full}
với $h_\text{J}$ từ @eq:ssm-jurin và $\tau_\text{J}$ từ @eq:ssm-tau-jurin. Với $x$ nhỏ, vế phải bằng $x^{2}/2$ ở bậc thấp nhất, và @eq:ssm-washburn trở lại. Gần $x = 1$, logarit tăng không giới hạn, và cột nước tiến sát $h_\text{J}$ nhưng không bao giờ vượt qua nó.

@fig:ssm-wick-stop dùng các giá trị giống một tờ giấy ăn. Mặt ướt đạt 1,2 cm sau 6 s và 3 cm sau 43 s, gần với định luật căn bậc hai. Ở 6 cm, một nửa $h_\text{J}$, nó thấp hơn định luật căn bậc hai 1,2 lần, và ở 9 cm nó thấp hơn 1,5 lần. Một dải giấy thật còn mất nước do bay hơi ở hai mặt, nên nó có thể dừng thấp hơn $h_\text{J}$. Ở đầu kia, vài milimét đầu tiên mất chưa tới một giây. Ở đó khối lượng của nước và hình dạng của mặt khum vẫn quan trọng, và định luật căn bậc hai cần vài giây để bắt đầu đúng.

::: figure fig:ssm-wick-stop {fig=f1-10-wick-stop width=0.8 interactive=ssm-wick-front}
Độ cao của mặt ướt trong một dải giấy ăn theo thời gian, từ @eq:ssm-rise-full. Các giá trị $h_\text{J} = \qty{12}{cm}$ và $\tau_\text{J} = \qty{1150}{s}$ được chọn để giống một tờ giấy ăn. Nét đứt: định luật Lucas và Washburn. Nét chấm: $h_\text{J}$.
:::

## Một cửa sổ thời gian

Ba trường hợp có cùng một dạng. Nghiệm đúng khi $t$ dài so với mỗi thời gian của lúc bắt đầu và ngắn so với mỗi thời gian của các thành chắn:
$$ t_1 \ll t \ll t_2 . $$ {#eq:ssm-window}
Ở đây $t_1$ là thời gian dài nhất của lúc bắt đầu, và $t_2$ là thời gian ngắn nhất của các thành chắn. Trong cửa sổ này, bài toán đã quên nó bắt đầu thế nào, và chưa cảm thấy nó kết thúc ở đâu. Barenblatt gọi một nghiệm như vậy là một **tiệm cận trung gian** [@barenblatt2003]. Với đường, $t_1$ là thời gian để hòa tan, và $t_2$ là $H^{2}/D$. Với vụ nổ, chúng là các thời gian để mặt sóng tới khoảng 10 m và tới khoảng 400 m. Với ống, $t_1$ là thời gian khởi đầu $\rho r_\text{t}^{2}/(8\mu)$ của @sec:ssm-rising-liquids, và $t_2$ là $\tau_\text{J}$.

Cửa sổ cũng cho bạn biết cách kiểm tra một định luật lớn lên. Trên một đồ thị log-log, dữ liệu chỉ đi theo một đường thẳng ở bên trong cửa sổ. Một phép khớp trên mọi điểm, gồm cả lúc đầu và lúc cuối, cho một số mũ sai, như Chương 9 đã thấy với đuôi của các phân bố.

## Những số mũ mà thứ nguyên không cho

Với mực, vụ nổ và ống, danh sách các đại lượng đã cố định số mũ. Một số bài toán không như vậy. Một sóng xung kích chạy vào trong, về một điểm, là một bài toán như thế. Hãy nghĩ tới một vỏ khí hình cầu mà một cú đẩy ngắn đã đưa vào trong. Mặt sóng khép lại về tâm, và nhanh hơn, mạnh hơn khi đi. Guderley đã giải bài toán này năm 1942 [@guderley1942]. Gần tâm, bán kính giảm theo
$$ R \propto (t_\text{c} - t)^{\beta} , $$ {#eq:ssm-guderley}
trong đó $t_\text{c}$ là thời điểm mặt sóng tới tâm. Với $\gamma = 1.4$, $\beta = 0.717$.

Vì sao thứ nguyên không cho $\beta$? Với vụ nổ đi ra ngoài, năng lượng $E$ ở lại trong dòng chảy, và nó mang đơn vị của mình vào danh sách. Trong sóng xung kích chạy vào trong, không có đại lượng nào loại này giữ cố định. Áp suất tại mặt sóng tăng lên. Nhưng năng lượng trong vùng co lại gần mặt sóng thì giảm, vì phần lớn năng lượng ở lại trong chất khí xa hơn ở phía ngoài. Cái còn lại từ lúc đầu là một hằng số có đơn vị chứa lũy thừa $\beta$. Chưa biết $\beta$ thì chưa biết đơn vị của nó. Số mũ được tìm từ các phương trình của dòng chảy, như giá trị duy nhất làm cho phân bố phía sau mặt sóng trơn. Barenblatt gọi điều này là **tự đồng dạng loại hai** [@barenblatt2003]. Ở loại một, thứ nguyên cho số mũ, như trong @eq:ssm-blast.

Giọt loang của @sec:ssm-rising-liquids nằm giữa hai loại. Thứ nguyên cho một hàm của hai nhóm, và thêm một định luật, định luật của mép, biến nó thành một lũy thừa với số mũ 1/10. Trong những trường hợp như vậy, một phép thu gọn dữ liệu, như ở @sec:ssm-similarity-variable, tìm số mũ từ các phép đo. Bạn thay đổi số mũ cho tới khi các đường cong của mọi thời điểm rơi vào một đường cong.

::: check chk:ssm-limits
1. Hãy tìm $R_0$ của @eq:ssm-r0 cho một vụ nổ $\qty{4e9}{J}$ trong không khí với $p_0 = \qty{1e5}{Pa}$.
2. Cột nước trong một ống đứng ở một nửa $h_\text{J}$. Hãy tìm thời gian theo đơn vị $\tau_\text{J}$ từ @eq:ssm-rise-full.
3. Một phép khớp định luật lớn lên trên mọi điểm cho một số mũ nhỏ hơn phép khớp trên các điểm đầu. Điều đó nói gì về cửa sổ?
:::
