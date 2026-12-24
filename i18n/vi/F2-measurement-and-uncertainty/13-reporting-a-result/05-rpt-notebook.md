---
title: Sổ ghi chép
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/05-rpt-notebook.md
source_hash: "3b91451b"
translator: agent
reviewed_by: ""
---

Một kết quả chỉ tốt bằng bản ghi đứng sau nó. Người muốn kiểm tra kết quả, hay chính bạn một năm sau, phải thấy đã đọc được gì và trong điều kiện nào. Họ cũng phải thấy mỗi số đọc đã được xử lí ra sao. Sổ ghi chép là bản ghi đó. Nó được viết trong lúc làm việc, chứ không phải viết lại sau đó theo trí nhớ.

## Những gì được ghi vào

@fig:rpt-notebook cho thấy một trang được viết cho Phần B của @sec:sys-amplitude-lab. Năm loại mục ghi làm cho một trang như thế có ích.

- *Ngày, nơi và điều kiện.* Ghi ngày và giờ, căn phòng, nhiệt độ và tên của dụng cụ. Một hiệu ứng trông như không quan trọng hôm nay có thể giải thích một kết quả lạ về sau. Với một giá trị của $g$, nơi đo cũng quan trọng, vì vĩ độ và độ cao của nó đặt ra giá trị đối chiếu của @sec:rpt-gravity-model.
- *Số đọc thô, đúng như đã đọc.* Ghi mỗi số đọc với đơn vị của nó trước mọi phép tính. Một giá trị trung bình không có số đọc nào đứng sau thì không bao giờ kiểm tra được. Một số đọc được đổi đơn vị trong đầu có thể sai mà không để lại dấu vết.
- *Lỗi, gạch đi và giữ lại.* Kẻ một đường qua mục ghi sai, để nó vẫn đọc được, và ghi lí do. Đừng tẩy nó hay xé trang đi. Một số đọc bị bỏ ra khỏi giá trị trung bình được đánh dấu như vậy, với lí do ghi ngay lúc đó, trước khi biết giá trị trung bình (@sec:sys-blind).
- *Mô hình và bảng ngân sách.* Ghi mô hình đo đúng như đã dùng, với giá trị và nguồn của mỗi đầu vào. Một bảng ngân sách thay đổi khi bạn hiểu thêm. Hãy giữ mọi phiên bản, kèm một chữ về điều đã thay đổi.
- *Tệp dữ liệu có phiên bản.* Một tệp số đọc được đặt tên có ngày của nó và không bao giờ bị ghi đè. Một bảng tính hay một chương trình biến số đọc thành kết quả được đánh số phiên bản. Sổ ghi chép nói phiên bản nào cho ra số nào.

::: figure fig:rpt-notebook {fig=f2-13-notebook width=1}
Một trang sổ ghi chép cho Phần B của @sec:sys-amplitude-lab, với các số đọc mô phỏng của Chương 12 và một lần rơi bịa ra bị gạch đi. Trang ghi ngày, nơi và điều kiện, mười thời gian rơi đúng như đã đọc, giá trị trung bình và độ tản của chúng, mô hình của thời gian mà điện thoại đọc, và tên các tệp dữ liệu. Các ghi chú bên phải nói mỗi phần của trang dùng để làm gì.
:::

## Vì sao điều đó đáng công

Các bộ dữ liệu của cuốn sách này theo cùng những quy tắc ấy. Mỗi bộ nằm trong một thư mục của `data/` với tệp đúng như khi được tải về, tổng kiểm tra của nó, và một bản trích do một chương trình mà ai cũng chạy lại được tạo ra. Vì thế mọi con số được in ra đều lần ngược được về một tệp. Bài thực hành của Chương 12 dùng lại được các lần rơi của Chương 8 chỉ vì chúng đã được giữ đúng như đã đọc.

Sổ ghi chép cũng ngăn một lỗi lặng lẽ, là quyết định giữ gì sau khi đã thấy kết quả. Khi quy tắc loại một số đọc được viết ra trước khi biết giá trị trung bình, giá trị trung bình không lái được nó. Trang của @fig:rpt-notebook nói vì sao lần rơi thứ tư được làm lại, trên cùng dòng và vào cùng lúc.

::: check chk:rpt-notebook
1. Một sinh viên chỉ ghi vào sổ giá trị trung bình của mười lần rơi, 451,2 ms. Hãy nêu hai điều mà về sau không ai kiểm tra được.
2. Vì sao một mục ghi sai được gạch bằng một đường thay vì bị tẩy đi?
3. Tuần trước một bảng tính cho $g = \qty{9.8222}{m/s^2}$, hôm nay nó cho 9,8215 m/s². Sổ ghi chép phải chứa gì để tìm ra lí do?
:::
