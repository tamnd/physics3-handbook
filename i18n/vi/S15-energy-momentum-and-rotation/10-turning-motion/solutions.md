---
title: Lời giải
source: content/S15-energy-momentum-and-rotation/10-turning-motion/solutions.md
source_hash: "2ec61fab"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rot-ready
1. Chu vi là $2\pi r = 2\pi \times \qty{0.30}{m} = \qty{1.88}{m}$.
2. Người đi xe đạp đi được \qty{1200}{m} trong \qty{240}{s}, nên tốc độ trung bình là $\qty{1200}{m}/\qty{240}{s} = \qty{5.0}{m/s}$.
3. Thời gian là $t = (0 - \qty{12}{m/s})/(\qty{-3.0}{m/s^2}) = \qty{4.0}{s}$.
4. $\cos\qty{60}{°} = 0{,}5$. Góc đo bằng độ, nên máy tính phải để ở chế độ độ.
5. Mômen lực đo tác dụng làm quay của một lực, và đơn vị của nó là N m.
:::

::: answer chk:rot-angle
1. \qty{60}{°} bằng một phần sáu của một vòng $2\pi$ rad, nên nó bằng $\pi/3\ \mathrm{rad} = \qty{1.05}{rad}$.
2. Một radian bằng \qty{57.30}{°}, nên $\qty{3.0}{rad} = 3{,}0 \times \qty{57.30}{°} = \qty{172}{°}$.
3. Mỗi vòng là $2\pi$ rad, nên 4 vòng cho $8\pi\ \mathrm{rad} = \qty{25.1}{rad}$.
4. Theo @eq:rot-arc, $s = \qty{0.20}{m} \times 2{,}0 = \qty{0.40}{m}$. Cung tăng tỉ lệ với khoảng cách tới trục, nên điểm cách trục \qty{0.40}{m} đi xa gấp đôi, \qty{0.80}{m}.
5. Một phần tư vòng là $\pi/2$ rad, và nhìn từ trên xuống, nó cùng chiều kim đồng hồ. Vì vậy độ dịch chuyển góc là âm, $\Delta\theta = -\pi/2\ \mathrm{rad} = \qty{-1.57}{rad}$.
:::

::: answer chk:rot-angular-velocity
1. Theo @eq:rot-omega, $\omega = \qty{6.0}{rad}/\qty{2.0}{s} = \qty{3.0}{rad/s}$.
2. 3000 vòng trong \qty{60}{s} cho $f = \qty{50.0}{Hz}$, và theo @eq:rot-period, tốc độ góc là $2\pi f = \qty{314}{rad/s}$.
3. Kim giây quay một vòng trong \qty{60}{s}, nên tốc độ góc của nó là $2\pi/\qty{60}{s} = \qty{0.105}{rad/s}$. Nhìn từ phía trước, kim quay cùng chiều kim đồng hồ, nên vận tốc góc của nó là \qty{-0.105}{rad/s}.
4. Theo @eq:rot-speed, $v = \qty{4.0}{rad/s} \times \qty{0.30}{m} = \qty{1.2}{m/s}$.
5. Hai bạn nhỏ có cùng vận tốc góc, vì mọi điểm của mâm quay đều quay được cùng một góc trong cùng một thời gian. Theo $v = \omega r$, bạn cách trục \qty{2.0}{m} chuyển động nhanh gấp đôi bạn cách trục \qty{1.0}{m}.
:::

::: answer chk:rot-angular-acceleration
1. Theo @eq:rot-alpha, $\alpha = (\qty{8.0}{rad/s} - \qty{2.0}{rad/s})/\qty{3.0}{s} = \qty{2.0}{rad/s^2}$.
2. Theo @eq:rot-tangential, $a_t = \qty{2.0}{rad/s^2} \times \qty{0.25}{m} = \qty{0.50}{m/s^2}$.
3. Theo @eq:rot-omega-t, $\omega = 0 + \qty{4.0}{rad/s^2} \times \qty{5.0}{s} = \qty{20}{rad/s}$. Theo @eq:rot-theta-t, góc quay là $\frac{1}{2} \times \qty{4.0}{rad/s^2} \times (\qty{5.0}{s})^2 = \qty{50}{rad}$.
4. Thời gian không biết và cũng không cần tìm, nên dùng @eq:rot-omega2 với $\omega = 0$. Khi đó $\alpha = (0 - (\qty{30}{rad/s})^2)/(2 \times \qty{60}{rad}) = \qty{-7.5}{rad/s^2}$. Gia tốc góc âm vì bánh xe chậm dần, trong khi chiều quay của nó được lấy là dương.
5. Cả hai đều âm: chuyển động quay cùng chiều kim đồng hồ có $\omega < 0$, và khi quay nhanh dần thì $\alpha$ cùng dấu với $\omega$.
:::

::: answer chk:rot-gyroscope-lab
1. Với điện thoại đặt ngửa, chuyển động quay cùng chiều kim đồng hồ khi nhìn từ trên xuống là âm. Theo @eq:rot-period, 45 rpm là $2\pi \times 45/\qty{60}{s} = \qty{4.71}{rad/s}$, nên $\omega_z = \qty{-4.71}{rad/s}$.
2. Hai mươi vòng là $2\pi \times 20$ rad, nên $\omega = 2\pi \times 20/\qty{27.0}{s} = \qty{4.65}{rad/s}$.
3. Điện thoại ở xa trục cần gia tốc hướng vào tâm, và ma sát có thể không đủ, nên điện thoại có thể trượt. Ở tâm, điện thoại hầu như không cần gia tốc nào. Con quay hồi chuyển đọc cùng một $\omega$ ở bất kì chỗ nào trên bàn xoay, nên ta không mất gì cả.
4. Theo @eq:rot-alpha, $\alpha = (0 - \qty{3.6}{rad/s})/\qty{18}{s} = \qty{-0.20}{rad/s^2}$. Theo @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{3.6}{rad/s} \times \qty{18}{s} = \qty{32.4}{rad}$, tức là $32{,}4/2\pi = 5{,}2$ vòng.
5. Đó là độ lệch của con quay hồi chuyển. Lấy trung bình các số đọc khi đứng yên, rồi lấy mọi số đọc của lần đo trừ đi trung bình đó.
:::

## Bài tập

::: answer exr:rot-both-ways
(a) $\pi/6\ \mathrm{rad} = \qty{0.524}{rad}$ và $3\pi/2\ \mathrm{rad} = \qty{4.71}{rad}$; (b) \qty{14.3}{°} và \qty{286}{°}. (c) Đặt vừa sáu đoạn trọn vẹn, và còn dư \qty{0.283}{rad}, tức \qty{16.2}{°}; (d) trên mọi đường tròn, một đoạn dây ứng với góc \qty{1}{rad}.
:::

::: solution exr:rot-both-ways
(a) Một vòng là \qty{360}{°} hay $2\pi$ rad, @eq:rot-turn, nên một độ bằng $\pi/180$ rad. Khi đó $\qty{30}{°} = 30\pi/180\ \mathrm{rad} = \pi/6\ \mathrm{rad} = \qty{0.524}{rad}$, và $\qty{270}{°} = 3\pi/2\ \mathrm{rad} = \qty{4.71}{rad}$.

(b) Một radian bằng $\qty{180}{°}/\pi = \qty{57.30}{°}$, nên \qty{0.25}{rad} bằng \qty{14.3}{°}, và \qty{5.0}{rad} bằng \qty{286}{°}, ít hơn một vòng một chút.

(c) Mỗi đoạn dây dài bằng bán kính, nên theo @eq:rot-radian, mỗi đoạn ứng với góc \qty{1}{rad}. Cả đường tròn là $2\pi = 6{,}28$ rad, nên đặt vừa sáu đoạn trọn vẹn và còn dư $2\pi - 6 = \qty{0.283}{rad}$. Theo độ, góc dư là $0{,}283 \times \qty{57.30}{°} = \qty{16.2}{°}$. Kiểm tra: sáu đoạn phủ $6 \times \qty{57.30}{°} = \qty{343.8}{°}$, và $\qty{360}{°} - \qty{343.8}{°} = \qty{16.2}{°}$.

(d) Góc ứng với một đoạn dây bằng chiều dài đoạn dây chia cho bán kính. Tỉ số này bằng 1 với đồng xu cũng như với bánh xe. Chu vi $2\pi r$ luôn chứa $2\pi$ đoạn như vậy, dù đường tròn lớn hay nhỏ.
:::

::: answer exr:rot-measuring-wheel
(a) \qty{0.999}{m}; (b) $\Delta\theta = \qty{-75.5}{rad}$, tức là 12,0 vòng cùng chiều kim đồng hồ; (c) Bộ đếm chỉ \qty{51.3}{m}, thừa khoảng \qty{1.3}{m}, hay 2,6 phần trăm.
:::

::: solution exr:rot-measuring-wheel
(a) Trong một vòng, một điểm trên lốp đi được một quãng bằng chu vi, $2\pi r = 2\pi \times \qty{0.159}{m} = \qty{0.999}{m}$. Bánh xe không trượt, nên mỗi vòng nó lăn được đúng quãng đường này. Nhà sản xuất chọn bán kính sao cho mỗi vòng gần đúng bằng một mét.

(b) Nhìn từ phía như trong hình, bánh xe lăn sang phải, trong khi điểm thấp nhất của nó tựa trên sàn. Vì vậy đỉnh bánh xe đi sang phải, và bánh xe quay cùng chiều kim đồng hồ. Khi lăn được \qty{12.0}{m}, lốp trải một cung dài \qty{12.0}{m} trên sàn. Theo @eq:rot-radian, độ lớn của góc là $\qty{12.0}{m}/\qty{0.159}{m} = \qty{75.5}{rad}$. Bánh xe quay cùng chiều kim đồng hồ, nên $\Delta\theta = \qty{-75.5}{rad}$, tức là $75{,}5/2\pi = 12{,}0$ vòng.

(c) Bánh xe mòn mỗi vòng chỉ lăn được $2\pi \times \qty{0.155}{m} = \qty{0.974}{m}$, nên trên quãng đường thật \qty{50.0}{m}, nó quay nhiều vòng hơn. Bộ đếm cộng \qty{0.999}{m} cho mỗi vòng, nên sau 51,3 vòng, nó chỉ $\qty{50.0}{m} \times \qty{0.159}{m}/\qty{0.155}{m} = \qty{51.3}{m}$. Số đọc thừa khoảng \qty{1.3}{m}, theo thừa số $0{,}159/0{,}155 = 1{,}026$, tức 2,6 phần trăm. Bánh xe mòn luôn cho số đọc quá lớn, với cùng một tỉ lệ trên mọi chiều dài.
:::

::: answer exr:rot-drum
(a) $f = \qty{23.3}{Hz}$, $T = \qty{0.0429}{s}$ và $\omega = \qty{-147}{rad/s}$; (b) \qty{36.7}{m/s}, hay \qty{132}{km/h}; (c) \qty{1.31}{m/s}, chỉ bằng 1/28 tốc độ ở câu (b).
:::

::: solution exr:rot-drum
(a) Lồng quay 1400 vòng trong \qty{60}{s}, nên $f = 1400/\qty{60}{s} = \qty{23.3}{Hz}$ và chu kì là $T = 1/f = \qty{0.0429}{s}$. Theo @eq:rot-period, tốc độ góc là $2\pi f = \qty{146.61}{rad/s}$. Nhìn từ phía trước, lồng quay cùng chiều kim đồng hồ, nên lấy ba chữ số có nghĩa, $\omega = \qty{-147}{rad/s}$.

(b) Theo @eq:rot-speed, thành lồng chuyển động với tốc độ $\qty{146.61}{rad/s} \times \qty{0.250}{m} = \qty{36.7}{m/s}$. Nhân với 3,6, ta được \qty{132}{km/h}, bằng tốc độ của ô tô trên đường cao tốc. Tốc độ của một điểm không cần dấu: nó như nhau dù vật quay theo chiều nào.

(c) Ở 50 rpm, $\omega = 2\pi \times 50/\qty{60}{s} = \qty{5.24}{rad/s}$, và thành lồng chuyển động với tốc độ $\qty{5.24}{rad/s} \times \qty{0.250}{m} = \qty{1.31}{m/s}$. Tốc độ tỉ lệ với số vòng quay mỗi phút. Vì $1400/50 = 28$, tốc độ của thành lồng chỉ bằng 1/28 tốc độ ở câu (b).
:::

::: answer exr:rot-earth-orbit
(a) \qty{1.99e-7}{rad/s}; (b) khoảng \qty{30}{km/s}; (c) nhanh gấp khoảng 64 lần mặt đất ở xích đạo. (d) Đường thẳng quay được \qty{0.0172}{rad}, tức khoảng \qty{1}{°}. Trái Đất cần thêm \qty{236}{s}, khoảng 4 phút, để tự quay thêm góc này. Đó là chênh lệch giữa ngày Mặt Trời và ngày sao (một vòng tự quay so với các ngôi sao).
:::

::: solution exr:rot-earth-orbit
Ước lượng: quỹ đạo dài khoảng $2\pi \times \qty{1.5e11}{m} \approx \qty{9e11}{m}$, và một năm khoảng \qty{3e7}{s}. Vậy Trái Đất chuyển động với tốc độ khoảng \qty{3e4}{m/s}.

(a) Một vòng mất $T = 365{,}25 \times \qty{86400}{s} = \qty{3.156e7}{s}$. Theo @eq:rot-period, $\omega = 2\pi/T = \qty{1.991e-7}{rad/s}$. Vận tốc góc dương, vì nhìn từ phía trên cực bắc, đường thẳng quay ngược chiều kim đồng hồ.

(b) Theo @eq:rot-speed, $v = \qty{1.991e-7}{rad/s} \times \qty{1.50e11}{m} = \qty{2.99e4}{m/s}$, khoảng \qty{30}{km/s}, đúng như ước lượng.

(c) Tỉ số là $\qty{2.99e4}{m/s} / \qty{465}{m/s} = 64$. Vận tốc góc trên quỹ đạo chỉ bằng 1/366 vận tốc góc tự quay, nhưng bán kính quỹ đạo lớn hơn rất nhiều.

(d) Trong một ngày, đường thẳng quay được $2\pi/365{,}25 = \qty{0.0172}{rad}$, tức \qty{0.99}{°}, khoảng một độ. Trái Đất tự quay với vận tốc góc \qty{7.292e-5}{rad/s}, nên cần $\qty{0.0172}{rad}/\qty{7.292e-5}{rad/s} = \qty{236}{s}$ để quay thêm góc này. Sau một vòng tự quay, Mặt Trời chưa trở lại đúng chỗ cũ trên bầu trời, nên Trái Đất phải quay thêm khoảng 4 phút. Vì thế ngày sao \qty{86164}{s} ở @ex:rot-equator ngắn hơn ngày Mặt Trời \qty{86400}{s}.
:::

::: answer exr:rot-potter
(a) \qty{9.4}{rad/s} và \qty{2.4}{rad/s^2}; (b) \qty{19}{rad}, tức 3,0 vòng; (c) \qty{1.4}{m/s} và \qty{0.35}{m/s^2}.
:::

::: solution exr:rot-potter
(a) 90 rpm là 1,5 vòng mỗi giây, nên theo @eq:rot-period, vận tốc góc lúc cuối là $2\pi \times \qty{1.5}{Hz} = \qty{9.425}{rad/s}$. Vận tốc góc dương, vì nhìn từ trên xuống, bàn xoay quay ngược chiều kim đồng hồ. Theo @eq:rot-omega-t với $\omega_0 = 0$, $\alpha = \qty{9.425}{rad/s}/\qty{4.0}{s} = \qty{2.356}{rad/s^2}$. Lấy hai chữ số có nghĩa như số liệu, $\omega = \qty{9.4}{rad/s}$ và $\alpha = \qty{2.4}{rad/s^2}$.

(b) Theo @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2}(0 + \qty{9.425}{rad/s}) \times \qty{4.0}{s} = \qty{18.85}{rad}$, khoảng \qty{19}{rad}. Chia cho $2\pi$, ta được 3,0 vòng. Kiểm tra: trung bình bàn xoay quay 45 rpm, tức 0,75 vòng mỗi giây, nên quay được 3,0 vòng trong \qty{4.0}{s}.

(c) Theo @eq:rot-speed, lúc cuối vành có tốc độ $\qty{9.425}{rad/s} \times \qty{0.15}{m} = \qty{1.414}{m/s}$, tức \qty{1.4}{m/s}. Theo @eq:rot-tangential, $a_t = \qty{2.356}{rad/s^2} \times \qty{0.15}{m} = \qty{0.35}{m/s^2}$. Kiểm tra: vành tăng tốc đều từ trạng thái nghỉ tới \qty{1.414}{m/s} trong \qty{4.0}{s}, và ta cũng có $\qty{1.414}{m/s}/\qty{4.0}{s} = \qty{0.35}{m/s^2}$.
:::

::: answer exr:rot-centrifuge
(a) \qty{628}{rad/s}, tức 6000 rpm; (b) \qty{-62.8}{rad/s^2}; (c) \qty{50.3}{m/s} và \qty{-5.03}{m/s^2}; (d) 5,00 vòng, trong \qty{1.00}{s}.
:::

::: hint exr:rot-centrifuge
Đề bài không cho vận tốc góc lúc đầu, cũng không cho gia tốc góc. Vì vậy hãy bắt đầu với @eq:rot-theta-mean, trong đó vận tốc góc lúc cuối bằng không. Với câu (d), dùng @eq:rot-omega2 với $\omega = 0$. Từ đó, xem góc quay tới khi dừng tăng theo vận tốc góc lúc đầu như thế nào.
:::

::: solution exr:rot-centrifuge
(a) Rôto quay được $500 \times 2\pi\ \mathrm{rad} = \qty{3141.6}{rad}$. Vận tốc góc giảm đều về không, nên theo @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2}\omega_0 t$. Khi đó $\omega_0 = 2\Delta\theta/t = 2 \times \qty{3141.6}{rad}/\qty{10.0}{s} = \qty{628.3}{rad/s}$, khoảng \qty{628}{rad/s}. Đó là $628{,}3/2\pi = 100$ vòng mỗi giây, tức 6000 rpm. Kiểm tra: với vận tốc góc trung bình bằng một nửa, 50 vòng mỗi giây trong \qty{10.0}{s} cho 500 vòng.

(b) Theo @eq:rot-omega-t, $\alpha = (0 - \qty{628.3}{rad/s})/\qty{10.0}{s} = \qty{-62.83}{rad/s^2}$, khoảng \qty{-62.8}{rad/s^2}. Gia tốc góc âm vì nó làm chậm một chuyển động quay ngược chiều kim đồng hồ.

(c) Theo @eq:rot-speed, lúc đầu đáy ống nghiệm có tốc độ $\qty{628.3}{rad/s} \times \qty{0.080}{m} = \qty{50.3}{m/s}$. Theo @eq:rot-tangential, gia tốc tiếp tuyến của nó là $\qty{-62.83}{rad/s^2} \times \qty{0.080}{m} = \qty{-5.03}{m/s^2}$.

(d) Với $\omega = 0$, @eq:rot-omega2 cho góc quay tới khi dừng là $\omega_0^2/(2|\alpha|)$. Vậy góc này tăng theo bình phương của vận tốc góc lúc đầu. Tốc độ 600 rpm chỉ bằng 1/10 của 6000 rpm, nên rôto chỉ còn quay được 1/100 của góc, tức $500/100 = 5{,}00$ vòng. Thời gian tới khi dừng tăng tỉ lệ với vận tốc góc lúc đầu, nên số vòng này mất $\qty{10.0}{s}/10 = \qty{1.00}{s}$. Kiểm tra: 600 rpm là 10 vòng mỗi giây. Với vận tốc góc trung bình bằng một nửa, rôto quay được 5,00 vòng trong \qty{1.00}{s}.
:::

::: answer exr:rot-spin-data
(a) Có, vì các điểm nằm gần một đường thẳng. (b) Khoảng \qty{-0.46}{rad/s^2}. (c) Bánh xe dừng sau khoảng \qty{26}{s}, sau khoảng 25 vòng. (d) Lực cản của không khí giảm khi tốc độ nhỏ, nên sự chậm dần có thể thay đổi.
:::

::: solution exr:rot-spin-data
(a) Sau mỗi bước \qty{2.0}{s}, số đọc giảm 1,1; 0,8; 0,9; 1,0 và \qty{0.8}{rad/s}. Các bước giảm này gần bằng nhau, nên các điểm nằm gần một đường thẳng, và gia tốc góc gần như không đổi. Độ phân tán khoảng \qty{0.1}{rad/s} là nhiễu của các số đọc.

(b) Gia tốc góc là độ dốc của đường thẳng, @sec:rot-angular-acceleration. Đường thẳng bình phương tối thiểu bắt đầu ở \qty{12.02}{rad/s} và có độ dốc \qty{-0.457}{rad/s^2}. Hai điểm đầu và cuối cũng cho $(\qty{7.5}{rad/s} - \qty{12.1}{rad/s})/\qty{10.0}{s} = \qty{-0.46}{rad/s^2}$. Đường thẳng vẽ bằng mắt có thể cho độ dốc trong khoảng từ \qty{-0.43}{rad/s^2} tới \qty{-0.49}{rad/s^2}. Dấu là âm, vì bánh xe chậm dần trong khi quay ngược chiều kim đồng hồ.

(c) Với $\omega = 0$, @eq:rot-omega-t cho $t = (0 - \qty{12.02}{rad/s})/(\qty{-0.457}{rad/s^2}) = \qty{26.3}{s}$, khoảng \qty{26}{s}. Theo @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{12.02}{rad/s} \times \qty{26.3}{s} = \qty{158}{rad}$. Chia cho $2\pi$, ta được khoảng 25 vòng.

(d) Dự đoán này đi xa ra ngoài khoảng của các số đọc, từ \qty{10}{s} tới \qty{26}{s}. Lực cản của không khí lên nan hoa và lốp giảm khi bánh xe chậm lại. Ma sát trong ổ trục cũng có thể thay đổi. Vì vậy độ lớn của gia tốc góc có thể giảm khi tốc độ nhỏ. Khi đó bánh xe có thể quay lâu hơn đường thẳng cho thấy. Các số đọc tới tận lúc dừng sẽ kiểm tra được đường thẳng này.
:::

::: answer exr:rot-half-stop
(a) Vận tốc góc trung bình là $3\omega_0/4$ trong nửa đầu và $\omega_0/4$ trong nửa sau. (b) Các diện tích là $3\omega_0 t/8$ và $\omega_0 t/8$, và cái quạt quay 60 vòng và 20 vòng. (c) Phần tư cuối chứa $\omega_0 t/32$ trong cả góc $\omega_0 t/2$. (d) Ô tô đi được ba phần tư quãng đường hãm phanh trong nửa đầu của thời gian hãm phanh.
:::

::: hint exr:rot-half-stop
Ở giữa khoảng thời gian, vận tốc góc bằng $\omega_0/2$. Vậy hãy dùng @eq:rot-theta-mean cho riêng từng nửa.
:::

::: solution exr:rot-half-stop
(a) Vận tốc góc giảm đều, nên tại thời điểm $t/2$, nó bằng $\omega_0/2$. Theo @eq:rot-theta-mean, nửa đầu cho $\Delta\theta_1 = \frac{1}{2}(\omega_0 + \omega_0/2) \times t/2 = 3\omega_0 t/8$. Nửa sau cho $\Delta\theta_2 = \frac{1}{2}(\omega_0/2 + 0) \times t/2 = \omega_0 t/8$. Vậy $\Delta\theta_1 = 3\Delta\theta_2$, dù $\omega_0$ và $t$ có giá trị nào.

(b) Đồ thị của $\omega$ theo thời gian là một đoạn thẳng đi xuống từ $\omega_0$ tới không tại thời điểm $t$. Diện tích dưới đồ thị là góc quay. Nửa sau là một tam giác có đáy $t/2$ và chiều cao $\omega_0/2$, với diện tích $\omega_0 t/8$. Cả tam giác có diện tích $\omega_0 t/2$, nên nửa đầu chứa $\omega_0 t/2 - \omega_0 t/8 = 3\omega_0 t/8$. Cái quạt ở @ex:rot-fan quay 80 vòng, với 60 vòng trong \qty{4.0}{s} đầu và 20 vòng trong \qty{4.0}{s} cuối, và $60 = 3 \times 20$.

(c) Trong phần tư cuối của khoảng thời gian, $\omega$ giảm từ $\omega_0/4$ về không trong thời gian $t/4$. Góc quay là $\frac{1}{2} \times \omega_0/4 \times t/4 = \omega_0 t/32$. Cả góc là $\omega_0 t/2$, nên phần tư cuối chứa $(\omega_0 t/32)/(\omega_0 t/2) = 1/16$ của cả góc. Với cái quạt, đó là $80/16 = 5{,}0$ vòng trong \qty{2.0}{s} cuối. Kiểm tra: tại \qty{6.0}{s}, quạt quay với tốc độ góc \qty{31.4}{rad/s}, và $\frac{1}{2} \times \qty{31.4}{rad/s} \times \qty{2.0}{s} = \qty{31.4}{rad}$, tức 5,0 vòng.

(d) Ô tô hãm phanh đều cũng tuân theo các quy luật đó, với $x$ thay cho $\theta$ và $v$ thay cho $\omega$, @tbl:rot-twins. Vì vậy nó đi được ba phần tư quãng đường hãm phanh trong nửa đầu của thời gian hãm phanh. Trong nửa sau, xe đi chậm, và chỉ đi được một phần tư.
:::

::: answer exr:rot-chair-data
(a) $\alpha = \qty{-0.500}{rad/s^2}$, nên ghế chậm dần. (b) Vào khoảng \qty{6.0}{s}. (c) Khoảng 1,44 vòng. (d) Độ giảm trong mỗi giây đều gần bằng \qty{0.5}{rad/s}.
:::

::: solution exr:rot-chair-data
(a) Theo @eq:rot-alpha, $\alpha = (\qty{0.51}{rad/s} - \qty{3.01}{rad/s})/\qty{5.0}{s} = \qty{-0.500}{rad/s^2}$. Dấu của nó khác dấu của $\omega$, nên ghế chậm dần (@sec:rot-angular-acceleration).

(b) Theo @eq:rot-omega-t với $\omega = 0$, ghế dừng tại $t = \qty{3.01}{rad/s}/\qty{0.500}{rad/s^2} = \qty{6.02}{s}$, khoảng \qty{6.0}{s}.

(c) Theo @eq:rot-theta-mean, $\Delta\theta = \frac{1}{2} \times \qty{3.01}{rad/s} \times \qty{6.02}{s} = \qty{9.06}{rad}$. Chia cho $2\pi$, ta được 1,44 vòng.

(d) Trong mỗi giây, $\omega$ giảm 0,55; 0,41; 0,54; 0,48 và \qty{0.52}{rad/s}. Các độ giảm này phân tán quanh một giá trị, nên các điểm nằm gần một đường thẳng. Đường thẳng khớp với cả sáu điểm cho \qty{-0.495}{rad/s^2}, \qty{3.00}{rad/s}, thời điểm dừng \qty{6.06}{s} và 1,45 vòng. Hai cách cho kết quả khớp nhau trong phạm vi độ phân tán.
:::

::: answer exr:rot-phone-grip
(a) Có: đồng xu cần \qty{3.11}{m/s^2}, lớn hơn \qty{2.94}{m/s^2}. (b) Khoảng \qty{0.13}{m}. (c) Khoảng \qty{0.24}{m}, xa hơn mép đĩa hát ở \qty{0.15}{m}. (d) \qty{1.33}{m/s^2}, nhưng $\mu_s$ không chắc chắn và mâm đĩa bị giật.
:::

::: solution exr:rot-phone-grip
(a) Theo @eq:rot-period, 45 rpm là \qty{4.71}{rad/s}, và $\omega^2 = \qty{22.2}{s^{-2}}$. Ở \qty{0.14}{m}, đồng xu cần $\qty{22.2}{s^{-2}} \times \qty{0.14}{m} = \qty{3.11}{m/s^2}$. Ma sát cho được nhiều nhất $0{,}30 \times \qty{9.81}{m/s^2} = \qty{2.94}{m/s^2}$. Vì vậy đồng xu trượt.

(b) Đồng xu nằm yên khi $\omega^2 d \le \mu_s \const{g}$. Vậy $d \le \qty{2.94}{m/s^2}/\qty{22.2}{s^{-2}} = \qty{0.13}{m}$.

(c) Ở $33\frac13$ rpm, $\omega = \qty{3.49}{rad/s}$ và $\omega^2 = \qty{12.2}{s^{-2}}$. Khi đó $d \le \qty{2.94}{m/s^2}/\qty{12.2}{s^{-2}} = \qty{0.24}{m}$. Giá trị này lớn hơn \qty{0.15}{m}, nên đồng xu nằm yên ở bất kì chỗ nào trên đĩa hát.

(d) Ở \qty{0.06}{m}, điện thoại cần $\qty{22.2}{s^{-2}} \times \qty{0.06}{m} = \qty{1.33}{m/s^2}$, nhỏ hơn nhiều so với \qty{2.94}{m/s^2}. Dù vậy vẫn phải dán điện thoại. Giá trị của $\mu_s$ không chắc chắn, vì bụi hay một ốp lưng trơn có thể làm nó nhỏ đi. Mâm đĩa cũng bị giật khi khởi động. Điện thoại bị trượt sẽ cho số đọc sai.
:::

::: answer exr:rot-slow-record
(a) 43,9 rpm. (b) 2,4 phần trăm. (c) \qty{27.32}{s} và \qty{26.67}{s}. Có, chênh lệch \qty{0.65}{s} lớn gấp khoảng ba lần sai số khoảng \qty{0.2}{s}.
:::

::: solution exr:rot-slow-record
(a) Số đọc âm vì nhìn từ trên xuống, máy hát quay cùng chiều kim đồng hồ. Tốc độ quay là $\qty{4.60}{rad/s} \times \qty{60}{s}/2\pi = 43{,}9$ vòng mỗi phút, tức 43,9 rpm.

(b) Máy hát chậm đi $(45 - 43{,}9)/45$, tức 2,4 phần trăm.

(c) Hai mươi vòng là $2\pi \times 20$ rad. Ở \qty{4.60}{rad/s}, chúng mất $2\pi \times 20/\qty{4.60}{rad/s} = \qty{27.32}{s}$. Ở 45 rpm, chúng mất $20 \times \qty{60}{s}/45 = \qty{26.67}{s}$. Chênh lệch là \qty{0.65}{s}. Bấm đồng hồ muộn lúc đầu và sớm lúc cuối, mỗi lần khoảng \qty{0.1}{s}, làm khoảng thời gian sai khoảng \qty{0.2}{s}. Chênh lệch lớn gấp khoảng ba lần sai số này, nên đồng hồ bấm giờ cho thấy được nó.
:::

::: answer exr:rot-offset
(a) Mọi số đọc đều tăng thêm cùng một lượng, nên độ dốc giữ nguyên. (b) Muộn hơn \qty{0.25}{s}, tại \qty{21.25}{s}. (c) 7,19 vòng, nhiều quá khoảng 2,4 phần trăm. (d) Chúng nằm ngang ở \qty{0.05}{rad/s}, không phải ở không.
:::

::: hint exr:rot-offset
Viết mỗi số đọc thô bằng số đọc thật cộng \qty{0.05}{rad/s}, rồi thay vào @eq:rot-omega-t.
:::

::: solution exr:rot-offset
(a) Các số đọc thật tuân theo $\omega = \omega_0 + \alpha t$. Mỗi số đọc thô bằng $\omega_0 + \alpha t + \qty{0.05}{rad/s}$. Đây là một đường thẳng có cùng độ dốc $\alpha$, với giá trị lúc đầu là $\omega_0 + \qty{0.05}{rad/s}$. Vì vậy phép khớp cho cùng giá trị $\alpha = \qty{-0.200}{rad/s^2}$.

(b) Đường thẳng mới bắt đầu ở \qty{4.25}{rad/s}. Nó về tới không tại $t = \qty{4.25}{rad/s}/\qty{0.200}{rad/s^2} = \qty{21.25}{s}$. Đường thẳng thật về tới không tại \qty{21.0}{s}. Chênh lệch là $\qty{0.05}{rad/s}/\qty{0.200}{rad/s^2} = \qty{0.25}{s}$, bằng độ lệch chia cho độ lớn của $\alpha$.

(c) Theo @eq:rot-theta-mean, góc quay mới là $\frac{1}{2} \times \qty{4.25}{rad/s} \times \qty{21.25}{s} = \qty{45.2}{rad}$, tức 7,19 vòng. Góc thật là \qty{44.1}{rad}, tức 7,02 vòng. Độ lệch làm góc tăng thêm khoảng 2,4 phần trăm.

(d) Sau thời điểm dừng thật, các số đọc thô giữ ở \qty{0.05}{rad/s}. Đồ thị nằm ngang phía trên không và không bao giờ về tới không. Đoạn nằm ngang này cho thấy độ lệch, và nó cho một cách thứ hai để tìm độ lệch.
:::

::: answer exr:rot-mis-speeds
(a) Cả hai đều \qty{3.0}{rad/s}. (b) \qty{0.30}{m/s} và \qty{0.60}{m/s}. (c) \qty{2.09}{s}, với \qty{0.628}{m} và \qty{1.26}{m}.
:::

::: solution exr:rot-mis-speeds
(a) Mâm xoay quay như một vật, nên cả hai cốc đều có vận tốc góc của mâm, \qty{3.0}{rad/s} (@sec:rot-angular-velocity).

(b) Theo @eq:rot-speed, cốc ở gần chuyển động với tốc độ $\qty{3.0}{rad/s} \times \qty{0.10}{m} = \qty{0.30}{m/s}$. Cốc ở xa chuyển động với tốc độ $\qty{3.0}{rad/s} \times \qty{0.20}{m} = \qty{0.60}{m/s}$.

(c) Theo @eq:rot-period, một vòng mất $T = 2\pi/\qty{3.0}{rad/s} = \qty{2.09}{s}$. Trong thời gian đó, cốc ở gần đi được $2\pi \times \qty{0.10}{m} = \qty{0.628}{m}$, còn cốc ở xa đi được \qty{1.26}{m}. Người bạn nói đúng rằng hai cốc cùng nhau quay tròn, với một vận tốc góc và một chu kì. Nhưng cốc ở xa đi được quãng đường gấp đôi trong cùng thời gian, nên nó chuyển động nhanh gấp đôi.
:::

::: answer exr:rot-mis-radian
(a) Cả hai đều là \qty{1.5}{rad}, tức \qty{85.9}{°}. (b) Vẫn là \qty{1.5}{rad}. (c) \qty{3.5}{m}, tức \qty{350}{cm}.
:::

::: solution exr:rot-mis-radian
(a) Theo @eq:rot-radian, cái vòng cho $\theta = \qty{1.5}{m}/\qty{1.0}{m} = \qty{1.5}{rad}$. Đường tròn lớn cho $\qty{1.5}{km}/\qty{1.0}{km} = \qty{1.5}{rad}$. Theo độ, dùng @eq:rot-turn, mỗi góc là $1{,}5 \times \qty{180}{°}/\pi = \qty{85.9}{°}$.

(b) Cái vòng có cung \qty{0.0015}{km} và bán kính \qty{0.0010}{km}. Tỉ số của chúng vẫn là 1,5, nên góc là \qty{1.5}{rad}. Radian là một độ dài chia cho một độ dài, nên đơn vị độ dài bị triệt tiêu.

(c) Theo @eq:rot-arc, $s = \qty{0.35}{m} \times 10 = \qty{3.5}{m}$. Theo xentimét, $s = \qty{35}{cm} \times 10 = \qty{350}{cm}$. Radian là một tỉ số, nên cung mang đơn vị của bán kính. Cung lớn hơn mà người bạn thấy đến từ bán kính lớn hơn, không phải từ một radian lớn hơn.
:::
