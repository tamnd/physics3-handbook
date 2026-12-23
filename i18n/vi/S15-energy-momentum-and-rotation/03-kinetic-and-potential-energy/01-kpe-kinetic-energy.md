---
title: Động năng
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/01-kpe-kinetic-energy.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Vật đang chuyển động có thể thực hiện công lên vật mà nó gặp. Cái búa đóng đinh vào gỗ. Ô tô chạy nhanh làm rào chắn móp nát, còn ô tô chạy chậm chỉ làm rào chắn lõm vào. Vậy bản thân chuyển động là một loại kho, và công của lực làm đầy hoặc làm vơi kho đó. Mục này gán cho kho đó một con số, gọi là động năng. Công thức đến từ định luật 2 Newton và một phương trình chuyển động ở Tập S14.

## Năng lượng và động năng

**Năng lượng** là kho mà công của lực làm đầy hoặc làm vơi. Năng lượng được đo bằng jun, đơn vị của công, và luôn thuộc về một vật hay một hệ được nêu tên. Chương 2 đã chứng tỏ tổng công lên vật có thể dương, bằng không hoặc âm. Tổng công dương làm vật nhanh lên, còn tổng công âm làm vật chậm lại. Kho thay đổi ở đây là năng lượng chuyển động của vật.

**Động năng** của vật khối lượng $m$ chuyển động với tốc độ $v$ là
$$ K = \frac{1}{2} m v^2 . $$ {#eq:kpe-kinetic}

Quy tắc này đúng với vật chuyển động như một khối, không quay. Bánh xe đang quay còn có năng lượng trong chuyển động quay, và Chương 11 sẽ thêm phần năng lượng đó. Tốc độ được đo so với mặt đất, như ở Tập S14. Động năng chỉ phụ thuộc vào tốc độ, không phụ thuộc vào hướng chuyển động, nên động năng là đại lượng vô hướng. Động năng không bao giờ âm, và bằng không với vật đứng yên. Kiểm tra đơn vị: kilôgam nhân bình phương tốc độ là $\mathrm{kg\,m^2/s^2}$, tức là niutơn nhân mét, hay jun.

Tốc độ có mặt dưới dạng bình phương, nên đồ thị của $K$ theo $v$ là parabol, đường cong $y = a x^2$ (math3:S15, Chương 9). @fig:kpe-k-against-v vẽ đồ thị này cho vật \qty{2.0}{kg}. Ở \qty{1}{m/s}, động năng của vật là \qty{1}{J}, ở \qty{2}{m/s} là \qty{4}{J}, và ở \qty{3}{m/s} là \qty{9}{J}. Tốc độ gấp đôi cho động năng gấp bốn, và tốc độ gấp ba cho động năng gấp chín.

::: figure fig:kpe-k-against-v {fig=s15-03-k-against-v width=0.9}
Động năng của vật \qty{2.0}{kg} theo tốc độ. Các đường nét đứt đánh dấu các tốc độ \qty{1}{m/s}, \qty{2}{m/s} và \qty{3}{m/s}. Hãy nhìn xem năng lượng tăng bao nhiêu từ mỗi vạch tới vạch kế tiếp.
:::

## Định lí động năng

Đẩy cái hộp trên sàn nằm ngang nhẵn bằng lực không đổi, @fig:kpe-work-energy. Trọng lượng và phản lực pháp tuyến triệt tiêu nhau, nên lực đẩy là hợp lực, $F_\text{net}$. Hộp bắt đầu với tốc độ $v_0$, và sau quãng đường $d$ hộp chuyển động với tốc độ $v$. Định luật 2 Newton và một phương trình chuyển động ở Tập S14 liên hệ bốn số này.

::: figure fig:kpe-work-energy {fig=s15-03-work-energy width=1}
Cái hộp được đẩy trên sàn nằm ngang nhẵn bằng hợp lực không đổi. Hộp chuyển động với tốc độ $v_0$ ở vị trí đầu, vẽ nét đứt, và với tốc độ $v$ sau quãng đường $d$. Hãy so sánh hai mũi tên rỗng của vận tốc.
:::

::: derivation der:kpe-work-energy (Tổng công làm thay đổi động năng)
Xét vật khối lượng $m > 0$ chuyển động trên đường thẳng. Hợp lực tác dụng lên vật không đổi và hướng dọc theo đường thẳng. Gọi $F_\text{net}$ là thành phần của hợp lực dọc theo chuyển động, dương khi hợp lực làm vật nhanh lên. Trên quãng đường $d$, tốc độ thay đổi từ $v_0$ tới $v$.

Theo định luật 2 Newton (@sec:snd-law), gia tốc dọc theo chuyển động không đổi:
$$ a = \frac{F_\text{net}}{m} . $$

Với gia tốc không đổi trên đường thẳng, @eq:acc-v2 cho, với độ dịch chuyển $\Delta x = d$,
$$ v^2 = v_0^2 + 2 a d . $$

Thay gia tốc vào, rồi nhân cả hai vế với $m/2$:
$$ \frac{1}{2} m v^2 = \frac{1}{2} m v_0^2 + F_\text{net}\, d . $$

Tích $F_\text{net}\, d$ là công của hợp lực, và theo @eq:wrk-net tích này bằng tổng công $W_\text{net}$. Vậy
$$ W_\text{net} = \frac{1}{2} m v^2 - \frac{1}{2} m v_0^2 = \Delta K . $$ {#eq:kpe-work-energy}
:::

@eq:kpe-work-energy là **định lí động năng**: tổng công của mọi lực tác dụng lên vật bằng độ biến thiên động năng của vật. Ở đây $\Delta K$ là động năng cuối trừ động năng đầu. Tổng công dương làm động năng tăng, còn tổng công âm làm động năng giảm. Vật có tổng công bằng không thì giữ nguyên tốc độ. Ở đây các lực không đổi và chuyển động là thẳng. Định lí cũng đúng với lực thay đổi và với đường đi cong, và Tập M1 Cơ học, Chương 6, cho thấy vì sao.

## Dùng định lí

Ví dụ thứ nhất tìm động năng của ô tô. Ví dụ thứ hai đi theo chiều ngược lại: tìm tốc độ từ công của trọng lực.

::: example ex:kpe-car (Động năng của ô tô)
Ô tô \qty{1200}{kg} chạy với tốc độ \qty{50}{km/h} trên đường nằm ngang, @fig:kpe-ex-car. Tìm động năng của ô tô.

Dữ kiện: $m = \qty{1200}{kg}$; $v = \qty{50}{km/h}$.

Ước lượng: \qty{50}{km/h} khoảng \qty{14}{m/s}, nên $K \approx \frac{1}{2} \times \qty{1000}{kg} \times (\qty{14}{m/s})^2 \approx \qty{100}{kJ}$.

*Tốc độ tính bằng mét trên giây.* Một kilômét trên giờ là \qty{1000}{m} trong \qty{3600}{s}, nên
$$ v = \frac{\qty{50000}{m}}{\qty{3600}{s}} = \qty{13.889}{m/s} . $$

*Năng lượng.* Theo @eq:kpe-kinetic,
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{13.889}{m/s})^2 = \qty{115.74}{kJ} \approx \qty{116}{kJ} . $$

Đơn vị: kilôgam nhân $\mathrm{m^2/s^2}$ là jun.

Kiểm tra: kết quả gần với ước lượng. Ô tô đứng yên cho động năng bằng không, và ô tô có khối lượng gấp đôi ở cùng tốc độ cho năng lượng gấp đôi.
:::

::: figure fig:kpe-ex-car {fig=s15-03-ex-car width=0.6}
Ô tô của @ex:kpe-car trên đường nằm ngang. Mũi tên rỗng là vận tốc của ô tô.
:::

::: example ex:kpe-ball (Tốc độ sau khi rơi)
Quả bóng \qty{0.50}{kg} được thả từ trạng thái đứng yên và rơi \qty{2.0}{m}, @fig:kpe-ex-ball. Lực cản của không khí quá nhỏ, không cần tính. Từ công của trọng lực, tìm tốc độ của quả bóng ở cuối đường rơi.

Dữ kiện: $m = \qty{0.50}{kg}$; $h = \qty{2.0}{m}$, độ cao của lần rơi; $v_0 = 0$; $g = \const{g}$.

Ước lượng: với $g \approx \qty{10}{m/s^2}$, trọng lực thực hiện công khoảng \qty{10}{J}, nên $v^2 \approx 2 \times \qty{10}{J} / \qty{0.5}{kg} = \qty{40}{m^2/s^2}$ và $v \approx \qty{6}{m/s}$.

*Công.* Quả bóng rơi xuống đoạn $h$, nên trọng lực thực hiện công $+m g h$ lên quả bóng (@eq:wrk-gravity). Không có lực cản, trọng lượng là lực duy nhất, nên đây là tổng công:
$$ W_\text{net} = m g h = \qty{0.50}{kg} \times \const{g} \times \qty{2.0}{m} = \qty{9.81}{J} . $$

*Tốc độ.* Quả bóng bắt đầu từ trạng thái đứng yên, nên theo @eq:kpe-work-energy $\frac{1}{2} m v^2 = W_\text{net}$, và
$$ v = \sqrt{\frac{2 W_\text{net}}{m}} = \sqrt{\frac{2 \times \qty{9.81}{J}}{\qty{0.50}{kg}}} = \qty{6.2642}{m/s} \approx \qty{6.26}{m/s} . $$

Đơn vị: jun trên kilôgam là $\mathrm{m^2/s^2}$, và căn bậc hai của đơn vị này là đơn vị tốc độ, m/s.

Kiểm tra: thay $W_\text{net} = m g h$ vào công thức, khối lượng triệt tiêu: $v = \sqrt{2 g h}$. Đó là tốc độ của vật rơi ở Tập S14, @eq:ffa-fall-speed. Lần rơi có độ cao bằng không cho tốc độ bằng không.
:::

::: figure fig:kpe-ex-ball {fig=s15-03-ex-ball width=0.6}
Quả bóng của @ex:kpe-ball, được thả từ trạng thái đứng yên ở vị trí đầu, vẽ nét đứt, và ở vị trí thấp hơn \qty{2.0}{m}. Mũi tên đặc là trọng lượng, và mũi tên rỗng ở dưới cùng là vận tốc của quả bóng.
:::

Điều này trả lời câu hỏi ở phần mở đầu: quả bóng quần vợt đạt \qty{6.26}{m/s} sau khi rơi \qty{2.0}{m}, dù khối lượng của nó là bao nhiêu. Điều này cũng trả lời phần dự đoán. Rơi \qty{4.0}{m} làm công của trọng lực tăng gấp đôi, nên động năng tăng gấp đôi. Khi đó tốc độ tăng $\sqrt{2}$ lần, không phải 2 lần, vì tốc độ có mặt dưới dạng bình phương trong $K$. Quả bóng thứ hai chạm sàn với tốc độ $\sqrt{2 \times \const{g} \times \qty{4.0}{m}} = \qty{8.86}{m/s}$, nhanh gấp $\sqrt{2} \approx 1{,}41$ lần (math3:S15, Chương 2).

## Tốc độ gấp đôi

Parabol ở @fig:kpe-k-against-v đặt ra cái giá cho mọi người lái xe. Mỗi bước tăng tốc độ tốn nhiều công hơn bước trước.

::: example ex:kpe-double (Từ 50 lên 100 km/h)
Ô tô của @ex:kpe-car tăng tốc từ \qty{50}{km/h} lên \qty{100}{km/h} trên đường nằm ngang, @fig:kpe-ex-double. Tìm động năng của ô tô ở \qty{100}{km/h} và tổng công lên ô tô.

Dữ kiện: $m = \qty{1200}{kg}$; $v_0 = \qty{50}{km/h}$, với $K = \qty{115.74}{kJ}$ từ @ex:kpe-car; $v = \qty{100}{km/h}$.

Ước lượng: tốc độ tăng gấp đôi, nên động năng tăng gấp bốn, tới khoảng $4 \times \qty{116}{kJ} \approx \qty{460}{kJ}$.

*Năng lượng mới.* Bây giờ $v = \qty{100000}{m} / \qty{3600}{s} = \qty{27.7778}{m/s}$, và
$$ K = \frac{1}{2} \times \qty{1200}{kg} \times (\qty{27.7778}{m/s})^2 = \qty{462.96}{kJ} \approx \qty{463}{kJ} . $$

*Tổng công.* Theo @eq:kpe-work-energy,
$$ W_\text{net} = \Delta K = \qty{462.96}{kJ} - \qty{115.74}{kJ} = \qty{347.22}{kJ} \approx \qty{347}{kJ} . $$

Đơn vị: cả hai năng lượng đều tính bằng kilôjun, nên công cũng vậy.

Kiểm tra: $\qty{462.96}{kJ} / \qty{115.74}{kJ} = 4{,}000$, đúng như ước lượng. Tổng công từ 50 lên \qty{100}{km/h} gấp ba lần công từ trạng thái đứng yên lên \qty{50}{km/h}.
:::

::: figure fig:kpe-ex-double {fig=s15-03-ex-double width=0.6}
Biểu đồ cột năng lượng của @ex:kpe-double. Cột động năng ở \qty{50}{km/h}, cột tổng công và cột động năng ở \qty{100}{km/h}. Hãy so sánh cột đầu với cột cuối.
:::

Quy tắc này cũng đúng theo chiều ngược lại khi ô tô dừng. Phanh phải lấy đi toàn bộ động năng, gấp bốn lần khi tốc độ gấp đôi, và @sec:kpe-braking đi tiếp theo ý này.

::: check chk:kpe-kinetic-energy
1. Tìm động năng của người chạy \qty{60}{kg} với tốc độ \qty{5.0}{m/s}.
2. Xe đẩy có động năng \qty{20}{J}. Tốc độ của xe tăng gấp ba. Tìm động năng mới của xe.
3. Chứng tỏ kilôgam nhân $\mathrm{m^2/s^2}$ là jun.
4. Tổng công lên xe đẩy là $-\qty{15}{J}$. Xe nhanh lên hay chậm lại? Động năng của xe thay đổi bao nhiêu?
5. Hòn đá \qty{0.20}{kg} rơi \qty{5.0}{m} từ trạng thái đứng yên, không có lực cản. Dùng công của trọng lực để tìm tốc độ của hòn đá ở cuối đường rơi.
:::
