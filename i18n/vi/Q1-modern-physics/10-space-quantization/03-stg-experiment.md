---
title: Thí nghiệm Stern-Gerlach
source: content/Q1-modern-physics/10-space-quantization/03-stg-experiment.md
source_hash: "ffa26183"
translator: agent
reviewed_by: ""
---

Năm 1921, nhiều nhà vật lí không tin rằng các quỹ đạo của Bohr chỉ có một số hướng nhất định. Quy tắc ấy dùng được trong lí thuyết về hiệu ứng Zeeman, nhưng chưa ai nhìn thấy một hướng bị lượng tử hoá. Otto Stern tìm ra cách để nhìn [@stern1921]: cho một chùm nguyên tử bạc đi qua một gradient từ trường và xem các nguyên tử rơi vào đâu. Mục này phát biểu quy tắc mà ông kiểm tra, và dựng lại thí nghiệm của ông với Walther Gerlach từ các số liệu của nó. Sau đó mục này so sánh vết với magneton Bohr.

## Những hướng bị lượng tử hoá

Lí thuyết của Bohr và Sommerfeld cố định độ lớn mômen động lượng của một quỹ đạo, $|\mathbf{L}| = n\hbar$. Trong từ trường, nó còn cố định thành phần của $\mathbf{L}$ dọc theo từ trường. Chỉ những hướng có $L_z$ là bội số nguyên của $\hbar$ mới được phép. Cơ học lượng tử giữ quy tắc thứ hai và sửa quy tắc thứ nhất. Ở trạng thái có số lượng tử quỹ đạo $l = 0, 1, 2, \ldots$, mômen động lượng có độ lớn $\sqrt{l(l+1)}\,\hbar$. Thành phần của nó dọc theo một trục chọn tuỳ ý nhận $2l + 1$ giá trị
$$
L_z = m_l\hbar, \qquad m_l = -l, -l+1, \ldots, l.
$$ {#eq:stg-lz}
Ở đây $m_l$ là **số lượng tử từ**. Khi đó vectơ $\mathbf{L}$ chỉ có thể nằm trên một số mặt nón quanh trục, @fig:stg-vector-model. Nó không bao giờ nằm dọc theo trục, vì $|m_l| \le l < \sqrt{l(l+1)}$. Theo @eq:stg-orbital-moment, thành phần của mômen từ quỹ đạo dọc theo từ trường là
$$
\mu_z = -m_l\,\mu_\mathrm{B}.
$$ {#eq:stg-muz-orbit}
Việc một thành phần của mômen động lượng, và do đó của mômen từ, chỉ nhận các giá trị rời rạc được gọi là **lượng tử hoá không gian**. Khi đó trong một gradient, lực $\mu_zG$ chỉ nhận $2l+1$ giá trị, và chùm tách thành $2l+1$ chùm riêng biệt.

::: figure fig:stg-vector-model {fig=q1-10-vector-model width=1}
Mô hình vectơ của sự lượng tử hoá không gian. (a) Với $l = 1$, mômen động lượng có độ lớn $\sqrt{2}\,\hbar$ và ba thành phần được phép dọc theo $z$, @eq:stg-lz. (b) Với $l = 2$, nó có độ lớn $\sqrt{6}\,\hbar$ và năm thành phần. Mỗi vectơ có thể nằm ở bất kỳ đâu trên mặt nón của nó, nhưng không bao giờ nằm dọc theo trục.
:::

::: law law:stg-space-quantization (Lượng tử hoá không gian) {evidence=xp:stg-1922 lean="none: an empirical law tested by measurement; quantum mechanics derives it later in Q1"}
Thành phần mômen từ của một nguyên tử dọc theo từ trường chỉ nhận một vài giá trị rời rạc. Với mômen từ quỹ đạo có số lượng tử $l$, đó là $2l+1$ giá trị của @eq:stg-muz-orbit.
:::

Trước năm 1922, lí thuyết không cho một dự đoán rõ ràng nào về nguyên tử bạc. Bohr chờ đợi hai chùm, vì ông cho rằng cách đặt $m = 0$ không thể xảy ra. Sommerfeld có lẽ chờ đợi ba chùm [@schmidtbocking2016]. Vật lí cổ điển chờ đợi một dải rộng, @fig:stg-classical-band. Ba câu trả lời khác nhau xa đến mức một thí nghiệm thô cũng phân định được.

## Thiết bị

**Thí nghiệm Stern-Gerlach** cho một chùm nguyên tử đi qua một gradient từ trường và ghi lại nơi chúng rơi xuống. Trong phiên bản đầu tiên, các nguyên tử thoát ra từ một lò nung bằng điện ở $\qty{1323}{K}$ qua một lỗ $\qty{1}{mm^2}$ [@gerlach1922; @gerlach1924; @bauer2023]. Sau $\qty{2.5}{cm}$, chúng đi qua một lỗ chắn $\qty{0.003}{mm^2}$, rồi sau $\qty{3.3}{cm}$ nữa, qua một khe dài $\qty{0.8}{mm}$ và rộng từ 0,03 đến $\qty{0.04}{mm}$, @fig:stg-apparatus. Khe tạo ra một dải nguyên tử dẹt. Dải này bay $\qty{3.5}{cm}$ dọc theo lưỡi dao của nam châm và rơi lên một tấm kính đặt ngay sau nam châm [@mostafaeipour2024]. Các bơm giữ áp suất gần $10^{-5}$ milimét thuỷ ngân, nên nguyên tử không gặp khí nào trên đường đi. Lớp bạc mỏng đến mức không nhìn thấy, và phải được hiện lên thì mới thấy.

::: figure fig:stg-apparatus {fig=q1-10-apparatus width=1}
Thiết bị của Gerlach và Stern, theo các số liệu năm 1922 [@gerlach1922]. (a) Hình nhìn từ bên cạnh, đúng tỉ lệ dọc theo chùm nhưng được kéo giãn theo phương ngang chùm. Lỗ của lò, lỗ chắn và khe tạo ra một dải nguyên tử bạc dẹt. (b) Mặt cắt ở lối vào nam châm, đúng tỉ lệ. Khe nằm thấp hơn lưỡi dao $\qty{0.22}{mm}$, khoảng cách mà một mô phỏng gần đây tìm được [@mostafaeipour2024].
:::

::: experiment xp:stg-1922 (Các vết tháng Hai năm 1922)
Bộ dữ liệu `gerlach-stern1922` chứa các số liệu của bài báo đầu tiên [@gerlach1922; @bauer2023]. Không có từ trường, sau $\qty{4.5}{h}$, tấm kính cho thấy một đường thẳng dài $\qty{1.1}{mm}$ và rộng từ 0,06 đến $\qty{0.10}{mm}$. Có từ trường, sau $\qty{8}{h}$, vết có cùng chiều dài nhưng tách thành hai dải, @fig:stg-trace. Ở giữa vết, khe hở giữa hai dải là $a = \qty{0.11}{mm}$, và đường giữa của hai dải cách nhau $b = \qty{0.20}{mm}$. Không có nguyên tử nào rơi vào giữa hai dải. Dải bị kéo về phía lưỡi dao lệch xa hơn một chút và có một chỗ phình gần giữa. Bài báo thứ hai đo gradient gần lưỡi dao ở bốn khoảng cách [@gerlach1922b]. Đọc từ một hình vẽ lại [@mostafaeipour2024], gradient giảm từ $\qty{2.35}{T/mm}$ ở $\qty{0.150}{mm}$ xuống $\qty{1.12}{T/mm}$ ở $\qty{0.400}{mm}$, @fig:stg-pole-pieces (b).
:::

::: figure fig:stg-trace {fig=q1-10-trace width=1}
Hai vết tháng Hai năm 1922, vẽ đúng tỉ lệ theo các số liệu của bài báo [@gerlach1922]. (a) Không có từ trường, khe cho một đường mảnh. (b) Có từ trường, đường ấy tách thành hai dải, gặp nhau ở hai đầu vết.
:::

Vậy $\mu_z$ có hai giá trị và không có gì ở giữa. Vết còn có hình một đôi môi, và hình học của nam châm giải thích điều đó. Khe nằm ngang và lưỡi dao nằm phía trên điểm giữa của khe. Vì thế các nguyên tử ở hai đầu khe bay xa lưỡi dao hơn. Ở đó gradient yếu hơn và hai dải gặp nhau. Nguyên tử bị kéo lên phía lưỡi dao đi vào vùng gradient mạnh hơn, điều này giải thích vì sao dải trên cong ra xa hơn.

## Độ lớn của độ tách

Khe hở phải lớn đến đâu? Nguyên tử tốc độ $v$ ở trong nam châm dài $D$ một thời gian $D/v$. Lực $\mu_zG$ làm nó lệch sang bên một đoạn $\tfrac12(\mu_zG/m_\mathrm{Ag})(D/v)^2 = \mu_zGD^2/(4K)$, với động năng $K = \tfrac12 m_\mathrm{Ag}v^2$. Hai chùm có $\mu_z = \pm\mu$ cuối cùng cách nhau
$$
\Delta = \frac{\mu G D^2}{2K}.
$$ {#eq:stg-splitting}
Quy tắc này đúng khi nguyên tử ở trong vùng có gradient gần như không đổi, và khi tấm kính nằm ở cuối nam châm. Gradient thay đổi theo phương ngang chùm, nên quy tắc chỉ cho một ước lượng.

Động năng cần được chọn cẩn thận. Trong lò, động năng trung bình là $\tfrac32k_\mathrm{B}T$. Nhưng nguyên tử nhanh tới lỗ thường hơn nguyên tử chậm, tỉ lệ với tốc độ của chúng. Vì vậy chùm chứa nhiều nguyên tử nhanh hơn lò. Nếu nguyên tử thoát qua một lỗ nhỏ mà không va chạm trên đường ra, động năng trung bình trong chùm là $2k_\mathrm{B}T$. @fig:stg-speed (a) cho thấy độ tách phụ thuộc mạnh đến đâu vào tốc độ.

::: example ex:stg-splitting-1922 (Độ tách dự kiến năm 1922)
Lấy $\mu = \mu_\mathrm{B}$, gradient $G = \qty{1.81}{T/mm}$ đo ở cách lưỡi dao $\qty{0.201}{mm}$, $D = \qty{3.5}{cm}$ và $K = 2k_\mathrm{B}T$ ở $\qty{1323}{K}$. Tìm $\Delta$.

Động năng là $K = 2 \times \qty{1.381e-23}{J/K} \times \qty{1323}{K} = \qty{3.653e-20}{J}$. Khi đó @eq:stg-splitting cho
$$
\Delta = \frac{(\qty{9.274e-24}{J/T})(\qty{1810}{T/m})(\qty{0.035}{m})^2}{2 \times \qty{3.653e-20}{J}} = \qty{0.281}{mm}.
$$
Kết quả này gần với $b = \qty{0.20}{mm}$ trên tấm kính. Với một mô hình đơn giản như vậy, sự phù hợp là tốt, và @fig:stg-speed (b) cho thấy nó phụ thuộc vào khoảng cách từ chùm tới lưỡi dao.
:::

::: figure fig:stg-speed {fig=q1-10-speed width=1}
Độ tách ứng với mômen từ một magneton Bohr, @eq:stg-splitting. (a) Ở gradient $\qty{1.81}{T/mm}$, nguyên tử chậm tách nhiều hơn, theo $1/v^2$. Chấm đánh dấu động năng trung bình $2k_\mathrm{B}T$ của chùm. (b) Độ tách với $K = 2k_\mathrm{B}T$ ở bốn gradient năm 1922 [@gerlach1922b], theo khoảng cách tới lưỡi dao. Đường nét đứt là giá trị $b$ đo được.
:::

Các dải trên tấm kính không phải là những đường mảnh. Mỗi dải chứa nguyên tử đủ mọi tốc độ, và bị nhoè bởi bề rộng ảnh của khe. Trong chùm, số nguyên tử có động năng $K$ tăng theo $K e^{-K/(k_\mathrm{B}T)}$. Vì mỗi độ lệch tỉ lệ với $1/K$, phần dày nhất của mỗi dải chứa các nguyên tử có $K = 3k_\mathrm{B}T$, như bạn sẽ chứng minh ở @exr:stg-peak. Phần dày nhất ấy nằm ở hai phần ba độ lệch ứng với $2k_\mathrm{B}T$. Sự nhoè của ảnh khe đẩy hai đỉnh ra xa nhau thêm một chút. @fig:stg-bands gộp các điều này lại cho $\mu = \mu_\mathrm{B}$ ở cách lưỡi dao $\qty{0.201}{mm}$. Hai đỉnh cách nhau $\qty{0.209}{mm}$, lệch khỏi $b$ không quá 5 phần trăm. Một chùm cổ điển có cùng mômen từ sẽ cho một dải duy nhất, cao nhất ở giữa.

::: figure fig:stg-bands {fig=q1-10-bands width=0.9}
Vết cắt ngang qua giữa tấm kính trong một mô hình, với $\mu = \mu_\mathrm{B}$ và gradient $\qty{1.81}{T/mm}$ ở cách lưỡi dao $\qty{0.201}{mm}$. Các tốc độ trong chùm làm mỗi dải trải ra, và ảnh khe rộng $\qty{0.08}{mm}$ làm nó nhoè. Đường liền, ứng với hai giá trị của $\mu_z$, có hai đỉnh cách nhau $\qty{0.209}{mm}$. Đường nét đứt là dải cổ điển. Các vạch cho giá trị $b$ đo được.
:::

::: example ex:stg-moment-1922 (Mômen từ của bạc tìm từ vết)
Tìm mômen từ của nguyên tử bạc từ $b = \qty{0.20}{mm}$. Coi đỉnh của mỗi dải ứng với $K = 3k_\mathrm{B}T$, và chùm ở cách lưỡi dao $\qty{0.201}{mm}$.

Hai đỉnh cách nhau $\mu GD^2/(2 \times 3k_\mathrm{B}T)$. Cho khoảng cách này bằng $b$, ta được
$$
\mu = \frac{6k_\mathrm{B}T\,b}{GD^2} = \frac{6 \times \qty{1.381e-23}{J/K} \times \qty{1323}{K} \times \qty{2.0e-4}{m}}{(\qty{1810}{T/m})(\qty{0.035}{m})^2} = \qty{9.89e-24}{J/T},
$$
tức là $1{,}07\,\mu_\mathrm{B}$. Mô hình ở @fig:stg-bands, có thêm sự nhoè của khe, cho $0{,}95\,\mu_\mathrm{B}$. Đại lượng chưa biết lớn nhất là khoảng cách từ chùm tới lưỡi dao. Với các khoảng cách từ 0,15 đến $\qty{0.30}{mm}$, mô hình cho từ 0,73 đến $1{,}26\,\mu_\mathrm{B}$. Ở $\qty{0.22}{mm}$, khoảng cách mà một mô phỏng gần đây của thí nghiệm tìm được [@mostafaeipour2024], nó cho $1{,}00\,\mu_\mathrm{B}$.
:::

Vậy vết năm 1922 cho mômen từ cỡ một magneton Bohr, với độ bất định vài chục phần trăm. Trong bài báo thứ hai, Gerlach và Stern đo gradient ở chỗ chùm đi qua và tìm được một magneton Bohr, sai khác khoảng 10 phần trăm [@gerlach1922b; @toennies2011]. Họ coi kết quả là một cái nhìn trực tiếp vào sự lượng tử hoá không gian và vào magneton của Bohr. Tấm bưu thiếp của Gerlach chúc mừng Bohr. Dự đoán hai chùm của Bohr là đúng, nhưng như mục sau cho thấy, vì một lí do sai.

::: check chk:stg-experiment
1. Vì sao Stern cần một chùm trong chân không, chứ không phải chất khí trong một bình?
2. Lò chạy ở $\qty{1000}{K}$ thay vì $\qty{1323}{K}$. Độ tách ở @ex:stg-splitting-1922 thay đổi thế nào?
3. Vì sao hai dải gặp nhau ở hai đầu vết?
:::
