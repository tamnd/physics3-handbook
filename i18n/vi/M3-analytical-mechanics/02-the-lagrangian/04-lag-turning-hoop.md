---
title: Hạt cườm trên vòng quay
source: content/M3-analytical-mechanics/02-the-lagrangian/04-lag-turning-hoop.md
source_hash: "edd864a6"
translator: agent:m1ch12
reviewed_by: ""
---

Các máy hơi nước thế kỉ mười chín giữ tốc độ của chúng bằng một bộ điều tốc li tâm Watt. Hai quả cầu nặng treo trên các tay đòn có bản lề vào một trục đứng do máy làm quay. Khi máy chạy nhanh hơn, các quả cầu văng ra và nâng lên, và một ống trượt trên trục nâng lên theo, đóng bớt van hơi. Khi máy chạy chậm lại, các quả cầu hạ xuống và van mở ra. Mỗi quả cầu chuyển động trên một đường tròn bán kính cố định, trong một mặt phẳng quay cùng trục: đó là hạt cườm trên vòng quay của Chương 1. Ở tốc độ quay nào các quả cầu bắt đầu nâng lên, và ở một tốc độ cho trước chúng nằm cao bao nhiêu?

Chương 1 đã tìm phương trình chuyển động của hạt cườm bằng nguyên lí d'Alembert, @eq:cns-turning-hoop-motion, và những chỗ nó có thể nằm yên, @fig:cns-turning-balance. Mục này thu được cùng phương trình đó từ một hàm Lagrange trong hai dòng, rồi đọc toàn bộ chuyển động từ một đường cong: thế năng hiệu dụng.

## Một liên kết chuyển động

Vòng có bán kính $R$ và quay quanh đường kính thẳng đứng của nó với tốc độ góc không đổi $\Omega$, nhờ một động cơ. Hạt cườm ở góc $\theta$ tính từ điểm thấp nhất, và vị trí của nó @eq:cns-turning-hoop là
$$ \mathbf{r} = R\,(\sin\theta\cos\Omega t,\ \sin\theta\sin\Omega t,\ -\cos\theta) . $$
Liên kết chuyển động, vì vị trí phụ thuộc cả $t$ lẫn $\theta$. Bước dẫn tới @eq:lag-lagrange-k đã cho phép điều này, nên công thức vẫn đúng nguyên như vậy.

Vận tốc có hai phần vuông góc nhau: $R\dot\theta$ dọc theo dây, và $R\Omega\sin\theta$ vuông góc với mặt phẳng vòng, do chuyển động quay. Hạt cườm cách trục một khoảng $\rho = R\sin\theta$. Vậy
$$
\mathcal{L} = \tfrac12 mR^2\dot\theta^2 + \tfrac12 mR^2\Omega^2\sin^2\theta + mgR\cos\theta .
$$ {#eq:lag-hoop}
Khi đó $\partial\mathcal{L}/\partial\dot\theta = mR^2\dot\theta$ và $\partial\mathcal{L}/\partial\theta = mR^2\Omega^2\sin\theta\cos\theta - mgR\sin\theta$. Phương trình Lagrange là
$$ mR^2\ddot\theta = mR^2\Omega^2\sin\theta\cos\theta - mgR\sin\theta , $$
chính là @eq:cns-turning-hoop-motion. Chương 1 cần gia tốc của hạt cườm trong ba chiều và thành phần của nó dọc theo dây. Ở đây chỉ cần tốc độ.

Có hai điều mới trong @eq:lag-hoop. Động năng chứa một số hạng không có $\dot\theta$, $\tfrac12 mR^2\Omega^2\sin^2\theta$, đến từ chuyển động của liên kết. Và thời gian không có mặt trong $\mathcal{L}$, dù nó có mặt trong $\mathbf{r}$: vòng trông như nhau ở mọi thời điểm.

## Thế năng hiệu dụng

Số hạng của $K$ không chứa $\dot\theta$ tác dụng như một thế năng, và nên chuyển nó sang đó. Hãy viết @eq:lag-hoop thành
$$ \mathcal{L} = \tfrac12 mR^2\dot\theta^2 - U_\mathrm{eff}(\theta) , $$
với [thế năng hiệu dụng]{.idx}
$$
U_\mathrm{eff}(\theta) = -mgR\cos\theta - \tfrac12 mR^2\Omega^2\sin^2\theta .
$$ {#eq:lag-hoop-ueff}
Bây giờ hạt cườm chuyển động như một hạt cườm trên vòng cố định, trong thế $U_\mathrm{eff}$ thay cho $U$. Số hạng thứ hai là thế li tâm của M1, @eq:centrifugal-potential, với $\rho = R\sin\theta$. Phương trình Lagrange tìm ra nó từ tốc độ của hạt cườm trong hệ quy chiếu mặt đất, không cần hệ quay và không cần lực li tâm.

Hãy nhân phương trình chuyển động với $\dot\theta$, và nó trở thành tốc độ biến thiên của một hằng số:
$$ \tfrac12 mR^2\dot\theta^2 + U_\mathrm{eff}(\theta) = \text{hằng số} . $$
Đây không phải năng lượng $K + U$. Hai đại lượng chênh nhau $mR^2\Omega^2\sin^2\theta$, thay đổi khi hạt cườm chuyển động, vì động cơ sinh công lên vòng để giữ tốc độ quay. Chương 4 chỉ ra hằng số này đến từ đâu: thời gian vắng mặt trong $\mathcal{L}$.

Hạt cườm có thể nằm yên ở chỗ $U_\mathrm{eff}$ có tiếp tuyến nằm ngang, và nằm yên bền ở chỗ $U_\mathrm{eff}$ có cực tiểu, như một hòn bi nằm ở đáy bát (@fig:lag-hoop-potential). Các đạo hàm là
$$ U_\mathrm{eff}' = mR\sin\theta\,(g - R\Omega^2\cos\theta) , \qquad U_\mathrm{eff}'' = mgR\cos\theta - mR^2\Omega^2\cos 2\theta . $$
Đạo hàm thứ nhất bằng không ở đáy, ở đỉnh, và ở chỗ $\cos\theta_\mathrm{b} = g/(R\Omega^2)$. Ở đáy $U_\mathrm{eff}'' = mR^2(g/R - \Omega^2)$, dương khi dưới $\Omega_\mathrm{c} = \sqrt{g/R}$ và âm khi trên nó. Ở các chỗ lệch, hãy dùng $g = R\Omega^2\cos\theta_\mathrm{b}$ và $\cos 2\theta = 2\cos^2\theta - 1$:
$$ U_\mathrm{eff}''(\theta_\mathrm{b}) = mR^2\Omega^2\sin^2\theta_\mathrm{b} , $$
luôn luôn dương. Trên $\Omega_\mathrm{c}$, đáy bát nhô lên thành một gò, và hai hõm mới mở ra hai bên nó.

::: figure fig:lag-hoop-potential {fig=m3-02-hoop-potential interactive=lag-hoop-potential width=0.8}
Thế năng hiệu dụng @eq:lag-hoop-ueff của một hạt cườm trên vòng quay, theo đơn vị $mgR$, ở bốn tốc độ quay. Ở $0{,}5\,\Omega_\mathrm{c}$ và ở $\Omega_\mathrm{c}$ nó có một cực tiểu, ở đáy. Ở $1{,}5\,\Omega_\mathrm{c}$ và $2\,\Omega_\mathrm{c}$ đáy là một gò, và các cực tiểu, đánh dấu bằng chấm, nằm ở $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2$.
:::

Trong phiên bản chuyển động của @fig:lag-hoop-potential, một thanh trượt đặt tốc độ quay từ không đến $2{,}5\,\Omega_\mathrm{c}$. Đường cong đổi dạng khi bạn di chuyển thanh trượt, và hình cho biết góc của các vị trí cân bằng bền cùng tần số của dao động nhỏ quanh chúng.

## Hạt cườm dao động nhanh đến đâu

Độ cong của $U_\mathrm{eff}$ tại một cực tiểu cho tần số của dao động nhỏ quanh nó. Gần một cực tiểu tại $\theta_0$, $U_\mathrm{eff} \approx U_\mathrm{eff}(\theta_0) + \tfrac12 U_\mathrm{eff}''(\theta_0)\,(\theta - \theta_0)^2$. Đây là thế năng của một lò xo, nên hạt cườm dao động với
$$
\omega^2 = \frac{U_\mathrm{eff}''(\theta_0)}{mR^2} .
$$ {#eq:lag-hoop-omega}
Dưới $\Omega_\mathrm{c}$, quanh đáy, $\omega^2 = g/R - \Omega^2$. Trên $\Omega_\mathrm{c}$, quanh các chỗ lệch, $\omega = \Omega\sin\theta_\mathrm{b}$. Đây là các kết quả của @exr:cns-turning-small, ở đây tìm được từ một đường cong.

::: example ex:lag-hoop-rates (Quả cầu điều tốc trên tay đòn \qty{0.15}{m})
*Bài toán.* Hãy mô hình hóa một quả cầu điều tốc như một hạt cườm trên vòng bán kính $R = \qty{0.15}{m}$. Hãy tìm tốc độ quay $\Omega_\mathrm{c}$ mà ở đó quả cầu bắt đầu nâng lên. Rồi tìm góc của nó, độ cao của nó so với điểm thấp nhất, và tần số dao động nhỏ của nó ở tốc độ quay $2\Omega_\mathrm{c}$.

*Lời giải.* Quả cầu bắt đầu nâng lên khi đáy không còn là cực tiểu, ở $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{8.09}{rad/s}$, tức 77 vòng một phút. Ở $2\Omega_\mathrm{c} = \qty{16.2}{rad/s}$, $\cos\theta_\mathrm{b} = (\Omega_\mathrm{c}/\Omega)^2 = 1/4$, nên $\theta_\mathrm{b} = 75{,}5^\circ$. Quả cầu nằm ở độ cao $R(1 - \cos\theta_\mathrm{b}) = \qty{0.11}{m}$ so với điểm thấp nhất. Nó dao động quanh chỗ này với $\omega = \Omega\sin\theta_\mathrm{b} = (\qty{16.2}{rad/s})(0{,}968) = \qty{15.7}{rad/s}$.

*Kiểm tra.* Ở chỗ lệch, quả cầu đi vòng trên một đường tròn nằm ngang cùng với trục, lệch góc $\theta_\mathrm{b}$ so với phương thẳng đứng trên một tay đòn dài $R$. Đó là một con lắc nón. Theo @eq:conical-pendulum nó quay một vòng trong $2\pi\sqrt{R\cos\theta_\mathrm{b}/g}$, cho $\Omega^2 = g/(R\cos\theta_\mathrm{b})$, cùng điều kiện.
:::

@fig:lag-hoop-frequency vẽ @eq:lag-hoop-omega theo tốc độ quay. Hai giới hạn kiểm tra nó. Ngay trên $\Omega_\mathrm{c}$, các hõm nông và gần đáy, $\theta_\mathrm{b}$ nhỏ, và $\omega$ giảm về không: hạt cườm trôi chậm. Ở xa trên $\Omega_\mathrm{c}$, hạt cườm nằm gần ngang tâm, $\sin\theta_\mathrm{b} \to 1$, và $\omega \to \Omega$. Ở đó trọng lực không còn đáng kể, và vòng tác dụng lên hạt cườm như một bàn xoay nằm ngang.

::: figure fig:lag-hoop-frequency {fig=m3-02-hoop-frequency width=0.75}
Tần số góc của dao động nhỏ của một hạt cườm trên vòng quay, theo tốc độ quay $\Omega$, cả hai theo đơn vị $\Omega_\mathrm{c} = \sqrt{g/R}$. Dưới $\Omega_\mathrm{c}$ hạt cườm dao động quanh đáy, với $\omega^2 = g/R - \Omega^2$. Trên đó hạt cườm dao động quanh một chỗ lệch, với $\omega = \Omega\sin\theta_\mathrm{b}$, và $\omega$ tiến tới $\Omega$ (đường nét đứt). Chấm đánh dấu @ex:lag-hoop-rates.
:::

Bộ điều tốc dùng các hõm trên $\Omega_\mathrm{c}$, nơi mỗi tốc độ quay có một độ cao riêng của các quả cầu. Gần $\Omega_\mathrm{c}$, độ cao thay đổi nhanh theo tốc độ quay, nhưng các quả cầu phản ứng chậm, vì $\omega$ nhỏ. Ở xa trên $\Omega_\mathrm{c}$, chúng phản ứng nhanh, nhưng độ cao hầu như không đổi. Một bộ điều tốc thật được chế tạo để chạy giữa hai vùng này.

## Nhìn từ hệ quay

M1 đã xét chuyển động nhìn từ một hệ quay với lực li tâm và lực Coriolis (@sec:inertial-force). Nhìn từ vòng, hạt cườm chuyển động trên một đường tròn cố định. Lực li tâm có thế @eq:centrifugal-potential, số hạng thứ hai của $U_\mathrm{eff}$. Lực Coriolis làm gì? Nó bằng $-2m\boldsymbol{\Omega}\times\mathbf{v}$, vuông góc với mặt phẳng vòng, vì $\mathbf{v}$ nằm trong mặt phẳng đó. Dây gánh lấy nó, và nó không sinh công dọc theo dây. Vậy hệ quay cho cùng $U_\mathrm{eff}$ và cùng phương trình.

Phương trình Lagrange làm được điều này mà không phải chọn hệ quy chiếu và không phải thêm lực quán tính. Hệ quy chiếu mặt đất là đủ, vì chuyển động quay của vòng nằm sẵn trong tốc độ của hạt cườm. Đó là công dụng của hàm Lagrange khi một liên kết chuyển động: hãy viết tốc độ trong một hệ quy chiếu quán tính, và các lực mà một hệ chuyển động cần đến sẽ hiện ra từ $\partial K/\partial q$.

::: check chk:lag-turning-hoop
1. Một hạt cườm nằm trên vòng bán kính \qty{0.10}{m}. Hãy tìm $\Omega_\mathrm{c}$, và tìm tần số dao động nhỏ quanh đáy ở $\Omega = \qty{5.0}{rad/s}$.
2. Hãy chứng tỏ rằng $U_\mathrm{eff}$ của @eq:lag-hoop-ueff có cùng giá trị tại $\theta$ và tại $-\theta$. Điều này nói gì về hai chỗ lệch?
3. Ở tốc độ quay nào quả cầu của @ex:lag-hoop-rates nằm ở $\theta_\mathrm{b} = 60^\circ$?
4. Đỉnh vòng có bao giờ là một vị trí nằm yên bền không? Hãy dùng $U_\mathrm{eff}''$ tại $\theta = 180^\circ$.
:::
