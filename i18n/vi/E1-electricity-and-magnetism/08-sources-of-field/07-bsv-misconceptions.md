---
title: Các quan niệm sai
source: content/E1-electricity-and-magnetism/08-sources-of-field/07-bsv-misconceptions.md
source_hash: "1f4385fa"
translator: agent:e1ch08
reviewed_by: ""
---

Có năm cách hiểu sai thường gặp về nguồn của từ trường, kể cả ở những sinh viên giải được các bài toán của chương này. Mỗi cách hiểu sai dưới đây đi kèm với bằng chứng bác bỏ nó.

::: misconception mis:bsv-lines-end-on-poles (Các đường sức bắt đầu ở cực bắc và kết thúc ở cực nam)
Các đường sức của $\mathbf{B}$ không có đầu mút, vì $\nabla\cdot\mathbf{B} = 0$ (@eq:bsv-div-b trong @sec:bsv-differential). Bên ngoài một thanh nam châm chúng đi từ đầu bắc đến đầu nam, và bên trong nam châm chúng đi tiếp từ đầu nam đến đầu bắc và khép kín, giống như các đường sức của một ống dây ngắn (@fig:bsv-magnet-cut). Các đường sức của $\mathbf{E}$ bắt đầu và kết thúc ở các điện tích; các đường sức của $\mathbf{B}$ không có điện tích nào để bắt đầu.
:::

::: misconception mis:bsv-field-in-front (Một dòng điện chỉ tạo ra từ trường ở phía trước nó)
Từ trường của một phần tử dòng điện lớn nhất theo hướng vuông góc với phần tử và bằng không ngay phía trước và ngay phía sau nó, @eq:bsv-law (@sec:bsv-biot-savart). Một dây dẫn tạo ra từ trường ở khắp xung quanh nó, theo các đường tròn. La bàn của Oersted nằm dưới dây, tức là ở bên cạnh dòng điện chứ không ở phía trước nó, và kim đã quay.
:::

::: misconception mis:bsv-ampere-only-symmetric (Định luật Ampère chỉ đúng cho các dòng điện đối xứng)
Định luật đúng cho mọi dòng điện không đổi và mọi đường cong kín (@law:bsv-ampere). Chỉ cần sự đối xứng để dùng nó tìm từ trường, vì khi đó ta đưa được $B$ ra ngoài tích phân. Không có sự đối xứng, định luật vẫn đúng; chỉ là tự nó không cho ra $B$ (@fig:bsv-symmetry-fails, @sec:bsv-ampere).
:::

::: misconception mis:bsv-solenoid-radius (Một ống dây rộng hơn có từ trường bên trong yếu hơn)
Từ trường bên trong một ống dây dài là $\mu_0 n I$ (@eq:bsv-solenoid, @sec:bsv-ampere), không có bán kính trong đó. Một vòng dây rộng ở xa trục hơn, nhưng nó cũng dài hơn, và hai tác dụng này bù trừ nhau. Chỉ số vòng trên mỗi mét và dòng điện là quan trọng. Từ trường của một vòng dây đơn tại tâm của nó thì giảm theo bán kính, vì ở đó số vòng là cố định, chứ không phải số vòng trên mỗi mét.
:::

::: misconception mis:bsv-parallel-repel (Các dòng điện song song đẩy nhau, như các điện tích cùng dấu)
Các dòng điện cùng chiều hút nhau, và các dòng điện ngược chiều đẩy nhau (@sec:bsv-parallel-wires). Quy tắc này ngược với quy tắc cho các điện tích. Đây không phải là lực đẩy giữa những thứ giống nhau: từ trường của một dòng điện tác dụng lên các điện tích chuyển động của dòng điện kia, với lực $I\mathbf{L}\times\mathbf{B}$.
:::
