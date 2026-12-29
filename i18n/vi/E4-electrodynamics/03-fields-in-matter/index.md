---
title: Trường trong vật chất
source: content/E4-electrodynamics/03-fields-in-matter/index.md
source_hash: "df08e736"
translator: agent
reviewed_by: ""
---

Lấy hai tờ giấy nhôm làm bếp, mỗi tờ hình vuông cạnh \qty{15}{cm}, và giữ chúng cách nhau \qty{2}{mm} bằng mấy mẩu ống hút. Trong không khí, chúng tạo thành một tụ điện \qty{100}{pF}, và một pin \qty{9}{V} đặt \qty{0.90}{nC} lên mỗi tờ. Hạ cặp giấy nhôm vào một lọ dầu ăn rồi nối lại pin. Ở cùng hiệu điện thế, hai tờ giờ giữ \qty{2.7}{nC}, gấp ba lần. Trong nước tinh khiết, chúng sẽ giữ \qty{70}{nC}, gần gấp tám mươi lần (@fig:fim-opening). Không có gì được thêm vào hai tờ giấy nhôm, và pin vẫn là pin cũ. Chất lỏng giữa hai tờ không mang điện tích tổng, vậy mà nó giúp hai tờ giữ được nhiều điện tích hơn. Các phân tử dầu và phân tử nước đã làm gì, và điện trường bên trong một chất khác điện trường bên ngoài nó như thế nào?

::: figure fig:fim-opening {fig=e4-03-opening width=1}
Ba tụ điện làm từ cùng hai tờ giấy nhôm, hình vuông cạnh \qty{15}{cm}, cách nhau \qty{2}{mm}, mỗi tụ ở \qty{9}{V}. (a) Hai tờ trong không khí, trong dầu ăn và trong nước tinh khiết, với điện tích trên tờ trên vẽ thành các dấu cộng, mỗi dấu ứng với \qty{0.3}{nC}; hàng của nước bị cắt bớt. (b) Điện tích trên thang logarit: \qty{0.90}{nC} trong không khí, \qty{2.7}{nC} trong dầu và \qty{70}{nC} trong nước, ứng với các thừa số 1, 3 và 78. Các điện tích được tính từ $\varepsilon_\mathrm{r}$ của mỗi môi trường, không phải số đo. Nước máy dẫn điện, nên giá trị của nước đòi hỏi nước tinh khiết và một máy đo hoạt động ở tần số cao.
:::

E1 đã cho câu trả lời đầu tiên. Điện trường làm dịch các điện tích trong mỗi phân tử, hoặc làm quay các phân tử vốn đã có mômen lưỡng cực, và chất bị phân cực. Chất bị phân cực mang một điện tích liên kết trên các mặt của nó, trái dấu với điện tích tự do trên tờ giấy nhôm sát bên, và điện tích này triệt tiêu phần lớn điện trường của hai tờ. Khi đó pin phải đặt thêm điện tích lên hai tờ để giữ nguyên hiệu điện thế. E1 đã tìm ra điều này cho một tấm lấp đầy tụ điện, khi sự phân cực là đều và điện tích liên kết nằm trên hai mặt phẳng (@sec:cap-dielectrics).

Chương này làm điều đó cho mọi hình dạng. Chương tìm điện tích liên kết của một vật có sự phân cực bất kì và trường của một quả cầu bị phân cực (@sec:fim-polarization). Chương viết định luật Gauss cho vectơ cảm ứng điện $\mathbf{D}$ ở dạng vi phân, tìm xem $\mathbf{D}$ và $\mathbf{E}$ thay đổi thế nào ở một mặt phân cách, và chỉ ra khi nào $\mathbf{D}$ không được xác định bởi điện tích tự do (@sec:fim-displacement). Sau đó chương giải bài toán một tấm, một quả cầu và một hốc trong điện trường đều, và tìm lực kéo một điện môi vào trong tụ điện (@sec:fim-linear). Chương nối độ điện thẩm của một chất khí, một chất lỏng và của nước với độ phân cực hoá của một phân tử (@sec:fim-microscopic). Phần thứ hai làm điều tương tự cho vật chất bị từ hoá, với $\mathbf{M}$, $\mathbf{H}$ và trường bên trong một nam châm.

E1 đã định nghĩa vectơ phân cực, điện tích liên kết trên mặt của một tấm, vectơ cảm ứng điện và hằng số điện môi, và đã đo $\varepsilon_0$ bằng một tụ điện giấy nhôm. Chương 1 của sách này đã giải bài toán quả cầu dẫn điện trong điện trường đều và tìm ra độ phân cực hoá $4\pi\varepsilon_0a^3$ (@sec:bnd-spheres). Chương 2 đã tìm thế của một lưỡng cực và trường trung bình bên trong một nguồn (@sec:mpl-dipole, @sec:mpl-magnetic). Chương này dùng tất cả những kết quả đó qua một mối nối. Math 3.0 có định lí divergence ở math3:N9.

## Mục tiêu

Sau chương này bạn có thể:

- tìm điện tích liên kết của một vật bị phân cực, và trường của một quả cầu bị phân cực đều;
- viết định luật Gauss cho $\mathbf{D}$, dùng các điều kiện của $\mathbf{D}$ và $\mathbf{E}$ ở một mặt phân cách, và tìm độ gãy khúc của đường sức ở đó;
- giải bài toán một tấm, một quả cầu và một hốc điện môi trong điện trường đều, và tìm năng lượng và lực tác dụng lên một điện môi trong tụ điện;
- nối độ điện thẩm với độ phân cực hoá của một phân tử qua trường định xứ, và giải thích vì sao nước không tuân theo quy tắc đơn giản;
- tìm các dòng điện liên kết của một vật bị từ hoá, dùng $\mathbf{H}$, và đọc một chu trình từ trễ;
- tìm trường bên trong một quả cầu và một elipxoit bị từ hoá, và điểm làm việc của một nam châm;
- đo độ điện thẩm của dầu ăn bằng một tụ điện làm từ giấy nhôm và ống hút.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên E1 và trên Chương 1 và Chương 2. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:fim-ready
1. Một tấm có $\kappa = 4$ lấp đầy khe của một tụ điện có hai bản mang $\pm\sigma$. Điện trường trong tấm, vectơ phân cực và điện tích liên kết trên mỗi mặt bằng bao nhiêu? (E1, @sec:cap-dielectrics)
2. Phát biểu định lí divergence, và dùng nó để biến định luật Gauss $\oint\varepsilon_0\mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q$ thành một định luật tại từng điểm. (E1, @sec:gau-divergence)
3. Thế của một lưỡng cực $\mathbf{p}$ đặt ở gốc toạ độ, tại điểm $\mathbf{r}$, bằng bao nhiêu? (@sec:mpl-dipole)
4. Một quả cầu dẫn điện bán kính $a$ nằm trong điện trường đều $E_0$. Mômen lưỡng cực của nó bằng bao nhiêu, và điện trường ở cực của nó bằng bao nhiêu? (@sec:bnd-spheres)
5. Một phân tử có mômen $p$ nằm trong điện trường $E$ ở nhiệt độ $T$, với $pE \ll k_\mathrm{B}T$. Mômen trung bình của nó dọc theo điện trường bằng bao nhiêu? (@sec:mpl-dipole)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:fim-predict. Một quả cầu thuỷ tinh có $\varepsilon_\mathrm{r} = 6$ nằm trong điện trường đều $E_0$, xa mọi vật khác. Thuỷ tinh làm điện trường trong tụ điện chỉ còn một phần sáu. Điện trường ở tâm quả cầu bằng bao nhiêu: bằng không, $E_0/6$, $3E_0/8$, hay $E_0$? @sec:fim-linear trả lời câu hỏi này.

::: figure fig:fim-predict {fig=e4-03-predict width=0.8}
(a) Một tấm thuỷ tinh có $\varepsilon_\mathrm{r} = 6$ lấp đầy khe của một tụ điện, và điện trường trong tấm bằng $E_0/6$. (b) Một quả cầu làm bằng cùng loại thuỷ tinh đó nằm trong điện trường đều $E_0$, với một dấu hỏi ở tâm.
:::
