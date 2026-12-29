---
title: Những quan niệm sai
source: content/Q2-quantum-mechanics/01-the-wave-function/11-wfn-misconceptions.md
source_hash: "56cc04bc"
translator: agent
reviewed_by: ""
---

Những ý sai này nghe có lí, và ý nào cũng có một phần đúng. Với mỗi ý, hãy tự nói xem nó sai ở đâu trước khi đọc tiếp.

::: misconception mis:wfn-other-slit (Electron đi qua một khe, và khe kia không ảnh hưởng gì đến nó)
Nếu vậy thì số đếm của hai khe phải cộng lại, như cát chảy từ hai cái phễu. Ở chỗ tối đầu tiên, tổng ấy là 1,92, trong khi thí nghiệm gần như không thấy gì (@tbl:wfn-three-places). Khe kia có ảnh hưởng đến từng electron. Điều này không chứng minh rằng electron đi qua cả hai khe. Theo cách hiểu sóng dẫn đường, nó đi qua một khe, còn việc khe kia mở hay đóng quyết định hình dạng của sóng dẫn đường cho nó (@sec:wfn-meaning). Cái sai là nửa sau của câu nói.
:::

::: misconception mis:wfn-more-slits (Mở thêm khe thứ hai thì chỗ nào cũng có nhiều hạt hơn)
Tính tổng cộng thì có nhiều hạt hơn. Nhưng ở những chỗ tối, khe thứ hai lấy đi gần hết số hạt mà khe thứ nhất vốn gửi đến đó. Bạn thấy điều này trong bài thực hành: chữ thập tối đi khi khe thứ hai mở ra (@lab:wfn-two-slits). Tính trên trọn một khoảng vân thì phần mất và phần được bù nhau, và trung bình bằng tổng của hai khe.
:::

::: misconception mis:wfn-charge-cloud ($\Psi$ là một đám mây điện tích đập vào màn)
Một đám mây sẽ đập vào cả màn cùng lúc, và mỗi phần của màn nhận một phần nhỏ của điện tích. Máy dò lại thấy khác: mỗi electron cho một chấm, với toàn bộ điện tích, ở một chỗ (@fig:wfn-dots). Đám mây cho biết các chấm của nhiều electron phân bố ra sao. Các nhà hoá học vẽ những đám mây như thế cho nguyên tử, và họ làm đúng, miễn là bạn hiểu chúng là mật độ xác suất (@sec:wfn-density).
:::

::: misconception mis:wfn-probability-value ($|\Psi|^2$ là xác suất để hạt ở vị trí $x$)
Xác suất để hạt ở đúng một điểm thì bằng không. $|\Psi|^2$ là xác suất trên mỗi đơn vị độ dài, và nó trở thành xác suất khi bạn nhân nó với một độ dài (@eq:wfn-density trong @sec:wfn-density). Giá trị bằng số của nó phụ thuộc vào đơn vị. Mật độ $\qty{10}{nm^-1}$ cũng chính là $\qty{1e10}{m^-1}$, và cả hai đều không phải là một xác suất lớn hơn 1.
:::

::: misconception mis:wfn-mean-place (Electron thường được tìm thấy nhất ở $\langle x \rangle$)
Chỗ có xác suất lớn nhất là chỗ mật độ lớn nhất. Còn trung bình là chỗ mật độ giữ được thăng bằng. Phía sau hai khe, trung bình nằm ở phần vách giữa chúng, nơi không bao giờ tìm thấy electron nào (@fig:wfn-two-humps, @sec:wfn-expectation). Bó sóng tách đôi ở ngọn đồi có trung bình nằm gần ngọn đồi, còn hai nửa của nó đều ở xa (@fig:wfn-hill).
:::

::: misconception mis:wfn-mean-in-time ($\langle x \rangle$ là trung bình theo thời gian của một electron)
Hãy đo một electron hai lần, lần thứ hai ngay sau lần thứ nhất: bạn thấy nó ở cùng một chỗ. Trung bình của những kết quả như vậy không phải là $\langle x \rangle$. Giá trị kì vọng là trung bình trên nhiều electron được chuẩn bị giống nhau, mỗi electron đo một lần (@sec:wfn-expectation). Nó có thể thay đổi theo thời gian, như với các neutron đang rơi, và khi đó mỗi thời điểm có một trung bình riêng.
:::

::: misconception mis:wfn-phase-useless (Chỉ có $|\Psi|^2$ là đáng kể, nên pha không có tác dụng gì)
Một pha chung cho cả sóng thì không có tác dụng gì. Một pha thay đổi từ chỗ này sang chỗ khác thì có tác dụng lớn. Nó làm dịch các vân trên màn (@fig:wfn-phase-shift), và nó mang dòng xác suất cùng động lượng (@sec:wfn-current và @sec:wfn-momentum). Hai sóng có thể có cùng mật độ vào lúc này mà chạy ngược chiều nhau. Chỉ một lát sau, mật độ của chúng đã khác nhau.
:::
