---
title: Bài tập
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/exercises.md
source_hash: "aea4e2fd"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Trừ khi bài cho giá trị khác, hãy lấy $g = \qty{9.81}{m/s^2}$, và với nước ở $\qty{20}{°C}$ hãy lấy $\gamma = \qty{0.0727}{N/m}$, $\rho = \qty{998.2}{kg/m^3}$ và $\eta = \qty{1.00e-3}{Pa.s}$. Coi góc tiếp xúc của nước trên thủy tinh sạch bằng không.

## Sức căng mặt ngoài

::: exercise exr:srf-ring (Kéo một vòng dây khỏi mặt nước) {level=1 kind=computation}
Một vòng dây mảnh bán kính $\qty{2.0}{cm}$ treo nằm ngang dưới một cái cân và chạm vào mặt nước ở $\qty{20}{°C}$ (@fig:srf-exr-ring). Khi cân nhấc vòng lên, một màng nước bám vào nó dọc theo phía trong và phía ngoài của sợi dây. (a) Hãy tìm lực kéo lớn nhất của màng lên vòng, đạt được lúc màng sắp rách. (b) Vòng có khối lượng $\qty{3.0}{g}$. Lúc ấy cân chỉ lực bao nhiêu?
:::

::: figure fig:srf-exr-ring {fig=b1-08-exr-ring width=0.7}
Một vòng dây bán kính $R$ được một cái cân nhấc khỏi mặt nước. Màng nước bám vào vòng dọc theo mép trong và mép ngoài của nó. Lúc sắp rách, màng kéo vòng xuống với lực $F$. Hình vẽ không theo tỉ lệ.
:::

::: exercise exr:srf-needle (Cây kim nổi) {level=2 kind=computation}
Một cây kim khâu bằng thép dài $\qty{4.0}{cm}$ và dày $\qty{0.80}{mm}$, và thép có khối lượng riêng $\qty{7850}{kg/m^3}$. Coi cây kim là một hình trụ. (a) Hãy tìm trọng lượng của nó. (b) Mặt nước ở $\qty{20}{°C}$ có thể kéo lên dọc theo cả hai cạnh dài của cây kim, nhiều nhất là $\gamma$ trên mỗi mét. Hãy tìm lực kéo lớn nhất này. (c) Theo giới hạn này, cây kim thép dày nhất có thể nổi là bao nhiêu? Hãy chứng tỏ rằng đáp số không phụ thuộc vào chiều dài của cây kim.
:::

::: exercise exr:srf-bubble-energy (Năng lượng của một bong bóng xà phòng) {level=1 kind=computation}
Một bong bóng xà phòng bán kính $\qty{5.0}{cm}$ làm từ nước xà phòng có $\gamma = \qty{0.0370}{N/m}$. (a) Màng của nó có diện tích mặt bao nhiêu? Tính cả hai mặt. (b) Dùng @eq:srf-energy để tìm năng lượng chứa trong mặt ngoài của nó. (c) Năng lượng này nâng được một khối lượng $\qty{1.0}{g}$ lên cao bao nhiêu?
:::

::: exercise exr:srf-temperature (Nước nóng trong ống) {level=2 kind=data}
Dùng tệp trích `water-surface.csv` của bộ dữ liệu `water-properties` [@lemmon2026]. (a) Đọc sức căng mặt ngoài và khối lượng riêng của nước ở $\qty{20}{°C}$ và ở $\qty{60}{°C}$. Ghi sức căng mặt ngoài với ba chữ số có nghĩa và khối lượng riêng với bốn chữ số có nghĩa. (b) Hãy tìm độ dài mao dẫn ở cả hai nhiệt độ. (c) Một ống thủy tinh sạch bán kính trong $\qty{0.50}{mm}$ đứng trong nước. Chiều cao dâng ở $\qty{60}{°C}$ khác chiều cao dâng ở $\qty{20}{°C}$ bao nhiêu phần trăm?
:::

## Áp suất trong giọt và bong bóng

::: exercise exr:srf-fog (Sương mù và mưa) {level=1 kind=computation}
(a) Hãy tìm áp suất Laplace trong một giọt sương mù bán kính $\qty{10}{µm}$ và trong một hạt mưa bán kính $\qty{1.0}{mm}$, cả hai ở $\qty{20}{°C}$. (b) Độ chênh trong giọt sương mù bằng bao nhiêu phần của áp suất không khí, $\const{atm}$?
:::

::: exercise exr:srf-bubble-pair (Hai bong bóng trên một ống) {level=2 kind=computation}
Hai bong bóng xà phòng bán kính $\qty{1.0}{cm}$ và $\qty{3.0}{cm}$, với $\gamma = \qty{0.0370}{N/m}$, ở hai đầu của một ống có van đang đóng. (a) Hãy tìm độ chênh áp suất bên trong mỗi bong bóng. (b) Van mở. Không khí chảy theo chiều nào, và vì sao dòng chảy nhanh dần? (c) Khi nào dòng chảy dừng?
:::

::: exercise exr:srf-capillary-lengths (Các độ dài mao dẫn) {level=1 kind=computation}
(a) Hãy tìm độ dài mao dẫn của glixerin, với $\gamma = \qty{0.0631}{N/m}$ và $\rho = \qty{1260}{kg/m^3}$. (b) Hãy tìm độ dài mao dẫn của nước ở $\qty{20}{°C}$ trên Mặt Trăng, nơi $g = \qty{1.62}{m/s^2}$. (c) $\ell_\mathrm{c}$ thay đổi ra sao trong một trạm vũ trụ trên quỹ đạo, và điều đó có nghĩa gì cho hình dạng của các giọt nước ở đó?
:::

::: exercise exr:srf-laplace-energy (Áp suất Laplace từ năng lượng) {level=3 kind=derivation}
Một giọt bán kính $R$ có độ chênh áp suất $\Delta p$ qua mặt ngoài của nó. Cho nó lớn thêm $\mathrm{d}R$, như thể một cái bơm đẩy chất lỏng vào ngược với $\Delta p$. (a) Hãy tìm công $\Delta p\,\mathrm{d}V$ thực hiện lên giọt. (b) Hãy tìm năng lượng $\gamma\,\mathrm{d}A$ của mặt mới. (c) Cho hai đại lượng bằng nhau và tìm $\Delta p$. (d) Làm như vậy cho một bong bóng xà phòng, và chứng tỏ rằng bạn được @eq:srf-bubble.
:::

## Sự dâng mao dẫn

::: exercise exr:srf-hair-tube (Một ống mảnh như sợi tóc) {level=1 kind=computation}
(a) Nước ở $\qty{20}{°C}$ leo lên cao bao nhiêu trong một ống thủy tinh sạch có bán kính trong $\qty{0.10}{mm}$? (b) Nước xà phòng leo lên cao bao nhiêu trong cùng ống ấy, với $\gamma = \qty{0.0370}{N/m}$, khối lượng riêng của nước và góc tiếp xúc bằng không?
:::

::: exercise exr:srf-mercury (Sáp và thủy ngân) {level=2 kind=computation}
(a) Một ống thủy tinh bán kính trong $\qty{0.50}{mm}$ được phủ sáp parafin bên trong và đứng trong nước ở $\qty{20}{°C}$. Dùng @tbl:srf-contact để tìm nước bên trong đứng ở đâu. (b) Một ống thủy tinh sạch bán kính trong $\qty{1.0}{mm}$ đứng trong thủy ngân, với $\gamma = \qty{0.465}{N/m}$ và $\rho = \qty{13600}{kg/m^3}$. Thủy ngân bên trong đứng ở đâu? (c) Hãy phác họa mặt khum trong mỗi ống.
:::

::: exercise exr:srf-plates (Một đồng xu giữa hai tấm kính) {level=2 kind=computation}
(a) Hai tấm kính sạch đứng trong nước ở $\qty{20}{°C}$ với một khe $\qty{0.20}{mm}$ giữa chúng. Nước dâng lên cao bao nhiêu? (b) Bây giờ hai tấm chạm nhau dọc theo một mép đứng, và một đồng xu dày $\qty{2.0}{mm}$ tách chúng ra ở cách mép ấy $\qty{12}{cm}$. Hãy tìm tích $h x$ của @eq:srf-wedge. (c) Nước đứng cao bao nhiêu ở cách mép $\qty{3.0}{cm}$ và $\qty{6.0}{cm}$?
:::

::: exercise exr:srf-tree (Nước trong một cây cao 30 m) {level=2 kind=computation}
Một cái cây cao $\qty{30}{m}$. (a) Theo @eq:srf-jurin, mạch có bán kính bao nhiêu sẽ nâng nước ở $\qty{20}{°C}$ lên tới ngọn của nó? (b) Các mạch bán kính $\qty{25}{µm}$ sẽ nâng nước lên cao bao nhiêu? (c) Áp suất của nước ở ngọn phải thấp hơn áp suất ở gốc bao nhiêu để giữ được cột nước?
:::

::: exercise exr:srf-puddle (Một vũng nước dày bao nhiêu?) {level=2 kind=computation}
Dùng @eq:srf-puddle. (a) Một vũng thủy ngân rộng trên thủy tinh dày bao nhiêu, với $\ell_\mathrm{c} = \qty{1.87}{mm}$ và $\theta_\mathrm{c} = \qty{140}{°}$? (b) Một vũng nước rộng ở $\qty{20}{°C}$ trên bạc dày bao nhiêu, với $\theta_\mathrm{c} = \qty{90}{°}$? (c) Bạn phải đổ bao nhiêu nước lên một mặt bàn phủ sáp để tạo một vũng tròn đường kính $\qty{20}{cm}$? Lấy độ dày của vũng là $\qty{4.37}{mm}$.
:::

## Dòng chảy chậm

::: exercise exr:srf-honey-plate (Phết mật ong) {level=1 kind=computation}
Một con dao phết dẹt có mặt $\qty{20}{cm^2}$ trượt với $\qty{5.0}{cm/s}$ trên một lớp mật ong dày $\qty{1.0}{mm}$ phết trên một lát bánh mì (@fig:srf-exr-spatula). Lấy $\eta = \qty{10}{Pa.s}$ cho mật ong. (a) Dùng @eq:srf-viscosity để tìm lực cần thiết. (b) Cũng con dao ấy sẽ cần lực bao nhiêu trên một lớp nước ở $\qty{20}{°C}$? (c) Lớp mật ong phải dày bao nhiêu để lực giảm xuống $\qty{0.10}{N}$?
:::

::: figure fig:srf-exr-spatula {fig=b1-08-exr-spatula width=0.7}
Một con dao phết diện tích $A$ trượt với tốc độ $v$ trên một lớp mật ong dày $d$ phết trên một lát bánh mì. Các mũi tên trong mật ong chỉ tốc độ của nó, từ không ở mặt bánh mì tới $v$ ở con dao. Hình vẽ không theo tỉ lệ.
:::

::: exercise exr:srf-viscosity-data (Nước ấm chảy nhanh hơn) {level=2 kind=data}
Tệp trích `water-surface.csv` của bộ dữ liệu `water-properties` [@lemmon2026] cũng cho độ nhớt. (a) Đọc độ nhớt và khối lượng riêng của nước ở $\qty{20}{°C}$ và ở $\qty{80}{°C}$. (b) Độ nhớt giảm bao nhiêu lần giữa hai nhiệt độ ấy? (c) Một hạt phù sa thạch anh, khối lượng riêng $\qty{2650}{kg/m^3}$, chìm trong nước theo @eq:srf-terminal. Ở $\qty{80}{°C}$ nó chìm nhanh hơn ở $\qty{20}{°C}$ bao nhiêu lần?
:::

::: exercise exr:srf-fog-fall (Một giọt nước trong đám mây) {level=1 kind=computation}
Một giọt nước trong đám mây có bán kính $\qty{5.0}{µm}$. Lấy không khí ở $\qty{20}{°C}$, như trong @ex:srf-fog-drop. (a) Hãy tìm tốc độ giới hạn của nó. (b) Nó sẽ mất bao lâu để rơi $\qty{1.0}{km}$ trong không khí lặng? (c) Kiểm tra rằng định luật Stokes đúng.
:::

::: exercise exr:srf-falling-ball (Một viên bi trong glixerin) {level=2 kind=computation}
Một viên bi thép bán kính $\qty{1.0}{mm}$ và khối lượng riêng $\qty{7850}{kg/m^3}$ rơi trong một bình cao đựng glixerin có khối lượng riêng $\qty{1261}{kg/m^3}$ (@fig:srf-exr-ball). Khi đã đạt tốc độ giới hạn, nó mất $\qty{9.8}{s}$ để đi qua giữa hai vạch cách nhau $\qty{10.0}{cm}$. (a) Hãy tìm tốc độ của nó. (b) Dùng @eq:srf-terminal để tìm độ nhớt của glixerin. (c) Kiểm tra rằng định luật Stokes đúng.
:::

::: figure fig:srf-exr-ball {fig=b1-08-exr-ball width=0.7}
Một viên bi thép bán kính $r$ rơi với tốc độ giới hạn $v_\mathrm{t}$ trong một bình glixerin. Trọng lượng của nó hướng xuống, còn lực nổi và lực cản hướng lên. Hai vạch cách nhau $\qty{10.0}{cm}$ trên bình dùng để đo thời gian rơi. Hình vẽ không theo tỉ lệ.
:::

::: exercise exr:srf-coast (Một con vi khuẩn lướt được bao xa?) {level=3 kind=derivation}
Một hình cầu nhỏ bán kính $r$ và khối lượng riêng $\rho$ chuyển động với tốc độ $v$ qua một chất lưu có độ nhớt $\eta$, với $\mathrm{Re} \ll 1$, rồi ngừng đẩy. (a) Viết khối lượng và động lượng của nó. (b) Ước lượng thời gian dừng $\tau$ bằng động lượng chia cho lực cản của @eq:srf-stokes lúc đầu, và chứng tỏ rằng $\tau = 2\rho r^2/(9\eta)$. (c) Tìm $\tau$ và quãng đường $v\tau$ của một con vi khuẩn có $r = \qty{1.0}{µm}$ và $v = \qty{30}{µm/s}$, với khối lượng riêng và độ nhớt của nước ở $\qty{20}{°C}$. (d) Chứng tỏ rằng quãng đường chia cho đường kính bằng $\mathrm{Re}/18$, với $\mathrm{Re}$ tính theo đường kính. Điều này nói gì về việc lướt ở số Reynolds thấp?
:::

## Lá trà

::: exercise exr:srf-spin-down (Một cốc cà phê) {level=2 kind=computation}
Một cái cốc có quai bán kính $\qty{5.0}{cm}$ chứa cà phê sâu $\qty{8.0}{cm}$, được khuấy tới một vòng rưỡi mỗi giây (@fig:srf-exr-mug). Coi cà phê là nước ở $\qty{20}{°C}$. (a) Hãy tìm $\Omega$ và độ trũng của mặt nước theo @eq:srf-dip. (b) Hãy tìm bậc áp suất giữa thành cốc và tâm ở đáy. (c) Hãy tìm độ dày của lớp chậm ở đáy, và thời gian ngừng xoay như trong @ex:srf-spin-down. (d) Riêng độ nhớt sẽ cần lâu hơn bao nhiêu lần?
:::

::: figure fig:srf-exr-mug {fig=b1-08-exr-mug width=0.7}
Một cái cốc có quai bán kính $R$ bị cắt qua trục, chứa cà phê sâu $H$ quay với tốc độ góc $\Omega$. Mặt nước trũng xuống ở tâm một khoảng $\Delta z$, và một lớp chậm dày $\delta$ nằm trên đáy. Độ trũng và lớp chậm không vẽ theo tỉ lệ.
:::

::: exercise exr:srf-river-bend (Một con sông mùa lũ) {level=2 kind=computation}
Một con sông rộng $\qty{30}{m}$ chảy với $\qty{1.5}{m/s}$ qua một khúc quanh bán kính $\qty{100}{m}$ (@fig:srf-exr-bend). (a) Mặt nước ở bờ ngoài cao hơn ở bờ trong bao nhiêu? (b) Trong mùa lũ con sông chảy với $\qty{3.0}{m/s}$. Hãy tìm lại độ nghiêng. (c) Bạn sẽ tìm một bãi cát ở bờ nào, và nước sâu nhất ở đâu? Hãy giải thích bằng dòng thứ cấp.
:::

::: figure fig:srf-exr-bend {fig=b1-08-exr-bend width=0.7}
Một khúc quanh bán kính $R$ của sông nhìn từ trên xuống, có ghi bề rộng $w$ và tốc độ $v$ của nước. Bờ trong và bờ ngoài được ghi nhãn.
:::

## Bài thực hành

::: exercise exr:srf-lab-fit (Cái nêm của riêng bạn) {level=2 kind=computation}
Một bạn đọc làm lại cái nêm của @sec:srf-plates-lab với một đồng xu dày $\qty{2.0}{mm}$ đặt ở $x_0 = \qty{12}{cm}$, như trong @exr:srf-plates. Bức ảnh cho chiều cao $h$ ở năm khoảng cách $x$ tính từ mép chạm nhau. Đó là $\qty{4.0}{cm}$ ở $\qty{2}{cm}$, $\qty{2.6}{cm}$ ở $\qty{3}{cm}$, $\qty{2.0}{cm}$ ở $\qty{4}{cm}$, $\qty{1.4}{cm}$ ở $\qty{6}{cm}$ và $\qty{1.0}{cm}$ ở $\qty{8}{cm}$. (a) Hãy tìm tích $h x$ của mỗi số đọc và giá trị trung bình $k$ của chúng. (b) Hãy tìm $\gamma\cos\theta_\mathrm{c}$. (c) Với $\gamma = \qty{0.0727}{N/m}$, tấm kính có góc tiếp xúc bao nhiêu?
:::
