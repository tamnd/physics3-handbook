---
title: Bài tập
source: content/A1-astronomy/06-distances-to-the-stars/exercises.md
source_hash: "91c8fe56"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Coi thị sai của các sao là góc nhỏ, và lấy khoảng cách của một ngôi sao là $d = 1/\varpi$, với $d$ tính bằng parsec và $\varpi$ tính bằng giây cung. Lấy $\qty{1}{pc} = \qty{206265}{au} = \qty{3.2616}{ly}$ và $M_{V,\odot} = 4{,}81$ cho Mặt Trời, trừ khi bài tập cho giá trị khác. Bỏ qua sự làm mờ do bụi trừ khi bài tập yêu cầu.

## Thị sai

::: exercise exr:dst-thumb (Ngón tay cái của một người bạn) {level=1 kind=computation}
Hai mắt của bạn em cách nhau $\qty{6.0}{cm}$, và bạn ấy giơ ngón tay cái cách mắt $\qty{70}{cm}$, @fig:dst-thumb. (a) Tìm thị sai của ngón tay cái theo radian và theo độ. (b) Ở khoảng cách nào thì một vật có thị sai $\qty{1}{′}$ đối với hai mắt của bạn ấy? (c) Bức tường phía xa cách mắt bạn ấy $\qty{3.0}{m}$. Ngón tay cái nhảy bao xa dọc theo bức tường khi bạn ấy đổi mắt?
:::

::: exercise exr:dst-small-angle (Nhỏ là nhỏ đến đâu?) {level=2 kind=derivation}
@eq:dst-tan là chính xác, và $\varpi = b/d$ là dạng góc nhỏ của nó. (a) Dùng máy tính, tìm sai số $\tan\varpi/\varpi - 1$ với $\varpi = \qty{1}{°}$, $\qty{5}{°}$, $\qty{10}{°}$ và $\qty{30}{°}$. (b) Chuỗi $\tan x = x + x^3/3 + \ldots$ cho sai số $\varpi^2/3$, với $\varpi$ tính bằng radian. So sánh nó với (a). (c) Ở góc nào thì sai số đạt 1 phần trăm? (d) Tìm sai số đối với Proxima Centauri, $\varpi = \qty{0.768}{″}$.
:::

::: exercise exr:dst-ellipse (Đọc elip) {level=2 kind=data}
Trong một năm, một ngôi sao vạch nên đường đi của @fig:dst-exr-ellipse trên nền các sao xa. (a) Tìm thị sai và khoảng cách của nó theo parsec. (b) Tìm hoàng vĩ của nó. Hình dạng của đường đi có cho biết ngôi sao nằm ở phía bắc hay phía nam hoàng đạo không? (c) Một ngôi sao ở cùng khoảng cách sẽ vạch nên một đường tròn ở đâu trên bầu trời, và một đoạn thẳng ở đâu?
:::

::: figure fig:dst-exr-ellipse {fig=a1-06-exr-ellipse width=0.5}
Đường đi của một ngôi sao trên nền các sao xa trong một năm, tính bằng giây cung, với phía đông ở bên trái và cực bắc hoàng đạo ở phía trên. Các chấm đánh dấu ngày 21 của mỗi tháng (@exr:dst-ellipse).
:::

::: exercise exr:dst-bessel (Bessel đối chiếu với Gaia) {level=2 kind=data}
Năm 1838 Bessel tìm được thị sai $\qty{0.3136}{″} \pm \qty{0.0202}{″}$ cho 61 Cygni [@bessel1838]. Gaia DR3 cho $\qty{0.28599}{″}$ đối với 61 Cygni A, với độ bất định dưới $\qty{0.0001}{″}$ [@vallenari2023]. (a) Tìm khoảng cách từ mỗi giá trị, theo parsec và theo năm ánh sáng. (b) Tìm khoảng các khoảng cách từ thị sai của Bessel trừ một độ bất định đến thị sai của ông cộng một độ bất định. Khoảng cách của Gaia có nằm trong khoảng này không? (c) Giá trị của Bessel cách giá trị của Gaia bao nhiêu lần độ bất định của ông? (d) Hai sao so sánh của Bessel cho $\qty{0.3690}{″} \pm \qty{0.0283}{″}$ và $\qty{0.2605}{″} \pm \qty{0.0278}{″}$. Độ bất định của hiệu của chúng là căn bậc hai của tổng bình phương của hai độ bất định. Hai giá trị khác nhau bao nhiêu lần độ bất định này?
:::

::: exercise exr:dst-aberration (Quang sai trong một trường nhìn nhỏ) {level=2 kind=computation}
(a) Trái Đất đi một vòng quanh Mặt Trời, trên quỹ đạo bán kính $\qty{1}{au}$, trong $\qty{365.26}{d}$. Tìm tốc độ của nó và hằng số quang sai $\kappa = v/c$ theo giây cung. (b) Nó gấp bao nhiêu lần thị sai của Proxima Centauri, $\qty{0.768}{″}$? (c) Quang sai của hai sao khác nhau nhiều nhất là $\kappa$ nhân với góc giữa chúng tính bằng radian. Sao a của Bessel cách 61 Cygni $\qty{8}{′}$. Tìm giới hạn này, và so sánh nó với thị sai của 61 Cygni, $\qty{0.29}{″}$. Vì sao hiệu của quang sai không làm hỏng thị sai của Bessel?
:::

## Parsec

::: exercise exr:dst-mars (Thị sai từ Sao Hỏa) {level=2 kind=computation}
Một nhà thiên văn trên Sao Hỏa đo thị sai trên đường đáy từ Mặt Trời đến Sao Hỏa, $\qty{1.524}{au}$, @fig:dst-exr-mars. (a) Proxima Centauri, ở cách $\qty{1.302}{pc}$, sẽ có thị sai bao nhiêu? (b) Nhà thiên văn định nghĩa parsec của Sao Hỏa là khoảng cách mà từ đó $\qty{1.524}{au}$ chắn một góc $\qty{1}{″}$. Nó bằng bao nhiêu parsec của chúng ta? (c) Các kính thiên văn trên Trái Đất và trên Sao Hỏa đo góc với cùng độ bất định, 0,1 mas. Kính trên Sao Hỏa với tới xa hơn bao nhiêu lần với cùng độ bất định tương đối của khoảng cách?
:::

::: figure fig:dst-exr-mars {fig=a1-06-exr-mars width=0.8}
Quỹ đạo của Trái Đất, bán kính 1 au, và của Sao Hỏa, bán kính 1,524 au, quanh Mặt Trời, và các đường từ mỗi hành tinh đến một ngôi sao xa. Góc ở ngôi sao là thị sai đối với mỗi đường đáy. Không theo tỉ lệ (@exr:dst-mars).
:::

::: exercise exr:dst-neighbourhood (Mặt Trời cô đơn đến mức nào?) {level=3 kind=estimation}
Danh mục của Reylé và cộng sự liệt kê 375 ngôi sao trong phạm vi $\qty{10}{pc}$ quanh Mặt Trời [@reyle2021]. (a) Tìm số sao trong mỗi parsec khối. (b) Tìm thể tích ứng với mỗi ngôi sao, và cạnh của một hình lập phương có thể tích đó. (c) Bạn dự đoán có bao nhiêu sao trong phạm vi $\qty{1.30}{pc}$ quanh một điểm, khoảng cách của Proxima Centauri? (d) Với các sao phân bố ngẫu nhiên, xác suất để không có sao nào trong một hình cầu là $e^{-N}$, trong đó $N$ là số sao dự đoán trong nó. Tìm xác suất để ngôi sao gần một điểm nhất ở xa hơn khoảng cách từ Proxima đến Mặt Trời. Láng giềng gần nhất của Mặt Trời có gần một cách bất thường không?
:::

## Một tỉ thị sai

::: exercise exr:dst-relative-error (Hai ngôi sao của Gaia) {level=1 kind=computation}
Gaia cho hai ngôi sao các thị sai $\varpi_1 = 2{,}50 \pm 0{,}05$ mas và $\varpi_2 = 0{,}40 \pm 0{,}12$ mas. (a) Tìm khoảng cách của ngôi sao thứ nhất cùng độ bất định. (b) Tìm sai số tương đối của mỗi thị sai. (c) Với ngôi sao thứ hai, tìm các khoảng cách mà $\varpi_2 + 0{,}12$ mas và $\varpi_2 - 0{,}12$ mas cho. Vì sao "$1/\varpi_2$ cộng hoặc trừ một con số" là một cách tóm tắt kém cho khoảng cách của nó?
:::

::: exercise exr:dst-dr4 (DR4 được lợi gì) {level=2 kind=computation}
Trong Gaia DR3, một ngôi sao có $G = 15$ có độ bất định thị sai 0,031 mas, từ 34 tháng dữ liệu; DR4 dùng 66 tháng. Dùng mô hình trong đó các sai số ngẫu nhiên giảm theo nghịch đảo căn bậc hai của thời gian. (a) Tìm độ bất định ở $G = 15$ trong DR4. (b) DR4 đo thị sai của một ngôi sao có $G = 15$ đến 10 phần trăm ra tới khoảng cách nào? So sánh với @ex:dst-gaia-g15. (c) Thể tích không gian bên trong khoảng cách đó tăng bao nhiêu lần? (d) Điểm không khoảng $-17$ µas có nhỏ đi theo cùng cách đó không? Nó có ý nghĩa gì với một ngôi sao ở $\qty{5}{kpc}$?
:::

::: exercise exr:dst-hyades-data (Mười hai ngôi sao sáng của cụm Hyades) {level=2 kind=data}
Bảng cho thị sai và độ bất định của chúng trong Gaia DR3 đối với 12 thành viên sáng nhất của cụm Hyades trong bộ dữ liệu `gaia-dr3-hyades` [@babusiaux2018; @vallenari2023], @fig:dst-exr-hyades-data.

| sao | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varpi$ (mas) | 20,91 | 18,39 | 21,62 | 20,72 | 21,09 | 20,63 | 22,47 | 21,49 | 18,77 | 21,87 | 19,40 | 21,98 |
| $\sigma_\varpi$ (mas) | 0,16 | 0,18 | 0,10 | 0,09 | 0,12 | 0,09 | 0,08 | 0,07 | 0,20 | 0,07 | 0,07 | 0,06 |

(a) Tìm thị sai trung bình, độ lệch chuẩn $s$ và độ bất định của trung bình. (b) Tìm khoảng cách của cụm cùng độ bất định. (c) Tìm trung bình của 12 khoảng cách $1/\varpi_i$, và nói vì sao nó lớn hơn. (d) So sánh khoảng cách của bạn với khoảng cách từ cả 514 sao trong @lab:dst-hyades, $\qty{47.15}{pc} \pm \qty{0.24}{pc}$. (e) Độ bất định của trung bình lớn khoảng 4 lần thanh sai số trung vị của một ngôi sao. Vì sao nó không nhỏ hơn?
:::

::: figure fig:dst-exr-hyades-data {fig=a1-06-exr-hyades-data width=0.8}
Thị sai của 12 thành viên sáng nhất của cụm Hyades trong Gaia DR3 cùng độ bất định của chúng, theo bảng của @exr:dst-hyades-data [@babusiaux2018; @vallenari2023]. Phần lớn các thanh sai số ngắn hơn các chấm.
:::

## Các ngôi sao chuyển động

::: exercise exr:dst-61cyg (Ngôi sao của Bessel) {level=1 kind=computation}
61 Cygni A là một trong hai ngôi sao của 61 Cygni, hệ sao mà Bessel đã đo thị sai (@sec:dst-parallax). Trong Gaia DR3 nó có $\mu = \qty{5.282}{″}$ mỗi năm, $\varpi = 286{,}0$ mas và $v_\mathrm{r} = \qty{-65.97}{km/s}$ [@vallenari2023]. (a) Tìm khoảng cách của nó. (b) Tìm vận tốc tiếp tuyến của nó. (c) Tìm vận tốc không gian của nó và góc $\theta$ giữa vận tốc và đường ngắm. (d) Nó cần bao nhiêu năm để dịch $\qty{1}{°}$ trên bầu trời?
:::

::: exercise exr:dst-barnard-close (Sao Barnard đến gần ta đến đâu) {level=2 kind=computation}
Sao Barnard ở $d = \qty{1.828}{pc}$, với $v_\mathrm{r} = \qty{-110.47}{km/s}$ và $v_\mathrm{t} = \qty{90.1}{km/s}$ (@ex:dst-barnard-vt). Dùng mô hình một đường đi thẳng với vận tốc không đổi, @fig:dst-exr-barnard-path. (a) Tìm vận tốc không gian của nó. (b) Chứng tỏ rằng khoảng cách gần nhất đến Mặt Trời là $d_\mathrm{min} = d\,v_\mathrm{t}/v$, và tìm giá trị đó. (c) Bao nhiêu năm nữa ngôi sao đi qua điểm gần nhất? (d) Tìm chuyển động riêng của nó lúc đó. (e) Mô hình bỏ qua điều gì?
:::

::: figure fig:dst-exr-barnard-path {fig=a1-06-exr-barnard-path width=0.8}
Đường đi thẳng của sao Barnard ngang qua Mặt Trời trong mô hình của @exr:dst-barnard-close, theo đúng tỉ lệ, trong mặt phẳng chứa Mặt Trời, ngôi sao và vận tốc của nó. Hiện nay ngôi sao ở $\qty{1.83}{pc}$. Vận tốc $v$ (màu nhấn) của nó tách thành $v_\mathrm{r}$ hướng về Mặt Trời và $v_\mathrm{t}$ theo phương ngang. Đường nét đứt từ Mặt Trời gặp đường đi theo góc vuông, tại khoảng cách gần nhất $d_\mathrm{min}$.
:::

::: exercise exr:dst-moving-cluster (Một khoảng cách không cần thị sai) {level=3 kind=derivation}
Một thành viên của cụm Hyades có $G = 5{,}42$ có trong Gaia DR3 chuyển động riêng $\mu = 106{,}3$ mas/năm và vận tốc xuyên tâm $v_\mathrm{r} = \qty{39.83}{km/s}$ [@vallenari2023]. Trên bầu trời nó cách điểm hội tụ của cụm $\qty{30.28}{°}$, @fig:dst-exr-convergent. (a) Ngôi sao chuyển động song song với vận tốc của cụm. Chứng tỏ rằng $v_\mathrm{t} = v_\mathrm{r}\tan\theta$, trong đó $\theta$ là góc của nó tính từ điểm hội tụ. (b) Tìm khoảng cách của nó từ $v_\mathrm{t}$ và $\mu$. (c) Thị sai của nó trong DR3 là 21,87 mas. Hãy so sánh. (d) Các đường tròn lớn của từng thành viên đi lệch khỏi điểm hội tụ $\qty{0.9}{°}$ (căn quân phương). Điều này cho khoảng cách ở (b) độ bất định bao nhiêu?
:::

::: figure fig:dst-exr-convergent {fig=a1-06-exr-convergent width=0.8}
Phương pháp cụm chuyển động của @exr:dst-moving-cluster, hình phác không theo tỉ lệ. Vận tốc $v$ (màu nhấn) của một ngôi sao trong cụm song song với hướng từ Mặt Trời đến điểm hội tụ (nét đứt). Vì vậy nó hợp với đường ngắm cùng góc $\theta$, và tách thành $v_\mathrm{r}$ dọc theo đường ngắm và $v_\mathrm{t}$ vuông góc với nó.
:::

## Độ sáng thật của một ngôi sao

::: exercise exr:dst-vega (Vega) {level=1 kind=computation}
Vega có $m_V = 0{,}03$ [@esa1997] và thị sai $\varpi = \qty{0.13023}{″} \pm \qty{0.00036}{″}$ [@vanleeuwen2007]. (a) Tìm khoảng cách của nó theo parsec và theo năm ánh sáng. (b) Tìm môđun khoảng cách và cấp sao tuyệt đối của nó. (c) Vega phát ra ánh sáng trong dải $V$ gấp bao nhiêu lần Mặt Trời?
:::

::: exercise exr:dst-sun-limit (Ta có thể thấy Mặt Trời từ xa đến đâu?) {level=1 kind=computation}
Lấy giới hạn của mắt trên bầu trời tối là $m_V = 6$. (a) Từ khoảng cách nào thì Mặt Trời ở đúng giới hạn của mắt? (b) Mặt Trời có cấp sao bao nhiêu khi nhìn từ Proxima Centauri, cách $\qty{1.30}{pc}$? (c) Nó có cấp sao bao nhiêu khi nhìn từ Deneb, cách khoảng $\qty{433}{pc}$? Một con mắt ở đó có thấy nó không? @fig:dst-exr-sun-limit vẽ bài toán.
:::

::: figure fig:dst-exr-sun-limit {fig=a1-06-exr-sun-limit width=0.8}
Cấp sao biểu kiến của Mặt Trời trong dải $V$ theo khoảng cách trên thang lôgarit, từ 0,1 pc đến 1000 pc, các cấp sao mờ hơn ở phía trên (@exr:dst-sun-limit). Đường đứt nét là giới hạn của mắt, $m_V = 6$. Các đường chấm đánh dấu khoảng cách của Proxima Centauri [@reyle2021] và của Deneb [@vanleeuwen2007].
:::

::: exercise exr:dst-alpha-cen (Hai ngôi sao của Alpha Centauri) {level=2 kind=computation}
Trong @ex:tel-double-star, Alpha Centauri A có $m_V = -0{,}01$ và B có $m_V = 1{,}33$ [@hoffleit1991], và cả cặp có $m_V = -0{,}29$. Hai sao có chung thị sai $\varpi = \qty{0.7430}{″}$ [@reyle2021]. (a) Tìm khoảng cách và môđun khoảng cách của cặp sao. (b) Tìm cấp sao tuyệt đối của A và B. (c) Mỗi sao phát ra ánh sáng trong dải $V$ gấp bao nhiêu lần Mặt Trời? Tỉ số của A với B là bao nhiêu? (d) Tìm cấp sao tuyệt đối của cặp sao theo hai cách: từ cấp sao biểu kiến của nó, và từ cấp sao tuyệt đối của A và B với @eq:tel-sum.
:::

::: exercise exr:dst-antares (Khoảng cách của Antares) {level=2 kind=data}
Trong danh mục Hipparcos, Antares có $m_V = 1{,}06$ [@esa1997] và thị sai $\varpi = \qty{0.00589}{″} \pm \qty{0.00100}{″}$ [@vanleeuwen2007]. (a) Tìm khoảng cách từ $\varpi$, và các khoảng cách từ $\varpi$ cộng và trừ sai số của nó. (b) Khoảng khoảng cách có đối xứng quanh giá trị giữa không? Dùng @fig:dst-exr-antares để giải thích vì sao. (c) Tìm cấp sao tuyệt đối ứng với mỗi khoảng cách trong ba khoảng cách. (d) So sánh độ trải của (c) với quy tắc $2{,}17\, \sigma_\varpi / \varpi$ ở @sec:dst-luminosity. Vì sao quy tắc này kém hơn ở đây so với sao Thiên Lang?
:::

::: figure fig:dst-exr-antares {fig=a1-06-exr-antares width=0.8}
Khoảng cách $d = 1/\varpi$ theo thị sai, cho Antares (@exr:dst-antares). Dải tô màu là thị sai $\qty{0.00589}{″}$ cộng và trừ sai số $\qty{0.00100}{″}$ của nó [@vanleeuwen2007], và các đường đứt nét đưa hai đầu và điểm giữa của nó sang trục khoảng cách.
:::

::: exercise exr:dst-dust (Bụi và môđun khoảng cách) {level=3 kind=derivation}
Quang phổ của một ngôi sao cho biết cấp sao tuyệt đối của nó, và ngôi sao có $m_V - M_V = 10{,}0$. (a) Nó ở cách bao xa, nếu không có bụi làm mờ ánh sáng của nó? (b) Bụi giữa chúng ta và ngôi sao làm nó mờ đi $A_V = 1{,}0$ cấp sao. Tìm khoảng cách của nó lúc này. Đáp số của (a) sai bao nhiêu lần? (c) Giả sử thay vào đó bụi làm mờ ánh sáng $a = 1{,}0$ cấp sao cho mỗi kiloparsec đường đi, sao cho $A_V = a\,d$. Chứng tỏ rằng khoảng cách thỏa mãn $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10{,}0$, và giải nó bằng cách thử đến ba chữ số. @fig:dst-exr-dust vẽ cả hai vế.
:::

::: figure fig:dst-exr-dust {fig=a1-06-exr-dust width=0.8}
Hiệu $m_V - M_V$ theo khoảng cách trên thang lôgarit, từ 100 pc đến 2000 pc (@exr:dst-dust). Nét liền: không gian không có bụi, @eq:dst-distance-modulus. Nét đứt: bụi làm mờ ánh sáng 1 cấp sao cho mỗi kiloparsec. Đường ngang đánh dấu $m_V - M_V = 10$.
:::

## Thí nghiệm: thị sai với một chiếc điện thoại

::: exercise exr:dst-lab-calib (Khung thành làm thước) {level=2 kind=data}
Một bạn đọc hiệu chuẩn điện thoại bằng hai cột của một khung thành bóng đá, mà thước dây cho là cách nhau $\qty{7.32}{m}$. Bạn ấy đứng thẳng góc với khung thành, trên đường thẳng qua điểm giữa của nó, chụp một ảnh từ mỗi khoảng cách $d_\mathrm{c}$ dưới đây và đọc số điểm ảnh $n_\mathrm{c}$ giữa hai cột. Bản ghi là mô phỏng, @fig:dst-exr-lab-calib.

| $d_\mathrm{c}$ (m) | 14,0 | 18,0 | 22,0 | 26,0 | 30,0 | 34,0 |
| --- | --- | --- | --- | --- | --- | --- |
| $n_\mathrm{c}$ | 1645 | 1285 | 1048 | 888 | 768 | 679 |

(a) Tìm $\theta_\mathrm{px}$ từ bức ảnh chụp ở $\qty{22.0}{m}$, tính bằng radian và bằng độ trên một điểm ảnh. (b) Vẽ $n_\mathrm{c}$ theo $\ell/d_\mathrm{c}$ và khớp một đường thẳng qua gốc tọa độ. Hệ số góc của nó cho biết gì? So sánh với (a). (c) Với điện thoại này, bạn đọc chụp năm cặp ảnh của một tòa tháp trên một đường đáy $\qty{4.00}{m}$. Độ dịch trung bình là 52,0 điểm ảnh, tới 1,0 điểm ảnh, so với một ngọn núi cách $\qty{25}{km}$. Tìm khoảng cách đến tòa tháp và độ bất định do độ dịch. Có cần hiệu chỉnh cho ngọn núi không? (d) Giả sử các ảnh tòa tháp ở (c) được chụp ở mức thu phóng 2×, làm góc của mỗi điểm ảnh giảm một nửa. Khi đó tòa tháp cách bao xa, và thang góc ở mức 1× sẽ cho kết quả nào?
:::

::: figure fig:dst-exr-lab-calib {fig=a1-06-exr-lab-calib width=0.9}
Bản ghi mô phỏng của @exr:dst-lab-calib: số điểm ảnh $n_\mathrm{c}$ giữa hai cột của một khung thành, cách nhau $\ell = \qty{7.32}{m}$, theo $\ell/d_\mathrm{c}$, với các ảnh chụp từ $\qty{14}{m}$ đến $\qty{34}{m}$.
:::

::: exercise exr:dst-lab-baseline (Đường đáy dài bao nhiêu?) {level=1 kind=computation}
Điện thoại mẫu của @lab:dst-phone-parallax có $\theta_\mathrm{px} = \qty{3.342e-4}{rad}$, biết tới 0,509 phần trăm, và độ dịch của nó phân tán 2,30 điểm ảnh từ cặp này sang cặp khác. Một bạn đọc muốn đo khoảng cách đến một cột ăng-ten cách chừng $\qty{1.2}{km}$, so với một ngọn đồi xa đến mức không cần hiệu chỉnh. (a) Đường đáy dài bao nhiêu thì độ phân tán của một cặp bằng 3 phần trăm độ dịch? (b) Đường đáy dài bao nhiêu thì giá trị trung bình của năm cặp đạt được như vậy? (c) Trên một đường đáy $\qty{20}{m}$, đo tới 2 cm, cần bao nhiêu cặp để độ bất định của khoảng cách dưới 1 phần trăm? (d) Có số cặp nào đưa nó xuống dưới 0,5 phần trăm không?
:::

::: exercise exr:dst-lab-two-towers (Hai tòa tháp, một chiếc điện thoại) {level=3 kind=computation}
Một bạn đọc không hiệu chuẩn lấy thang góc từ trường nhìn của điện thoại, $\theta_\mathrm{px} = \qty{3.325e-4}{rad}$, có thể sai 3 phần trăm. Từ một đường đáy $b = \qty{6.00}{m}$, đo tới 2 cm, bạn ấy chụp hai tòa tháp đứng trên cùng một đường thẳng với đường đáy, tòa này sau tòa kia. Các độ dịch trung bình là $\Delta n_1 = 60{,}0$ và $\Delta n_2 = 24{,}0$ điểm ảnh, mỗi độ dịch tới 0,6 điểm ảnh. Bỏ qua ngọn đồi. (a) Tìm cả hai khoảng cách cùng độ bất định của chúng. (b) Tìm tỉ số $d_2/d_1$ và độ bất định của nó. Vì sao nó không cần thang góc? (c) Tìm khoảng cách từ tòa tháp này đến tòa tháp kia, $d_2 - d_1$, và độ bất định của nó. Bạn sẽ được gì nếu coi sai số của $d_1$ và $d_2$ là độc lập?
:::
