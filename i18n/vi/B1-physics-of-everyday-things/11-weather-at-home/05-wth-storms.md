---
title: Frông và bão
source: content/B1-physics-of-everyday-things/11-weather-at-home/05-wth-storms.md
source_hash: "87e5992c"
translator: agent
reviewed_by: ""
---

Phần lớn các ngày, thời tiết Hà Nội thay đổi chậm, theo Mặt Trời và theo thuỷ triều của @sec:wth-air-pressure. Mỗi mùa có vài lần nó thay đổi chỉ trong một giờ. Gió đổi hướng, nhiệt độ tụt xuống, áp suất nhảy lên và mưa bắt đầu rơi. @sec:wth-air-pressure đã gặp hai ngày như thế, đợt không khí lạnh tháng 1 năm 2024 và Bão Yagi. Mục này giải thích chúng bằng các công cụ của chương: trọng lượng của cột không khí, điểm sương, và sự nguội đi của không khí bốc lên.

## Hai loại không khí

Không khí nằm nhiều ngày trên một vùng sẽ mang nhiệt độ và lượng nước của vùng đó. Trên Siberia vào mùa đông, nó trở nên lạnh và khô. Trên Biển Đông vào mùa hè, nó trở nên ấm và ẩm. Một khối không khí như vậy, thường rộng cả nghìn kilômét, là một [khối khí]{.idx}. Ở các mục trước, "khối khí" chỉ một lượng nhỏ không khí đang bốc lên; ở đây nó trải rộng trên cả một vùng. Mùa đông, gió mùa đông bắc đẩy các khối khí lạnh xuống phía nam vào Việt Nam, còn mùa hè, gió mùa tây nam mang các khối khí ấm từ biển vào.

Hai khối khí không trộn vào nhau nhanh. Ở chỗ chúng gặp nhau, sự chuyển từ khối này sang khối kia dồn vào một dải hẹp.

::: definition def:wth-front (Frông)
**Frông** là ranh giới hẹp giữa hai khối khí có nhiệt độ khác nhau, và vì thế có khối lượng riêng khác nhau. Ở [frông lạnh]{.idx}, không khí lạnh tiến lên và luồn xuống dưới không khí ấm. Ở [frông nóng]{.idx}, không khí ấm tiến lên và trườn lên trên không khí lạnh.
:::

Không khí lạnh đặc hơn, nên nó luôn nằm dưới, như cái nêm sát mặt đất. Theo @eq:gas-density, không khí ở $\qty{19}{°C}$ và $\qty{1020}{hPa}$ có khối lượng riêng $\qty{1.216}{kg/m^3}$. Không khí ở $\qty{23}{°C}$ và $\qty{1015}{hPa}$ có $\qty{1.194}{kg/m^3}$. Chênh lệch chỉ $2\,\%$, nhưng nó quyết định khối nào nằm trên.

Đợt không khí lạnh ngày 20 tháng 1 năm 2024 trong @fig:wth-week là một frông lạnh kiểu này. Phía sau nó, điểm sương giảm từ $\qty{20}{°C}$ xuống $\qty{4}{°C}$, dấu hiệu của khối khí từ phương bắc khô hanh. Một frông vào mùa xuân, khi không khí lạnh yếu hơn, cho thấy cùng những bước ấy trong vài giờ.

## Frông ngày 19 tháng 3 năm 2024

Đợt nồm của @sec:wth-clouds kết thúc bằng một frông lạnh. @fig:wth-front cho thấy năm ngày bản tin ở Nội Bài quanh thời điểm đó. Trước frông, từ 16 tới 18 tháng 3, gió nhẹ thổi từ hướng đông nam, và $T$ với $T_\mathrm{d}$ chỉ cách nhau một hai độ.

::: figure fig:wth-front {fig=b1-11-front width=1}
Một frông lạnh ở Nội Bài, 16 tới 20 tháng 3 năm 2024, giờ địa phương [@smith2011]. (a)~Nhiệt độ $T$ và điểm sương $T_\mathrm{d}$. (b)~Áp suất, với các mũi tên sáu giờ một lần chỉ hướng gió thổi tới. Đường nét đứt đánh dấu frông, lúc 6:00 ngày 19 tháng 3.
:::

Lúc 5:30 ngày 19 tháng 3, nhiệt độ là $\qty{23}{°C}$ với điểm sương $\qty{22}{°C}$, và trời mưa. Tới 6:00, gió đã chuyển sang hướng đông bắc và mạnh lên từ $\qty{1.5}{m/s}$ tới $\qty{8.2}{m/s}$. Nhiệt độ đã giảm xuống $\qty{20}{°C}$, và gió giật đạt $\qty{13.9}{m/s}$ lúc 7:30. Tới 10:00, nhiệt độ là $\qty{18}{°C}$ trong mưa rào, và áp suất đã tăng từ $\qty{1016}{hPa}$ lên $\qty{1022}{hPa}$. Một ngày sau, điểm sương là $\qty{15}{°C}$, áp suất $\qty{1025}{hPa}$, và trời quang.

Mức tăng của áp suất cho ta biết lớp không khí lạnh dày bao nhiêu. Lớp không khí lạnh dày $D$ đặc hơn không khí ấm mà nó thế chỗ một phần $\Delta T/T$. Trọng lượng thêm của nó cộng $\Delta p = p\,(\Delta T/T)(D/H)$ vào áp suất ở mặt đất, với $H$ là độ cao thang của @eq:wth-sea-level.

::: example ex:wth-front-depth (Không khí lạnh dày bao nhiêu?)
Từ 5:30 tới 10:00 ngày 19 tháng 3, áp suất ở Nội Bài tăng $\qty{6}{hPa}$, và nhiệt độ giảm $\qty{5}{K}$, xuống $\qty{18}{°C}$. Lớp không khí lạnh phía sau frông dày bao nhiêu?

*Ước lượng.* Không khí lạnh đặc hơn $2\,\%$. Muốn thêm vài héctôpascan, tức vài phần nghìn trọng lượng của toàn bộ không khí, cần một lớp dày bằng một hai phần mười $H$, cỡ một kilômét hơn.

*Lời giải.* Một phần của mức tăng là thuỷ triều hằng ngày. Vào tháng 3, thuỷ triều nâng áp suất từ $\qty{-0.25}{hPa}$ lúc 5:00 lên $\qty{2.75}{hPa}$ lúc 10:00, tức tăng $\qty{3}{hPa}$. Vậy phần do frông là $\Delta p = \qty{3}{hPa}$. Ở $T = \qty{291.15}{K}$, độ cao thang là $H = RT/(M g) = \qty{8520}{m}$. Khi đó
$$ D = \frac{\Delta p}{p}\,\frac{T}{\Delta T}\,H = \frac{3}{1016} \times \frac{291.15}{5} \times \qty{8520}{m} = \qty{1.5}{km} . $$

*Kiểm tra.* Sau frông, sân bay ghi mây có chân ở $\qty{1036}{m}$ lúc 7:00 và $\qty{1494}{m}$ lúc 8:00. Lớp mây đó nằm gần đỉnh cái nêm lạnh, nơi không khí ấm trườn lên trên nó, đúng ở độ dày ta vừa tìm.
:::

## Vì sao frông mang tới mây

Cái nêm lạnh rất mỏng. Frông lạnh cao thêm khoảng một mét cho mỗi 50 tới 100 mét dọc theo mặt đất, còn frông nóng khoảng một mét cho mỗi 200 mét [@wallace2006]. @fig:wth-front-section cho thấy hình dạng đó, với chiều cao được kéo giãn. Không khí ấm phía trước frông lạnh bị đẩy lên theo sườn cái nêm. Khi bốc lên, nó nguội theo gradien khô của @sec:wth-lapse-rate cho tới khi đạt điểm sương, rồi mây hình thành.

::: figure fig:wth-front-section {fig=b1-11-front-section width=1}
Hình vẽ phác mặt cắt của một frông lạnh, với chiều cao kéo giãn khoảng 50 lần. Không khí lạnh (bên trái) di chuyển sang phải và luồn xuống dưới không khí ấm và ẩm. Không khí ấm bốc lên trên cái nêm, nguội đi, và tạo thành mây và mưa phía trên frông. Hình vẽ không theo tỉ lệ.
:::

Không khí ấm không cần bốc lên cao lắm. Sáng ngày 19 tháng 3, nó có $T - T_\mathrm{d} = \qty{1}{K}$, nên theo @eq:wth-cloud-base chân mây của nó ở độ cao khoảng $\qty{125}{m}$. Bị đẩy lên $\qty{1.5}{km}$ theo cái nêm, nó lên cao hơn nhiều so với độ cao đạt điểm sương, và cho mưa. Phía sau frông, không khí lạnh và khô có chân mây cao hơn nhiều, và trời quang dần. Frông nóng dốc thoải tới mức mây của nó tới trước tiên dưới dạng mây cao và mỏng, cách vùng mưa hàng trăm kilômét.

## Bên trong một cơn bão

Bão là vùng áp thấp sống nhờ biển ấm. Trên mặt nước ấm hơn khoảng $\qty{26}{°C}$, không khí xoáy vào phía tâm dọc theo mặt biển và nhận thêm hơi nước. Gần tâm, nó bốc lên trong một vòng mây cao, gọi là thành mắt bão, và hơi nước ngưng tụ. Ẩn nhiệt làm ấm không khí ở lõi bão. Ở chính giữa, trong mắt bão, không khí chìm xuống chậm và bầu trời có thể quang. Các dải mưa xoắn nằm xa hơn ra ngoài. @fig:wth-typhoon cho thấy các phần đó.

::: figure fig:wth-typhoon {fig=b1-11-typhoon width=1}
Hình vẽ phác mặt cắt của một cơn bão. Không khí xoáy vào dọc theo mặt biển, bốc lên trong thành mắt bão và chảy ra ở trên cao, gần đỉnh tầng đối lưu. Trong mắt bão ở tâm, không khí chìm xuống. Các dải mưa nằm bên ngoài thành mắt bão. Hình vẽ không theo tỉ lệ.
:::

Vì sao áp suất ở tâm bão thấp như vậy? Cột không khí trên mắt bão ấm hơn, và vì thế nhẹ hơn, không khí xung quanh. Áp suất bên trong và bên ngoài gần bằng nhau ở trên cao, gần $\qty{15}{km}$. Dưới đó, càng xuống sâu thì áp suất trong cột khí ấm tăng ít hơn trong cột khí lạnh.

::: example ex:wth-warm-core (Lõi ấm của Yagi)
Lúc mạnh nhất, Yagi có áp suất $\qty{915}{hPa}$ ở tâm [@wmo2025asia], so với khoảng $\qty{1010}{hPa}$ ở vùng không khí xa tâm. Giả sử hai cột khí có cùng áp suất ở $D = \qty{15}{km}$, và không khí xung quanh có nhiệt độ trung bình $\overline{T} = \qty{250}{K}$. Lõi bão phải ấm hơn bao nhiêu?

*Ước lượng.* Hai áp suất khác nhau $10\,\%$. Cột khí sâu khoảng hai độ cao thang, nên một cột ấm hơn $5\,\%$, khoảng $\qty{12}{K}$, là đủ.

*Lời giải.* Như trong @eq:wth-sea-level, áp suất trong mỗi cột tăng theo chiều đi xuống như $e^{z/H}$, với $H = R\overline{T}/(M g)$. Cột ấm hơn một lượng $\Delta T$ có $H$ lớn hơn một phần $\Delta T/\overline{T}$, nên
$$ \ln\frac{p_\mathrm{out}}{p_\mathrm{in}} = \frac{D}{H}\,\frac{\Delta T}{\overline{T}} . $$
Với $H = \qty{7318}{m}$ ở $\qty{250}{K}$ và $\ln(1010/915) = 0{,}0988$,
$$ \Delta T = \overline{T}\,\frac{H}{D}\,\ln\frac{p_\mathrm{out}}{p_\mathrm{in}} = \qty{250}{K} \times \frac{7318}{15000} \times 0.0988 = \qty{12}{K} . $$

*Kiểm tra.* Làm ấm $\qty{1e4}{kg}$ không khí trên mỗi mét vuông thêm $\qty{12}{K}$ cần $\qty{1e4}{kg} \times \qty{1005}{J/(kg.K)} \times \qty{12}{K} = \qty{1.2e8}{J}$. Với ẩn nhiệt $\qty{2.45}{MJ/kg}$, lượng nhiệt đó được nhả ra khi $\qty{49}{kg}$ hơi nước ngưng tụ, tức $\qty{49}{mm}$ mưa. Thành mắt bão mưa chừng đó chỉ trong vài giờ.
:::

Trên đất liền, bão mất nguồn nước ấm. Lõi bão nguội đi và vùng áp thấp đầy dần, như Yagi sau khi đổ bộ ngày 7 tháng 9.

Gió ở Nội Bài cho thấy Yagi đã đi đâu. @fig:wth-yagi-turn vẽ gió hai giờ một lần. Một quy tắc năm 1857 của Buys Ballot nói rằng ở bán cầu bắc, người đứng sao cho gió thổi sau lưng sẽ có vùng áp thấp ở bên tay trái. Gần mặt đất, ma sát làm gió lệch khoảng $30°$ vào phía vùng áp thấp, nên vùng áp thấp nằm hơi chếch về phía trước bên tay trái [@wallace2006].

::: figure fig:wth-yagi-turn {fig=b1-11-yagi-turn width=1}
Gió ở Nội Bài từ 6:00 ngày 7 tháng 9 tới 6:00 ngày 8 tháng 9 năm 2024, giờ địa phương [@smith2011]. Mỗi mũi tên chỉ hướng gió thổi tới, với độ dài theo tốc độ trung bình. Gió quay theo chiều kim đồng hồ, từ hướng tây bắc qua hướng bắc và hướng đông tới hướng đông nam.
:::

Lúc 18:00, gió thổi từ hướng $330°$, nên vùng áp thấp nằm ở phía đông. Tới nửa đêm, gió thổi từ hướng $100°$, và vùng áp thấp ở phía tây nam. Tâm Yagi đã đi qua phía nam sân bay, di chuyển về phía tây, và gió quay theo chiều kim đồng hồ khi bão đi qua.

::: check chk:wth-storms
1. Vì sao không khí lạnh ở frông nằm dưới không khí ấm, và không bao giờ nằm trên?
2. Áp suất tăng sau khi frông lạnh đi qua. Hãy giải thích vì sao, dựa vào trọng lượng của cột không khí.
3. Ngày 19 tháng 3, không khí ấm phía trước frông có chân mây gần $\qty{125}{m}$. Sau frông, sân bay ghi $T = \qty{20}{°C}$ và $T_\mathrm{d} = \qty{15}{°C}$. Theo @eq:wth-cloud-base, chân mây mới ở đâu?
4. Trong một cơn bão, gió ở nhà bạn đổi từ hướng bắc sang hướng tây. Vùng áp thấp đã đi qua phía bắc hay phía nam nhà bạn?
:::
