---
title: Hàm Lagrange
source: content/M3-analytical-mechanics/02-the-lagrangian/index.md
source_hash: "e9fe2ef9"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:lag-opening {fig=m3-02-opening width=1}
Một con lắc kép gồm hai thước giống nhau, tính bằng máy. (a) Thả ở góc nhỏ, nó dao động êm; các thước được vẽ sau những khoảng thời gian bằng nhau, và đầu dưới vạch nên một dải hẹp. (b) Thả khi cả hai thước ở $90^\circ$, nó xoay tít và lộn nhào; đường cong là quỹ đạo của đầu dưới trong sáu giây.
:::

Treo một cái thước vào một cái đinh qua lỗ ở một đầu, rồi treo cái thước thứ hai vào đầu dưới của thước thứ nhất bằng một cái chốt, sao cho cả hai quay tự do. Kéo đầu dưới lệch sang bên một chút rồi thả. Hai thước dao động cùng nhau, theo một kiểu lặp lại (@fig:lag-opening, a). Bây giờ nâng cả hai thước sang ngang, bằng với đinh, rồi thả. Thước dưới xoay vọt qua đỉnh, dừng lại, quay ngược, và không bao giờ lặp lại đường đi của nó (@fig:lag-opening, b).

Bạn thử tìm phương trình chuyển động của đồ chơi này bằng các định luật Newton. Mỗi thước cần một phương trình lực và một phương trình mômen. Chốt đẩy lên cả hai thước bằng một lực luôn đổi độ lớn và hướng. Đinh cũng đẩy lên thước trên. Vậy là có sáu phương trình, và bốn trong các ẩn là những lực bạn không cần. Chương 1 đã loại các lực như thế bằng nguyên lí d'Alembert, nhưng vẫn cần gia tốc của từng hạt. Liệu có một quy trình cho phương trình chuyển động của mọi hệ cơ học, chỉ qua vài dòng đại số?

Có, và Lagrange công bố nó năm 1788. Công thức cần hai hàm vô hướng của các tọa độ suy rộng và tốc độ biến thiên của chúng: động năng $K$ và thế năng $U$. Hiệu của chúng là hàm Lagrange, và mỗi tọa độ cho một phương trình suy ra từ hàm này bằng phép lấy đạo hàm. Không có phản lực liên kết nào xuất hiện, không vectơ nào phải phân tích, và có thể chọn bất kì tọa độ nào phù hợp với các liên kết.

Chương này suy ra công thức từ @eq:cns-dalembert-q, rồi dùng nó cho những hệ mà các định luật Newton làm cho dài dòng: máy Atwood có ròng rọc nặng, con lắc trên giá trượt, con lắc kép bằng thước, và hạt cườm trên vòng quay. Mỗi kết quả được đối chiếu với một trường hợp bạn đã biết. Các mục sau lấy lại phản lực liên kết khi bạn cần, bằng nhân tử Lagrange, và thêm ma sát cùng lực dẫn động, vốn không đến từ thế năng nào. Bài thí nghiệm quay phim con lắc kép bằng thước và so sánh nó với các phương trình.

Chương này dùng các tọa độ suy rộng và động năng của Chương 1 (@sec:cns-generalized-coordinates), nguyên lí d'Alembert (@sec:cns-dalembert), các mode chuẩn của M2, Chương 4, và thế năng li tâm của M1, Chương 13.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra phương trình Lagrange từ nguyên lí d'Alembert, cho các liên kết holonom và các lực đến từ một thế năng;
- viết hàm Lagrange của một hệ trong vài dòng, và tìm phương trình chuyển động của nó: con lắc, hạt cườm trên dây, máy Atwood có ròng rọc nặng, con lắc trên giá chuyển động, con lắc kép;
- xử lí một liên kết chuyển động, và tìm các vị trí cân bằng của hạt cườm trên vòng quay từ thế năng hiệu dụng của nó;
- tìm phản lực liên kết bằng nhân tử Lagrange khi cần;
- thêm các lực không đến từ thế năng nào, bằng lực suy rộng và hàm hao tán Rayleigh;
- quay phim và theo dõi một con lắc kép, rồi so sánh nó với các phương trình Lagrange ở góc nhỏ và góc lớn.

## Bạn đã sẵn sàng?

Chương này dùng đạo hàm riêng, động năng theo tọa độ suy rộng, chuyển động quay quanh một trục cố định và các mode chuẩn. Bạn hãy thử các câu hỏi. Nếu sai một câu, bạn đọc lại @sec:cns-generalized-coordinates, M1, Chương 8 (@eq:rotational-kinetic-energy và @eq:parallel-axis) hoặc M2, Chương 4 (@eq:cpl-det), hoặc phần về đạo hàm riêng của math3:N2.

::: check chk:lag-ready
1. Cho $f(x, v) = \tfrac12 m v^2 x^2$. Tìm $\partial f/\partial v$ và $\partial f/\partial x$. Sau đó cho $x$ và $v$ phụ thuộc $t$, và tìm $\mathrm{d}f/\mathrm{d}t$ bằng quy tắc dây chuyền.
2. Một hạt cườm trượt trên một vòng bán kính $R$, ở góc $\theta$ tính từ đáy. Viết động năng và thế năng của nó, với $U = 0$ ở độ cao của tâm.
3. Một thanh đồng chất khối lượng $m$, chiều dài $l$ quay quanh một đầu với tốc độ góc $\omega$. Dùng @eq:i-rod-centre và @eq:parallel-axis để tìm động năng của nó.
4. Hai vật \qty{1.0}{kg} nằm giữa ba lò xo \qty{100}{N/m} xếp thành hàng, hai đầu gắn cố định. Dùng @eq:cpl-det để tìm hai tần số góc riêng của chúng.
5. Một hạt cườm quay cùng một vòng với tốc độ góc không đổi $\Omega$ quanh một trục thẳng đứng, cách trục một khoảng $\rho$. Nó chuyển động nhanh bao nhiêu? Thế năng li tâm của nó theo @eq:centrifugal-potential là bao nhiêu?
:::

## Dự đoán

::: figure fig:lag-predict {fig=m3-02-predict width=0.55}
Con lắc kép gồm hai thước giống nhau, treo đứng yên. Một ngón tay đẩy đầu dưới của thước dưới sang ngang.
:::

Trước khi đọc tiếp, bạn hãy nhìn @fig:lag-predict. Hai thước treo đứng yên, và bạn dùng ngón tay đẩy đầu dưới sang ngang. Mỗi thước bắt đầu quay theo chiều nào, và khớp nối giữa chúng chuyển động theo ngón tay, ngược lại, hay đứng yên? Bạn hãy ghi lại dự đoán và một lí do. @sec:lag-worked-systems trả lời nó trong hai dòng.
