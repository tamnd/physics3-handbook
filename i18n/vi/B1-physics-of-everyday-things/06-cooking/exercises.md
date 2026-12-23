---
title: Bài tập
source: content/B1-physics-of-everyday-things/06-cooking/exercises.md
source_hash: "19f22bee"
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

## Bề mặt

::: exercise exr:cok-potato-oven (Củ khoai tây trong lò nướng và trong nồi) {level=1 kind=computation}
Một củ khoai tây có bán kính $\qty{3.0}{cm}$ và $k = \qty{0.6}{W/(m K)}$, là các giá trị mô hình. (a) Tìm số Biot của nó trong lò nướng, với $h = \qty{20}{W/(m^2 K)}$. (b) Tìm số Biot trong nước sôi, với $h = \qty{1500}{W/(m^2 K)}$. (c) Mô hình của @sec:cok-egg đúng cho trường hợp nào trong hai trường hợp? Trong trường hợp kia, điều gì quyết định tốc độ?
:::

::: exercise exr:cok-grape (Quả nho trong tủ lạnh và trong nước đá) {level=2 kind=computation}
Một quả nho có bán kính $\qty{1.0}{cm}$, $\rho = \qty{1000}{kg/m^3}$, $c_p = \qty{3700}{J/(kg K)}$ và $k = \qty{0.6}{W/(m K)}$, là các giá trị mô hình. Nó bắt đầu ở $\qty{25}{°C}$, và bạn muốn nó ở $\qty{10}{°C}$. (a) Trong không khí lặng của tủ lạnh ở $\qty{4}{°C}$, $h = \qty{8}{W/(m^2 K)}$. Tìm $\mathrm{Bi}$ và $\tau$ theo @eq:cok-lumped-tau, và thời gian để đạt $\qty{10}{°C}$. (b) Trong nước đá ở $\qty{0}{°C}$, $h = \qty{500}{W/(m^2 K)}$. Tìm $\mathrm{Bi}$, và dùng @eq:cok-egg-time với $D = \qty{1.6e-7}{m^2/s}$ để tìm khi nào tâm đạt $\qty{10}{°C}$. (c) Nước đá nhanh hơn bao nhiêu lần?
:::

::: exercise exr:cok-tea-60 (Chờ trà nguội) {level=1 kind=computation}
Lấy tách trà của @ex:cok-tea, với $\tau = \qty{25}{min}$ trong căn phòng ở $\qty{20}{°C}$. Bạn thích uống trà ở $\qty{60}{°C}$. (a) Trà chưa có sữa cần bao lâu để nguội từ $\qty{90}{°C}$ xuống $\qty{60}{°C}$? (b) Nếu cho sữa trước, bắt đầu từ $\qty{82.27}{°C}$ với $\tau = \qty{27.5}{min}$ của hỗn hợp, thì cần bao lâu? (c) Nếu cho sữa sau, bạn phải thêm sữa khi trà ở nhiệt độ nào để hỗn hợp ở $\qty{60}{°C}$? Đó là lúc nào?
:::

::: exercise exr:cok-two-times (Thời gian khối và thời gian khuếch tán) {level=3 kind=derivation}
Một hình cầu bán kính $R$ có thể chậm vì hai lý do. Bề mặt của nó có thể truyền nhiệt chậm, với thời gian $\tau_\mathrm{l} = \rho c_p R/(3h)$ của @eq:cok-lumped-tau. Bên trong của nó có thể dẫn nhiệt chậm, với thời gian $\tau_\mathrm{d} = R^2/(\pi^2 D)$ của @sec:cok-egg. (a) Hãy chứng tỏ $\tau_\mathrm{l}/\tau_\mathrm{d} = \pi^2/(3\,\mathrm{Bi})$, với $D = k/(\rho c_p)$. (b) Ở số Biot nào thì hai thời gian bằng nhau? (c) Tìm tỉ số này cho hạt đậu trong không khí ở @ex:cok-pea. Hạt đậu theo thời gian nào?
:::

## Lò vi sóng

::: exercise exr:cok-ready-meal (Một suất ăn làm sẵn) {level=1 kind=computation}
Một suất ăn làm sẵn $\qty{0.40}{kg}$ chứa 79 phần trăm nước. Nó đi từ tủ lạnh ở $\qty{5}{°C}$ vào một lò $\qty{800}{W}$, và thức ăn hấp thụ 70 phần trăm công suất này, một giá trị mô hình. (a) Tìm $c_p$ bằng @eq:cok-mix và năng lượng để đưa suất ăn tới $\qty{75}{°C}$. (b) Tìm thời gian. (c) Nhãn ghi phải đảo suất ăn ở giữa chừng và để yên một phút. Dựa vào @sec:cok-microwave, hãy nêu lý do cho mỗi việc.
:::

::: exercise exr:cok-defrost (Vì sao nước đá tan chậm) {level=2 kind=computation}
Lấy $\varepsilon'' = 0{,}003$ cho nước đá ở $\qty{2.45}{GHz}$, một giá trị mô hình nằm trong khoảng của @sec:cok-microwave. (a) Tìm công suất trên mỗi đơn vị thể tích trong nước đá, trong trường của @ex:cok-mug-water, $E^2 = \qty{2.21e6}{V^2/m^2}$, bằng @eq:cok-dielectric. (b) Nó nhỏ hơn trong nước lỏng ở cùng trường bao nhiêu lần? (c) Một suất ăn đông lạnh có vài chỗ nước đã tan. Công suất đi vào đâu, và vì sao lò nghỉ giữa các đợt?
:::

::: exercise exr:cok-depth (Lớp ngoài lấy bao nhiêu công suất) {level=2 kind=computation}
Lấy mô hình công suất của sóng trong nước giảm theo độ sâu $z$ như $P/P_0 = e^{-z/\delta}$, trong đó $\delta$ là độ sâu ở @sec:cok-microwave tại đó công suất đã giảm còn $1/e$ (@fig:cok-exr-depth). (a) Phần công suất đi vào nước ở $\qty{23}{°C}$ được hấp thụ trong $\qty{10}{mm}$ đầu tiên là bao nhiêu? (b) Trong $\qty{20}{mm}$ đầu tiên? (c) Phần được hấp thụ trong $\qty{20}{mm}$ đầu tiên của nước ở $\qty{120}{°C}$ là bao nhiêu? Sự khác nhau này có ý nghĩa gì với một món ăn dày?
:::

::: figure fig:cok-exr-depth {fig=b1-06-exr-depth width=0.75}
Công suất của sóng theo độ sâu trong nước, dạng $e^{-z/\delta}$, với $\delta = \qty{19}{mm}$ ở $\qty{23}{°C}$ và $\delta = \qty{118}{mm}$ ở $\qty{120}{°C}$ [@gezahegn2021]. Dải tô màu là $\qty{20}{mm}$ đầu tiên. Đường chấm đánh dấu $z = \qty{19}{mm}$.
:::

## Bài thực hành

::: exercise exr:cok-lab-predict (Dùng hệ số khuếch tán đo được) {level=2 kind=data}
Bài thực hành ở @sec:cok-egg-lab cho $D = \qty{1.53(5)e-7}{m^2/s}$ từ các số đọc mô phỏng. (a) Quả trứng mô hình $\qty{60}{g}$ lấy từ tủ lạnh chín lòng đào sau $\qty{4.8}{min}$ và chín cứng sau $\qty{1016}{s}$, với $D = \qty{1.5e-7}{m^2/s}$. Tìm cả hai thời gian với $D$ đo được. (b) Độ bất định của $D$ cho thời gian chín cứng độ bất định bao nhiêu? (c) Quả trứng nào trong bảng số đọc mô phỏng nằm xa mô hình nhất, và xa gấp bao nhiêu lần sai số đọc $\qty{1}{mm}$?
:::

::: exercise exr:cok-other-chocolate (Một thanh sô cô la thứ hai) {level=2 kind=data}
Một bạn đọc khác làm phần 2 của bài thực hành với một lò ghi nhãn $\qty{2.45}{GHz}$ và tìm được các khoảng cách 5,8, 6,0, 5,6, 5,9 và $\qty{5.7}{cm}$. (a) Tìm trung bình, độ lệch chuẩn và sai số chuẩn của $\ell$. (b) Tìm $v$ bằng @eq:cok-chocolate, và độ bất định của nó khi tính cả 2,0 phần trăm của tần số, như trong bài thực hành. (c) $v$ cách $\const[4]{c}$ bao nhiêu lần độ bất định? Điều gì có thể đã sai?
:::
