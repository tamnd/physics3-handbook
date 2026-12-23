---
title: Hai chùm sáng
source: content/E3-optics/07-optical-interference/01-ifr-two-beams.md
source_hash: "80d8f95c"
translator: agent
reviewed_by: ""
---

M2 đã cộng sóng của hai loa và tìm thấy các đường âm to và âm nhỏ trong phòng (@sec:itf-two-intensity). Ánh sáng cũng là sóng, nên hai chùm sáng phải tạo ra các vân sáng và vân tối. Thế nhưng hai ngọn đèn trong phòng không bao giờ vẽ các dải tối lên tường. Ánh sáng khác ở chỗ nào, và ta cộng hai sóng ánh sáng như thế nào? Mục này cộng trường của hai chùm sáng, tìm xem các vân của chúng rõ đến mức nào, rồi tìm các điều kiện mà ánh sáng cần.

## Cộng hai trường

Chùm sáng mang điện trường dao động ngang chùm khoảng $5 \times 10^{14}$ lần mỗi giây. Xét hai chùm sáng cùng tần số gặp nhau tại một điểm, với trường của chúng dọc theo cùng một đường thẳng. Trường tại điểm đó là tổng của hai trường, vì các phương trình Maxwell là tuyến tính. Như ở M2, ta viết mỗi trường là phần thực của trường phức, $E_j(t) = \mathrm{Re}\,[\tilde{E}_j e^{i\omega t}]$. Cho chùm thứ nhất có biên độ phức $E_1$, và chùm thứ hai sớm pha hơn chùm thứ nhất một độ lệch pha $\delta$, sao cho $\tilde{E}_2 = E_2 e^{i\delta}$.

Không mắt hay đầu thu nào bám theo được các dao động của trường. Chúng đo độ rọi năng lượng, tức công suất trung bình trên mỗi đơn vị diện tích trong nhiều chu kì. Với sóng trong không khí, @eq:lit-irradiance cho $I = \tfrac12 c\varepsilon_0 E_0^2$. Với biên độ phức $\tilde{E}$, biên độ $E_0$ là môđun $\lvert\tilde{E}\rvert$, nên $I = \tfrac12 c\varepsilon_0\lvert\tilde{E}\rvert^2$.

::: derivation der:ifr-two-beam (Độ rọi năng lượng của hai chùm sáng)
Biên độ phức của tổng là $E_1 + E_2e^{i\delta}$, và bình phương môđun của tổng là
$$ \lvert E_1 + E_2e^{i\delta} \rvert^2 = (E_1 + E_2e^{i\delta})(E_1 + E_2e^{-i\delta}) = E_1^2 + E_2^2 + E_1E_2\,(e^{i\delta} + e^{-i\delta}) = E_1^2 + E_2^2 + 2E_1E_2\cos\delta . $$
Nhân với $\tfrac12 c\varepsilon_0$. Riêng mỗi chùm cho $I_j = \tfrac12 c\varepsilon_0 E_j^2$, nên $E_1E_2$ trở thành $\sqrt{I_1I_2}$, và
$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\delta . $$ {#eq:ifr-two-beam}
:::

Đây là @eq:itf-two-general của M2, giờ áp dụng cho độ rọi năng lượng của ánh sáng. Số hạng cuối là số hạng giao thoa. Hình ảnh gồm những chỗ sáng và chỗ tối mà số hạng này tạo ra gọi là **giao thoa hai chùm**. Các biên độ phức là những mũi tên trong mặt phẳng, tức các phasor ở @fig:ifr-phasors. Độ rọi năng lượng tỉ lệ với bình phương độ dài của tổng các mũi tên. Với $E_2 = 0{,}6E_1$ và $\delta = 60^\circ$, tổng có độ dài $1{,}4E_1$, và $I = 1{,}96I_1$. Ở $\delta = 180^\circ$, hai mũi tên chỉ ngược nhau, và $I$ giảm còn $0{,}16I_1$.

::: figure fig:ifr-phasors {fig=e3-07-phasors width=0.8}
Hai phasor và tổng của chúng, nối đuôi nhau. (a) $E_2 = 0{,}6E_1$ quay đi góc $\delta = 60^\circ$, và tổng $E$ có độ dài $1{,}4E_1$. (b) Ở $\delta = 180^\circ$, hai phasor chỉ ngược nhau, và tổng có độ dài $0{,}4E_1$.
:::

Độ lệch pha đến từ đường đi. Ánh sáng cần thời gian $L_\mathrm{opt}/c$ để đi hết quãng đường có quang lộ $L_\mathrm{opt}$ (@eq:lit-optical-path). Vì vậy hai chùm sáng từ cùng một nguồn tới điểm đó theo hai đường sẽ lệch nhịp nhau theo hiệu quang lộ $\Delta L_\mathrm{opt}$ của hai đường, và
$$ \delta = \frac{2\pi\,\Delta L_\mathrm{opt}}{\lambda} , $$ {#eq:ifr-phase}
trong đó $\lambda$ là bước sóng trong chân không. Sự phản xạ có thể thêm nửa vòng, như @sec:ifr-films cho thấy. Hiệu đường đi bằng một bước sóng, khoảng nửa micrômét, làm $\delta$ quay trọn một vòng. Vì vậy hai chùm sáng có thể cảm nhận sự thay đổi đường đi nhỏ hơn sợi tóc rất nhiều.

@fig:ifr-two-beam vẽ @eq:ifr-two-beam theo $\delta$. Độ rọi năng lượng lớn nhất, bằng $(\sqrt{I_1} + \sqrt{I_2})^2$, khi $\delta$ là một số nguyên vòng. Độ rọi năng lượng nhỏ nhất, bằng $(\sqrt{I_1} - \sqrt{I_2})^2$, khi độ lệch pha là một số lẻ nửa vòng. Trung bình của $\cos\delta$ trong một vòng bằng không, nên độ rọi năng lượng trung bình là $I_1 + I_2$. Những chỗ tối không phá hủy ánh sáng: ánh sáng thiếu ở đó nằm ở những chỗ sáng, như M2 đã thấy với âm thanh (@sec:itf-energy).

::: figure fig:ifr-two-beam {fig=e3-07-two-beam width=1 interactive=ifr-two-beams}
Độ rọi năng lượng của hai chùm sáng theo độ lệch pha $\delta$, tính theo đơn vị $I_1$, với giá trị trung bình $I_1 + I_2$ là đường nét đứt. (a) Hai chùm bằng nhau: $I$ chạy từ $4I_1$ về không. (b) $I_2 = I_1/4$: $I$ chạy từ $I_\mathrm{max} = 2{,}25I_1$ tới $I_\mathrm{min} = 0{,}25I_1$. Trong hình động, hãy đặt hai độ rọi năng lượng và độ lệch pha, rồi xem các phasor và điểm trên đường cong thay đổi theo.
:::

## Độ rõ của vân

Một chùm có thể yếu đến mức nào trước khi các vân biến mất? Câu trả lời nằm ở độ tương phản của các vân, đại lượng so sánh những chỗ sáng với những chỗ tối.

::: definition def:ifr-visibility (Độ rõ của vân)
**Độ rõ của vân** đối với các vân có độ rọi năng lượng lớn nhất $I_\mathrm{max}$ và độ rọi năng lượng nhỏ nhất $I_\mathrm{min}$ là
$$ \mathcal{V} = \frac{I_\mathrm{max} - I_\mathrm{min}}{I_\mathrm{max} + I_\mathrm{min}} . $$ {#eq:ifr-visibility-def}
Độ rõ bằng 1 khi những chỗ tối hoàn toàn đen, và bằng 0 khi không có vân nào.
:::

Với hai chùm sáng, @eq:ifr-two-beam cho $I_\mathrm{max} - I_\mathrm{min} = 4\sqrt{I_1I_2}$ và $I_\mathrm{max} + I_\mathrm{min} = 2(I_1 + I_2)$, nên
$$ \mathcal{V} = \frac{2\sqrt{I_1 I_2}}{I_1 + I_2} . $$ {#eq:ifr-visibility}
Hai chùm bằng nhau cho $\mathcal{V} = 1$. Chùm có công suất bằng một phần tư chùm kia cho 0,8, như ở @fig:ifr-two-beam (b). Ngay cả chùm chỉ có một phần trăm công suất cũng cho $\mathcal{V} = 0{,}198$, và các vân này dễ thấy. Các trường cộng lại, chứ không phải các công suất, và một phần trăm công suất là mười phần trăm trường. @exr:ifr-max-visibility chứng tỏ rằng $\mathcal{V}$ không bao giờ vượt quá 1.

::: example ex:ifr-glass-faces (Hai mặt của tấm thủy tinh)
Ánh sáng lục \qty{550}{nm} chiếu dọc theo pháp tuyến lên tấm mỏng bằng thủy tinh N-BK7 có $n = 1{,}51852$. Mặt trước phản xạ một chùm. Chùm thứ hai đi qua mặt trước, phản xạ ở mặt sau rồi lại đi qua mặt trước. Tìm $I_2/I_1$ và độ rõ của các vân do hai chùm tạo ra. Bỏ qua các chùm yếu hơn nảy nhiều hơn một lần.

*Ước lượng.* Mỗi mặt phản xạ khoảng 4 phần trăm, và chùm thứ hai mất vài phần trăm mỗi lần đi qua mặt trước. Vậy hai chùm gần bằng nhau, và $\mathcal{V}$ phải gần bằng 1.

*Lời giải.* @eq:frs-normal-rt cho $R = (0{,}51852/2{,}51852)^2 = 0{,}04239$ ở mỗi mặt. Với độ rọi năng lượng tới $I_0$, chùm thứ nhất có $I_1 = RI_0$. Chùm thứ hai đi qua mặt trước, phản xạ rồi lại đi qua, nên $I_2 = (1 - R)\,R\,(1 - R)\,I_0$. Khi đó
$$ \frac{I_2}{I_1} = (1 - R)^2 = 0.9170 , \qquad \mathcal{V} = \frac{2\sqrt{0.9170}}{1.9170} = 0.99906 . $$

*Kiểm tra.* Chùm nảy thêm một lần bên trong tấm mang $R^2(1 - R)^2I_0$, khoảng $0{,}0016I_1$, nên bỏ qua chùm này chỉ thay đổi rất ít.
:::

## Vì sao ánh sáng cần cẩn thận

Hai mặt của cửa sổ cho các chùm sáng bằng nhau như vậy, thế nhưng cửa sổ không cho thấy vân hay màu nào. Chương 6 đã cộng công suất của các chùm sáng từ cửa sổ, chứ không cộng trường của chúng (@sec:frs-energy). Phần này cho thấy vì sao cách làm đó đúng.

Câu trả lời nằm ở nguồn sáng. Ngọn đèn phát ánh sáng từ rất nhiều nguyên tử. Mỗi nguyên tử phát một đợt sóng ngắn với pha riêng, như M2 đã mô tả với âm thanh (@sec:itf-random-phases). Vì vậy pha của ánh sáng đèn nhảy ngẫu nhiên, hàng triệu lần trong một mili giây. Hai ngọn đèn nhảy pha độc lập, nên độ lệch pha $\delta$ của chúng lang thang qua mọi giá trị. Khi đó trung bình của $\cos\delta$ bằng không, và các độ rọi năng lượng cộng lại (@eq:itf-incoherent). @fig:ifr-phase-jumps cho thấy mô hình mô phỏng của hai nguồn như vậy.

::: figure fig:ifr-phase-jumps {fig=e3-07-phase-jumps width=1}
Mô hình mô phỏng của hai ngọn đèn, không phải số liệu đo. Pha của mỗi nguồn nhảy tới giá trị ngẫu nhiên mới vào những thời điểm ngẫu nhiên, trung bình mỗi khoảng thời gian $\tau$ một lần. (a) Pha $\phi_1$ và $\phi_2$ của hai nguồn. (b) Giá trị $\cos\delta$ của hiệu hai pha, và trung bình chạy. Trung bình này tiến về không, nên số hạng giao thoa mất đi trong một phép đo.
:::

Một nguồn được tách thành hai chùm thì hành xử khác. Mỗi lần pha của nguồn nhảy, cả hai chùm đều nhận được bước nhảy đó, nên $\delta$ giữ nguyên, nhưng chỉ khi hai chùm tới cùng lúc. Nếu một đường dài hơn, hai phần ánh sáng gặp nhau tại điểm đó đã rời nguồn vào những thời điểm khác nhau. Khi đó chúng đến từ những đợt sóng khác nhau, và pha của chúng không liên quan với nhau. Khoảng thời gian mà nguồn giữ được pha là thời gian kết hợp $\tau_\mathrm{c}$ của nguồn. Trong thời gian này, ánh sáng đi được độ dài kết hợp $\ell_\mathrm{c} = c\tau_\mathrm{c}$.

Độ dài kết hợp phụ thuộc vào độ trải bước sóng của ánh sáng. Các vân của bước sóng $\lambda$ và của $\lambda + \Delta\lambda$ bắt đầu cùng nhau ở chỗ hai đường đi bằng nhau. Qua mỗi vân, màu thứ hai tụt lại $\Delta\lambda/\lambda$ vân. Sau khoảng $\lambda/\Delta\lambda$ vân, những chỗ sáng của màu này lấp đầy những chỗ tối của màu kia. Vì vậy các vân mờ đi khi hiệu đường đi đạt khoảng
$$ \ell_\mathrm{c} \approx \frac{\lambda^2}{\Delta\lambda} , $$ {#eq:ifr-coherence-length}
một quy tắc mà Chương 8 làm cho chính xác. Ánh sáng trắng trải từ khoảng 400 tới \qty{700}{nm}, nên $\lambda \approx \qty{550}{nm}$ và $\Delta\lambda \approx \qty{300}{nm}$. Khi đó $\ell_\mathrm{c} \approx 550^2/300\ \mathrm{nm} \approx \qty{1}{\micro m}$, và ánh sáng trắng chỉ tạo ra vân ở những chỗ mà hai đường đi bằng nhau với sai lệch khoảng một micrômét.

Cửa sổ dày \qty{3}{mm} đưa chùm thứ hai đi xa hơn chùm thứ nhất khoảng \qty{9}{mm} quang lộ. Quãng này bằng hàng nghìn độ dài kết hợp, nên công suất của hai chùm cộng lại, như Chương 6 đã giả thiết. Màng xà phòng dày vài phần mười micrômét, và hai chùm của màng chênh nhau ít hơn một độ dài kết hợp. Vì vậy màng cho thấy màu, còn cửa sổ thì không. Laser giữ được pha qua hàng xentimét hoặc hơn, và ánh sáng laser tạo ra vân ngay cả khi hai đường đi chênh nhau nhiều hơn thế rất nhiều.

Thêm một điều kiện nữa đến từ chính các trường, vì chỉ những phần của hai trường nằm dọc theo cùng một đường thẳng mới cộng với nhau. Hai chùm có trường vuông góc nhau, một thẳng đứng và một nằm ngang, cho $I = I_1 + I_2$ tại mọi điểm (@exr:ifr-crossed). Vậy vân của ánh sáng cần một nguồn được tách thành hai chùm, hai đường đi bằng nhau với sai lệch trong phạm vi $\ell_\mathrm{c}$, và các trường không vuông góc nhau. @sec:ifr-young tách sóng theo bề ngang mặt sóng bằng hai khe, và @sec:ifr-films tách sóng ở các mặt của màng mỏng.

::: check chk:ifr-two-beams
1. Hai chùm sáng có $I_1 = \qty{4.0}{W/m^2}$ và $I_2 = \qty{1.0}{W/m^2}$ gặp nhau. Tìm $I_\mathrm{max}$, $I_\mathrm{min}$ và độ rõ của các vân.
2. Hai chùm sáng \qty{600}{nm} từ cùng một nguồn tới một điểm với hiệu quang lộ \qty{0.75}{\micro m}. Tìm $\delta$, và cho biết điểm đó sáng, tối hay ở giữa.
3. Trường của một chùm bằng 10 phần trăm trường của chùm kia. Tìm độ rõ của các vân.
4. Vì sao hai đèn pha của ô tô không tạo ra vân trên tường?
:::
