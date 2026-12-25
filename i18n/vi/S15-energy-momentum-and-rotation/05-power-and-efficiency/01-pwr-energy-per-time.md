---
title: Năng lượng trong một đơn vị thời gian
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/01-pwr-energy-per-time.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hai học sinh cùng khối lượng leo cùng một cầu thang. Một bạn đi bộ lên, còn bạn kia chạy lên. Lên tới đỉnh, cả hai đã nhận cùng một lượng thế năng trọng trường. Vậy chân của hai bạn đã thực hiện cùng một công. Bạn chạy làm việc đó trong thời gian ngắn hơn. Mục này đặt cho tốc độ truyền năng lượng đó một tên gọi và một đơn vị riêng.

## Năng lượng trong một đơn vị thời gian

**Công suất** của máy hay cơ thể là năng lượng mà nó truyền đi, chia cho thời gian của sự truyền đó:
$$ P = \frac{\Delta E}{\Delta t} . $$ {#eq:pwr-power}
Ở đây $\Delta E$ là năng lượng được truyền trong thời gian $\Delta t$. Khi lực thực hiện công, $\Delta E$ là công $W$ của lực, và $P = W / \Delta t$. @eq:pwr-power cho công suất trung bình trong khoảng $\Delta t$. Khi năng lượng được truyền với tốc độ đều, công suất ở mọi thời điểm là như nhau.

Đơn vị của công suất là jun trên giây, có tên riêng là **oát** (W), theo tên kĩ sư James Watt:
$$ \qty{1}{W} = \qty{1}{J/s} . $$ {#eq:pwr-watt}
Một kilôoát (kW) là \qty{1000}{W}, một megaoát (MW) là một triệu oát, và một gigaoát (GW) là một nghìn triệu oát. Công suất trải từ máy tính bỏ túi tới tên lửa, @fig:pwr-ladder. Mỗi vạch trên thang lớn gấp 1000 lần vạch trước.

::: figure fig:pwr-ladder {fig=s15-05-ladder width=1}
Thang công suất. Mỗi vạch lớn gấp 1000 lần vạch trước. Các chấm đặc lấy từ một bảng công suất [@urone2022, Section 7.7], còn các chấm rỗng là các trường hợp của chương này. Hãy tìm học sinh leo cầu thang và ấm đun nước.
:::

::: example ex:pwr-stairs (Học sinh chạy lên cầu thang)
Nữ sinh \qty{60}{kg} chạy lên một tầng cầu thang cao \qty{3.0}{m} trong \qty{4.0}{s}, @fig:pwr-stairs. Tìm công suất trung bình mà chân em truyền cho thế năng trọng trường của em.

Dữ kiện: $m = \qty{60}{kg}$; $\Delta h = \qty{3.0}{m}$; $\Delta t = \qty{4.0}{s}$; $g = \const{g}$.

Ước lượng: với $g \approx \qty{10}{m/s^2}$, công vào khoảng $60 \times 10 \times 3 = 1800$ jun, và $1800 / 4 = 450$ oát.

*Năng lượng.* Công để thắng trọng lực bằng độ tăng $U_g$, như với người khuân vác ở @ex:wrk-stairs:
$$ \Delta E = m g \Delta h = \qty{60}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{1765.8}{J} . $$

*Công suất.* Theo @eq:pwr-power,
$$ P = \frac{\Delta E}{\Delta t} = \frac{\qty{1765.8}{J}}{\qty{4.0}{s}} = \qty{441.45}{W} \approx \qty{441}{W} . $$

Đơn vị: $\mathrm{J/s} = \mathrm{W}$.

Kiểm tra: nếu em đi bộ lên trong \qty{10}{s}, năng lượng vẫn như cũ và $P = \qty{1765.8}{J} / \qty{10}{s} \approx \qty{177}{W}$. Thời gian dài hơn cho công suất nhỏ hơn, còn thời gian gần bằng không sẽ cần công suất rất lớn. Kết quả khớp với ước lượng.
:::

::: figure fig:pwr-stairs {fig=s15-05-stairs width=0.5}
Học sinh của @ex:pwr-stairs chạy lên cầu thang. Công để thắng trọng lực chỉ phụ thuộc vào độ cao, không phụ thuộc vào chiều dài của tầng cầu thang.
:::

Công suất của người leo cầu thang tính theo cách này bỏ qua phần năng lượng mà cơ biến thành nhiệt năng. Công suất của chính bạn khi leo cầu thang lớn tới mức nào? Trong bài thực hành của chương này, bạn đo công suất đó theo cách trên.

Một đơn vị cũ hơn, mã lực (hp), vẫn được dùng cho động cơ ô tô: $\qty{1}{hp} \approx \qty{746}{W}$ [@urone2022, Section 7.7]. Động cơ ở phần mở đầu có công suất $\qty{110000}{W} / \qty{746}{W} \approx 147$ mã lực.

## Kilôoát giờ

Hóa đơn tiền điện không tính năng lượng bằng jun, vì jun là một lượng nhỏ. Hóa đơn tính bằng **kilôoát giờ** (kW h), năng lượng mà công suất \qty{1}{kW} truyền đi trong một giờ [@urone2022, Section 7.7]:
$$ \qty{1}{kW h} = \qty{1000}{W} \times \qty{3600}{s} = \qty{3.6e6}{J} = \qty{3.6}{MJ} . $$ {#eq:pwr-kwh}
Vậy kilôoát giờ có phải là đơn vị công suất không? Không. Kilôoát đo công suất, tức một tốc độ. Kilôoát giờ đo năng lượng, tức một lượng. Nhãn trên ấm đun nước cho biết công suất của ấm, còn công tơ điện trong nhà đếm năng lượng, @fig:pwr-kettle.

::: example ex:pwr-kettle (Tiền điện để đun một ấm nước)
Ấm đun nước \qty{2.0}{kW} chạy trong \qty{3.0}{min}. Tìm năng lượng mà ấm tiêu thụ, tính bằng kilôoát giờ và bằng jun. Tìm cả tiền điện, với giá 20 xu cho mỗi kilôoát giờ. Giá này chỉ là ví dụ, không phải biểu giá thật.

Dữ kiện: $P = \qty{2.0}{kW}$; $\Delta t = \qty{3.0}{min} = \qty{0.050}{h} = \qty{180}{s}$; giá 20 xu cho mỗi kW h.

Ước lượng: 3 phút là một phần hai mươi của một giờ, nên năng lượng bằng một phần hai mươi của \qty{2}{kW h}, tức một phần mười kilôoát giờ.

*Năng lượng.* Từ @eq:pwr-power, $\Delta E = P \Delta t$:
$$ \Delta E = \qty{2.0}{kW} \times \qty{0.050}{h} = \qty{0.10}{kW h} . $$
Tính bằng oát và giây, cùng năng lượng đó là
$$ \Delta E = \qty{2000}{W} \times \qty{180}{s} = \qty{360000}{J} = \qty{360}{kJ} . $$

*Tiền điện.* $0{,}10 \times 20 = 2$ xu.

Đơn vị: $\mathrm{kW} \times \mathrm{h} = \mathrm{kW\,h}$, và $\mathrm{W} \times \mathrm{s} = \mathrm{J}$.

Kiểm tra: hai đáp án khớp nhau, vì $0{,}10 \times \qty{3.6}{MJ} = \qty{0.36}{MJ}$ theo @eq:pwr-kwh. Thời gian gấp đôi thì năng lượng gấp đôi, và tiền điện cũng gấp đôi.
:::

::: figure fig:pwr-kettle {fig=s15-05-kettle width=0.75}
Ấm đun nước của @ex:pwr-kettle và công tơ điện. Tấm nhãn trên ấm cho biết công suất, tính bằng oát. Công tơ đếm năng lượng, tính bằng kilôoát giờ.
:::

## Giây đầu tiên của vận động viên chạy nước rút

Cùng ý tưởng đó cho công suất của vận động viên chạy nước rút. Thời gian từng chặng 10 m trong trận chung kết ở Berlin năm 2009 cho tốc độ của Usain Bolt [@graubner2011], như ở @fig:msr-bolt-splits. Mỗi thời gian từng chặng có độ bất định \qty{0.02}{s}.

::: example ex:pwr-bolt (Giây đầu tiên của Bolt)
Bolt tới mốc 10 m lúc \qty{1.734}{s} sau khi đạp rời bàn đạp xuất phát. Lấy khối lượng của anh là \qty{94}{kg}, ước lượng ở @ex:snd-bolt, vì bộ số liệu không cho khối lượng. Tìm động năng của anh gần cuối giây đầu tiên, và công suất trung bình đã tạo ra động năng đó, @fig:pwr-bolt.

Dữ kiện: $\Delta x = \qty{10}{m}$; $\Delta t = \qty{1.734}{s}$; $m = \qty{94}{kg}$.

Ước lượng: tốc độ trung bình của anh khoảng \qty{6}{m/s}, nên $K \approx \frac{1}{2} \times 100 \times 36 = 1800$ jun. Anh nhận năng lượng đó trong khoảng một giây, nên công suất gần \qty{2}{kW}.

*Tốc độ.* Tốc độ trung bình của anh trong 10 m đầu tiên là
$$ v = \frac{\Delta x}{\Delta t} = \frac{\qty{10}{m}}{\qty{1.734}{s}} = \qty{5.767}{m/s} . $$
Lấy giá trị này làm tốc độ của anh ở giữa khoảng thời gian đó, \qty{0.867}{s} sau cú đạp, như @fig:snd-bolt-speed đã làm. Với gia tốc không đổi, cách lấy này là chính xác.

*Năng lượng.* Ở thời điểm đó
$$ K = \frac{1}{2} m v^2 = \frac{1}{2} \times \qty{94}{kg} \times (\qty{5.767}{m/s})^2 = \qty{1563}{J} . $$

*Công suất.* Anh xuất phát từ trạng thái đứng yên, nên đã nhận $\Delta K = \qty{1563}{J}$ trong $\Delta t = \qty{0.867}{s}$:
$$ P = \frac{\Delta K}{\Delta t} = \frac{\qty{1563}{J}}{\qty{0.867}{s}} = \qty{1803}{W} \approx \qty{1.8}{kW} . $$

Đơn vị: $\mathrm{kg\,m^2/s^2} = \mathrm{J}$, và $\mathrm{J/s} = \mathrm{W}$.

Kiểm tra: kết quả khớp với ước lượng, và lớn gấp khoảng bốn lần công suất của học sinh leo cầu thang. Kết quả bỏ qua công để thắng lực cản, sự nhấp nhô lên xuống của cơ thể và sự vung chân. Kết quả cũng bỏ qua nhiệt năng trong cơ của anh. Gia tốc của anh giảm dần trong chặng, nên tốc độ ở \qty{0.867}{s} lớn hơn tốc độ trung bình một chút. Tất cả những điều đó làm công suất thật của chân anh lớn hơn \qty{1.8}{kW}.
:::

::: figure fig:pwr-bolt {fig=s15-05-bolt width=0.8}
Động năng của Bolt ở giữa mỗi chặng 10 m của trận chung kết, tính từ thời gian từng chặng và khối lượng \qty{94}{kg}. Các thanh sai số đến từ độ bất định của thời gian từng chặng. Độ dốc của đường nét đứt là công suất trung bình của @ex:pwr-bolt. Hãy tìm chỗ động năng thôi tăng.
:::

@fig:pwr-bolt cho thấy $K$ ở mỗi chặng 10 m. Động năng tăng nhanh nhất trong hai giây đầu. Sau khoảng \qty{5}{s}, động năng hầu như không đổi, nên công suất truyền vào động năng gần bằng không. Khi đó công của chân anh đi đâu? Công đó dùng để thắng lực cản và để vung chân.

::: check chk:pwr-energy-per-time
1. Động cơ điện thực hiện công \qty{6000}{J} trong \qty{20}{s}. Tìm công suất trung bình của động cơ.
2. Hai học sinh cùng khối lượng leo cùng một cầu thang, một bạn trong \qty{5}{s} và một bạn trong \qty{10}{s}. So sánh công và công suất của hai bạn.
3. Đổi \qty{75}{kW} ra mã lực.
4. Lò sưởi \qty{1.5}{kW} chạy trong \qty{2.0}{h}. Tìm năng lượng, tính bằng kilôoát giờ và bằng megajun.
5. Hóa đơn ghi 300 kW h. Đó là công suất hay năng lượng?
:::
