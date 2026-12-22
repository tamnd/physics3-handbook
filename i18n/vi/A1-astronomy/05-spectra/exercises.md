---
title: Bài tập
source: content/A1-astronomy/05-spectra/exercises.md
source_hash: "fd436889"
translator: agent:m1ch12
reviewed_by: ""
---

## Lăng kính và cách tử

::: exercise exr:spc-newton-band (Kích thước dải màu của Newton) {level=2 kind=data}
Dải màu của Newton, @fig:spc-exr-newton-band, rơi trên một bức tường cách lăng kính 22 foot, tức 264 inch. Lỗ trên cửa chớp rộng một phần tư inch, và lăng kính đặt sát lỗ [@newton1672]. (a) Ánh sáng chỉ của một màu tạo ra một ảnh tròn của Mặt Trời, rộng bằng bề rộng của dải. Mỗi điểm của lỗ gửi đi một hình nón ánh nắng có góc mở bằng góc mà Mặt Trời chắn. Từ bề rộng của dải trừ đi bề rộng của lỗ, hãy tìm góc này theo phút cung. So sánh nó với góc mà Mặt Trời chắn, chừng nửa độ. (b) Dải màu là một hàng các ảnh tròn như thế, mỗi màu một ảnh. Tìm góc mà lăng kính làm lệch ánh sáng tím nhiều hơn ánh sáng đỏ. (c) Newton chờ đợi một vết tròn. Chiều dài của dải lớn hơn bề rộng của nó bao nhiêu lần?
:::

::: figure fig:spc-exr-newton-band {fig=a1-05-exr-newton-band width=1}
Dải màu của Newton trên tường, theo đúng tỉ lệ, từ các kích thước trong bức thư của ông [@newton1672]. Trên tường của ông dải màu đứng dọc; ở đây nó nằm ngang, với màu tím ở bên trái. Các đường tròn nét đứt là các ảnh tròn mà chỉ ánh sáng tím và chỉ ánh sáng đỏ tạo ra (@exr:spc-newton-band).
:::

::: exercise exr:spc-grating-angles (Sáu vạch từ một ngọn đèn) {level=1 kind=data}
Một ngọn đèn được nhìn qua một cách tử có 500 vạch trên mỗi milimét, với ánh sáng chiếu vuông góc lên cách tử. @fig:spc-exr-grating-angles cho góc của sáu vạch ở một phía của chùm đi thẳng, đo từ chùm đó. (a) Coi mọi vạch đều ở bậc một và tìm bước sóng của nó từ @eq:spc-grating. (b) Ba bước sóng bạn tìm được nằm trong vùng hồng ngoại, nhưng các vạch đó trông có màu tím, lam và lục. Chứng tỏ rằng chúng là bậc hai của ba vạch đầu tiên. (c) Trong đèn có nguyên tố nào? So sánh với @fig:spc-element-strips.
:::

::: figure fig:spc-exr-grating-angles {fig=a1-05-exr-grating-angles width=1}
Các vạch của một ngọn đèn nhìn qua một cách tử có 500 vạch trên mỗi milimét, ở một phía của chùm đi thẳng, với góc của mỗi vạch so với chùm đó (@exr:spc-grating-angles). Các góc là mô hình của một phép đo: chúng được tính từ các bước sóng trong không khí của Cơ sở dữ liệu Phổ nguyên tử NIST [@kramida2026] và làm tròn đến 0,01°.
:::

::: exercise exr:spc-echelle (Một cách tử thưa ở bậc cao) {level=3 kind=computation}
Một cách tử cho độ phân giải cao, cách tử echelle, chỉ có 31,6 vạch trên mỗi milimét nhưng được dùng ở góc lớn, gần $\theta = \qty{63}{°}$. Coi ánh sáng chiếu vuông góc lên nó, như @eq:spc-grating giả định; một cách tử echelle thật được đặt nghiêng, điều này làm thay đổi các con số nhưng không thay đổi ý tưởng. (a) Bậc nào của H-alpha, $\qty{656.279}{nm}$ trong không khí, đi ra gần $\qty{63}{°}$ nhất, và dưới góc nào? (b) Chùm sáng chiếu lên $\qty{100}{mm}$ của cách tử. Tìm năng suất phân giải và hiệu bước sóng nhỏ nhất mà nó tách được ở H-alpha. (c) Một vạch bị dịch đi $\Delta\lambda$ thuộc về một nguồn chuyển động dọc theo đường ngắm với tốc độ $v = c\,\Delta\lambda/\lambda$ (@eq:spc-radial-velocity). Tốc độ nào ứng với $\Delta\lambda$ của câu (b)? (d) Những bước sóng nào của các bậc $m - 1$ và $m + 1$ đi ra dưới cùng góc với H-alpha? Vì sao một máy chụp phổ echelle cần một bộ phận thứ hai tán ánh sáng theo phương vuông góc với bộ phận thứ nhất?
:::

## Ánh sáng của vật nóng

::: exercise exr:spc-three-curves (Ba ngôi sao qua các đường cong của chúng) {level=1 kind=data}
@fig:spc-exr-three-curves cho phổ của ba ngôi sao A, B và C, mỗi phổ được co giãn để có cùng độ cao đỉnh. Coi mỗi ngôi sao là một vật đen. (a) Đọc bước sóng tại đỉnh của mỗi phổ. (b) Tìm nhiệt độ của mỗi ngôi sao từ @eq:spc-wien. (c) Ngôi sao nào trông hơi đỏ, ngôi sao nào trắng và ngôi sao nào hơi xanh lam? (d) Một mét vuông của ngôi sao nào phát ra công suất lớn nhất, và lớn gấp bao nhiêu lần một mét vuông của ngôi sao lạnh nhất? Bạn có đọc được điều này từ hình không?
:::

::: figure fig:spc-exr-three-curves {fig=a1-05-exr-three-curves width=1}
Phổ của ba ngôi sao A, B và C, coi như các vật đen và mỗi phổ được co giãn để đỉnh của nó có độ cao 1, theo bước sóng, với một đường lưới sau mỗi 100 nm (@exr:spc-three-curves). Dải màu đánh dấu vùng nhìn thấy.
:::

::: exercise exr:spc-giant (Một sao khổng lồ có nhiệt độ của Mặt Trời) {level=1 kind=computation}
Một sao khổng lồ có cùng nhiệt độ bề mặt với Mặt Trời, $\qty{5772}{K}$, và bán kính gấp 10 lần. Coi cả hai là vật đen. (a) Hai ngôi sao có cùng màu không? Phổ của mỗi ngôi sao có đỉnh ở đâu? (b) So sánh công suất mà một mét vuông của sao khổng lồ phát ra với công suất của một mét vuông của Mặt Trời. (c) Sao khổng lồ có độ trưng gấp bao nhiêu lần Mặt Trời? (d) Một ngôi sao thứ hai có độ trưng bằng sao khổng lồ nhưng có bán kính của Mặt Trời. Tìm nhiệt độ của nó, và cho biết phổ của nó có đỉnh ở đâu.
:::

::: exercise exr:spc-sun-from-flux (Nhiệt độ của Mặt Trời từ thông lượng của nó) {level=2 kind=computation}
Bên trên khí quyển, ánh nắng mang thông lượng $F = \qty{1361}{W/m^2}$ đến Trái Đất ở khoảng cách trung bình $\qty{1}{au}$ [@kopp2011]. (a) Công suất của Mặt Trời đi qua một mặt cầu bán kính $\qty{1}{au}$ cũng đi qua bề mặt của Mặt Trời. Chứng tỏ rằng mỗi mét vuông của bề mặt phát ra $M = F\,(\mathrm{au}/R_\odot)^2$, và tính $M$ với $\mathrm{au} = \const{au}$ và $R_\odot = \const{R_sun}$. (b) Tìm nhiệt độ hiệu dụng của Mặt Trời từ @eq:spc-stefan. (c) Trong chu kì mười một năm của hoạt động Mặt Trời, $F$ thay đổi chừng 0,1 phần trăm [@kopp2011]. Nhiệt độ hiệu dụng thay đổi bao nhiêu kelvin?
:::

::: exercise exr:spc-stefan-program (Cộng dồn đường cong của Planck) {level=3 kind=computation}
Viết một chương trình ngắn, hoặc một bảng tính, cộng $\pi B_\lambda$ của @eq:spc-planck theo các dải rộng $\qty{1}{nm}$, mỗi dải lấy giá trị ở giữa nó. (a) Với $T = \qty{5772}{K}$, cộng các dải từ $\qty{10}{nm}$ đến $\qty{100}{\mu m}$, và so sánh tổng với $\sigma T^4$ của @eq:spc-stefan. (b) Bao nhiêu phần công suất của một vật đen ở $\qty{5772}{K}$ nằm trong vùng nhìn thấy, từ $\qty{400}{nm}$ đến $\qty{700}{nm}$? (c) Tìm cùng phần đó cho dây tóc của một bóng đèn, coi như một vật đen ở $\qty{2800}{K}$. (d) Các câu (b) và (c) nói gì về bóng đèn dây tóc như một nguồn sáng cho mắt?
:::

## Thí nghiệm: một kính quang phổ bằng đĩa DVD

::: exercise exr:spc-lab-grating (Một cách tử 1000 vạch) {level=1 kind=computation}
Trong kính quang phổ của @lab:spc-dvd-spectroscope, bạn thay đĩa DVD bằng một cách tử truyền qua có 1000 vạch trên một milimét. (a) Ánh sáng của khe phải tới cách tử dưới góc $\alpha$ bằng bao nhiêu để $\qty{550}{nm}$ đi ra dọc theo pháp tuyến ở bậc một? (b) $\qty{400}{nm}$ và $\qty{700}{nm}$ đi ra dưới những góc nào? Trên điện thoại mô hình, với $f = 3000$ điểm ảnh, chúng rơi cách nhau bao nhiêu điểm ảnh? (c) Bậc hai của ánh sáng tím $\qty{380}{nm}$ có chồng lên bậc một của ánh sáng đỏ $\qty{750}{nm}$ không?
:::

::: exercise exr:spc-lab-helium (Heli trong kính quang phổ) {level=2 kind=data}
@fig:spc-exr-lab-helium cho thấy một hàng của ảnh một đèn heli, chụp bằng kính quang phổ của bản ghi mẫu trong @lab:spc-dvd-spectroscope. (a) Dùng phép hiệu chuẩn của bản ghi mẫu để tìm bước sóng của bốn vạch, cùng độ bất định của chúng. (b) NIST cho các vạch nhìn thấy sáng nhất của He I ở $\qty{447.148}{nm}$, $\qty{501.568}{nm}$, $\qty{587.562}{nm}$ và $\qty{667.815}{nm}$ trong không khí [@kramida2026]. Ghép mỗi vạch với một giá trị, và cho biết những vạch nào phù hợp trong phạm vi hai độ lệch chuẩn. (c) Vì sao vạch cuối đọc dài hơn? (d) Trong một bức ảnh chụp một đèn heli cạnh một đèn natri áp suất thấp, bạn có phân biệt được vạch vàng của heli với các vạch D không?
:::

::: figure fig:spc-exr-lab-helium {fig=a1-05-exr-lab-helium width=1}
Một hàng mô phỏng của ảnh một đèn heli qua kính quang phổ của bản ghi mẫu, không phải một phép đo: độ sáng theo điểm ảnh $x$, với số đọc của bốn vạch sáng nhất (@exr:spc-lab-helium).
:::

::: exercise exr:spc-lab-doppler (Một độ dịch Doppler tính bằng điểm ảnh) {level=3 kind=estimation}
Một nguồn có vận tốc xuyên tâm $v_\mathrm{r}$, nhỏ hơn nhiều so với $c$, làm một vạch có bước sóng $\lambda$ dịch đi $\lambda v_\mathrm{r}/c$ (@eq:spc-radial-velocity). (a) Vận tốc xuyên tâm nào làm H$\alpha$ ở $\qty{656.279}{nm}$ dịch đi một điểm ảnh của bản ghi mẫu? (b) Một vận tốc xuyên tâm $\qty{2}{km/s}$ làm H$\alpha$ dịch đi bao nhiêu điểm ảnh? (c) Trái Đất chuyển động trên quỹ đạo với tốc độ $\qty{29.8}{km/s}$. Tốc độ này làm H$\alpha$ dịch đi bao nhiêu điểm ảnh? Hãy ước lượng cần bao nhiêu bức ảnh, mỗi bức đọc với sai số 1 điểm ảnh, để đo độ dịch này đến một phần ba của chính nó, và điện thoại được phép xoay bao nhiêu giữa các bức ảnh.
:::
