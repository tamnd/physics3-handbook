---
title: Hai loại toán tử
source: content/Q3-advanced-quantum-mechanics/01-symmetry/02-sym-operators.md
source_hash: "52c7fda2"
translator: agent
reviewed_by: ""
---

Một phép biến đổi trạng thái cho một trạng thái mới ứng với mỗi trạng thái cũ. Ta muốn tính toán với nó, nên ta cần một toán tử. Phép thử thứ nhất ở mục trước nói rằng mọi xác suất phải giữ nguyên. Mục này giới thiệu hai loại toán tử làm được việc đó. Loại thứ nhất bạn đã quen. Loại thứ hai là một kẻ lạ mặt, và sau này nó sẽ cho đoạn phim chạy ngược.

## Hai dấu hiệu của một bảng unita

Phép quay, phép dời và bước thời gian được làm bằng các toán tử unita. Chúng không chỉ giữ độ lớn của mỗi tích trong mà giữ nguyên cả tích trong (@eq:brk-unitary):
$$ \langle\phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle . $$ {#eq:sym-unitary}
Nhìn vào một bảng số, bạn biết được nó có unita hay không. Hãy nhìn các cột. Cột $k$ là danh sách đi ra khi trạng thái cơ sở $k$ đi vào. Các trạng thái cơ sở có độ dài 1 và loại trừ nhau, và những gì đi ra cũng phải như vậy. Vậy một bảng unita có hai dấu hiệu:

- *Độ dài.* Trong mỗi cột, tổng bình phương các độ lớn bằng 1.
- *Góc vuông.* Lấy hai cột khác nhau, đặt dấu sao vào các số của cột thứ nhất, rồi nhân từng số với nhau. Tổng các tích bằng không.

Hai dấu hiệu này cũng là đủ. Mỗi danh sách là một tổng các trạng thái cơ sở, $\lvert\psi\rangle = \sum_k\psi_k\lvert k\rangle$, và toán tử là tuyến tính. Vậy tích trong của hai danh sách đã biến đổi là một tổng hai lớp gồm các tích trong của các cột. Theo hai dấu hiệu, chỉ còn lại những số hạng có hai cột trùng nhau, và chúng cho $\sum_k\phi_k^*\psi_k$. Đó là tích trong cũ.

@fig:sym-table cho thấy một bảng unita gồm các số phức, vẽ thành những chiếc kim. Nhân các kim của hai cột với nhau, ta được ba chiếc kim chỉ theo ba hướng. Nối đuôi nhau, chúng khép thành một tam giác, nên tổng của chúng bằng không. Bạn sẽ gặp lại bảng này ở Mục 4.

::: figure fig:sym-table {fig=q3-01-table width=1}
Một bảng unita. (a) Mỗi vòng tròn chứa một số, vẽ thành một chiếc kim. Cả chín số đều có độ lớn $1/\sqrt3 = 0{,}577$. (b) Các tích của cột thứ hai và cột thứ ba, với dấu sao ở cột thứ hai. Ba kim khép thành một tam giác, và tổng của chúng bằng không.
:::

::: example ex:sym-unitary (Ma trận này có unita không?)
Hai dụng cụ tác dụng lên một spin một nửa. Người ta nói rằng các bảng số của chúng là
$$ \hat{A} = \begin{pmatrix} 0.6 & 0.8 \\ 0.8 & 0.6 \end{pmatrix} , \qquad \hat{B} = \begin{pmatrix} 0.6 & 0.8i \\ 0.8i & 0.6 \end{pmatrix} . $$
Cả hai có thể cùng đúng không?

*Độ dài.* Trong mỗi cột của cả bốn cột, hai bình phương là 0,36 và 0,64, cộng lại bằng 1. Cả bốn đều qua.

*Góc vuông của $\hat{A}$.* Các tích là $0{,}6 \times 0{,}8$ và $0{,}8 \times 0{,}6$, tổng là 0,96. Đáng lẽ nó phải bằng không. Vậy $\hat{A}$ không unita. Nó sẽ biến $\lvert{+z}\rangle$ và $\lvert{-z}\rangle$ thành hai trạng thái mà bạn khó lòng phân biệt được. Xác suất nhầm trạng thái này với trạng thái kia sẽ là $0{,}96^2 = 0{,}92$, trong khi trước đó nó bằng 0.

*Góc vuông của $\hat{B}$.* Cột thứ nhất là $(0{,}6;\ 0{,}8i)$. Với dấu sao, nó là $(0{,}6;\ -0{,}8i)$. Các tích với cột thứ hai là $0{,}6 \times 0{,}8i$ và $-0{,}8i \times 0{,}6$, tổng bằng không. $\hat{B}$ là unita.

*Đọc kết quả.* Hãy so $\hat{B}$ với @eq:spn-turn. Nó là một phép quay quanh trục $x$ với $\cos\frac{\alpha}{2} = 0{,}6$ và $-\sin\frac{\alpha}{2} = 0{,}8$, nên $\alpha = -106{,}3°$. Bảng thứ nhất có cùng các độ lớn với bảng thứ hai. Thứ cứu bảng thứ hai chính là chữ $i$.
:::

Hai toán tử unita làm liên tiếp lại là unita, vì mỗi toán tử đều giữ mọi tích trong. Và mỗi toán tử unita đều có phép làm ngược lại, đó là $\hat{U}^\dagger$ của nó.

## Dấu sao

Đây là một phép biến đổi khác. Hãy viết trạng thái thành một danh sách trong một cơ sở nào đó, rồi đặt dấu sao vào mọi con số. Ta gọi toán tử này là $\hat{K}$, và tên của nó là *phép liên hợp phức*:
$$ \hat{K}\,(\psi_1, \psi_2, \ldots) = (\psi_1^*, \psi_2^*, \ldots) . $$ {#eq:sym-star}
Bây giờ hãy nhìn một tích trong. Trong $\sum_k\phi_k^*\psi_k$, mỗi số nhận dấu sao của mình, nên cả tích trong cũng nhận dấu sao:
$$ \langle\phi'\vert\psi'\rangle = \langle\phi\vert\psi\rangle^* . $$ {#eq:sym-antiunitary}
Một số và liên hợp của nó có cùng độ lớn. Vậy mọi xác suất giữ nguyên, và $\hat{K}$ vượt qua phép thử thứ nhất.

Nhưng nó không phải là một bảng số. Giả sử có một bảng cho nó. Các danh sách $(1, 0)$ và $(0, 1)$ là số thực, và $\hat{K}$ để yên chúng. Vậy bảng ấy phải có các cột $(1, 0)$ và $(0, 1)$, và nó sẽ để yên *mọi* danh sách. Nhưng $\hat{K}$ biến $(1, i)$ thành $(1, -i)$. Quy tắc bị vỡ ở đây là quy tắc về thừa số. Một toán tử tuyến tính cho một con số đi qua, còn $\hat{K}$ gắn dấu sao cho nó:
$$ \hat{K}\,(c\,\lvert\psi\rangle) = c^*\,\hat{K}\,\lvert\psi\rangle . $$ {#eq:sym-antilinear}
Với phép cộng thì không có gì thay đổi. Một toán tử theo quy tắc thừa số này được gọi là *phản tuyến tính*.

::: example ex:sym-wave (Dấu sao trên một sóng chạy)
Một electron chạy sang phải. Hàm sóng của nó là $\psi(x) = g(x)\,e^{ikx}$, trong đó $g$ là một hình chuông thực và rộng quanh $x = 0$, còn $k = \qty{50}{nm^{-1}}$. $\hat{K}$ biến nó thành gì?

*Trước.* Động lượng vào khoảng $p = \hbar k$. Vận tốc là $\hbar k/m_\mathrm{e} = \qty{5.8e6}{m/s}$, và năng lượng là $\hbar^2k^2/2m_\mathrm{e} = \qty{95}{eV}$.

*Sau.* Hàm $\psi^*(x) = g(x)\,e^{-ikx}$ có động lượng $-\hbar k$. Mật độ trong cả hai trường hợp đều là $g^2$. Vậy electron ở đúng chỗ cũ, với năng lượng cũ và tốc độ cũ, nhưng nó chạy sang trái.

*Đọc kết quả.* Trên danh sách các giá trị $\psi(x)$, dấu sao để yên vị trí và quay ngược chuyển động, @fig:sym-conjugate. Đó là cảnh một đoạn phim cho thấy khi chạy ngược. Một hàm sóng thực, như trạng thái cơ bản của chiếc hộp, thì không thay đổi gì. Nó không có chuyển động nào để quay ngược.
:::

::: figure fig:sym-conjugate {fig=q3-01-conjugate width=1}
Một sóng và liên hợp của nó. Mỗi kim cho thấy số $\psi(x)$ ở một chỗ. (a) Trong $e^{ikx}$, đi từ chỗ này sang chỗ kế tiếp, kim quay sang trái, và sóng chạy sang phải. (b) Khi mỗi số có dấu sao, kim quay sang phải, và sóng chạy sang trái. Phần nằm ngang của các kim, tức là phần thực, ở hai hàng như nhau.
:::

Ở đây có một cái bẫy. $\hat{K}$ đặt dấu sao vào các số của một danh sách, mà danh sách thì phụ thuộc vào cơ sở. Với spin trong cơ sở $\lvert{\pm z}\rangle$, trạng thái $\lvert{+y}\rangle$ là danh sách $(1, i)/\sqrt2$, và dấu sao biến nó thành $\lvert{-y}\rangle$. Bây giờ hãy lấy cơ sở $\lvert{\pm y}\rangle$. Ở đó cùng trạng thái ấy là danh sách $(1, 0)$, và dấu sao không làm gì cả. Vậy ai viết $\hat{K}$ thì phải nói rõ là trong cơ sở nào. Trong sách này, nếu không nói gì thêm, đó là cơ sở $\lvert{\pm z}\rangle$ với spin và các vị trí $x$ với hàm sóng.

## Toán tử phản unita

Một toán tử gọi là *phản unita* nếu nó phản tuyến tính và đặt dấu sao vào mọi tích trong, như trong @eq:sym-antiunitary. Phép liên hợp phức là toán tử đơn giản nhất thuộc loại này. Còn bao nhiêu toán tử khác? Bạn có thể viết ra tất cả cùng một lúc.

::: derivation der:sym-star-table (Dấu sao trước, bảng số sau)
Cho $\hat{A}$ là một toán tử phản unita bất kì. Hãy xét toán tử $\hat{U} = \hat{A}\hat{K}$. Nó đặt dấu sao vào danh sách trước, rồi để $\hat{A}$ tác dụng.

*Thừa số.* Một thừa số $c$ thành $c^*$ khi qua $\hat{K}$, rồi lại thành $c$ khi qua $\hat{A}$. Vậy $\hat{U}$ là tuyến tính, và nó có một bảng số.

*Tích trong.* Một tích trong nhận hai dấu sao, mà hai dấu sao thì như không có dấu nào. Vậy $\hat{U}$ giữ nguyên mọi tích trong, và nó là unita.

*Trở về với $\hat{A}$.* Làm $\hat{K}$ hai lần thì như không làm gì, $\hat{K}\hat{K} = 1$. Vậy $\hat{U}\hat{K} = \hat{A}\hat{K}\hat{K} = \hat{A}$.
:::

Vậy mọi toán tử phản unita đều có dạng
$$ \hat{A} = \hat{U}\hat{K} . $$ {#eq:sym-star-table}
Đặt dấu sao vào danh sách, rồi nhân nó với một bảng unita. Không còn cách nào khác.

Chứng minh trên cũng cho thấy hai loại kết hợp với nhau thế nào. Chúng cư xử như hai dấu $+$ và $-$. Hai toán tử unita làm liên tiếp là unita. Một toán tử unita với một toán tử phản unita là phản unita. Hai toán tử phản unita làm liên tiếp là *unita*, vì hai dấu sao triệt tiêu nhau.

Điều này có một hệ quả cho phòng thí nghiệm. Dù một dụng cụ làm gì với một trạng thái, nó cũng làm việc đó theo dòng thời gian, mà phương trình Schrödinger thì tuyến tính theo trạng thái. Vậy một dụng cụ tác dụng bằng một toán tử unita, miễn là nó không để lại dấu vết gì của trạng thái ở nơi khác. Không dụng cụ nào đặt được dấu sao vào một trạng thái chưa biết. Một toán tử phản unita vẫn có thể ứng với một đối xứng. Nó so sánh hai trạng thái mà bạn chuẩn bị bằng hai cách khác nhau. Chẳng hạn một electron chạy sang phải, còn electron kia chạy sang trái.

Một lời cảnh báo về cách viết. Bra và ket bình đẳng với nhau ở hai bên một toán tử tuyến tính, nhưng ở hai bên $\hat{K}$ thì không. Vậy hãy chỉ cho toán tử phản unita tác dụng lên một ket, ở bên phải nó, rồi sau đó mới lấy tích trong.

::: check chk:sym-operators
1. Bảng có các hàng $(1, 1)/\sqrt2$ và $(i, -i)/\sqrt2$ có unita không?
2. Một spin có danh sách $(0{,}6;\ 0{,}8i)$ trong cơ sở $\lvert{\pm z}\rangle$. Nó chỉ theo hướng nào trước khi $\hat{K}$ tác dụng, và theo hướng nào sau đó?
3. $\hat{A}$ và $\hat{B}$ là phản unita, còn $\hat{U}$ là unita. $\hat{A}\hat{U}$, $\hat{A}\hat{U}\hat{B}$ và $\hat{A}\hat{A}\hat{A}$ thuộc loại nào?
:::
