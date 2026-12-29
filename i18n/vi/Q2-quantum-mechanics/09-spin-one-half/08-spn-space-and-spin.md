---
title: Spin và vị trí trong một trạng thái
source: content/Q2-quantum-mechanics/09-spin-one-half/08-spn-space-and-spin.md
source_hash: "2ebfdf91"
translator: agent
reviewed_by: ""
---

Cho đến giờ, spin sống một mình. Nhưng nguyên tử còn có vị trí, và trong nam châm của Stern và Gerlach, hai điều này nhập thành một câu chuyện: spin quyết định nguyên tử bay về đâu. Mục này viết một trạng thái chung cho cả hai. Sau đó nó trở lại với câu hỏi khi nào thì một nam châm đã đo được điều gì.

## Hai hàm sóng

Hãy hỏi một nguyên tử nó ở đâu, và spin của nó hướng lên hay xuống dọc theo $z$. Với mỗi điểm trong không gian có hai biên độ. Vậy nguyên tử có hai hàm sóng, $\psi_+(\mathbf{r})$ và $\psi_-(\mathbf{r})$. Mật độ cho câu trả lời "ở đây, với spin lên" là $|\psi_+|^2$, và tổng cộng ta có
$$ \int \bigl(|\psi_+|^2 + |\psi_-|^2\bigr)\,\mathrm{d}V = 1 . $$ {#eq:spn-two-waves}
Nếu bạn chỉ muốn biết vị trí, hãy cộng hai mật độ. Nếu bạn chỉ muốn biết spin, hãy lấy hai tích phân.

Trong trường hợp đơn giản nhất, cả hai hàm có cùng một dạng, $\psi_+ = a\,\psi$ và $\psi_- = b\,\psi$. Khi đó, dù bạn gặp nguyên tử ở đâu, spin vẫn có danh sách $(a, b)$, và vị trí với spin không biết gì về nhau. Electron trong nguyên tử hiđrô thuộc loại này, miễn là ta bỏ qua các lực từ rất nhỏ. Mỗi hàm sóng của nó có thể đi với spin lên hoặc spin xuống. Vì thế một mức có $2n^2$ trạng thái chứ không phải $n^2$ (@sec:hyd-counting). Chương 10 dựng bảng tuần hoàn các nguyên tố từ những con số này.

## Nam châm làm gì

Từ trường giữa hai cực mạnh, và nó thay đổi theo độ cao $z$. Gần chùm, nó là $B_0 + Gz$, với $G$ là gradient. Ta chỉ lấy thành phần dọc theo $z$. Các phần nằm ngang làm lực đổi hướng nhiều lần, và tác dụng của chúng bù trừ nhau (@sec:stg-gradient). Trong năng lượng có chuyển động và có nam châm, và $\hat{S}_z$ cho $\pm\frac12\hbar$. Vậy phương trình Schrödinger tách thành hai:
$$ i\hbar\,\frac{\partial\psi_\pm}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi_\pm \mp \tfrac12\gamma\hbar\,(B_0 + Gz)\,\psi_\pm . $$ {#eq:spn-two-equations}
Trong một phương trình, năng lượng tăng theo độ cao, còn trong phương trình kia, nó giảm đi đúng bằng ấy. Theo quy tắc cho các giá trị trung bình (@eq:wfn-ehrenfest), mỗi bó sóng bị đẩy bởi một lực không đổi $\pm\frac12\gamma\hbar G$. Với nguyên tử bạc, đó là một magneton Bohr nhân với gradient, đúng là lực ở Q1. Nhưng ở đó ta đành nói rằng một nguyên tử đi lên hoặc đi xuống. Ở đây, một nguyên tử có hai bó sóng, và cả hai cùng chuyển động, @fig:spn-magnet-waves. Bó nào đi lên là tuỳ vào dấu của $\gamma$ và của $G$. Ta cho từ trường yếu dần khi lên cao. Khi đó, phần có spin lên là phần đi lên.

::: figure fig:spn-magnet-waves {fig=q2-09-magnet-waves width=1}
Một nguyên tử có spin dọc theo $+x$, trong một nam châm có gradient dọc theo $z$. Các mật độ $|\psi_+|^2$ (đỏ) và $|\psi_-|^2$ (đen) theo độ cao, ở bốn thời điểm. Lúc đầu chúng nằm chồng lên nhau, rồi chúng rời nhau ra.
:::

Sau nam châm, trạng thái là
$$ \psi_+(\mathbf{r})\,\lvert{+z}\rangle + \psi_-(\mathbf{r})\,\lvert{-z}\rangle , $$ {#eq:spn-joined-state}
với hai hàm ở hai nơi khác nhau. Bây giờ vị trí biết về spin. Nếu bạn gặp nguyên tử ở chùm trên, spin dọc theo $z$ là chắc chắn. Nam châm cho bạn nhìn thấy spin theo cách đó: nó chuyển câu trả lời sang vị trí, và một vị trí thì để lại một vết trên tấm kính.

## Câu trả lời cũ đi đâu?

Các nguyên tử đến với trạng thái $\lvert{+x}\rangle$. Trong một nam châm dọc theo $x$, tất cả chúng sẽ cho $+\frac12\hbar$. Chúng sẽ cho gì ở phía sau nam châm dọc theo $z$?

::: derivation der:spn-overlap (Giá trị trung bình theo phương ngang)
Ở mỗi điểm, $\hat{\sigma}_x$ đổi chỗ hai hàm. Vậy giá trị trung bình là
$$ \langle S_x\rangle = \tfrac12\hbar\int\bigl(\psi_+^*\psi_- + \psi_-^*\psi_+\bigr)\,\mathrm{d}V = \hbar\,\operatorname{Re}\int\psi_+^*\psi_-\,\mathrm{d}V . $$ {#eq:spn-overlap}
Lúc đầu, cả hai hàm là $\psi/\sqrt2$. Tích phân bằng $\frac12$, và $\langle S_x\rangle = \frac12\hbar$. Khi hai bó sóng không còn chạm nhau, ở mỗi điểm có một trong hai thừa số bằng không. Khi đó $\langle S_x\rangle = 0$.
:::

Câu trả lời chắc chắn dọc theo $x$ đã mất. Nó mất sớm hơn nhiều so với bạn tưởng, lâu trước khi hai chùm rời nhau.

::: example ex:spn-silver-fan (Bạc trong nam châm năm 1922)
Gradient là $\qty{1000}{T/m}$, chùm cao $\qty{0.03}{mm}$, và các nguyên tử bay với vận tốc $\qty{639}{m/s}$. Đến chỗ nào trong nam châm thì câu trả lời dọc theo $x$ mất đi?

*Chuyển động quay.* Ở mỗi độ cao, spin quay quanh từ trường với tần số góc $\omega_\mathrm{L} = |\gamma|(B_0 + Gz)$. Giữa phía trên và phía dưới của chùm, từ trường chênh nhau $\qty{1000}{T/m} \times \qty{3e-5}{m} = \qty{0.030}{T}$. Vậy các tần số chênh nhau $\qty{28.0}{GHz/T} \times \qty{0.030}{T} = \qty{0.84}{GHz}$.

*Thời gian.* Sau $1/\qty{0.84}{GHz} = \qty{1.2}{ns}$, phía dưới đi trước phía trên đúng một vòng. Lúc này, các spin trong chùm chỉ về mọi hướng vuông góc với từ trường, và trung bình của chúng bằng không.

*Quãng đường.* Trong thời gian đó, nguyên tử bay được $\qty{0.76}{\micro m}$. Nam châm dài $\qty{3.5}{cm}$. Đến lúc ấy, hai bó sóng mới cách nhau $\qty{0.07}{pm}$, mà một nguyên tử còn lớn gấp hàng nghìn lần khoảng cách này.

*Đọc kết quả.* Trung bình theo phương ngang mất đi ngay ở lối vào, @fig:spn-fan. Sự tách chùm mà bạn thấy trên tấm kính đến sau đó rất lâu.
:::

::: figure fig:spn-fan {fig=q2-09-fan width=1}
Hướng vuông góc với từ trường ở năm độ cao trong chùm, nhìn ngược chiều từ trường, tại năm thời điểm. Đơn vị thời gian là khoảng thời gian để phía dưới đi trước phía trên đúng một vòng. Chuyển động quay của phần giữa không được vẽ.
:::

## Mất đi, hay chỉ toả ra?

Hãy nhìn lại @fig:spn-fan. Không có gì bị phá huỷ. Ở mỗi độ cao, spin vẫn có một hướng xác định, và bạn tính được hướng ấy. Một nam châm thứ hai có gradient ngược lại sẽ trả cho phía trên phần nó đã chậm so với phía dưới. Nam châm ấy cũng đưa hai bó sóng về với nhau. Nếu nó làm thật chính xác, mọi nguyên tử đều ra khỏi nó với $\lvert{+x}\rangle$. Hai chùm nhập lại trong @tbl:spn-joined đã làm đúng như thế. Mỗi bước đều là một bước của phương trình Schrödinger, và một bước như vậy có thể làm ngược lại.

Khi có vật khác ghi nhận đường đi, mọi chuyện khác hẳn. Cho một máy đếm chuyển sang trạng thái $\lvert D_+\rangle$ với chùm trên và sang $\lvert D_-\rangle$ với chùm dưới. Khi đó trạng thái của tất cả là
$$ \psi_+\,\lvert{+z}\rangle\,\lvert D_+\rangle + \psi_-\,\lvert{-z}\rangle\,\lvert D_-\rangle . $$ {#eq:spn-trace}
Trong giá trị trung bình của $S_x$, mỗi tích $\psi_+^*\psi_-$ bây giờ có thêm thừa số $\langle D_+\vert D_-\rangle$. Nếu máy đếm dùng được, hai trạng thái của nó trực giao. Khi đó thừa số này bằng không, và nó vẫn bằng không khi bạn nhập hai chùm lại. Muốn câu trả lời cũ trở về, bạn phải làm ngược lại cả máy đếm nữa. Nghĩa là mọi electron của nó, cùng tất cả ánh sáng và nhiệt mà nó đã toả ra.

Trên thực tế, không ai làm được việc đó. Vậy đây là cách hiểu trung thực của câu "nam châm đã đo spin". Nam châm gắn spin với đường đi. Phép đo chỉ xong khi đường đi đã gắn với nhiều vật khác đến mức không ai gỡ ra được nữa. Ranh giới ấy nằm chính xác ở đâu? Thiên nhiên có vẽ một ranh giới như thế không? Tập Q5 sẽ bàn đến các câu hỏi này.

::: check chk:spn-space
1. Một nguyên tử có $\psi_+ = 0{,}6\,\psi$ và $\psi_- = 0{,}8i\,\psi$, với cùng một hàm $\psi$ đã chuẩn hoá. Xác suất để spin hướng lên dọc theo $z$ là bao nhiêu? Nó có phụ thuộc vào vị trí không?
2. Tính cả spin, mức $n = 3$ của hiđrô có bao nhiêu trạng thái?
3. Hai bó sóng đã rời nhau hoàn toàn. Một người bạn nói: "Vậy bây giờ mỗi nguyên tử hoặc hướng lên hoặc hướng xuống." Thí nghiệm nào cho thấy nói như thế là quá lời?
:::
