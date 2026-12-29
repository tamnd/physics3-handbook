---
title: Cưỡng bức và hàm lôgarit
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/04-ghg-forcing.md
source_hash: "c33de75e"
translator: agent
reviewed_by: ""
---

Mục 3 đã thấy tâm dải của cacbon điôxit đã đen. Hồng ngoại ở đó rời đi từ lớp không khí cao và lạnh. Vậy vì sao thêm một phân tử nữa lại có tác dụng? Mục này trả lời theo hai bước. Không khí lạnh dần theo độ cao, và thêm khí sẽ đẩy chỗ hồng ngoại thoát ra lên cao hơn. Sau đó ta đo cú đẩy mà điều này gây ra và xem vì sao nó tăng theo hàm lôgarit.

## Độ cao phát xạ

Mục 2 đã bỏ qua việc nhiệt độ giảm đều theo độ cao. B1 đã thấy không khí khô bốc lên thì lạnh đi $\qty{9.76}{K/km}$ (B1, @eq:wth-dry-lapse). Không khí trung bình lạnh đi chậm hơn, vì hơi nước toả nhiệt khi ngưng tụ. Khí quyển chuẩn lấy mức giảm này là $\Gamma = \qty{6.5}{K/km}$ từ mặt đất lên tới $\qty{11}{km}$ [@ussa1976]. Với bề mặt ở $T_\mathrm{s}$, không khí ở độ cao $z$ có nhiệt độ
$$ T(z) = T_\mathrm{s} - \Gamma z . $$ {#eq:ghg-profile}
Trên $\qty{11}{km}$, không khí chuẩn giữ ở $\qty{216.65}{K}$ cho tới $\qty{20}{km}$, rồi lại ấm lên. Lớp này là phần dưới của tầng bình lưu, gần $\qty{217}{K}$, và đó chính là lớp không khí mà CrIS đã thấy trong dải của cacbon điôxit (@fig:ghg-cris).

Một phôtôn hồng ngoại rời không khí gần mặt đất sẽ sớm bị hấp thụ. Một phôtôn rời đi gần đỉnh thì thoát ra vũ trụ. Ở giữa có một độ cao mà phía trên nó chất khí đủ loãng để phần lớn phôtôn thoát ra được. Pierrehumbert diễn đạt điều này như sau. Hồng ngoại thấy được ở một số sóng đến từ lớp sâu nhất còn đủ loãng để nhiều phôtôn thoát ra [@pierrehumbert2011]. Trong cửa sổ, lớp đó là mặt đất. Ở tâm dải của cacbon điôxit, nó nằm trong tầng bình lưu.

::: definition def:ghg-emission-height (Độ cao phát xạ)
**Độ cao phát xạ** $z_\mathrm{e}$ của một hành tinh là độ cao trung bình mà từ đó hồng ngoại của nó rời ra vũ trụ. Đó là độ cao tại đó không khí có nhiệt độ phát xạ $T_\mathrm{e}$ của Chương 2.
:::

Đặt $T(z_\mathrm{e}) = T_\mathrm{e}$ vào @eq:ghg-profile. Khi đó bề mặt ấm hơn nhiệt độ phát xạ đúng bằng mức giảm nhiệt độ trên độ cao phát xạ:
$$ T_\mathrm{s} = T_\mathrm{e} + \Gamma z_\mathrm{e} . $$ {#eq:ghg-emission-height}
Với Trái Đất, $z_\mathrm{e} = (\qty{288}{K} - \qty{255.4}{K})/\qty{6.5}{K/km} = \qty{5.02}{km}$. Trung bình, hồng ngoại của Trái Đất rời đi từ độ cao khoảng $\qty{5}{km}$, nơi không khí chuẩn có nhiệt độ gần $\qty{255}{K}$.

@eq:ghg-emission-height là bức tranh thứ hai về hiệu ứng nhà kính. Các chất khí quyết định độ cao $z_\mathrm{e}$, còn việc nhiệt độ giảm theo độ cao biến độ cao đó thành một bề mặt ấm. Cần cả hai. Một lớp không khí hấp thụ hồng ngoại nhưng có cùng nhiệt độ ở mọi độ cao sẽ phát ra $\sigma T_\mathrm{s}^4$ từ bất kì độ cao nào. Khi đó bề mặt sẽ ở $T_\mathrm{e}$ (@exr:ghg-dry-lapse).

::: figure fig:ghg-emission-height {fig=b2-03-emission-height width=0.85 interactive=ghg-emission-height}
Nhiệt độ của không khí theo độ cao, theo @eq:ghg-profile với $\Gamma = \qty{6.5}{K/km}$. Đường liền là đường nhiệt độ hôm nay, gặp $T_\mathrm{e} = \qty{255.4}{K}$ ở độ cao phát xạ $z_\mathrm{e}$. Thêm cacbon điôxit nâng độ cao phát xạ lên một đoạn $\Delta z$, vào lớp không khí lạnh hơn $\Gamma\Delta z$. Đường đứt nét là đường nhiệt độ sau khi bề mặt và không khí đã ấm lên $\Gamma\Delta z$, đưa độ cao phát xạ mới trở về $T_\mathrm{e}$. Độ nâng được vẽ lớn gấp mười lần $\qty{151}{m}$ của một lần nhân đôi. Trong hình động, một thanh trượt thêm cacbon điôxit, và thanh thứ hai cho hành tinh ấm lên.
:::

## Thêm khí, phát xạ cao hơn

Thêm cacbon điôxit. Ở mỗi độ cao, phía trên giờ có nhiều khí hơn, nên độ cao mà từ đó phôtôn thoát ra được nâng lên. Giả sử nó nâng lên một đoạn $\Delta z$. Độ cao phát xạ mới nằm trong lớp không khí lạnh hơn $\Gamma\Delta z$, và không khí lạnh hơn thì phát ra ít hơn.

::: derivation der:ghg-lift (Cú đẩy của một độ cao phát xạ cao hơn)
Trước thay đổi, hành tinh phát ra $\sigma T_\mathrm{e}^4$, bằng ánh nắng được hấp thụ $F$. Ngay sau thay đổi, bề mặt và không khí chưa kịp ấm lên. Hồng ngoại giờ rời đi từ không khí ở $T_\mathrm{e} - \Gamma\Delta z$, nên hành tinh phát ra $\sigma(T_\mathrm{e} - \Gamma\Delta z)^4$. Với một thay đổi nhỏ, độ dốc của $\sigma T^4$ là $4\sigma T^3$ (@eq:ebl-lambda), nên
$$ \sigma(T_\mathrm{e} - \Gamma\Delta z)^4 \approx \sigma T_\mathrm{e}^4 - 4\sigma T_\mathrm{e}^3\,\Gamma\Delta z . $$
Ánh nắng được hấp thụ không đổi. Hành tinh nhận vào nhiều hơn phần phát ra, một lượng
$$ \Delta F = 4\sigma T_\mathrm{e}^3\,\Gamma\,\Delta z . $$ {#eq:ghg-lift}
Hành tinh nóng lên cho tới khi phần phát ra trở lại bằng $F$. Nếu đường nhiệt độ giữ độ dốc $\Gamma$, toàn bộ không khí phải ấm lên $\Gamma\Delta z$, để độ cao phát xạ mới lại có nhiệt độ $T_\mathrm{e}$.
:::

Với $4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$, một độ nâng $\qty{151}{m}$ làm phần phát ra giảm $\qty{3.78}{W/(m^2 K)} \times \qty{6.5}{K/km} \times \qty{0.151}{km} = \qty{3.7}{W/m^2}$. Đó chính là mức giảm của một lần nhân đôi trong câu hỏi ở phần Dự đoán. Độ cao phát xạ trung bình chỉ cần nâng lên $\qty{151}{m}$ trên $\qty{5}{km}$ là đủ. Vì thế một chất khí dù đã đen ở tâm dải vẫn có tác dụng.

## Cưỡng bức bức xạ

Mức giảm của phần phát ra là cú đẩy làm hành tinh nóng lên. Khoa học khí hậu đặt cho nó một tên gọi cẩn thận, và định nghĩa của nó chỉ rõ những gì được giữ nguyên trong khi đo.

::: definition def:ghg-radiative-forcing (Cưỡng bức bức xạ)
**Cưỡng bức bức xạ** $\Delta F$ của một thay đổi, chẳng hạn thêm cacbon điôxit, là độ thay đổi mà nó gây ra cho dòng năng lượng ròng đi vào. Dòng ròng là ánh nắng cộng hồng ngoại, phần đi xuống trừ phần đi lên. Nó được tính trước khi bề mặt nóng lên để đáp lại. Một cưỡng bức dương làm hành tinh nóng lên. Đơn vị của nó là $\mathrm{W/m^2}$.
:::

Báo cáo năm 2001 của IPCC nói rõ điều này. Báo cáo tính dòng ròng ở đỉnh tầng đối lưu, nơi kết thúc lớp không khí dưới. Nó để tầng bình lưu ổn định ở nhiệt độ mới trước. Bề mặt và lớp không khí dưới giữ nguyên nhiệt độ và trạng thái của chúng [@ramaswamy2001, p. 353]. Theo quy ước này, báo cáo cho $\qty{3.7}{W/m^2}$ với một lần nhân đôi cacbon điôxit [@ramaswamy2001, p. 357].

Báo cáo năm 2021 của IPCC dùng *cưỡng bức bức xạ hiệu dụng* (ERF). Nó tính dòng ròng ở đỉnh khí quyển sau khi không khí, mây và đất đã điều chỉnh theo thay đổi. Nó vẫn không tính phần đáp lại sự nóng lên của bề mặt [@forster2021, p. 941]. Những điều chỉnh nhanh này mất từ vài giờ đến vài tháng. Với một lần nhân đôi cacbon điôxit, báo cáo cho $\qty{3.75}{W/m^2}$ theo quy ước cũ, và cộng thêm $\qty{0.18}{W/m^2}$ cho các điều chỉnh của lớp không khí dưới. ERF là $\qty{3.93}{W/m^2}$, với khoảng từ 3,46 đến 4,40 [@forster2021, p. 945]. Sách này dùng $\qty{3.7}{W/m^2}$ khi áp dụng công thức năm 2001, và $\qty{3.93}{W/m^2}$ khi dùng cùng các phản hồi của năm 2021.

Cả hai con số đều không chứa các phản hồi. Một cưỡng bức là cú đẩy đo khi bề mặt được giữ ở nhiệt độ cũ. Phần đáp lại của hành tinh khi nó nóng lên, với nhiều hơi nước hơn và ít băng hơn, sẽ được bàn ở Mục 5.

## Vì sao lại là hàm lôgarit

Báo cáo năm 2001 của IPCC cho một công thức đơn giản tính cưỡng bức của cacbon điôxit [@ramaswamy2001, p. 358]:
$$ \Delta F = \qty{5.35}{W/m^2} \times \ln\frac{C}{C_0} . $$ {#eq:ghg-forcing-log}
Ở đây $C$ là lượng cacbon điôxit trong không khí khô và $C_0 = \qty{278}{µmol/mol}$ là giá trị của nó năm 1750 [@ramaswamy2001, p. 358]. Báo cáo dựa hằng số này trên các tính toán truyền bức xạ qua không khí của cả địa cầu do Myhre và các cộng sự thực hiện năm 1998. Với một lần nhân đôi, $\Delta F = \qty{5.35}{W/m^2} \times \ln 2 = \qty{3.71}{W/m^2}$.

Hàm lôgarit biến một tích thành một tổng (math3:S18). Mỗi lần nhân đôi $C$ thêm đúng $\qty{3.71}{W/m^2}$, dù trước đó $C$ bằng bao nhiêu, vì $\ln(2C/C_0) - \ln(C/C_0) = \ln 2$. Đây là câu trả lời cho câu hỏi ở phần Dự đoán. Theo @eq:ghg-forcing-log, lần nhân đôi thứ hai, lên bốn lần $C_0$, thêm $\qty{3.7}{W/m^2}$ nữa, đúng bằng lần thứ nhất. @fig:ghg-forcing-log so sánh hàm lôgarit với một đường thẳng trùng với nó ở một lần nhân đôi. Theo đường thẳng, lần nhân đôi thứ hai sẽ có tác dụng gấp đôi lần thứ nhất.

::: figure fig:ghg-forcing-log {fig=b2-03-forcing-log width=0.85 interactive=ghg-forcing}
Cưỡng bức của cacbon điôxit theo lượng của nó, từ $\qty{180}{µmol/mol}$ đến $\qty{1120}{µmol/mol}$. Đường cong liền là @eq:ghg-forcing-log với $C_0 = \qty{278}{µmol/mol}$. Đường đứt nét là một đường thẳng đi qua cùng giá trị cưỡng bức ở một lần nhân đôi, $\qty{556}{µmol/mol}$. Các chấm đánh dấu năm 1750, các trung bình năm 1959 và năm 2024 ở Mauna Loa, cùng một và hai lần nhân đôi. Trong hình động, một thanh trượt đặt lượng khí, và thanh thứ hai đặt tham số phản hồi khí hậu của Mục 5 để cho thấy độ nóng lên.
:::

Vì sao dải lại hành xử như vậy? Giả sử hệ số suy giảm khối của @eq:ghg-beam đạt đỉnh ở tâm $\tilde\nu_0$ của dải và giảm dần ở hai bên. Với dải $\qty{15}{µm}$ của cacbon điôxit, một mô hình đơn giản cho rất nhiều vạch của nó là một hàm mũ [@pierrehumbert2011]:
$$ \kappa(\tilde\nu) = \kappa_0\, e^{-|\tilde\nu - \tilde\nu_0|/\ell} , $$
trong đó $\ell$ là độ rộng mà trên đó $\kappa$ chỉ còn $1/e$ giá trị trước đó.

::: derivation der:ghg-wings (Mỗi lần nhân đôi làm dải rộng thêm cùng một lượng)
Gọi một số sóng là đen nếu cột khí phía trên độ cao phát xạ hấp thụ mạnh nó, tức $\kappa\Sigma > 1$ trong @eq:ghg-beam. Với mô hình trên, điều này đúng ở những chỗ
$$ \kappa_0\Sigma\, e^{-|\tilde\nu - \tilde\nu_0|/\ell} > 1 , \qquad\text{so}\qquad |\tilde\nu - \tilde\nu_0| < \ell \ln(\kappa_0\Sigma) . $$
Phần đen của dải chạy từ $\tilde\nu_0 - \ell\ln(\kappa_0\Sigma)$ đến $\tilde\nu_0 + \ell\ln(\kappa_0\Sigma)$, nên độ rộng của nó là
$$ w = 2\ell\ln(\kappa_0\Sigma) . $$ {#eq:ghg-black-width}
Nhân đôi lượng khí, $\Sigma \to 2\Sigma$. Khi đó $\ln(2\kappa_0\Sigma) = \ln(\kappa_0\Sigma) + \ln 2$, và độ rộng tăng thêm $2\ell\ln 2$, dù $\Sigma$ trước đó bằng bao nhiêu. Bên trong phần đen, hồng ngoại rời đi từ lớp không khí lạnh phía trên. Ngay bên ngoài nó, hồng ngoại vẫn rời đi từ lớp không khí ấm phía dưới. Mỗi lần nhân đôi chuyển một dải hẹp rộng $2\ell\ln 2$ từ phát xạ ấm sang phát xạ lạnh. Vì thế mỗi lần nhân đôi làm phần phát ra giảm cùng một lượng, và cưỡng bức là một hàm lôgarit của $\Sigma$.
:::

@fig:ghg-wings cho thấy điều này. Tâm dải đen ở cả hai lượng khí và không thay đổi. Toàn bộ thay đổi nằm ở hai mép, tức ở hai cánh của dải. Pierrehumbert chỉ ra rằng chính sự rộng ra ở hai cánh là nguồn gốc của hàm lôgarit [@pierrehumbert2011].

::: figure fig:ghg-wings {fig=b2-03-wings width=1}
Bên trái: mô hình $\kappa\Sigma$ của dải cacbon điôxit theo số sóng, trên thang lôgarit. Nó được vẽ cho một lượng khí và cho lượng gấp đôi. Đường $\kappa\Sigma = 1$ cắt mỗi đường cong ở hai mép của phần đen. Bên phải: hồng ngoại rời đi, trong cùng mô hình đó. Bên trong phần đen, nó đến từ không khí ở $\qty{216.65}{K}$, bên ngoài thì đến từ mặt đất ở $\qty{288}{K}$. Nhân đôi lượng khí làm phần lạnh rộng thêm $2\ell\ln 2$, phần được tô, và để tâm dải như cũ. Độ rộng $\ell = \qty{10}{cm^-1}$ là một giá trị mô hình.
:::

Mức giảm lớn bao nhiêu? Lấy $\ell = \qty{10}{cm^-1}$, một giá trị mô hình, nên mỗi lần nhân đôi làm phần lạnh rộng thêm $2\ell\ln 2 = \qty{13.86}{cm^-1}$. Trên @fig:ghg-wings, hai mép nằm gần $\qty{598}{cm^-1}$ và $\qty{736}{cm^-1}$. Xét một dải hẹp ở mép dưới, rời đi từ mặt đất ở $\qty{288}{K}$. Theo định luật Planck (Q1, @law:bbr-planck), nó phát ra nhiều hơn $\qty{0.271}{W/m^2}$ cho mỗi $\mathrm{cm^{-1}}$ so với một dải hẹp rời đi từ không khí ở $\qty{216.65}{K}$. Ở mép trên, chênh lệch này là $\qty{0.274}{W/m^2}$, nên ta lấy giá trị trung bình $\qty{0.273}{W/m^2}$. Mức giảm vào khoảng $\qty{13.86}{cm^-1} \times \qty{0.273}{W/(m^2 cm^-1)} = \qty{3.8}{W/m^2}$. Mô hình thô này cho kết quả gần với $\qty{3.7}{W/m^2}$ của phép tính đầy đủ.

Hàm lôgarit không phải là một định luật của tự nhiên. Trong mô hình, nó cần $\kappa$ giảm theo hàm mũ ở hai cánh. Một dải có hai cánh giảm chậm hơn sẽ rộng ra nhanh hơn, theo căn bậc hai (@exr:ghg-square-root). Với cacbon điôxit trên Trái Đất, hàm lôgarit khớp tốt với các tính toán trong khoảng mà chương này xét.

## Khớp đường cong Keeling

::: definition def:ghg-keeling-curve (Đường cong Keeling)
**Đường cong Keeling** là chuỗi số liệu về cacbon điôxit trong không khí khô đo ở Mauna Loa, Hawaii, mỗi tháng kể từ tháng 3 năm 1958. Nó mang tên Charles David Keeling, người đã khởi đầu chuỗi đo này.
:::

Cưỡng bức cần $C$, và đường cong Keeling của @fig:ghg-opening cho ta giá trị đó. Để tách xu hướng khỏi chu kì của nó, ta khớp 814 trung bình tháng từ tháng 3 năm 1958 đến tháng 12 năm 2025 bằng phương pháp bình phương tối thiểu (math3:C5) với
$$ C(t) = a + b\tau + c\tau^2 + \sum_{k=1}^{2}\left[A_k\cos(2\pi k t) + B_k\sin(2\pi k t)\right] , $$ {#eq:ghg-keeling-fit}
trong đó $t$ là thời điểm tính bằng năm và $\tau = t - 2000$. Ba số hạng đầu là một xu hướng trơn có thể uốn cong. Các hàm sin và côsin cho một chu kì lặp lại mỗi năm, kèm một hoạ âm bậc hai để hình dạng của nó có thể khác một hình sin thuần.

Phép khớp cho $a = \qty{369.52}{µmol/mol}$, $b = \qty{1.873}{µmol/mol}$ mỗi năm và $c = \qty{0.01345}{µmol/mol}$ mỗi năm bình phương. Chu kì có biên độ $\qty{2.83}{µmol/mol}$ và $\qty{0.80}{µmol/mol}$ ở hai hoạ âm. Nó cao nhất vào giữa tháng 5 và thấp nhất gần ngày 1 tháng 10, hai mức cách nhau $\qty{6.35}{µmol/mol}$. Độ lệch của 814 tháng có giá trị căn quân phương $\qty{0.81}{µmol/mol}$. Chúng trôi chậm trong vài năm, và độ lệch lớn nhất là $\qty{2.4}{µmol/mol}$. @fig:ghg-keeling-fit cho thấy đường khớp và các độ lệch.

::: figure fig:ghg-keeling-fit {fig=b2-03-keeling-fit width=1}
Trên: các trung bình tháng ở Mauna Loa, từ tháng 3 năm 1958 đến tháng 12 năm 2025, cùng đường khớp của @eq:ghg-keeling-fit và xu hướng trơn của nó [@noaagml2026]. Dưới: độ lệch của từng tháng, số liệu trừ đường khớp. Hãy để ý các độ lệch nằm trên hoặc dưới 0 trong nhiều năm liền: xu hướng thì trơn, còn sự tăng thật thì không. Độ bất định của một trung bình tháng bằng $\qty{0.12}{µmol/mol}$ hoặc nhỏ hơn ở những chỗ NOAA có cho, quá nhỏ để vẽ.
:::

Tốc độ tăng của xu hướng là độ dốc của nó, $\mathrm{d}C/\mathrm{d}t = b + 2c\tau$. Nó bằng $\qty{0.77}{µmol/mol}$ mỗi năm vào năm 1959 và $\qty{2.546}{µmol/mol}$ mỗi năm vào năm 2025. Tốc độ tăng đã gấp hơn ba lần. Xu hướng năm 2025 là $a + 25b + 625c = \qty{424.75}{µmol/mol}$. Theo @eq:ghg-forcing-log, cưỡng bức tăng với tốc độ
$$ \frac{\mathrm{d}\Delta F}{\mathrm{d}t} = \qty{5.35}{W/m^2} \times \frac{1}{C}\frac{\mathrm{d}C}{\mathrm{d}t} = \qty{5.35}{W/m^2} \times \frac{2.546}{424.75} = \qty{0.0321}{W/m^2} $$
mỗi năm, khoảng $\qty{0.32}{W/m^2}$ mỗi thập kỉ.

::: example ex:ghg-forcing-2024 (Cưỡng bức của cacbon điôxit năm 2024)
Trung bình năm 2024 ở Mauna Loa là $\qty{424.61}{µmol/mol}$ [@noaagml2026]. Tìm cưỡng bức kể từ năm 1750 theo @eq:ghg-forcing-log, và cho biết nó bằng bao nhiêu phần của một lần nhân đôi.

*Ước lượng.* Tỉ số vào khoảng 1,5, và $\ln 1{,}5 \approx 0{,}4$. Cưỡng bức vào khoảng $5 \times 0{,}4 = \qty{2}{W/m^2}$, nhỉnh hơn nửa lần nhân đôi một chút.

*Lời giải.* Tỉ số là $C/C_0 = 424{,}61/278 = 1{,}5274$, và $\ln 1{,}5274 = 0{,}4235$. Vậy
$$ \Delta F = \qty{5.35}{W/m^2} \times 0.4235 = \qty{2.27}{W/m^2} . $$
Tính theo phần của một lần nhân đôi, nó bằng $0{,}4235/\ln 2 = 0{,}611$.

*Kiểm tra.* Báo cáo năm 2001 cho $\qty{1.46}{W/m^2}$ ứng với $\qty{365}{µmol/mol}$ năm 1998 [@ramaswamy2001, p. 358]. Công thức cho $5{,}35 \times \ln(365/278) = \qty{1.46}{W/m^2}$, đúng như vậy. Cưỡng bức năm 2024 lớn hơn thế một nửa.
:::

## Không khí cũ hơn trong băng

Đường cong Keeling bắt đầu năm 1958. Muốn lùi xa hơn, ta cần không khí từ trước đó, và băng ở châu Nam Cực giữ lại nó. Tuyết rơi trên khối băng bị nén thành băng, và không khí giữa các hạt bị nhốt lại thành bọt. Không khí trong một bọt trẻ hơn lớp băng quanh nó, vì nó còn hoà trộn với không khí phía trên cho tới khi bọt khép kín.

Etheridge và các cộng sự đã đo không khí của ba lõi băng từ Law Dome, một vòm băng cao ven biển ở Đông Nam Cực [@etheridge1996]. Chuỗi số liệu của họ có 84 mẫu, với tuổi của không khí từ năm 1006 đến năm 1978 [@etheridge2001]. Trước năm 1800, 27 mẫu nằm trong khoảng từ $\qty{274.3}{µmol/mol}$ đến $\qty{283.9}{µmol/mol}$. Các mẫu gần năm 1750 nhất cho $\qty{276.9}{µmol/mol}$ năm 1747 và $\qty{277.2}{µmol/mol}$ năm 1749. Giá trị $C_0 = \qty{278}{µmol/mol}$ của @eq:ghg-forcing-log nằm trong khoảng này. Sau năm 1800 chuỗi số liệu đi lên, và các mẫu trẻ nhất gặp đường cong Keeling.

::: figure fig:ghg-ice-cores {fig=b2-03-ice-cores width=1}
Cacbon điôxit trong một nghìn năm. Các chấm là không khí của các lõi băng Law Dome, xếp theo tuổi của không khí [@etheridge2001]. Đường liền cho các trung bình năm ở Mauna Loa từ năm 1959 [@noaagml2026]. Các vạch trên các mẫu băng cho độ bất định $\qty{1.2}{µmol/mol}$ mà chuỗi số liệu đưa ra. Hãy để ý chuỗi số liệu nằm phẳng thế nào trong tám trăm năm trước khi đi lên.
:::

## Mêtan và các khí khác

Cacbon điôxit không phải là chất khí duy nhất tăng lên. Báo cáo năm 2001 cho lượng mêtan là $\qty{700}{nmol/mol}$ năm 1750 và $\qty{1745}{nmol/mol}$ năm 1998 [@ramaswamy2001, p. 358]. Công thức của báo cáo cho mêtan, với $M$ tính bằng $\mathrm{nmol/mol}$, là
$$ \Delta F = \qty{0.036}{W/m^2} \times \left(\sqrt{M} - \sqrt{M_0}\right) - (\text{overlap}) . $$ {#eq:ghg-methane}
Số hạng chồng lấn trừ đi phần dải của mêtan gần $\qty{7.7}{µm}$ mà một dải của đinitơ oxit đã phủ [@ramaswamy2001, p. 358]. Riêng phần căn cho $0{,}036 \times (41{,}773 - 26{,}458) = \qty{0.551}{W/m^2}$. Phần chồng lấn trừ đi $\qty{0.068}{W/m^2}$, còn lại $\qty{0.48}{W/m^2}$ như trong báo cáo.

Mêtan tuân theo căn bậc hai, không theo hàm lôgarit. Các dải của nó còn xa mới đen, nên khí thêm vào vẫn tìm được những số sóng chưa bị phủ. Điều này cũng làm mỗi phân tử thêm vào có tác dụng lớn hơn. Năm 1998, thêm một $\mathrm{nmol/mol}$ mêtan cho cưỡng bức gấp khoảng 29 lần thêm một $\mathrm{nmol/mol}$ cacbon điôxit (@exr:ghg-methane).

Báo cáo năm 2021 cộng tất cả các cưỡng bức từ năm 1750 đến năm 2019 dưới dạng cưỡng bức bức xạ hiệu dụng, vẽ trong @fig:ghg-forcings [@forster2021, p. 926]. Cacbon điôxit cho $\qty{2.16}{W/m^2}$, trong khoảng từ 1,90 đến 2,41. Mêtan cho $\qty{0.54}{W/m^2}$, đinitơ oxit $\qty{0.21}{W/m^2}$, và các khí chứa halogen do công nghiệp tạo ra $\qty{0.41}{W/m^2}$. Ôzôn thêm $\qty{0.47}{W/m^2}$. Các hạt nhỏ trong không khí, tức sol khí, đẩy theo chiều ngược lại. Chúng phản xạ ánh nắng và làm mây sáng hơn, tổng cộng khoảng $\qty{-1.06}{W/m^2}$. Tổng của mọi thay đổi do con người gây ra là $\qty{2.72}{W/m^2}$, trong khoảng từ 1,96 đến 3,48. Sol khí là phần kém chắc chắn nhất trong tổng này.

::: figure fig:ghg-forcings {fig=b2-03-forcings width=1}
Cưỡng bức bức xạ hiệu dụng của từng nguyên nhân từ năm 1750 đến năm 2019, theo số liệu của báo cáo năm 2021 [@forster2021; @smith2021]. Các đường mảnh chạy từ phân vị thứ 5 đến phân vị thứ 95. Hãy để ý thanh của sol khí có khoảng rộng nhất. Tổng các thay đổi do con người gần bằng riêng thanh của cacbon điôxit.
:::

Công thức năm 2001 ở trung bình năm 2019 tại Mauna Loa, $\qty{411.65}{µmol/mol}$ [@noaagml2026], cho $5{,}35 \times \ln(411{,}65/278) = \qty{2.10}{W/m^2}$. ERF năm 2021 lớn hơn một chút, $\qty{2.16}{W/m^2}$, giống như với một lần nhân đôi. Hai con số đo những thứ khác nhau, và cả hai đều là cưỡng bức chưa có phản hồi.

::: check chk:ghg-forcing
1. Tìm độ cao phát xạ của một hành tinh có $T_\mathrm{e} = \qty{255.4}{K}$, bề mặt ở $\qty{290}{K}$ và $\Gamma = \qty{6.5}{K/km}$.
2. Theo @eq:ghg-forcing-log, khi cacbon điôxit tăng từ $C_0$ lên $4C_0$ thì cưỡng bức bằng bao nhiêu?
3. Trong mô hình của @der:ghg-wings, khi lượng khí tăng gấp đôi thì phần nào của dải thay đổi, tâm hay hai cánh?
4. Cưỡng bức bức xạ được tính trước hay sau khi bề mặt nóng lên?
:::
