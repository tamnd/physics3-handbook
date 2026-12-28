---
title: Vận tốc góc
source: content/S15-energy-momentum-and-rotation/10-turning-motion/02-rot-angular-velocity.md
source_hash: "5ef2d8d5"
translator: agent
reviewed_by: ""
---

Đĩa hát quay đều trên máy hát. Một hạt bụi gần mép đĩa chạy vòng rất nhanh, còn một hạt bụi gần nhãn đĩa chỉ nhích từng chút. Thế nhưng cả hai hạt bụi đều quay hết một vòng trong cùng một thời gian. Con số nào cho biết cả cái đĩa quay nhanh đến đâu?

## Vật quay nhanh đến đâu

Hãy vẽ trên đĩa một đường thẳng từ trục quay ra mép, và quan sát đường thẳng quét qua một góc khi đĩa quay. @sec:rot-angle đã đo góc $\theta$ này theo radian, bằng @eq:rot-radian. Trong thời gian $\Delta t$, đường thẳng quay được độ dịch chuyển góc $\Delta\theta$. **Vận tốc góc** $\omega$ (chữ cái Hi Lạp omega) là độ dịch chuyển góc chia cho thời gian [@urone2022, Section 6.1]:
$$ \omega = \frac{\Delta\theta}{\Delta t} . $$ {#eq:rot-omega}
Đơn vị của vận tốc góc là radian trên giây, rad/s. Radian là tỉ số của hai độ dài, nên rad/s bằng 1/s. Tuy vậy, ta vẫn giữ chữ "rad" để cho thấy có một góc đã quay. Cánh cửa quay được \qty{1.2}{rad} trong \qty{2.0}{s} có vận tốc góc trung bình \qty{0.60}{rad/s}.

Hãy so sánh với vận tốc trung bình ở @sec:vel-average, bằng độ dịch chuyển trên một đường thẳng chia cho thời gian. Ở đây độ dịch chuyển góc thế chỗ cho độ dịch chuyển đó. Trong một khoảng thời gian ngắn, @eq:rot-omega cho vận tốc góc tại một thời điểm, như @sec:vel-instantaneous đã làm với vận tốc.

Mọi đường thẳng vẽ trên đĩa rắn đều quay được cùng một góc trong cùng một thời gian. Vậy cả cái đĩa có chung một vận tốc góc, và đó là con số ta cần tìm. Vận tốc góc lấy dấu của độ dịch chuyển góc, theo quy tắc ở @sec:rot-angle. Nhìn từ một phía đã nói rõ, quay ngược chiều kim đồng hồ là dương, còn quay cùng chiều kim đồng hồ là âm. Độ lớn của $\omega$, không kể dấu, là tốc độ góc.

## Vòng/phút, chu kì và tần số

Động cơ, máy khoan và máy hát cho biết chúng quay nhanh đến đâu bằng số **vòng/phút** (rpm): số vòng trọn vẹn trong một phút. Một vòng là $2\pi$ rad, @eq:rot-turn. Thời gian quay một vòng là chu kì $T$. Số vòng trong mỗi giây là tần số $f = 1/T$, tính bằng héc. Một vòng trong thời gian $T$ cho
$$ \omega = \frac{2\pi}{T} = 2\pi f . $$ {#eq:rot-period}
Để đổi rpm sang rad/s, hãy chia cho 60 để được tần số theo héc, rồi nhân với $2\pi$.

Kim đồng hồ quay đủ chậm để ta theo dõi được, @fig:rot-clock. Kim phút quay một vòng trong một giờ, nên $T = \qty{3600}{s}$ và tốc độ góc của kim phút là $2\pi/\qty{3600}{s} = \qty{1.745e-3}{rad/s}$. Kim giờ quay một vòng trong 12 giờ, $T = \qty{43200}{s}$, nên tốc độ góc của nó là \qty{1.454e-4}{rad/s}. Tốc độ góc này chỉ bằng một phần mười hai của kim phút. Nhìn từ phía trước, cả hai kim đều quay cùng chiều kim đồng hồ, nên cả hai vận tốc góc đều âm. Đầu kim phút dài \qty{0.15}{m} chỉ nhích đi với tốc độ \qty{0.26}{mm/s}.

::: figure fig:rot-clock {fig=s15-10-clock width=0.5}
Đồng hồ từ 12:00 tới 12:15. Trong cùng thời gian đó, kim phút quay được $\pi/2$ rad, còn kim giờ quay được $\pi/24$ rad. Hãy so sánh hai cung.
:::

## Tốc độ của một điểm

Hãy quay lại cái đĩa, quay được góc $\Delta\theta$ trong thời gian $\Delta t$. Một điểm cách trục quay một khoảng $r$ chuyển động trên cung có độ dài $s = r\,\Delta\theta$, theo @eq:rot-arc. Tốc độ của điểm bằng cung chia cho thời gian, $r\,\Delta\theta/\Delta t$, nên
$$ v = \omega r , $$ {#eq:rot-speed}
trong đó $\omega$ là tốc độ góc, tính bằng rad/s, và $v$ tính bằng m/s. Điểm cách trục xa gấp đôi thì chuyển động nhanh gấp đôi. Mỗi điểm chuyển động theo tiếp tuyến của đường tròn mà nó vạch ra, vuông góc với bán kính, @fig:rot-disc. Khi đĩa quay đều, vận tốc của điểm giữ nguyên độ lớn, nhưng hướng thay đổi liên tục. Vậy điểm đó vẫn có gia tốc, hướng vào tâm, và Tập S17 sẽ xét gia tốc này. Đây là câu trả lời cho câu hỏi ở @fig:rot-predict: hai điểm A và B có chung một vận tốc góc, nhưng điểm B trên vành chuyển động nhanh hơn.

::: example ex:rot-record (Đĩa hát trên máy hát)
Đĩa hát bán kính \qty{12}{cm} quay $33\frac13$ rpm, cùng chiều kim đồng hồ khi nhìn từ trên xuống. Tìm vận tốc góc của đĩa và tốc độ của một điểm ở mép đĩa.

Dữ kiện: $33\frac13$ vòng trong \qty{60}{s}; $r = \qty{0.12}{m}$.

Ước lượng: khoảng nửa vòng mỗi giây, tức khoảng \qty{3}{rad/s}. Khi đó mép đĩa chuyển động với tốc độ khoảng $3 \times 0{,}12$, gần \qty{0.4}{m/s}.

*Vận tốc góc.* Tần số là $f = 33\frac13/\qty{60}{s} = \qty{0.556}{Hz}$, nên theo @eq:rot-period
$$ \omega = 2\pi f = 2\pi \times \qty{0.556}{Hz} = \qty{3.49}{rad/s} . $$
Nhìn từ trên xuống, đĩa quay cùng chiều kim đồng hồ, nên $\omega = -\qty{3.49}{rad/s}$.

*Tốc độ ở mép đĩa.* Theo @eq:rot-speed, với tốc độ góc,
$$ v = \omega r = \qty{3.49}{rad/s} \times \qty{0.12}{m} = \qty{0.419}{m/s} , $$
hay \qty{0.42}{m/s} với hai chữ số có nghĩa.

Đơn vị: $\mathrm{rad/s} \times \mathrm{m} = \mathrm{m/s}$, vì radian là một tỉ số.

Kiểm tra: tại trục quay, $r = 0$ và điểm đứng yên. Ở nửa đường ra mép, tại \qty{0.06}{m}, tốc độ bằng một nửa, \qty{0.21}{m/s}. Một điểm ở mép đi hết chu vi $2\pi \times \qty{0.12}{m} = \qty{0.754}{m}$ trong một chu kì $T = 1/f = \qty{1.80}{s}$, và $\qty{0.754}{m}/\qty{1.80}{s} = \qty{0.419}{m/s}$.
:::

::: figure fig:rot-disc {fig=s15-10-disc width=0.6 interactive=rot-disc}
Đĩa hát của @ex:rot-record nhìn từ trên xuống, quay cùng chiều kim đồng hồ với tốc độ góc 3,49 rad/s. Các điểm cách trục 4, 8 và 12 cm chuyển động theo tiếp tuyến với tốc độ 0,14; 0,28 và 0,42 m/s. Hãy nhìn các mũi tên dài dần theo khoảng cách tới trục.
:::

Trong hình động của @fig:rot-disc, bạn có thể thay đổi tốc độ góc của đĩa và dời các điểm. Hãy quan sát mỗi tốc độ thay đổi theo @eq:rot-speed.

Cũng quy tắc này trả lời câu hỏi ở đầu chương. Ở 1200 rpm, thành lồng máy giặt, cách trục khoảng \qty{0.25}{m}, chuyển động với tốc độ $\qty{125.7}{rad/s} \times \qty{0.25}{m} \approx \qty{31}{m/s}$. Ở 1500 rpm, mũi khoan quay nhanh hơn, nhưng mép mũi khoan bán kính \qty{3}{mm} chỉ chuyển động với tốc độ $\qty{157}{rad/s} \times \qty{0.003}{m} \approx \qty{0.47}{m/s}$.

## Trái Đất quay

Trái Đất quay quanh trục mỗi ngày một vòng. Nhưng đó là ngày nào? Một ngày 24 giờ là thời gian từ trưa hôm nay tới trưa hôm sau, tức một vòng quay đo so với Mặt Trời. Trong thời gian đó, Trái Đất cũng đi được một đoạn trên quỹ đạo. Vì vậy Trái Đất phải quay hơn một vòng một chút mới lại đối diện Mặt Trời như cũ. Một vòng quay đo so với các ngôi sao kéo dài \qty{86164}{s}, ít hơn khoảng \qty{4}{min}. @ex:inr-earth-spin đã dùng thời gian này để tìm tốc độ ở xích đạo. Ở đây, vận tốc góc cho tốc độ đó chỉ trong một bước, và cho cả tốc độ ở các vĩ độ khác.

::: example ex:rot-equator (Mặt đất ở xích đạo và ở vĩ độ 60°)
Tìm tốc độ góc của Trái Đất, và tốc độ của mặt đất ở xích đạo và ở vĩ độ \qty{60}{°}.

Dữ kiện: $T = \qty{86164}{s}$; $R_E = \const{R_E}$; vĩ độ \qty{60}{°}.

Ước lượng: đường xích đạo dài khoảng \qty{4.0e7}{m}, quay hết một vòng trong khoảng \qty{9e4}{s}. Từ đó tốc độ vào khoảng \qty{450}{m/s}.

*Tốc độ góc.* Theo @eq:rot-period,
$$ \omega = \frac{2\pi}{T} = \frac{2\pi}{\qty{86164}{s}} = \qty{7.292e-5}{rad/s} . $$
Giá trị danh định do IERS công bố là \qty{7.292115e-5}{rad/s} [@petit2010, Table 1.1], trùng với kết quả trên tới bốn chữ số.

*Ở xích đạo.* Một điểm trên xích đạo đi trên đường tròn bán kính $R_E$. Theo @eq:rot-speed,
$$ v = \omega R_E = \qty{7.292e-5}{rad/s} \times \qty{6.378e6}{m} = \qty{465}{m/s} . $$

*Ở vĩ độ 60°.* Coi Trái Đất là một quả cầu. Một điểm ở vĩ độ \qty{60}{°} đi trên đường tròn nhỏ hơn, bán kính $r = R_E\cos\qty{60}{°}$, @fig:rot-earth. Hãy đặt máy tính ở chế độ độ khi tính cos này. Như trong bảng ở @sec:fan-sine-cosine, $\cos\qty{60}{°} = 0{,}500$, nên
$$ v = \omega R_E\cos\qty{60}{°} = \qty{7.292e-5}{rad/s} \times \qty{6.378e6}{m} \times 0.500 = \qty{233}{m/s} . $$

Đơn vị: $\mathrm{rad/s} \times \mathrm{m} = \mathrm{m/s}$; cos không có đơn vị.

Kiểm tra: ở cực, $\cos\qty{90}{°} = 0$, và mặt đất chỉ xoay tại chỗ, không có tốc độ. Ở vĩ độ \qty{30}{°}, tốc độ là \qty{403}{m/s}, nằm giữa hai giá trị trên. Nếu dùng ngày 24 giờ thay cho \qty{86164}{s}, tốc độ ở xích đạo sẽ là \qty{464}{m/s}, chỉ nhỏ hơn 0,3 phần trăm.
:::

::: figure fig:rot-earth {fig=s15-10-earth width=0.6}
Trái Đất cắt theo mặt phẳng chứa trục quay. Một điểm ở vĩ độ 30° hoặc 60° đi trên đường tròn nhỏ hơn so với một điểm trên xích đạo. Vì vậy điểm đó chuyển động chậm hơn. Hãy nhìn bán kính của mỗi đường tròn và tốc độ ghi bên cạnh.
:::

Mọi điểm trên Trái Đất có chung vận tốc góc, nhưng tốc độ khác nhau, từ \qty{465}{m/s} ở xích đạo tới không ở hai cực. Ta không cảm thấy tốc độ này, vì mặt đất, không khí và cơ thể ta đều có chung tốc độ đó. Math 3.0 trình bày radian và cung ở math3:S19, Chương 6. Ở trình độ đại học, vận tốc góc trở thành vectơ dọc theo trục quay, như ở Chương 2 và Chương 8 của Tập M1.

::: check chk:rot-angular-velocity
1. Bánh xe quay đều, được \qty{6.0}{rad} trong \qty{2.0}{s}. Tìm vận tốc góc của bánh xe.
2. Máy khoan quay ở 3000 rpm. Tìm tần số và tốc độ góc của máy khoan.
3. Tìm tốc độ góc của kim giây đồng hồ.
4. Một điểm cách trục của bánh xe \qty{0.30}{m}, và bánh xe quay với tốc độ góc \qty{4.0}{rad/s}. Tìm tốc độ của điểm đó.
5. Hai bạn nhỏ ngồi trên mâm quay ở sân chơi, một bạn cách trục \qty{1.0}{m}, một bạn cách trục \qty{2.0}{m}. So sánh vận tốc góc và tốc độ của hai bạn.
:::
