---
title: Lò vi sóng
source: content/B1-physics-of-everyday-things/06-cooking/05-cok-microwave.md
source_hash: "92fd536c"
translator: agent
reviewed_by: ""
---

Lò vi sóng đun sôi một cốc nước trong hai phút, trong khi một khối nước đá đặt trong lò lại tan chậm. Lò làm nóng nước trong thức ăn, chứ không làm nóng không khí xung quanh. Trong mục này ta theo các sóng từ nguồn của chúng vào hộp kim loại. Ta sẽ thấy vì sao chúng để lại những chỗ nóng và chỗ nguội, vì sao lò có đĩa xoay và sóng làm nóng nước ra sao. Rồi các chỗ nóng cho ta một cách đo tốc độ ánh sáng.

## Sóng trong hộp kim loại

Sóng sinh ra từ một magnetron. Trong đó, các electron từ một catốt nóng chạy vòng trong từ trường, lướt qua những hốc nhỏ trên anốt, và các hốc này cộng hưởng ở $\qty{2.45}{GHz}$ [@vollmer2004]. Một ống kim loại, gọi là ống dẫn sóng, đưa sóng vào hộp nấu (@fig:cok-oven). Thành hộp bằng kim loại nên phản xạ sóng. Cửa lò có một tấm lưới kim loại với các lỗ nhỏ, giữ sóng ở bên trong mà vẫn cho bạn nhìn thấy thức ăn. Trong không khí, bước sóng là
$$ \lambda = \frac{\const[4]{c}}{\qty{2.45e9}{Hz}} = \qty{12.24}{cm} . $$

::: figure fig:cok-oven {fig=b1-06-oven width=0.85}
Mặt cắt một lò vi sóng, không theo tỉ lệ. Magnetron ở bên cạnh đưa sóng qua ống dẫn sóng vào hộp kim loại. Thức ăn đặt trên đĩa xoay bằng thủy tinh, và cửa lò có tấm lưới kim loại.
:::

## Sóng dừng và các chỗ nóng

Sóng gặp thành kim loại thì bị phản xạ, và sóng đi ngược lại cộng vào sóng đang tới. Lấy hai sóng cùng biên độ $E_0$ chạy theo hai chiều dọc trục $x$, với thành ở $x = 0$. Tổng của chúng là
$$ E = E_0\sin(\omega t + 2\pi x/\lambda) - E_0\sin(\omega t - 2\pi x/\lambda) = 2E_0\sin(2\pi x/\lambda)\cos\omega t , $$ {#eq:cok-standing}
với $\omega = 2\pi f$. Sóng này không chạy. Tại $x = 0$, $\lambda/2$, $\lambda$, và cứ thế, trường luôn bằng không, và các điểm này là các nút. Sự làm nóng tỉ lệ với bình phương của trường, nên nó lớn nhất ở giữa các nút. Dọc một sóng dừng, các chỗ nóng cách nhau $\lambda/2 = \qty{6.12}{cm}$ (@fig:cok-wave).

::: figure fig:cok-wave {fig=b1-06-wave width=0.85}
Sóng dừng của @eq:cok-standing gần một thành kim loại ở $x = 0$. (a) Trường $E/E_0$ ở ba thời điểm. (b) Giá trị trung bình của $E^2$, quyết định sự làm nóng. Các đỉnh của nó, tức các chỗ nóng, cách nhau $\lambda/2$.
:::

Trong một cái hộp, sóng chạy theo cả ba hướng và cắt nhau theo nhiều góc. Mỗi hình mẫu sóng dừng vừa với hộp là một mode. Vollmer liệt kê các mode của hộp $\qty{29}{cm} \times \qty{29}{cm} \times \qty{19}{cm}$ có bước sóng gần $\qty{12.25}{cm}$ [@vollmer2004]. Hai trong số đó có 2 và 4 nửa bước sóng theo bề ngang của sàn và 1 nửa bước sóng từ sàn lên nóc. @fig:cok-hotspots cho sự làm nóng của hai mode này trong mặt phẳng của đĩa. Có 16 chỗ nóng, và các chỗ gần nhau nhất cách nhau $\qty{5.7}{cm}$. Trong hộp, các chỗ nóng cách nhau gần bằng $\lambda/2$ nhưng không đúng bằng.

::: figure fig:cok-hotspots {fig=b1-06-hotspots width=1 interactive=cok-microwave}
Sự làm nóng trong mặt phẳng của đĩa trong một lò mô hình rộng $\qty{29}{cm}$, do hai mode của lò cộng lại. Màu càng đậm càng nóng. (a) Không có đĩa xoay: 16 chỗ nóng, các chỗ gần nhau nhất cách nhau $\qty{5.7}{cm}$. (b) Có đĩa xoay: mỗi phần thức ăn chạy theo một vòng tròn, và sự làm nóng là giá trị trung bình dọc vòng tròn ấy. Vòng tròn nét đứt là mép đĩa xoay. Mô hình do chúng tôi dựng, theo Vollmer [@vollmer2004]. Trong hình động, bạn bật đĩa xoay và đặt góc nó đã quay. Bản đồ cho thấy sự làm nóng mà thức ăn đã nhận tới lúc đó. Hình mẫu lặp lại sau một phần tư vòng, nên $\qty{90}{°}$ đã cho các vành tròn của (b).
:::

Đĩa xoay đưa mỗi phần thức ăn đi theo một vòng tròn qua các chỗ nóng và chỗ nguội, nên thức ăn trên cùng một vòng tròn nóng như nhau. Nó không san đều được giữa các vòng tròn. Trong mô hình, giữa đĩa vẫn nguội, nên thức ăn nóng tốt nhất trên một vành tròn. Một số lò khuấy sóng bằng một cánh quạt kim loại quay thay cho đĩa xoay [@vollmer2004].

## Đun nóng điện môi

Phân tử nước là một lưỡng cực điện, có một đầu dương và một đầu âm. Trường của sóng xoay mỗi phân tử theo hướng của trường, 2,45 tỉ lần mỗi giây. Trong nước lỏng, các phân tử va vào các phân tử bên cạnh nên không quay kịp theo trường, và công của trường cuối cùng thành nhiệt. Đây là **đun nóng điện môi**. Công suất nó cho mỗi đơn vị thể tích là
$$ p = \omega\varepsilon_0\varepsilon''E^2 , $$ {#eq:cok-dielectric}
trong đó $E$ là giá trị hiệu dụng của trường trong thức ăn và $\varepsilon_0$ là hằng số điện của chân không [@vollmer2004]. Số $\varepsilon''$ là phần tổn hao của hằng số điện môi tương đối, và nó đo độ trễ ấy. Phần kia, $\varepsilon'$, là hằng số điện môi tương đối thông thường, làm sóng chậm lại trong thức ăn. Với nước ở $\qty{23}{°C}$ và $\qty{2450}{MHz}$, Gezahegn và các cộng sự đo được $\varepsilon' = 78{,}0$ và $\varepsilon'' = 9{,}3$ [@gezahegn2021].

Trong nước đá, các phân tử bị giữ trong mạng tinh thể và khó xoay. Ở $\qty{2.45}{GHz}$, $\varepsilon''$ của nước đá nhỏ hơn của nước lỏng từ ba đến bốn bậc độ lớn [@vollmer2004]. Đó là lý do lò rã đông theo từng đợt ngắn. Những phần đã tan hấp thụ sóng, và trong các lúc nghỉ, nhiệt của chúng làm tan phần nước đá bên cạnh. Muối thêm một cách thứ hai để hấp thụ sóng. Các ion của nó chuyển động tới lui trong trường và va chạm, nên thức ăn mặn nóng lên nhanh hơn nước tinh khiết [@vollmer2004].

::: example ex:cok-mug-water (Một cốc nước trong lò)
Một cốc chứa $\qty{0.25}{kg}$ nước ở $\qty{23}{°C}$. Nước hấp thụ $\qty{700}{W}$, một giá trị mô hình, trong $\qty{60}{s}$. Nước nóng thêm bao nhiêu, và trường nào làm nóng nó?

*Ước lượng.* Khoảng $\qty{40}{kJ}$ vào một phần tư kilôgam nước cho vài chục kelvin.

*Lời giải.* Năng lượng là $\qty{700}{W} \times \qty{60}{s} = \qty{4.2e4}{J}$, nên theo @eq:cok-heat $\Delta T = \qty{4.2e4}{J}/(\qty{0.25}{kg} \times \qty{4184}{J/(kg K)}) = \qty{40.2}{K}$. Nước chiếm $\qty{2.5e-4}{m^3}$, nên $p = \qty{700}{W}/\qty{2.5e-4}{m^3} = \qty{2.8e6}{W/m^3}$. Với $\omega = 2\pi \times \qty{2.45e9}{Hz} = \qty{1.539e10}{s^{-1}}$, @eq:cok-dielectric cho
$$ E^2 = \frac{p}{\omega\varepsilon_0\varepsilon''} = \frac{\qty{2.8e6}{W/m^3}}{\qty{1.539e10}{s^{-1}} \times \const[4]{epsilon_0} \times 9.3} = \qty{2.21e6}{V^2/m^2} , $$
nên $E = \qty{1490}{V/m}$.

*Kiểm tra.* Trường $\qty{1.5}{kV/m}$ nhỏ hơn nhiều so với $\qty{3e6}{V/m}$, mức mà ở đó không khí khô bị đánh thủng và phóng tia lửa điện [@purcell2013]. Nước nóng thêm $\qty{0.67}{K}$ mỗi giây, và sau hai phút nó sẽ sôi.
:::

## Sóng đi sâu tới đâu

Sóng mất dần công suất khi đi vào nước. Trong nước ở $\qty{23}{°C}$, công suất giảm còn $1/e$ giá trị ở bề mặt sau quãng đường $\qty{19}{mm}$, và ở $\qty{120}{°C}$ thì sau $\qty{118}{mm}$ [@gezahegn2021]. Gần $\qty{20}{GHz}$, nơi $\varepsilon''$ của nước lớn nhất, sóng sẽ chỉ làm nóng một lớp mỏng ngoài cùng của thức ăn [@vollmer2004]. Ở $\qty{2.45}{GHz}$, sóng làm nóng một lớp sâu vài xentimét.

Thức ăn dày hơn lớp này nóng lên ở tâm nhờ dẫn nhiệt. Theo @eq:cok-diffusion-time, một lớp thức ăn dày $\qty{2}{cm}$ có thời gian khuếch tán $(\qty{0.02}{m})^2/(\qty{1.4e-7}{m^2/s}) = \qty{2860}{s}$. Phần chênh lệch nhiệt độ chậm nhất trong lớp đó mất dần với hằng số thời gian $L^2/(\pi^2 D) = \qty{290}{s}$, khoảng 5 phút. Vì thế các công thức nấu bằng lò vi sóng yêu cầu để yên thức ăn vài phút. Bề mặt cũng không chuyển sang màu nâu. Nó vẫn ướt và gần $\qty{100}{°C}$, và chỉ vỉ nướng mới làm khô được nó thành lớp vỏ giòn (@sec:cok-surface).

## Tốc độ ánh sáng từ một thanh sô cô la

Các chỗ nóng cho ta một cách đo tốc độ ánh sáng. Lấy đĩa xoay ra, đặt một thanh sô cô la lên đĩa, và làm nóng tới khi nó chảy thành từng chỗ. Nếu các chỗ ấy cách nhau $\lambda/2$, thì $\lambda = 2\ell$, với $\ell$ là khoảng cách giữa hai chỗ cạnh nhau. Khi đó tốc độ của sóng là
$$ v = \lambda f = 2\ell f . $$ {#eq:cok-chocolate}
Với $\ell = \qty{6.1}{cm}$ và tần số $\qty{2.45}{GHz}$ ghi trên nhãn lò, $v = 2 \times \qty{0.061}{m} \times \qty{2.45e9}{Hz} = \qty{2.99e8}{m/s}$. Bản thân phương pháp này có sai số riêng. Trong lò mô hình của @fig:cok-hotspots, các chỗ gần nhau nhất cách nhau $\qty{5.7}{cm}$, sẽ cho $\qty{2.79e8}{m/s}$, thấp hơn 7 phần trăm. Bài thực hành ở @sec:cok-egg-lab đo $v$ trên năm thanh sô cô la.

::: check chk:cok-microwave
1. Các lò lớn trong nhà máy thực phẩm cũng dùng $\qty{915}{MHz}$ [@gezahegn2021]. Bước sóng trong không khí bằng bao nhiêu?
2. Vì sao một cốc nước nóng lên nhanh hơn một khối nước đá cùng khối lượng trong cùng một lò?
3. Các chỗ chảy trên một thanh sô cô la cách nhau $\qty{6.4}{cm}$, và nhãn lò ghi $\qty{2.45}{GHz}$. @eq:cok-chocolate cho tốc độ bằng bao nhiêu?
:::
