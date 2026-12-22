---
title: Bài tập
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/exercises.md
source_hash: "8ebe9f8e"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Lấy không khí có $\rho = \qty{1.2}{kg/m^3}$ và $\eta = \qty{1.8e-5}{Pa.s}$ trừ khi bài cho các giá trị khác, và dùng lực cản bậc hai.

## Bay khi không có không khí

::: exercise exr:kck-womens-shot (Quả tạ của nữ) {level=1 kind=computation}
Một quả tạ của nữ có khối lượng $\qty{4.0}{kg}$ và đường kính khoảng $\qty{0.10}{m}$. Nó rời tay ở $\qty{13}{m/s}$. Lấy $C_\mathrm{D} = 0{,}5$. (a) Tìm tốc độ giới hạn của nó và tỉ số $(v/v_t)^2$. (b) Dùng @est:kck-air-small để ước tính phần của tầm xa ở $\qty{45}{°}$ mà không khí lấy đi. (c) Mô hình không có không khí có đủ tốt cho cú ném này không?
:::

::: exercise exr:kck-volleyball (Một cú phát bóng chuyền) {level=1 kind=computation}
Một quả bóng chuyền có khối lượng khoảng $\qty{0.27}{kg}$ và đường kính khoảng $\qty{0.21}{m}$. Lấy $C_\mathrm{D} = 0{,}5$. (a) Tìm độ dài cản và tốc độ giới hạn của nó. (b) Một cú phát bóng thẳng rời tay ở $\qty{20}{m/s}$. Coi đường đi là nằm ngang, và tìm tốc độ của quả bóng sau $\qty{18}{m}$ của sân. (c) Tìm $(v/v_t)^2$ lúc phát bóng. Phép thử 10 phần trăm có cho phép dùng mô hình không có không khí không?
:::

## Lực cản lên một quả bóng

::: exercise exr:kck-linear-decay (Lực cản tuyến tính trên một đường nằm ngang) {level=2 kind=derivation}
Với một quả bóng nhỏ và chậm, lực cản là tuyến tính, $F_\mathrm{D} = bv$, với một hằng số $b$ (M1, @mod:drag). (a) Làm theo @der:kck-drag-length với định luật này trên một đường nằm ngang, và chứng tỏ rằng $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) Tìm $v(x)$ và quãng đường mà ở đó quả bóng dừng lại. (c) So sánh với lực cản bậc hai: theo @eq:kck-speed-decay, một quả bóng chịu lực cản bậc hai có bao giờ dừng lại trên một đường nằm ngang không? Điều này nói gì về giới hạn của mỗi mô hình?
:::

::: exercise exr:kck-crisis-speeds (Những quả bóng nào tới được khủng hoảng?) {level=2 kind=computation}
Lấy số Reynolds tới hạn của một quả cầu nhẵn là $\qty{3.5e5}{}$. (a) Tìm tốc độ mà ở đó một quả bóng nhẵn đạt tới nó, với các đường kính $\qty{40}{mm}$ (một quả bóng bàn), $\qty{0.12}{m}$ (một quả tạ) và $\qty{0.40}{m}$ (một quả bóng bãi biển). (b) Quả bóng nào trong số này có thể vượt qua khủng hoảng trong môn chơi của nó, ở các tốc độ của @sec:kck-flight-without-air? (c) Một quả bóng bãi biển được ném mạnh ở $\qty{16}{m/s}$ chậm lại khi bay. Hãy mô tả điều xảy ra với hệ số cản của nó trong khi bay.
:::

::: exercise exr:kck-altitude (Một cú sút phạt trên cao) {level=2 kind=computation}
Ở Thành phố Mexico, cao khoảng $\qty{2240}{m}$ so với mực nước biển, khối lượng riêng của không khí khoảng $\qty{0.98}{kg/m^3}$. Lấy quả bóng đá của @ex:kck-curve-radius, với cùng $C_\mathrm{D} = C_\mathrm{L} = 0{,}25$. (a) Tìm độ dài cản và bán kính của đường cong ở đó. (b) Tìm độ dịch ngang trên $\qty{25}{m}$, và so sánh nó với giá trị ở mực nước biển. (c) Một cầu thủ nhắm một cú sút phạt như ở mực nước biển. Quả bóng trượt mục tiêu sang bên bao nhiêu?
:::

## Lực Magnus

::: exercise exr:kck-spin-direction (Xoáy ngược và xoáy ngang cùng lúc) {level=1 kind=computation}
Một quả bóng chuyển động dọc theo $x$ với $\vec v = (20, 0, 0)\ \mathrm{m/s}$, với $z$ hướng lên và $y$ hướng sang trái. Nó quay với $\vec\omega = (0, -30, 40)\ \mathrm{rad/s}$. (a) Tìm $\hat\omega$ và $\hat\omega \times \hat v$. (b) Phần nào của độ xoáy là xoáy ngược và phần nào làm quả bóng rẽ sang bên? (c) Lực Magnus đẩy quả bóng theo những hướng nào, và phần nào của nó hướng lên?
:::

::: exercise exr:kck-topspin (Xoáy xuôi trên một mặt bàn) {level=2 kind=computation}
Một quả bóng bàn đi qua mặt bàn dài $\qty{2.74}{m}$ ở tốc độ gần $\qty{10}{m/s}$, với xoáy xuôi. Lấy $C_\mathrm{L} = 0{,}3$ và bỏ qua lực cản. (a) Tìm bán kính của đường cong mà lực Magnus cho khi không có lực nào khác. (b) Tìm độ rơi mà lực Magnus cho trên mặt bàn, từ @eq:kck-shift. (c) Tìm độ rơi mà trọng lực cho trong thời gian đi qua bàn, nếu quả bóng xuất phát theo phương ngang. (d) Vì sao một người chơi đánh mạnh dùng xoáy xuôi?
:::

::: exercise exr:kck-bend-aim (Cần bao nhiêu xoáy cho một độ cong 3 m?) {level=3 kind=computation}
Một cầu thủ muốn một cú sút phạt từ $\qty{20}{m}$ cong $\qty{3}{m}$ sang bên khi tới vạch cầu môn. (a) Tìm bán kính của đường cong cần cho điều này, và hệ số nâng với một quả bóng đá $\qty{0.43}{kg}$ và $\qty{0.22}{m}$. (b) Kiểm tra parabol so với đường tròn ở khoảng cách này. (c) Dùng các giá trị ống khí động của @sec:kck-magnus để ước tính tham số quay, và độ xoáy tính theo số vòng một giây ở $\qty{25}{m/s}$.
:::

::: exercise exr:kck-tightening (Một đường cong ngày càng gắt) {level=3 kind=derivation}
Ở một độ xoáy cố định $\omega$, một tốc độ nhỏ hơn cho một tham số quay lớn hơn. Giả sử $C_\mathrm{L} = kS$ với một hằng số $k$. (a) Chứng tỏ rằng độ cong $1/R$ của đường đi tỉ lệ với $1/v$. (b) Với $v = v_0 e^{-x/L_\mathrm{D}}$ từ @eq:kck-speed-decay, viết $1/R$ như một hàm của $x$. (c) Với một chỗ rẽ nhỏ, độ dịch ngang tuân theo $\mathrm{d}^2 y/\mathrm{d}x^2 = 1/R(x)$, với $y = 0$ và $\mathrm{d}y/\mathrm{d}x = 0$ tại $x = 0$. Giải ra $y(x)$. (d) Lấy $R = L_\mathrm{D} = \qty{75.4}{m}$ lúc bắt đầu. So sánh $y$ ở $\qty{25}{m}$ với giá trị $\qty{4.14}{m}$ của @ex:kck-curve-radius.
:::
