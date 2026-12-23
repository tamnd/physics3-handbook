---
title: Khuếch tán và nhiệt
source: content/F4-mathematical-methods-for-physics-ii/06-pde/01-pde-diffusion.md
source_hash: "2980bd6a"
translator: agent
reviewed_by: ""
---

Vì sao một điểm nóng trên thanh kim loại nhạt dần ngay tại chỗ thay vì chạy dọc thanh? Có hai điều quyết định. Nhiệt được bảo toàn, nên phần rời chỗ này sẽ tới chỗ bên cạnh. Nhiệt cũng chảy xuôi theo độ dốc, từ nóng sang lạnh, với tốc độ do độ dốc quyết định. Ghép hai điều ấy lại, ta được một phương trình chung cho thuốc nhuộm, đường, oxy và nhiệt.

## Bảo toàn trong một lớp mỏng

Định luật bảo toàn dễ viết nhất cho một lát mỏng. Lấy ống có tiết diện $A$ dọc theo $x$, và gọi $u(x, t)$ là lượng thuốc nhuộm trong mỗi mét khối, tức nồng độ. Thông lượng $J(x, t)$ là lượng đi qua mỗi mét vuông của mặt cắt tại $x$ trong mỗi giây, tính dương khi sang phải. Xét lớp mỏng giữa $x$ và $x + \Delta x$ (@fig:pde-slab). Lượng thuốc nhuộm trong lớp là $u\,A\,\Delta x$. Nó chỉ thay đổi do phần đi vào ở mặt trái và phần đi ra ở mặt phải:
$$ \frac{\partial}{\partial t}\bigl(u\,A\,\Delta x\bigr) = A\,J(x, t) - A\,J(x + \Delta x, t) . $$
Chia cho $A\,\Delta x$ rồi cho lớp co lại. Hiệu hai thông lượng trở thành đạo hàm, và
$$ \frac{\partial u}{\partial t} = -\frac{\partial J}{\partial x} . $$ {#eq:pde-conservation}
Trong không gian, cách đếm ấy trên một hộp nhỏ cho $\partial u/\partial t + \nabla \cdot \mathbf{J} = 0$, phương trình liên tục ở F3, Chương 8. Nơi nào chảy ra nhiều hơn chảy vào, nồng độ ở đó giảm.

::: figure fig:pde-slab {fig=f4-06-slab width=1}
Bảo toàn trong một lớp mỏng. (a) Lớp mỏng của ống giữa $x$ và $x + \Delta x$, với thông lượng $J(x)$ đi vào ở mặt trái và $J(x + \Delta x)$ đi ra ở mặt phải. (b) Phân bố nồng độ $u$ (màu nhấn). Thông lượng $J = -D\,\partial u/\partial x$ (các mũi tên dưới trục) hướng xuôi dốc, và lớn nhất nơi phân bố dốc nhất.
:::

## Định luật thông lượng

Riêng định luật bảo toàn chưa xác định được $u$, vì có hai ẩn là $u$ và $J$. Điều thứ hai khép bài toán lại. Các phân tử thuốc nhuộm va chạm hỗn loạn. Số phân tử đi qua mặt cắt từ phía đông đúc sang phía thưa nhiều hơn chiều ngược lại. Với độ dốc nhỏ, thông lượng tỉ lệ với độ dốc:
$$ J = -D\,\frac{\partial u}{\partial x} . $$ {#eq:pde-fick}
Đây là định luật Fick năm 1855 [@fick1855], và $D$ là hệ số khuếch tán. Đơn vị của $D$ suy ra từ @eq:pde-fick. Một lượng trên mỗi mét vuông mỗi giây bằng $D$ nhân một lượng trên $\unit{m^4}$, nên $D$ có đơn vị \unit{m^2/s}. Thay @eq:pde-fick vào @eq:pde-conservation. Với $D$ không đổi,
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^2 u}{\partial x^2} , $$ {#eq:pde-diffusion}
đó là phương trình khuếch tán. Trong không gian, thông lượng là $\mathbf{J} = -D\,\nabla u$, và $\partial u/\partial t = D\,\nabla^2 u$.

Phương trình này là quy tắc về hình dạng. Tốc độ thay đổi tại một điểm tỉ lệ với độ cong của phân bố tại đó (@fig:pde-curvature). Ở đỉnh một chỗ lồi, $\partial^2 u/\partial x^2 < 0$, nên chỗ lồi hạ xuống. Ở đáy một chỗ lõm, độ cong dương, nên chỗ lõm được lấp đầy. Nơi phân bố thẳng, lượng chảy vào bằng lượng chảy ra, và không có gì thay đổi. Vậy phương trình bào mòn mọi chỗ lồi và lấp mọi chỗ lõm, và phân bố chỉ có thể trơn hơn.

::: figure fig:pde-curvature {fig=f4-06-curvature width=1}
Phương trình khuếch tán đọc độ cong. Phân bố $u(x)$ có một chỗ lồi và một chỗ lõm (màu nhấn), cùng tốc độ $\partial u/\partial t = D\,\partial^2 u/\partial x^2$ tại mười một điểm (các mũi tên). Chỗ lồi hạ xuống, chỗ lõm được lấp, còn đoạn thẳng giữa chúng giữ nguyên. Đường nét đứt là phân bố sau đó một chút.
:::

## Nhiệt

Nhiệt tuân theo phương trình của thuốc nhuộm, vì nó tuân theo đúng hai điều ấy. Nhiệt trong mỗi mét khối chất rắn là $\rho c_p T$, với khối lượng riêng $\rho$, nhiệt dung riêng $c_p$ và nhiệt độ $T$. Định luật Fourier [@fourier1822] cho mật độ dòng nhiệt $q = -k\,\partial T/\partial x$, với độ dẫn nhiệt $k$ ở T1, Chương 5. Định luật bảo toàn năng lượng khi đó cho
$$ \frac{\partial T}{\partial t} = \frac{k}{\rho c_p}\,\frac{\partial^2 T}{\partial x^2} , $$ {#eq:pde-heat}
tức phương trình truyền nhiệt. Đó là @eq:pde-diffusion với $u = T$ và hệ số khuếch tán nhiệt $D = k/(\rho c_p)$. Trong chương này $T$ là nhiệt độ. Với đồng, $D = \qty{401}{W/(m.K)}/(\qty{8960}{kg/m^3}\times\qty{385}{J/(kg.K)}) = \qty{1.16e-4}{m^2/s}$, còn với nước ở \qty{20}{°C} là \qty{1.43e-7}{m^2/s}. Nhiệt lan trong đồng nhanh hơn trong nước khoảng 800 lần, và đường trong nước lại chậm hơn 275 lần nữa (@fig:pde-diffusivities).

::: figure fig:pde-diffusivities {fig=f4-06-diffusivities width=1}
Hệ số khuếch tán gần nhiệt độ phòng trên thang logarit, từ thuốc nhuộm trong gelatin tới nhiệt trong đồng. Thang phía trên cho thời gian $L^2/(2D)$ để một vết lan tới độ rộng $L = \qty{1}{cm}$. Đường trong nước cần khoảng một ngày, còn nhiệt trong đồng cần chưa tới một giây.
:::

## Bao xa trong một khoảng thời gian

Lan qua một quãng cho trước thì mất bao lâu? Phương trình không chứa tốc độ nào. Nó nối tốc độ thay đổi theo thời gian với độ cong theo không gian, nên nối thời gian với bình phương độ dài. Cho phân bố có độ rộng $L$ và độ cao $u$. Khi đó $\partial u/\partial t$ cỡ $u/t$, còn $D\,\partial^2 u/\partial x^2$ cỡ $Du/L^2$. Hai vế khớp nhau khi
$$ L^2 \sim D\,t . $$ {#eq:pde-scaling}
Muốn độ rộng gấp đôi thì phải chờ lâu gấp bốn. **Sự lan theo căn bậc hai** này là dấu hiệu của khuếch tán. Không có mặt sóng nào chạy với một tốc độ, và sự lan chậm dần khi vết rộng ra.

Độ rộng tuân theo một định luật chính xác, với mọi dạng ban đầu. Gọi $N = \int u\,\mathrm{d}x$ là toàn bộ lượng chất, và đo độ rộng bằng bình phương khoảng cách trung bình tới tâm, $\sigma^2 = \int x^2 u\,\mathrm{d}x / N$, với tâm tại $x = 0$. Lấy đạo hàm dưới dấu tích phân và dùng @eq:pde-diffusion. Hai lần tích phân từng phần, với $u$ và độ dốc bằng không ở xa, cho
$$ \frac{\mathrm{d}}{\mathrm{d}t}\int x^2 u\,\mathrm{d}x = D\int x^2\,\frac{\partial^2 u}{\partial x^2}\,\mathrm{d}x = 2D\int u\,\mathrm{d}x = 2DN . $$
Các bước tương tự cho thấy $N$ và tâm giữ nguyên. Vậy
$$ \sigma^2 = \sigma_0^2 + 2Dt , $$ {#eq:pde-width}
chính là đường thẳng ở @fig:pde-opening. Trong ba chiều, mỗi tọa độ $x$, $y$ và $z$ đều lan theo cách này.

::: example ex:pde-sugar (Đường trong nước đứng yên)
Viên đường tan ở đáy cốc nước đứng yên ở \qty{25}{°C}. Hệ số khuếch tán của saccarozơ trong nước là $D = \qty{5.2e-10}{m^2/s}$. Từ một lớp mỏng ở đáy, đường cần bao lâu để lan lên tới độ rộng $\sigma = \qty{1.0}{cm}$?

*Ước lượng.* Theo @eq:pde-scaling, $t \sim L^2/D = (\qty{1e-2}{m})^2/(\qty{5.2e-10}{m^2/s}) = \qty{1.9e5}{s}$, khoảng hai ngày.

*Lời giải.* Lớp mỏng có $\sigma_0 \approx 0$. Đáy cốc phản xạ đường lại, nên phân bố đường là nửa của phân bố có tâm tại đáy, với cùng $\sigma$. Theo @eq:pde-width,
$$ t = \frac{\sigma^2}{2D} = \frac{(\qty{1.0e-2}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{9.6154e4}{s} = \qty{26.709}{h} . $$
Vậy đường cần hơn một ngày để lên tới \qty{1}{cm}.

*Kiểm tra.* Đơn vị của $\unit{m^2}/(\unit{m^2/s})$ là giây. Đáp số bằng nửa ước lượng, do thừa số $2$ trong @eq:pde-width. Cốc nước được khuấy sẽ ngọt sau vài giây, nên chính chiếc thìa, chứ không phải khuếch tán, đã trộn đều cốc trà.
:::

## Phân bố tại bốn thời điểm

Có thể theo dõi định luật về độ rộng trên một thanh thật. @fig:pde-profiles theo dõi một điểm nóng trên thanh đồng mảnh, trong đó nhiệt chỉ chảy dọc thanh. Chớp sáng ngắn để lại chỗ lồi cao $\qty{40}{K}$ và rộng $\sigma_0 = \qty{2.0}{mm}$. Chỗ lồi giữ dạng Gauss, với độ rộng theo @eq:pde-width, điều mà @exr:pde-gaussian-solves kiểm tra. Tại $\qty{0.05}{s}$, $\qty{0.2}{s}$ và $\qty{0.8}{s}$, độ rộng là $\qty{3.95}{mm}$, $\qty{7.10}{mm}$ và $\qty{13.8}{mm}$. Mỗi thời điểm gấp bốn lần thời điểm trước, còn mỗi độ rộng nhiều nhất gấp đôi độ rộng trước. Tỉ số tiến tới $2$ khi $\sigma_0$ ít quan trọng dần. Diện tích dưới chỗ lồi giữ nguyên, nên độ cao giảm theo $1/\sigma$, còn $\qty{5.81}{K}$ tại $\qty{0.8}{s}$.

::: figure fig:pde-profiles {fig=f4-06-profiles width=1 interactive=pde-spreading}
Điểm nóng lan dọc thanh đồng, với $D = \qty{1.16e-4}{m^2/s}$. (a) Nhiệt độ cao hơn phần còn lại của thanh tại $t = 0$ (nét đứt), \qty{0.05}{s}, \qty{0.2}{s} (màu nhấn) và \qty{0.8}{s}. Đỉnh giảm từ \qty{40}{K} xuống \qty{20.3}{K}, \qty{11.3}{K} và \qty{5.81}{K}, còn diện tích giữ nguyên. (b) Bình phương độ rộng theo thời gian, đường thẳng $\sigma^2 = \sigma_0^2 + 2Dt$, với bốn thời điểm là các chấm. Trong hình động, thanh trượt đặt thời gian từ \qty{0}{s} tới \qty{1}{s}, và chỗ lồi rộng ra theo $\sqrt{t}$ với diện tích không đổi.
:::

::: check chk:pde-diffusion
1. Phân bố thuốc nhuộm là $u = (\qty{2}{mol/m^4})\,x$ gần $x = 0$, với $D = \qty{5e-10}{m^2/s}$. Tìm thông lượng tại $x = 0$. Nồng độ tại đó có thay đổi không?
2. Nhiệt lan trong nồi nước tới độ rộng \qty{1}{cm} sau một khoảng thời gian. Cần bao lâu để lan tới \qty{3}{cm}?
3. Thép có $k = \qty{16}{W/(m.K)}$, $\rho = \qty{8000}{kg/m^3}$ và $c_p = \qty{500}{J/(kg.K)}$. Tìm hệ số khuếch tán nhiệt của thép, và so sánh với đồng.
:::
