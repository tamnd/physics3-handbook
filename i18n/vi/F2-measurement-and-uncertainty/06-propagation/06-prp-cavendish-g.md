---
title: G từ khối lượng riêng của Trái Đất
source: content/F2-measurement-and-uncertainty/06-propagation/06-prp-cavendish-g.md
source_hash: "9a24ecce"
translator: agent
reviewed_by: ""
---

Cavendish bắt tay vào việc cân Trái Đất, không phải đo $G$ [@cavendish1798]. Cân xoắn của ông so sánh lực hút của hai quả cầu chì lên hai quả cầu nhỏ với lực hút của cả Trái Đất lên chúng. Kết quả thu được là khối lượng riêng trung bình của Trái Đất. Chương 3 đã tìm nó từ 23 giá trị của ông với sợi dây thứ hai, bằng 5,483 lần khối lượng riêng của nước, với $s(\bar{q}) = 0{,}040$ và 22 bậc tự do (@sec:rep-cavendish). Hằng số $G$ xuất hiện muộn hơn, như một đại lượng suy ra từ khối lượng riêng đó. Định luật lan truyền biến đại lượng này thành đại lượng kia, cùng với một độ bất định.

## Mô hình

Một Trái Đất đối xứng cầu có khối lượng $M$ và bán kính $R$ hút một vật ở bề mặt của nó với $g = GM/R^2$. Khối lượng của nó bằng thể tích nhân với khối lượng riêng trung bình, $M = \tfrac{4}{3}\pi R^3 \rho$. Vậy $g = \tfrac{4}{3}\pi G R \rho$, và
$$ G = \frac{3g}{4\pi R \rho} . $$ {#eq:prp-big-g}
Mô hình đúng nếu khối lượng riêng chỉ phụ thuộc vào độ sâu, không phụ thuộc vào hướng. Khi đó định lý vỏ cầu cho phép toàn bộ khối lượng tác dụng như thể đặt ở tâm. $g$ trong mô hình là lực hút của khối lượng đó, không tính sự tự quay. Một cái cân trên mặt đất đọc được ít hơn, vì Trái Đất tự quay. Sự tự quay lấy đi 0,034 m/s² ở xích đạo và không lấy gì ở hai cực.

## Các đầu vào

Các đầu vào độc lập, vì chúng đến từ các phép đo khác nhau:

- *Khối lượng riêng,* $\rho = \qty{5483.5}{kg/m^3}$ với $u(\rho) = \qty{39.7}{kg/m^3}$, từ giá trị trung bình của Chương 3 với khối lượng riêng của nước lấy bằng 1000 kg/m³. Nước ở nhiệt độ phòng có 999 kg/m³, chênh lệch 0,1 phần trăm, nhỏ so với độ bất định.
- *Lực hút ở bề mặt.* Không tính sự tự quay, $g$ đi từ khoảng 9,81 m/s² ở xích đạo đến 9,83 m/s² ở hai cực, vì Trái Đất dẹt. Một hình cầu chỉ có một $g$, nên lấy $g = \qty{9.82}{m/s^2}$ với khoảng này là một phân bố chữ nhật: $u(g) = \qty{0.01}{m/s^2}/\sqrt{3} = \qty{0.00577}{m/s^2}$.
- *Bán kính.* Nó đi từ 6357 km ở hai cực đến 6378 km ở xích đạo. Lấy bán kính trung bình $R = \qty{6371}{km}$ với khoảng này là một phân bố chữ nhật: $u(R) = \qty{10.5}{km}/\sqrt{3} = \qty{6.06}{km}$.

## Phép lan truyền

@eq:prp-big-g là một tích của các lũy thừa, với số mũ 1 cho $g$ và $-1$ cho $R$ và $\rho$. Theo @eq:prp-power, các độ bất định tương đối cộng theo cầu phương:
$$ u_\mathrm{r}(G) = \sqrt{(0.7240\ \%)^2 + (0.0588\ \%)^2 + (0.0952\ \%)^2} = 0.7326\ \% . $$
Với các đầu vào chưa làm tròn, $G = \qty{6.7105e-11}{N m^2/kg^2}$ và $u_\mathrm{c}(G) = \qty{0.0492e-11}{N m^2/kg^2}$. Khối lượng riêng chiếm 97,7 phần trăm của $u_\mathrm{c}^2(G)$. Hình dạng của Trái Đất chiếm phần còn lại, và các giá trị tốt hơn của $g$ và $R$ hầu như không thay đổi gì.

CODATA 2022 cho $G = \qty{6.67430e-11}{N m^2/kg^2}$ với $u = \qty{0.00015e-11}{N m^2/kg^2}$ [@mohr2025]. Giá trị của Cavendish cao hơn nó 0,54 phần trăm. Chênh lệch bằng 0,74 lần độ bất định chuẩn tổng hợp của hai giá trị, nên hai giá trị phù hợp với nhau. @fig:prp-cavendish cho thấy thiết bị và phép so sánh.

::: figure fig:prp-cavendish {fig=f2-06-cavendish width=1}
$G$ từ khối lượng riêng của Trái Đất của Cavendish. (a) Sơ đồ cân xoắn nhìn từ trên xuống, không theo tỉ lệ. Một thanh có một quả cầu nhỏ ở mỗi đầu treo trên một sợi dây, và hai quả cầu chì lớn đặt gần các quả cầu nhỏ ở hai phía đối diện. (b) Các thành phần tương đối của $u_\mathrm{r}(G)$ dưới dạng các cột, theo phần trăm: khối lượng riêng, 0,724; bán kính, 0,095; lực hút ở bề mặt, 0,059. (c) $G$ với các thanh sai số bằng một độ bất định chuẩn: giá trị của Cavendish, 6,7105, và giá trị CODATA 2022, 6,67430, theo đơn vị $10^{-11}$ N m²/kg²; thanh của CODATA quá ngắn để nhìn thấy.
:::

Độ bất định của $G$ đã giảm khoảng 300 lần kể từ năm 1798, nhưng $G$ vẫn là hằng số cơ bản được biết kém nhất. Độ bất định chuẩn tương đối của nó trong CODATA 2022 là 22 phần triệu. Chương 12 kể lại việc các phép đo hiện đại không phù hợp với nhau nhiều hơn mức độ bất định mà chúng nêu ra.

::: check chk:prp-cavendish
1. Suy ra @eq:prp-big-g từ $g = GM/R^2$ và khối lượng riêng trung bình.
2. Nếu $u(\rho)$ giảm một nửa, $u_\mathrm{r}(G)$ sẽ là bao nhiêu?
3. Cả 29 giá trị của Cavendish cho khối lượng riêng 5,448. Tìm $G$ từ nó với cùng $g$ và $R$.
:::
