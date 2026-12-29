---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/07-rigid-bodies/09-rgd-misconceptions.md
source_hash: "998e3883"
translator: agent:m1ch12
reviewed_by: ""
---

Có năm [quan niệm sai]{.idx key="misconceptions!about rigid bodies"} phổ biến về các vật quay, kể cả ở những sinh viên giải được các ví dụ của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng phản bác nó.

::: misconception mis:rgd-l-along-omega (Mômen động lượng luôn hướng dọc trục quay)
Điều đó chỉ đúng khi trục quay nằm dọc một trục chính (@sec:rgd-principal-axes). Nói chung $\mathbf{L} = \mathsf{I}\boldsymbol\omega$ nghiêng khỏi $\boldsymbol\omega$. Trong đĩa máy mài bị lệch, hai vectơ cách nhau $0{,}50^\circ$, và góc nhỏ ấy cần một mômen lực \qty{2.26}{N m} (@ex:rgd-crooked-disc). Trong một vật tự do, $\mathbf{L}$ đứng yên còn $\boldsymbol\omega$ chuyển động. Trong một lần lật của điện thoại, sự quay chuyển từ trục 2 sang mặt phẳng của trục 1 và trục 3, với $0{,}99\,\Omega$ quanh trục 1 và $0{,}79\,\Omega$ quanh trục 3. Sau đó nó đi tiếp tới đầu kia của trục 2. Mômen động lượng thì không hề chuyển động.
:::

::: misconception mis:rgd-torque (Lần lật cần một mômen lực)
Không có gì đẩy chiếc điện thoại khi nó ở trên không, và trọng lực không gây mômen lực quanh khối tâm của nó. Các phương trình Euler với $\boldsymbol\tau = \mathbf{0}$ tự chúng tạo ra các lần lật (@sec:rgd-intermediate-axis). Các tích $(I_j - I_k)\,\omega_j\omega_k$ đến từ sự quay của các trục gắn với vật, không phải từ một cú đẩy. Qua mỗi lần lật, $K$ và $L$ giữ nguyên, @eq:rgd-conserved. Thứ lật ngược là vật, bên dưới một mômen động lượng đứng yên trong phòng (@fig:rgd-euler).
:::

::: misconception mis:rgd-air (Trục giữa không bền là do không khí)
Phép chứng minh @eq:rgd-growth dùng một vật rắn không có không khí, không ma sát và không có bộ phận biến dạng. Lực cản của không khí lên chiếc điện thoại bị tung là nhỏ, và nó làm chậm cả ba thành phần của sự quay. Nó không thể chọn riêng trục giữa. Một lời giải bằng máy tính của @eq:rgd-euler hoàn toàn không có không khí cho ra @fig:rgd-opening, với một lần lật sau mỗi \qty{1.61}{s}. Sự mất năng lượng chỉ thay đổi một điều. Một vật biến dạng được trượt dần về trục có mômen lớn nhất. Vậy ngay cả sự quay quanh trục có mômen nhỏ nhất cũng dần chuyển thành sự quay quanh trục có mômen lớn nhất (@sec:rgd-kinetic-energy).
:::

::: misconception mis:rgd-no-symmetry (Một vật không đối xứng thì không có trục chính)
Mọi vật rắn đều có ba trục chính vuông góc với nhau qua bất kì điểm nào. Chúng là các vectơ riêng của ma trận đối xứng thực $\mathsf{I}$, mà ma trận ấy luôn có ba vectơ riêng như vậy (@sec:eig-symmetric). Đối xứng chỉ giúp tìm ra chúng, như ở @sec:rgd-principal-axes. Một củ khoai tây có các trục chính, và một chiếc điện thoại quanh góc của mặt máy cũng vậy. Ở đó hai trục chính lệch $21{,}8^\circ$ so với các cạnh, theo một hướng không có mặt phẳng gương nào (@ex:rgd-phone-corner).
:::

::: misconception mis:rgd-moon (Trục Trái Đất lang thang là do Mặt Trăng)
Mặt Trăng và Mặt Trời kéo phần phình ra của Trái Đất. Mômen lực của chúng làm trục quay chậm trong không gian, đó là tuế sai và chương động của chương sau. Sự lang thang của cực trên mặt đất là một chuyển động khác. Phần chính của nó, với chu kì khoảng 433 ngày, là dao động lắc tự do của @sec:rgd-free-top, không cần mômen lực nào. Phần thứ hai, với chu kì một năm, đến từ không khí và nước chuyển động theo mùa [@gross2015]. Không phần nào trong hai phần ấy theo nhịp tháng của Mặt Trăng.
:::
