---
title: Lời giải
source: content/B1-physics-of-everyday-things/11-weather-at-home/solutions.md
source_hash: "cea3487a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wth-ready
1. Khối lượng bằng áp suất chia cho $g$: $\qty{101000}{Pa}/\qty{9.81}{m/s^2} = \qty{1.03e4}{kg}$, khoảng mười tấn trên mỗi mét vuông.
2. Theo @eq:gas-partial, $p_\mathrm{v} = 0{,}03 \times \qty{1000}{hPa} = \qty{30}{hPa}$.
3. Gần $\qty{4}{kPa}$. Dữ liệu cho $\qty{4.25}{kPa}$.
4. $e^x = 3$, nên $x = \ln 3 = 1{,}10$.
:::

::: answer chk:wth-pressure
1. Ở $\qty{30}{°C}$, độ cao thang là $H = \qty{8874}{m}$. Theo @eq:wth-sea-level, $p = \qty{1008.0}{hPa} \times e^{-30/8874} = \qty{1004.6}{hPa}$. Số đọc giảm khoảng $\qty{0.11}{hPa}$ cho mỗi mét.
2. Hai số đọc này chưa cho biết được. Từ 10:00 tới 16:00, thuỷ triều hằng ngày làm áp suất giảm 3 tới $\qty{5}{hPa}$, tuỳ theo tháng (@fig:wth-tide). Mức giảm $\qty{4}{hPa}$ xấp xỉ đúng bằng phần của thuỷ triều. Hãy so số đọc lúc 16:00 với số đọc lúc 16:00 hôm trước.
3. Các trạm đặt ở những độ cao khác nhau. Một trạm cao hơn $\qty{100}{m}$ đọc thấp hơn khoảng $\qty{11}{hPa}$ trong cùng một ngày, nhiều hơn chênh lệch giữa một vùng áp cao và một vùng áp thấp. Áp suất mực nước biển loại bỏ độ cao, nên bản đồ chỉ còn cho thấy thời tiết.
:::

::: answer chk:wth-humidity
1. Theo @eq:wth-rh, $\varphi = 15{,}8/31{,}7 = 0{,}498$, tức $50\,\%$.
2. Không. Điểm sương giữ ở gần $\qty{24}{°C}$ tới $\qty{26}{°C}$ suốt ngày, nên áp suất hơi nước hầu như không đổi. Không khí ấm lên từ $\qty{26}{°C}$ tới $\qty{35}{°C}$, và áp suất bão hoà tăng gần gấp đôi. Cùng một lượng hơi nước chỉ còn là một phần nhỏ hơn của áp suất đó.
3. Vào tháng 7, điểm sương ở Hà Nội gần $\qty{25}{°C}$, cao hơn nhiều so với $\qty{8}{°C}$ của lon nước. Không khí sát lon nguội xuống dưới điểm sương của nó, và nước đọng lại. Trong đợt không khí lạnh, điểm sương $\qty{4}{°C}$ thấp hơn nhiệt độ của lon, nên không khí sát lon vẫn chưa bão hoà.
:::

::: answer chk:wth-lapse
1. Theo @eq:wth-dry-lapse, $T = 33 - 9{,}76 \times 1{,}5 = \qty{18.4}{°C}$.
2. Theo @eq:wth-cloud-base, $z_\mathrm{b} = \qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$.
3. Thành chai giữ thể tích không đổi. Không khí bên trong không giãn ra được, nên nó không sinh công và giữ nguyên nhiệt độ. Thay vào đó, hiệu áp suất giữa hai bên thành chai tăng lên. Khối khí không có thành: nó giãn ra cho tới khi áp suất của nó bằng áp suất không khí xung quanh, và công của sự giãn nở đó làm nó nguội đi.
:::

## Bài tập

::: answer exr:wth-dalat
(a) $\qty{8520}{m}$. (b) $\qty{1014}{hPa}$. (c) $16\,\%$.
:::

::: solution exr:wth-dalat
(a) Ở $T = \qty{291.15}{K}$,
$$ H = \frac{RT}{Mg} = \frac{\const{R} \times \qty{291.15}{K}}{\qty{0.02896}{kg/mol} \times \qty{9.807}{m/s^2}} = \qty{8520}{m} . $$

(b) Theo @eq:wth-sea-level, $p_0 = \qty{850}{hPa} \times e^{1500/8520} = \qty{850}{hPa} \times 1{,}1925 = \qty{1014}{hPa}$. Đó là một số đọc bình thường của một ngày yên tĩnh.

(c) Cột khí phía trên Đà Lạt ép với $\qty{850}{hPa}$ trong tổng số $\qty{1014}{hPa}$. Vậy $1 - 850/1014 = 0{,}16$ lượng không khí, tức $16\,\%$, nằm thấp hơn thành phố.
:::

::: answer exr:wth-air-mass
(a) $\qty{10330}{kg}$ và $\qty{10040}{kg}$. (b) $2{,}8\,\%$. (c) $\qty{1.7e5}{N}$; không khí trong nhà ép ngược lại với cùng áp suất.
:::

::: solution exr:wth-air-mass
(a) Khối lượng trên mỗi mét vuông là $p/g$:
$$ \frac{\qty{101300}{Pa}}{\qty{9.807}{m/s^2}} = \qty{10330}{kg} , \qquad \frac{\qty{98500}{Pa}}{\qty{9.807}{m/s^2}} = \qty{10040}{kg} . $$

(b) Hiệu số là $\qty{290}{kg}$, bằng $290/10330 = 2{,}8\,\%$ của cột khí.

(c) Áp suất giảm $\qty{2800}{Pa}$, nên lực ép lên mái giảm $\qty{2800}{Pa} \times \qty{60}{m^2} = \qty{1.7e5}{N}$, bằng trọng lượng của khoảng 17 tấn. Mái nhà không bị nhấc lên, vì không khí lọt ra vào nhà qua cửa ra vào, cửa sổ và các khe hở. Áp suất trong nhà giảm theo áp suất ngoài trời, và lực đẩy từ dưới lên giảm đúng bằng lượng đó. Chỉ một thay đổi nhanh, như một cơn gió giật, mới tạo ra chênh lệch lớn giữa hai mặt mái.
:::

::: answer exr:wth-tide-rule
(a) $\qty{2.8}{hPa}$. (b) $\qty{1.3}{hPa}$. (c) $\qty{3.6}{hPa}$; lần giảm thứ hai.
:::

::: solution exr:wth-tide-rule
(a) Thuỷ triều đổi từ $+1{,}23$ sang $-\qty{1.52}{hPa}$, giảm $\qty{2.75}{hPa}$, gần bằng $\qty{3}{hPa}$ của quy tắc.

(b) Thời tiết chiếm $4 - 2{,}75 = \qty{1.3}{hPa}$ của mức giảm.

(c) Lúc này thuỷ triều chỉ đổi từ $-1{,}52$ sang $-\qty{1.94}{hPa}$, giảm $\qty{0.42}{hPa}$. Thời tiết chiếm $4 - 0{,}42 = \qty{3.6}{hPa}$. Trên khí áp kế, hai lần giảm trông như nhau, nhưng lần thứ hai mới là thời tiết. Người đọc biết về thuỷ triều sẽ được lần giảm thứ hai cảnh báo, còn lần thứ nhất thì không.
:::

::: answer exr:wth-yagi-back
(a) $\qty{1.5}{hPa}$ mỗi giờ. (b) Thuỷ triều $\qty{2.65}{hPa}$, thời tiết $\qty{6.4}{hPa}$. (c) $\qty{65}{kg}$, khoảng ba phần tư lượng đã rời đi.
:::

::: solution exr:wth-yagi-back
(a) Áp suất tăng $994 - 985 = \qty{9}{hPa}$ trong sáu giờ, tức $\qty{1.5}{hPa}$ mỗi giờ.

(b) Thuỷ triều đổi từ $-1{,}86$ sang $+\qty{0.79}{hPa}$, tăng $\qty{2.65}{hPa}$. Thời tiết chiếm $9 - 2{,}65 = \qty{6.4}{hPa}$.

(c) Khối lượng trở lại là $\Delta p/g = \qty{635}{Pa}/\qty{9.807}{m/s^2} = \qty{65}{kg}$ trên mỗi mét vuông. Cơn bão lấy đi $\qty{84}{kg}$ trong chín giờ và trả lại $\qty{65}{kg}$ trong sáu giờ. Áp suất tăng nhanh hơn lúc giảm, vì cơn bão di chuyển về phía tây và suy yếu trên đất liền.
:::

::: answer exr:wth-twenty
(a) $\qty{23.3}{hPa}$ và $\qty{11.7}{hPa}$. (b) $\qty{9.3}{°C}$. (c) Trên lon nước.
:::

::: solution exr:wth-twenty
(a) Theo @eq:wth-magnus,
$$ p_\mathrm{s}(20) = \qty{6.1094}{hPa} \times \exp\left(\frac{17.625 \times 20}{263.04}\right) = \qty{6.1094}{hPa} \times e^{1.3401} = \qty{23.3}{hPa} . $$
Một nửa của nó là $p_\mathrm{v} = \qty{11.7}{hPa}$.

(b) Theo @eq:wth-dew-point, $u = \ln 0{,}5 + 1{,}3401 = 0{,}6469$, và
$$ T_\mathrm{d} = \frac{243.04 \times 0.6469}{17.625 - 0.6469} = \qty{9.3}{°C} . $$

(c) Lon nước ở $\qty{5}{°C}$ thấp hơn điểm sương, nên nước đọng trên nó. Cốc nước ở $\qty{15}{°C}$ cao hơn điểm sương và vẫn khô.
:::

::: answer exr:wth-afternoon
(a) $53\,\%$. (b) $70\,\%$. (c) Chúng khớp với mức thấp nhất $53\,\%$ lúc 14:00 và sự tăng lên vào buổi tối.
:::

::: solution exr:wth-afternoon
(a) Theo @eq:wth-rh, với áp suất hơi nước bằng áp suất bão hoà ở điểm sương,
$$ \varphi = \frac{p_\mathrm{s}(24)}{p_\mathrm{s}(35)} = \frac{\qty{29.8}{hPa}}{\qty{56.2}{hPa}} = 0.53 . $$

(b) Áp suất hơi nước giữ ở $\qty{29.8}{hPa}$, và $p_\mathrm{s}(30) = \qty{42.4}{hPa}$. Vậy $\varphi = 29{,}8/42{,}4 = 0{,}70$.

(c) @fig:wth-day cho $53\,\%$ lúc 14:00. Các bản tin cho $\qty{30}{°C}$ từ 19:30, với điểm sương 24 tới $\qty{25}{°C}$ và độ ẩm tương đối 70 tới $75\,\%$.
:::

::: hint exr:wth-magnus-cc
Với (a), chỉ số hạng thứ hai của $\ln p_\mathrm{s}$ phụ thuộc $t$; hãy dùng quy tắc đạo hàm của một thương. Với (b), thay $T = 273{,}15 + t$, tính bằng kelvin, vào hệ số góc của Clausius và Clapeyron, với $M_\mathrm{w} = \qty{0.018015}{kg/mol}$. Với (c), so sánh $(243{,}04/283{,}04)^2$ với $(273{,}15/313{,}15)^2$.
:::

::: answer exr:wth-magnus-cc
(b) Magnus: $0{,}07252$, $0{,}06191$ và $\qty{0.05347}{K^{-1}}$; Clausius và Clapeyron: $0{,}07263$, $0{,}06185$ và $\qty{0.05316}{K^{-1}}$. (c) Từ 0 tới $\qty{40}{°C}$, hệ số góc của Magnus giảm theo thừa số $0{,}737$, gần với $0{,}732$ mà một $L_\mathrm{v}$ giảm dần cho.
:::

::: solution exr:wth-magnus-cc
(a) Lôgarit là $\ln p_\mathrm{s} = \ln(\qty{6.1094}{hPa}) + 17{,}625\,t/(243{,}04 + t)$. Theo quy tắc đạo hàm của một thương,
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\frac{17.625\,t}{243.04 + t} = 17.625\,\frac{(243.04 + t) - t}{(243.04 + t)^2} = \frac{17.625 \times 243.04}{(243.04 + t)^2} . $$
Một bước một độ C cũng là một bước một kelvin, nên đây cũng là hệ số góc theo $T$.

(b) Ở $\qty{20}{°C}$, hệ số góc của Magnus là $4283{,}6/263{,}04^2 = \qty{0.06191}{K^{-1}}$. Clausius và Clapeyron cho
$$ \frac{L_\mathrm{v}M_\mathrm{w}}{RT^2} = \frac{\qty{2.453e6}{J/kg} \times \qty{0.018015}{kg/mol}}{\const{R} \times (\qty{293.15}{K})^2} = \qty{0.06185}{K^{-1}} . $$
Ở $\qty{0}{°C}$, hai biểu thức cho $0{,}07252$ và $\qty{0.07263}{K^{-1}}$, và ở $\qty{40}{°C}$ chúng cho $0{,}05347$ và $\qty{0.05316}{K^{-1}}$. Chúng khớp nhau tốt hơn một phần trăm.

(c) Từ 0 tới $\qty{40}{°C}$, $1/T^2$ giảm theo thừa số $(273{,}15/313{,}15)^2 = 0{,}761$. Hệ số góc của Magnus giảm theo $(243{,}04/283{,}04)^2 = 0{,}737$, nhanh hơn, vì $243{,}04 + t$ tăng theo một tỉ lệ lớn hơn $273{,}15 + t$. Ẩn nhiệt cũng giảm, theo $2{,}406/2{,}501 = 0{,}962$, nên hệ số góc thật giảm theo $0{,}761 \times 0{,}962 = 0{,}732$. Dạng Magnus, với hằng số nhỏ hơn, bắt chước sự giảm của $L_\mathrm{v}$ mà không cần nhắc tới nó.
:::

::: answer exr:wth-nom
(a) Ngày 30 tháng 1. (b) $\qty{20.3}{hPa}$ và $\qty{14.0}{hPa}$; $31\,\%$. (c) Không.
:::

::: solution exr:wth-nom
(a) Điểm sương trung bình lần đầu vượt quá $\qty{12}{°C}$ vào ngày 30 tháng 1, với $\qty{13.0}{°C}$. Khi đó không khí chạm vào tường nguội xuống dưới điểm sương của nó.

(b) Áp suất hơi nước là $p_\mathrm{s}(17{,}8) = \qty{20.3}{hPa}$. Ở mặt tường, không khí chỉ chứa được $p_\mathrm{s}(12) = \qty{14.0}{hPa}$. Nó nhả ra $1 - 14{,}0/20{,}3 = 0{,}31$ lượng hơi nước của nó, gần một phần ba, thành nước trên tường.

(c) Không. Không khí ngoài trời có điểm sương cao hơn nhiều so với nhiệt độ của tường, và cửa sổ mở sẽ đưa thêm không khí đó vào. Hãy đóng cửa sổ cho tới khi tường ấm lên. Máy điều hoà ở chế độ hút ẩm lấy nước ra khỏi không khí. Máy sưởi làm tường ấm lên trên điểm sương.
:::

::: answer exr:wth-ac-water
(a) $\qty{21.2}{g}$. (b) $47\,\%$. (c) $\qty{1.7}{L}$.
:::

::: solution exr:wth-ac-water
(a) Áp suất hơi nước là $0{,}70 \times p_\mathrm{s}(30) = 0{,}70 \times \qty{42.37}{hPa} = \qty{29.7}{hPa}$. Khi đó
$$ \rho_\mathrm{v} = \frac{p_\mathrm{v}M_\mathrm{w}}{RT} = \frac{\qty{2966}{Pa} \times \qty{0.018015}{kg/mol}}{\const{R} \times \qty{303.15}{K}} = \qty{0.0212}{kg/m^3} . $$

(b) Ở dàn lạnh, áp suất hơi nước giảm còn $p_\mathrm{s}(12) = \qty{14.0}{hPa}$. Phần hơi nước còn lại là $14{,}0/29{,}7 = 0{,}47$.

(c) Mỗi mét khối không khí trong phòng mất $0{,}53 \times \qty{21.2}{g} = \qty{11.2}{g}$. Với $\qty{150}{m^3}$, đó là $\qty{1.7}{kg}$ nước mỗi giờ, tức $\qty{1.7}{L}$.
:::

::: answer exr:wth-heat
(a) Khoảng $\qty{44}{°C}$. (b) Khoảng $\qty{39}{°C}$ và $\qty{40}{°C}$; buổi mát hơn nhưng ẩm hơn. (c) Không khí sát da đã ẩm sẵn.
:::

::: solution exr:wth-heat
(a) Đường $80\,\%$ đi qua gần $\qty{44}{°C}$ ở $\qty{32}{°C}$.

(b) Buổi chiều thứ nhất nằm trên đường $40\,\%$, ở khoảng $\qty{39}{°C}$. Buổi thứ hai nằm giữa các đường 60 và $80\,\%$, ứng với khoảng 37 và $\qty{44}{°C}$, nên chỉ số của nó khoảng $\qty{40}{°C}$. Công thức cho $39{,}1$ và $\qty{40.4}{°C}$. Buổi chiều mát hơn bốn độ lại nặng nề hơn với cơ thể một chút, vì mồ hôi bay hơi chậm hơn.

(c) Quạt thay lớp không khí sát da bằng không khí trong phòng. Vào ngày khô, không khí đó hút mồ hôi nhanh. Vào ngày ẩm, áp suất hơi nước của không khí trong phòng gần bằng áp suất hơi nước ở da. Khi đó ngay cả không khí mới cũng hút được ít mồ hôi.
:::

::: answer exr:wth-two-bases
(a) $\qty{1000}{m}$ và $\qty{125}{m}$. (b) Mây xám thấp hoặc sương mù. (c) Ngày thứ nhất.
:::

::: solution exr:wth-two-bases
(a) Theo @eq:wth-cloud-base, $\qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$ và $\qty{125}{m/K} \times \qty{1}{K} = \qty{125}{m}$.

(b) Vào ngày thứ hai, không khí gần như bão hoà ngay ở mặt đất. Mây nằm thấp, chỉ cao hơn các mái nhà một chút, hoặc sương mù phủ trên cánh đồng.

(c) Ngày thứ nhất cho phi công leo tới $\qty{1000}{m}$ rồi mới gặp mây. Vào ngày thứ hai, khoảng trống dưới mây rất ít, và không khí ẩm gần bão hoà tạo ra những bọt khí bốc lên yếu.
:::

::: answer exr:wth-parcel-rise
(a) $\qty{29.1}{°C}$ và $\qty{23.1}{°C}$. (b) $\qty{1.27}{km}$. (c) $\qty{21.6}{°C}$. (d) Lệch không quá $\qty{20}{m}$.
:::

::: solution exr:wth-parcel-rise
(a) $T = 34 - 9{,}76 \times 0{,}5 = \qty{29.1}{°C}$ và $T_\mathrm{d} = 24 - 1{,}9 \times 0{,}5 = \qty{23.1}{°C}$.

(b) Khoảng cách $\qty{10}{K}$ thu hẹp với tốc độ $9{,}76 - 1{,}9 = \qty{7.86}{K/km}$, nên chúng gặp nhau ở $10/7{,}86 = \qty{1.27}{km}$.

(c) $T = 34 - 9{,}76 \times 1{,}27 = \qty{21.6}{°C}$. Điểm sương ở đó là $24 - 1{,}9 \times 1{,}27 = \qty{21.6}{°C}$, khớp với kết quả trên.

(d) Sân bay báo cáo $\qty{1250}{m}$, thấp hơn khoảng $\qty{20}{m}$. Chênh lệch này nhỏ hơn sai số làm tròn của các bản tin.
:::

::: answer exr:wth-cp
(a) $\qty{1005}{J/(kg.K)}$. (b) $\qty{18.8}{K/km}$. (c) Nguyên tử nặng hơn mang nhiều trọng lượng hơn trên mỗi mol cần nâng lên; nguyên tử không quay được thì tích trữ ít nhiệt hơn.
:::

::: solution exr:wth-cp
(a) Từ $\gamma = c_p/c_V$, ta có $c_V = c_p/\gamma$. Khi đó $c_p - c_p/\gamma = R/M$, nên $c_p(\gamma - 1)/\gamma = R/M$ và
$$ c_p = \frac{\gamma}{\gamma - 1}\,\frac{R}{M} = 3.5 \times \frac{\const{R}}{\qty{0.02896}{kg/mol}} = \qty{1005}{J/(kg.K)} . $$

(b) Với argon, $\gamma/(\gamma - 1) = 2{,}5$, nên $c_p = 2{,}5 \times \const{R}/\qty{0.03995}{kg/mol} = \qty{520.3}{J/(kg.K)}$. Theo @eq:wth-dry-lapse, $\Gamma_\mathrm{d} = \qty{9.807}{m/s^2}/\qty{520.3}{J/(kg.K)} = \qty{18.8}{K/km}$.

(c) Năng lượng để nâng một mol lên một mét là $Mg$, nên một mol nặng hơn tốn nhiều năng lượng hơn. Mỗi mol khí tích trữ nhiệt trong chuyển động của các hạt của nó. Một phân tử không khí còn quay quanh hai trục. Vậy ở áp suất không đổi, một mol không khí nhận $7R/2$ cho mỗi kelvin, còn một mol argon nhận $5R/2$. Argon phải trả nhiều năng lượng hơn cho mỗi mét và có ít nhiệt hơn để trả, nên nhiệt độ của nó giảm nhanh hơn.
:::

::: hint exr:wth-mountain
Theo dõi không khí qua ba bước: khô cho tới chân mây, theo @eq:wth-cloud-base; ẩm với $\qty{5}{K/km}$ cho tới đỉnh núi; khô suốt đường xuống. Với (d), tìm điểm sương ở bờ biển, rồi dùng $\varphi = p_\mathrm{s}(T_\mathrm{d})/p_\mathrm{s}(T)$ với @eq:wth-magnus.
:::

::: answer exr:wth-mountain
(a) $\qty{700}{m}$, $\qty{22.1}{°C}$. (b) $\qty{17.1}{°C}$. (c) $\qty{33.7}{°C}$. (d) $45\,\%$ ở bờ biển, so với $79\,\%$ ở chân núi.
:::

::: solution exr:wth-mountain
(a) Khoảng cách là $27 - 23 = \qty{4}{K}$, nên chân mây ở $\qty{125}{m/K} \times \qty{4}{K} = \qty{500}{m}$ phía trên chân núi, tức ở $\qty{700}{m}$. Không khí đã nguội theo gradien khô tới $27 - 9{,}76 \times 0{,}5 = \qty{22.1}{°C}$.

(b) Từ $\qty{700}{m}$ tới $\qty{1700}{m}$, nó nguội với tốc độ $\qty{5}{K/km}$, tới $22{,}1 - 5 \times 1{,}0 = \qty{17.1}{°C}$.

(c) Nó đi xuống $\qty{1700}{m}$ theo gradien khô và ấm lên tới $17{,}1 + 9{,}76 \times 1{,}7 = \qty{33.7}{°C}$.

(d) Điểm sương ở bờ biển là $17{,}1 + 1{,}8 \times 1{,}7 = \qty{20.2}{°C}$. Khi đó $\varphi = p_\mathrm{s}(20{,}2)/p_\mathrm{s}(33{,}7) = 23{,}6/52{,}3 = 0{,}45$. Ở chân núi, nó là $p_\mathrm{s}(23)/p_\mathrm{s}(27) = 0{,}79$. Không khí đã để lại một phần nước của nó thành mưa trên sườn đón gió. Ẩn nhiệt của lượng nước đó ở lại trong không khí, nên không khí tới bờ biển nóng hơn và khô hơn lúc rời chân núi.
:::
