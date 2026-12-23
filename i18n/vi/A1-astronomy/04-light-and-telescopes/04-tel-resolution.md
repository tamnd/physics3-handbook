---
title: Độ phân giải
source: content/A1-astronomy/04-light-and-telescopes/04-tel-resolution.md
source_hash: "6c4fd68a"
translator: agent:m1ch12
reviewed_by: ""
---

Kính thiên văn thu ánh sáng, nhưng nó còn cho thấy chi tiết: hai ngôi sao sát nhau, mép của một miệng hố, các dải mây của một hành tinh. Điều gì giới hạn chi tiết nhỏ nhất? Có hai điều. Ánh sáng là một sóng, nên nó tỏa ra khi đi qua khẩu độ. Và không khí phía trên kính thiên văn không đứng yên, nên nó làm nhòe ảnh. Ở đây ta tìm cả hai giới hạn, và các cách vượt qua chúng.

## Nhiễu xạ qua một lỗ tròn

Giới hạn thứ nhất đến từ chính sóng ánh sáng. Một sóng đi qua một lỗ mở sẽ tỏa vào vùng bóng, đó là sự nhiễu xạ của M2 (@sec:itf-diffraction). Mỗi điểm của lỗ mở phát ra sóng, và tổng của chúng cho hình ảnh trên một màn ở xa (@sec:itf-huygens). Với một khe rộng $a$, hướng tối đầu tiên ở $\sin\theta = \lambda/a$, @eq:itf-gap-zero. Cũng phép cộng ấy trên một lỗ tròn đường kính $D$ thì khó hơn, nhưng George Airy đã giải bài toán này năm 1835 [@airy1835]. @exr:tel-airy-grid làm nó bằng máy tính. Ảnh của một ngôi sao là một đĩa sáng có các vòng mờ bao quanh, gọi là *ảnh nhiễu xạ Airy*, @fig:tel-airy. Cường độ của nó ở góc $\theta$ là
$$ \frac{I}{I_0} = \left[\frac{2 J_1(x)}{x}\right]^2 , \qquad x = \frac{\pi D \sin\theta}{\lambda} , $$ {#eq:tel-airy}
trong đó $I_0$ là cường độ ở tâm và $J_1$ là một hàm Bessel, mà ở đây ta coi như một đường cong đã biết. Không điểm đầu tiên của nó ở $x = 3{,}832$. Vậy vòng tối đầu tiên ở $\sin\theta = 3{,}832\,\lambda/(\pi D) = 1{,}22\,\lambda/D$.

::: figure fig:tel-airy {fig=a1-04-airy width=1}
Ảnh nhiễu xạ Airy của một lỗ tròn đường kính $D$, theo @eq:tel-airy. (a) Ảnh của một ngôi sao, với thang độ đậm được kéo giãn để các vòng mờ hiện ra. Mũi tên chỉ vòng tối đầu tiên ở $1{,}22\,\lambda/D$. (b) Mặt cắt theo $\theta D/\lambda$, với góc nhỏ (nét liền), cùng hình nhiễu xạ của một khe rộng $D$ theo @eq:itf-gap-intensity (nét đứt). Khe có không điểm đầu tiên ở $\lambda/D$.
:::

Đĩa này rộng hơn một chút so với hình nhiễu xạ của một khe cùng bề rộng. Lí do là một lỗ tròn hẹp hơn $D$ ở xa đường giữa của nó. Phần đĩa bên trong vòng tối đầu tiên chứa 84 phần trăm ánh sáng. Vòng sáng nhất chỉ có cường độ bằng 1,75 phần trăm cường độ ở tâm. Ngay cả một kính thiên văn hoàn hảo cũng biến một ngôi sao, một điểm, thành một đĩa có bán kính góc $1{,}22\,\lambda/D$. Khẩu độ lớn hơn hay bước sóng ngắn hơn cho một đĩa nhỏ hơn.

## Tiêu chuẩn Rayleigh

Hai ngôi sao sát nhau cho hai ảnh nhiễu xạ Airy, và vì ánh sáng của hai ngôi sao không giao thoa, các cường độ của chúng cộng lại (@eq:itf-incoherent). Góc nhỏ nhất mà ở đó hai điểm còn được thấy tách rời là **độ phân giải góc**. Lord Rayleigh đề xuất một quy tắc cho nó năm 1879 [@rayleigh1879]. Hai điểm như nhau vừa được phân giải khi tâm của ảnh này rơi vào vòng tối đầu tiên của ảnh kia. Với góc nhỏ, điều này cho
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} , $$ {#eq:tel-rayleigh}
tính bằng radian. Quy tắc này dành cho hai điểm sáng như nhau và một kính thiên văn chỉ bị giới hạn bởi nhiễu xạ. Ở khoảng cách này, tổng của hai hình nhiễu xạ giảm xuống 73,5 phần trăm của các đỉnh tại điểm giữa hai ảnh, @fig:tel-rayleigh. Chỗ lõm biến mất khi gần hơn $0{,}78\,\theta_\mathrm{R}$, và hai ảnh thành một hình bầu dục.

::: figure fig:tel-rayleigh {fig=a1-04-rayleigh width=1 interactive=tel-rayleigh}
Hai ngôi sao như nhau nhìn qua một lỗ tròn, ở khoảng cách bằng 1,5 lần, 1 lần và 0,6 lần giới hạn Rayleigh $\theta_\mathrm{R}$ của @eq:tel-rayleigh. Trên: các ảnh, đậm hơn ở chỗ nhiều ánh sáng hơn. Dưới: ánh sáng dọc theo đường qua hai ngôi sao, hai hình nhiễu xạ đơn (nét đứt) và tổng của chúng (nét liền). Ở $\theta_\mathrm{R}$ tổng giảm xuống 0,735 của các đỉnh; ở $0{,}6\,\theta_\mathrm{R}$ nó chỉ có một đỉnh.
:::

Nhưng tiêu chuẩn này là một quy ước, không phải một ranh giới sắc nét. Một người quan sát cẩn thận có thể tách các cặp gần hơn một chút, với một đầu thu tốt và hình dạng đã biết của ảnh nhiễu xạ.

::: example ex:tel-hubble (Hubble và Mặt Trăng)
Kính thiên văn không gian Hubble có gương $D = \qty{2.4}{m}$ [@nasa2026hubble]. Hãy tìm giới hạn nhiễu xạ của nó ở $\lambda = \qty{500}{nm}$, và chi tiết nhỏ nhất nó có thể phân giải trên Mặt Trăng, ở khoảng cách $d = \qty{384400}{km}$.

Theo @eq:tel-rayleigh,
$$ \theta_\mathrm{R} = 1.22 \times \frac{\qty{500e-9}{m}}{\qty{2.4}{m}} = \qty{2.54e-7}{rad} = \qty{0.052}{″} . $$
Ở Mặt Trăng, góc này trải trên $s = d\,\theta_\mathrm{R} = \qty{3.844e8}{m} \times \qty{2.54e-7}{rad} = \qty{98}{m}$. Hai điểm trên Mặt Trăng phải cách nhau khoảng $\qty{100}{m}$ thì Hubble mới cho thấy chúng tách rời. Để được thấy là một miệng hố, có vành và đáy, một chỗ trũng phải trải trên vài lần khoảng ấy, cỡ vài trăm mét.
:::

Mắt là một khẩu độ nhỏ: với đồng tử $\qty{3}{mm}$ ban ngày, @eq:tel-rayleigh cho $\qty{46}{″}$ ở $\qty{550}{nm}$. Mắt bình thường của bảng Snellen thấy các chi tiết một phút cung, $\qty{60}{″}$ [@snellen1862]. Mức đó kém hơn một chút so với giới hạn nhiễu xạ của đồng tử.

## Độ nhòe khí quyển

Nhiễu xạ mới chỉ là giới hạn thứ nhất, và trên mặt đất không khí đặt ra một giới hạn tệ hơn. Không khí phía trên kính thiên văn không đứng yên. Các túi khí ấm hơn và lạnh hơn, có chiết suất hơi khác nhau, trôi qua chùm sáng và làm nhăn mặt sóng của ánh sáng sao. David Fried đo mức độ nhăn ấy bằng một độ dài, $r_0$, nay gọi là tham số Fried. Đó là đường kính mà trên đó mặt sóng vẫn gần như phẳng [@fried1966]. Một khẩu độ nhỏ hơn $r_0$ thấy một ảnh sắc nét nhưng di chuyển và chập chờn độ sáng. Với mắt, đó là sự lấp lánh của sao. Nhưng một khẩu độ lớn hơn $r_0$ thấy ảnh vỡ ra. Sự nhòe ảnh của một ngôi sao do không khí gọi là **độ nhòe khí quyển** (seeing). Bề rộng của nó vào khoảng
$$ \theta_\mathrm{s} \approx \frac{\lambda}{r_0} , $$ {#eq:tel-seeing}
dù kính thiên văn lớn đến đâu. Với $r_0 = \qty{10}{cm}$ ở $\lambda = \qty{500}{nm}$, $\theta_\mathrm{s} = \qty{1.03}{″}$. Những địa điểm tốt nhất trên mặt đất cho ảnh cỡ vài phần mười giây cung [@fraknoi2022, Section 6.2]. Vậy một kính thiên văn $\qty{10}{m}$ cho thấy chi tiết gần bằng một kính $\qty{10}{cm}$. Nó thu được gấp 10 000 lần ánh sáng, nhưng giới hạn nhiễu xạ $\qty{0.0126}{″}$ của nó bị mất.

@fig:tel-seeing là một mô hình tính toán của điều này. Trong một lần phơi sáng ngắn, ngắn hơn thời gian không khí kịp thay đổi, ảnh là một đám những đốm sáng nhỏ. Mỗi đốm sáng nhỏ cỡ đĩa Airy, và đám đốm rộng khoảng $\lambda/r_0$. Nhưng trong một lần phơi sáng dài, các đốm sáng di chuyển và hòa thành một vết nhòe mịn. Trong mô hình, vết nhòe này rộng khoảng $\lambda/r_0$ ở nửa độ cao đỉnh. Đỉnh của nó nhỏ hơn 3 phần trăm đỉnh khi không có không khí.

::: figure fig:tel-seeing {fig=a1-04-seeing width=1 interactive=tel-seeing}
Một mô hình tính toán của ảnh một ngôi sao qua kính thiên văn đường kính $D = 10\,r_0$. (a) Không có không khí: ảnh nhiễu xạ Airy. (b) Một lần phơi sáng ngắn qua một màn không khí ngẫu nhiên có thống kê của Fried [@fried1966]: một đám đốm sáng. (c) Tổng của 100 lần phơi sáng ngắn: một vết nhòe mịn rộng khoảng $\lambda/r_0$. (d) Một lần phơi sáng ngắn với quang học thích ứng loại bỏ các nếp nhăn rộng của màn. Mỗi ô được chia theo điểm sáng nhất của chính nó; vạch thước là $10\,\lambda/D$.
:::

## Quang học thích ứng

Nếu đo được các nếp nhăn của không khí thì cũng khử được chúng. Horace Babcock đề xuất điều này năm 1953 [@babcock1953]. Các hệ đo các nếp nhăn của mặt sóng và khử chúng ngay khi chúng thay đổi gọi là **quang học thích ứng**, @fig:tel-ao-loop. Một cảm biến mặt sóng đo các nếp nhăn trong ánh sáng của một ngôi sao sáng gần mục tiêu. Một máy tính biến chúng thành các thiết lập cho một gương mỏng có hình dạng được đẩy bởi các bộ chấp hành phía sau, gọi là gương biến dạng. Quang học thích ứng của Keck hiệu chỉnh ánh sáng đến 1000 lần mỗi giây, và làm ảnh sắc nét hơn 10 đến 20 lần [@keck2026]. Một tia laser tạo ra một sao dẫn nhân tạo ở trên cao trong không khí khi không có sao sáng nào gần mục tiêu [@keck2026].

::: figure fig:tel-ao-loop {fig=a1-04-ao-loop width=0.9}
Vòng điều khiển của quang học thích ứng, sơ đồ không theo tỉ lệ. Ánh sáng của một ngôi sao đến với mặt sóng nhăn và rơi lên một gương biến dạng. Một bộ tách chùm gửi một phần ánh sáng đến cảm biến mặt sóng. Một máy tính biến các nếp nhăn còn lại thành các thiết lập mới cho các bộ chấp hành sau gương. Phần ánh sáng còn lại, với mặt sóng phẳng, đi đến máy ảnh.
:::

Trong mô hình của @fig:tel-seeing, ô (d), gương loại bỏ các nếp nhăn rộng, với một bộ chấp hành cho mỗi $r_0$ trên bề ngang khẩu độ. Đỉnh của ảnh trở lại khoảng 0,7 giá trị của nó khi không có không khí. Quang học thích ứng hoạt động tốt nhất ở vùng hồng ngoại [@fraknoi2022, Section 6.2], vì $r_0$ tăng theo bước sóng. Vậy có ít mảng mặt sóng hơn và lớn hơn cần hiệu chỉnh (@exr:tel-seeing-ao). ELT có một gương biến dạng gắn ngay trong kính thiên văn, là gương thứ tư của nó [@eso2026].

## Giao thoa kế

Một tấm gương đơn chỉ có thể lớn đến một mức nào đó, nhưng hai kính thiên văn có thể làm việc như một. Hai kính thiên văn cách nhau một khoảng $B$ có thể kết hợp ánh sáng của chúng, và khi đó cặp kính cho thấy chi tiết xuống đến một góc khoảng
$$ \theta \approx \frac{\lambda}{B} , $$ {#eq:tel-interferometer}
là góc mà ở đó các đường đi từ một nguồn đến hai kính thiên văn chênh nhau một bước sóng. Khoảng cách $B$ là đường đáy, và dụng cụ này là một *giao thoa kế*. Nó không thu nhiều ánh sáng hơn các kính thiên văn của nó, nhưng nó phân giải như một khẩu độ có kích thước bằng đường đáy. Kính thiên văn Chân trời Sự kiện (EHT) nối các kính thiên văn vô tuyến trên khắp Trái Đất ở $\lambda = \qty{1.3}{mm}$ [@eht2019]. Đường đáy của nó tối đa bằng đường kính Trái Đất, $B = 2 \times \const{R_E_mean} = \qty{1.274e7}{m}$. Khi đó @eq:tel-interferometer cho $\theta = \qty{1.02e-10}{rad}$, tức $\qty{2.1e-5}{″}$. Năm 2019 nó cho thấy vành sáng quanh lỗ đen của thiên hà M87, rộng $\qty{4.2e-5}{″}$ [@eht2019]. @fig:tel-resolution-scale đặt các góc này cạnh nhau.

::: figure fig:tel-resolution-scale {fig=a1-04-resolution-scale width=1}
Chi tiết nhỏ nhất trên một trục góc logarit, tính bằng giây cung. Mắt: một phút cung [@snellen1862]. Không khí: độ nhòe khoảng $\qty{1}{″}$, một giá trị điển hình. Các giới hạn nhiễu xạ của @eq:tel-rayleigh: Hubble ở $\qty{500}{nm}$, JWST ở $\qty{2}{\mu m}$ và ELT ở $\qty{2.2}{\mu m}$. Kính thiên văn Chân trời Sự kiện (EHT), với @eq:tel-interferometer cho đường đáy bằng đường kính Trái Đất ở $\qty{1.3}{mm}$. Chấm rỗng là vành sáng của lỗ đen M87 [@eht2019].
:::

::: example ex:tel-jupiter (Một hành tinh như Sao Mộc ở 10 parsec)
Sao Mộc có bán kính xích đạo $\qty{71492}{km}$ [@williams2024jupiter], nên đường kính là $\qty{142984}{km}$. Khẩu độ nào sẽ phân giải được đĩa của một hành tinh cỡ này quanh một ngôi sao ở $\qty{10}{pc}$, với ánh sáng $\qty{500}{nm}$?

Parsec là khoảng cách mà ở đó 1 au tạo thành một góc một giây cung, $\qty{3.086e16}{m}$, nên hành tinh ở $d = \qty{3.086e17}{m}$. Đĩa của nó chiếm
$$ \theta = \frac{\qty{1.42984e8}{m}}{\qty{3.086e17}{m}} = \qty{4.63e-10}{rad} = \qty{9.6e-5}{″} . $$
Đặt $\theta_\mathrm{R} = \theta$ trong @eq:tel-rayleigh cho
$$ D = 1.22 \times \frac{\qty{500e-9}{m}}{\qty{4.63e-10}{rad}} = \qty{1.3}{km} . $$
Đây là một ước tính về kích thước: một gương rộng hơn một kilômét. Gương đó phải đặt trong không gian, vì độ nhòe $\qty{1}{″}$ của khí quyển lớn hơn $\theta$ khoảng 10 000 lần. ELT, với $\qty{39}{m}$, còn nhỏ 34 lần. Hành tinh lại nằm cạnh một ngôi sao sáng hơn nó rất nhiều. Ở cách ngôi sao $\qty{5.2}{au}$, như Sao Mộc cách Mặt Trời, nó chỉ cách ngôi sao $\qty{0.52}{″}$.
:::

::: check chk:tel-resolution
1. Giới hạn nhiễu xạ của một kính thiên văn thay đổi bao nhiêu khi khẩu độ tăng gấp đôi? Khi bước sóng tăng gấp đôi?
2. Một kính thiên văn $\qty{4}{m}$ trên núi có độ nhòe khí quyển $\qty{0.8}{″}$. Trong ánh sáng nhìn thấy, cái gì giới hạn chi tiết của nó, nhiễu xạ hay không khí?
3. Vì sao hai kính thiên văn cách nhau $\qty{100}{m}$ phân giải chi tiết nhỏ hơn mỗi kính riêng lẻ, nhưng không cho thấy những ngôi sao mờ hơn?
:::
