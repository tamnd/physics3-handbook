---
title: "Thí nghiệm: màu của cà rốt"
source: content/Q1-modern-physics/13-schrodinger-equation/08-sch-carrot-lab.md
source_hash: "5466da63"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương này hỏi liệu một sóng trong một hộp dài bằng phân tử có cho biết màu của cà rốt hay không. Mục 6 đã trả lời là không, bằng các con số của Kuhn. Trong thí nghiệm này, bạn tự đo dải hấp thụ của β-caroten, trong dầu ngâm cà rốt bào, bằng máy quang phổ điện thoại của Chương 1. Sau đó bạn tìm cái hộp mà dải ấy đòi hỏi và so nó với phân tử.

## Độ hấp thụ

Ánh sáng bước sóng $\lambda$ chiếu vào một cốc dầu. Qua dầu sạch, máy ảnh ghi được độ sáng $I_0$, còn qua dầu có chất màu, độ sáng $I$. Độ hấp thụ là
$$
A = \log_{10}\frac{I_0}{I}.
$$ {#eq:sch-absorbance}
Độ hấp thụ bằng 1 cho một phần mười ánh sáng đi qua, bằng 2 cho một phần trăm. Mỗi lớp dầu mỏng lấy đi cùng một tỉ lệ của lượng ánh sáng tới được nó. Vì thế với dung dịch loãng, ánh sáng một bước sóng và không có tán xạ, $A$ tỉ lệ với lượng chất màu trên đường đi của ánh sáng. Đó là định luật Beer và Lambert. Số đo tham chiếu $I_0$ qua dầu sạch trong cùng cái cốc loại bỏ ảnh hưởng của dầu, của cốc và của nguồn sáng khỏi kết quả.

## Cần bao nhiêu cà rốt

Cà rốt sống chứa khoảng $\qty{8.3}{mg}$ β-caroten trong $\qty{100}{g}$ [@usda2019sr]. Bào $\qty{50}{g}$, tức nửa củ cà rốt cỡ vừa, vào $\qty{100}{mL}$ dầu. Phần cà rốt ấy chứa $\qty{4.1}{mg}$. Giả sử một nửa lượng đó tan vào dầu. Dung dịch $\qty{1}{g}$ β-caroten trong $\qty{100}{mL}$ có độ hấp thụ 2 592 qua bề dày $\qty{1}{cm}$ ở đỉnh [@britton2004]. Dầu của ta, với $\qty{2.1}{mg}$ trong $\qty{100}{mL}$, có $A = 5{,}4$ qua bề dày $\qty{1}{cm}$.

Qua một cái cốc rộng $\qty{6.5}{cm}$, con số ấy thành $A = 35$, và không chút ánh sáng lam nào lọt qua. Máy ảnh cho số đọc từ khoảng 255 xuống còn vài đơn vị, nên cần $A$ dưới khoảng 1,5. Khuấy một thìa cà phê, $\qty{5}{mL}$, dầu màu cam vào $\qty{250}{mL}$ dầu sạch là pha loãng nó 51 lần, còn $A \approx 0{,}7$. Nếu ít chất màu tan vào dầu hơn, dải sẽ yếu hơn, và thêm thìa thứ hai sẽ giúp. Thìa thứ hai cũng là phép thử định luật Beer và Lambert. Nó làm lượng chất màu gấp đôi nhưng cũng thêm dầu: $\qty{10}{mL}$ trong $\qty{260}{mL}$, so với $\qty{5}{mL}$ trong $\qty{255}{mL}$. Vì thế $A$ phải tăng $2 \times 255/260 = 1{,}96$ lần, ít hơn 2 một chút.

## Thí nghiệm

::: lab lab:sch-carrot-colour (Màu của cà rốt) {kind=home kit=phone}
*Mục tiêu.* Đo dải hấp thụ của chất màu cà rốt trong dầu. Tìm đỉnh của dải, kiểm tra định luật Beer và Lambert bằng thìa thứ hai, và tìm chiều dài của cái hộp mà đỉnh ấy đòi hỏi.

*Dụng cụ.* Máy quang phổ điện thoại của @lab:cri-phone-spectrometer cùng bảng chuẩn của nó. Nửa củ cà rốt, một cái nạo, một lọ thuỷ tinh có nắp và một bát nước nóng từ vòi. Một loại dầu ăn màu nhạt như dầu hướng dương, khoảng $\qty{400}{mL}$. Một tờ giấy lọc cà phê, một thìa cà phê và một cái cốc thuỷ tinh trong, thành thẳng, rộng khoảng $\qty{6.5}{cm}$. Một tờ giấy trắng và ánh sáng ban ngày từ cửa sổ, hoặc bóng đèn dây tóc của Chương 3.

*Lắp đặt.* @fig:sch-lab-setup cho thấy cách lắp đặt.

1. Bào $\qty{50}{g}$ cà rốt vào lọ và rót $\qty{100}{mL}$ dầu lên trên. Đậy nắp và đặt lọ vào bát nước nóng từ vòi trong 30 phút. Cứ 5 phút lắc một lần. Chất màu tan trong dầu, không tan trong nước.
2. Lọc dầu qua giấy lọc cà phê. Dầu chảy ra có màu cam đậm.
3. Đổ $\qty{250}{mL}$ dầu sạch vào cái cốc sạch. Đặt cốc giữa tờ giấy trắng được cửa sổ chiếu sáng và khe của máy quang phổ, sao cho khe nhìn thấy tờ giấy qua giữa cốc. Dán băng dính cố định điện thoại và cốc để không cái nào xê dịch.

::: figure fig:sch-lab-setup {fig=q1-13-lab-setup width=1}
Cách lắp đặt. Ánh sáng từ tờ giấy trắng đi qua giữa cốc, một quãng $\qty{6.5}{cm}$, vào khe. Hình nhỏ cho thấy lọ cà rốt bào trong dầu đặt trong bát nước nóng từ vòi.
:::

*Các bước.*

1. Trong ứng dụng camera, tắt đèn flash và chế độ dải tương phản động rộng (HDR). Khi cốc chứa dầu sạch và giấy được chiếu sáng, khoá lấy nét và độ phơi sáng như ở @lab:cri-phone-spectrometer, rồi giữ nguyên chúng cho cả bốn ảnh. Chụp một ảnh. Đây là hàng $I_0$. Hãy chụp bốn ảnh của các bước này trong vòng vài phút, vì ánh sáng ban ngày thay đổi.
2. Khuấy một thìa dầu màu cam vào cốc, chờ cho màu đều, rồi chụp ảnh thứ hai, hàng $I_1$.
3. Khuấy thêm thìa thứ hai và chụp ảnh thứ ba, hàng $I_2$.
4. Che khe lại và chụp một ảnh tối. Trừ hàng của ảnh tối khỏi ba hàng kia. Đọc ba độ sáng cách nhau $\qty{10}{nm}$ từ $\qty{410}{nm}$ đến $\qty{520}{nm}$ theo bảng chuẩn của Chương 1.

*Phân tích.*

1. Tính $A_1 = \log_{10}(I_0/I_1)$ và $A_2 = \log_{10}(I_0/I_2)$ ở mỗi bước sóng, @eq:sch-absorbance. Sai số đọc $\sigma$ đơn vị cho $\sigma_A = (\sigma/\ln 10)\sqrt{1/I_0^2 + 1/I^2}$.
2. Tìm đỉnh. Lấy số đọc lớn nhất của $A_1$ và hai giá trị bên cạnh, vẽ một parabol qua ba điểm ấy, và tìm đỉnh của nó. Độ bất định của đỉnh suy ra từ ba giá trị $\sigma_A$.
3. Tính $A_2/A_1$ ở mỗi bước sóng từ 420 đến $\qty{490}{nm}$, và giá trị trung bình cùng sai số chuẩn của nó.
4. Theo @eq:sch-dye với $N = 22$, tìm chiều dài hộp $L = \sqrt{\lambda_\mathrm{peak}h(N + 1)/(8m_\mathrm{e}c)}$. So nó với hộp của Kuhn cho β-caroten, $\qty{3.23}{nm}$ (@sec:sch-nature).

*Một bản ghi mẫu.* Các số đọc trong bảng là mô phỏng, không phải đo thật. Dải là một mô hình của dải β-caroten trong hexan, có các đỉnh ở $\qty{450}{nm}$ và $\qty{477}{nm}$ [@britton2004], dời về phía đỏ khoảng $\qty{4}{nm}$. Dải của các caroten dịch về phía đỏ trong những chất lỏng làm lệch ánh sáng mạnh hơn hexan, mà dầu là một chất như vậy. Mô hình có độ hấp thụ ở đỉnh 0,55 với một thìa, và ánh sáng của tờ giấy được vẽ theo độ nhạy của máy ảnh. Một sai số đọc 1 đơn vị được thêm vào một cách ngẫu nhiên. Hãy tự chụp ảnh và dùng số liệu của chính bạn.

| $\lambda$ (nm) | $I_0$ | $I_1$ | $I_2$ |
| --- | --- | --- | --- |
| 410 | 45 | 29 | 17 |
| 420 | 108 | 50 | 25 |
| 430 | 163 | 63 | 26 |
| 440 | 185 | 66 | 24 |
| 450 | 191 | 57 | 18 |
| 460 | 196 | 58 | 17 |
| 470 | 197 | 72 | 28 |
| 480 | 199 | 68 | 23 |
| 490 | 201 | 93 | 43 |
| 500 | 204 | 159 | 126 |
| 510 | 203 | 197 | 191 |
| 520 | 205 | 206 | 205 |

: Bản ghi mẫu mô phỏng: độ sáng tính bằng đơn vị đọc, sau khi đã trừ hàng tối, qua dầu sạch ($I_0$), với một thìa dầu cà rốt ($I_1$) và với hai thìa ($I_2$). {#tbl:sch-lab-record}

*Kết quả.* @fig:sch-lab-spectra vẽ ba hàng số đọc và độ hấp thụ. $A_1$ lớn nhất ở $\qty{460}{nm}$, bằng 0,529; ở $\qty{450}{nm}$ nó bằng 0,525 và ở $\qty{470}{nm}$ bằng 0,437. Mỗi giá trị có $\sigma_A$ cỡ 0,007. Parabol qua ba điểm ấy có đỉnh tại $\lambda_\mathrm{peak} = \qty{455.4(11)}{nm}$. Tỉ số $A_2/A_1$ nằm trong khoảng từ 1,90 đến 2,01 ở tám bước sóng, với giá trị trung bình $1{,}965 \pm 0{,}014$, trong đó 0,014 là sai số chuẩn. Kết quả này khớp với hệ số 1,96 mà định luật Beer và Lambert cho khi lượng chất màu gấp đôi trong $\qty{260}{mL}$ dầu. Nó thấp hơn 2 cỡ 2,4 lần sai số chuẩn. Cái hộp mà đỉnh đòi hỏi có $L = \qty{1.782(2)}{nm}$, bằng 55 phần trăm hộp của Kuhn dài $\qty{3.23}{nm}$. Hộp thế thất bại với cà rốt, như Mục 6 đã thấy.

::: figure fig:sch-lab-spectra {fig=q1-13-lab-spectra width=1}
Bản ghi mẫu mô phỏng, lấy từ một mô hình, không phải từ phép đo. (a) Độ sáng qua dầu sạch, và với một và hai thìa dầu cà rốt, @tbl:sch-lab-record. (b) Độ hấp thụ $A_1$ và $A_2$ tính theo @eq:sch-absorbance, kèm parabol qua ba điểm cao nhất của $A_1$ và đỉnh của nó tại $\qty{455.4}{nm}$.
:::

*Những điểm cần nghi ngờ.* Dải có hai đỉnh, gần $\qty{455}{nm}$ và $\qty{480}{nm}$, và các số đọc cách nhau $\qty{10}{nm}$ chỉ gợi ra đỉnh thứ hai qua chỗ trũng ở $\qty{470}{nm}$. Hai đỉnh cách nhau khoảng $\qty{0.15}{eV}$. Bước nhảy của electron có thể để lại chuỗi đang dao động, và dao động ấy có các bậc, như dao động tử của Mục 7. Một parabol qua ba điểm chỉ là hình dạng thô cho đỉnh của một dải như vậy, và nó có thể lệch khỏi đỉnh một hai nanômét. Bảng chuẩn của Chương 1 góp sai số nhỏ hơn thế. Với hai thìa, $I_2$ giảm xuống 17 đơn vị ở đỉnh, nơi một hàng tối sai có ảnh hưởng lớn nhất. Dầu từ cà rốt cũ thì nhạt hơn. Dầu đục làm tán xạ ánh sáng và cộng thêm vào $A$ ở mọi bước sóng, nên hãy lọc thật kĩ. Một ảnh chụp thông thường của điện thoại không lưu các con số tỉ lệ với ánh sáng. Đường cong tông màu của nó làm sáng các phần tối, gần như theo luỹ thừa $1/2{,}2$ của ánh sáng. Khi đó mọi giá trị $A$ đều nhỏ đi, với hệ số gần như nhau ở mọi bước sóng. Với bản ghi mẫu, một luỹ thừa $1/2{,}2$ đúng nghĩa cho $A_1 = 0{,}240$ tại $\qty{460}{nm}$ thay vì 0,529, và giữ nguyên đỉnh cũng như tỉ số $A_2/A_1$. Đường cong chuẩn sRGB, thẳng ở gần màu đen, dời đỉnh đi $\qty{0.04}{nm}$ nhưng nâng tỉ số trung bình từ 1,965 lên 2,008. Mức ấy lớn ngang với ảnh hưởng của sự pha loãng. Vì thế hãy dùng chế độ RAW hay chế độ tuyến tính nếu ứng dụng có.

*Bản ghi của bạn.* Lập các bảng như trên với số đọc của chính bạn. Tìm đỉnh, tỉ số $A_2/A_1$ và cái hộp của bạn. Thử với cà chua xay trong dầu. Lycopen, chất màu đỏ của cà chua, có 11 liên kết đôi liền nhau, như β-caroten. Trong β-caroten, hai liên kết trong số đó nằm ở các vòng hai đầu, và các vòng này xoắn ra khỏi mặt phẳng của chuỗi. Trong lycopen, cả 11 liên kết nằm trên một chuỗi hở. Hãy dự đoán dải của nó nằm về phía đỏ hay phía lam so với dải của cà rốt, rồi đo nó.

::: safety
Dùng nước nóng từ vòi, không dùng nước sôi từ ấm, và không đun dầu trên bếp. Dầu nóng làm bỏng da và có thể bắt lửa. Bào cà rốt chậm rãi, và dừng lại khi ngón tay còn cách xa lưỡi nạo. Dầu làm bẩn quần áo và làm mặt bàn trơn, nên hãy làm trên một cái khay và lau ngay chỗ dầu đổ. Không bao giờ nhìn Mặt Trời, dù qua hộp hay không qua hộp. Dầu vẫn dùng để nấu ăn được.
:::
:::

Bạn đã đo màu của cà rốt và thấy rằng một hộp chứa các electron tự do không giải thích được nó. Muốn khớp với dải đo được, hộp phải ngắn lại còn cỡ một nửa chuỗi. Thế năng gợn sóng của Kuhn ở Mục 6 sửa được điều này, còn hoá học lượng tử, trong C1, tính dải hấp thụ từ toàn bộ phân tử.
