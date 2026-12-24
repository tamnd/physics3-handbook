---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/08-lgd-misconceptions.md
source_hash: "4d94ece9"
translator: agent
reviewed_by: ""
---

Từ trường Trái Đất là từ trường đầu tiên mà phần lớn mọi người gặp, và thanh nam châm là hình ảnh họ giữ về nó. Từ hình ảnh ấy nảy ra vài thói quen, và vài thói quen khác đến từ những công thức chép qua lại giữa các sách. Dưới đây là sáu ý sai phổ biến. Mỗi ý đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:lgd-compass-pole (La bàn chỉ về Bắc Cực)
Kim la bàn quay theo thành phần nằm ngang $H$ của từ trường tại chỗ nó đứng. Hướng đó do mọi bậc của @eq:lgd-igrf quyết định, không do một cực nào. Tại Hà Nội, mô hình cho độ lệch từ bằng \qty{-1.73}{°}, nên kim chỉ hơi lệch về phía tây so với hướng bắc thật (@sec:lgd-compass-lab). Cực địa từ của lưỡng cực khớp nhất nằm ở \qty{80.79}{°} vĩ bắc, còn cực từ, nơi kim dựng đứng, nằm gần \qty{85.7}{°} vĩ bắc, cách đó \qty{13}{°} (@sec:lgd-earth). Kim không chỉ vào cực nào trong hai cực ấy. Cực hút đầu bắc của kim, xét như một nam châm, lại là cực nam.
:::

::: misconception mis:lgd-dipole-earth (Từ trường Trái Đất là từ trường của một thanh nam châm)
Lưỡng cực mang \qty{92.9}{\%} bình phương trung bình của từ trường ở mặt đất, nhưng phần còn lại không nhỏ tại một chỗ cụ thể (@sec:lgd-earth). Trên cả mặt cầu, lưỡng cực lệch khỏi toàn bộ mô hình \qty{8.4}{\mu T} theo căn bình phương trung bình. Tại Hà Nội nó cho \qty{31.5}{\mu T}, trong khi mô hình cho \qty{45.8}{\mu T}. Điện thoại đo tới một micrôtesla thấy ngay sự khác biệt (@sec:lgd-compass-lab).
:::

::: misconception mis:lgd-series-everywhere (Chuỗi đa cực đúng tại mọi điểm)
Chuỗi theo lũy thừa của $1/r$ chỉ hội tụ bên ngoài mặt cầu đi qua nguồn xa nhất. Với một điện tích trên trục tại $z = d$, chuỗi phân kì khi $r < d$, dù thế ở đó hữu hạn (@sec:lgd-multipoles). Bên trong, các lũy thừa $r^\ell$ thay chỗ. Vì vậy 195 hệ số của IGRF mô tả từ trường của lõi phía trên mặt đất. Đem xuống dưới mặt trên của lõi, chuỗi không còn nghĩa gì nữa.
:::

::: misconception mis:lgd-high-small (Số hạng bậc cao hơn luôn nhỏ hơn)
Khoảng cách xếp hạng các số hạng, không phải bậc. Ở mặt đất, công suất của bậc 13 nhỏ hơn của lưỡng cực chừng 14 triệu lần. Tại mặt trên của lõi, các bậc từ 2 tới 13 chênh nhau không quá 4 lần (@sec:lgd-earth). Một đám điện tích cho thấy cùng điều đó ở gần hơn. Với một điện tích trên trục tại $z = d$, mọi số hạng của chuỗi theo $1/r$ đều lớn như nhau tại $r = d$. Gần hơn nữa, các số hạng cao của chuỗi lại lớn nhất (@sec:lgd-multipoles).
:::

::: misconception mis:lgd-one-normalization (Hàm điều hòa cầu là cùng một hàm trong mọi sách)
Các hình thì như nhau, nhưng mỗi ngành chia thang theo cách riêng (@sec:lgd-harmonics). Địa từ học dùng các hàm Schmidt, với $S_1^0 = \cos\theta$. Cơ học lượng tử dùng $Y_1^0 = 0{,}489\cos\theta$, lại thêm dấu $(-1)^m$. Lấy một hệ số từ bảng này đưa vào công thức của bên kia sẽ sai đúng một thừa số như vậy. Trước khi dùng một bảng, hãy xem nó dùng những hàm nào.
:::

::: misconception mis:lgd-fixed-plane (Quỹ đạo vệ tinh giữ mặt phẳng cố định trong không gian)
Quanh một quả cầu hoàn hảo thì đúng vậy. Chỗ phình của Trái Đất kéo quỹ đạo nghiêng về phía xích đạo, và mặt phẳng quỹ đạo tuế sai quanh trục quay (@sec:lgd-earth). Trạm vũ trụ, với góc nghiêng \qty{51.64}{°}, có mặt phẳng quỹ đạo quay về phía tây chừng \qty{5}{°} mỗi ngày. Chỉ quỹ đạo cực mới giữ được mặt phẳng. Vệ tinh khí tượng tận dụng sự quay này: ở góc nghiêng \qty{98.60}{°} và độ cao \qty{800}{km}, mặt phẳng quỹ đạo theo Mặt Trời suốt năm.
:::
