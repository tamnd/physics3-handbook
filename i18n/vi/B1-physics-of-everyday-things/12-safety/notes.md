---
title: Ghi chú
source: content/B1-physics-of-everyday-things/12-safety/notes.md
source_hash: "9afe6f47"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Versace và chỉ số chấn thương đầu.** Vào những năm 1960, nguy cơ cho đầu trong một vụ va chạm được tính bằng chỉ số mức độ nghiêm trọng của Charles Gadd. Đó là tích phân của gia tốc lũy thừa 2,5 trên cả xung. Năm 1971, tại Hội nghị Va chạm Ô tô Stapp, John Versace xem xét lại chỉ số đó. Ông đề xuất tìm cửa sổ thời gian của xung gây hại nhiều nhất, với gia tốc trung bình trên cửa sổ đó lũy thừa 2,5 [@versace1971]. Đó là dạng của @eq:saf-hic mà các thử nghiệm va chạm dùng ngày nay.

**Green và thời gian để phanh.** Năm 2000, Marc Green tổng quan các nghiên cứu về khoảng thời gian từ lúc thấy nguy hiểm tới lúc chân chạm phanh. Ông thấy rằng điều mà người lái chờ đợi làm thời gian đó thay đổi khoảng hai lần, từ 0,7 tới $\qty{1.5}{s}$ [@green2000].

**Phép thử mũ bảo hiểm của châu Âu.** Tiêu chuẩn châu Âu cho mũ bảo hiểm xe đạp, EN 1078, được công bố lần đầu năm 1997. Nó thả chiếc mũ đội trên một đầu giả xuống một cái đe phẳng với tốc độ $\qty{5.42}{m/s}$, và xuống một cái đe hình gờ vỉa hè với tốc độ $\qty{4.57}{m/s}$. Chiếc mũ không đạt nếu gia tốc của đầu giả vượt quá 250 $g$ [@en1078]. Đó là các con số của @sec:saf-helmets.

**Luật đội mũ bảo hiểm ở Việt Nam.** Từ ngày 15 tháng 12 năm 2007, Việt Nam bắt buộc mọi người lái và người ngồi sau xe máy đội mũ bảo hiểm. Passmore và các cộng sự so sánh ba tháng trước và ba tháng sau khi luật có hiệu lực, ở 20 bệnh viện. Trong số những người bị thương do tai nạn giao thông, nguy cơ chấn thương đầu giảm khoảng $16\,\%$, và nguy cơ tử vong giảm khoảng $18\,\%$ [@passmore2010].
:::

## Nguồn và tài liệu đọc thêm

- **Thử nghiệm va chạm.** Báo cáo của thử nghiệm 10146 của NHTSA cho các tốc độ, độ bẹp của xe và số đo trên các hình nộm [@mga2017camry]. Báo cáo có kèm ảnh chụp chiếc xe trước và sau va chạm. Các bộ dữ liệu `nhtsa-crash-pulse` và `nhtsa-occupant` chứa các gia tốc đo được dùng trong chương này [@nhtsa10146].
- **Thời gian phản ứng.** Green giải thích vì sao thời gian phản ứng trong các nghiên cứu khác nhau lại không khớp nhau. Ông cho thấy sự chờ đợi, vị trí của mối nguy hiểm và tuổi của người lái làm chúng thay đổi ra sao [@green2000].
- **Lốp và phanh.** Cuốn *Theory of Ground Vehicles* của Wong bàn về ma sát của lốp trên đường khô và đường ướt, và về việc phanh của các xe thật [@wong2008].
- **Xốp của mũ bảo hiểm.** Mills và Gilchrist nghiên cứu cách lớp xốp của mũ bảo hiểm xe đạp bị nén bẹp, và nó phải dày bao nhiêu [@mills2003].
- **Mũ bảo hiểm có tác dụng không?** Bài tổng quan Cochrane của Liu và các cộng sự gộp các nghiên cứu về mũ bảo hiểm xe máy và tai nạn [@liu2008].

## Giới hạn của mô hình

- **Quãng đường dừng.** @eq:saf-stopping lấy một thời gian phản ứng cố định, và một gia tốc hãm không đổi ngay từ lúc chân vừa chạm phanh. Phanh thật cần một phần của giây để đạt lực đầy đủ. Ma sát của lốp thay đổi theo tốc độ, tải trọng và lượng nước trên mặt đường. Các giá trị của $\mu$ là giá trị điển hình, không đo cho một chiếc xe cụ thể.
- **Gia tốc hãm trung bình.** @eq:saf-mean-decel cho giá trị trung bình theo quãng đường. Nó khác giá trị trung bình theo thời gian, và nhỏ hơn cực đại. Trong thử nghiệm của chiếc Camry, ba con số đó là 17,3, 21,9 và 42 $g$.
- **Đầu xe như lò xo.** Thép thật gập lại dưới một lực đều hơn lực của lò xo, và một phần độ bẹp bật trở lại. Mô hình lò xo cho đúng thời gian của vụ va chạm Camry, và cho cực đại sai không quá một phần năm, nhưng không cho đúng hình dạng của xung.
- **Người trong xe.** Người lái không thắt dây an toàn ở @sec:saf-crumple-zones là một mô hình, với khoảng trống $\qty{0.5}{m}$ và quãng dừng $\qty{10}{cm}$. Lồng ngực có thắt dây là số đo thật, nhưng cách lực chia ra giữa dây an toàn và túi khí thì không được đo.
- **Lớp lót.** Lớp lót được mô hình hóa như một lực không đổi hoặc như một lò xo, còn đầu như một khối cứng đứng riêng. Đầu thật gắn trên cổ, da đầu thì mềm, và lớp xốp cứng lên gần cuối quãng nén.
- **Chỉ số chấn thương đầu.** @eq:saf-hic chỉ dùng độ lớn của gia tốc thẳng của đầu. Chuyển động xoay của đầu không có trong đó, và hướng của cú va đập cũng vậy.

## Ứng dụng ngày nay

- **Giới hạn tốc độ.** Giới hạn $\qty{30}{km/h}$ gần trường học và khu dân cư xuất phát từ hai kết quả của chương này. Quãng đường phanh tăng theo bình phương của tốc độ, và một chiếc xe chỉ nhanh hơn một chút vẫn đâm vào với tốc độ lớn.
- **Khoảng cách hai giây.** Bộ luật Đường bộ của Anh (Highway Code) yêu cầu người lái trên đường tốc độ cao đi sau xe phía trước ít nhất hai giây [@dft-highway-code].
- **Xếp hạng an toàn.** Các chương trình thử nghiệm va chạm ở nhiều nước xếp hạng xe mới bằng những thử nghiệm như thử nghiệm 10146 của NHTSA. Chúng dùng HIC và số đo ở ngực của các hình nộm.
- **Phanh chống bó cứng.** Nó giữ cho bánh xe vẫn quay khi xe phanh, nên lốp bám đường bằng ma sát nghỉ và người lái vẫn đánh lái được.
- **Mũ bảo hiểm.** Cả mũ bảo hiểm xe đạp và mũ bảo hiểm xe máy đều có một lớp vỏ cứng bọc ngoài một lớp lót xốp bị nén bẹp được, và được thử bằng cách thả xuống đe.

## Thảo luận

- Vì sao Highway Code cho khoảng cách bằng giây mà không bằng mét?
- Một người bạn nói rằng xe nặng cần quãng đường dài hơn để dừng. Khi nào điều đó đúng, và khi nào không?
- Vì sao một chiếc xe có đầu xe cứng và chắc lại không phải là chiếc xe an toàn nhất để ngồi?
- Một chiếc mũ bảo hiểm bị rơi xuống sàn cứng trông vẫn nguyên. Bạn có còn dùng nó không?
- Vì sao các thử nghiệm va chạm dùng hình nộm gắn gia tốc kế, mà không chỉ dùng một con số đo trên chiếc xe?
- Vì sao HIC dùng lũy thừa 2,5 mà không chỉ dùng cực đại?

## Đi tiếp đến đâu

Một chiếc xe, một cơ thể và một cái đầu đều được dừng lại theo cùng một quy tắc. Động năng phải được lấy đi bởi một lực trên một quãng đường, nên quãng đường dài hơn thì lực nhỏ hơn. Thời gian phản ứng và ma sát của mặt đường quyết định quãng đường mà xe cần để dừng. Vùng biến dạng, dây an toàn và túi khí quyết định quãng đường mà xe và cơ thể dừng lại trong một vụ va chạm. Lớp xốp của mũ bảo hiểm quyết định quãng đường cho cái đầu. Chỉ số chấn thương đầu biến xung đo được thành một con số cho nguy cơ. Xung lượng và công đến từ M1, nơi xung va chạm xuất hiện lần đầu ở @lab:crash-pulse. Chương về giao thông trong Tập B13 lại dùng thời gian phản ứng và khoảng cách giữa các xe, trong các mô hình tắc đường của nó.
