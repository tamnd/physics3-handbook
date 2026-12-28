---
title: Phương trình Schrödinger dừng
source: content/Q2-quantum-mechanics/02-stationary-states/index.md
source_hash: "aa32d76f"
translator: agent
reviewed_by: ""
---

::: figure fig:sst-opening {fig=q2-02-opening width=1}
Ánh sáng mà các lớp gali arsenua hấp thụ ở $\qty{2}{K}$, với ba bề dày khác nhau. Mỗi vạch là một đỉnh hấp thụ, đặt ở năng lượng của một photon. Ở lớp dày, phía trên vạch này độ hấp thụ vẫn cao (vùng xám). Lớp mỏng hấp thụ ít hơn ở khoảng giữa các vạch, và hình bỏ qua phần đó. Các năng lượng được đọc từ một bản vẽ lại các đường cong của Dingle và các cộng sự [@dingle1974], chính xác đến khoảng $\qty{2}{meV}$.
:::

Năm 1974, Raymond Dingle, William Wiegmann và Charles Henry ở phòng thí nghiệm Bell chiếu ánh sáng qua các tinh thể gali arsenua [@dingle1974]. Ở một lớp dày $\qty{400}{nm}$, họ thấy đúng điều mà ai cũng chờ đợi. Tinh thể cho ánh sáng có năng lượng thấp đi qua. Từ một năng lượng rõ nét trở lên, nó hấp thụ hết.

Rồi họ làm các lớp mỏng đi. Một lớp $\qty{14}{nm}$ chỉ có khoảng một trăm mặt phẳng nguyên tử từ mặt này đến mặt kia. Hai bên nó là một tinh thể khác mà electron hầu như không vào được. Bây giờ lớp này hấp thụ mạnh nhất ở những năng lượng tách rời nhau, @fig:sst-opening. Ở lớp $\qty{21}{nm}$, các vạch nằm sát nhau hơn. Nguyên tử vẫn thế, ánh sáng vẫn thế. Chỉ có bề dày là thay đổi.

Một electron trong lớp như vậy là một hạt trong hộp. Nó có thể đi dọc theo lớp, nhưng theo bề dày thì nó bị nhốt giữa hai vách. Ở Chương 13, Q1 đã tìm ra rằng hạt trong hộp có những năng lượng tách rời nhau, và hộp hẹp thì năng lượng cao hơn. Các vạch trong hình đến từ những năng lượng ấy.

Mỗi năng lượng như thế thuộc về một trạng thái đứng yên. Khả năng tìm thấy electron tại một chỗ cho trước mãi mãi không đổi. Nhưng electron trong tinh thể có chuyển động, và electron trong nguyên tử cũng vậy. Đó là câu hỏi của chương này. Những trạng thái đứng yên làm ra chuyển động bằng cách nào?

Mục 1 cho thấy vì sao một trạng thái có một năng lượng thì không thể chuyển động (@sec:sst-one-energy). Mục 2 viết một trạng thái ban đầu bất kì thành tổng các trạng thái của hộp (@sec:sst-many-states). Mục 3 để cho tổng ấy chạy theo thời gian, và electron đi qua đi lại giữa hai vách (@sec:sst-motion). Mục 4 hạ các vách xuống một độ cao hữu hạn, rồi tìm các năng lượng bằng một đường tròn và một chiếc máy tính bỏ túi (@sec:sst-finite-well). Mục 5 dạy bạn phác hoạ hàm sóng từ hình dạng của thế năng, trước khi tính toán gì (@sec:sst-shape).

Phần lớn giếng thật không có công thức nào, và Mục 6 tìm các mức của chúng bằng một ma trận và một chương trình ngắn (@sec:sst-matrix). Mục 7 đặt hai giếng cạnh nhau, và electron đi từ giếng này sang giếng kia xuyên qua bức tường ở giữa (@sec:sst-double-well). Với những công cụ ấy, Mục 8 trở lại các lớp gali arsenua và tính các vạch của chúng (@sec:sst-quantum-wells). Trong bài thực hành, bạn làm một giếng đôi cho âm thanh từ hai cái ống (@lab:sst-double-pipe).

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được trong một trạng thái có một năng lượng, cái gì không đổi và cái gì quay;
- viết một trạng thái ban đầu thành tổng các trạng thái của hộp, mỗi năng lượng có một biên độ;
- tính chuyển động của tổng ấy, chu kì và năng lượng trung bình của nó;
- đoán được một phép đo năng lượng cho những kết quả nào, và mỗi kết quả thường gặp đến mức nào;
- đếm số trạng thái liên kết của một giếng hữu hạn trước khi giải, rồi tự tay tìm năng lượng của chúng;
- phác hoạ hàm sóng từ hình dạng của $U(x)$: các bước sóng, các đuôi và các nút;
- tìm các mức của một giếng bất kì bằng một cái lưới, và nói được bao nhiêu chữ số là đáng tin;
- tính độ tách của một giếng đôi, và thời gian một hạt cần để sang bên kia;
- tính ánh sáng mà một lớp tinh thể mỏng hấp thụ, và chỉ ra mô hình bỏ qua điều gì.

## Kiến thức cần có

Từ Q1, bạn cần phương trình Schrödinger và hạt trong hộp ở Chương 13, cùng các mức năng lượng của nguyên tử (@sec:bhr-bohr-model). Từ M2, bạn cần các mode của sợi dây (@sec:stw-string-modes), tổng của chúng (@sec:stw-fourier-series), phách (@sec:cpl-beats), và dãy vật nối nhau (@sec:chn-matrix). Về toán, bạn cần tích phân của tích hai hàm sin và phương trình $f'' = \pm k^2 f$. Từ chương trước, bạn cần mật độ xác suất, dòng xác suất và giá trị trung bình của năng lượng (@sec:wfn-momentum).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra lại chúng trong chương.

1. Một hộp được làm rộng gấp đôi. Những mức năng lượng cũ nào vẫn là mức của hộp mới?
2. Một electron ở trạng thái thấp nhất của một hộp. Bỗng một vách nhảy lùi ra, và hộp rộng gấp đôi. Năng lượng trung bình của electron giảm, tăng, hay giữ nguyên?
3. Một electron ở trong tổng của hai trạng thái thấp nhất của hộp, hai phần bằng nhau. Bạn đo năng lượng của nó. Bạn có thể được một giá trị nằm giữa hai mức không?
4. Một giếng có vách cao hữu hạn. Bạn làm cho nó nông dần. Ở độ sâu nào thì nó mất trạng thái liên kết cuối cùng?
5. Hạt có nhiều khả năng ở đâu hơn: nơi nó chuyển động nhanh, hay nơi nó chuyển động chậm?
6. Một electron bắt đầu ở giếng trái trong hai giếng giống nhau, với một bức tường mỏng ở giữa. Năng lượng của nó thấp hơn đỉnh tường. Sau một thời gian dài, nó ở đâu?
