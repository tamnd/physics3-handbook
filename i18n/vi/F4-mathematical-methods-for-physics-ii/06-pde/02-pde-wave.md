---
title: Sóng
source: content/F4-mathematical-methods-for-physics-ii/06-pde/02-pde-wave.md
source_hash: "2201575d"
translator: agent
reviewed_by: ""
---

Vì sao một cú gảy trên sợi dây chạy đi và giữ nguyên dạng, trong khi điểm nóng nằm yên tại chỗ và nhạt dần? Sợi dây có khối lượng, nên định luật Newton cho nó gia tốc, tức đạo hàm bậc hai theo thời gian. Chỉ một thay đổi ấy biến sự lan rộng thành sự lan truyền với tốc độ cố định. M2, Chương 6 rút ra đầy đủ phương trình của sợi dây. Ở đây ta đi đường tắt, rồi so kết quả với khuếch tán.

## Sợi dây

Đạo hàm bậc hai theo thời gian từ đâu ra? Cho sợi dây có mật độ khối lượng dài $\mu$ được căng với lực căng $F_\mathrm{T}$, và gọi $u(x, t)$ là độ dịch chuyển ngang nhỏ của dây. Ta viết $F_\mathrm{T}$ cho lực căng, như M2, vì trong chương này $T$ là nhiệt độ. Xét đoạn dây giữa $x$ và $x + \Delta x$ (@fig:pde-string). Với độ dốc nhỏ, lực căng có cùng độ lớn dọc theo dây. Thành phần ngang của lực căng tại một điểm bằng $F_\mathrm{T}$ nhân độ dốc $\partial u/\partial x$ tại đó. Đoạn dây chịu hiệu của hai lực kéo ở hai đầu, nên định luật Newton cho
$$ \mu\,\Delta x\,\frac{\partial^2 u}{\partial t^2} = F_\mathrm{T}\,\frac{\partial u}{\partial x}(x + \Delta x, t) - F_\mathrm{T}\,\frac{\partial u}{\partial x}(x, t) . $$
Chia cho $\Delta x$ và cho đoạn dây co lại. Khi đó
$$ \frac{\partial^2 u}{\partial t^2} = c^2\,\frac{\partial^2 u}{\partial x^2} , \qquad c = \sqrt{\frac{F_\mathrm{T}}{\mu}} , $$ {#eq:pde-wave}
đó là phương trình sóng, với tốc độ $c$. Trong không gian, phương trình có dạng $\partial^2 u/\partial t^2 = c^2\,\nabla^2 u$.

::: figure fig:pde-string {fig=f4-06-string width=0.8}
Đoạn dây căng giữa $x$ và $x + \Delta x$ (màu nhấn). Lực căng $F_\mathrm{T}$ kéo dọc theo dây ở mỗi đầu. Hai đầu có độ dốc khác nhau, nên thành phần ngang của hai lực kéo không triệt tiêu nhau, và đoạn dây có gia tốc hướng về trục.
:::

Vế phải lại là độ cong, như ở @eq:pde-diffusion. Giờ nó quyết định gia tốc thay vì tốc độ thay đổi. Đoạn dây bị uốn cong không nhạt dần về dạng thẳng; nó tăng tốc về dạng thẳng, vượt quá, rồi truyền dạng ấy cho các đoạn bên cạnh.

::: example ex:pde-guitar (Tốc độ sóng trên dây đàn guitar)
Dây trên cùng của đàn guitar là thép trơn, đường kính \qty{0.254}{mm}, khối lượng riêng \qty{7850}{kg/m^3}. Chiều dài dao động của dây là $L = \qty{0.648}{m}$, và dây được lên nốt Mi (E) ở \qty{329.63}{Hz}. Ở mode thấp nhất, nửa bước sóng vừa khít trên dây (M2, Chương 8). Tìm tốc độ sóng trên dây và lực căng của dây.

*Ước lượng.* Bước sóng khoảng \qty{1.3}{m}, và dây dao động khoảng 330 lần mỗi giây. Vậy $c \approx \qty{1.3}{m}\times\qty{330}{Hz} \approx \qty{430}{m/s}$, gần tốc độ âm trong không khí.

*Lời giải.* Bước sóng là $2L = \qty{1.296}{m}$, nên $c = \qty{1.296}{m}\times\qty{329.63}{Hz} = \qty{427.20}{m/s}$. Mật độ khối lượng dài là
$$ \mu = \rho\,\frac{\pi d^2}{4} = \qty{7850}{kg/m^3}\times\frac{\pi\,(\qty{0.254e-3}{m})^2}{4} = \qty{3.9777e-4}{kg/m} . $$
Theo @eq:pde-wave, lực căng là $F_\mathrm{T} = \mu c^2 = \qty{3.9777e-4}{kg/m}\times(\qty{427.20}{m/s})^2 = \qty{72.592}{N}$. Một xung chạy hết dây trong $\qty{0.648}{m}/\qty{427.20}{m/s} = \qty{1.5169}{ms}$.

*Kiểm tra.* Đơn vị của $\unit{kg/m}\times\unit{m^2/s^2}$ là niutơn. Lực căng bằng trọng lượng của \qty{7.4}{kg}, một cú kéo tay chắc, và tốc độ khớp với ước lượng.
:::

## Nghiệm d'Alembert

Những dạng nào là nghiệm của @eq:pde-wave? Mọi dạng chuyển động với tốc độ $c$. Cho $u = f(x - ct)$. Theo quy tắc đạo hàm hàm hợp, $\partial^2 u/\partial t^2 = c^2 f''$ và $\partial^2 u/\partial x^2 = f''$, nên phương trình đúng với mọi $f$ có đạo hàm bậc hai. Dạng $g(x + ct)$ chạy sang trái cũng là nghiệm, và tổng của chúng cũng vậy. Thật ra mọi nghiệm đều có dạng này,
$$ u(x, t) = f(x - ct) + g(x + ct) , $$ {#eq:pde-dalembert-general}
như d'Alembert tìm ra năm 1747 [@dalembert1747]. Cho sợi dây bắt đầu với dạng $u_0(x)$ và vận tốc $u_1(x)$. Khớp $f$ và $g$ với hai hàm ấy, như M2, Chương 6 làm, ta được
$$ u(x, t) = \tfrac{1}{2}\bigl[u_0(x - ct) + u_0(x + ct)\bigr] + \frac{1}{2c}\int_{x - ct}^{x + ct} u_1(s)\,\mathrm{d}s . $$ {#eq:pde-dalembert}

Chỗ lồi được giữ yên rồi thả ra có $u_1 = 0$. Nó tách thành hai nửa, mỗi nửa cao bằng một nửa và giữ cùng dạng, chạy xa nhau với tốc độ $c$ (@fig:pde-dalembert). Trên dây đàn guitar, chỗ lồi rộng \qty{1.5}{cm} ở giữa dây tách thành hai nửa có đỉnh cách nhau \qty{25.6}{cm} sau \qty{0.3}{ms}. Chúng tới hai đầu dây sau \qty{0.76}{ms}, và hai đầu cố định gửi chúng trở lại ở dạng lộn ngược (M2, Chương 7).

::: figure fig:pde-dalembert {fig=f4-06-dalembert width=1 interactive=pde-dalembert}
Chỗ lồi cao \qty{2.0}{mm} và rộng \qty{1.5}{cm}, được giữ yên ở giữa dây đàn guitar của @ex:pde-guitar rồi thả ra. (a) Sợi dây tại $t = 0$ (nét đứt) và tại $t = \qty{0.3}{ms}$ (màu nhấn). Hai nửa, mỗi nửa cao \qty{1.0}{mm}, đã chạy \qty{12.8}{cm} về mỗi phía với $c = \qty{427.2}{m/s}$. (b) Đường đi của hai đỉnh trong mặt phẳng $x$, $t$, tức các đường $x = \pm ct$. Trong hình động, thanh trượt đặt thời gian từ \qty{0}{ms} tới \qty{0.6}{ms}, và hai nửa tách nhau với tốc độ $c$, giữ nguyên dạng.
:::

## Hai kiểu chuyển động

Hai chuyển động khác nhau thế nào? Đặt hai phương trình cạnh nhau, như ở @fig:pde-xt. Chỗ lồi trên thanh đồng giữ tâm ở chỗ cũ. Độ rộng tăng theo $\sqrt{t}$, lúc đầu nhanh rồi chậm dần, còn độ cao giảm. Hai nửa của chỗ lồi trên sợi dây giữ nguyên độ cao và độ rộng, và chạy mãi với tốc độ $c$. Sóng mang theo dạng và tín hiệu, đến nơi vào thời điểm xác định. Khuếch tán không mang dạng nào. Một ít nhiệt tới mọi khoảng cách ngay lập tức, còn phần lớn nhiệt tới muộn.

::: figure fig:pde-xt {fig=f4-06-xt width=1}
Hai kiểu chuyển động trong mặt phẳng $x$, $t$. (a) Nhiệt trên thanh đồng của @fig:pde-profiles. Dải trong phạm vi một độ rộng $\sigma$ quanh tâm (đậm) và hai độ rộng (nhạt) rộng ra theo $\sqrt{t}$. (b) Chỗ lồi trên dây đàn guitar của @fig:pde-dalembert: hai dải có độ rộng cố định chạy dọc các đường $x = \pm ct$.
:::

## Âm trong ống

Không khí trong ống có tuân theo cùng phương trình với sợi dây không? Có, với các thay đổi áp suất nhỏ. Gọi $p$ là độ thay đổi nhỏ của áp suất và $v$ là tốc độ của không khí dọc ống. Định luật Newton cho một lớp không khí khối lượng riêng $\rho_0$ cho $\rho_0\,\partial v/\partial t = -\partial p/\partial x$. Không khí chảy tách ra làm giảm áp suất. Với sự nén nhanh không trao đổi nhiệt, $\partial p/\partial t = -\gamma p_0\,\partial v/\partial x$, với tỉ số nhiệt dung riêng $\gamma$ và áp suất trung bình $p_0$. Lấy đạo hàm phương trình thứ nhất theo $x$ và phương trình thứ hai theo $t$, thì $v$ bị khử:
$$ \frac{\partial^2 p}{\partial t^2} = c^2\,\frac{\partial^2 p}{\partial x^2} , \qquad c = \sqrt{\frac{\gamma p_0}{\rho_0}} . $$ {#eq:pde-sound}
Không khí khô ở \qty{20}{°C} có $\gamma = 1{,}400$, $p_0 = \qty{101325}{Pa}$ và $\rho_0 = \qty{1.204}{kg/m^3}$, nên $c = \qty{343.25}{m/s}$.

Gửi một xung âm ngắn dọc ống dài \qty{0.50}{m}, hở cả hai đầu. Xung áp suất chạy dọc ống theo @eq:pde-dalembert-general, và ở đầu hở phía xa nó gặp không khí đứng yên của căn phòng. Tại đó xung bị gửi trở lại với dấu đảo ngược, thành xung áp suất thấp (@fig:pde-pipe). Sau hai lượt đi, xung trở lại dấu ban đầu. Vậy ống lặp lại sau mỗi $2L/c = \qty{2.9134}{ms}$, và phát ra nốt $c/2L = \qty{343.25}{Hz}$, gần nốt Fa (F) phía trên nốt Đô giữa.

::: figure fig:pde-pipe {fig=f4-06-pipe width=1}
Xung âm trong ống dài \qty{0.50}{m}, hở cả hai đầu. (a) Ống với xung áp suất cao (màu nhấn) chạy sang phải. (b) Đường đi của xung trong mặt phẳng $x$, $t$. Xung quay lại ở mỗi đầu, và đổi dấu tại đó (nét liền cho áp suất cao, nét đứt cho áp suất thấp). Xung trở lại dấu ban đầu sau $2L/c = \qty{2.91}{ms}$.
:::

::: check chk:pde-wave
1. Sợi dây thừng có mật độ khối lượng dài \qty{0.25}{kg/m}. Lực căng nào cho sóng chạy với tốc độ \qty{10}{m/s}?
2. Chỗ lồi cao \qty{4.0}{cm} được giữ yên trên sợi dây dài rồi thả ra. Mỗi nửa cao bao nhiêu khi hai nửa đã tách khỏi nhau?
3. Hàm nào trong $\sin(x - 2t)$, $e^{-(x + 2t)^2}$ và $e^{-t}\sin x$ là nghiệm của phương trình sóng với $c = 2$?
:::
