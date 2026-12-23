---
title: Các dao động tử liên kết trong tự nhiên
source: content/M2-oscillations-and-waves/04-coupled-oscillators/05-cpl-examples.md
source_hash: "3c91a1cb"
translator: agent:e1ch02
reviewed_by: ""
---

Không khí bạn thở ra chứa đầy dao động tử liên kết. Trong mỗi phân tử cacbon điôxit, hai liên kết hóa học nối ba nguyên tử, và mỗi liên kết co giãn như một lò xo nhỏ. Chỉ cần hai bộ phận dao động được và tác dụng lực lên nhau, nên ta còn gặp chúng trong máy móc và mạch điện. Trong mục này, ta xét bốn trường hợp bằng phương pháp của @sec:cpl-eigenvalues: một phân tử, một lò xo vừa giãn vừa xoắn, một con lắc kép và hai dao động tử có tần số khác nhau. Trường hợp thứ năm là một mạch điện. Một [mạch LC]{.idx} là một dao động tử (@sec:lac-lc), và hai mạch LC dùng chung một tụ điện, hoặc có hai cuộn dây với hệ số hỗ cảm (@def:lac-mutual), có hai mode và có phách, với cùng dạng phương trình.

## Phân tử cacbon điôxit

Phân tử [cacbon điôxit]{.idx}, $\mathrm{CO_2}$, có dạng thẳng: một nguyên tử cacbon nằm giữa hai nguyên tử ôxi, O=C=O. Mỗi liên kết hóa học đóng vai trò một lò xo khi bị kéo giãn ít (M1 Chương 6). @fig:cpl-co2 cho thấy hai chuyển động dọc theo trục của phân tử trong đó khối tâm của nó đứng yên.

::: model mod:cpl-co2 (Các mode co giãn của cacbon điôxit)
Ba nguyên tử trên một đường thẳng, với các khối lượng $m_\mathrm{O}$, $m_\mathrm{C}$ và $m_\mathrm{O}$, được nối bằng hai lò xo có độ cứng $k$. Các giả thiết là:

- các nguyên tử chỉ chuyển động dọc theo trục của phân tử, và các chuyển động uốn không thuộc mô hình;
- mỗi liên kết hóa học đóng vai trò một lò xo tuân theo định luật Hooke, và hai nguyên tử ôxi không tác dụng lực trực tiếp lên nhau;
- chuyển động tuân theo các định luật Newton; với một dao động tử tuân theo định luật Hooke, vật lí lượng tử cho cùng các tần số (Q1 Vật lí hiện đại).
:::

Trong *[dao động co giãn đối xứng]{.idx}*, hai nguyên tử ôxi dịch chuyển ngược chiều nhau cùng một khoảng. Theo tính đối xứng, nguyên tử cacbon đứng yên, và mỗi nguyên tử ôxi dao động trên một lò xo có một đầu cố định, với $\omega_\mathrm{s} = \sqrt{k/m_\mathrm{O}}$. Trong *[dao động co giãn phản đối xứng]{.idx}*, hai nguyên tử ôxi cùng dịch chuyển một khoảng $x_\mathrm{O}$ theo một chiều, và nguyên tử cacbon dịch chuyển một khoảng $x_\mathrm{C}$ theo chiều ngược lại. Khối tâm đứng yên, nên $2m_\mathrm{O}x_\mathrm{O} + m_\mathrm{C}x_\mathrm{C} = 0$. Mỗi lò xo thay đổi chiều dài một khoảng $x_\mathrm{O} - x_\mathrm{C} = x_\mathrm{O}(1 + 2m_\mathrm{O}/m_\mathrm{C})$, và do đó
$$ \omega_\mathrm{s} = \sqrt{\frac{k}{m_\mathrm{O}}}, \qquad \omega_\mathrm{a} = \omega_\mathrm{s}\sqrt{1 + \frac{2m_\mathrm{O}}{m_\mathrm{C}}}. $$ {#eq:cpl-co2}

::: figure fig:cpl-co2 {fig=m2-04-co2 width=1}
Hai mode co giãn của phân tử $\mathrm{CO_2}$. (a) Dao động co giãn đối xứng: các nguyên tử ôxi dịch chuyển ngược chiều nhau, và nguyên tử cacbon đứng yên. (b) Dao động co giãn phản đối xứng: các nguyên tử ôxi dịch chuyển cùng nhau, và nguyên tử cacbon dịch chuyển theo chiều ngược lại, để khối tâm đứng yên. Các mũi tên không vẽ cùng tỉ lệ với các nguyên tử.
:::

::: example ex:cpl-co2 (Các tần số co giãn của cacbon điôxit)
Các tần số co giãn đo được của $\mathrm{CO_2}$ được cho dưới dạng [số sóng]{.idx key="số sóng!trong quang phổ học"} trong các bảng phổ: $\tilde\nu_\mathrm{s} = \qty{1333}{cm^-1}$ và $\tilde\nu_\mathrm{a} = \qty{2349}{cm^-1}$ [@shimanouchi1972]. Số sóng $\tilde\nu$ ứng với tần số $f = c\tilde\nu$. Tìm tỉ số của các tần số từ các khối lượng $m_\mathrm{O} = \qty{16.0}{u}$ và $m_\mathrm{C} = \qty{12.0}{u}$, và so sánh với tỉ số đo được. Sau đó tìm $k$ từ dao động co giãn đối xứng.

@eq:cpl-co2 cho $\omega_\mathrm{a}/\omega_\mathrm{s} = \sqrt{1 + 2m_\mathrm{O}/m_\mathrm{C}} = 1.915$. Tỉ số đo được là $2349/1333 = 1.762$, nên mô hình cao hơn \qty{9}{\%}. Dao động co giãn đối xứng có $f_\mathrm{s} = \const{c}\tilde\nu_\mathrm{s} = \qty{40.0}{THz}$, nên $k = m_\mathrm{O}(2\pi f_\mathrm{s})^2 = \qty{1.68e3}{N/m}$. Với giá trị $k$ này, mô hình dự đoán $f_\mathrm{a} = 1.915 f_\mathrm{s} = \qty{76.5}{THz}$, và giá trị đo được là \qty{70.4}{THz}.
:::

Chỉ từ các khối lượng, ta đã tìm được tỉ số với sai lệch không quá \qty{9}{\%}. Phần sai lệch còn lại có hai nguyên nhân. Hai liên kết hóa học tác dụng lên nhau qua các electron của nguyên tử cacbon, nên ma trận độ cứng thật có thêm một liên kết trực tiếp nhỏ giữa các nguyên tử ôxi, và mô hình bỏ qua liên kết này. Ngoài ra, dao động co giãn đối xứng có tần số gần bằng hai lần tần số của [mode uốn]{.idx}, \qty{667}{cm^-1}. Hai chuyển động trộn lẫn với nhau, và bảng cho giá trị trung bình của hai vạch gần \qty{1285}{cm^-1} và \qty{1388}{cm^-1} [@shimanouchi1972]. Dao động co giãn phản đối xứng làm các điện tích của phân tử chuyển động qua lại dọc theo trục của nó, nên nó hấp thụ ánh sáng hồng ngoại, ở bước sóng $1/\tilde\nu_\mathrm{a} = \qty{4.26}{\mu m}$. Dao động co giãn đối xứng không làm thay đổi mômen lưỡng cực điện của phân tử, nên nó không hấp thụ ánh sáng hồng ngoại.

## Con lắc Wilberforce

Một vật treo trên một [lò xo xoắn ốc]{.idx key="lò xo!xoắn ốc"} dài, và nó có thể chuyển động theo hai cách: lên xuống, và quay quanh trục của lò xo. Khi một lò xo xoắn ốc giãn ra, nó cũng xoắn một chút, và khi nó xoắn, nó cũng giãn ra một chút. Vậy hai chuyển động liên kết với nhau. [Wilberforce]{.idx key="Wilberforce, Lionel R."} nghiên cứu hệ này năm 1894 [@wilberforce1894]. Ông gắn thêm vào quả nặng các tay đòn mang những vật nhỏ điều chỉnh được, để chỉnh tần số của chuyển động quay cho bằng tần số của chuyển động lên xuống. Khi hai tần số bằng nhau, một quả nặng bắt đầu dao động lên xuống sẽ ngừng sau vài giây và chuyển sang quay, rồi lại bắt đầu dao động lên xuống (@fig:cpl-wilberforce). Đây là phách giữa hai mode, mỗi mode là một sự kết hợp của chuyển động lên xuống và chuyển động quay.

::: figure fig:cpl-wilberforce {fig=m2-04-wilberforce width=1}
Con lắc Wilberforce. (a) Một quả nặng có hai tay đòn với các đai ốc điều chỉnh được treo trên một lò xo xoắn ốc. Nó có thể dao động lên xuống, với độ dịch chuyển $z$, và quay, với góc $\theta$. (b) Khi hai tần số được chỉnh cho bằng nhau, quả nặng lần lượt dao động lên xuống rồi dao động quay. Mỗi đường được vẽ theo thang riêng của nó.
:::

## Con lắc kép với góc nhỏ

Treo một quả nặng khối lượng $m$ trên một sợi dây dài $L$, và treo một quả nặng thứ hai cùng khối lượng trên một sợi dây thứ hai cùng chiều dài từ quả nặng thứ nhất (@fig:cpl-double-pendulum). Với các dao động nhỏ, hai quả nặng chuyển động gần như theo phương ngang, với độ dịch chuyển $x_1$ và $x_2$. Sợi dây trên giữ cả hai quả nặng, nên lực căng của nó là $2mg$. Sợi dây dưới giữ một quả nặng, nên lực căng của nó là $mg$.

::: derivation der:cpl-double-pendulum (Các mode của con lắc kép)
Một sợi dây có lực căng $F_\mathrm{T}$ và nghiêng một góc nhỏ $\Delta x/L$ kéo sang ngang với lực $F_\mathrm{T}\Delta x/L$. Quả nặng 1 bị sợi dây trên kéo với lực $-2mg\,x_1/L$, và bị sợi dây dưới kéo với lực $mg(x_2 - x_1)/L$. Quả nặng 2 bị sợi dây dưới kéo với lực $-mg(x_2 - x_1)/L$. Vậy $\mathsf{M} = m\mathsf{I}$ và
$$ \mathsf{K} = \frac{mg}{L}\begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix}. $$
Với $\lambda = \omega^2 L/g$, @eq:cpl-det trở thành $(3 - \lambda)(1 - \lambda) - 1 = \lambda^2 - 4\lambda + 2 = 0$, nên $\lambda = 2 \mp \sqrt2$. Hàng thứ hai của @eq:cpl-eigen cho $a_2/a_1 = 1/(1 - \lambda)$. Vậy
$$ \omega_1 = \sqrt{(2 - \sqrt2)\,\frac{g}{L}} = 0.765\,\omega_0, \quad \frac{a_2}{a_1} = 1 + \sqrt2; \qquad \omega_2 = \sqrt{(2 + \sqrt2)\,\frac{g}{L}} = 1.848\,\omega_0, \quad \frac{a_2}{a_1} = 1 - \sqrt2 , $$ {#eq:cpl-double-pendulum}
trong đó $\omega_0 = \sqrt{g/L}$.
:::

Trong mode chậm, hai quả nặng dao động cùng chiều, và quả nặng dưới dịch chuyển xa gấp 2,41 lần quả nặng trên. Trong mode nhanh, chúng dao động ngược chiều nhau, và quả nặng dưới chỉ dịch chuyển bằng 0,41 lần quả nặng trên. Khi đó hai sợi dây gấp khúc tại quả nặng trên thành hình chữ chi. Nếu [con lắc kép]{.idx} bắt đầu ở góc lớn, chuyển động của nó không còn là tổng của các mode này. Chuyển động của nó là [hỗn loạn]{.idx}, và M4 Động lực học phi tuyến và hỗn loạn nghiên cứu nó.

::: figure fig:cpl-double-pendulum {fig=m2-04-double-pendulum width=1}
Con lắc kép với góc nhỏ. (a) Mode chậm: các quả nặng dao động cùng chiều, với $x_2/x_1 = 2.41$. (b) Mode nhanh: chúng dao động ngược chiều nhau, với $x_2/x_1 = -0.41$. Các độ dịch chuyển ngang được vẽ lớn hơn các góc nhỏ của mô hình.
:::

::: check chk:cpl-double-pendulum
Một con lắc kép có hai sợi dây dài \qty{0.50}{m}. Tìm chu kì của hai mode của nó, và so sánh chúng với chu kì của một con lắc dài \qty{0.50}{m}.
:::

## Liên kết yếu và tránh giao cắt

Hai cái chai ở phần mở đầu treo trên các sợi chỉ dài bằng nhau. Điều gì thay đổi khi hai dao động tử khác nhau? Cho hai vật cùng khối lượng $m$ có các tần số góc $\Omega_\mathrm{a}$ và $\Omega_\mathrm{b}$ khi vật kia được giữ đứng yên, tức là $\Omega_\mathrm{a}^2 = (k_1 + k_\mathrm{c})/m$ và $\Omega_\mathrm{b}^2 = (k_2 + k_\mathrm{c})/m$. Gọi $\Omega_\mathrm{c}$ là tần số liên kết, với $\Omega_\mathrm{c}^2 = k_\mathrm{c}/m$. Khi đó @eq:cpl-det trở thành $(\Omega_\mathrm{a}^2 - \omega^2)(\Omega_\mathrm{b}^2 - \omega^2) - \Omega_\mathrm{c}^4 = 0$, và hai nghiệm của nó là
$$ \omega_\pm^2 = \frac{\Omega_\mathrm{a}^2 + \Omega_\mathrm{b}^2}{2} \pm \sqrt{\Big(\frac{\Omega_\mathrm{a}^2 - \Omega_\mathrm{b}^2}{2}\Big)^2 + \Omega_\mathrm{c}^4} . $$ {#eq:cpl-avoided}

Bây giờ ta chỉnh dần tần số của dao động tử b cho đi qua tần số của dao động tử a, ví dụ bằng cách dịch một vật nhỏ dọc theo một con lắc. Khi không có liên kết, $\Omega_\mathrm{c} = 0$, và hai tần số là $\Omega_\mathrm{a}$ và $\Omega_\mathrm{b}$: hai đường thẳng cắt nhau tại chỗ $\Omega_\mathrm{b} = \Omega_\mathrm{a}$. Khi có liên kết, căn bậc hai trong @eq:cpl-avoided không bao giờ nhỏ hơn $\Omega_\mathrm{c}^2$. Vậy hai tần số chuẩn không bao giờ bằng nhau, và khoảng cách giữa $\omega_+^2$ và $\omega_-^2$ nhỏ nhất, bằng $2\Omega_\mathrm{c}^2$, tại chỗ giao cắt. Hai đường cong tiến lại gần nhau rồi rẽ ra xa nhau. Đây là hiện tượng **tránh giao cắt** (@fig:cpl-avoided-crossing).

::: figure fig:cpl-avoided-crossing {fig=m2-04-avoided-crossing width=1 interactive=cpl-avoided-crossing}
Các tần số chuẩn $\omega_+$ và $\omega_-$ của hai dao động tử liên kết theo tỉ số $\Omega_\mathrm{b}/\Omega_\mathrm{a}$, với $\Omega_\mathrm{c}^2 = 0.02\,\Omega_\mathrm{a}^2$. Các đường nét đứt là các tần số khi không có liên kết, và chúng cắt nhau. Các hình vẽ nhỏ cho thấy dạng của mỗi mode ở xa chỗ giao cắt và tại chỗ giao cắt.
:::

Ở xa chỗ giao cắt, mỗi mode gần như là chuyển động của một dao động tử, và dao động tử kia hầu như không chuyển động. Nếu cho dao động tử a bắt đầu dao động ở đó, chỉ một phần nhỏ năng lượng của nó truyền sang b. Tại chỗ giao cắt, hai dao động tử tham gia đều nhau vào mỗi mode, như ở @sec:cpl-normal-modes, và toàn bộ năng lượng truyền đi. Vậy một liên kết yếu chỉ có tác dụng đáng kể giữa các dao động tử có tần số gần nhau, và đó là lí do những cái chai ở phần mở đầu phải treo trên các sợi chỉ cùng chiều dài. Ở Chương 3 ta đã gặp quy tắc này với dao động tử cưỡng bức: lực cưỡng bức có tần số xa tần số riêng chỉ gây ra một đáp ứng nhỏ. Trong vật lí lượng tử, các [mức năng lượng]{.idx} của hai trạng thái liên kết cũng có hiện tượng tránh giao cắt này.
