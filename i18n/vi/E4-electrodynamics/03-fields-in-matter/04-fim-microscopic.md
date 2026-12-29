---
title: Phân tử và trường định xứ
source: content/E4-electrodynamics/03-fields-in-matter/04-fim-microscopic.md
source_hash: "3c6fbc78"
translator: agent
reviewed_by: ""
---

Độ điện thẩm là một tính chất của vật liệu, nhưng nó bắt nguồn từ các phân tử của vật liệu. Mục này nối hai điều đó với nhau. Mục này định nghĩa độ phân cực hoá của một phân tử và tìm trường mà một phân tử cảm nhận bên trong một vật liệu đặc. Từ các phân tử, mục này tìm ra độ điện thẩm của một chất khí, của một chất lỏng gồm các phân tử không phân cực và của nước. Chất khí và chất lỏng không phân cực tuân theo quy tắc tới một phần nhỏ của một phần trăm. Nước thì không, và lí do cho ta biết một điều về nước.

## Độ phân cực hoá

Điện trường kéo các electron của một nguyên tử về một phía và hạt nhân của nó về phía kia, và nguyên tử có một mômen lưỡng cực. Với các trường yếu hơn nhiều so với trường bên trong nguyên tử, mômen tỉ lệ với trường. **Độ phân cực hoá** $\alpha$ của một nguyên tử hay một phân tử là tỉ số
$$ \mathbf{p} = \alpha\,\mathbf{E}_\text{loc} , $$ {#eq:fim-polarizability}
trong đó $\mathbf{E}_\text{loc}$ là trường tại phân tử, do mọi thứ tạo ra trừ chính phân tử ấy. Đơn vị của $\alpha$ là $\mathrm{C\,m^2/V}$, và $\alpha/4\pi\varepsilon_0$ là một thể tích. Chương 1 đã tìm ra rằng một quả cầu dẫn điện bán kính $a$ có $\alpha = 4\pi\varepsilon_0a^3$ (@eq:bnd-polarizability), còn nguyên tử hiđrô có $\alpha/4\pi\varepsilon_0 = 4{,}5\,a_0^3 = \qty{0.667e-30}{m^3}$. Một nguyên tử bị phân cực giống như một quả cầu kim loại có kích thước cỡ chính nó.

Trong chất khí, các phân tử ở xa nhau, trường của các phân tử khác nhỏ, và $\mathbf{E}_\text{loc}$ là trường ngoài $\mathbf{E}$. Với $n$ phân tử trong một đơn vị thể tích, $\mathbf{P} = n\alpha\mathbf{E}$, và
$$ \varepsilon_\mathrm{r} - 1 = \frac{n\alpha}{\varepsilon_0} \quad \text{(dilute gas)} . $$

## Trường định xứ

Trong chất lỏng hay chất rắn, các phân tử bên cạnh ở gần, và mỗi phân tử là một lưỡng cực. Trường tại một phân tử là trường vĩ mô $\mathbf{E}$ cộng với một hiệu chỉnh do các phân tử gần nó, và hiệu chỉnh này không nhỏ.

::: derivation der:fim-local-field (Trường định xứ của Lorentz)
Vẽ một mặt cầu quanh phân tử được chọn, lớn so với khoảng cách giữa các phân tử và nhỏ so với vật. Chia phần còn lại của vật liệu thành phần ở ngoài mặt cầu và các phân tử ở trong nó. Trường vĩ mô $\mathbf{E}$ tại phân tử là trường của toàn bộ vật bị phân cực, kể cả quả cầu với vectơ phân cực đều $\mathbf{P}$ của nó. Theo @eq:fim-sphere-in, riêng quả cầu ấy tạo ra $-\mathbf{P}/3\varepsilon_0$ tại tâm của nó. Vậy vật liệu ở ngoài mặt cầu tạo ra $\mathbf{E} + \mathbf{P}/3\varepsilon_0$ tại đó. Các phân tử bên trong mặt cầu, trừ phân tử được chọn, tạo ra tại tâm một tổng các trường lưỡng cực. Tổng này bằng không với mạng lập phương, và bằng không về trung bình với các phân tử đặt ngẫu nhiên (@exr:fim-cubic). Trường định xứ là
$$ \mathbf{E}_\text{loc} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0} . $$ {#eq:fim-local-field}
:::

Mặt cầu trong lập luận này chỉ được vẽ trong tưởng tượng, và vật liệu bên trong nó giữ nguyên sự phân cực. Nó không phải cái lỗ thật của @eq:fim-cavity, trong đó vật liệu quanh lỗ thay đổi sự phân cực của mình cho hợp với lỗ. Phân tử cảm nhận một trường lớn hơn trường trung bình. Phần thêm $\mathbf{P}/3\varepsilon_0$ đến từ vật liệu bên ngoài mặt cầu tưởng tượng. Điện tích liên kết của nó trên thành mặt cầu là âm ở phía trên phân tử và dương ở phía dưới, và cả hai đều đẩy phân tử theo chiều của trường (@fig:fim-local).

::: figure fig:fim-local {fig=e4-03-local width=1}
Một phân tử (màu nhấn) trong một vật liệu bị phân cực, với trường vĩ mô $\mathbf{E}$ hướng lên. (a) Mặt cầu tưởng tượng quanh phân tử, với điện tích liên kết trên thành của nó như vật liệu bên ngoài nhìn thấy. Điện tích này âm ở thành trên và dương ở thành dưới, nên trường của nó tại tâm, $\mathbf{P}/3\varepsilon_0$, hướng lên. (b) Các lưỡng cực bên trong mặt cầu trên một mạng lập phương: trường của chúng tại tâm triệt tiêu nhau.
:::

## Clausius và Mossotti

Với @eq:fim-local-field, vectơ phân cực của một vật liệu có $n$ phân tử trong một đơn vị thể tích là $\mathbf{P} = n\alpha(\mathbf{E} + \mathbf{P}/3\varepsilon_0)$. Giải ra $\mathbf{P}$, viết nó dưới dạng $\varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}$, và kết quả là **hệ thức Clausius-Mossotti**,
$$ \frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r} + 2} = \frac{n\alpha}{3\varepsilon_0} . $$ {#eq:fim-clausius-mossotti}
Mossotti tìm ra nó năm 1850 cho một mô hình gồm các quả cầu dẫn điện, còn Clausius tìm ra năm 1879 cho các phân tử. Ở tần số quang học, khi $\varepsilon_\mathrm{r}$ trở thành bình phương của chiết suất, cùng công thức ấy được gọi là hệ thức Lorentz-Lorenz. Với một chất khí loãng, $\varepsilon_\mathrm{r} + 2 \approx 3$ và hệ thức trở về $\varepsilon_\mathrm{r} - 1 = n\alpha/\varepsilon_0$.

Các nhà hoá học viết nó cho một mol. Nhân cả hai vế với thể tích mol $M/\rho$, vế trái trở thành độ phân cực mol $P_\mathrm{m} = (\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2) \times M/\rho$, còn vế phải trở thành $N_\mathrm{A}\alpha/3\varepsilon_0$, một tính chất của một phân tử. Khi đó chất khí và chất lỏng của cùng một loại phân tử phải có cùng $P_\mathrm{m}$, dù khối lượng riêng của chúng khác nhau hàng trăm lần.

::: example ex:fim-noble (Heli và argon từ độ điện thẩm của chúng)
Ở \qty{20}{°C} và áp suất một atmôtphe, heli có $\varepsilon_\mathrm{r} - 1 = 65{,}0 \times 10^{-6}$ và argon có $517{,}2 \times 10^{-6}$ [@maryott1953]. Tìm $\alpha/4\pi\varepsilon_0$ của mỗi nguyên tử, và so sánh với các giá trị của lí thuyết lượng tử và của các phép đo khác, \qty{0.2051e-30}{m^3} với heli và \qty{1.642e-30}{m^3} với argon [@schwerdtfeger2019].

*Ước lượng.* Hiđrô có \qty{0.67e-30}{m^3}. Heli giữ hai electron trên một quỹ đạo chặt hơn, nên chờ đợi giá trị nhỏ hơn. Argon có 18 electron, và các electron ngoài cùng của nó ở xa hơn, nên chờ đợi giá trị lớn hơn.

*Lời giải.* Số nguyên tử trong một đơn vị thể tích là $n = p/k_\mathrm{B}T = \qty{101325}{Pa}/(\qty{1.381e-23}{J/K} \times \qty{293.15}{K}) = \qty{2.503e25}{m^{-3}}$. @eq:fim-clausius-mossotti cho $\alpha/4\pi\varepsilon_0 = 3(\varepsilon_\mathrm{r} - 1)/[4\pi n(\varepsilon_\mathrm{r} + 2)]$. Với heli, giá trị này là \qty{0.2066e-30}{m^3}, và với argon là \qty{1.644e-30}{m^3}.

*Kiểm tra.* Heli cao hơn giá trị lí thuyết 0,7 %, trong khi $\varepsilon_\mathrm{r} - 1$ đo được chính xác tới khoảng 0,6 %. Argon khớp tới 0,1 %. Ở đây thừa số $\varepsilon_\mathrm{r} + 2$ thay cho 3 chỉ làm $\alpha$ thay đổi một phần $10^4$, nên trong chất khí trường định xứ không quan trọng.
:::

Chất lỏng là phép thử của trường định xứ. Các phân tử cacbon tetraclorua, $\mathrm{CCl_4}$, không có mômen lưỡng cực riêng. Trong hơi, độ phân cực mol của chúng là \qty{28.14}{cm^3/mol} [@maryott1953]. Chất lỏng ở \qty{20}{°C} có khối lượng riêng \qty{1.594}{g/cm^3} [@haynes2016] và khối lượng mol \qty{153.82}{g/mol}, nên thể tích mol của nó là \qty{96.50}{cm^3/mol}, và $n\alpha/3\varepsilon_0 = 28{,}14/96{,}50 = 0{,}2916$. Khi đó @eq:fim-clausius-mossotti cho $\varepsilon_\mathrm{r} = 2{,}235$. Giá trị đo được là 2,238 [@maryott1951]. Không có trường định xứ, $\varepsilon_\mathrm{r} - 1 = n\alpha/\varepsilon_0$ sẽ cho 1,875, sai xa (@fig:fim-clausius-mossotti). Trường định xứ làm sự phân cực của chất lỏng tăng thêm khoảng 40 %, và hệ thức cho kết quả đúng từ hơi tới chất lỏng, qua một thừa số khoảng 300 về khối lượng riêng tính từ hơi ở nhiệt độ sôi, \qty{77}{°C}, và một atmôtphe.

::: figure fig:fim-clausius-mossotti {fig=e4-03-clausius-mossotti width=1}
$\varepsilon_\mathrm{r} - 1$ theo $x = n\alpha/3\varepsilon_0$, cả hai theo thang logarit. Đường đứt nét là quy tắc không có trường định xứ, $\varepsilon_\mathrm{r} - 1 = 3x$. Đường liền là hệ thức Clausius-Mossotti, $\varepsilon_\mathrm{r} - 1 = 3x/(1 - x)$, đường này đi theo quy tắc kia khi $x$ nhỏ và vọt lên vô cùng tại $x = 1$. Các điểm là khí heli và khí argon ở \qty{20}{°C} và áp suất một atmôtphe, lấy từ độ điện thẩm đo được và độ phân cực hoá lí thuyết của chúng, và cacbon tetraclorua lỏng, với $x$ lấy từ hơi của nó. Nước lỏng, với $x = 4{,}1$, nằm ngoài $x = 1$, nơi hệ thức không có nghiệm.
:::

## Phân tử phân cực

Một phân tử có mômen lưỡng cực $p$ riêng góp thêm một phần thứ hai. Chương 2 đã tìm ra rằng một trường $E$ ở nhiệt độ $T$ làm nó quay về trung bình một lượng $\langle\cos\theta\rangle = pE/3k_\mathrm{B}T$ (@ex:mpl-torque). Mômen trung bình dọc theo trường là $p^2E/3k_\mathrm{B}T$, như thể phân tử có độ phân cực hoá
$$ \alpha_\text{eff} = \alpha + \frac{p^2}{3k_\mathrm{B}T} . $$ {#eq:fim-debye}
Đây là số hạng Debye [@debye1912b]. Đồ thị của $P_\mathrm{m}$ theo $1/T$ với một chất hơi là một đường thẳng, có độ dốc cho $p$ và tung độ gốc cho $\alpha$. Đường đo được với hơi nước cho $p = 1{,}85$ debye và tung độ gốc \qty{3.9}{cm^3/mol} [@maryott1953]. Ở \qty{100}{°C} và áp suất một atmôtphe, điều này dự đoán $\varepsilon_\mathrm{r} - 1 = 5{,}87 \times 10^{-3}$ với hơi nước, trong đó $5{,}47 \times 10^{-3}$ là do sự quay, đúng giá trị tìm được ở @exr:mpl-steam.

::: example ex:fim-water (Nước ở 25 °C từ các phân tử của nó)
Áp dụng @eq:fim-clausius-mossotti với @eq:fim-debye cho nước lỏng ở \qty{25}{°C}, với $p = \qty{6.17e-30}{C.m}$, tức 1,85 debye, tung độ gốc \qty{3.9}{cm^3/mol}, và thể tích mol \qty{18.07}{cm^3/mol}. Độ điện thẩm đo được là 78,30 [@malmberg1956].

*Ước lượng.* Phần do quay ở \qty{100}{°C} là \qty{56}{cm^3/mol}, và nó tăng theo $1/T$, nên ở \qty{25}{°C} nó gần \qty{70}{cm^3/mol}. Giá trị đó gấp bốn lần thể tích mol.

*Lời giải.* Phần do quay là $N_\mathrm{A}p^2/(9\varepsilon_0k_\mathrm{B}T) = \qty{69.9}{cm^3/mol}$, và tổng là \qty{73.8}{cm^3/mol}. Vậy $n\alpha_\text{eff}/3\varepsilon_0 = 73{,}81/18{,}07 = 4{,}085$. Vế trái của @eq:fim-clausius-mossotti không thể vượt quá 1 với bất kì $\varepsilon_\mathrm{r}$ dương nào, nên hệ thức không có nghiệm.

*Kiểm tra.* Khi $x$ tăng dần tới 1, $\varepsilon_\mathrm{r}$ tăng không giới hạn. Hệ thức nói rằng nước phải tự phân cực mà không cần trường nào, như một chất sắt điện. Nước không như vậy, nên trường định xứ của Lorentz phải sai đối với nước.
:::

Chỗ sai nằm ở mặt cầu của @der:fim-local-field. Nó giả thiết rằng các phân tử bên cạnh giữ nguyên sự phân cực khi phân tử được chọn quay. Trong một chất lỏng phân cực thì không như vậy. Trường riêng của một phân tử làm các phân tử bên cạnh quay theo, và trường đáp lại của chúng, tức trường phản ứng, quay cùng với phân tử và không tạo mômen lực nào lên nó. Năm 1936, Onsager đã bỏ phần đó ra khỏi trường định xứ [@onsager1936]. Với $p = \qty{6.17e-30}{C.m}$ và giá trị quang học $\varepsilon_\mathrm{r} = 1{,}333^2 = 1{,}78$ cho phần không quay, công thức của ông cho $\varepsilon_\mathrm{r} = 29$ với nước ở \qty{25}{°C}, một con số hợp lí nhưng vẫn chưa bằng một nửa của 78. Phần còn lại đến từ các liên kết hiđrô. Mỗi phân tử giữ các phân tử bên cạnh trong một mạng lưới, và mạng lưới quay như một khối, nên mômen của các phân tử gần nhau hướng cùng chiều thường xuyên hơn so với khi ngẫu nhiên. Kirkwood viết điều này thành một thừa số $g$ nhân vào phần do quay [@kirkwood1939], và nước ở \qty{25}{°C} cần $g \approx 2{,}8$. Nước có độ điện thẩm lớn vì các phân tử của nó phân cực và được giữ với nhau thành hàng, chứ không phải vì chúng lớn.

## Độ điện thẩm của nước theo nhiệt độ

Bộ dữ liệu `malmberg-water` cho độ điện thẩm của nước từ 0 tới \qty{100}{°C}, đo tại Cục Tiêu chuẩn Quốc gia Hoa Kỳ với độ bất định 0,05 [@malmberg1956]. Nó giảm từ 87,7 ở điểm đông đặc xuống 55,7 ở điểm sôi. Nếu chỉ có phần do quay, nó sẽ giảm theo $1/T$, và phép khớp $\varepsilon_\mathrm{r} = a + b/T$ với các số đo cho $b = \qty{32700}{K}$ và $a = -31{,}6$, không có điểm nào lệch khỏi đường cong quá 0,47 (@fig:fim-water). Phép khớp trông tốt, nhưng hằng số lại âm. Phần không quay phải dương, khoảng 1,8, nên phần do quay giảm nhanh hơn $1/T$.

Tích $\varepsilon_\mathrm{r}T$ cho thấy điều đó. Một định luật thuần $1/T$ sẽ giữ tích này không đổi, nhưng nó giảm 13 % từ \qty{0.1}{°C} tới \qty{99}{°C}, nhiệt độ đo đầu tiên và cuối cùng. Khối lượng riêng giảm 4 % trong cùng khoảng ấy [@haynes2016]. Phần còn lại là do mạng lưới liên kết hiđrô, mạng này lỏng dần khi nước ấm lên, nên thừa số $g$ giảm. @exr:fim-water-fit đề nghị bạn tự khớp dữ liệu.

::: figure fig:fim-water {fig=e4-03-water width=1}
Độ điện thẩm tĩnh của nước từ 0 tới \qty{100}{°C} [@malmberg1956]. (a) Các điểm đo cách nhau \qty{5}{°C} và đường khớp $a + b/T$ với $a = -31{,}6$ và $b = \qty{32700}{K}$; độ lệch, nhiều nhất là 0,47, được vẽ phóng to mười lần ở bên dưới. (b) Tích $\varepsilon_\mathrm{r}T$, mà một phần do quay theo $1/T$ cùng một hằng số dương sẽ giữ gần như không đổi: nó giảm từ \qty{23960}{K} ở \qty{0.1}{°C} xuống \qty{20830}{K} ở \qty{99}{°C}, hai điểm đo đầu tiên và cuối cùng.
:::

Sự quay cần thời gian. Một phân tử nước cần khoảng mười picô giây để đi theo một trường, nên trên vài chục gigahéc phần do quay mờ dần và chỉ còn các electron và các hạt nhân đi theo trường. Ở tần số của ánh sáng, độ điện thẩm của nước là $1{,}333^2 = 1{,}78$, bình phương chiết suất của nó. Chương 6 theo dõi độ điện thẩm từ giá trị tĩnh tới giá trị quang học. Lò vi sóng, ở \qty{2.45}{GHz}, hoạt động dưới khoảng đó, nơi các phân tử vẫn theo kịp trường nhưng trễ sau nó một chút, và sự trễ này làm nóng nước.

::: check chk:fim-microscopic
1. Nitơ ở \qty{20}{°C} và áp suất một atmôtphe có $\varepsilon_\mathrm{r} - 1 = 548{,}0 \times 10^{-6}$. Tìm $\alpha/4\pi\varepsilon_0$ của một phân tử.
2. Argon lỏng có khối lượng riêng gấp 840 lần khí argon ở \qty{20}{°C} và áp suất một atmôtphe. Dùng @eq:fim-clausius-mossotti để tìm độ điện thẩm của nó.
3. Vì sao độ điện thẩm của một chất khí gồm các phân tử phân cực giảm khi khí ấm lên ở khối lượng riêng không đổi, còn độ điện thẩm của một chất khí gồm các phân tử không phân cực thì không?
:::
