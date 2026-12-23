---
title: Đồng hồ trong đá và xương
source: content/Q1-modern-physics/07-radioactivity/06-dcy-dating.md
source_hash: "50e72ff8"
translator: agent
reviewed_by: ""
---

Một mẩu xương trong hang, một dòng dung nham và một thiên thạch đều giữ một ít hạt nhân phóng xạ cùng các hạt nhân con mà chúng đã tạo ra. Mỗi vật bắt đầu chạy một chiếc đồng hồ từ lúc hình thành, và định luật phóng xạ của @sec:dcy-decay-law đọc được đồng hồ ấy. Phép **định tuổi bằng phóng xạ** này cần ba điều: chu kì bán rã đã biết, lượng hạt nhân mẹ còn lại, và cách xác định lượng ban đầu. Ba chiếc đồng hồ của mục này khác nhau ở điều thứ ba. Cuối mục là các đơn vị đo tác hại mà phân rã gây ra, cùng các liều trong đời sống hằng ngày.

## Cacbon 14

Tia vũ trụ tạo ra neutron ở tầng cao khí quyển, và neutron va vào nitơ 14 sẽ biến nó thành cacbon 14 cùng một proton. Ngày nay quá trình này tạo ra khoảng 1,64 nguyên tử cacbon 14 trên mỗi xentimét vuông bề mặt Trái Đất mỗi giây [@kovaltsov2012], tức tổng cộng khoảng 6 kg mỗi năm. Cacbon 14 mới sinh cháy thành cacbon đioxit rồi hoà trộn khắp khí quyển, đại dương và mọi sinh vật, @fig:dcy-c14-cycle. Sự tạo thành và sự phân rã cân bằng nhau, như trong cân bằng thế kỉ của @sec:dcy-chains. Vì vậy cacbon trong sinh vật sống có độ phóng xạ cố định, $A_0 = \qty{0.226}{Bq}$ cho mỗi gam cacbon [@mook1999].

::: figure fig:dcy-c14-cycle {fig=q1-07-c14-cycle width=0.9}
Sơ đồ phác hoạ chu trình của cacbon 14. Tia vũ trụ tạo ra nó ở tầng cao khí quyển, và sinh vật hấp thụ nó suốt khi còn sống. Sau khi sinh vật chết, không còn cacbon 14 mới đi vào, và độ phóng xạ của phần còn lại giảm theo chu kì bán rã 5700 năm.
:::

Khi thực vật hay động vật chết đi, nó không nhận thêm cacbon nữa, và cacbon 14 trong nó phân rã với chu kì bán rã $\qty{5700}{yr}$ [@kondev2021]. Khi đó định luật phóng xạ $A = A_0 e^{-\lambda t}$ cho thời gian kể từ lúc chết:

$$
t = \frac{t_{1/2}}{\ln 2}\,\ln\frac{A_0}{A}.
$$ {#eq:dcy-age}

Điểm xuất phát của đồng hồ này đã biết, vì mọi sinh vật sống đều có cùng độ phóng xạ trên mỗi gam cacbon. Willard Libby xây dựng phương pháp này vào khoảng năm 1950 và đo những tuổi đầu tiên trên gỗ lấy từ các lăng mộ Ai Cập đã biết niên đại. Phương pháp chỉ đúng nếu $A_0$ không đổi trong suốt khoảng thời gian ấy, và tiểu mục sau cho thấy thực ra nó đã thay đổi.

::: example ex:dcy-bone-age (Mẩu xương còn một phần tư cacbon 14)
Cacbon trong một mẩu xương có độ phóng xạ bằng 25 phần trăm độ phóng xạ của cacbon sống. Mẩu xương bao nhiêu tuổi?

Theo @eq:dcy-age với $A_0/A = 4$, $t = (\qty{5700}{yr}/0{,}693147) \times 1{,}386294 = \qty{11400}{yr}$. Đó là hai chu kì bán rã, đúng như phải thế khi chỉ còn một phần tư. Tiểu mục sau cho thấy vì sao phòng thí nghiệm sẽ báo cáo một con số khác.
:::

## Đường cong hiệu chuẩn

Libby dùng chu kì bán rã $\qty{5568}{yr}$, giá trị tốt nhất vào thời của ông. Các phòng thí nghiệm giữ giá trị này theo quy ước, và báo cáo *tuổi cacbon phóng xạ quy ước* tính bằng số năm trước năm 1950, kí hiệu BP [@stuiver1977]. Nhờ quy ước này, mọi tuổi đã công bố từ trước vẫn so sánh được với nhau. Tuổi lịch thực khác tuổi quy ước vì hai lí do. Chu kì bán rã 5568 năm ngắn hơn thực tế 2 phần trăm. Ngoài ra, tốc độ tạo ra cacbon 14 đã thay đổi theo từ trường của Trái Đất và hoạt động của Mặt Trời.

Đường cong hiệu chuẩn IntCal20 chuyển tuổi này sang tuổi kia [@reimer2020]. Vòng năm của cây đếm được từng năm một, và cacbon trong chúng cho tuổi cacbon phóng xạ của từng năm, ngược về tới khoảng 14 000 năm trước. Trầm tích hồ, lớp trầm tích trong hang động và san hô kéo dài đường cong về tới 55 000 năm. @fig:dcy-intcal biểu diễn đường cong này.

::: figure fig:dcy-intcal {fig=q1-07-intcal width=1}
Đường cong hiệu chuẩn cacbon phóng xạ IntCal20 [@reimer2020], bộ dữ liệu `intcal20`. (a) Tuổi cacbon phóng xạ theo tuổi lịch, cả hai đều tính trước năm 1950; đường nét đứt ứng với hai tuổi bằng nhau. (b) Hình phóng to, có dải rộng một độ lệch chuẩn, cùng mẩu xương của @ex:dcy-bone-calibrated.
:::

::: example ex:dcy-bone-calibrated (Tuổi lịch của mẩu xương)
Tìm tuổi cacbon phóng xạ quy ước của mẩu xương trong @ex:dcy-bone-age, và tuổi lịch của nó theo IntCal20.

Với chu kì bán rã Libby, thời gian sống trung bình là $5568/0{,}693147 = \qty{8033}{yr}$, và tuổi quy ước là $8033 \times \ln 4 = \qty{11136}{yr}$ BP. Theo IntCal20, tuổi cacbon phóng xạ này ứng với $\qty{13091}{yr}$ trước năm 1950, @fig:dcy-intcal (b). Mẩu xương già hơn khoảng 1700 năm so với tuổi tính đơn giản 11 400 năm.
:::

Sau 50 000 năm chỉ còn $2^{-50000/5700} = 0{,}23$ phần trăm cacbon 14. Một gam cacbon như thế chỉ cho một phân rã trong nửa giờ, và phông nền của máy đếm che lấp phân rã ấy. Đó là lí do phương pháp dừng lại ở khoảng 50 000 năm.

## Kali-argon

Đá cổ hơn cần một chiếc đồng hồ chạy lâu hơn. Kali 40 có chu kì bán rã $\qty{1.248e9}{yr}$ [@kondev2021], và khoảng một trong chín phân rã của nó là bắt electron để thành argon 40 (@exr:dcy-potassium-branches). Argon là chất khí. Khi dung nham còn nóng chảy, argon trong đó thoát ra ngoài, còn khi dung nham đông cứng, argon sinh ra sau đó bị giữ lại trong các tinh thể. Đồng hồ bắt đầu với lượng argon bằng không, và đó là lời giải cho câu hỏi về lượng ban đầu.

Gọi $N_{\mathrm{K}}$ là số hạt nhân kali 40 còn lại và $N_{\mathrm{Ar}}$ là số nguyên tử argon 40 sinh ra từ đó. Trong hằng số phóng xạ toàn phần $\lambda$, phần ứng với nhánh bắt electron thành argon là $\lambda_{\mathrm{e}}$. Kể từ lúc bắt đầu đã có $N_{\mathrm{K}}(e^{\lambda t} - 1)$ hạt nhân phân rã, và tỉ lệ $\lambda_{\mathrm{e}}/\lambda$ trong số đó đã thành argon. Vậy

$$
t = \frac{1}{\lambda}\,\ln\!\left(1 + \frac{\lambda}{\lambda_{\mathrm{e}}}\,\frac{N_{\mathrm{Ar}}}{N_{\mathrm{K}}}\right).
$$ {#eq:dcy-kar-age}

Năm 1977, các nhà địa chất thống nhất dùng $\lambda = \qty{5.543e-10}{yr^{-1}}$ và $\lambda_{\mathrm{e}} = \qty{0.581e-10}{yr^{-1}}$, với 0,01167 phần trăm kali là kali 40 [@steiger1977]. Các phép đo mới hơn lệch khỏi những giá trị này tới 1,5 phần trăm [@schaen2021]. Tuổi đo được chỉ đúng nếu từ lúc đông cứng, đá không mất đi và cũng không nhận thêm argon. Phòng thí nghiệm còn phải trừ đi argon của không khí, lượng này được suy ra từ argon 36 trong mẫu.

::: example ex:dcy-imnaha (Đá bazan của sông Columbia)
Một mẫu đá thuộc thành hệ bazan Imnaha ở Oregon chứa 1,003 phần trăm kali oxit theo khối lượng và $\qty{2.5298e-11}{mol/g}$ argon 40 sinh ra do phân rã [@mckee1981]. Mẫu đá bao nhiêu tuổi?

Tỉ lệ khối lượng của kali trong $\mathrm{K_2O}$ là $2 \times 39{,}098/94{,}196 = 0{,}8301$, nên đá chứa 0,8326 phần trăm kali. Trong mỗi gam, lượng đó là $0{,}008326/\qty{39.098}{g/mol} = \qty{2.1296e-4}{mol}$ kali, tức $\qty{2.4852e-8}{mol}$ kali 40. Tỉ số là $N_{\mathrm{Ar}}/N_{\mathrm{K}} = 1{,}0179 \times 10^{-3}$, và với $\lambda/\lambda_{\mathrm{e}} = 9{,}540$, @eq:dcy-kar-age cho $t = \ln(1{,}009711)/\qty{5.543e-10}{yr^{-1}} = \qty{1.744e7}{yr}$. Bài báo cho mẫu này tuổi $17{,}4 \pm 0{,}3$ triệu năm.
:::

## Tuổi của Trái Đất

Những chiếc đồng hồ lâu đời nhất dùng urani. Urani 238 phân rã qua chuỗi của nó ở @sec:dcy-chains để thành chì 206, còn urani 235 phân rã qua một chuỗi khác để thành chì 207. Chì 204 không do phân rã nào tạo ra, nên nó làm thang đo cố định cho hai đồng vị kia. Xét một vật thể hình thành cách đây thời gian $t$, với một ít chì và một ít urani. Nếu từ đó tới nay không có urani hay chì nào đi vào hoặc đi ra, thì

$$
\frac{^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb} - b_0}{^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb} - a_0} = \frac{1}{137.8}\,\frac{e^{\lambda_{235} t} - 1}{e^{\lambda_{238} t} - 1},
$$ {#eq:dcy-isochron}

trong đó $a_0$ và $b_0$ là các tỉ số lúc ban đầu, còn 137,8 là tỉ số urani 238 trên urani 235 ngày nay. Vế phải không phụ thuộc vào lượng urani mà vật thể nhận được. Các vật thể cùng tuổi và cùng thành phần chì ban đầu nằm trên một đường thẳng, gọi là *đường đẳng thời*, và hệ số góc của đường này cho biết tuổi.

Năm 1956, Clair Patterson đo chì của ba thiên thạch đá và hai thiên thạch sắt [@patterson1956]. Thiên thạch sắt gần như không chứa urani, nên chì của chúng gần với chì lúc ban đầu. Đường thẳng khớp với năm điểm, với trọng số bằng nhau, có hệ số góc $0{,}603 \pm 0{,}009$, @fig:dcy-isochron. Với các hằng số phóng xạ Patterson dùng, $\lambda_{238} = \qty{1.537e-10}{yr^{-1}}$ và $\lambda_{235} = \qty{9.72e-10}{yr^{-1}}$, @eq:dcy-isochron cho $t = (4{,}58 \pm 0{,}02) \times 10^{9}$ năm. Từ phép khớp của chính mình, Patterson đưa ra $(4{,}55 \pm 0{,}07) \times 10^{9}$ năm.

::: figure fig:dcy-isochron {fig=q1-07-isochron width=0.8}
Đường đẳng thời chì của các thiên thạch, theo Bảng 1 của @patterson1956, bộ dữ liệu `patterson1956`. Đường thẳng là đường khớp bình phương tối thiểu với năm thiên thạch. Vòng tròn rỗng là chì của trầm tích đáy đại dương, đại diện cho chì của Trái Đất; điểm này không được dùng trong phép khớp.
:::

Patterson cũng đo chì của trầm tích đáy đại dương, loại chì trộn lẫn từ những vùng rộng lớn của vỏ Trái Đất. Điểm của nó, 19,0 và 15,8, nằm trên đường của các thiên thạch trong phạm vi 0,6 phần trăm. Vậy Trái Đất và các thiên thạch cùng nằm trên một đường đẳng thời, đúng như ta chờ đợi nếu chúng cùng hình thành từ một đám mây có chung một thành phần chì.

## Liều bức xạ

Độ phóng xạ tính bằng becquerel đếm các phân rã, nhưng không cho biết chúng gây ra gì cho cơ thể. Tác hại phụ thuộc vào năng lượng mà các tia để lại trong mô. **Liều hấp thụ** $D$ là năng lượng được hấp thụ trên một đơn vị khối lượng mô. Đơn vị của nó là gray, $\qty{1}{Gy} = \qty{1}{J/kg}$ [@bipm2019].

Hạt alpha để lại năng lượng trên một vết ngắn và dày đặc, nên gây hại cho tế bào nhiều hơn tia gamma có cùng năng lượng. Liều tương đương $H = w_R D$ tính đến điều này bằng trọng số bức xạ $w_R$ cho mỗi loại tia. Trọng số này bằng 1 với tia gamma và hạt beta, và bằng 20 với hạt alpha [@icrp103]. Đơn vị của liều tương đương là sievert, Sv, cũng là jun trên kilôgam. Liều hiệu dụng còn gán cho mỗi cơ quan một trọng số theo mức rủi ro của nó rồi cộng tất cả lại, và các liều trong đời sống hằng ngày được tính theo liều hiệu dụng.

Trung bình mỗi người trên Trái Đất nhận $\qty{2.4}{mSv}$ mỗi năm từ các nguồn tự nhiên, tuỳ nơi từ khoảng 1 đến 13 mSv [@unscear2008]. Radon của @sec:dcy-chains và các hạt nhân con của nó trong phổi đóng góp $\qty{1.26}{mSv}$, khoảng một nửa. Đất đá quanh ta cho $\qty{0.48}{mSv}$, tia vũ trụ cho $\qty{0.39}{mSv}$, và thức ăn cho $\qty{0.29}{mSv}$. @fig:dcy-doses đặt các liều này bên cạnh một số liều trong y học.

::: figure fig:dcy-doses {fig=q1-07-doses width=1}
Các liều trong đời sống hằng ngày, trên trục lôgarit. Các nguồn tự nhiên là giá trị trung bình thế giới trong một năm [@unscear2008], còn các liều y học là liều hiệu dụng điển hình [@mettler2008]. Chuyến bay là một chuyến bay từ Paris tới Washington có đo liều thực tế [@bottollier2000], và giới hạn cho người lao động là giá trị trung bình hằng năm [@icrp103]. Thanh cuối cùng là liều hấp thụ cho toàn thân [@icrp118].
:::

::: example ex:dcy-body-potassium (Kali trong cơ thể bạn)
Kali chiếm khoảng 0,18 phần trăm khối lượng cơ thể người trưởng thành [@unscear2008], và 0,0117 phần trăm kali là kali 40 [@kondev2021]. Tìm độ phóng xạ của kali 40 trong cơ thể một người nặng $\qty{70}{kg}$.

Cơ thể chứa $0{,}0018 \times \qty{70}{kg} = \qty{126}{g}$ kali. Với khối lượng mol $\qty{39.098}{g/mol}$, lượng đó là $\qty{3.222}{mol}$, tức $1{,}940 \times 10^{24}$ nguyên tử, trong đó $2{,}270 \times 10^{20}$ nguyên tử là kali 40. Hằng số phóng xạ là $\lambda = 0{,}693147/(\qty{1.248e9}{yr} \times \qty{3.15576e7}{s/yr}) = \qty{1.760e-17}{s^{-1}}$. Độ phóng xạ là $A = \lambda N = \qty{4.0e3}{Bq}$. Mỗi giây có khoảng bốn nghìn hạt nhân phân rã trong cơ thể bạn, và chúng cho bạn $\qty{0.17}{mSv}$ mỗi năm [@unscear2008].
:::

Các liều trên @fig:dcy-doses trải rộng trên hơn năm bậc độ lớn. Liều vài gray nhận trong một lần có thể gây tử vong, trong khi phông nền của cả đời người cộng lại chỉ khoảng $\qty{0.2}{Sv}$, rải ra trong 80 năm. Khi liều được rải ra theo thời gian, cơ thể sửa chữa được phần lớn tổn thương. Liệu một liều nhỏ có làm tăng thêm chút ít nguy cơ ung thư hay không vẫn còn đang được đo đạc và tranh luận, và các giới hạn liều được đặt ra như thể điều đó là đúng [@icrp103].

::: check chk:dcy-dating
1. Vì sao phương pháp cacbon 14 cần đường cong hiệu chuẩn, và vì sao phương pháp dừng lại ở khoảng 50 000 năm?
2. Điều gì đặt số không cho đồng hồ kali-argon, và một mẫu đá đã mất một nửa lượng argon sẽ cho kết quả thế nào?
3. Vì sao các thiên thạch sắt cố định đầu dưới của đường đẳng thời Patterson?
:::
