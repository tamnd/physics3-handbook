---
title: Bề mặt và bên trong
source: content/B1-physics-of-everyday-things/06-cooking/04-cok-surface.md
source_hash: "1590b734"
translator: agent
reviewed_by: ""
---

Bạn có thể đưa tay vào lò nướng ở $\qty{180}{°C}$ trong chốc lát, nhưng không thể nhúng tay vào nồi nước ở $\qty{100}{°C}$. Không khí nóng hơn, vậy mà nước lại gây bỏng trước. Như thế, nhiệt độ của lò hay của nồi chưa quyết định thức ăn nóng lên nhanh đến đâu. Trước hết nhiệt phải vượt qua bề mặt, từ không khí, từ nước hay từ dầu vào thức ăn. Trong mục này ta mô tả bước ấy bằng một hệ số. Sau đó ta so nó với sự dẫn nhiệt bên trong và tìm xem bước nào quyết định tốc độ.

## Hệ số truyền nhiệt

Chất lưu đưa nhiệt tới bề mặt bằng đối lưu. Chất lưu ấm chảy qua, và một lớp mỏng sát bề mặt dẫn nhiệt vào trong. Thông lượng tăng theo hiệu nhiệt độ giữa chất lưu và bề mặt,
$$ q = h\,(T_\mathrm{f} - T_\mathrm{s}) , $$ {#eq:cok-surface-flux}
trong đó $T_\mathrm{f}$ là nhiệt độ của chất lưu ở xa thức ăn và $T_\mathrm{s}$ là nhiệt độ của bề mặt. *Hệ số truyền nhiệt* $h$ có đơn vị $\unit{W/(m^2 K)}$. Nó không phải là một tính chất của vật liệu. Nó phụ thuộc vào chất lưu, vào tốc độ chảy của chất lưu, và vào việc chất lưu có sôi hay ngưng tụ hay không. Với một vật nguội đi trong không khí của căn phòng, @eq:cok-surface-flux chính là định luật làm nguội Newton của F3 (@eq:fod-cooling), viết cho mỗi mét vuông bề mặt.

Bergman và các cộng sự cho các khoảng giá trị điển hình [@bergman2011]. Chất khí tự chuyển động cho từ 2 đến $\qty{25}{W/(m^2 K)}$, còn chất lỏng cho từ 50 đến 1000. Quạt hay bơm nâng các giá trị này lên 25 đến 250 với chất khí và 100 đến 20000 với chất lỏng. Sôi và ngưng tụ cho từ 2500 đến 100000. @fig:cok-h cho các giá trị ta dùng trong bếp, là những giá trị mô hình nằm trong các khoảng ấy. Giá trị cho không khí lặng lấy từ cơ thể ở @sec:bdy-keeping-warm, nơi đối lưu và bức xạ cộng lại cho $\qty{7.9}{W/(m^2 K)}$.

::: figure fig:cok-h {fig=b1-06-h width=0.8}
Hệ số truyền nhiệt $h$ trong bếp, trên trục lôgarit. Các giá trị là giá trị mô hình nằm trong các khoảng điển hình của Bergman và các cộng sự [@bergman2011]. Đó là không khí lặng 8, không khí và thành lò nướng 20, lò có quạt 40, dầu chiên 400, nước sôi 1500 và hơi nước ngưng tụ 10000, tính bằng $\unit{W/(m^2 K)}$. Các giá trị cho không khí đã gồm cả bức xạ.
:::

::: example ex:cok-hand (Bàn tay trong lò nướng và trong nồi)
Da ở khoảng $\qty{35}{°C}$. Tìm thông lượng nhiệt vào bàn tay trong không khí của lò nướng ở $\qty{180}{°C}$ và trong nước sôi, ngay lúc đầu.

*Ước lượng.* Không khí trong lò nóng hơn da $\qty{145}{K}$, còn nước chỉ nóng hơn $\qty{65}{K}$. Nhưng $h$ trong nước lớn gấp 75 lần, nên nước sẽ thắng, gấp khoảng 30 lần.

*Lời giải.* Theo @eq:cok-surface-flux với các giá trị của @fig:cok-h,
$$ q_\mathrm{oven} = \qty{20}{W/(m^2 K)} \times \qty{145}{K} = \qty{2900}{W/m^2} , \qquad q_\mathrm{water} = \qty{1500}{W/(m^2 K)} \times \qty{65}{K} = \qty{9.75e4}{W/m^2} . $$
Nước cho thông lượng gấp 34 lần không khí trong lò.

*Kiểm tra.* Đây là thông lượng ngay lúc đầu. Sau đó da nóng lên, và thông lượng giảm trong cả hai trường hợp. Trong nước nó vẫn lớn, và chưa đầy một giây da đã nóng tới mức gây đau.
:::

## Số Biot

Nhiệt từ bên ngoài tới thức ăn đi qua hai bước nối tiếp nhau. Nó đi từ chất lưu tới bề mặt, rồi dẫn từ bề mặt vào tâm. Mỗi bước cần một hiệu nhiệt độ để cho thông lượng $q$ đi qua. Ở bề mặt, hiệu ấy là $q/h$, theo @eq:cok-surface-flux. Qua một lớp dày $R$, nó vào khoảng $qR/k$, theo @eq:cok-flux. Tỉ số của hiệu thứ hai với hiệu thứ nhất là **số Biot**,
$$ \mathrm{Bi} = \frac{hR}{k} , $$ {#eq:cok-biot}
với $R$ là bán kính của hình cầu hay nửa bề dày của tấm, và $k$ là độ dẫn nhiệt của thức ăn. Nó là một số thuần túy.

Khi $\mathrm{Bi}$ lớn, bên trong cản dòng nhiệt nhiều hơn bề mặt. Ngay sau lúc đầu, bề mặt đã gần bằng nhiệt độ của chất lưu, còn nhiệt độ bên trong thay đổi chậm hơn. Các mô hình của @sec:cok-diffusion và @sec:cok-egg giữ bề mặt ở nhiệt độ của chất lưu, nên chúng cần $\mathrm{Bi}$ lớn. Với quả trứng $\qty{60}{g}$ trong nước sôi, với $k = \qty{0.6}{W/(m K)}$,
$$ \mathrm{Bi} = \frac{\qty{1500}{W/(m^2 K)} \times \qty{0.0243}{m}}{\qty{0.6}{W/(m K)}} = 61 , $$
và mô hình của @sec:cok-egg là một mô hình tốt.

Khi $\mathrm{Bi}$ nhỏ hơn khoảng 0,1, bề mặt cản dòng nhiệt nhiều hơn bên trong. Khi đó bên trong gần như có một nhiệt độ, và vật nóng lên hay nguội đi như một khối. Thông lượng của @eq:cok-surface-flux qua diện tích $A$ của vật làm nóng khối lượng $m$ của nó, nên $mc\,\mathrm{d}T/\mathrm{d}t = hA\,(T_\mathrm{f} - T)$. Đây là phương trình của F3 (@eq:fod-cooling) với hằng số thời gian
$$ \tau = \frac{mc}{hA} , $$ {#eq:cok-lumped-tau}
và với hình cầu, vì $m/A = \rho R/3$, ta có $\tau = \rho c R/(3h)$. @fig:cok-biot cho nhiệt độ ở tâm và ở bề mặt khi số Biot nhỏ và khi số Biot lớn.

::: figure fig:cok-biot {fig=b1-06-biot width=1 interactive=cok-biot}
Nhiệt độ ở tâm (nét liền) và ở bề mặt (nét đứt) của một hình cầu được thả vào chất lưu, theo $Dt/R^2$. Các đường cong tính từ chuỗi cho hình cầu với thông lượng của @eq:cok-surface-flux ở bề mặt. Đại lượng $\theta = (T - T_\mathrm{f})/(T_0 - T_\mathrm{f})$ là phần của bước nhảy còn chưa tới. (a) $\mathrm{Bi} = 0{,}1$: tâm và bề mặt cùng giảm, gần với định luật Newton (nét chấm). (b) $\mathrm{Bi} = 10$: bề mặt sớm gần tới nhiệt độ của chất lưu, còn tâm thay đổi chậm hơn. Chú ý rằng hai trục thời gian khác nhau. Trong hình động, các thanh trượt đặt $\mathrm{Bi}$ và $Dt/R^2$, cả hai theo thang logarit. Đường nhiệt độ dọc theo hình cầu đi từ gần phẳng khi $\mathrm{Bi}$ nhỏ tới dốc khi $\mathrm{Bi}$ lớn.
:::

::: example ex:cok-pea (Hạt đậu trong nồi và trên đĩa)
Một hạt đậu Hà Lan có bán kính $\qty{4}{mm}$ và chứa 79 phần trăm nước, nên theo @eq:cok-mix, $c_p$ của nó là $\qty{3660}{J/(kg K)}$. Lấy $\rho = \qty{1000}{kg/m^3}$, $k = \qty{0.6}{W/(m K)}$ và $D = \qty{1.5e-7}{m^2/s}$, là các giá trị mô hình. Tìm xem hạt đậu nóng lên nhanh thế nào trong nước sôi và nguội đi nhanh thế nào trên đĩa trong không khí lặng.

*Ước lượng.* Trong nước, $\mathrm{Bi}$ lớn, và thời gian bằng vài lần $R^2/(\pi^2 D)$, cỡ vài chục giây. Trong không khí, $\mathrm{Bi}$ nhỏ, và thời gian do $h$ quyết định.

*Lời giải.* Trong nước sôi, $\mathrm{Bi} = \qty{1500}{W/(m^2 K)} \times \qty{0.004}{m}/\qty{0.6}{W/(m K)} = 10$. Coi bề mặt được giữ ở $\qty{100}{°C}$. Khi đó hằng số thời gian của @sec:cok-egg là $\tau = (\qty{0.004}{m})^2/(\pi^2 \times \qty{1.5e-7}{m^2/s}) = \qty{10.8}{s}$. Theo @eq:cok-egg-time, hạt đậu lấy từ tủ lạnh có tâm đạt $\qty{85}{°C}$ sau $\qty{10.8}{s} \times 2{,}549 = \qty{27.5}{s}$. Trên đĩa trong không khí lặng ở $\qty{20}{°C}$, $\mathrm{Bi} = \qty{8}{W/(m^2 K)} \times \qty{0.004}{m}/\qty{0.6}{W/(m K)} = 0{,}053$. Hạt đậu nguội đi như một khối, với
$$ \tau = \frac{\rho c_p R}{3h} = \frac{\qty{1000}{kg/m^3} \times \qty{3660}{J/(kg K)} \times \qty{0.004}{m}}{3 \times \qty{8}{W/(m^2 K)}} = \qty{610}{s} . $$
Từ $\qty{100}{°C}$ xuống $\qty{60}{°C}$, hiệu nhiệt độ với không khí giảm từ $\qty{80}{K}$ xuống $\qty{40}{K}$, mất $\tau\ln 2 = \qty{423}{s}$, tức 7 phút.

*Kiểm tra.* Cùng một hạt đậu nóng lên trong nửa phút và cần 7 phút để nguội xuống $\qty{60}{°C}$. Trong nước, bên trong quyết định thời gian, còn trong không khí thì bề mặt quyết định. Phép tính ngắn trong nước cho thời gian ngắn hơn thực tế khoảng một phần năm. Với $\mathrm{Bi} = 10$, bề mặt không được giữ ở $\qty{100}{°C}$ mà thấp hơn một chút, và chuỗi đầy đủ cho hình cầu cho khoảng $\qty{33}{s}$. Hạt đậu ướt và nóng còn nguội đi do bay hơi, điều mà mô hình bỏ qua, nên hạt đậu thật nguội nhanh hơn.
:::

## Một tách trà

Trà trong tách là chất lỏng, và các dòng chảy trong đó trộn đều nó khi nó nguội. Nhiệt độ của nó gần như như nhau ở mọi chỗ, dù sự dẫn nhiệt sẽ cho số Biot gần bằng 1. Vì thế trà tuân theo định luật làm nguội Newton, @eq:fod-cooling-solution. Các số đo mô phỏng trong bài thực hành của F3 cho cốc nước nóng hằng số thời gian từ 23 đến 30 phút (@lab:fod-cooling-mug). Ta lấy $\tau = \qty{25}{min}$ làm giá trị mô hình. Hằng số thời gian đo với một cốc để hở đã bao gồm phần nhiệt mất do bay hơi.

::: example ex:cok-tea (Cho sữa trước hay cho sữa sau?)
Một tách chứa $\qty{0.25}{kg}$ trà ở $\qty{90}{°C}$ trong căn phòng ở $\qty{20}{°C}$. Bạn sẽ thêm $\qty{0.025}{kg}$ sữa lấy từ tủ lạnh ở $\qty{5}{°C}$ và uống trà sau 10 phút. Trà nguội hơn nếu cho sữa vào lúc đầu hay lúc cuối?

*Ước lượng.* Tách nóng hơn thì mất nhiệt nhanh hơn. Trà chưa có sữa giữ nóng hơn, nên nó mất nhiều nhiệt hơn trong mười phút. Cho sữa sau sẽ cho trà nguội hơn.

*Lời giải.* Coi sữa có nhiệt dung như trà, nên hỗn hợp có nhiệt độ $(m_1 T_1 + m_2 T_2)/(m_1 + m_2)$. Với cùng một bề mặt, hằng số thời gian tăng theo khối lượng, nếu bỏ qua nhiệt dung của chính cái tách. Vì vậy hỗn hợp có $\tau = \qty{25}{min} \times 0{,}275/0{,}25 = \qty{27.5}{min}$. Khi cho sữa trước, trà bắt đầu ở $(0{,}25 \times 90 + 0{,}025 \times 5)/0{,}275 = \qty{82.27}{°C}$. Trong 10 phút, hiệu nhiệt độ với căn phòng giảm theo hệ số $e^{-10/27{,}5} = 0{,}6951$, nên trà kết thúc ở $\qty{20}{°C} + \qty{62.27}{K} \times 0{,}6951 = \qty{63.29}{°C}$. Khi cho sữa sau, hiệu nhiệt độ giảm theo hệ số $e^{-10/25} = 0{,}6703$. Trà đạt $\qty{20}{°C} + \qty{70}{K} \times 0{,}6703 = \qty{66.92}{°C}$, và sữa đưa nó về $(0{,}25 \times 66{,}92 + 0{,}025 \times 5)/0{,}275 = \qty{61.29}{°C}$.

*Kiểm tra.* Cho sữa sau làm trà nguội hơn $\qty{2.0}{K}$. Hai nguyên nhân cùng chiều: trà nóng hơn thì mất nhiệt nhanh hơn, và khối lượng nhỏ hơn thì nguội nhanh hơn. Nguyên nhân thứ hai lớn hơn. Nếu cả hai cùng có $\tau = \qty{25}{min}$, cho sữa trước sẽ kết thúc ở $\qty{61.74}{°C}$, nên chỉ $\qty{0.45}{K}$ trong $\qty{2.0}{K}$ đến từ nguyên nhân thứ nhất. @fig:cok-tea vẽ hai cách này.
:::

::: figure fig:cok-tea {fig=b1-06-tea width=0.8}
Trà của @ex:cok-tea theo thời gian, theo định luật làm nguội Newton trong căn phòng ở $\qty{20}{°C}$. Khi cho sữa trước (nét liền), trà tụt ngay xuống $\qty{82.3}{°C}$ rồi nguội dần với $\tau = \qty{27.5}{min}$. Khi cho sữa sau (nét đứt), trà nguội từ $\qty{90}{°C}$ với $\tau = \qty{25}{min}$ và tụt xuống ở phút thứ 10. Hai đường kết thúc cách nhau $\qty{2.0}{K}$.
:::

## Chiên, luộc và lớp vỏ giòn

Củ khoai tây luộc mềm từ ngoài vào trong, còn củ khoai tây chiên có lớp vỏ giòn. Nước không thể làm thức ăn nóng quá $\qty{100}{°C}$, nên bề mặt khoai tây luộc vẫn ướt và nhạt màu. Dầu ở $\qty{180}{°C}$, và có $h$ nhỏ hơn, khoảng $\qty{400}{W/(m^2 K)}$, là một giá trị mô hình. Lúc đầu, khi thức ăn ở $\qty{20}{°C}$, nước sôi cho $\qty{1500}{W/(m^2 K)} \times \qty{80}{K} = \qty{1.2e5}{W/m^2}$. Dầu cho $\qty{400}{W/(m^2 K)} \times \qty{160}{K} = \qty{6.4e4}{W/m^2}$, bằng một nửa. Rồi bề mặt gần tới $\qty{100}{°C}$, và thông lượng của nước tắt dần. Dầu vẫn cho $\qty{400}{W/(m^2 K)} \times \qty{80}{K} = \qty{3.2e4}{W/m^2}$.

Nhiệt ấy đun sôi nước ở bề mặt thức ăn, và hơi nước thoát ra thành những bong bóng bạn thấy trong dầu. Để làm sôi nước ở $\qty{100}{°C}$ cần $L_\mathrm{v} = \qty{2.26}{MJ/kg}$ [@lemmon2026]. Nếu toàn bộ thông lượng biến nước thành hơi, thức ăn sẽ mất $\qty{3.2e4}{W/m^2}/\qty{2.26e6}{J/kg} = \qty{0.0142}{kg/(m^2 s)}$ nước. Khoai tây chứa 79 phần trăm nước, tức $\qty{790}{kg}$ trong mỗi mét khối. Như vậy một lớp khô sẽ lan vào trong nhanh nhất là $\qty{0.0142}{kg/(m^2 s)}/\qty{790}{kg/m^3} = \qty{1.8e-5}{m/s}$, khoảng $\qty{1.1}{mm}$ mỗi phút. Lớp vỏ thật lớn chậm hơn. Một phần thông lượng dẫn vào trong, và lớp vỏ khô đầy lỗ xốp nên dẫn nhiệt kém (@fig:cok-crust).

::: figure fig:cok-crust {fig=b1-06-crust width=0.85}
Một lát cắt qua bề mặt củ khoai tây trong dầu nóng, không theo tỉ lệ. Từ trái sang là dầu ở $\qty{180}{°C}$ với các bong bóng hơi nước và lớp vỏ khô trên $\qty{100}{°C}$. Tiếp theo là mặt ranh giới nơi nước sôi ở $\qty{100}{°C}$ và phần bên trong còn ẩm dưới $\qty{100}{°C}$. Đường kẻ cho nhiệt độ dọc theo lát cắt.
:::

Khi một lớp đã khô, nó không còn bị giữ ở $\qty{100}{°C}$, nên nó tiếp tục nóng lên và chuyển sang màu nâu. Lớp vỏ giòn cần một bề mặt khô, và bề mặt khô cần nhiều nhiệt hơn lượng mà sự dẫn nhiệt mang được vào trong. Nước sôi không làm được điều này, còn dầu nóng, chảo nóng hay vỉ nướng của lò thì làm được.

::: check chk:cok-surface
1. Tìm số Biot của quả trứng $\qty{60}{g}$ trong lò có quạt, với $h = \qty{40}{W/(m^2 K)}$ và $k = \qty{0.6}{W/(m K)}$. Bước nào quyết định tốc độ?
2. Một hạt đậu bán kính $\qty{4}{mm}$ nguội đi trên đĩa với $\tau = \qty{610}{s}$. Theo @eq:cok-lumped-tau, $\tau$ của hạt đậu rộng gấp đôi bằng bao nhiêu?
3. Hơi nước ở $\qty{100}{°C}$ và nước sôi đều nấu chín rau. Vì sao chúng cần thời gian gần như nhau?
:::
