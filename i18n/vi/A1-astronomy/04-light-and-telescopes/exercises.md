---
title: Bài tập
source: content/A1-astronomy/04-light-and-telescopes/exercises.md
source_hash: "71b8ce65"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy thông lượng của Mặt Trời ở 1 au là $F_\oplus = \qty{1361}{W/m^2}$ và đồng tử của mắt đã thích nghi với bóng tối là $\qty{7}{mm}$, trừ khi bài tập cho giá trị khác. Bỏ qua ánh sáng bị không khí hấp thụ trừ khi bài tập yêu cầu, và coi các góc trong các bài về kính thiên văn là nhỏ.

## Thông lượng và độ trưng

::: exercise exr:tel-mercury (Ánh sáng Mặt Trời trên Sao Thủy) {level=1 kind=computation}
Sao Thủy cách Mặt Trời $\qty{0.307}{au}$ ở điểm cận nhật và $\qty{0.467}{au}$ ở điểm viễn nhật, @fig:tel-exr-mercury-orbit. (a) Tìm thông lượng của Mặt Trời ở mỗi điểm trong hai điểm đó. (b) Ánh sáng Mặt Trời trên Sao Thủy thay đổi bao nhiêu lần dọc theo quỹ đạo của nó? (c) Ở điểm cận nhật, Sao Thủy nhận được thông lượng gấp bao nhiêu lần thông lượng ở Trái Đất?
:::

::: figure fig:tel-exr-mercury-orbit {fig=a1-04-exr-mercury-orbit width=0.5}
Quỹ đạo của Sao Thủy vẽ theo tỉ lệ, với Mặt Trời ở một tiêu điểm: cách Mặt Trời $\qty{0.307}{au}$ ở điểm cận nhật và $\qty{0.467}{au}$ ở điểm viễn nhật [@standish1992] (@exr:tel-mercury).
:::

::: exercise exr:tel-solar-panel (Pin mặt trời trên đường đi ra xa) {level=2 kind=computation}
Các tấm pin mặt trời của một tàu vũ trụ cho $\qty{400}{W}$ ở 1 au, khi đặt vuông góc với Mặt Trời. (a) Chúng cho bao nhiêu ở điểm viễn nhật của Sao Hỏa, cách Mặt Trời $\qty{1.666}{au}$? (b) Ở khoảng cách nào từ Mặt Trời thì chúng cho $\qty{40}{W}$? (c) Các tấm pin này cho $\qty{400}{W}$ trên mỗi $\qty{1.00}{m^2}$ ở 1 au. Một con tàu cần bao nhiêu diện tích pin để có $\qty{400}{W}$ ở khoảng cách trung bình của Sao Mộc, $\qty{5.203}{au}$?
:::

::: exercise exr:tel-torch (Đèn pin không phải là một ngôi sao) {level=3 kind=derivation}
Một đèn pin chiếu công suất ánh sáng $P = \qty{1.0}{W}$ đều vào một hình nón có nửa góc $\alpha = \qty{10}{°}$, @fig:tel-exr-torch. Ở khoảng cách $r$, ánh sáng rơi trên một chỏm của mặt cầu bán kính $r$ tâm ở đèn pin. (a) Chứng minh rằng diện tích của chỏm là $2\pi r^2 (1 - \cos\alpha)$, và do đó thông lượng trên nó là $F = P / (2\pi r^2 (1 - \cos\alpha))$. Nó có còn giảm theo $1/r^2$ không? (b) Tìm thông lượng ở $\qty{2.0}{m}$. So sánh nó với thông lượng của một đèn phát cùng công suất đó đều theo mọi hướng. (c) Chứng minh rằng hình nón có nửa góc $\qty{180}{°}$ cho lại @eq:tel-inverse-square.
:::

::: figure fig:tel-exr-torch {fig=a1-04-exr-torch width=0.5}
Một đèn pin chiếu ánh sáng vào một hình nón có nửa góc $\alpha$ quanh trục nét đứt. Ở khoảng cách $r$, ánh sáng rơi trên một chỏm của mặt cầu bán kính $r$ tâm ở đèn pin (@exr:tel-torch). Hình nón được vẽ rộng hơn trong bài tập.
:::

## Cấp sao

::: exercise exr:tel-rigel-betelgeuse (Rigel và Betelgeuse) {level=1 kind=computation}
Trong Danh mục Sao sáng, Rigel có $m_V = 0{,}12$ và $m_B = 0{,}09$, còn Betelgeuse có $m_V = 0{,}50$ và $m_B = 2{,}35$ [@hoffleit1991], @fig:tel-orion. (a) Sao nào cho nhiều thông lượng hơn trong dải $V$, và gấp bao nhiêu lần? (b) Câu hỏi tương tự cho dải $B$. (c) Một sao khổng lồ đỏ như Betelgeuse có thể mờ đi. Nếu $m_V$ của nó tăng thêm 1,2 thì thông lượng của nó trong dải $V$ giảm bao nhiêu lần?
:::

::: exercise exr:tel-occultation (Một sao đôi sau Mặt Trăng) {level=2 kind=data}
Khi Mặt Trăng di chuyển về phía đông giữa các sao, mép của nó có thể đi qua trước một ngôi sao và che mất ánh sáng của sao đó. @fig:tel-exr-occultation là một đường cong ánh sáng mô hình của một sao đôi trông như một sao duy nhất có $m_V = 1{,}91$. Ánh sáng giảm còn 0,880 của tổng khi mép che sao thứ nhất, và còn 0 khi nó che sao thứ hai, 4,4 s sau đó. (a) Tìm cấp sao của mỗi sao. (b) Tìm tỉ số thông lượng của chúng. (c) Mặt Trăng di chuyển $\qty{0.549}{″}$ mỗi giây so với các sao. Hai sao cách nhau bao xa theo phương chuyển động của nó?
:::

::: figure fig:tel-exr-occultation {fig=a1-04-exr-occultation width=0.8}
Một đường cong ánh sáng mô hình của một sao đôi khi mép Mặt Trăng che nó, theo đơn vị là tổng ánh sáng (@exr:tel-occultation). Ánh sáng giảm theo bậc xuống 0,880 khi sao thứ nhất bị che, và xuống 0 khi sao thứ hai bị che 4,4 s sau đó. Đây là mô hình, không phải số đo.
:::

::: exercise exr:tel-sun-moon (Mặt Trời và trăng tròn) {level=2 kind=computation}
JPL Horizons cho Mặt Trời cấp sao trung bình $m_V = -26{,}74$ trong năm 2027, và trăng tròn $m_V = -12{,}86$ lúc sáng nhất trong năm đó [@horizons2026]. (a) Mặt Trời cho ánh sáng trong dải $V$ nhiều gấp bao nhiêu lần trăng tròn sáng nhất? (b) Sao Kim đạt $m_V = -4{,}57$ trong năm 2027. Trăng tròn sáng gấp bao nhiêu lần Sao Kim? (c) Bạn phải ở cách Mặt Trời bao xa để Mặt Trời trông sáng bằng trăng tròn nhìn từ Trái Đất?
:::

::: exercise exr:tel-many-stars (Nhiều sao mờ) {level=3 kind=derivation}
(a) Chứng minh rằng $N$ sao bằng nhau có cấp $m_{X,1}$, quá gần nhau để thấy tách rời, cộng lại có cấp sao $m_X = m_{X,1} - 2{,}5 \log_{10} N$. (b) Các thiên hà mờ nhất của @fig:tel-ladder ở gần cấp 31. Bao nhiêu nguồn có cấp đó, cộng lại, sẽ trông như một sao cấp 6? Bỏ qua sự khác nhau giữa thang AB và thang $V$. (c) Một quần tinh có 1000 sao với $m_V = 11$, quá gần nhau để thấy tách rời, và không có sao nào sáng hơn. Cấp sao của nó là bao nhiêu? Mắt có thấy được nó trong bầu trời tối không?
:::

## Thu ánh sáng

::: exercise exr:tel-exit-pupil (Đồng tử ra của ống nhòm) {level=1 kind=computation}
Ánh sáng rời thị kính của ống nhòm là một chùm song song, gọi là đồng tử ra, có đường kính $d = D/M$, trong đó $D$ là đường kính của vật kính và $M$ là độ phóng đại, @fig:tel-exr-exit-pupil. (a) Tìm $d$ cho ống nhòm 7 × 50 và 10 × 50. (b) Một người quan sát lớn tuổi có đồng tử $\qty{5}{mm}$ trong bóng tối. Bao nhiêu phần ánh sáng của ống nhòm 7 × 50 đi vào mắt? (c) Tìm độ lợi tính bằng cấp sao của mỗi ống nhòm so với mắt của người này.
:::

::: figure fig:tel-exr-exit-pupil {fig=a1-04-exr-exit-pupil width=0.9}
Một nửa của ống nhòm, không theo tỉ lệ (@exr:tel-exit-pupil). Ánh sáng song song có đường kính $D$ đi vào vật kính, hội tụ tại một tiêu điểm, rồi rời thị kính thành một chùm song song có đường kính $d$, là đồng tử ra. Đồng tử của mắt ở đây nhỏ hơn chùm sáng, nên phần ngoài của ánh sáng đi trượt khỏi nó.
:::

::: exercise exr:tel-limit-dark-sky (Thành phố và nông thôn) {level=2 kind=computation}
Trong bài thực hành của @sec:tel-dark-sky-lab, một bạn đọc tìm được cấp sao giới hạn 5,0 ở thành phố và 6,5 ở một nơi trời tối. Sau đó bạn ấy dùng một kính thiên văn khẩu độ $\qty{15}{cm}$ có các gương cho đi qua 80 phần trăm ánh sáng. (a) Tìm độ lợi của kính này so với mắt, có tính các hao hụt. (b) Tìm cấp sao giới hạn với kính thiên văn ở mỗi nơi. (c) Khẩu độ phải tăng bao nhiêu lần để ở thành phố có được giới hạn mà cùng kính này cho ở nơi trời tối?
:::

::: exercise exr:tel-moon-sensor (Mặt Trăng trên cảm biến máy ảnh) {level=2 kind=computation}
Một kính thiên văn khẩu độ $\qty{20}{cm}$ có tiêu cự $f = \qty{2000}{mm}$. Một máy ảnh tại tiêu điểm của nó có cảm biến $\qty{23.5}{mm}$ × $\qty{15.6}{mm}$ với các điểm ảnh rộng $\qty{3.76}{\mu m}$, @fig:tel-exr-sensor. (a) Dùng @eq:tel-image-scale để tìm tỉ lệ ảnh theo giây cung trên milimét và theo giây cung trên điểm ảnh. (b) Đêm ấy Trăng tròn rộng $\qty{31.1}{′}$. Ảnh của nó lớn bao nhiêu, và nó có nằm vừa trong cảm biến không? (c) So sánh kích thước một điểm ảnh với giới hạn nhiễu xạ của kính thiên văn ở $\qty{550}{nm}$.
:::

::: figure fig:tel-exr-sensor {fig=a1-04-exr-sensor width=0.9}
Cảm biến máy ảnh của @exr:tel-moon-sensor theo đúng tỉ lệ, $\qty{23.5}{mm}$ × $\qty{15.6}{mm}$, với một ô vuông 5 × 5 điểm ảnh $\qty{3.76}{\mu m}$ được phóng to 600 lần.
:::

## Độ phân giải

::: exercise exr:tel-headlights (Hai đèn pha) {level=1 kind=computation}
Hai đèn pha của một ô tô cách nhau $\qty{1.4}{m}$. (a) Ban đêm đồng tử rộng $\qty{7}{mm}$. Từ khoảng cách nào mắt có thể phân giải hai đèn ở $\qty{550}{nm}$, nếu nó đạt tới giới hạn nhiễu xạ? (b) Mắt bình thường phân giải khoảng một phút cung. Từ khoảng cách nào nó phân giải được hai đèn? (c) Đáp số nào gần với điều bạn thấy hơn, và vì sao?
:::

::: exercise exr:tel-radio-dish (Một kính thiên văn vô tuyến sắc nét như Hubble) {level=2 kind=computation}
Hiđro trong Ngân Hà phát ra sóng vô tuyến bước sóng $\qty{21}{cm}$. (a) Một chảo đơn cần đường kính bao nhiêu để phân giải được góc mà Hubble phân giải ở $\qty{500}{nm}$, @ex:tel-hubble? (b) Một chảo $\qty{100}{m}$ phân giải góc bao nhiêu phút cung ở $\qty{21}{cm}$? (c) Các nhà thiên văn vô tuyến tạo được những ảnh sắc nét hơn ảnh của Hubble. Bằng cách nào, theo @eq:tel-interferometer?
:::

::: exercise exr:tel-seeing-ao (Vì sao quang học thích ứng hoạt động tốt ở vùng hồng ngoại) {level=2 kind=estimation}
Ở một địa điểm tốt, tham số Fried là $r_0 = \qty{10}{cm}$ ở $\lambda = \qty{500}{nm}$. Trong mô hình của Fried, $r_0$ tăng theo $\lambda^{6/5}$. (a) Tìm $r_0$ ở $\qty{2.2}{\mu m}$. (b) Tìm độ nhòe $\lambda/r_0$ ở cả hai bước sóng, và so sánh nó với giới hạn nhiễu xạ của một kính thiên văn $\qty{10}{m}$ ở mỗi bước sóng. (c) Một gương biến dạng cần khoảng một bộ chấp hành cho mỗi mảng kích thước $r_0$ trên gương. Ước tính số mảng trên gương $\qty{10}{m}$ ở cả hai bước sóng. Vì sao quang học thích ứng dễ hơn ở vùng hồng ngoại?
:::

::: exercise exr:tel-airy-grid (Ảnh nhiễu xạ Airy bằng máy tính) {level=3 kind=computation}
Viết một chương trình ngắn tìm hình nhiễu xạ của một lỗ tròn bằng cách cộng các sóng, như trong M2 (@sec:itf-huygens). (a) Đặt các điểm trên một lưới vuông bước $D/20$ và giữ những điểm nằm trong một đường tròn đường kính $D$, @fig:tel-exr-airy-grid. Kiểm tra rằng có 317 điểm. (b) Theo một hướng hợp góc $\theta$ với trục, sóng từ một điểm ở độ cao $y$ có đường đi dài thêm $y\sin\theta$. Cộng các sóng $\exp(2\pi i\,y\sin\theta/\lambda)$ của mọi điểm, bình phương độ lớn của tổng, và chia cho giá trị của nó tại $\theta = 0$. Vẽ kết quả theo $u = D\sin\theta/\lambda$ từ 0 đến 3. (c) Tìm không điểm đầu tiên và độ cao của vòng sáng đầu tiên, và so sánh chúng với 1,22 và 0,0175 từ @eq:tel-airy. Làm lại với bước $D/40$. (d) Dùng một hình vuông cạnh $D$ thay cho hình tròn, và so sánh không điểm đầu tiên của nó với @eq:itf-gap-zero.
:::

::: figure fig:tel-exr-airy-grid {fig=a1-04-exr-airy-grid width=0.9}
Phương pháp của @exr:tel-airy-grid, không theo tỉ lệ. (a) Một lưới vuông bước $D/20$ trên một lỗ tròn đường kính $D$, gồm 317 điểm, mỗi điểm là một nguồn sóng. (b) Lỗ mở nhìn từ cạnh: các tia đến một màn ở xa theo góc $\theta$ từ tâm và từ một điểm ở độ cao $y$ chênh nhau về đường đi một lượng $y\sin\theta$.
:::

## Kính thiên văn trên khắp phổ

::: exercise exr:tel-balloon (Tia X cứng từ một khí cầu) {level=2 kind=computation}
Một khí cầu nâng một kính thiên văn tia X lên độ cao $\qty{40}{km}$, nơi áp suất là $\qty{287}{Pa}$, @fig:tel-exr-balloon. Hệ số suy giảm khối lượng của không khí là $\qty{0.3538}{cm^2/g}$ ở $\qty{30}{keV}$ và $\qty{0.1541}{cm^2/g}$ ở $\qty{100}{keV}$ [@hubbell2004]; $\qty{1}{cm^2/g} = \qty{0.1}{m^2/kg}$. (a) Tìm cột không khí phía trên khí cầu. (b) Phần nào của các phôtôn $\qty{30}{keV}$, và của các phôtôn $\qty{100}{keV}$, đến từ thiên đỉnh tới được kính thiên văn? (c) Một nguồn ở cao $\qty{30}{°}$ trên đường chân trời. Ánh sáng của nó đi qua lượng không khí nhiều gấp $1/\sin\qty{30}{°} = 2$ lần. Phần nào của các phôtôn $\qty{30}{keV}$ của nó tới được kính thiên văn? (d) Phần nào của các phôtôn $\qty{30}{keV}$ từ thiên đỉnh sẽ tới được mặt đất ở mực nước biển?
:::

::: figure fig:tel-exr-balloon {fig=a1-04-exr-balloon width=0.8}
Một khí cầu mang một kính thiên văn lên độ cao $\qty{40}{km}$. Ánh sáng từ thiên đỉnh đi qua cột không khí phía trên khí cầu một lần. Ánh sáng từ một nguồn ở cao $\qty{30}{°}$ trên đường chân trời đi qua lượng không khí nhiều gấp đôi. Không theo tỉ lệ.
:::

::: exercise exr:tel-which-band (Kính thiên văn nào?) {level=1 kind=context}
Với mỗi loại ánh sáng, hãy tìm năng lượng của một phôtôn, $E = hc/\lambda$, và nói một kính thiên văn trên mặt đất có thể quan sát nó không, hay nó phải đi đâu. Dùng @fig:tel-atmos-opacity, @fig:tel-xray-depth và @fig:tel-telescopes-spectrum. (a) Vạch vô tuyến của hiđrô ở $\qty{21.106}{cm}$. (b) Vạch tử ngoại của hiđrô gọi là Lyman alpha, ở $\qty{121.567}{nm}$. (c) Ánh sáng của bụi lạnh ở $\qty{850}{\mu m}$. (d) Vạch tia X của sắt ở $\qty{6.4}{keV}$: tìm cả bước sóng của nó.
:::

## Thí nghiệm: bầu trời của bạn tối đến mức nào?

::: exercise exr:tel-lab-dusk (Một bản ghi hoàng hôn ở Thành phố Hồ Chí Minh) {level=2 kind=data}
Một bạn đọc ở Thành phố Hồ Chí Minh làm phần hoàng hôn của @lab:tel-dark-sky ngày 8 tháng 3 năm 2027, một ngày trăng non, với Mặt Trời lặn lúc 18:04. Bản ghi dưới đây là mô phỏng: đó là hoàng hôn mô hình của thí nghiệm được điện thoại mô hình đọc, @fig:tel-exr-lab-dusk.

| số phút sau khi Mặt Trời lặn | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 453 | 223 | 97 | 37 | 14 | 5 | 1 | 0 | 0 | 0 | 0 |

(a) Từ các số đọc ở phút 0 và phút 20, tìm số phút để ánh sáng giảm đi 10 lần. (b) Mặt Trời lặn khi tâm của nó ở dưới đường chân trời $\qty{0.83}{°}$ và hạ xuống $\qty{14.7}{°}$ mỗi giờ. Khi điện thoại chạm ngưỡng dưới của nó, Mặt Trời ở dưới đường chân trời bao nhiêu? (c) Ở Hà Nội ngày 7 tháng 1, ánh sáng giảm 10 lần trong 11,0 phút, và Mặt Trời hạ xuống $\qty{13.0}{°}$ mỗi giờ. Với mỗi thành phố, tìm số độ mà Mặt Trời hạ xuống trong khi ánh sáng giảm 10 lần. Điều đó cho thấy gì? (d) Giữa ngưỡng dưới của điện thoại, 0,5 lx, và một bầu trời đêm không trăng, 0,002 lx, có bao nhiêu lần giảm 10 lần?
:::

::: figure fig:tel-exr-lab-dusk {fig=a1-04-exr-lab-dusk width=0.9}
Bản ghi mô phỏng của @exr:tel-lab-dusk: độ rọi mà điện thoại mô hình đọc được cứ 4 phút một lần sau khi Mặt Trời lặn ở Thành phố Hồ Chí Minh ngày 8 tháng 3 năm 2027, trên một trục lôga. Từ phút thứ 28 điện thoại chỉ 0 (vòng tròn rỗng), dưới ngưỡng dưới 0,5 lx của nó (nét chấm).
:::

::: exercise exr:tel-lab-dipper (Chòm Tiểu Hùng nhìn từ Hà Nội) {level=2 kind=computation}
Một bạn đọc ở Hà Nội nhìn chòm Tiểu Hùng lúc 21:00 ngày 4 tháng 6 năm 2027, một đêm trăng non. Bạn đọc thấy $\delta$ UMi (4,36) ở độ cao $\qty{23.1}{°}$, nhưng không thấy $\eta$ UMi (4,95) ở $\qty{32.4}{°}$. Lấy $k = 0{,}28$. (a) Tìm khối khí quyển và độ mờ đi của mỗi ngôi sao trong hai ngôi sao đó. (b) Giới hạn ở thiên đỉnh nằm giữa hai cấp sao nào? (c) Nếu không hiệu chỉnh cho không khí, bạn đọc sẽ cho khoảng nào? (d) Sao Bắc Cực đứng ở $\qty{20.4}{°}$. Ở thiên đỉnh nó sẽ trông sáng hơn bao nhiêu, tính bằng cấp sao và bằng tỉ số thông lượng?
:::

::: exercise exr:tel-lab-count (Hai lần đếm trong chòm Lạp Hộ) {level=1 kind=computation}
Một bạn đọc ở thành phố đếm được 10 ngôi sao trong cái hộp của chòm Lạp Hộ ở @lab:tel-dark-sky, và một người bạn ở một nơi tối đếm được 44. Cái hộp ở cao trên bầu trời với cả hai người, nên bỏ qua không khí. (a) Tìm hai giới hạn từ bảng đếm. (b) Ngôi sao mờ nhất của người bạn gửi đến thông lượng nhỏ hơn bao nhiêu lần so với ngôi sao mờ nhất của bạn đọc? (c) Người bạn nhìn lại bằng một ống nhòm có khẩu độ $\qty{50}{mm}$. Lấy con ngươi của mắt trong bóng tối là $\qty{7}{mm}$. Theo @eq:tel-gain, người bạn đạt tới giới hạn nào? (d) Vì sao bảng đếm không giúp được người bạn dùng ống nhòm?
:::
