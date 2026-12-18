---
title: "Thí nghiệm: ghế xoay và hai chai nước"
source: content/M1-mechanics/09-angular-momentum/07-angular-momentum-lab.md
source_hash: "3aa59995"
translator: agent:m1ch09
reviewed_by: ""
---

Trong bài thí nghiệm của chương này, bạn ngồi trên một chiếc ghế xoay, hai tay cầm hai chai nước, rồi thu tay vào. Con quay hồi chuyển của điện thoại ghi lại tốc độ quay. Bạn kiểm tra định luật bảo toàn mômen động lượng: bạn tìm mômen quán tính của cơ thể mình từ hai loạt đo, rồi dự đoán kết quả của loạt đo thứ ba trước khi làm.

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
Ba lần đo C cho $1{,}924 \pm 0{,}004$. Dự đoán và phép đo phù hợp với nhau trong phạm vi độ bất định, như @fig:chair-lab-ratios cho thấy.

::: figure fig:chair-lab-ratios {fig=m1-09-chair-lab-ratios width=1}
Tỉ số $k = \omega_2/\omega_1$ của mỗi lần đo trong bộ số liệu mô phỏng (các chấm) và giá trị trung bình của mỗi loạt đo kèm vạch sai số. Loạt A và loạt B xác định $I_0$ và $I_\mathrm{a}$. Dải màu là dự đoán cho loạt C cùng độ bất định của nó, được đưa ra trước khi làm loạt C. Ba lần đo C đều rơi vào trong dải.
:::

*Số liệu của bạn.* Lập một bảng như vậy với các lần đo của chính bạn. Giá trị $k_\mathrm{C}$ của bạn có phù hợp với dự đoán trong phạm vi độ bất định tổng hợp không? Sai lệch vài phần trăm là chuyện thường gặp, và có ba nguyên nhân chính. Mômen lực ma sát của ổ trục tác dụng trong lúc thu tay, nên nó làm mỗi tỉ số giảm khoảng 1 phần trăm. Hai tay của bạn có thể không về đúng cùng một chỗ trong mỗi lần đo. Và các chai không phải là chất điểm: $\qty{1.5}{kg}$ nước trong một chai đường kính $\qty{9}{cm}$ tự nó thêm vào khoảng $\qty{0.0015}{kg m^2}$. Bạn có thể kiểm tra nguyên nhân nào trong số này? @exr:chair-lab-result dùng các giá trị $I_0$ và $I_\mathrm{a}$ của bạn.

*Những điểm đáng ngờ.* Mô hình coi cơ thể bạn và chiếc ghế là một vật rắn ở mỗi tư thế, và coi sự thay đổi hình dạng là nhanh. Nếu bạn nghiêng người hoặc quay đầu trong lúc thu tay, $I_0$ sẽ thay đổi. Người quay nhanh có thể bị chóng mặt, và người chóng mặt thì hay cử động. Hãy giữ tốc độ quay thấp.

::: safety
Bắt đầu chậm, một vòng trong ba giây hoặc chậm hơn: khi thu tay, ghế sẽ quay nhanh hơn gấp đôi. Người phụ giúp khởi động và dừng ghế bằng tay, và luôn đứng cạnh ghế, sẵn sàng giữ lưng ghế. Dọn trống sàn quanh ghế. Đậy kín các chai và cầm chặt; đừng ném hay vung chai. Dừng ngay nếu bạn thấy chóng mặt hoặc buồn nôn, và đợi đến khi thấy khỏe hẳn rồi mới đứng dậy. Đừng dùng ghế có lưng cao dễ bị đổ.
:::
:::
