---
title: Các quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/08-anf-misconceptions.md
source_hash: "7fed5860"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về hàm giải tích và cách dùng chúng là phổ biến. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:anf-any-function (Mọi hàm trơn của x và y là một hàm của z)
Mọi cặp $u(x, y)$, $v(x, y)$ là một ánh xạ của mặt phẳng, nhưng chỉ những ánh xạ qua được phép thử Cauchy-Riemann mới có đạo hàm phức (@sec:anf-derivative). Hàm $|z|^2 = x^2 + y^2$ có các đạo hàm riêng trơn mọi cấp, vậy mà nó chỉ có đạo hàm tại $z = 0$. Hàm liên hợp $\bar{z}$ không có đạo hàm ở đâu cả: tỉ sai phân của nó là $e^{-2i\alpha}$, thay đổi theo hướng $\alpha$ của bước.
:::

::: misconception mis:anf-two-derivatives (Đạo hàm phức là hai đạo hàm thực đặt cạnh nhau)
Bốn đạo hàm riêng $u_x$, $u_y$, $v_x$, $v_y$ của một ánh xạ là bốn con số. Đạo hàm phức là một số phức, như nhau với mọi hướng của bước, nên các phương trình Cauchy-Riemann buộc bốn con số lại thành hai (@sec:anf-derivative). Nó tác dụng như một phép quay và một phép giãn: với $z^2$ tại $1 + 0{,}5i$, đạo hàm $2 + i$ giãn mọi bước nhỏ $2{,}236$ lần và quay nó $26{,}57^\circ$, trong khi một ánh xạ tổng quát giãn các hướng khác nhau theo các mức khác nhau.
:::

::: misconception mis:anf-log-one-value (Lôgarit của một số phức chỉ có một giá trị)
Lôgarit có các giá trị $\ln|z| + i(\theta + 2\pi k)$ với mọi số nguyên $k$, và giá trị chính của nó nhảy $2\pi$ qua lát cắt: $\ln(-1 + 0{,}01i)$ và $\ln(-1 - 0{,}01i)$ có các phần ảo $3{,}131593$ và $-3{,}131593$ (@sec:anf-maps). Bước nhảy có một ý nghĩa vật lí. Với một điện tích dây, đó là bước nhảy $\lambda/\varepsilon_0$ của $\psi$, định luật Gauss (@sec:anf-potentials), và với một xoáy, đó là lưu số $\Gamma$ (@sec:anf-flows).
:::

::: misconception mis:anf-field-lines-real (Các đường sức là các đường mức của phần thực của thế phức)
Các đường mức của phần thực $\phi$ là các mặt đẳng thế, và các đường sức là các đường mức của phần ảo $\psi$ (@sec:anf-potentials). Với một điện tích dây, $\phi$ không đổi trên các đường tròn và $\psi$ không đổi trên các tia, và trường hướng dọc theo các tia. Tờ giấy của bài thực hành cho thấy cùng điều đó: các mặt đẳng thế của nó là các đường tròn quanh đĩa (@lab:anf-graphite-potential).
:::

::: misconception mis:anf-keeps-lengths (Một ánh xạ bảo giác giữ nguyên độ dài)
Một ánh xạ bảo giác giữ nguyên góc, và nó giãn độ dài theo $|f'|$, một hệ số thay đổi từ điểm này sang điểm khác (@sec:anf-conformal). Qua $w = z^2$, một hình vuông nhỏ tại $1 + 0{,}5i$ lớn lên $2{,}236$ lần và một hình vuông tại $0{,}1$ co lại còn $0{,}2$ lần. Ánh xạ Joukowski ép đường tròn $|z| = a$, dài $2\pi a$, thành một đoạn thẳng dài $4a$. Ở chỗ $f' = 0$, nó thậm chí không giữ nguyên góc: $z^2$ mở góc vuông của một góc tường thành một góc bẹt.
:::

::: misconception mis:anf-pushes-cylinder (Một dòng chảy lí tưởng đẩy hình trụ xuôi theo dòng)
Trong một dòng chảy lí tưởng, áp suất trên thành tại $\theta$ và tại $180^\circ - \theta$ như nhau, nên lực đẩy lên mặt trước và lực đẩy lên mặt sau triệt tiêu nhau (@sec:anf-flows). Với hình trụ trong nước của @ex:anf-cylinder-water, áp suất là $p_\infty + \qty{125}{Pa}$ tại cả hai điểm dừng và $p_\infty - \qty{375}{Pa}$ tại đỉnh và đáy. Một lưu số thêm vào một lực nâng vuông góc với dòng, và vẫn không có lực cản. Lực cản của một hình trụ thật đến từ độ nhớt mà dòng chảy lí tưởng bỏ qua: phía sau hình trụ, dòng chảy tách khỏi thành, và áp suất ở đó vẫn thấp.
:::
