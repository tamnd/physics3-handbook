---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/08-eig-misconceptions.md
source_hash: "3b0f645e"
translator: agent
reviewed_by: ""
---

Tòa tháp, hai xe và phân tử cacbon điôxit của chương này đủ để thử cả sáu ý dưới đây. Hãy tự thử từng ý trước khi đọc phần viết bên dưới.

::: misconception mis:eig-real (Mọi ma trận đều có trị riêng thực)
Các trị riêng là nghiệm của đa thức đặc trưng, và một đa thức thực có thể có nghiệm phức. Một phép quay $30^\circ$ có các trị riêng $\mathrm{e}^{\pm i\pi/6}$ theo @eq:eig-rotation: không có vectơ thực nào giữ nguyên phương. Với ma trận đối xứng thì bạn yên tâm, vì các trị riêng luôn thực (@sec:eig-symmetric). Các ma trận $\mathsf{K}$ và $\mathsf{M}$ của lò xo và khối lượng là đối xứng, nên các $\omega^2$ là thực, và dương khi mọi chuyển động đều làm giãn một lò xo.
:::

::: misconception mis:eig-length (Một vectơ riêng có độ dài cố định)
Nếu $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, thì $\mathsf{A}(c\mathbf{v}) = \lambda(c\mathbf{v})$ với mọi số $c$ khác không. Một vectơ riêng xác định một đường thẳng, chứ không xác định độ dài, cũng không xác định dấu. Trong @ex:eig-tower của @sec:eig-tower các dạng mode được chia tỉ lệ để phần tử lớn nhất bằng 1. Một chương trình chia tỉ lệ chúng để có độ dài 1, và cho $(0{,}328; 0{,}591; 0{,}737)$ với mode thứ nhất, vẫn cùng dạng đó. Trong tòa tháp, độ dài là biên độ lắc, do cách bạn bắt đầu quyết định.
:::

::: misconception mis:eig-one-frequency (Một hệ có một tần số riêng)
Một khối lượng trên một lò xo có một tần số riêng. Một hệ $n$ khối lượng chuyển động dọc theo một đường thẳng có $n$ mode, và nói chung $n$ tần số khác nhau. Tòa tháp ba tầng có ba tần số, 4,42; 12,37 và \qty{17.82}{Hz} trong @lab:eig-tower, và phổ của tầng trên cùng cho thấy cả ba đỉnh cùng lúc (@fig:eig-lab-spectrum). Một cây cầu hay một tòa nhà có rất nhiều tần số, và kĩ sư kiểm tra vài tần số thấp nhất xem gió hay rung động của mặt đất có làm công trình rung mạnh không.
:::

::: misconception mis:eig-start (Các mode của một hệ phụ thuộc vào cách bạn khởi động nó)
Các tần số và các dạng của mode là của $\mathsf{K}$ và $\mathsf{M}$, và cách bắt đầu không thể thay đổi chúng. Nó chỉ quyết định mỗi mode góp vào bao nhiêu, như ở cách thả C của các xe trong @eq:eig-start-c. Trong @lab:eig-tower, ba cú gõ vào ba tầng cho các đỉnh tại cùng ba tần số, trong phạm vi \qty{0.06}{Hz}, với độ cao khác nhau (@fig:eig-misc-starts). Hãy so sánh cú gõ vào tầng 3 với cú gõ vào tầng 1. Ở tầng trên cùng, nó gây ra mode 1 mạnh gấp 2,2 lần, còn mode 3 chỉ mạnh bằng một nửa.
:::

::: figure fig:eig-misc-starts {fig=f3-11-misc-starts width=0.8}
Số đọc mô phỏng của @lab:eig-tower: phổ của tầng trên cùng sau một cú gõ vào tầng 1, vào tầng 2 và vào tầng 3, trên thang logarit. Ba đỉnh nằm tại cùng các tần số, 4,42; 12,37 và \qty{17.82}{Hz} (các đường nét đứt), trong cả ba phổ; chỉ độ cao của chúng thay đổi theo tầng được gõ.
:::

::: misconception mis:eig-one-part (Một mode là chuyển động của chỉ một phần)
Trong một mode, cả hệ dao động với một tần số, các phần cùng pha hoặc ngược pha. Một phần chỉ đứng yên khi phần tử của nó trong dạng mode bằng không, như nguyên tử cacbon trong dao động co giãn đối xứng của CO$_2$. Mode thấp nhất của tòa tháp trong @sec:eig-tower có dạng $(0{,}445; 0{,}802; 1)$: tầng trên cùng lắc nhiều nhất, nhưng tầng 1 cũng chuyển động, với biên độ gần bằng một nửa. Mode 3 có dạng $(0{,}802; -1; 0{,}445)$: tầng giữa lắc nhiều nhất, ngược với hai tầng kia. Nếu lúc đầu bạn chỉ đẩy lệch một tầng và giữ các tầng khác ở chỗ cũ, chuyển động sẽ gồm cả ba mode.
:::

::: misconception mis:eig-zero (Trị riêng bằng không nghĩa là tính sai)
Một trị riêng bằng không của $\mathsf{K}$ có nghĩa là một chuyển động không làm giãn lò xo nào. Với một phân tử tự do, đó là kết quả đúng: khi CO$_2$ dịch chuyển theo $(1, 1, 1)$, cả phân tử cùng đi, và không có gì kéo nó trở lại (@sec:eig-molecules). Mode không là một chuyển động tự do, trong đó cả hệ trượt đi hoặc quay. Nó chỉ là lỗi khi hệ bị giữ. Tòa tháp được gắn chặt ở chân, nên nếu gặp trị riêng bằng không ở đó, bạn đã bỏ sót một tầng cột trong $\mathsf{K}$.
:::
