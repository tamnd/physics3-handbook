---
title: "Thí nghiệm: đĩa CD như một tinh thể"
source: content/Q1-modern-physics/05-compton-effect/07-xry-cd-lab.md
source_hash: "7a571da6"
translator: agent
reviewed_by: ""
---

Ở Mục 2, tinh thể có khoảng cách mặt phẳng đã biết dùng để đo bước sóng tia X (@sec:xry-bragg). Ở đây vai trò đổi ngược, ở thang lớn hơn: laser đỏ có bước sóng đã biết đo khoảng cách rãnh của đĩa CD. Đĩa là cách tử, và các rãnh đóng vai các mặt phẳng. Rãnh cách nhau $\qty{1.6}{\micro m}$, còn ánh sáng có $\lambda = \qty{0.65}{\micro m}$. Vậy tỉ số $\lambda/d$ cùng cỡ với tia X và tinh thể ở Mục 2. Chỉ với thước kẻ và tấm bìa, bạn đo được bước rãnh của đĩa CD và đĩa DVD, rồi so với tiêu chuẩn.

## Rãnh đĩa như cách tử

Nghiêng đĩa CD dưới ngọn đèn, bạn sẽ thấy nó ánh lên nhiều màu. Lí do nằm ở mặt dữ liệu: mặt này mang một rãnh xoắn ốc gồm các hố nhỏ, chạy từ trong ra ngoài. Các vòng rãnh cách nhau $\qty{1.6}{\micro m}$, và tiêu chuẩn của đĩa cho phép sai lệch $\pm\qty{0.1}{\micro m}$ [@ecma130]. Đĩa DVD xếp các vòng sít hơn, cách nhau $(0{,}74 \pm 0{,}03)\ \mathrm{\mu m}$ [@ecma267]. Trên bề rộng chùm laser, cỡ một milimét, các vòng rãnh thẳng và song song. Vậy mỗi mảnh nhỏ của đĩa là cách tử phản xạ có khoảng cách vạch $d$.

Khi chùm sáng chiếu vuông góc lên cách tử như vậy, mỗi vạch phản xạ lại một sóng nhỏ. Theo hướng lệch góc $\theta$ so với pháp tuyến, sóng từ hai vạch kề nhau đi lệch nhau quãng đường $d\sin\theta$. Chúng cộng lại ở những hướng mà hiệu này bằng số nguyên lần bước sóng. Đây là điều kiện cách tử của máy quang phổ bằng điện thoại, @eq:cri-grating: $d\sin\theta_n = n\lambda$. Các vết sáng của các bậc $n = \pm 1, \pm 2, \ldots$ nằm dọc theo bán kính của đĩa, vuông góc với các rãnh. Bậc $n = 0$ đi thẳng ngược về theo chùm tới.

Các rãnh nằm trong lớp nhựa, sâu khoảng $\qty{1.2}{mm}$ dưới mặt đĩa CD và $\qty{0.6}{mm}$ dưới mặt đĩa DVD. Ánh sáng bị khúc xạ khi ra khỏi lớp nhựa, nhưng điều này không làm đổi góc của các bậc. Trong nhựa có chiết suất $n_\mathrm{p}$, bước sóng là $\lambda/n_\mathrm{p}$, nên bậc $n$ rời các rãnh ở $\sin\theta_\mathrm{in} = n\lambda/(n_\mathrm{p}d)$. Tại mặt phẳng của đĩa, định luật Snell cho $\sin\theta_n = n_\mathrm{p}\sin\theta_\mathrm{in} = n\lambda/d$, và $n_\mathrm{p}$ biến mất.

Thước đo góc chỉ đọc được các góc này tới cỡ một độ, nên ta đo hai độ dài thay cho góc. Tấm bìa có lỗ nhỏ đặt song song với đĩa, cách đĩa $L$, và chùm sáng đi qua lỗ (@fig:xry-cd-setup). Hai vết sáng của bậc $n$ rơi lên tấm bìa cách nhau $D_n$, nên $\tan\theta_n = D_n/(2L)$. Với $\sin\theta_n = D_n/\sqrt{D_n^2 + 4L^2}$, điều kiện cách tử cho khoảng cách rãnh:

$$ d = n\lambda\,\frac{\sqrt{D_n^2 + 4L^2}}{D_n} . $$ {#eq:xry-cd-spacing}

Công thức này đúng khi chùm sáng gặp đĩa theo phương vuông góc và tấm bìa song song với đĩa. Hãy đo khoảng cách giữa hai vết sáng của cùng một bậc, đừng đo từ lỗ tới một vết. Khi đĩa hơi nghiêng, hai vết dịch cùng chiều, nên khoảng cách giữa chúng thay đổi ít hơn nhiều.

::: figure fig:xry-cd-setup {fig=q1-05-cd-setup width=1}
Thí nghiệm nhìn từ trên xuống, vẽ đúng tỉ lệ cho đĩa CD với $d = \qty{1.6}{\micro m}$, laser $\qty{650}{nm}$ và $L = \qty{80}{mm}$. Chùm sáng đi qua lỗ trên tấm bìa và gặp đĩa theo phương vuông góc. Các bậc $n = \pm 1$ và $\pm 2$ quay về tấm bìa, nơi hai vết của bậc $n$ cách nhau $D_n$; bậc $n = 0$ đi ngược qua lỗ.
:::

::: example ex:xry-cd-spots (Vết sáng rơi ở đâu)
Laser đỏ $\qty{650}{nm}$ chiếu vuông góc lên đĩa CD có $d = \qty{1.6}{\micro m}$, và tấm bìa đặt ở $L = \qty{80}{mm}$. Tìm $D_1$ và $D_2$. Có bậc ba không?

*Lời giải.* Với $n = 1$, $\sin\theta_1 = 0{,}650/1{,}6 = 0{,}40625$, nên $\theta_1 = \qty{23.97}{°}$ và $D_1 = 2L\tan\theta_1 = \qty{71.1}{mm}$. Với $n = 2$, $\sin\theta_2 = 0{,}8125$, $\theta_2 = \qty{54.34}{°}$ và $D_2 = \qty{223.0}{mm}$. Bậc ba cần $\sin\theta_3 = 1{,}219$, không góc nào có sin như vậy, nên đĩa CD cho hai bậc ở mỗi bên. Đĩa DVD với $d = \qty{0.74}{\micro m}$ chỉ cho bậc một, ở $\theta_1 = \qty{61.45}{°}$.
:::

Độ bất định của $d$ đến từ ba số đo $D_n$, $L$ và $\lambda$. Thay đổi nhỏ của mỗi số đo làm $d$ thay đổi theo tỉ lệ

$$ \left(\frac{u_d}{d}\right)^2 = \cos^4\theta_n\left[\left(\frac{u_D}{D_n}\right)^2 + \left(\frac{u_L}{L}\right)^2\right] + \left(\frac{u_\lambda}{\lambda}\right)^2 . $$ {#eq:xry-cd-uncertainty}

Thừa số $\cos^4\theta_n$ làm góc lớn dễ chịu hơn. Ở $\theta = \qty{55}{°}$, sai số 1 phần trăm của $D_n$ hay $L$ chỉ gây ra 0,33 phần trăm cho $d$. Nhưng bước sóng góp vào trọn vẹn, và không cách chọn góc nào làm phần của nó nhỏ đi.

## Thí nghiệm

::: lab lab:xry-cd-grating (Bước rãnh của đĩa CD và đĩa DVD) {kind=home kit=optics}
*Mục tiêu.* Đo khoảng cách rãnh của đĩa CD và đĩa DVD từ góc của các bậc, rồi so với các tiêu chuẩn.

*Dụng cụ.* Bút laser đỏ loại 2, công suất dưới $\qty{1}{mW}$, có ghi bước sóng trên nhãn. Đĩa CD và đĩa DVD không còn dùng. Tờ bìa trắng khổ A4, bút chì và thước kẻ $\qty{30}{cm}$ có vạch milimét. Vài quyển sách để giữ các thứ đứng thẳng, và băng dính.

*Các bước.*

1. Dùng bút chì chọc lỗ cỡ $\qty{3}{mm}$ ở giữa tấm bìa, cách mép dài $\qty{6}{cm}$. Dựng tấm bìa đứng trên bàn, tựa vào quyển sách, mép dài ở dưới.
2. Đặt bút laser lên chồng sách sau tấm bìa sao cho chùm sáng đi qua lỗ, song song với mặt bàn và cao $\qty{6}{cm}$. Dán chặt nút bấm bằng băng dính hoặc dùng dây chun.
3. Dựng đĩa CD đứng trên mép, mặt sáng bóng quay về tấm bìa. Dán đĩa vào quyển sách để đĩa đứng thẳng và song song với tấm bìa. Lúc này tâm đĩa ở ngang chùm sáng. Dịch đĩa để chùm sáng chạm đĩa cách tâm khoảng $\qty{4}{cm}$ về một bên. Khi đó bán kính của đĩa tại vết sáng nằm ngang, và các bậc trải dọc theo tấm bìa.
4. Đặt khoảng cách từ tấm bìa tới mặt đĩa là $L = \qty{80}{mm}$. Xoay đĩa tới khi bậc $n = 0$ quay về đúng lỗ và hai vết của mỗi bậc cách đều lỗ.
5. Dùng bút chì đánh dấu tâm mỗi vết sáng trên tấm bìa. Tắt laser, rồi đo $D_1$ và $D_2$ giữa hai dấu của mỗi bậc.
6. Làm tương tự với đĩa DVD ở $L = \qty{60}{mm}$, khoảng cách mà bậc một của nó rơi lên tấm bìa.

*Phân tích.*

1. Với mỗi bậc, tìm $\theta_n$ từ $\tan\theta_n = D_n/(2L)$ và tìm $d$ từ @eq:xry-cd-spacing.
2. Tìm $u_d$ từ @eq:xry-cd-uncertainty. Lấy $u_D = u_L = \qty{1}{mm}$ cho việc đọc thước. Nhãn bút laser đỏ ghi $\qty{650}{nm}$, nhưng các điốt cùng loại khác nhau vài nanômét, nên lấy $u_\lambda = \qty{10}{nm}$.
3. So mỗi giá trị $d$ với giá trị của tiêu chuẩn. Chênh lệch nên nhỏ hơn khoảng hai lần độ bất định tổng hợp.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo thật. Chúng lấy từ mô hình với laser $\qty{655}{nm}$, đĩa CD có $d = \qty{1.600}{\micro m}$ và đĩa DVD có $d = \qty{0.740}{\micro m}$. Mỗi vết có sai số đọc ngẫu nhiên $\qty{0.7}{mm}$, và mỗi $D_n$ được làm tròn tới $\qty{0.5}{mm}$. Phần phân tích dùng giá trị trên nhãn, $\lambda = \qty{650}{nm}$.

| Đĩa | Bậc $n$ | $L$ (mm) | $D_n$ (mm) | $\theta_n$ | $d$ (µm) | $u_d$ (µm) |
| --- | --- | --- | --- | --- | --- | --- |
| CD | 1 | 80,0 | 71,0 | $\qty{23.93}{°}$ | 1,603 | 0,035 |
| CD | 2 | 80,0 | 228,5 | $\qty{55.00}{°}$ | 1,587 | 0,025 |
| DVD | 1 | 60,0 | 229,0 | $\qty{62.34}{°}$ | 0,734 | 0,012 |

*Kết quả.* Với bậc hai của đĩa CD, @eq:xry-cd-uncertainty có ba phần: $\qty{0.002}{\micro m}$ từ $D_2$, $\qty{0.007}{\micro m}$ từ $L$ và $\qty{0.024}{\micro m}$ từ $\lambda$, nên $d = (1{,}587 \pm 0{,}025)\ \mathrm{\mu m}$. Giá trị này thấp hơn $\qty{1.6}{\micro m}$ của tiêu chuẩn $\qty{0.013}{\micro m}$, nằm trong dung sai $\pm\qty{0.1}{\micro m}$ [@ecma130]. Đĩa DVD cho $d = (0{,}734 \pm 0{,}012)\ \mathrm{\mu m}$, so với $(0{,}74 \pm 0{,}03)\ \mathrm{\mu m}$ [@ecma267]. @fig:xry-cd-result cho ba số đo cùng với đường của hai tiêu chuẩn.

*Những điểm cần nghi ngờ.* Bậc một và bậc hai của đĩa CD dùng chung $L$ và $\lambda$. Vì thế sai số của chúng tương quan, với hệ số 0,80. Giá trị trung bình của hai bậc có $u_d = \qty{0.029}{\micro m}$, lớn hơn của riêng bậc hai, vì phần do $\lambda$ không giảm khi lấy trung bình. Hiệu của chúng gần như không phụ thuộc $\lambda$: $(0{,}016 \pm 0{,}022)\ \mathrm{\mu m}$, nên hai bậc phù hợp nhau. Bước sóng là nguồn sai số lớn nhất, và bản ghi cho thấy điều đó. Trong mô hình, laser có $\qty{655}{nm}$, nên mọi giá trị $d$ ở trên thấp đi 0,8 phần trăm. Mức này nhỏ hơn độ bất định của bước sóng, và không số đọc nào để lộ ra nó. Độ sâu của rãnh dưới lớp nhựa đẩy mỗi vết ra ngoài chưa tới $\qty{1}{mm}$, nằm trong $u_D$.

*Bản ghi của bạn.* Lập bảng như trên với các số đọc của bạn. Nếu đã làm máy quang phổ bằng điện thoại ở @lab:cri-phone-spectrometer, bạn hãy dùng nó đo bước sóng laser tới khoảng $\qty{1}{nm}$. Rồi xem $u_d$ giảm thế nào. Bút laser lục $\qty{532}{nm}$ có bậc ba trên đĩa CD. Nhưng bậc này đi ra ở $\qty{85.95}{°}$, gần như sát mặt đĩa, nên trượt khỏi tấm bìa.

::: safety
Chỉ dùng bút laser loại 2, công suất dưới $\qty{1}{mW}$, có nhãn. Không bao giờ chiếu vào mắt, vào người hay vào con vật. Không bao giờ nhìn dọc theo chùm sáng hay nhìn vào ánh phản xạ từ đĩa. Giữ chùm sáng cao hơn mặt bàn vài xentimét, và giữ mắt cao hơn chùm sáng và các bậc của nó. Tắt laser trước khi dịch đĩa hay tấm bìa, và trước khi cúi xuống bàn.
:::
:::

::: figure fig:xry-cd-result {fig=q1-05-cd-result width=0.8}
Bản ghi mẫu mô phỏng, không phải số đo: $\sin\theta_n$ tính từ các vết sáng theo $n\lambda$ với $\lambda = \qty{650}{nm}$. Các chấm tròn đặc là đĩa CD, vòng tròn rỗng là đĩa DVD. Mỗi đường có hệ số góc $1/d$ của tiêu chuẩn, và hình nêm tô màu của nó phủ dung sai [@ecma130; @ecma267]. Bậc chỉ tồn tại dưới đường chấm chấm $\sin\theta = 1$, nên đĩa DVD chỉ có một bậc với ánh sáng đỏ. Sai số của $\sin\theta_n$ nhỏ hơn các chấm; sai số của $\lambda$ dịch cả ba điểm sang ngang cùng nhau.
:::

## Đĩa CD và tinh thể

Đĩa CD và muối mỏ đều phân loại sóng theo quãng đường đi, nhưng hình học khác nhau. Các rãnh của đĩa CD nằm trên cùng một mặt, nên sóng từ các vạch chỉ cần khớp nhau dọc theo mặt đó. Mỗi bước sóng ngắn hơn $d$ đều có góc của mình, và ánh sáng trắng tách thành các màu. Tinh thể còn có các mặt phẳng xếp chồng theo chiều sâu, và sóng từ mọi mặt phẳng cũng phải khớp nhau. Điều này chỉ xảy ra ở góc trượt của định luật Bragg, @eq:xry-bragg. Vì thế tinh thể xoay ở góc bất kì gần như không phản xạ gì, còn đĩa CD luôn phản xạ quang phổ.

Hai loại góc cũng được đo khác nhau. Góc cách tử $\theta_n$ đo từ pháp tuyến của đĩa. Góc Bragg là góc trượt đo từ các mặt phẳng, và chùm tia đổi hướng một góc $2\theta$ (@fig:xry-bragg-angle).

Tỉ số $\lambda/d$ quyết định các bậc rơi ở đâu. Laser đỏ trên đĩa CD có $\lambda/d = 0{,}41$, trên đĩa DVD là $0{,}88$. Vạch K-alpha của molypđen trên muối mỏ, $\qty{71.07}{pm}$ trên $d = \qty{281.94}{pm}$, có tỉ số $0{,}25$. Cả ba tỉ số đều nằm giữa 0,1 và 1, nên thước kẻ hay máy quang phổ đo được góc của các bậc. Ánh sáng nhìn thấy trên muối mỏ có tỉ số gần 1800, và khi đó không có bậc nào. Tia X trên đĩa CD có tỉ số cỡ $4 \times 10^{-5}$, và các bậc của chúng lệch khỏi chùm tia chưa tới một phần trăm độ.
