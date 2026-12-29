---
title: Không lời đoán nào quá thấp
source: content/Q2-quantum-mechanics/12-variational-and-wkb/01-vwk-bound.md
source_hash: "f4a4171e"
translator: agent
reviewed_by: ""
---

Ai đó cho bạn xem một hàm sóng của heli. Nó phức tạp, và phép tính với nó tốn nhiều tuần. Năng lượng trung bình tính ra là $-\qty{80}{eV}$. Bạn trả lời được ngay lập tức: trong đó có lỗi. Làm sao bạn biết điều ấy mà không cần nhìn vào một dòng nào?

## Trung bình của các mức

Hãy lấy một hàm sóng $\phi$ bất kì mà hạt có thể có. Nó không cần phải là nghiệm của phương trình nào cả. Chương 2 đã cho thấy điều gì xảy ra khi bạn đo năng lượng của nó. Mỗi lần đo cho một trong các mức $E_1, E_2, E_3, \dots$, và trạng thái quyết định mỗi mức xuất hiện thường xuyên đến đâu. Năng lượng trung bình là trung bình của các mức, với các phần ấy làm trọng số, @fig:vwk-balance.

::: figure fig:vwk-balance {fig=q2-12-balance width=1}
Các mức của một cái hộp, cùng với phần của mỗi mức trong hai lời đoán. Diện tích của đĩa cho biết độ lớn của phần. Mũi tên đánh dấu năng lượng trung bình, tức là điểm cân bằng của các đĩa. (a) Một lời đoán gần như chỉ gồm $\psi_1$. (b) Một lời đoán chứa nhiều trạng thái cao hơn. Không cách chọn đĩa nào đưa được mũi tên xuống dưới $E_1$.
:::

Hãy hình dung các mức là những cái móc ở các độ cao khác nhau trên tường, và các phần là những quả nặng treo ở đó. Năng lượng trung bình là độ cao của điểm cân bằng. Bạn được chuyển các quả nặng tuỳ ý, nhưng dưới $E_1$ không có cái móc nào. Vậy điểm cân bằng không bao giờ nằm dưới $E_1$ được. Nó nằm đúng ở $E_1$ chỉ khi toàn bộ trọng lượng treo trên cái móc thấp nhất.

Toàn bộ ý tưởng chỉ có thế. Cách tìm trạng thái cơ bản bằng những lời đoán gọi là **phương pháp biến phân**, vì bạn làm lời đoán biến đổi và theo dõi năng lượng.

::: theorem thm:vwk-bound (Không lời đoán nào quá thấp) {lean="none: a target of the Lean list of Q2 for a finite matrix, not written yet"}
Gọi $E_1$ là mức thấp nhất của toán tử năng lượng $\hat{H}$. Với mọi trạng thái $\phi$ mà hạt có thể có,
$$ \langle E\rangle = \frac{\langle\phi\rvert\hat{H}\lvert\phi\rangle}{\langle\phi|\phi\rangle} \ge E_1 . $$ {#eq:vwk-bound}
Hai vế bằng nhau chỉ khi $\phi$ là một trạng thái cơ bản.
:::

::: derivation der:vwk-bound (Tổng theo các trạng thái)
*Viết lời đoán thành một tổng.* Các trạng thái $\psi_n$ của bài toán là một hệ đầy đủ, nên $\phi = \sum_n c_n\psi_n$. Bạn không biết các $\psi_n$ và các $c_n$. Chỉ cần chúng tồn tại là đủ.

*Chuẩn.* Các trạng thái là trực chuẩn, nên $\langle\phi|\phi\rangle = \sum_n|c_n|^2$. Số này có thể khác 1, vì ta không đòi hỏi $\phi$ phải được chuẩn hoá.

*Năng lượng.* Theo @eq:sst-energy-mean, tử số là $\sum_n|c_n|^2E_n$.

*So sánh.* Mỗi $E_n$ ít nhất cũng lớn bằng $E_1$. Thay mỗi $E_n$ bằng $E_1$, và tổng nhỏ đi hoặc giữ nguyên:
$$ \sum_n|c_n|^2E_n \ge E_1\sum_n|c_n|^2 . $$
Chia cho chuẩn, và bạn có @eq:vwk-bound. Hai vế bằng nhau chỉ khi mọi $c_n$ có $E_n > E_1$ đều bằng không.
:::

Mẫu số trong @eq:vwk-bound là món quà cho người lười. Bạn được bỏ đi thừa số đứng trước lời đoán, và phân số không thay đổi.

Bây giờ đã có câu trả lời cho người khách với $-\qty{80}{eV}$. Mức thật là $-\qty{79.0}{eV}$, và không hàm sóng nào có năng lượng trung bình thấp hơn thế. Hàm ấy có khéo đến đâu cũng không đổi được điều này.

## Sai số nhỏ trở thành tí hon

Định lí cho biết bạn đang ở phía nào. Nó không cho biết bạn đang ở gần đến đâu. Muốn biết điều ấy, hãy nhìn một lời đoán gần như đúng. Nó gồm trạng thái cơ bản thật và một phần sai nhỏ:
$$ \phi = \psi_1 + \delta\,\chi . $$ {#eq:vwk-small-error}
Ở đây $\chi$ là một hỗn hợp đã chuẩn hoá của các trạng thái cao hơn, và $\delta$ là một số nhỏ, tức biên độ của sai số. Gọi $E_\chi$ là năng lượng trung bình của riêng $\chi$. Hai thành phần trực giao với nhau, nên các phần của chúng là $1$ và $\delta^2$, trước khi bạn chia cho chuẩn:
$$ \langle E\rangle = \frac{E_1 + \delta^2E_\chi}{1 + \delta^2} = E_1 + \frac{\delta^2}{1 + \delta^2}\,(E_\chi - E_1) . $$ {#eq:vwk-squared}
Sai số của trạng thái là $\delta$, còn sai số của năng lượng đi theo $\delta^2$. Vì thế một lời đoán kém vẫn cho năng lượng tốt.

::: example ex:vwk-squared (Mười phần trăm của trạng thái sai)
Trong một cái hộp, ai đó lấy $\phi = \psi_1 + 0{,}1\,\psi_2$ làm trạng thái cơ bản. Sai số của năng lượng lớn bao nhiêu? Nếu phần sai là $0{,}1\,\psi_3$ thì sao?

*Trạng thái 2.* $E_2 = 4E_1$, nên $\langle E\rangle = E_1\,(1 + 0{,}01 \times 4)/1{,}01 = 1{,}030\,E_1$. Sai số là 3,0 phần trăm.

*Trạng thái 3.* $E_3 = 9E_1$, nên $\langle E\rangle = E_1\,(1 + 0{,}09)/1{,}01 = 1{,}079\,E_1$. Sai số là 7,9 phần trăm.

*Sai số giảm một nửa.* Với $0{,}05\,\psi_2$, năng lượng là $1{,}0075\,E_1$. Biên độ còn một nửa thì sai số chỉ còn một phần tư.

*Đọc kết quả.* Phép bình phương có lợi cho ta, nhưng thừa số $E_\chi - E_1$ lại chống lại ta. Một phần sai có năng lượng cao thì đắt hơn. Những nếp nhăn mịn trong lời đoán rất tốn kém, vì chúng chứa các trạng thái có bước sóng ngắn.
:::

::: figure fig:vwk-bowl {fig=q2-12-bowl width=1}
Năng lượng trung bình của $\psi_1 + \delta\,\psi_2$ và của $\psi_1 + \delta\,\psi_3$ trong một cái hộp. Quanh trạng thái thật, năng lượng có hình một cái bát. Đáy bát phẳng, nên một sai số nhỏ của trạng thái hầu như không nâng năng lượng lên.
:::

@fig:vwk-bowl cho thấy cùng điều ấy bằng hình vẽ. Từ trạng thái thật, đi theo bất cứ hướng nào thì năng lượng cũng tăng. Ở đáy, cái bát phẳng. Bạn đã gặp điều này ở Chương 11, từ phía bên kia. Ở đó, một thay đổi của trạng thái không làm hại gì đến năng lượng ở bậc một (@thm:ptb-first).

## Lật ngược lại

Nếu biết mức kế tiếp, bạn còn đọc được từ năng lượng xem *trạng thái* tốt đến đâu. Phần của trạng thái cơ bản trong lời đoán là $P_1 = |c_1|^2$, với lời đoán đã chuẩn hoá. Toàn bộ phần còn lại, $1 - P_1$, nằm ở $E_2$ hoặc cao hơn. Vậy năng lượng trung bình ít nhất bằng $P_1E_1 + (1 - P_1)E_2$, và
$$ 1 - P_1 \le \frac{\langle E\rangle - E_1}{E_2 - E_1} . $$ {#eq:vwk-share}
Giả sử một lời đoán trong hộp có năng lượng cao hơn giá trị thật 3 phần trăm. Khi đó phần sai chiếm nhiều nhất là $0{,}03/3 = 0{,}01$. Lời đoán có $\psi_2$ trong @ex:vwk-squared nằm đúng ở giới hạn này.

## Phương pháp không cho biết điều gì

Phương pháp này thật thà, nhưng nó không trả lời mọi câu hỏi.

- *Sự thật còn cách bao xa?* Năng lượng của một lời đoán là một giới hạn trên, chỉ có thế. Nếu không biết $E_1$, bạn không biết sai số. Bạn chỉ có thể thử một lời đoán tốt hơn rồi xem nó hạ xuống thêm bao nhiêu.
- *Các giá trị trung bình khác.* Phép bình phương chỉ bảo vệ năng lượng. Một khoảng cách trung bình hay một mật độ có sai số đi theo chính $\delta$. Vậy một năng lượng tốt không chứng tỏ hàm sóng tốt.
- *Các trạng thái kích thích.* Một lời đoán cho mức thứ hai có thể chìm xuống tận mức thứ nhất. Có một lối thoát. Nếu một tính đối xứng cấm lời đoán chứa bất cứ phần nào của $\psi_1$, cái móc thấp nhất biến mất, và cái móc kế tiếp thế chỗ nó. Trong một cái hộp, một lời đoán phản đối xứng là an toàn cho mức 2.

::: check chk:vwk-bound
1. Một lời đoán cho trạng thái cơ bản có năng lượng trung bình $\qty{-12.9}{eV}$. Lời đoán thứ hai có $\qty{-12.4}{eV}$. Cái nào gần năng lượng thật hơn? Nó có nhất thiết phải có hàm sóng tốt hơn không?
2. Một lời đoán cho cái hộp là $\phi = \psi_1 + 0{,}2\,\psi_2$. Hãy tìm năng lượng trung bình của nó theo đơn vị $E_1$, và kiểm tra @eq:vwk-share.
3. Ai đó đo năng lượng của một hạt duy nhất ở trạng thái $\phi$ và được một giá trị thấp hơn năng lượng trung bình $\langle E\rangle$. Điều này có trái với định lí không?
:::
