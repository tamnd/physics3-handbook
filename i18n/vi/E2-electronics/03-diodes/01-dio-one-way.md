---
title: Chiếc van cho dòng điện
source: content/E2-electronics/03-diodes/01-dio-one-way.md
source_hash: "85305424"
translator: agent
reviewed_by: ""
---

Săm xe đạp có một cái van cho không khí đi vào và giữ không cho nó thoát ra. Bơm thì không khí đi vào; ngừng bơm thì van đóng lại. Điốt làm đúng như thế với điện tích. Nó cho dòng điện đi qua theo một chiều và chặn gần như hoàn toàn theo chiều kia. Mục này mô tả điốt như người kĩ sư gặp nó: một linh kiện có hai chân, một đường cong trên bảng thông số và vài con số. Sau đó mục đưa ra ba mô hình của điốt, từ thô đến sát, và chỉ ra mô hình nào trả lời câu hỏi nào.

## Hai chân và một chiều

::: figure fig:dio-valve {fig=e2-03-valve width=1}
(a) Điốt 1N4148, một điốt nhỏ vỏ thuỷ tinh dài khoảng $\qty{3.4}{mm}$, có vạch đen ở một đầu. Kí hiệu của nó là một tam giác chỉ từ anốt sang catốt, có một vạch ngang ở catốt, về phía vạch đen. (b) Điốt mắc nối tiếp với bóng đèn và bộ pin $\qty{4.5}{V}$. Mắc theo một chiều, tam giác hướng theo dòng điện, đèn sáng. Mắc theo chiều kia, không có dòng điện và đèn tắt.
:::

Điốt có hai chân. Một chân là *anốt*, chân kia là *catốt*, và một vạch in trên thân điốt đánh dấu catốt (@fig:dio-valve (a)). Kí hiệu là một tam giác chỉ theo chiều mà dòng điện được phép đi, với một vạch ngang ở đỉnh. Hãy mắc điốt nối tiếp với bóng đèn và bộ pin $\qty{4.5}{V}$ (@fig:dio-valve (b)). Khi anốt quay về phía cực dương, đèn sáng; khi đảo chiều điốt, đèn tắt. Ta nói điốt được *phân cực thuận* trong trường hợp đầu và *phân cực ngược* trong trường hợp sau.

::: definition def:dio-diode (Điốt)
**Điốt** là linh kiện có hai cực, anốt và catốt. Nó cho dòng điện lớn đi qua khi anốt dương hơn catốt vài phần mười vôn, và chỉ cho dòng rất nhỏ khi hiệu điện thế có dấu ngược lại. Dòng điện $I_\mathrm{D}$ của điốt được tính theo chiều từ anốt qua điốt đến catốt. Hiệu điện thế $V_\mathrm{D}$ của điốt là điện thế của anốt trừ điện thế của catốt.
:::

Các dấu trong định nghĩa rất quan trọng. Dòng điện thuận và điện áp thuận đều dương. Vì thế đường đặc trưng của điốt nằm trong góc phần tư thứ nhất khi điốt dẫn điện, và nằm trong góc phần tư thứ ba, sát trục, khi điốt chặn.

## Đường đặc trưng trên bảng thông số

::: figure fig:dio-curve {fig=e2-03-curve width=1}
Dòng điện thuận của 1N4148 theo hiệu điện thế trên nó ở $\qty{25}{°C}$, vẽ với hai thang. Các điểm được đọc từ các đường đặc trưng điển hình trong bảng thông số [@vishay2024diode], còn đường liền là định luật hàm mũ ở @sec:dio-shockley, khớp với các điểm đó. (a) Với thang đến $\qty{100}{mA}$, dòng điện có vẻ bắt đầu ở gần $\qty{0.65}{V}$ rồi vọt lên gần như thẳng đứng. (b) Cũng đường cong ấy với thang đến $\qty{1}{mA}$: giờ dòng điện có vẻ bắt đầu ở gần $\qty{0.45}{V}$. Chỗ gập dời đi khi đổi thang.
:::

Nhà sản xuất cho biết hoạt động của điốt trong bảng thông số. Với 1N4148, bảng thông số của Vishay cho các giới hạn và các đường đặc trưng điển hình ở $\qty{25}{°C}$ [@vishay2024diode]. Theo chiều thuận, hiệu điện thế không quá $\qty{1}{V}$ ở $\qty{10}{mA}$. Các đường điển hình cho khoảng $\qty{0.49}{V}$ ở $\qty{0.1}{mA}$, $\qty{0.62}{V}$ ở $\qty{1}{mA}$, $\qty{0.73}{V}$ ở $\qty{10}{mA}$ và $\qty{0.87}{V}$ ở $\qty{100}{mA}$. Theo chiều ngược, dòng điện không quá $\qty{25}{nA}$ ở $\qty{20}{V}$. Điện áp ngược có thể lên tới $\qty{75}{V}$; từ $\qty{100}{V}$ trở lên, điốt bị đánh thủng và dẫn điện theo chiều ngược. Dòng thuận liên tục phải dưới $\qty{300}{mA}$, và công suất trên điốt phải dưới $\qty{500}{mW}$.

Hãy dừng lại ở các con số này một chút. Mỗi lần dòng điện tăng mười lần, hiệu điện thế chỉ tăng thêm khoảng $\qty{0.12}{V}$. Từ $\qty{0.1}{mA}$ đến $\qty{100}{mA}$, dòng điện tăng một nghìn lần, còn hiệu điện thế chỉ tăng từ $\qty{0.49}{V}$ lên $\qty{0.87}{V}$. Theo chiều ngược, hiệu điện thế $\qty{20}{V}$ chỉ đẩy được một dòng nhỏ hơn một triệu lần so với dòng thuận ở dưới một vôn. Vậy tỉ số giữa dòng điện và hiệu điện thế, vốn cố định với một điện trở, ở đây thay đổi nhiều bậc độ lớn. Điốt không tuân theo định luật Ohm, và nó không có điện trở theo nghĩa của một cái điện trở.

Điốt bắt đầu dẫn điện từ hiệu điện thế nào? @fig:dio-curve vẽ đường đặc trưng thuận. Với thang đến $\qty{100}{mA}$ (a), dòng điện có vẻ bằng không cho đến khoảng $\qty{0.65}{V}$ rồi vọt lên. Với thang đến $\qty{1}{mA}$ (b), cũng đường ấy có vẻ bắt đầu ở gần $\qty{0.45}{V}$. Không chỗ gập nào là tính chất của điốt. Đường cong có vẻ ngoặt lên ở đâu là do thang vẽ. Đường cong gần với một hàm mũ, mà hàm mũ thì không có góc. Vì thế mục sau vẽ nó trên thang logarit.

## Ba mô hình

Không thể giải một mạch có điốt bằng định luật Ohm. Nhưng phần lớn các câu hỏi không cần cả đường đặc trưng, và một mô hình đơn giản của điốt thường cho đáp số sai chỉ vài phần trăm. Chương 1 cũng đã làm như thế với bóng đèn: trong khoảng cần quan tâm, một quy tắc đơn giản hơn có thể thay cho một linh kiện không tuân theo định luật Ohm. @fig:dio-models vẽ ba quy tắc cho điốt, quy tắc nào cũng vẽ chồng lên đường đặc trưng thật.

::: figure fig:dio-models {fig=e2-03-models width=1}
Ba mô hình của 1N4148, mỗi mô hình vẽ chồng lên đường đặc trưng của điốt ở @fig:dio-curve, vẽ nhạt. (a) Điốt lí tưởng: một công tắc đóng với dòng thuận, một công tắc mở với điện áp ngược. (b) Sụt áp cố định: không có dòng điện dưới $V_\mathrm{F} = \qty{0.7}{V}$, và dòng thuận bao nhiêu cũng ở $V_\mathrm{F}$. (c) Sụt áp kèm điện trở: một đường thẳng qua các điểm ở $\qty{1}{mA}$ và $\qty{10}{mA}$, có độ dốc $1/r$, với $r = \qty{12}{Ω}$. Nó cắt trục tại $V_0 = \qty{0.61}{V}$.
:::

*Điốt lí tưởng* là một công tắc (@fig:dio-models (a)). Với dòng thuận, nó là một đoạn dây dẫn, $V_\mathrm{D} = 0$. Với điện áp ngược, nó là mạch hở, $I_\mathrm{D} = 0$. Mô hình này tốt khi các hiệu điện thế khác trong mạch cỡ hàng chục vôn. Khi đó vài phần mười vôn trên điốt không đáng kể.

*Sụt áp cố định* giữ nguyên công tắc và thêm một hiệu điện thế (@fig:dio-models (b)). Khi điốt dẫn, hiệu điện thế trên nó là $V_\mathrm{F}$, điện áp thuận, khoảng $\qty{0.6}{V}$ đến $\qty{0.7}{V}$ với một điốt silic nhỏ. Khi hiệu điện thế lẽ ra nhỏ hơn $V_\mathrm{F}$, dòng điện bằng không. Đây là mô hình mà phần lớn kĩ sư dùng trước tiên, và nó đúng đến khoảng $\qty{0.1}{V}$ trong một khoảng dòng điện rộng.

*Sụt áp kèm điện trở* thay đường đặc trưng bằng một đường thẳng đi qua hai điểm của nó (@fig:dio-models (c)): $V_\mathrm{D} = V_0 + I_\mathrm{D}r$ với $I_\mathrm{D} > 0$. Qua các điểm ở $\qty{1}{mA}$ và $\qty{10}{mA}$, đường này có $r = (\qty{0.73}{V} - \qty{0.62}{V})/\qty{9}{mA} = \qty{12}{Ω}$ và $V_0 = \qty{0.61}{V}$. Giữa hai điểm đó, mô hình đúng đến vài milivôn. Ra ngoài khoảng ấy, nó nhanh chóng hỏng: ở $\qty{100}{mA}$ nó cho $\qty{1.8}{V}$ thay vì $\qty{0.87}{V}$. Vậy mỗi mô hình gắn với một khoảng dòng điện, và độ dốc $r$ không phải điện trở của điốt. Nó thuộc về hai điểm mà bạn đã chọn.

::: example ex:dio-load-line (Điốt nối nguồn 5 V qua điện trở 1 kΩ)
*Bài toán.* Một điốt 1N4148 mắc nối tiếp với điện trở $\qty{1.0}{kΩ}$ vào nguồn $\qty{5.0}{V}$, phân cực thuận. Tìm dòng điện theo từng mô hình trong ba mô hình, và theo đường đặc trưng của điốt. Rồi làm lại với nguồn $\qty{1.5}{V}$ và điện trở $\qty{100}{Ω}$.

*Lời giải.* Nguồn và điện trở cho đường tải ở @sec:ckt-parts-as-models, $V_\mathrm{D} = \qty{5.0}{V} - I_\mathrm{D} \times \qty{1.0}{kΩ}$. Điốt lí tưởng có $V_\mathrm{D} = 0$, nên $I_\mathrm{D} = \qty{5.0}{V}/\qty{1.0}{kΩ} = \qty{5.0}{mA}$. Sụt áp cố định $\qty{0.7}{V}$ cho $I_\mathrm{D} = \qty{4.3}{V}/\qty{1.0}{kΩ} = \qty{4.30}{mA}$. Sụt áp kèm điện trở cho $I_\mathrm{D} = (\qty{5.0}{V} - \qty{0.61}{V})/(\qty{1000}{Ω} + \qty{12}{Ω}) = \qty{4.34}{mA}$. Đường đặc trưng cắt đường tải tại $\qty{0.69}{V}$ và $\qty{4.31}{mA}$ (@fig:dio-load-line). Với $\qty{1.5}{V}$ và $\qty{100}{Ω}$, các bước như trên cho $\qty{15}{mA}$, $\qty{8.0}{mA}$, $\qty{7.9}{mA}$ và, theo đường đặc trưng, $\qty{7.8}{mA}$ ở $\qty{0.72}{V}$.

*Kiểm tra.* Với $\qty{5.0}{V}$, điốt lí tưởng cho kết quả cao hơn 16 %, còn hai mô hình kia lệch khỏi đường đặc trưng không quá 1 %. Với $\qty{1.5}{V}$, sụt áp bằng một nửa nguồn, và điốt lí tưởng cho kết quả cao gần gấp đôi. Sụt áp cố định vẫn lệch không quá 3 %, vì ở các dòng điện này đường đặc trưng đi qua gần $\qty{0.7}{V}$. Nguồn càng nhỏ thì sụt áp trên điốt càng quan trọng.
:::

::: figure fig:dio-load-line {fig=e2-03-load-line width=0.8}
Đường tải của nguồn $\qty{5.0}{V}$ với điện trở $\qty{1.0}{kΩ}$, và đường đặc trưng của 1N4148. Hai đường cắt nhau tại điểm làm việc, $\qty{0.69}{V}$ và $\qty{4.31}{mA}$. Đường thẳng đứng tại $V_\mathrm{D} = 0$ là điốt lí tưởng, cắt đường tải ở $\qty{5.0}{mA}$; đường thẳng đứng ở $\qty{0.7}{V}$ là sụt áp cố định.
:::

Ví dụ cho ta quy tắc chọn mô hình. Hãy so sánh sụt áp trên điốt với các hiệu điện thế khác trong mạch vòng chứa nó. Khi các hiệu điện thế ấy lớn hơn từ mười lần trở lên, điốt lí tưởng thường là đủ, còn sụt áp cố định đúng đến khoảng 1 %. Khi chúng chỉ lớn hơn vài lần, hãy dùng sụt áp cố định một cách thận trọng, hoặc dùng đường tải với đường đặc trưng thật.

## Bên trong điốt

Vì sao một mẩu silic chỉ cho dòng điện đi theo một chiều? Câu trả lời đầy đủ cần đến các vùng năng lượng của chất rắn, và C5 sẽ trình bày điều đó. Ở đây là bức tranh bằng lời, đủ để đọc phần còn lại của chương (@fig:dio-junction).

::: figure fig:dio-junction {fig=e2-03-junction width=1}
Lớp chuyển tiếp pn, không theo tỉ lệ. (a) Khi không có hiệu điện thế: phía p có các lỗ trống, vẽ bằng vòng tròn rỗng; phía n có các electron tự do, vẽ bằng chấm. Giữa hai phía là một vùng nghèo mỏng, không có hạt tải điện tự do. Ở đó, điện tích cố định của các nguyên tử tạp chất, âm ở phía p và dương ở phía n, tạo ra một điện trường. (b) Phân cực thuận: vùng nghèo mỏng hơn, hàng rào thế thấp hơn, và các hạt tải điện đi qua. (c) Phân cực ngược: vùng nghèo rộng hơn, hàng rào thế cao hơn, và hầu như không hạt tải điện nào đi qua.
:::

Silic tinh khiết có rất ít hạt tải điện tự do. Pha thêm một lượng phốtpho rất nhỏ, thường chưa tới một nguyên tử trong một triệu, thì mỗi nguyên tử phốtpho cho một electron tự do: silic trở thành *loại n*. Nếu pha bo thay cho phốtpho, mỗi nguyên tử bo lấy một electron của các nguyên tử bên cạnh. Nó để lại một chỗ thiếu electron, tức một lỗ trống, chuyển động như một điện tích dương, như ở E1: silic trở thành *loại p*. Điốt là một tinh thể silic, loại p ở một đầu và loại n ở đầu kia. Chỗ hai loại gặp nhau là *lớp chuyển tiếp pn*.

Tại lớp chuyển tiếp, electron từ phía n khuếch tán sang phía p và lấp các lỗ trống ở đó, còn lỗ trống khuếch tán theo chiều ngược lại. Kết quả là một lớp mỏng, dày chưa tới một micrômét, không có hạt tải điện tự do, gọi là *vùng nghèo*. Điện tích cố định của các nguyên tử tạp chất ở lại trong lớp này: âm ở phía p, dương ở phía n. Điện trường của chúng đẩy electron về phía n và lỗ trống về phía p. Ở trạng thái cân bằng, điện trường chặn được sự khuếch tán, và hạt tải điện cần năng lượng khoảng $\qty{0.7}{eV}$ để vượt qua hàng rào thế giữa hai phía lớp chuyển tiếp.

Điện áp thuận hạ thấp hàng rào thế. Năng lượng của các hạt tải điện trải ra trong một khoảng do nhiệt độ quyết định, và chỉ số ít hạt ở đầu trên của khoảng đó vượt qua được. Mỗi lần hàng rào hạ xuống một chút, số hạt vượt qua lại tăng lên rất nhiều. Đó là lí do dòng điện tăng nhanh như vậy theo hiệu điện thế, và mục sau sẽ nói điều này một cách chính xác. Điện áp ngược nâng hàng rào thế lên, và vùng nghèo rộng ra. Giờ hầu như không hạt tải điện nào vượt qua được, chỉ số ít hạt do nhiệt sinh ra ngay trong lớp chuyển tiếp là đi qua. Chúng tạo nên dòng ngược nhỏ, vài nanôampe ở điốt 1N4148. Khi điện áp ngược đủ lớn, điện trường trong lớp chuyển tiếp tăng tốc hạt tải điện mạnh đến mức mỗi hạt đánh bật ra thêm nhiều hạt khác. Khi đó dòng điện tăng vọt ngay. Đây là hiện tượng đánh thủng ghi trong bảng thông số, và nửa sau của chương dùng nó một cách có chủ ý.

::: check chk:dio-one-way
1. Ở @fig:dio-valve (b), bóng đèn có định mức $\qty{3.8}{V}$. Với sụt áp cố định $\qty{0.7}{V}$, bóng đèn nhận được hiệu điện thế bao nhiêu từ bộ pin $\qty{4.5}{V}$?
2. Một điốt 1N4148 có dòng $\qty{10}{mA}$ đi qua. Dùng các giá trị trong bảng thông số để tìm tỉ số $V_\mathrm{D}/I_\mathrm{D}$. Ở $\qty{1}{mA}$, tỉ số đó có còn như cũ không?
3. Một điốt mắc nối tiếp với điện trở $\qty{470}{Ω}$ được nối vào nguồn $\qty{9.0}{V}$, phân cực ngược. Nếu dòng ngược là $\qty{25}{nA}$, hiệu điện thế trên điốt bằng bao nhiêu, và dòng điện chạy qua bằng bao nhiêu?
4. Bạn sẽ dùng mô hình nào cho một điốt nối với nguồn $\qty{24}{V}$ qua $\qty{2.2}{kΩ}$? Mô hình nào cho một điốt nối với một pin $\qty{1.5}{V}$?
:::
