---
title: "Thực hành: hiệu suất của việc bước lên bậc"
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/06-bdy-step-lab.md
source_hash: "5a691ee5"
translator: agent
reviewed_by: ""
---

Bài thực hành của chương này đo hiệu suất của chính các cơ của bạn. Bạn bước lên một bậc cầu thang rồi bước xuống trong ba phút, và công nâng cơ thể của bạn dễ tìm. Năng lượng đã dùng thì khó tìm hơn. Ở nhà không có mặt nạ đo oxi của @sec:bdy-heart-and-breath, nên chúng ta dùng nhịp tim thay cho nó, được hiệu chuẩn bằng hai hoạt động có giá trị MET đã biết.

::: lab lab:bdy-step-test (Hiệu suất của việc bước lên bậc, đo bằng nhịp tim) {kind=home kit=phone}
*Mục tiêu.* Tìm công suất cơ học của việc bước lên bậc, công suất chuyển hoá trên mức nghỉ, và hiệu suất thuần của các cơ.

*Dụng cụ.* Một bậc cầu thang hoặc một bục chắc chắn cao 20 đến $\qty{30}{cm}$, và một thước dây. Một cân sức khoẻ. Một chiếc điện thoại có một ứng dụng máy đếm nhịp và một ứng dụng đo nhịp tim đọc mạch bằng camera và đèn flash. Thay cho ứng dụng, có thể dùng một chiếc đồng hồ có kim giây để đếm mạch ở cổ tay. Một lối đi bằng phẳng dài ít nhất $\qty{100}{m}$, và một đồng hồ bấm giờ.

::: safety
Dùng một bậc không trượt và không lật, và đi giày có đế chắc. Giữ một tay vịn hoặc một bức tường trong tầm với. Dừng ngay nếu bạn thấy đau ngực, chóng mặt, hoặc khó thở nhiều hơn bạn nghĩ. Nếu bạn có bệnh tim hoặc bệnh phổi, hoặc một bác sĩ đã bảo bạn hạn chế gắng sức mạnh, đừng bước lên bậc: thay vào đó hãy làm theo bản ghi mẫu ở dưới. Phép thử là một mức gắng sức vừa phải đối với một người lớn khoẻ mạnh, không phải một phép thử thể lực hay sức khoẻ.
:::

*Cách làm.* @fig:bdy-lab-setup cho thấy cách bố trí. Cân bản thân với quần áo và giày của phép thử, và đo độ cao $h$ của bậc.

1. *Nghỉ.* Ngồi yên năm phút, rồi đo nhịp tim $f_\mathrm{rest}$ trong khi vẫn ngồi.
2. *Đi bộ.* Đi bộ nhanh trên lối đi bằng phẳng trong ba phút với $\qty{100}{m}$ mỗi phút, $\qty{6.0}{km/h}$. Đo nhịp tim $f_\mathrm{walk}$ ngay khi bạn dừng lại. Ngồi nghỉ cho đến khi nhịp tim của bạn trở về gần $f_\mathrm{rest}$.
3. *Bước lên bậc.* Đặt máy đếm nhịp ở 96 nhịp mỗi phút. Trong bốn nhịp, bước lên bằng một chân, lên bằng chân kia, xuống bằng chân thứ nhất, xuống bằng chân kia. Đó là 24 lần lên mỗi phút. Bước trong ba phút, 72 lần lên, rồi đứng yên và đo nhịp tim $f_\mathrm{step}$ ngay.
4. *Hồi phục.* Ngồi xuống và đo nhịp tim mỗi $\qty{30}{s}$ trong hai phút đầu, rồi mỗi phút cho tới hết phút thứ năm.

Để đo nhịp tim, giữ một đầu ngón tay trên camera và đèn flash trong $\qty{15}{s}$. Ánh sáng đi qua ngón tay trở lại tối đi ở mỗi nhịp, khi máu làm đầy các mạch máu nhỏ (@fig:bdy-lab-ppg). Hoặc đếm mạch ở cổ tay trong $\qty{15}{s}$ và nhân với 4.

::: figure fig:bdy-lab-setup {fig=b1-04-lab-setup width=0.8}
Bài thực hành bước lên bậc. Một người khối lượng $m$ bước lên một bậc cao $h = \qty{0.25}{m}$ rồi bước xuống, theo một máy đếm nhịp ở 96 nhịp mỗi phút. Bốn nhịp làm thành một lần lên, nên có 24 lần lên mỗi phút trong ba phút. Một chiếc điện thoại với một đầu ngón tay trên camera đọc nhịp tim sau khi bước.
:::

*Phân tích.* Mỗi lần lên nâng cơ thể thêm $h$, nên công của $N$ lần lên là $W = N m \const{g} h$, và công suất cơ học trong thời gian bước $t$ là $P_\mathrm{mech} = W/t$. Các bước xuống không thực hiện công lên bên ngoài; các cơ hãm cơ thể lại, và việc đó cũng tốn năng lượng.

Nhịp tim không phải là một công suất, nên chúng ta hiệu chuẩn nó. Lấy, như một mô hình, một đường thẳng giữa nhịp tim và công suất chuyển hoá, đi qua hai điểm có giá trị MET đã biết [@pacompendium2024]. Ngồi yên là 1,0 MET, và đi bộ nhanh trên đường bằng ở 5,6 đến $\qty{6.3}{km/h}$ là 4,8 MET. Với @eq:bdy-met, hai điểm là $P_\mathrm{rest} = 1{,}162 \times 1{,}0\, m\ \unit{W/kg}$ và $P_\mathrm{walk} = 1{,}162 \times 4{,}8\, m\ \unit{W/kg}$. Khi đó công suất chuyển hoá trên mức nghỉ trong lúc bước là
$$ P_\mathrm{net} = (P_\mathrm{walk} - P_\mathrm{rest}) \frac{f_\mathrm{step} - f_\mathrm{rest}}{f_\mathrm{walk} - f_\mathrm{rest}} , $$ {#eq:bdy-step-net}
và hiệu suất thuần của việc bước là $\eta_\mathrm{net} = P_\mathrm{mech}/P_\mathrm{net}$, theo @eq:bdy-efficiency với năng lượng dùng khi nghỉ đã được trừ đi.

Hai loại sai số đi vào $P_\mathrm{net}$. Mỗi nhịp tim có một sai số, khoảng 2 lần mỗi phút với một ứng dụng camera, đây là một giá trị mô hình; một mạch đếm trong $\qty{15}{s}$ có các bước 4 lần mỗi phút. Và các giá trị MET là trung bình trên nhiều người lớn [@herrmann2024]; lấy một sai số 10 phần trăm cho mỗi giá trị, như một giá trị mô hình. Các sai số độc lập với nhau, nên các độ lớn tương đối của chúng cộng theo bình phương.

*Bản ghi mẫu.* Bản ghi dưới đây là mô phỏng, không phải đo được. Nó là của một người mô hình $\qty{70}{kg}$ trên một bậc cao $h = \qty{0.25}{m}$, với các nhịp tim được làm tròn tới số nhịp nguyên mỗi phút. Hãy dùng nó để thử cách phân tích của bạn trước khi bạn lấy số liệu của chính mình.

| Giai đoạn | Nhịp tim (1/min) |
| --- | --- |
| nghỉ, ngồi | 68 |
| sau 3 phút đi bộ nhanh | 112 |
| sau 3 phút bước lên bậc | 124 |

Công. 72 lần lên thực hiện $W = 72 \times \qty{70}{kg} \times \const{g} \times \qty{0.25}{m} = \qty{12.36}{kJ}$ trong $\qty{180}{s}$, nên $P_\mathrm{mech} = \qty{68.7}{W}$.

Hiệu chuẩn. Với $\qty{70}{kg}$, $P_\mathrm{rest} = \qty{81.3}{W}$ và $P_\mathrm{walk} = \qty{390.4}{W}$. Hiệu, $\qty{309.1}{W}$, ứng với $112 - 68 = 44$ nhịp mỗi phút, hay $\qty{7.025}{W}$ cho mỗi nhịp mỗi phút. Việc bước làm nhịp tim tăng $124 - 68 = 56$, nên theo @eq:bdy-step-net
$$ P_\mathrm{net} = \qty{7.025}{W} \times 56 = \qty{393.4}{W} , $$
và toàn bộ công suất chuyển hoá là $\qty{81.3}{W} + \qty{393.4}{W} = \qty{474.7}{W}$, hay 5,8 MET.

Hiệu suất. $\eta_\mathrm{net} = \qty{68.7}{W}/\qty{393.4}{W} = 0{,}1746$.

Độ bất định. Dịch mỗi nhịp tim đi 2 lần mỗi phút và xem $P_\mathrm{net}$ thay đổi bao nhiêu. Nhịp sau khi bước làm nó thay đổi $2/56 = 3{,}57$ phần trăm và nhịp sau khi đi bộ làm nó thay đổi $2/44 = 4{,}55$ phần trăm. Nhịp khi nghỉ đi vào cả hai hiệu, và hai tác dụng của nó gần như triệt tiêu nhau: $2 \times (1/44 - 1/56) = 0{,}0097$, hay 0,97 phần trăm. Gộp lại chúng cho $\sqrt{3{,}57^2 + 4{,}55^2 + 0{,}97^2} = 5{,}9$ phần trăm. Các giá trị MET cho $0{,}1 \times \sqrt{81{,}3^2 + 390{,}4^2}\ \unit{W} = \qty{39.9}{W}$ trên hiệu $\qty{309.1}{W}$, hay 12,9 phần trăm. Tổng cộng, $\sqrt{5{,}9^2 + 12{,}9^2} = 14{,}2$ phần trăm, và $P_\mathrm{net} = \qty{393}{W} \pm \qty{56}{W}$. Một sai số $\qty{5}{mm}$ của $h$ cho 2 phần trăm trong công, nên sai số tương đối của hiệu suất là $\sqrt{14{,}2^2 + 2^2} = 14{,}3$ phần trăm, và $0{,}1746 \times 0{,}143 = 0{,}025$:
$$ \eta_\mathrm{net} = 0.17 \pm 0.03 . $$
Các giá trị MET, không phải các nhịp tim, tạo ra phần lớn sai số.

Hồi phục. @fig:bdy-lab-recovery cho thấy nhịp tim mô phỏng sau khi bước. Nó giảm từ 124 xuống 102 lần mỗi phút trong phút đầu tiên, một mức giảm 22 lần mỗi phút, rồi giảm chậm hơn, xuống 76 sau năm phút.

::: figure fig:bdy-lab-ppg {fig=b1-04-lab-ppg width=0.9}
Một tín hiệu ánh sáng mô phỏng của một đầu ngón tay trên camera của một chiếc điện thoại, trong $\qty{6}{s}$ khi nghỉ. Ánh sáng tối đi ở mỗi nhịp, khi máu làm đầy các mạch máu của ngón tay. Các chấm đánh dấu bảy nhịp; sáu khoảng giữa chúng kéo dài $\qty{5.29}{s}$, nên nhịp tim là $6 \times \qty{60}{s}/\qty{5.29}{s} = 68$ lần mỗi phút. Tín hiệu là mô phỏng, không phải đo được.
:::

::: figure fig:bdy-lab-recovery {fig=b1-04-lab-recovery width=0.8}
Một bản ghi mô phỏng của nhịp tim $f_\mathrm{H}$ trong bài thực hành bước lên bậc, theo thời gian $t$ sau lần lên cuối cùng, đọc mỗi $\qty{30}{s}$ trong hai phút đầu rồi mỗi phút. Nhịp tim giảm từ 124 xuống 102 lần mỗi phút trong phút đầu tiên và bằng 76 sau năm phút. Đường nét đứt là nhịp khi nghỉ 68 lần mỗi phút. Bản ghi là mô phỏng, không phải đo được.
:::

*Mô hình.* Hiệu suất thuần của bản ghi mẫu, $0{,}17 \pm 0{,}03$, thấp hơn hiệu suất gộp khoảng 0,24 của một người đạp xe ở $\qty{200}{W}$ (@sec:bdy-efficiency). Một phần lí do là các bước xuống: các cơ dùng năng lượng để hãm cơ thể, và năng lượng đó không thực hiện công lên bên ngoài. Một phần khác là sự hiệu chuẩn. Việc bước là 5,8 MET, trên mức đi bộ 4,8 MET, nên đường thẳng được dùng ra ngoài điểm trên của nó. Nhịp tim cũng tăng vì những lí do khác, như nhiệt, sự hồi hộp hay cà phê, nên hãy giữ những điều này như nhau trong ba giai đoạn.

*Câu hỏi.* Hiệu suất của bạn có nằm trong khoảng của bản ghi mẫu không? Lặp lại việc bước trên một bậc có độ cao khác: $P_\mathrm{mech}$ có thay đổi tỉ lệ với $h$ không, và $\eta_\mathrm{net}$ có thay đổi không? Nhịp tim của bạn giảm nhanh đến mức nào trong phút hồi phục đầu tiên, so với bản ghi mẫu?
:::

Bài thực hành cho hai số mà các bài tập dùng: với người mô hình $\qty{70}{kg}$, việc bước thực hiện $P_\mathrm{mech} = \qty{68.7}{W}$ công ở một công suất chuyển hoá $\qty{474.7}{W}$, và hiệu suất thuần là $0{,}17 \pm 0{,}03$. Tim là một dụng cụ đo công suất dùng được chỉ sau một phép hiệu chuẩn, và chỉ chính xác tới khoảng 15 phần trăm.
