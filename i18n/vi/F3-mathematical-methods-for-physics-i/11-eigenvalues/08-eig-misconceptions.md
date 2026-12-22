---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/08-eig-misconceptions.md
source_hash: "e478aa09"
translator: agent
reviewed_by: ""
---

Mỗi ý nghĩ sai phổ biến trong sáu ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:eig-real (Mọi ma trận đều có trị riêng thực)
Các trị riêng là nghiệm của đa thức đặc trưng, và một đa thức thực có thể có nghiệm phức. Một phép quay $30^\circ$ có các trị riêng $\mathrm{e}^{\pm i\pi/6}$ theo @eq:eig-rotation: không có hướng thực nào nằm yên trên đường thẳng của nó. Ma trận đối xứng là ngoại lệ mà vật lí cần, vì các trị riêng của nó luôn thực (@sec:eig-symmetric). Các ma trận $\mathsf{K}$ và $\mathsf{M}$ của lò xo và khối lượng là đối xứng, nên các $\omega^2$ của chúng là thực, và dương khi mọi chuyển động đều làm giãn một lò xo.
:::

::: misconception mis:eig-length (Một vectơ riêng có độ dài cố định)
Nếu $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, thì $\mathsf{A}(c\mathbf{v}) = \lambda(c\mathbf{v})$ với mọi số $c$ khác không. Một vectơ riêng cố định một hướng, không phải một độ dài hay thậm chí một dấu. Trong @ex:eig-tower của @sec:eig-tower các dạng mode được chia tỉ lệ để phần tử lớn nhất bằng 1; một chương trình chia tỉ lệ chúng để có độ dài 1, và cho $(0{,}328, 0{,}591, 0{,}737)$ với mode thứ nhất, vẫn cùng dạng đó. Trong tòa tháp, độ dài là biên độ của dao động lắc, và điểm xuất phát quyết định nó.
:::

::: misconception mis:eig-one-frequency (Một hệ có một tần số riêng)
Một khối lượng trên một lò xo có một tần số riêng. Một hệ $n$ khối lượng chuyển động dọc theo một đường thẳng có $n$ mode, và nói chung $n$ tần số khác nhau. Tòa tháp ba tầng có ba tần số, 4,42; 12,37 và \qty{17.82}{Hz} trong @lab:eig-tower, và phổ của tầng trên cùng cho thấy cả ba đỉnh cùng lúc (@fig:eig-lab-spectrum). Một cây cầu hay một tòa nhà có số tần số bằng số cách mà các phần của nó có thể chuyển động, và một kĩ sư kiểm tra vài tần số thấp nhất so với gió và mặt đất.
:::

::: misconception mis:eig-start (Các mode của một hệ phụ thuộc vào cách bạn khởi động nó)
Các tần số và các dạng của mode là của $\mathsf{K}$ và $\mathsf{M}$, và một điểm xuất phát không thể thay đổi chúng. Điểm xuất phát chỉ quyết định mỗi mode có mặt bao nhiêu, như ở cách thả C của các xe trong @eq:eig-start-c. Trong @lab:eig-tower, ba cú gõ vào ba tầng cho các đỉnh tại cùng ba tần số, trong phạm vi \qty{0.06}{Hz}, với độ cao khác nhau (@fig:eig-misc-starts). Một cú gõ vào tầng 3 đưa vào dao động lắc của tầng trên cùng lượng mode 1 gấp 2,2 lần so với một cú gõ vào tầng 1, và lượng mode 3 bằng một nửa.
:::

::: figure fig:eig-misc-starts {fig=f3-11-misc-starts width=0.8}
Số đọc mô phỏng của @lab:eig-tower: phổ của tầng trên cùng sau một cú gõ vào tầng 1, vào tầng 2 và vào tầng 3, trên thang lôgarit. Ba đỉnh nằm tại cùng các tần số, 4,42; 12,37 và \qty{17.82}{Hz} (các đường nét đứt), trong cả ba phổ; chỉ độ cao của chúng thay đổi theo tầng được gõ.
:::

::: misconception mis:eig-one-part (Một mode là chuyển động của chỉ một phần)
Trong một mode mọi phần đều chuyển động, với cùng tần số và cùng pha hoặc ngược pha. Mode thấp nhất của tòa tháp trong @sec:eig-tower có dạng $(0{,}445, 0{,}802, 1)$: tầng trên cùng lắc nhiều nhất, nhưng tầng 1 cũng chuyển động, gần bằng một nửa quãng đó. Mode 3 có dạng $(0{,}802, -1, 0{,}445)$: tầng giữa lắc nhiều nhất, ngược với hai tầng kia. Một điểm xuất phát chỉ làm dời một tầng, với các tầng khác ở chỗ cũ, là một hỗn hợp của cả ba mode.
:::

::: misconception mis:eig-zero (Một trị riêng bằng không có nghĩa là một sai lầm)
Một trị riêng bằng không của $\mathsf{K}$ có nghĩa là một chuyển động không làm giãn lò xo nào. Với một phân tử trong không gian tự do điều này đúng: độ dời $(1, 1, 1)$ của CO$_2$ di chuyển toàn bộ phân tử, và không có gì kéo nó trở lại (@sec:eig-molecules). Một mode không là một chuyển động tự do, một sự trượt hoặc một sự quay của toàn bộ. Nó chỉ là một sai lầm khi hệ bị giữ: tòa tháp được gắn chặt ở chân, nên một trị riêng bằng không ở đó có nghĩa là một tầng cột đã bị bỏ sót khỏi $\mathsf{K}$.
:::
