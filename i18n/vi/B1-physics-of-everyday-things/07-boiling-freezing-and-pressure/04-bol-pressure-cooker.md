---
title: Nồi áp suất
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/04-bol-pressure-cooker.md
source_hash: 5dde524c
translator: agent
reviewed_by: ""
---

Nhiều căn bếp có một chiếc nồi áp suất để hầm xương, nấu đậu và thịt dai. Khóa nắp, đặt lên bếp, và sau một lúc quả nặng nhỏ trên nắp bắt đầu lắc lư và xì hơi. Đậu cần hai giờ trong nồi để hở thì chỉ nửa giờ đã mềm. Ngọn lửa vẫn thế, nước cũng vẫn thế, vậy cái gì đã đổi? Chỉ có áp suất bên trong, và @sec:bol-boiling-point đã cho thấy áp suất làm gì với nhiệt độ sôi.

## Quả nặng trên van

Trong nồi để hở, hơi thoát đi nhanh bằng tốc độ nó sinh ra, và nước sôi ở nhiệt độ sôi của nơi đó. Khóa nắp lại, và hơi không còn chỗ thoát. Nó dồn lại phía trên mặt nước và áp suất của nó tăng lên. Vì nước chỉ sôi khi $p_\mathrm{s}(T)$ bằng áp suất phía trên nó, nhiệt độ sôi cũng tăng theo.

Phải có gì đó chặn sự tăng ấy, nếu không nồi sẽ nổ. Trên nắp có một ống nhỏ, gọi là lỗ thoát hơi, được đậy bằng một quả nặng đặt lỏng (@fig:bol-cooker). Hơi đẩy quả nặng lên trên diện tích $A$ của lỗ, còn không khí và trọng lực đẩy nó xuống. Khi lực đẩy của hơi thắng, quả nặng nhấc lên, một luồng hơi thoát ra, rồi quả nặng rơi trở lại. Đó là tiếng lắc lư và tiếng xì. Vì vậy áp suất bên trong luôn ở gần
$$ p = p_\mathrm{a} + \frac{mg}{A} , $$ {#eq:bol-cooker}
trong đó $m$ là khối lượng của quả nặng và $p_\mathrm{a}$ là áp suất của không khí bên ngoài. Phần $mg/A$ là *áp suất dư*, lượng mà áp suất bên trong vượt quá áp suất bên ngoài.

::: definition def:bol-pressure-cooker (Nồi áp suất)
**Nồi áp suất** là một cái nồi có nắp kín và một cái van. Van giữ hơi bên trong ở một áp suất cố định, cao hơn áp suất của không khí. Nước trong nồi sôi khi $p_\mathrm{s}$ bằng áp suất cao hơn này, nên nó sôi nóng hơn trong nồi để hở.
:::

::: figure fig:bol-cooker {fig=b1-07-cooker width=0.7}
Mặt cắt của một nồi áp suất, không theo tỉ lệ. Hơi chiếm khoảng trống phía trên mặt nước. Một quả nặng đặt lỏng, khối lượng $m$, đậy lỗ thoát hơi có diện tích $A$ trên nắp. Hơi nhấc quả nặng lên khi áp suất của nó vượt quá $p_\mathrm{a} + mg/A$, và một luồng hơi thoát ra.
:::

::: example ex:bol-cooker (Nồi áp suất nóng tới đâu?)
Quả nặng trên van của một nồi áp suất có khối lượng $\qty{72}{g}$, và lỗ thoát hơi có đường kính $\qty{3.0}{mm}$. Tìm áp suất dư. Rồi tìm nhiệt độ của nước đang sôi bên trong, ở Hà Nội và trên Phan Xi Păng.

*Ước lượng.* Quả nặng nặng khoảng $\qty{0.7}{N}$, và lỗ có diện tích khoảng $\qty{7}{mm^2}$. Tức là $\qty{0.1}{N}$ trên mỗi milimét vuông, hay $\qty{1e5}{Pa}$: hơn bên ngoài khoảng một atmôtphe.

*Lời giải.* Lỗ có diện tích $A = \pi(\qty{1.5e-3}{m})^2 = \qty{7.07e-6}{m^2}$. Theo @eq:bol-cooker, áp suất dư là
$$ \frac{mg}{A} = \frac{\qty{0.072}{kg} \times \qty{9.81}{m/s^2}}{\qty{7.07e-6}{m^2}} = \qty{99.9}{kPa} . $$
Ở Hà Nội không khí cho $\qty{101.20}{kPa}$ (@tbl:bol-places), nên hơi ở $\qty{201.1}{kPa}$. Bộ dữ liệu `water-properties` cho nhiệt độ sôi ở áp suất này là $\qty{120.4}{°C}$ [@lemmon2026]. Trên Phan Xi Păng hơi ở $68{,}86 + 99{,}9 = \qty{168.8}{kPa}$, và nước sôi ở $\qty{114.9}{°C}$.

*Kiểm tra.* Gần $\qty{100}{°C}$ đường cong tăng $\qty{3.62}{kPa}$ cho mỗi kelvin, nên $\qty{99.9}{kPa}$ sẽ ứng với $\qty{28}{K}$. Đường cong dốc dần khi lên cao, nên mức tăng thật tới $\qty{120.4}{°C}$ nhỏ hơn. Trên Phan Xi Păng nồi áp suất nguội hơn ở Hà Nội $\qty{5.5}{K}$, nhưng vẫn nóng hơn mọi nồi để hở ở mực nước biển.
:::

@fig:bol-cooker-curve cho thấy bốn nhiệt độ sôi trên đường cong bão hòa. Cùng một quả nặng thêm cùng $\qty{99.9}{kPa}$ ở mọi nơi, nhưng không thêm cùng một số kelvin. Trên Phan Xi Păng nó thêm $\qty{25.4}{K}$, ở Hà Nội $\qty{20.5}{K}$, vì đường cong thoải hơn ở phía dưới.

::: figure fig:bol-cooker-curve {fig=b1-07-cooker-curve width=0.85}
Áp suất hơi bão hòa của nước từ $\qty{60}{°C}$ đến $\qty{130}{°C}$, từ bộ dữ liệu `water-properties` [@lemmon2026]. Các đường chấm đánh dấu một nồi để hở và một nồi áp suất có áp suất dư $\qty{99.9}{kPa}$, ở Hà Nội và trên Phan Xi Păng. Chúng gặp đường cong tại $\qty{99.9}{°C}$ và $\qty{120.4}{°C}$ ở Hà Nội, và tại $\qty{89.5}{°C}$ và $\qty{114.9}{°C}$ trên Phan Xi Păng.
:::

Nắp nồi phải chịu được áp suất này. Một cái nắp rộng $\qty{22}{cm}$ có diện tích $\qty{0.0380}{m^2}$, và $\qty{99.9}{kPa}$ ép lên nó với $\qty{3.80}{kN}$. Đó là trọng lượng của $\qty{387}{kg}$, như thể năm người lớn đứng trên nắp, chỉ khác là lực đẩy từ bên trong ra. Vì vậy nắp khóa chặt vào miệng nồi, và nồi có thêm một van thứ hai, mở ra nếu lỗ thoát hơi bị tắc.

## Vì sao thức ăn chín nhanh hơn

Nước nóng hơn làm thức ăn nóng nhanh hơn, nhưng nhanh hơn bao nhiêu thì tùy vào việc nấu phải làm gì. Lấy quả trứng của @ex:cok-egg-60, chín khi tâm của nó đạt $\qty{85}{°C}$. Trong nước $\qty{100}{°C}$, @eq:cok-egg-time cho $\qty{16.9}{min}$ khi lấy trứng từ tủ lạnh. Trong nồi áp suất ở $\qty{120.4}{°C}$, lôgarit là $\ln[2 \times 116{,}4/35{,}4] = 1{,}883$. Thời gian thành $\qty{398.4}{s} \times 1{,}883 = \qty{750}{s}$, hay $\qty{12.5}{min}$, chỉ ngắn hơn khoảng một phần tư. Với quả trứng, nhiệt vẫn phải bò vào bằng dẫn nhiệt, và nước nóng hơn chỉ làm sự bò ấy nhanh lên một chút.

Đậu và thịt dai thì khác. Phần giữa của chúng đạt nhiệt độ của nước trong vài phút, rồi chúng chờ. Phần chậm là một biến đổi hóa học: tinh bột hút nước và các thớ dai của thịt mềm ra. Những biến đổi như vậy cần mỗi phân tử gom được một năng lượng $E$ cho mỗi mol, giống như một phân tử cần $L_\mathrm{v}M$ cho mỗi mol để rời khỏi nước. Vì thế tốc độ của chúng tăng theo cùng thừa số dốc $e^{-E/(RT)}$ như sự bay hơi ở @sec:bol-boiling-point.

Giả sử, như một mô hình, tốc độ của các biến đổi này gấp đôi sau mỗi $\qty{10}{K}$. Nồi áp suất ở Hà Nội nóng hơn nồi để hở $\qty{20.5}{K}$, nên tốc độ tăng $2^{2{,}05} = 4{,}1$ lần. Đậu cần hai giờ trong nồi để hở thì cần $\qty{120}{min}/4{,}1 = \qty{29}{min}$. Việc gấp đôi sau mỗi $\qty{10}{K}$ là một giả thiết, không phải một định luật. Nó ứng với một năng lượng khoảng $\qty{82}{kJ/mol}$ gần $\qty{100}{°C}$, và thức ăn thật khác với nó (@exr:bol-rate).

## Mở nồi áp suất

Vì sao sách hướng dẫn dặn không bao giờ được cố mở một nồi áp suất còn nóng? Bên trong, nước ở $\qty{120.4}{°C}$ dưới $\qty{201.1}{kPa}$. Bỏ nắp ra, và áp suất tụt ngay xuống $\qty{101.20}{kPa}$. Lúc này nước cao hơn nhiệt độ sôi của nó $\qty{20.5}{K}$, nên $p_\mathrm{s}(T) > p$ ở mọi chỗ trong nước. Bọt hơi lớn lên khắp lòng chất lỏng, không chỉ ở đáy, và nước sôi bùng lên cùng một lúc.

Năng lượng cho sự bùng lên này lấy từ chính nước, nước nguội xuống $\qty{99.94}{°C}$. Mỗi kilôgam nhả ra hiệu số entanpi của nó, từ $\qty{505.5}{kJ/kg}$ xuống $\qty{418.9}{kJ/kg}$ [@lemmon2026]. Đó là $\qty{86.6}{kJ}$, và nó biến $86{,}6/2256{,}5 = 0{,}0384$ kg nước thành hơi. Trong một nồi áp suất có $\qty{2.0}{kg}$ nước, $\qty{77}{g}$ hơi xuất hiện trong chốc lát. Ở $\qty{0.597}{kg/m^3}$ lượng hơi ấy chiếm $\qty{129}{L}$, và nó hất thức ăn nóng ra theo. Vì vậy hãy để nồi nguội, hoặc xả hơi qua van trước, và chỉ mở nắp khi tiếng xì đã dứt.

::: check chk:bol-pressure-cooker
1. Một quả nặng $\qty{100}{g}$ đặt trên lỗ thoát hơi đường kính $\qty{3.0}{mm}$. Nó cho áp suất dư bao nhiêu?
2. Vì sao quả nặng trên nồi áp suất lắc lư và xì hơi, mà không nhấc lên một lần rồi ở yên trên đó?
3. Vì sao nồi áp suất rút ngắn thời gian nấu đậu nhiều hơn thời gian luộc trứng?
:::
