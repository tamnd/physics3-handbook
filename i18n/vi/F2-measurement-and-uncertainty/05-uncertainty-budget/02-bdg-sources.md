---
title: Tìm các nguồn
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/02-bdg-sources.md
source_hash: "bfe6bc99"
translator: agent
reviewed_by: ""
---

Một bảng tổng hợp chỉ có thể chứa các nguồn mà bạn đã nghĩ tới. GUM liệt kê các nguồn thường gặp. Đầu tiên là một định nghĩa chưa đầy đủ của đại lượng đo và cách bạn thực hiện nó. Tiếp theo là các điều kiện của môi trường xung quanh, việc một người đọc một dụng cụ, và độ phân giải của dụng cụ. GUM thêm giá trị của các chuẩn và các hằng số, các phép gần đúng của phương pháp, và độ tản của các số đọc lặp lại [@jcgm2008gum]. Để kiểm tra rằng không thiếu nguồn nào, hãy vẽ chúng ra.

## Sơ đồ nhân quả

Một sơ đồ nhân quả có kết quả ở đầu một xương sống, và một nhánh cho mỗi nhóm nguyên nhân (@fig:bdg-fishbone). Hình dạng của nó cho nó tên gọi thứ hai, sơ đồ xương cá. Năm nhóm bao quát phần lớn các phép đo:

- *dụng cụ*: độ phân giải, phép hiệu chuẩn hoặc cấp của nó, đồng hồ của nó;
- *phương pháp*: mô hình và các phép gần đúng của nó, cách lấy các số đọc;
- *đối tượng*: cái được đo, và nó khớp với mô hình đến đâu;
- *môi trường*: nhiệt độ, không khí, rung động, ánh sáng;
- *con người*: việc đọc các thang đo, việc chọn chỗ đặt một vạch.

Trên mỗi nhánh, hãy viết mọi nguyên nhân mà bạn gọi tên được, rồi hỏi với mỗi nguyên nhân nó có thể lớn đến đâu. Với con lắc điện thoại, sơ đồ có mười tám nguyên nhân.

::: figure fig:bdg-fishbone {fig=f2-05-fishbone width=1}
Một sơ đồ nhân quả của con lắc điện thoại. Xương sống kết thúc ở $g$. Năm nhánh mang các nguyên nhân. Dụng cụ: cấp của thước dây, việc đọc thước dây, đồng hồ, việc lấy mẫu của con quay hồi chuyển. Phương pháp: biên độ, kích thước của điện thoại, không khí, điểm treo, sự tắt dần. Đối tượng: khối tâm, hình dạng của điện thoại, khối lượng của sợi chỉ, độ giãn của sợi chỉ. Môi trường: nhiệt độ của thước dây, các luồng gió lùa, thủy triều. Con người: việc đọc các đầu của sợi chỉ, việc thả cho con lắc dao động.
:::

## Bốn cách xử lí một nguồn

Mỗi nguyên nhân trên sơ đồ kết thúc ở một trong bốn chỗ.

*Nó đi vào mô hình.* Biên độ, kích thước của điện thoại và không khí làm $g$ thay đổi vài phần nghìn, nên chúng là các đầu vào của @eq:bdg-pendulum-model. Các nguyên nhân khác đi vào như các số hạng trong độ bất định của một đầu vào. Cấp và việc đọc thước dây thuộc về $u(\ell)$, còn đồng hồ và việc lấy mẫu thuộc về $u(T)$.

*Phương pháp loại bỏ nó.* Trọng lượng của điện thoại làm sợi chỉ giãn ra, nhưng nếu bạn đọc $\ell$ trong khi điện thoại đang treo, độ giãn đã nằm trong số đọc. Một sợi chỉ buộc quanh một cái móc quay quanh một điểm nào đó trên đường cong của móc. Một sợi chỉ kẹp dưới một cuốn sách nặng ở một cạnh sắc quay quanh cạnh đó.

*Nó được đánh giá và thấy là nhỏ.* Sợi chỉ của bài thực hành có khối lượng gần 0,07 g, so với 190 g của điện thoại trong túi. Tính đến nó sẽ làm $g$ giảm 0,0007 m/s², bằng một phần hai mươi tám độ bất định tổng hợp cuối cùng của @sec:bdg-pendulum-lab. Một thước dây thép ấm hơn 20 °C một lượng 5 K đọc $\ell$ thiếu 0,006 phần trăm, làm $g$ dịch đi 0,0005 m/s². Sự tắt dần do không khí làm chu kì dài thêm khoảng một phần $10^6$, và thủy triều làm $g$ thay đổi tới khoảng 3 phần $10^7$.

*Nó chưa thể được đánh giá.* Một chiếc điện thoại xoắn trên sợi chỉ, hoặc dao động theo một đường elip, làm chu kì thay đổi một lượng mà chương này không tính được. Một nguồn như thế là lí do để thay đổi phương pháp, không phải để bỏ qua nó. Hãy thả điện thoại từ trạng thái đứng yên trong một mặt phẳng, quan sát dao động, và làm lại nếu nó xoắn.

Nhỏ là nhỏ đến đâu? Các bình phương cộng lại (@sec:bdg-combining). Vì vậy một số hạng bằng một phần năm độ bất định chuẩn tổng hợp làm nó tăng 2 phần trăm, và một số hạng bằng một phần mười làm nó tăng 0,5 phần trăm. Một nguồn đã được chỉ ra là nhỏ hơn một phần mười $u_\mathrm{c}$ có thể nằm ngoài mô hình. Con số của nó được ghi vào hồ sơ, để người đọc có thể kiểm tra sự lựa chọn đó. Sợi chỉ và nhiệt độ của thước dây qua được phép thử này; thủy triều qua được nó với một hệ số hơn 500.

Danh sách trên sơ đồ không bao giờ đầy đủ. Một bảng tổng hợp nêu những gì đã được xem xét, để một nguồn bị thiếu có thể được tìm ra sau này. Lịch sử của các hằng số, trong Chương 12, phần lớn là lịch sử của các nguồn mà chưa ai vẽ ra.

::: check chk:bdg-sources
1. Xếp các nguyên nhân "đồng hồ của điện thoại", "vị trí của khối tâm" và "việc thả cho con lắc dao động" vào năm nhóm của @fig:bdg-fishbone.
2. Vì sao độ giãn của sợi chỉ không cần một đầu vào riêng trong @eq:bdg-pendulum-model?
3. Một nguồn làm một kết quả thay đổi một phần tư độ bất định chuẩn tổng hợp của nó. Tính đến nó làm $u_\mathrm{c}$ tăng bao nhiêu phần trăm?
:::
