---
title: Bài tập
source: content/B1-physics-of-everyday-things/08-water-at-small-scales/exercises.md
source_hash: "2538551a"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Trừ khi bài cho giá trị khác, hãy lấy $g = \qty{9.81}{m/s^2}$, và với nước ở $\qty{20}{°C}$ hãy lấy $\gamma = \qty{0.0727}{N/m}$ và $\rho = \qty{998.2}{kg/m^3}$. Coi góc tiếp xúc của nước trên thủy tinh sạch bằng không.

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
