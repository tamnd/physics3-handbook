---
title: Bài tập
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/exercises.md
source_hash: "cd320858"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Lấy $\const{g}$ làm gia tốc rơi tự do trừ khi bài cho các giá trị khác. Một giá trị được ghi là giá trị mô hình là một số tròn cho một mô hình, không phải một phép đo. Các góc trong các công thức của chương này tính bằng radian.

## Giữ thăng bằng bằng cách lái

::: exercise exr:bik-tall-bike (Một chiếc xe đạp cao) {level=1 kind=computation}
Một chiếc xe đạp cao, được làm với một khung thứ hai đặt trên khung thứ nhất, đặt khối tâm của người đi xe và xe đạp ở độ cao $\qty{1.8}{m}$ so với mặt đất, một giá trị mô hình. (a) Hãy tìm hằng số thời gian của cú đổ $T_\mathrm{f}$. (b) Chiếc xe đạp cao đứng yên cần bao lâu để đổ từ góc nghiêng $2°$ tới $30°$? Hãy so sánh với một chiếc xe đạp có $h = \qty{1.1}{m}$ với cùng điểm bắt đầu. (c) Hãy dùng đáp án của bạn để giải thích vì sao giữ thăng bằng một cây chổi dài dựng đứng trên bàn tay thì dễ hơn một cây bút chì.
:::

::: exercise exr:bik-spread-mass (Một vật có khối lượng trải rộng) {level=2 kind=derivation}
Mô hình của @sec:bik-balance-by-steering đặt toàn bộ khối lượng tại khối tâm. Hãy cho vật gồm người đi xe và xe đạp bán kính quán tính $k$ đối với một trục qua khối tâm, song song với đường tiếp xúc (@eq:radius-of-gyration). (a) Hãy dùng định lí trục song song, @eq:parallel-axis, để chứng tỏ rằng hằng số thời gian của cú đổ trở thành $T_\mathrm{f} = \sqrt{(h^2 + k^2)/(\const{g}h)}$. (b) Lấy $h = \qty{1.1}{m}$ và $k = \qty{0.35}{m}$, các giá trị mô hình. Hãy tìm $T_\mathrm{f}$ và thời gian để đổ từ $5°$ tới $30°$. Khối lượng trải rộng làm cú đổ tìm được trong @ex:bik-fall chậm đi bao nhiêu phần trăm?
:::

::: exercise exr:bik-steer-gain (Một quy tắc cho người đi xe) {level=3 kind=derivation}
Một người đi xe ở tốc độ $v$ đánh lái tỉ lệ với góc nghiêng, $\delta = K\phi$, với một số cố định $K$. (a) Hãy đưa quy tắc này vào @eq:bik-steer-lean và chứng tỏ rằng xe đạp chỉ dao động trở về phía thẳng đứng khi $K > \const{g}w/v^2$. (b) Lấy $v = \qty{5.0}{m/s}$ và $w = \qty{1.0}{m}$. Hãy tìm $K$ nhỏ nhất. (c) Người đi xe dùng $K$ gấp đôi giá trị này, và $h = \qty{1.1}{m}$. Hãy chứng tỏ rằng góc nghiêng dao động về cả hai phía của vị trí thẳng đứng, và tìm thời gian của một dao động toàn phần. (d) Biên độ của dao động thay đổi thế nào trong mô hình này? Một người đi xe thật phải thêm gì vào quy tắc?
:::

::: exercise exr:bik-tracks-dir (Xe đã đi theo hướng nào?) {level=2 kind=data}
@fig:bik-exr-tracks cho thấy hai vết của một chiếc xe đạp trên nền đất ướt, A và B, trên một lưới ô $\qty{0.5}{m}$, và hai đường thẳng tiếp xúc với vết A tại các điểm P và Q. (a) Vết nào là vết của bánh trước? Hãy nêu lí do của bạn. (b) Hãy dùng quy tắc tiếp tuyến của @sec:bik-balance-by-steering để tìm xe đạp đã đi theo hướng nào. (c) Hãy đọc chiều dài cơ sở của xe đạp từ hình.
:::

::: figure fig:bik-exr-tracks {fig=b1-05-exr-tracks width=0.85}
Hai vết của cùng một chiếc xe đạp trên nền đất ướt, nhìn từ trên xuống, từ một mô hình của chuyển động. Các đường lưới cách nhau $\qty{0.5}{m}$. Hai đường nét đứt tiếp xúc với vết A tại các điểm P và Q và kéo dài về cả hai phía.
:::

## Rẽ và nghiêng

::: exercise exr:bik-wet-bend (Một khúc cua ướt) {level=1 kind=computation}
Một khúc cua của một đường dành cho xe đạp có bán kính $\qty{12}{m}$. Vào một ngày ướt, hệ số ma sát nghỉ giữa lốp và mặt đường là $0{,}45$, một giá trị mô hình. (a) Tốc độ lớn nhất mà một người đi xe có thể qua khúc cua là bao nhiêu, theo mét trên giây và theo kilômét trên giờ? (b) Góc nghiêng ở tốc độ này là bao nhiêu? (c) Vì sao phanh mạnh ở giữa khúc cua thì tệ hơn phanh trước khúc cua?
:::

::: exercise exr:bik-countersteer-speed (Đánh lái ngược ở hai tốc độ) {level=1 kind=estimation}
Một người đi xe đánh lái ngược một góc $2° = \qty{0.0349}{rad}$ trong $\qty{0.20}{s}$, một lần ở $\qty{10}{km/h}$ và một lần ở $\qty{30}{km/h}$. Lấy $h = \qty{1.1}{m}$ và $w = \qty{1.0}{m}$, và bỏ qua số hạng $\const{g}\phi$ của @eq:bik-steer-lean, như lúc bắt đầu một lần rẽ từ vị trí thẳng đứng. (a) Hãy ước lượng góc nghiêng sau $\qty{0.20}{s}$ ở mỗi tốc độ. (b) Một người đi xe ở tốc độ thấp phải làm gì để bắt đầu một lần rẽ?
:::

::: exercise exr:bik-velodrome (Khúc cua của một đường đua lòng chảo) {level=2 kind=computation}
Các khúc cua của một đường đua xe đạp có mặt đường nghiêng. Lấy một khúc cua bán kính $\qty{25}{m}$ nghiêng một góc $\beta = 42°$, các giá trị mô hình (@fig:bik-exr-banked). (a) Ở tốc độ nào thì xe đạp đứng vuông góc với mặt đường đua? Hãy cho nó theo kilômét trên giờ. (b) Hãy tìm góc nghiêng so với phương thẳng đứng ở $\qty{40}{km/h}$. (c) Ở tốc độ này, lực ma sát lên lốp hướng lên dốc hay xuống dốc? Hãy giải thích bằng hướng của lực của đường đua.
:::

::: figure fig:bik-exr-banked {fig=b1-05-exr-banked width=0.6}
Một người đi xe trong khúc cua của một đường đua có mặt đường nghiêng, nhìn từ phía sau. Mặt đường đua làm góc $\beta$ với phương nằm ngang, và tâm của khúc cua ở bên trái. Xe đạp nghiêng một góc $\phi$ so với phương thẳng đứng.
:::

::: exercise exr:bik-rider-lean (Nghiêng xe đạp nhiều hơn cơ thể) {level=3 kind=derivation}
Trên một đường mòn, một người đi xe thường nghiêng xe đạp nhiều hơn cơ thể. Lấy một xe đạp có $m_\mathrm{b} = \qty{12}{kg}$ với khối tâm của nó cách đường tiếp xúc $h_\mathrm{b} = \qty{0.55}{m}$ dọc theo khung, và một người đi xe có $m_\mathrm{r} = \qty{68}{kg}$ với khối tâm cách đường tiếp xúc $h_\mathrm{r} = \qty{1.20}{m}$, tất cả là các giá trị mô hình (@fig:bik-exr-rider-lean). Xe đạp nghiêng một góc $\phi_\mathrm{b}$ và đường thẳng từ đường tiếp xúc tới khối tâm của người đi xe nghiêng một góc $\phi_\mathrm{r}$. (a) Hãy chứng tỏ rằng khối tâm chung nghiêng một góc $\phi$ với
$$ \tan\phi = \frac{m_\mathrm{b}h_\mathrm{b}\sin\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\sin\phi_\mathrm{r}}{m_\mathrm{b}h_\mathrm{b}\cos\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\cos\phi_\mathrm{r}} . $$
(b) Một lần rẽ cần $\phi = 17{,}5°$, như trong @ex:bik-lean-20. Người đi xe giữ cơ thể ở $\phi_\mathrm{r} = 16°$. Hãy tìm $\phi_\mathrm{b}$. (c) Góc nghiêng của xe đạp thay đổi khoảng bao nhiêu độ khi người đi xe thay đổi góc nghiêng của cơ thể $1°$?
:::

::: figure fig:bik-exr-rider-lean {fig=b1-05-exr-rider-lean width=0.55}
Một xe đạp và người đi xe của nó trong một lần rẽ sang trái, nhìn từ phía sau. Xe đạp nghiêng một góc $\phi_\mathrm{b}$, với khối tâm của nó cách đường tiếp xúc $h_\mathrm{b}$. Đường thẳng tới khối tâm của người đi xe nghiêng một góc $\phi_\mathrm{r}$, ở khoảng cách $h_\mathrm{r}$.
:::

::: exercise exr:bik-wide-tyre (Góc nghiêng với một lốp rộng) {level=3 kind=derivation}
Một lốp có tiết diện ngang tròn bán kính $\rho$ (@fig:bik-exr-tyre). Khi thẳng đứng, khối tâm ở độ cao $h$, trong mặt phẳng của bánh xe. Khi nghiêng, lốp lăn trên cạnh của nó, và điểm tiếp xúc luôn ở ngay dưới tâm của tiết diện ngang. (a) Hãy chứng tỏ rằng khi bánh xe nghiêng một góc $\phi_\mathrm{w}$, đường thẳng từ điểm tiếp xúc tới khối tâm nghiêng một góc $\phi$ với $\sin(\phi_\mathrm{w} - \phi) = \rho\sin\phi/(h - \rho)$. (b) Với một xe đạp có $h = \qty{1.1}{m}$ và $\rho = \qty{25}{mm}$, hãy tìm bánh xe phải nghiêng nhiều hơn $\phi = 17{,}5°$ bao nhiêu. (c) Một xe máy có $h = \qty{0.60}{m}$ và $\rho = \qty{90}{mm}$, các giá trị mô hình. Hãy tìm góc nghiêng của bánh xe khi $\phi = 45°$.
:::

::: figure fig:bik-exr-tyre {fig=b1-05-exr-tyre width=0.55}
Một bánh xe với lốp tròn, nhìn từ phía sau, nghiêng một góc $\phi_\mathrm{w}$. Tiết diện ngang của lốp có bán kính $\rho$ và tâm C. Điểm tiếp xúc ở ngay dưới C, nên nó nằm ở phía trong của mặt phẳng của bánh xe. Đường thẳng từ điểm tiếp xúc tới khối tâm nghiêng một góc $\phi$.
:::

## Hình học của bộ lái

::: exercise exr:bik-trail-mtb (Khoảng vết của một xe đạp địa hình) {level=1 kind=computation}
Một xe đạp địa hình có góc cổ lái $66°$, độ lệch phuộc $\qty{44}{mm}$ và bánh trước với lốp có bán kính $\qty{0.37}{m}$. (a) Hãy tìm khoảng vết pháp tuyến và khoảng vết của nó. (b) Hãy so sánh với xe đạp đường trường của @ex:bik-trail. Xe đạp nào tự lái vào chiều nghiêng với mômen lực lớn hơn, với cùng tải trọng lên bánh trước?
:::

::: exercise exr:bik-trolley (Các bánh xe của một xe đẩy siêu thị) {level=1 kind=context}
Các bánh trước của một xe đẩy siêu thị quay tự do quanh một chốt xoay thẳng đứng, và mỗi trục bánh ở sau chốt xoay của nó vài xentimét. (a) Hãy dùng khái niệm khoảng vết để giải thích vì sao mỗi bánh xe quay để lăn ở phía sau chốt xoay của nó khi bạn đẩy xe. (b) Bạn dừng lại và kéo xe đẩy lùi lại. Các bánh xe làm gì, và vì sao? (c) Vì sao các bánh sau của xe đẩy được cố định?
:::

::: exercise exr:bik-trail-rate (Khoảng vết thay đổi nhanh tới mức nào) {level=2 kind=derivation}
(a) Từ @eq:bik-trail, hãy chứng tỏ rằng
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , \qquad \frac{\mathrm{d}c}{\mathrm{d}d} = -\frac{1}{\sin\theta} . $$
(b) Với xe đạp đường trường của @ex:bik-trail, hãy tìm độ thay đổi của khoảng vết cho mỗi độ của góc cổ lái và cho mỗi milimét của độ lệch. (c) Hãy kiểm tra nhận định của @sec:bik-steering-geometry rằng một độ của góc cổ lái có tác dụng khoảng bằng $\qty{6}{mm}$ độ lệch.
:::

::: exercise exr:bik-bent-fork (Một phuộc bị cong) {level=2 kind=computation}
Sau một lần đâm vào tường, phuộc của xe đạp đường trường của @ex:bik-trail bị cong về phía sau, và độ lệch giảm từ $\qty{45}{mm}$ xuống $\qty{30}{mm}$ (@fig:bik-exr-fork). Coi góc cổ lái và bánh xe là không đổi. (a) Hãy tìm khoảng vết pháp tuyến và khoảng vết mới. (b) Hãy tìm mômen lái của @eq:bik-steer-torque ở góc nghiêng $5°$, với $F_\mathrm{N,F} = \qty{314}{N}$, và so sánh với phuộc thẳng. (c) Người đi xe nhận thấy điều gì?
:::

::: figure fig:bik-exr-fork {fig=b1-05-exr-fork width=0.85}
Phần trước của một xe đạp đường trường nhìn từ bên cạnh, với phía trước của xe đạp ở bên phải. (a) Phuộc thẳng giữ trục bánh ở độ lệch $\qty{45}{mm}$ so với trục lái. (b) Sau lần đâm, phuộc cong giữ trục bánh ở $\qty{30}{mm}$, và điểm tiếp xúc của bánh xe ở xa hơn về phía sau chỗ trục lái gặp mặt đất. Không theo tỉ lệ: góc cổ được vẽ nhỏ hơn và các độ lệch được vẽ lớn hơn.
:::
