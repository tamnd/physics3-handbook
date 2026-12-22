---
title: Bài tập
source: content/B1-physics-of-everyday-things/05-bicycles-and-balance/exercises.md
source_hash: "76ce3201"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Lấy $\const{g}$ làm gia tốc rơi tự do, trừ khi bài cho giá trị khác. Giá trị ghi là giá trị mô hình là số tròn dùng cho mô hình, không phải kết quả đo. Góc trong các công thức của chương này tính bằng radian.

## Giữ thăng bằng bằng cách lái

::: exercise exr:bik-tall-bike (Xe đạp cao) {level=1 kind=computation}
Người ta làm xe đạp cao bằng cách hàn thêm khung thứ hai lên trên khung thứ nhất. Khối tâm của người và xe khi đó cao $\qty{1.8}{m}$ so với mặt đất, đây là giá trị mô hình. (a) Tìm hằng số thời gian của cú đổ $T_\mathrm{f}$. (b) Đứng yên, chiếc xe cao này đổ từ góc nghiêng $2°$ tới $30°$ hết bao lâu? So sánh với xe có $h = \qty{1.1}{m}$ bắt đầu từ cùng góc đó. (c) Dựa vào kết quả, hãy giải thích vì sao dựng đứng cây chổi dài trên bàn tay dễ hơn dựng cây bút chì.
:::

::: exercise exr:bik-spread-mass (Khối lượng trải rộng) {level=2 kind=derivation}
Mô hình ở @sec:bik-balance-by-steering dồn toàn bộ khối lượng vào khối tâm. Giờ hãy cho người và xe bán kính quán tính $k$ (@eq:radius-of-gyration). Trục đi qua khối tâm và song song với đường tiếp xúc. (a) Dùng định lí trục song song, @eq:parallel-axis, chứng tỏ hằng số thời gian của cú đổ trở thành $T_\mathrm{f} = \sqrt{(h^2 + k^2)/(\const{g}h)}$. (b) Lấy $h = \qty{1.1}{m}$ và $k = \qty{0.35}{m}$, là các giá trị mô hình. Tìm $T_\mathrm{f}$ và thời gian đổ từ $5°$ tới $30°$. Khối lượng trải rộng làm cú đổ ở @ex:bik-fall chậm đi bao nhiêu phần trăm?
:::

::: exercise exr:bik-steer-gain (Quy tắc cho người lái) {level=3 kind=derivation}
Người đi xe ở tốc độ $v$ đánh lái tỉ lệ với góc nghiêng, $\delta = K\phi$, với $K$ là hằng số. (a) Thay quy tắc này vào @eq:bik-steer-lean và chứng tỏ xe chỉ quay về phía thẳng đứng khi $K > \const{g}w/v^2$. (b) Lấy $v = \qty{5.0}{m/s}$ và $w = \qty{1.0}{m}$. Tìm $K$ nhỏ nhất. (c) Người lái dùng $K$ gấp đôi giá trị đó, và $h = \qty{1.1}{m}$. Chứng tỏ góc nghiêng dao động qua lại hai bên vị trí thẳng đứng, và tìm chu kì dao động. (d) Trong mô hình này, biên độ dao động thay đổi ra sao? Người lái thật phải thêm gì vào quy tắc?
:::

::: exercise exr:bik-tracks-dir (Xe đã đi hướng nào?) {level=2 kind=data}
@fig:bik-exr-tracks cho thấy hai vết bánh A và B của một chiếc xe đạp trên nền đất ướt, vẽ trên lưới ô $\qty{0.5}{m}$. Hai đường thẳng tiếp xúc với vết A tại điểm P và điểm Q. (a) Vết nào do bánh trước để lại? Vì sao? (b) Dùng quy tắc tiếp tuyến ở @sec:bik-balance-by-steering để tìm hướng xe đã đi. (c) Đọc chiều dài cơ sở của xe trên hình.
:::

::: figure fig:bik-exr-tracks {fig=b1-05-exr-tracks width=0.85}
Hai vết bánh của cùng một chiếc xe đạp trên nền đất ướt, nhìn từ trên xuống, vẽ theo mô hình chuyển động. Các đường lưới cách nhau $\qty{0.5}{m}$. Hai đường nét đứt tiếp xúc với vết A tại P và Q và kéo dài về hai phía.
:::

## Rẽ và nghiêng

::: exercise exr:bik-wet-bend (Khúc cua ướt) {level=1 kind=computation}
Một khúc cua trên đường dành cho xe đạp có bán kính $\qty{12}{m}$. Hôm trời mưa, hệ số ma sát nghỉ giữa lốp và mặt đường là $0{,}45$, đây là giá trị mô hình. (a) Người đi xe qua khúc cua này nhanh nhất là bao nhiêu, tính bằng mét trên giây và kilômét trên giờ? (b) Ở tốc độ đó xe nghiêng bao nhiêu? (c) Vì sao phanh gấp giữa khúc cua lại tệ hơn phanh trước khúc cua?
:::

::: exercise exr:bik-countersteer-speed (Đánh lái ngược ở hai tốc độ) {level=1 kind=estimation}
Người đi xe đánh lái ngược $2° = \qty{0.0349}{rad}$ trong $\qty{0.20}{s}$, lần đầu ở $\qty{10}{km/h}$, lần sau ở $\qty{30}{km/h}$. Lấy $h = \qty{1.1}{m}$ và $w = \qty{1.0}{m}$. Bỏ qua số hạng $\const{g}\phi$ trong @eq:bik-steer-lean, như lúc xe bắt đầu rẽ từ vị trí thẳng đứng. (a) Ước lượng góc nghiêng sau $\qty{0.20}{s}$ ở mỗi tốc độ. (b) Đi chậm thì người lái phải làm gì để bắt đầu rẽ?
:::

::: exercise exr:bik-velodrome (Khúc cua đường đua lòng chảo) {level=2 kind=computation}
Khúc cua của đường đua xe đạp có mặt đường nghiêng. Lấy khúc cua bán kính $\qty{25}{m}$, mặt đường nghiêng góc $\beta = 42°$, là các giá trị mô hình (@fig:bik-exr-banked). (a) Ở tốc độ nào xe đứng vuông góc với mặt đường đua? Tính bằng kilômét trên giờ. (b) Tìm góc nghiêng so với phương thẳng đứng ở $\qty{40}{km/h}$. (c) Ở tốc độ này, ma sát lên lốp hướng lên dốc hay xuống dốc? Giải thích bằng hướng của lực mà đường đua tác dụng.
:::

::: figure fig:bik-exr-banked {fig=b1-05-exr-banked width=0.6}
Người đi xe trong khúc cua có mặt đường nghiêng, nhìn từ phía sau. Mặt đường đua hợp với phương nằm ngang góc $\beta$, tâm khúc cua ở bên trái. Xe nghiêng góc $\phi$ so với phương thẳng đứng.
:::

::: exercise exr:bik-rider-lean (Nghiêng xe nhiều hơn người) {level=3 kind=derivation}
Trên đường mòn, người đi xe thường nghiêng xe nhiều hơn nghiêng người. Lấy xe đạp có $m_\mathrm{b} = \qty{12}{kg}$, khối tâm cách đường tiếp xúc $h_\mathrm{b} = \qty{0.55}{m}$ dọc theo khung. Người lái có $m_\mathrm{r} = \qty{68}{kg}$, khối tâm cách đường tiếp xúc $h_\mathrm{r} = \qty{1.20}{m}$. Tất cả là giá trị mô hình (@fig:bik-exr-rider-lean). Xe nghiêng góc $\phi_\mathrm{b}$, còn đường nối đường tiếp xúc với khối tâm người lái nghiêng góc $\phi_\mathrm{r}$. (a) Chứng tỏ khối tâm chung nghiêng góc $\phi$ với
$$ \tan\phi = \frac{m_\mathrm{b}h_\mathrm{b}\sin\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\sin\phi_\mathrm{r}}{m_\mathrm{b}h_\mathrm{b}\cos\phi_\mathrm{b} + m_\mathrm{r}h_\mathrm{r}\cos\phi_\mathrm{r}} . $$
(b) Khúc rẽ cần $\phi = 17{,}5°$, như ở @ex:bik-lean-20. Người lái giữ thân ở $\phi_\mathrm{r} = 16°$. Tìm $\phi_\mathrm{b}$. (c) Khi người lái đổi góc nghiêng của thân $1°$, góc nghiêng của xe đổi khoảng bao nhiêu độ?
:::

::: figure fig:bik-exr-rider-lean {fig=b1-05-exr-rider-lean width=0.55}
Xe đạp và người lái trong khúc rẽ sang trái, nhìn từ phía sau. Xe nghiêng góc $\phi_\mathrm{b}$, khối tâm của xe cách đường tiếp xúc $h_\mathrm{b}$. Đường tới khối tâm người lái nghiêng góc $\phi_\mathrm{r}$, dài $h_\mathrm{r}$.
:::

::: exercise exr:bik-wide-tyre (Góc nghiêng với lốp to) {level=3 kind=derivation}
Lốp có tiết diện tròn bán kính $\rho$ (@fig:bik-exr-tyre). Khi xe đứng thẳng, khối tâm ở độ cao $h$, nằm trong mặt phẳng bánh xe. Khi nghiêng, lốp lăn trên hông, và điểm tiếp xúc luôn nằm ngay dưới tâm tiết diện. (a) Chứng tỏ rằng khi bánh nghiêng góc $\phi_\mathrm{w}$, đường từ điểm tiếp xúc tới khối tâm nghiêng góc $\phi$ với $\sin(\phi_\mathrm{w} - \phi) = \rho\sin\phi/(h - \rho)$. (b) Với xe đạp có $h = \qty{1.1}{m}$ và $\rho = \qty{25}{mm}$, bánh xe phải nghiêng hơn $\phi = 17{,}5°$ bao nhiêu? (c) Xe máy có $h = \qty{0.60}{m}$ và $\rho = \qty{90}{mm}$, là các giá trị mô hình. Tìm góc nghiêng của bánh khi $\phi = 45°$.
:::

::: figure fig:bik-exr-tyre {fig=b1-05-exr-tyre width=0.55}
Bánh xe có lốp tròn, nhìn từ phía sau, nghiêng góc $\phi_\mathrm{w}$. Tiết diện lốp có bán kính $\rho$ và tâm C. Điểm tiếp xúc nằm ngay dưới C, tức là lệch vào phía trong mặt phẳng bánh xe. Đường từ điểm tiếp xúc tới khối tâm nghiêng góc $\phi$.
:::

## Hình học của bộ lái

::: exercise exr:bik-trail-mtb (Khoảng vết của xe đạp địa hình) {level=1 kind=computation}
Xe đạp địa hình có góc cổ lái $66°$, độ lệch phuộc $\qty{44}{mm}$, bánh trước kể cả lốp có bán kính $\qty{0.37}{m}$. (a) Tìm khoảng vết pháp tuyến và khoảng vết. (b) So sánh với xe đạp đường trường ở @ex:bik-trail. Với cùng tải trên bánh trước, xe nào tự lái vào chiều nghiêng với mômen lực lớn hơn?
:::

::: exercise exr:bik-trolley (Bánh xe đẩy siêu thị) {level=1 kind=context}
Bánh trước của xe đẩy siêu thị quay tự do quanh chốt xoay thẳng đứng, và trục bánh nằm sau chốt vài xentimét. (a) Dùng khái niệm khoảng vết để giải thích vì sao khi bạn đẩy xe, mỗi bánh tự quay để lăn phía sau chốt. (b) Bạn dừng lại rồi kéo xe lùi. Các bánh làm gì, và vì sao? (c) Vì sao bánh sau của xe đẩy được gắn cố định?
:::

::: exercise exr:bik-trail-rate (Khoảng vết đổi nhanh đến đâu) {level=2 kind=derivation}
(a) Từ @eq:bik-trail, chứng tỏ rằng
$$ \frac{\mathrm{d}c}{\mathrm{d}\theta} = -\frac{r - d\cos\theta}{\sin^2\theta} , \qquad \frac{\mathrm{d}c}{\mathrm{d}d} = -\frac{1}{\sin\theta} . $$
(b) Với xe đạp đường trường ở @ex:bik-trail, tìm độ thay đổi của khoảng vết ứng với mỗi độ góc cổ lái. Tìm cả độ thay đổi ứng với mỗi milimét độ lệch. (c) Kiểm tra nhận định ở @sec:bik-steering-geometry rằng một độ góc cổ lái có tác dụng xấp xỉ $\qty{6}{mm}$ độ lệch.
:::

::: exercise exr:bik-bent-fork (Phuộc bị cong) {level=2 kind=computation}
Xe đạp đường trường ở @ex:bik-trail đâm vào tường. Phuộc bị cong về phía sau, và độ lệch giảm từ $\qty{45}{mm}$ xuống $\qty{30}{mm}$ (@fig:bik-exr-fork). Coi góc cổ lái và bánh xe không đổi. (a) Tìm khoảng vết pháp tuyến và khoảng vết mới. (b) Tìm mômen lái theo @eq:bik-steer-torque ở góc nghiêng $5°$, với $F_\mathrm{N,F} = \qty{314}{N}$, rồi so với phuộc thẳng. (c) Người lái cảm thấy khác gì?
:::

::: figure fig:bik-exr-fork {fig=b1-05-exr-fork width=0.85}
Đầu trước xe đạp đường trường nhìn từ bên cạnh, mũi xe quay sang phải. (a) Phuộc thẳng giữ trục bánh cách trục lái một độ lệch $\qty{45}{mm}$. (b) Sau va chạm, phuộc cong chỉ giữ trục bánh cách $\qty{30}{mm}$. Điểm tiếp xúc giờ lùi xa hơn về phía sau chỗ trục lái gặp mặt đất. Hình không theo tỉ lệ: góc cổ lái vẽ nhỏ hơn, còn độ lệch vẽ lớn hơn.
:::

## Tự ổn định

::: exercise exr:bik-weave-6 (Dao động lắc ở 6 m/s) {level=1 kind=computation}
Ở $\qty{6.0}{m/s}$, dao động lắc của xe đạp chuẩn có các giá trị riêng $-1{,}526 \pm 5{,}877i$ tính bằng $\unit{s^{-1}}$ [@meijaard2007]. (a) Tìm thời gian của một lần lắc và quãng đường xe lăn được trong thời gian đó. (b) Sau bao lâu biên độ lắc giảm còn một phần mười? (c) Ở $\qty{7.0}{m/s}$, giá trị riêng lật nghiêng là $\qty{0.103}{s^{-1}}$. Sau bao lâu một góc nghiêng nhỏ tăng gấp đôi? So với xe đạp đứng yên có $h = \qty{1.1}{m}$, mà góc nghiêng tăng gấp đôi sau $T_\mathrm{f}\operatorname{arcosh} 2$ (@eq:bik-fall-time).
:::

::: exercise exr:bik-still-eigen (Xe đạp chuẩn khi đứng yên) {level=2 kind=derivation}
Khi đứng yên, xe đạp chuẩn có giá trị riêng $\qty{3.13}{s^{-1}}$ với chuyển động chủ yếu là nghiêng. (a) Thay $\phi = \phi_0 e^{\lambda t}$ vào phương trình của cú đổ, @eq:bik-fall, và chứng tỏ $\lambda = \pm 1/T_\mathrm{f} = \pm\sqrt{\const{g}/h}$. (b) Với $h$ bằng bao nhiêu thì $\lambda = \qty{3.13}{s^{-1}}$? (c) Các khối lượng trong bảng ở @sec:bik-self-stability đặt khối tâm của cả xe ở độ cao $\qty{0.861}{m}$. Tìm $\sqrt{\const{g}/h}$ với độ cao này. Nêu hai lí do khiến giá trị riêng của xe đạp chuẩn nhỏ hơn.
:::

::: exercise exr:bik-gyro-child (Con quay hồi chuyển của bánh xe nhỏ) {level=2 kind=estimation}
Xe đạp trẻ em có bánh trước bán kính $\qty{0.20}{m}$ và khối lượng $\qty{0.8}{kg}$, phần lớn dồn gần vành. Em bé đi ở $\qty{3}{m/s}$. Tất cả đều là giá trị mô hình. (a) Ước tính mômen quán tính của bánh xe quanh trục và mômen động lượng riêng của nó. (b) Tìm mômen $L\dot\phi$ xoay bánh xe vào chiều nghiêng khi tốc độ nghiêng là $\qty{0.2}{rad/s}$. So với $\qty{0.8}{N m}$ của xe đạp chuẩn ở $\qty{5}{m/s}$ trong @sec:bik-self-stability. (c) Trẻ em vẫn học đi được những chiếc xe như vậy. Điều đó cho biết gì về vai trò của con quay hồi chuyển?
:::

## Công suất và phanh

::: exercise exr:bik-tuck (Đạp xe khom người) {level=1 kind=computation}
Người đi xe mô hình ở @sec:bik-power-and-braking đạp với $\qty{200}{W}$ trên đường bằng, không có gió. Khi khom người, $C_\mathrm{D}A$ giảm từ $\qty{0.40}{m^2}$ xuống $\qty{0.30}{m^2}$, một giá trị mô hình. (a) Kiểm tra rằng ở tư thế ngồi thẳng, $\qty{31.8}{km/h}$ cần $\qty{200}{W}$. (b) Tìm tốc độ khi khom người bằng cách thử các tốc độ trong @eq:bik-power. (c) Khom người làm tốc độ tăng bao nhiêu phần trăm?
:::

::: exercise exr:bik-hill (Leo dốc) {level=1 kind=computation}
Người đi xe mô hình leo một con dốc cao thêm $\qty{4}{m}$ sau mỗi $\qty{100}{m}$ dọc đường, ở $\qty{15}{km/h}$, không có gió. (a) Tìm phần trọng lực hướng xuống dốc. (b) Tìm công suất, với lực cản lăn và lực cản không khí ở @sec:bik-power-and-braking. Lấy lực cản lăn như trên đường bằng. (c) Bao nhiêu phần công suất dùng để nâng người và xe lên?
:::

::: exercise exr:bik-headwind (Đi và về trong gió) {level=2 kind=computation}
Lực cản ở @eq:drag-quadratic phụ thuộc vào tốc độ của người đi xe so với không khí. Người đi xe mô hình đạp ở $\qty{25}{km/h}$ trên đường bằng, lượt đi ngược gió $\qty{15}{km/h}$ và lượt về xuôi gió. (a) Tìm công suất ở lượt đi và lượt về. (b) Hai lượt mất cùng thời gian. Tìm công suất trung bình và so với $\qty{107.6}{W}$ của @ex:bik-power-25 khi không có gió. (c) Vì sao gió lấy đi ở lượt đi nhiều hơn phần nó trả lại ở lượt về?
:::

::: exercise exr:bik-rear-brake (Phanh sau) {level=2 kind=derivation}
Xe đạp mô hình ở @ex:bik-brake-limit chỉ phanh bằng phanh sau, trên đường có $\mu_s = 0{,}8$. (a) Lực ma sát lên lốp sau lớn nhất bằng $\mu_s F_\mathrm{N,R}$. Dùng @eq:bik-rear-load để chứng tỏ gia tốc hãm lớn nhất là
$$ a = \frac{\mu_s\const{g}b}{w + \mu_s h} . $$
(b) Tìm $a$ và so với $a_\mathrm{max}$ của phanh trước. (c) Người đi xe phanh gấp bằng phanh sau. Vì sao xe hãm càng mạnh thì bánh sau càng dễ trượt?
:::

## Bài thực hành

::: exercise exr:bik-lab-weave (Tốc độ lắc từ bài thực hành) {level=2 kind=data}
Dùng bản ghi mẫu ở @lab:bik-riderless. (a) Dao động lắc lớn dần với $\sigma = \qty{0.673}{s^{-1}}$ ở $\qty{3.79}{m/s}$ và tắt dần với $\sigma = \qty{-0.641}{s^{-1}}$ ở $\qty{4.86}{m/s}$. Kẻ đường thẳng qua hai điểm này và tìm tốc độ tại đó $\sigma = 0$. So với $v_\mathrm{w} = \qty{4.29}{m/s}$. (b) Làm lại với các tốc độ lúc thả, $\qty{4.0}{m/s}$ và $\qty{5.0}{m/s}$. Vì sao ước tính này kém hơn? (c) Lượt đẩy ở $\qty{5.0}{m/s}$ chậm dần với $\qty{0.10}{m/s^2}$. Xe lăn bao xa trước khi tốc độ giảm tới $v_\mathrm{w}$? Kết quả có khớp với bản ghi không?
:::
