---
title: Chuyển động lăn
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/04-moi-rolling.md
source_hash: "094cf6e3"
translator: agent
reviewed_by: ""
---

Thả một quả cầu lăn xuống một tấm ván. Bên cạnh, cho một khối trượt xuống một tấm ván nhẵn có cùng độ cao. Khối tới chân ván trước, dù cả hai mất cùng một độ cao. Quả cầu vừa chuyển động về phía trước vừa quay, và chuyển động quay lấy đi một phần năng lượng. Mục này tìm phần năng lượng đó, và tìm vật thắng cuộc đua.

## Lăn không trượt

Bánh xe lăn trên mặt đất có đồng thời hai chuyển động. Tâm bánh xe chuyển động về phía trước với tốc độ $v$, và bánh xe quay quanh tâm với vận tốc góc $\omega$. Bánh xe **lăn không trượt** khi điểm tiếp xúc với mặt đất đứng yên tức thời [@ling2016, Section 11.1]. Lốp xe bám đường lăn theo cách này.

Nhìn từ tâm, chuyển động quay làm mỗi điểm trên vành chuyển động dọc theo vành với tốc độ $\omega r$, theo @eq:rot-speed. Tại điểm ở đáy, chuyển động quay đưa vành lùi về phía sau, trong khi tâm tiến về phía trước. Điểm này chỉ đứng yên khi hai tốc độ bằng nhau:
$$ v = \omega r . $$ {#eq:moi-rolling}

Tại đỉnh, cả hai chuyển động đều hướng về phía trước, nên điểm ở đỉnh chuyển động với tốc độ $v + \omega r = 2v$, @fig:moi-rolling-wheel. Sau một vòng quay, bánh xe tiến về phía trước một đoạn bằng chu vi $2\pi r$. Ở đây $v$ là tốc độ của tâm so với mặt đất. Như ở Chương 10, $\omega$ tính bằng rad/s (math3:S19, Chương 6).

::: figure fig:moi-rolling-wheel {fig=s15-11-rolling-wheel width=0.9}
Bánh xe lăn không trượt sang phải, nhìn từ mặt đất. (a) Chuyển động tịnh tiến theo tâm làm mọi điểm chuyển động với tốc độ $v$. (b) Chuyển động quay quanh tâm làm điểm ở đỉnh tiến về phía trước, điểm ở đáy lùi về phía sau, cùng tốc độ $\omega r$. (c) Tổng của hai chuyển động, với $v = \omega r$: điểm ở đỉnh chuyển động với tốc độ $2v$, còn điểm ở đáy đứng yên tức thời.
:::

Trên mặt dốc, lực ma sát nghỉ tại điểm ở đáy giữ cho bánh xe không bị trượt. Mômen của lực này đối với tâm làm bánh xe quay nhanh dần khi lăn xuống. Trong hệ quy chiếu gắn với mặt đất, lực ma sát này không thực hiện công. Lí do là điểm đặt của lực không dịch chuyển trong lúc lực tác dụng. Vậy cơ năng được bảo toàn, như ở @sec:cen-mechanical-energy, nếu vật không trượt và lực cản của không khí nhỏ.

## Năng lượng của vật quay

Vật quay có động năng, ngay cả khi tâm của vật đứng yên. Mỗi mẩu nhỏ khối lượng $m$, cách trục quay một khoảng $r$, chuyển động với tốc độ $\omega r$, theo @eq:rot-speed. Theo @eq:kpe-kinetic, động năng của mẩu đó là $\frac{1}{2} m (\omega r)^2 = \frac{1}{2} m r^2 \omega^2$. Mọi mẩu có chung một $\omega$, nên tổng theo các mẩu bằng $\frac{1}{2}\omega^2$ nhân với tổng các $m r^2$ của chúng. Tổng đó là $I$, theo @eq:moi-sum. Vậy vật quay quanh một trục cố định có **động năng quay** [@urone2022, Section 10.4]
$$ K_\text{rot} = \frac{1}{2} I\omega^2 . $$ {#eq:moi-krot}

Biểu thức này có dạng của $\frac{1}{2} m v^2$, với $I$ thay cho $m$ và $\omega$ thay cho $v$, như ở @tbl:moi-twins. Đĩa ở @ex:moi-pulley, với $I = \qty{0.0050}{kg m^2}$, có động năng quay \qty{4.0}{J} khi quay với tốc độ góc \qty{40}{rad/s}.

Vật lăn có cả hai loại động năng. Động năng của vật bằng động năng của chuyển động của tâm cộng với động năng quay quanh tâm:
$$ K = \frac{1}{2} m v^2 + \frac{1}{2} I\omega^2 . $$
Ở đây ta thừa nhận tổng này; ở trình độ đại học, Tập M1 giải thích vì sao hai phần cộng được với nhau. Khi lăn không trượt, $\omega = v/r$, nên $\frac{1}{2} I\omega^2 = \frac{1}{2} m v^2 \times I/(m r^2)$. Khi đó
$$ K = \frac{1}{2} m v^2 \left(1 + \frac{I}{m r^2}\right) . $$
Số $I/(m r^2)$ chỉ phụ thuộc vào cách khối lượng phân bố, như @tbl:moi-shapes cho thấy. Số này cũng là tỉ số giữa phần động năng quay và phần động năng của tâm. Vòng, với $I/(m r^2) = 1$, dành một nửa động năng cho chuyển động quay. Quả cầu đặc, với 0,4, dành ít hơn.

## Lăn xuống mặt dốc

::: derivation der:moi-rolling-speed (Tốc độ của vật lăn xuống mặt dốc)
Xét vật khối lượng $m > 0$, bán kính $r > 0$, có mômen quán tính $I \ge 0$ đối với trục của vật. Vật bắt đầu lăn không trượt từ trạng thái đứng yên, xuống một độ cao $h > 0$. Lực cản của không khí và sự biến dạng của vật và tấm ván đều nhỏ, nên cơ năng được bảo toàn, @eq:cen-conservation.

Chọn mức không của thế năng ở chân ván. Ở đỉnh, $K = 0$ và $U_g = m g h$, theo @eq:kpe-gravity. Ở chân ván, $U_g = 0$, còn $K$ là động năng của vật lăn tìm được ở trên. Vậy
$$ m g h = \frac{1}{2} m v^2 \left(1 + \frac{I}{m r^2}\right) . $$
Chia cả hai vế cho $m$, là số khác không, rồi cho $\frac{1}{2}(1 + I/(m r^2))$, là số dương:
$$ v^2 = \frac{2 g h}{1 + I/(m r^2)} . $$
Tốc độ là căn bậc hai dương (math3:S15, Chương 2):
$$ v = \sqrt{\frac{2 g h}{1 + I/(m r^2)}} . $$ {#eq:moi-rolling-speed}
:::

Khối lượng và bán kính không xuất hiện riêng lẻ; chỉ có số $I/(m r^2)$. Vậy mọi vật có cùng cách khối lượng phân bố đều đạt cùng một tốc độ, dù nặng hay nhẹ, to hay nhỏ. Khối trượt không ma sát thì không quay, và $I = 0$ cho $v = \sqrt{2 g h}$, như ở Chương 4. Số $I/(m r^2)$ càng lớn thì tốc độ càng nhỏ, vì phần năng lượng dành cho chuyển động quay càng nhiều.

Trên tấm ván dài $L$ nghiêng góc $\theta$, vật đã lăn được quãng đường $d$ dọc theo ván thì đã mất độ cao $d\sin\theta$. Theo @eq:moi-rolling-speed, khi đó $v^2$ tăng tỉ lệ thuận với $d$. Theo @eq:acc-v2 của Tập S14, $v^2 = 2 a d$ khi xuất phát từ trạng thái đứng yên, nên gia tốc không đổi [@ling2016, Section 11.1]:
$$ a = \frac{g\sin\theta}{1 + I/(m r^2)} . $$ {#eq:moi-slope-a}

Với $I = 0$, đây là @eq:fan-smooth cho mặt dốc nhẵn. Khi xuất phát từ trạng thái đứng yên, @eq:acc-x cho $L = \frac{1}{2} a t^2$, nên thời gian lăn hết tấm ván là $t = \sqrt{2L/a}$.

::: example ex:moi-ball (Quả cầu lăn xuống)
Một quả cầu đặc bắt đầu lăn không trượt từ trạng thái đứng yên xuống một tấm ván, và mất độ cao \qty{0.50}{m}. Tìm tốc độ của quả cầu ở chân ván, và so sánh với một khối trượt không ma sát xuống cùng độ cao.

Dữ kiện: $h = \qty{0.50}{m}$; quả cầu đặc có $I/(m r^2) = 0{,}4$, theo @tbl:moi-shapes.

Ước lượng: $2 g h$ vào khoảng 10, và 10 chia cho 1,4 vào khoảng 7. Căn bậc hai của số này nhỏ hơn 3 một chút, nên $v$ vào khoảng \qty{2.6}{m/s}.

*Quả cầu.* Theo @eq:moi-rolling-speed,
$$ v = \sqrt{\frac{2 g h}{1 + I/(m r^2)}} = \sqrt{\frac{2 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m}}{1.4}} = \qty{2.65}{m/s} . $$

*Khối.* Với $I = 0$, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m}} = \qty{3.13}{m/s}$.

*Phần dành cho chuyển động quay.* Phần động năng quay bằng $0{,}4/1{,}4 = 0{,}286$ động năng. Vậy khoảng 29 phần trăm của $m g h$ dành cho chuyển động quay.

Đơn vị: $\sqrt{(\mathrm{m/s^2}) \times \mathrm{m}} = \sqrt{\mathrm{m^2/s^2}} = \mathrm{m/s}$; số $I/(m r^2)$ không có đơn vị.

Kiểm tra: $\qty{2.65}{m/s} / \qty{3.13}{m/s} = 0{,}845$, và cũng có $\sqrt{1/1{,}4} = 0{,}845$. Quả cầu chậm hơn, vì một phần năng lượng của nó dành cho chuyển động quay.
:::

::: example ex:moi-board (Vòng và đĩa trên tấm ván)
Một vòng và một đĩa đặc đứng yên ở đỉnh một tấm ván dài \qty{1.5}{m}, nghiêng 10° so với phương ngang. Thả cho hai vật lăn không trượt xuống. Tìm độ cao của tấm ván và thời gian mỗi vật cần để tới chân ván.

Dữ kiện: $L = \qty{1.5}{m}$; $\theta = 10^\circ$; $I/(m r^2) = 1$ với vòng và 0,5 với đĩa, theo @tbl:moi-shapes.

Ước lượng: $\sin 10^\circ$ vào khoảng 0,17, nên $g\sin\theta$ vào khoảng \qty{1.7}{m/s^2}. Vòng nhận được một nửa giá trị đó, khoảng \qty{0.85}{m/s^2}. Khi đó $t = \sqrt{3/0{,}85}$, khoảng $\sqrt{3{,}5}$, tức nhỏ hơn \qty{2}{s} một chút.

*Độ cao.* Góc này tính bằng độ, nên hãy đặt máy tính cầm tay ở chế độ độ khi tính sin này: $\sin 10^\circ = 0{,}1736$. Khi đó
$$ h = L\sin\theta = \qty{1.5}{m} \times 0.1736 = \qty{0.260}{m} . $$

*Các gia tốc.* Theo @eq:moi-slope-a,
$$ a = \frac{\qty{9.81}{m/s^2} \times 0.1736}{1 + 1} = \qty{0.852}{m/s^2} \quad \text{(vòng)} , \qquad a = \frac{\qty{9.81}{m/s^2} \times 0.1736}{1 + 0.5} = \qty{1.135}{m/s^2} \quad \text{(đĩa)} . $$

*Các thời gian.* Với $t = \sqrt{2L/a}$, vòng cần
$$ t = \sqrt{\frac{2 \times \qty{1.5}{m}}{\qty{0.852}{m/s^2}}} = \qty{1.88}{s} , $$
còn đĩa cần $\sqrt{2 \times \qty{1.5}{m} / \qty{1.135}{m/s^2}} = \qty{1.63}{s}$.

Đơn vị: $\sqrt{\mathrm{m}/(\mathrm{m/s^2})} = \sqrt{\mathrm{s^2}} = \mathrm{s}$.

Kiểm tra: ở chân ván, vòng có $v = a t = \qty{0.852}{m/s^2} \times \qty{1.88}{s} = \qty{1.60}{m/s}$. @eq:moi-rolling-speed với $h = \qty{0.260}{m}$ cũng cho $\sqrt{2 \times 9{,}81 \times 0{,}260/2} = \qty{1.60}{m/s}$. Khối trượt không ma sát, với $I = 0$, sẽ cần \qty{1.33}{s}, ít hơn cả hai vật.
:::

::: example ex:moi-two-cans (Hai lon súp)
Một lon \qty{400}{g} và một lon \qty{200}{g}, cả hai đều đầy súp đặc, lăn từ trạng thái đứng yên xuống tấm ván ở @ex:moi-board. Súp đặc quay cùng với lon, nên cả hai lon có $I/(m r^2) = 0{,}5$. Lon nào thắng?

Dữ kiện: $m = \qty{0.400}{kg}$ và \qty{0.200}{kg}; $h = \qty{0.260}{m}$; $I/(m r^2) = 0{,}5$.

Ước lượng: khối lượng bị triệt tiêu trong @eq:moi-rolling-speed, nên cuộc đua hoà.

*Năng lượng.* Lúc đầu lon nặng có $m g h = \qty{0.400}{kg} \times \qty{9.81}{m/s^2} \times \qty{0.260}{m} = \qty{1.02}{J}$, còn lon nhẹ có \qty{0.51}{J}.

*Tốc độ.* Với cả hai lon, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.260}{m} / 1{,}5} = \qty{1.84}{m/s}$.

Đơn vị: $\mathrm{kg} \times (\mathrm{m/s^2}) \times \mathrm{m} = \mathrm{J}$.

Kiểm tra: lon nặng có năng lượng gấp đôi để chia cho khối lượng gấp đôi: $\frac{1}{2} \times \qty{0.400}{kg} \times (\qty{1.84}{m/s})^2 \times 1{,}5 = \qty{1.02}{J}$. Hai lon về đích cùng lúc.
:::

## Cuộc đua của bốn vật

Phần mở đầu cho bốn vật đua với nhau: một lon đầy đồ uống loãng, một quả cầu đặc, một lon rỗng và một vòng. @eq:moi-slope-a xếp thứ tự các vật chỉ theo $I/(m r^2)$. Lon rỗng là một thành mỏng có hai đáy. Hai đáy chiếm khoảng một phần năm lượng kim loại của lon và là các đĩa. Vì vậy $I/(m r^2)$ của lon nhỏ hơn 1 một chút, khoảng 0,9. Trong lon đầy, đồ uống loãng hầu như không quay trên quãng đường ngắn. Vì vậy @sec:moi-shapes đã cho lon đầy giá trị gần đúng khoảng 0,04. Quả cầu đặc có 0,4, còn vòng có 1.

@fig:moi-energy-bars cho thấy năng lượng đi đâu ở chân ván. Mỗi vật bắt đầu với cùng một giá trị $m g h$ cho mỗi kilôgam. Lon đầy dành khoảng 4 phần trăm cho chuyển động quay, quả cầu đặc 29 phần trăm. Lon rỗng dành 47 phần trăm và vòng 50 phần trăm. Phần còn lại làm tâm chuyển động xuống dọc theo tấm ván.

::: figure fig:moi-energy-bars {fig=s15-11-energy-bars width=0.85}
Động năng ở chân tấm ván của bốn vật, mỗi vật từ cùng một giá trị $m g h$, ứng với đường nét đứt. Mỗi cặp cột cho động năng của chuyển động của tâm, $\frac{1}{2} m v^2$, và động năng quay $K_\text{rot}$. Số dưới mỗi cặp cột là $I/(m r^2)$.
:::

Vậy lon đầy thắng, rồi tới quả cầu đặc, còn lon rỗng và vòng về cuối, sát nhau. Trên tấm ván ở @ex:moi-board, lon đầy mất khoảng \qty{1.35}{s}. Tại thời điểm đó, quả cầu đặc đã lăn được \qty{1.11}{m}, lon rỗng \qty{0.82}{m} và vòng \qty{0.78}{m}, @fig:moi-race. Trong hình động, bạn có thể thay đổi góc nghiêng và khối lượng, và thứ tự vẫn giữ nguyên.

::: figure fig:moi-race {fig=s15-11-race width=0.9 interactive=moi-race}
Cuộc đua trên tấm ván dài 1,5 m nghiêng 10°, vẽ thành bốn làn, tại thời điểm lon đầy tới chân ván. Quả cầu đặc đã lăn được 1,11 m, lon rỗng 0,82 m và vòng 0,78 m.
:::

Đây là câu trả lời cho câu hỏi ở phần mở đầu. Lon đầy thắng vì nó hầu như không dành năng lượng cho chuyển động quay, chứ không phải vì nó nặng. Hai lon có khối lượng phân bố theo cùng một cách thì về đích cùng lúc, như @ex:moi-two-cans đã cho thấy. Khối lượng và bán kính triệt tiêu, và chỉ cách khối lượng phân bố là quan trọng. Chương 12 dùng cùng mômen quán tính này cho mômen động lượng của vật quay. Ở trình độ đại học, Chương 8 của Tập M1 tìm mômen quán tính của mọi vật bằng giải tích. Mômen quán tính khi đó là một tổng theo các mẩu mỏng của vật.

::: check chk:moi-rolling
1. Bánh xe bán kính \qty{0.30}{m} lăn không trượt với tốc độ \qty{6.0}{m/s}. Tìm vận tốc góc của bánh xe và tốc độ của điểm ở đỉnh.
2. Bánh xe có $I = \qty{0.020}{kg m^2}$ quay với tốc độ góc \qty{10}{rad/s}. Tìm động năng quay của bánh xe.
3. Quả cầu rỗng thành mỏng lăn từ trạng thái đứng yên xuống độ cao \qty{0.50}{m}. Tìm tốc độ của quả cầu ở chân dốc.
4. Một quả cầu đặc và một trụ đặc đua với nhau từ trạng thái đứng yên xuống cùng một tấm ván. Vật nào thắng? Câu trả lời có thay đổi không nếu trụ có khối lượng gấp đôi?
5. Một vòng lăn không trượt. Động năng quay chiếm bao nhiêu phần trong động năng của vòng?
:::
