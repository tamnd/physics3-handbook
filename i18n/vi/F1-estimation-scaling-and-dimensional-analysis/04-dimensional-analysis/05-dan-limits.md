---
title: "Điều phương pháp không cho được"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/05-dan-limits.md
source_hash: "22efdbd4"
translator: agent:f1
reviewed_by: ""
---

Phân tích thứ nguyên đã cho dạng của bảy định luật trong chương này với vài dòng đại số. Phương pháp có những giới hạn, và người dùng phương pháp phải biết chúng.

## Hằng số

Phương pháp không bao giờ tìm được số thuần túy $C$. Trong chương này các hằng số là $2\pi$ cho con lắc và quỹ đạo, $\sqrt{1.40}$ cho âm thanh, 1 cho sợi dây và $1/\sqrt{2\pi}$ cho sóng trọng lực. Phần lớn chúng nằm giữa 0,3 và 10, nên một ước lượng với $C = 1$ thường có đúng bậc độ lớn. Nhưng ước lượng đó có thể sai một thừa số 6, như với con lắc. Để có $C$, hãy đo nó một lần, như trong @ex:dan-pendulum-constant, hoặc giải phương trình chuyển động. Tỉ số của hai trường hợp không cần $C$.

## Một hàm của một số thuần túy

Một số thuần túy trong danh sách có thể có mặt theo bất kì cách nào. Biên độ $\theta_0$ của con lắc đi vào @eq:dan-pendulum dưới dạng một hàm $f(\theta_0)$ mà phương pháp không cho được. Phương trình chuyển động cho hàm này, và @fig:dan-amplitude vẽ nó. Ở 10°, chu kì dài hơn 0,19 % so với giới hạn dao động nhỏ, và ở 90° nó dài hơn 18 %. Phương pháp chỉ nói rằng chu kì của một con lắc có độ dài bất kì tăng theo biên độ theo cùng một cách.

::: figure fig:dan-amplitude {fig=f1-04-amplitude width=0.8}
Chu kì của một con lắc chia cho chu kì của nó khi dao động nhỏ, theo biên độ $\theta_0$, lấy từ phương trình chuyển động. Đường cong là hàm $f(\theta_0)$ của @eq:dan-pendulum chia cho $2\pi$. Dưới khoảng 20°, nó nằm ngang trong phạm vi một phần trăm.
:::

Hai đại lượng cùng thứ nguyên trong danh sách cũng cho một số thuần túy. Một con lắc có quả nặng là một quả cầu lớn bán kính $r$ thì có hai độ dài $L$ và $r$. Khi đó $T = \sqrt{L/g}\, f(r/L)$, và phương pháp không tìm được $f$. Mỗi đại lượng thêm vào có một thứ nguyên đã có trong danh sách sẽ thêm một tỉ số như vậy. Chương 5 đếm các tỉ số này bằng định lí pi.

## Một đại lượng bị thiếu

Bỏ $g$ ra khỏi danh sách của con lắc, và phương pháp thất bại ngay. Từ $L$ và $m$ không có tích nào có thứ nguyên $\mathsf{T}$: phương trình cho $\mathsf{T}$ thành $0 = 1$. Một hệ không có nghiệm là dấu hiệu cho thấy danh sách thiếu một đại lượng.

Một đại lượng bị thiếu cũng có thể cho một định luật sai mà trông có vẻ đúng. Hãy xét sóng trên biển, và đặt sức căng bề mặt $\gamma_\mathrm{s}$ vào danh sách thay cho $g$. Phương pháp cho $v = C\sqrt{\gamma_\mathrm{s}/(\rho\lambda)}$, không có dấu hiệu nào của một lỗi. Nhưng định luật này nói rằng một con sóng lừng dài 100 m chậm hơn một gợn sóng dài 1 cm, và biển cho thấy điều ngược lại. Thứ nguyên kiểm tra được rằng một định luật là đồng nhất. Thứ nguyên không kiểm tra được rằng danh sách chứa đúng phần vật lí.

## Việc chọn danh sách

Vậy danh sách là nơi phần vật lí đi vào. Mỗi đại lượng trong danh sách là một khẳng định về cơ chế. Trọng lực kéo quả nặng trở lại, khối lượng của hành tinh không có vai trò gì, độ sâu của biển quá lớn để tính đến. Phương pháp biến các khẳng định này thành một định luật, và một thí nghiệm kiểm tra định luật đó. Khi định luật sai, một khẳng định đã sai. Đó là cách phương pháp giúp một nhà vật lí học hỏi: nó cho thấy một mô hình dự đoán điều gì trước khi biết lí thuyết đầy đủ.

::: check chk:dan-limits
1. Một học sinh đặt $L$, $m$ và $\theta_0$ vào danh sách cho chu kì của một con lắc. Phương pháp cho kết quả gì?
2. Hai quả cầu bán kính 1 cm và 5 cm treo trên các sợi chỉ dài 20 cm. Phương pháp có thể nói rằng cả hai có cùng $f(r/L)$ không? Hãy nêu lí do.
3. Một con lắc dao động với biên độ 90°. Dùng @fig:dan-amplitude để tìm thừa số $C$ trong $T = C\sqrt{L/g}$ cho con lắc đó.
:::
