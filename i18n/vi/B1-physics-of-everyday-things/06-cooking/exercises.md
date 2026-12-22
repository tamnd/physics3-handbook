---
title: Bài tập
source: content/B1-physics-of-everyday-things/06-cooking/exercises.md
source_hash: "43ebef55"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Giá trị ghi là giá trị mô hình là số tròn dùng cho mô hình, không phải kết quả đo. Trừ khi bài cho giá trị khác, hãy lấy $\rho = \qty{1000}{kg/m^3}$ và $D = \qty{1.5e-7}{m^2/s}$ cho trứng, $D = \qty{1.4e-7}{m^2/s}$ cho thịt, và $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$ cho phần khô của thức ăn.

## Dòng nhiệt

::: exercise exr:cok-glass-dish (Khay thủy tinh và khay thép) {level=1 kind=computation}
Một khay nướng bằng thủy tinh, $k = \qty{1.4}{W/(m K)}$, có đáy dày $\qty{5.0}{mm}$. Một khay bằng thép không gỉ, $k = \qty{14.9}{W/(m K)}$, có đáy dày $\qty{1.0}{mm}$. (a) Hãy tìm mật độ dòng nhiệt qua mỗi đáy khi hiệu nhiệt độ giữa hai mặt đáy là $\qty{15}{K}$. (b) Hiệu nhiệt độ nào đẩy được mật độ dòng nhiệt của khay thủy tinh qua khay thép? (c) Với cùng cái đáy và cùng hiệu nhiệt độ, thép truyền nhiệt nhiều hơn thủy tinh bao nhiêu lần?
:::

::: exercise exr:cok-clad-pan (Chảo có lớp nhôm) {level=2 kind=derivation}
Đáy của một cái chảo tốt có lớp nhôm dày $\qty{4.0}{mm}$ nằm dưới lớp thép không gỉ dày $\qty{3.0}{mm}$ (@fig:cok-exr-clad). Hai lớp áp sát nhau, và cùng một mật độ dòng nhiệt $q$ đi qua cả hai. (a) Dùng @eq:cok-flux cho từng lớp để chứng tỏ hiệu nhiệt độ giữa hai mặt của cả đáy là $q\,(d_1/k_1 + d_2/k_2)$. (b) Hãy tìm hiệu này với mật độ dòng nhiệt $\qty{6.37e4}{W/m^2}$ của @ex:cok-pan. Lớp nào chiếm phần lớn hiệu nhiệt độ? (c) Lớp nhôm không có mặt ở đó để truyền nhiệt lên trên. Nó dùng để làm gì? Hãy nghĩ tới ngọn lửa chỉ đốt nóng một vành tròn dưới chảo.
:::

::: figure fig:cok-exr-clad {fig=b1-06-exr-clad width=0.75}
Đáy chảo có hai lớp: nhôm dày $d_1$, độ dẫn nhiệt $k_1$ ở dưới, thép không gỉ dày $d_2$, độ dẫn nhiệt $k_2$ ở trên. Mật độ dòng nhiệt $q$ đi qua cả hai lớp. Bên phải, nhiệt độ giảm theo một đường thẳng trong mỗi lớp, thoai thoải trong nhôm và dốc trong thép.
:::

::: exercise exr:cok-kettle (Đun nước pha trà) {level=1 kind=computation}
Một ấm đun nước $\qty{2.0}{kW}$ chứa $\qty{1.5}{kg}$ nước ở $\qty{20}{°C}$. (a) Dùng @eq:cok-heat và giá trị $c_p$ của nước trong @sec:cok-heat-flow để tìm năng lượng đưa nước lên $\qty{100}{°C}$. (b) Hãy tìm thời gian, nếu toàn bộ công suất của ấm đi vào nước. (c) Giả sử ấm mất thời gian dài hơn đáp án của bạn 10 phần trăm. Phần năng lượng còn lại đi đâu?
:::

::: exercise exr:cok-potato-chicken (Hai món trong một lò) {level=1 kind=computation}
Một củ khoai tây $\qty{0.25}{kg}$ chứa 79 phần trăm nước, và một miếng ức gà $\qty{0.25}{kg}$ chứa 73 phần trăm nước, đây là các giá trị mô hình. (a) Hãy tìm nhiệt dung riêng của mỗi món bằng @eq:cok-mix. (b) Hãy tìm năng lượng làm nóng mỗi món từ $\qty{5}{°C}$ lên $\qty{75}{°C}$. (c) Món cần nhiều năng lượng hơn có cần nhiều thời gian hơn không? Hãy nêu lí do dựa vào @sec:cok-heat-flow.
:::

## Thời gian khuếch tán

::: exercise exr:cok-beef-d (Hệ số khuếch tán nhiệt của thịt bò) {level=1 kind=computation}
Thịt bò nạc có $k = \qty{0.45}{W/(m K)}$, $\rho = \qty{1050}{kg/m^3}$ và $c_p = \qty{3500}{J/(kg K)}$, đây là các giá trị mô hình. (a) Hãy tìm hệ số khuếch tán nhiệt của nó bằng @eq:cok-diffusivity. (b) So sánh với giá trị của nước ở $\qty{20}{°C}$ trong @ex:cok-water-d. (c) Thời gian của @ex:cok-steak thay đổi bao nhiêu lần nếu bạn dùng giá trị này?
:::

::: exercise exr:cok-thin-steak (Miếng bít tết mỏng) {level=1 kind=computation}
Một miếng bít tết dày $\qty{1.0}{cm}$ lấy từ tủ lạnh ở $\qty{5}{°C}$ cho vào nồi nước ở $\qty{60}{°C}$. (a) Dùng @eq:cok-slab-time để tìm thời điểm tâm của nó đạt $\qty{55}{°C}$. (b) Kiểm tra đáp án bằng định luật bình phương và @ex:cok-steak. (c) Ở thời điểm này, số hạng đầu của @eq:cok-slab-series có đủ không?
:::

::: exercise exr:cok-frying (Rán thì nhiệt vào sâu tới đâu?) {level=2 kind=computation}
Một miếng thịt dày nằm trong chảo nóng, và mặt dưới của nó được giữ ở nhiệt độ cố định; đây là mô hình của việc rán. Dùng @eq:cok-erf với $D = \qty{1.4e-7}{m^2/s}$. (a) Sau $\qty{2}{min}$, một nửa bước nhảy nhiệt độ đã tới độ sâu nào? (b) Cần bao lâu để một nửa bước nhảy nhiệt độ tới độ sâu $\qty{10}{mm}$? (c) Vì sao người nấu lật miếng bít tết dày, và vì sao miếng bít tết dày cần thêm một cách làm nóng thứ hai, chẳng hạn lò nướng?
:::

::: exercise exr:cok-turkey-predict (Con gà tây ngoài bảng) {level=2 kind=data}
Dùng đường khớp của @sec:cok-diffusion, $t = \qty{1.04}{h} \times (m/\unit{kg})^{0{,}68}$, từ tập dữ liệu `usda-roasting`. (a) Hãy tìm thời gian quay con gà tây nguyên con không nhồi nặng $\qty{7.0}{kg}$. (b) Hãy tìm thời gian cho con gà tây nhỏ $\qty{3.0}{kg}$. (c) Bảng bắt đầu từ 8 pao, tức $\qty{3.6}{kg}$. Vì sao đáp án (b) kém tin cậy hơn đáp án (a)? Trong bếp bạn sẽ làm gì?
:::

## Luộc trứng

::: exercise exr:cok-quail-egg (Trứng cút) {level=1 kind=computation}
Một quả trứng cút có khối lượng khoảng $\qty{10}{g}$. Hãy coi nó là quả trứng mô hình của @sec:cok-egg, cùng hình dạng và cùng $D$. (a) Hãy tìm $\tau$ của nó từ giá trị của quả trứng $\qty{60}{g}$, bằng định luật bình phương. (b) Hãy tìm thời gian luộc chín nó, bắt đầu từ $\qty{4}{°C}$ trong nước ở $\qty{100}{°C}$. (c) Kiểm tra đáp án (b) bằng thời gian của @ex:cok-egg-60 và định luật $t \propto m^{2/3}$.
:::

::: exercise exr:cok-ostrich-egg (Trứng đà điểu) {level=2 kind=estimation}
Một quả trứng đà điểu có khối lượng khoảng $\qty{1.4}{kg}$. (a) Hãy ước lượng thời gian luộc chín nó, bắt đầu từ $\qty{4}{°C}$ trong nước sôi ở $\qty{100}{°C}$, bằng mô hình của @sec:cok-egg. (b) Vỏ trứng đà điểu dày khoảng $\qty{2}{mm}$, còn vỏ trứng gà dày khoảng $\qty{0.3}{mm}$. Mô hình bỏ qua vỏ cho thời gian quá ngắn hay quá dài?
:::

::: exercise exr:cok-pressure-cooker (Luộc trứng trong nồi áp suất) {level=2 kind=computation}
Trong nồi áp suất, nước sôi ở khoảng $\qty{120}{°C}$, đây là giá trị mô hình. (a) Hãy tìm thời gian luộc chín quả trứng của @ex:cok-egg-60, bắt đầu từ $\qty{4}{°C}$, bằng @eq:cok-egg-time. (b) So sánh với thời gian ở mực nước biển và trên Phan Xi Păng. (c) Vì sao phần lợi khi đi từ $\qty{100}{°C}$ lên $\qty{120}{°C}$ nhỏ hơn phần thiệt khi đi từ $\qty{100}{°C}$ xuống $\qty{89.5}{°C}$?
:::

::: exercise exr:cok-sphere-mode (Dạng phân bố nhiệt tắt chậm nhất trong hình cầu) {level=3 kind=derivation}
Khi nhiệt độ trong hình cầu chỉ phụ thuộc vào khoảng cách $r$ tới tâm, phương trình truyền nhiệt có dạng
$$ \frac{\partial T}{\partial t} = \frac{D}{r^2}\,\frac{\partial}{\partial r}\!\left(r^2\,\frac{\partial T}{\partial r}\right) . $$
(a) Hãy chứng tỏ $\theta_1 = \dfrac{\sin(\beta r)}{\beta r}\,e^{-D\beta^2 t}$ là nghiệm với mọi số $\beta$. Gợi ý: trước hết chứng tỏ $u = r\theta_1$ thoả mãn $\partial u/\partial t = D\,\partial^2 u/\partial r^2$. (b) Giá trị nào của $\beta$ làm $\theta_1$ bằng không ở bề mặt $r = R$ mà không có điểm không nào bên trong? Hãy chứng tỏ nó cho số hạng đầu của @eq:cok-sphere-series và thời gian $\tau = R^2/(\pi^2 D)$. (c) Hãy chứng tỏ số hạng thứ hai của chuỗi giảm theo thừa số $e^{-3t/\tau}$ so với số hạng đầu. Thừa số này bằng bao nhiêu ở $t = 2\tau$?
:::
