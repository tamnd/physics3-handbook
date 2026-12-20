---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/08-vec-misconceptions.md
source_hash: "c1cd12ee"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về vectơ và số phức là phổ biến, cả ở những sinh viên làm được các phép tính của chương này. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:vec-list-of-numbers (Vectơ là một danh sách các con số)
Một danh sách như $(3, 4)$ chỉ là một vectơ khi đi cùng với một cách chọn các trục. Quay các trục, và danh sách thay đổi, nhưng mũi tên, độ dài của nó và hướng của nó vẫn như cũ (@sec:vec-adding). Một lực không thay đổi khi bạn chọn các trục khác để mô tả nó. Trong @lab:vec-phone-vectors, điện thoại đọc được năm danh sách khác nhau cho cùng một vectơ $-\mathbf{g}$, vì các trục của nó quay cùng với nó, và cả năm danh sách có cùng độ dài. Một danh sách các con số không thay đổi theo cách này, như giá, khối lượng và thể tích của một bưu kiện, không phải là một vectơ, dù nó có ba mục.
:::

::: misconception mis:vec-length-of-sum (Độ dài của một tổng là tổng các độ dài)
Hai lực kéo \qty{30}{N} lên một chiếc vòng cho \qty{60}{N} chỉ khi các sợi dây song song. Ở $120^\circ$ chúng cho \qty{30}{N}, và ở $180^\circ$ chúng không cho gì (@fig:vec-predict, @eq:vec-triangle, @sec:vec-adding). @fig:vec-misc-length vẽ độ lớn của tổng theo góc. Các độ dài chỉ cộng với nhau đối với các mũi tên cùng một hướng; trong mọi trường hợp khác tổng ngắn hơn. Hai lực kéo của @ex:vec-third-rope, \qty{40}{N} và \qty{30}{N}, cộng lại thành \qty{36.1}{N}, không phải \qty{70}{N}.
:::

::: figure fig:vec-misc-length {fig=f3-01-misc-length width=0.8}
Độ lớn của tổng hai lực kéo \qty{30}{N} theo góc giữa chúng. Nó bằng \qty{60}{N} chỉ ở $0^\circ$, bằng \qty{30}{N} ở $120^\circ$ và bằng không ở $180^\circ$. Đường nét đứt là tổng các độ lớn, \qty{60}{N}.
:::

::: misconception mis:vec-dot-is-vector (Tích vô hướng của hai vectơ là một vectơ)
Tích vô hướng là một con số không có hướng: $ab\cos\theta$ (@eq:vec-dot). Công của một lực, $\mathbf{F} \cdot \mathbf{d}$, là một năng lượng, không có hướng; công trong @ex:vec-work-sledge là \qty{433}{J}, không phải \qty{433}{J} về phía đông. Phép nhân cho ra một vectơ là tích có hướng, và đó là một quy tắc khác với một ý nghĩa khác (@sec:vec-cross-product). Mômen lực và công có cùng đơn vị, niutơn mét, nhưng mômen lực là một vectơ còn công là một con số.
:::

::: misconception mis:vec-cross-in-plane (Tích có hướng của hai vectơ nằm trong mặt phẳng của chúng)
Tích có hướng vuông góc với cả hai thừa số, nên nó vuông góc với mặt phẳng của chúng (@sec:vec-cross-product, @fig:vec-cross-parallelogram). Mômen của một lực kéo lên cờ lê trong mặt phẳng trang giấy hướng ra khỏi trang giấy, dọc theo trục của đai ốc, chứ không dọc theo cán hay theo lực kéo (@ex:vec-spanner). Lực từ $q\mathbf{v} \times \mathbf{B}$ vuông góc với cả vận tốc và từ trường, vì vậy nó uốn một điện tích chuyển động thành một đường tròn (@fig:vec-magnetic-force).
:::

::: misconception mis:vec-cross-commutes (Thứ tự của tích có hướng không quan trọng)
Với các con số, $ab = ba$. Với tích có hướng, $\mathbf{b} \times \mathbf{a} = -\,\mathbf{a} \times \mathbf{b}$: hai tích có cùng độ dài và ngược hướng nhau (@sec:vec-cross-product). Với quy tắc bàn tay phải, hãy khum các ngón tay từ $\mathbf{a}$ sang $\mathbf{b}$, rồi từ $\mathbf{b}$ sang $\mathbf{a}$: ngón cái lật ngược lại. Trong vật lí thứ tự có ý nghĩa. Mômen lực là $\mathbf{r} \times \mathbf{F}$, và $\mathbf{F} \times \mathbf{r}$ sẽ vặn mọi chiếc cờ lê theo chiều sai.
:::

::: misconception mis:vec-drop-imaginary (Phần ảo không phải là vật lí, nên có thể bỏ nó ở bất kì bước nào)
Trong biểu diễn phức, phần thực mang nội dung vật lí (@eq:vec-complex-representation). Nhưng phần ảo mang pha trong khi bạn tính toán, và chỉ có thể bỏ nó ở cuối một phép tính tuyến tính: phép cộng, nhân với thừa số thực và đạo hàm theo thời gian (@sec:vec-oscillations). Bỏ nó quá sớm trong một tích, và kết quả sẽ sai. Hãy lấy một dòng điện $I_0\cos\omega t$ qua một điện trở $R$, với điện áp $RI_0\cos\omega t$. Công suất thực là $RI_0^2\cos^2\omega t$, có giá trị trung bình $\tfrac12 RI_0^2$. Tích của các dạng phức, $RI_0^2 e^{2i\omega t}$, có phần thực $RI_0^2\cos 2\omega t$, có giá trị trung bình bằng không. Hãy lấy các phần thực trước, rồi mới nhân.
:::
