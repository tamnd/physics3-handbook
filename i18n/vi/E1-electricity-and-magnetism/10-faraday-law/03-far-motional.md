---
title: Suất điện động chuyển động
source: content/E1-electricity-and-magnetism/10-faraday-law/03-far-motional.md
source_hash: "99f293df"
translator: agent:m1ch07
reviewed_by: ""
---

Trong vòng sắt của Faraday, từ trường biến thiên còn các dây dẫn đứng yên. Bây giờ ta giữ từ trường không đổi và cho dây dẫn chuyển động. Từ thông qua một mạch biến thiên khi một phần của mạch chuyển động, như trong @fig:far-flux-ways(b) và (c). Mục này tính suất điện động của một thanh chuyển động theo hai cách, theo dõi năng lượng, và kết thúc với cỗ máy tạo ra phần lớn điện năng của chúng ta.

## Một thanh trên hai thanh ray

Hai thanh ray kim loại nằm cách nhau một khoảng $\ell$ trong một từ trường đều $\mathbf{B}$ hướng vào trong trang giấy, @fig:far-rod-rails. Một điện trở $R$ nối chúng ở một đầu, và một thanh kim loại nằm ngang trên chúng. Thanh trượt sang phải với tốc độ $v$. Hai thanh ray, điện trở và thanh tạo thành một mạch kín. Diện tích của mạch là $\ell x$, trong đó $x$ là khoảng cách từ điện trở tới thanh.

::: figure fig:far-rod-rails {fig=e1-10-rod-rails width=1 interactive=rod-rails}
Một thanh trượt với tốc độ $v$ trên hai thanh ray được nối bằng một điện trở $R$, trong một từ trường đều hướng vào trong trang giấy. Mạch bao quanh diện tích $\ell x$, diện tích này tăng với tốc độ $\ell v$. Suất điện động $B\ell v$ đẩy dòng điện $I$ chạy quanh mạch, và từ trường đẩy dòng điện trong thanh bằng lực $\mathbf{F}$, ngược với $\mathbf{v}$.
:::

Chọn pháp tuyến hướng vào trong trang giấy. Từ thông qua mạch là $\Phi_B = B\ell x$, và nó tăng vì $x$ tăng, với $\mathrm{d}x/\mathrm{d}t = v$. Theo định luật Faraday, độ lớn của suất điện động là
$$ \frac{\mathrm{d}\Phi_B}{\mathrm{d}t} = B\ell\frac{\mathrm{d}x}{\mathrm{d}t} = B\ell v . $$ {#eq:far-rod-emf}
Chiều của nó suy ra từ định luật Lenz. Từ thông hướng vào trong trang giấy tăng, nên dòng điện cảm ứng tạo ra một từ trường hướng ra ngoài trang giấy bên trong mạch. Nhìn từ trên xuống, dòng điện chạy ngược chiều kim đồng hồ: đi lên qua thanh, dọc theo thanh ray trên tới điện trở, đi xuống qua điện trở, và quay về dọc theo thanh ray dưới. Dòng điện là $I = B\ell v/R$, trong đó $R$ là điện trở của cả mạch. Ta coi thanh và hai thanh ray có điện trở nhỏ hơn nhiều so với điện trở mắc ở một đầu.

## Suất điện động nhìn từ các điện tích

Thanh là một vật dẫn đầy các điện tích tự do, và chúng chuyển động sang phải cùng với thanh. @eq:mag-force cho lực tác dụng lên một điện tích $q$ chuyển động với vận tốc $\mathbf{v}$ trong một từ trường $\mathbf{B}$: $q\mathbf{v}\times\mathbf{B}$. Với $\mathbf{v}$ hướng sang phải và $\mathbf{B}$ hướng vào trong trang giấy, $\mathbf{v}\times\mathbf{B}$ hướng lên dọc theo thanh, @fig:far-rod-charges(a). Vậy mỗi điện tích dương bị đẩy lên dọc theo thanh, và mỗi electron bị đẩy xuống. Lực này thực hiện công $qvB\ell$ lên một điện tích đi hết chiều dài $\ell$ của thanh. Trong hai thanh ray và điện trở, vốn đứng yên, lực từ không thực hiện công. Do đó công trên một đơn vị điện tích khi đi một vòng quanh mạch là
$$ \mathcal{E} = vB\ell , $$ {#eq:far-motional}
giống như @eq:far-rod-emf. Một suất điện động được tạo ra theo cách này, bởi lực từ tác dụng lên các điện tích của một vật dẫn chuyển động, là một **suất điện động chuyển động**.

::: figure fig:far-rod-charges {fig=e1-10-rod-charges width=0.8}
Suất điện động của một thanh chuyển động, nhìn từ các điện tích. (a) Một thanh chuyển động với vận tốc $\mathbf{v}$ qua một từ trường hướng vào trong trang giấy. Mỗi điện tích $q$ trong thanh chuyển động cùng thanh và chịu lực từ $q\mathbf{v}\times\mathbf{B}$ dọc theo thanh. (b) Khi không có mạch, các electron tự do dồn về đầu dưới và để lại đầu trên tích điện dương. Các điện tích tạo ra một điện trường $\mathbf{E}$ trong thanh, điện trường này tăng cho tới khi $qE = qvB$. Khi đó hiệu điện thế giữa hai đầu là $vB\ell$.
:::

Bây giờ bỏ hai thanh ray đi, để không có dòng điện nào chạy được, @fig:far-rod-charges(b). Lúc đầu các electron chuyển động xuống dọc theo thanh. Chúng dồn lại ở đầu dưới và để lại điện tích dương ở đầu trên. Các điện tích này tạo ra một điện trường $\mathbf{E}$ trong thanh, từ trên xuống dưới, điện trường này đẩy các electron ngược lên. Lượng điện tích dồn lại tăng cho tới khi lực điện tác dụng lên mỗi điện tích cân bằng với lực từ: $qE = qvB$, hay $E = vB$. Khi đó các điện tích ngừng chuyển động dọc theo thanh. Hiệu điện thế giữa hai đầu là $E\ell = vB\ell$, chính là suất điện động. Một thanh chuyển động qua một từ trường là một nguồn điện, với cực dương ở đầu trên.

Ở đây hai cách nhìn khớp nhau. Chúng khớp nhau với mọi mạch làm bằng dây dẫn chuyển động trong một từ trường không đổi: quy tắc từ thông của định luật Faraday là một cách ngắn gọn để cộng công của $q\mathbf{v}\times\mathbf{B}$ quanh mạch đang chuyển động. Với một mạch chuyển động và thay đổi hình dạng theo cách bất kì, chứng minh dùng đạo hàm của một tích phân trên một mặt chuyển động (math3:N2, Chương 10). Trong @sec:far-induced-field, ta gặp trường hợp còn lại, một từ trường biến thiên trong khi dây dẫn đứng yên, khi đó không có lực từ nào tác dụng lên các điện tích.

## Lực tác dụng lên thanh và năng lượng

::: derivation der:far-rod-power (Công suất của lực đẩy)
Dòng điện $I$ trong thanh chạy lên, cắt ngang từ trường. @eq:mag-wire-force cho lực tác dụng lên một dây thẳng chiều dài $\ell$ có dòng điện $I$ trong một từ trường đều: $\mathbf{F} = I\boldsymbol{\ell}\times\mathbf{B}$, trong đó $\boldsymbol{\ell}$ hướng theo dòng điện. Ở đây $\boldsymbol{\ell}$ hướng lên và $\mathbf{B}$ hướng vào trong trang giấy, nên $\mathbf{F}$ hướng sang trái, ngược với chuyển động. Độ lớn của nó là
$$ F = I\ell B = \frac{B^2\ell^2 v}{R} . $$ {#eq:far-rod-force}
Đây lại là định luật Lenz: lực chống lại chuyển động sinh ra dòng điện. Để giữ thanh chuyển động với tốc độ không đổi, bạn phải đẩy nó sang phải bằng một lực có cùng độ lớn. Lực đẩy của bạn thực hiện công với tốc độ
$$ Fv = \frac{B^2\ell^2v^2}{R} = \frac{\mathcal{E}^2}{R} = I^2R . $$ {#eq:far-rod-power}
:::

Dạng cuối cùng là công suất mà dòng điện biến thành nhiệt trong điện trở (Chương 6). Công của lực đẩy của bạn trở thành nhiệt trong điện trở, từng jun một. Từ trường không cung cấp chút nào của năng lượng này: lực từ tác dụng lên một điện tích vuông góc với vận tốc của nó, nên công tổng của nó bằng không. Một thành phần của lực đẩy các điện tích chạy dọc theo thanh, còn thành phần kia đẩy thanh ngược lại tay bạn. Công của hai thành phần cộng lại bằng không. Vậy toàn bộ năng lượng mà dòng điện nhận được là do lực đẩy của bạn cung cấp.

::: example ex:far-rails (Một thanh được đẩy dọc theo hai thanh ray)
Hai thanh ray của @fig:far-rod-rails cách nhau $\ell = \qty{0.20}{m}$ trong một từ trường $B = \qty{0.50}{T}$, và điện trở có $R = \qty{0.50}{\ohm}$. Bạn đẩy thanh với tốc độ không đổi $v = \qty{2.0}{m/s}$. Tìm suất điện động, dòng điện, lực bạn cần, và công suất.

Theo @eq:far-motional, suất điện động là $\mathcal{E} = B\ell v = \qty{0.50}{T} \times \qty{0.20}{m} \times \qty{2.0}{m/s} = \qty{0.20}{V}$, và dòng điện là $I = \mathcal{E}/R = \qty{0.40}{A}$. Từ trường đẩy thanh bằng lực $F = I\ell B = \qty{0.40}{A} \times \qty{0.20}{m} \times \qty{0.50}{T} = \qty{0.040}{N}$, ngược với chuyển động, và bạn phải đẩy bằng một lực như vậy. Lực đẩy của bạn thực hiện công với tốc độ $Fv = \qty{0.080}{W}$, và điện trở biến điện năng thành nhiệt với tốc độ $I^2R = \qty{0.080}{W}$, đúng bằng nhau.

Bây giờ thanh có khối lượng $m = \qty{0.10}{kg}$, và bạn ngừng đẩy. Theo @eq:far-coast ở dưới, thanh chậm dần với hằng số thời gian
$$ \tau = \frac{mR}{B^2\ell^2} = \frac{\qty{0.10}{kg} \times \qty{0.50}{\ohm}}{(\qty{0.50}{T})^2 \times (\qty{0.20}{m})^2} = \qty{5.0}{s} . $$
Động năng ban đầu của nó là $K = mv^2/2 = \qty{0.20}{J}$, và nó trôi được quãng đường $v\tau = \qty{10}{m}$ trước khi dừng.
:::

Đơn vị của $\tau$ đúng là giây: với $\qty{1}{T} = \qty{1}{N s/(C m)}$ và $\qty{1}{\ohm} = \qty{1}{V/A} = \qty{1}{J s/C^2}$, $\qty{1}{kg \ohm/(T^2 m^2)}$ là $\qty{1}{s}$.

## Một thanh trôi tự do

Khi lực đẩy ngừng, lực duy nhất dọc theo hai thanh ray là lực từ của @eq:far-rod-force, lực này làm thanh chậm lại. Thanh càng chậm, suất điện động, dòng điện và lực càng nhỏ. Vì vậy thanh chậm lại ngày càng từ từ, và về lí thuyết nó không bao giờ dừng.

::: derivation der:far-coast (Thanh trôi tự do)
Định luật 2 Newton cho thanh, với lực của @eq:far-rod-force, là
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{B^2\ell^2}{R}\,v . $$
Chia cho $m$ và viết $\tau = mR/(B^2\ell^2)$:
$$ \frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{v}{\tau} . $$
Đây là phương trình tuyến tính bậc nhất của math3:N1, Chương 17. Nghiệm của nó với tốc độ $v_0$ tại $t = 0$ là
$$ v = v_0e^{-t/\tau} . $$ {#eq:far-coast}
Sau mỗi khoảng thời gian $\tau$, tốc độ chỉ còn $1/e$ giá trị trước đó. Quãng đường mà thanh trôi được là tích phân của $v$ từ $t = 0$ tới vô cùng, $v_0\tau$. Nhiệt tỏa ra trong điện trở là tích phân của công suất $I^2R = B^2\ell^2v^2/R$ trong cùng khoảng thời gian:
$$ \int_0^\infty \frac{B^2\ell^2v_0^2}{R}\,e^{-2t/\tau}\,\mathrm{d}t = \frac{B^2\ell^2v_0^2}{R}\,\frac{\tau}{2} = \frac{mv_0^2}{2} . $$
Ở bước cuối, ta thay $\tau = mR/(B^2\ell^2)$. Tổng nhiệt lượng bằng toàn bộ động năng lúc đầu.
:::

::: lean der:far-coast
Lean kiểm tra phép suy ra này với $m > 0$, $R > 0$ và $B\ell \ne 0$, với $\tau = mR/(B^2\ell^2)$ và mọi $v_0$. Nó chỉ ra rằng @eq:far-coast là nghiệm của phương trình chuyển động tại mọi thời điểm. Nó cũng chỉ ra rằng đây là nghiệm duy nhất có tốc độ $v_0$ tại $t = 0$: một tốc độ có đạo hàm tại mọi thời điểm, thỏa mãn phương trình và bắt đầu từ $v_0$ thì là @eq:far-coast. Với các tích phân của Mathlib từ $0$ tới vô cùng, Lean chỉ ra rằng quãng đường là $v_0\tau$ và nhiệt lượng là $\tfrac12 mv_0^2$. Lực @eq:far-rod-force là một giả thiết trong Lean. Lean cũng kiểm tra @der:far-rod-power với $R \ne 0$ và mọi $B$, $\ell$ và $v$. Với $\mathcal{E} = B\ell v$ và $I = \mathcal{E}/R$, nó chỉ ra rằng $I\ell B = B^2\ell^2v/R$ và $Fv = B^2\ell^2v^2/R = \mathcal{E}^2/R = I^2R$. Nó kiểm tra @der:far-generator với $\omega \ne 0$: từ thông móc vòng $NBA\cos\omega t$ có đạo hàm $-NBA\omega\sin\omega t$, độ lớn của suất điện động không bao giờ vượt quá $|NBA\omega|$ và suất điện động bằng $NBA\omega$ tại $t = \pi/(2\omega)$. Với tích phân của Mathlib trong một chu kì từ một thời điểm đầu bất kì, nó cũng chỉ ra rằng giá trị hiệu dụng của suất điện động là $|NBA\omega|/\sqrt{2}$.
:::

@fig:far-rod-energy cho thấy thanh của @ex:far-rails. Sau $\qty{5.0}{s}$, tốc độ của nó đã giảm còn $1/e$ của $\qty{2.0}{m/s}$, và sau $\qty{20}{s}$ còn chưa tới 2 % giá trị đó. Tại mọi thời điểm, phần động năng mà thanh đã mất nằm trong điện trở dưới dạng nhiệt. Đây là cách một phanh từ hoạt động, không có bộ phận nào cọ xát và mòn: từ trường càng mạnh và điện trở càng nhỏ, thời gian $\tau$ càng ngắn.

::: figure fig:far-rod-energy {fig=e1-10-rod-energy width=1}
Thanh của @ex:far-rails sau khi ngừng đẩy: khối lượng \qty{0.10}{kg}, $B = \qty{0.50}{T}$, $\ell = \qty{0.20}{m}$, $R = \qty{0.50}{\ohm}$, nên $\tau = mR/(B^2\ell^2) = \qty{5.0}{s}$. (a) Tốc độ giảm từ \qty{2.0}{m/s} theo $v_0e^{-t/\tau}$. (b) Động năng giảm từ \qty{0.20}{J}, nhiệt trong điện trở tăng, và tổng của chúng giữ nguyên ở \qty{0.20}{J}.
:::

## Lại nói về dấu

Thanh cho thấy bằng số vì sao dấu của định luật Faraday không thể là dấu cộng, @fig:far-lenz-energy. Với dấu kia, dòng điện trong thanh sẽ chạy theo chiều ngược lại, lực của @eq:far-rod-force sẽ hướng theo chuyển động, và định luật Newton sẽ là $\mathrm{d}v/\mathrm{d}t = +v/\tau$. Nghiệm $v_0e^{t/\tau}$ tăng mãi không ngừng. Sau $\qty{10}{s}$, thanh của @ex:far-rails sẽ chuyển động với tốc độ $e^2 \times \qty{2.0}{m/s}$, khoảng $\qty{15}{m/s}$, với động năng của nó và nhiệt trong điện trở đều tăng, mà không có nguồn năng lượng nào cho chúng. Định luật Lenz, @sec:far-lenz, là quy tắc cấm điều này.

::: figure fig:far-lenz-energy {fig=e1-10-lenz-energy width=0.8}
Vì sao dấu là dấu trừ. Một thanh trôi trên hai thanh ray nối qua một điện trở, với tốc độ $v_0$ tại $t = 0$. Với dấu thật (quy tắc Lenz), lực tác dụng lên thanh chống lại chuyển động của nó, và tốc độ của nó giảm theo $v_0e^{-t/\tau}$. Với dấu kia, lực sẽ đẩy thanh đi tiếp, và tốc độ của nó sẽ tăng theo $v_0e^{t/\tau}$ mà không có nguồn năng lượng nào.
:::

::: simulation sim:far-rails (Thanh trên ray, từng bước một) {sim=rails}
Chương trình `sims/E1/rails` giải từng bước định luật Newton cho thanh của @ex:far-rails bằng phương pháp Runge-Kutta bậc bốn. Nó cũng cộng dồn nhiệt trong điện trở, công của một lực đẩy và năng lượng từ một nguồn pin, và ở mỗi bước nó kiểm tra rằng năng lượng được cân bằng. Với thanh trôi tự do từ $\qty{2.0}{m/s}$, tốc độ khớp với @eq:far-coast tới $\qty{1e-14}{m/s}$, và sau $\tau = \qty{5.0}{s}$ nó bằng $0{,}367879\,v_0$, tức là $v_0/e$. Sau $\qty{30}{s}$ thanh đã đi được $\qty{9.975}{m}$ trong tổng số $\qty{10}{m}$ mà nó đi được, và nhiệt là $\qty{0.199999}{J}$ trong $\qty{0.20}{J}$ động năng lúc đầu. Với dấu ngược lại trong định luật Faraday, tốc độ sau $\qty{10}{s}$ là $\qty{14.778}{m/s}$, động năng là $\qty{10.92}{J}$ và nhiệt là $\qty{10.72}{J}$. Cộng lại, chúng nhiều hơn năng lượng lúc đầu của thanh $\qty{21.44}{J}$, và không có gì cung cấp năng lượng này. Với một lực đẩy không đổi $\qty{0.040}{N}$ từ trạng thái nghỉ, thanh tiến tới tốc độ ổn định $\qty{2.0}{m/s}$ của @ex:far-rails. Với một nguồn pin $\qty{0.20}{V}$ thay cho lực đẩy, thanh là một động cơ nhỏ (@exr:far-rail-battery): trong $\qty{30}{s}$ nguồn cho $\qty{0.399}{J}$, một nửa cho thanh và một nửa cho điện trở. Với 10 bước trong mỗi $\tau$, sai số năng lượng tại $2\tau$ là $\qty{4.4e-7}{J}$ với phương pháp Runge-Kutta và $\qty{1.0e-2}{J}$ với phương pháp Euler. @exr:far-rails-program yêu cầu bạn viết chương trình bằng phương pháp Euler.
:::

## Máy phát điện

::: derivation der:far-generator (Suất điện động của máy phát điện)
Một thanh trên hai thanh ray chẳng mấy chốc sẽ hết đường ray. Một cuộn dây quay trong một từ trường thì làm từ thông của nó biến thiên mãi mãi. @fig:far-generator cho thấy một cuộn dây phẳng $N$ vòng, mỗi vòng có diện tích $A$, quay với tốc độ góc không đổi $\omega$ trong một từ trường đều $\mathbf{B}$. Pháp tuyến của nó hợp góc $\theta = \omega t$ với từ trường. Theo @eq:far-flux-flat, từ thông qua mỗi vòng là $\Phi_B = BA\cos\omega t$, và theo @eq:far-faraday-n
$$ \mathcal{E} = -N\frac{\mathrm{d}}{\mathrm{d}t}\left(BA\cos\omega t\right) = NBA\omega\sin\omega t . $$ {#eq:far-generator}
:::

Suất điện động lên xuống theo hàm sin, với đỉnh $\mathcal{E}_0 = NBA\omega$. Dấu của nó đổi hai lần trong mỗi vòng quay, nên nó đẩy một dòng điện xoay chiều (AC). Hai [vành trượt]{.idx} trên trục, mỗi vành có một chổi than ép lên, nối cuộn dây đang quay với mạch ngoài. Một cỗ máy biến công thành điện năng theo cách này là một **máy phát điện**. Các nhà máy điện trên thế giới, dù tua bin của chúng được quay bằng hơi nước, nước hay gió, đều dùng máy phát điện loại này.

::: figure fig:far-generator {fig=e1-10-generator width=0.8}
Một máy phát điện xoay chiều (không theo tỉ lệ). Một cuộn dây hình chữ nhật $N$ vòng quay với tốc độ góc $\omega$ giữa hai cực của một nam châm. Pháp tuyến $\hat{\mathbf{n}}$ của nó hợp góc $\theta = \omega t$ với $\mathbf{B}$. Vành trượt và chổi than nối cuộn dây đang quay với mạch ngoài.
:::

Đỉnh tăng theo từng thừa số trong bốn thừa số $N$, $B$, $A$ và $\omega$. Suất điện động lớn nhất khi mặt phẳng cuộn dây nằm dọc theo từ trường, khi đó từ thông bằng không nhưng biến thiên nhanh nhất. Nó bằng không khi cuộn dây đối diện với từ trường, khi đó từ thông lớn nhất nhưng không biến thiên trong một khoảnh khắc.

::: example ex:far-generator (Một máy phát điện 50 Hz)
Một cuộn dây $N = 200$ vòng, mỗi vòng có diện tích $A = \qty{0.010}{m^2}$, quay trong một từ trường $B = \qty{0.10}{T}$ với tần số $f = \qty{50}{Hz}$. Tìm đỉnh của từ thông móc vòng và suất điện động đỉnh.

Tốc độ góc là $\omega = 2\pi f = \qty{314}{rad/s}$. Từ thông móc vòng $NBA\cos\omega t$ có đỉnh
$$ NBA = 200 \times \qty{0.10}{T} \times \qty{0.010}{m^2} = \qty{0.20}{Wb} , $$
và theo @eq:far-generator, suất điện động đỉnh là
$$ \mathcal{E}_0 = NBA\omega = \qty{0.20}{Wb} \times \qty{314}{rad/s} = \qty{63}{V} . $$
@fig:far-generator-emf cho thấy từ thông móc vòng và suất điện động theo thời gian. Chương 11 cho thấy một hàm sin có đỉnh $\mathcal{E}_0$ làm nóng một điện trở giống như một hiệu điện thế không đổi $\mathcal{E}_0/\sqrt2$, ở đây là $\qty{44}{V}$. Đây là giá trị "hiệu dụng" (rms) mà nhãn của các thiết bị xoay chiều ghi.
:::

::: figure fig:far-generator-emf {fig=e1-10-generator-emf width=1}
Máy phát điện của @ex:far-generator: 200 vòng diện tích \qty{0.010}{m^2} trong từ trường \qty{0.10}{T}, ở tần số \qty{50}{Hz}. (a) Từ thông móc vòng $N\Phi_B = NBA\cos\omega t$, với đỉnh \qty{0.20}{Wb}. (b) Suất điện động $\mathcal{E} = NBA\omega\sin\omega t$, với đỉnh \qty{63}{V}. Suất điện động lớn nhất khi từ thông đi qua không, và bằng không khi từ thông lớn nhất.
:::

Một máy phát điện không tạo ra năng lượng. Khi nó đẩy một dòng điện $I$, từ trường đẩy các dòng điện trong cuộn dây đang quay, như với thanh trên hai thanh ray, và các lực tạo ra một mômen lực ngược với chuyển động quay. Động cơ quay cuộn dây phải thực hiện công với tốc độ $\mathcal{E}I$ để thắng mômen lực này, đó chính là công suất điện mà máy phát điện cung cấp. Khi bạn bật thêm đèn, dòng điện tăng, mômen lực tăng, và nhà máy điện phải đốt thêm nhiên liệu hoặc cho thêm nước chảy qua tua bin để giữ tốc độ của máy phát điện không đổi. @sec:far-transformer theo dõi công suất từ máy phát điện qua các máy biến áp tới ổ cắm trên tường.

::: check chk:far-motional
1. Một máy bay có sải cánh $\qty{40}{m}$ từ đầu cánh này tới đầu cánh kia bay ngang với tốc độ $\qty{250}{m/s}$ ở nơi thành phần thẳng đứng của từ trường Trái Đất là $\qty{45}{\mu T}$. Tìm hiệu điện thế giữa hai đầu cánh. Bạn có thể thắp sáng một bóng đèn bằng hiệu điện thế này bằng cách nối một dây từ đầu cánh này tới đầu cánh kia không?
2. Trong @ex:far-rails, tốc độ của thanh tăng gấp đôi. Lực bạn cần thay đổi bao nhiêu lần? Còn công suất?
3. Cuộn dây của @ex:far-generator quay với tần số $\qty{25}{Hz}$ thay vì $\qty{50}{Hz}$. Tìm suất điện động đỉnh mới.
:::
