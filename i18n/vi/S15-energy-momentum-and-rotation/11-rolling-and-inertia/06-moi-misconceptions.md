---
title: Những quan niệm sai về chuyển động quay và chuyển động lăn
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/06-moi-misconceptions.md
source_hash: "e2b880a2"
translator: agent
reviewed_by: ""
---

Mỗi khung dưới đây nêu một ý sai về chuyển động quay và chuyển động lăn, và nói vì sao nó dễ được tin. Rồi khung chỉ tới mục giải quyết nó. Cuối mỗi khung là một phép thử nhanh bằng số.

::: misconception mis:moi-heavy-wins (Vật nặng hơn lăn xuống nhanh hơn)
"Vật nặng hơn lăn xuống mặt dốc nhanh hơn." Trọng lượng của nó kéo mạnh hơn, nên dường như nó tăng tốc nhiều hơn. Nhưng vật nặng hơn cũng có nhiều khối lượng hơn cần làm tăng tốc, và hai điều này triệt tiêu nhau. Theo @eq:moi-rolling-speed, chỉ $I/(m r^2)$ quyết định tốc độ (@sec:moi-rolling). Thử nhanh: một viên bi thép \qty{0.50}{kg} và một viên bi thuỷ tinh \qty{5}{g} lăn từ trạng thái nghỉ, mất độ cao \qty{0.20}{m}. Cả hai đều là quả cầu đặc với $I/(m r^2) = 0{,}4$, nên cả hai đều đạt \qty{1.67}{m/s}.
:::

::: misconception mis:moi-only-mass (Mômen quán tính chỉ phụ thuộc vào khối lượng)
"Hai vật cùng khối lượng thì khó quay như nhau." Khối lượng cho biết vật khó đẩy dọc theo một đường thẳng đến đâu. Trong một nghiên cứu, nhiều sinh viên không biết rằng $I$ phụ thuộc vào cách khối lượng phân bố quanh trục quay [@rimoldini2005]. Mỗi mẩu góp $m r^2$, nên khối lượng ở xa trục quay góp nhiều nhất (@sec:moi-shapes). Thử nhanh: một vòng và một đĩa đặc, mỗi vật có khối lượng \qty{2.0}{kg} và bán kính \qty{0.20}{m}. Vòng có $I = \qty{0.080}{kg m^2}$, còn đĩa chỉ có một nửa giá trị đó.
:::

::: misconception mis:moi-centre-only (Vật đang lăn chỉ có động năng của tâm)
"Quả cầu đang lăn có động năng $\frac{1}{2} m v^2$, không hơn." Công thức này đúng ở @sec:kpe-kinetic-energy, với các vật không quay. Vật đang lăn còn quay, và chuyển động quay thêm vào $K_\text{rot} = \frac{1}{2} I\omega^2$ (@sec:moi-rolling). Thử nhanh: một quả cầu đặc \qty{0.60}{kg} lăn với tốc độ \qty{2.0}{m/s}. Chuyển động của tâm cho \qty{1.2}{J}, và chuyển động quay thêm $0{,}4 \times \qty{1.2}{J} = \qty{0.48}{J}$, nên quả cầu có \qty{1.68}{J}.
:::

::: misconception mis:moi-bottom-fastest (Điểm ở đáy của bánh xe đang lăn chuyển động nhanh nhất)
"Đáy của bánh xe đang lăn chuyển động nhanh nhất." Đó là phần cọ xát với mặt đường. Trong một nghiên cứu, không sinh viên nào được phỏng vấn giải thích được tốc độ của điểm ở đỉnh và điểm ở đáy [@rimoldini2005]. Thật ra, điểm ở đáy đứng yên tức thời, còn đỉnh chuyển động với tốc độ $2v$, như @fig:moi-rolling-wheel cho thấy (@sec:moi-rolling). Thử nhanh: một xe đạp lăn với tốc độ \qty{5.0}{m/s}. Đỉnh của mỗi bánh xe chuyển động với tốc độ \qty{10}{m/s}, còn điểm ở đáy hoàn toàn không chuyển động.
:::
