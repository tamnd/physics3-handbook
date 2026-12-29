---
title: Từ cưỡng bức đến độ nóng lên
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/05-ghg-warming.md
source_hash: "6ea975f3"
translator: agent
reviewed_by: ""
---

Mục 4 đã tìm ra cú đẩy. Lúc đầu, một lần nhân đôi cacbon điôxit làm phần phát ra của hành tinh giảm khoảng $\qty{3.7}{W/m^2}$. Giờ hành tinh đáp lại. Nó nóng lên, và một hành tinh ấm hơn thì phát ra nhiều hơn. Mục này tìm xem hành tinh phải nóng lên bao nhiêu để khép khoảng chênh đó. Trước hết nó giữ không khí như cũ, rồi thêm vào những thay đổi mà sự nóng lên kéo theo. Sau đó nó hỏi sự nóng lên đến nhanh tới mức nào, và so câu trả lời với các nhiệt kế.

## Phản ứng Planck

Chương 2 đã tìm ra độ dốc của phần phát ra của một vật đen, $4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$ ở $\qty{255.4}{K}$ (@eq:ebl-lambda). Đó là phần thứ nhất của sự đáp lại.

::: definition def:ghg-planck-response (Phản ứng Planck)
**Phản ứng Planck** $\lambda_\mathrm{P}$ của một hành tinh là độ tăng của hồng ngoại mà nó gửi ra vũ trụ cho mỗi kelvin nóng lên. Nó được tính khi bề mặt và toàn bộ không khí cùng ấm lên một lượng như nhau, và không có gì khác thay đổi. Đơn vị của nó là $\mathrm{W/(m^2 K)}$.
:::

Trong mô hình của Mục 4, toàn bộ đường nhiệt độ của @eq:ghg-profile dịch về phía ấm hơn cùng một lượng. Độ cao phát xạ giữ nguyên, và phần phát ra là $\sigma T^4$ của không khí ở đó. Vậy $\lambda_\mathrm{P} = 4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$. Nếu không có thay đổi nào khác, một lần nhân đôi cần độ nóng lên
$$ \Delta T = \frac{\Delta F}{\lambda_\mathrm{P}} = \frac{\qty{3.7}{W/m^2}}{\qty{3.78}{W/(m^2 K)}} = \qty{0.98}{K} . $$
Đây chính là độ nóng lên $\Gamma\Delta z = \qty{6.5}{K/km} \times \qty{0.151}{km} = \qty{0.98}{K}$ đã đưa độ cao phát xạ trở về $T_\mathrm{e}$ trong @der:ghg-lift. Không có phản hồi, một lần nhân đôi làm Trái Đất nóng lên khoảng $\qty{1}{K}$.

Báo cáo năm 2021 của IPCC tìm phản ứng Planck từ các tính toán với không khí thật, cùng mây và phổ của nó. Báo cáo cho $\qty{3.22}{W/(m^2 K)}$, với khoảng 90 phần trăm từ 3,0 đến 3,4 [@forster2021, p. 978]. Mỗi khoảng của báo cáo chứa giá trị thật với xác suất ít nhất 90 phần trăm. Báo cáo coi một sự đáp lại làm hành tinh lạnh đi là âm, nên viết $-3{,}22$. Sách này giữ dấu của Chương 2, trong đó $\lambda$ lớn hơn nghĩa là mỗi kelvin cho phần phát ra lớn hơn.

Giá trị thật nhỏ hơn $\qty{3.78}{W/(m^2 K)}$, và báo cáo đưa ra một lí do gần đúng [@forster2021, p. 968]. Bề mặt gửi lên $\qty{398}{W/m^2}$ hồng ngoại và đỉnh khí quyển gửi $\qty{239}{W/m^2}$ ra vũ trụ [@forster2021, p. 934]. Hiệu số, $G = \qty{159}{W/m^2}$, là hiệu ứng nhà kính. Phần của nó trong hồng ngoại của bề mặt là $\tilde g = 159/398 = 0{,}40$. Nếu phần này giữ nguyên khi hành tinh nóng lên, phần phát ra là $(1 - \tilde g)\,\sigma T_\mathrm{s}^4$. Ở $T_\mathrm{s} = \qty{288}{K}$, $4\sigma T_\mathrm{s}^3 = 4 \times \const{sigma} \times (\qty{288}{K})^3 = \qty{5.42}{W/(m^2 K)}$, và độ dốc của phần phát ra là
$$ \lambda_\mathrm{P} \approx (1 - \tilde g)\,4\sigma T_\mathrm{s}^3 = 0.60 \times \qty{5.42}{W/(m^2 K)} = \qty{3.25}{W/(m^2 K)} , $$
mà báo cáo làm tròn thành 3,3. Một bề mặt ấm hơn phát ra nhiều hơn, nhưng không khí hấp thụ một phần, nên phần thêm ra tới được vũ trụ ít hơn. Với $\lambda_\mathrm{P} = \qty{3.22}{W/(m^2 K)}$ và ERF $\qty{3.93}{W/m^2}$ của Mục 4, một lần nhân đôi không có phản hồi làm Trái Đất nóng lên $3{,}93/3{,}22 = \qty{1.22}{K}$.

## Các phản hồi

Khi hành tinh nóng lên, không khí, băng và mây của nó không giữ nguyên. Mỗi thay đổi làm biến đổi hồng ngoại rời đi hoặc ánh nắng được hấp thụ. Một **phản hồi** là một thay đổi như vậy, do sự nóng lên gây ra, làm thay đổi dòng ròng đi ra cho mỗi kelvin. Một phản hồi dương làm tăng thêm sự nóng lên.

::: definition def:ghg-climate-feedback-parameter (Tham số phản hồi khí hậu)
**Tham số phản hồi khí hậu** $\lambda_\mathrm{c}$ là độ tăng của dòng năng lượng ròng đi ra khỏi một hành tinh cho mỗi kelvin bề mặt của nó ấm lên. Dòng ròng đi ra là hồng ngoại đi ra trừ ánh nắng được hấp thụ. Nó tính cả phản ứng Planck và mọi phản hồi. Mỗi phản hồi dương làm nó nhỏ hơn $\lambda_\mathrm{P}$.
:::

Giá trị $\lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3$ của Chương 2 chỉ là phản ứng Planck của một vật đen. Báo cáo năm 2021 cho bốn phản hồi [@forster2021, p. 978]. @fig:ghg-feedbacks vẽ chúng cùng các khoảng của chúng.

*Hơi nước và tốc độ giảm nhiệt.* Không khí ấm có thể chứa nhiều hơi nước hơn. Theo định luật Magnus (B1, @eq:wth-magnus), áp suất hơi bão hoà gần $\qty{15}{°C}$ tăng $17{,}625 \times 243{,}04/(258{,}04)^2 = 0{,}064$, tức 6,4 phần trăm, cho mỗi kelvin. Độ ẩm tương đối của không khí ít thay đổi khi nó ấm lên, nên hơi nước tăng gần nhanh như vậy. Hơi nước hấp thụ hồng ngoại trên phần lớn phổ, nên các dải của nó phát xạ từ lớp không khí cao hơn và lạnh hơn. Đây là một phản hồi dương mạnh. Ở vùng nhiệt đới, lớp không khí trên cao ấm lên nhiều hơn mặt đất, vì không khí ẩm bốc lên toả nhiệt khi hơi nước của nó ngưng tụ. Lớp không khí trên cao ấm hơn phát ra nhiều hơn, lấy lại một phần phản hồi của hơi nước. Hai phản hồi gắn với nhau, và báo cáo cho chúng cùng nhau: $\qty{1.30}{W/(m^2 K)}$, với khoảng 90 phần trăm từ 1,1 đến 1,5.

*Băng và tuyết.* Khi hành tinh nóng lên, tuyết và băng biển thu hẹp lại. Mặt đất và mặt biển sẫm hơn bên dưới hấp thụ nhiều ánh nắng hơn. Báo cáo cho $\qty{0.35}{W/(m^2 K)}$, với khoảng 90 phần trăm từ 0,10 đến 0,60.

*Mây.* Mây phản xạ ánh nắng và phát hồng ngoại từ đỉnh lạnh của chúng, và cả hai đều thay đổi khi hành tinh nóng lên. Khi bề mặt ấm lên, mây cao bốc lên cao hơn, và đỉnh của chúng giữ nhiệt độ gần như cũ. Vì thế chúng phát ra hồng ngoại hầu như không nhiều hơn trong khi mặt đất bên dưới ấm lên, và đó là một phản hồi dương [@forster2021, p. 972]. Mây thấp trên các đại dương ấm mỏng đi. Báo cáo cho $\qty{0.42}{W/(m^2 K)}$, với khoảng 90 phần trăm từ $-0{,}10$ đến 0,94. Đây là phản hồi kém chắc chắn nhất.

*Thực vật và hoá học.* Những thay đổi của thực vật, bụi và các khí khác ngoài cacbon điôxit thêm $\qty{-0.01}{W/(m^2 K)}$, với khoảng 90 phần trăm từ $-0{,}27$ đến 0,25.

Mỗi phản hồi dương được trừ khỏi phản ứng Planck:
$$ \lambda_\mathrm{c} = \lambda_\mathrm{P} - \sum_i f_i = (3.22 - 1.30 - 0.35 - 0.42 + 0.01)\ \mathrm{W/(m^2 K)} = \qty{1.16}{W/(m^2 K)} , $$ {#eq:ghg-feedback-sum}
trong đó $f_i$ là các phản hồi. Báo cáo cho tổng này, với khoảng 90 phần trăm từ 0,51 đến 1,81 [@forster2021, p. 978]. Các phản hồi lấy đi gần hai phần ba phản ứng Planck.

::: figure fig:ghg-feedbacks {fig=b2-03-feedbacks width=1}
Các thành phần của tham số phản hồi khí hậu theo báo cáo năm 2021, theo dấu của sách này [@forster2021]. Một thanh hướng sang phải làm hành tinh phát ra nhiều hơn cho mỗi kelvin nóng lên, và vì thế làm nó lạnh đi. Một thanh hướng sang trái là một phản hồi dương. Các đường mảnh là các khoảng 90 phần trăm. Thanh cuối cùng là tổng, $\lambda_\mathrm{c}$. Hãy để ý thanh của mây có khoảng rộng nhất.
:::

## Độ nóng lên cân bằng

Cho một cưỡng bức $\Delta F$ giữ nguyên. Hành tinh nóng lên cho tới khi phần phát ra thêm của nó, $\lambda_\mathrm{c}\Delta T$, bằng cưỡng bức. Khi đó dòng ròng trở về 0, và
$$ \Delta T_\infty = \frac{\Delta F}{\lambda_\mathrm{c}} . $$ {#eq:ghg-equilibrium}
Điều này đúng nếu $\lambda_\mathrm{c}$ giữ nguyên trong suốt quá trình nóng lên, để phần phát ra tăng tuyến tính theo $\Delta T$.

::: definition def:ghg-equilibrium-climate-sensitivity (Độ nhạy khí hậu cân bằng)
**Độ nhạy khí hậu cân bằng** (ECS) là độ nóng lên của bề mặt trung bình sau một lần nhân đôi cacbon điôxit, khi Trái Đất đã trở lại cân bằng. Theo @eq:ghg-equilibrium, nó bằng cưỡng bức của một lần nhân đôi chia cho $\lambda_\mathrm{c}$ [@forster2021, p. 933].
:::

Với ERF của một lần nhân đôi và tổng các phản hồi, ECS bằng $\qty{3.93}{W/m^2}/\qty{1.16}{W/(m^2 K)} = \qty{3.39}{K}$. Các phản hồi làm độ nóng lên gần gấp ba $\qty{1.22}{K}$ của riêng phản ứng Planck. Một thay đổi nhỏ của $\lambda_\mathrm{c}$ quanh 1 cho một thay đổi lớn của độ nóng lên, vì $\Delta T_\infty$ tăng theo $1/\lambda_\mathrm{c}$. Vì thế khoảng của mây quan trọng đến vậy (@exr:ghg-clouds).

Báo cáo không chỉ dựa vào tổng này. Từ cưỡng bức và các phản hồi, nó tìm được trung vị $\qty{3.4}{K}$, có thể nằm trong khoảng từ $\qty{2.5}{K}$ đến $\qty{5.1}{K}$ [@forster2021, p. 994]. Sau đó nó kết hợp kết quả này với sự nóng lên đo được từ năm 1850, khí hậu của quá khứ xa, và việc kiểm tra các mô hình khí hậu với hiện tại. Ước lượng tốt nhất từ mọi hướng bằng chứng gộp lại là $\qty{3}{K}$. ECS có thể nằm trong khoảng từ $\qty{2.5}{K}$ đến $\qty{4}{K}$, và nằm trong khoảng từ $\qty{2}{K}$ đến $\qty{5}{K}$ với xác suất 90 phần trăm [@forster2021, p. 926].

## Hành tinh nóng lên nhanh đến đâu

Chương 2 đã cho sự nóng lên của một lớp xáo trộn của đại dương với nhiệt dung của khí hậu $c_\mathrm{a}$ (@eq:ebl-warming). Khi có các phản hồi, khoảng chênh giữa cưỡng bức và phần phát ra thêm làm hành tinh nóng lên:
$$ c_\mathrm{a}\,\frac{\mathrm{d}\Delta T}{\mathrm{d}t} = \Delta F - \lambda_\mathrm{c}\,\Delta T . $$ {#eq:ghg-response}
Với một bước $\Delta F$, nghiệm là @eq:ebl-relax với $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$ (math3:N4). Cưỡng bức thật không phải là một bước. Nó tăng dần qua từng năm, và một núi lửa có thể làm nó giảm trong một hai năm. Khi đó ta đi từng bước thời gian ngắn $\Delta t$, và ở mỗi bước cộng $(\Delta F - \lambda_\mathrm{c}\Delta T)\,\Delta t/c_\mathrm{a}$ vào $\Delta T$.

::: example ex:ghg-slower (Một hành tinh chậm hơn)
Một lớp xáo trộn sâu $\qty{70}{m}$ có $c_\mathrm{a} = \qty{2.93e8}{J/(m^2 K)}$ (@eq:ebl-ca). Cacbon điôxit tăng gấp đôi ngay lập tức, với ERF $\qty{3.93}{W/m^2}$, và $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$. Tìm thời gian hồi phục và độ nóng lên sau 10 năm.

*Ước lượng.* $\lambda_\mathrm{c}$ vào khoảng một phần ba của $\qty{3.78}{W/(m^2 K)}$ trong Chương 2, nên $\tau$ vào khoảng ba lần $\qty{2.46}{yr}$ tìm được ở đó, gần $\qty{7}{yr}$.

*Lời giải.* Thời gian hồi phục là
$$ \tau = \frac{c_\mathrm{a}}{\lambda_\mathrm{c}} = \frac{\qty{2.93e8}{J/(m^2 K)}}{\qty{1.16}{W/(m^2 K)}} = \qty{2.53e8}{s} = \qty{8.0}{yr} . $$
Điểm cuối là ECS, $\Delta T_\infty = \qty{3.39}{K}$. Sau 10 năm, theo @eq:ebl-relax,
$$ \Delta T = \qty{3.39}{K} \times \left(1 - e^{-10/8.0}\right) = \qty{3.39}{K} \times 0.713 = \qty{2.42}{K} . $$

*Kiểm tra.* Tốc độ nóng lên ban đầu, $\Delta F/c_\mathrm{a}$, không phụ thuộc vào $\lambda_\mathrm{c}$. Nó bằng $\qty{3.93}{W/m^2}/\qty{2.93e8}{J/(m^2 K)} = \qty{1.34e-8}{K/s}$, tức $\qty{0.423}{K}$ mỗi năm. Mười năm với tốc độ này sẽ cho $\qty{4.23}{K}$, nhiều hơn điểm cuối, nên đường cong phải uốn từ khá lâu trước đó.
:::

Các phản hồi làm sự nóng lên vừa lớn hơn vừa chậm hơn. Cả hai đều đến từ cùng một $\lambda_\mathrm{c}$ nhỏ hơn.

## Sự nóng lên đo được

Viện Goddard nghiên cứu vũ trụ của NASA kết hợp các nhiệt kế của trạm khí tượng trên đất liền với nhiệt độ mặt biển đo từ tàu và phao. Kết quả, GISTEMP, là nhiệt độ trung bình của bề mặt địa cầu trong từng tháng kể từ năm 1880 [@gistemp2026; @lenssen2024]. @fig:ghg-gistemp vẽ các trung bình năm của nó, tính so với trung bình của 1880 đến 1900. Trung bình của 2010 đến 2019 cao hơn mức đó $\qty{1.03}{K}$, và riêng năm 2019 cao hơn $\qty{1.20}{K}$. Năm ấm nhất của chuỗi số liệu tính tới năm 2025 là năm 2024, ở $\qty{1.50}{K}$. Độ bất định của một trung bình năm, tính theo khoảng 95 phần trăm, là $\qty{0.11}{K}$ năm 1880 và $\qty{0.04}{K}$ năm 2019 [@lenssen2024].

Số liệu của báo cáo năm 2021 cho tổng cưỡng bức của từng năm, cả tự nhiên lẫn do con người [@smith2021]. Trong 2010 đến 2019, trung bình của nó cao hơn trung bình của 1880 đến 1900 là $\qty{2.42}{W/m^2}$. Khi cân bằng, theo @eq:ghg-equilibrium, cưỡng bức này sẽ cho $\qty{2.42}{W/m^2}/\qty{1.16}{W/(m^2 K)} = \qty{2.09}{K}$. Hành tinh mới nóng lên $\qty{1.03}{K}$, bằng một nửa con số đó. Độ nóng lên hiện nay và độ nóng lên cân bằng không phải là một.

Khoảng chênh này thể hiện trong dòng năng lượng. Ở $\qty{1.03}{K}$, hành tinh phát ra nhiều hơn thời kì 1880 đến 1900 một lượng $\qty{1.16}{W/(m^2 K)} \times \qty{1.03}{K} = \qty{1.19}{W/m^2}$. Vậy vẫn còn $\qty{2.42}{W/m^2} - \qty{1.19}{W/m^2} = \qty{1.23}{W/m^2}$ phải đi vào. Chương 2 đã tìm được $\qty{1.05}{W/m^2}$ từ CERES trong 2001 đến 2022, và $\qty{1.33}{W/m^2}$ trong 2012 đến 2022 (@sec:ebl-imbalance). Từ lượng nhiệt được tích trữ, báo cáo năm 2021 cho $\qty{0.79}{W/m^2}$ trong 2006 đến 2018, với 91 phần trăm nằm trong đại dương [@forster2021, p. 925]. Phép tính thô cho kết quả gần với khoảng chênh đo được, vào khoảng $\qty{1}{W/m^2}$. Đại dương vẫn đang hấp thụ nhiệt, và sự nóng lên chưa kết thúc.

::: figure fig:ghg-gistemp {fig=b2-03-gistemp width=1}
Nhiệt độ trung bình năm của bề mặt địa cầu theo GISTEMP, từ 1880 đến 2025, tính so với trung bình của 1880 đến 1900 [@gistemp2026]. Dải xám là khoảng 95 phần trăm của từng năm cho tới năm 2020 [@lenssen2024]. Các đường là mô hình của @eq:ghg-response với một lớp xáo trộn sâu $\qty{70}{m}$, chạy bằng các cưỡng bức của báo cáo năm 2021 [@smith2021]. Đường đứt nét chỉ có $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$. Đường liền thêm phần hấp thụ nhiệt của đại dương sâu, $\kappa_\mathrm{o} = \qty{0.84}{W/(m^2 K)}$. Hãy để ý đường đứt nét quá ấm sau năm 2000, và cả hai đường cùng trũng xuống sau vụ phun trào Pinatubo năm 1991.
:::

Đi từng bước @eq:ghg-response từ năm 1750 với cưỡng bức của từng năm và lớp xáo trộn sâu $\qty{70}{m}$. Với $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$, mô hình cho $\qty{1.69}{K}$ trong 2010 đến 2019, quá ấm (@fig:ghg-gistemp). Nó bỏ qua đại dương sâu. Bên dưới lớp xáo trộn là nước lạnh hấp thụ nhiệt trong nhiều thế kỉ. Khi còn lạnh, nó rút nhiệt từ lớp xáo trộn với tốc độ gần bằng $\kappa_\mathrm{o}\Delta T$. Báo cáo kí hiệu đại lượng này là $\kappa$, tức hiệu suất hấp thụ nhiệt của đại dương nhân với một hệ số hiệu lực, và cho $\kappa_\mathrm{o} = \qty{0.84}{W/(m^2 K)}$, với độ lệch chuẩn $\qty{0.38}{W/(m^2 K)}$ [@forster2021, p. 995]. Trong mô hình, đại dương sâu khi đó tác dụng như một $\lambda$ lớn hơn:
$$ c_\mathrm{a}\,\frac{\mathrm{d}\Delta T}{\mathrm{d}t} = \Delta F - (\lambda_\mathrm{c} + \kappa_\mathrm{o})\,\Delta T . $$ {#eq:ghg-deep-ocean}
Với $\lambda_\mathrm{c} + \kappa_\mathrm{o} = \qty{2.00}{W/(m^2 K)}$, mô hình cho $\qty{1.08}{K}$ trong 2010 đến 2019, gần với $\qty{1.03}{K}$ đo được. Điều này chỉ đúng khi đại dương sâu còn hầu như chưa ấm lên, trong vài thập kỉ đến một thế kỉ. Qua nhiều thế kỉ, nó cũng ấm lên, $\kappa_\mathrm{o}\Delta T$ mất dần, và hành tinh tiếp tục tiến về trạng thái cân bằng của @eq:ghg-equilibrium.

Nếu cacbon điôxit tăng 1 phần trăm mỗi năm, nó tăng gấp đôi sau 70 năm. Độ nóng lên ở thời điểm đó là **phản ứng khí hậu nhất thời** (TCR) [@forster2021, p. 933]. Báo cáo ước lượng nó bằng dạng đơn giản $\Delta F/(\lambda_\mathrm{c} + \kappa_\mathrm{o})$ của @eq:ghg-deep-ocean [@forster2021, p. 994], cho $\qty{3.93}{W/m^2}/\qty{2.00}{W/(m^2 K)} = \qty{1.97}{K}$. Ước lượng tốt nhất của báo cáo từ mọi hướng bằng chứng là $\qty{1.8}{K}$, có thể nằm trong khoảng từ $\qty{1.4}{K}$ đến $\qty{2.2}{K}$ [@forster2021, p. 927]. Độ nóng lên mà ta cảm nhận bây giờ do $\lambda_\mathrm{c} + \kappa_\mathrm{o}$ quyết định. Độ nóng lên mà hành tinh sẽ đạt tới chỉ do $\lambda_\mathrm{c}$ quyết định.

::: check chk:ghg-warming
1. Một cưỡng bức $\qty{2.0}{W/m^2}$ giữ nguyên trên một hành tinh có $\lambda_\mathrm{c} = \qty{1.0}{W/(m^2 K)}$. Độ nóng lên cân bằng bằng bao nhiêu?
2. Phản hồi của hơi nước làm $\lambda_\mathrm{c}$ lớn hơn hay nhỏ hơn phản ứng Planck?
3. Vì sao độ nóng lên của 2010 đến 2019 nhỏ hơn độ nóng lên cân bằng ứng với cưỡng bức của những năm đó?
4. Nếu $\lambda_\mathrm{c}$ giảm từ 1,16 xuống $\qty{1.00}{W/(m^2 K)}$, ECS sẽ tăng thêm bao nhiêu phần?
:::
