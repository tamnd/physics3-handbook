---
title: Bài tập
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/exercises.md
source_hash: "38f89bc0"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Lấy $\const{g}$ làm gia tốc rơi tự do trừ khi bài cho các giá trị khác, và bỏ qua không khí trừ khi bài nói khác. Một giá trị được ghi là giá trị mô hình là một số tròn cho một mô hình, không phải một phép đo.

## Đo lần nảy

::: exercise exr:bnc-energy-kept (Bao nhiêu lần nảy?) {level=1 kind=computation}
Bốn quả bóng nảy trên một sàn cứng khi không có không khí: một quả bóng bàn với $e = 0{,}94$, một quả bóng quần vợt với $e = 0{,}745$, một quả bóng rổ với $e = 0{,}767$ và một quả bóng quần lạnh với $e = 0{,}35$. Coi $e$ là như nhau ở mọi lần nảy. (a) Mỗi quả bóng giữ lại bao nhiêu phần động năng của nó sau một lần nảy? (b) @fig:bnc-exr-energy-kept cho độ cao sau mỗi lần nảy dưới dạng một phần của độ cao thả. Sau bao nhiêu lần nảy thì mỗi quả bóng lần đầu tiên nảy lên thấp hơn $1$ phần trăm độ cao thả? (c) Vì sao hình dùng một trục logarit cho độ cao?
:::

::: figure fig:bnc-exr-energy-kept {fig=b1-03-exr-energy-kept width=0.75}
Độ cao $h_n$ sau lần nảy $n$ dưới dạng một phần của độ cao thả $h_0$, trên một trục logarit, cho bốn quả bóng có $e$ không đổi và khi không có không khí. Đường nét đứt là $1$ phần trăm của độ cao thả.
:::

::: exercise exr:bnc-height-unc (Quả bóng có đạt không?) {level=1 kind=computation}
Một quả bóng quần ở $\qty{23}{°C}$ được thả từ $h_0 = (254{,}0 \pm 0{,}5)\ \mathrm{cm}$, và một video cho đỉnh của lần nảy ở $h_1 = (31 \pm 1)\ \mathrm{cm}$. Quy định đòi hỏi quả bóng nảy lên ít nhất $12$ phần trăm độ cao thả. (a) Tìm $e$ và độ bất định của nó bằng @eq:bnc-e-heights-unc. (b) $e$ cao hơn giá trị $e$ thấp nhất mà quy định cho phép bao nhiêu độ bất định chuẩn? Phép thử có cho biết quả bóng đạt hay không không? (c) Quy định so sánh $h_1$ với $0{,}12\,h_0$. Độ bất định của $h_1$ phải nhỏ tới mức nào để hiệu số bằng hai lần độ bất định chuẩn của nó?
:::

::: exercise exr:bnc-squash-model (Lò xo và bộ giảm chấn của một quả bóng quần) {level=1 kind=computation}
Trong mô hình lò xo và bộ giảm chấn, một quả bóng quần $\qty{24}{g}$ có thời gian tiếp xúc $\qty{3.0}{ms}$, một giá trị mô hình, ở mọi nhiệt độ. Khi lạnh, nó có $e = 0{,}35$; khi ấm, nó có $e = 0{,}55$. (a) Với mỗi quả bóng, tìm $\omega_\mathrm{d}$, $\gamma$ và $\omega_0$ bằng @eq:bnc-contact-time và @eq:bnc-damper-e. (b) Tìm độ cứng $k$ và hằng số giảm chấn $b$ của mỗi quả bóng. (c) Việc làm ấm thay đổi hằng số nào trong hai hằng số nhiều hơn? So sánh với nguyên nhân của sự thay đổi trong @sec:bnc-where-energy-goes.
:::

## Năng lượng đi đâu

::: exercise exr:bnc-hertz-scaling (Nhanh hơn và ngắn hơn) {level=1 kind=computation}
Một viên bi thép thả từ $\qty{0.10}{m}$ xuống một khối thép tiếp xúc với khối trong $\qty{50}{µs}$. Coi sự tiếp xúc tuân theo định luật Hertz, @eq:bnc-hertz, không có mất mát. (a) Tìm thời gian tiếp xúc khi thả từ $\qty{1.0}{m}$. (b) Độ nén lớn nhất $x_\mathrm{m}$ tăng lên bao nhiêu lần? (c) Lực đỉnh $K x_\mathrm{m}^{3/2}$ tăng lên bao nhiêu lần? So sánh với số lần tăng của tốc độ.
:::

::: exercise exr:bnc-loop-work (Vòng trễ của một quả bóng mô hình) {level=2 kind=computation}
Trong một mô hình của một quả bóng quần vợt $\qty{57.7}{g}$, lực của sàn lên quả bóng trong khi nó bị nén là $F = \qty{250}{N} \times (x/\qty{8}{mm})^{3/2}$, tới độ nén lớn nhất $x_\mathrm{m} = \qty{8}{mm}$. Trong khi quả bóng bật trở lại, lực là $F = \qty{250}{N} \times (x/\qty{8}{mm})^{3}$, như trong @fig:bnc-exr-loop. (a) Tìm công thực hiện lên quả bóng trong lúc nén và công mà quả bóng nhận lại. (b) Tìm năng lượng bị mất, và $e$ từ @eq:bnc-loop-area. (c) Quả bóng chạm sàn với tốc độ bao nhiêu? (d) Lực của vòng trễ giảm về không ở đâu, và mô hình giả định điều gì ở đó?
:::

::: figure fig:bnc-exr-loop {fig=b1-03-exr-loop width=0.7}
Lực của sàn lên một quả bóng quần vợt mô hình theo độ nén của nó. Đường cong trên là lúc nén, $F \propto x^{3/2}$; đường cong dưới là lúc bật trở lại, $F \propto x^3$. Cả hai kết thúc ở $\qty{250}{N}$ tại $x = \qty{8}{mm}$. Diện tích tô màu giữa hai đường cong là năng lượng bị mất.
:::

::: exercise exr:bnc-squash-cooling (Một quả bóng quần trong một loạt đánh) {level=2 kind=computation}
Một quả bóng quần $\qty{24}{g}$ ở $\qty{23}{°C}$ được đánh 30 lần một phút với tốc độ $\qty{30}{m/s}$, với $e = 0{,}45$ ở mỗi cú đánh, như trong @ex:bnc-squash-warm. Coi toàn bộ năng lượng bị mất ở lại trong quả bóng, và quả bóng truyền nhiệt cho không khí với tốc độ $\beta\,(T - T_\mathrm{air})$ với $\beta = \qty{0.20}{W/K}$, một giá trị mô hình. Lấy nhiệt dung riêng của @ex:bnc-squash-warm. (a) Tìm công suất trung bình của các mất mát. (b) Tìm nhiệt độ mà tại đó quả bóng ngừng ấm lên. (c) Giải $mc\,\mathrm{d}T/\mathrm{d}t = P - \beta(T - T_\mathrm{air})$, và tìm thời gian để quả bóng ấm lên $\qty{15}{K}$. @fig:bnc-exr-cooling vẽ nghiệm này. (d) Mô hình giữ $e$ cố định. Sự thay đổi thật của $e$ theo nhiệt độ thay đổi đáp án như thế nào?
:::

::: figure fig:bnc-exr-cooling {fig=b1-03-exr-cooling width=0.75}
Độ tăng nhiệt độ của một quả bóng quần mô hình trong một loạt đánh theo thời gian. Quả bóng ấm dần tới một độ tăng ổn định, đường nét đứt. Các đường chấm chấm đánh dấu thời điểm độ tăng đạt $\qty{15}{K}$.
:::

::: exercise exr:bnc-tennis-drag (Không khí trong phép thử quần vợt) {level=2 kind=computation}
Làm lại phân tích của @ex:bnc-pingpong-test cho một quả bóng quần vợt. Lấy $m = \qty{57.7}{g}$, đường kính $\qty{6.7}{cm}$, $C_\mathrm{D} = 0{,}55$ và khối lượng riêng của không khí $\rho = \qty{1.2}{kg/m^3}$. (a) Tìm tốc độ giới hạn và tốc độ tại sàn khi thả từ $\qty{254}{cm}$, bằng @eq:bnc-fall-drag. So sánh với tốc độ khi không có không khí. (b) Tìm khoảng của $e$ mà dải độ nảy từ $134{,}62$ tới $\qty{147.32}{cm}$ cho phép khi có lực cản. (c) Làm tương tự cho một quả bóng rổ $\qty{600}{g}$ có đường kính $\qty{23.9}{cm}$ với $C_\mathrm{D} = 0{,}5$, thả từ $\qty{1800}{mm}$ với một dải từ $1035$ tới $\qty{1085}{mm}$. Với quả bóng nào không khí làm thay đổi $e$ nhiều hơn?
:::

::: exercise exr:bnc-model-peak (Lực đỉnh của mô hình) {level=3 kind=derivation}
Trong mô hình lò xo và bộ giảm chấn của @eq:bnc-spring-damper, sàn đẩy lên quả bóng với $F = kx + b\dot x$. (a) Dùng nghiệm $x(t)$ của @sec:bnc-where-energy-goes để chứng tỏ rằng
$$ F(t) = m v\,\mathrm{e}^{-\gamma t/2}\left[\frac{\omega_0^2 - \gamma^2/2}{\omega_\mathrm{d}}\,\sin(\omega_\mathrm{d} t) + \gamma\cos(\omega_\mathrm{d} t)\right] . $$
(b) Tìm thời điểm của lực đỉnh và lực đỉnh cho quả bóng quần vợt của @ex:bnc-tennis-contact. (c) Chứng tỏ rằng $F$ giảm về không trước $t_\mathrm{c}$, và tìm thời điểm đó. Một quả bóng thật làm gì ở thời điểm này?
:::

::: exercise exr:bnc-lab-warm (Quả bóng ấm của bài thực hành) {level=2 kind=data}
Dùng các thời điểm của tiếng cạch của quả bóng ấm trong bản ghi mô phỏng của @lab:bnc-squash-sound, với sai số $\qty{1}{ms}$ ở mỗi tiếng cạch. (a) Tìm các khoảng thời gian $\tau_n$, và $e_n$, $v_n$ và $\sigma_{e_n}$ với $n = 1$ tới $5$ bằng @eq:e-from-intervals và @eq:e-uncertainty. (b) $e_n$ có thay đổi theo tốc độ trong phạm vi sai số của nó không? (c) Tìm giá trị trung bình $(\tau_6/\tau_1)^{1/5}$ và độ bất định của nó. Vì sao giá trị trung bình này an toàn hơn trung bình của năm giá trị $e_n$? (d) So sánh giá trị trung bình với $e_0$ của lần nảy đầu tiên. Hiệu số cho bạn biết gì về $e$ ở các tốc độ cao hơn?
:::

## Xoáy và góc

::: exercise exr:bnc-pingpong-table (Một quả bóng bàn trên mặt bàn) {level=2 kind=computation}
Một quả bóng bàn không xoáy chạm mặt bàn với $v_x = \qty{6.0}{m/s}$ dọc theo mặt bàn và $v_y = \qty{3.0}{m/s}$ hướng xuống. Lấy $e = 0{,}9$, $\mu = 0{,}25$ và coi quả bóng là một vỏ cầu mỏng, với $I = \frac23 m R^2$. (a) Làm lại phép suy ra @eq:bnc-roll-condition cho một quả bóng có $I = \kappa m R^2$, và chứng tỏ rằng quả bóng lăn ở cuối lần tiếp xúc nếu $|u| \le \mu(1 + e)v_y(1 + \kappa)/\kappa$. (b) Quả bóng này lăn hay trượt? (c) Tìm $v_x'$, $a' = R\omega'$ và $v_y'$ sau lần nảy. (d) Tìm góc của đường đi so với mặt bàn trước và sau lần nảy, như trong @fig:bnc-exr-table.
:::

::: figure fig:bnc-exr-table {fig=b1-03-exr-table width=0.75}
Một quả bóng bàn không xoáy nảy trên một mặt bàn. Nó tới với góc $\theta_\mathrm{in}$ so với mặt bàn và rời đi với góc $\theta_\mathrm{out}$, với xoáy lên do ma sát. Các mũi tên cho vận tốc trước và sau lần nảy.
:::

## Gậy và vợt

::: exercise exr:bnc-racket-cop (Tâm va chạm của một cây vợt) {level=1 kind=computation}
Một cây vợt mô hình có khối lượng $\qty{0.34}{kg}$ và khối tâm của nó cách đáy cán $\qty{0.33}{m}$. Mômen quán tính của nó quanh một trục cách đáy cán $\qty{0.10}{m}$, vuông góc với khung, là $\qty{0.032}{kg m^2}$. (a) Một người chơi cầm nó ở $\qty{0.10}{m}$ từ đáy cán. Tâm va chạm ở đâu, đo từ đáy cán? (b) Tìm $I_\mathrm{cm}$, và tâm va chạm khi tay ở $\qty{0.05}{m}$ từ đáy cán. Một bàn tay cầm thấp hơn trên cán làm tâm va chạm dịch về phía đầu vợt hay về phía bàn tay?
:::

::: exercise exr:bnc-bat-percussion (Một cây gậy có đầu nặng) {level=2 kind=computation}
Mô hình hóa một cây gậy gỗ dài $\qty{0.84}{m}$ như một thanh đồng chất $\qty{0.60}{kg}$ và một khối lượng điểm $\qty{0.30}{kg}$ ở $\qty{0.70}{m}$ từ núm cán, tức đầu mút của tay cầm, như trong @fig:bnc-exr-bat. Một người chơi cầm nó ở $\qty{0.15}{m}$ từ núm cán. (a) Tìm khối tâm và mômen quán tính quanh bàn tay. (b) Tìm tâm va chạm bằng @eq:bnc-percussion. Nó cách đầu thân gậy bao xa? (c) So sánh nó với nút mà Cross đã tìm thấy trong @sec:bnc-bats-and-rackets.
:::

::: figure fig:bnc-exr-bat {fig=b1-03-exr-bat width=0.8}
Một cây gậy mô hình: một thanh đồng chất với một khối lượng điểm ở thân gậy. Bàn tay ở gần núm cán. Các dấu cho khối tâm và tâm va chạm ứng với bàn tay này.
:::

::: exercise exr:bnc-best-point (Điểm tốt nhất của một cây gậy đang vung) {level=3 kind=computation}
Một cây gậy đồng chất dài $L = \qty{0.84}{m}$ và có khối lượng $M = \qty{0.885}{kg}$ quay quanh núm cán của nó với $\Omega = \qty{50}{rad/s}$ ở thời điểm đánh, nên một điểm ở khoảng cách $z$ từ núm cán chuyển động với tốc độ $\Omega z$. Một quả bóng $\qty{0.145}{kg}$ gặp nó trực diện với tốc độ $\qty{40}{m/s}$, với $e = 0{,}5$ cho quả bóng và cây gậy. Coi cây gậy là tự do trong lúc đánh, như trong @sec:bnc-bats-and-rackets. (a) Dùng @eq:bnc-effective-mass để chứng tỏ rằng quả bóng rời đi với tốc độ
$$ v_\mathrm{out} = \frac{(e - r)\,v_\mathrm{b} + (1 + e)\,\Omega z}{1 + r} , \qquad r = \frac{m_\mathrm{ball}}{m_\mathrm{eff}(z)} . $$
(b) Tìm $v_\mathrm{out}$ tại khối tâm, tại $z = 2L/3$ và tại đầu mút. (c) Tìm điểm cho quả bóng nhanh nhất, như trong @fig:bnc-exr-best-point. (d) Điểm tốt nhất của một cây gậy đứng yên ở đâu?
:::

::: figure fig:bnc-exr-best-point {fig=b1-03-exr-best-point width=0.75}
Tốc độ của quả bóng sau cú đánh theo điểm va chạm trên một cây gậy mô hình đang vung, đo từ núm cán. Các dấu cho khối tâm, điểm $2L/3$ và điểm cho quả bóng nhanh nhất.
:::

## Các quả bóng chồng lên nhau

::: exercise exr:bnc-stack-unequal (Một quả bóng quần vợt trên một quả bóng rổ) {level=2 kind=computation}
Một quả bóng quần vợt $\qty{57.7}{g}$ nằm trên một quả bóng rổ $\qty{600}{g}$, và cả hai rơi từ $\qty{1.00}{m}$. Quả bóng rổ nảy trên sàn với $e_1 = 0{,}77$, và hai quả bóng va chạm với $e_2 = 0{,}70$. (a) Chứng tỏ rằng quả bóng quần vợt rời đi với tốc độ
$$ v_\mathrm{top} = \frac{e_1 - r + e_2(1 + e_1)}{1 + r}\,v . $$
(b) Tìm độ cao mà quả bóng quần vợt nảy lên khi không có không khí. (c) Tìm độ cao khi có lực cản với tốc độ giới hạn $\qty{22}{m/s}$, bằng @eq:bnc-rise-drag. (d) So sánh với hai quả bóng đàn hồi.
:::

::: exercise exr:bnc-three-ball-e (Một chồng bóng có mất mát) {level=3 kind=derivation}
Một chồng $n$ quả bóng rơi với tốc độ $v$ xuống một sàn cứng. Mỗi quả bóng nhẹ hơn nhiều so với quả bóng bên dưới nó, và mọi va chạm có cùng $e$. (a) Chứng tỏ rằng quả bóng trên cùng rời đi với tốc độ $u_n = \left[(1 + e)^n - 1\right] v$. (b) Kiểm tra kết quả với $n = 2$ so với @eq:bnc-stack khi $r = 0$, và với $e = 1$ so với @sec:bnc-stacked-balls. (c) Với $e = 0{,}8$, cần bao nhiêu quả bóng để quả bóng trên cùng có tốc độ ít nhất mười lần tốc độ $v$? (d) Vì sao một chồng thật gồm nhiều quả bóng không đạt tới tốc độ này?
:::
