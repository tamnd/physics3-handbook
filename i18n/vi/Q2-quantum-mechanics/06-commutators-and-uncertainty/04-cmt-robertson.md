---
title: Chứng minh cho hai đại lượng bất kì
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/04-cmt-robertson.md
source_hash: "1b67d37c"
translator: agent
reviewed_by: ""
---

Một giao hoán tử khác không thì cấm có cơ sở chung. Nhưng nó cấm đến mức nào? Nếu $A$ gần như xác định thì $B$ phải tản rộng bao nhiêu? Howard Robertson trả lời câu này vào năm 1929, trên hai trang giấy [@robertson1929]. Chứng minh của ông dùng một hình ảnh mà bạn đã biết, cái bóng của một mũi tên. Ta sẽ đi qua nó theo năm bước, và nhìn kĩ mỗi bước trước khi sang bước sau.

## Độ tản là một độ dài

Hãy lấy một photon có hướng $20°$ và tinh thể ở $0°$. Toán tử $\hat{A}$ đổi dấu thành phần thứ hai. Vậy $\hat{A}\,\lvert\psi\rangle$ là một mũi tên ở $-20°$, @fig:cmt-spread (a). Hãy tách nó thành hai phần, một phần dọc theo mũi tên cũ và một phần vuông góc với nó. Phần dọc theo $\lvert\psi\rangle$ là hình chiếu, $\langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle$, và đó là giá trị trung bình. Với photon của ta, nó bằng $\cos 40° = 0{,}77$.

Còn phần vuông góc? Nếu trạng thái cho kết quả chắc chắn, $\hat{A}$ chỉ kéo dài hay co ngắn mũi tên, và không có phần vuông góc nào. Vậy phần này phải có liên quan đến độ tản. Gọi nó là $\lvert f\rangle$:
$$ \lvert f\rangle = \bigl(\hat{A} - \langle A\rangle\bigr)\,\lvert\psi\rangle . $$ {#eq:cmt-rest}

::: derivation der:cmt-length (Bước 1: độ tản là độ dài của phần vuông góc)
Bình phương độ dài của $\lvert f\rangle$ là $\langle f\vert f\rangle$. $\hat{A}$ là Hermite và $\langle A\rangle$ là một số thực. Vậy theo @eq:brk-hermitian-bracket, dấu ngoặc có thể chuyển từ bra sang ket:
$$ \langle f\vert f\rangle = \langle\psi\rvert\,\bigl(\hat{A} - \langle A\rangle\bigr)^2\,\lvert\psi\rangle . $$
Đây là giá trị trung bình của $(A - \langle A\rangle)^2$. Lấy khoảng cách từ mỗi kết quả đến trung bình, bình phương lên, rồi lấy trung bình: đó là bình phương của độ tản, như trong @eq:wfn-spread. Vậy $\langle f\vert f\rangle = (\Delta A)^2$.
:::

Vậy một toán tử làm hai việc với một trạng thái. Nó cho giá trị trung bình ở dọc theo mũi tên, và độ tản ở phương vuông góc:
$$ \hat{A}\,\lvert\psi\rangle = \langle A\rangle\,\lvert\psi\rangle + \lvert f\rangle , \qquad \text{độ dài của } \lvert f\rangle \text{ là } \Delta A . $$ {#eq:cmt-split}
Với photon này, phần vuông góc có độ dài $\sin 40° = 0{,}64$. Hãy kiểm tra bằng chính các kết quả đo. Chúng là $+1$ và $-1$, nên trung bình của các bình phương là 1, và $\Delta A = \sqrt{1 - 0{,}77^2} = 0{,}64$.

::: figure fig:cmt-spread {fig=q2-06-spread width=1}
Trung bình và độ tản trong một hình vẽ. (a) Trạng thái $\lvert\psi\rangle$ của một photon ở $20°$, và mũi tên mà tinh thể ở $0°$ biến nó thành. Phần dọc theo $\lvert\psi\rangle$ là giá trị trung bình, và phần vuông góc là độ tản. (b) Bước 2: cái bóng của một mũi tên lên một mũi tên khác không bao giờ dài hơn chính mũi tên ấy. Nó chỉ dài bằng khi cả hai nằm trên một đường thẳng.
:::

## Hai mũi tên

Bây giờ lấy đại lượng thứ hai $B$. Nó cũng có một mũi tên như thế, $\lvert g\rangle = (\hat{B} - \langle B\rangle)\,\lvert\psi\rangle$, có độ dài $\Delta B$. Ta phải so tích của hai độ dài với một cái gì đó, và @fig:cmt-spread (b) cho thấy đó là gì.

*Bước 2: cái bóng không dài hơn mũi tên.* Ở @der:brk-cauchy, ta đã thấy tích trong của hai trạng thái có độ dài 1 không bao giờ lớn hơn 1. Hai mũi tên của ta thì có độ dài $\Delta A$ và $\Delta B$, và hai độ dài này đi ra phía trước làm thừa số. Vậy
$$ \Delta A\;\Delta B \ge \bigl|\langle f\vert g\rangle\bigr| . $$ {#eq:cmt-schwarz}
Đây là bất đẳng thức Cauchy và Schwarz (math3:A1, Chương 10). Dấu bằng xảy ra khi $\lvert f\rangle$ và $\lvert g\rangle$ nằm trên một đường thẳng, nghĩa là mũi tên này bằng một số nhân với mũi tên kia.

*Bước 3: một số phức không nhỏ hơn phần ảo của nó.* Viết $z$ thay cho $\langle f\vert g\rangle$. Hãy vẽ $z$ trong mặt phẳng số phức. $|z|$ là cạnh huyền của một tam giác vuông, còn phần ảo là một cạnh góc vuông. Trừ đi số có dấu sao, thì chỉ còn phần ảo, hai lần, cùng với một chữ $i$:
$$ |z| \ge |\operatorname{Im} z| = \tfrac12\,\bigl|z - z^*\bigr| . $$ {#eq:cmt-imaginary}

::: derivation der:cmt-robertson (Bước 4: hiệu ấy là giao hoán tử)
Viết đầy đủ $z$ với hai dấu ngoặc. Dấu ngoặc thứ nhất lại chuyển sang phía ket:
$$ z = \langle\psi\rvert\,\bigl(\hat{A} - \langle A\rangle\bigr)\bigl(\hat{B} - \langle B\rangle\bigr)\,\lvert\psi\rangle . $$
Nhân ra. Số hạng thứ nhất là trung bình của $\hat{A}\hat{B}$. Hai số hạng chéo mỗi số hạng là $-\langle A\rangle\langle B\rangle$, và số hạng cuối là $+\langle A\rangle\langle B\rangle$. Cộng lại
$$ z = \langle\hat{A}\hat{B}\rangle - \langle A\rangle\langle B\rangle . $$
Theo @eq:brk-swap, số $z$ có dấu sao là $\langle g\vert f\rangle$, tức là cùng biểu thức ấy với $A$ và $B$ đổi chỗ. Vậy $z^* = \langle\hat{B}\hat{A}\rangle - \langle A\rangle\langle B\rangle$. Trong hiệu, tích của hai trung bình mất đi:
$$ z - z^* = \langle\hat{A}\hat{B} - \hat{B}\hat{A}\rangle = \bigl\langle[\hat{A}, \hat{B}]\bigr\rangle . $$
:::

*Bước 5: ghép lại.* Hãy đọc các bước từ trên xuống dưới, @fig:cmt-proof, và bạn có kết quả.

::: theorem thm:cmt-robertson (Hệ thức bất định cho hai đại lượng quan sát được) {lean="none: Physlib has the relation with variance and covariance; the box for this handbook is not written yet"}
Chuẩn bị nhiều bản sao của một hệ ở cùng một trạng thái $\lvert\psi\rangle$. Đo $A$ trên một số bản và $B$ trên các bản còn lại. Độ tản của hai danh sách kết quả thoả mãn
$$ \Delta A\;\Delta B \ge \tfrac12\,\Bigl|\bigl\langle[\hat{A}, \hat{B}]\bigr\rangle\Bigr| . $$ {#eq:cmt-robertson}
:::

Với vị trí và động lượng, giao hoán tử là $i\hbar$. Giá trị trung bình của nó là $i\hbar$ ở mọi trạng thái, và vế phải bằng $\hbar/2$. Thế là @eq:wpk-heisenberg trở lại. Lần này ta không dùng đến sóng, cũng không dùng biến đổi Fourier. Toàn bộ hệ thức đến từ $[\hat{x}, \hat{p}] = i\hbar$ và từ việc cái bóng không dài hơn mũi tên của nó.

::: figure fig:cmt-proof {fig=q2-06-proof width=1}
Chứng minh dưới dạng một chiếc thang. Mỗi dòng không lớn hơn dòng nằm trên nó. Các số ở bên phải là hai ví dụ. Photon có các thành phần $(0{,}866;\ 0{,}5\,e^{i\varphi})$ với $\varphi = 60°$, còn $A$ và $B$ là các tinh thể ở $0°$ và $45°$. Chiếc hộp ở trạng thái thấp nhất, với $x$ và $p$, và các số của nó tính theo đơn vị $\hbar$.
:::

Hai cột số trong @fig:cmt-proof cho thấy một trạng thái bị mất ở chỗ nào. Trạng thái của hộp mất ở bước 2. Hai mũi tên $\lvert f\rangle$ và $\lvert g\rangle$ của nó không nằm trên một đường thẳng. Photon mất ở bước 3, vì số $z$ của nó có phần thực. Muốn có một trạng thái chạm tới giới hạn, bạn phải tránh cả hai chỗ mất này. Ta sẽ trở lại chuyện ấy.

## Các trạng thái thật gần giới hạn đến đâu?

Chứng minh cho biết không trạng thái nào có tích nhỏ hơn $\hbar/2$. Nó không nói một trạng thái bình thường nằm cao hơn bao nhiêu.

::: example ex:cmt-box-product (Các trạng thái của một chiếc hộp)
Tìm $\Delta x\,\Delta p$ cho trạng thái thứ $n$ của một chiếc hộp có bề rộng $a$.

*Vị trí.* @ex:wfn-box-mean có $\Delta x$ khi $n = 1$. Với $n$ bất kì, cũng những tích phân ấy cho
$$ \Delta x = a\sqrt{\frac{1}{12} - \frac{1}{2n^2\pi^2}} . $$

*Động lượng.* Hạt đi sang phải và sang trái với cơ hội ngang nhau, nên $\langle p\rangle = 0$. Mọi năng lượng của nó là động năng, $\langle p^2\rangle = 2mE_n$. Với $E_n = n^2\pi^2\hbar^2/(2ma^2)$, ta được $\Delta p = n\pi\hbar/a$.

*Tích.* Bề rộng $a$ mất đi:
$$ \Delta x\,\Delta p = \hbar\,\sqrt{\frac{n^2\pi^2}{12} - \frac12} . $$ {#eq:cmt-box}
Khi $n = 1$, nó bằng $0{,}568\,\hbar$, chỉ cao hơn giới hạn 14 %. Khi $n = 2$ nó bằng $1{,}67\,\hbar$, và khi $n = 3$ là $2{,}63\,\hbar$. Với $n$ lớn, nó tăng như $0{,}91\,n\hbar$.
:::

@fig:cmt-eight vẽ tám trạng thái. Hàm Gauss nằm đúng ở giới hạn, như ta đã biết từ @eq:wfn-gaussian-dp. Các trạng thái khác có một cái bướu cũng ở gần giới hạn, dù hình dạng khác nhau. Ngay cả một đỉnh nhọn cũng chỉ hơn 41 %. Một trạng thái chỉ đi xa giới hạn khi nó có nút, hoặc có hai phần tách rời. Vì vậy $\hbar/2$ là một ước lượng tốt cho trạng thái thấp nhất của hầu như mọi thứ, và Q1 đã dùng nó như thế cho nguyên tử.

::: figure fig:cmt-eight {fig=q2-06-eight width=1}
Tích các độ tản của tám hàm sóng, theo đơn vị $\hbar$. Đường đứt nét là giới hạn $\frac12$. Các công thức chỉ cho hình dạng, chưa chuẩn hoá.
:::

## Giới hạn có thể tuỳ thuộc trạng thái

Với vị trí và động lượng, vế phải của @eq:cmt-robertson là một con số cố định. Đó là ngoại lệ. Nói chung giao hoán tử là một toán tử, và giá trị trung bình của nó thay đổi từ trạng thái này sang trạng thái khác.

Hãy lấy lại hai tinh thể ở $0°$ và $45°$. Theo @eq:cmt-circle, giới hạn là $|\langle C\rangle|$, và $C$ hỏi ánh sáng quay theo chiều nào. Ánh sáng có hướng cố định thì không quay chút nào. Với một photon như thế, $\langle C\rangle = 0$, và hệ thức chỉ nói rằng $\Delta A\,\Delta B$ không âm. Điều ấy thì ta đã biết từ trước.

Hãy theo dõi photon có các thành phần $(0{,}866;\ 0{,}5\,e^{i\varphi})$. Khi $\varphi = 0$, nó có hướng $30°$. Khi $\varphi$ tăng, hai phần của trường lệch nhịp nhau, và ánh sáng quay ngày một nhiều hơn. @fig:cmt-photon vẽ tích các độ tản và giới hạn. Tại $\varphi = 0$, giới hạn bằng không mà tích thì không. Tại $\varphi = 90°$, chúng bằng nhau.

::: figure fig:cmt-photon {fig=q2-06-photon width=0.85}
Hai vế của hệ thức bất định cho các tinh thể ở $0°$ và $45°$. Photon có các thành phần $(0{,}866;\ 0{,}5\,e^{i\varphi})$. Đường liền là tích $\Delta A\,\Delta B$, còn đường đứt nét là giới hạn $\frac12|\langle[\hat{A}, \hat{B}]\rangle|$.
:::

Thế còn một photon có hướng $0°$? $\Delta A$ của nó bằng không, nên tích bằng không. Nhưng $\Delta B = 1$, lớn hết mức có thể. Tích bằng không không có nghĩa là cả hai đại lượng đều xác định. Có thể chỉ một đại lượng là xác định, và hệ thức không nói gì về đại lượng kia. Với những cặp như thế, nên xét tổng các bình phương thì hơn, và @exr:cmt-sum-of-squares làm việc đó.

## Hệ thức nói gì, và không nói gì

Chứng minh vừa rồi không dùng một dụng cụ nào. Không có ánh sáng nào hích hạt, không có bàn tay nào run. Trong đó chỉ có một trạng thái và hai toán tử. Vậy $\Delta A$ và $\Delta B$ là tính chất của trạng thái. Chúng là độ tản mạn trong hai danh sách kết quả dài, mỗi kết quả lấy từ một bản sao mới của hệ. Hệ thức không cấm bạn đo một vị trí với sai số nhỏ tuỳ thích. Nó nói rằng không có cách chuẩn bị các bản sao nào làm cho cả hai danh sách cùng hẹp.

Một phép đo $A$ làm gì với các kết quả về sau của $B$ lại là một câu hỏi khác. Nó có những hệ thức riêng, và chúng trẻ hơn. @thm:cmt-robertson nói về trạng thái, không nói về những điều ấy.

::: check chk:cmt-robertson
1. Một photon ở trạng thái $\lvert\mathrm{C}_+\rangle$. Tìm $\Delta A$ và $\Delta B$ cho các tinh thể ở $0°$ và $45°$, rồi so tích với giới hạn.
2. Ở bước nào của chứng minh ta dùng đến việc $\hat{A}$ và $\hat{B}$ là Hermite?
3. Hai đại lượng có $[\hat{A}, \hat{B}] = 0$. Hệ thức nói gì? Cả hai có nhất thiết phải xác định không?
:::
