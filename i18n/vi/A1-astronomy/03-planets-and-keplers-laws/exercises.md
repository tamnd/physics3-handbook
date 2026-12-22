---
title: Bài tập
source: content/A1-astronomy/03-planets-and-keplers-laws/exercises.md
source_hash: "0e68f84b"
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy năm thiên văn là $T_\mathrm{yr} = \qty{365.256}{d}$ và \const{au} cho đơn vị thiên văn, và coi các quỹ đạo là đường tròn trừ khi bài tập nói khác.

## Những kẻ lang thang

::: exercise exr:kep-venus-period (Năm của Sao Kim) {level=1 kind=computation}
Từ năm 2010 đến năm 2035, trung bình cứ 583,9 ngày Sao Kim lại đi qua giữa Trái Đất và Mặt Trời một lần. (a) Dùng @eq:kep-synodic-inner để tìm chu kì thiên văn của Sao Kim. (b) Trong một chu kì giao hội, Sao Kim đi quanh Mặt Trời bao nhiêu vòng, và Trái Đất bao nhiêu vòng? (c) Năm chu kì giao hội của Sao Kim gần như đúng bằng tám năm. Điều này có nghĩa gì đối với vị trí của Sao Kim trên bầu trời ở hai thời điểm cách nhau tám năm?
:::

::: exercise exr:kep-ceres (Chu kì giao hội của Ceres) {level=1 kind=computation}
Hành tinh lùn Ceres đi quanh Mặt Trời trong 4,60 năm. (a) Tìm chu kì giao hội của nó theo ngày. (b) Nhìn từ Mặt Trời, Ceres đi được bao nhiêu độ trên quỹ đạo của nó từ một lần xung đối đến lần tiếp theo? (c) Lần xung đối tiếp theo ở chòm sao hoàng đạo nào, so với lần trước?
:::

::: exercise exr:kep-jupiter-gaps (Chu kì của Sao Mộc từ các lần xung đối) {level=2 kind=data}
23 khoảng cách giữa 24 lần xung đối của Sao Mộc từ năm 2010 đến năm 2035 có giá trị trung bình 399,08 ngày, theo JPL Horizons [@horizons2026]. Chu kì giao hội tính từ các quỹ đạo trung bình là 398,88 ngày. (a) Tìm chu kì thiên văn của Sao Mộc từ mỗi giá trị trong hai giá trị đó. (b) Chứng minh rằng một thay đổi nhỏ $\delta T_\mathrm{syn}$ của chu kì giao hội của một hành tinh ngoài làm chu kì thiên văn của nó thay đổi khoảng $(T_\mathrm{sid}/T_\mathrm{syn})^2\,\delta T_\mathrm{syn}$, và tìm hệ số đó cho Sao Mộc và cho Sao Hỏa. (c) Đề xuất một cách tốt hơn để tìm chu kì của Sao Mộc từ bầu trời.
:::

::: exercise exr:kep-retrograde-rate (Sao Hỏa đi lùi nhanh đến đâu?) {level=2 kind=estimation}
Ở lần xung đối, Mặt Trời, Trái Đất và Sao Hỏa thẳng hàng, và hai hành tinh chuyển động cùng chiều, vuông góc với đường thẳng đó. Lấy $\qty{29.8}{km/s}$ cho Trái Đất ở $\qty{1}{au}$ và $\qty{24.1}{km/s}$ cho Sao Hỏa ở $\qty{1.524}{au}$. (a) Tìm tốc độ của Sao Hỏa so với Trái Đất, và hướng của nó. (b) Tìm góc mà Sao Hỏa di chuyển mỗi ngày so với các sao ở xa, và hướng của nó. (c) Horizons cho $\qty{0.40}{°}$ mỗi ngày về phía tây vào ngày 16 tháng 1 năm 2025, khi Sao Hỏa cách Trái Đất $\qty{0.644}{au}$. Vì sao giá trị thực lớn hơn giá trị của bạn? (d) Làm tương tự cho Sao Mộc ở $\qty{5.20}{au}$ với $\qty{13.1}{km/s}$.
:::

## Thang đo của Copernicus

::: exercise exr:kep-mercury-ellipse (Quỹ đạo của Sao Thủy từ các ly giác) {level=2 kind=data}
Các ly giác cực đại của Sao Thủy từ năm 2010 đến năm 2035 chạy từ $\qty{17.86}{°}$ đến $\qty{27.83}{°}$ (@fig:kep-mercury-elongations). (a) Dùng @eq:kep-inner-radius để tìm khoảng cách nhỏ nhất và lớn nhất của Sao Thủy đến Mặt Trời. (b) Khoảng cách nhỏ nhất và lớn nhất của một elip là $a(1 - e)$ và $a(1 + e)$ (M1, @eq:apsides). Tìm $a$ và tâm sai $e$ của quỹ đạo Sao Thủy, và so sánh với 0,387 au và 0,206. (c) Giả thiết nào của @der:kep-inner-radius không đúng với Sao Thủy, và vì sao các con số vẫn ra gần đúng?
:::

::: exercise exr:kep-saturn-quadrature (Khoảng cách của Sao Thổ từ vị trí vuông góc) {level=2 kind=data}
Từ năm 2010 đến năm 2035, Sao Thổ đến vị trí vuông góc phía đông trung bình 88,34 ngày sau lần xung đối, và đến vị trí vuông góc phía tây trung bình 88,78 ngày trước đó, theo JPL Horizons [@horizons2026]. Chu kì giao hội của nó là 378,09 ngày. (a) Tìm bán kính quỹ đạo của Sao Thổ từ mỗi khoảng thời gian trong hai khoảng đó. (b) So sánh với bán kính ngày nay, $\qty{9.54}{au}$. (c) Chứng minh rằng một sai số $\delta t$ của $\Delta t$ làm bán kính thay đổi một tỉ lệ $\tan\theta \times \qty{360}{°} \times \delta t/T_\mathrm{syn}$, với góc tính bằng radian, và tìm sai số của $a$ ứng với sai số một ngày. (d) Vì sao Sao Hỏa là hành tinh tốt hơn nhiều so với Sao Thổ cho phương pháp này?
:::

::: exercise exr:kep-earth-from-mars (Trái Đất nhìn từ Sao Hỏa) {level=1 kind=computation}
Một nhà du hành trên Sao Hỏa quan sát Trái Đất. (a) Với cô ấy, Trái Đất là hành tinh trong hay hành tinh ngoài? (b) Tìm ly giác cực đại của Trái Đất so với Mặt Trời, nhìn từ Sao Hỏa. (c) Chu kì giao hội của Trái Đất nhìn từ Sao Hỏa là bao nhiêu? (d) Khi Trái Đất ở giao hội dưới nhìn từ Sao Hỏa, thì nhìn từ Trái Đất Sao Hỏa ở đâu?
:::
