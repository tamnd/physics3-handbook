---
title: "Thí nghiệm: ghế xoay, và độ dài ngày"
source: content/M1-mechanics/09-angular-momentum/07-angular-momentum-lab.md
source_hash: "645403e7"
translator: agent:m1ch09
reviewed_by: ""
---

Trong bài thí nghiệm thứ nhất của mục này, vật quay chính là bạn. Bạn ngồi trên một chiếc [ghế xoay]{.idx}, hai tay cầm hai chai nước, rồi thu tay vào. Con quay hồi chuyển của điện thoại ghi lại tốc độ quay. Bạn tìm mômen quán tính của cơ thể mình từ hai loạt đo, rồi dự đoán kết quả của loạt đo thứ ba trước khi làm. Trong bài thứ hai, vật quay là Trái Đất, và bạn đọc chuỗi số liệu về độ dài ngày. Bạn tìm lượng mômen động lượng mà không khí lấy từ Trái Đất trong một năm và tốc độ Trái Đất quay chậm lại.

::: lab lab:swivel-chair (Ghế xoay và hai chai nước) {kind=home kit=phone}
*Mục tiêu.* Đo vận tốc góc của một người ngồi trên ghế xoay trước và sau khi người đó thu tay vào. Dùng hai loạt đo để tìm mômen quán tính của ghế và người. Dự đoán tỉ số các vận tốc góc của loạt đo thứ ba, rồi kiểm tra dự đoán.

*Dụng cụ.* Một chiếc ghế văn phòng quay tự do quanh một trục thẳng đứng. Hai chai nhựa $\qty{1.5}{L}$ và hai chai $\qty{0.5}{L}$, đầy nước, mỗi chai có khối lượng khoảng $\qty{1.5}{kg}$ và $\qty{0.5}{kg}$. Một cân nhà bếp. Một thước dây. Một điện thoại có phần mềm miễn phí ghi số liệu của con quay hồi chuyển, chẳng hạn phyphox. Một người phụ giúp.

*Bố trí.* @fig:chair-lab-setup cho thấy cách bố trí.

1. Cân các chai. Ghi lại khối lượng.
2. Đặt ghế ở giữa một khoảng sàn trống, cách tường và đồ đạc ít nhất $\qty{1.5}{m}$.
3. Ngồi lên ghế, hai chân không chạm sàn. Giữ điện thoại nằm phẳng trên ngực bằng một dây đeo hoặc một túi áo chật, gần trục của ghế. Khi đó trục $z$ của điện thoại thẳng đứng.
4. Cầm chai trong tay và dang thẳng hai tay ra. Người phụ giúp đo khoảng cách từ trục của ghế đến tâm mỗi chai: đó là $r_{\text{out}}$. Sau đó ôm chai sát ngực và để người phụ giúp đo $r_{\text{in}}$.

::: figure fig:chair-lab-setup {fig=m1-09-chair-lab-setup width=1}
Cách bố trí thí nghiệm. (a) Nhìn từ phía trước: một người ngồi trên ghế xoay, chân không chạm sàn, điện thoại đặt trên ngực, mỗi tay cầm một chai nước. (b) Nhìn từ trên xuống, khi dang tay và khi thu tay. Các khoảng cách $r_{\text{out}}$ và $r_{\text{in}}$ đo từ trục của ghế đến tâm của một chai.
:::

*Phương pháp.*

1. Bắt đầu ghi số liệu của con quay hồi chuyển.
2. Người phụ giúp quay ghế chậm đến khoảng $\qty{2}{rad/s}$, tức một vòng trong ba giây, rồi buông tay. Giữ hai tay dang ra.
3. Sau khoảng $\qty{4}{s}$, kéo chai vào sát ngực bằng một động tác đều. Giữ chai ở đó trong $\qty{3}{s}$.
4. Người phụ giúp dừng ghế lại. Dừng ghi số liệu.
5. Làm loạt A ba lần không có chai, loạt B ba lần với các chai $\qty{1.5}{L}$ và loạt C ba lần với các chai $\qty{0.5}{L}$. Giữ cùng một tư thế của tay trong mọi lần đo. Đừng làm loạt C trước khi bạn đã phân tích xong loạt A và loạt B.

*Phân tích.* @fig:chair-lab-omega cho thấy số liệu của một lần đo.

1. Xuất số liệu ra, và lấy $\omega_z(t)$.
2. Trước lúc thu tay, khớp một đường thẳng với $\omega_z(t)$ trong khoảng $\qty{2}{s}$. Sau lúc thu tay, lại khớp một đường thẳng trong khoảng $\qty{2}{s}$. Các đường thẳng dốc xuống vì ổ trục của ghế gây ra một mômen lực ma sát nhỏ.
3. Lấy $\omega_1$ từ đường thẳng thứ nhất tại lúc bắt đầu thu tay, và $\omega_2$ từ đường thẳng thứ hai tại lúc kết thúc thu tay. Tỉ số của lần đo là $k = \omega_2/\omega_1$.
4. Tìm tỉ số trung bình của mỗi loạt đo, $k_\mathrm{A}$, $k_\mathrm{B}$ và $k_\mathrm{C}$, cùng độ bất định của nó: độ lệch chuẩn của ba tỉ số chia cho $\sqrt3$.

::: figure fig:chair-lab-omega {fig=m1-09-chair-lab-omega width=1}
Số liệu của lần đo B2 trong bộ số liệu mô phỏng, mỗi $\qty{0.01}{s}$ một chấm. Người đo kéo chai vào trong khoảng từ $t = \qty{4.0}{s}$ đến $\qty{4.4}{s}$, dải màu xám. Các đường màu đen là đường khớp trước và sau. Chúng cho $\omega_1 = \qty{1.88}{rad/s}$ lúc bắt đầu thu tay và $\omega_2 = \qty{4.43}{rad/s}$ lúc kết thúc. Tỉ số của lần đo là $k = 2{,}36$.
:::

Bây giờ hãy dùng định luật. Khi không có mômen ngoại lực đối với trục, $I_{\text{out}}\omega_1 = I_{\text{in}}\omega_2$, nên $k = I_{\text{out}}/I_{\text{in}}$. Gọi $I_0$ là mômen quán tính của ghế và cơ thể bạn khi thu tay, và $I_0 + I_\mathrm{a}$ khi dang tay: $I_\mathrm{a}$ là phần mà hai cánh tay thêm vào khi dang ra. Hai chai, mỗi chai khối lượng $m_\mathrm{b}$, thêm vào $I_\mathrm{b,out} = 2m_\mathrm{b} r_{\text{out}}^2$ khi dang tay và $I_\mathrm{b,in} = 2m_\mathrm{b} r_{\text{in}}^2$ khi thu tay. Do đó
$$ k_\mathrm{A} = \frac{I_0 + I_\mathrm{a}}{I_0}, \qquad k_\mathrm{B} = \frac{I_0 + I_\mathrm{a} + I_\mathrm{b,out}}{I_0 + I_\mathrm{b,in}} . $$
Thay $I_0 + I_\mathrm{a} = k_\mathrm{A} I_0$ từ phương trình thứ nhất vào phương trình thứ hai, rồi giải ra $I_0$:
$$ I_0 = \frac{I_\mathrm{b,out} - k_\mathrm{B} I_\mathrm{b,in}}{k_\mathrm{B} - k_\mathrm{A}}, \qquad I_\mathrm{a} = (k_\mathrm{A} - 1)I_0 . $$ {#eq:chair-p}
Với $I_0$ và $I_\mathrm{a}$, hãy dự đoán $k_\mathrm{C}$ cho các chai $\qty{0.5}{L}$. Sau đó làm loạt C.

*Bộ số liệu mẫu.* Bảng dưới đây cho kết quả của chín lần đo mô phỏng. Các số liệu được tính từ một mô hình của các lần đo như vậy, có thêm sai số ngẫu nhiên, giống như bộ số liệu ở phần mở đầu. Đây không phải là kết quả đo. Hãy tự đo và dùng số liệu của chính bạn. Mô hình dùng $r_{\text{out}} = \qty{0.75}{m}$, $r_{\text{in}} = \qty{0.20}{m}$ và các chai $\qty{1.50}{kg}$ và $\qty{0.50}{kg}$, và người đo không đưa tay về đúng cùng một chỗ trong mỗi lần.

| Lần đo | Chai | $\omega_1$ (rad/s) | $\omega_2$ (rad/s) | $k$ |
| --- | --- | --- | --- | --- |
| A1 | không | 1,71 | 2,96 | 1,728 |
| A2 | không | 1,68 | 2,89 | 1,719 |
| A3 | không | 1,78 | 3,01 | 1,695 |
| B1 | $\qty{1.5}{L}$ | 1,99 | 4,62 | 2,321 |
| B2 | $\qty{1.5}{L}$ | 1,88 | 4,43 | 2,356 |
| B3 | $\qty{1.5}{L}$ | 1,95 | 4,49 | 2,301 |
| C1 | $\qty{0.5}{L}$ | 1,79 | 3,46 | 1,930 |
| C2 | $\qty{0.5}{L}$ | 1,74 | 3,34 | 1,917 |
| C3 | $\qty{0.5}{L}$ | 1,79 | 3,44 | 1,924 |

Các giá trị trung bình là $k_\mathrm{A} = 1{,}714 \pm 0{,}010$ và $k_\mathrm{B} = 2{,}326 \pm 0{,}016$. Các chai $\qty{1.50}{kg}$ cho $I_\mathrm{b,out} = \qty{1.688}{kg m^2}$ và $I_\mathrm{b,in} = \qty{0.120}{kg m^2}$. Khi đó @eq:chair-p cho $I_0 = \qty{2.30(7)}{kg m^2}$ và $I_\mathrm{a} = \qty{1.64}{kg m^2}$. Với các chai $\qty{0.50}{kg}$, $I_\mathrm{b,out} = \qty{0.563}{kg m^2}$ và $I_\mathrm{b,in} = \qty{0.040}{kg m^2}$, và dự đoán là
$$ k_\mathrm{C} = \frac{I_0 + I_\mathrm{a} + I_\mathrm{b,out}}{I_0 + I_\mathrm{b,in}} = 1.925 \pm 0.009 . $$
Ba lần đo C mô phỏng cho $1{,}924 \pm 0{,}004$. Dự đoán và các lần đo mô phỏng phù hợp với nhau trong phạm vi độ bất định, như @fig:chair-lab-ratios cho thấy.

::: figure fig:chair-lab-ratios {fig=m1-09-chair-lab-ratios width=1}
Tỉ số $k = \omega_2/\omega_1$ của mỗi lần đo trong bộ số liệu mô phỏng (các chấm) và giá trị trung bình của mỗi loạt đo kèm vạch sai số. Loạt A và loạt B xác định $I_0$ và $I_\mathrm{a}$. Dải màu là dự đoán cho loạt C cùng độ bất định của nó, được đưa ra trước khi làm loạt C. Ba lần đo C đều rơi vào trong dải.
:::

*Số liệu của bạn.* Lập một bảng như vậy với các lần đo của chính bạn. Giá trị $k_\mathrm{C}$ của bạn có phù hợp với dự đoán trong phạm vi độ bất định của cả hai không? Sai lệch vài phần trăm là chuyện thường gặp, và có ba nguyên nhân chính. Mômen lực ma sát của ổ trục tác dụng trong lúc thu tay, nên nó làm mỗi tỉ số giảm khoảng 1 phần trăm. Hai tay của bạn có thể không về đúng cùng một chỗ trong mỗi lần đo. Và các chai không phải là chất điểm: $\qty{1.5}{kg}$ nước trong một chai đường kính $\qty{9}{cm}$ tự nó thêm vào khoảng $\qty{0.0015}{kg m^2}$. Bạn có thể kiểm tra nguyên nhân nào trong số này? @exr:chair-lab-result dùng các giá trị $I_0$ và $I_\mathrm{a}$ của bạn.

*Những điểm đáng ngờ.* Mô hình coi cơ thể bạn và chiếc ghế là một vật rắn ở mỗi tư thế, và coi sự thay đổi hình dạng là nhanh. Nếu bạn nghiêng người hoặc quay đầu trong lúc thu tay, $I_0$ sẽ thay đổi. Người quay nhanh có thể bị chóng mặt, và người chóng mặt thì hay cử động. Hãy giữ tốc độ quay thấp.

::: safety
Bắt đầu chậm, một vòng trong ba giây hoặc chậm hơn: khi thu tay, ghế sẽ quay nhanh hơn gấp đôi. Người phụ giúp khởi động và dừng ghế bằng tay, và luôn đứng cạnh ghế, sẵn sàng giữ lưng ghế. Dọn trống sàn quanh ghế. Đậy kín các chai và cầm chặt; đừng ném hay vung chai. Dừng ngay nếu bạn thấy chóng mặt hoặc buồn nôn, và đợi đến khi thấy khỏe hẳn rồi mới đứng dậy. Đừng dùng ghế có lưng cao dễ bị đổ.
:::
:::

::: lab lab:length-of-day (Độ dài ngày) {kind=data data=iers-lod}
*Mục tiêu.* Từ chuỗi số liệu về độ dài ngày, tìm mômen động lượng mà không khí lấy từ Trái Đất rắn trong một năm. Tìm hệ số góc của chuỗi số liệu, và so sánh nó với sự quay chậm lại của Trái Đất do thủy triều.

*Số liệu.* Chuỗi EOP 20 C04 của IERS [@iers-eop20c04] cho độ dài ngày trừ đi $\qty{86400}{s}$ cho từng ngày từ 1 tháng 1 năm 1962 đến 18 tháng 11 năm 2026, tổng cộng 23 698 ngày. Tệp `data/M1/iers-lod/extract/lod_5day.csv` cho cứ năm ngày một giá trị: ngày, năm viết dưới dạng số thập phân, phần dư tính bằng ms và độ bất định chuẩn của nó. Tệp `lod_monthly.csv` cho giá trị trung bình của từng tháng. Tập lệnh `fetch.py` tải về toàn bộ chuỗi số liệu theo ngày. Độ bất định của một giá trị theo ngày vào khoảng $\qty{1.4}{ms}$ trong thập niên 1960 và khoảng $\qty{0.04}{ms}$ từ năm 2015. Các giá trị theo ngày cũng chứa thủy triều của Mặt Trăng với chu kì 14 ngày và 28 ngày, có độ lớn vài phần mười mili giây. Giá trị trung bình theo tháng loại bỏ phần lớn các thủy triều này.

*Phương pháp.*

1. Vẽ đồ thị phần dư theo năm, như trong @fig:lod-record.
2. Tính giá trị trung bình trên 12 tháng xung quanh mỗi tháng. Lấy giá trị trung bình của tháng trừ đi giá trị đó, rồi vẽ phần còn lại theo ngày trong năm, như trong @fig:lod-seasonal.
3. Khớp các giá trị theo ngày từ năm 2000 đến năm 2025 bằng tổng của ba phần. Phần thứ nhất là một đa thức theo thời gian cho các thay đổi chậm. Phần thứ hai là một hàm cosin và một hàm sin chu kì một năm, và phần thứ ba là một hàm cosin và một hàm sin chu kì nửa năm. Đây là một phép khớp bình phương tối thiểu tuyến tính. Tìm biên độ của mỗi sóng và khoảng biến thiên của tổng của chúng.
4. Dùng @eq:lod-atmosphere với $L_\mathrm{E} = \qty{5.86e33}{kg m^2/s}$ và $T = \qty{86400}{s}$ để đổi khoảng biến thiên này thành mômen động lượng.
5. Khớp một đường thẳng với tất cả các ngày. Sau đó khớp các đường thẳng với các đoạn từ năm 1962 đến năm 1972, từ năm 1973 đến năm 2004 và từ năm 2005 đến năm 2026.

*Phân tích.* Phép khớp cho một sóng chu kì một năm với biên độ $\qty{0.39}{ms}$ và một sóng chu kì nửa năm với biên độ $\qty{0.32}{ms}$. Tổng của chúng đạt đỉnh vào đầu tháng Tư và thấp nhất vào cuối tháng Bảy, với khoảng biến thiên $\qty{1.17}{ms}$. Không khí phải nhận
$$ \Delta L_\mathrm{atm} = L_\mathrm{E}\,\frac{\Delta T}{T} = \qty{5.86e33}{kg m^2/s}\times\frac{\qty{1.17e-3}{s}}{\qty{86400}{s}} = \qty{7.9e25}{kg m^2/s} $$
từ cuối tháng Bảy đến đầu tháng Tư, và trả lại lượng đó từ tháng Tư đến tháng Bảy. Các giá trị theo ngày phân tán quanh đường khớp $\qty{0.38}{ms}$ (một độ lệch chuẩn). Phần lớn sự phân tán này là thủy triều chu kì 14 ngày và 28 ngày.

Đường thẳng qua tất cả các ngày giảm $\qty{4.2}{ms}$ mỗi thế kỉ. Các đường thẳng qua các đoạn có hệ số góc $\qty{16.2}{ms}$, $\qty{-6.9}{ms}$ và $\qty{-4.7}{ms}$ mỗi thế kỉ.

*So sánh.* Thủy triều làm ngày dài thêm khoảng $\qty{2.3}{ms}$ mỗi thế kỉ, và các lần nhật thực cho $\qty{1.8}{ms}$ mỗi thế kỉ [@stephenson2016]. Chuỗi số liệu 65 năm cho hệ số góc có dấu ngược lại, và hệ số góc của các đoạn cũng đổi dấu. Trong 65 năm, thủy triều chỉ làm ngày dài thêm khoảng $\qty{1.5}{ms}$. Chuỗi số liệu cho thấy những thay đổi đến $\qty{2}{ms}$ trong mười đến hai mươi năm, không đến từ không khí hay thủy triều. Chúng đến từ lõi lỏng của Trái Đất. Lõi và lớp phủ trao đổi mômen động lượng qua từ trường và qua hình dạng của mặt ranh giới giữa chúng, nên lớp phủ quay nhanh hơn hoặc chậm hơn trong vài thập kỉ. Các thay đổi này lên rồi xuống, nhưng trong 65 năm chúng không triệt tiêu nhau. Các lần nhật thực trải dài 2700 năm, và trong thời gian đó ngày dài thêm khoảng $\qty{50}{ms}$, lớn hơn nhiều so với các thay đổi theo thập kỉ. Vì vậy 65 năm là quá ngắn để đo sự quay chậm lại do thủy triều bằng độ dài ngày. Bạn cần một chuỗi số liệu dài bao nhiêu để tìm hệ số góc do thủy triều với độ chính xác $\qty{0.5}{ms}$ mỗi thế kỉ, nếu các thay đổi theo thập kỉ có độ lớn $\qty{2}{ms}$?

*Những điểm đáng ngờ.* Lõi lỏng không theo kịp các thay đổi nhanh của gió. Vì vậy trong một năm chỉ có lớp phủ và vỏ trao đổi mômen động lượng với không khí, và chúng có khoảng chín phần mười $I_\mathrm{E}$ [@gross2015]. Khi đó $\Delta L_\mathrm{atm}$ thực nhỏ hơn giá trị ở trên khoảng một phần mười. IERS không loại bỏ thủy triều của Trái Đất rắn khỏi chuỗi số liệu. Mặt Trời gây ra thủy triều với chu kì một năm và nửa năm, nên một phần của sóng theo năm không phải do không khí. Mô hình thủy triều của IERS cho các thủy triều này một khoảng biến thiên chừng $\qty{0.35}{ms}$ trong năm trung bình [@petit2010]. Chúng không đạt đỉnh vào cùng những ngày với sóng, nên chúng chỉ góp khoảng $\qty{0.23}{ms}$ vào sự thay đổi từ cuối tháng Bảy đến đầu tháng Tư, bằng một phần năm khoảng biến thiên của sóng. Phép khớp tất cả các ngày cho mỗi ngày cùng một trọng số, nhưng các giá trị của thập niên 1960 kém chắc chắn hơn nhiều. Hãy khớp lại với trọng số, và xem hệ số góc có thay đổi không.
:::
