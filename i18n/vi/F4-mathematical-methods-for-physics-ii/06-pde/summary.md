---
title: Tóm tắt
source: content/F4-mathematical-methods-for-physics-ii/06-pde/summary.md
source_hash: "90a6b354"
translator: agent
reviewed_by: ""
---

- Khuếch tán suy ra từ hai sự kiện: một đại lượng được bảo toàn, $\partial u/\partial t = -\partial J/\partial x$, và nó chảy xuôi theo gradient, $J = -D\,\partial u/\partial x$ (định luật Fick). Kết hợp lại, chúng cho $\partial u/\partial t = D\,\partial^2 u/\partial x^2$, và trong không gian là $\partial u/\partial t = D\,\nabla^2 u$.
- Tốc độ thay đổi tại một điểm tỉ lệ với độ cong ở đó. Chỗ nhô hạ xuống, chỗ trũng đầy lên và phân bố thẳng giữ nguyên, nên phân bố chỉ có thể trơn hơn.
- Nhiệt tuân theo cùng phương trình với hệ số khuếch tán nhiệt $D = k/(\rho c_p)$: \qty{1.16e-4}{m^2/s} với đồng và \qty{1.43e-7}{m^2/s} với nước ở \qty{20}{°C}. Đường trong nước có \qty{5.2e-10}{m^2/s}, nhỏ hơn 275 lần so với nhiệt trong nước.
- Lan qua độ dài $L$ mất thời gian cỡ $L^2/D$. Tăng gấp đôi độ rộng mất thời gian gấp bốn. Định luật chính xác, với mọi trạng thái ban đầu, là $\sigma^2 = \sigma_0^2 + 2Dt$, nên đường trong nước đứng yên cần \qty{26.7}{h} để lan ra \qty{1}{cm}.
- Điểm nóng hình Gauss cao \qty{40}{K} và rộng \qty{2.0}{mm} trên thanh đồng vẫn là hàm Gauss. Độ rộng của nó là \qty{3.95}{mm}, \qty{7.10}{mm} và \qty{13.8}{mm} tại \qty{0.05}{s}, \qty{0.2}{s} và \qty{0.8}{s}, đỉnh giảm còn \qty{5.81}{K}, và diện tích giữ nguyên.
- Định luật Newton cho một đoạn dây cho phương trình sóng $\partial^2 u/\partial t^2 = c^2\,\partial^2 u/\partial x^2$ với $c = \sqrt{F_\mathrm{T}/\mu}$. Bây giờ độ cong quyết định gia tốc, không phải tốc độ thay đổi.
- Dây cao nhất của đàn guitar, bằng thép đường kính \qty{0.254}{mm}, lên dây ở \qty{329.63}{Hz} trên chiều dài \qty{0.648}{m}, có $c = \qty{427.20}{m/s}$ và lực căng \qty{72.592}{N}.
- Mọi nghiệm của phương trình sóng có dạng $f(x - ct) + g(x + ct)$, hai hình dạng chạy xa nhau với tốc độ $c$. Chỗ nhô được giữ yên rồi thả ra tách thành hai nửa cao bằng nửa, trên dây guitar cách nhau \qty{25.6}{cm} sau \qty{0.3}{ms}.
- Khuếch tán giữ nguyên tâm và lan ra theo $\sqrt{t}$, còn sóng giữ nguyên hình dạng và di chuyển với tốc độ không đổi. Sóng mang tín hiệu tới vào một thời điểm xác định, còn khuếch tán mang tới một chút ở mọi khoảng cách ngay lập tức.
- Âm trong ống tuân theo cùng phương trình sóng, với $c = \sqrt{\gamma p_0/\rho_0} = \qty{343.25}{m/s}$ trong không khí khô ở \qty{20}{°C}. Xung trong ống dài \qty{0.50}{m}, hở hai đầu, đổi dấu ở mỗi đầu và trở lại chiều cũ sau mỗi $2L/c = \qty{2.9134}{ms}$.
- Trạng thái dừng của phương trình khuếch tán hay phương trình sóng tuân theo phương trình Laplace $\nabla^2 u = 0$. Trong một chiều, phân bố là đường thẳng, và thông lượng như nhau ở mọi độ sâu. Bức tường gạch dày \qty{0.20}{m} giữa \qty{20}{°C} và \qty{5}{°C} có nhiệt độ \qty{12.5}{°C} ở giữa và mất \qty{54}{W/m^2}.
- Nguồn cho phương trình Poisson $\nabla^2 u = -f$, với $f = p/k$ cho nhiệt và $\rho/\varepsilon_0$ cho thế điện. Tấm dày \qty{0.60}{m} sinh ra \qty{500}{W/m^3}, với $k = \qty{1.4}{W/(m.K)}$ và hai mặt lạnh, có phân bố là parabol, ở giữa cao hơn hai mặt \qty{16.071}{K}.
- Tấm có biên ở \qty{20}{°C} và một dải nung ở \qty{60}{°C} có $T = \qty{20}{°C} + \qty{40}{K}\,\varphi/\pi$, với $\varphi$ là góc nhìn dải nung. Các đường đẳng nhiệt của nó là những cung tròn đi qua hai đầu dải nung.
- Hàm điều hòa bằng trung bình của nó trên mọi đường tròn nằm trong miền của nó. Tại một điểm của tấm, cả hai đều bằng \qty{29.02}{°C}, trên đường tròn bán kính \qty{1}{cm}. Vậy hàm không có cực đại hay cực tiểu bên trong, và tấm ở trạng thái dừng nóng nhất và lạnh nhất trên biên.
- Phương trình khuếch tán cần một điều kiện ban đầu, phương trình sóng cần hai. Phương trình Laplace không cần điều kiện nào, chỉ cần dữ kiện trên biên.
- Ba loại điều kiện biên cho giá trị, thông lượng, hoặc dạng hỗn hợp $-k\,\partial T/\partial n = h(T - T_\mathrm{a})$. Trong dạng hỗn hợp, tiếp tuyến chạm nhiệt độ không khí ở khoảng cách $k/h$ ngoài mặt, \qty{9.0}{cm} với gạch trong không khí lặng.
- Năng lượng $\tfrac{1}{2}\int w^2\,\mathrm{d}x$ của hiệu hai nghiệm không bao giờ tăng, nên dữ kiện xác định duy nhất một đáp số. Hiệu bắt đầu dưới dạng khối vuông giữ lại \qty{9.7}{\%} năng lượng tại $Dt/L^2 = 0{,}1$. Khi chỉ có dữ kiện thông lượng, đáp số chỉ được xác định sai khác một hằng số, và các thông lượng phải cân bằng.
- Bài toán là đặt chỉnh khi đáp số tồn tại, duy nhất và phụ thuộc liên tục vào dữ kiện. Phương trình truyền nhiệt chạy ngược thời gian thì không: gợn sóng $10^{-4}$ ở $n = 10$ tăng $19334$ lần trong $Dt/L^2 = 0{,}01$.
