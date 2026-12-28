---
title: Ứng suất
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/04-tns-stress.md
source_hash: "63bb943b"
translator: agent
reviewed_by: ""
---

Một máy nén thử ép một mẫu bê tông hình trụ đường kính \qty{150}{mm} cho tới khi nó vỡ. Một loại bê tông thông thường chịu được tới khoảng \qty{530}{kN}, tức ứng suất \qty{30}{MPa} trên mặt tròn. Các vết nứt không chạy thẳng xuống theo lực ép mà chạy xiên, và mẫu vỡ thường để lại hai hình nón chụm đỉnh vào nhau. Lực ép dọc theo trục, vậy mà vật liệu lại hỏng theo những mặt xiên. Lực trên một mặt đi qua một vật chịu tải phụ thuộc vào mặt ấy nghiêng thế nào, và mục này tìm lực ấy cho mọi độ nghiêng từ một bảng duy nhất, tenxơ ứng suất.

## Lực trên một mặt cắt

Hãy tưởng tượng một mặt phẳng đi qua một vật chịu tải, có pháp tuyến đơn vị $\hat{\mathbf{n}}$. Phần vật liệu ở phía mà $\hat{\mathbf{n}}$ chỉ tới kéo hoặc đẩy phần vật liệu ở phía bên kia, xuyên qua mặt phẳng. Chia lực ấy cho diện tích của một mảnh nhỏ trên mặt phẳng. Kết quả, một vectơ tính bằng pascal, là **vectơ ứng suất trên một mặt**, $\mathbf{t}(\hat{\mathbf{n}})$. Thành phần của nó dọc theo $\hat{\mathbf{n}}$ là ứng suất pháp $\sigma_\mathrm{n} = \hat{\mathbf{n}}\cdot\mathbf{t}$, dương khi kéo, còn thành phần nằm trong mặt phẳng là ứng suất tiếp $\tau$.

Lấy một thanh có tiết diện $A$ bị kéo dọc theo trục bằng lực $F$, để một mặt cắt ngang vuông góc với trục chịu ứng suất $\sigma_0 = F/A$. Bây giờ cắt xiên, với pháp tuyến hợp với trục một góc $\theta$ (@fig:tns-cut). Mặt cắt xiên có diện tích lớn hơn, $A/\cos\theta$, và vẫn chịu cùng lực $F$ dọc theo trục. Vậy vectơ ứng suất bằng $\sigma_0\cos\theta$, hướng dọc theo trục. Tách nó thành phần dọc theo pháp tuyến và phần dọc theo mặt cắt:
$$ \sigma_\mathrm{n} = \sigma_0\cos^2\theta , \qquad \tau = \sigma_0\sin\theta\cos\theta = \tfrac{1}{2}\,\sigma_0\sin 2\theta . $$ {#eq:tns-slant}
Ứng suất pháp lớn nhất trên mặt cắt ngang. Ở đó ứng suất tiếp bằng không, và nó lớn nhất, bằng $\sigma_0/2$, trên các mặt cắt nghiêng $45^\circ$. Mẫu bê tông hình trụ chịu \qty{15}{MPa} ứng suất tiếp trên các mặt ấy. Bê tông chịu cắt kém hơn chịu nén, nên nó vỡ theo các mặt xiên. Một thanh thép bị kéo tới khi chảy dẻo cũng hiện lên những đường xiên gần $45^\circ$ trên bề mặt đã đánh bóng, vì cùng lí do ấy.

::: figure fig:tns-cut {fig=f4-12-cut width=1}
Một thanh bị kéo với ứng suất $\sigma_0$ dọc theo trục. (a) Một mặt cắt ngang: vectơ ứng suất bằng $\sigma_0$, dọc theo pháp tuyến, không có ứng suất tiếp. (b) Một mặt cắt có pháp tuyến $\hat{\mathbf{n}}$ hợp với trục góc $\theta = 30^\circ$: vectơ ứng suất $\mathbf{t}$ vẫn dọc theo trục, có độ lớn $\sigma_0\cos\theta$, và tách thành phần pháp tuyến $\sigma_\mathrm{n} = 0{,}75\,\sigma_0$ và ứng suất tiếp $\tau = 0{,}43\,\sigma_0$. (c) $\sigma_\mathrm{n}$ và $\tau$ theo góc $\theta$: ứng suất tiếp lớn nhất ở $45^\circ$.
:::

## Tenxơ ứng suất

Trong một vật chịu tải theo nhiều hướng cùng lúc, vectơ ứng suất trên một mặt có thể chĩa theo bất kì hướng nào. Tuy vậy, nó được xác định hoàn toàn bởi các vectơ ứng suất trên ba mặt. Cắt ra từ vật một nêm nhỏ, có ba mặt vuông góc với ba trục và mặt thứ tư có pháp tuyến $\hat{\mathbf{n}}$ (@fig:tns-wedge). Nếu mặt xiên có diện tích $A$ thì mặt vuông góc với $x_j$ có diện tích $A\,n_j$. Trên mặt ấy tác dụng vectơ ứng suất của một mặt có pháp tuyến hướng ra ngoài là $-\hat{\mathbf{e}}_j$. Kí hiệu $\sigma_{ij}$ là thành phần thứ $i$ của vectơ ứng suất trên một mặt có pháp tuyến $+\hat{\mathbf{e}}_j$. Khi đó, theo định luật III Newton, phần vật liệu bên ngoài nêm đẩy lên mặt ấy một lực $-\sigma_{ij}A\,n_j$. Tổng các lực tác dụng lên nêm phải bằng khối lượng của nó nhân với gia tốc. Cả hai đều tỉ lệ với thể tích của nêm, mà thể tích nhỏ đi nhanh hơn diện tích khi nêm co lại. Vậy các lực trên các mặt cân bằng nhau:
$$ t_i(\hat{\mathbf{n}})\,A - \sigma_{ij}\,A\,n_j = 0 , \qquad t_i(\hat{\mathbf{n}}) = \sigma_{ij}\,n_j . $$ {#eq:tns-cauchy}
Chín số $\sigma_{ij}$ cho vectơ ứng suất trên mọi mặt đi qua một điểm. Chúng nối hai vectơ, $\hat{\mathbf{n}}$ và $\mathbf{t}$, bằng một định luật đúng trong mọi hệ trục, nên chúng lập thành một tenxơ hạng 2, tenxơ ứng suất. Các phần tử trên đường chéo là ứng suất pháp trên ba mặt của một khối lập phương nhỏ, còn các phần tử khác là ứng suất tiếp. Với thanh bị kéo, lấy $x_1$ dọc theo trục, phần tử duy nhất là $\sigma_{11} = \sigma_0$, và @eq:tns-cauchy cho $\mathbf{t} = \sigma_0 n_1\hat{\mathbf{e}}_1$, đúng vectơ ứng suất đã tìm ở trên.

Trong một chất lưu đứng yên không có ứng suất tiếp. Mọi mặt đều chịu một lực đẩy dọc theo pháp tuyến, như nhau với mọi độ nghiêng, nên $\mathbf{t} = -p\,\hat{\mathbf{n}}$ và
$$ \sigma_{ij} = -p\,\delta_{ij} . $$ {#eq:tns-pressure}
Áp suất là một ứng suất có cùng một bảng trong mọi hệ trục, vì $R_{ik}R_{jl}\delta_{kl} = \delta_{ij}$. Nó không có hướng riêng. Lực mà nó gây ra, $-p\,\hat{\mathbf{n}}A$, lấy hướng của mặt mà nó tác dụng lên, vì thế nước đẩy đáy cốc xuống dưới còn đẩy thành cốc sang ngang.

Tenxơ ứng suất đối xứng. Lấy một hình vuông nhỏ cạnh $h$, bề dày bằng một đơn vị, từ một vật ở trạng thái ứng suất phẳng. Ứng suất tiếp $\sigma_{21}$ trên hai mặt vuông góc với $x_1$ cho hai lực ngược chiều $\sigma_{21}h$ cách nhau $h$, tức một mômen lực $\sigma_{21}h^2$. Ứng suất tiếp $\sigma_{12}$ trên hai mặt kia cho mômen lực $\sigma_{12}h^2$ theo chiều ngược lại. Mômen quán tính của hình vuông tỉ lệ với $h^4$. Nếu hai mômen lực không triệt tiêu nhau thì hình vuông càng nhỏ sẽ càng quay nhanh dần. Vậy $\sigma_{12} = \sigma_{21}$, và cũng như thế, $\sigma_{ij} = \sigma_{ji}$. Trong chín phần tử chỉ có sáu phần tử độc lập.

::: figure fig:tns-wedge {fig=f4-12-wedge width=1}
Vì sao ứng suất là một tenxơ, vẽ trong một mặt phẳng. (a) Một nêm nhỏ có các mặt vuông góc với $x_1$ và $x_2$ và một mặt xiên có pháp tuyến $\hat{\mathbf{n}}$. Các mặt có độ dài $\ell n_1$, $\ell n_2$ và $\ell$, và các lực trên chúng cân bằng nhau, từ đó có $t_i = \sigma_{ij}n_j$. (b) Một hình vuông nhỏ với các ứng suất tiếp $\sigma_{21}$ trên hai mặt và $\sigma_{12}$ trên hai mặt kia. Mômen lực của chúng chỉ triệt tiêu nhau khi $\sigma_{12} = \sigma_{21}$.
:::

::: example ex:tns-can (Một vết xước trên lon nước ngọt)
Một lon nước ngọt giữ khí bên trong ở áp suất cao hơn không khí khoảng \qty{250}{kPa}. Lon có đường kính \qty{66}{mm}, thành lon dày khoảng \qty{0.10}{mm}. Tìm ứng suất trong thành lon dọc theo trục lon và theo vòng quanh lon. Sau đó tìm ứng suất pháp và ứng suất tiếp trên một vết xước nghiêng $30^\circ$ so với trục, và trên một vết xước dọc theo trục.

*Ước lượng.* Thành lon mỏng hơn bán kính $330$ lần, nên nó phải chịu ứng suất gấp hàng trăm lần áp suất khí: cỡ vài chục megapascal.

*Lời giải.* Cắt lon theo chiều dài. Khí đẩy hai nửa lon ra xa nhau với lực bằng $p$ nhân $2r$ trên mỗi mét chiều dài, và hai thành lon dày $t$ giữ chúng lại, nên ứng suất theo vòng quanh lon là $\sigma_\mathrm{h} = pr/t = \qty{250}{kPa}\times\qty{33}{mm}/\qty{0.10}{mm} = \qty{82.5}{MPa}$. Cắt lon theo chiều ngang. Khí đẩy lên đáy lon với lực $p\pi r^2$, và vành thành lon $2\pi rt$ giữ nó lại, nên ứng suất dọc theo trục là $\sigma_\mathrm{a} = pr/(2t) = \qty{41.25}{MPa}$. Lấy $x_1$ dọc theo trục và $x_2$ theo vòng quanh lon, ứng suất trong thành lon là $\sigma_{11} = \qty{41.25}{MPa}$, $\sigma_{22} = \qty{82.5}{MPa}$ và không có ứng suất tiếp. Xoay hệ trục một góc $30^\circ$, để $x'_1$ chạy dọc theo vết xước (@fig:tns-can). Theo @eq:tns-tensor-rule và @eq:tns-turn-plane,
$$ \sigma'_{11} = \sigma_{11}\cos^2 30^\circ + \sigma_{22}\sin^2 30^\circ = \qty{51.6}{MPa} , \qquad \sigma'_{22} = \sigma_{11}\sin^2 30^\circ + \sigma_{22}\cos^2 30^\circ = \qty{72.2}{MPa} , $$
$$ \sigma'_{12} = (\sigma_{22} - \sigma_{11})\sin 30^\circ\cos 30^\circ = \qty{17.9}{MPa} . $$
Vết xước có pháp tuyến dọc theo $x'_2$. Ứng suất làm nó toác ra là $\sigma'_{22} = \qty{72.2}{MPa}$, và ứng suất tiếp dọc theo nó là \qty{17.9}{MPa}. Một vết xước dọc theo trục có pháp tuyến theo vòng quanh lon, và ứng suất làm nó toác ra là toàn bộ $\sigma_\mathrm{h} = \qty{82.5}{MPa}$, lớn nhất so với mọi hướng khác.

*Kiểm tra.* Vết bằng $51{,}6 + 72{,}2 = 123{,}8$, đúng bằng $41{,}25 + 82{,}5$. Ở $0^\circ$, các công thức cho lại $\sigma_{11}$ và $\sigma_{22}$. Ứng suất theo vòng quanh lon gấp đôi ứng suất dọc trục, vì thế một lon nước, một chiếc xúc xích trong nước sôi hay một ống nước bị đóng băng đều nứt dọc theo chiều dài. Nhôm làm lon bắt đầu chảy dẻo ở khoảng \qty{250}{MPa}, gấp ba ứng suất lớn nhất ở đây.
:::

::: figure fig:tns-can {fig=f4-12-can width=1}
Thành lon nước ngọt của @ex:tns-can. (a) Chiếc lon với một hình vuông nhỏ trên thành lon, chịu \qty{41.25}{MPa} dọc theo trục và \qty{82.5}{MPa} theo vòng quanh lon, và một vết xước nghiêng $30^\circ$ so với trục. (b) Một hình vuông trên thành lon xoay theo vết xước: \qty{51.6}{MPa} dọc theo vết xước, \qty{72.2}{MPa} vuông góc với nó, ứng suất làm nó toác ra, và ứng suất tiếp \qty{17.9}{MPa} trên cả bốn mặt.
:::

## Các ứng suất chính

Tenxơ ứng suất đối xứng, nên nó có ba trục chính. Trên một mặt vuông góc với một trong các trục ấy, vectơ ứng suất nằm dọc theo pháp tuyến và không có ứng suất tiếp. Ba ứng suất pháp trên các mặt ấy là các ứng suất chính. Ở chiếc lon, chúng nằm dọc theo trục và theo vòng quanh lon. Ở trạng thái ứng suất phẳng, với $\sigma_{11}$, $\sigma_{22}$ và $\sigma_{12}$, các giá trị riêng của bảng $2\times 2$ là
$$ \sigma_\pm = \frac{\sigma_{11} + \sigma_{22}}{2} \pm \sqrt{\left(\frac{\sigma_{11} - \sigma_{22}}{2}\right)^2 + \sigma_{12}^2} , \qquad \tan 2\theta_\mathrm{p} = \frac{2\sigma_{12}}{\sigma_{11} - \sigma_{22}} , $$ {#eq:tns-principal-stress}
trong đó $\theta_\mathrm{p}$ là góc của trục chính thứ nhất tính từ $x_1$. Xoay pháp tuyến của một mặt cắt một góc $\theta$ tính từ $x_1$. Theo @eq:tns-cauchy và các công thức góc nhân đôi, ứng suất pháp và ứng suất tiếp trên mặt cắt là
$$ \sigma_\mathrm{n} = \sigma_\mathrm{c} + \sigma_\mathrm{d}\cos 2\theta + \sigma_{12}\sin 2\theta , \qquad \tau = -\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta , $$ {#eq:tns-mohr}
với $\sigma_\mathrm{c} = (\sigma_{11} + \sigma_{22})/2$, $\sigma_\mathrm{d} = (\sigma_{11} - \sigma_{22})/2$, và ứng suất tiếp lấy theo hướng đi trước pháp tuyến $90^\circ$. Khi $\theta$ quay, điểm $(\sigma_\mathrm{n}, \tau)$ chạy trên một đường tròn có tâm ở $\sigma_\mathrm{c}$ và bán kính $\sqrt{\sigma_\mathrm{d}^2 + \sigma_{12}^2}$, nhanh gấp đôi mặt cắt quay. Đó là vòng tròn Mohr (@fig:tns-mohr). Nó cắt trục $\tau = 0$ tại hai ứng suất chính, còn điểm cao nhất và điểm thấp nhất của nó cho ứng suất tiếp lớn nhất, trên các mặt cắt nghiêng $45^\circ$ so với các trục chính.

Một viên phấn bị vặn xoắn giữa các ngón tay cho thấy điều đó. Bề mặt của nó chỉ chịu ứng suất tiếp, $\sigma_{11} = \sigma_{22} = 0$ và $\sigma_{12} = \tau_0$. Theo @eq:tns-principal-stress, các ứng suất chính bằng $\pm\tau_0$, nghiêng $45^\circ$ so với trục. Phấn gãy khi bị kéo, nên nó gãy theo một đường xoắn ốc nghiêng $45^\circ$ so với chiều dài.

::: example ex:tns-bolt (Các ứng suất chính trong một bu lông)
Khi siết một bu lông thép, thân của nó bị kéo dãn dọc theo trục với \qty{400}{MPa}, và lực vặn của cờ lê thêm vào một ứng suất tiếp \qty{150}{MPa} trên bề mặt. Tìm các ứng suất chính ở bề mặt, hướng của chúng và ứng suất tiếp lớn nhất.

*Ước lượng.* Lực kéo và ứng suất tiếp cộng lại cho kết quả lớn hơn từng cái riêng. Ứng suất chính lớn nhất phải trên \qty{400}{MPa}, còn ứng suất chính thứ hai, nhỏ, phải là một lực nén.

*Lời giải.* Lấy $x_1$ dọc theo trục và $x_2$ theo vòng quanh thân bu lông, $\sigma_{11} = \qty{400}{MPa}$, $\sigma_{22} = 0$ và $\sigma_{12} = \qty{150}{MPa}$. Khi đó $\sigma_\mathrm{c} = \sigma_\mathrm{d} = \qty{200}{MPa}$, và bán kính vòng tròn Mohr là $\sqrt{200^2 + 150^2} = \qty{250}{MPa}$. Theo @eq:tns-principal-stress
$$ \sigma_+ = 200 + 250 = \qty{450}{MPa} , \qquad \sigma_- = 200 - 250 = \qty{-50}{MPa} , \qquad \tan 2\theta_\mathrm{p} = \frac{2\times 150}{400} = 0.75 , $$
nên $2\theta_\mathrm{p} = 36{,}9^\circ$ và $\theta_\mathrm{p} = 18{,}4^\circ$. Lực kéo lớn nhất, \qty{450}{MPa}, tác dụng theo hướng lệch $18{,}4^\circ$ so với trục, và một lực nén \qty{50}{MPa} theo hướng vuông góc với nó. Ứng suất tiếp lớn nhất bằng bán kính, \qty{250}{MPa}, trên các mặt cắt nghiêng $45^\circ$ so với hai hướng ấy.

*Kiểm tra.* Tổng $450 - 50 = 400$ bằng vết $\sigma_{11} + \sigma_{22}$. Tích $450\times(-50) = -22\,500$ bằng định thức $400\times 0 - 150^2$. Thay $\theta = 18{,}4^\circ$ vào @eq:tns-mohr: $\tau = -200\times 0{,}600 + 150\times 0{,}800 = 0$, nên trên mặt ấy không có ứng suất tiếp. Lực vặn nâng ứng suất lớn nhất từ \qty{400}{MPa} lên \qty{450}{MPa}, và đó là một lí do khiến bu lông có thể gãy ngay lúc đang siết chứ không phải về sau.
:::

::: figure fig:tns-mohr {fig=f4-12-mohr width=1 interactive=tns-cut}
Ứng suất ở bề mặt bu lông của @ex:tns-bolt. (a) Một hình vuông trên bề mặt với \qty{400}{MPa} dọc theo trục và ứng suất tiếp \qty{150}{MPa}, và một mặt cắt có pháp tuyến $\hat{\mathbf{n}}$ hợp với trục góc $\theta$, với vectơ ứng suất $\mathbf{t}$ của nó tách thành $\sigma_\mathrm{n}$ và $\tau$. (b) Vòng tròn Mohr, tâm ở \qty{200}{MPa} và bán kính \qty{250}{MPa}. Mặt cắt ở $\theta = 0$ là điểm $(400; 150)$. Các ứng suất chính, \qty{450}{MPa} và \qty{-50}{MPa}, là nơi vòng tròn cắt trục, còn điểm cao nhất và điểm thấp nhất cho ứng suất tiếp lớn nhất. Trong hình động, hãy xoay mặt cắt: điểm chạy quanh vòng tròn nhanh gấp đôi.
:::

::: check chk:tns-stress
1. Một thanh bị kéo với \qty{100}{MPa} được cắt theo mặt lệch $60^\circ$ so với mặt cắt ngang. Tìm $\sigma_\mathrm{n}$ và $\tau$ trên mặt cắt.
2. Nước ở độ sâu \qty{10}{m} có áp suất \qty{200}{kPa}. Viết tenxơ ứng suất của nó. Vectơ ứng suất trên một mặt nghiêng $30^\circ$ bằng bao nhiêu?
3. Chiếc lon của @ex:tns-can được làm lạnh, và áp suất giảm xuống \qty{150}{kPa}. Mỗi phần tử của ứng suất thay đổi thế nào?
:::
