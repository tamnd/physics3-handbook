---
title: "Thực hành: màu trong gelatin"
source: content/F4-mathematical-methods-for-physics-ii/06-pde/07-pde-dye-lab.md
source_hash: "0f5a94fb"
translator: agent
reviewed_by: ""
---

Giọt màu ở phần mở đầu cho thấy định luật căn bậc hai qua một bức hình. Bài thực hành này đo nó. Gel ngăn chất lỏng chảy, nên thuốc nhuộm chỉ di chuyển nhờ khuếch tán. Đám màu giữ dạng Gauss, với $\sigma^2 = \sigma_0^2 + 2Dt$ theo mỗi chiều (@eq:pde-width). Một chiếc điện thoại chụp đám màu trước một nguồn sáng trắng trong ba ngày. Kênh đỏ của mỗi bức ảnh cho lượng thuốc nhuộm dọc một đường qua tâm. Phép khớp cho độ rộng, và một đường thẳng qua $\sigma^2$ theo $t$ cho $D$.

## Bài thực hành

::: lab lab:pde-dye-spread (Hệ số khuếch tán của màu thực phẩm trong gelatin) {kind=home kit=phone}
*Mục tiêu.* Chụp một giọt màu thực phẩm xanh lam trong gelatin đã đông suốt ba ngày. Tìm độ rộng $\sigma$ ở bảy thời điểm từ độ hấp thụ của mỗi bức ảnh. Khớp một đường thẳng với $\sigma^2$ theo $t$ để có hệ số khuếch tán $D$ và độ bất định của nó. Rồi so $D$ với độ rộng mà mắt đọc được ở mép đám màu.

*Dụng cụ.* Một điện thoại có camera, và một giá giữ nó ở một chỗ cố định. Một cốc cao hoặc lọ có thành phẳng hoặc thẳng. Gelatin không mùi, đủ cho cốc với độ đặc gấp đôi mức ghi trên gói. Màu thực phẩm xanh lam và một ống nhỏ giọt bằng nhựa hoặc một ống hút. Một thước kẻ chia milimét, và băng dính. Một nguồn sáng trắng sau cốc, như máy tính bảng hiện một trang trắng hoặc một tờ giấy đặt trước cửa sổ. Một máy tính có bảng tính hoặc một chương trình ngắn đọc giá trị màu của ảnh. Màng bọc thực phẩm.

*Lắp đặt.* Pha gelatin và để nguội tới khi nó bắt đầu sánh lại. Đổ vào nửa cốc và để đông trong tủ lạnh. Nhỏ một giọt màu nhỏ vào giữa bề mặt đã đông. Rót nhẹ phần gelatin nguội còn lại lên trên, và để đông lần nữa. Dán thước thẳng đứng lên cốc bên cạnh giọt màu (@fig:pde-lab-setup). Bọc cốc bằng màng bọc để gel không khô, và giữ ở nhiệt độ phòng, tránh nắng.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi ra dự đoán của bạn. Độ rộng $\sigma$ của đám màu khoảng \qty{2}{mm} sau một giờ. Sau một ngày, và sau ba ngày, nó sẽ là bao nhiêu?
2. Đặt điện thoại lên giá ngang tầm giọt màu, cách cốc khoảng \qty{30}{cm}, với nguồn sáng trắng phía sau. Tắt chế độ phơi sáng tự động, hoặc khoá nó lại, để mọi bức ảnh được chụp như nhau.
3. Chụp một ảnh vào lúc 1, 3, 6, 12, 24, 48 và 72 giờ sau lần rót thứ hai. Chụp thêm một ảnh phần cốc bên cạnh giọt màu, nơi không có thuốc nhuộm, làm nền.
4. Trong mỗi ảnh, đọc giá trị đỏ $R(z)$ dọc đường thẳng đứng qua tâm đám màu. Đọc nền $R_0$ ở cùng độ cao bên cạnh. Đo dọc phương thẳng đứng, vì thành cốc tròn phóng to theo chiều ngang nhưng không phóng to dọc trục của nó. Dùng thước để đổi pixel ra milimét.
5. Tính độ hấp thụ $A(z) = -\ln\bigl(R(z)/R_0\bigr)$. Thuốc nhuộm xanh lam hấp thụ ánh sáng đỏ, và theo định luật Beer và Lambert, $A$ tỉ lệ với lượng thuốc nhuộm trên đường nhìn. Với đám màu dạng Gauss, nó là một hàm Gauss có cùng $\sigma$.
6. Với mỗi ảnh, khớp đường thẳng $\ln A = \ln A_\mathrm{p} - z^2/(2\sigma^2)$ theo $z^2$ cho các điểm có $0{,}05 < A < 1$. Tìm $\sigma$ từ hệ số góc. Các điểm đậm hơn làm camera bão hoà, còn các điểm nhạt hơn chìm trong nhiễu.
7. Khớp đường $\sigma^2 = \sigma_0^2 + 2Dt$ bằng bình phương tối thiểu có trọng số, như trong F2. Tìm $D$ và độ bất định chuẩn của nó.
8. Trong mỗi ảnh, đánh dấu thêm mép đám màu bằng mắt, và ghi lại bán kính $r_\mathrm{e}$ của nó.

::: safety
Gelatin nóng có thể gây bỏng. Để nguội trước khi rót, và cầm nồi bằng khăn. Dùng ống nhỏ giọt bằng nhựa hoặc ống hút, không dùng kim. Màu thực phẩm làm bẩn quần áo và gỗ, nên hãy làm trên một cái khay. Gel đã để ở nhiệt độ phòng nhiều ngày: không được ăn. Giữ cốc tránh nắng và xa máy sưởi. Nhiệt độ đổi vài độ là $D$ đổi theo, và hơi ấm có thể làm gel chảy.
:::
:::

::: figure fig:pde-lab-setup {fig=f4-06-lab-setup width=1}
Bố trí của bài thực hành, nhìn từ bên cạnh. Một cốc gelatin, đông thành hai lớp với giọt màu ở giữa, đặt trước một nguồn sáng trắng. Một thước được dán thẳng đứng bên cạnh giọt màu, và điện thoại trên giá nhìn vào cốc từ khoảng cách \qty{30}{cm}. Độ hấp thụ được đọc dọc đường thẳng đứng qua tâm đám màu, nơi thành cốc không phóng to.
:::

## Kết quả

Các số đọc trong phần này là số đọc mô phỏng: máy tính tạo ra chúng để cho thấy một bài thực hành kiểu này cho kết quả gì. Nó dùng thuốc nhuộm của phần mở đầu, với $\sigma_0 = \qty{1.0}{mm}$ và $D = \qty{4.0e-10}{m^2/s}$, và độ hấp thụ ở đỉnh là $0{,}60$ sau một ngày. Nó thêm \qty{3}{\%} nhiễu và cộng thêm $0{,}008$ vào mỗi độ hấp thụ. Mỗi ảnh còn có sai số \qty{1.5}{\%} về tỉ lệ, như khi điện thoại được đặt lại lên giá. @fig:pde-lab-photos cho thấy các phân bố ở ba thời điểm, và đường thẳng của $\ln A$ theo $z^2$ lúc một ngày.

| $t$ (h) | 1 | 3 | 6 | 12 | 24 | 48 | 72 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\sigma$ (mm) | 2,018 | 3,040 | 4,271 | 6,154 | 8,190 | 11,771 | 14,535 |
| $u(\sigma)$ (mm) | 0,035 | 0,052 | 0,069 | 0,096 | 0,127 | 0,191 | 0,256 |
| $r_\mathrm{e}$ (mm) | 6,4 | 8,8 | 11,4 | 15,3 | 18,4 | 22,7 | 24,8 |

Mỗi độ bất định $u(\sigma)$ gộp độ tản mát của phép khớp trong một ảnh với sai số tỉ lệ của ảnh đó. Phép khớp có trọng số của $\sigma^2$ theo $t$ cho hệ số góc $2D = \qty{2.860}{mm^2/h}$ với độ bất định chuẩn \qty{0.046}{mm^2/h}, và tung độ gốc $\sigma_0^2 = \qty{1.14}{mm^2}$ với \qty{0.15}{mm^2} (@fig:pde-lab-fit). Tổng bình phương các phần dư có trọng số là $\chi^2 = 8{,}76$ cho 5 bậc tự do. Vậy

$$ D = \frac{\qty{2.860e-6}{m^2}}{2\times\qty{3600}{s}} = \qty{3.972e-10}{m^2/s} , \quad u(D) = \qty{0.063e-10}{m^2/s} . $$

::: figure fig:pde-lab-photos {fig=f4-06-lab-photos width=1}
Các ảnh mô phỏng được đọc dọc đường thẳng đứng qua tâm. (a) Độ hấp thụ $A$ theo độ cao $z$ lúc \qty{12}{h}, \qty{24}{h} (màu nhấn) và \qty{72}{h}, với các hàm Gauss khớp được. Đỉnh giảm theo $1/\sigma^2$, vì thuốc nhuộm lan theo ba chiều. (b) $\ln A$ theo $z^2$ lúc \qty{24}{h}, cho các điểm có $0{,}05 < A < 1$. Chúng nằm trên một đường thẳng có hệ số góc $-1/(2\sigma^2)$, cho $\sigma = \qty{8.19}{mm}$.
:::

::: figure fig:pde-lab-fit {fig=f4-06-lab-fit width=1}
Hệ số khuếch tán từ các độ rộng. (a) $\sigma^2$ theo $t$ cho bảy ảnh, với các thanh sai số $\pm 2\sigma\,u(\sigma)$ và đường có trọng số $\sigma_0^2 + 2Dt$, $D = \qty{3.97e-10}{m^2/s}$ (màu nhấn). (b) Bình phương bán kính mép đọc bằng mắt, $r_\mathrm{e}^2$, theo $t$. Nó tăng nhanh lúc đầu rồi uốn cong xuống, nên không phải đường thẳng. Đường cong là $2\sigma^2\ln(A_\mathrm{p}/A_*)$ với độ hấp thụ nhạt nhất còn thấy được $A_* = 0{,}047$.
:::

## Bài thực hành cho thấy gì

Các độ rộng theo định luật căn bậc hai. Bảy điểm nằm trên một đường thẳng theo $\sigma^2$, và $\chi^2 = 8{,}76$ cho 5 bậc tự do là một phép khớp tốt vừa phải. $D$ khớp được cách giá trị dùng để tạo số liệu $0{,}44$ độ bất định chuẩn. Tung độ gốc cho độ rộng ban đầu $\sigma_0 = \qty{1.07}{mm}$, cỡ một giọt nhỏ.

Mép đọc bằng mắt lại cho kết quả khác hẳn. Mắt thấy thuốc nhuộm ở nơi độ hấp thụ vượt một mức nhạt cố định $A_*$, nên mép nằm ở chỗ $A_\mathrm{p}\,e^{-r^2/(2\sigma^2)} = A_*$:

$$ r_\mathrm{e}^2 = 2\sigma^2\ln\frac{A_\mathrm{p}}{A_*} . $$

Đỉnh $A_\mathrm{p}$ giảm theo $1/\sigma^2$, nên lôgarit co lại khi đám màu lớn lên. Đường thẳng qua ba mép đầu cho $D = \qty{2.5e-9}{m^2/s}$, còn đường qua ba mép cuối cho $\qty{8.0e-10}{m^2/s}$. Không giá trị nào đúng. Muộn hơn nữa, mép ngừng lớn lên, và sau khoảng năm ngày nó co lại, trong khi thuốc nhuộm vẫn tiếp tục lan. Mép nhìn thấy đo con mắt nhiều như đo thuốc nhuộm, còn phép khớp cả phân bố thì không.

::: check chk:pde-dye-lab
1. Vì sao đường của $\ln A$ theo $z^2$ là thẳng với một đám màu dạng Gauss?
2. Bức ảnh lúc \qty{48}{h} bị chụp nhầm lúc \qty{46}{h}, nhưng nhãn vẫn để 48. $\sigma^2$ của nó nằm dưới đường thẳng bao nhiêu?
3. Vì sao phải đọc ảnh dọc phương thẳng đứng, chứ không phải ngang qua cốc?
:::
