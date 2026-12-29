---
title: Tóm tắt
source: content/Q3-advanced-quantum-mechanics/01-symmetry/summary.md
source_hash: "adab7b61"
translator: agent
reviewed_by: ""
---

- Đối xứng là một phép biến đổi mọi trạng thái của một hệ mà không thí nghiệm nào bên trong nhận ra được. Nó phải được làm với tất cả những gì tham gia.
- Phép biến đổi phải vượt qua hai phép thử. Mọi xác suất $|\langle\phi\vert\psi\rangle|^2$ giữ nguyên (@eq:sym-test-one). Và biến đổi trước hay chờ trước cũng như nhau (@eq:sym-test-two).
- Định luật có đối xứng, còn từng trạng thái thì không bắt buộc. Trạng thái đã biến đổi cũng có thể có, và nó diễn biến như một bản sao đã biến đổi.
- Vòng ba nguyên tử giống nhau có sáu đối xứng: ba phép quay và ba cái gương (@fig:sym-ring). Thứ tự của chúng là quan trọng.
- Một bảng là unita nếu mỗi cột có độ dài 1 và các cột khác nhau vuông góc với nhau (@eq:sym-unitary). Khi xét góc, hãy đặt dấu sao vào cột thứ nhất trong hai cột.
- Phép liên hợp phức $\hat{K}$ đặt dấu sao vào mỗi số của một danh sách. Nó giữ mọi xác suất, nhưng không tuyến tính (@eq:sym-antilinear). Nó phụ thuộc vào cơ sở. Với hàm sóng $\psi(x)$, nó quay ngược chuyển động và để yên vị trí.
- Mỗi toán tử phản unita là một dấu sao rồi đến một bảng unita, $\hat{A} = \hat{U}\hat{K}$ (@eq:sym-star-table). Hai toán tử như thế làm liên tiếp là unita.
- Một dụng cụ tác dụng bằng một toán tử unita. Không dụng cụ nào đặt được dấu sao vào một trạng thái chưa biết, và không dụng cụ nào lật ngược được mọi spin (@ex:sym-opposite).
- Định lí Wigner: phép biến đổi giữ nguyên mọi xác suất thì hoặc unita, hoặc phản unita (@thm:sym-wigner). Với hai trạng thái, đó là một phép quay hoặc một cái gương của quả cầu các hướng.
- Phép biến đổi nào cắt được thành hai nửa bằng nhau thì là unita.
- Một bước nhỏ có dạng $1 - \frac{i}{\hbar}s\hat{G}$. Phần tử sinh $\hat{G}$ là Hermite, nên nó là một đại lượng bạn đo được (@eq:sym-small, @tbl:sym-generators).
- Nhiều bước nhỏ làm thành một bước lớn, $\hat{U}(s) = e^{-is\hat{G}/\hbar}$ (@eq:sym-finite). Với phép dời, đó là chuỗi Taylor.
- $\hat{U}(s)$ giao hoán với $\hat{H}$ với mọi $s$ đúng khi $\hat{G}$ giao hoán với $\hat{H}$. Vậy một đối xứng có bước nhỏ và một đại lượng bảo toàn là cùng một khẳng định (@eq:sym-noether).
- Trạng thái đã biến đổi có cùng năng lượng (@eq:sym-shared). Nếu nó là một trạng thái mới, mức có suy biến. Trong vòng nguyên tử, hai chiều chạy có chung năng lượng $+A$ (@eq:sym-ring-levels).
- Phép nghịch đảo đưa $\mathbf{r}$ đến $-\mathbf{r}$. Toán tử $\hat{\Pi}$ của nó là unita, vì $\hat{x}$ và $\hat{p}$ đều đổi dấu còn $[\hat{x}, \hat{p}] = i\hbar$ giữ nguyên.
- $\mathbf{L}$, $\mathbf{S}$ và $\mathbf{B}$ không quay ngược trong phép nghịch đảo. Chúng là vectơ trục (@tbl:sym-parity).
- Tích trong $\langle a\rvert\,\hat{O}\,\lvert b\rangle$ bằng không nếu nó có một số lẻ các thừa số lẻ (@eq:sym-parity-rule).
- Sắp xếp cơ sở theo tính chẵn lẻ, và bảng của $\hat{H}$ tách thành hai khối (@fig:sym-blocks).
- Một trạng thái có tính chẵn lẻ xác định thì không có lưỡng cực điện.
- Một định luật có đối xứng nào đó hay không là câu hỏi dành cho thí nghiệm. Phân rã của coban không có cái gương.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert\psi'\rangle$ | trạng thái sau một phép biến đổi | @sec:sym-what |
| $\hat{R}$, $\hat{M}_3$ | phép quay vòng nguyên tử đi $120°$, cái gương để yên nguyên tử 3 | @sec:sym-what |
| $\hat{U}$ | một toán tử unita | @sec:sym-operators |
| $\hat{K}$ | phép liên hợp phức trong một cơ sở cố định | @sec:sym-operators |
| $\hat{A}$ | một toán tử phản unita | @sec:sym-operators |
| $\hat{U}(s)$, $s$ | một họ biến đổi, độ lớn của bước | @sec:sym-steps |
| $\hat{G}$, $g$ | phần tử sinh của một họ, một giá trị của nó | @sec:sym-steps |
| $\hat{T}(b)$ | phép dời một đoạn dài $b$ | @sec:sym-steps |
| $A$, $\varepsilon$ | biên độ của bước sang nguyên tử bên cạnh, năng lượng thêm của nguyên tử 1 | @sec:sym-steps |
| $\lvert k\rangle$, $E_k$ | một trạng thái chạy quanh vòng, năng lượng của nó | @sec:sym-steps |
| $\hat{\Pi}$ | toán tử chẵn lẻ | @sec:sym-parity |
| $\pi_a$, $\pi_O$ | dấu của một trạng thái và của một đại lượng trong phép nghịch đảo | @sec:sym-parity |
