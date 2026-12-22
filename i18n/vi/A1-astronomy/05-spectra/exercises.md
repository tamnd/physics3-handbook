---
title: Bài tập
source: content/A1-astronomy/05-spectra/exercises.md
source_hash: "beaaf8d3"
translator: agent:m1ch12
reviewed_by: ""
---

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
