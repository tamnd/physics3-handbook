---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/13-variations/exercises.md
source_hash: "94e0328d"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:var-predict-check {level=1 kind=computation}
Quay lại @fig:var-predict và dự đoán của bạn. Một hạt trượt không ma sát từ trạng thái nghỉ, xuống thấp \qty{1.0}{m} và đi ngang \qty{2.0}{m}. (a) Tìm thời gian hạt đi trên máng thẳng và trên máng rơi thẳng đứng rồi chạy ngang. (b) Cung tròn có tâm ngang độ cao điểm xuất phát, cách nó \qty{1.25}{m} theo phương ngang, và có bán kính \qty{1.25}{m}. Gọi $\theta$ là góc đã quay kể từ điểm xuất phát. Chứng minh rằng thời gian là $\sqrt{r/2g}\int_0^{\theta_\text{cuối}}\mathrm{d}\theta/\sqrt{\sin\theta}$, tìm $\theta_\text{cuối}$, rồi tính tích phân bằng chương trình. (c) Xếp ba máng theo thứ tự. Đối chiếu với dự đoán của bạn, rồi đặt đường cycloid của @ex:var-cycloid vào thứ tự ấy.
:::

## Mỗi đường đi một con số

::: exercise exr:var-chords {level=1 kind=derivation}
Galileo cho các viên bi lăn xuống những dây cung thẳng của một đường tròn thẳng đứng, tất cả đều xuất phát từ điểm cao nhất (@fig:var-exr-chords). (a) Một dây cung hợp với phương thẳng đứng góc $\alpha$. Chứng minh rằng nó dài $D\cos\alpha$, với $D$ là đường kính, và hạt trượt hết dây cung từ trạng thái nghỉ trong thời gian $\sqrt{2D/g}$, dù $\alpha$ bằng bao nhiêu. (b) Tìm thời gian ấy khi $D = \qty{1.0}{m}$. (c) Xét các máng thẳng đi từ một điểm tới một đường thẳng nghiêng nằm bên dưới. Dùng kết quả trên để giải thích vì sao máng nhanh nhất không gặp đường thẳng ấy theo góc vuông.
:::

::: figure fig:var-exr-chords {fig=f4-13-exr-chords width=0.6}
Các dây cung của một đường tròn thẳng đứng đường kính $D$, cùng xuất phát từ điểm cao nhất, lệch $0^\circ$, $30^\circ$, $50^\circ$ và $70^\circ$ so với phương thẳng đứng. Các hạt cùng được thả ở đỉnh sẽ cùng lúc chạm tới đường tròn. Dọc đường, chúng luôn nằm trên một đường tròn nhỏ hơn đi qua đỉnh (nét đứt).
:::

::: exercise exr:var-length-values {level=1 kind=computation}
(a) Dùng @eq:var-length để tìm độ dài của $y = x^2$ từ $x = 0$ đến $x = 1$, bằng phép đổi biến $2x = \sinh u$ hoặc bằng chương trình. (b) So sánh với độ dài dây cung từ $(0, 0)$ đến $(1, 1)$. (c) Tìm thời gian @eq:var-time của hạt trượt trên dây cung ấy, với độ dài tính bằng mét.
:::

::: exercise exr:var-trial-program {level=2 kind=computation}
Viết chương trình tính thời gian @eq:var-time trên các máng $y_a$ của @eq:var-family. (a) Gần điểm xuất phát, biểu thức dưới dấu tích phân tăng như $1/\sqrt{x}$. Chứng minh rằng phép đổi biến $x = u^2$ khử được điều này, và viết tích phân theo $u$. (b) Dùng quy tắc trung điểm với $N$ bước theo $u$. Kiểm tra rằng $a = 0$ cho \qty{1.010}{s}, và khi tăng gấp đôi $N$ thì thời gian trong @fig:var-trials chỉ đổi ở chữ số thứ tư. (c) Tìm $a$ tốt nhất với hai chữ số, cùng thời gian tương ứng. So sánh với \qty{0.806}{s} của đường cycloid.
:::

## Phương trình Euler-Lagrange

::: exercise exr:var-el-sinh {level=2 kind=derivation}
Cho $J[y] = \int_0^1 (y'^2 + y^2)\,\mathrm{d}x$ với $y(0) = 0$ và $y(1) = 1$. (a) Tìm đường đi dừng. (b) Chứng minh rằng trên đường ấy $J$ bằng $\coth 1 = 1{,}313$. (c) Tính $J$ trên đường thẳng $y = x$, và kiểm tra rằng nó lớn hơn. (d) Chứng minh rằng $J$ đạt cực tiểu tại đó, bằng điều kiện Legendre và bằng cách khai triển đầy đủ $J[y + \varepsilon\eta]$.
:::

::: exercise exr:var-can-helix {level=2 kind=computation}
Một con kiến bò trên chiếc lon bán kính \qty{3.3}{cm}, cao \qty{11.5}{cm}, từ một điểm trên vành dưới tới điểm đối diện trên vành trên (@fig:var-exr-can). (a) Mô tả một đường đi trên mặt bên của lon bằng độ cao $z(\theta)$ theo góc quanh lon. Viết độ dài đường đi thành một phiếm hàm, và chứng minh rằng đường đi dừng có $z'$ không đổi, tức là một đường xoắn ốc. (b) Tìm độ dài của nó. (c) So sánh với đường đi thẳng lên rồi băng qua nắp lon, và với đường đi nửa vòng vành dưới rồi thẳng lên. (d) Giải thích đường xoắn ốc bằng cách cắt mặt bên của lon dọc một đường thẳng rồi trải phẳng ra.
:::

::: figure fig:var-exr-can {fig=f4-13-exr-can width=0.8}
(a) Chiếc lon bán kính \qty{3.3}{cm}, cao \qty{11.5}{cm}, và ba đường đi của con kiến từ A trên vành dưới tới B ở phía đối diện trên vành trên. Đó là đường xoắn ốc, đường lên theo mặt bên rồi băng qua nắp, và đường đi nửa vòng vành rồi lên. (b) Mặt bên của lon được cắt ra và trải phẳng, trên đó đường xoắn ốc là một đường thẳng.
:::

::: exercise exr:var-polar-line {level=2 kind=derivation}
Trong tọa độ cực, độ dài của đường cong $r(\theta)$ là $\int\sqrt{r^2 + r'^2}\,\mathrm{d}\theta$. (a) Biểu thức dưới dấu tích phân không chứa $\theta$. Dùng @eq:var-first-integral-x để chứng minh rằng $r^2/\sqrt{r^2 + r'^2} = C$ trên đường đi dừng. (b) Chứng minh rằng $r = C/\cos(\theta - \theta_0)$ thỏa mãn hệ thức đó. (c) Chứng minh rằng đường cong này là một đường thẳng, và cho biết ý nghĩa của $C$ và $\theta_0$.
:::

::: exercise exr:var-second-n2 {level=2 kind=computation}
Uốn máng thẳng của @ex:var-bend thành $y = x/2 + \varepsilon\sin(\pi x)$, với hai bướu thay vì một. (a) Dùng @eq:var-second-variation để tìm máng dài thêm bao nhiêu. (b) So sánh với chỗ uốn một bướu cùng $\varepsilon$, và giải thích hệ số giữa hai kết quả. (c) Cho biết với cùng độ lớn, những kiểu uốn nào làm máng dài thêm ít nhất, và vì sao.
:::

::: exercise exr:var-soap-film {level=3 kind=computation}
Một màng xà phòng căng giữa hai vòng dây bán kính \qty{5.0}{cm}, cùng trục, cách nhau \qty{6.0}{cm} (@fig:var-exr-soap). Diện tích của màng là nhỏ nhất. (a) Gọi $y(x)$ là bán kính của màng ở khoảng cách $x$ tính từ chính giữa. Chứng minh rằng diện tích màng là $2\pi\int y\sqrt{1 + y'^2}\,\mathrm{d}x$, và các mặt dừng có dạng $y = a\cosh(x/a)$. (b) Chứng minh rằng phương trình $a\cosh(3/a) = 5$, tính bằng xentimét, có hai nghiệm, và tìm chúng. (c) Diện tích của mặt là $\pi a\,(2x_0 + a\sinh(2x_0/a))$, với $x_0$ là nửa khoảng cách giữa hai vòng. Tính diện tích ấy cho cả hai nghiệm. (d) Hai màng phẳng, mỗi màng nằm trong một vòng, có diện tích $2\pi R^2$. Hãy so sánh. (e) Chứng minh rằng không có mặt nào như vậy khi khoảng cách giữa hai vòng lớn hơn $1{,}33$ lần bán kính vòng.
:::

::: figure fig:var-exr-soap {fig=f4-13-exr-soap width=0.8}
Hai vòng bán kính \qty{5.0}{cm}, cách nhau \qty{6.0}{cm}, và hai mặt catenoit căng giữa chúng, với bán kính chỗ thắt \qty{3.73}{cm} và \qty{1.76}{cm}. Mặt có eo hẹp (nét đứt) không phải là cực tiểu của diện tích.
:::

## Đường trượt nhanh nhất

::: exercise exr:var-cycloid-11 {level=2 kind=computation}
Điểm cuối cách \qty{1.0}{m} theo phương ngang và thấp hơn \qty{1.0}{m}. (a) Dùng @eq:var-cycloid-end để tìm $\phi$ và $R$ của đường cycloid đi qua điểm ấy. (b) Tìm thời gian trượt trên đường cycloid và trên dây cung thẳng. (c) Xét xem đường cycloid có xuống thấp hơn điểm cuối không. Tìm góc mà máng hợp với phương ngang tại điểm cuối.
:::

::: exercise exr:var-climb {level=1 kind=computation}
Trên đường cycloid của @ex:var-cycloid, (a) tìm thời gian đi từ điểm thấp nhất tới điểm cuối, và (b) tốc độ ở điểm thấp nhất và ở điểm cuối. (c) Một hạt được thả từ trạng thái nghỉ ở độ sâu \qty{0.90}{m} trên cùng đường cycloid. Tìm thời điểm nó tới điểm thấp nhất.
:::

::: exercise exr:var-huygens-clock {level=2 kind=computation}
Trong đồng hồ của Huygens (@fig:var-exr-clock), quả nặng dao động trên đường cycloid bán kính $R$, và thời gian đi từ mỗi đầu biên tới điểm thấp nhất là $\pi\sqrt{R/g}$. (a) Chứng minh rằng chu kì là $4\pi\sqrt{R/g}$, bằng chu kì của con lắc đơn dài $4R$. (b) Tìm $R$ và $4R$ ứng với chu kì \qty{2.0}{s}. (c) Con lắc đơn cùng chiều dài, dao động với biên độ $20^\circ$, có chu kì dài hơn khoảng $1 + \theta_0^2/16$ lần. Tìm xem mỗi ngày, đồng hồ dùng con lắc như vậy chạy chậm bao nhiêu giây so với đồng hồ cycloid.
:::

::: figure fig:var-exr-clock {fig=f4-13-exr-clock width=0.6}
Đồng hồ của Huygens. Con lắc dài $4R$ treo giữa hai má có dạng đường cycloid bán kính $R$. Khi con lắc dao động, sợi dây quấn vào một má, và quả nặng chuyển động trên một đường cycloid cùng cỡ.
:::

## Ràng buộc

::: exercise exr:var-fence {level=1 kind=computation}
Một bác nông dân có \qty{20}{m} hàng rào để quây một chuồng hình chữ nhật. (a) Dùng nhân tử để tìm diện tích lớn nhất. (b) Tìm $\lambda$, và kiểm tra rằng nó cho phần diện tích tăng thêm khi có thêm một mét rào. (c) Chuồng được dựng sát một bức tường dài, nên chỉ cần rào ba mặt. Tìm chuồng tốt nhất trong trường hợp này.
:::

::: exercise exr:var-power-line {level=2 kind=computation}
Một đường dây điện treo giữa hai cột cách nhau \qty{200}{m} và võng xuống \qty{4.0}{m} ở chính giữa. (a) Tìm $a$ của đường dây xích. (b) Tìm chiều dài dây. (c) Tìm độ võng của parabol có cùng chiều dài. (d) Các kĩ sư dùng parabol cho những đường dây như thế này. Giải thích vì sao ở đây parabol đủ tốt, còn với sợi xích của @ex:var-chain thì không.
:::

::: exercise exr:var-short-chain {level=2 kind=computation}
Một sợi xích dài \qty{1.2}{m} treo giữa hai cái đinh cùng độ cao, cách nhau \qty{1.0}{m}. (a) Tìm $a$ và độ võng. (b) Tìm độ võng của parabol có cùng chiều dài. (c) So sánh độ chênh, tính theo tỉ lệ với độ võng, với độ chênh của sợi xích trong @ex:var-chain, và giải thích.
:::

::: exercise exr:var-loop-tension {level=2 kind=computation}
Trong vòng chỉ của @fig:var-loop, lực căng là $2\gamma r$. (a) Kiểm tra điều này bằng cân bằng lực trên nửa vòng. (b) Một sợi chỉ mảnh đứt khi chịu lực \qty{5.0}{mN}. Tìm độ dài của vòng chỉ để màng xà phòng có $\gamma = \qty{0.025}{N/m}$ làm đứt nó. (c) Giải thích vì sao vòng chỉ lập tức thành hình tròn khi màng bên trong vỡ, dù trước đó nó có hình dạng gì.
:::

## Ánh sáng đi theo đường nhanh nhất

::: exercise exr:var-pool-torch {level=1 kind=computation}
Một chiếc đèn pin nằm dưới đáy bể bơi sâu \qty{1.5}{m}, nước có $n = 1{,}333$. (a) Đèn chiếu lên theo hướng lệch $30^\circ$ so với phương thẳng đứng. Chùm sáng gặp mặt nước ở đâu, và ló ra không khí dưới góc bao nhiêu? (b) Làm lại với góc $45^\circ$. (c) Vượt quá góc nào thì không còn tia sáng nào ló ra? (d) Trên mặt nước, ngay phía trên đèn, mọi tia ló ra đều phải đi qua một hình tròn. Tìm bán kính của hình tròn ấy.
:::

::: exercise exr:var-round-mirror {level=2 kind=derivation}
Gương tròn bán kính $R = \qty{1.0}{m}$ có hai điểm $A$ và $B$ nằm trên một đường kính, ở hai phía của tâm, mỗi điểm cách tâm $d = \qty{0.50}{m}$ (@fig:var-exr-mirror). Ánh sáng đi từ $A$ tới điểm $P$ trên gương rồi tới $B$. Gọi $\varphi$ là góc giữa bán kính qua $P$ và đường thẳng $AB$. (a) Chứng minh rằng độ dài đường đi là $\sqrt{R^2 + d^2 - 2Rd\cos\varphi} + \sqrt{R^2 + d^2 + 2Rd\cos\varphi}$. (b) Tìm những chỗ độ dài ấy dừng, cùng các giá trị của nó tại đó. (c) Chứng minh rằng đường đi qua $P$ tại $\varphi = 90^\circ$ tuân theo định luật phản xạ, và dài hơn mọi đường lân cận. (d) Giải thích bằng lời vì sao nguyên lí Fermat phải nói là dừng, chứ không phải ngắn nhất.
:::

::: figure fig:var-exr-mirror {fig=f4-13-exr-mirror width=0.6}
Gương tròn bán kính \qty{1.0}{m}, với $A$ và $B$ trên một đường kính, cách tâm \qty{0.50}{m} về hai phía. Đường đi qua điểm cao nhất $P$ (màu nhấn), tại $\varphi = 90^\circ$, dài \qty{2.236}{m} và tuân theo định luật phản xạ. Đường lân cận qua điểm tại $\varphi = 60^\circ$ (màu mực) ngắn hơn, chỉ \qty{2.189}{m}. Đường elip nét đứt có tiêu điểm $A$, $B$ và đi qua $P$ nằm ngoài gương ở cả hai bên $P$.
:::

::: exercise exr:var-bernoulli-layers {level=2 kind=computation}
(a) Cho $n$ tỉ lệ với $1/\sqrt{y}$ trong @eq:var-ray-layers, và chứng minh rằng ta được @eq:var-brach-first. (b) Hãy làm theo Johann Bernoulli. Chia độ sâu từ điểm xuất phát của cuộc đua tới điểm thấp nhất của đường cycloid, $2R = \qty{1.034}{m}$, thành $N$ lớp, và gán cho mỗi lớp tốc độ $\sqrt{2gy}$ ở giữa lớp. Viết chương trình theo dõi tia sáng đi qua từng lớp với $\sin\theta/v$ như nhau ở mọi lớp. Chương trình cần tìm giá trị $\sin\theta/v$ để tia kết thúc tại $x = \pi R$. (c) Tìm thời gian với $N = 8$, $64$ và $512$, rồi so sánh với $\pi\sqrt{R/g} = \qty{0.721}{s}$. (d) Vì sao thời gian tính theo lớp lại quá ngắn?
:::

::: exercise exr:var-crouch {level=1 kind=computation}
Xét ảo ảnh của @fig:var-mirage. (a) Chứng minh rằng góc của tia sáng sượt qua mặt đường, $\sqrt{2\Delta n}$, không phụ thuộc bề dày lớp không khí nóng. (b) Một em bé có mắt ở độ cao \qty{0.50}{m} nhìn dọc cùng con đường. Với em, vũng nước bắt đầu ở đâu? (c) Vì sao vũng nước lại gần hơn khi bạn ngồi thụp xuống?
:::

::: exercise exr:var-horizon {level=3 kind=computation}
Không khí làm cong những tia sáng gần nằm ngang ở mọi nơi trên Trái Đất, chứ không riêng trên mặt đường nóng. Tại mặt đất lấy $p = \qty{101.3}{kPa}$ và $T = \qty{288}{K}$. Cứ lên cao một kilômét, nhiệt độ giảm \qty{6.5}{K}. Áp suất giảm theo $\mathrm{d}p/\mathrm{d}y = -pg/(R_\text{s}T)$, với $R_\text{s} = \qty{287}{J/(kg K)}$, và $n - 1 = 2{,}93\times 10^{-4}\times(p/\qty{101.3}{kPa})(\qty{273}{K}/T)$. (a) Tìm $\mathrm{d}n/\mathrm{d}y$ tại mặt đất. (b) Từ @eq:var-ray-layers, chứng minh rằng tia nằm ngang cong với bán kính $n/|\mathrm{d}n/\mathrm{d}y|$, rồi tính bán kính ấy. So sánh với bán kính Trái Đất, \qty{6371}{km}. (c) Tia sáng cong theo Trái Đất cho ta nhìn xa hơn đường chân trời hình học một chút. Tìm khoảng cách tới đường chân trời từ mắt ở độ cao \qty{1.7}{m}, khi bỏ qua và khi tính đến sự uốn cong. Hãy coi sự uốn cong như một Trái Đất lớn hơn.
:::

## Sơ lược về nguyên lí Hamilton

::: exercise exr:var-small-swings {level=2 kind=computation}
Với dao động nhỏ, lấy $1 - \cos\theta \approx \theta^2/2$ trong @eq:var-action. (a) Tìm phương trình Euler-Lagrange và nghiệm của nó với $\theta = 0$ tại $t = 0$ và $\theta = 0{,}50$ tại $t = \qty{0.40}{s}$, khi $\ell = \qty{1.00}{m}$. So sánh tốc độ góc lúc $t = 0$ với \qty{1.64}{rad/s} của con lắc tính chính xác. (b) Tìm biểu thức tường minh của tác dụng ứng với chuyển động quay đều $\theta = 0{,}50\,t/t_1$, và so sánh với \qty{30.21}{mJ.s} của @sec:var-action. (c) Lấy tích phân từng phần $\dot\theta^2$ trên chuyển động thật để chứng minh rằng tác dụng của nó là $\tfrac12 m\ell^2\theta_1\dot\theta(t_1)$, rồi tính giá trị ấy.
:::

::: exercise exr:var-angular-momentum {level=1 kind=derivation}
Một vật chuyển động trong mặt phẳng, chịu lực hướng về một tâm cố định. Trong tọa độ cực, hàm Lagrange của nó là $L = \tfrac12 m(\dot r^2 + r^2\dot\varphi^2) - U(r)$. (a) Tích phân đầu nào của @sec:var-euler-lagrange áp dụng được cho $\varphi$, và nó cho ta điều gì? (b) Tích phân đầu nào áp dụng được cho thời gian, và nó cho ta điều gì? (c) Ở điểm gần Mặt Trời nhất, một sao chổi cách Mặt Trời \qty{1.0}{au} và chuyển động với tốc độ \qty{40}{km/s}, vuông góc với đường nối tới Mặt Trời. Khi sao chổi cách \qty{4.0}{au}, thành phần vận tốc vuông góc với đường ấy bằng bao nhiêu?
:::

## Thí nghiệm: cuộc đua viên bi

::: exercise exr:var-groove {level=2 kind=derivation}
Trong rãnh hẹp hơn viên bi, viên bi chạm hai thành rãnh và lăn quanh đường thẳng qua hai điểm tiếp xúc (@fig:var-exr-groove). (a) Viên bi có bán kính $r$, và đường thẳng ấy nằm dưới tâm viên bi một khoảng $r_\text{c}$. Chứng minh rằng động năng là $\tfrac12 mv^2\bigl(1 + \tfrac25 r^2/r_\text{c}^2\bigr)$. (b) Tìm $r_\text{c}$ với rãnh có hai thành phẳng hợp với nhau góc $90^\circ$. (c) Tìm thời gian trên hai máng của bài thí nghiệm khi dùng rãnh như vậy, và tỉ số của chúng.
:::

::: figure fig:var-exr-groove {fig=f4-13-exr-groove width=0.7}
Mặt cắt ngang của viên bi bán kính $r$ trong hai loại rãnh. (a) Trong rãnh tròn rộng hơn mình, viên bi chạm đáy rãnh và lăn trên cả bán kính. (b) Trong rãnh có hai thành phẳng hợp với nhau góc $90^\circ$, viên bi chạm cả hai thành. Nó lăn quanh đường thẳng qua hai điểm tiếp xúc, nằm dưới tâm $r_\text{c} = r/\sqrt 2$ (màu nhấn).
:::

::: exercise exr:var-marble-drag {level=2 kind=estimation}
Hãy kiểm tra rằng không khí không làm viên bi trong bài thí nghiệm chậm lại. (a) Viên bi thủy tinh đường kính \qty{16}{mm} có khối lượng riêng \qty{2500}{kg/m^3}. Tìm khối lượng và trọng lượng của nó. (b) Tìm tốc độ lớn nhất của viên bi khi lăn trên đường cycloid, ở độ sâu $2R = \qty{41.4}{cm}$. (c) Lực cản tác dụng lên quả cầu là $\tfrac12\rho C_\text{d}Av^2$, với $\rho = \qty{1.2}{kg/m^3}$ và $C_\text{d} \approx 0{,}47$. So sánh lực cản lớn nhất với trọng lượng. (d) Ước lượng phần năng lượng mà lực cản lấy đi trên máng thẳng. Cho biết nó có giải thích được thời gian dài hơn \qty{3}{\%} hay không.
:::
