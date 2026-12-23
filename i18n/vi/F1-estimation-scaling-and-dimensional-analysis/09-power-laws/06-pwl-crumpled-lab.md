---
title: "Thực hành: các quả bóng giấy vo tròn"
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/06-pwl-crumpled-lab.md
source_hash: "541f833d"
translator: agent:f1
reviewed_by: ""
---

@sec:pwl-fractals đã cho một số chiều fractal giữa 2 và 3 với giấy vo tròn. Bạn có thể đo nó bằng giấy, kéo, một cân nhà bếp và một cây thước. Bài thực hành này cũng là một phép thử đầy đủ cho các phương pháp của chương. Nó kiểm tra một phép khớp trên các trục logarit, độ bất định và các điều kiện của phép khớp.

::: lab lab:pwl-crumpled-paper (Các quả bóng giấy vo tròn) {kind=home kit=kitchen}
*Mục tiêu.* Vo các mảnh giấy có năm kích thước thành những quả bóng, và đo đường kính của chúng. Tìm số mũ của @eq:pwl-mass-diameter từ một phép khớp trên các trục logarit, kèm độ bất định của nó, và so sánh nó với 2,5.

*Dụng cụ.* Mười tờ giấy in cùng một loại, khổ A4 \qty{80}{g/m^2} hoặc tương tự. Một cái kéo. Một cân nhà bếp. Một thước cặp, hoặc hai cái ê ke và một cây thước. Một cây bút chì.

*Các bước.*

1. Đặt cả 10 tờ lên cân cùng lúc, và chia số đọc cho 10. Đó là khối lượng của một tờ. Một cái cân đọc tới 1 g cho giá trị này chính xác tới khoảng 0,05 g, tức 1 %.
2. Lấy sáu tờ giấy. Cắt ba tờ trong số đó như ở @fig:pwl-lab-setup, thành các mảnh 1/2, 1/4, 1/8, 1/16 và 1/16 tờ. Giữ nguyên ba tờ còn lại. Bây giờ bạn có ba mảnh cho mỗi kích thước trong năm kích thước, và ba mảnh 1/16 để dự phòng.
3. Vo mỗi mảnh thành một quả bóng giữa hai bàn tay. Ép mỗi quả bóng theo cùng một cách, chặt hết sức có thể, trong khoảng mười giây.
4. Để tất cả các quả bóng trong cùng một khoảng thời gian, chẳng hạn một giờ. Một quả bóng vo tròn từ từ nở ra một chút.
5. Đo đường kính của mỗi quả bóng theo ba hướng, và lấy trung bình. Với ê ke, đặt quả bóng giữa hai cái ê ke trên cây thước và đọc khoảng cách giữa chúng.
6. Tìm khối lượng của mỗi mảnh từ phần của nó trong một tờ. Vẽ $\log_{10} d$ theo $\log_{10} m$, và khớp một đường thẳng bằng bình phương tối thiểu.

::: safety
Cắt theo hướng ra xa các ngón tay. Để kéo khép lại khi bạn không dùng nó.
:::
:::

::: figure fig:pwl-lab-setup {fig=f1-09-lab-setup width=0.8}
Cách bố trí của @lab:pwl-crumpled-paper. Một tờ giấy được cắt thành các mảnh, và mỗi mảnh được vo thành một quả bóng. Đường kính của quả bóng được đọc giữa hai má của một thước cặp. Không theo tỉ lệ.
:::

## Khớp theo chiều nào

@eq:pwl-mass-diameter cho khối lượng từ đường kính. Trong bài thực hành, các khối lượng đến từ phần của một tờ giấy và được biết chính xác tới khoảng 1 %. Các quả bóng cùng khối lượng có đường kính tản mát vài phần trăm, vì không quả nào được vo giống hệt quả nào. Bình phương tối thiểu đòi độ tản mát nằm ở đại lượng trên trục thẳng đứng, như @sec:pwl-least-squares đã chỉ ra. Vậy hãy khớp
$$ \log_{10} d = k + s \log_{10} m , \qquad D_\text{f} = \frac{1}{s} , \qquad u(D_\text{f}) = \frac{u(s)}{s^{2}} . $$ {#eq:pwl-lab-fit}
Dạng cuối suy ra từ $\mathrm{d}D_\text{f}/\mathrm{d}s = -1/s^{2}$.

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong mục này là mô phỏng, không phải đo thật, nên hãy dùng số đọc của chính bạn. Chúng được tính từ @eq:pwl-mass-diameter với $D_\text{f} = 2.5$ và đường kính 60 mm cho một tờ nguyên. Các đường kính có độ tản mát ngẫu nhiên 5 %. Một tờ giấy có khối lượng 4,99 g.

| Mảnh | $m$ (g) | Đường kính của ba quả bóng (mm) |
| --- | --- | --- |
| 1/16 | 0,312 | 20,9; 19,5; 19,2 |
| 1/8 | 0,624 | 25,5; 23,8; 24,9 |
| 1/4 | 1,247 | 30,9; 35,9; 37,2 |
| 1/2 | 2,495 | 44,1; 46,1; 45,1 |
| 1 | 4,99 | 64,1; 61,9; 58,1 |

@fig:pwl-crumpled vẽ 15 quả bóng. Phép khớp của @eq:pwl-lab-fit cho $s = 0.412 \pm 0.015$, nên
$$ D_\text{f} = 2.43 \pm 0.09 . $$
Giá trị 2,5 của mô phỏng nằm trong khoảng một độ bất định. Với 15 quả bóng mô phỏng, phép khớp tìm được số mũ chính xác tới khoảng 4 %.

::: figure fig:pwl-crumpled {fig=f1-09-crumpled width=0.8}
Đường kính của các quả bóng giấy vo tròn theo khối lượng, trên các trục logarit, từ các số đọc mô phỏng của mục này. Đường màu nhấn là phép khớp của @eq:pwl-lab-fit.
:::

## Các quả bóng của bạn có thể cho gì

Các quả bóng thật có thể cho một giá trị khác, và sự khác biệt đó có nguyên nhân. Hai bàn tay không ép một mảnh nhỏ và một tờ nguyên theo cùng một cách. Giấy dày gấp nếp ít hơn giấy mỏng. Một quả bóng tiếp tục nở ra trong nhiều ngày, nên thời gian trước khi bạn đo cũng có ảnh hưởng. Hayase và các đồng nghiệp đã để các quả bóng của họ trong bảy ngày, và tìm được $D_\text{f} = 2.7 \pm 0.1$ với giấy can [@hayase2021].

Hãy kiểm tra cả các điều kiện của phép khớp. Vẽ các phần dư theo $\log_{10} m$, như ở @sec:pwl-least-squares. Một đường cong trong các phần dư cho thấy một số mũ duy nhất không khớp được cả năm kích thước. Một điểm đơn lẻ nằm xa đường thẳng thường là do đọc sai thước cặp. Hãy đo lại quả bóng đó trước khi bạn bỏ nó ra.

::: check chk:pwl-crumpled-lab
1. Một phép khớp cho $s = 0.38 \pm 0.02$. Tìm $D_\text{f}$ và độ bất định của nó.
2. Vì sao phép khớp nên đặt $\log_{10} d$, chứ không phải $\log_{10} m$, trên trục thẳng đứng?
3. Các quả bóng lớn nhất của bạn có đường kính 70 mm, các quả nhỏ nhất 22 mm. Tỉ số khối lượng của chúng là 16. Tìm $D_\text{f}$ từ hai kích thước này.
:::
