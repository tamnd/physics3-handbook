---
title: Bức xạ nhiệt và định luật Planck
source: content/Q1-modern-physics/03-heat-radiation/index.md
source_hash: "d71437a3"
translator: agent
reviewed_by: ""
---

::: figure fig:bbr-opening {fig=q1-03-opening width=1}
Phổ của bầu trời ở các tần số vi ba, do thiết bị FIRAS trên vệ tinh COBE đo (các chấm) [@fixsen1996], và phổ của một vật đen ở $\qty{2.725}{K}$ (đường cong). Các thanh sai số được vẽ dài gấp 400 lần độ bất định đo được, nếu không chúng quá ngắn để nhìn thấy. Đường cong đi qua cả 43 thanh.
:::

Từ năm 1989 đến năm 1990 vệ tinh COBE đo phổ của ánh sáng vi ba đến từ mọi hướng của bầu trời. Các điểm của @fig:bbr-opening nằm trên một đường cong trơn, và đường cong khớp với chúng trong phạm vi độ bất định của chúng, mà gần đỉnh là khoảng 5 phần 100 000 của giá trị đỉnh [@fixsen1996]. Cùng hình dạng đó, khi kéo giãn theo các trục, mô tả ánh sáng của Mặt Trời và của một dây tóc nóng. Chương 1 đã thử tiên đoán hình dạng này từ vật lí cổ điển và nhận được định luật Rayleigh-Jeans, vốn chỉ khớp với mép trái của đồ thị và cho một năng lượng vô hạn (@sec:cri-cavity).

Câu hỏi của chương này: Mặt Trời, một bóng đèn và bầu trời ở $\qty{2.7}{K}$ phát ra phổ có cùng một hình dạng. Điều gì quyết định hình dạng đó, và nó cho ta biết gì về ánh sáng và vật chất?

Câu trả lời đến năm 1900 từ Max Planck. Ông tìm được một công thức khớp với mọi phép đo, và để rút ra nó ông phải cho các dao động tử phát ra ánh sáng những năng lượng theo từng bậc $h\nu$. Hằng số $h$ mà ông tìm được là hằng số của toàn bộ vật lí lượng tử.

Ba mục đầu thu thập các sự kiện mà mọi lí thuyết về bức xạ nhiệt phải giải thích. Nó định nghĩa vật đen, chứng tỏ rằng một lỗ nhỏ trên một hốc nóng là một vật đen, và đưa ra đại lượng đo ánh sáng mà một bề mặt phát ra, độ chói phổ (@sec:bbr-black-body). Các định luật Stefan và Wien mô tả công suất toàn phần và đỉnh của phổ thay đổi thế nào theo nhiệt độ, và chúng cho nhiệt độ của Mặt Trời (@sec:bbr-stefan-wien). Sau đó các mode của Chương 1 gặp các phép đo của năm 1900: định luật Rayleigh-Jeans khớp ở bước sóng dài, định luật Wien khớp ở bước sóng ngắn, và không định luật nào khớp ở mọi nơi (@sec:bbr-modes). Với lượng tử năng lượng $h\nu$, định luật Planck được suy ra, và nó khớp với các số đọc ở mọi nhiệt độ (@sec:bbr-planck). Tích phân của nó cho hằng số Stefan, và nghiệm của một phương trình cho hằng số Wien (@sec:bbr-integrals). Một phép khớp định luật với số liệu FIRAS đo nhiệt độ của bầu trời, và cho thấy sự khác nhau giữa một độ bất định thống kê và một độ bất định hệ thống (@sec:bbr-cmb). Phần cuối của chương áp dụng cùng các bậc năng lượng đó cho nhiệt dung của chất rắn, và đo nhiệt độ của một dây tóc bóng đèn trong một thí nghiệm ở nhà.

## Mục tiêu

- Định nghĩa vật đen và độ chói phổ trên một đơn vị tần số và trên một đơn vị bước sóng, và chuyển từ dạng này sang dạng kia với thừa số $c/\lambda^2$.
- Phát biểu định luật Kirchhoff cùng các điều kiện của nó, và giải thích vì sao một lỗ nhỏ trên một hốc là một vật đen.
- Dùng các định luật Stefan và Wien để tìm nhiệt độ của Mặt Trời và công suất mà một vật phát ra.
- Giải thích vì sao đỉnh của một phổ phụ thuộc vào biến số của đồ thị.
- So sánh định luật Rayleigh-Jeans và định luật Wien năm 1896 với các phép đo của Rubens và Kurlbaum, và nói mỗi định luật sai ở đâu.
- Suy ra năng lượng trung bình của một dao động tử có các bậc $h\nu$, và từ đó định luật Planck và hai giới hạn của nó.
- Tìm $\sigma$ từ tích phân $\pi^4/15$, và $b$ từ nghiệm của $x = 5(1 - e^{-x})$.
- Làm khớp định luật Planck với số liệu FIRAS bằng bình phương tối thiểu, và phân biệt độ bất định thống kê của phép khớp với độ bất định hệ thống của nhiệt độ.
- Suy ra nhiệt dung của một chất rắn theo Einstein, làm khớp nhiệt độ Einstein với kim cương của Weber, và nói mô hình sai ở đâu.
- Đo nhiệt độ của dây tóc một bóng đèn từ điện trở của nó, kiểm tra công suất của nó tăng theo nhiệt độ như thế nào, và kiểm tra nhiệt độ bằng hai phổ.

## Kiến thức cần có

Bạn cần từ Chương 1 các mode của một hốc và định luật Rayleigh-Jeans (@sec:cri-cavity), và định lí phân bố đều năng lượng (@sec:cri-equipartition). Bạn cần từ E1 Điện học và từ học cường độ của một sóng điện từ (@sec:emw-energy). Phần toán là phép đổi biến trong một tích phân và góc khối (math3:N1, Chương 12).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn kiểm tra chúng trong chương.

1. Một hộp được sơn đen bên trong và có một lỗ nhỏ. Lỗ đó đen hơn hay kém đen hơn lớp sơn?
2. Nhiệt độ của một tấm nóng tăng gấp đôi, từ $\qty{500}{K}$ lên $\qty{1000}{K}$. Công suất mà nó phát ra tăng 2 lần, 4 lần hay 16 lần?
3. Phổ của Mặt Trời có đỉnh trong vùng màu lục, gần $\qty{500}{nm}$. Nếu bạn vẽ cùng phổ đó trên một đơn vị tần số, đỉnh có còn ở $\qty{500}{nm}$ không?
4. Ở bước sóng dài, bức xạ của một vật tăng theo nhiệt độ như $T$, như $T^4$, hay không tăng?
