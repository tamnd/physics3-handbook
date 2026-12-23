---
title: Bài tập
source: content/F2-measurement-and-uncertainty/11-monte-carlo/exercises.md
source_hash: "9e7aa9e6"
translator: agent
reviewed_by: ""
---

## Số ngẫu nhiên và lần thử

::: exercise exr:mcp-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Biểu đồ tần suất của tổng hai điện trở có dạng gì, nếu mỗi điện trở có thể nằm ở bất kì đâu giữa 99 Ω và 101 Ω với khả năng như nhau? (b) Tòa tháp được chạy với $10^4$ lần thử rồi với $10^6$ lần thử. Kết quả nào trở nên chính xác hơn mười lần, và kết quả nào gần như giữ nguyên? (c) Cho một trường hợp trong chương này mà khoảng phủ mô phỏng ngắn hơn khoảng phủ của luật lan truyền, và một trường hợp mà nó dài hơn.
:::

::: exercise exr:mcp-inverse {level=2 kind=derivation}
Cho $U$ phân bố đều giữa 0 và 1, và cho $G$ là một hàm phân bố liên tục và tăng. (a) Chứng minh rằng $X = G^{-1}(U)$ có $P(X \le x) = G(x)$ với mọi $x$. (b) Thời gian tới tiếng tách tiếp theo của một máy đếm có phân bố mũ $G(x) = 1 - e^{-x/\tau}$ với $x \ge 0$. Tìm quy tắc cho $x$ theo $U$, và tìm lần rút với $\tau = \qty{2.0}{s}$ và $U = 0{,}731$. (c) Phân bố tam giác từ $-1$ đến $+1$ có $G(x) = (1 + x)^2/2$ với $x \le 0$ và $G(x) = 1 - (1 - x)^2/2$ với $x \ge 0$. Hãy tìm hàm ngược của nó, và tìm lần rút với $U = 0{,}731$. Quy tắc này dùng bao nhiêu số ngẫu nhiên đều, so với quy tắc của @eq:mcp-rect-tri?
:::

::: exercise exr:mcp-trials-needed {level=2 kind=derivation}
Tòa tháp ở 80 độ có $u(\tilde{y}) = \qty{6.03}{m}$, và kết quả cần được báo cáo với hai chữ số có nghĩa, nên $\delta = \qty{0.05}{m}$. (a) Cần bao nhiêu lần thử để hai lần độ tản $u/\sqrt{M}$ của giá trị trung bình nằm trong $\delta$? (b) Trong $M$ đầu ra, số đầu ra rơi dưới một giá trị $\eta$ tuân theo phân bố nhị thức, với giá trị trung bình $M\,G(\eta)$ và độ tản $\sqrt{M G (1 - G)}$. Một độ dịch nhỏ $\Delta\eta$ của giá trị đó làm số này thay đổi khoảng $M g(\eta)\,\Delta\eta$, với $g$ là mật độ. Chứng minh rằng đầu của một khoảng phủ 95 phần trăm tản cỡ $\sqrt{0{,}025 \times 0{,}975/M}\,/g(\eta)$, và rằng với một đầu ra chuẩn, giá trị này bằng $2{,}67\,u/\sqrt{M}$. (c) Cần bao nhiêu lần thử để hai lần độ tản đó nằm trong $\delta$? (d) Quy tắc $10^4/(1 - p)$ của JCGM 101 đòi bao nhiêu lần thử với $p = 0{,}95$ và với $p = 0{,}99$?
:::

::: exercise exr:mcp-lcg {level=2 kind=computation}
Một bộ sinh nhỏ theo quy tắc $x_{n+1} = (5x_n + 1) \bmod 256$. (a) Bắt đầu từ $x_0 = 0$, tìm $x_1$ đến $x_6$. (b) Chứng minh rằng mọi cặp thỏa mãn $x_{n+1} = 5x_n + 1 - 256k$ với một số nguyên $k$ từ 0 đến 4. Điều này có nghĩa gì với các điểm $(x_n, x_{n+1})$ của @fig:mcp-exr-lcg? (c) Với RANDU, $x_{n+1} = 65539\,x_n \bmod 2^{31}$, chứng minh rằng $65539^2 \bmod 2^{31} = 6 \times 65539 - 9$. Suy ra rằng $x_{n+2} - 6x_{n+1} + 9x_n$ là một bội nguyên của $2^{31}$. Điều đó có nghĩa gì với các bộ ba?
:::

::: figure fig:mcp-exr-lcg {fig=f2-11-exr-lcg width=1}
Các cặp số ngẫu nhiên liên tiếp, mỗi số được chia cho miền giá trị của nó để nằm giữa 0 và 1. (a) 256 cặp $(x_n, x_{n+1})$ của quy tắc $x_{n+1} = (5x_n + 1) \bmod 256$ từ $x_0 = 0$: các điểm nằm trên 5 đường thẳng song song đi lên dốc từ trái sang phải. (b) 256 cặp số liên tiếp từ MT19937 với hạt giống 1190: các điểm tản khắp hình vuông, không theo dạng nào.
:::

::: exercise exr:mcp-adaptive {level=2 kind=computation}
Năm lô đầu tiên, mỗi lô gồm $10^4$ lần thử mô phỏng của tòa tháp ở 80 độ, cho các giá trị trung bình 57,2356 m, 57,3094 m, 57,3632 m, 57,2226 m và 57,1703 m. (a) Tìm giá trị trung bình của chúng và $s_\mathrm{b}$ theo @eq:mcp-adaptive. (b) Với $\delta = \qty{0.05}{m}$, giá trị trung bình có qua phép kiểm tra $2s_\mathrm{b} \le \delta$ sau năm lô không? (c) Giá trị của $s_\mathrm{b}$ giảm cỡ $1/\sqrt{n_\mathrm{b}}$. Ước lượng số lô mà giá trị trung bình cần, và so sánh với @fig:mcp-settle. (d) Vì sao mỗi lô phải dùng các số ngẫu nhiên mới, chứ không bắt đầu lại từ cùng một hạt giống?
:::

## Dạng phân bố và khoảng phủ

::: exercise exr:mcp-sphere {level=2 kind=computation}
Một viên bi thép được đo bằng thước kẻ, cho $D = \qty{10.0}{mm}$, với $u(D) = \qty{1.0}{mm}$, phân bố chuẩn. Thể tích của nó là $V = \pi D^3/6$. (a) Tìm $V$, $u(V)$ và khoảng phủ 95 phần trăm theo luật lan truyền. (b) @fig:mcp-exr-sphere cho thấy $10^4$ thể tích mô phỏng, với giá trị trung bình 539,3 mm³, trung vị 523,0 mm³ và độ lệch chuẩn 161,2 mm³. Khoảng đối xứng chạy từ 271,3 mm³ đến 896,7 mm³, và khoảng ngắn nhất từ 252,2 mm³ đến 864,3 mm³. So sánh chúng với luật lan truyền. (c) Với một $D$ phân bố chuẩn có giá trị trung bình $\mu$ và độ lệch chuẩn $\sigma$, $\langle D^3 \rangle = \mu^3 + 3\mu\sigma^2$. Tìm thể tích kì vọng, và so sánh nó với giá trị trung bình mô phỏng. (d) Bạn sẽ báo cáo ước lượng nào, và với khoảng phủ nào?
:::

::: figure fig:mcp-exr-sphere {fig=f2-11-exr-sphere width=0.8}
Thể tích của viên bi thép của @exr:mcp-sphere từ $10^4$ đường kính mô phỏng, phân bố chuẩn quanh 10,0 mm với $u = \qty{1.0}{mm}$. Biểu đồ tần suất, vẽ dưới dạng mật độ từ 0 đến 1200 mm³, có một đuôi dài về bên phải. Mật độ chuẩn của luật lan truyền, với giá trị trung bình 523,6 mm³ và độ lệch chuẩn 157,1 mm³, được vẽ chồng lên dưới dạng một đường cong. Hai thanh bên dưới đánh dấu khoảng đối xứng và khoảng ngắn nhất 95 phần trăm của mô phỏng.
:::

::: exercise exr:mcp-square {level=2 kind=computation}
Độ lệch không $X$ của một dụng cụ được ước lượng bằng 0 với $u(X) = 1$, phân bố chuẩn, và mô hình là $Y = X^2$, như với một công suất tính từ một hiệu điện thế. (a) Luật lan truyền cho $y$ và $u(y)$ bằng bao nhiêu, và vì sao? (b) @fig:mcp-exr-square cho thấy $10^6$ giá trị mô phỏng của $Y$, với giá trị trung bình 0,998, độ lệch chuẩn 1,411 và trung vị 0,454. Khoảng đối xứng chạy từ 0,00098 đến 5,019, và khoảng ngắn nhất từ 0 đến 3,833. Vì sao khoảng ngắn nhất bắt đầu ở 0? (c) $Y$ là bình phương của một biến chuẩn tắc, nên nó có phân bố khi bình phương với một bậc tự do của Chương 10. Cho giá trị trung bình và độ lệch chuẩn của nó, và tìm các đầu của hai khoảng phủ 95 phần trăm của nó từ phân bố chuẩn. So sánh với mô phỏng.
:::

::: figure fig:mcp-exr-square {fig=f2-11-exr-square width=0.8}
Bình phương $Y = X^2$ của một $X$ phân bố chuẩn quanh 0 với $u = 1$, từ $10^6$ lần rút mô phỏng. Biểu đồ tần suất, vẽ dưới dạng mật độ từ 0 đến 8, cao nhất ở mép trái và giảm dốc. Luật lan truyền cho $y = 0$ với $u = 0$, vẽ thành một vạch duy nhất ở 0. Hai thanh dưới biểu đồ tần suất đánh dấu khoảng đối xứng 95 phần trăm, từ 0,00098 đến 5,019, và khoảng ngắn nhất, từ 0 đến 3,833.
:::

::: exercise exr:mcp-short-pendulum {level=2 kind=computation}
Một con lắc ngắn cho $L = \qty{0.250}{m}$ với $u(L) = \qty{0.002}{m}$ và một chu kì $T = \qty{1.00}{s}$ với $u(T) = \qty{0.05}{s}$, cả hai phân bố chuẩn. Mô hình là $g = 4\pi^2 L/T^2$. (a) Tìm $g$, $u(g)$ và khoảng phủ 95 phần trăm theo luật lan truyền. (b) @fig:mcp-exr-pendulum cho thấy $10^6$ giá trị mô phỏng, với giá trị trung bình 9,946 m/s², trung vị 9,870 m/s² và độ lệch chuẩn 1,011 m/s². Khoảng đối xứng chạy từ 8,184 m/s² đến 12,145 m/s², và khoảng ngắn nhất từ 8,042 m/s² đến 11,957 m/s². Tìm độ dịch của giá trị trung bình từ $\tfrac{1}{2}\,(\partial^2 g/\partial T^2)\,u^2(T)$, và so sánh nó với mô phỏng. (c) Tìm hiệu giữa các đầu của hai khoảng. So sánh chúng với dung sai số trị $\delta$ của $u(g)$ với một và với hai chữ số có nghĩa. (d) Bạn sẽ thay đổi phép đo thế nào để hai khoảng khớp nhau trong phạm vi $\delta$ với hai chữ số?
:::

::: figure fig:mcp-exr-pendulum {fig=f2-11-exr-pendulum width=0.8}
Giá trị $g$ của con lắc ngắn của @exr:mcp-short-pendulum từ $10^6$ cặp $L$ và $T$ mô phỏng. Biểu đồ tần suất, vẽ dưới dạng mật độ từ 6 m/s² đến 16 m/s², lệch về bên phải so với mật độ chuẩn của luật lan truyền. Mật độ đó có giá trị trung bình 9,870 m/s² và độ lệch chuẩn 0,990 m/s². Các thanh bên dưới đánh dấu hai khoảng phủ 95 phần trăm. Khoảng của luật lan truyền chạy từ 7,929 m/s² đến 11,810 m/s², và khoảng đối xứng của mô phỏng từ 8,184 m/s² đến 12,145 m/s².
:::

::: exercise exr:mcp-angle {level=2 kind=derivation}
Tòa tháp của chương này được ngắm từ $d = \qty{10.00}{m}$ với $u(d) = \qty{0.02}{m}$ và $u(\theta) = 1{,}0^\circ$. (a) Chứng minh rằng luật lan truyền cho độ bất định tương đối
$$ \frac{u(h)}{h} = \sqrt{\Bigl(\frac{u(d)}{d}\Bigr)^2 + \Bigl(\frac{u(\theta)}{\sin\theta \cos\theta}\Bigr)^2} , $$
với $u(\theta)$ tính bằng radian, và rằng nó nhỏ nhất ở 45 độ. Tìm giá trị của nó ở đó. (b) @fig:mcp-exr-angle vẽ luật lan truyền và $10^5$ lần thử mô phỏng ở mỗi góc từ 10 đến 85 độ. Mô phỏng cho 0,05468 ở 70 độ, 0,07070 ở 75 độ và 0,23666 ở 85 độ, so với 0,05434, 0,06984 và 0,20103 của luật lan truyền. Hai kết quả khớp nhau trong phạm vi 1 phần trăm cho đến góc nào? (c) 45 độ có còn là góc tốt nhất, như @eq:prp-best-angle đã tìm ra, không?
:::

::: figure fig:mcp-exr-angle {fig=f2-11-exr-angle width=0.8}
Độ bất định chuẩn tương đối $u(h)/h$ của chiều cao tòa tháp theo góc ngắm từ 10 đến 85 độ, trên thang logarit từ 0,02 đến 0,3. Luật lan truyền được vẽ thành một đường cong, và mô phỏng thành các điểm, mỗi điểm từ $10^5$ lần thử. Cả hai nhỏ nhất ở 45 độ, tại 0,035. Các điểm nằm trên đường cong cho đến khoảng 70 độ, và nằm cao hơn đường cong ở 80 và 85 độ.
:::

## Tương quan và phép xác nhận

::: exercise exr:mcp-correlated-sum {level=1 kind=computation}
Hai đầu vào $X_1$ và $X_2$ có các ước lượng 0, các độ bất định chuẩn 1 và hệ số tương quan $r = 0{,}8$, cả hai có phân bố chuẩn. (a) Dùng các giá trị rút chuẩn tắc $z_1 = 1{,}1813$ và $z_2 = 1{,}1093$ của @ex:mcp-draws trong @eq:mcp-pairs, và tìm một cặp $x_1$, $x_2$. (b) Tìm $u(X_1 - X_2)$ và $u(X_1 + X_2)$ theo luật lan truyền có hiệp phương sai. (c) Một mô phỏng rút hai đầu vào một cách độc lập sẽ cho gì với mỗi đại lượng, và nó sai theo chiều nào?
:::

::: exercise exr:mcp-jcgm-wide {level=2 kind=computation}
Tổng $Y = X_1 + X_2 + X_3 + X_4$ của @sec:mcp-validation có ba hình chữ nhật độ lệch chuẩn 1 và một hình chữ nhật độ lệch chuẩn 10, tất cả có tâm ở không. (a) Tìm $u(y)$ và khoảng 95 phần trăm của luật lan truyền. (b) Tìm nửa độ rộng của riêng hình chữ nhật rộng, và nửa độ rộng của 95 phần trăm ở giữa của nó. (c) Mô phỏng cho khoảng từ $-17{,}001$ đến $+17{,}032$. Giải thích vì sao nửa độ rộng của nó nằm giữa hai giá trị của phần (b). (d) Hệ số phủ $k = U_p/u(y)$ nào sẽ làm khoảng của luật lan truyền khớp với mô phỏng?
:::

::: exercise exr:mcp-intensity-small {level=2 kind=computation}
Chạy lại cường độ của @ex:mcp-intensity với các độ bất định nhỏ hơn của mức. Với $u(\Delta L) = 0{,}2$ dB, $10^5$ lần thử mô phỏng cho khoảng đối xứng từ 0,9132 đến 1,0940. Với $u(\Delta L) = 1{,}0$ dB, chúng cho từ 0,6351 đến 1,5669. (a) Tìm khoảng 95 phần trăm của luật lan truyền trong mỗi trường hợp. (b) Tìm $d_\mathrm{low}$ và $d_\mathrm{high}$. (c) Xác nhận luật lan truyền tới một và tới hai chữ số có nghĩa trong mỗi trường hợp. (d) Tìm các đầu chính xác từ $\ln Y$ có phân bố chuẩn, và kiểm tra rằng $10^5$ lần thử là đủ cho phép kiểm tra.
:::

::: exercise exr:mcp-lab-own {level=3 kind=data}
Lấy bảng tổng hợp con lắc của chính bạn từ bài thực hành của Chương 5, hoặc bảng tổng hợp mô phỏng của @sec:mcp-milestone-lab. (a) Gán một phân bố cho mỗi đầu vào, và nói vì sao. (b) Chạy ít nhất $10^6$ lần thử trong một bảng tính hoặc bằng Python, và báo cáo $\tilde{y}$, $u(\tilde{y})$ và cả hai khoảng 95 phần trăm, cùng với $M$ và hạt giống. (c) Xác nhận luật lan truyền tới một và tới hai chữ số. (d) Thay đổi phán đoán mà bạn tin ít nhất, chẳng hạn phân bố của điểm cân bằng, và báo cáo điều gì thay đổi.
:::
