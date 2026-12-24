---
title: Báo cáo một kết quả
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/index.md
source_hash: "6d5c6d76"
translator: agent
reviewed_by: ""
---

::: figure fig:rpt-opening {fig=f2-13-opening width=1}
Năm cách viết giá trị của $g$ từ bài thực hành của Chương 12, có ước lượng 9,822150 m/s² với $u_\mathrm{c} = \qty{0.014313}{m/s^2}$. Bên trái là mỗi phát biểu như nó được viết. Bên phải là điều nó nói trên một trục từ 9,78 đến 9,86 m/s². (a) Giá trị không có độ bất định, một chấm trơ trọi. (b) Mọi chữ số của máy tính, lại là một chấm. (c) Một thanh $\pm 0{,}01$ mà người đọc không thể diễn giải, vì phát biểu không nói 0,01 là gì. (d) Độ bất định mở rộng không có hệ số phủ, nên thanh không có xác suất nào được nêu. (e) Phát biểu đầy đủ, với $U$, $k = 2$ và xác suất phủ khoảng 95 phần trăm, cùng kết quả đó theo cách viết gọn.
:::

Bài thực hành của Chương 12 kết thúc với một con số, $g = \qty{9.822150}{m/s^2}$, và một độ bất định chuẩn, $\qty{0.014313}{m/s^2}$. Cả hai đều chưa phải là một kết quả mà người khác có thể dùng. Người đọc cần biết độ bất định có nghĩa gì và những chữ số nào mang thông tin. Họ cũng cần một khoảng có nhiều khả năng chứa giá trị, cùng với xác suất của nó. @fig:rpt-opening cho thấy năm cách viết cùng một phép đo, và chỉ cách cuối cùng trả lời được cả ba câu hỏi.

Một độ bất định chuẩn là một độ lệch chuẩn. Khoảng $\pm u$ chứa giá trị với xác suất khoảng 68 phần trăm, và chỉ khi đầu ra gần với phân bố chuẩn. Phần lớn người dùng muốn một xác suất cao hơn, thường là 95 phần trăm. GUM cho một khoảng như thế qua **độ bất định mở rộng** $U = k\,u_\mathrm{c}$, trong đó $k$ là hệ số phủ [@jcgm2008gum]. Giá trị $k$ đúng phụ thuộc vào hình dạng của đầu ra và vào mức độ mà chính $u_\mathrm{c}$ được biết rõ. Các chữ số của báo cáo cũng phụ thuộc vào điều đó, vì một độ bất định mà bản thân nó bất định tới một phần tư thì chẳng cần đến chữ số thứ ba.

Chúng ta bắt đầu với độ bất định mở rộng và các điều kiện để $k = 2$ cho khoảng 95 phần trăm. Sau đó là số bậc tự do của cả một bảng ngân sách và hệ số $t$ mà chúng chọn. Tiếp theo là các quy tắc về chữ số, cách viết gọn của CODATA và tác hại của việc làm tròn quá sớm. Phần cuối của nửa này nói về đồ thị, và điều mà các thanh sai số cho thấy và không cho thấy. Nửa sau của chương viết sổ ghi chép của một phép đo và xây dựng mô hình trọng lực chuẩn của Trái Đất. Sau đó nó báo cáo cột mốc của cuốn sách so với mô hình đó.

## Mục tiêu

Sau chương này bạn có thể:

- lập một độ bất định mở rộng $U = k\,u_\mathrm{c}$, và nêu xác suất phủ mà nó mang cùng các điều kiện để xác suất đó đúng;
- tìm số bậc tự do hiệu dụng của một bảng ngân sách bằng công thức Welch-Satterthwaite, và chọn hệ số phủ từ phân bố $t$;
- làm tròn một độ bất định tới hai chữ số có nghĩa và làm tròn giá trị cho khớp, viết một kết quả theo cách viết gọn, và giữ mọi chữ số trong các bước trung gian;
- vẽ một đồ thị có các thanh sai số nói rõ chúng là gì, và đánh giá hai kết quả bằng $\zeta$ chứ không bằng việc các thanh của chúng có chồng lên nhau hay không;
- giữ một sổ ghi chép mà từ đó người khác kiểm tra được một kết quả: các điều kiện, các số đọc thô, các lỗi bị gạch đi, mô hình và các phiên bản của các tệp;
- tìm trọng lực chuẩn ở một vĩ độ và một độ cao, và báo cáo một giá trị $g$ đo được với bảng ngân sách cuối cùng của nó, độ bất định mở rộng của nó được kiểm tra bằng mô phỏng, và $\zeta$ của nó so với mô hình.

## Bạn đã sẵn sàng chưa?

Chương này dùng độ bất định chuẩn tổng hợp (@sec:bdg-combining), phân bố $t$ (@sec:dis-gaussian), khoảng phủ của một mô phỏng (@sec:mcp-coverage) và tính tương thích của hai kết quả (@sec:cmb-two-results). Hãy thử các câu hỏi.

::: check chk:rpt-ready
1. Một bảng ngân sách có ba đầu vào độc lập với các đóng góp vào $u_\mathrm{c}$ là 0,3; 0,4 và 1,2 mm. Tìm $u_\mathrm{c}$. (@sec:bdg-combining)
2. Năm số đọc với sai số Gauss cho một giá trị trung bình $\bar{q}$ và độ bất định chuẩn $s(\bar{q})$. Với xác suất bao nhiêu thì $\bar{q} \pm 2s(\bar{q})$ chứa giá trị trung bình $\mu$? (@sec:dis-gaussian)
3. Một mô phỏng cho $10^6$ giá trị của một đầu ra. Làm thế nào để tìm khoảng phủ 95 phần trăm đối xứng theo xác suất? (@sec:mcp-coverage)
4. Hai kết quả của $g$ là $\qty{9.81}{m/s^2}$ và $\qty{9.86}{m/s^2}$, mỗi kết quả có $u = \qty{0.02}{m/s^2}$, và chúng không chung đầu vào nào. Chúng có tương thích không? (@sec:cmb-two-results)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. (1) Một khoảng $\pm 2u_\mathrm{c}$ có luôn chứa giá trị với xác suất 95 phần trăm không? (2) Một độ bất định chuẩn ra khỏi máy tính là 0,014312944 m/s². Bạn nên in bao nhiêu chữ số của nó? (3) Hai kết quả được vẽ với các thanh bằng một độ bất định chuẩn, và các thanh không chồng lên nhau. Hai kết quả có mâu thuẫn không? (4) Giá trị $g$ của bạn khớp với trọng lực chuẩn ở thành phố của bạn. Điều đó có cho thấy bảng ngân sách của bạn là đúng không? @sec:rpt-expanded, @sec:rpt-rounding, @sec:rpt-plots và @sec:rpt-milestone-lab đưa ra câu trả lời, và @exr:rpt-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
