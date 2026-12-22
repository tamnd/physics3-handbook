---
title: Nhiệt độ và tốc độ của các phân tử
source: content/T1-thermal-physics/02-the-ideal-gas/04-gas-kinetic-temperature.md
source_hash: "4c016689"
translator: agent
reviewed_by: ""
---

Đến đây ta có hai công thức cho áp suất của chất khí. @sec:gas-kinetic-pressure tìm nó từ chuyển động của các phân tử, còn @sec:gas-ideal-law tìm nó từ nhiệt độ. Cả hai nói về cùng một chất khí, nên chúng phải khớp nhau. Vậy nhiệt kế thật ra đo cái gì, nếu nói bằng ngôn ngữ phân tử? Đặt hai công thức cạnh nhau sẽ trả lời câu hỏi đó.

## Động năng trung bình

Thuyết động học cho $pV = \tfrac13 N m \overline{v^2}$, còn định luật khí lí tưởng cho $pV = N k_\mathrm{B} T$. Hai vế trái như nhau, nên
$$ \tfrac13 N m \overline{v^2} = N k_\mathrm{B} T . $$
Chia cho $N$ rồi nhân với $\tfrac32$:
$$ \tfrac12 m \overline{v^2} = \tfrac32 k_\mathrm{B} T . $$ {#eq:gas-mean-energy}
Vế trái là động năng trung bình của mỗi phân tử, tức trung bình của $\tfrac12 m v^2$ trên mọi phân tử. @sec:tem-molecules đã nêu quy tắc này (@eq:tem-mean-energy), và giờ ta đã rút ra được nó. Ở \qty{300}{K}, động năng trung bình là $\tfrac32 \times \qty{1.381e-23}{J/K} \times \qty{300}{K} = \qty{6.21e-21}{J}$, khoảng \qty{0.039}{eV}.

Như vậy nhiệt độ của khí lí tưởng đo động năng trung bình của các phân tử khi chúng chạy từ chỗ này sang chỗ khác. Khối lượng phân tử không có mặt trong đó. Trong không khí của căn phòng, phân tử ôxi có cùng động năng trung bình với phân tử nitơ, nguyên tử argon cũng thế. Phân tử nào nặng hơn thì chạy chậm hơn, chậm vừa đủ để năng lượng trung bình vẫn như cũ.

Cả khối khí thì có bao nhiêu năng lượng? Tổng bằng $N$ lần giá trị trung bình, $\tfrac32 N k_\mathrm{B} T = \tfrac32 nRT$. Với một mol ở \qty{300}{K}, tổng này là \qty{3.74}{kJ}. Con số đó cỡ động năng của chiếc ô tô một tấn chạy ở \qty{10}{km/h}, mà lại nằm gọn trong chừng 25 lít khí. Chương 3 gọi năng lượng của các phân tử là nội năng, và Chương 4 thêm vào năng lượng quay của chúng.

## Tốc độ căn quân phương

Năng lượng trung bình cho ta trung bình của $v^2$, chứ chưa phải một tốc độ. Muốn có tốc độ để so với ô tô hay với âm thanh, ta lấy căn bậc hai.

::: definition def:gas-rms (Tốc độ căn quân phương)
**Tốc độ căn quân phương** của các phân tử khí là căn bậc hai của trung bình bình phương tốc độ của chúng, $v_\mathrm{rms} = \sqrt{\overline{v^2}}$.
:::

Từ @eq:gas-mean-energy, với $m = M/N_\mathrm{A}$ và $R = N_\mathrm{A} k_\mathrm{B}$,
$$ v_\mathrm{rms} = \sqrt{\frac{3 k_\mathrm{B} T}{m}} = \sqrt{\frac{3RT}{M}} . $$ {#eq:gas-rms-speed}
Tốc độ tăng theo căn bậc hai của nhiệt độ kelvin và giảm theo căn bậc hai của khối lượng mol. Nên muốn các phân tử chạy nhanh gấp đôi, ta phải nâng nhiệt độ kelvin lên gấp bốn. Ở cùng nhiệt độ, phân tử hiđrô nhẹ hơn phân tử ôxi 16 lần, nên nó nhanh gấp 4 lần (@fig:gas-speeds).

::: figure fig:gas-speeds {fig=t1-02-speeds width=1}
(a) Tốc độ căn quân phương của phân tử sáu chất khí ở \qty{300}{K}, tính theo @eq:gas-rms-speed. (b) Tốc độ căn quân phương của heli và nitơ theo nhiệt độ kelvin: cả hai đều tăng theo $\sqrt{T}$.
:::

Các phân tử khí không chạy cùng một tốc độ, và $v_\mathrm{rms}$ gói cả dải tốc độ đó vào một con số. Nó không phải tốc độ trung bình. Với hai tốc độ 1 và 3, trung bình là 2, còn căn quân phương là $\sqrt{5} = 2{,}24$, vì phép bình phương làm các phân tử nhanh được tính nặng hơn. Chương 14 tìm toàn bộ phân bố tốc độ, và tốc độ trung bình của phân bố ấy thấp hơn $v_\mathrm{rms}$ 8 %.

::: example ex:gas-rms-nitrogen (Các phân tử nitơ trong căn phòng)
Tìm tốc độ căn quân phương của phân tử nitơ, $M = \qty{28.01}{g/mol}$, ở \qty{300}{K}.

*Giải.* Theo @eq:gas-rms-speed, với $M = \qty{0.02801}{kg/mol}$,
$$ v_\mathrm{rms} = \sqrt{\frac{3 \times \qty{8.314}{J/(mol.K)} \times \qty{300}{K}}{\qty{0.02801}{kg/mol}}} = \qty{517}{m/s} . $$
*Kiểm tra.* @ex:gas-air-speed đã tìm được \qty{502}{m/s} cho không khí ở \qty{293}{K} từ áp suất và khối lượng riêng, không cần đến nhiệt độ. Không khí nặng hơn nitơ một chút, $M = \qty{28.96}{g/mol}$, và @eq:gas-rms-speed cũng cho \qty{502}{m/s} ở \qty{293}{K}. Hai con đường gặp nhau.
:::

## Âm thanh và tốc độ của các phân tử

Vì sao âm thanh đi nhanh thế, và vì sao trong không khí ấm nó còn nhanh hơn? Sóng âm trong chất khí được chuyền từ phân tử này sang phân tử khác qua các va chạm. Nên nó không thể nhanh hơn chính các phân tử mang nó. @ex:gas-air-speed đã thấy hai tốc độ này khá gần nhau: \qty{343}{m/s} với âm thanh trong không khí ở \qty{20}{°C}, và \qty{502}{m/s} với các phân tử. Tốc độ âm thanh trong khí lí tưởng là $\sqrt{\gamma RT/M}$. Ở đây $\gamma$ là một số từ 1 đến 1,67 mà Chương 4 sẽ tìm, với không khí thì bằng 1,40. Vậy trong không khí, âm thanh đi với tốc độ bằng $\sqrt{\gamma/3} = 0{,}68$ lần $v_\mathrm{rms}$, ở mọi nhiệt độ. Không khí càng ấm thì âm thanh càng nhanh. Trong heli, âm thanh nhanh gấp 2,9 lần trong không khí, nên giọng nói nghe cao hẳn lên sau khi hít một hơi heli. Đừng tự thử: heli không chứa ôxi, nên người hít nó có thể ngất đi mà không thấy dấu hiệu gì trước.

## Các phân tử nhẹ thoát ra

Vì sao không khí của Trái Đất có rất ít hiđrô? Hãy nghĩ đến một phân tử ở tít trên cao đang bay lên nhanh hơn \qty{11.2}{km/s}, tốc độ thoát của Trái Đất. Nếu không va phải gì trên đường ra, nó đi mãi không về. Ở đỉnh khí quyển, khí loãng và nóng, khoảng \qty{1000}{K}. Ở đó nguyên tử hiđrô có tốc độ căn quân phương \qty{5.0}{km/s}, và một phần nhỏ các nguyên tử chạy nhanh hơn \qty{11.2}{km/s}. Qua suốt tuổi của Trái Đất, sự rò rỉ chậm này đã lấy đi gần hết hiđrô và heli tự do. Nitơ ở cùng nhiệt độ ấy chỉ có $v_\mathrm{rms}$ bằng \qty{0.94}{km/s}. Phân tử nitơ đủ nhanh để thoát ra hiếm đến mức Trái Đất giữ được nitơ. Mặt Trăng có tốc độ thoát \qty{2.4}{km/s} và mặt ban ngày nóng, nên gần như không giữ được chút khí nào.

::: example ex:gas-enrichment (Tách các đồng vị của urani)
Khi chất khí rò qua một thành có các lỗ rất nhỏ, phân tử nào nhanh hơn thì lọt qua thường hơn, tỉ lệ với tốc độ của nó. Urani được chuyển thành chất khí urani hexaflorua, $\mathrm{UF_6}$. Phân tử khí này có khối lượng mol \qty{349.03}{g/mol} khi chứa urani 235 và \qty{352.04}{g/mol} khi chứa urani 238. Phần khí lọt qua giàu urani 235 hơn bao nhiêu?

*Giải.* Ở cùng nhiệt độ, theo @eq:gas-rms-speed, các tốc độ có tỉ số
$$ \frac{v_{235}}{v_{238}} = \sqrt{\frac{M_{238}}{M_{235}}} = \sqrt{\frac{352.04}{349.03}} = 1.0043 . $$
Vậy so với urani 238, phần khí lọt qua có nhiều urani 235 hơn khí ban đầu 0,43 %.

*Kiểm tra.* Mức tăng nhỏ vì hai khối lượng mol chênh nhau chưa đến 1 %. Urani tự nhiên có 0,72 % urani 235, mà lò phản ứng cần khoảng 4 %. Nên các nhà máy từ những năm 1940 đến những năm 1980 phải cho khí đi qua hơn một nghìn thành như thế, thành này nối tiếp thành kia.
:::

::: check chk:gas-kinetic-temperature
1. Tìm động năng trung bình của một phân tử khí ở \qty{600}{K}. Nó có phụ thuộc vào chất khí không?
2. Nhiệt độ kelvin của một chất khí được tăng từ \qty{300}{K} lên \qty{1200}{K}. $v_\mathrm{rms}$ tăng lên bao nhiêu lần?
3. Tìm $v_\mathrm{rms}$ của heli, $M = \qty{4.00}{g/mol}$, ở \qty{300}{K}.
4. Một chất khí gồm các phân tử khối lượng $m$ và một chất khí gồm các phân tử khối lượng $4m$ ở cùng nhiệt độ. Tìm tỉ số tốc độ căn quân phương của chúng.
:::
