---
title: Trị riêng
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/index.md
source_hash: "2bef8c9a"
translator: agent
reviewed_by: ""
---

::: figure fig:eig-opening {fig=f3-11-opening width=1 interactive=tower-modes}
Một tòa tháp ba tầng bằng đất nặn trên hai cột thước kẻ, mỗi tầng \qty{0.200}{kg}, mỗi tầng cột có độ cứng \qty{800}{N/m} đối với một lực đẩy ngang. (a) Một cú đẩy vào tầng thấp nhất làm tầng trên cùng chuyển động hỗn loạn, là tổng của ba chuyển động. (b) Ba chuyển động đó, các mode của tòa tháp, mỗi mode có dạng và tần số riêng: \qty{4.48}{Hz}, \qty{12.55}{Hz} và \qty{18.14}{Hz}. Trong mỗi mode, mọi tầng chuyển động với cùng một tần số, với các độ lớn do dạng của mode quy định.
:::

Đẩy chân một tòa tháp bằng thước kẻ rồi thả ra. Tầng trên cùng rung lắc hỗn loạn, không theo một chu kì duy nhất nào, như trong @fig:eig-opening (a). Quay phim lại, bạn sẽ thấy mỗi lần đẩy nó rung một kiểu. Thế nhưng tòa tháp có một vài chuyển động gọn gàng. Trong mỗi chuyển động đó, mọi tầng dao động với cùng một tần số, và tầng này luôn dịch chuyển gấp tầng kia một số lần không đổi. Chuyển động hỗn loạn là tổng của các chuyển động này. Làm sao tìm được những chuyển động gọn gàng ẩn trong đó?

Chúng ẩn trong một ma trận. Tòa tháp tuân theo $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, trong đó $\mathbf{x}$ gồm độ dịch chuyển ngang của các tầng, $\mathsf{M}$ chứa các khối lượng và $\mathsf{K}$ chứa các độ cứng. Khi các tầng có khối lượng bằng nhau, mỗi chuyển động gọn gàng là một dạng $\mathbf{a}$ mà ma trận $\mathsf{K}$ không làm quay: $\mathsf{K}\mathbf{a}$ nằm dọc theo $\mathbf{a}$. Vectơ $\mathbf{a}$ như vậy là một vectơ riêng của ma trận, và số lần ma trận kéo giãn nó là một trị riêng. Các trị riêng cho các tần số, và các vectơ riêng cho dạng của các mode.

Bạn đã gặp các mode của hai vật và của một chuỗi trong tập M2, Chương 4 và Chương 5. Ở đây bạn học phương pháp đứng sau chúng. Bạn sẽ tìm trị riêng và vectơ riêng của các ma trận nhỏ, rồi kiểm tra kết quả. Bạn cũng sẽ thấy vì sao một ma trận đối xứng luôn có các trị riêng thực và các vectơ riêng vuông góc với nhau. Sau đó, vẫn phương pháp ấy dùng được cho một tòa tháp, một phân tử cacbon điôxit và một tấm phẳng đang quay. Các chứng minh có trong Math 3.0, math3:A1, Chương 8 và Chương 12.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các trị riêng và vectơ riêng của một ma trận 2 × 2 và một ma trận 3 × 3, bằng tay và bằng máy tính;
- viết chuyển động của các dao động tử liên kết dưới dạng $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$, và tìm các mode chuẩn của chúng dưới dạng các vectơ riêng;
- chéo hóa một ma trận đối xứng, và viết mọi chuyển động thành tổng của các mode;
- kiểm tra các trị riêng bằng vết và định thức, và tìm các trục quán tính chính của một vật;
- đo ba tần số mode của một tòa tháp bằng thước kẻ trên video quay bằng điện thoại và so sánh chúng với các trị riêng, trong bài thực hành ở cuối chương.

## Bạn đã sẵn sàng chưa?

Chương này dùng ma trận như các phép biến đổi, định thức và ma trận chuyển vị (Chương 10), và dao động tử điều hòa đơn giản (M2, Chương 1). Nếu bạn trả lời sai một câu hỏi, hãy đọc phần được nêu sau câu hỏi đó.

::: check chk:eig-ready
1. Tìm $\mathsf{A}\mathbf{x}$ với $\mathsf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ và $\mathbf{x} = (1, -1)$. (Chương 10, ma trận như các phép biến đổi)
2. Tìm định thức của $\begin{pmatrix} 3 - \lambda & 2 \\ 2 & -\lambda \end{pmatrix}$ dưới dạng một đa thức theo $\lambda$. (Chương 10, định thức)
3. Tìm ma trận chuyển vị của $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, và tích vô hướng của $(1, 2)$ và $(2, -1)$. (Chương 10, ma trận chuyển vị)
4. Một vật \qty{0.50}{kg} treo trên một lò xo \qty{20}{N/m}. Tìm tần số góc và chu kì của nó. (M2, Chương 1)
5. Chứng tỏ rằng $x = A\cos(\omega t)$ là nghiệm của $m\ddot{x} = -kx$ khi $\omega^2 = k/m$. (M2, Chương 1)
:::

## Dự đoán

::: figure fig:eig-predict {fig=f3-11-predict width=1}
Hai xe giống nhau được nối với nhau và với hai bức tường bằng ba lò xo giống nhau, được thả từ trạng thái đứng yên theo ba cách. (A) Cả hai xe được kéo \qty{1}{cm} sang phải. (B) Xe trái được kéo \qty{1}{cm} sang trái và xe phải \qty{1}{cm} sang phải. (C) Xe trái được kéo \qty{1}{cm} sang phải, xe phải được giữ tại vị trí cân bằng.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:eig-predict. Trong ba cách thả, ở cách nào hai xe chuyển động với một tần số duy nhất mãi mãi, giữ nguyên dạng lúc bắt đầu? Ở cách thả nào chuyển động nhanh hơn, A hay B? Ở C, xe phải làm gì một lúc sau khi thả? @sec:eig-two-masses cho các câu trả lời.
