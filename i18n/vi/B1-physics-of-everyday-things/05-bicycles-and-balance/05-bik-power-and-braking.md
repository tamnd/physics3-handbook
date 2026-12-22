---
title: Công suất và phanh
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/05-bik-power-and-braking.md
source_hash: "b4084a38"
translator: agent
reviewed_by: ""
---

Vì sao đạp xe ở $\qty{30}{km/h}$ thấy nặng hơn hẳn so với ở $\qty{20}{km/h}$? Trên đường bằng, người đi xe đẩy ngược hai lực: lực cản lăn của lốp và lực cản của không khí. Ta tìm công suất mà mỗi lực lấy đi, và tốc độ mà người đi xe đạt được với một công suất cho trước. Sau đó ta chuyển sang việc dừng xe, và tìm cú dừng gấp nhất trước khi xe đạp lật qua bánh trước.

## Lực cản lăn và lực cản không khí

Lốp xe bẹp xuống chỗ chạm mặt đường và bật lại khi lăn tiếp. Cao su không trả lại toàn bộ công làm bẹp nó, nên có một lực ngược chiều chuyển động. Lực này là **lực cản lăn**. Với một lốp cho trước trên một mặt đường cho trước, lực này gần bằng một phần cố định của tải,
$$ F_\mathrm{r} = C_\mathrm{rr}\,m\const{g} , $$ {#eq:bik-rolling}
trong đó $C_\mathrm{rr}$ là hệ số cản lăn và $m$ là khối lượng của người đi xe cùng xe đạp. Lực này ít phụ thuộc vào tốc độ. Lốp hẹp bơm căng trên nhựa đường nhẵn có $C_\mathrm{rr}$ nhỏ; lốp mềm và rộng trên sỏi có $C_\mathrm{rr}$ lớn.

Không khí cho lực cản theo @eq:drag-quadratic, $F_\mathrm{D} = \frac12 C_\mathrm{D}\rho A v^2$, với $\rho$ là khối lượng riêng của không khí và $A$ là diện tích mặt trước của người đi xe. Với người đi xe, tích $C_\mathrm{D}A$ được đo thành một số duy nhất. Trên đường bằng, không có gió, ở tốc độ đều, lực đẩy của người đi xe cân bằng hai lực này. Khi đó công suất của người đi xe bằng lực này nhân với tốc độ (@eq:power-force-velocity):
$$ P = \left(C_\mathrm{rr}\,m\const{g} + \tfrac12 C_\mathrm{D}A\,\rho\,v^2\right)v . $$ {#eq:bik-power}
Phần lăn tăng theo $v$, còn phần cản không khí tăng theo $v^3$. @eq:bik-power đúng trên mặt đất bằng, trong không khí lặng. Công thức bỏ qua ma sát trong xích và ổ bi, cỡ vài phần trăm của $P$.

Xét người đi xe và xe đạp đua có $m = \qty{80}{kg}$, với $C_\mathrm{rr} = 0{,}005$ và $C_\mathrm{D}A = \qty{0.40}{m^2}$ cho người ngồi thẳng, trong không khí có $\rho = \qty{1.2}{kg/m^3}$. Đây là các giá trị mô hình. Lực cản lăn bằng $0{,}005 \times \qty{80}{kg} \times \const{g} = \qty{3.92}{N}$ ở mọi tốc độ. Lực cản không khí bằng $\qty{7.41}{N}$ ở $\qty{20}{km/h}$ và $\qty{16.7}{N}$ ở $\qty{30}{km/h}$. Vậy trên khoảng $\qty{15}{km/h}$, không khí lấy phần lớn công suất (@fig:bik-power).

::: figure fig:bik-power {fig=b1-05-power width=0.8}
Công suất để đạp xe ở tốc độ đều trên đường bằng, trong không khí lặng, theo @eq:bik-power. Người đi xe và xe đạp có $m = \qty{80}{kg}$, $C_\mathrm{rr} = 0{,}005$ và $C_\mathrm{D}A = \qty{0.40}{m^2}$, là các giá trị mô hình. Các đường nét đứt là phần lăn và phần cản không khí. Đường chấm ở $\qty{100}{W}$ gặp đường cong ở $\qty{24.3}{km/h}$.
:::

::: example ex:bik-power-25 (Công suất ở 25 km/h)
Tìm công suất để đạp xe đạp mô hình ở $\qty{25}{km/h}$ trên đường bằng, trong không khí lặng. Người đi xe dùng công suất thức ăn bao nhiêu, nếu cơ bắp làm việc với hiệu suất gộp $0{,}24$ của @sec:bdy-efficiency?

*Ước lượng.* $\qty{25}{km/h}$ vào khoảng $\qty{7}{m/s}$. Lực cản không khí vào khoảng $0{,}24 \times 49 \approx \qty{12}{N}$, cộng lực cản lăn thì lực vào khoảng $\qty{16}{N}$. Nhân với $\qty{7}{m/s}$, ta được khoảng $\qty{110}{W}$.

*Lời giải.* $v = \qty{25}{km/h} = \qty{6.944}{m/s}$, nên $v^2 = \qty{48.22}{m^2/s^2}$. Lực cản không khí là
$$ F_\mathrm{D} = \tfrac12 \times \qty{0.40}{m^2} \times \qty{1.2}{kg/m^3} \times \qty{48.22}{m^2/s^2} = \qty{11.57}{N} . $$
Với lực cản lăn $\qty{3.92}{N}$, @eq:bik-power cho
$$ P = (\qty{3.92}{N} + \qty{11.57}{N}) \times \qty{6.944}{m/s} = \qty{107.6}{W} . $$
Theo @eq:bdy-efficiency, công suất thức ăn là $\qty{107.6}{W}/0{,}24 = \qty{448}{W}$.

*Kiểm tra.* Lực cản không khí lấy $11{,}57/15{,}49 = 0{,}75$ công suất. Điều này khớp với @fig:bik-power, nơi phần cản không khí lớn hơn khi trên $\qty{15}{km/h}$. Công suất thức ăn gấp khoảng bốn lần công suất ở bàn đạp, như với người đi xe của @sec:bdy-efficiency.
:::

Giờ quay lại câu hỏi mở đầu. Từ $\qty{20}{km/h}$ lên $\qty{30}{km/h}$, tốc độ tăng thêm một nửa, nhưng @eq:bik-power cho $\qty{63.0}{W}$ và $\qty{171.6}{W}$. Công suất tăng 2,7 lần, vì phần cản không khí tăng theo $v^3$. Với $\qty{100}{W}$, người đi xe mô hình đạt $\qty{24.3}{km/h}$, còn với $\qty{200}{W}$ thì đạt $\qty{31.8}{km/h}$. Vậy gấp đôi công suất chỉ cho thêm 31 phần trăm tốc độ. Đó là lý do người đua xe cúi rạp: giảm $C_\mathrm{D}A$ có ích hơn đạp mạnh hơn.

## Cú dừng gấp nhất

Người đi xe phanh gấp bằng phanh trước có thể bị hất qua tay lái. Giới hạn đó nằm ở đâu? @fig:bik-brake vẽ các lực tác dụng lên người đi xe và xe đạp khi chúng giảm tốc với gia tốc $a$. Mặt đất đẩy lên bánh trước và bánh sau với $F_\mathrm{N,F}$ và $F_\mathrm{N,R}$. Ma sát $F_\mathrm{f,F}$ của mặt đất lên bánh trước đang bị phanh hướng ra sau. Khối tâm ở độ cao $h$, cách điểm tiếp xúc trước một khoảng $b$ về phía sau. Chiều dài cơ sở là $w$.

::: figure fig:bik-brake {fig=b1-05-brake width=0.6 interactive=bik-braking}
Người đi xe và xe đạp giảm tốc bằng phanh trước, nhìn từ bên, đầu xe ở bên phải. Trọng lực $m\mathbf{g}$ đặt tại khối tâm, ở độ cao $h$ và cách điểm tiếp xúc trước một khoảng $b$ về phía sau. Mặt đất đẩy lên với $F_\mathrm{N,F}$ ở bánh trước và $F_\mathrm{N,R}$ ở bánh sau. Ma sát $F_\mathrm{f,F}$ lên lốp trước hướng ra sau. Trong hình động, bạn đặt độ giảm tốc, và tải trên các bánh thay đổi cho tới khi bánh sau nhấc lên.
:::

Xe đạp không quay khi giảm tốc, nên tổng các mômen lực quanh khối tâm bằng không (@eq:sum-torques-zero). Ma sát $F_\mathrm{f,F} = ma$ đặt ở mặt đất, thấp hơn khối tâm một đoạn $h$, và có xu hướng lật xe đạp về phía trước. $F_\mathrm{N,R}$ cũng vậy, với cánh tay đòn $w - b$. Chỉ có $F_\mathrm{N,F}$, với cánh tay đòn $b$, giữ đầu xe không chúi xuống. Với $F_\mathrm{N,F} = m\const{g} - F_\mathrm{N,R}$, cân bằng mômen lực cho tải trên bánh sau,
$$ F_\mathrm{N,R} = \frac{m(\const{g}b - ah)}{w} . $$ {#eq:bik-rear-load}
Khi đứng yên, $F_\mathrm{N,R} = m\const{g}b/w$. Khi $a$ tăng, tải trên bánh sau giảm và chuyển sang bánh trước. Bánh sau nhấc lên khi $F_\mathrm{N,R} = 0$, tức tại
$$ a_\mathrm{max} = \const{g}\,\frac{b}{h} . $$ {#eq:bik-brake-limit}
@eq:bik-rear-load và @eq:bik-brake-limit đúng trên mặt đất bằng, cho xe đạp cứng, với độ giảm tốc không đổi. Người đi xe không được lùi ra sau trên yên, và lốp trước không được trượt. Lốp trước bám được khi ma sát $ma$ không vượt quá $\mu_s m\const{g}$. Vậy xe đạp lật trước nếu $\mu_s > b/h$, còn bánh trước trượt trước nếu $\mu_s < b/h$.

::: example ex:bik-brake-limit (Độ giảm tốc lớn nhất)
Người đi xe và xe đạp đua có khối tâm cao $h = \qty{1.1}{m}$ và cách điểm tiếp xúc trước $b = \qty{0.6}{m}$ về phía sau, với chiều dài cơ sở $w = \qty{1.0}{m}$. Đây là các giá trị mô hình. Tìm độ giảm tốc lớn nhất khi dùng phanh trước, và quãng dừng ngắn nhất từ $\qty{25}{km/h}$. Trên đường khô có $\mu_s = 0{,}8$, lốp trước có trượt trước không?

*Ước lượng.* $b/h$ vào khoảng một nửa, nên $a_\mathrm{max}$ vào khoảng $\qty{5}{m/s^2}$, bằng nửa $\const{g}$. Từ $\qty{7}{m/s}$, quãng dừng vào khoảng $49/10 \approx \qty{5}{m}$.

*Lời giải.* Theo @eq:bik-brake-limit,
$$ a_\mathrm{max} = \const{g} \times \frac{\qty{0.6}{m}}{\qty{1.1}{m}} = \qty{5.35}{m/s^2} . $$
Từ $v = \qty{6.944}{m/s}$ với độ giảm tốc này, xe dừng sau $v/a_\mathrm{max} = \qty{1.30}{s}$, và quãng đường là
$$ s = \frac{v^2}{2a_\mathrm{max}} = \frac{\qty{48.22}{m^2/s^2}}{2 \times \qty{5.35}{m/s^2}} = \qty{4.51}{m} . $$
Lốp phải tạo ma sát $ma_\mathrm{max}$, đòi hỏi $\mu_s \ge b/h = 0{,}545$. Đường khô có $0{,}8$, nên lốp bám được, và bánh sau nhấc lên trước.

*Kiểm tra.* Khi đứng yên, bánh sau mang $b/w = 0{,}6$ trọng lượng, nên bánh trước mang $0{,}4$, như ở @sec:bik-steering-geometry. Tại $a_\mathrm{max}$, bánh trước mang toàn bộ trọng lượng. Trên đường ướt có $\mu_s = 0{,}45$, lốp trước trượt trước, ở $0{,}45\,\const{g} = \qty{4.41}{m/s^2}$.
:::

Vậy phanh trước có thể dừng xe đạp với độ giảm tốc khoảng nửa $\const{g}$. Phanh sau làm được ít hơn nhiều. Khi xe chậm lại, tải rời khỏi bánh sau, và ma sát ở đó giảm theo. Chỉ với phanh sau và $\mu_s = 0{,}8$, xe đạp mô hình giảm tốc nhiều nhất $\qty{2.50}{m/s^2}$ (@exr:bik-rear-brake). Vì thế người đi xe giỏi phanh chủ yếu bằng phanh trước, và bóp mạnh dần khi tải chuyển ra trước. Người đi xe cũng lùi ra sau trên yên, làm $b$ lớn hơn và $h$ nhỏ hơn.

::: check chk:bik-power-and-braking
1. Tìm công suất để đạp xe đạp mô hình ở $\qty{10}{km/h}$, và phần công suất dành cho lực cản không khí.
2. Xe đạp đôi có cùng $C_\mathrm{D}A$ với xe đạp đơn nhưng khối lượng gấp đôi. Phần nào của công suất tăng lên?
3. Xe đạp trẻ em có $h = \qty{0.7}{m}$ và $b = \qty{0.4}{m}$. Tìm độ giảm tốc lớn nhất khi dùng phanh trước.
:::
