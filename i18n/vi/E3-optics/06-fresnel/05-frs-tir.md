---
title: Bên trong phản xạ toàn phần
source: content/E3-optics/06-fresnel/05-frs-tir.md
source_hash: "9027a3eb"
translator: agent
reviewed_by: ""
---

Chương 2 thấy rằng khi quá góc giới hạn phản xạ toàn phần, toàn bộ ánh sáng quay trở lại (@sec:rfr-tir). Công thức Fresnel cho thấy thêm hai điều. Sóng phản xạ quay lại với pha bị dịch đi, và độ dịch pha khác nhau với ánh sáng s và ánh sáng p. Ngoài ra, có một trường vươn qua bề mặt một đoạn ngắn, dù trường này không mang công suất đi. Khối thủy tinh dùng điều thứ nhất để tạo ánh sáng phân cực tròn. Khe hẹp dùng điều thứ hai để ánh sáng lọt qua.

## Quá góc giới hạn

Cho ánh sáng trong thủy tinh gặp mặt phân cách với không khí ở góc $\theta_1$ quá góc giới hạn, tức là $n_1\sin\theta_1 > n_2$. Định luật Snell đòi hỏi $\sin\theta_2 = (n_1/n_2)\sin\theta_1 > 1$, và không góc thực nào có sin như vậy. Nhưng công thức Fresnel chỉ cần $\cos\theta_2$. Vì $\cos^2\theta_2 = 1 - \sin^2\theta_2$ âm, nên $\cos\theta_2$ là số ảo. Ta lấy
$$ n_2\cos\theta_2 = -ib , \qquad b = \sqrt{n_1^2\sin^2\theta_1 - n_2^2} , $$ {#eq:frs-tir-cos}
và phần sau sẽ cho thấy vì sao dấu phải là dấu trừ.

Đặt $a = n_1\cos\theta_1$. Khi đó @eq:frs-s cho
$$ r_\mathrm{s} = \frac{a + ib}{a - ib} . $$
Tử số và mẫu số là hai số phức liên hợp, nên có cùng môđun, và $\lvert r_\mathrm{s} \rvert = 1$. Điều này cũng đúng với $r_\mathrm{p}$, nên $R_\mathrm{s} = R_\mathrm{p} = 1$ và toàn bộ công suất quay trở lại, như Chương 2 đã nói.

Tuy vậy, các hệ số không bằng 1 mà là các thừa số pha $e^{i\delta}$ có môđun 1. Số $a + ib$ có góc $\delta_\mathrm{s}/2$ với $\tan(\delta_\mathrm{s}/2) = b/a$, còn số liên hợp có góc $-\delta_\mathrm{s}/2$, nên $r_\mathrm{s} = e^{i\delta_\mathrm{s}}$. Sóng p cho $r_\mathrm{p} = -e^{i\delta_\mathrm{p}}$. Dấu trừ đến từ các mũi tên quy chiếu, như tại góc giới hạn (@sec:frs-coefficients). Hai độ dịch pha là
$$ \tan\frac{\delta_\mathrm{s}}{2} = \frac{\sqrt{n_1^2\sin^2\theta_1 - n_2^2}}{n_1\cos\theta_1} , \qquad \tan\frac{\delta_\mathrm{p}}{2} = \frac{n_1\sqrt{n_1^2\sin^2\theta_1 - n_2^2}}{n_2^2\cos\theta_1} . $$ {#eq:frs-tir-phase}
Cả hai bằng không tại góc giới hạn, nơi $b = 0$, và cùng tăng tới $180^\circ$ khi tới sát mặt. Khi viết sóng dưới dạng $e^{i(\omega t - \mathbf{k}\cdot\mathbf{r})}$, thừa số $e^{i\delta}$ làm sóng phản xạ đạt đỉnh sớm hơn. Vậy tại bề mặt, sóng phản xạ sớm pha hơn sóng tới một lượng $\delta$.

Sóng p luôn sớm pha hơn sóng s, vì tỉ số của hai tang bằng $n_1^2/n_2^2 > 1$. Hiệu $\Delta = \delta_\mathrm{p} - \delta_\mathrm{s}$ suy ra từ quy tắc tính tang của hiệu hai góc. Với $n = n_2/n_1$,
$$ \tan\frac{\Delta}{2} = \frac{\cos\theta_1\sqrt{\sin^2\theta_1 - n^2}}{\sin^2\theta_1} . $$ {#eq:frs-tir-delta}
Hiệu này bằng không tại góc giới hạn và khi tới sát mặt, và lớn nhất ở khoảng giữa (@fig:frs-tir-phase).

::: figure fig:frs-tir-phase {fig=e3-06-tir-phase width=1}
Độ dịch pha trong phản xạ toàn phần ở mặt thủy tinh có $n = 1{,}5168$ với không khí, từ góc giới hạn $41{,}2^\circ$ tới sát mặt. Các đường $\delta_\mathrm{s}$ và $\delta_\mathrm{p}$ tăng từ 0 tới $180^\circ$. Hiệu $\Delta$ của chúng đạt $46{,}4^\circ$ ở $51{,}1^\circ$, và đi qua $45^\circ$ ở $47{,}9^\circ$ và ở $55{,}2^\circ$. Các chấm đánh dấu góc của @ex:frs-tir-phase.
:::

::: example ex:frs-tir-phase (Độ dịch pha của thủy tinh ở 50 độ)
Ánh sáng trong thủy tinh có $n = 1{,}5168$ gặp mặt phân cách với không khí ở $50^\circ$. Tìm $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ và hiệu $\Delta$ của chúng.

*Ước lượng.* Góc giới hạn là $41{,}2^\circ$, và độ dịch pha đi từ 0 ở đó tới $180^\circ$ ở $90^\circ$. Góc $50^\circ$ nằm ở khoảng một phần năm quãng đường, nên độ dịch pha cỡ vài chục độ.

*Lời giải.* $n_1\sin\theta_1 = 1{,}5168 \times 0{,}76604 = 1{,}16194$, nên $b = \sqrt{1{,}16194^2 - 1} = 0{,}59169$. Với $a = 1{,}5168 \times 0{,}64279 = 0{,}97498$, ta có $\tan(\delta_\mathrm{s}/2) = 0{,}60687$. Vậy $\delta_\mathrm{s}/2 = 31{,}25^\circ$ và $\delta_\mathrm{s} = 62{,}5^\circ$. Tiếp theo, $\tan(\delta_\mathrm{p}/2) = 1{,}5168 \times 0{,}59169/0{,}64279 = 1{,}39622$. Vậy $\delta_\mathrm{p}/2 = 54{,}39^\circ$ và $\delta_\mathrm{p} = 108{,}8^\circ$. Hiệu là $\Delta = 46{,}3^\circ$.

*Kiểm tra.* @eq:frs-tir-delta với $n = 1/1{,}5168 = 0{,}65928$ cho $\tan(\Delta/2) = 0{,}64279 \times \sqrt{0{,}58682 - 0{,}43465}/0{,}58682 = 0{,}42730$. Vậy $\Delta/2 = 23{,}14^\circ$ và $\Delta = 46{,}3^\circ$, như trên.
:::

## Khối thoi Fresnel

Độ lệch pha $90^\circ$ giữa hai phần bằng nhau biến ánh sáng phân cực thẳng thành ánh sáng phân cực tròn (@sec:pol-wave-plates). Bản lệch pha làm việc này bằng tinh thể, nhưng chỉ ở một bước sóng. Fresnel thấy rằng hai lần phản xạ toàn phần ở góc có $\Delta = 45^\circ$ cũng làm được như vậy. Với thủy tinh có $n = 1{,}5168$, $\Delta = 45^\circ$ ở $55{,}2^\circ$. Khối thủy tinh có hai đầu cắt theo góc này làm ánh sáng phản xạ hai lần (@fig:frs-rhomb). Ánh sáng phân cực thẳng có trường nghiêng $45^\circ$ so với mặt phẳng tới mang hai phần s và p bằng nhau. Khi ra khỏi khối, ánh sáng phân cực tròn.

::: figure fig:frs-rhomb {fig=e3-06-rhomb width=1}
Khối thoi Fresnel bằng thủy tinh có $n = 1{,}5168$. Ánh sáng đi vào một mặt đầu dọc theo pháp tuyến và gặp các mặt dài hai lần ở $55{,}2^\circ$. Mỗi lần phản xạ toàn phần làm phần p sớm pha hơn phần s $45^\circ$. Ánh sáng phân cực nghiêng $45^\circ$ so với mặt phẳng trang giấy đi vào là phân cực thẳng. Ánh sáng đi ra là phân cực tròn, song song với chùm tới.
:::

Khối thoi dùng được cho mọi màu, vì $\Delta$ chỉ phụ thuộc chiết suất, mà chiết suất thay đổi ít trong vùng khả kiến. N-BK7 có $n = 1{,}52238$ trong ánh sáng lam và 1,51432 trong ánh sáng đỏ [@schott2014nbk7]. Ở $55{,}2^\circ$, hai lần phản xạ cho $90{,}6^\circ$ với ánh sáng lam và $89{,}8^\circ$ với ánh sáng đỏ. Độ trễ của bản tinh thể tỉ lệ với $1/\lambda$. Vì thế bản một phần tư bước sóng cho \qty{550}{nm} tạo khoảng 0,31 bước sóng ở \qty{450}{nm}. Tuy vậy, khối thoi cần chiết suất đủ cao. Hiệu lớn nhất cho bởi $\tan(\Delta_\text{max}/2) = (1 - n^2)/(2n)$, và chỉ đạt $45^\circ$ khi $n_1/n_2 > 1{,}497$.

## Sóng phù du

Sóng truyền qua của @eq:frs-tir-cos không đi vào không khí. Vậy trường ở đó trông thế nào? Dọc theo bề mặt, trường có $k_x = n_1 k_0\sin\theta_1$, do sự khớp pha quyết định, với $k_0 = 2\pi/\lambda_0$. Theo phương vuông góc với bề mặt, $k_z = n_2k_0\cos\theta_2 = -ik_0b$. Vậy thừa số $e^{-ik_zz}$ trở thành $e^{-k_0bz}$, giảm dần theo khoảng cách $z$ vào không khí. Dấu kia của $b$ sẽ cho trường tăng vô hạn ở xa bề mặt, và không nguồn nào nuôi được trường như vậy.

::: definition def:frs-evanescent-wave (Sóng phù du)
**Sóng phù du** chạy dọc theo bề mặt và tắt dần theo phương vuông góc với bề mặt. Khi quá góc giới hạn, trường truyền qua là
$$ \mathbf{E}_\mathrm{T} = \mathbf{E}_{0}\,e^{-\kappa z}\,e^{i(\omega t - k_x x)} , \qquad \kappa = \frac{2\pi}{\lambda_0}\sqrt{n_1^2\sin^2\theta_1 - n_2^2} , $$ {#eq:frs-evanescent}
với $\lambda_0$ là bước sóng trong chân không. Trường giảm $e$ lần sau độ dài suy giảm $1/\kappa$, còn độ rọi năng lượng giảm $e$ lần sau $1/(2\kappa)$.
:::

Đỉnh của sóng phù du vuông góc với bề mặt và di chuyển dọc theo bề mặt cùng với vết ở @sec:frs-boundary. Tốc độ của sóng dọc theo bề mặt là $\omega/k_x = c/(n_1\sin\theta_1)$, nhỏ hơn tốc độ ánh sáng trong không khí. Sóng mang công suất dọc theo bề mặt, nhưng tính trung bình thì không mang công suất qua bề mặt. Trong nửa đầu mỗi chu kì, công suất chảy vào không khí, và trong nửa sau nó chảy ngược lại. Vậy $R = 1$, và sóng phản xạ mang toàn bộ công suất.

::: example ex:frs-decay (Trường vươn xa đến đâu)
Ánh sáng từ laser heli-neon, $\lambda_0 = \qty{632.8}{nm}$, gặp mặt phân cách giữa thủy tinh và không khí ở $50^\circ$. Ở bước sóng này, thủy tinh có $n = 1{,}51509$. Tìm độ dài suy giảm của trường và của độ rọi năng lượng. Ở cách bề mặt \qty{1}{\micro m} trong không khí, còn lại bao nhiêu phần độ rọi năng lượng tại bề mặt?

*Ước lượng.* Ánh sáng cần khoảng trống để quay đầu, và độ dài duy nhất trong bài là bước sóng. Vậy độ dài suy giảm cỡ một phần của $\lambda_0$, tức vài trăm nanômét.

*Lời giải.* $n_1\sin\theta_1 = 1{,}51509 \times 0{,}76604 = 1{,}16063$, nên căn bậc hai trong @eq:frs-evanescent là $\sqrt{1{,}16063^2 - 1} = 0{,}58911$. Khi đó $\kappa = (2\pi/\qty{632.8}{nm}) \times 0{,}58911 = \qty{5.849e-3}{nm^{-1}}$. Trường giảm $e$ lần sau $1/\kappa = \qty{171.0}{nm}$, còn độ rọi năng lượng sau \qty{85.5}{nm}. Ở \qty{1000}{nm}, độ rọi năng lượng đã giảm theo thừa số $e^{-2\kappa z} = e^{-11{,}70} = 8{,}3 \times 10^{-6}$.

*Kiểm tra.* Về đơn vị, một số chia cho một độ dài cho $\kappa$ theo nghịch đảo nanômét. Độ dài suy giảm là $0{,}27\lambda_0$, đúng là một phần của bước sóng. Khi tới sát mặt, độ dài này co lại còn \qty{88.5}{nm}, và gần góc giới hạn nó tăng vô hạn.
:::

## Phản xạ toàn phần bị cản trở

Đặt khối thủy tinh thứ hai sau bề mặt, cách một khe ngắn, trong tầm với của trường phù du. Ở đó trường lại gặp thủy tinh, nơi sóng có $k_x$ này truyền đi được. Một phần ánh sáng vượt qua khe (@fig:frs-ftir). Đây là **phản xạ toàn phần bị cản trở**, và lượng ánh sáng vượt qua phụ thuộc vào bề rộng $d$ của khe. Khi khe rộng vài lần độ dài suy giảm, độ truyền qua giảm theo
$$ T \approx T_0\,e^{-2\kappa d} , $$ {#eq:frs-ftir}
với $T_0$ phụ thuộc vào góc và phân cực. Điều kiện biên tại cả hai mặt cho đường cong đầy đủ, được vẽ ở @fig:frs-ftir. Cơ học lượng tử gặp cùng đường cong này khi electron xuyên qua hàng rào mỏng nhờ hiệu ứng đường hầm (Q3).

::: figure fig:frs-ftir {fig=e3-06-ftir width=1 interactive=frs-ftir}
Phản xạ toàn phần bị cản trở giữa hai lăng kính thủy tinh có $n = 1{,}51509$, ở $45^\circ$ và $\lambda_0 = \qty{632.8}{nm}$. (a) Trường phù du trong khe có bề rộng $d$ vươn tới lăng kính thứ hai, và một phần ánh sáng vượt qua. (b) Độ truyền qua $T_\mathrm{s}$ và $T_\mathrm{p}$ theo $d$, tính từ điều kiện biên tại cả hai mặt. Khe \qty{100}{nm} cho qua 73 phần trăm ánh sáng s, còn khe \qty{400}{nm} cho qua 8 phần trăm. Trong hình động, hãy kéo lăng kính thứ hai lại gần. Chùm truyền qua sẽ mạnh lên, còn chùm phản xạ mờ đi.
:::

Phép gần đúng khớp với đường cong đầy đủ. Ở $45^\circ$, $\kappa = 1/\qty{262}{nm}$ và $T_0 = 1{,}62$ với ánh sáng s. Vậy khe \qty{400}{nm} cho $1{,}62\,e^{-3{,}05} = 0{,}076$, so với 0,078 từ đường cong đầy đủ. Ánh sáng vượt qua không mất khỏi tổng: chùm phản xạ yếu đi đúng lượng đó.

Bạn có thể thấy hiệu ứng này với cốc nước. Nhìn xuống qua nước vào thành cốc theo góc dốc, để mặt trong của thành cốc phản xạ toàn phần và trông như bạc. Ấn ngón tay lên mặt ngoài. Nơi các đường vân da chạm vào thủy tinh, khe nhỏ hơn độ dài suy giảm rất nhiều, và ánh sáng lọt vào da. Vì thế vân tay hiện màu tối trên nền bạc. Máy đọc vân tay hoạt động theo cùng cách, với lăng kính thay cho cốc. Một số bộ chia chùm giữ hai lăng kính cách nhau một khe cố định. Chúng dùng cùng sự rò rỉ này để chia chùm tia theo tỉ lệ chọn trước.

::: check chk:frs-tir
1. Tìm $\delta_\mathrm{s}$ và $\delta_\mathrm{p}$ với thủy tinh có $n = 1{,}5168$ ở $60^\circ$.
2. Phản xạ trong loại thủy tinh này cho $\Delta = 45^\circ$ ở hai góc nào? Vì sao khối thoi Fresnel cần hai lần phản xạ?
3. Tìm độ dài suy giảm của trường với ánh sáng lục \qty{532}{nm} trong nước, $n = 1{,}3334$, ở $60^\circ$, tiếp giáp không khí.
4. Khe \qty{400}{nm} cho qua 8 phần trăm ánh sáng. Ước lượng phần ánh sáng mà khe \qty{800}{nm} cho qua.
:::
