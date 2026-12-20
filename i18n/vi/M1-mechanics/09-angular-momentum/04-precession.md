---
title: Tuế sai
source: content/M1-mechanics/09-angular-momentum/04-precession.md
source_hash: "9915b10f"
translator: agent:m1ch09
reviewed_by: ""
---

Hãy trở lại với bánh xe ở @fig:predict-wheel. Khi bàn tay buông ra, bánh xe không rơi, và nó cũng không đung đưa xuống trên sợi dây như một con lắc. Trục gần như vẫn nằm ngang và quay chậm quanh sợi dây, trên một đường tròn nằm ngang. Đầu tự do của trục chuyển động sang ngang, vuông góc với lực kéo của trọng lực. Chuyển động quay chậm này của trục một vật đang quay là **tuế sai**. Một bánh xe quay nhanh trên một trục có thể hướng theo bất kì phương nào là một **con quay hồi chuyển**. Mục này tìm tốc độ tuế sai từ định lí mômen động lượng của Mục 9.1.

## Mômen lực làm L quay

Đặt điểm $O$ ở chỗ sợi dây giữ trục. Bánh xe có khối lượng $M$ và mômen quán tính $I$ đối với trục của nó, và nó quay với vận tốc góc $\omega$. Tâm bánh xe ở cách $O$ một khoảng $d$ dọc theo trục. Có hai lực tác dụng lên bánh xe: trọng lực $Mg$ đặt ở tâm và lực kéo của sợi dây đặt ở $O$. Lực kéo của sợi dây đặt ở $O$, nên nó không tạo ra mômen nào đối với $O$. Trọng lực tạo ra một mômen có độ lớn $Mgd$ đối với $O$. Mômen này nằm ngang và vuông góc với trục, như @fig:gyroscope-vectors cho thấy.

Bánh xe đối xứng quanh trục của nó, nên theo Mục 9.2 mômen động lượng riêng của nó là $\mathbf{L} = I\boldsymbol{\omega}$, dọc theo trục. Mục 9.1 đã cho thấy tác dụng của một mômen lực vuông góc với $\mathbf{L}$ (@fig:torque-changes-l). Nó làm $\mathbf{L}$ quay và không làm thay đổi độ lớn của $\mathbf{L}$.

::: derivation der:precession-rate (Tốc độ tuế sai)
Giả sử bánh xe quay nhanh, để mômen động lượng đối với $O$ chỉ là mômen động lượng riêng, có độ lớn $L = I\omega$. Trong một khoảng thời gian ngắn $\mathrm{d}t$, @eq:torque-angular-momentum-system thêm vào $\mathbf{L}$ một lượng
$$ \mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t . $$
Mômen lực nằm ngang và vuông góc với $\mathbf{L}$. Vì vậy $\mathrm{d}\mathbf{L}$ vuông góc với $\mathbf{L}$, và tới bậc nhất độ lớn của $\mathbf{L}$ không đổi. Đầu mút của $\mathbf{L}$ dịch sang ngang một đoạn $|\mathrm{d}\mathbf{L}| = Mgd\,\mathrm{d}t$, và $\mathbf{L}$ quay quanh phương thẳng đứng một góc
$$ \mathrm{d}\phi = \frac{|\mathrm{d}\mathbf{L}|}{L} = \frac{Mgd\,\mathrm{d}t}{I\omega} . $$
[Tốc độ tuế sai]{.idx key="tuế sai!tốc độ"} là $\Omega = \mathrm{d}\phi/\mathrm{d}t$:
$$ \Omega = \frac{Mgd}{I\omega} . $$ {#eq:precession-rate}
Mômen lực quay cùng với trục và luôn vuông góc với trục. Vì vậy bước trên lặp lại ở mỗi thời điểm, và trục quay với tốc độ không đổi $\Omega$.
:::

::: figure fig:gyroscope-vectors {fig=m1-09-gyroscope-vectors width=1 interactive=gyroscope-vectors}
Bánh xe ở @fig:predict-wheel sau khi bàn tay buông ra. (a) Nhìn từ bên cạnh: sợi dây kéo lên ở $O$, và trọng lực $Mg$ kéo xuống ở tâm bánh xe. Mômen lực $\boldsymbol{\tau}$ đối với $O$ hướng vào trong trang giấy. (b) Nhìn từ trên xuống: trong khoảng thời gian $\mathrm{d}t$ mômen lực thêm $\mathrm{d}\mathbf{L} = \boldsymbol{\tau}\,\mathrm{d}t$ vào đầu mút của $\mathbf{L}$, vuông góc với nó. Trục quay một góc $\mathrm{d}\phi$, và vị trí của trục ở thời điểm $t + \mathrm{d}t$ được vẽ nét đứt. Trên trang web bạn đặt tốc độ quay của bánh xe, và trục quay với tốc độ $\Omega$ của @eq:precession-rate.
:::

Từ @eq:precession-rate suy ra ba điều. Bánh xe quay càng nhanh thì tuế sai càng chậm, vì cùng một mômen lực làm một $\mathbf{L}$ dài hơn quay một góc nhỏ hơn. Một bánh xe nặng hơn hay một cánh tay đòn $d$ dài hơn cho tuế sai nhanh hơn. Và độ nghiêng của trục không làm thay đổi tốc độ tuế sai. Nếu trục hợp với phương thẳng đứng một góc $\theta$, mômen lực là $Mgd\sin\theta$, và phần của $\mathbf{L}$ quay là $L\sin\theta$, nên $\Omega$ vẫn như cũ.

Tại sao trục không rơi? Mômen lực không có thành phần thẳng đứng, nên theo @eq:torque-angular-momentum-system thành phần thẳng đứng của $\mathbf{L}$ không thể thay đổi. Lúc đầu thành phần này bằng không, nên $\mathbf{L}$ vẫn nằm ngang, và trục vẫn nằm ngang. Tâm bánh xe chuyển động trên một đường tròn nằm ngang bán kính $d$ và không có gia tốc theo phương thẳng đứng. Theo @eq:cm-motion hợp lực theo phương thẳng đứng tác dụng lên bánh xe bằng không, nên sợi dây kéo lên với lực $Mg$. Một lực kế lò xo trên sợi dây chỉ đúng toàn bộ trọng lượng của bánh xe. Sợi dây cũng nghiêng đi một chút, để tạo ra lực nằm ngang nhỏ $M\Omega^2 d$ giữ cho tâm đi trên đường tròn của nó.

## Điều kiện quay nhanh

Phép suy ra ở trên chỉ tính mômen động lượng riêng $I\omega$. Nhưng tuế sai cũng là một chuyển động quay. Bánh xe còn quay quanh phương thẳng đứng với tốc độ $\Omega$, và chuyển động quay này cũng có mômen động lượng, khoảng $I'\Omega$. Ở đây $I'$ là mômen quán tính của bánh xe đối với đường thẳng đứng đi qua $O$. Với một bánh xe, $I'$ và $I$ có cùng cỡ. Vì vậy phần mômen động lượng thêm vào là nhỏ khi $\Omega \ll \omega$. Kết hợp với @eq:precession-rate, điều kiện này là
$$ \frac{\Omega}{\omega} = \frac{Mgd}{I\omega^2} \ll 1 . $$
Nói cách khác, $I\omega^2$, hai lần động năng quay của bánh xe, phải lớn hơn nhiều so với $Mgd$, công mà trọng lực thực hiện nếu bánh xe rơi một đoạn $d$. @fig:precession-rate-vs-spin cho thấy $\Omega$ theo $\omega$ với bánh xe của ví dụ tiếp theo. Khi bánh xe quay nhanh, đường cong là một hyperbol. Khi bánh xe quay chậm, @eq:precession-rate không còn đúng: bánh xe rơi, lắc lư và đung đưa trên sợi dây.

::: figure fig:precession-rate-vs-spin {fig=m1-09-precession-rate-vs-spin width=0.9}
Tốc độ tuế sai $\Omega = Mgd/(I\omega)$ theo tốc độ quay $\omega$ của bánh xe đạp ở @ex:bicycle-wheel-precession. Đường cong là một hyperbol: tốc độ quay gấp đôi cho tốc độ tuế sai bằng một nửa. Trong vùng tô màu, $\Omega$ nhỏ hơn $\omega/10$, và công thức đúng. Khi tốc độ quay thấp hơn, công thức không còn đúng, nên ở đó đường cong được vẽ nét đứt. Chấm tròn là bánh xe của ví dụ, ở 10 vòng mỗi giây. Các chấm rỗng là tốc độ tuế sai trung bình từ một mô phỏng chuyển động đầy đủ, khi trục được buông ra nằm ngang và đứng yên. Tốc độ này bằng 0,69 lần $\Omega$ ở $\qty{5}{rad/s}$, 0,93 lần ở $\qty{10}{rad/s}$ và 0,98 lần ở mép vùng tô màu, $\qty{14.8}{rad/s}$. Từ $\qty{17.5}{rad/s}$ trở lên, nó sai khác $\Omega$ không quá 1 phần trăm.
:::

::: example ex:bicycle-wheel-precession (Tuế sai của một bánh xe đạp)
Một bánh xe đạp có khối lượng $M = \qty{2.0}{kg}$, phần lớn nằm ở vành và lốp. Bán kính quán tính của nó đối với trục là $\qty{0.30}{m}$. Nó quay với $f = \qty{10}{Hz}$, và tâm của nó ở cách sợi dây $d = \qty{0.20}{m}$. Tìm tốc độ tuế sai và thời gian để trục quay hết một vòng.

*Ước lượng.* $I \approx \qty{2}{kg}\times(\qty{0.3}{m})^2 \approx \qty{0.2}{kg m^2}$, $\omega \approx \qty{60}{rad/s}$, và $L \approx \qty{12}{kg m^2/s}$. Mômen lực vào khoảng $\qty{20}{N}\times\qty{0.2}{m} = \qty{4}{N m}$. Vậy $\Omega \approx \qty{0.3}{rad/s}$, và một vòng mất khoảng $\qty{20}{s}$.

*Lời giải.* Mômen quán tính là $I = M \times (\qty{0.30}{m})^2 = \qty{0.18}{kg m^2}$, và tốc độ quay là $\omega = 2\pi f = \qty{62.8}{rad/s}$. Vậy $L = I\omega = \qty{11.3}{kg m^2/s}$. Mômen của trọng lực là $Mgd = \qty{2.0}{kg}\times\const[3]{g_n}\times\qty{0.20}{m} = \qty{3.92}{N m}$. Theo @eq:precession-rate,
$$ \Omega = \frac{\qty{3.92}{N m}}{\qty{11.3}{kg m^2/s}} = \qty{0.347}{rad/s} , $$
và trục quay một vòng mất $2\pi/\Omega = \qty{18.1}{s}$.

*Kiểm tra.* $\Omega/\omega = 0{,}0055$, nên bánh xe quay nhanh và công thức đúng. Ở một vòng mỗi giây, $\omega$ nhỏ đi mười lần và $\Omega$ lớn lên mười lần. Khi đó tỉ số $\Omega/\omega$ vào khoảng một nửa. Lúc này công thức không còn đúng, và bánh xe rơi.
:::

## Chương động

Phép suy ra cũng giả sử rằng trục bắt đầu tuế sai ngay lập tức. Thực tế không phải vậy. Khi bạn buông trục đang đứng yên, bánh xe lúc đầu rơi xuống một chút, và tâm của nó có được một tốc độ nhỏ theo phương ngang. Sau đó trục nhấp nhô lên xuống theo những vòng nhỏ hay những điểm nhọn nhỏ và nhanh, chồng lên chuyển động tuế sai chậm, như @fig:nutation-path cho thấy. Sự gật gù này của trục là **chương động**. Khi bánh xe quay nhanh, sự nhấp nhô nhỏ và nhanh. Một mô phỏng chuyển động đầy đủ của bánh xe ở @ex:bicycle-wheel-precession cho các con số. Ở 10 vòng mỗi giây, trục chỉ hạ xuống $\qty{0.6}{\degree}$, nên tâm hạ xuống khoảng $\qty{2}{mm}$. Trục nhấp nhô với chu kỳ $2\pi I'/(I\omega) = \qty{0.094}{s}$, khoảng mười lần mỗi giây. Ở đây $I = \qty{0.18}{kg m^2}$ là mômen quán tính đối với trục bánh xe, và $I' = \qty{0.17}{kg m^2}$ là mômen quán tính đối với đường thẳng đứng đi qua $O$. Với tốc độ quay chậm hơn của @fig:nutation-path, $\qty{20}{rad/s}$, trục hạ xuống $\qty{5.85}{\degree}$ và nhấp nhô với chu kỳ $\qty{0.294}{s}$. Ma sát ở sợi dây và trong không khí làm tắt sự nhấp nhô trong vài giây, và còn lại chuyển động tuế sai đều của @eq:precession-rate. Lí thuyết đầy đủ của con quay nằm ở Tập M3.

::: figure fig:nutation-path {fig=m1-09-nutation-path width=0.9}
Đường đi của đầu tự do của trục với bánh xe ở @ex:bicycle-wheel-precession khi $\omega = \qty{20}{rad/s}$, từ một mô phỏng chuyển động đầy đủ. Các đồ thị cho thấy góc $\beta$ của trục so với phương ngang theo góc tuế sai $\phi$, trong $\qty{1.18}{s}$. (a) Trục được buông ra nằm ngang và đứng yên: nó hạ xuống $\qty{5.85}{\degree}$ rồi trở lên với chu kỳ $\qty{0.294}{s}$, và đường đi của nó có các điểm nhọn. (b) Trục được đẩy ngược chiều tuế sai: nó hạ xuống $\qty{11.6}{\degree}$, và đường đi của nó có các vòng. Các đường nét đứt chỉ mức trung bình. Trong cả hai trường hợp, đường đi trung bình chuyển động với tốc độ gần bằng $\Omega$. Mô phỏng không có ma sát, nên sự nhấp nhô không tắt dần.
:::

## Tuế sai của trục Trái Đất

[Trái Đất cũng là một con quay hồi chuyển]{.idx key="tuế sai!của trục Trái Đất"}. Trục của nó nghiêng $\qty{23.4}{°}$ so với đường thẳng vuông góc với mặt phẳng quỹ đạo. Chuyển động quay làm Trái Đất [phình ra ở xích đạo]{.idx key="phần phình ở xích đạo"}: bán kính ở đó lớn hơn bán kính ở hai cực $\qty{21}{km}$. Mặt Trời và Mặt Trăng kéo phần phình gần chúng mạnh hơn phần phình ở phía xa. Các lực kéo này tạo ra một mômen lực có xu hướng đưa mặt phẳng xích đạo về mặt phẳng quỹ đạo. Mômen lực vuông góc với $\mathbf{L}$, nên trục không dựng đứng lên. Nó tuế sai trên một hình nón có nửa góc ở đỉnh $\qty{23.4}{°}$, ngược chiều với chiều quay của Trái Đất, như @fig:earth-precession cho thấy. Mặt Trăng góp khoảng hai phần ba mômen lực, vì nó ở gần hơn nhiều.

[Tuế sai tổng quát]{.idx key="tuế sai tổng quát"} là $\qty{5028.796}{″}$ trong một thế kỉ Julius gồm $\qty{36525}{d}$ [@capitaine2003]. Như vậy là $\qty{50.288}{″}$ mỗi năm, nên một vòng đầy đủ $\qty{1296000}{″}$ mất khoảng $\qty{25800}{yr}$. Tốc độ tuế sai là $\Omega = \qty{7.73e-12}{rad/s}$. Với $L = \qty{5.86e33}{kg m^2/s}$ từ @ex:earth-spin-l, mômen lực trung bình là $\Omega L\sin\qty{23.4}{°} = \qty{1.8e22}{N m}$. Mômen lực này lớn, nhưng mômen động lượng của Trái Đất còn lớn hơn nhiều, nên trục quay chậm.

Hiện nay trục hướng cách sao Bắc Cực ([Polaris]{.idx}) chưa đến $\qty{1}{°}$. Khi trục chuyển động trên hình nón của nó, cực trời chuyển động trên một đường tròn giữa các ngôi sao. Khoảng $\qty{12000}{yr}$ nữa trục sẽ hướng gần sao Chức Nữ (Vega), một trong những ngôi sao sáng nhất của bầu trời phương bắc, và Vega sẽ là sao cực. Hipparchus phát hiện ra tuế sai vào khoảng năm 130 trước Công nguyên: ông so sánh vị trí các ngôi sao ở thời của ông với các ghi chép khoảng $\qty{150}{yr}$ trước đó.

::: figure fig:earth-precession {fig=m1-09-earth-precession width=1}
Tuế sai của trục Trái Đất, không theo tỉ lệ. Mặt Trời và Mặt Trăng kéo phần phình ở xích đạo. Mômen lực làm trục quay trên một hình nón có nửa góc ở đỉnh $\qty{23.4}{°}$ quanh đường thẳng vuông góc với quỹ đạo. Một vòng mất khoảng $\qty{25800}{yr}$. Cực bắc của bầu trời chuyển động trên một đường tròn giữa các ngôi sao: hiện nay nó ở gần sao Bắc Cực (Polaris), và khoảng $\qty{12000}{yr}$ nữa nó sẽ ở gần sao Chức Nữ (Vega).
:::
