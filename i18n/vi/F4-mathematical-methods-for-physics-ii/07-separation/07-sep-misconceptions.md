---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/07-separation/07-sep-misconceptions.md
source_hash: "a0f66a49"
translator: agent
reviewed_by: ""
---

Phép tách biến biến một phương trình đạo hàm riêng thành hai phương trình vi phân thường, và các đáp số gọn đến mức dễ kéo theo vài ý sai. Dưới đây là sáu ý sai phổ biến. Mỗi ý đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:sep-rise-together (Dọc một thanh được đun nóng, nhiệt độ tăng ở mọi nơi cùng lúc, với cùng một tốc độ)
Lúc đầu thanh chứa nhiều mode, và các mode cao chưa tắt. Cảm biến ở đỉnh của @fig:sep-opening chỉ tăng \qty{0.5}{K} sau \qty{58.5}{s}, trong khi cảm biến thấp nhất nhúc nhích trong vài giây. Chỉ sau vài phút, khi chỉ còn mode đầu, bốn khoảng cách mới co lại cùng một tốc độ (@sec:sep-ends). Vì lẽ đó bài thực hành chỉ khớp tốc độ ấy sau \qty{300}{s} (@sec:sep-rod-lab).
:::

::: misconception mis:sep-middle-last (Giữa thanh luôn là chỗ nguội sau cùng)
Giữa thanh là chỗ sau cùng chỉ khi mode đầu có đỉnh ở đó, như khi cả hai đầu nhúng nước đá. Khi đỉnh thanh bọc xốp, mode đầu là một sóng một phần tư có khoảng cách lớn nhất ở đỉnh, nên đầu cách nhiệt thay đổi sau cùng (@sec:sep-ends). Lúc đầu, điểm nóng nhất là nơi trạng thái ban đầu nóng nhất, và nó dời về phía đỉnh của mode đầu khi các mode cao tắt dần (@exr:sep-half).
:::

::: misconception mis:sep-many-terms (Tổng các mode là một phép gần đúng cần nhiều số hạng ở mọi thời điểm)
Chuỗi đầy đủ là chính xác, và số số hạng cần dùng giảm nhanh. Sau một phút, mode đầu của hình lều chỉ cách cả chuỗi \qty{0.02}{K} (@sec:sep-series). Một thanh nhúng vào nước đá cần các mode tới $n = 17$ sau \qty{1}{s}, nhưng chỉ tới $n = 3$ sau \qty{30}{s}. Trong tấm, điều ấy đúng theo không gian: ở xa cạnh nóng, mode đầu là đủ (@sec:sep-plate).
:::

::: misconception mis:sep-middle-pluck (Dây gảy ở giữa có đủ mọi hoạ âm)
Mọi mode chẵn đều có nút ở giữa dây, nên cú gảy ở đó không cho chúng trọng số nào (@sec:sep-string). Cú gảy ở giữa dồn \qty{81.1}{\%} năng lượng vào mode đầu và không cho gì các mode 2, 4 và 6 (@fig:sep-energy). Vì thế tiếng đàn tròn và rỗng. Cú gảy ở một phần năm dây thì bỏ mất các mode 5 và 10.
:::

::: misconception mis:sep-every-boundary (Phép tách biến dùng được cho mọi biên)
Phép tách biến cần một biên nằm trên các đường mà một toạ độ không đổi. Nó còn cần điều kiện bằng không trên cặp cạnh mang các hàm sin. Hình chữ nhật, đĩa và mặt cầu đều được. Một tấm có hình dạng bất kì thì hoàn toàn không tách được, và ở đó các lưới của @sec:pde-grids thay chỗ. Các đầu ở nhiệt độ cố định cần phần dừng trước, rồi các mode mới bắt đầu được (@sec:sep-ends).
:::

::: misconception mis:sep-insulated-fixed (Đầu cách nhiệt có nhiệt độ cố định)
Lớp xốp cố định độ dốc, chứ không cố định nhiệt độ: không có nhiệt chảy qua nó, nên ở đó $\partial T/\partial x = 0$ (@sec:sep-ends). Đỉnh của thanh ở phần mở đầu tăng từ \qty{20}{°C} tới gần \qty{70}{°C} trong khi độ dốc vẫn bằng không. Trong bài thực hành, độ mất nhiệt qua mặt bên giữ đỉnh ở \qty{54.6}{°C}. Bản thân đầu thanh không cố định gì ngoài phần đỉnh phẳng của đường nhiệt độ (@sec:sep-rod-lab).
:::
