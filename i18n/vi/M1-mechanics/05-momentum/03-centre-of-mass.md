---
title: Khối tâm
source: content/M1-mechanics/05-momentum/03-centre-of-mass.md
source_hash: "9530a635"
translator: agent:m1ch05
reviewed_by: ""
---

Hãy ném một cái búa sao cho nó vừa bay vừa quay. Mỗi phần của búa chuyển động trên một đường cong phức tạp, nhưng có một điểm, gần đầu búa nặng, chuyển động trên một parabol trơn, giống như một hòn đá được ném. Điểm không để ý đến chuyển động quay ấy là khối tâm. Trong mục này ta định nghĩa khối tâm, tính nó cho vài vật, và chứng minh rằng nó chuyển động như một chất điểm duy nhất dưới tác dụng của các ngoại lực.

## Định nghĩa

::: definition def:centre-of-mass (Khối tâm)
Một hệ chất điểm có các khối lượng $m_i$ đặt tại các vị trí $\mathbf{r}_i$, và tổng khối lượng của hệ là $M = \sum_i m_i$. **Khối tâm** của hệ là điểm có vị trí
$$ \mathbf{R}_\mathrm{cm} = \frac{1}{M} \sum_i m_i \mathbf{r}_i. $$ {#eq:centre-of-mass}
Với một vật có khối lượng phân bố liên tục, tổng trở thành tích phân trên toàn vật, $\mathbf{R}_\mathrm{cm} = \frac{1}{M}\int \mathbf{r}\,\mathrm{d}m$.
:::

::: lean def:centre-of-mass
Lean định nghĩa khối tâm của hữu hạn chất điểm là $\frac{1}{M}\sum_i m_i\mathbf{r}_i$, như trong @eq:centre-of-mass. Tích phân cho một vật có khối lượng phân bố liên tục không có trong Lean.
:::

Khối tâm là [trung bình có trọng số]{.idx} của các vị trí, với trọng số là các khối lượng. Chất điểm nặng góp phần nhiều hơn chất điểm nhẹ. Mỗi thành phần là một trung bình riêng: $X = \sum_i m_i x_i / M$, và tương tự cho $Y$ và $Z$. Với hai chất điểm trên trục $x$,
$$ X = \frac{m_1 x_1 + m_2 x_2}{m_1 + m_2}. $$
Điểm $X$ nằm giữa $x_1$ và $x_2$. Khoảng cách từ nó đến hai chất điểm tỉ lệ nghịch với khối lượng, $(X - x_1)/(x_2 - X) = m_2/m_1$, nên nó nằm gần chất điểm nặng hơn. Trên @fig:cm-two-masses, $m_2 = 3m_1$, và $X$ nằm ở ba phần tư quãng đường từ $x_1$ đến $x_2$.

::: figure fig:cm-two-masses {fig=m1-05-cm-two-masses width=1}
(a) Hai vật với $m_2 = 3m_1$: khối tâm chia đoạn thẳng nối hai vật theo tỉ số $3 : 1$, gần vật nặng hơn. (b) Trái Đất vẽ đúng tỉ lệ, cùng với khối tâm của Trái Đất và Mặt Trăng. Khối tâm nằm bên trong Trái Đất, cách tâm $\qty{4671}{km}$.
:::

::: example ex:earth-moon-cm (Trái Đất và Mặt Trăng)
Khoảng cách trung bình từ tâm Trái Đất đến tâm Mặt Trăng là $d = \qty{384400}{km}$ [@williams2024]. Tỉ số khối lượng của Mặt Trăng và Trái Đất là $m_M/M_E = 0{,}0123000371$ [@pitjeva2009]. Đặt Trái Đất tại $x = 0$ và Mặt Trăng tại $x = d$. Khi đó
$$ X = \frac{m_M d}{M_E + m_M} = \frac{(m_M/M_E)\,d}{1 + m_M/M_E}. $$
Thay số, $X = 0{,}0123 \times \qty{384400}{km}/1{,}0123 = \qty{4671}{km}$. Bán kính Trái Đất khoảng $\qty{6400}{km}$, nên khối tâm của cặp này nằm bên trong Trái Đất, dưới mặt đất khoảng $\qty{1700}{km}$. Trái Đất và Mặt Trăng cùng quay quanh điểm này mỗi tháng một vòng, và Trái Đất lắc lư quanh nó trên một vòng tròn nhỏ. Khoảng cách $d$ thay đổi khoảng 5 phần trăm về mỗi phía trong một tháng, nên $X$ dao động trong khoảng từ $\qty{4400}{km}$ đến $\qty{4900}{km}$.
:::

## Vật có khối lượng phân bố liên tục

Một thanh, một tấm hay một khối không phải là một dãy chất điểm, nhưng ta có thể biến nó thành như thế. Ta chia vật thành những phần nhỏ có khối lượng $\mathrm{d}m$ và cộng vị trí của chúng bằng một tích phân. Một thanh nằm dọc trục $x$ có [khối lượng trên một đơn vị dài]{.idx} $\lambda(x)$, nên một đoạn dài $\mathrm{d}x$ có khối lượng $\mathrm{d}m = \lambda\,\mathrm{d}x$. Một tấm phẳng có khối lượng trên một đơn vị diện tích $\sigma$, và $\mathrm{d}m = \sigma\,\mathrm{d}A$.

::: example ex:rod-cm (Thanh nặng dần về một đầu)
Một thanh dài $L$ có khối lượng trên một đơn vị dài $\lambda(x) = \lambda_0(1 + x/L)$, tăng từ $\lambda_0$ ở một đầu đến $2\lambda_0$ ở đầu kia, như trên @fig:cm-rod-density. Khối lượng của thanh là
$$ M = \int_0^L \lambda_0\Bigl(1 + \frac{x}{L}\Bigr)\mathrm{d}x = \lambda_0\Bigl(L + \frac{L}{2}\Bigr) = \frac{3}{2}\lambda_0 L. $$
Tích phân của $x\,\mathrm{d}m$ là
$$ \int_0^L x\,\lambda_0\Bigl(1 + \frac{x}{L}\Bigr)\mathrm{d}x = \lambda_0\Bigl(\frac{L^2}{2} + \frac{L^2}{3}\Bigr) = \frac{5}{6}\lambda_0 L^2. $$
Vậy $X = \frac{5}{6}\lambda_0 L^2 \big/ \frac{3}{2}\lambda_0 L = 5L/9 \approx 0{,}556L$. Khối tâm dịch từ trung điểm về phía đầu nặng một đoạn $L/18$. Để kiểm tra, cho $\lambda$ không đổi: các bước như trên cho $X = L/2$.
:::

::: figure fig:cm-rod-density {fig=m1-05-cm-rod-density width=1}
Trên: khối lượng trên một đơn vị dài $\lambda$ của thanh tăng từ $\lambda_0$ đến $2\lambda_0$. Dưới: thanh, đậm hơn ở chỗ đặc hơn, với một đoạn nhỏ $\mathrm{d}x$. Khối tâm ở $X = 5L/9$, lệch về bên phải trung điểm.
:::

Các phần không cần nhỏ theo mọi phương. Chỉ cần toàn bộ khối lượng của mỗi phần nằm ở cùng một độ cao. Một tấm tam giác có $\sigma$ đều cho thấy điều này tiện lợi ra sao. Đặt cạnh đáy dài $b$ trên trục $x$ và đỉnh ở độ cao $h$, như trên @fig:cm-triangle. Cắt tam giác thành những dải mỏng song song với đáy. Dải ở độ cao $y$ có bề rộng $b(1 - y/h)$ và bề dày $\mathrm{d}y$, nên toàn bộ khối lượng của nó ở độ cao $y$, và
$$ Y = \frac{\int_0^h y\,\sigma b(1 - y/h)\,\mathrm{d}y}{\int_0^h \sigma b(1 - y/h)\,\mathrm{d}y} = \frac{b h^2/6}{b h/2} = \frac{h}{3}. $$
Khối tâm nằm ở một phần ba chiều cao. Lập luận tương tự với cạnh nào làm đáy cũng đặt khối tâm ở một phần ba chiều cao ứng với cạnh đó. Đó là giao điểm của ba [đường trung tuyến]{.idx key="đường trung tuyến của tam giác"}, vì mỗi đường trung tuyến cắt mọi dải song song với cạnh tương ứng tại trung điểm của dải.

::: figure fig:cm-triangle {fig=m1-05-cm-triangle width=1}
Một tam giác được cắt thành các dải song song với đáy. Khối lượng của mỗi dải nằm ở một độ cao, nên một tích phân theo $y$ cho $Y = h/3$. Các đường nét đứt là các đường trung tuyến; chúng gặp nhau tại khối tâm.
:::

::: example ex:half-disc-cm (Nửa hình tròn)
Một tấm [nửa hình tròn]{.idx key="khối tâm!của nửa hình tròn"} bán kính $R$, có $\sigma$ đều, nằm phía trên trục $x$. Do đối xứng, $X = 0$. Để tìm $Y$ ta dùng tọa độ cực (math3:N2, Chương 11): một mảnh nhỏ có diện tích $\mathrm{d}A = r\,\mathrm{d}r\,\mathrm{d}\theta$ và độ cao $y = r\sin\theta$, như trên @fig:cm-half-disc. Khối lượng là $M = \sigma\pi R^2/2$, và
$$ \int y\,\mathrm{d}m = \sigma\int_0^\pi\int_0^R r\sin\theta\; r\,\mathrm{d}r\,\mathrm{d}\theta = \sigma\,\frac{R^3}{3}\int_0^\pi \sin\theta\,\mathrm{d}\theta = \frac{2}{3}\sigma R^3. $$
Vậy $Y = \frac{2}{3}\sigma R^3 \big/ \frac{1}{2}\sigma\pi R^2 = \frac{4R}{3\pi} \approx 0{,}424R$. Điểm này thấp hơn $R/2$, vì nửa hình tròn có nhiều khối lượng hơn ở gần cạnh phẳng.
:::

::: figure fig:cm-half-disc {fig=m1-05-cm-half-disc width=1}
Nửa hình tròn trong tọa độ cực. Một mảnh có diện tích $r\,\mathrm{d}r\,\mathrm{d}\theta$ ở khoảng cách $r$ và góc $\theta$ có độ cao $r\sin\theta$. Khối tâm nằm trên trục đối xứng, ở độ cao $4R/(3\pi)$.
:::

Tính đối xứng giúp bớt việc: một vật có mặt phẳng, trục hay tâm đối xứng thì có khối tâm nằm trên đó. Một vật ghép từ nhiều phần có khối tâm tại trung bình có trọng số của khối tâm các phần, với trọng số là khối lượng của các phần. Khối tâm không nhất thiết nằm bên trong vật. Với một chiếc vòng, khối tâm nằm ở tâm của lỗ.

## Chuyển động của khối tâm

Cho đến đây, khối tâm chỉ là một vị trí trung bình. Để thấy nó có ích gì, hãy cho các chất điểm chuyển động và lấy đạo hàm @eq:centre-of-mass theo thời gian. Các khối lượng không đổi, nên $M\dot{\mathbf{R}}_\mathrm{cm} = \sum_i m_i\mathbf{v}_i = \mathbf{p}_\text{tot}$. Vận tốc của khối tâm là $\mathbf{v}_\mathrm{cm} = \dot{\mathbf{R}}_\mathrm{cm}$, và
$$ \mathbf{p}_\text{tot} = M\mathbf{v}_\mathrm{cm}. $$ {#eq:p-equals-mv}
Tổng động lượng của một hệ bằng động lượng của một chất điểm mang toàn bộ khối lượng, đặt tại khối tâm. Lấy đạo hàm thêm một lần và dùng @eq:system-momentum, ta được chuyển động của điểm đó.

::: derivation der:cm-motion (Chuyển động của khối tâm)
Với một hệ chất điểm có tổng khối lượng $M$ không đổi và có các nội lực tuân theo định luật 3 Newton,
$$ M\ddot{\mathbf{R}}_\mathrm{cm} = \mathbf{F}_\text{ext}. $$ {#eq:cm-motion}
Khối tâm chuyển động như một chất điểm khối lượng $M$ chịu tác dụng của tổng các ngoại lực. Nếu hệ cô lập thì khối tâm chuyển động với vận tốc không đổi.
:::

::: proof
Theo @eq:p-equals-mv, $M\dot{\mathbf{R}}_\mathrm{cm} = \mathbf{p}_\text{tot}$. Lấy đạo hàm thêm một lần: $M\ddot{\mathbf{R}}_\mathrm{cm} = \mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t$. Theo @der:momentum-conservation, $\mathrm{d}\mathbf{p}_\text{tot}/\mathrm{d}t = \mathbf{F}_\text{ext}$. Nếu $\mathbf{F}_\text{ext} = \mathbf{0}$ thì $\ddot{\mathbf{R}}_\mathrm{cm} = \mathbf{0}$, và $\dot{\mathbf{R}}_\mathrm{cm}$ không đổi.
:::

::: lean der:cm-motion
Lean kiểm tra phát biểu cho hữu hạn chất điểm có tổng khối lượng $M > 0$. Mỗi chất điểm tuân theo định luật 2 Newton, và các nội lực tuân theo định luật 3 Newton. Lean chứng tỏ rằng $\mathbf{R}_\mathrm{cm}(t)$ là vị trí của một chuyển động tuân theo định luật 2 Newton với khối lượng $M$ và lực $\mathbf{F}_\text{ext}$, và rằng $\dot{\mathbf{R}}_\mathrm{cm}$ không đổi khi mọi ngoại lực bằng không.
:::

Nội lực có thể lớn và phức tạp tùy ý mà vẫn không làm thay đổi chuyển động của khối tâm. Người trên ván trượt ở @fig:skater-throws-ball không thể dùng cú ném để dời khối tâm của người và quả bóng. Khi người nhảy cầu đã rời ván, không động tác xoắn người hay co người nào thay đổi được parabol của khối tâm. Chỉ các ngoại lực, ở đây là trọng lực và một chút lực cản của không khí, quyết định parabol đó.

[Vận động viên nhảy cao]{.idx key="vận động viên nhảy cao"} tận dụng điều này theo một cách trông như không thể có. Sau khi giậm nhảy, khối tâm đi theo một parabol mà vận động viên không thay đổi được nữa. Trong kiểu nhảy lưng qua xà, vận động viên uốn cong lưng trên xà, để đầu và chân buông xuống hai bên. @fig:high-jumper-cm mô hình hóa thân người như một dải đều uốn thành cung tròn bán kính $\qty{0.5}{m}$, chắn một góc $170^\circ$. Một cung tròn đều bán kính $r$ và nửa góc $\alpha$ có khối tâm nằm trên trục đối xứng, cách tâm cung một khoảng $r\sin\alpha/\alpha$ (@exr:arc-cm yêu cầu chứng minh điều này). Với $\alpha = 85^\circ$, khối tâm nằm dưới đỉnh cung $\qty{0.5}{m} - \qty{0.336}{m} = \qty{16.4}{cm}$. Khi đỉnh cung đi qua phía trên xà $\qty{10}{cm}$, khối tâm nằm dưới xà $\qty{6.4}{cm}$, trong khi lần lượt từng phần của thân người đều đi qua phía trên xà. Vận động viên vượt qua được một mức xà cao hơn đỉnh của parabol.

::: figure fig:high-jumper-cm {fig=m1-05-high-jumper-cm width=1}
Mô hình một vận động viên nhảy cao kiểu lưng qua xà ở mức xà $\qty{2.0}{m}$: thân người là một dải uốn quanh xà, nhìn từ bên cạnh, xà nhìn theo chiều dọc. Mọi phần của thân người đi qua phía trên xà, nhưng khối tâm đi qua phía dưới xà $\qty{6.4}{cm}$, trên parabol nét đứt.
:::

::: example ex:shell-burst (Quả pháo nổ trên không)
Một [quả pháo hoa]{.idx} rời mặt đất với tốc độ $\qty{40}{m/s}$, chếch $60^\circ$ so với phương ngang. Tại điểm cao nhất của quỹ đạo, nó nổ thành hai nửa có khối lượng bằng nhau. Một nửa dừng lại và rơi thẳng xuống. Nửa kia rơi xuống đất ở đâu? Bỏ qua không khí.

Các thành phần của vận tốc ban đầu là $v_x = \qty{20.0}{m/s}$ và $v_y = \qty{34.6}{m/s}$. Quả pháo lên tới đỉnh lúc $t = v_y/g = \qty{3.53}{s}$, tại $x = v_x t = \qty{70.6}{m}$ và độ cao $\qty{61.2}{m}$. Nếu không nổ, nó sẽ rơi xuống tại $R = 2v_x t = \qty{141}{m}$. Lực nổ là nội lực, nên theo @der:cm-motion khối tâm tiếp tục đi trên cùng parabol đó và chạm đất tại $x = \qty{141}{m}$. Cả hai nửa bắt đầu từ đỉnh mà không có vận tốc theo phương thẳng đứng, nên chúng chạm đất cùng lúc với khối tâm. Nửa thứ nhất chạm đất tại $x = \qty{70.6}{m}$, và khối tâm nằm chính giữa hai nửa, nên nửa thứ hai chạm đất tại $2(\qty{141.2}{m}) - \qty{70.6}{m} = \qty{212}{m}$. Động lượng cho cùng kết quả: tại đỉnh, tổng động lượng là $M v_x$, và toàn bộ động lượng này thuộc về nửa thứ hai, có khối lượng $M/2$, nên nửa đó chuyển động với tốc độ $2v_x = \qty{40}{m/s}$.
:::

@fig:shell-bursts cho đường đi của hai nửa và của khối tâm của chúng.

::: figure fig:shell-bursts {fig=m1-05-shell-bursts interactive=shell-bursts width=1}
Quả pháo của @ex:shell-burst. Nó nổ tại đỉnh thành hai nửa bằng nhau. Một nửa rơi thẳng xuống, nửa kia bay tiếp với tốc độ gấp đôi. Khối tâm, nằm chính giữa hai nửa, đi tiếp trên parabol nét đứt. Trên trang web, bạn chọn thời điểm nổ và cách chia khối lượng.
:::

Kết quả @der:cm-motion đúng cho mọi hệ chất điểm, và do đó cho mọi vật, trong cơ học Newton. Cần cẩn thận khi dùng nó trong hai trường hợp. Nếu hệ nhận thêm hay mất bớt khối lượng, như một tên lửa, thì $M$ không còn là hằng số, và mục sau chỉ ra cách xử lí. Ngoài ra, một vật có thể quay quanh khối tâm của nó, mà kết quả này không nói gì về chuyển động quay. Các chương về chuyển động quay mô tả chuyển động đó.

::: check chk:centre-of-mass
1. Một vật $\qty{1.0}{kg}$ đặt tại $x = 0$ và một vật $\qty{4.0}{kg}$ đặt tại $x = \qty{5.0}{m}$. Khối tâm của chúng ở đâu?
2. Một sợi dây mảnh được uốn thành nửa đường tròn bán kính $R$. Khối tâm của nó có nằm trên sợi dây không? Hãy dùng @fig:high-jumper-cm và công thức đi kèm để tìm nó.
3. Một con mèo rơi từ cành cây và xoay người trên không để tiếp đất bằng bốn chân. Cú xoay đó có làm thay đổi đường đi của khối tâm con mèo không?
:::
