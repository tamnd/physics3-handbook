---
title: Nhiều nguồn
source: content/M2-oscillations-and-waves/12-interference/03-itf-many-sources.md
source_hash: "2ad7bbd4"
translator: agent:m1ch13
reviewed_by: ""
---

Trên tường nhà thờ hay sảnh nhà ga, bạn thường thấy những chiếc hộp cao và hẹp. Trong mỗi hộp là một cột loa nhỏ, loa này nằm trên loa kia. Cột loa đưa âm ra phía mọi người, và chỉ để ít âm đi lên trần. Hai nguồn cho các vùng âm to và âm nhỏ rộng, nhưng nhiều nguồn xếp trên một đường thẳng thì cho một chùm sóng hẹp. [Loa cột]{.idx key="loa!loa cột"} trong hội trường, ăng ten của [radar]{.idx key="radar!mảng pha"} và trạm gốc của mạng điện thoại di động đều dùng hiệu ứng này. Mục này cộng sóng của $N$ nguồn bằng các mũi tên quay của Chương 1. Các mũi tên tạo thành một đa giác, và đa giác cho một công thức duy nhất của cường độ theo mọi hướng. Cùng công thức đó cho thấy một bước pha giữa các nguồn quay chùm sóng mà không cần bộ phận nào chuyển động.

## N nguồn trên một đường thẳng {#sec:itf-many-line}

Đặt $N$ nguồn nhỏ trên một đường thẳng, nguồn này cách nguồn kế tiếp cùng một khoảng $d$. Ở đây $N$ là số nguồn; trong Chương 5 cũng chữ này là số vật nặng của một chuỗi. Mọi nguồn phát sóng cùng tần số $f$, cùng biên độ, và cùng pha. Ta xét sóng tại một điểm $P$ ở xa, theo hướng hợp góc $\theta$ với đường trung trực của đoạn thẳng chứa các nguồn.

Ở xa, các đường đi từ những nguồn cạnh nhau tới $P$ gần như song song. Giống như với hai nguồn trong @sec:itf-far-away, đường đi từ mỗi nguồn dài hơn đường đi từ nguồn bên cạnh một đoạn $d\sin\theta$. Vì vậy mỗi sóng tới $P$ chậm pha hơn sóng của nguồn bên cạnh một lượng không đổi. Bước pha này là

$$ \phi = k d \sin\theta . $$ {#eq:itf-many-step}

Kí hiệu $\phi$ là bước pha từ một nguồn sang nguồn kế tiếp. Nó không phải là pha ban đầu $\varphi$ của một dao động.

Tại $P$, mỗi sóng là một mũi tên quay có độ dài $A_1$, biên độ của một nguồn ở khoảng cách đó (@eq:sho-complex). Mũi tên của mọi nguồn quay cùng nhau với tần số góc $\omega$. Mũi tên của mỗi nguồn lệch một góc $\phi$ so với mũi tên của nguồn trước nó. Sóng tại $P$ là tổng của các mũi tên (@eq:sho-sum, @fig:sho-complex-sum). Ta cộng chúng bằng cách nối đuôi nhau. Khi đó mỗi mũi tên bắt đầu ở chỗ mũi tên trước kết thúc, và lệch góc $\phi$ so với nó.

@fig:itf-phasor-polygon vẽ tổng cho năm nguồn. Với $\phi = 0$ mọi mũi tên cùng hướng, và tổng bằng $5A_1$. Đây là một hướng giao thoa tăng cường. Với $\phi$ nhỏ, chuỗi mũi tên uốn thành một phần của một đa giác, và tổng ngắn lại. Khi năm góc $\phi$ cộng lại thành một vòng tròn, $5\phi = 2\pi$, chuỗi khép lại thành một ngũ giác đều. Khi đó tổng bằng không, và tại $P$ không có âm. Với $N$ nguồn nói chung, chuỗi khép lại lần đầu khi $N\phi = 2\pi$.

::: figure fig:itf-phasor-polygon {fig=m2-12-phasor-polygon width=1 interactive=itf-phasor-polygon}
Sóng của năm nguồn tại một điểm ở xa, vẽ thành các mũi tên nối đuôi nhau, mỗi mũi tên lệch bước pha $\phi$ so với mũi tên trước. Hãy theo dõi tổng màu đỏ khi chuỗi uốn cong: nó dài nhất khi các mũi tên nằm trên một đường thẳng và bằng không khi chuỗi khép lại.
:::

## Tổng của N mũi tên {#sec:itf-many-sum}

Đa giác cho độ dài của tổng bằng hình học. Số phức cho kết quả nhanh hơn, nhờ một tổng cấp số nhân.

::: derivation der:itf-many-sum (Cường độ của N nguồn trên một đường thẳng)
Đánh số các nguồn $j = 0, 1, \ldots, N-1$ dọc theo đường thẳng. Ở xa đường thẳng, khoảng cách từ nguồn $j$ tới $P$ là $r_j = r_0 + j d\sin\theta$. Hiệu giữa các $r_j$ nhỏ so với $r_0$, nên mỗi sóng có cùng biên độ $A_1$ tại $P$. Sóng của nguồn $j$ tại $P$ là $A_1\cos(\omega t - k r_j)$. Theo dạng phức của @eq:sho-complex, biên độ phức của nó là $A_1 e^{-ikr_j} = A_1 e^{-ikr_0} e^{-ij\phi}$, với $\phi$ theo @eq:itf-many-step. Các biên độ phức cộng với nhau (@eq:sho-sum):

$$ \tilde{\psi} = A_1 e^{-ikr_0} \sum_{j=0}^{N-1} e^{-ij\phi} = A_1 e^{-ikr_0}\, \frac{1 - e^{-iN\phi}}{1 - e^{-i\phi}} . $$

Đây là tổng cấp số nhân với công bội $e^{-i\phi}$, khi $e^{-i\phi} \neq 1$ (math3:S23). Với mọi góc $\alpha$, $1 - e^{-i\alpha} = e^{-i\alpha/2}\left(e^{i\alpha/2} - e^{-i\alpha/2}\right) = 2i\,e^{-i\alpha/2}\sin(\alpha/2)$, nên $|1 - e^{-i\alpha}| = 2|\sin(\alpha/2)|$. Do đó độ lớn của tổng là

$$ |\tilde{\psi}| = A_1 \left| \frac{\sin(N\phi/2)}{\sin(\phi/2)} \right| . $$ {#eq:itf-many-sum}

Cường độ tỉ lệ với bình phương biên độ, với cùng một hệ số cho một nguồn và cho tổng. Gọi $I_1$ là cường độ của riêng một nguồn tại $P$. Khi đó

$$ I = I_1\, \frac{\sin^2(N\phi/2)}{\sin^2(\phi/2)} . $$ {#eq:itf-many-intensity}

Tại $\phi = 2\pi n$ ($n$ nguyên) phân số có dạng $0/0$. Giới hạn của nó là $N^2$: mọi mũi tên nằm trên một đường thẳng, và tổng bằng $N A_1$.
:::

Với $N = 2$, @eq:itf-many-intensity cho $I = I_1 \sin^2\phi/\sin^2(\phi/2) = 4 I_1\cos^2(\phi/2)$, chính là kết quả hai nguồn @eq:itf-two-intensity. @fig:itf-array-pattern vẽ @eq:itf-many-intensity cho $N = 2$, 4 và 8 với cùng khoảng cách. Hình cho thấy bốn điều, với các nguồn cùng pha, cùng biên độ, ở xa đường thẳng:

- **Đỉnh chính.** Tại $\phi = 0, \pm 2\pi, \ldots$ cường độ bằng $N^2 I_1$. Biên độ gấp $N$ lần biên độ của một nguồn, nên cường độ gấp $N^2$ lần.
- **Cực tiểu.** Cường độ bằng không ở chỗ $N\phi/2$ là bội của $\pi$ nhưng $\phi/2$ thì không. Số không đầu tiên bên cạnh đỉnh chính tại $\phi = 0$ nằm ở $\phi = 2\pi/N$. Ở đó chuỗi mũi tên quay đủ một vòng và khép lại.
- **Đỉnh phụ.** Giữa hai đỉnh chính có $N - 1$ cực tiểu và $N - 2$ đỉnh phụ nhỏ. Với $N = 8$, đỉnh phụ cao nhất bằng $0{,}053$ đỉnh chính. Với $N$ lớn, nó tiến tới $0{,}047$ đỉnh chính.
- **Đỉnh hẹp.** Từ tâm tới cực tiểu đầu tiên, đỉnh chính rộng $2\pi/N$. Càng nhiều nguồn, đỉnh càng hẹp.

::: figure fig:itf-array-pattern {fig=m2-12-array-pattern width=1}
Cường độ của một dãy nguồn cùng pha theo bước pha, mỗi đường chia cho đỉnh của chính nó. So sánh ba hàng: các đỉnh chính giữ nguyên vị trí nhưng hẹp lại khi $N$ tăng, và các đỉnh phụ nhỏ lấp khoảng giữa chúng.
:::

Cường độ đỉnh $N^2 I_1$ lớn hơn $N I_1$, tổng cường độ của các nguồn. Điều này không tạo ra năng lượng. Giá trị trung bình của @eq:itf-many-intensity trên một chu kì đầy đủ của $\phi$ đúng bằng $N I_1$ (một bài tập ở cuối chương yêu cầu bạn chứng minh điều này). Giao thoa không đổi tổng công suất của các nguồn. Nó dồn công suất vào các đỉnh chính và lấy công suất từ các hướng khác.

Bây giờ ta trở lại từ $\phi$ về hướng $\theta$. Đỉnh chính tại $\phi = 0$ là hướng $\theta = 0$, dọc theo đường trung trực. Mọi nguồn cách đều một điểm ở xa theo hướng này, nên mọi sóng tới cùng pha. Số không đầu tiên bên cạnh nó ở $k d\sin\theta = 2\pi/N$, tức là

$$ \sin\theta = \frac{\lambda}{N d} . $$ {#eq:itf-many-width}

Tích $Nd$ gần bằng chiều dài của dãy nguồn. Vì vậy bề rộng của chùm sóng chỉ phụ thuộc một tỉ số: chiều dài của dãy chia cho bước sóng. Một dãy dài nhiều bước sóng phát một chùm hẹp.

Đỉnh chính tiếp theo ở $\phi = 2\pi$, tức là ở $\sin\theta = \lambda/d$. Một hướng thực cần $\sin\theta \le 1$. Vì vậy một chùm chính thứ hai chỉ xuất hiện khi khoảng cách ít nhất bằng một bước sóng, $d \ge \lambda$. Khi $d = \lambda$ nó hướng dọc theo chính dãy nguồn. Khi $d < \lambda$, dãy nguồn cùng pha chỉ phát chùm chính tại $\theta = 0$.

Dãy nguồn có một tính đối xứng. Bước pha chỉ phụ thuộc góc $\theta$ giữa hướng đang xét và mặt phẳng vuông góc với dãy. Vì vậy "chùm sóng" là một đĩa phẳng gồm các hướng quanh dãy, không phải một tia duy nhất. Với một dãy thẳng đứng, chùm sóng hẹp ở phía trên và phía dưới mặt phẳng nằm ngang đi qua điểm giữa của nó, nhưng trải ra khắp xung quanh trong mặt phẳng đó.

## Dàn loa thẳng {#sec:itf-many-line-arrays}

Một hội trường dùng cho diễn thuyết có tường, sàn và trần cứng. Âm thanh đập vào chúng dội lại muộn hơn và làm nhòe lời nói. Loa cột là một dãy loa nhỏ thẳng đứng phát cùng pha. Theo tính đối xứng ở trên, nó phát âm sang ngang tới người nghe trong hội trường, trong một chùm hẹp theo phương lên xuống. Ít âm hơn đi tới sàn và trần. Các buổi hòa nhạc lớn dùng cùng ý tưởng này với những dàn loa thẳng cao treo phía trên sân khấu.

::: example ex:itf-line-array (Chùm sóng của một loa cột)
Một loa cột có $N = 8$ loa nhỏ trên một đường thẳng đứng, cách nhau $d = \qty{0.20}{m}$. Chúng phát một âm có $f = \qty{1.00}{kHz}$ cùng pha, trong không khí với $v = \qty{343}{m/s}$ [@cramer1993]. Ở xa loa cột, tìm các góc phía trên và phía dưới phương ngang của các cực tiểu đầu tiên và của các điểm nửa công suất. Có chùm chính thứ hai không?

*Lời giải.* Bước sóng là $\lambda = v/f = \qty{0.343}{m}$. Theo @eq:itf-many-width, các cực tiểu đầu tiên ở

$$ \sin\theta = \frac{\lambda}{N d} = \frac{\qty{0.343}{m}}{8 \times \qty{0.20}{m}} = 0.2144, \qquad \theta = \pm\qty{12.4}{°} . $$

Các điểm nửa công suất ở chỗ $I = \frac{1}{2} N^2 I_1$, tức là ở chỗ $\sin^2(4\phi)/\sin^2(\phi/2) = 32$. Phương trình này không có nghiệm dạng đóng. Máy tính tìm nghiệm bằng phương pháp chia đôi giữa 0 và $2\pi/8$: $\phi = \qty{0.3503}{rad}$. Với $k = 2\pi/\lambda = \qty{18.32}{rad/m}$, ta có $\sin\theta = \phi/(kd) = 0{,}3503/(18{,}32 \times 0{,}20) = 0{,}0956$, nên $\theta = \pm\qty{5.5}{°}$. Một chùm chính thứ hai cần $\sin\theta = \lambda/d = 1{,}715$, lớn hơn 1. Vậy không có: khoảng cách giữa các loa ngắn hơn một bước sóng.

*Kiểm tra.* Tại cực tiểu đầu tiên, $\sin\theta = \lambda/(Nd)$, nên bước pha $kd\sin\theta$ là $\phi = k\lambda/N = 2\pi/8 = \qty{0.785}{rad} = \qty{45.0}{°}$. Tám bước $\qty{45.0}{°}$ tạo thành một vòng đầy đủ, nên chuỗi tám mũi tên khép lại, đúng như mong đợi tại một cực tiểu. Hình dạng chùm sóng trong @fig:itf-line-array đúng ở xa loa cột, ngoài khoảng $(Nd)^2/\lambda = (\qty{1.60}{m})^2/\qty{0.343}{m} = \qty{7.5}{m}$. Ở $\qty{20}{m}$, chùm sóng giữa các điểm nửa công suất là một dải cao khoảng $2 \times \qty{20}{m} \times \tan\qty{5.5}{°} = \qty{3.9}{m}$.
:::

::: figure fig:itf-line-array {fig=m2-12-line-array width=1}
Một cột tám loa và chùm sóng nó phát ra ở xa. Nhìn búp sóng hẹp dọc theo đường trung trực, các tia nét đứt tại các cực tiểu đầu tiên, và các búp phụ nhỏ ở ngoài chúng.
:::

## Mảng pha {#sec:itf-many-phased}

Một dãy nguồn cùng pha phát chùm sóng dọc theo đường trung trực. Để gửi chùm sóng theo hướng khác, ta có thể xoay cả dãy. Cách thứ hai không cần bộ phận chuyển động: ta cho mỗi nguồn trễ pha một lượng cố định $\phi_0$ so với nguồn bên cạnh.

Cho nguồn $j$ bắt đầu sóng của nó trễ pha $j\phi_0$ so với nguồn 0. Tại một điểm ở xa theo hướng $\theta$, sóng của nguồn $j$ bây giờ chậm pha $j(kd\sin\theta - \phi_0)$. Vì vậy @eq:itf-many-intensity vẫn đúng với bước pha

$$ \phi = k d\sin\theta - \phi_0 . $$

Đỉnh chính ở chỗ $\phi = 0$. Do đó chùm sóng hướng theo góc $\theta_0$ với

$$ \sin\theta_0 = \frac{\phi_0}{k d} . $$ {#eq:itf-steer}

Chùm sóng quay về phía đầu dãy có các nguồn bị trễ nhiều nhất. Theo hướng đó đường đi của chúng ngắn hơn, nên sóng muộn của chúng đuổi kịp các sóng khác. Trễ pha $\phi_0$ là trễ thời gian $\Delta t = \phi_0/\omega$. Với @eq:itf-steer, $\Delta t = d\sin\theta_0/v$: thời gian sóng cần để đi hết đoạn đường thêm $d\sin\theta_0$. @fig:itf-phased-array cho cùng kết quả bằng các mặt sóng. Mỗi nguồn phát sóng cầu của nó muộn hơn nguồn bên dưới một chút. Vì vậy mặt sóng tiếp xúc với mọi sóng đó bị nghiêng, và nó chuyển động theo hướng $\theta_0$.

Một dãy nguồn có chùm sóng được quay bằng các bước pha hay các độ trễ thời gian là một **mảng pha**. Máy tính có thể đổi các độ trễ bất cứ lúc nào, nên chùm sóng có thể nhảy từ hướng này sang hướng khác. Các trạm radar dùng mảng pha để theo dõi nhiều máy bay cùng lúc. Trạm gốc của [mạng di động 5G]{.idx key="mạng 5G"} dùng chúng để gửi một chùm riêng tới mỗi điện thoại. Ăng ten phẳng cho [internet vệ tinh]{.idx} dùng chúng để bám theo các vệ tinh bay ngang bầu trời, không cần động cơ. [Đầu dò siêu âm y tế]{.idx key="siêu âm y tế"} cũng lái và hội tụ âm trong cơ thể theo cách đó.

Việc lái chùm có giới hạn. Mảng còn có các đỉnh chính ở chỗ $\phi = \pm 2\pi$. Với chùm được lái tới $\theta_0 > 0$, đỉnh gần nhất ở $\phi = -2\pi$, tức là ở $\sin\theta = \sin\theta_0 - \lambda/d$. Đó là một chùm thứ hai, một [búp cách tử]{.idx}, mạnh bằng chùm chính. Nó không xuất hiện khi $\sin\theta_0 - \lambda/d < -1$, tức là khi

$$ d < \frac{\lambda}{1 + \sin\theta_0} . $$ {#eq:itf-grating}

Để lái chùm tới bất cứ hướng nào đến $\theta_0 = \qty{90}{°}$, điều kiện trở thành $d < \lambda/2$. Đó là lí do phần lớn các mảng pha có khoảng cách cỡ nửa bước sóng.

::: example ex:itf-steering (Lái chùm sóng của loa cột)
Loa cột của @ex:itf-line-array phải gửi chùm $\qty{1.00}{kHz}$ của nó lên ban công, ở $\theta_0 = \qty{30}{°}$ phía trên phương ngang. Tìm bước pha và độ trễ thời gian từ một loa sang loa kế tiếp. Kiểm tra rằng không có búp cách tử.

*Lời giải.* Số sóng là $k = 2\pi/\lambda = 2\pi/\qty{0.343}{m} = \qty{18.32}{rad/m}$. Theo @eq:itf-steer,

$$ \phi_0 = k d\sin\theta_0 = \qty{18.32}{rad/m} \times \qty{0.20}{m} \times 0.5 = \qty{1.832}{rad} = \qty{105}{°} . $$

Độ trễ thời gian là

$$ \Delta t = \frac{d}{v}\sin\theta_0 = \frac{\qty{0.20}{m} \times 0.5}{\qty{343}{m/s}} = \qty{292}{\mu s} . $$

Mỗi loa bắt đầu muộn hơn loa bên dưới nó $\qty{292}{\mu s}$, nên loa trên cùng bị trễ nhiều nhất. Theo @eq:itf-grating, mảng không có búp cách tử khi $d < \lambda/(1 + \sin\theta_0) = \qty{0.343}{m}/1{,}5 = \qty{0.229}{m}$. Khoảng cách $\qty{0.20}{m}$ ngắn hơn, nên không có búp cách tử.

*Kiểm tra.* Các cực tiểu đầu tiên bên cạnh chùm được lái ở $\phi = \pm 2\pi/N$, tức là ở $\sin\theta = \sin\theta_0 \pm \lambda/(Nd) = 0{,}5 \pm 0{,}2144$. Điều này cho $\theta = \qty{45.6}{°}$ và $\theta = \qty{16.6}{°}$, một chùm rộng $\qty{29.0}{°}$ giữa hai cực tiểu. Chùm dọc theo đường trung trực rộng $2 \times \qty{12.4}{°} = \qty{24.8}{°}$. Chùm được lái rộng hơn, đúng như mong đợi: nhìn từ góc $\qty{30}{°}$, loa cột trông ngắn hơn, $\qty{1.60}{m} \times \cos\qty{30}{°} = \qty{1.39}{m}$.
:::

::: figure fig:itf-phased-array {fig=m2-12-phased-array width=1 interactive=itf-phased-array}
Một mảng pha tám loa được lái lên trên bằng các độ trễ thời gian. Hãy theo dõi các độ trễ dọc lên cột: mỗi sóng muộn hơn là một đường tròn nhỏ hơn, và đường thẳng tiếp xúc với mọi đường tròn là mặt sóng nghiêng. Sau đó so sánh chùm được lái với chùm nét đứt của cùng các loa khi phát cùng pha.
:::

Một bước pha cố định chỉ lái chùm tới góc của @eq:itf-steer với một tần số, vì $k$ thay đổi theo tần số. Vì vậy các mảng cho âm thanh và cho các xung radar ngắn dùng độ trễ thời gian, vốn lái mọi tần số tới cùng một góc.

::: check chk:itf-many-sources
1. Mười nguồn cùng pha cách nhau nửa bước sóng. Ở xa, cực tiểu đầu tiên bên cạnh chùm nằm ở $\sin\theta$ bằng bao nhiêu? Có chùm chính thứ hai không?
2. Bốn nguồn cùng pha, cùng biên độ cho bước pha $\phi = \pi$ tại một điểm ở xa. Vẽ bốn mũi tên nối đuôi nhau. Cường độ ở đó bằng bao nhiêu?
3. Một mảng pha gửi chùm sóng ở $\qty{20}{°}$ phía trên đường trung trực. Phải thay đổi gì để gửi nó tới $\qty{20}{°}$ phía dưới?
4. Tám nguồn cùng pha cho $64 I_1$ trong chùm chính, nhưng cường độ trung bình của chúng trên một chu kì của $\phi$ chỉ là $8 I_1$. Phần cường độ tăng thêm của chùm sóng được lấy từ đâu?
:::
