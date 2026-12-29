---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/06-pde/summary.md
source_hash: "d9ee20ac"
translator: agent
reviewed_by: ""
---

- Khuếch tán suy ra từ hai sự kiện: một đại lượng được bảo toàn, $\partial u/\partial t = -\partial J/\partial x$, và nó chảy xuôi theo gradient, $J = -D\,\partial u/\partial x$ (định luật Fick). Kết hợp lại, chúng cho $\partial u/\partial t = D\,\partial^2 u/\partial x^2$, và trong không gian là $\partial u/\partial t = D\,\nabla^2 u$.
- Tốc độ thay đổi tại một điểm tỉ lệ với độ cong ở đó. Chỗ lồi hạ xuống, chỗ lõm đầy lên và phân bố thẳng giữ nguyên, nên phân bố chỉ có thể trơn hơn.
- Nhiệt tuân theo cùng phương trình với hệ số khuếch tán nhiệt $D = k/(\rho c_p)$: \qty{1.16e-4}{m^2/s} với đồng và \qty{1.43e-7}{m^2/s} với nước ở \qty{20}{°C}. Đường trong nước có \qty{5.2e-10}{m^2/s}, nhỏ hơn 275 lần so với nhiệt trong nước.
- Lan qua độ dài $L$ mất thời gian cỡ $L^2/D$. Tăng gấp đôi độ rộng mất thời gian gấp bốn. Định luật chính xác, với mọi trạng thái ban đầu, là $\sigma^2 = \sigma_0^2 + 2Dt$, nên đường trong nước đứng yên cần \qty{26.7}{h} để lan ra \qty{1}{cm}.
- Điểm nóng hình Gauss cao \qty{40}{K} và rộng \qty{2.0}{mm} trên thanh đồng vẫn là hàm Gauss. Độ rộng của nó là \qty{3.95}{mm}, \qty{7.10}{mm} và \qty{13.8}{mm} tại \qty{0.05}{s}, \qty{0.2}{s} và \qty{0.8}{s}, đỉnh giảm còn \qty{5.81}{K}, và diện tích giữ nguyên.
- Định luật Newton cho một đoạn dây cho phương trình sóng $\partial^2 u/\partial t^2 = c^2\,\partial^2 u/\partial x^2$ với $c = \sqrt{F_\mathrm{T}/\mu}$. Bây giờ độ cong quyết định gia tốc, không phải tốc độ thay đổi.
- Dây trên cùng của đàn guitar, bằng thép đường kính \qty{0.254}{mm}, lên dây ở \qty{329.63}{Hz} trên chiều dài \qty{0.648}{m}, có $c = \qty{427.20}{m/s}$ và lực căng \qty{72.592}{N}.
- Mọi nghiệm của phương trình sóng có dạng $f(x - ct) + g(x + ct)$, hai hình dạng chạy xa nhau với tốc độ $c$. Chỗ lồi được giữ yên rồi thả ra tách thành hai nửa cao bằng nửa, trên dây guitar cách nhau \qty{25.6}{cm} sau \qty{0.3}{ms}.
- Khuếch tán giữ nguyên tâm và lan ra theo $\sqrt{t}$, còn sóng giữ nguyên hình dạng và di chuyển với tốc độ không đổi. Sóng mang tín hiệu tới vào một thời điểm xác định, còn khuếch tán mang tới một chút ở mọi khoảng cách ngay lập tức.
- Âm trong ống tuân theo cùng phương trình sóng, với $c = \sqrt{\gamma p_0/\rho_0} = \qty{343.25}{m/s}$ trong không khí khô ở \qty{20}{°C}. Xung trong ống dài \qty{0.50}{m}, hở hai đầu, đổi dấu ở mỗi đầu và trở lại dấu ban đầu sau mỗi $2L/c = \qty{2.9133}{ms}$.
- Trạng thái dừng của phương trình khuếch tán hay phương trình sóng tuân theo phương trình Laplace $\nabla^2 u = 0$. Trong một chiều, phân bố là đường thẳng, và thông lượng như nhau ở mọi độ sâu. Bức tường gạch dày \qty{0.20}{m} giữa \qty{20}{°C} và \qty{5}{°C} có nhiệt độ \qty{12.5}{°C} ở giữa và mất \qty{54}{W/m^2}.
- Nguồn cho phương trình Poisson $\nabla^2 u = -f$, với $f = p/k$ cho nhiệt và $\rho/\varepsilon_0$ cho thế điện. Tấm dày \qty{0.60}{m} sinh ra \qty{500}{W/m^3}, với $k = \qty{1.4}{W/(m.K)}$ và hai mặt lạnh, có phân bố là parabol, ở giữa cao hơn hai mặt \qty{16.071}{K}.
- Tấm có biên ở \qty{20}{°C} và một dải đốt ở \qty{60}{°C} có $T = \qty{20}{°C} + \qty{40}{K}\,\varphi/\pi$, với $\varphi$ là góc nhìn dải đốt. Các đường đẳng nhiệt của nó là những cung tròn đi qua hai đầu dải đốt.
- Hàm điều hòa bằng trung bình của nó trên mọi đường tròn nằm trong miền của nó. Tại một điểm của tấm, cả hai đều bằng \qty{29.02}{°C}, trên đường tròn bán kính \qty{1}{cm}. Vậy hàm không có cực đại hay cực tiểu bên trong, và tấm ở trạng thái dừng nóng nhất và lạnh nhất trên biên.
- Phương trình khuếch tán cần một điều kiện ban đầu, phương trình sóng cần hai. Phương trình Laplace không cần điều kiện nào, chỉ cần dữ kiện trên biên.
- Ba loại điều kiện biên cho giá trị, thông lượng, hoặc dạng hỗn hợp $-k\,\partial T/\partial n = h(T - T_\mathrm{a})$. Trong dạng hỗn hợp, tiếp tuyến chạm nhiệt độ không khí ở khoảng cách $k/h$ ngoài mặt, \qty{9.0}{cm} với gạch trong không khí lặng.
- Năng lượng $\tfrac{1}{2}\int w^2\,\mathrm{d}x$ của hiệu hai nghiệm không bao giờ tăng, nên dữ kiện xác định duy nhất một đáp số. Hiệu bắt đầu dưới dạng khối vuông giữ lại \qty{9.7}{\%} năng lượng tại $Dt/L^2 = 0{,}1$. Khi chỉ có dữ kiện thông lượng, đáp số chỉ được xác định sai khác một hằng số, và các thông lượng phải cân bằng.
- Bài toán là đặt chỉnh khi đáp số tồn tại, duy nhất và phụ thuộc liên tục vào dữ kiện. Phương trình truyền nhiệt chạy ngược thời gian thì không: gợn sóng $10^{-4}$ ở $n = 10$ tăng $19334$ lần trong $Dt/L^2 = 0{,}01$.
- Lượng thả tại một điểm lan ra theo nhân nhiệt $G(x, t) = e^{-x^2/(4Dt)}/\sqrt{4\pi Dt}$, có diện tích $1$ và độ rộng $\sqrt{2Dt}$. Mọi phân bố đầu là tổng các nhân, nên mỗi điểm của phân bố về sau là một trung bình Gauss của phân bố đầu. Dải thuốc nhuộm rộng \qty{4}{mm} giữ \qty{76.141}{\%} ở tâm sau một giờ và \qty{11.046}{\%} sau ba ngày.
- Nhân dương ở mọi nơi ngay lập tức, nhưng đuôi của nó mỏng: ngoài $3\sigma$ chỉ có \qty{0.13499}{\%} diện tích. Khuếch tán với tới vài lần $\sqrt{2Dt}$, không có mặt sóng và không có tốc độ.
- Bề mặt dao động theo $A_0\cos\omega t$ dẫn sóng $T = \bar{T} + A_0\,e^{-z/d}\cos(\omega t - z/d)$ vào lòng đất, với độ sâu thấm nhiệt $d = \sqrt{2D/\omega}$. Cứ mỗi $d$, biên độ giảm $e$ lần và đỉnh đến muộn thêm một radian, \qty{58.131}{d} với sóng theo năm.
- Ở Lincoln 11 SW năm 2024, biên độ theo năm giảm từ \qty{11.594}{K} ở \qty{5}{cm} xuống \qty{8.963}{K} ở \qty{1}{m}. Đỉnh dời từ ngày 205,63 tới ngày 220,31. Biên độ cho $d = \qty{4.1778}{m}$ và độ trễ cho \qty{4.2653}{m}, khớp nhau tới \qty{2}{\%}. Ở \qty{3}{m} biên độ bằng nửa biên độ bề mặt và đến muộn sáu tuần, còn ở \qty{9.6709}{m} nó chỉ bằng một phần mười.
- Sai phân bậc hai $(u_{i+1} - 2u_i + u_{i-1})/h^2$ bằng $u''$ với sai số $h^2u''''/12$. Trên lưới vuông, phương trình Laplace làm mỗi giá trị bằng trung bình của bốn điểm lân cận, và các lượt quét Jacobi tìm ra nó. Với $n$ khoảng, sai số giảm $\cos(\pi/n)$ lần ở mỗi lượt. Một tấm có một cạnh ở \qty{60}{°C} và ba cạnh ở \qty{20}{°C} có tâm ở \qty{30}{°C}.
- Phương pháp hiện cho phương trình nhiệt chỉ ổn định khi $r = D\,\Delta t/h^2 \le 1/2$, do hình răng cưa với thừa số $1 - 4r$ quyết định. Một gai chạy 50 bước với $r = 0{,}45$ cho đỉnh \qty{2.3677}{K}, so với \qty{2.3788}{K} của hàm Gauss thật; với $r = 0{,}55$ nó đạt \qty{21351}{K}. Nước trên lưới \qty{1}{mm} cho phép \qty{3.4965}{s}. Phương trình sóng đòi hỏi $c\,\Delta t \le h$.
- Bài thực hành mô phỏng với màu thực phẩm trong gelatin cho $2D = \qty{2.860}{mm^2/h}$ từ bảy độ rộng. Vậy $D = \qty{3.972e-10}{m^2/s}$ với độ bất định \qty{0.063e-10}{m^2/s}, và $\chi^2 = 8{,}76$ cho 5 bậc tự do. Mép đọc bằng mắt không theo định luật căn bậc hai: nó lớn nhanh, rồi ngừng và co lại sau khoảng năm ngày.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A$ | tiết diện của ống, biên độ ở một độ sâu, độ hấp thụ | @sec:pde-diffusion |
| $u$ | nồng độ của thuốc nhuộm, hay độ dịch chuyển của dây | @sec:pde-diffusion |
| $J$ | thông lượng, lượng đi qua mỗi mét vuông trong mỗi giây | @sec:pde-diffusion |
| $D$ | hệ số khuếch tán của chất tan, hay hệ số khuếch tán nhiệt | @sec:pde-diffusion |
| $\nabla^2$ | toán tử Laplace, tổng các đạo hàm bậc hai theo không gian | @sec:pde-diffusion |
| $\rho$ | khối lượng riêng | @sec:pde-diffusion |
| $c_p$ | nhiệt dung riêng | @sec:pde-diffusion |
| $T$ | nhiệt độ | @sec:pde-diffusion |
| $q$ | mật độ dòng nhiệt $-k\,\partial T/\partial x$ của định luật Fourier | @sec:pde-diffusion |
| $k$ | độ dẫn nhiệt | @sec:pde-diffusion |
| $L$ | độ rộng ước lượng của phân bố, hay chiều dài của thanh hoặc ống | @sec:pde-diffusion |
| $\sigma$ | độ rộng của phân bố, đo qua bình phương khoảng cách trung bình tới tâm | @sec:pde-diffusion |
| $\mu$ | mật độ khối lượng dài của dây | @sec:pde-wave |
| $F_\mathrm{T}$ | lực căng của dây | @sec:pde-wave |
| $c$ | tốc độ truyền sóng | @sec:pde-wave |
| $u_0$ | dạng ban đầu của dây, hay phân bố lúc đầu | @sec:pde-wave |
| $u_1$ | vận tốc ban đầu của dây | @sec:pde-wave |
| $p$ | độ thay đổi nhỏ của áp suất, hay nhiệt tỏa ra trong mỗi mét khối mỗi giây | @sec:pde-wave |
| $f$ | nguồn của phương trình Poisson | @sec:pde-laplace |
| $\varphi$ | góc mà dải đốt chiếm khi nhìn từ một điểm | @sec:pde-laplace |
| $h$ | hệ số truyền nhiệt, hay khoảng cách giữa các điểm lưới | @sec:pde-conditions |
| $T_\mathrm{a}$ | nhiệt độ của không khí | @sec:pde-conditions |
| $G(x, t)$ | nhân nhiệt, phân bố của một lượng đơn vị thả tại một điểm | @sec:pde-spreading |
| $\bar{T}$ | nhiệt độ trung bình của đất | @sec:pde-spreading |
| $A_0$ | biên độ của nhiệt độ bề mặt | @sec:pde-spreading |
| $\omega$ | tần số góc của sóng nhiệt theo năm | @sec:pde-spreading |
| $d$ | độ sâu thấm nhiệt $\sqrt{2D/\omega}$ | @sec:pde-spreading |
| $\Delta t$ | bước thời gian trên lưới | @sec:pde-grids |
| $r$ | tỉ số $D\,\Delta t/h^2$ của phương pháp hiện | @sec:pde-grids |
| $g$ | thừa số $1 - 4r$ của hình răng cưa sau mỗi bước | @sec:pde-grids |
