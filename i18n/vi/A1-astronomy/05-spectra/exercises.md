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

## Quang phổ vạch

::: exercise exr:spc-paschen (Vạch đầu tiên của dãy Paschen) {level=1 kind=computation}
Một nguyên tử hiđrô rơi từ mức $n = 4$ xuống mức $n = 3$. (a) Dùng @eq:spc-levels để tìm năng lượng của photon theo electronvôn. (b) Tìm bước sóng của nó trong chân không. (c) NIST cho vạch này, Paschen $\alpha$, ở $\qty{1875.13}{nm}$ trong không khí [@kramida2026]. Mô hình có phù hợp không, đến ba chữ số của $\qty{13.6}{eV}$? (d) Mắt có thấy được vạch này không?
:::

::: exercise exr:spc-ionization (Tách electron ra khỏi nguyên tử) {level=2 kind=computation}
(a) Dãy Lyman kết thúc ở chỗ electron rơi từ rất xa, $n = \infty$, xuống mức 1. Tìm bước sóng của giới hạn này từ @eq:spc-levels và @eq:spc-photon-energy. (b) Một photon $\qty{80}{nm}$ gặp một nguyên tử hiđrô ở trạng thái cơ bản. Nó có giải phóng được electron không? Nếu có, electron rời đi với động năng bao nhiêu? (c) Một đám mây hiđrô nguội, với mọi nguyên tử ở trạng thái cơ bản, nằm trước một ngôi sao nóng. Giải thích vì sao nó cho các vạch tối của dãy Lyman nhưng không cho vạch Balmer tối nào. (d) Một nguyên tử phải nhận bao nhiêu năng lượng từ trạng thái cơ bản trước khi nó có thể hấp thụ H$\alpha$?
:::

::: exercise exr:spc-mystery-lamp (Một đèn chứa hai chất khí) {level=2 kind=data}
@fig:spc-exr-mystery-lamp cho thấy các vạch nhìn thấy của một đèn chứa hai trong số các nguyên tố của @fig:spc-element-strips. (a) Đọc bước sóng của các vạch với sai số khoảng $\qty{2}{nm}$. (b) Hai nguyên tố nào có trong đèn? Hãy nêu các vạch quyết định điều đó. (c) Một người bạn nói rằng vạch vàng gần $\qty{588}{nm}$ cho thấy có natri. Các vạch khác nói gì?
:::

::: figure fig:spc-exr-mystery-lamp {fig=a1-05-exr-mystery-lamp width=0.8}
Các vạch nhìn thấy của một đèn chứa hai chất khí, với bước sóng trong không khí lấy từ Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026], trên một trục có vạch chia cứ mỗi $\qty{10}{nm}$ (@exr:spc-mystery-lamp).
:::

::: exercise exr:spc-kirchhoff-cloud (Ba cách nhìn một ngôi sao) {level=1 kind=context}
Một ngôi sao nóng nằm trong một đám mây khí loãng, nguội hơn ngôi sao, có một khe hở ở một phía, @fig:spc-exr-kirchhoff-cloud. Ba người quan sát nhìn theo các mũi tên. Mỗi người thấy loại quang phổ nào? Định luật Kirchhoff về quang phổ nào áp dụng trong mỗi trường hợp?
:::

::: figure fig:spc-exr-kirchhoff-cloud {fig=a1-05-exr-kirchhoff-cloud width=0.8}
Một ngôi sao nóng trong một đám mây khí loãng, hình vẽ không theo tỉ lệ. Người quan sát 1 nhìn ngôi sao qua đám mây, người quan sát 2 nhìn đám mây bên cạnh ngôi sao, với nền trời tối phía sau, và người quan sát 3 nhìn ngôi sao qua một khe hở của đám mây (@exr:spc-kirchhoff-cloud).
:::

## Các vạch của Mặt Trời

::: exercise exr:spc-sodium-lamp (Các photon từ một đèn đường) {level=2 kind=computation}
Một đèn đường natri phát ánh sáng với công suất $\qty{18}{W}$, gần như toàn bộ trong các vạch D. Lấy năng lượng của mỗi photon từ @ex:spc-sodium-photon. (a) Mỗi giây đèn phát ra bao nhiêu photon? (b) Bạn đứng cách đèn $\qty{10}{m}$, và đèn phát ánh sáng đều theo mọi hướng. Mỗi giây có bao nhiêu photon của nó đi vào mắt bạn qua một đồng tử có đường kính $\qty{5}{mm}$? (c) Vì sao ánh sáng của đèn trông mịn chứ không lấm tấm như hạt?
:::

::: exercise exr:spc-helium-mass (Heli theo số nguyên tử và theo khối lượng) {level=3 kind=derivation}
Các nhà thiên văn cho độ phổ biến của một nguyên tố theo thang logarit: 12 cộng với logarit cơ số 10 của số nguyên tử của nó trên mỗi nguyên tử hiđrô. Bản thân hiđrô có giá trị 12. Asplund và các cộng sự cho heli độ phổ biến 10,914 [@asplund2021]. (a) Có bao nhiêu nguyên tử heli trên mỗi nguyên tử hiđrô? Bao nhiêu nguyên tử hiđrô trên mỗi nguyên tử heli? (b) Một nguyên tử heli có khối lượng gấp 3,971 lần một nguyên tử hiđrô. Tìm tỉ số $Y/X$ của các tỉ lệ khối lượng. (c) Với $Z = 0{,}0139$ và $X + Y + Z = 1$, tìm $X$ và $Y$, và so sánh chúng với các giá trị của @sec:spc-sun-lines. (d) Nếu bỏ qua các nguyên tố nặng hơn, hiđrô chiếm bao nhiêu phần các nguyên tử của Mặt Trời?
:::

## Dịch chuyển Doppler

::: exercise exr:spc-earth-orbit (Trái Đất cũng chuyển động) {level=1 kind=computation}
Trái Đất đi quanh Mặt Trời với tốc độ $\qty{29.8}{km/s}$ (@ex:sky-orbit-speed). Một ngôi sao ở xa nằm trong mặt phẳng quỹ đạo, theo hướng của mũi tên dài trên @fig:spc-exr-earth-orbit. (a) Ở chỗ nào trong các chỗ A đến D thì Trái Đất đi thẳng về phía ngôi sao, và ở chỗ nào thì đi thẳng ra xa nó? (b) Chuyển động của Trái Đất làm vạch H$\alpha$ của ngôi sao, ở $\qty{656.28}{nm}$, dịch đi bao nhiêu ở hai chỗ đó? (c) Ngôi sao đi ra xa Mặt Trời với tốc độ $\qty{20.0}{km/s}$. Một người quan sát trên Trái Đất đo được vận tốc xuyên tâm bao nhiêu ở A, B, C và D? (d) Vì sao các nhà thiên văn phải hiệu chỉnh mọi vận tốc xuyên tâm đo được theo chuyển động của Trái Đất?
:::

::: figure fig:spc-exr-earth-orbit {fig=a1-05-exr-earth-orbit width=0.5}
Quỹ đạo của Trái Đất quanh Mặt Trời, nhìn từ phía bắc, với Trái Đất ở bốn chỗ cách nhau một phần tư năm và mũi tên vận tốc của nó ở mỗi chỗ. Mũi tên dài chỉ về một ngôi sao ở xa trong mặt phẳng quỹ đạo. Không theo tỉ lệ (@exr:spc-earth-orbit).
:::

::: exercise exr:spc-resolving-speed (Tốc độ nhỏ nhất mà một máy quang phổ thấy được) {level=1 kind=computation}
Một máy quang phổ có năng suất phân giải $R$ tách được hai vạch có bước sóng khác nhau $\lambda/R$ (@sec:spc-prism-grating). (a) Chứng tỏ rằng vận tốc xuyên tâm làm một vạch dịch đi $\lambda/R$ là $c/R$, như nhau với mọi vạch. (b) Tìm nó với $R = 1000$ và với $R = 100\,000$. (c) Cần năng suất phân giải bao nhiêu để tách hai mép Mặt Trời trong @ex:spc-sun-edge, mà các vạch H$\alpha$ của chúng khác nhau $\qty{0.0088}{nm}$?
:::

::: exercise exr:spc-galaxy-lines (Hai vạch của một thiên hà) {level=2 kind=computation}
Các vạch K và H của canxi ion hóa nằm ở $\qty{393.366}{nm}$ và $\qty{396.847}{nm}$ trong không khí khi đứng yên [@kramida2026]. Trong quang phổ của một thiên hà, chúng ở $\qty{399.27}{nm}$ và $\qty{402.80}{nm}$, đọc đến $\qty{0.01}{nm}$. (a) Tìm dịch chuyển đỏ từ mỗi vạch. (b) Tìm vận tốc xuyên tâm từ mỗi vạch theo @eq:spc-radial-velocity. (c) Việc đọc đến $\qty{0.01}{nm}$ cho độ bất định nào của tốc độ? Hai vạch có phù hợp nhau không? (d) Bạn chờ đợi vạch H$\alpha$ của thiên hà này, khi đứng yên ở $\qty{656.28}{nm}$, ở đâu?
:::

::: exercise exr:spc-binary (Cân một sao đôi bằng các vạch của nó) {level=2 kind=data}
@fig:spc-exr-binary cho các vận tốc xuyên tâm của hai ngôi sao của một sao đôi, từ độ dịch của các vạch của chúng trong tám ngày. Các số đọc là mô phỏng. (a) Đọc chu kì $P$, vận tốc xuyên tâm $\gamma$ của cả cặp, và nửa khoảng dao động $K_\mathrm{A}$ và $K_\mathrm{B}$ của hai sao. (b) Cả hai sao đi quanh khối tâm chung của chúng. Sao nào nặng hơn, và nặng hơn bao nhiêu lần (@ex:binary-masses)? (c) Coi các quỹ đạo là đường tròn nhìn từ cạnh bên. Mỗi sao chuyển động trên một đường tròn bán kính $K P/(2\pi)$. Tìm khoảng cách $a$ giữa hai sao theo au. (d) Tìm hai khối lượng theo định luật thứ ba của Kepler ở dạng của @ex:binary-masses. (e) Hai vạch H$\alpha$ cách nhau bao nhiêu nanômét khi hai sao chuyển động nhanh nhất dọc theo đường ngắm?
:::

::: figure fig:spc-exr-binary {fig=a1-05-exr-binary width=1}
Các vận tốc xuyên tâm của hai sao A và B của một sao đôi theo thời gian, mô phỏng với độ bất định $\qty{3}{km/s}$ cho mỗi số đọc, cùng các đường cong khớp với chúng. Đường nằm ngang đứt nét là vận tốc xuyên tâm của cả cặp (@exr:spc-binary).
:::

::: exercise exr:spc-sun-synodic (Trái Đất đuổi theo mép Mặt Trời) {level=3 kind=derivation}
@ex:spc-sun-edge tìm chu kì của Mặt Trời từ độ dịch ở hai mép của nó. Trái Đất đi quanh Mặt Trời cùng chiều với chiều quay của Mặt Trời. Coi trục của Mặt Trời vuông góc với đường ngắm. (a) Trái Đất chuyển động với tốc độ $v_\mathrm{E}$ vuông góc với đường đến Mặt Trời, ở khoảng cách $d = \qty{1}{au}$. Chứng tỏ rằng chuyển động này cộng thêm $+v_\mathrm{E} R_\odot/d$ vào vận tốc xuyên tâm của một mép và $-v_\mathrm{E} R_\odot/d$ vào mép kia. (b) Chứng tỏ rằng $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr})$, và tìm nó theo km/s. (c) Chứng tỏ rằng hai mép cho chu kì $T_\mathrm{syn}$ của sự quay của Mặt Trời nhìn từ Trái Đất đang chuyển động, và chu kì $T_\mathrm{sid}$ so với các sao suy ra từ $1/T_\mathrm{sid} = 1/T_\mathrm{syn} + 1/(\qty{1}{yr})$. (d) Lấy $T_\mathrm{syn} = \qty{25.2}{d}$. Tìm $T_\mathrm{sid}$.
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
