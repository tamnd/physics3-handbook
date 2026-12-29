---
title: Một mặt cầu
source: content/E3-optics/03-lenses-mirrors/01-lns-surface.md
source_hash: "3792b7c8"
translator: agent
reviewed_by: ""
---

Mặt nước phẳng làm hồ bơi trông nông hơn, nhưng không gom các tia lại với nhau. Khi mặt phân cách cong, các tia từ một điểm có thể gặp lại nhau tại một điểm khác. Trường hợp đơn giản nhất là một mặt cầu ngăn cách hai vật liệu. Đầu tròn của thanh thủy tinh và mặt trước của mắt là hai ví dụ. Mỗi thấu kính gồm hai mặt như vậy, nên ta bắt đầu với một mặt.

## Khúc xạ tại mặt cầu

Mặt cong bẻ tia sáng thế nào? Tại mỗi điểm, tia tuân theo định luật Snell với pháp tuyến tại điểm đó. Với mặt cầu, pháp tuyến tại mọi điểm đều đi qua tâm mặt cầu $C$. Trên @fig:lns-surface, điểm $O$ trên trục gửi một tia tới mặt cầu. Tia đi lên dưới góc $\alpha$ và gặp mặt cầu ở độ cao $h$, nơi pháp tuyến hợp với trục góc $\varphi$. Trong thủy tinh, tia đi xuống dưới góc $\beta$ và cắt trục tại $I$.

::: figure fig:lns-surface {fig=e3-03-surface width=0.85}
Khúc xạ tại mặt cầu có tâm $C$ nằm bên phải đỉnh $V$. Tia từ điểm $O$ trên trục đi lên dưới góc $\alpha$ và gặp mặt cầu ở độ cao $h$. Tại đó pháp tuyến (nét đứt) đi qua $C$ và hợp với trục góc $\varphi$. Tia tới hợp với pháp tuyến góc $\theta_1 = \alpha + \varphi$, đi tiếp dưới góc $\theta_2 = \varphi - \beta$, rồi cắt trục tại $I$. Các góc được vẽ lớn hơn nhiều so với gần đúng cận trục.
:::

Các góc trên hình tuân theo hai quy tắc. Góc tới, đo từ pháp tuyến, là $\theta_1 = \alpha + \varphi$. Góc khúc xạ là $\theta_2 = \varphi - \beta$. Khi đó định luật Snell, $n_1\sin\theta_1 = n_2\sin\theta_2$, xác định $\beta$ ứng với mỗi $\alpha$. Nói chung, các tia từ $O$ gặp mặt cầu ở những độ cao khác nhau sẽ cắt trục tại những điểm khác nhau. Vì vậy một điểm không cho một ảnh rõ nét.

Mọi hình vẽ trong chương này giữ cùng một quy ước dấu. Ánh sáng đi từ trái sang phải. Khoảng cách vật $s_\mathrm{o}$ dương khi vật ở bên trái mặt cầu. Khoảng cách ảnh $s_\mathrm{i}$ dương khi ảnh ở bên phải. Bán kính $R$ dương khi tâm mặt cầu nằm bên phải mặt cầu, như trên @fig:lns-surface.

## Gần đúng cận trục

Giờ ta chỉ xét các tia đi gần trục và hợp với trục những góc nhỏ. Với các tia cận trục này, mỗi sin và mỗi tang đều gần bằng góc tính theo radian. Mặt cầu ở gần trục cũng gần như phẳng. Đó là **gần đúng cận trục**. Nó biến định luật Snell thành dạng tuyến tính, $n_1\theta_1 = n_2\theta_2$, và cho $\alpha \approx h/s_\mathrm{o}$, $\beta \approx h/s_\mathrm{i}$ và $\varphi \approx h/R$. Thay các biểu thức này vào định luật tuyến tính:
$$ n_1\left(\frac{h}{s_\mathrm{o}} + \frac{h}{R}\right) = n_2\left(\frac{h}{R} - \frac{h}{s_\mathrm{i}}\right) . $$
Độ cao $h$ có mặt trong mọi số hạng và bị giản ước. Vậy
$$ \frac{n_1}{s_\mathrm{o}} + \frac{n_2}{s_\mathrm{i}} = \frac{n_2 - n_1}{R} . $$ {#eq:lns-surface}
Khoảng cách ảnh $s_\mathrm{i}$ không phụ thuộc $h$. Mọi tia cận trục từ $O$ đều cắt trục tại cùng điểm $I$, và $I$ là ảnh của $O$.

Các góc phải nhỏ tới mức nào? Sai số của $\sin\theta \approx \theta$ vào khoảng $\theta^2/6$. Nó bằng 0,5 phần trăm ở $10^\circ$ và 2 phần trăm ở $20^\circ$. @fig:lns-paraxial cho thấy sai số này ảnh hưởng tới các tia ra sao. Mặt thủy tinh có $R = \qty{10}{mm}$ gom các tia song song cận trục về một điểm ở sau nó \qty{29.2}{mm}. Tia song song ở độ cao \qty{3}{mm} gặp mặt cầu dưới góc $17{,}5^\circ$ so với pháp tuyến, và cắt trục ở trước điểm đó \qty{0.58}{mm}. Sai số tăng theo $h^2$, nên các tia ở ngoài làm ảnh nhòe. Đó là quang sai cầu, và @sec:lns-aberrations tìm cách làm nó nhỏ đi.

::: figure fig:lns-paraxial {fig=e3-03-paraxial width=0.7}
Mặt thủy tinh có $n = 1{,}52$ và $R = \qty{10}{mm}$. Đường cong cho khoảng cách từ đỉnh tới điểm mà tia song song với trục cắt trục, theo độ cao $h$ của tia. Gần đúng cận trục cho \qty{29.2}{mm} với mọi độ cao (nét đứt). Các tia chính xác theo định luật Snell cắt trục gần hơn: gần hơn \qty{0.58}{mm} ở $h = \qty{3}{mm}$ và \qty{1.67}{mm} ở $h = \qty{5}{mm}$.
:::

## Ảnh của một điểm

@eq:lns-surface đúng với mọi dấu của các số hạng. Khoảng cách ảnh âm có nghĩa là gì? Khi đó các tia rời mặt cầu và loe ra, như thể đi ra từ một điểm ở bên trái mặt cầu. Điểm ấy là ảnh ảo: mắt nhìn thấy nó, nhưng không có ánh sáng nào tới đó. Mặt phẳng giúp kiểm tra các dấu. Với $R \to \infty$, vế phải bằng không, và $s_\mathrm{i} = -(n_2/n_1)\,s_\mathrm{o}$. Từ nước ra không khí, $n_2/n_1 = 1/1{,}333$, nên ảnh của hòn đá ở dưới mặt nước \qty{2.0}{m} nằm dưới mặt nước \qty{1.50}{m}. Đó là độ sâu biểu kiến của @eq:rfr-apparent-depth.

Các tia song song đến từ một điểm ở rất xa, với $s_\mathrm{o} \to \infty$. Khi đó @eq:lns-surface cho ảnh tại
$$ s_\mathrm{i} = \frac{n_2 R}{n_2 - n_1} . $$ {#eq:lns-surface-focus}
Với mặt thủy tinh của @fig:lns-paraxial, khoảng cách này là $1{,}52 \times 10/0{,}52 = \qty{29.2}{mm}$. Điểm đó là tiêu điểm của mặt cầu. Mặt thứ hai có thể gặp các tia trước khi chúng tới điểm ấy. Khi đó các tia hội tụ về một điểm ở bên phải mặt thứ hai. Với mặt đó, điểm này là vật ảo, có $s_\mathrm{o}$ âm, và @eq:lns-surface vẫn đúng với dấu này.

## Quả cầu thủy tinh

Quả cầu có hai mặt, và cả hai đều bẻ tia về phía trục. So với kích thước, nó là một thấu kính mạnh. Người ta dùng các viên bi thủy tinh nhỏ để hội tụ ánh sáng vào sợi quang.

::: example ex:lns-ball (Tiêu điểm của quả cầu thủy tinh)
Một quả cầu thủy tinh đường kính \qty{10}{mm}, có $n = 1{,}52$, đặt dưới ánh nắng. Các tia cận trục hội tụ ở đâu (@fig:lns-ball)?

*Ước lượng.* Mặt trước, có $R = \qty{5}{mm}$, sẽ gom các tia về một điểm ở sau nó khoảng \qty{15}{mm}. Điểm đó ở quá mặt sau của quả cầu \qty{5}{mm}. Mặt sau bẻ các tia thêm nữa, nên tiêu điểm gần hơn, ở sau quả cầu vài milimét.

*Lời giải.* Tại mặt trước, $n_1 = 1$, $n_2 = 1{,}52$ và $R = +\qty{5}{mm}$. Theo @eq:lns-surface-focus, các tia hội tụ về một điểm ở bên phải mặt trước $1{,}52 \times 5/0{,}52 = \qty{14.62}{mm}$. Mặt sau cách mặt trước \qty{10}{mm}, nên điểm này nằm bên phải mặt sau \qty{4.62}{mm}. Với mặt sau, đó là vật ảo, có $s_\mathrm{o} = -\qty{4.62}{mm}$. Ở mặt sau, $n_1 = 1{,}52$, $n_2 = 1$ và $R = -\qty{5}{mm}$, vì tâm nằm bên trái. @eq:lns-surface cho
$$ \frac{1}{s_\mathrm{i}} = \frac{1 - 1.52}{-5} - \frac{1.52}{-4.615} = 0.1040 + 0.3293 = \qty{0.4333}{mm^{-1}} , $$
nên $s_\mathrm{i} = \qty{2.31}{mm}$. Ánh nắng hội tụ ở sau quả cầu \qty{2.31}{mm}.

*Kiểm tra.* Tiêu điểm cách tâm $5 + 2{,}31 = \qty{7.31}{mm}$. Kết quả khớp với công thức $nD/\big(4(n - 1)\big)$ cho quả cầu đường kính $D$, mà @exr:lns-ball-formula sẽ suy ra. Mọi đơn vị đều là milimét.
:::

::: figure fig:lns-ball {fig=e3-03-ball width=0.75}
Các tia song song qua quả cầu thủy tinh đường kính \qty{10}{mm}, có $n = 1{,}52$, vẽ theo định luật Snell tại mỗi mặt. Các tia cận trục gặp nhau tại tiêu điểm $F$, ở sau quả cầu \qty{2.31}{mm} và cách tâm $C$ của nó \qty{7.31}{mm}. Các tia ở ngoài cắt trục gần quả cầu hơn.
:::

Vậy quả cầu có tiêu cự ngắn. Giọt nước trên lá, hay chai nước tròn bên cửa sổ đầy nắng, cũng hội tụ ánh nắng theo cách ấy. Quả cầu nước hội tụ xa hơn, ở sau nó $D/2$, vì chiết suất của nước thấp hơn. Chai nước để ngoài nắng có thể làm giấy hay lá khô bốc cháy.

::: check chk:lns-surface
1. Ánh sáng từ không khí gặp mặt nước có $R = +\qty{20}{cm}$. Các tia song song cận trục gặp nhau ở đâu?
2. Vì sao mọi tia cận trục từ một điểm đều gặp nhau tại một điểm, còn các tia hợp với trục góc lớn thì không?
3. Ánh sáng đến từ bên trái. Tìm dấu của $R$ với mặt lồi về phía ánh sáng, và với mặt lồi về phía ngược lại.
4. Ở góc khoảng bao nhiêu thì sai số của $\sin\theta \approx \theta$ bằng một phần trăm?
5. Một quả cầu thủy tinh có đường kính gấp đôi quả cầu của @ex:lns-ball. Tiêu điểm ở sau nó bao xa?
:::
