---
title: Bài tập
source: content/R1-special-relativity/12-towards-gravity/exercises.md
source_hash: "9ea15da9"
translator: agent
reviewed_by: ""
---

## Gia tốc riêng và đường hypebol

::: exercise exr:eqv-ring-electron {level=1 kind=computation}
Một electron có năng lượng toàn phần \qty{3.0}{GeV} bay vòng trong một vòng lưu trữ bán kính \qty{100}{m}. Lấy năng lượng nghỉ của nó bằng \qty{0.511}{MeV}. (a) Tìm $\gamma$. (b) Tìm gia tốc của nó trong phòng thí nghiệm, lấy $v = c$ tới số chữ số cần thiết. (c) Tìm gia tốc riêng của nó.
:::

::: exercise exr:eqv-linac {level=2 kind=computation}
Trong một máy gia tốc thẳng, một điện trường \qty{20}{MV/m} dọc theo chùm hạt đẩy các electron về phía trước. (a) Điện trường dọc theo phương của phép chuyển hệ là như nhau trong cả hai hệ (@sec:emr-transform). Tìm gia tốc riêng của một electron. (b) Tìm gia tốc của nó trong phòng thí nghiệm khi $\gamma = 1000$. (c) Với giá trị $\gamma$ đó, tốc độ của nó tăng thêm bao nhiêu trên \qty{1}{m} của máy gia tốc? Dùng $dv = a\,dt$ với $dt = \qty{1}{m}/c$.
:::

::: exercise exr:eqv-simultaneity {level=2 kind=derivation}
Một tên lửa có đường vũ trụ $X = (c^2/g)\cosh\phi$, $ct = (c^2/g)\sinh\phi$, với $\phi = g\tau/c$, như ở @eq:lrt-rocket. (a) Chứng tỏ rằng tốc độ của nó ở $\tau$ là $c\,ct/X$. (b) Các sự kiện mà tên lửa coi là đồng thời với $\tau$ nằm trên trục không gian của hệ quy chiếu của nó ở thời điểm đó. Trục này là một đường thẳng đi qua sự kiện của tên lửa, tăng thêm $\beta$ theo $ct$ với mỗi đơn vị của $X$ (@eq:std-axes). Chứng tỏ rằng đường thẳng này đi qua sự kiện $X = 0$, $t = 0$. (c) Chứng tỏ rằng, trong hệ quy chiếu của chính nó ở $\tau$, tên lửa cách sự kiện đó một khoảng $c^2/g$.
:::

::: exercise exr:eqv-andromeda {level=2 kind=computation}
Một tên lửa bay tới thiên hà Tiên Nữ, cách xa 2,5 triệu năm ánh sáng. Nó giữ gia tốc riêng $g$ trên nửa đầu quãng đường và giảm tốc với gia tốc $g$ trên nửa sau. Dùng $c/g = 0{,}9684$ năm và $c^2/g = 0{,}9684$ năm ánh sáng. (a) Tìm $\gamma$ ở điểm giữa. (b) Theo đồng hồ của phi hành đoàn, chuyến đi kéo dài bao lâu? (c) Trên Trái Đất, nó kéo dài bao lâu?
:::

::: exercise exr:eqv-late-message {level=2 kind=computation}
Tên lửa của @fig:eqv-hyperbola giữ gia tốc riêng $g$. Trái Đất gửi một thông điệp vô tuyến ở thời điểm $t_e$ sau lúc xuất phát, với $t_e < c/g$. (a) Chứng tỏ rằng thông điệp tới tên lửa ở thời điểm $t = t_e(2c/g - t_e)/(2(c/g - t_e))$ theo Trái Đất. (b) Tìm thời điểm đó, và thời điểm theo phi hành đoàn, với $t_e = 0{,}5$ năm và với $t_e = 0{,}9$ năm. (c) Điều gì xảy ra khi $t_e$ tiến gần tới $c/g$?
:::

## Đồng hồ và ánh sáng

::: exercise exr:eqv-rocket-laser {level=1 kind=computation}
Một tên lửa giữ gia tốc riêng $g$. Một laser trên sàn của nó phát ánh sáng \qty{5.0e14}{Hz} tới một máy dò ở phía trên \qty{100}{m}. (a) Máy dò đo được tần số bao nhiêu? (b) Một đồng hồ ở đỉnh và một đồng hồ trên sàn bắt đầu chạy cùng lúc. Sau một năm theo đồng hồ trên sàn, chúng lệch nhau bao nhiêu?
:::

::: exercise exr:eqv-tower-down {level=1 kind=computation}
Trong lần đo thứ hai của Pound và Rebka, nguồn đặt ở đỉnh tháp, cao hơn chất hấp thụ \qty{22.5}{m}. (a) Tần số tại chất hấp thụ cao hơn hay thấp hơn tại nguồn, và chênh nhau một phần bao nhiêu? (b) Để bù trừ độ dịch, nguồn phải chuyển động về phía chất hấp thụ hay ra xa nó, và với tốc độ nào?
:::

::: exercise exr:eqv-sun {level=2 kind=computation}
Ánh sáng rời bề mặt Mặt Trời và tới một kính thiên văn ở rất xa. Lấy $GM_\odot = \qty{1.327e20}{m^3/s^2}$ và bán kính \qty{6.957e8}{m}, và bỏ qua hấp dẫn của Trái Đất. (a) Dùng @eq:eqv-potential, với Mặt Trời thay cho Trái Đất, để tìm độ dịch tỉ đối của tần số. (b) Theo @eq:dop-series, tốc độ ra xa chúng ta bằng bao nhiêu thì cho cùng độ dịch ấy? (c) Một vạch của sắt ở \qty{525.0}{nm} dời đi bao nhiêu?
:::

::: exercise exr:eqv-long-rocket {level=3 kind=derivation}
Một tên lửa dài giữ nguyên chiều dài theo các thước của chính nó. Các điểm của nó có đường vũ trụ $X^2 - c^2t^2 = X_0^2$, mỗi điểm với $X_0$ riêng, quanh cùng một sự kiện $X = 0$, $t = 0$. (a) Dùng @eq:eqv-hyperbola để chứng tỏ rằng điểm có $X_0$ có gia tốc riêng $c^2/X_0$. (b) Mỗi đường thẳng đi qua sự kiện đó với hệ số góc $\beta$ là một đường đồng thời của tên lửa (@exr:eqv-simultaneity). Chứng tỏ rằng thời gian của đồng hồ ở $X_0$ giữa hai đường có độ nhanh $\phi_1$ và $\phi_2$ là $X_0(\phi_2 - \phi_1)/c$. (c) Cho sàn có gia tốc riêng $g$ và đỉnh cao hơn sàn $h$. Chứng tỏ rằng đồng hồ ở đỉnh chạy nhanh theo thừa số chính xác $1 + gh/c^2$. (d) Tìm gia tốc riêng của đỉnh một tên lửa cao \qty{100}{m} có sàn giữ gia tốc riêng $g$.
:::

## Đồng hồ trên quỹ đạo

::: exercise exr:eqv-geostationary {level=1 kind=computation}
Một vệ tinh địa tĩnh bay vòng ở khoảng cách \qty{42164}{km} tới tâm Trái Đất. Với dữ liệu của @ex:eqv-gps-sum, hãy tìm (a) phần nhanh hơn mỗi ngày của đồng hồ của nó do độ cao, (b) phần chậm đi do tốc độ, và (c) phần nhanh hơn tổng cộng.
:::

::: exercise exr:eqv-orbit-far {level=2 kind=derivation}
(a) Từ @eq:eqv-orbit, hãy chứng tỏ rằng một đồng hồ trên quỹ đạo tròn giữ đúng nhịp của mặt đất ở $r = 3R/2$. (b) Hãy so sánh đồng hồ của một vệ tinh trên quỹ đạo tròn bán kính $r$ với một đồng hồ đứng yên ở xa Trái Đất. Chứng tỏ rằng đồng hồ của vệ tinh chạy chậm đi một phần $3GM_E/(2rc^2)$. (c) Tìm phần này cho GPS, và kiểm tra rằng (b) cùng với @eq:eqv-potential cho @eq:eqv-orbit.
:::

::: exercise exr:eqv-thrown-clock {level=3 kind=derivation}
Một đồng hồ được ném thẳng lên với tốc độ \qty{10}{m/s} và được bắt lại ở cùng độ cao khi nó rơi xuống. Bỏ qua không khí. (a) Dùng @eq:eqv-clock-rate và @eq:pst-gamma-small để chứng tỏ rằng, so với một đồng hồ ở lại độ cao của cú ném, đồng hồ được ném nhanh hơn $\frac{1}{c^2}\int_0^T \left( gh - \tfrac{1}{2}v^2 \right) dt$ trong thời gian bay $T$. (b) Chứng tỏ rằng tích phân cho phần nhanh hơn $u^3/(3gc^2)$ đối với cú ném với tốc độ $u$, và tính nó. (c) Đồng hồ được ném rơi tự do. Theo nguyên lí tương đương, đồng hồ nào là đồng hồ quán tính? Hãy so sánh với cặp sinh đôi của Chương 6.
:::
