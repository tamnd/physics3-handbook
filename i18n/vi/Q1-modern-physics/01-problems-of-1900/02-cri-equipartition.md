---
title: Sự phân bố đều năng lượng và nhiệt dung
source: content/Q1-modern-physics/01-problems-of-1900/02-cri-equipartition.md
source_hash: "fda9b41d"
translator: agent
reviewed_by: ""
---

Làm nóng một mol heli thêm một kelvin trong một hộp kín cần $\qty{12.5}{J}$. Một mol nitơ cần $\qty{20.8}{J}$, và một mol đồng cần khoảng $\qty{24}{J}$. Vì sao lại là những con số này? Thuyết động học trả lời bằng một quy tắc tổng quát, sự phân bố đều năng lượng. Mục này phát biểu quy tắc đó cùng các điều kiện của nó, kiểm tra nó trên chất khí và chất rắn, và tìm chỗ nó thất bại.

Đại lượng mà ta so sánh là [nhiệt dung mol]{.idx key="nhiệt dung!mol"} đẳng tích,

$$
C_V = \frac{1}{n}\frac{\mathrm{d}U}{\mathrm{d}T},
$$ {#eq:cri-cv}

trong đó $U$ là nội năng của $n$ mol chất. Đơn vị của nó là $\mathrm{J/(mol\,K)}$. Với chất khí ta thường đo $C_p$, nhiệt dung đẳng áp. Với khí lí tưởng $C_p = C_V + R$, trong đó $R = \const{R}$ là hằng số khí mol. Với chất rắn, hai đại lượng này chỉ khác nhau vài phần trăm ở nhiệt độ phòng.

## Thừa số Boltzmann

Muốn biết năng lượng được chia ra sao, ta cần một quy tắc của vật lí thống kê. Xét một hệ ở cân bằng nhiệt tại nhiệt độ $T$. Khi đó xác suất của một trạng thái có năng lượng $E$ tỉ lệ với [thừa số Boltzmann]{.idx}

$$
P \propto e^{-E/k_\mathrm{B}T}.
$$ {#eq:cri-boltzmann}

Các trạng thái năng lượng cao thì hiếm, và thang đo của "cao" là $k_\mathrm{B} T$, bằng $\qty{4.1e-21}{J}$, hay $\qty{0.026}{eV}$, ở $\qty{300}{K}$. Cuốn T2 suy ra quy tắc này; ở đây ta dùng nó.

Lấy một biến $q$ của phân tử, chẳng hạn một thành phần vận tốc hay độ giãn của một liên kết. Giả sử năng lượng ứng với nó là một bình phương, $\varepsilon = a q^2$ với $a > 0$. Trong cơ học cổ điển $q$ có thể nhận mọi giá trị thực. Năng lượng trung bình của số hạng này là bao nhiêu?

::: derivation der:cri-half-kt (Năng lượng trung bình của một số hạng bậc hai)
Theo @eq:cri-boltzmann, xác suất để biến nằm giữa $q$ và $q + \mathrm{d}q$ tỉ lệ với $e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q$. Năng lượng trung bình là trung bình có trọng số,

$$
\langle \varepsilon \rangle = \frac{\int_{-\infty}^{\infty} a q^2 e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q}{\int_{-\infty}^{\infty} e^{-aq^2/k_\mathrm{B}T}\,\mathrm{d}q}.
$$

Đặt $\beta = 1/k_\mathrm{B}T$ và $Z(\beta) = \int_{-\infty}^{\infty} e^{-\beta a q^2}\,\mathrm{d}q = \sqrt{\pi/(\beta a)}$, tích phân Gauss (math3:N1, Chương 12). Tử số là $-\mathrm{d}Z/\mathrm{d}\beta$, nên

$$
\langle \varepsilon \rangle = -\frac{1}{Z}\frac{\mathrm{d}Z}{\mathrm{d}\beta} = -\frac{\mathrm{d}\ln Z}{\mathrm{d}\beta} = \frac{1}{2\beta} = \frac{1}{2}k_\mathrm{B}T.
$$ {#eq:cri-half-kt}

Hằng số $a$ biến mất: lò xo cứng và lò xo mềm giữ cùng một năng lượng trung bình.
:::

@fig:cri-gaussian cho thấy vì sao $a$ biến mất. Số hạng cứng giữ $q$ trong một khoảng hẹp, còn số hạng mềm để nó trải rộng. Trong cả hai trường hợp, năng lượng ứng với một giá trị điển hình của $q$ đều gần bằng $\frac{1}{2}k_\mathrm{B}T$.

::: figure fig:cri-gaussian {fig=q1-01-gaussian width=0.8}
Phân bố Boltzmann của một biến bậc hai $q$ cho một số hạng cứng (đường hẹp) và một số hạng mềm (đường rộng), ở cùng một nhiệt độ. Các vạch đánh dấu chỗ $aq^2 = \frac{1}{2}k_\mathrm{B}T$. Độ rộng tỉ lệ với $1/\sqrt{a}$, và năng lượng trung bình là $\frac{1}{2}k_\mathrm{B}T$ cho cả hai.
:::

## Định lí

::: theorem thm:cri-equipartition (Định lí phân bố đều năng lượng) {lean="none: the Lean list of Q1 asks for the Gaussian mean of der:cri-half-kt; Physlib Alpha has the classical oscillator only"}
Xét một hệ ở cân bằng nhiệt tại nhiệt độ $T$, được mô tả bằng cơ học cổ điển. Giả sử năng lượng của hệ là tổng các số hạng, mỗi số hạng là một hằng số dương nhân với bình phương của một toạ độ hoặc một động lượng. Giả sử thêm rằng mỗi biến đó có thể nhận mọi giá trị thực. Khi đó năng lượng trung bình của mỗi số hạng như vậy là $\frac{1}{2}k_\mathrm{B}T$.
:::

Đây là **định lí phân bố đều năng lượng**: năng lượng được chia đều cho các số hạng bậc hai. Định lí có ba điều kiện, và mỗi điều kiện đều có vai trò ở phần dưới. Hệ ở trạng thái cân bằng. Mỗi số hạng là bậc hai theo một biến chạy trên mọi giá trị thực. Và cơ học là cổ điển, nên năng lượng của mỗi số hạng có thể nhận mọi giá trị, nhỏ bao nhiêu tuỳ ý.

Để dùng định lí, hãy đếm các cách phân tử có thể chuyển động. **Bậc tự do** là một toạ độ độc lập cần để cho biết vị trí và hình dạng của phân tử. Nguyên tử của chất khí có ba bậc tự do, là các toạ độ $x$, $y$ và $z$. Năng lượng của nó có ba số hạng bậc hai, $\frac{1}{2}mv_x^2$, $\frac{1}{2}mv_y^2$ và $\frac{1}{2}mv_z^2$. Dao động thì khác: nó là một bậc tự do nhưng có hai số hạng bậc hai. Đó là động năng $\frac{1}{2}\mu\dot{x}^2$ và thế năng $\frac{1}{2}\kappa x^2$ ứng với độ giãn $x$ của liên kết.

## Chất khí

Với chất khí gồm các nguyên tử riêng lẻ, như heli hay argon, mỗi nguyên tử có ba số hạng bậc hai. Một mol có $N_A$ nguyên tử, nên $U = \frac{3}{2}N_A k_\mathrm{B}T = \frac{3}{2}RT$, và

$$
C_V = \tfrac{3}{2}R = \qty{12.47}{J/(mol.K)}.
$$ {#eq:cri-cv-monatomic}

Phân tử gồm hai nguyên tử có sáu bậc tự do, @fig:cri-diatomic: ba cho tịnh tiến, hai cho quay và một cho dao động. Hai chuyển động quay là quanh hai trục vuông góc với liên kết, còn dao động là dọc theo liên kết. Dao động có hai số hạng, nên tổng cộng có $3 + 2 + 2 = 7$ số hạng bậc hai, và $C_V = \frac{7}{2}R$. Nếu liên kết là cứng, dao động không còn, và $C_V = \frac{5}{2}R$. Sự quay quanh chính liên kết không được tính: với hai nguyên tử điểm, chuyển động này không có mômen quán tính. Ngay ở đây, việc đếm đã cần một lựa chọn mà lí thuyết không làm thay ta.

::: figure fig:cri-diatomic {fig=q1-01-diatomic width=1}
Các bậc tự do của một phân tử gồm hai nguyên tử. (a) Ba chuyển động tịnh tiến. (b) Hai chuyển động quay quanh các trục vuông góc với liên kết; sự quay quanh liên kết không được tính. (c) Một dao động dọc theo liên kết, với một số hạng động năng và một số hạng thế năng. Sự phân bố đều năng lượng cho $C_V = \frac{7}{2}R$ khi có dao động và $\frac{5}{2}R$ khi không có.
:::

::: experiment xp:cri-gases (Nhiệt dung của các chất khí ở nhiệt độ phòng)
Các bảng NIST-JANAF cho $C_p$ của các chất khí ở $\qty{298.15}{K}$ từ nhiều phép đo và từ phổ của các phân tử [@chase1998]. Với heli và argon $C_p = \qty{20.786}{J/(mol.K)}$; với nitơ $\qty{29.124}{J/(mol.K)}$, với ôxi $\qty{29.376}{J/(mol.K)}$ và với clo $\qty{33.949}{J/(mol.K)}$. Các tệp ở trong `data/Q1/janaf-heat-capacities/`.
:::

::: example ex:cri-argon-nitrogen (Argon và nitơ)
So sánh nhiệt dung của argon và nitơ ở nhiệt độ phòng với sự phân bố đều năng lượng.

Với khí lí tưởng $C_V = C_p - R$. Với argon $C_V = \qty{20.786}{J/(mol.K)} - \const[4]{R} = \qty{12.472}{J/(mol.K)}$, và $C_V/R = 1{,}500$, đúng giá trị $\frac{3}{2}$ của @eq:cri-cv-monatomic. Với nitơ $C_V = \qty{29.124}{J/(mol.K)} - \const[4]{R} = \qty{20.810}{J/(mol.K)}$, và $C_V/R = 2{,}503$. Đó là $\frac{5}{2}$, giá trị cho phân tử cứng, chứ không phải $\frac{7}{2}$. Vậy ở nhiệt độ phòng, liên kết của nitơ hành xử như thể nó không dao động. Thế mà các phân tử nitơ va chạm hàng tỉ lần mỗi giây, và va chạm nào cũng làm chúng rung lên.
:::

@fig:cri-gases cho thấy năm chất khí. Heli và argon nằm trên $\frac{3}{2}$. Nitơ và ôxi nằm trên hoặc cao hơn $\frac{5}{2}$ một chút. Clo, phân tử nặng hơn với liên kết mềm hơn, nằm giữa $\frac{5}{2}$ và $\frac{7}{2}$, như thể dao động của nó chỉ được tính một phần. Sự phân bố đều năng lượng chỉ cho phép những bước nguyên $\frac{1}{2}$. Mỗi số hạng hoặc được tính đủ, hoặc không được tính.

::: figure fig:cri-gases {fig=q1-01-gases width=0.8}
$C_V/R$ của năm chất khí ở $\qty{298.15}{K}$ từ các bảng JANAF [@chase1998], cùng các giá trị mà sự phân bố đều năng lượng cho phép (nét đứt). Clo nằm giữa hai giá trị được phép.
:::

## Hiđrô: các bậc tự do bị đóng băng

Câu đố trở nên rõ ràng khi ta theo dõi một chất khí trên một khoảng nhiệt độ rộng. Với khí hiđrô, $\mathrm{H_2}$, @fig:cri-hydrogen cho thấy $C_V/R$ từ $\qty{15}{K}$ đến $\qty{3000}{K}$.

::: experiment xp:cri-hydrogen (Nhiệt dung của khí hiđrô từ 15 K đến 3000 K)
Dưới $\qty{300}{K}$, NIST Chemistry WebBook cho $C_V$ của hiđrô thường, tức khí trong bình chứa. Các giá trị này lấy từ phương trình trạng thái của Leachman và cộng sự, phương trình khớp với các phép đo của nhiều phòng thí nghiệm [@leachman2009; @lemmon2026]. Từ $\qty{300}{K}$ trở lên, các bảng JANAF cho $C_p$ của khí lí tưởng [@chase1998], và $C_V = C_p - R$. Ở $\qty{300}{K}$ hai nguồn khớp nhau tới $0{,}002R$. Các tệp ở trong `data/Q1/webbook-h2/` và `data/Q1/janaf-heat-capacities/`.
:::

::: figure fig:cri-hydrogen {fig=q1-01-hydrogen width=1}
$C_V/R$ của khí hiđrô theo nhiệt độ (trục lôgarit). Dưới $\qty{300}{K}$: hiđrô thường từ NIST WebBook [@lemmon2026]; từ $\qty{300}{K}$: các bảng JANAF [@chase1998]. Đường cong đi lên theo từng bậc. Sự quay bắt đầu được tính gần $\qty{100}{K}$, và dao động chỉ trên $\qty{1000}{K}$.
:::

::: example ex:cri-hydrogen-cold (Hiđrô ở 50 K)
Ở $\qty{50}{K}$ WebBook cho $C_V = \qty{12.509}{J/(mol.K)}$ với hiđrô thường. Điều này nói gì về chuyển động của các phân tử?

$C_V/R = \qty{12.509}{J/(mol.K)}/\const[5]{R} = 1{,}504$. Đó là $\frac{3}{2}$, giá trị cho chất khí gồm các nguyên tử riêng lẻ. Các phân tử vẫn chuyển động tịnh tiến, nhưng không nhận phần năng lượng nào cho sự quay. Theo sự phân bố đều năng lượng, hai chuyển động quay giữ $k_\mathrm{B}T$ ở mọi nhiệt độ. Thế nhưng ở $\qty{50}{K}$ chúng gần như không giữ gì.
:::

Đường cong có ba đoạn bằng. Gần $\frac{3}{2}$ chỉ có tịnh tiến được tính. Gần $\frac{5}{2}$ sự quay cũng được tính. Về phía $\frac{7}{2}$ dao động bắt đầu được tính. Mỗi chuyển động "đóng băng" dưới một nhiệt độ riêng, và không có gì trong vật lí cổ điển đánh dấu nhiệt độ như vậy. Vật quay cổ điển vẫn quay chút ít ở mọi nhiệt độ và trung bình giữ $k_\mathrm{B}T$. Dữ liệu lại nói rằng quay chậm là không thể: hình như sự quay cần một lượng năng lượng tối thiểu mới bắt đầu được. Chương 3 cho thấy đây là dấu hiệu đầu tiên của năng lượng bị lượng tử hoá.

Trên khoảng $\qty{2000}{K}$ đường cong của @fig:cri-hydrogen tiếp tục đi lên, và ở $\qty{6000}{K}$ giá trị JANAF vượt quá $4R$. Lí do là phân tử nóng kéo giãn liên kết xa hơn mức thế năng bậc hai cho phép. Khi đó dao động không còn là số hạng bình phương thuần tuý, nên điều kiện của định lí thất bại theo một cách thứ hai.

## Chất rắn: định luật Dulong-Petit

Trong tinh thể, mỗi nguyên tử dao động quanh vị trí của nó theo ba hướng. Mỗi hướng là một dao động với hai số hạng bậc hai, nên mỗi nguyên tử giữ $6 \times \frac{1}{2}k_\mathrm{B}T = 3k_\mathrm{B}T$, và một mol có $U = 3RT$. Khi đó

$$
C_V = 3R = \qty{24.94}{J/(mol.K)}.
$$ {#eq:cri-dulong-petit}

Năm 1819 Pierre Louis Dulong và Alexis Thérèse Petit tìm ra một quy tắc trong các phép đo của họ [@petit1819]. Với nhiều nguyên tố rắn, nhiệt dung riêng nhân với nguyên tử khối gần như bằng nhau. Sự phân bố đều năng lượng giải thích quy tắc này.

::: law law:cri-dulong-petit (Định luật Dulong-Petit) {evidence=xp:cri-solids lean="none: an empirical rule that holds for many elements at room temperature and fails for light ones"}
Ở nhiệt độ phòng nhiệt dung mol của nhiều nguyên tố rắn gần bằng $3R$, khoảng $\qty{25}{J/(mol.K)}$.
:::

::: experiment xp:cri-solids (Nhiệt dung của các nguyên tố rắn ở nhiệt độ phòng)
Các bảng JANAF cho $C_p$ ở $\qty{298.15}{K}$ của các nguyên tố ở dạng rắn [@chase1998]. @fig:cri-solids cho thấy mười hai nguyên tố trong số đó. Tám kim loại nằm trong khoảng 13 phần trăm quanh $3R$. Silic, berili, bo và graphit nằm thấp hơn nhiều: graphit có $\qty{8.517}{J/(mol.K)}$, bằng một phần ba của $3R$.
:::

Đây là **định luật Dulong-Petit**. Định lí phân bố đều năng lượng giải thích nó cho các nguyên tố nặng và thất bại với các nguyên tố nhẹ, cứng. Với cacbon ở dạng graphit nó sai tới ba lần.

::: figure fig:cri-solids {fig=q1-01-solids width=1}
$C_p$ của mười hai nguyên tố rắn ở $\qty{298.15}{K}$, theo đơn vị $3R$, từ các bảng JANAF [@chase1998]. Các kim loại nằm gần định luật Dulong-Petit (nét đứt). Các nguyên tố nhẹ, cứng nằm thấp hơn nhiều. Các kim loại trên 1 là mềm và gần điểm nóng chảy, ở đó $C_p$ lớn hơn $C_V$ nhiều hơn và các dao động không còn là những bình phương thuần tuý.
:::

::: example ex:cri-copper (Đồng)
Tiên đoán nhiệt dung riêng của đồng, trên một gam, từ định luật Dulong-Petit, và so sánh nó với giá trị JANAF. Khối lượng mol của đồng là $\qty{63.546}{g/mol}$.

Định luật cho $c = 3R/M = \qty{24.94}{J/(mol.K)} / \qty{63.546}{g/mol} = \qty{0.3925}{J/(g.K)}$. JANAF cho $C_p = \qty{24.442}{J/(mol.K)}$, nên $c_p = 24{,}442/63{,}546 = \qty{0.3846}{J/(g.K)}$. Định luật cao hơn 2 phần trăm. Với đồng ở nhiệt độ phòng, sự phân bố đều năng lượng đúng.
:::

## Cái gì thất bại

Định lí phân bố đều năng lượng là toán học chính xác: @der:cri-half-kt không có phép gần đúng nào. Vậy khi dữ liệu không khớp, một trong các điều kiện của nó phải sai. Các chất khí ở trạng thái cân bằng, và chuyển động tịnh tiến của chúng tuân theo định lí tới ba chữ số. Thất bại nằm ở điều kiện rằng cơ học cổ điển đúng, tức năng lượng của chuyển động quay hay dao động có thể nhận mọi giá trị. Chuyển động được phép càng chậm thì càng tuân theo sự phân bố đều năng lượng; càng cứng thì càng ít tuân theo. Kelvin gọi điều này là đám mây thứ hai (@sec:cri-classical-physics). @sec:cri-cavity cho thấy cũng định lí đó, khi áp dụng cho ánh sáng, thất bại tệ hơn nhiều.

::: check chk:cri-equipartition
1. Năng lượng của một phân tử gồm ba nguyên tử thẳng hàng có bao nhiêu số hạng bậc hai nếu mọi chuyển động của nó đều được tính?
2. Một chất khí có $C_V = \qty{20.8}{J/(mol.K)}$. Những chuyển động nào được tính?
3. Vì sao định luật Dulong-Petit cho $3R$ mà không phải $\frac{3}{2}R$?
:::
