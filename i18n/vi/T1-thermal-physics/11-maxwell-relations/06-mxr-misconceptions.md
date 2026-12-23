---
title: Những quan niệm sai
source: content/T1-thermal-physics/11-maxwell-relations/06-mxr-misconceptions.md
source_hash: "8eb18ad3"
translator: agent
reviewed_by: ""
---

Các hệ thức Maxwell trông như mẹo viết kí hiệu, còn dây cao su trông như một cái lò xo. Cả hai vẻ ngoài ấy đều đánh lừa. Dưới đây là sáu ý nghĩ phổ biến về chúng, kèm bằng chứng bác bỏ từng ý.

::: misconception mis:mxr-held (Đạo hàm riêng không phụ thuộc vào biến được giữ cố định)
Trong nhiệt động lực học, cùng một độ dốc thay đổi theo biến được giữ cố định. Với mol nitơ của @fig:mxr-held, năng lượng không đổi chút nào dọc theo đường đẳng nhiệt. Dọc theo đường đoạn nhiệt, nó giảm \qty{100}{J} cho mỗi lít (@sec:mxr-derivatives). Một độ dốc thiếu chỉ số dưới chỉ là nửa câu hỏi. Các quy tắc của @der:mxr-cyclic chỉ đúng khi mỗi độ dốc ghi rõ biến mà nó giữ cố định.
:::

::: misconception mis:mxr-spring (Dây cao su là một lò xo như lò xo thép)
Lò xo thép kéo vì các nguyên tử chống lại việc bị kéo xa nhau, và lực kéo của nó giảm nhẹ khi ấm lên. Dây cao su kéo vì các chuỗi của nó có ít hình dạng hơn khi bị kéo giãn, và lực kéo tăng tỉ lệ với $T$ (@sec:mxr-rubber). Hai thứ còn khác nhau ở dấu của nhiệt. Kéo nhanh làm dây cao su ấm lên nhưng làm dây thép lạnh đi, như @eq:mxr-band-maxwell cho biết.
:::

::: misconception mis:mxr-friction (Dây cao su ấm lên chỉ do ma sát)
Ma sát sẽ làm dây ấm lên cả khi kéo lẫn khi thả. Trong @lab:mxr-rubber-band, đầu dò tăng \qty{0.50}{K} khi kéo và giảm \qty{0.56}{K} khi thả. Công của tay đi vào dây dưới dạng nhiệt khi các chuỗi bị kéo thẳng, và quay trở ra khi chúng cuộn lại. Thay đổi này diễn ra được theo cả hai chiều, vì trong cả hai lần entropy của dây đều giữ nguyên.
:::

::: misconception mis:mxr-new-laws (Các hệ thức Maxwell là những định luật mới)
Mỗi hệ thức là đẳng thức giữa hai đạo hàm hỗn hợp cấp hai của cùng một hàm, như trong @der:mxr-maxwell. Toán học bảo đảm đẳng thức ấy cho mọi hàm trơn hai biến (@sec:mxr-relations). Phần vật lí nằm ở nguyên lí thứ nhất và nguyên lí thứ hai, vốn cho ta hàm ấy trong @eq:ent-fundamental. Các hệ thức không thêm sự thật mới nào về vật chất. Chúng cho thấy những điều ta đã biết ràng buộc các độ dốc với nhau.
:::

::: misconception mis:mxr-solid-gap ($C_p$ và $C_V$ của chất rắn khác nhau nhiều)
Với chất khí, hiệu số là $nR$, cỡ \qty{40}{\%} của $C_V$ với không khí. Với chất rắn, @eq:mxr-cp-cv cho hiệu số vài phần trăm, vì chất rắn hầu như không nở. Đồng ở \qty{25}{°C} có $c_p - c_V = \qty{11.2}{J/(kg.K)}$, bằng \qty{2.9}{\%} của $c_p$ (@ex:mxr-copper). Nước có \qty{43.75}{J/(kg.K)}, cỡ \qty{1}{\%} (@sec:mxr-uses).
:::

::: misconception mis:mxr-all-expand (Mọi vật đều nở ra khi bị nung nóng)
Nước co lại khi được làm ấm từ \qty{0}{°C} tới \qty{3.98}{°C}, nên trong khoảng ấy $\alpha_V$ của nó âm (@fig:mxr-water-alpha). Dây cao su treo vật nặng ngắn lại khi bị nung nóng (@lab:mxr-rubber-band). Trong cả hai trường hợp, @eq:mxr-ds-dp và @eq:mxr-band-maxwell biến dấu của sự nở thành dấu của một nhiệt lượng.
:::
